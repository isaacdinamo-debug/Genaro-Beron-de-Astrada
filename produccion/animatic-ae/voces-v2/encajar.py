#!/usr/bin/env python3
"""
encajar.py — mide los MP3 nuevos, comprueba que cada línea entra en su unidad sin estirarla y
actualiza los storyboards.

    python3 animatic-ae/voces-v2/encajar.py            sólo informa (encaje y % de voz)
    python3 animatic-ae/voces-v2/encajar.py --escribir  además agrega las líneas a los index.html

Reloj (el mismo del reproductor): las líneas de una unidad se dicen en orden, la primera a
LEAD = 0,5 s y las siguientes GAP = 0,35 s después de la anterior; una línea con `at` no entra antes
de ese segundo. La unidad no se estira si la última termina antes de dur − TAIL (0,7 s).
"""
import json
import os
import re
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
PROD = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, AQUI)
from generar import plan  # noqa: E402

LEAD, GAP, TAIL = 0.5, 0.35, 0.7
SB = {'cap1': 'storyboard-flashback', 'cap2': 'storyboard-cap2-lapiz'}


def dur(p):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p],
                                capture_output=True, text=True).stdout)


def grab(html):
    m = re.search(r'const DATA = (\[.*?\]);\n', html, re.S)
    return m, json.loads(m.group(1))


def pct(data):
    tot = sum(u['dur'] for u in data)
    voz = sum(v.get('dur', 0) for u in data for v in u['voz'])
    return voz, tot


def main():
    escribir = '--escribir' in sys.argv
    P = plan()
    problemas = 0
    for cap, sb in SB.items():
        path = os.path.join(PROD, sb, 'index.html')
        html = open(path, encoding='utf-8').read()
        m, data = grab(html)
        antes = pct([dict(u, voz=[v for v in u['voz'] if not v.get('v2')]) for u in data])
        byn = {u['n']: u for u in data}
        # quitar líneas v2 previas (para poder re-encajar) y agregar las de lineas.py
        for u in data:
            u['voz'] = [v for v in u['voz'] if not v.get('v2')]
        for l in [x for x in P if x['cap'] == cap]:
            f = f"audio/{l['id']}.mp3"
            d = round(dur(os.path.join(PROD, sb, f)), 6)
            byn[l['n']]['voz'].append({'who': l['who'].replace(' (en cama)', ''), 'txt': l['txt'], 'file': f, 'dur': d,
                                       'at': l['at'], 'v2': True, 'ev': l['ev']})
        for u in data:
            t, prev_end = LEAD, None
            for v in u['voz']:
                t = max(t, v.get('at', 0)) if prev_end is None else max(prev_end + GAP, v.get('at', 0))
                if v.get('v2') and v.get('at') is not None and t > v['at'] + 0.05:
                    print(f"  ⚠ {cap} U{u['n']:02d} «{v['txt'][:40]}» entra a {t:.2f} s en vez de {v['at']} s")
                v['_t'] = t
                prev_end = t + v['dur']
            if prev_end is not None and prev_end + TAIL > u['dur'] + 0.01:
                problemas += 1
                print(f"  ✗ {cap} U{u['n']:02d}: la voz termina a {prev_end:.2f} s y la unidad dura {u['dur']} s (se estiraría)")
            for v in u['voz']:
                v.pop('_t', None)
        despues = pct(data)
        print(f"{cap}: voz {antes[0]:.0f} s de {antes[1]} s ({100 * antes[0] / antes[1]:.1f} %) → "
              f"{despues[0]:.0f} s ({100 * despues[0] / despues[1]:.1f} %), "
              f"{sum(1 for u in data for v in u['voz'] if v.get('v2'))} líneas nuevas")
        if escribir:
            nuevo = html[:m.start(1)] + json.dumps(data, ensure_ascii=False) + html[m.end(1):]
            open(path, 'w', encoding='utf-8').write(nuevo)
            print(f'  · escrito {sb}/index.html')
    if problemas:
        sys.exit(1)


if __name__ == '__main__':
    main()
