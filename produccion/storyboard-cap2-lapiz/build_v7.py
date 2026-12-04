import json, re, copy, sys, os
os.chdir('/Users/isaac/.orca/bots/genaro-bero-n-de-astrada/artifacts/storyboard-cap2-lapiz')
h = open('index.html').read()

def grab(name):
    m = re.search(r'const ' + name + r' = (.*?);\n', h, re.S)
    return m, json.loads(m.group(1))

mD, D = grab('DATA'); mE, DEC = grab('DEC'); mC, CAST = grab('CAST')
byn = {u['n']: u for u in D}
for u in D:
    u['new'] = False
    u.pop('mod', None)

CIT_ADUANA = "Tomo 2, cap. 2: Ferré explica que «todo, absolutamente todo, tiene que entrar y salir por la aduana de Buenos Aires. Él cobra los impuestos…»; cita sin cotejar."
CIT_CUEROS = "Tomo 2, cap. 2: el capitán Maidana dice que para llevar cuero correntino «tengo que ir a Buenos Aires, descargar allá, pagar los impuestos allá, y volver a cargar»; cita sin cotejar."
REC_SIS = "Se muestra el sistema, no un banquete: manos anónimas, sin Rosas y sin caricatura (Brújula creativa)."

# raccord flag (antes dependía de u.n===4)
byn[9]['raccord'] = True

# --- 1. moneda (después de la caja, n10)
byn[10]['tr'] = "Corte directo por el sonido de la moneda a la aduana de Buenos Aires."
moneda = dict(dur=5, act=byn[10]['act'], blk='M', new=True,
    plano="Contraste 1 · La moneda. Corte directo desde la caja vacía de Corrientes: en la aduana de Buenos Aires, sobre una mesa larga cubierta de pilas de monedas, bolsas y una balanza, varias manos anónimas de empleados apilan más monedas. Por la ventana, los mástiles del puerto.",
    acc="Las manos apilan monedas sin mirar. Nadie cuenta: sobra.",
    son="Sin narrador. El mismo tintineo de la última moneda de Corrientes, ahora multiplicado: decenas de monedas que se apilan, como un murmullo metálico.",
    tr="Corte seco de vuelta a Corrientes: la ventana de Genaro.",
    ev=[["rec", "Montaje de contraste inventado (ronda 6). " + REC_SIS], ["cit", CIT_ADUANA]],
    imgs=["img/v7_aduana.jpg"], voz=[])

# --- 3. la luz (después de la vela, n18)
byn[18]['tr'] = "Corte directo por el pabilo a Palermo."
byn[18]['son'] = "Pabilo que se apaga; un silencio corto."
luz = dict(dur=4, act=byn[18]['act'], blk='M', new=True,
    plano="Contraste 2 · La luz. Corte directo desde la vela que Genaro apaga: en Palermo, la misma noche, un escritorio de caoba vacío donde arde un candelabro de plata con muchas velas; detrás, otro candelabro, la chimenea, los libros y un sillón tallado sin nadie.",
    acc="Nadie está sentado. La luz sobra.",
    son="Sin narrador. El crepitar de muchas llamas a la vez, después del pabilo apagado.",
    tr="Corte a Leiva, que escribe a la luz de una sola vela.",
    ev=[["rec", "Contraste inventado (ronda 6): el candelabro de Palermo frente a la vela que Genaro apaga. " + REC_SIS], ["int", "Lectura visual de la desigualdad entre el puerto y la provincia; los tomos no describen este escritorio."]],
    imgs=["img/v7_candelabro.jpg"], voz=[])

# --- 2. los cueros (n32: se parte en dos)
u32 = byn[32]
cueros = dict(dur=6, act=u32['act'], blk=u32['blk'], new=True,
    plano="Contraste 3 · Los cueros. Los cueros correntinos desbordan la barraca y uno cae de la pila → corte directo al puerto de Buenos Aires: estibadores descalzos descargan cueros iguales de un barco; en primer plano, la mano anónima de un empleado de la aduana los cuenta con el índice, con un libro cerrado bajo el brazo.",
    acc="Es la misma mercadería: allá se cuenta y se cobra; acá se pudre.",
    son="Sin narrador. El golpe sordo del cuero que cae en Corrientes se repite en el muelle de Buenos Aires: fardos que caen uno tras otro, voces de estibadores.",
    tr="Corte seco de vuelta a la caja de Corrientes.",
    ev=[["cit", CIT_CUEROS], ["rec", "Montaje de contraste inventado (ronda 6): puerto, estibadores y la mano del empleado son recreación. " + REC_SIS]],
    imgs=["img/v4_e3a.jpg", "img/v7_cueros_ba.jpg"], w=[0.35, 0.65], voz=[])
u32['imgs'] = ["img/v4_e3b.jpg", "img/v4_e3c.jpg"]
u32['dur'] = 4
u32['plano'] = "Dos planos breves: en la caja queda una sola moneda; en la puerta esperan el soldado, la viuda y un peón."
u32['acc'] = "La caja está vacía. La fila es más larga."
u32['son'] = "Sin narrador. Una sola moneda, la fila en silencio."
u32['mod'] = True

# --- fixes Palermo
byn[23]['imgs'] = ["img/v4_i5a.jpg", "img/v7_palma.jpg"]; byn[23]['mod'] = True
byn[23]['plano'] = byn[23]['plano'].replace("sobre una mesa de caoba", "sobre una mesa de caoba iluminada por dos candelabros de muchas velas")
byn[25]['imgs'] = ["img/v7_salon_a.jpg", "img/v6_salon_b.jpg"]; byn[25]['mod'] = True
for n, t in [(23, "Ronda 6: el cuadro de la palma se rehízo con candelabros de muchas velas (antes había una sola)."),
             (25, "Ronda 6: el primer cuadro del salón se rehízo: la carta es una hoja suelta con el lacre roto, no un libro abierto.")]:
    byn[n]['ev'] = byn[n]['ev'] + [["rec", t]]

# --- soledad: insertos de la fila (no cambia ningún diálogo)
FILA_EV = ["rec", "Inserto de la fila (ronda 6): la decisión se ve empujada por la gente. Personajes compuestos. No cambia ningún diálogo."]
u = byn[33]; u['imgs'] = ["img/u19a.jpg", "img/v7_fila_puerta.jpg", "img/v3_s22b.jpg"]; u['w'] = [0.12, 0.2, 0.68]; u['mod'] = True
u['plano'] += " Inserto (ronda 6): mientras Ferré dice «Podemos esperar otra respuesta», corte a la fila en la puerta: el soldado sin paga, la viuda y el peón miran la puerta cerrada."
u['ev'] = u['ev'] + [FILA_EV]
u = byn[36]; u['imgs'] = ["img/u22a.jpg", "img/v7_fila_esquina.jpg", "img/v3_s25b.jpg"]; u['w'] = [0.15, 0.42, 0.43]; u['mod'] = True
u['plano'] += " Inserto (ronda 6): sobre la línea «Si callamos para protegernos, esto queda igual» se ve la fila, que ahora llega hasta la esquina."
u['ev'] = u['ev'] + [FILA_EV]

# --- recortes de transición
byn[41]['dur'] = 12; byn[41]['plano'] = byn[41]['plano'].replace("Dos clips de 8 s", "Dos clips de 6 s"); byn[41]['mod'] = True
u = byn[45]; u['dur'] = 10; u['mod'] = True
u['plano'] = "Dos clips: pliego cerrado en manos de un mensajero visto solo de espaldas; el mismo cabo del inicio se suelta del bolardo."
u['acc'] = "Las tres vueltas se sueltan y el nudo se libera. La barcaza queda libre junto al muelle."
u = byn[46]; u['final'] = False; u['mod'] = True
u['acc'] = "Oye cascos alejándose. Abre la mano: no queda lacre."
u['son'] = "Cascos que se pierden; voces lejanas del puerto y el agua."
u['tr'] = "Corte al río (final A). Los finales B y C, en la pestaña «Elegí el final»."

# --- final A en el animatic principal
finA = dict(dur=15, act="Final A · Las lanzas en el horizonte", blk='D', new=True, final=True, drum=True, push=True,
    plano="Final A. La barcaza, ya libre, se aleja del muelle hacia el río abierto; la cámara, a ras del agua, la deja ir y sigue el agua hasta la otra orilla, escondida en la bruma. En la bruma aparece, inmóvil y en silencio, una línea de jinetes con lanzas y banderolas que ocupa todo el horizonte.",
    acc="Nadie se mueve en la otra orilla. Corte a negro, un solo golpe de tambor.",
    son="Sin narrador y sin música. Agua y viento; el viento se corta al aparecer las lanzas. Negro: un solo golpe de tambor.",
    tr="Negro → «Capítulo 4 · Continuará».",
    ev=[["int", "Anticipación simbólica de la guerra, no un hecho de diciembre de 1838. Rima con el «anillo de hierro» de lanzas punzó que se cierra sobre Genaro en Pago Largo (tomo 2, cap. 7), el prólogo del capítulo 1."],
        ["rec", "Barcaza, río, bruma y línea de lanzas inventados; no se identifica a ningún ejército."]],
    imgs=["img/vA_rio.jpg", "img/vA_orilla.jpg", "img/vA_lanzas.jpg"], w=[0.3, 0.28, 0.42], voz=[])
old = byn[47]
plate = dict(title=True, dur=4, act="Final A · Las lanzas en el horizonte", blk='D', new=True, txt="4 · Continuará", voz=[],
    son="Silencio después del tambor.", ev=[["rec", "Placa tipográfica hecha en posproducción. Anuncia el capítulo 4, todavía sin título."]], imgs=[])

# --- armar secuencia
out = []
for u in D:
    if u['n'] == 47: continue
    if u['n'] == 32: out.append(cueros)
    out.append(u)
    if u['n'] == 10: out.append(moneda)
    if u['n'] == 18: out.append(luz)
    if u['n'] == 46: out += [finA, plate]

LEAD, GAP, TAIL = .5, .35, .7
def udur(u):
    a = LEAD
    for v in u['voz']: a += (v.get('dur') or max(1.5, len(v['txt']) / 13)) + GAP
    if u['voz']: a += TAIL - GAP
    return max(u['dur'], a if u['voz'] else 0)
fmt = lambda s: f"{int(s)//60}:{int(s)%60:02d}"
s = 0
for i, u in enumerate(out):
    u['n'] = i + 1
    d = udur(u); u['t'] = f"{fmt(s)}–{fmt(s+d)}"; s += d
    u.setdefault('son', ''); u.setdefault('tr', '')
TOT = s
print('TOTAL', TOT, fmt(TOT), 'unidades', len(out))
idx = {id(x): x['n'] for x in out}
nM, nL, nC, nA = moneda['n'], luz['n'], cueros['n'], finA['n']
nF33 = byn[33]['n']; nF36 = byn[36]['n']; nP = byn[23]['n']; nS = byn[25]['n']
print(nM, nL, nC, nA, nF33, nF36, nP, nS)

# --- finales alternativos
FIN = {
 "A": dict(name="A · Las lanzas en el horizonte", rec=True, len=19,
   desc="La barcaza se aleja hacia el río; la cámara sigue el agua hasta la otra orilla y en la bruma aparece, inmóvil y en silencio, una línea de lanzas con banderolas que ocupa todo el horizonte. Negro, un solo golpe de tambor y «Capítulo 4 · Continuará».",
   ev=finA['ev'],
   seq=[{"img":"img/vA_rio.jpg","d":5},{"img":"img/vA_orilla.jpg","d":4.5},{"img":"img/vA_lanzas.jpg","d":5.5,"push":1},{"black":1,"d":1.5,"sfx":"drum"},{"plate":"4 · Continuará","d":2.5}]),
 "B": dict(name="B · La respuesta que llega", len=18,
   desc="En Palermo, una mano sin rostro recibe el pliego de Corrientes, no lo abre, lo deja sobre una pila de pliegos cerrados y toma la pluma. Corte a negro con el sonido de la pluma y «Capítulo 4 · Continuará».",
   ev=[["rec", "Mano sin rostro, pila de pliegos, candelabros y pluma inventados; Rosas nunca muestra la cara."], ["int", "Sugiere que Buenos Aires ya tiene decidida su respuesta; los tomos no describen la recepción del pliego de la Legislatura."]],
   seq=[{"img":"img/vB_recibe.jpg","d":6},{"img":"img/vB_pila.jpg","d":7,"push":1},{"black":1,"d":2,"sfx":"pen"},{"plate":"4 · Continuará","d":3}]),
 "C": dict(name="C · La cinta", len=17,
   desc="En primer plano, Genaro saca del bolsillo de la levita una cinta clara (la del «Ejército Libertador» del tomo 2) y la anuda despacio alrededor de su sombrero. No se ve ningún texto. Corte a negro y «Capítulo 4 · Continuará».",
   ev=[["cit", "Tomo 2, cap. 5: una «Orden General» reemplaza la divisa punzó por cintas celestes y blancas con la inscripción «Ejército Libertador», que la tropa lleva en el sombrero; cita sin cotejar."],
       ["int", "Anticipación: en el relato del tomo la cinta aparece después, en la campaña; aquí es un gesto simbólico de diciembre de 1838."],
       ["rec", "Gesto, bolsillo y sombrero inventados. La cinta es lisa y clara: el lápiz no muestra el color ni el texto."]],
   seq=[{"img":"img/vC_cinta.jpg","d":6},{"img":"img/vC_nudo.jpg","d":7,"push":1},{"black":1,"d":1.5},{"plate":"4 · Continuará","d":2.5}]),
}
LEADIN = {"img": "img/u32a.jpg", "d": 3.6, "audio": "audio/u32_0.mp3", "sub": ["GENARO", "Ahora le toca contestar."]}

# --- DEC
DEC = [
 {"q":"Desigualdad (ronda 6)","a":f"Tres contrastes de corte directo y sin narrador que crecen: la moneda ({nM}), la luz ({nL}) y los cueros ({nC})","why":"Se muestra el sistema, no un banquete; Rosas no aparece. Cueros: tomo 2, cap. 2 (cit)."},
 {"q":"Lo forzado de la decisión (ronda 6)","a":f"Insertos de la fila dentro de la escena de la soledad ({nF33} y {nF36}); la fila llega hasta la esquina","why":"No cambió ningún diálogo."},
 {"q":"Final del capítulo (ronda 6)","a":"A · Las lanzas en el horizonte (recomendado) en el animatic principal; B y C para comparar en «Elegí el final»","why":"Elegilo en esa pestaña: queda guardado y sale en «Copiar mis cambios»."},
] + DEC
for c in CAST:
    if c['name'].startswith('Genaro'): c['units'] = "la mayoría del capítulo; final C (la cinta)"

# --- guion v7 json
def tojson(u):
    o = {"n": u['n'], "t": u['t']}
    if u.get('title'): o.update(title=True, txt=u['txt'])
    else: o.update(plano=u['plano'], acc=u['acc'], voz=[[v['who'], v['txt']] for v in u['voz']], son=u['son'], tr=u['tr'], imgs=u['imgs'])
    o['ev'] = u['ev']
    if u.get('new'): o['nuevo_r6'] = True
    if u.get('mod'): o['cambia_r6'] = True
    return o
G = {"version": "guion v7 · ronda 6 · capítulo 3 «Lo que se reclama» (versión en flashback)",
     "duracion_con_final_A": fmt(TOT), "unidades": [tojson(u) for u in out],
     "finales_alternativos": {k: {"nombre": f['name'], "duracion_s": f['len'], "descripcion": f['desc'], "ev": f['ev'],
         "cuadros": [x.get('img') or ('negro' if x.get('black') else 'placa: ' + x.get('plate', '')) for x in f['seq']],
         "entrada": "Sigue a «Ahora le toca contestar» (unidad %d)." % byn[46]['n'], "narrador": "ninguno"} for k, f in FIN.items()}}
json.dump(G, open('guion_cap2_v7.json', 'w'), ensure_ascii=False, indent=1)

# --- HTML
H = h
H = H[:mD.start(1)] + json.dumps(out, ensure_ascii=False) + H[mD.end(1):]
for name, val in [('DEC', DEC), ('CAST', CAST)]:
    m = re.search(r'const ' + name + r' = (.*?);\n', H, re.S)
    H = H[:m.start(1)] + json.dumps(val, ensure_ascii=False) + H[m.end(1):]
H = H.replace("const EVN =", "const FIN = " + json.dumps(FIN, ensure_ascii=False) + ";\nconst LEADIN = " + json.dumps(LEADIN, ensure_ascii=False) + ";\nconst EVN =", 1)
H = H.replace("const KEY='storyboard-flashback-cap2-beron-v6';", "const KEY='storyboard-flashback-cap2-beron-v7';")
H = H.replace("guion v6 · Rosas de espaldas · 47 unidades · 8:54", f"guion v7 · ronda 6 · desigualdad y final · {len(out)} unidades · {fmt(TOT)} con el final A")
H = H.replace("momento <b id=\"uNow\">1</b>/47", f"momento <b id=\"uNow\">1</b>/{len(out)}")
H = H.replace('<button role="tab" data-v="cast" aria-selected="false">Fichas</button>',
  '<button role="tab" data-v="fin" aria-selected="false">Elegí el final</button>\n    <button role="tab" data-v="cast" aria-selected="false">Fichas</button>')

blk = lambda a, b: f"{a} a {b}"
nAp_end = 5; nMA = 6
nRegI = [u['n'] for u in out if u['blk'] == 'R']; nDes = [u['n'] for u in out if u['blk'] == 'D']; nMes = [u['n'] for u in out if u['blk'] == 'M']
notice = f'''<section class="notice" style="margin-top:20px;border-left-color:var(--accent)"><span class="prov2">RONDA 6 · LA DESIGUALDAD Y EL FINAL</span> <b>Qué cambió en esta ronda</b>
<ul class="decs" style="grid-template-columns:repeat(auto-fill,minmax(300px,1fr))">
<li><b>1 · La desigualdad: tres contrastes que crecen</b>Corte directo, sin narrador, con el sonido como puente. <b>{nM} · La moneda</b>: la última moneda cae en la caja → manos anónimas apilan monedas en la aduana de Buenos Aires. <b>{nL} · La luz</b>: Genaro apaga una vela → un candelabro de muchas velas arde en un escritorio vacío de Palermo. <b>{nC} · Los cueros</b>: los cueros que no salen → cueros descargados en el puerto de Buenos Aires, que cuenta la mano de un empleado de la aduana (cit del tomo 2, cap. 2; el montaje es rec). Se ve el sistema, nunca un banquete ni a Rosas.</li>
<li><b>2 · Lo forzado de la decisión</b>En la escena de la soledad no cambió ningún diálogo. <b>{nF33}</b>: con «Podemos esperar otra respuesta» se corta a la fila: el soldado sin paga, la viuda y el peón miran la puerta cerrada. <b>{nF36}</b>: sobre «Si callamos para protegernos, esto queda igual» se ve la fila, que ya llega hasta la esquina.</li>
<li><b>3 · El final: tres alternativas</b>El animatic principal termina con <b>A · Las lanzas en el horizonte</b> (unidades {nA} y {nA+1}, rotulado int). En la pestaña <a href="#" data-goview="fin">Elegí el final</a> están A, B (la respuesta que llega) y C (la cinta), cada uno con su mini animatic. Elegí uno y queda guardado. Ninguno lleva narrador.</li>
<li><b>Arreglos y recortes</b>{nP} · la palma: ahora hay candelabros de muchas velas. {nS} · el salón: la carta es una hoja suelta, no un libro. Para no pasar de 9:15 se recortaron transiciones: la sala de la Legislatura (de 16 a 12 s), el cabo que se suelta (de 16 a 10 s) y la placa final (de 8 a 4 s). La soledad no se tocó.</li>
</ul>
<ul class="blklegend">
<li style="border-color:#c0392b"><b>1 · Apertura</b> (1 a 5). Placa «1838» y la intercepción sin narrador; el título.</li>
<li style="border-color:#2f6690"><b>2 · Meses antes</b> ({blk(nMA, nMes[-1])}). La soga, el mercado, la caja → <b>la moneda</b>, Leiva, la vela → <b>la luz</b>, la carta sellada y el chasque.</li>
<li style="border-color:#a87412"><b>3 · Regreso</b> ({blk(nRegI[0], nRegI[-1])}). La cadena de manos, Palermo, la nota oficial y la segunda vuelta.</li>
<li style="border-color:#3d7a4f"><b>4 · Desenlace</b> ({blk(nDes[0], nDes[-1])}). Cullen, <b>los cueros</b>, la soledad con la fila, la Legislatura, el nudo y el <b>final A</b>.</li></ul>
Duración con el final A: <b>{fmt(TOT)}</b> (tope: 9:15). Hay 15 cuadros nuevos y ningún audio nuevo. Ningún cuadro muestra la cara de Rosas. No se tocó la bandera con sol ni el color. Guion: <a href="guion_cap2_v7.json">guion_cap2_v7.json</a>. Ronda anterior: <a href="index.html">index.html (guion v6)</a>.</section>
<details class="notice" style="margin-top:12px"><summary>Ronda 5 (anterior)</summary><div>'''
old_open = '<section class="notice" style="margin-top:20px;border-left-color:var(--accent)">'
assert H.count(old_open) == 1
H = H.replace(old_open, notice, 1)
old_close = 'y <a href="index-v1.html">ronda 1</a>.</section>'
assert H.count(old_close) == 1
H = H.replace(old_close, 'y <a href="index-v1.html">ronda 1</a>.</div></details>', 1)
H = H.replace("(la estructura actual dura 8:44)", f"(la estructura actual dura {fmt(TOT)})")

# finales view
finview = '''<section class="view" id="v-fin">
  <div class="notice">Tres finales para después de «Ahora le toca contestar». Cada mini animatic arranca con esa línea de Genaro (3,6 s) y sigue con el final (de 17 a 19 s). Los tres son recreación y van rotulados; ninguno lleva narrador. El tambor y la pluma son sonidos de prueba que hace el navegador. <b>El animatic principal usa el final A.</b></div>
  <div class="fins" id="fins"></div>
</section>
'''
H = H.replace('<section class="view" id="v-cast">', finview + '<section class="view" id="v-cast">', 1)
css = '''
/* ---------- finales ---------- */
.fins{display:grid;grid-template-columns:repeat(auto-fill,minmax(380px,1fr));gap:22px}
.fin{background:var(--paper);border:1px solid var(--line);border-radius:10px;overflow:hidden;box-shadow:var(--shadow);display:flex;flex-direction:column}
.fin.chosen{border:2px solid var(--accent)}
.fin .mst{position:relative;aspect-ratio:16/9;background:#fff;overflow:hidden}
.fin .mst img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transition:opacity .7s ease,transform 6s linear;transform-origin:50% 55%}
.fin .mst img.show{opacity:1}
.fin .mst .mblk{position:absolute;inset:0;background:#000;opacity:0;transition:opacity .5s}
.fin .mst .mplate{position:absolute;inset:0;display:none;place-items:center;background:#000;color:#efe4cf;font-family:"Cormorant Garamond",Georgia,serif;font-size:clamp(1.2rem,2.4vw,2rem);letter-spacing:.14em;text-align:center}
.fin .mst .mplate small{display:block;font-size:.5em;letter-spacing:.3em;color:#b9a582;margin-bottom:.8em}
.fin .mst .msub{position:absolute;left:50%;bottom:6%;transform:translateX(-50%);color:#fff;text-shadow:0 1px 3px #000,0 0 12px rgba(0,0,0,.8);text-align:center;font-size:1rem}
.fin .mst .msub b{display:block;font-size:.7em;letter-spacing:.12em;color:#e9d2a6}
.fin .mst .mt{position:absolute;top:10px;right:10px;background:rgba(0,0,0,.55);color:#f1e6d2;font-size:.75rem;padding:2px 9px;border-radius:20px}
.fin .body{padding:12px 16px 16px;display:flex;flex-direction:column;gap:6px;flex:1}
.fin h3{font-size:1.45rem}
.fin .rec{display:inline-block;background:var(--accent);color:#fff;font-size:.7rem;letter-spacing:.08em;padding:1px 7px;border-radius:4px;margin-left:6px;vertical-align:middle;font-family:"Source Sans 3",sans-serif}
.fin .thumbs{display:flex;gap:4px}.fin .thumbs img{width:25%;aspect-ratio:16/9;object-fit:cover;border-radius:4px;cursor:zoom-in}
.fin .row{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-top:auto;padding-top:8px}
.fin label.pick{display:flex;gap:6px;align-items:center;cursor:pointer;font-weight:600}
.fin label.pick input{accent-color:var(--accent);width:18px;height:18px}
@media (max-width:600px){.fins{grid-template-columns:1fr}}
'''
H = H.replace('</style>', css + '</style>', 1)

js_fin = r'''
/* ---------- finales ---------- */
let ACX=null; function acx(){try{ACX=ACX||new (window.AudioContext||window.webkitAudioContext)(); if(ACX.state==='suspended') ACX.resume()}catch(e){} return ACX}
function sfx(kind){const c=acx(); if(!c) return; const t=c.currentTime;
  if(kind==='drum'){const o=c.createOscillator(),g=c.createGain(); o.type='sine'; o.frequency.setValueAtTime(95,t); o.frequency.exponentialRampToValueAtTime(42,t+.5); g.gain.setValueAtTime(.0001,t); g.gain.exponentialRampToValueAtTime(.9,t+.01); g.gain.exponentialRampToValueAtTime(.0001,t+1.6); o.connect(g).connect(c.destination); o.start(t); o.stop(t+1.7);
    const n=c.createBufferSource(),b=c.createBuffer(1,c.sampleRate*.25,c.sampleRate),d=b.getChannelData(0); for(let i=0;i<d.length;i++) d[i]=(Math.random()*2-1)*Math.pow(1-i/d.length,4); n.buffer=b; const f=c.createBiquadFilter(); f.type='lowpass'; f.frequency.value=700; const g2=c.createGain(); g2.gain.value=.35; n.connect(f).connect(g2).connect(c.destination); n.start(t)}
  if(kind==='pen'){for(let k=0;k<7;k++){const s=t+k*.17+Math.random()*.05; const n=c.createBufferSource(),len=.09+Math.random()*.08,b=c.createBuffer(1,c.sampleRate*len,c.sampleRate),d=b.getChannelData(0); for(let i=0;i<d.length;i++) d[i]=(Math.random()*2-1)*Math.sin(Math.PI*i/d.length); n.buffer=b; const f=c.createBiquadFilter(); f.type='bandpass'; f.frequency.value=3200+Math.random()*1500; f.Q.value=1.2; const g=c.createGain(); g.gain.value=.5; n.connect(f).connect(g).connect(c.destination); n.start(s)}}
}
function finCard(k){const f=FIN[k]; const imgs=f.seq.filter(x=>x.img).map(x=>x.img);
  return `<article class="fin" data-k="${k}"><div class="mst"><img alt=""><img alt=""><div class="mblk"></div><div class="mplate"></div><div class="msub"></div><div class="mt">${f.len} s + entrada</div></div>
  <div class="body"><h3>${esc(f.name)}${f.rec?'<span class="rec">RECOMENDADO · EN EL ANIMATIC</span>':''}</h3><p>${esc(f.desc)}</p>
  <div class="thumbs">${imgs.map(s=>`<img src="${s}" alt="">`).join('')}</div>${evHTML(f.ev,true)}
  <div class="row"><button class="btn primary mplay">▶ Ver este final</button><label class="pick"><input type="radio" name="finpick" value="${k}"> Elijo este final</label></div></div></article>`}
function finPicked(){try{return localStorage.getItem(KEY+'-final')||''}catch(e){return ''}}
function renderFins(){const el=$('#fins'); if(el.dataset.done) return; el.dataset.done=1; el.innerHTML=Object.keys(FIN).map(finCard).join('');
  const p=finPicked(); el.querySelectorAll('input[name=finpick]').forEach(r=>{r.checked=r.value===p}); el.querySelectorAll('.fin').forEach(a=>a.classList.toggle('chosen',a.dataset.k===p));
  el.querySelectorAll('.fin').forEach(a=>{const k=a.dataset.k; const st=a.querySelector('.mst'); const ims=st.querySelectorAll('img'); ims[0].src=LEADIN.img; ims[0].classList.add('show')})}
let MINI={tm:[],aud:null};
function stopMini(){MINI.tm.forEach(clearTimeout); MINI.tm=[]; if(MINI.aud){MINI.aud.pause()} MINI.aud=null}
function playMini(card){stopMini(); if(playing) pause(); acx(); const k=card.dataset.k, f=FIN[k], st=card.querySelector('.mst'); const ims=[...st.querySelectorAll('img')], blk=st.querySelector('.mblk'), pl=st.querySelector('.mplate'), sub=st.querySelector('.msub'), mt=st.querySelector('.mt');
  const seq=[LEADIN].concat(f.seq); let t=0, front=0;
  const reset=()=>{blk.style.opacity=0; pl.style.display='none'; sub.innerHTML=''; ims.forEach(i=>{i.style.transition='none'; i.style.transform='scale(1)'; i.classList.remove('show')})};
  reset(); const T=seq.reduce((a,x)=>a+x.d,0);
  seq.forEach((x,ix)=>{MINI.tm.push(setTimeout(()=>{
    mt.textContent=(ix===0?'entrada · ':'')+'cuadro '+(ix+1)+' de '+seq.length;
    if(x.img){blk.style.opacity=0; pl.style.display='none'; front=1-front; const a=ims[front],b=ims[1-front]; a.style.transition='none'; a.style.transform='scale(1)'; a.src=x.img; void a.offsetWidth; a.style.transition=''; a.classList.add('show'); b.classList.remove('show'); if(x.push){a.style.transitionDuration='.7s,'+x.d+'s'; a.style.transform='scale(1.12)'}
      sub.innerHTML=x.sub&&$('#optSubs').checked?`<b>${esc(x.sub[0])}</b>${esc(x.sub[1])}`:'';
      if(x.audio){const au=new Audio(x.audio); MINI.aud=au; setTimeout(()=>au.play().catch(()=>speak(x.sub[1])),400)}}
    else if(x.black){sub.innerHTML=''; blk.style.opacity=1; if(x.sfx) setTimeout(()=>sfx(x.sfx),x.sfx==='drum'?500:150)}
    else if(x.plate){const p=x.plate.split(' · '); pl.innerHTML=`<div><small>Capítulo ${esc(p[0])}</small>${esc(p.slice(1).join(' · '))}</div>`; pl.style.display='grid'}
  },t*1000)); t+=x.d});
  MINI.tm.push(setTimeout(()=>{mt.textContent='fin · '+f.len+' s + entrada'},T*1000));
}
document.addEventListener('click',e=>{const b=e.target.closest('.mplay'); if(b){playMini(b.closest('.fin')); return}
  const g=e.target.closest('[data-goview]'); if(g){e.preventDefault(); switchView(g.dataset.goview); return}
  const ti=e.target.closest('.fin .thumbs img'); if(ti){$('#lbImg').src=ti.src; $('#lb').classList.add('on')}});
document.addEventListener('change',e=>{const r=e.target; if(r.name==='finpick'){try{localStorage.setItem(KEY+'-final',r.value)}catch(x){} document.querySelectorAll('.fin').forEach(a=>a.classList.toggle('chosen',a.dataset.k===r.value)); updateCount(); toast('Final '+r.value+' elegido. Queda guardado.')}});
'''
assert H.count("/* ---------- cast ---------- */\n$('#cast')")==1
H = H.replace("/* ---------- cast ---------- */\n$('#cast')", js_fin + "\n/* ---------- cast ---------- */\n$('#cast')", 1)

# player tweaks: weights, raccord flag, drum
old_w = "const w=(u.n===4&&N===3)?[0.25,0.375,0.375]:Array(N).fill(1/N);"
assert old_w in H
H = H.replace(old_w, "const w=u.w||(u.raccord&&N===3?[0.25,0.375,0.375]:Array(N).fill(1/N));")
H = H.replace("$('#clipTag').textContent=(u.n===4&&ix===0)?'raccord desde el cap. 1 (recreación de montaje)':'clip '+(u.n===4?ix:ix+1)+' de '+(u.n===4?N-1:N)}",
              "$('#clipTag').textContent=(u.raccord&&ix===0)?'raccord desde el cap. 1 (recreación de montaje)':'clip '+(u.raccord?ix:ix+1)+' de '+(u.raccord?N-1:N)}")
H = H.replace("u.imgs.length>1?(u.n===4?'raccord desde el cap. 1':'clip 1 de '+u.imgs.length):'clip único'", "u.imgs.length>1?(u.raccord?'raccord desde el cap. 1':'clip 1 de '+u.imgs.length):'clip único'")
H = H.replace("${u.n===4?(q?'clip '+q:'raccord'):'clip '+(q+1)}", "${u.raccord?(q?'clip '+q:'raccord'):'clip '+(q+1)}")
old_fin = "if(u.final&&el>D-1.4) $('#black').style.opacity=1;"
assert old_fin in H
H = H.replace(old_fin, "if(u.final&&el>D-1.4){$('#black').style.opacity=1; if(u.drum&&!u._drum){u._drum=1; setTimeout(()=>sfx('drum'),500)}}")
H = H.replace("cur=i; SHOWN=0; const u=DATA[i];", "cur=i; SHOWN=0; const u=DATA[i]; delete u._drum;")
# push only on last clip for final A (keep generic: push whole unit)
# board tag "cambió"
H = H.replace("${u.new?'<span class=\"tag rec\" style=\"margin-left:6px\">nuevo</span>':''}",
              "${u.new?'<span class=\"tag rec\" style=\"margin-left:6px\">nuevo</span>':''}${u.mod?'<span class=\"tag int\" style=\"margin-left:6px\">cambió</span>':''}")
# views
H = H.replace("if(v==='board') renderBoard();", "if(v==='board') renderBoard(); if(v==='fin') renderFins(); if(v!=='fin') stopMini();")
# summary
H = H.replace("guion v6)',''];", "guion v7, ronda 6)',''];\n  {const p=finPicked(); out.push('Final elegido: '+(p?FIN[p].name:'ninguno todavía (el animatic usa el A, recomendado)')); out.push('')}")
H = H.replace("if(!n) out.push('(Sin cambios todavía.)');", "if(!n&&!finPicked()) out.push('(Sin cambios todavía.)');")
H = H.replace("const n=DATA.filter((_,i)=>hasChange(i)).length; $('#chg').textContent=n?`(${n})`:'';",
              "const n=DATA.filter((_,i)=>hasChange(i)).length+(finPicked()?1:0); $('#chg').textContent=n?`(${n})`:'';")
H = H.replace("<title>Storyboard flashback · Cap. 3</title>", "<title>Storyboard flashback · Cap. 3 · v7</title>")
open('index-v5.html', 'w').write(H)
print('ok')
