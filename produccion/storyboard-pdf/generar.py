#!/usr/bin/env python3
"""Genera el PDF del storyboard de «La decisión de Genaro», capítulos 1 y 3
(la serie tiene cuatro; el 2 y el 4 están en desarrollo).

Lee (sin modificarlos):
  - animatic-ae/datos/cap1.json y cap2.json  -> unidades, tiempos, cuadros y voces
  - storyboard-flashback/index.html           -> evidencia de cada unidad y elenco del cap. 1
  - storyboard-cap2-lapiz/index.html          -> evidencia, elenco y finales del cap. 3
  - storyboard-cap2-lapiz/guion_cap2_v7.json  -> finales alternativos B y C

Arma storyboard.html en _build/ con las imágenes reducidas (JPG de 1400 px, calidad 80)
y lo imprime a PDF con Chrome sin interfaz.

Uso:  python3 produccion/storyboard-pdf/generar.py
"""
import datetime
import html
import json
import os
import re
import shutil
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
PROD = os.path.dirname(AQUI)
BUILD = os.path.join(AQUI, "_build")
IMGDIR = os.path.join(BUILD, "img")
SALIDA = os.path.join(AQUI, "Storyboard_La_decision_de_Genaro_caps1-3.pdf")
ENTREGABLES = os.path.join(PROD, "entregables")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

ANCHO_CUADRO = 1300
ANCHO_FICHA = 700
CALIDAD = 78

MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
         "septiembre", "octubre", "noviembre", "diciembre"]
EVN = {"doc": "documentado", "cit": "citado sin cotejar", "int": "interpretación",
       "rec": "recreación", "fic": "ficticio"}

# Nada en el PDF menciona herramientas de generación (decisión del dueño).
PROHIBIDO = re.compile(r"\bIA\b|GPT|Seedream|Higgsfield|Nano ?Banana|generad[oa]s? con|inteligencia artificial", re.I)


def esc(s):
    return html.escape(s or "", quote=True)


def limpiar(s):
    """Quita frases que mencionan herramientas de generación."""
    if not s:
        return ""
    partes = re.split(r"(?<=[.;])\s+", s)
    return " ".join(p for p in partes if not PROHIBIDO.search(p)).strip()


def leer_const(path, nombre):
    t = open(path, encoding="utf-8").read()
    m = re.search(r"^const %s = (.*?)\s*$" % nombre, t, re.M)
    if not m:
        raise SystemExit(f"No encontré const {nombre} en {path}")
    return json.loads(m.group(1).rstrip(";"))


def mmss(seg):
    seg = int(round(seg))
    return f"{seg // 60}:{seg % 60:02d}"


def fecha_hoy():
    h = datetime.date.today()
    return f"{h.day} de {MESES[h.month - 1]} de {h.year}"


# ---------- imágenes ----------
_cache = {}


def imagen(rel, ancho=ANCHO_CUADRO):
    """rel es relativo a produccion/ (p. ej. storyboard-flashback/img/u01a.jpg)."""
    if not rel:
        return None
    clave = (rel, ancho)
    if clave in _cache:
        return _cache[clave]
    src = os.path.join(PROD, rel)
    orig = os.path.join(os.path.dirname(src), "originales", os.path.basename(src))
    if os.path.exists(orig):
        src = orig
    if not os.path.exists(src):
        print("  FALTA imagen:", rel, file=sys.stderr)
        _cache[clave] = None
        return None
    nombre = rel.replace("/", "__")
    if ancho != ANCHO_CUADRO:
        nombre = f"w{ancho}__" + nombre
    nombre = os.path.splitext(nombre)[0] + ".jpg"
    dst = os.path.join(IMGDIR, nombre)
    if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src):
        subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", str(CALIDAD),
                        "--resampleWidth", str(ancho), src, "--out", dst],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    _cache[clave] = "img/" + nombre
    return _cache[clave]


# ---------- piezas HTML ----------
def chips(evs):
    if not evs:
        return ""
    tipos = list(dict.fromkeys(k for k, _ in evs))
    return "".join(f'<span class="ev ev-{esc(k)}">{esc(EVN.get(k, k))}</span>' for k in tipos)


def lista_ev(evs):
    evs = [(k, limpiar(t)) for k, t in (evs or []) if limpiar(t)]
    if not evs:
        return ""
    vistos, items = set(), []
    for k, t in evs:
        if (k, t) in vistos:
            continue
        vistos.add((k, t))
        items.append(f'<li><span class="ev ev-{esc(k)}">{esc(EVN.get(k, k))}</span> {esc(t)}</li>')
    return '<ul class="evlist">' + "".join(items) + "</ul>"


def cuadro_vacio(u):
    p = u.get("placa")
    if p:
        k = f'<div class="pk">{esc(p.get("kicker"))}</div>' if p.get("kicker") else ""
        b = f'<div class="pb">{esc(p.get("bajada"))}</div>' if p.get("bajada") else ""
        return f'<div class="cuadro placa">{k}<div class="pt">{esc(p.get("titulo"))}</div>{b}</div>'
    return '<div class="cuadro placa"><div class="pb">Negro</div></div>'


def bloque_cuadros(srcs, u=None):
    if not srcs:
        return f'<div class="cuadros n1">{cuadro_vacio(u or {})}</div>'
    n = min(len(srcs), 3)
    cs = "".join(f'<figure class="cuadro"><img src="{esc(s)}"><figcaption>{chr(97 + i)}</figcaption></figure>'
                 for i, s in enumerate(srcs))
    return f'<div class="cuadros n{n}">{cs}</div>'


def voces_html(voces):
    if not voces:
        return '<p class="sinvoz">Sin voces.</p>'
    out = []
    for v in voces:
        nueva = '<span class="nueva">nueva</span>' if v.get("nueva") else ""
        ev = ""
        evs = [(k, limpiar(t)) for k, t in (v.get("ev") or [])]
        if evs:
            ev = '<div class="vev">' + " ".join(
                f'<span class="ev ev-{esc(k)}">{esc(EVN.get(k, k))}</span> {esc(t)}' for k, t in evs) + "</div>"
        out.append(f'<div class="voz"><span class="quien">{esc(v["quien"])}</span>{nueva}'
                   f'<span class="vt">{mmss(v["entra"])}</span>'
                   f'<div class="txt">«{esc(v["texto"])}»</div>{ev}</div>')
    return "".join(out)


def unidad_html(u, sb, cap):
    srcs = [imagen(c["img"]) for c in u.get("cuadros", []) if c.get("img")]
    srcs = [s for s in srcs if s]
    if not srcs and not u.get("placa"):  # respaldo: imágenes del storyboard
        base = "storyboard-flashback" if cap == "cap1" else "storyboard-cap2-lapiz"
        srcs = [s for s in (imagen(f"{base}/{i}") for i in (sb.get("imgs") or [])) if s]
    tc = f'{mmss(u["entra"])}–{mmss(u["sale"])}'
    dur = u["sale"] - u["entra"]
    plano = limpiar(u.get("plano")) or limpiar(sb.get("plano"))
    accion = limpiar(u.get("accion")) or limpiar(sb.get("acc"))
    sonido = limpiar(u.get("sonido")) or limpiar(sb.get("son"))
    tr = limpiar(u.get("tr")) or limpiar(sb.get("tr"))
    ev = sb.get("ev") or []
    fecha = f'<span class="fecha">{esc(u["fecha"])}</span>' if u.get("fecha") else ""
    filas = []
    if plano:
        filas.append(f'<div class="f"><b>Plano</b> {esc(plano)}</div>')
    if accion:
        filas.append(f'<div class="f"><b>Acción</b> {esc(accion)}</div>')
    if sonido:
        filas.append(f'<div class="f"><b>Sonido</b> {esc(sonido)}</div>')
    if tr:
        filas.append(f'<div class="f"><b>Transición</b> {esc(tr)}</div>')
    n_img = max(1, len(srcs))
    lado = "lado" if n_img == 1 else "abajo"
    return f'''
<section class="unidad {lado}">
  <header class="uh"><span class="un">{u["n"]}</span><span class="tc">{tc}</span><span class="du">{dur:.0f} s</span>{fecha}<span class="ev-chips">{chips(ev)}</span></header>
  <div class="ucuerpo">
    {bloque_cuadros(srcs, u)}
    <div class="utexto">
      <div class="col">{"".join(filas)}{lista_ev(ev)}</div>
      <div class="col"><b class="lbl">Voces</b><div class="voces">{voces_html(u.get("voces"))}</div></div>
    </div>
  </div>
</section>'''


# ---------- capítulos ----------
def capitulo(cap, titulo, sb_path, nombre_corto):
    datos = json.load(open(os.path.join(PROD, "animatic-ae/datos", cap + ".json"), encoding="utf-8"))
    sb = {u["n"]: u for u in leer_const(os.path.join(PROD, sb_path), "DATA")}
    return datos, sb


def bloques(datos):
    """Agrupa unidades consecutivas por acto."""
    res = []
    for u in datos["unidades"]:
        if u.get("sacada"):
            continue
        a = u["acto"]
        if not res or res[-1]["acto"] != a:
            res.append({"acto": a, "unidades": []})
        res[-1]["unidades"].append(u)
    return res


def acto_corto(a):
    return a.split(" · ")[0] if a.startswith(("Prólogo", "Infancia")) else a


def seccion_capitulo(num, titulo, datos, sb, cap):
    out = [f'''
<section class="portadilla">
  <div class="kick">Capítulo {num}</div>
  <h1>{esc(titulo)}</h1>
  <div class="meta">Duración {mmss(datos["duracion"])} · {sum(1 for u in datos["unidades"] if not u.get("sacada"))} unidades</div>
  <ol class="indice">''']
    for b in bloques(datos):
        us = b["unidades"]
        out.append(f'<li><span>{esc(b["acto"])}</span><span>unidades {us[0]["n"]}–{us[-1]["n"]} · {mmss(us[0]["entra"])}–{mmss(us[-1]["sale"])}</span></li>')
    out.append("</ol>")
    sacadas = datos.get("sacadas") or []
    if sacadas:
        ns = ", ".join(str(s["n"]) for s in sacadas)
        out.append(f'<p class="nota">En el recorte se quitó {"la unidad" if len(sacadas) == 1 else "las unidades"} {ns}; '
                   "la numeración se conserva para que coincida con el storyboard.</p>")
    out.append("</section>")
    for b in bloques(datos):
        out.append(f'<div class="separador"><span>Capítulo {num} · {esc(titulo)}</span><h2>{esc(b["acto"])}</h2></div>')
        for u in b["unidades"]:
            out.append(unidad_html(u, sb.get(u["n"], {}), cap))
    return "".join(out)


def elenco(casts):
    out = ['<section class="pagina elenco"><h2 class="tit">Elenco</h2>'
           '<p class="intro">Fichas de personaje a lápiz que fijan la continuidad del storyboard. '
           'No son retratos históricos.</p>']
    for cap_titulo, cast, base in casts:
        out.append(f'<h3>{esc(cap_titulo)}</h3><div class="fichas">')
        for c in cast:
            src = imagen(f'{base}/{c["img"]}', ANCHO_FICHA)
            desc = limpiar(c.get("desc", ""))
            linea = re.split(r"(?<=\.)\s", desc)[0] if desc else ""
            prov = ' <span class="prov">provisional</span>' if c.get("prov") else ""
            img = f'<img src="{esc(src)}">' if src else '<div class="sinimg"></div>'
            out.append(f'<figure class="ficha">{img}<figcaption><b>{esc(c["name"])}</b>{prov}<br>{esc(linea)}</figcaption></figure>')
        out.append("</div>")
    out.append("</section>")
    return "".join(out)


def anexo(datos2, guion_v7, fin_sb):
    fins = datos2["finales"]["finales"]
    alt = guion_v7.get("finales_alternativos", {})
    ent = datos2["finales"].get("entrada", {})
    out = ['<div class="separador"><span>Anexo</span><h2>Finales alternativos del capítulo 3</h2></div>',
           '<section class="pagina anexo-intro"><p>El montaje del capítulo 3 usa el <b>final A, «Las lanzas en el horizonte»</b>. '
           'Los finales B y C quedan como alternativas: todos entran después de la unidad 49, '
           f'con Genaro diciendo «{esc(ent.get("texto", "Ahora le toca contestar").rstrip("."))}», y cierran con la placa «Capítulo 4 · Continuará».</p></section>']
    for k in ("B", "C"):
        f = fins[k]
        evs = (alt.get(k) or {}).get("ev") or (fin_sb.get(k) or {}).get("ev") or []
        imgs = [imagen(s["img"]) for s in f["secuencia"] if s.get("tipo") == "imagen"]
        imgs = [i for i in imgs if i]
        pasos = []
        for s in f["secuencia"]:
            if s["tipo"] == "imagen":
                pasos.append(f'cuadro {chr(97 + len([p for p in pasos if p.startswith("cuadro")]))} ({s["dur"]:g} s{", con empuje" if s.get("empuje") else ""})')
            elif s["tipo"] == "negro":
                pasos.append(f'negro ({s["dur"]:g} s{", sonido de la pluma" if s.get("sfx") == "pen" else ""})')
            elif s["tipo"] == "placa":
                pl = s.get("placa", {})
                pasos.append(f'placa «{pl.get("kicker", "")} · {pl.get("titulo", "").capitalize()}» ({s["dur"]:g} s)')
        out.append(f'''
<section class="unidad abajo final">
  <header class="uh"><span class="un">{k}</span><span class="tc">{esc(f["nombre"].split(" · ", 1)[-1])}</span><span class="du">{f["dur"]:g} s</span><span class="ev-chips">{chips(evs)}</span></header>
  <div class="ucuerpo">
    {bloque_cuadros(imgs)}
    <div class="utexto">
      <div class="col"><div class="f"><b>Descripción</b> {esc(limpiar(f["descripcion"]))}</div>
      <div class="f"><b>Secuencia</b> {esc(" → ".join(pasos))}</div>
      <div class="f"><b>Voces</b> Ninguna; sin narrador.</div></div>
      <div class="col">{lista_ev(evs)}</div>
    </div>
  </div>
</section>''')
    return "".join(out)


CSS = r"""
@page { size: A4 landscape; margin: 13mm 11mm 11mm 11mm;
  @top-left { content: "El héroe olvidado · La decisión de Genaro · Storyboard, capítulos 1 y 3"; font: 7.5pt 'Source Sans 3', sans-serif; color: #8a8580; }
  @top-right { content: "Versión del VERSION"; font: 7.5pt 'Source Sans 3', sans-serif; color: #8a8580; }
  @bottom-right { content: counter(page) " / " counter(pages); font: 7.5pt 'Source Sans 3', sans-serif; color: #6b6660; }
}
@page portada { @top-left { content: none } @top-right { content: none } @bottom-right { content: none } }
:root { --tinta:#1d1b19; --grafito:#4a4744; --gris:#8a8580; --linea:#d9d5cf; --papel:#fff; --suave:#f5f3ef; }
* { box-sizing: border-box; }
html, body { margin:0; background: var(--papel); color: var(--tinta); }
body { font-family: 'Source Sans 3', 'Helvetica Neue', sans-serif; font-size: 8.4pt; line-height: 1.32; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
h1, h2, h3, .serif { font-family: 'Cormorant Garamond', Georgia, serif; font-weight: 600; }
.portada { page: portada; height: 186mm; display: grid; grid-template-columns: 1.15fr 1fr; gap: 12mm; align-items: center; break-after: page; }
.portada img { width: 100%; border: 1px solid var(--linea); }
.portada .marca { font-family: 'Cormorant Garamond', serif; letter-spacing: .32em; text-transform: uppercase; font-size: 13pt; color: var(--grafito); }
.portada h1 { font-size: 40pt; line-height: 1; margin: 4mm 0 2mm; }
.portada .sub { font-family: 'Cormorant Garamond', serif; font-size: 17pt; color: var(--grafito); margin-bottom: 9mm; }
.portada table { border-collapse: collapse; width: 100%; font-size: 10pt; }
.portada td { padding: 2.2mm 0; border-top: 1px solid var(--linea); }
.portada td:last-child { text-align: right; font-variant-numeric: tabular-nums; }
.portada .ver { margin-top: 8mm; color: var(--gris); font-size: 9pt; }
.pagina { break-after: page; }
.tit { font-size: 24pt; margin: 0 0 3mm; }
h3 { font-size: 15pt; margin: 5mm 0 2mm; border-bottom: 1px solid var(--linea); padding-bottom: 1mm; }
.lectura { display: grid; grid-template-columns: 1fr 1fr; gap: 9mm; font-size: 9pt; }
.lectura p { margin: 0 0 2.4mm; }
.lectura dl { margin: 0; } .lectura dt { margin-top: 2mm; } .lectura dd { margin: .6mm 0 0 0; color: var(--grafito); }
.estructura li { margin-bottom: 1.4mm; }
.estructura ol { padding-left: 5mm; margin: 1mm 0 3mm; }
.muestra { border: 1px solid var(--linea); padding: 3mm; background: var(--suave); }
.muestra .uh { margin: 0; }
.ev { display: inline-block; font-size: 6.8pt; line-height: 1; padding: .7mm 1.4mm; border-radius: 1mm; border: .6pt solid var(--grafito); color: var(--tinta); white-space: nowrap; text-transform: lowercase; letter-spacing: .02em; }
.ev-doc { background: #1d1b19; color: #fff; border-color: #1d1b19; }
.ev-cit { background: #6b6660; color: #fff; border-color: #6b6660; }
.ev-int { background: #d6d2cc; }
.ev-rec { background: #fff; }
.ev-fic { background: #fff; border-style: dashed; }
.elenco .intro { color: var(--grafito); margin: 0 0 2mm; }
.fichas { display: grid; grid-template-columns: repeat(6, 1fr); gap: 3mm 4mm; }
.ficha { margin: 0; break-inside: avoid; }
.ficha img { width: 100%; aspect-ratio: 3/4; object-fit: cover; object-position: top; border: 1px solid var(--linea); display: block; }
.ficha figcaption { font-size: 7.2pt; margin-top: 1mm; color: var(--grafito); line-height: 1.25; }
.ficha figcaption b { color: var(--tinta); font-size: 7.8pt; }
.prov { font-size: 6.5pt; border: .6pt dashed var(--gris); padding: 0 1mm; }
.portadilla { break-before: page; break-after: page; height: 180mm; display: flex; flex-direction: column; justify-content: center; padding: 0 30mm; }
.portadilla .kick { letter-spacing: .3em; text-transform: uppercase; color: var(--gris); font-size: 10pt; }
.portadilla h1 { font-size: 42pt; margin: 2mm 0; }
.portadilla .meta { color: var(--grafito); font-size: 11pt; margin-bottom: 8mm; }
.indice { list-style: none; padding: 0; margin: 0; font-size: 10.5pt; }
.indice li { display: flex; justify-content: space-between; border-top: 1px solid var(--linea); padding: 2mm 0; }
.indice li span:last-child { color: var(--grafito); font-variant-numeric: tabular-nums; }
.nota { color: var(--gris); font-size: 8.5pt; margin-top: 5mm; }
.separador { break-before: page; border-bottom: 1.2pt solid var(--tinta); margin-bottom: 4mm; padding-bottom: 1mm; break-after: avoid; }
.separador span { color: var(--gris); font-size: 8pt; letter-spacing: .14em; text-transform: uppercase; }
.separador h2 { font-size: 20pt; margin: .5mm 0 0; }
.unidad { break-inside: avoid; border-top: .8pt solid var(--grafito); padding-top: 2mm; margin-bottom: 3mm; }
.separador + .unidad { border-top: none; padding-top: 0; }
.uh { display: flex; align-items: baseline; gap: 3mm; margin-bottom: 1.8mm; }
.un { font-family: 'Cormorant Garamond', serif; font-weight: 700; font-size: 19pt; line-height: .9; min-width: 9mm; }
.tc { font-variant-numeric: tabular-nums; font-weight: 600; font-size: 9.5pt; }
.du { color: var(--gris); }
.fecha { color: var(--grafito); font-style: italic; }
.ev-chips { margin-left: auto; display: flex; gap: 1mm; }
.ucuerpo { display: block; }
.unidad.lado .ucuerpo { display: grid; grid-template-columns: 138mm 1fr; gap: 5mm; }
.unidad.lado .utexto { display: block; }
.unidad.lado .utexto .col + .col { margin-top: 2mm; }
.unidad.abajo .utexto { display: grid; grid-template-columns: 1fr 2fr; gap: 6mm; margin-top: 2.2mm; }
.unidad.abajo .voces { column-count: 2; column-gap: 6mm; }
.voz { break-inside: avoid; }
.cuadros { display: grid; gap: 3mm; }
.cuadros.n1 { grid-template-columns: 1fr; }
.unidad.abajo .cuadros.n2 { grid-template-columns: 1fr 1fr; width: 100%; }
.unidad.abajo .cuadros.n3 { grid-template-columns: 1fr 1fr 1fr; }
.cuadro { margin: 0; position: relative; }
.cuadro img { width: 100%; aspect-ratio: 16/9; object-fit: cover; display: block; border: .6pt solid #bdb8b1; }
.cuadro figcaption { position: absolute; left: 1.2mm; top: 1mm; font-size: 7pt; background: rgba(255,255,255,.85); padding: 0 1mm; color: var(--grafito); }
.cuadro.placa { aspect-ratio: 16/9; background: #111; color: #eee; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; border: .6pt solid #111; }
.cuadro.placa .pk { font-size: 8pt; letter-spacing: .3em; text-transform: uppercase; color: #aaa; }
.cuadro.placa .pt { font-family: 'Cormorant Garamond', serif; font-size: 22pt; font-weight: 600; }
.cuadro.placa .pb { font-size: 9pt; color: #aaa; font-style: italic; }
.f { margin-bottom: 1.3mm; }
.f b, .lbl { font-size: 6.8pt; text-transform: uppercase; letter-spacing: .1em; color: var(--gris); margin-right: 1mm; font-weight: 600; }
.lbl { display: block; margin-bottom: .6mm; }
.voz { margin-bottom: 1.2mm; padding-left: 2mm; border-left: 1.2pt solid var(--linea); }
.quien { font-weight: 700; font-size: 7.6pt; letter-spacing: .04em; }
.nueva { font-size: 6.2pt; border: .6pt solid var(--gris); color: var(--grafito); padding: 0 .8mm; margin-left: 1.2mm; vertical-align: 1px; }
.vt { color: var(--gris); font-size: 7pt; margin-left: 1.5mm; font-variant-numeric: tabular-nums; }
.voz .txt { font-family: 'Cormorant Garamond', serif; font-size: 10.5pt; line-height: 1.15; font-weight: 500; }
.vev { font-size: 6.9pt; color: var(--gris); margin-top: .3mm; line-height: 1.25; }
.vev .ev { font-size: 6pt; padding: .4mm 1mm; }
.sinvoz { color: var(--gris); margin: 0; font-style: italic; }
.evlist { list-style: none; margin: 1.6mm 0 0; padding: 0; font-size: 7.1pt; color: var(--grafito); line-height: 1.25; }
.evlist li { margin-bottom: .7mm; }
.evlist .ev { font-size: 6pt; padding: .4mm 1mm; }
.anexo-intro { break-after: avoid; font-size: 9.5pt; }
"""


def pagina_lectura(datos1, datos2):
    def estructura(datos):
        return "".join(
            f'<li><b>{esc(b["acto"])}</b> — unidades {b["unidades"][0]["n"]} a {b["unidades"][-1]["n"]}, '
            f'{mmss(b["unidades"][0]["entra"])} a {mmss(b["unidades"][-1]["sale"])}</li>' for b in bloques(datos))
    muestra = ('<div class="muestra"><div class="uh"><span class="un">12</span><span class="tc">1:39–1:51</span>'
               '<span class="du">12 s</span><span class="fecha">fecha en pantalla</span>'
               '<span class="ev-chips"><span class="ev ev-cit">citado sin cotejar</span><span class="ev ev-rec">recreación</span></span></div>'
               '<p style="margin:1mm 0 0;color:#4a4744">Número de unidad · código de tiempo en el montaje · duración · '
               'fecha o lugar que aparece en pantalla · etiquetas de evidencia de la unidad.</p></div>')
    return f'''
<section class="pagina">
  <h2 class="tit">Cómo leer este storyboard</h2>
  <div class="lectura">
    <div>
      <p>Cada <b>unidad</b> es un momento del montaje con su número, su <b>código de tiempo</b> (minuto y segundo en que entra y sale en el capítulo ya recortado) y uno o más <b>cuadros a lápiz</b> (a, b, c) en el orden en que se ven.</p>
      {muestra}
      <p style="margin-top:3mm">Debajo o al costado de los cuadros: <b>Plano</b> (qué muestra la cámara), <b>Acción</b> (qué pasa), <b>Sonido</b> (ambiente y efectos), <b>Transición</b> (cómo se pasa a la unidad siguiente) y las <b>Voces</b>, cada una con quién habla, el segundo en que entra y su texto entre comillas. Las líneas marcadas <span class="nueva" style="margin:0">nueva</span> son las que se sumaron en la segunda ronda de voces.</p>
      <p>Cuando una unidad no tiene cuadro dibujado (placas de título, negros), se muestra un recuadro negro con el texto de la placa.</p>
      <h3 style="margin-top:4mm">Etiquetas de evidencia</h3>
      <dl>
        <dt><span class="ev ev-doc">documentado</span></dt><dd>Hecho respaldado por un documento citado en los tomos.</dd>
        <dt><span class="ev ev-cit">citado sin cotejar</span></dt><dd>Lo dicen los tomos, pero no se cotejó con la fuente original.</dd>
        <dt><span class="ev ev-int">interpretación</span></dt><dd>Lectura o anticipación nuestra a partir de los hechos; no lo afirman las fuentes.</dd>
        <dt><span class="ev ev-rec">recreación</span></dt><dd>Escena, gesto, lugar o diálogo puestos en escena para contar un hecho real.</dd>
        <dt><span class="ev ev-fic">ficticio</span></dt><dd>Personaje o elemento inventado, sin base en las fuentes.</dd>
      </dl>
      <p style="margin-top:2mm;color:#4a4744">Los dos tomos se tratan como obra narrativa, no como prueba histórica: cada etiqueta dice qué fuente sostiene el dato.</p>
    </div>
    <div class="estructura">
      <h3 style="margin-top:0">Capítulo 1 · El hijo de la viuda <span style="font-size:10pt;color:#8a8580">({mmss(datos1["duracion"])})</span></h3>
      <p>Abre en Pago Largo, en 1839, y salta a Genaro niño, «el hijo de la viuda»: la muerte del padre, las deudas y el pleito.</p>
      <ol>{estructura(datos1)}</ol>
      <h3>Capítulo 3 · Lo que se reclama <span style="font-size:10pt;color:#8a8580">({mmss(datos2["duracion"])}, con el final A)</span></h3>
      <p>Abre con la intercepción de la carta de Genaro en 1838; «Meses antes» cuenta la escasez de Corrientes y el pedido de esa carta; vuelve a la intercepción y sigue hasta el desenlace.</p>
      <ol>{estructura(datos2)}</ol>
      <p>Los finales alternativos B y C del capítulo 3 están en el anexo.</p>
    </div>
  </div>
</section>'''


def portada(datos1, datos2, img):
    return f'''
<section class="portada">
  <div><img src="{esc(img)}"></div>
  <div>
    <div class="marca">El héroe olvidado</div>
    <h1>La decisión de Genaro</h1>
    <div class="sub">Storyboard y guion · Capítulos 1 y 3</div>
    <table>
      <tr><td>Capítulo 1 · El hijo de la viuda</td><td>{mmss(datos1["duracion"])}</td></tr>
      <tr><td>Capítulo 3 · Lo que se reclama (final A)</td><td>{mmss(datos2["duracion"])}</td></tr>
      <tr><td>Anexo · Finales alternativos B y C</td><td>{datos2["finales"]["finales"]["B"]["dur"]:g} s · {datos2["finales"]["finales"]["C"]["dur"]:g} s</td></tr>
    </table>
    <div class="ver">Versión del {VERSION}</div>
  </div>
</section>'''


VERSION = fecha_hoy()


def main():
    os.makedirs(IMGDIR, exist_ok=True)
    d1, sb1 = capitulo("cap1", "", "storyboard-flashback/index.html", "")
    d2, sb2 = capitulo("cap2", "", "storyboard-cap2-lapiz/index.html", "")
    cast1 = leer_const(os.path.join(PROD, "storyboard-flashback/index.html"), "CAST")
    cast2 = leer_const(os.path.join(PROD, "storyboard-cap2-lapiz/index.html"), "CAST")
    fin_sb = leer_const(os.path.join(PROD, "storyboard-cap2-lapiz/index.html"), "FIN")
    guion_v7 = json.load(open(os.path.join(PROD, "storyboard-cap2-lapiz/guion_cap2_v7.json"), encoding="utf-8"))

    print("cap1:", mmss(d1["duracion"]), "recortado" if d1.get("recortado") else "sin recortar")
    print("cap2:", mmss(d2["duracion"]), "recortado" if d2.get("recortado") else "sin recortar")

    cuerpo = [
        portada(d1, d2, imagen("storyboard-flashback/img/u02a.jpg")),
        pagina_lectura(d1, d2),
        elenco([("Capítulo 1 · El hijo de la viuda", cast1, "storyboard-flashback"),
                ("Capítulo 3 · Lo que se reclama", cast2, "storyboard-cap2-lapiz")]),
        seccion_capitulo(1, "El hijo de la viuda", d1, sb1, "cap1"),
        seccion_capitulo(3, "Lo que se reclama", d2, sb2, "cap2"),
        anexo(d2, guion_v7, fin_sb),
    ]
    doc = f'''<!doctype html><html lang="es"><head><meta charset="utf-8">
<title>Storyboard · La decisión de Genaro · caps. 1 y 3</title>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600;700&family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">
<style>{CSS.replace("VERSION", VERSION)}</style></head><body>
{"".join(cuerpo)}
</body></html>'''
    # Control: nada de herramientas de generación ni pendientes.
    texto = re.sub(r"<[^>]+>", " ", re.sub(r"<style>.*?</style>", "", doc, flags=re.S))
    for pat in (PROHIBIDO, re.compile(r"\bTODO\b")):
        m = pat.search(texto)
        if m:
            raise SystemExit(f"El HTML contiene «{m.group(0)}»: …{texto[max(0, m.start() - 80):m.end() + 80]}…")

    htmlp = os.path.join(BUILD, "storyboard.html")
    open(htmlp, "w", encoding="utf-8").write(doc)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    "--run-all-compositor-stages-before-draw", "--virtual-time-budget=20000",
                    f"--print-to-pdf={SALIDA}", "file://" + htmlp],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    os.makedirs(ENTREGABLES, exist_ok=True)
    shutil.copy2(SALIDA, os.path.join(ENTREGABLES, os.path.basename(SALIDA)))
    mb = os.path.getsize(SALIDA) / 1e6
    print(f"PDF: {SALIDA} ({mb:.1f} MB)")


if __name__ == "__main__":
    main()
