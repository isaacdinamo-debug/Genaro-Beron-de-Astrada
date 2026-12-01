#!/usr/bin/env python3
"""
recorte_mapa.py — arma animatic-ae/revision/recorte.html: el mapa de recorte de los dos capítulos.

    python3 animatic-ae/recorte_mapa.py

Lee recorte.json (el plan), datos/cap1.json y cap2.json (ya recortados, con `musica_edicion`).
"""
import html
import json
import os

AQUI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(AQUI, 'revision', 'recorte.html')
CLAVE = {
    'cap1': {2: 'Silva', 3: 'la caída', 4: 'el cielo', 5: 'raccord de los ojos', 7: 'muerte del padre',
             10: 'la carta de la madre', 12: 'el nicho', 13: 'la vela ante San Sebastián'},
    'cap2': {1: 'intercepción', 2: 'intercepción', 3: 'intercepción', 4: 'corte antes del lacre', 6: '«Meses antes»',
             8: 'el mercado', 10: 'la caja', 14: 'Leiva', 16: 'Leiva', 18: 'el pedido de la carta', 23: 'regreso a la intercepción',
             26: 'montaje paralelo', 36: 'soledad', 37: 'soledad', 38: 'soledad', 39: 'soledad', 40: 'soledad',
             41: 'soledad', 42: 'soledad', 46: 'la respuesta', 47: '1/12/1838', 50: 'final A', 51: 'final A'},
}


def mmss(t):
    return f'{int(t // 60)}:{t % 60:04.1f}'


def main():
    plan = json.load(open(os.path.join(AQUI, 'recorte.json'), encoding='utf-8'))
    secciones, resumen = [], []
    for cap, titulo in [('cap1', 'Capítulo 1 · El hijo de la viuda'), ('cap2', 'Capítulo 2 · Lo que se reclama (final A)')]:
        D = json.load(open(os.path.join(AQUI, 'datos', f'{cap}.json'), encoding='utf-8'))
        E = D.get('musica_edicion', {})
        M = D.get('musica', {})
        filas = []
        todas = sorted(D['unidades'] + D.get('sacadas', []), key=lambda u: u['n'])
        for u in todas:
            antes = u['dur_original']
            despues = 0 if u.get('sacada') else u['dur']
            pct = 100 * (antes - despues) / antes if antes else 0
            clave = CLAVE[cap].get(u['n'], '')
            voces = '' if u.get('sacada') else f"{len(u['voces'])}"
            motivo = plan[cap].get(str(u['n']), {}).get('por_que', '')
            der = E.get('deriva_por_unidad', {}).get(str(u['n']))
            filas.append(f"<tr class='{'sacada' if u.get('sacada') else ''}'><td>U{u['n']:02d}</td><td>{html.escape(u['tc'])}</td>"
                         f"<td class='n'>{antes:.1f}</td><td class='n'>{despues:.1f}</td><td class='n'>{pct:.0f} %</td>"
                         f"<td class='n'>{voces}</td><td>{('<b>' + html.escape(clave) + '</b> · ') if clave else ''}{html.escape(motivo)}</td>"
                         f"<td class='n'>{'' if der is None else f'{der:+.1f} s'}</td></tr>")
        cortes = []
        for c in E.get('cortes', []):
            cortes.append(f"<tr><td class='n'>{mmss(c['nuevo'])}</td><td class='n'>{mmss(c['desde'])} → {mmss(c['hasta'])}</td>"
                          f"<td class='n'>{c['salto']:.1f} s</td><td class='n'>{c['compases']}</td>"
                          f"<td>{'en silencio (no se oye)' if c['en_silencio'] else 'con música: final de frase, fundido cruzado de 1 s'}</td>"
                          f"<td class='n'>{c['deriva_antes']:+.1f} s</td></tr>")
        audibles = sum(1 for c in E.get('cortes', []) if not c['en_silencio'])
        resumen.append(f"<div class='stat'><h3>{html.escape(titulo)}</h3><p class='big'>{mmss(D['duracion_original'])} → <b>{mmss(D['duracion'])}</b></p>"
                       f"<p>Se recortan {D['duracion_original'] - D['duracion']:.0f} s ({100 * (1 - D['duracion'] / D['duracion_original']):.0f} %). "
                       f"{len(D.get('sacadas', []))} unidad sacada. Ninguna línea de voz se saca ni se corta.</p>"
                       f"<p>Música: {len(E.get('cortes', []))} cortes ({audibles} con música sonando, el resto en silencios), desfase máximo con la imagen "
                       f"{E.get('deriva_max', 0):.1f} s. Voces a {M.get('voz_db', 0):+.1f} dB (antes {M.get('voz_db', 0) - M.get('voz_subida_db', 0):+.1f} dB).</p></div>")
        secciones.append(f"""<section><h2>{html.escape(titulo)}</h2>
<table><thead><tr><th>Unidad</th><th>Escaleta</th><th>Antes (s)</th><th>Después (s)</th><th>Recorte</th><th>Voces</th><th>Qué se recorta y por qué</th><th>Desfase música</th></tr></thead>
<tbody>{''.join(filas)}</tbody></table>
<h3>Cortes de la música</h3>
<p class='nota'>Tiempo del montaje nuevo; tramo de la música original que se saca; frases enteras (compases de 4/4 a {E.get('tempo', 0):.0f} BPM).
«Desfase» es cuánto iba la música respecto de la imagen antes de ese corte (negativo: la música va atrasada).</p>
<table><thead><tr><th>En el montaje</th><th>Música original</th><th>Se saca</th><th>Compases</th><th>Cómo</th><th>Desfase antes</th></tr></thead>
<tbody>{''.join(cortes)}</tbody></table></section>""")
    page = f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Mapa de recorte</title>
<style>
:root{{--bg:#f7f5f0;--card:#fff;--ink:#1d1b18;--muted:#6b665e;--line:#e3ded4;--accent:#7a4b1e;--out:#b23a3a}}
@media (prefers-color-scheme: dark){{:root:not([data-theme="light"]){{--bg:#171614;--card:#211f1c;--ink:#ece7de;--muted:#a39d92;--line:#36322c;--accent:#d9a46a;--out:#e06a6a}}}}
*{{box-sizing:border-box}} body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}}
main{{max-width:1180px;margin:0 auto;padding:28px 16px 60px}} h1{{font-family:Georgia,serif;font-size:2rem;margin:0 0 4px}}
h2{{font-family:Georgia,serif;margin:36px 0 10px}} h3{{margin:22px 0 6px;font-size:1rem}}
.sub,.nota{{color:var(--muted)}} .stats{{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:12px;margin:16px 0}}
.stat{{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:14px 16px}} .stat h3{{margin:0}} .big{{font-size:1.5rem;margin:6px 0}}
.criterios{{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:6px 18px}}
table{{width:100%;border-collapse:collapse;background:var(--card);border:1px solid var(--line);border-radius:10px;overflow:hidden;font-size:.9rem}}
th,td{{padding:6px 8px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}} th{{font-size:.78rem;color:var(--muted);font-weight:600}}
td.n{{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}} tr.sacada td{{color:var(--out);text-decoration:line-through}}
tr.sacada td:nth-child(7){{text-decoration:none}} b{{color:var(--accent)}}
@media (max-width:700px){{table{{display:block;overflow-x:auto}}}}
</style></head><body><main>
<h1>Mapa de recorte</h1>
<p class="sub">Pedido del dueño (1/12/2026): los capítulos se sentían muy extensos. Este mapa se cerró antes de tocar el montaje y es el que aplican
<code>recorte_plan.py</code> → <code>recorte.json</code> → <code>extraer_datos.py</code>. Los storyboards HTML no cambian: siguen siendo el montaje completo.</p>
<div class="stats">{''.join(resumen)}</div>
<div class="criterios">
<h3>Criterios</h3>
<ul>
<li><b>Acortar antes que eliminar.</b> Casi todas las unidades pierden entre 20 y 40 %: sale el plano sostenido después de la última voz, las pausas largas entre líneas y las transiciones lentas. Solo se saca una unidad (la U35 del cap. 2).</li>
<li><b>Ninguna línea de voz se corta ni se pisa.</b> Las líneas se acercan entre sí en proporción, con al menos 0,35 s entre una y otra, y siempre terminan 0,7 s antes del final de la unidad. No se sacó ninguna línea.</li>
<li><b>Momentos clave</b> (en el color de acento): se acortan un poco, no desaparecen. La escena de la soledad conserva sus diálogos y sus silencios.</li>
<li><b>Escasez en el cap. 2:</b> queda la progresión cueros, monedas y fila de la U13, el contraste de los cueros (U34) y la fila en los insertos de la soledad. Sale la U35, que repetía la caja con una moneda y la fila.</li>
<li><b>Música:</b> la música del dueño está sincronizada con el montaje original. No se estira ni se corta de golpe. Se sacan <b>frases enteras</b> (2, 4 u 8 compases), de un final de frase a otro parecido en armonía y timbre, en puntos de poca energía, con fundidos cruzados de 1 s de igual potencia. Una programación dinámica elige el conjunto de cortes con menos cortes audibles y menos desfase con la imagen, y hace que la música termine donde termina el capítulo. Donde la música del dueño ya estaba en silencio, los cortes van ahí y no se oyen.</li>
<li><b>Voces:</b> suben 2,5 dB en el cap. 1 y 3,5 dB en el cap. 2 respecto del render anterior, y quedan unos 1,5 a 2 dB debajo de los picos de la música. Además, la música del cap. 2 se separó dos veces con Demucs y ya no quedan restos reconocibles de las voces viejas.</li>
</ul></div>
{''.join(secciones)}
</main></body></html>"""
    open(OUT, 'w', encoding='utf-8').write(page)
    print(f'✓ {os.path.relpath(OUT, os.path.dirname(AQUI))}')


if __name__ == '__main__':
    main()
