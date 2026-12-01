#!/usr/bin/env python3
"""
extraer_datos.py — saca de los storyboards HTML los datos del animatic.

    python3 animatic-ae/extraer_datos.py

Lee los <script> de:
  · storyboard-flashback/index.html     → animatic-ae/datos/cap1.json
  · storyboard-cap2-lapiz/index.html    → animatic-ae/datos/cap2.json (con los finales A, B y C)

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
    dict(id='cap2', carpeta='storyboard-cap2-lapiz', nombre='Cap 2 · Lo que se reclama',
         comp='Cap2 · Lo que se reclama (final A)', render='cap2_lo_que_se_reclama'),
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
    """«2 · Lo que se reclama» → kicker «Capítulo 2» + «Lo que se reclama» (como el storyboard)."""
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


def unidades(data, base):
    out, t = [], 0.0
    avisos = []
    for u in data:
        st = arranques(u)
        a = (st[-1] + dur_linea(u['voz'][-1]) + TAIL) if u['voz'] else 0
        D = max(u['dur'], a)
        ini, fin = snap(t), snap(t + D)
        if D > u['dur'] + 0.2:
            avisos.append(f"unidad {u['n']}: se estira de {u['dur']} s a {D:.2f} s por la voz")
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
                  sfx=[dict(tipo='tambor', entra=snap(fin - 1.4 + 0.5))] if u.get('drum') else [])
        out.append(un)
        t += D
    return out, snap(t), avisos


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


def main():
    os.makedirs(os.path.join(AQUI, 'datos'), exist_ok=True)
    for c in CAPS:
        base = os.path.join(REPO, c['carpeta'])
        html = open(os.path.join(base, 'index.html'), encoding='utf-8').read()
        data = grab(html, 'DATA')
        us, total, avisos = unidades(data, base)
        faltan = [p for u in us for p in [q['img'] for q in u['cuadros']] + [v['archivo'] for v in u['voces'] if v['archivo']]
                  if not os.path.exists(os.path.join(REPO, p))]
        out = dict(id=c['id'], nombre=c['nombre'], comp=c['comp'], render=c['render'],
                   origen=os.path.relpath(os.path.join(base, 'index.html'), REPO),
                   ancho=1920, alto=1080, fps=FPS, duracion=total, unidades=us)
        fin = finales(html, base)
        if fin:
            out['finales'] = fin
        if c['id'] == 'cap2':
            # El final A ya está en las unidades 50-51: se marca de dónde arranca.
            u49 = next(u for u in us if u['n'] == 49)
            out['finales']['corte_en'] = u49['sale']
        dest = os.path.join(AQUI, 'datos', c['id'] + '.json')
        with open(dest, 'w', encoding='utf-8') as fh:
            json.dump(out, fh, ensure_ascii=False, indent=1)
        mm, ss = divmod(total, 60)
        print(f"✓ {os.path.relpath(dest, REPO)}: {len(us)} unidades, {total:.2f} s ({int(mm)}:{ss:05.2f})")
        for a in avisos:
            print('   · ' + a)
        for p in faltan:
            print('   ✗ falta ' + p)
        if faltan:
            sys.exit(1)


if __name__ == '__main__':
    main()
