/**
 * empaquetar.mjs — arma el entregable autocontenido del animatic (capítulos 1 y 3).
 *
 *   node animatic-ae/empaquetar.mjs            todo: copiar recursos, armar el .aep, verificar, renderizar y comprimir
 *   node animatic-ae/empaquetar.mjs --sin-render   igual, pero copia los MP4 de animatic-ae/render en vez de renderizar
 *
 * Resultado (fuera de git): entregables/Beron_animatic_AE_caps1-3/ y entregables/Beron_animatic_AE_caps1-3.zip
 *
 *   Beron_animatic.aep        armado con build_animatic.jsx apuntando SOLO a archivos del paquete
 *   (Footage)/cap1/imagenes   cuadros del cap. 1 (originales en alta, 2688×1520)
 *   (Footage)/cap1/audio      voces del cap. 1
 *   (Footage)/cap3/imagenes   cuadros del cap. 3 (originales en alta; id interno cap2)
 *   (Footage)/cap3/audio      voces del cap. 3 y el tambor
 *   (Footage)/finales_cap3/A|B|C   cuadros de cada final (B suma la pluma)
 *   Fuentes/                  sólo un LEEME: Baskerville es de macOS y no se redistribuye
 *   Render/                   MP4 de los dos capítulos y de los tres finales con entrada
 *   Scripts/                  build_animatic.jsx y los datos con rutas del paquete, para regenerarlo
 *   LEEME.txt
 *
 * Verificación: copia el paquete a una carpeta temporal, esconde el original (lo renombra), abre la
 * copia en After Effects y recorre app.project.items: ningún recurso puede faltar ni apuntar fuera
 * de la copia. Después devuelve el nombre al original y borra la copia.
 */
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {execFileSync, spawn} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import {aeApp, aerender, runJsx, ensureAE, closeOwn, ducking, normalizar, medirLUFS} from './armar.mjs';

const AQUI = path.dirname(fileURLToPath(import.meta.url));
const REPO = path.dirname(AQUI);
const NOMBRE = 'Beron_animatic_AE_caps1-3';
// Carpeta de cada capítulo dentro del paquete (el id interno cap2 es el capítulo 3).
const CARP = {cap1: 'cap1', cap2: 'cap3'};
const ENTREG = path.join(REPO, 'entregables');
const PKG = path.join(ENTREG, NOMBRE);
const ZIP = path.join(ENTREG, `${NOMBRE}.zip`);
const FOOT = '(Footage)';
const flags = new Set(process.argv.slice(2));
const js = (v) => JSON.stringify(v);

const leer = (id) => JSON.parse(fs.readFileSync(path.join(AQUI, 'datos', `${id}.json`), 'utf8'));
const mmss = (s) => `${Math.floor(s / 60)}:${(s % 60).toFixed(1).padStart(4, '0')}`;
const peso = (p) => execFileSync('du', ['-sh', p], {encoding: 'utf8'}).split('\t')[0];

/** La mejor versión disponible: el original en alta de img/originales si existe. */
const mejor = (rel) => {
  const d = path.dirname(rel), n = path.basename(rel);
  const o = path.join(REPO, d, 'originales', n);
  return fs.existsSync(o) ? o : path.join(REPO, rel);
};

// ---------- 1. copiar recursos y reescribir los datos ----------
const copiar = () => {
  fs.rmSync(PKG, {recursive: true, force: true});
  fs.rmSync(ZIP, {force: true});
  const mapa = new Map();     // ruta del repo → ruta dentro del paquete
  const destinos = new Set();
  const poner = (rel, sub, src = null) => {
    if (mapa.has(rel)) return mapa.get(rel);
    const dst = path.posix.join(FOOT, sub, path.basename(rel));
    if (destinos.has(dst)) throw new Error(`dos recursos distintos irían a ${dst}`);
    destinos.add(dst);
    fs.mkdirSync(path.join(PKG, path.dirname(dst)), {recursive: true});
    fs.copyFileSync(src ?? path.join(REPO, rel), path.join(PKG, dst));
    mapa.set(rel, dst);
    return dst;
  };
  const subFinal = (img) => {
    const m = /^v([ABC])_/.exec(path.basename(img));
    return m ? `finales_cap3/${m[1]}` : null;
  };
  let altas = 0;
  const img = (rel, cap) => {
    const src = mejor(rel);
    if (!mapa.has(rel) && src !== path.join(REPO, rel)) altas++;
    return poner(rel, subFinal(rel) ?? `${CARP[cap]}/imagenes`, src);
  };

  fs.mkdirSync(path.join(PKG, 'Scripts', 'datos'), {recursive: true});
  for (const id of ['cap1', 'cap2']) {
    const D = leer(id);
    for (const u of D.unidades) {
      for (const q of u.cuadros) q.img = img(q.img, id);
      for (const v of u.voces) if (v.archivo) v.archivo = poner(v.archivo, `${CARP[id]}/audio`);
    }
    if (D.musica && D.musica.archivo) D.musica.archivo = poner(D.musica.archivo, 'musica');
    D.sfx_archivos = {silencio_1s: poner('animatic-ae/sfx/silencio_1s.wav', `${CARP[id]}/audio`)};
    if (D.finales) {
      const e = D.finales.entrada;
      e.img = img(e.img, id);
      e.audio = poner(e.audio, `${CARP[id]}/audio`);
      for (const f of Object.values(D.finales.finales)) for (const s of f.secuencia) if (s.img) s.img = img(s.img, id);
      Object.assign(D.sfx_archivos, {
        tambor: poner('animatic-ae/sfx/tambor.wav', 'cap3/audio'),
        pluma: poner('animatic-ae/sfx/pluma.wav', 'finales_cap3/B'),
      });
    }
    D.origen_paquete = 'Rutas relativas a la carpeta del paquete (generado por animatic-ae/empaquetar.mjs).';
    fs.writeFileSync(path.join(PKG, 'Scripts', 'datos', `${id}.json`), JSON.stringify(D, null, 1));
  }
  fs.copyFileSync(path.join(AQUI, 'build_animatic.jsx'), path.join(PKG, 'Scripts', 'build_animatic.jsx'));
  console.log(`· ${mapa.size} recursos copiados (${altas} imágenes en su original de alta resolución)`);
  return mapa.size;
};

// ---------- 2. armar el .aep dentro del paquete ----------
const armar = async (app, tmp) => {
  await closeOwn(app, tmp);
  const logFile = path.join(tmp, 'log.txt');
  await runJsx(app, `
    $.global.BERON_REPO = ${js(PKG)};
    $.global.BERON_DATOS = ${js(path.join(PKG, 'Scripts', 'datos'))};
    $.global.BERON_AEP = ${js(path.join(PKG, 'Beron_animatic.aep'))};
    try { $.evalFile(File(${js(path.join(PKG, 'Scripts', 'build_animatic.jsx'))})); }
    catch (err) { if (typeof LOG === 'undefined') LOG = []; LOG.push('✗ ' + err.toString() + ' (línea ' + err.line + ')'); }
    if (app.project) app.project.close(CloseOptions.DO_NOT_SAVE_CHANGES);
    var o=new File(${js(logFile)});o.encoding='UTF-8';o.lineFeed='Unix';o.open('w');
    o.write((typeof LOG!=='undefined'?LOG:['✗ el constructor no dejó LOG']).join('\\n'));o.close();`, tmp);
  const log = fs.readFileSync(logFile, 'utf8');
  console.log(log.split('\n').map((l) => '  ' + l).join('\n'));
  if (/✗/.test(log) || !fs.existsSync(path.join(PKG, 'Beron_animatic.aep'))) throw new Error('el armado del paquete no pasó');
  return log;
};

// ---------- 3. verificar en una copia, con el original escondido ----------
const verificar = async (app, tmp) => {
  const copia = fs.mkdtempSync(path.join(os.tmpdir(), 'beron-verif-'));
  const dir = path.join(copia, NOMBRE);
  execFileSync('ditto', [PKG, dir]);
  const oculto = PKG + '.oculto';
  const res = path.join(tmp, 'verif.json');
  fs.renameSync(PKG, oculto);
  try {
    await runJsx(app, `
      var r = {archivos: 0, faltan: 0, fuera: 0, solidos: 0, comps: 0, lista: []};
      app.beginSuppressDialogs();
      try {
        app.open(new File(${js(path.join(dir, 'Beron_animatic.aep'))}));
        var raiz = ${js(dir)};
        for (var i = 1; i <= app.project.numItems; i++) {
          var it = app.project.item(i);
          if (it instanceof CompItem) { r.comps++; continue; }
          if (!(it instanceof FootageItem)) continue;
          if (it.mainSource instanceof SolidSource) { r.solidos++; continue; }
          r.archivos++;
          var p = it.file ? it.file.fsName : '(sin archivo)';
          if (it.footageMissing) { r.faltan++; r.lista.push('FALTA ' + it.name + ' → ' + p); }
          else if (p.indexOf(raiz) !== 0) { r.fuera++; r.lista.push('FUERA ' + it.name + ' → ' + p); }
        }
        app.project.close(CloseOptions.DO_NOT_SAVE_CHANGES);
      } catch (e) { r.error = e.toString(); }
      app.endSuppressDialogs(false);
      var s = '{"archivos":' + r.archivos + ',"faltan":' + r.faltan + ',"fuera":' + r.fuera + ',"solidos":' + r.solidos +
        ',"comps":' + r.comps + ',"error":"' + (r.error || '') + '","lista":["' + r.lista.join('","').replace(/\\\\/g,'/') + '"]}';
      var o = new File(${js(res)}); o.encoding = 'UTF-8'; o.open('w'); o.write(s); o.close();`, tmp);
  } finally {
    fs.renameSync(oculto, PKG);
  }
  const R = JSON.parse(fs.readFileSync(res, 'utf8'));
  R.lista = R.lista.filter(Boolean);
  console.log(`· verificación en ${copia}: ${R.archivos} recursos de archivo, ${R.faltan} faltantes, ${R.fuera} fuera del paquete` +
    ` (${R.solidos} sólidos, ${R.comps} composiciones)${R.error ? ' · error: ' + R.error : ''}`);
  for (const l of R.lista) console.log('   ' + l);
  return {R, copia, dir};
};

// ---------- 4. render (desde la copia verificada) ----------
const render1 = (aep, comp, dest) => new Promise((resolve, reject) => {
  const work = fs.mkdtempSync(path.join(os.tmpdir(), 'beron-render-'));
  const t0 = Date.now();
  const child = spawn(aerender(), ['-project', aep, '-comp', comp, '-output', path.join(work, 'salida.mov')],
    {stdio: ['ignore', 'pipe', 'pipe'], detached: true});
  let log = '';
  child.stdout.on('data', (d) => (log += d));
  child.stderr.on('data', (d) => (log += d));
  const timer = setTimeout(() => { try { process.kill(-child.pid, 'SIGKILL'); } catch {} }, 3600 * 1000);
  child.on('close', () => {
    clearTimeout(timer);
    const got = fs.readdirSync(work).find((f) => f.startsWith('salida') && !f.endsWith('.log'));
    if (!got) return reject(new Error(`aerender no escribió «${comp}»: ${log.split('\n').filter((l) => /error/i.test(l)).slice(0, 3).join(' | ')}`));
    normalizar(path.join(work, got), dest, ['-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p']);
    fs.rmSync(work, {recursive: true, force: true});
    const m = medirLUFS(dest);
    console.log(`  ✓ Render/${path.basename(dest)} (${Math.round((Date.now() - t0) / 1000)} s; ${m.I} LUFS, pico ${m.TP} dBFS)`);
    resolve();
  });
});

const RENDERS = [
  ['Cap1 · El hijo de la viuda', 'cap1_hijo_de_la_viuda.mp4'],
  ['Cap3 · Lo que se reclama (final A)', 'cap3_lo_que_se_reclama.mp4'],
  ['Comparar · Final A con entrada', 'cap3_final_A_con_entrada.mp4'],
  ['Comparar · Final B con entrada', 'cap3_final_B_con_entrada.mp4'],
  ['Comparar · Final C con entrada', 'cap3_final_C_con_entrada.mp4'],
];

const renderizar = async (aep) => {
  const out = path.join(PKG, 'Render');
  fs.mkdirSync(out, {recursive: true});
  for (const [comp, file] of RENDERS) {
    const srt = path.join(AQUI, 'render', file.replace(/\.mp4$/, '.srt'));
    if (fs.existsSync(srt)) fs.copyFileSync(srt, path.join(out, path.basename(srt)));
    if (flags.has('--sin-render')) {
      fs.copyFileSync(path.join(AQUI, 'render', file), path.join(out, file));
      console.log(`  · Render/${file} copiado de animatic-ae/render`);
    } else {
      console.log(`▶ render «${comp}»…`);
      await render1(aep, comp, path.join(out, file));
    }
  }
};

// ---------- 5. LEEME ----------
const leeme = (fuentes) => {
  const c1 = leer('cap1'), c2 = leer('cap2');
  const F = c2.finales.finales, e = c2.finales.entrada, corte = c2.finales.corte_en;
  const dur = (p) => {
    try { return mmss(Number(execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], {encoding: 'utf8'}))); }
    catch { return '?'; }
  };
  const renders = RENDERS.map(([, f]) => {
    const p = path.join(PKG, 'Render', f);
    return fs.existsSync(p) ? `  ${f.padEnd(34)} ${dur(p).padStart(7)}  ${peso(p)}` : `  ${f} (falta)`;
  }).join('\n');
  const comps = [
    [c1.comp, c1.duracion, 'Capítulo 1, versión en flashback.'],
    [c2.comp, c2.duracion, 'Capítulo 3, guion v7, con el final A (el recomendado).'],
    ...['A', 'B', 'C'].map((L) => [`Final ${F[L].nombre}`, F[L].dur, `El final ${L} solo.`]),
    ...['A', 'B', 'C'].map((L) => [`Comparar · Final ${L} con entrada`, e.dur + F[L].dur, `La entrada («${e.texto}», U49) + el final ${L}.`]),
    ...['B', 'C'].map((L) => [`Cap3 · Lo que se reclama (final ${L})`, corte + F[L].dur, `El capítulo 3 completo con el final ${L}.`]),
  ].map(([n, d, t]) => `  ${n}\n      ${mmss(d)}  ·  ${t}`).join('\n');
  return `BERÓN DE ASTRADA · ANIMATIC CAPÍTULOS 1 Y 3 · PROYECTO DE AFTER EFFECTS
========================================================================

Generado el ${new Date().toISOString().slice(0, 10)}.

VERSIÓN
  Adobe After Effects 2026 (guardado con la versión ${fuentes.version}). No abre en versiones anteriores.

CÓMO ABRIRLO
  1. Copiá la carpeta completa (o descomprimí el .zip) donde quieras. No separes Beron_animatic.aep
     de la carpeta «(Footage)»: el proyecto encuentra cada archivo por su ruta relativa al .aep,
     igual que un proyecto hecho con «Archivo › Dependencias › Recopilar archivos».
  2. Doble clic en Beron_animatic.aep.
  3. Si avisa que falta una fuente, leé la sección TIPOGRAFÍA.
  Se verificó abriéndolo desde otra carpeta, con el original escondido: ${fuentes.archivos} recursos y
  ${fuentes.faltan} faltantes.

COMPOSICIONES (1920×1080, 24 fps)
${comps}

  En cada capítulo: un marcador de composición por unidad (número, código de tiempo y plano), las
  imágenes con un Ken Burns lento (100→106 %), las voces en capas aparte, la música del dueño en la
  capa «MÚSICA (del dueño)», una sola capa «NEGRO · fundidos» con todos los fundidos a negro, las
  placas como precomposiciones de texto, la capa «SUBTÍTULOS» (precomposición con una capa de texto
  por subtítulo, en la carpeta SUBTÍTULOS; se apaga con el ojo) y una guía de cuadrícula y código de
  tiempo (apagada, capa guía).

SUBTÍTULOS Y MEZCLA
  Subtítulos quemados en los MP4 y además en archivos .srt al lado de cada uno (Render/). Helvetica
  Neue Medium de 54 px (≈ 5 % del alto), blancos con contorno oscuro de 7 px y sombra suave, hasta dos
  líneas de 42 caracteres, centrados abajo; las cartas leídas van en cursiva. Los tiempos son los del
  sonido real de cada voz (sin el silencio inicial del MP3).
  Mezcla: la música va por delante. Ducking leve de 2,5 dB bajo las voces (6 dB donde la música
  separada conserva restos de las voces viejas) y las voces bajadas para quedar unos 3,5 dB debajo
  de los picos de la música (ver el nivel de cada capa VOZ). Todo normalizado a −16 LUFS integrados.

CARPETAS
  Beron_animatic.aep          el proyecto.
  (Footage)/cap1/imagenes     cuadros del capítulo 1, en su original de alta resolución (2688×1520).
  (Footage)/cap1/audio        voces del capítulo 1 (MP3).
  (Footage)/cap3/imagenes     cuadros del capítulo 3, en su original de alta resolución.
  (Footage)/cap3/audio        voces del capítulo 3 y el golpe de tambor del final A.
  (Footage)/finales_cap3/A    cuadros del final A (también los usa el capítulo 3 principal).
  (Footage)/finales_cap3/B    cuadros del final B y el sonido de la pluma.
  (Footage)/finales_cap3/C    cuadros del final C.
  (Footage)/musica            la música del dueño, separada de sus exportaciones con Demucs
                              (htdemucs_ft): cap1_musica.wav y cap2_musica.wav (la del capítulo 3). Va en la capa
                              «MÚSICA (del dueño)» de cada capítulo, con ducking bajo las voces.
  Fuentes/                    sólo una nota: la fuente no se incluye (ver TIPOGRAFÍA).
  Render/                     los MP4 (H.264 + AAC, 1080p, renderizados desde este mismo proyecto y
                              normalizados a −16 LUFS integrados, pico −1,5 dBTP):
${renders}
  Scripts/                    build_animatic.jsx y los datos (cap1.json y cap2.json, que es el capítulo 3) con las rutas del
                              paquete, para regenerar el proyecto.
  En total, ${fuentes.archivos} recursos: ${fuentes.imagenes} imágenes y ${fuentes.audios} audios.

TIPOGRAFÍA
  Placas, fechas y rótulos: ${fuentes.serif} (${fuentes.serifIt} para la bajada y el rótulo en cursiva).
  Subtítulos y guía: ${fuentes.sans}.
  Baskerville y Helvetica Neue vienen con macOS y su licencia no permite redistribuirlas, así que no
  están en Fuentes/. En una Mac abren tal cual. En Windows u otra máquina sin ellas, After Effects
  avisa y las reemplaza: cambiala a mano por una serif parecida (Libre Baskerville o Baskerville
  de Adobe Fonts) o, mejor, por Cormorant Garamond, la tipografía de los storyboards (Google Fonts,
  licencia SIL OFL). Si Cormorant Garamond está instalada al regenerar, el script la usa sola.

CÓMO REGENERARLO
  Desde la carpeta produccion/ del repo del proyecto (Genaro-Beron-de-Astrada), con After Effects 2026 abierto y
  «Preferencias › Scripting y expresiones › Permitir que los scripts escriban archivos y tengan
  acceso a la red» tildado:
      node animatic-ae/empaquetar.mjs              (recursos, .aep, verificación, render y .zip)
      node animatic-ae/empaquetar.mjs --sin-render (igual, copiando los MP4 ya renderizados)
  Sólo con este paquete: abrí un proyecto vacío y, en Archivo › Scripts › Ejecutar archivo de script,
  elegí Scripts/build_animatic.jsx después de definir en la consola de ExtendScript
      $.global.BERON_REPO  = "<esta carpeta>";
      $.global.BERON_DATOS = "<esta carpeta>/Scripts/datos";
      $.global.BERON_AEP   = "<esta carpeta>/Beron_animatic.aep";
  Ojo: regenerar reemplaza Beron_animatic.aep. Si lo ajustaste a mano, guardá antes una copia.
`;
};

// ---------- todo ----------
const main = async () => {
  execFileSync('python3', [path.join(AQUI, 'extraer_datos.py')], {stdio: 'inherit'});
  ducking();
  fs.mkdirSync(ENTREG, {recursive: true});
  copiar();
  fs.mkdirSync(path.join(PKG, 'Fuentes'), {recursive: true});
  const app = aeApp();
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'beron-pkg-'));
  await ensureAE(app, tmp);
  const version = fs.existsSync(path.join(tmp, 'ae-ok.txt')) ? fs.readFileSync(path.join(tmp, 'ae-ok.txt'), 'utf8') : '2026';
  const log = await armar(app, tmp);
  const {R, copia, dir} = await verificar(app, tmp);
  if (R.faltan || R.fuera || R.error || !R.archivos) throw new Error('la verificación de recursos no pasó');
  await renderizar(path.join(dir, 'Beron_animatic.aep'));
  fs.rmSync(copia, {recursive: true, force: true});

  const files = fs.readdirSync(path.join(PKG, FOOT), {recursive: true});
  const serif = (/tipografía serif: (\S+) \/ (\S+)/.exec(log) ?? [, 'Baskerville', 'Baskerville-Italic']);
  const info = {version, archivos: R.archivos, faltan: R.faltan, serif: serif[1], serifIt: serif[2], sans: 'HelveticaNeue-Medium',
    imagenes: files.filter((f) => /\.jpe?g$/i.test(f)).length, audios: files.filter((f) => /\.(mp3|wav)$/i.test(f)).length};
  const txt = leeme(info);
  fs.writeFileSync(path.join(PKG, 'LEEME.txt'), txt);
  fs.writeFileSync(path.join(AQUI, 'LEEME_entregable.txt'), txt);
  fs.writeFileSync(path.join(PKG, 'Fuentes', 'LEEME_fuentes.txt'),
    `No se incluyen fuentes: ${info.serif}, ${info.serifIt} y ${info.sans} son de macOS y su licencia no permite\n` +
    'redistribuirlas. En otra máquina, reemplazalas por Cormorant Garamond (Google Fonts, SIL OFL), la de los\n' +
    'storyboards, o por Libre Baskerville. Detalle en ../LEEME.txt.\n');
  fs.rmSync(path.join(PKG, 'Beron_animatic.aep registros'), {recursive: true, force: true});
  execFileSync('find', [PKG, '-name', '.DS_Store', '-delete']);
  execFileSync('zip', ['-r', '-X', '-q', ZIP, NOMBRE], {cwd: ENTREG});
  fs.rmSync(tmp, {recursive: true, force: true});
  console.log(`\n✓ ${path.relative(REPO, PKG)} (${peso(PKG)}) y ${path.relative(REPO, ZIP)} (${peso(ZIP)})`);
  console.log(`  ${R.archivos} recursos, ${R.faltan} faltantes`);
};

main().catch((e) => { console.error(`\n✗ ${e.message}`); process.exit(1); });
