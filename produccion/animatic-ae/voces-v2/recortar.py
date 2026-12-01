#!/usr/bin/env python3
"""
recortar.py — seed_audio deja ~2 s de silencio al final de cada línea. Lo recorta a 0,3 s después
del último sonido (el silencio inicial queda como en las líneas existentes). El original se guarda en
<storyboard>/audio/raw/<id>_original.mp3 y no se vuelve a recortar lo ya recortado.

    python3 animatic-ae/voces-v2/recortar.py
"""
import os
import re
import shutil
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
PROD = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, AQUI)
from generar import plan  # noqa: E402

COLA = 0.3
# Líneas en unidades muy cortas: también se recorta el silencio inicial (a 0,1 s).
INICIO_CORTO = {('cap2', 'v2_u30_1'), ('cap2', 'v2_u35_1')}


def dur(p):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p],
                                capture_output=True, text=True).stdout)


for l in plan():
    mp3 = os.path.join(PROD, l['sb'], 'audio', l['id'] + '.mp3')
    orig = os.path.join(PROD, l['sb'], 'audio', 'raw', l['id'] + '_original.mp3')
    if not os.path.exists(orig):
        shutil.copyfile(mp3, orig)
    D = dur(orig)
    log = subprocess.run(['ffmpeg', '-i', orig, '-af', 'silencedetect=n=-45dB:d=0.15', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    starts = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', log)]
    ends = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', log)]
    fin = D
    if starts and (len(ends) < len(starts) or ends[-1] >= D - 0.05):
        fin = min(D, starts[-1] + COLA)
    ini = 0.0
    if (l['cap'], l['id']) in INICIO_CORTO and starts and starts[0] < 0.02 and ends:
        ini = max(0.0, ends[0] - 0.1)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{ini:.3f}', '-i', orig, '-t', f'{fin - ini:.3f}', '-c:a', 'libmp3lame', '-b:a', '192k',
                    '-ar', '44100', mp3], check=True)
    print(f"{l['cap']} {l['id']}: {D:.2f} → {dur(mp3):.2f} s")
