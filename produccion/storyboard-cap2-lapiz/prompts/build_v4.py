import json,re,subprocess,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
s=open('index-v2.html').read()
g=json.load(open('guion_cap2_v4.json')); K=json.load(open('prompts/v4_keys.json'))
old=json.loads(re.search(r'const DATA = (\[.*?\]);\n',s).group(1))
def dur(f): return float(subprocess.run(['afinfo',f],capture_output=True,text=True).stdout.split('estimated duration:')[1].split()[0])
IM={"E1":["v4_e1a","v4_e1b","v4_e1c"],"E2":["v4_e2a","v4_e2b","v4_e2c"],"E3":["v4_e3a","v4_e3b","v4_e3c"],"A":["v4_aa","v4_ab"],
"I1":["u14a","u14b"],"I2":["v4_i2a","v4_i2b"],"I3":["v4_i3a","v4_i3b","v4_i3c"],"I4":["v4_i4a","v4_i4b"],"I5":["v4_i5a","v4_i5b"],"I6":["v4_i6a","v4_i6b","v4_i6c"]}
AUD={"I6":["audio/u16_0.mp3","audio/v4_i6_1.mp3"]}
f=lambda x:int(x.split(':')[0])*60+int(x.split(':')[1])
DATA=[]
for i,(u,k) in enumerate(zip(g,K),1):
  a,b=u['t'].split('–'); d=dict(n=i,t=u['t'],dur=f(b)-f(a),act="Corrientes, 1838")
  if k.startswith('v3:'):
    o=dict(old[int(k[3:])-1]); o.update(n=i,t=u['t'],dur=d['dur'])
    if not o.get('title'): o.update(plano=u['plano'],ev=u['ev'],acc=u['acc'])
    o['new']=False
    if k=='v3:7': o['imgs']=o['imgs']+['img/v4_p7.jpg']; o['new']=True
    if k=='v3:26': o['imgs']=['img/v4_s26a.jpg']+o['imgs'][1:]; o['new']=True
    if k=='v3:35': o['final']=True
    else: o.pop('final',None)
    DATA.append(o); continue
  d.update(plano=u['plano'],acc=u['acc'],son=u['son'],tr=u['tr'],ev=u['ev'],imgs=[f"img/{x}.jpg" for x in IM[k]],new=True)
  files=AUD.get(k,[])
  d['voz']=[dict(who=w,txt=t,file=fl,dur=dur(fl)) for (w,t),fl in zip(u['voz'],files)]
  d['grp']= 'giro' if k.startswith('I') else ('escasez' if k[0] in 'EA' else '')
  DATA.append(d)
assert all(os.path.exists(p) for u in DATA for p in u['imgs']+[v['file'] for v in u['voz']])
DEC=json.loads(re.search(r'const DEC = (\[.*?\]);\n',s).group(1))
DEC=[
 {"q":"Punto de giro: la intercepción","a":"Secuencia de 66 s (unidades 16 a 21): Leiva sella, el chasque sale al amanecer y cruza en balsa, una partida con divisa punzó lo detiene, la carta pasa de mano en mano, montaje paralelo del lacre roto y del sello de Genaro, y la nota oficial con la que Genaro entiende","why":"No se nombra a quién intercepta: el tomo 2 (cap. 3) dice gente de López y la cronología verificada dice Echagüe."},
 {"q":"Escasez que crece","a":"Tres insertos (8, 14 y 27): los cueros suben, las monedas bajan (3, 2, 1) y la fila en la puerta crece (soldado; soldado y viuda; soldado, viuda y peón)","why":"Recreación sobre el tomo 2, cap. 2 (cueros apilados, «no habrá moneda ni para comprar sal»)."},
 {"q":"Presión sobre Genaro","a":"La pila de pedidos crece en cada escena del despacho, hasta que tiene que correrla para apoyar el pliego (unidad 32); de noche apaga una de sus dos velas (unidad 15)","why":"Recreación, rotulada."},
]+DEC
def rep(a,b):
  global s; assert a in s,a[:70]; s=s.replace(a,b,1)
s=re.sub(r'const DATA = \[.*?\];\n',lambda m:'const DATA = '+json.dumps(DATA,ensure_ascii=False)+';\n',s,count=1,flags=re.S)
s=re.sub(r'const DEC = \[.*?\];\n',lambda m:'const DEC = '+json.dumps(DEC,ensure_ascii=False)+';\n',s,count=1,flags=re.S)
rep("const KEY='storyboard-flashback-cap2-beron-v3';","const KEY='storyboard-flashback-cap2-beron-v4';")
rep("guion v3 · 36 unidades · 8:00","guion v4 · 42 unidades · 8:32")
rep("/36</span>","/42</span>")
rep("(«Lo que se reclama», guion v3)","(«Lo que se reclama», guion v4)")
i=s.index('<section class="notice" style="margin-top:20px;border-left-color:var(--accent)">'); j=s.index('</section>',i)+len('</section>')
box='''<section class="notice" style="margin-top:20px;border-left-color:var(--accent)"><span class="prov2">RONDA 3 · QUÉ CAMBIÓ</span> <b>La intercepción ahora es el punto de giro</b> (unidades 16 a 21, 66 s, marcadas como <b>giro</b>). Leiva sella la carta y el chasque sale al amanecer y cruza un arroyo en balsa. En una posta lo detiene una partida anónima con divisa punzó, sin violencia. La carta pasa de mano en mano y baja por el río. Un montaje paralelo junta el lacre roto en Palermo con el sello que Genaro aprieta en Corrientes. Días después, la nota oficial le muestra a Genaro sus propias palabras, y enseguida la soga suma la segunda vuelta. <b>La escasez crece</b> en tres insertos sin narrador (8, 14 y 27): los cueros suben, las monedas bajan y la fila en la puerta se alarga. La pila de pedidos crece en el despacho, y de noche Genaro apaga una de sus dos velas. Dura 8:32 y no se recortó nada; la escena de la soledad sigue intacta. Son 26 cuadros nuevos y 1 audio nuevo. Guion: <a href="guion_cap2_v4.json">guion_cap2_v4.json</a>. Versiones anteriores: <a href="index-v2.html">ronda 2</a> y <a href="index-v1.html">ronda 1</a>.</section>
<details class="notice" style="margin-top:12px"><summary>Ronda 2 (anterior)</summary>'''+s[i:j].replace('<section class="notice" style="margin-top:20px;border-left-color:var(--accent)">','<div>').replace('</section>','</div>')+'</details>'
s=s[:i]+box+s[j:]
rep('${u.new?\'<span class="tag rec" style="margin-left:6px">nuevo</span>\':\'\'}','${u.grp?`<span class="tag fic" style="margin-left:6px">${u.grp}</span>`:\'\'}${u.new?\'<span class="tag rec" style="margin-left:6px">nuevo</span>\':\'\'}')
open('index.html','w').write(s)
print('ok',len(DATA),sum(len(u['imgs']) for u in DATA),sum(len(u['voz']) for u in DATA),sum(u['dur'] for u in DATA))
