/*
 * build_animatic.jsx — arma Beron_animatic.aep a partir de datos/cap1.json y datos/cap2.json
 *   (cap2.json es el capítulo 3, «Lo que se reclama»: el id interno conserva el número viejo).
 *
 * Se corre con `node animatic-ae/armar.mjs` (que lo evalúa dentro de After Effects y guarda el
 * proyecto), o a mano: Archivo › Scripts › Ejecutar archivo de script… con un proyecto vacío.
 *
 * Qué arma, por capítulo:
 *   · una composición 1920×1080, 24 fps, con la duración real del capítulo;
 *   · una capa por cuadro del storyboard, con Ken Burns lento (100 → 106 %, 112 % en las unidades
 *     de «empuje») y un leve desplazamiento que nunca deja ver el borde de la imagen;
 *   · fundidos encadenados, fundidos a negro y cortes según la transición del guion
 *     (todos los negros están en una sola capa, «NEGRO · fundidos»);
 *   · las voces en capas de audio aparte, en su tiempo;
 *   · las placas como precomposiciones con capas de texto serif (tinta negra sobre papel blanco),
 *     y las fechas y rótulos como capas de texto;
 *   · subtítulos (apagados), marcadores de composición por unidad y una guía de cuadrícula y
 *     código de tiempo (apagada).
 * El capítulo 3 suma los finales A, B y C como composiciones aparte.
 *
 * Variables globales opcionales (las pone armar.mjs):
 *   $.global.BERON_REPO   raíz del repo (por defecto, la carpeta de arriba de este archivo)
 *   $.global.BERON_AEP    dónde guardar el .aep (por defecto, animatic-ae/Beron_animatic.aep)
 *   $.global.BERON_DATOS  carpeta con cap1.json y cap2.json (por defecto, animatic-ae/datos)
 * Deja el registro del armado en $.global.LOG (líneas con ✗ o ⚠ si algo falló).
 *
 * ExtendScript es ES3: nada de let/const, flechas ni forEach.
 */
(function () {
  var LOG = $.global.LOG = [];
  function log(s) { LOG.push(s); }

  var HERE = File($.fileName).parent;
  var REPO = $.global.BERON_REPO ? Folder($.global.BERON_REPO) : HERE.parent;
  var AEP = $.global.BERON_AEP ? File($.global.BERON_AEP) : File(HERE.fsName + '/Beron_animatic.aep');
  var DATOS = $.global.BERON_DATOS ? Folder($.global.BERON_DATOS).fsName + '/' : HERE.fsName + '/datos/';
  var SFX = HERE.fsName + '/sfx/';
  // Un JSON puede traer sus propios efectos (`sfx_archivos`, rutas relativas a la raíz): así lo hace
  // el paquete entregable, que no tiene la carpeta animatic-ae/sfx.
  function sfxRuta(D, nom) {
    if (D.sfx_archivos && D.sfx_archivos[nom]) return D.sfx_archivos[nom];
    return SFX + nom + '.wav';
  }

  // ---------- estilo ----------
  var PAPEL = [0.984, 0.980, 0.969];      // papel blanco
  var TINTA = [0.078, 0.071, 0.063];      // tinta negra
  var TINTA_SUAVE = [0.30, 0.28, 0.26];
  var KB = 1.06;                          // Ken Burns: 100 → 106 %
  var KB_EMPUJE = 1.12;                   // unidades con «push» en el storyboard
  var DISOLVENCIA = 0.6;                  // entre cuadros de una misma unidad (como el storyboard)
  var DERIVA = [30, 14];                  // desplazamiento máximo en px al final del cuadro

  // ---------- utilidades ----------
  function leerJSON(path) {
    var f = File(path);
    if (!f.exists) throw new Error('No existe ' + path);
    f.encoding = 'UTF-8'; f.open('r'); var s = f.read(); f.close();
    return eval('(' + s + ')');
  }
  function pad2(n) { return (n < 10 ? '0' : '') + n; }
  function abs(rel) { return REPO.fsName + '/' + rel; }

  function elegirFuente(lista) {
    for (var i = 0; i < lista.length; i++) {
      try {
        var f = app.fonts.getFontsByPostScriptName(lista[i]);
        if (f && f.length) return lista[i];
      } catch (e) { return lista[lista.length - 1]; }
    }
    return null;
  }
  var SERIF = elegirFuente(['CormorantGaramond-Regular', 'CormorantGaramond-Medium', 'Baskerville', 'Georgia']);
  var SERIF_IT = elegirFuente(['CormorantGaramond-Italic', 'Baskerville-Italic', 'Georgia-Italic']);
  var SANS = elegirFuente(['SourceSans3-Semibold', 'HelveticaNeue-Medium', 'Helvetica', 'ArialMT']);
  if (!SERIF) { log('⚠ no encontré ninguna serif de la lista; AE va a usar la que tenga por defecto'); SERIF = 'Georgia'; }
  if (!SERIF_IT) SERIF_IT = SERIF;
  log('· tipografía serif: ' + SERIF + ' / ' + SERIF_IT);

  function carpeta(nombre, padre) {
    var f = app.project.items.addFolder(nombre);
    if (padre) f.parentFolder = padre;
    return f;
  }

  var CACHE = {};
  function importar(rel, folder) {
    if (CACHE[rel]) return CACHE[rel];
    var f = File(rel.charAt(0) === '/' ? rel : abs(rel));
    if (!f.exists) { log('✗ falta ' + rel); return null; }
    var it = app.project.importFile(new ImportOptions(f));
    it.parentFolder = folder;
    CACHE[rel] = it;
    return it;
  }

  function texto(comp, str, o) {
    var l = comp.layers.addText(str);
    var prop = l.property('ADBE Text Properties').property('ADBE Text Document');
    var td = prop.value;
    td.resetCharStyle(); td.resetParagraphStyle();
    td.font = o.font || SERIF;
    td.fontSize = o.size || 60;
    td.applyFill = true; td.fillColor = o.color || TINTA;
    td.applyStroke = false;
    td.tracking = o.tracking || 0;
    if (o.leading) { td.autoLeading = false; td.leading = o.leading; }
    td.justification = ParagraphJustification.CENTER_JUSTIFY;
    prop.setValue(td);
    l.property('ADBE Transform Group').property('ADBE Position').setValue([960, o.y || 540]);
    if (o.name) l.name = o.name;
    return l;
  }

  function sombra(layer, color, opac, suav) {
    var fx = layer.property('ADBE Effect Parade').addProperty('ADBE Drop Shadow');
    fx = layer.property('ADBE Effect Parade').property(layer.property('ADBE Effect Parade').numProperties);
    fx.property(1).setValue(color);            // color
    fx.property(2).setValue(opac * 2.55);      // opacidad (0–255)
    fx.property(4).setValue(0);                // distancia
    fx.property(5).setValue(suav);             // suavidad
  }

  function opacidad(layer, keys) {
    var op = layer.property('ADBE Transform Group').property('ADBE Opacity');
    for (var i = 0; i < keys.length; i++) op.setValueAtTime(keys[i][0], keys[i][1]);
  }

  function solido(comp, color, nombre, dur, folder) {
    var l = comp.layers.addSolid(color, nombre, comp.width, comp.height, 1, dur || comp.duration);
    if (folder) l.source.parentFolder = folder;
    return l;
  }

  // Ken Burns que nunca muestra el borde: la deriva crece al mismo ritmo que la escala.
  var GIRO = 0;
  function kenBurns(layer, item, t0, t1, empuje) {
    var tr = layer.property('ADBE Transform Group');
    var cover = Math.max(1920 / item.width, 1080 / item.height) * 100;
    var k = empuje ? KB_EMPUJE : KB;
    var dirs = [[1, -1], [-1, 1], [1, 1], [-1, -1]];
    var d = dirs[GIRO++ % 4];
    var fx = empuje ? 0 : d[0] * DERIVA[0], fy = empuje ? 0 : d[1] * DERIVA[1];
    tr.property('ADBE Scale').setValueAtTime(t0, [cover, cover]);
    tr.property('ADBE Scale').setValueAtTime(t1, [cover * k, cover * k]);
    tr.property('ADBE Position').setValueAtTime(t0, [960, 540]);
    tr.property('ADBE Position').setValueAtTime(t1, [960 + fx, 540 + fy]);
  }

  // Placa: precomp con papel blanco y texto serif en tinta negra.
  function placa(nombre, p, dur, folder, solidos) {
    var c = app.project.items.addComp(nombre, 1920, 1080, 1, dur, 24);
    c.parentFolder = folder;
    c.bgColor = PAPEL;
    solido(c, PAPEL, 'Papel', dur, solidos);
    var conKicker = p.kicker && p.kicker.length;
    var conBajada = p.bajada && p.bajada.length;
    if (conKicker) texto(c, p.kicker.toUpperCase(), {size: 34, tracking: 300, color: TINTA_SUAVE, y: 450, name: 'Capítulo'});
    texto(c, p.titulo, {size: conKicker ? 112 : 104, tracking: 60, y: conKicker ? 580 : (conBajada ? 520 : 560), name: 'Título'});
    if (conBajada) texto(c, p.bajada, {font: SERIF_IT, size: 46, tracking: 120, color: TINTA_SUAVE, y: 640, name: 'Bajada'});
    return c;
  }

  function marcador(comp, t, dur, txt) {
    var m = new MarkerValue(txt);
    m.duration = dur;
    comp.markerProperty.setValueAtTime(t, m);
  }

  function guia(comp, solidos) {
    var g = solido(comp, [0.5, 0.5, 0.5], 'GUÍA · cuadrícula', comp.duration, solidos);
    g.property('ADBE Effect Parade').addProperty('ADBE Grid');
    g.property('ADBE Transform Group').property('ADBE Opacity').setValue(45);
    g.guideLayer = true; g.enabled = false;
    var t = texto(comp, '00:00:00:00', {font: SANS, size: 30, color: [1, 1, 1], y: 1040, name: 'GUÍA · código de tiempo y unidad'});
    t.property('ADBE Text Properties').property('ADBE Text Document').expression =
      'var m=thisComp.marker, s="";\n' +
      'if (m.numKeys>0){var k=m.nearestKey(time).index; if(m.key(k).time>time && k>1) k--; s=m.key(k).comment.split(" — ")[0];}\n' +
      'timeToTimecode(time) + "    " + s;';
    sombra(t, [0, 0, 0], 90, 8);
    t.guideLayer = true; t.enabled = false;
  }

  // Subtítulos quemados: Helvetica Neue Medium (o Avenir) de 54 px (≈ 5 % del alto), blanco con
  // contorno oscuro de 7 px y sombra suave, máximo dos líneas, centrados abajo dentro del área segura.
  // Las cartas (voz lectora) van en cursiva. Cada uno es una capa de texto editable dentro de la
  // precomposición «SUBTÍTULOS · …», que entra como una sola capa «SUBTÍTULOS» (se apaga con el ojo).
  var SUB_FONT = elegirFuente(['HelveticaNeue-Medium', 'AvenirNext-Medium', 'Helvetica-Bold', 'ArialMT']);
  var SUB_IT = elegirFuente(['HelveticaNeue-MediumItalic', 'AvenirNext-MediumItalic', 'Helvetica-Oblique', 'Arial-ItalicMT']);
  var SUB_PX = 54, SUB_LEAD = 66, SUB_BASE = Math.round(1080 * 0.905);
  function pad3(n) { return (n < 10 ? '00' : (n < 100 ? '0' : '')) + n; }
  function capaSubtitulos(nombre, subs, dur, folder) {
    var c = app.project.items.addComp('SUBTÍTULOS · ' + nombre, 1920, 1080, 1, dur, 24);
    c.parentFolder = folder;
    for (var k = 0; k < subs.length; k++) {
      var sb = subs[k];
      var l = c.layers.addText(sb.lineas.join('\r'));
      var prop = l.property('ADBE Text Properties').property('ADBE Text Document');
      var td = prop.value;
      td.resetCharStyle(); td.resetParagraphStyle();
      td.font = sb.cursiva ? SUB_IT : SUB_FONT;
      td.fontSize = SUB_PX;
      td.applyFill = true; td.fillColor = [1, 1, 1];
      td.applyStroke = true; td.strokeColor = [0.04, 0.04, 0.04]; td.strokeWidth = 7; td.strokeOverFill = false;
      td.tracking = 0;
      td.autoLeading = false; td.leading = SUB_LEAD;
      td.justification = ParagraphJustification.CENTER_JUSTIFY;
      prop.setValue(td);
      l.property('ADBE Transform Group').property('ADBE Position').setValue([960, SUB_BASE - (sb.lineas.length - 1) * SUB_LEAD]);
      sombra(l, [0, 0, 0], 85, 24);
      l.inPoint = sb.entra; l.outPoint = Math.min(sb.sale, dur);
      l.name = 'SUB ' + pad3(k + 1) + ' · ' + (sb.quien || '') + (sb.cursiva ? ' (cursiva)' : '');
    }
    return c;
  }
  function gananciaVoz(layer, D) {
    var g = D.musica && typeof D.musica.voz_db === 'number' ? D.musica.voz_db : 0;
    if (g) layer.property('ADBE Audio Group').property('ADBE Audio Levels').setValue([g, g]);
  }

  // ---------- un capítulo ----------
  function capitulo(D) {
    var raiz = carpeta(D.nombre);
    var fImg = carpeta('Imágenes', raiz), fAud = carpeta('Audio', raiz), fPla = carpeta('Placas', raiz);
    var fSol = carpeta('Sólidos', raiz);
    var comp = app.project.items.addComp(D.comp, D.ancho, D.alto, 1, D.duracion, D.fps);
    comp.parentFolder = raiz;
    comp.bgColor = PAPEL;
    solido(comp, PAPEL, 'Papel (fondo)', D.duracion, fSol);

    var U = D.unidades, i, j, k;
    var negros = [[0, 0]];
    var nCuadros = 0, nVoces = 0, nPlacas = 0;

    // 1) imágenes y placas, en orden (cada capa nueva queda arriba de las anteriores)
    for (i = 0; i < U.length; i++) {
      var u = U[i], prev = i > 0 ? U[i - 1] : null;
      var entraFundido = prev && prev.transicion.tipo === 'fundido' ? prev.transicion.dur : 0;
      var saleFundido = u.transicion.tipo === 'fundido' ? u.transicion.dur : 0;
      if (u.placa) {
        var pc = placa('Placa · U' + pad2(u.n) + ' · ' + u.placa.titulo, u.placa, u.dur, fPla, fSol);
        var pl = comp.layers.add(pc);
        pl.startTime = u.entra; pl.inPoint = u.entra; pl.outPoint = u.sale;
        pl.name = 'PLACA · U' + pad2(u.n) + ' · ' + u.placa.titulo;
        opacidad(pl, [[u.entra, 0], [u.entra + 0.6, 100]]);
        nPlacas++;
      }
      for (j = 0; j < u.cuadros.length; j++) {
        var q = u.cuadros[j];
        var it = importar(q.img, fImg);
        if (!it) continue;
        var L = comp.layers.add(it);
        var t0 = q.entra, t1 = q.sale;
        // primer cuadro de la unidad que entra con fundido encadenado: empieza antes y funde
        if (j === 0 && entraFundido) t0 = q.entra - entraFundido / 2;
        // cuadro que sigue en pantalla mientras entra el próximo (disolvencia o fundido)
        var cola = 0;
        if (j < u.cuadros.length - 1) cola = DISOLVENCIA;
        else if (saleFundido) cola = saleFundido / 2;
        L.startTime = 0;
        L.inPoint = Math.max(0, t0);
        L.outPoint = Math.min(D.duracion, t1 + cola);
        L.name = 'U' + pad2(u.n) + (u.cuadros.length > 1 ? String.fromCharCode(97 + j) : '') + ' · ' + it.name;
        kenBurns(L, it, L.inPoint, L.outPoint, u.empuje);
        if (j > 0) opacidad(L, [[q.entra, 0], [q.entra + DISOLVENCIA, 100]]);
        else if (entraFundido) opacidad(L, [[L.inPoint, 0], [L.inPoint + entraFundido, 100]]);
        if (q.texto) {
          var ov = texto(comp, q.texto, {font: SERIF_IT, size: 74, tracking: 80, y: 1080 * 0.17,
            name: 'RÓTULO · U' + pad2(u.n) + ' · ' + q.texto});
          sombra(ov, [1, 1, 1], 100, 40);
          sombra(ov, [1, 1, 1], 100, 12);
          ov.inPoint = q.entra; ov.outPoint = q.sale;
          opacidad(ov, [[q.entra, 0], [q.entra + 0.8, 100]]);
        }
        nCuadros++;
      }
      // fecha: aparece a 0,9 s de empezar la unidad, como en el storyboard; va arriba (abajo están los subtítulos)
      if (u.fecha) {
        var fl = texto(comp, u.fecha, {size: 66, tracking: 140, y: 1080 * 0.13, name: 'FECHA · U' + pad2(u.n) + ' · ' + u.fecha});
        sombra(fl, [1, 1, 1], 100, 40);
        sombra(fl, [1, 1, 1], 100, 12);
        fl.inPoint = u.entra; fl.outPoint = u.sale;
        opacidad(fl, [[u.entra + 0.9, 0], [u.entra + 2.1, 100]]);
        nPlacas++;
      }
      // negros
      if (i === 0 && /^negro/i.test(u.plano)) negros = [[0, 100], [1.5, 0]];
      if (u.transicion.tipo === 'negro') {
        var X = u.transicion.dur;
        negros.push([u.sale - X, 0], [u.sale, 100], [u.sale + X, 0]);
      } else if (u.transicion.tipo === 'final_negro') {
        negros.push([u.sale - 1.4, 0], [u.sale - 0.2, 100, 'hold']);
        if (u.sale < D.duracion - 0.01) negros.push([u.sale, 0]);
      }
    }

    // 2) capa única de negros
    var N = solido(comp, [0, 0, 0], 'NEGRO · fundidos', D.duracion, fSol);
    N.name = 'NEGRO · fundidos';
    var nop = N.property('ADBE Transform Group').property('ADBE Opacity');
    for (k = 0; k < negros.length; k++) nop.setValueAtTime(negros[k][0], negros[k][1]);
    for (k = 0; k < negros.length; k++) {
      if (negros[k][2] === 'hold') {
        var idx = nop.nearestKeyIndex(negros[k][0]);
        nop.setInterpolationTypeAtKey(idx, nop.keyInInterpolationType(idx), KeyframeInterpolationType.HOLD);
      }
    }

    // 3) voces, efectos y subtítulos
    for (i = 0; i < U.length; i++) {
      for (j = 0; j < U[i].voces.length; j++) {
        var v = U[i].voces[j];
        if (!v.archivo) { log('⚠ U' + pad2(U[i].n) + ' «' + v.texto + '» no tiene audio'); continue; }
        var a = importar(v.archivo, fAud);
        if (!a) continue;
        var al = comp.layers.add(a);
        al.startTime = v.entra;
        al.name = 'VOZ · U' + pad2(U[i].n) + ' · ' + v.quien;
        gananciaVoz(al, D);
        nVoces++;
      }
      for (j = 0; j < U[i].sfx.length; j++) {
        var s = U[i].sfx[j];
        var sa = importar(sfxRuta(D, s.tipo), fAud);
        if (!sa) continue;
        var sl = comp.layers.add(sa);
        sl.startTime = s.entra;
        sl.name = 'SFX · U' + pad2(U[i].n) + ' · ' + s.tipo;
      }
    }

    // 3b) «MÚSICA (del dueño)»: la música separada de su exportación (datos `musica`, con ducking bajo
    //     las voces) o, si no está, un segundo de silencio en bucle para pegarla a mano.
    var mu = null;
    if (D.musica && D.musica.archivo) {
      mu = importar(D.musica.archivo, fAud);
      if (mu) mu.name = 'MÚSICA (del dueño) · ' + mu.name;
    }
    if (!mu) {
      var mf = File(sfxRuta(D, 'silencio_1s').charAt(0) === '/' ? sfxRuta(D, 'silencio_1s') : abs(sfxRuta(D, 'silencio_1s')));
      if (mf.exists) {
        mu = app.project.importFile(new ImportOptions(mf));
        mu.parentFolder = fAud;
        mu.name = 'MÚSICA (del dueño) · silencio para reemplazar';
        mu.mainSource.loop = Math.ceil(D.duracion) + 1;
      } else log('⚠ falta sfx/silencio_1s.wav: no se armó la pista «MÚSICA (del dueño)»');
    }
    if (mu) {
      var ml = comp.layers.add(mu);
      ml.startTime = 0; ml.outPoint = Math.min(D.duracion, ml.outPoint);
      ml.name = 'MÚSICA (del dueño)';
      ml.moveToEnd();
      if (D.musica && D.musica.ducking) {
        var lv = ml.property('ADBE Audio Group').property('ADBE Audio Levels');
        var g = D.musica.ganancia_db || 0;
        for (var dk = 0; dk < D.musica.ducking.length; dk++) {
          var kk = D.musica.ducking[dk], db = g + kk[1];
          lv.setValueAtTime(kk[0], [db, db]);
        }
        log('· ' + D.comp + ': música con ' + D.musica.ducking.length + ' claves de ducking');
      }
    }

    // 3c) subtítulos
    if (D.subtitulos && D.subtitulos.length) {
      var fSub = carpeta('SUBTÍTULOS', raiz);
      var scomp = capaSubtitulos(D.comp, D.subtitulos, D.duracion, fSub);
      var slay = comp.layers.add(scomp);
      slay.name = 'SUBTÍTULOS';
      log('· ' + D.comp + ': ' + D.subtitulos.length + ' subtítulos (' + SUB_FONT + ', ' + SUB_PX + ' px)');
    }

    // 4) marcadores y guía
    for (i = 0; i < U.length; i++) {
      var resumen = U[i].placa ? 'Placa: ' + U[i].placa.titulo : U[i].plano;
      if (resumen.length > 90) resumen = resumen.substr(0, 88) + '…';
      marcador(comp, U[i].entra, U[i].dur, 'U' + pad2(U[i].n) + ' · ' + U[i].tc + ' — ' + resumen);
    }
    guia(comp, fSol);

    log('· ' + D.comp + ': ' + U.length + ' unidades, ' + nCuadros + ' cuadros, ' + nVoces + ' voces, ' +
      nPlacas + ' placas y fechas, ' + D.duracion + ' s');
    return {comp: comp, raiz: raiz, fImg: fImg, fAud: fAud, fPla: fPla, fSol: fSol};
  }

  // ---------- finales del capítulo 3 ----------
  function finales(D, C) {
    var F = D.finales, fFin = carpeta('Finales', C.raiz);
    var letras = ['A', 'B', 'C'], out = {};
    var e = F.entrada;
    for (var x = 0; x < letras.length; x++) {
      var L = letras[x], f = F.finales[L];
      if (!f) continue;
      // a) el final solo (lo que sigue a la unidad 49)
      var c = app.project.items.addComp('Final ' + f.nombre, 1920, 1080, 1, f.dur, 24);
      c.parentFolder = fFin; c.bgColor = [0, 0, 0];
      for (var i = 0; i < f.secuencia.length; i++) {
        var s = f.secuencia[i];
        if (s.tipo === 'imagen') {
          var it = importar(s.img, C.fImg);
          if (!it) continue;
          var l = c.layers.add(it);
          l.inPoint = s.entra; l.outPoint = Math.min(f.dur, s.sale + (i < f.secuencia.length - 1 && f.secuencia[i + 1].tipo === 'imagen' ? DISOLVENCIA : 0));
          l.name = 'Cuadro ' + (i + 1) + ' · ' + it.name;
          kenBurns(l, it, l.inPoint, l.outPoint, s.empuje);
          if (i > 0) opacidad(l, [[s.entra, 0], [s.entra + DISOLVENCIA, 100]]);
        } else if (s.tipo === 'negro') {
          var n = solido(c, [0, 0, 0], 'Negro', f.dur, C.fSol);
          n.inPoint = s.entra; n.outPoint = s.sale; n.name = 'NEGRO';
          opacidad(n, [[s.entra, 0], [s.entra + 0.4, 100]]);
          if (s.sfx) {
            var nom = s.sfx === 'drum' ? 'tambor' : (s.sfx === 'pen' ? 'pluma' : s.sfx);
            var sa = importar(sfxRuta(D, nom), C.fAud);
            if (sa) { var sl = c.layers.add(sa); sl.startTime = s.entra + (nom === 'tambor' ? 0.5 : 0.15); sl.name = 'SFX · ' + nom; }
          }
        } else if (s.tipo === 'placa') {
          var pc = placa('Placa · Final ' + L + ' · ' + s.placa.titulo, s.placa, s.dur, C.fPla, C.fSol);
          var pl = c.layers.add(pc);
          pl.startTime = s.entra; pl.inPoint = s.entra; pl.outPoint = s.sale; pl.name = 'PLACA · ' + s.placa.titulo;
        }
      }
      marcador(c, 0, f.dur, 'Final ' + f.nombre);
      // b) para comparar: la entrada («Ahora le toca contestar») + el final
      var cc = app.project.items.addComp('Comparar · Final ' + L + ' con entrada', 1920, 1080, 1, e.dur + f.dur, 24);
      cc.parentFolder = fFin; cc.bgColor = PAPEL;
      var ei = importar(e.img, C.fImg);
      if (ei) { var el = cc.layers.add(ei); el.outPoint = e.dur; el.name = 'Entrada · ' + ei.name; kenBurns(el, ei, 0, e.dur, false); }
      var ea = importar(e.audio, C.fAud);
      if (ea) { var eal = cc.layers.add(ea); eal.startTime = e.audio_entra; eal.name = 'VOZ · ' + e.quien; gananciaVoz(eal, D); }
      var fl = cc.layers.add(c); fl.startTime = e.dur;
      marcador(cc, 0, e.dur, 'Entrada (U49) — ' + e.quien + ': ' + e.texto);
      marcador(cc, e.dur, f.dur, 'Final ' + f.nombre);
      if (e.subtitulos && e.subtitulos.length) {
        var cs = cc.layers.add(capaSubtitulos('Final ' + L + ' con entrada', e.subtitulos, e.dur + f.dur, fFin));
        cs.name = 'SUBTÍTULOS';
      }
      out[L] = {comp: c, comparar: cc};
      // c) capítulo completo con este final (B y C; el A es la composición principal)
      if (L !== 'A') {
        var corte = F.corte_en;
        var full = app.project.items.addComp('Cap3 · Lo que se reclama (final ' + L + ')', 1920, 1080, 1, corte + f.dur, 24);
        full.parentFolder = fFin; full.bgColor = PAPEL;
        var base = full.layers.add(C.comp); base.outPoint = corte; base.name = 'Cap3 hasta la U49';
        var fin = full.layers.add(c); fin.startTime = corte; fin.name = 'Final ' + L;
        for (var u = 0; u < D.unidades.length && D.unidades[u].n <= 49; u++) {
          var U = D.unidades[u];
          var r = U.placa ? 'Placa: ' + U.placa.titulo : U.plano;
          if (r.length > 90) r = r.substr(0, 88) + '…';
          marcador(full, U.entra, U.dur, 'U' + pad2(U.n) + ' · ' + U.tc + ' — ' + r);
        }
        marcador(full, corte, f.dur, 'Final ' + f.nombre);
        out[L].completo = full;
      }
      log('· final ' + L + ': ' + f.dur + ' s');
    }
    return out;
  }

  // ---------- armado ----------
  app.beginSuppressDialogs();
  try {
    if (app.project) app.project.close(CloseOptions.DO_NOT_SAVE_CHANGES);
    app.newProject();
    app.project.bitsPerChannel = 8;
    var c1 = leerJSON(DATOS + 'cap1.json');
    var c2 = leerJSON(DATOS + 'cap2.json');
    var C1 = capitulo(c1);
    var C2 = capitulo(c2);
    if (c2.finales) finales(c2, C2);
    app.project.save(AEP);
    log('· guardado ' + AEP.fsName);
  } catch (err) {
    log('✗ ' + err.toString() + ' (línea ' + err.line + ')');
  } finally {
    app.endSuppressDialogs(false);
  }
})();
