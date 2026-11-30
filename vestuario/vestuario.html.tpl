<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Vestuario y fisonomía · Berón de Astrada</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IM+Fell+English:ital@0;1&family=Source+Sans+3:wght@400;600;700&family=JetBrains+Mono:wght@500&display=swap">
<style>
/* Expediente de casting: veredicto arriba, galería de retratos, dossier completo con índice */
:root{
  --bg:#eef2f1; --surface:#ffffff; --ink:#15211f; --muted:#56635f; --line:#d3dcd9;
  --river:#1f5a57; --river-soft:#dcebe8; --celeste:#3b7fb0; --punzo:#a3242c;
  --doc:#2d7048; --doc-bg:#e2f1e6; --cit:#4d4b9c; --cit-bg:#e8e7f7;
  --int:#8a5d00; --int-bg:#f7edd3; --fic:#a0384a; --fic-bg:#f7e2e6;
  --display:"IM Fell English",Georgia,serif;
  --body:"Source Sans 3",system-ui,-apple-system,"Segoe UI",sans-serif;
  --mono:"JetBrains Mono",ui-monospace,Menlo,monospace;
}
@media (prefers-color-scheme:dark){:root{
  --bg:#0e1514; --surface:#151f1d; --ink:#e2ebe8; --muted:#97a8a3; --line:#263532;
  --river:#7cc3bd; --river-soft:#17302d; --celeste:#86bde3; --punzo:#e0737a;
  --doc:#86d3a2; --doc-bg:#16301f; --cit:#b6b4f1; --cit-bg:#25244a;
  --int:#e8c56d; --int-bg:#33290f; --fic:#f09cab; --fic-bg:#3a1c22; color-scheme:dark}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 var(--body);padding:0 max(16px,env(safe-area-inset-left)) 64px}
.wrap{max-width:1080px;margin:0 auto;display:grid;gap:48px}
a{color:var(--river)}
h1,h2{font-family:var(--display);font-weight:400;text-wrap:balance;margin:0}
.eyebrow{font:500 12px/1 var(--mono);letter-spacing:.09em;text-transform:uppercase;color:var(--river)}
header{padding-top:44px;display:grid;gap:18px}
header h1{font-size:clamp(36px,6.5vw,60px);line-height:1.04}
.lede{color:var(--muted);max-width:68ch;margin:0}
.verdict{display:grid;grid-template-columns:minmax(0,300px) minmax(0,1fr);gap:24px;background:var(--surface);border:1px solid var(--line);border-radius:8px;padding:20px}
.verdict img{width:100%;border-radius:4px;display:block}
.verdict figcaption{font-size:13px;color:var(--muted);margin-top:6px}
.verdict figure{margin:0}
.traits{display:grid;gap:12px;align-content:start}
.trait{display:grid;grid-template-columns:150px minmax(0,1fr);gap:12px;padding-bottom:12px;border-bottom:1px solid var(--line)}
.trait b{font-size:17px}
.st{font:600 11.5px/1 var(--body);letter-spacing:.05em;text-transform:uppercase;padding:5px 8px;border-radius:999px;justify-self:start}
.st.ok{color:var(--doc);background:var(--doc-bg)} .st.no{color:var(--fic);background:var(--fic-bg)} .st.mid{color:var(--int);background:var(--int-bg)}
.keys{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:12px}
.key{background:var(--surface);border:1px solid var(--line);border-radius:8px;padding:16px;display:grid;gap:6px}
.key h3{margin:0;font-size:16px}
.key p{margin:0;font-size:15px;color:var(--muted)}
.key.alert{border-color:var(--punzo)}
.gallery{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:14px}
.card{margin:0;background:var(--surface);border:1px solid var(--line);border-radius:8px;overflow:hidden;display:grid;grid-template-rows:auto 1fr}
.card img{width:100%;aspect-ratio:4/5;object-fit:cover;object-position:top;display:block;background:var(--line)}
.card figcaption{padding:10px 12px;display:grid;gap:3px;font-size:13.5px}
.card figcaption b{font-size:15px}
.card .age{font:500 12px var(--mono);color:var(--river)}
.card .src{color:var(--muted)}
.card .late{color:var(--fic);font-weight:600}
.wide{grid-column:1/-1}.wide img{aspect-ratio:auto;max-height:420px;object-fit:contain;background:var(--surface)}
.layout{display:grid;grid-template-columns:230px minmax(0,1fr);gap:32px;align-items:start}
nav.toc{position:sticky;top:16px;display:grid;gap:6px;font-size:14px;border-left:2px solid var(--line);padding-left:12px}
nav.toc a{text-decoration:none;color:var(--muted)} nav.toc a:hover{color:var(--river)}
.doc{display:grid;gap:12px;min-width:0;max-width:80ch}
.doc h2{font-size:30px;margin-top:28px;padding-top:10px;border-top:1px solid var(--line)}
.doc h3{font:700 19px var(--body);margin:18px 0 0;color:var(--river)}
.doc h4{font:700 16px var(--body);margin:10px 0 0}
.doc p,.doc ul,.doc ol{margin:0}.doc ul,.doc ol{padding-left:20px;display:grid;gap:6px}
.doc code{font:13px var(--mono);background:var(--surface);padding:1px 4px;border-radius:3px;overflow-wrap:anywhere}
.doc a,.doc td{overflow-wrap:anywhere}
.tbl{overflow-x:auto;border:1px solid var(--line);border-radius:6px;background:var(--surface)}
.tbl table{border-collapse:collapse;min-width:620px;font-size:14.5px}
.tbl th,.tbl td{text-align:left;vertical-align:top;padding:9px 11px;border-bottom:1px solid var(--line)}
.tbl th{font:600 12.5px var(--body);letter-spacing:.05em;text-transform:uppercase;color:var(--muted);background:var(--bg)}
.tag{display:inline-block;font:600 10.5px/1 var(--body);letter-spacing:.05em;padding:3px 6px;border-radius:999px;vertical-align:1px}
.t-doc{color:var(--doc);background:var(--doc-bg)} .t-cit{color:var(--cit);background:var(--cit-bg)} .t-int{color:var(--int);background:var(--int-bg)} .t-fic{color:var(--fic);background:var(--fic-bg)}
.warn{color:var(--punzo);font-weight:700}
@media (max-width:760px){.verdict{grid-template-columns:1fr}.layout{grid-template-columns:1fr}nav.toc{position:static}.trait{grid-template-columns:1fr;gap:4px}}
</style>
</head>
<body>
<div class="wrap">
<header>
  <div class="eyebrow">Serie «La decisión de Genaro» · investigación del 27/11/2026</div>
  <h1>Vestuario y fisonomía</h1>
  <p class="lede">Cómo eran físicamente y cómo se vestían Genaro Berón de Astrada y los demás personajes, escena por escena, en los tres capítulos de la serie General. Cada dato lleva su nivel de evidencia: <span class="tag t-doc">DOC</span> documentado, <span class="tag t-cit">SEC</span> fuente secundaria, <span class="tag t-int">INF</span> inferido de la época y <span class="tag t-fic">TOMO</span> solo en los tomos.</p>
</header>

<section class="verdict">
  <figure><img src="img/beron1s.jpg" alt="Retrato al óleo de Berón de Astrada con casaca azul, charreteras doradas y banda celeste y blanca"><figcaption>«Retrato oficial» (Wikimedia Commons). Autor y fecha sin verificar; reproducción de mala calidad y colores poco confiables.</figcaption></figure>
  <div class="traits">
    <h2 style="font-size:28px">¿Robusto, rubio y de ojos claros?</h2>
    <div class="trait"><b>Ojos claros</b><div><span class="st ok">Probable</span><p style="margin:6px 0 0">La Legislatura de Corrientes (2013, sobre la biografía de Gómez de 1939) dice que heredó de su madre los «ojos claros, grandes y expresivos». Infobae dice «azules».</p></div></div>
    <div class="trait"><b>Rubio</b><div><span class="st no">No confirmado</span><p style="margin:6px 0 0">Solo lo dice una nota de Infobae (2024) sin fuentes. En el retrato tiene el pelo castaño rojizo. Un mechón que donó su hermana Margarita en 1903 podría resolverlo, si se conserva.</p></div></div>
    <div class="trait"><b>Robusto</b><div><span class="st no">No confirmado</span><p style="margin:6px 0 0">También sale solo de Infobae («algo retacón»). En el retrato la cara es ovalada y alargada.</p></div></div>
    <div class="trait"><b>Propuesta para la IA</b><div><span class="st mid">A decidir</span><p style="margin:6px 0 0">Hombre de 33 a 34 años, complexión media-fuerte y pelo castaño claro con reflejos dorados. Ojos gris-azulados, patillas largas hasta la mandíbula, cara afeitada, nariz recta, labios finos y gesto contenido.</p></div></div>
  </div>
</section>

<section style="display:grid;gap:14px">
  <div class="eyebrow">Hallazgos que cambian el guion</div>
  <div class="keys">
    <div class="key alert"><h3>El kepí es un anacronismo</h3><p>Llega al Río de la Plata hacia 1852. Para 1839 corresponden la gorra de manga, el bicornio con plumas del retrato o el sombrero de paisano con la cinta. El lema «Constitución en Federación» aparece solo en los tomos.</p></div>
    <div class="key"><h3>Una cinta, casi sin uniformes</h3><p>Según El Litoral (2023), la tropa correntina casi no tenía uniforme. Su divisa era una cinta celeste y blanca con «Ejército Libertador».</p></div>
    <div class="key"><h3>Caballo bayo, no oscuro</h3><p>En Pago Largo Berón montaba un caballo bayo (Mantilla, citado por la Legislatura en 2013). El tomo 2 dice «oscuro».</p></div>
    <div class="key"><h3>Una sola levita gastada</h3><p>En el capítulo 1 se lo ve siempre de civil, con la misma levita. La ropa repetida muestra su pobreza sin que nadie la explique. Uniforme recién en el capítulo 2.</p></div>
    <div class="key"><h3>El rojo como única mancha</h3><p>La divisa punzó aparece solo en la partida de Echagüe. El resto del capítulo 1 va en tonos de tierra, papel y río.</p></div>
    <div class="key"><h3>Ferré a los 50</h3><p>Su único retrato es de hacia 1860, a los 72 años. Para 1838 conviene rejuvenecerlo: entrecano, con mucha frente, afeitado y de levita negra.</p></div>
  </div>
</section>

<section style="display:grid;gap:14px">
  <div class="eyebrow">Galería de referencia</div>
  <h2 style="font-size:30px">Retratos disponibles</h2>
  <p class="lede">Casi todos son posteriores a 1839: hay que rejuvenecer a los personajes, no copiarlos tal cual. Las imágenes son de Wikimedia Commons.</p>
  <div class="gallery">
    <figure class="card"><img src="img/ferre.jpg" alt="Pedro Ferré, anciano"><figcaption><b>Pedro Ferré</b><span class="age">50 años en 1839</span><span class="src">Óleo, hacia 1860</span><span class="late">Rejuvenecer unos 22 años</span></figcaption></figure>
    <figure class="card"><img src="img/leiva.jpg" alt="Manuel Leiva"><figcaption><b>Manuel Leiva</b><span class="age">Enviado de Cullen</span><span class="src">Anónimo, sin fecha</span><span class="late">Fecha incierta</span></figcaption></figure>
    <figure class="card"><img src="img/cullen.jpg" alt="Domingo Cullen"><figcaption><b>Domingo Cullen</b><span class="age">Gobernador de Santa Fe</span><span class="src">Carbonilla del siglo XX</span><span class="late">No es de época</span></figcaption></figure>
    <figure class="card"><img src="img/echague.jpg" alt="Pascual Echagüe"><figcaption><b>Pascual Echagüe</b><span class="age">Gobernador de Entre Ríos</span><span class="src">Litografía del taller Bacle, años 1830</span><span class="src">Cercana a los hechos</span></figcaption></figure>
    <figure class="card"><img src="img/rosas.jpg" alt="Juan Manuel de Rosas"><figcaption><b>Juan Manuel de Rosas</b><span class="age">45 años en 1839</span><span class="src">Descalzi, 1840</span><span class="src">Cercana a los hechos</span></figcaption></figure>
    <figure class="card"><img src="img/rivera_rug.jpg" alt="Fructuoso Rivera"><figcaption><b>Fructuoso Rivera</b><span class="age">Aliado oriental</span><span class="src">Rugendas, 1846</span><span class="late">Rejuvenecer unos 7 años</span></figcaption></figure>
    <figure class="card"><img src="img/carril.jpg" alt="Salvador María del Carril"><figcaption><b>Salvador M. del Carril</b><span class="age">Reunión de diciembre de 1838</span><span class="src">Foto, hacia 1864</span><span class="late">Rejuvenecer unos 25 años</span></figcaption></figure>
    <figure class="card"><img src="img/urquiza.jpg" alt="Justo José de Urquiza"><figcaption><b>Justo José de Urquiza</b><span class="age">37 años en 1839</span><span class="src">Daguerrotipo, 1850-54</span><span class="src">Su secretario: grueso, ojos claros, pelo negro</span></figcaption></figure>
    <figure class="card wide"><img src="img/blanes.jpg" alt="Pintura de Blanes sobre el combate de Pago Largo"><figcaption><b>Combate de Pago Largo</b><span class="src">Juan Manuel Blanes, 1857. Reconstrucción encargada por Urquiza: útil para la tropa federal, no como registro fiel.</span></figcaption></figure>
  </div>
</section>

<div class="layout">
  <nav class="toc" aria-label="Índice">@@TOC@@</nav>
  <article class="doc">@@BODY@@</article>
</div>
</div>
</body>
</html>
