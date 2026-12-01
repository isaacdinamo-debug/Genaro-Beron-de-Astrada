import json,re,copy,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
g4=json.load(open('guion_cap2_v4.json'))
s=open('index-v3.html').read()
D4=json.loads(re.search(r'const DATA = (\[.*?\]);\n',s).group(1))
CIT_INT=["cit","Tomo 2, cap. 3: la carta fue interceptada y llegó a Rosas. El tomo la atribuye a gente de Juan Pablo López; la cronología verificada (fuera de los tomos) a Echagüe. Para no contradecir a ninguna, la partida no se identifica."]
OPEN=["rec","Apertura en medio de la acción (estructura en mini flashback, como el capítulo 1): orden de montaje inventado."]
BL={"A":"Apertura · 1838","M":"Meses antes","R":"Regreso a la intercepción","D":"Desenlace"}
G=[];H=[]  # guion units, html units
def put(blk,u,dur,imgs=None,voz=None,extra=None):
  u=copy.deepcopy(u); u['t']=str(dur)
  h={'blk':blk,'imgs':imgs,'voz':voz,'extra':extra or {}}
  G.append(u);H.append(h)
def v4(n): return copy.deepcopy(g4[n-1])
def d4(n): return D4[n-1]
# --- Apertura
u=v4(17); u['plano']="Placa en edición: «1838». Dos planos: el chasque al galope con la alforja cruzada; cruza un arroyo correntino en una balsa empujada a la cincha."; u['ev']=u['ev']+[OPEN]
put('A',u,14,["img/v4_i2a.jpg","img/v4_i2b.jpg"],[],{'date':'1838'})
u=v4(18); u.update(plano="En un recodo junto a una posta espera una partida federal: tres jinetes con chiripá, poncho, sombrero con cinta, divisa en el pecho y lanzas con banderola; los rostros quedan en sombra. El chasque se acerca.",acc="Nadie se mueve. El chasque los ve demasiado tarde."); u['ev']=u['ev']+[OPEN]
put('A',u,12,["img/v5_i3a.jpg"],[])
u=v4(18); u.update(plano="Un jinete le sujeta la rienda al caballo del chasque.",acc="Lo detienen sin golpes.",son="El galope se corta en seco. Respiración de caballos.")
put('A',u,10,["img/v4_i3b.jpg"],[])
u=v4(18); u.update(plano="Una mano abre la alforja y saca la carta lacrada; primer plano: la mano la sostiene en alto con el pulgar sobre el lacre intacto. Corte a negro antes de que se rompa.",acc="Punto de máxima tensión. El lacre sigue entero. Negro.",son="Cuero de la alforja; el pulso grave sube y se corta de golpe con el negro.",tr="Corte a negro y título.")
u['ev']=u['ev']+[OPEN,["rec","Plano de corte inventado: la mano con la carta lacrada."]]
put('A',u,12,["img/v4_i3c.jpg","img/v5_corte.jpg"],[],{'final':True})
put('A',v4(3),8,None,None,{'title':True,'txt':'2 · Lo que se reclama'})
# --- Meses antes
put('M',{"title":True,"t":"","txt":"MESES ANTES","ev":[["rec","Placa tipográfica hecha en el HTML: marca el salto atrás del mini flashback."]]},4,None,None,{'title':True,'txt':'Meses antes'})
u=v4(1); u2=v4(2); u['voz']=u2['voz']; u['ev']=u['ev']+[e for e in u2['ev'] if e[0]=='cit']
u['plano']+=" (La línea del narrador viene del plano de los cueros de la versión 4, que se recortó.)"
put('M',u,16,d4(1)['imgs'],d4(2)['voz'])
put('M',v4(6),16,d4(6)['imgs'],d4(6)['voz'])
u=v4(4); u['plano']=u['plano'].replace("Raccord desde el capítulo 1","Raccord con el capítulo 1 (ahora dentro del salto atrás)")
put('M',u,12,d4(4)['imgs'],d4(4)['voz'])
put('M',v4(5),16,d4(5)['imgs'],d4(5)['voz'])
put('M',v4(7),16,d4(7)['imgs'],d4(7)['voz'])
put('M',v4(8),8,["img/v5_e1a.jpg","img/v4_e1b.jpg","img/v4_e1c.jpg"],[])
for n,dd in ((9,16),(10,4),(11,16),(12,16),(13,16)): put('M',v4(n),dd,d4(n)['imgs'],d4(n)['voz'])
put('M',v4(15),6,["img/v5_aa.jpg","img/v4_ab.jpg"],[])
u=v4(16); u['plano']="Tres planos: de noche, Leiva escribe la carta a la luz de una vela, sin texto legible; el lacre cae sobre ella; la alforja se cierra."; u['acc']="Leiva escribe y sella la carta que lleva la propuesta de Genaro."
put('M',u,8,["img/v5_leiva.jpg","img/u14a.jpg","img/u14b.jpg"],[])
u=v4(17); u.update(t="",plano="Dos planos: al amanecer, Leiva le entrega la alforja al chasque, ya montado; el chasque sale al galope (el mismo plano de la apertura).",acc="Rima exacta con la apertura: el público ahora sabe qué lleva la alforja.",son="Cascos; vuelve el pulso grave de la apertura.",tr="Corte a la mano con la carta lacrada.")
u['ev']=[["rec","Entrega y salida inventadas; el último plano repite el de la apertura."]]
put('M',u,6,["img/v5_entrega.jpg","img/v4_i2a.jpg"],[])
# --- Regreso
put('R',{"t":"","plano":"El mismo plano de la apertura: la mano de la partida sostiene la carta lacrada. Esta vez el montaje sigue.","acc":"El pulgar sobre el lacre. La carta pasa a otra mano.","voz":[],"son":"El mismo pulso grave de la apertura, que retoma donde se cortó.","tr":"Corte a la cadena de manos.","ev":[CIT_INT,["rec","Plano repetido de la apertura como bisagra del mini flashback."]]},4,["img/v5_corte.jpg"],[])
for n,dd in ((19,10),(20,12),(21,14),(22,8)): put('R',v4(n),dd,d4(n)['imgs'],d4(n)['voz'])
# --- Desenlace
for n,dd in ((23,6),(24,16),(25,8),(26,6),(27,8)): put('D',v4(n),dd,d4(n)['imgs'],d4(n)['voz'])
for n in range(28,42): put('D',v4(n),d4(n)['dur'],d4(n)['imgs'],d4(n)['voz'],{'final':n==41})
put('D',v4(42),8,None,None,{'title':True,'txt':'Continuará · 3 · El precio'})
# timing
f=lambda x:int(x.split(':')[0])*60+int(x.split(':')[1]); fmt=lambda x:f"{x//60}:{x%60:02d}"
cur=0
for u,h,n in zip(G,H,range(len(G))):
  if u['t'] in ('None',''): pass
  dd=int(u['t']) if u['t'] not in ('None','') else None
  if dd is None:
    a,b=u['t'].split('–') if '–' in u['t'] else (None,None)
  G[n]=u
cur=0;
for u in G:
  pass
# recompute: units with t None use original v4 duration
out=[];cur=0
for i,(u,h) in enumerate(zip(G,H)):
  dd=u['t']
  if dd=='None':
    # find original v4 by plano match
    raise SystemExit('none')
  dd=int(dd); u['t']=f"{fmt(cur)}–{fmt(cur+dd)}"; h['dur']=dd; cur+=dd
print('total',fmt(cur),len(G))
for u in G:
  if u.get('title'): u.pop('plano',None) if 'voz' not in u else None
json.dump(G,open('guion_cap2_v5.json','w'),ensure_ascii=False,indent=1)
# HTML DATA
DATA=[]
for i,(u,h) in enumerate(zip(G,H),1):
  d=dict(n=i,t=u['t'],dur=h['dur'],act=BL[h['blk']],blk=h['blk'])
  if h['extra'].get('title'):
    d.update(title=True,txt=h['extra']['txt'],plano="Placa tipográfica.",acc=h['extra']['txt'],voz=[],son="Silencio.",tr="Corte",ev=u['ev'],imgs=[])
  else:
    d.update(plano=u['plano'],acc=u['acc'],son=u['son'],tr=u['tr'],ev=u['ev'],imgs=h['imgs'],voz=h['voz'])
    assert [v['txt'] for v in d['voz']]==[t for _,t in u['voz']],(i,u['voz'])
  for k in ('date','final'):
    if h['extra'].get(k): d[k]=h['extra'][k]
  d['new']=any('v5_' in p for p in d['imgs'])
  DATA.append(d)
assert all(os.path.exists(p) for u in DATA for p in u['imgs']+[v['file'] for v in u['voz']])
def rep(a,b):
  global s; assert a in s,a[:70]; s=s.replace(a,b,1)
s=re.sub(r'const DATA = \[.*?\];\n',lambda m:'const DATA = '+json.dumps(DATA,ensure_ascii=False)+';\n',s,count=1,flags=re.S)
DEC=json.loads(re.search(r'const DEC = (\[.*?\]);\n',s).group(1))
DEC=[{"q":"Estructura en mini flashback","a":"Apertura con la intercepción (48 s, sin narrador) → título → «Meses antes» → regreso a la intercepción → desenlace","why":"Como el capítulo 1. No se nombra a quién intercepta."}]+DEC
s=re.sub(r'const DEC = \[.*?\];\n',lambda m:'const DEC = '+json.dumps(DEC,ensure_ascii=False)+';\n',s,count=1,flags=re.S)
rep("const KEY='storyboard-flashback-cap2-beron-v4';","const KEY='storyboard-flashback-cap2-beron-v5';")
rep("guion v4 · 42 unidades · 8:32",f"guion v5 · mini flashback · {len(DATA)} unidades · {fmt(cur)}")
rep("/42</span>",f"/{len(DATA)}</span>")
rep("(«Lo que se reclama», guion v4)","(«Lo que se reclama», guion v5)")
# block colors
rep("</style>",""".strip button.blk-A{border-bottom:4px solid #c0392b}.strip button.blk-M{border-bottom:4px solid #2f6690}.strip button.blk-R{border-bottom:4px solid #a87412}.strip button.blk-D{border-bottom:4px solid #3d7a4f}
.blklegend{display:flex;flex-wrap:wrap;gap:10px;margin:10px 0 0;padding:0;list-style:none}.blklegend li{border-left:5px solid;padding:4px 10px;background:var(--bg);border-radius:4px;font-size:.88rem}
</style>""")
rep("$('#strip').innerHTML=DATA.map((u,i)=>`<button data-i=\"${i}\"","$('#strip').innerHTML=DATA.map((u,i)=>`<button class=\"blk-${u.blk}\" data-i=\"${i}\"")
i=s.index('<section class="notice" style="margin-top:20px;border-left-color:var(--accent)">'); j=s.index('</section>',i)+len('</section>')
prev=s[i:j].replace('<section class="notice" style="margin-top:20px;border-left-color:var(--accent)">','<div>').replace('</section>','</div>')
def rng(b):
  ns=[d['n'] for d in DATA if d['blk']==b]; ts=[d['t'] for d in DATA if d['blk']==b]
  return f"{ns[0]} a {ns[-1]} · {ts[0].split('–')[0]}–{ts[-1].split('–')[1]}"
box=f'''<section class="notice" style="margin-top:20px;border-left-color:var(--accent)"><span class="prov2">RONDA 4 · NUEVA ESTRUCTURA EN MINI FLASHBACK</span> El capítulo 2 ahora empieza, como el capítulo 1, en medio de la acción, y se arma en cuatro bloques. La tira de miniaturas está coloreada por bloque.
<ul class="blklegend">
<li style="border-color:#c0392b"><b>1 · Apertura</b> ({rng('A')}). Placa «1838» y sin narrador: el chasque al galope y la balsa, la partida federal en la posta, la rienda, la alforja y la mano con la carta lacrada. Corte a negro antes de que se rompa el lacre, y después el título.</li>
<li style="border-color:#2f6690"><b>2 · Meses antes</b> ({rng('M')}). La barcaza y la soga con 1 vuelta, el mercado, la levita, la caja, los cueros, la fila, la pila de pedidos y la vela. Llega Leiva y pide la carta (el congreso y la constitución). Leiva la escribe y la sella de noche, y el bloque cierra con el chasque saliendo al amanecer: el mismo plano de la apertura.</li>
<li style="border-color:#a87412"><b>3 · Regreso</b> ({rng('R')}). La misma mano con la carta, y esta vez sigue: la cadena de manos, el montaje paralelo y la nota oficial. La soga suma la segunda vuelta.</li>
<li style="border-color:#3d7a4f"><b>4 · Desenlace</b> ({rng('D')}). Cullen y la tercera vuelta, los mapas, la escena de la soledad intacta, la Legislatura, el nudo que se suelta y «Continuará · 3 · El precio».</li></ul>
Recortes: el plano de los cueros de la unidad 2 de la versión 4 (su línea del narrador pasó a la unidad del bolardo), el segundo inserto de escasez (los cueros siguen subiendo y las monedas pasan de 3 a 1) y 4 s de la levita. Son 6 cuadros nuevos (el plano de corte, Leiva escribiendo, la entrega de la alforja y los rehechos de los cueros, la vela y la partida) y ningún audio nuevo. No se tocó la bandera con sol. Guion: <a href="guion_cap2_v5.json">guion_cap2_v5.json</a>. Versiones anteriores: <a href="index-v3.html">ronda 3</a>, <a href="index-v2.html">ronda 2</a> y <a href="index-v1.html">ronda 1</a>.</section>'''
s=s[:i]+box+s[j:]
open('index.html','w').write(s)
print('html ok',len(DATA),sum(len(d['imgs']) for d in DATA),sum(len(d['voz']) for d in DATA))
