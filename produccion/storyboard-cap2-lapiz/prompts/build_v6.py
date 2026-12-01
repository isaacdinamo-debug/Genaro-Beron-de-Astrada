import json,re,copy,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
g5=json.load(open('guion_cap2_v5.json'))
s=open('index-v4.html').read()
D5=json.loads(re.search(r'const DATA = (\[.*?\]);\n',s).group(1))
assert len(g5)==len(D5)==45
CIT_INT=["cit","Tomo 2, cap. 3: la carta fue interceptada y llegó a Rosas. El tomo la atribuye a gente de Juan Pablo López; la cronología verificada (fuera de los tomos) a Echagüe. Para no contradecir a ninguna, la partida no se identifica."]
G=[copy.deepcopy(u) for u in g5]; H=[copy.deepcopy(d) for d in D5]
# --- recortes de escasez (repeticiones) para quedar <9:00
H[11]['dur']=6   # u12 cueros/insertos de escasez, 8 -> 6
H[29]['dur']=5   # u30 cueros desbordan / una moneda / fila, 8 -> 5
# --- nueva secuencia de Palermo (reemplaza u23 y retoca u24)
palma=dict(plano="Dos planos en Palermo, de noche: unas manos sin rostro rompen el lacre de la carta interceptada; en cenital, sobre una mesa de caoba, una palma alisa la carta abierta, «como si quisiera aplastar las ideas», y el índice se detiene en una palabra. La palabra «Constitución» se sobreimprime en edición (no está en la imagen).",
  acc="Rosas lee sin gritos ni golpes. La palma aplasta la carta; el dedo se detiene en «Constitución».",
  voz=[],son="El crujido del lacre; la palma que se arrastra sobre el papel. Nadie habla.",tr="Corte por el sonido al sello de Genaro.",
  ev=[["cit","Tomo 2, cap. 3: Rosas alisa la carta con la palma «como si quisiera aplastar las ideas que contenía» y se detiene en «Constitución», «organización nacional» y «remedio único». Escena narrativa del tomo, no documento."],
      ["rec","Encuadre cenital y sobreimpresión de la palabra: recreación. Rosas solo como manos, sin rostro."],CIT_INT])
paral=dict(plano="Montaje paralelo: en Corrientes, de día, Genaro aprieta su sello sobre otra carta, con la pila de pedidos más alta a su lado, sin saber nada.",
  acc="El sello cae justo sobre el eco del lacre roto: los dos suenan como un solo golpe.",voz=[],
  son="El crujido del lacre roto y el golpe del sello suenan juntos, como un solo sonido. Silencio.",tr="Corte a Palermo: el salón.",
  ev=[["rec","Montaje paralelo inventado: Genaro no sabe nada de lo que pasa en Palermo."]])
salon=dict(plano="Un plano con travelling lento hacia adelante. Plano general de un salón de Palermo muy lujoso, en penumbra: cortinas de terciopelo, caoba, alfombra, candelabros con muchas velas, biblioteca, espejo dorado y una chimenea de mármol encendida. Al fondo, Rosas de pie y de espaldas frente al fuego: una silueta negra llena contra el blanco del fuego, sin perfil y sin rostro. Los edecanes, en los bordes, contra la pared e inmóviles. La cámara avanza, la silueta sale del cuadro y el plano termina en la carta abierta sobre el escritorio, en primer término, iluminada por el fuego, a pasos de la chimenea. No se quema.",
  acc="«Esta carta no se quema. Se guarda.» No se dice: se ve. La carta queda a pasos del fuego y sobrevive. Será la prueba.",
  voz=[],son="El fuego crepita; la cera; un silencio denso. Ningún golpe. Sin narración.",tr="Corte por contraste: del fuego y los candelabros a la única vela de Genaro.",
  ev=[["cit","Tomo 2, cap. 3: «Se detuvo frente al fuego de la chimenea, dándole la espalda a sus hombres» y «Esta carta no se quema. Se guarda». Escena narrativa del tomo, no documento."],
      ["rec","Recreación de encuadre y movimiento: el salón, su lujo, el travelling y la carta junto al fuego. Rosas aparece una sola vez, de espaldas, sin voz (decisión del dueño, nivel 3)."],
      ["rec","Sin cofre ni llave: la secuencia termina en la carta (decisión del dueño)."]])
u24=G[23]
LECT="La convocación del Congreso al presente sería el toque de generala en toda la República para la guerra civil más sangrienta."
u24['plano']=u24['plano'].replace("Tres planos: días después, una mano deja en el escritorio de Genaro","Tres planos: días después, corte por contraste a la única vela de Genaro sobre su escritorio austero, junto a la caja y la pila de pedidos; una mano deja allí")
u24['voz']=[["VOZ LECTORA",LECT],u24['voz'][1]]
u24['ev']=[["cit","Cita literal tal como la da el tomo 2, cap. 3 (nota 2): carta de Rosas a Echagüe del 23/9/1838. Citada en el tomo, sin cotejar con archivo."]]+[e for e in u24['ev'] if not e[1].startswith('Paráfrasis')]
H[23]['imgs']=["img/v6_vela.jpg","img/v4_i6b.jpg","img/v4_i6c.jpg"]
H[23]['voz'][0]={"who":"VOZ LECTORA","txt":LECT,"file":"audio/v6_u24_0.mp3","dur":8.359184}
H[23]['dur']=16
def unit(d,base,imgs,dur,extra=None):
  u=dict(t='',**d); h=copy.deepcopy(base); h.update(dict(plano=d['plano'],acc=d['acc'],son=d['son'],tr=d['tr'],ev=d['ev'],voz=[],imgs=imgs,dur=dur)); h.update(extra or {}); return u,h
seq=[unit(palma,D5[22],["img/v4_i5a.jpg","img/v6_palma.jpg"],9,{'ovl':['','Constitución']}),
     unit(paral,D5[22],["img/v4_i5b.jpg"],4),
     unit(salon,D5[22],["img/v6_salon_a.jpg","img/v6_salon_b.jpg"],12,{'push':True})]
G[22:23]=[a for a,_ in seq]; H[22:23]=[b for _,b in seq]
# --- timing (igual que el reproductor: la voz puede alargar la unidad)
fmt=lambda x:f"{int(x)//60}:{int(x)%60:02d}"
def udur(h):
  a=0.5+sum(v['dur']+0.35 for v in h['voz'])+(0.7-0.35 if h['voz'] else 0)
  return max(h['dur'],a if h['voz'] else 0)
cur=0
for i,(u,h) in enumerate(zip(G,H),1):
  d=h['dur']; u['t']=h['t']=f"{fmt(cur)}–{fmt(cur+d)}"; h['n']=i; cur+=d
real=sum(udur(h) for h in H)
print('total guion',fmt(cur),'reproductor',round(real,1),fmt(real),len(G))
assert 510<=real<=540, real
for h in H: h['new']=any('v6_' in p for p in h['imgs']+[v['file'] for v in h['voz']])
json.dump(G,open('guion_cap2_v6.json','w'),ensure_ascii=False,indent=1)
assert all(os.path.exists(p) for h in H for p in h['imgs']+[v['file'] for v in h['voz']])
def rep(a,b):
  global s; assert a in s,a[:70]; s=s.replace(a,b,1)
s=re.sub(r'const DATA = \[.*?\];\n',lambda m:'const DATA = '+json.dumps(H,ensure_ascii=False)+';\n',s,count=1,flags=re.S)
DEC=json.loads(re.search(r'const DEC = (\[.*?\]);\n',s).group(1))
DEC=[{"q":"Rosas en el capítulo 2","a":"Silueta de espaldas frente a la chimenea, una sola vez; sin voz, sin cofre ni llave","why":"Decisión del dueño (nivel 3). Su única voz son sus palabras escritas: la cita del tomo en la voz lectora."}]+DEC
s=re.sub(r'const DEC = \[.*?\];\n',lambda m:'const DEC = '+json.dumps(DEC,ensure_ascii=False)+';\n',s,count=1,flags=re.S)
rep("const KEY='storyboard-flashback-cap2-beron-v5';","const KEY='storyboard-flashback-cap2-beron-v6';")
rep("guion v5 · mini flashback · 45 unidades · 8:44",f"guion v6 · Rosas de espaldas · {len(H)} unidades · {fmt(real)}")
rep("/45</span>",f"/{len(H)}</span>")
rep("(«Lo que se reclama», guion v5)","(«Lo que se reclama», guion v6)")
# sobreimpresión y travelling
rep("</style>",""".stage .ovl{position:absolute;left:0;right:0;top:12%;text-align:center;font-family:"Cormorant Garamond",Georgia,serif;font-style:italic;font-size:clamp(1.3rem,3vw,2.6rem);letter-spacing:.08em;color:#111;text-shadow:0 0 16px #fff,0 0 5px #fff;opacity:0;transition:opacity .8s;pointer-events:none}
.stage .ovl.show{opacity:1}
.stage img{transform-origin:50% 62%}
</style>""")
rep('<div class="date" id="dateTxt"></div>','<div class="date" id="dateTxt"></div><div class="ovl" id="ovlTxt"></div>')
rep("$('#badge').textContent=`${u.n} · ${u.t}`;","$('#badge').textContent=`${u.n} · ${u.t}`; setOvl(u,0); $('#imgA').style.transform=$('#imgB').style.transform='';")
rep("function goto(i,autoplay){","function setOvl(u,ix){const o=$('#ovlTxt'); const t=(u.ovl||[])[ix]||''; if(t){o.textContent=t; o.classList.add('show')} else o.classList.remove('show')}\nfunction goto(i,autoplay){")
rep("    for(const s of schedule){","    if(!u.title&&u.ovl) setOvl(u,SHOWN);\n    if(u.push){const k=1+0.22*Math.min(1,el/D); $('#imgA').style.transform=$('#imgB').style.transform=`scale(${k.toFixed(4)})`}\n    for(const s of schedule){")
i=s.index('<section class="notice" style="margin-top:20px;border-left-color:var(--accent)">'); j=s.index('</section>',i)+len('</section>')
old=s[i:j]
leg=re.search(r'<ul class="blklegend">.*?</ul>',old,re.S).group(0)
def rng(b):
  ns=[d for d in H if d['blk']==b]; return f"{ns[0]['n']} a {ns[-1]['n']}"
for b,nm in (('A','Apertura'),('M','Meses antes'),('R','Regreso'),('D','Desenlace')):
  leg=re.sub(rf'(<b>\d · {nm}</b> \()[^)]*\)',lambda m:m.group(1)+rng(b)+')',leg)
box=f'''<section class="notice" style="margin-top:20px;border-left-color:var(--accent)"><span class="prov2">RONDA 5 · ROSAS DE ESPALDAS EN PALERMO</span> Qué cambió: la unidad del montaje paralelo (4:06) ahora es una secuencia de tres unidades, 23 a 25. <b>23 · La palma</b>: rompen el lacre y, en cenital, una palma alisa la carta sobre la caoba; el dedo se detiene en «Constitución», sobreimpresa en el HTML. <b>24 · El paralelo</b>: Genaro sella otra carta sin saber nada, y el lacre y el sello suenan como un solo golpe. <b>25 · «Esta carta se guarda. Será la prueba»</b>: un salón de Palermo muy lujoso en penumbra, con Rosas de espaldas frente a la chimenea, como silueta y sin rostro, y los edecanes inmóviles contra la pared. El travelling hacia adelante, que en el reproductor es un acercamiento lento de un cuadro al otro, deja salir la silueta y termina en la carta abierta a pasos del fuego. No hay narración ni cofre. <b>26</b>: se corta por contraste del fuego y los candelabros a la única vela de Genaro, y la voz lectora dice ahora la cita del tomo («el toque de generala… la guerra civil más sangrienta»), rotulada como citada en el tomo 2, cap. 3 (nota 2), sin cotejar con archivo. Rosas no habla en ningún momento.
{leg}
Para no pasar de 9:00 se recortaron 5 s de repeticiones de escasez (unidades 12 y 32). La escena de la soledad sigue intacta. Hay 4 cuadros nuevos (la palma, el inicio y el fin del salón, la vela de Genaro) y 1 audio nuevo. Ningún cuadro muestra la cara de Rosas. No se tocó la bandera con sol ni el color. Guion: <a href="guion_cap2_v6.json">guion_cap2_v6.json</a>. Versiones anteriores: <a href="index-v4.html">ronda 4</a>, <a href="index-v3.html">ronda 3</a>, <a href="index-v2.html">ronda 2</a> y <a href="index-v1.html">ronda 1</a>.</section>'''
s=s[:i]+box+s[j:]
open('index.html','w').write(s)
print('html ok',len(H))
