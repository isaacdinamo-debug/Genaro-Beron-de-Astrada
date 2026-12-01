#!/usr/bin/env python3
"""
generar.py — genera con seed_audio (Higgsfield) los MP3 de las líneas nuevas de lineas.py.

    python3 animatic-ae/voces-v2/generar.py            genera los que faltan (6 en paralelo)
    python3 animatic-ae/voces-v2/generar.py --plan     sólo muestra qué generaría
    python3 animatic-ae/voces-v2/generar.py --rehacer v2_u09_3   rehace uno

Cada MP3 va a <storyboard>/audio/v2_uNN_k.mp3 (k = orden dentro de la unidad, contando las existentes)
y su respuesta cruda a <storyboard>/audio/raw/v2_uNN_k.json. Cuesta 0,5 créditos por línea.
"""
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

AQUI = os.path.dirname(os.path.abspath(__file__))
PROD = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, AQUI)
from lineas import VOCES, CAP1, CAP2  # noqa: E402

CAPS = {'cap1': ('storyboard-flashback', CAP1), 'cap2': ('storyboard-cap2-lapiz', CAP2)}


def nombre(n, k):
    return f'v2_u{n:02d}_{k}'


def plan():
    out = []
    for cap, (sb, lineas) in CAPS.items():
        cuenta = {}
        for (n, at, who, txt, ev) in lineas:
            cuenta[n] = cuenta.get(n, 0) + 1
            out.append(dict(cap=cap, sb=sb, n=n, at=at, who=who, txt=txt, ev=ev, id=nombre(n, cuenta[n])))
    return out


def generar(l):
    base = os.path.join(PROD, l['sb'], 'audio')
    mp3 = os.path.join(base, l['id'] + '.mp3')
    raw = os.path.join(base, 'raw', l['id'] + '.json')
    vid, rate = VOCES[l['who']]
    r = subprocess.run(['higgsfield', 'generate', 'create', 'seed_audio', '--prompt', l['txt'], '--voice_id', vid,
                        '--voice_type', 'preset', '--speech_rate', str(rate), '--format', 'mp3', '--sample_rate', '44100',
                        '--wait', '--json'], capture_output=True, text=True)
    if r.returncode:
        return f"✗ {l['cap']} {l['id']}: {r.stderr.strip()[:200]}"
    open(raw, 'w').write(r.stdout)
    d = json.loads(r.stdout)
    d = d[0] if isinstance(d, list) else d
    subprocess.run(['curl', '-sL', d['result_url'], '-o', mp3], check=True)
    return f"✓ {l['cap']} {l['id']} {l['who']}: {l['txt']}"


def main():
    P = plan()
    if '--plan' in sys.argv:
        for l in P:
            print(l['cap'], l['id'], l['at'], l['who'], l['txt'])
        print(len(P), 'líneas,', len(P) * 0.5, 'créditos')
        return
    if '--rehacer' in sys.argv:
        ids = set(sys.argv[sys.argv.index('--rehacer') + 1:])
        todo = [l for l in P if l['id'] in ids]
    else:
        todo = [l for l in P if not os.path.exists(os.path.join(PROD, l['sb'], 'audio', l['id'] + '.mp3'))]
    print(f'{len(todo)} por generar ({len(todo) * 0.5} créditos)')
    with ThreadPoolExecutor(6) as ex:
        for msg in ex.map(generar, todo):
            print(msg, flush=True)


if __name__ == '__main__':
    main()
