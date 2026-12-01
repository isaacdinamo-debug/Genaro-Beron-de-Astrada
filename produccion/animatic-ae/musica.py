#!/usr/bin/env python3
"""
musica.py — rescata la música del dueño de sus exportaciones y calcula el ducking.

    python3 animatic-ae/musica.py separar     extrae el audio (WAV 48 kHz) de los MP4 del dueño y lo separa
                                              con Demucs (htdemucs_ft, dos pistas) → musica/capN_musica.wav
    python3 animatic-ae/musica.py ducking     escribe en datos/capN.json el bloque `musica` (archivo, ganancia
                                              base y fotogramas clave de nivel) que usa build_animatic.jsx
    python3 animatic-ae/musica.py verificar   mide los restos de voz vieja en la música separada

Demucs corre en el entorno animatic-ae/.venv-musica (Python 3.11; ver README). `ducking` lo llama
armar.mjs después de extraer_datos.py, así que el ducking sigue a las voces si cambian.

Ducking: mientras suena una voz, la música baja PROFUNDIDAD dB con rampas de RAMPA s. Las voces
separadas por menos de UNIR s se tratan como un solo bloque (la música no sube y baja entre frases).
Si la música ya está baja en ese tramo, se baja menos (no hace falta); si dentro del tramo la música
tiene un golpe o una entrada clara (sube más de GOLPE dB en 0,4 s), el ducking se afloja a SUAVE dB
alrededor de ese golpe, para no taparlo.
"""
import json
import os
import subprocess
import sys

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
MUS = os.path.join(AQUI, 'musica')
FUENTE = {
    'cap1': 'WhatsApp Video 2026-12-01 at 13.03.00.mp4',
    'cap2': 'WhatsApp Video 2026-12-01 at 13.04.23.mp4',
}
VENV_PY = os.path.join(AQUI, '.venv-musica', 'bin', 'python')
MODELO = 'htdemucs_ft'
DISPOSITIVO = os.environ.get('DEMUCS_DEVICE', 'mps')   # 'cpu' si no hay chip Apple

PROFUNDIDAD = 2.5   # dB que baja la música bajo la voz (leve: la música va por delante)
SUAVE = 0.0         # dB de ducking alrededor de un golpe de la música o donde ya es baja
RAMPA = 0.3         # s
UNIR = 1.2          # s: huecos más cortos entre voces no levantan la música
GOLPE = 14.0        # dB de subida en 0,4 s, desde un tramo bajo, que cuenta como golpe/entrada
VENTANA = 0.05      # s de cada bloque del envolvente
VOZ_BAJO_MUSICA = 3.5   # dB: las voces quedan esto por debajo de los picos de la música en cada tramo con voz

# Tramos donde la música separada conserva restos inteligibles de las voces viejas (verificado con
# Whisper el 1/12/2026; ver README). Son líneas que no cambiaron en las voces v2 y suenan en el mismo
# lugar, así que el resto queda debajo de la línea nueva; ahí el ducking es más profundo.
RESTOS = {}
# (El cap. 2 tenía restos en 3:19, 4:38–4:52, 5:48, 6:04, 7:36, 7:52 y 8:08. Desde el recorte, la música
# se separa dos veces (DOBLE_PASADA) y a nivel normal ya no quedan restos reconocibles; ver README.)
DOBLE_PASADA = {'cap2'}
PROFUNDO = 6.0      # dB de ducking en esos tramos (los restos son las mismas palabras que la línea nueva)


def wav_mono(path, sr=8000):
    """Lee un WAV como mono a `sr` Hz con ffmpeg (suficiente para el envolvente)."""
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32), sr


def envolvente(x, sr):
    n = int(sr * VENTANA)
    m = len(x) // n
    rms = np.sqrt(np.mean(x[:m * n].reshape(m, n) ** 2, axis=1) + 1e-12)
    return 20 * np.log10(rms + 1e-9)


def separar():
    os.makedirs(os.path.join(MUS, 'fuente'), exist_ok=True)
    for cap, mp4 in FUENTE.items():
        mezcla = os.path.join(MUS, 'fuente', f'{cap}_mezcla_dueno.wav')
        if not os.path.exists(mezcla):
            subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', os.path.join(AQUI, mp4), '-vn', '-ac', '2', '-ar', '48000',
                            '-c:a', 'pcm_s16le', mezcla], check=True)
        sal = os.path.join(MUS, 'separado')
        print(f'▶ Demucs {MODELO} sobre {cap}…', flush=True)
        subprocess.run([VENV_PY, '-m', 'demucs', '-n', MODELO, '--two-stems', 'vocals', '--float32', '-d', DISPOSITIVO, '-o', sal, mezcla],
                       check=True)
        base = os.path.join(sal, MODELO, f'{cap}_mezcla_dueno')
        for stem, dest in [('no_vocals', f'{cap}_musica.wav'), ('vocals', f'{cap}_voces_viejas.wav')]:
            subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', os.path.join(base, f'{stem}.wav'), '-ar', '48000',
                            '-c:a', 'pcm_s24le', os.path.join(MUS, dest)], check=True)
        if cap in DOBLE_PASADA:
            # segunda pasada sobre la música ya separada: saca los restos de voz que dejó la primera
            p1 = os.path.join(MUS, f'{cap}_musica_pasada1.wav')
            os.replace(os.path.join(MUS, f'{cap}_musica.wav'), p1)
            sal2 = os.path.join(MUS, 'separado2')
            subprocess.run([VENV_PY, '-m', 'demucs', '-n', MODELO, '--two-stems', 'vocals', '--float32', '-d', DISPOSITIVO,
                            '-o', sal2, p1], check=True)
            subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', os.path.join(sal2, MODELO, f'{cap}_musica_pasada1', 'no_vocals.wav'),
                            '-ar', '48000', '-c:a', 'pcm_s24le', os.path.join(MUS, f'{cap}_musica.wav')], check=True)
        print(f'  ✓ musica/{cap}_musica.wav y musica/{cap}_voces_viejas.wav')


def intervalos_voz(D):
    iv = sorted((v['entra'], v['entra'] + v['dur']) for u in D['unidades'] for v in u['voces'])
    out = []
    for a, b in iv:
        if out and a - out[-1][1] < UNIR:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out


def ducking():
    for cap in FUENTE:
        dpath = os.path.join(AQUI, 'datos', f'{cap}.json')
        D = json.load(open(dpath, encoding='utf-8'))
        wav = os.path.join(MUS, f'{cap}_musica.wav')
        if D.get('musica_edicion'):
            wav = os.path.join(os.path.dirname(AQUI), D['musica_edicion']['recortada'])
        restos = []
        for r0, r1 in RESTOS.get(cap, []):
            n0, n1 = nuevo_desde_original(D, r0), nuevo_desde_original(D, r1)
            if n0 is not None and n1 is not None and n1 > n0:
                restos.append((n0, n1))
        if not os.path.exists(wav):
            print(f'⚠ falta musica/{cap}_musica.wav: corré `musica.py separar`')
            continue
        x, sr = wav_mono(wav)
        env = envolvente(x, sr)
        t_env = np.arange(len(env)) * VENTANA
        # ruido de fondo de la música (para saber si un tramo ya es bajo)
        activo = env[env > -70]
        mediana = float(np.median(activo)) if len(activo) else -30.0
        golpes = []
        k = int(0.4 / VENTANA)
        for i in range(k, len(env)):
            antes = np.mean(env[max(0, i - 2 * k):i - k + 1])
            if env[i] - env[i - k] > GOLPE and antes < mediana - 10 and env[i] > mediana:
                if not golpes or t_env[i] - golpes[-1] > 1.5:
                    golpes.append(float(t_env[i]))
        keys, info = [[0.0, 0.0]], []
        for a, b in intervalos_voz(D):
            sel = env[(t_env >= a) & (t_env <= b)]
            nivel = float(np.median(sel)) if len(sel) else -90
            prof = PROFUNDIDAD if nivel > mediana - 12 else SUAVE
            dentro = [g for g in golpes if a - RAMPA <= g <= b]
            if any(r0 < b and r1 > a for r0, r1 in restos):
                prof, dentro = PROFUNDO, []
            ini = max(keys[-1][0] + 0.01, a - RAMPA)
            fin = b + RAMPA
            keys.append([round(ini, 3), 0.0])
            if dentro:
                t = a
                for g in dentro:
                    g0, g1 = max(t, g - 0.15), min(b, g + 1.0)
                    if g0 > t + 0.05:
                        keys.append([round(max(t, ini + RAMPA), 3), -prof])
                        keys.append([round(g0, 3), -prof])
                    keys.append([round(max(g0, ini + 0.02) + 0.05, 3), -SUAVE])
                    keys.append([round(g1, 3), -SUAVE])
                    t = g1
                if b > t + 0.05:
                    keys.append([round(t + RAMPA, 3), -prof])
                    keys.append([round(b, 3), -prof])
            else:
                keys.append([round(ini + RAMPA, 3), -prof])
                keys.append([round(b, 3), -prof])
            keys.append([round(fin, 3), 0.0])
            info.append(dict(desde=round(a, 2), hasta=round(b, 2), db=-prof, golpes=dentro))
        # ordenar y quitar claves fuera de orden por solapes
        limpio = []
        for t, v in keys:
            if limpio and t <= limpio[-1][0]:
                t = limpio[-1][0] + 0.01
            if t <= D['duracion']:
                limpio.append([round(t, 3), v])
        # ganancia de las voces: que cada voz quede VOZ_BAJO_MUSICA dB debajo del pico (percentil 90 del
        # nivel en ventanas de 3 s) de la música ya con ducking en su tramo; se usa la mediana de los tramos.
        prod = os.path.dirname(AQUI)
        difs = []
        k3 = int(3 / VENTANA)
        lin = 10 ** (env / 10)
        corto = 10 * np.log10(np.convolve(lin, np.ones(k3) / k3, mode='same') + 1e-12)
        for tr in info:
            a, b = tr['desde'], tr['hasta']
            sel = corto[(t_env >= a) & (t_env <= b)]
            if not len(sel):
                continue
            pico = float(np.percentile(sel, 90)) + tr['db']
            if pico < mediana - 10:          # la música casi no suena en este tramo: no cuenta
                continue
            for u in D['unidades']:
                for v in u['voces']:
                    if not v.get('archivo') or not (a - 0.01 <= v['entra'] <= b):
                        continue
                    vx, vsr = wav_mono(os.path.join(prod, v['archivo']))
                    ve = envolvente(vx, vsr)
                    ve = ve[ve > ve.max() - 30]
                    nivel_voz = 10 * np.log10(np.mean(10 ** (ve / 10)))
                    difs.append(pico - VOZ_BAJO_MUSICA - nivel_voz)
        voz_db = float(np.clip(np.median(difs), -12, 3)) if difs else 0.0
        voz_base = voz_db
        if cap in VOZ_ANTERIOR:
            voz_db = VOZ_ANTERIOR[cap] + VOZ_SUBIDA.get(cap, 0.0)
        D['musica'] = dict(archivo=os.path.relpath(wav, os.path.dirname(AQUI)), ganancia_db=0.0, voz_db=round(voz_db, 1),
                           voz_bajo_musica_db=VOZ_BAJO_MUSICA, voz_db_sin_subida=round(voz_base, 1),
                           voz_subida_db=VOZ_SUBIDA.get(cap, 0.0), restos_nuevo=[[round(a, 2), round(b, 2)] for a, b in restos],
                           ducking=limpio, tramos=info, golpes=golpes,
                           nota=f'Ducking leve de {PROFUNDIDAD:g} dB bajo la voz ({SUAVE:g} dB si la música ya es baja o sobre un golpe; '
                                f'{PROFUNDO:g} dB donde quedan restos de voces viejas), rampas de {RAMPA} s; voces a {voz_db:+.1f} dB '
                                f'({voz_base:+.1f} dB para quedar {VOZ_BAJO_MUSICA:g} dB debajo de los picos de la música, '
                                f'subidas {VOZ_SUBIDA.get(cap, 0.0):g} dB respecto del render anterior: quedan '
                                f'{VOZ_BAJO_MUSICA - (voz_db - voz_base):.1f} dB debajo de los picos de la música).')
        json.dump(D, open(dpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        suaves = sum(1 for i in info if i['db'] > -PROFUNDIDAD or i['golpes'])
        print(f'✓ {cap}: {len(info)} tramos con voz, ducking {PROFUNDIDAD:g} dB ({suaves} tramos sin ducking o con otro valor), '
              f'voces a {voz_db:+.1f} dB (mediana de {len(difs)} líneas; rango {np.min(difs):+.1f} a {np.max(difs):+.1f})')


# ---------- recorte de la música (cuando el montaje se acorta) ----------
XF = 1.0            # s de fundido cruzado (igual potencia) en cada corte de música
TOL = 2.5           # s: un corte puede dejar la música hasta esto adelantada o atrasada respecto de la imagen
SALTO_MIN = 3.0     # s: no se corta la música para correcciones menores
DERIVA_MAX = 7.0    # s: con más desfase que esto, se corta en el mejor lugar disponible aunque no sea ideal
SEPARACION = 8.0    # s mínimos entre dos cortes de música
VOZ_SUBIDA = {'cap1': 2.5, 'cap2': 3.5}   # dB que suben las voces respecto del render anterior (1/12/2026)
VOZ_ANTERIOR = {'cap1': -4.8, 'cap2': -8.2}  # nivel de las voces en el render anterior (música por delante)


def mapa_tiempo(D):
    """f(t): para cada segundo del montaje nuevo, el segundo del montaje original (lineal dentro de cada
    unidad). Vectorizada (acepta arrays)."""
    xs, ys = [], []
    for u in D['unidades']:
        xs += [u['entra'], u['sale'] - 1e-6]
        ys += [u['entra_original'], u['sale_original']]
    xs, ys = np.array(xs), np.array(ys)
    return lambda t: np.interp(t, xs, ys)


def analizar(wav):
    import librosa
    y, sr = librosa.load(wav, sr=22050, mono=True)
    hop = 512
    tempo, beats = librosa.beat.beat_track(y=y, sr=sr, hop_length=hop, units='frames')
    tb = librosa.frames_to_time(beats, sr=sr, hop_length=hop)
    # grilla regular con el período y la fase del pulso detectado, que cubre también los silencios
    # (la música del dueño tiene tramos sin sonido, donde los cortes son invisibles)
    per = float(np.median(np.diff(tb))) if len(tb) > 20 else 0.5
    t0 = float(tb[0] % per) if len(tb) else 0.0
    tb = np.arange(t0, len(y) / sr - 0.5, per)
    beats = librosa.time_to_frames(tb, sr=sr, hop_length=hop)
    rms = librosa.feature.rms(y=y, hop_length=hop)[0]
    rms_db = 20 * np.log10(rms + 1e-6)
    ons = librosa.onset.onset_strength(y=y, sr=sr, hop_length=hop)
    chroma = librosa.feature.chroma_cqt(y=y, sr=sr, hop_length=hop)
    mfcc = librosa.feature.mfcc(y=y, sr=sr, hop_length=hop, n_mfcc=13)
    fps = sr / hop
    w = int(1.0 * fps)

    def ventana(F, fr):
        a, b = max(0, fr), min(F.shape[1], fr + w)
        return F[:, a:b].mean(axis=1) if b > a else F[:, -1]

    def z(x):
        return (x - np.mean(x)) / (np.std(x) + 1e-9)
    e = np.array([rms_db[max(0, f - int(0.2 * fps)):min(len(rms_db), f + int(0.2 * fps) + 1)].mean() for f in beats])
    silencio = np.array([rms_db[max(0, f - int(0.5 * fps)):min(len(rms_db), f + int(0.5 * fps) + 1)].max() < -50 for f in beats])
    o = np.array([ons[max(0, f - 2):min(len(ons), f + 3)].mean() for f in beats])
    costo = z(e) + 0.5 * z(o)
    post_c = np.array([ventana(chroma, f) for f in beats])
    post_m = np.array([ventana(mfcc, f) for f in beats])
    return dict(t=tb, costo=costo, chroma=post_c, mfcc=post_m, tempo=60.0 / per, silencio=silencio)


def costo_par(A, i, j):
    if A['silencio'][i] and A['silencio'][j]:
        return -6.0                       # de silencio a silencio: el corte no se oye
    c = A['chroma']
    cos = float(np.dot(c[i], c[j]) / (np.linalg.norm(c[i]) * np.linalg.norm(c[j]) + 1e-9))
    m = A['mfcc']
    dm = float(np.linalg.norm(m[i] - m[j]) / (np.linalg.norm(m[i]) + np.linalg.norm(m[j]) + 1e-9))
    compas = 0.0 if (j - i) % 4 == 0 else 0.6
    return A['costo'][i] + A['costo'][j] + 2.0 * (1 - cos) + 2.0 * dm + compas


SALTOS = (8, 16, 32)    # beats que se pueden sacar de una vez: 2, 4 u 8 compases de 4/4 (2 compases, solo en silencio)
CORTE_BASE = 10        # costo fijo de cada corte (para preferir pocos cortes grandes)
DERIVA_LIBRE = 5      # s de desfase música/imagen sin penalización
DERIVA_TOPE = 10.0      # s de desfase que no se permite nunca


def planear_cortes(A, f, L_new, L_old):
    """Programación dinámica: elige dónde sacar frases enteras de la música (16 o 32 beats, de un final
    de frase a otro parecido) para que la música dure lo que el montaje nuevo, con pocos cortes, en
    puntos de baja energía y con el menor desfase posible respecto de la imagen."""
    T = A['t']
    N = len(T)
    per = float(np.median(np.diff(T)))
    K = int(np.ceil((L_old - L_new) / per)) + 40
    INF = 1e18
    costo = np.full((N + 40, K + 1), INF)
    back = np.full((N + 40, K + 1, 2), -1, dtype=np.int64)
    costo[0, 0] = 0.0
    kk = np.arange(K + 1)
    for i in range(N):
        fila = costo[i]
        ok = fila < INF
        if not ok.any():
            continue
        J = kk * per
        t = T[i] - J
        d = J - (f(t) - t)
        pen = np.maximum(0.0, np.abs(d) - DERIVA_LIBRE) ** 2 * per * 0.5
        ok &= (np.abs(d) <= DERIVA_TOPE) & (t <= L_new + 2)
        c0 = np.where(ok, fila + pen, INF)
        if i + 1 < N:
            mejor = c0 < costo[i + 1]
            costo[i + 1] = np.where(mejor, c0, costo[i + 1])
            back[i + 1][mejor] = np.stack([np.full(mejor.sum(), i), kk[mejor]], axis=1)
        for sbeats in SALTOS:
            jx = i + sbeats
            if jx >= N:
                continue
            extra = 3.0 if (sbeats == 8 and not (A['silencio'][i] and A['silencio'][jx])) else 0.0
            c = c0[:K + 1 - sbeats] + CORTE_BASE + extra + costo_par(A, i, jx)
            dest = costo[jx, sbeats:]
            mejor = c < dest
            if mejor.any():
                dest[mejor] = c[mejor]
                idx = kk[sbeats:][mejor]
                back[jx, idx] = np.stack([np.full(len(idx), i), idx - sbeats], axis=1)
    # final: el beat en que el montaje nuevo termina, con la música llegando a su fin
    mejor, arg = INF, None
    for i in range(N):
        t = T[i] - kk * per
        sel = (costo[i, :K + 1] < INF) & (np.abs(t - L_new) <= per)
        if not sel.any():
            continue
        fin_err = np.abs((L_old - T[i]) - (L_new - t))      # cuánta música sobra o falta al final
        c = np.where(sel, costo[i, :K + 1] + fin_err ** 2 * 2, INF)
        k = int(np.argmin(c))
        if c[k] < mejor:
            mejor, arg = float(c[k]), (i, k)
    if arg is None:
        raise RuntimeError('no encontré una edición de la música que entre en el montaje nuevo')
    cortes = []
    i, k = arg
    while i > 0:
        pi, pk = back[i, k]
        if pk != k:                       # hubo salto de pi a i
            a, b = T[pi], T[i]
            cortes.append(dict(desde=round(float(a), 3), hasta=round(float(b), 3), salto=round(float(b - a), 3),
                               en_silencio=bool(A['silencio'][pi] and A['silencio'][i]),
                               compases=int((i - pi) // 4), costo=round(float(costo_par(A, pi, i)), 2)))
        i, k = pi, pk
    cortes.reverse()
    J = 0.0
    for c in cortes:
        c['nuevo'] = round(c['desde'] - J, 3)
        d_antes = J - (float(f(c['desde'] - J)) - (c['desde'] - J))
        J += c['salto']
        c['deriva_antes'] = round(float(d_antes), 2)
    return cortes


def recortar():
    import soundfile as sf
    for cap in FUENTE:
        dpath = os.path.join(AQUI, 'datos', f'{cap}.json')
        D = json.load(open(dpath, encoding='utf-8'))
        orig = os.path.join(MUS, f'{cap}_musica.wav')
        dest = os.path.join(MUS, f'{cap}_musica_recortada.wav')
        if not D.get('recortado'):
            continue
        f = mapa_tiempo(D)
        L_new, L_old = D['duracion'], D['duracion_original']
        A = analizar(orig)
        T = A['t']
        cortes = planear_cortes(A, f, L_new, L_old)
        # armar el audio: segmentos del original unidos con fundidos cruzados de igual potencia
        x, sr = sf.read(orig, dtype='float32', always_2d=True)
        segs, ini = [], 0.0
        for c in cortes:
            segs.append((ini, c['desde']))
            ini = c['hasta']
        segs.append((ini, ini + (L_new - (cortes[-1]['nuevo'] if cortes else 0)) if cortes else L_new))
        n_out = int(round(L_new * sr))
        out = np.zeros((n_out, x.shape[1]), dtype=np.float32)
        h = int(XF / 2 * sr)
        pos = 0
        for k, (s0, s1) in enumerate(segs):
            a0 = int(round(s0 * sr)) - (h if k > 0 else 0)
            a1 = int(round(s1 * sr)) + (h if k < len(segs) - 1 else 0)
            a0 = max(0, a0)
            seg = x[a0:min(a1, len(x))].copy()
            if k > 0:
                ramp = np.sin(np.linspace(0, np.pi / 2, 2 * h))[:, None]
                seg[:2 * h] *= ramp[:len(seg[:2 * h])]
            if k < len(segs) - 1:
                ramp = np.cos(np.linspace(0, np.pi / 2, 2 * h))[:, None]
                seg[-2 * h:] *= ramp[-len(seg[-2 * h:]):]
            p0 = pos - (h if k > 0 else 0)
            p1 = min(n_out, p0 + len(seg))
            out[max(0, p0):p1] += seg[max(0, -p0):p1 - p0]
            pos = p0 + len(seg) - (h if k < len(segs) - 1 else 0)
        falta = L_new - (segs[-1][1] - segs[-1][0] + (cortes[-1]['nuevo'] if cortes else 0))
        # si la música original se termina antes que el montaje nuevo, cae a silencio con un fundido
        fin_src = int(round(min(segs[-1][1], len(x) / sr) * sr))
        cola = int(2.0 * sr)
        if segs[-1][1] > len(x) / sr:
            p_end = pos - int(round((segs[-1][1] - len(x) / sr) * sr))
            out[max(0, p_end - cola):p_end] *= np.linspace(1, 0, min(cola, p_end))[:, None]
            out[p_end:] = 0
        sf.write(dest, out, sr, subtype='PCM_24')
        # desfase entre música e imagen en cada comienzo de unidad
        def m_de(t):
            J2 = 0.0
            for c in cortes:
                if t >= c['nuevo']:
                    J2 += c['salto']
            return t + J2
        der = [round(m_de(u['entra']) - u['entra_original'], 2) for u in D['unidades']]
        D['musica_edicion'] = dict(original=os.path.relpath(orig, os.path.dirname(AQUI)), recortada=os.path.relpath(dest, os.path.dirname(AQUI)),
                                   fundido_s=XF, cortes=cortes, tempo=round(A['tempo'], 1),
                                   deriva_por_unidad={str(u['n']): float(d) for u, d in zip(D['unidades'], der)},
                                   deriva_max=float(max(abs(d) for d in der)), fin_musica_original=round(float(segs[-1][1]), 2))
        json.dump(D, open(dpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(f'✓ {cap}: {len(cortes)} cortes de música con fundidos de {XF:g} s (tempo ≈ {A["tempo"]:.0f} BPM), '
              f'desfase máximo con la imagen {max(abs(d) for d in der):.1f} s; la música original termina en {segs[-1][1]:.1f} de {L_old:.1f} s')
        for c in cortes:
            print(f"   · {c['nuevo']:7.2f} s del montaje: salta de {c['desde']:.2f} a {c['hasta']:.2f} ({c['salto']:+.2f} s = {c['compases']} compases, costo {c['costo']})")


def nuevo_desde_original(D, r):
    """Tiempo del montaje nuevo en que suena el segundo `r` de la música original (o None si se cortó)."""
    E = D.get('musica_edicion')
    if not E:
        return r
    J, ini = 0.0, 0.0
    for c in E['cortes']:
        if ini <= r <= c['desde']:
            return r - J
        J += c['salto']
        ini = c['hasta']
    return r - J if r >= ini else None


def verificar(tramos):
    """Nivel de la pista «voces viejas» y de la música separada en tramos donde había voz vieja."""
    for cap, a, b, que in tramos:
        res = {}
        for nombre in ['fuente/%s_mezcla_dueno' % cap, '%s_musica' % cap, '%s_voces_viejas' % cap]:
            p = os.path.join(MUS, nombre + '.wav')
            out = subprocess.run(['ffmpeg', '-v', 'info', '-ss', str(a), '-t', str(b - a), '-i', p, '-af', 'ebur128', '-f', 'null', '-'],
                                 capture_output=True, text=True).stderr
            i = [l for l in out.splitlines() if l.strip().startswith('I:')]
            res[nombre.split('_', 1)[-1] if '/' not in nombre else 'mezcla'] = i[-1].split()[1] if i else '?'
        print(f'{cap} {a}-{b} s ({que}): ' + ', '.join(f'{k} {v} LUFS' for k, v in res.items()))


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'separar':
        separar()
    elif cmd == 'recortar':
        recortar()
    elif cmd == 'ducking':
        ducking()
    elif cmd == 'verificar':
        verificar([('cap1', 15.0, 25.5, 'Silva y Genaro'), ('cap1', 365.5, 372, 'narrador U12'),
                   ('cap2', 348.0, 356.0, 'Ferré y Genaro, soledad'), ('cap2', 364.0, 374.0, 'diputado, soledad')])
    else:
        print(__doc__)
