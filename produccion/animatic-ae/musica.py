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
RESTOS = {
    'cap2': [(199.5, 203.6), (278.5, 292.6), (348.5, 352.2), (364.5, 371.0), (456.5, 464.5), (472.5, 478.5), (488.5, 496.6)],
}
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
            if any(r0 < b and r1 > a for r0, r1 in RESTOS.get(cap, [])):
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
        D['musica'] = dict(archivo=os.path.relpath(wav, os.path.dirname(AQUI)), ganancia_db=0.0, voz_db=round(voz_db, 1),
                           voz_bajo_musica_db=VOZ_BAJO_MUSICA,
                           ducking=limpio, tramos=info, golpes=golpes,
                           nota=f'Ducking leve de {PROFUNDIDAD:g} dB bajo la voz ({SUAVE:g} dB si la música ya es baja o sobre un golpe; '
                                f'{PROFUNDO:g} dB donde quedan restos de voces viejas), rampas de {RAMPA} s; voces a {voz_db:+.1f} dB para quedar '
                                f'{VOZ_BAJO_MUSICA:g} dB debajo de los picos de la música.')
        json.dump(D, open(dpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        suaves = sum(1 for i in info if i['db'] > -PROFUNDIDAD or i['golpes'])
        print(f'✓ {cap}: {len(info)} tramos con voz, ducking {PROFUNDIDAD:g} dB ({suaves} tramos sin ducking o con otro valor), '
              f'voces a {voz_db:+.1f} dB (mediana de {len(difs)} líneas; rango {np.min(difs):+.1f} a {np.max(difs):+.1f})')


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
    elif cmd == 'ducking':
        ducking()
    elif cmd == 'verificar':
        verificar([('cap1', 15.0, 25.5, 'Silva y Genaro'), ('cap1', 365.5, 372, 'narrador U12'),
                   ('cap2', 348.0, 356.0, 'Ferré y Genaro, soledad'), ('cap2', 364.0, 374.0, 'diputado, soledad')])
    else:
        print(__doc__)
