#!/usr/bin/env python3
"""
pagina.py — arma animatic-ae/revision/voces-v2.html con cada línea nueva de la ronda de voces v2.

    python3 animatic-ae/voces-v2/pagina.py

Lee animatic-ae/datos/cap1.json y cap2.json (corré antes extraer_datos.py). Las decisiones del dueño
(Va / Cambiar / Sacar + nota) se guardan en el localStorage del navegador.
"""
import html
import json
import os

AQUI = os.path.dirname(os.path.abspath(__file__))
AE = os.path.dirname(AQUI)
PROD = os.path.dirname(AE)
OUT = os.path.join(AE, 'revision', 'voces-v2.html')
EVN = {'doc': 'documentado', 'cit': 'citado sin cotejar', 'int': 'interpretación', 'rec': 'recreación', 'fic': 'ficticio'}


def mmss(t):
    return f'{int(t // 60)}:{t % 60:04.1f}'


def main():
    caps, filas = [], []
    for cid in ['cap1', 'cap2']:
        D = json.load(open(os.path.join(AE, 'datos', f'{cid}.json'), encoding='utf-8'))
        voces = [v for u in D['unidades'] for v in u['voces']]
        viejas = sum(v['dur'] for v in voces if not v.get('nueva'))
        todas = sum(v['dur'] for v in voces)
        caps.append(dict(id=cid, nombre=D['nombre'], dur=D['duracion'], antes=viejas, despues=todas,
                         n_antes=sum(1 for v in voces if not v.get('nueva')), n_nuevas=sum(1 for v in voces if v.get('nueva'))))
        for u in D['unidades']:
            for k, v in enumerate(u['voces']):
                if not v.get('nueva'):
                    continue
                filas.append(dict(id=f"{cid}-{os.path.splitext(os.path.basename(v['archivo']))[0]}", cap=cid,
                                  capn='Cap. 1' if cid == 'cap1' else 'Cap. 2', n=u['n'], tc=u['tc'], t=mmss(v['entra']),
                                  quien=v['quien'], texto=v['texto'], audio='../../' + v['archivo'], dur=round(v['dur'], 1),
                                  ev=v.get('ev') or [], plano=u['plano'][:180] + ('…' if len(u['plano']) > 180 else '')))
    data = json.dumps(dict(caps=caps, filas=filas, evn=EVN), ensure_ascii=False)
    page = TEMPLATE.replace('__DATA__', data.replace('</', '<\\/'))
    open(OUT, 'w', encoding='utf-8').write(page)
    print(f'✓ {os.path.relpath(OUT, PROD)}: {len(filas)} líneas nuevas')


TEMPLATE = r'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Voces v2 · revisión</title>
<style>
:root{--bg:#f7f5f0;--card:#fff;--ink:#1d1b18;--muted:#6b665e;--line:#e3ded4;--accent:#7a4b1e;
--va:#2f7d4a;--cambiar:#b7791f;--sacar:#b23a3a;--doc:#2f6f9f;--cit:#6b5ca5;--int:#9a6a12;--rec:#5f7f3a;--fic:#a04a6a}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){--bg:#171614;--card:#211f1c;--ink:#ece7de;--muted:#a39d92;--line:#36322c;--accent:#d9a46a;
--va:#5fbf80;--cambiar:#e0a845;--sacar:#e06a6a;--doc:#7fb6e0;--cit:#a99be0;--int:#d9a947;--rec:#9cc36e;--fic:#e08aa8}}
:root[data-theme="dark"]{--bg:#171614;--card:#211f1c;--ink:#ece7de;--muted:#a39d92;--line:#36322c;--accent:#d9a46a;
--va:#5fbf80;--cambiar:#e0a845;--sacar:#e06a6a;--doc:#7fb6e0;--cit:#a99be0;--int:#d9a947;--rec:#9cc36e;--fic:#e08aa8}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}
header{padding:28px 16px 8px;max-width:1080px;margin:0 auto}
h1{font-family:"Cormorant Garamond",Georgia,serif;font-weight:600;font-size:2rem;margin:0 0 4px}
.sub{color:var(--muted);margin:0 0 18px}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px;margin-bottom:16px}
.stat{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:14px 16px}
.stat h2{font-size:.95rem;margin:0 0 8px}
.bar{position:relative;height:10px;border-radius:5px;background:var(--line);overflow:hidden;margin:6px 0}
.bar i{position:absolute;left:0;top:0;bottom:0;background:var(--muted)}
.bar b{position:absolute;left:0;top:0;bottom:0;background:var(--accent)}
.pct{display:flex;justify-content:space-between;font-size:.88rem;color:var(--muted)}
.pct strong{color:var(--ink);font-size:1.15rem}
.tools{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:8px 0 4px}
button,.seg label{font:inherit;cursor:pointer}
.btn{background:var(--card);border:1px solid var(--line);color:var(--ink);border-radius:8px;padding:6px 12px}
.btn.primary{background:var(--accent);border-color:var(--accent);color:var(--bg)}
.filtro{display:flex;gap:4px}
.filtro button{background:none;border:1px solid var(--line);color:var(--muted);border-radius:16px;padding:4px 12px}
.filtro button[aria-pressed="true"]{color:var(--ink);border-color:var(--ink)}
#cuenta{color:var(--muted);font-size:.9rem;margin-left:auto}
main{max-width:1080px;margin:0 auto;padding:8px 16px 60px}
.fila{background:var(--card);border:1px solid var(--line);border-left:4px solid var(--line);border-radius:10px;padding:12px 14px;margin:10px 0;
display:grid;grid-template-columns:auto 1fr;gap:4px 14px}
.fila.va{border-left-color:var(--va)}.fila.cambiar{border-left-color:var(--cambiar)}.fila.sacar{border-left-color:var(--sacar)}
.play{grid-row:span 3;width:42px;height:42px;border-radius:50%;border:1px solid var(--line);background:var(--bg);color:var(--ink);font-size:16px}
.play.on{background:var(--accent);color:var(--bg);border-color:var(--accent)}
.meta{font-size:.82rem;color:var(--muted);display:flex;flex-wrap:wrap;gap:4px 12px}
.meta b{color:var(--ink);font-weight:600;letter-spacing:.04em}
.txt{font-family:"Cormorant Garamond",Georgia,serif;font-size:1.25rem;line-height:1.35}
.plano{font-size:.82rem;color:var(--muted)}
.ev{display:flex;flex-direction:column;gap:2px;font-size:.84rem}
.ev span b{font-weight:600}
.dec{grid-column:1/-1;display:flex;flex-wrap:wrap;gap:8px;align-items:flex-start;margin-top:4px}
.seg{display:inline-flex;border:1px solid var(--line);border-radius:8px;overflow:hidden}
.seg button{background:none;border:0;border-right:1px solid var(--line);color:var(--muted);padding:6px 12px}
.seg button:last-child{border-right:0}
.seg button.on[data-v="va"]{background:var(--va);color:var(--bg)}
.seg button.on[data-v="cambiar"]{background:var(--cambiar);color:var(--bg)}
.seg button.on[data-v="sacar"]{background:var(--sacar);color:var(--bg)}
textarea{flex:1;min-width:220px;min-height:36px;font:inherit;font-size:.9rem;background:var(--bg);color:var(--ink);border:1px solid var(--line);border-radius:8px;padding:6px 8px;resize:vertical}
.toast{position:fixed;bottom:20px;left:50%;transform:translateX(-50%);background:var(--ink);color:var(--bg);padding:8px 16px;border-radius:8px;opacity:0;transition:opacity .3s;pointer-events:none}
.toast.on{opacity:1}
dialog{max-width:720px;width:calc(100% - 32px);background:var(--card);color:var(--ink);border:1px solid var(--line);border-radius:10px}
dialog textarea{width:100%;min-height:280px}
@media (max-width:560px){.fila{grid-template-columns:1fr}.play{grid-row:auto}}
</style>
</head>
<body>
<header>
  <h1>Voces v2 · revisión</h1>
  <p class="sub">Las líneas nuevas de los capítulos 1 y 2, con su audio y su evidencia. Marcá cada una y copiá tus cambios para pegarlos en el chat. Las marcas quedan guardadas en este navegador.</p>
  <div class="stats" id="stats"></div>
  <div class="tools">
    <div class="filtro" id="filtro">
      <button data-f="todas" aria-pressed="true">Todas</button>
      <button data-f="cap1" aria-pressed="false">Cap. 1</button>
      <button data-f="cap2" aria-pressed="false">Cap. 2</button>
      <button data-f="pend" aria-pressed="false">Sin marcar</button>
    </div>
    <button class="btn primary" id="copiar">Copiar mis cambios</button>
    <button class="btn" id="tema" title="Cambiar tema">◐</button>
    <span id="cuenta"></span>
  </div>
</header>
<main id="lista"></main>
<div class="toast" id="toast"></div>
<dialog id="dlg"><p>No se pudo copiar solo. Copiá este texto:</p><textarea id="dlgTxt" readonly></textarea><p><button class="btn" id="dlgCerrar">Cerrar</button></p></dialog>
<script>
const D = __DATA__;
const KEY = 'beron-voces-v2-revision';
const $ = s => document.querySelector(s);
const esc = s => String(s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
let ST = {};
try { ST = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) { ST = {}; }
const save = () => { try { localStorage.setItem(KEY, JSON.stringify(ST)); } catch (e) {} cuenta(); };
const fmt = s => Math.floor(s / 60) + ':' + String(Math.round(s % 60)).padStart(2, '0');
const DEC = {va: 'Va', cambiar: 'Cambiar', sacar: 'Sacar'};
let filtro = 'todas';

$('#stats').innerHTML = D.caps.map(c => {
  const a = 100 * c.antes / c.dur, d = 100 * c.despues / c.dur;
  return `<div class="stat"><h2>${esc(c.nombre)} · ${fmt(c.dur)}</h2>
    <div class="bar"><b style="width:${d.toFixed(1)}%"></b><i style="width:${a.toFixed(1)}%"></i></div>
    <div class="pct"><span>antes <strong>${a.toFixed(0)} %</strong> (${c.n_antes} líneas, ${Math.round(c.antes)} s)</span>
    <span>después <strong>${d.toFixed(0)} %</strong> (+${c.n_nuevas} líneas, ${Math.round(c.despues)} s)</span></div></div>`;
}).join('');

function render() {
  const fs = D.filas.filter(f => filtro === 'todas' || f.cap === filtro || (filtro === 'pend' && !(ST[f.id] && ST[f.id].d)));
  $('#lista').innerHTML = fs.map(f => {
    const s = ST[f.id] || {};
    return `<article class="fila ${s.d || ''}" data-id="${f.id}">
      <button class="play" data-a="${esc(f.audio)}" aria-label="Escuchar">▶</button>
      <div class="meta"><b>${esc(f.capn)} · unidad ${f.n}</b><span>${esc(f.t)} en el capítulo (${esc(f.tc)} en la escaleta)</span><span>${f.dur} s</span><b>${esc(f.quien)}</b></div>
      <div class="txt">${esc(f.texto)}</div>
      <div><div class="plano">Plano: ${esc(f.plano)}</div>
      <div class="ev">${f.ev.map(([t, n]) => `<span><b style="color:var(--${t})">${esc(D.evn[t] || t)}.</b> ${esc(n)}</span>`).join('')}</div></div>
      <div class="dec"><div class="seg">${Object.keys(DEC).map(k => `<button data-v="${k}" class="${s.d === k ? 'on' : ''}">${DEC[k]}</button>`).join('')}</div>
      <textarea placeholder="Nota (qué cambiar, otra frase…)">${esc(s.n || '')}</textarea></div></article>`;
  }).join('') || '<p class="sub">No hay líneas en este filtro.</p>';
  cuenta();
}
function cuenta() {
  const m = D.filas.filter(f => ST[f.id] && ST[f.id].d).length;
  $('#cuenta').textContent = `${m} de ${D.filas.length} marcadas`;
}
let audio = null, botón = null;
document.addEventListener('click', e => {
  const p = e.target.closest('.play');
  if (p) {
    if (audio) { audio.pause(); if (botón) { botón.classList.remove('on'); botón.textContent = '▶'; } }
    if (botón === p) { botón = null; audio = null; return; }
    audio = new Audio(p.dataset.a); botón = p; p.classList.add('on'); p.textContent = '❚❚';
    audio.onended = () => { p.classList.remove('on'); p.textContent = '▶'; botón = null; };
    audio.play().catch(() => toast('No se pudo reproducir el audio.'));
    return;
  }
  const b = e.target.closest('.seg button');
  if (b) {
    const id = b.closest('.fila').dataset.id; const s = ST[id] || (ST[id] = {});
    s.d = s.d === b.dataset.v ? '' : b.dataset.v; save();
    const fila = b.closest('.fila'); fila.className = 'fila ' + (s.d || '');
    fila.querySelectorAll('.seg button').forEach(x => x.classList.toggle('on', x.dataset.v === s.d));
    return;
  }
  const f = e.target.closest('#filtro button');
  if (f) { filtro = f.dataset.f; document.querySelectorAll('#filtro button').forEach(x => x.setAttribute('aria-pressed', x === f)); render(); }
});
document.addEventListener('input', e => {
  if (e.target.matches('.fila textarea')) { const id = e.target.closest('.fila').dataset.id; (ST[id] || (ST[id] = {})).n = e.target.value; save(); }
});
function resumen() {
  const out = ['Cambios a las voces v2 (caps. 1 y 2)', ''];
  let n = 0;
  for (const f of D.filas) {
    const s = ST[f.id]; if (!s || (!s.d && !(s.n || '').trim())) continue; n++;
    out.push(`■ ${f.capn}, unidad ${f.n} (${f.t}) · ${f.quien}: «${f.texto}»`);
    out.push('  ' + (s.d ? DEC[s.d].toUpperCase() : 'SIN MARCA') + ((s.n || '').trim() ? ' · ' + s.n.trim().replace(/\n/g, ' ') : ''));
  }
  if (!n) out.push('(Sin cambios todavía.)');
  const va = D.filas.filter(f => ST[f.id] && ST[f.id].d === 'va').length;
  out.push('', `${va} líneas marcadas «Va» de ${D.filas.length}.`);
  return out.join('\n');
}
function toast(m) { const t = $('#toast'); t.textContent = m; t.classList.add('on'); setTimeout(() => t.classList.remove('on'), 2200); }
$('#copiar').onclick = async () => {
  const txt = resumen();
  try { await navigator.clipboard.writeText(txt); toast('Copiado. Pegalo en el chat.'); }
  catch (e) { $('#dlgTxt').value = txt; $('#dlg').showModal(); $('#dlgTxt').select(); }
};
$('#dlgCerrar').onclick = () => $('#dlg').close();
$('#tema').onclick = () => {
  const r = document.documentElement;
  const dark = r.dataset.theme ? r.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches;
  r.dataset.theme = dark ? 'light' : 'dark';
  try { localStorage.setItem(KEY + '-tema', r.dataset.theme); } catch (e) {}
};
try { const t = localStorage.getItem(KEY + '-tema'); if (t) document.documentElement.dataset.theme = t; } catch (e) {}
render();
</script>
</body>
</html>
'''

if __name__ == '__main__':
    main()
