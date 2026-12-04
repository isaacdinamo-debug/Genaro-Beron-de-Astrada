#!/usr/bin/env python3
"""
extraer_datos.py — saca de los storyboards HTML los datos del animatic.

    python3 animatic-ae/extraer_datos.py

Lee los <script> de:
  · storyboard-flashback/index.html     → animatic-ae/datos/cap1.json
  · storyboard-cap2-lapiz/index.html    → animatic-ae/datos/cap2.json (capítulo 3, con los finales A, B y C;
                                          el id interno «cap2» y la carpeta conservan el número viejo)

y reproduce exactamente el reloj del reproductor del storyboard:
  · cada unidad dura max(dur, LEAD + Σ(voz + GAP) − GAP + TAIL) (se estira si la voz no entra);
  · la primera línea de voz entra a LEAD = 0,5 s del comienzo de la unidad y las siguientes
    después de GAP = 0,35 s; una línea con `at` (voces v2) no entra antes de ese segundo;
  · si la unidad tiene varios cuadros, se reparten el tiempo en partes iguales o según `w`
    (el raccord de 3 cuadros usa 25/37,5/37,5 %);
  · la fecha aparece a 0,9 s de empezar la unidad;
  · una unidad `final` funde a negro en su último 1,4 s.

La transición de cada unidad (`tr`) describe cómo SALE hacia la siguiente:
  «fundido» → fundido encadenado (largo si dice «largo»), «a negro» → fundido a negro y vuelta,
  lo demás → corte.

No toca los storyboards. Si cambian, se vuelve a correr y después build_animatic.jsx.
"""
import json
import os
import re
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(AQUI)
LEAD, GAP, TAIL = 0.5, 0.35, 0.7
FPS = 24

CAPS = [
    dict(id='cap1', carpeta='storyboard-flashback', nombre='Cap 1 · El hijo de la viuda',
         comp='Cap1 · El hijo de la viuda', render='cap1_hijo_de_la_viuda'),
    dict(id='cap2', carpeta='storyboard-cap2-lapiz', nombre='Cap 3 · Lo que se reclama',
         comp='Cap3 · Lo que se reclama (final A)', render='cap3_lo_que_se_reclama'),
]


def grab(html, name):
    m = re.search(r'const ' + name + r' = (.*?);\n', html, re.S)
    return json.loads(m.group(1)) if m else None


def dur_real(path):
    try:
        out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                              '-of', 'csv=p=0', path], capture_output=True, text=True, check=True)
        return float(out.stdout.strip())
    except Exception:
        return None


def rel(p):
    """Rutas relativas a la raíz del repo: el .jsx las resuelve desde su propia ubicación."""
    return os.path.relpath(p, REPO) if p else p


def snap(t):
    """Redondea al cuadro de 24 fps (así AE y el JSON dicen lo mismo)."""
    return round(round(t * FPS) / FPS, 4)


def transicion(tr, final):
    t = (tr or '').lower()
    if final:
        return dict(tipo='final_negro', dur=1.4)
    if 'fundido' in t:
        return dict(tipo='fundido', dur=2.0 if 'largo' in t else 1.0)
    if 'a negro' in t:
        return dict(tipo='negro', dur=0.5 if 'breve' in t else 1.0)
    return dict(tipo='corte', dur=0)


def placa_txt(txt):
    """«3 · Lo que se reclama» → kicker «Capítulo 3» + «Lo que se reclama» (como el storyboard)."""
    p = txt.split(' · ')
    if re.fullmatch(r'\d+', p[0]):
        return dict(kicker='Capítulo ' + p[0], titulo=' · '.join(p[1:]))
    return dict(kicker='', titulo=p[0], bajada=' · '.join(p[1:]))


def pesos(u):
    n = len(u['imgs'])
    if u.get('w'):
        return u['w']
    if u.get('raccord') and n == 3:
        return [0.25, 0.375, 0.375]
    return [1.0 / n] * n


def dur_linea(v):
    return v.get('dur') or max(1.5, len(v['txt']) / 13)


def arranques(u):
    """Segundo de entrada de cada línea dentro de la unidad (como lineStarts() del storyboard):
    en orden, la primera a LEAD y las demás GAP después de la anterior, nunca antes de su `at`."""
    out, t, prev = [], LEAD, None
    for v in u['voz']:
        if prev is not None:
            t = prev + GAP
        if v.get('at') is not None:
            t = max(t, v['at'])
        out.append(t)
        prev = t + dur_linea(v)
    return out


def reubicar(u, st, D, Dn):
    """Arranques de las voces en una unidad acortada de D a Dn segundos: las que tienen `at` se corren
    en proporción, todas en orden, sin pisarse (GAP) y terminando antes de Dn − TAIL."""
    s = Dn / D if D else 1
    for _ in range(60):
        out, prev = [], None
        for k, v in enumerate(u['voz']):
            t = LEAD if prev is None else prev + GAP
            if v.get('at') is not None:
                t = max(t, min(v['at'], st[k]) * s)
            out.append(t)
            prev = t + dur_linea(v)
        if prev is None or prev + TAIL <= Dn + 1e-6:
            return out
        s *= 0.95
    return out


def unidades(data, base, recorte=None):
    out, t, t_orig = [], 0.0, 0.0
    avisos = []
    for u in data:
        st = arranques(u)
        a = (st[-1] + dur_linea(u['voz'][-1]) + TAIL) if u['voz'] else 0
        D0 = max(u['dur'], a)
        if D0 > u['dur'] + 0.2:
            avisos.append(f"unidad {u['n']}: se estira de {u['dur']} s a {D0:.2f} s por la voz")
        r = (recorte or {}).get(str(u['n']))
        D = D0
        if r is not None:
            if r['dur'] <= 0:
                if u['voz']:
                    avisos.append(f"unidad {u['n']}: se saca con {len(u['voz'])} líneas de voz")
                out.append(dict(n=u['n'], sacada=True, dur_original=round(D0, 4), entra_original=snap(t_orig),
                                sale_original=snap(t_orig + D0), plano=u.get('plano', ''), tc=u['t']))
                t_orig += D0
                continue
            minimo = (LEAD + sum(dur_linea(v) for v in u['voz']) + GAP * (len(u['voz']) - 1) + TAIL) if u['voz'] else 1
            D = max(float(r['dur']), minimo)
            if D > r['dur'] + 0.01:
                avisos.append(f"unidad {u['n']}: el recorte pedía {r['dur']} s; la voz necesita {D:.2f} s")
            if D < D0:
                st = reubicar(u, st, D0, D)
        ini, fin = snap(t), snap(t + D)
        # cuadros
        cuadros = []
        if not u.get('title'):
            acc = 0.0
            for k, (img, w) in enumerate(zip(u['imgs'], pesos(u))):
                cin, cout = snap(t + D * acc), snap(t + D * (acc + w))
                acc += w
                ovl = (u.get('ovl') or [])[k] if u.get('ovl') and k < len(u['ovl']) else ''
                cuadros.append(dict(img=rel(os.path.join(base, img)), entra=cin, sale=cout,
                                    raccord=bool(u.get('raccord') and k == 0), texto=ovl or ''))
            if cuadros:
                cuadros[-1]['sale'] = fin
        # voces
        voces = []
        for k, v in enumerate(u['voz']):
            d = dur_linea(v)
            tv = t + st[k]
            f = os.path.join(base, v['file']) if v.get('file') else None
            real = dur_real(f) if f else None
            if real and abs(real - d) > 0.1:
                avisos.append(f"unidad {u['n']}, línea {k}: el HTML dice {d:.2f} s y el MP3 dura {real:.2f} s")
            voces.append(dict(quien=v['who'], texto=v['txt'], archivo=rel(f), entra=snap(tv), dur=round(d, 4),
                              dur_mp3=round(real, 4) if real else None, nueva=bool(v.get('v2')), ev=v.get('ev') or []))
        un = dict(n=u['n'], tc=u['t'], acto=u.get('act', ''), plano=u.get('plano', ''), accion=u.get('acc', ''),
                  sonido=u.get('son', ''), tr=u.get('tr', ''), entra=ini, sale=fin, dur=round(fin - ini, 4),
                  dur_escaleta=u['dur'], transicion=transicion(u.get('tr'), u.get('final')),
                  empuje=bool(u.get('push')), cuadros=cuadros, voces=voces, fecha=u.get('date') or '',
                  placa=placa_txt(u['txt']) if u.get('title') else None,
                  sfx=[dict(tipo='tambor', entra=snap(fin - 1.4 + 0.5))] if u.get('drum') else [],
                  dur_original=round(D0, 4), entra_original=snap(t_orig), sale_original=snap(t_orig + D0),
                  recorte=(r or {}).get('por_que', ''))
        out.append(un)
        t += D
        t_orig += D0
    return [x for x in out if not x.get('sacada')], snap(t), avisos, [x for x in out if x.get('sacada')], snap(t_orig)


def finales(html, base):
    FIN, LEADIN = grab(html, 'FIN'), grab(html, 'LEADIN')
    if not FIN:
        return None
    res = {}
    for k, f in FIN.items():
        seq, t = [], 0.0
        for x in f['seq']:
            e = dict(entra=snap(t), sale=snap(t + x['d']), dur=x['d'])
            if x.get('img'):
                e.update(tipo='imagen', img=rel(os.path.join(base, x['img'])), empuje=bool(x.get('push')))
            elif x.get('black'):
                e.update(tipo='negro', sfx=x.get('sfx') or '')
            elif x.get('plate'):
                e.update(tipo='placa', placa=placa_txt(x['plate']))
            seq.append(e)
            t += x['d']
        res[k] = dict(nombre=f['name'], recomendado=bool(f.get('rec')), descripcion=f['desc'],
                      dur=snap(t), secuencia=seq)
    entrada = dict(img=rel(os.path.join(base, LEADIN['img'])), dur=LEADIN['d'],
                   audio=rel(os.path.join(base, LEADIN['audio'])), audio_entra=0.4,
                   quien=LEADIN['sub'][0], texto=LEADIN['sub'][1])
    return dict(entrada=entrada, finales=res)


# ---------- subtítulos ----------
MAX_LINEA = 42          # caracteres por línea
MAX_LINEAS = 2
CURSIVA = ('VOZ LECTORA', 'VOZ DE MARÍA PAULA')   # cartas y documentos leídos
_BORDES = {}


def bordes(path):
    """(inicio, fin) audibles dentro de un audio: sin el silencio inicial ni el final (−45 dB)."""
    if path in _BORDES:
        return _BORDES[path]
    D = dur_real(path) or 0
    log = subprocess.run(['ffmpeg', '-i', path, '-af', 'silencedetect=n=-45dB:d=0.12', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r'silence_start: (-?[\d.]+)', log)]
    en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', log)]
    ini, fin = 0.0, D
    if st and st[0] <= 0.02 and en:
        ini = en[0]
    if st and (len(en) < len(st) or en[-1] >= D - 0.05):
        fin = st[-1]
    _BORDES[path] = (round(ini, 3), round(max(fin, ini + 0.3), 3))
    return _BORDES[path]


def _lineas(txt):
    """Parte un texto en 1 o 2 líneas equilibradas de hasta MAX_LINEA caracteres."""
    if len(txt) <= MAX_LINEA:
        return [txt]
    pal = txt.split()
    mejor = None
    for i in range(1, len(pal)):
        a, b = ' '.join(pal[:i]), ' '.join(pal[i:])
        pena = max(len(a), len(b)) + (0 if len(a) <= MAX_LINEA and len(b) <= MAX_LINEA else 1000)
        if mejor is None or pena < mejor[0]:
            mejor = (pena, [a, b])
    return mejor[1]


def _trozos(txt):
    """Si el texto no entra en dos líneas, lo parte en subtítulos sucesivos (por frase, coma o palabra)."""
    lim = MAX_LINEA * MAX_LINEAS - 4
    if len(txt) <= lim and max(len(l) for l in _lineas(txt)) <= MAX_LINEA:
        return [txt]
    partes = re.split(r'(?<=[.?!:;…])\s+', txt)
    if len(partes) == 1:
        partes = re.split(r'(?<=,)\s+', txt)
    if len(partes) == 1:
        pal = txt.split()
        mitad = len(pal) // 2
        partes = [' '.join(pal[:mitad]), ' '.join(pal[mitad:])]
    out, cur = [], ''
    for p in partes:
        cand = (cur + ' ' + p).strip()
        if cur and (len(cand) > lim or max(len(l) for l in _lineas(cand)) > MAX_LINEA):
            out.append(cur)
            cur = p
        else:
            cur = cand
    if cur:
        out.append(cur)
    res = []
    for o in out:
        res.extend(_trozos(o) if o != txt and (len(o) > lim) else [o])
    return res


def subtitulos_de(voces):
    """Una lista de subtítulos {entra, sale, lineas, cursiva} desde voces {texto, quien, ini, fin}."""
    subs = []
    for v in sorted(voces, key=lambda x: x['ini']):
        trozos = _trozos(v['texto'])
        total = sum(len(t) for t in trozos)
        t0, span = v['ini'], v['fin'] - v['ini']
        for t in trozos:
            d = span * len(t) / total
            subs.append(dict(entra=round(t0, 3), sale=round(t0 + d, 3), lineas=_lineas(t),
                             cursiva=v['quien'] in CURSIVA, quien=v['quien']))
            t0 += d
    for a, b in zip(subs, subs[1:]):          # nunca se pisan
        if a['sale'] > b['entra'] - 0.04:
            a['sale'] = round(b['entra'] - 0.04, 3)
    for s in subs:                            # al menos 1 s en pantalla si hay lugar
        s['sale'] = max(s['sale'], round(s['entra'] + 0.3, 3))
    return subs


def srt(subs, path):
    def tc(t):
        ms = int(round(t * 1000))
        return f'{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}'
    with open(path, 'w', encoding='utf-8') as fh:
        for i, s in enumerate(subs, 1):
            txt = '\n'.join(s['lineas'])
            if s['cursiva']:
                txt = '\n'.join(f'<i>{l}</i>' for l in s['lineas'])
            fh.write(f"{i}\n{tc(s['entra'])} --> {tc(s['sale'])}\n{txt}\n\n")


# Recorte (pedido del 1/12/2026): animatic-ae/recorte.json, generado por recorte_plan.py. Con
# --sin-recorte se arma el montaje completo de los storyboards.
_RP = os.path.join(AQUI, 'recorte.json')
RECORTE = None if ('--sin-recorte' in sys.argv or not os.path.exists(_RP)) else json.load(open(_RP, encoding='utf-8'))


def main():
    os.makedirs(os.path.join(AQUI, 'datos'), exist_ok=True)
    for c in CAPS:
        base = os.path.join(REPO, c['carpeta'])
        html = open(os.path.join(base, 'index.html'), encoding='utf-8').read()
        data = grab(html, 'DATA')
        rec = RECORTE.get(c['id']) if RECORTE else None
        us, total, avisos, sacadas, total_orig = unidades(data, base, rec)
        faltan = [p for u in us for p in [q['img'] for q in u['cuadros']] + [v['archivo'] for v in u['voces'] if v['archivo']]
                  if not os.path.exists(os.path.join(REPO, p))]
        out = dict(id=c['id'], nombre=c['nombre'], comp=c['comp'], render=c['render'],
                   origen=os.path.relpath(os.path.join(base, 'index.html'), REPO),
                   ancho=1920, alto=1080, fps=FPS, duracion=total, unidades=us,
                   duracion_original=total_orig, sacadas=sacadas, recortado=bool(rec))
        fin = finales(html, base)
        if fin:
            out['finales'] = fin
        if c['id'] == 'cap2':
            # El final A ya está en las unidades 50-51: se marca de dónde arranca.
            u49 = next(u for u in us if u['n'] == 49)
            out['finales']['corte_en'] = u49['sale']
        # subtítulos con tiempos audibles (entrada de la capa + sonido real del MP3)
        vs = []
        for u in us:
            for v in u['voces']:
                if not v['archivo']:
                    continue
                i0, i1 = bordes(os.path.join(REPO, v['archivo']))
                v['audible'] = [round(v['entra'] + i0, 3), round(v['entra'] + min(i1, v['dur']), 3)]
                vs.append(dict(texto=v['texto'], quien=v['quien'], ini=v['audible'][0], fin=v['audible'][1]))
        out['subtitulos'] = subtitulos_de(vs)
        os.makedirs(os.path.join(AQUI, 'render'), exist_ok=True)
        srt(out['subtitulos'], os.path.join(AQUI, 'render', c['render'] + '.srt'))
        if fin:
            e = out['finales']['entrada']
            i0, i1 = bordes(os.path.join(REPO, e['audio']))
            sub_e = subtitulos_de([dict(texto=e['texto'], quien=e['quien'], ini=e['audio_entra'] + i0, fin=e['audio_entra'] + i1)])
            e['subtitulos'] = sub_e
            for L in out['finales']['finales']:
                srt(sub_e, os.path.join(AQUI, 'render', f'cap3_final_{L}_con_entrada.srt'))
        dest = os.path.join(AQUI, 'datos', c['id'] + '.json')
        with open(dest, 'w', encoding='utf-8') as fh:
            json.dump(out, fh, ensure_ascii=False, indent=1)
        mm, ss = divmod(total, 60)
        print(f"✓ {os.path.relpath(dest, REPO)}: {len(us)} unidades, {total:.2f} s ({int(mm)}:{ss:05.2f}; antes {total_orig:.0f} s), "
              f"{len(out['subtitulos'])} subtítulos → render/{c['render']}.srt")
        for a in avisos:
            print('   · ' + a)
        for p in faltan:
            print('   ✗ falta ' + p)
        if faltan:
            sys.exit(1)


if __name__ == '__main__':
    main()
