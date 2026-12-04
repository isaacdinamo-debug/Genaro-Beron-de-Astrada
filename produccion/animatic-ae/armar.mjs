/**
 * armar.mjs — arma el animatic en After Effects y lo renderiza.
 *
 *   node animatic-ae/armar.mjs               extrae los datos, arma el .aep, saca stills y renderiza
 *   node animatic-ae/armar.mjs --solo-armar  sin render
 *   node animatic-ae/armar.mjs --solo-render renderiza el .aep que ya existe (por ejemplo, después
 *                                            de ajustarlo a mano en After Effects)
 *   node animatic-ae/armar.mjs --finales     además renderiza los finales A, B y C con su entrada
 *
 * Cómo maneja After Effects (lo mismo que EducaPlay-After-Effects/ae/run.mjs):
 *   · AppleScript `DoScript "$.evalFile(…)"`, NO `DoScriptFile` (con DoScriptFile AE no deja que
 *     el script escriba archivos);
 *   · AE no devuelve valores: el script escribe una marca y su LOG en archivos temporales;
 *   · si AE no responde, hay que tildar en AE Preferencias › Scripting y expresiones › «Permitir
 *     que los scripts escriban archivos y tengan acceso a la red», y cerrar cualquier diálogo.
 * El render usa aerender (no hace falta AE abierto) con las plantillas por defecto y después
 * ffmpeg lo pasa a MP4 H.264 + AAC.
 */
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {execFileSync, spawn, spawnSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';

const AQUI = path.dirname(fileURLToPath(import.meta.url));
const REPO = path.dirname(AQUI);
const AEP = path.join(AQUI, 'Beron_animatic.aep');
const RENDER = path.join(AQUI, 'render');
const REVISION = path.join(AQUI, 'revision');
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const flags = new Set(process.argv.slice(2));

export const aeApp = () => {
  if (process.env.AE_APP) return process.env.AE_APP;
  const apps = fs.readdirSync('/Applications').filter((f) => /^Adobe After Effects 20\d\d$/.test(f)).sort();
  if (!apps.length) throw new Error('No encontré After Effects en /Applications (definí AE_APP).');
  return apps[apps.length - 1];
};
export const aerender = () => process.env.AERENDER ?? path.join('/Applications', aeApp(), 'aerender');

const asStr = (s) => '"' + s.replace(/\\/g, '\\\\').replace(/"/g, '\\"') + '"';
const js = (v) => JSON.stringify(v);

export const runJsx = async (app, code, tmp, timeoutMs = 10 * 60 * 1000) => {
  const id = `${Date.now()}-${Math.random().toString(36).slice(2)}`;
  const f = path.join(tmp, `tmp-${id}.jsx`);
  const done = path.join(tmp, `tmp-${id}.done`);
  fs.writeFileSync(f, '﻿' + `try {\n${code}\n} finally {\n  var __d=new File(${js(done)});__d.open('w');__d.write('ok');__d.close();\n}\n`, 'utf8');
  try {
    execFileSync('osascript', ['-e', `tell application ${asStr(app)} to DoScript ${asStr(`$.evalFile(File(${js(f)}))`)}`], {stdio: 'pipe'});
    const t0 = Date.now();
    while (!fs.existsSync(done)) {
      if (Date.now() - t0 > timeoutMs) throw new Error('After Effects no terminó el script a tiempo.');
      await sleep(500);
    }
  } finally {
    fs.rmSync(f, {force: true});
    fs.rmSync(done, {force: true});
  }
};

export const ensureAE = async (app, tmp) => {
  const probe = path.join(tmp, 'ae-ok.txt');
  const ping = `var f=new File(${js(probe)});f.open('w');f.write(app.version);f.close();`;
  for (let i = 0; i < 40 && !fs.existsSync(probe); i++) {
    try {
      await runJsx(app, ping, tmp, 20 * 1000);
    } catch {
      if (i === 0) { console.log(`· abriendo ${app}…`); execFileSync('open', ['-a', app]); }
      await sleep(3000);
    }
  }
  if (!fs.existsSync(probe)) {
    throw new Error(`${app} no responde a scripts. En After Effects: Preferencias › Scripting y expresiones › ` +
      'tildar «Permitir que los scripts escriban archivos y tengan acceso a la red», y cerrar cualquier diálogo abierto.');
  }
  console.log(`· After Effects ${fs.readFileSync(probe, 'utf8')} listo`);
};

/** Cierra el proyecto abierto sólo si es el animatic o está vacío. */
export const closeOwn = async (app, tmp) => {
  const st = path.join(tmp, 'proy.txt');
  await runJsx(app, `
    var r='VACIO';
    if (app.project) { var f=app.project.file;
      if (f && f.name.indexOf('Beron_animatic')===0) r='PROPIO';
      else if (app.project.numItems>0) r='AJENO:'+(f?f.fsName:'(sin guardar)'); }
    var o=new File(${js(st)});o.encoding='UTF-8';o.open('w');o.write(r);o.close();
    if (r==='PROPIO'||r==='VACIO') { if (app.project) app.project.close(CloseOptions.DO_NOT_SAVE_CHANGES); }`, tmp);
  const r = fs.readFileSync(st, 'utf8');
  if (r.startsWith('AJENO')) throw new Error(`Hay otro proyecto abierto en AE (${r.slice(6)}). Guardalo y cerralo antes de armar.`);
};

/** Ducking de la música del dueño (musica.py, con el Python del entorno de Demucs que tiene numpy). */
export const ducking = () => {
  const venv = path.join(AQUI, '.venv-musica', 'bin', 'python');
  if (!fs.existsSync(path.join(AQUI, 'musica', 'cap1_musica.wav'))) {
    console.log('· sin musica/*.wav: la pista «MÚSICA (del dueño)» queda con silencio');
    return;
  }
  const py = fs.existsSync(venv) ? venv : 'python3';
  // si hay recorte (recorte.json), la música se edita primero para que dure lo mismo que el montaje
  execFileSync(py, [path.join(AQUI, 'musica.py'), 'recortar'], {stdio: 'inherit'});
  execFileSync(py, [path.join(AQUI, 'musica.py'), 'ducking'], {stdio: 'inherit'});
};

/**
 * Pasa el intermedio de aerender a MP4 H.264 + AAC normalizando a −16 LUFS integrados y −1,5 dBTP
 * (loudnorm en dos pasadas). Devuelve la medición final.
 */
export const LUFS = -16, TP = -1.5;
export const normalizar = (src, dest, vArgs) => {
  const r = require_loudnorm(src);
  const af = `loudnorm=I=${LUFS}:TP=${TP}:LRA=11:measured_I=${r.input_i}:measured_TP=${r.input_tp}:measured_LRA=${r.input_lra}:` +
    `measured_thresh=${r.input_thresh}:offset=${r.target_offset}:linear=true,aresample=48000`;
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', src, ...vArgs, '-af', af, '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
    '-movflags', '+faststart', dest]);
};
const require_loudnorm = (src) => {
  const out = spawnSync('ffmpeg', ['-hide_banner', '-i', src, '-vn', '-af', `loudnorm=I=${LUFS}:TP=${TP}:LRA=11:print_format=json`,
    '-f', 'null', '-'], {encoding: 'utf8'}).stderr;
  return JSON.parse(out.slice(out.lastIndexOf('{'), out.lastIndexOf('}') + 1));
};
export const medirLUFS = (file) => {
  const out = spawnSync('ffmpeg', ['-hide_banner', '-nostats', '-i', file, '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-'],
    {encoding: 'utf8'}).stderr;
  const I = /I:\s+(-?[\d.]+) LUFS/.exec(out.slice(out.lastIndexOf('Summary')));
  const P = /Peak:\s+(-?[\d.]+) dBFS/.exec(out.slice(out.lastIndexOf('Summary')));
  return {I: I ? Number(I[1]) : null, TP: P ? Number(P[1]) : null};
};

const leer = (id) => JSON.parse(fs.readFileSync(path.join(AQUI, 'datos', `${id}.json`), 'utf8'));

const armar = async () => {
  execFileSync('python3', [path.join(AQUI, 'extraer_datos.py')], {stdio: 'inherit'});
  ducking();
  const app = aeApp();
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'beron-ae-'));
  await ensureAE(app, tmp);
  await closeOwn(app, tmp);
  const logFile = path.join(tmp, 'log.txt');
  fs.rmSync(AEP, {force: true});
  console.log('▶ armando Beron_animatic.aep…');
  await runJsx(app, `
    $.global.BERON_REPO = ${js(REPO)};
    $.global.BERON_AEP = ${js(AEP)};
    $.global.BERON_DATOS = ${js(path.join(AQUI, 'datos'))};   // el motor de AE guarda los globales entre corridas
    try { $.evalFile(File(${js(path.join(AQUI, 'build_animatic.jsx'))})); }
    catch (err) { if (typeof LOG === 'undefined') LOG = []; LOG.push('✗ ' + err.toString() + ' (línea ' + err.line + ')'); }
    var o=new File(${js(logFile)});o.encoding='UTF-8';o.lineFeed='Unix';o.open('w');
    o.write((typeof LOG!=='undefined'?LOG:['✗ el constructor no dejó LOG']).join('\\n'));o.close();`, tmp);
  const log = fs.existsSync(logFile) ? fs.readFileSync(logFile, 'utf8').replace(/\r\n?/g, '\n') : '✗ sin LOG';
  fs.mkdirSync(REVISION, {recursive: true});
  fs.writeFileSync(path.join(REVISION, 'log.txt'), log + '\n');
  console.log(log.split('\n').map((l) => '  ' + l).join('\n'));
  if (/[✗]/.test(log) || !fs.existsSync(AEP)) throw new Error('El armado no pasó: mirá animatic-ae/revision/log.txt');

  // Stills de revisión: el medio de cada 4.ª unidad de cada capítulo → hoja de contacto.
  for (const id of ['cap1', 'cap2']) {
    const D = leer(id);
    const ts = D.unidades.filter((_, i) => i % Math.ceil(D.unidades.length / 12) === 0)
      .map((u) => Math.round(((u.entra + u.sale) / 2) * 24) / 24);
    const dir = path.join(REVISION, `stills-${id}`);
    fs.rmSync(dir, {recursive: true, force: true});
    fs.mkdirSync(dir, {recursive: true});
    const pngs = ts.map((t, i) => path.join(dir, `s${String(i).padStart(2, '0')}.png`));
    await runJsx(app, `
      var c=null; for (var i=1;i<=app.project.numItems;i++){var it=app.project.item(i); if (it instanceof CompItem && it.name===${js(D.comp)}) c=it;}
      if (c) { var ts=${js(ts)}, out=${js(pngs)}; for (var k=0;k<ts.length;k++) c.saveFrameToPng(ts[k], new File(out[k])); }`, tmp);
    const t0 = Date.now();
    while (Date.now() - t0 < 120000 && !pngs.every((p) => fs.existsSync(p) && fs.statSync(p).size > 0)) await sleep(1000);
    await sleep(1500);
    const got = pngs.filter((p) => fs.existsSync(p));
    if (got.length) {
      const cols = 3, w = 640, h = 360;
      const inputs = got.flatMap((p) => ['-i', p]);
      const sc = got.map((_, i) => `[${i}]scale=${w}:${h}[v${i}]`).join(';');
      const lay = got.map((_, i) => `${(i % cols) * w}_${Math.floor(i / cols) * h}`).join('|');
      execFileSync('ffmpeg', ['-y', '-loglevel', 'error', ...inputs, '-filter_complex',
        `${sc};${got.map((_, i) => `[v${i}]`).join('')}xstack=inputs=${got.length}:layout=${lay}:fill=white`,
        '-frames:v', '1', '-q:v', '4', path.join(REVISION, `contacto-${id}.jpg`)]);
      console.log(`· revision/contacto-${id}.jpg (${got.length} stills)`);
    }
    fs.rmSync(dir, {recursive: true, force: true});
  }
  fs.rmSync(tmp, {recursive: true, force: true});
};

/** aerender → archivo intermedio → ffmpeg a MP4 H.264 + AAC. */
const renderComp = (comp, nombre, timeoutS = 3600) => new Promise((resolve, reject) => {
  fs.mkdirSync(RENDER, {recursive: true});
  const work = fs.mkdtempSync(path.join(os.tmpdir(), 'beron-render-'));
  const out = path.join(work, 'salida.mov');
  const t0 = Date.now();
  console.log(`▶ render «${comp}»…`);
  const child = spawn(aerender(), ['-project', AEP, '-comp', comp, '-output', out], {stdio: ['ignore', 'pipe', 'pipe'], detached: true});
  let log = '';
  child.stdout.on('data', (d) => (log += d));
  child.stderr.on('data', (d) => (log += d));
  const timer = setTimeout(() => { try { process.kill(-child.pid, 'SIGKILL'); } catch {} }, timeoutS * 1000);
  child.on('close', () => {
    clearTimeout(timer);
    const got = fs.readdirSync(work).find((f) => f.startsWith('salida') && !f.endsWith('.log'));
    if (!got) {
      fs.writeFileSync(path.join(REVISION, `aerender-${nombre}.log`), log);
      return reject(new Error(`aerender no escribió nada para «${comp}» (log en revision/aerender-${nombre}.log)`));
    }
    const src = path.join(work, got);
    // Dos versiones: 1080p de calidad (el grano del lápiz pesa: ~50 MB por minuto, va a .gitignore)
    // y una liviana 720p que entra en git (< 90 MB por capítulo).
    const dest = path.join(RENDER, `${nombre}.mp4`);
    normalizar(src, dest, ['-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p']);
    fs.mkdirSync(path.join(RENDER, 'liviano'), {recursive: true});
    const liv = path.join(RENDER, 'liviano', `${nombre}_720p.mp4`);
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', dest, '-vf', 'scale=1280:720', '-c:v', 'libx264', '-preset', 'slow',
      '-crf', '28', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', liv]);
    const m = medirLUFS(dest);
    console.log(`    loudness ${m.I} LUFS integrados, pico ${m.TP} dBFS`);
    fs.rmSync(work, {recursive: true, force: true});
    console.log(`  ✓ render/${nombre}.mp4 (${Math.round((Date.now() - t0) / 1000)} s, intermedio ${path.extname(got)})`);
    resolve(dest);
  });
});

const main = async () => {
  if (!flags.has('--solo-render')) await armar();
  if (flags.has('--solo-armar')) return;
  if (!fs.existsSync(AEP)) throw new Error('No existe Beron_animatic.aep: corré primero sin --solo-render.');
  fs.mkdirSync(REVISION, {recursive: true});
  // --solo=cap2 renderiza un solo capítulo (por id interno; cap2 es el capítulo 3)
  const solo = [...flags].find((f) => f.startsWith('--solo='))?.slice(7);
  for (const id of ['cap1', 'cap2'].filter((i) => !solo || i === solo)) {
    const D = leer(id);
    await renderComp(D.comp, D.render);
  }
  if (flags.has('--finales')) {
    for (const L of ['A', 'B', 'C']) await renderComp(`Comparar · Final ${L} con entrada`, `cap3_final_${L}_con_entrada`, 900);
  }
};

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  main().catch((e) => { console.error(`\n✗ ${e.message}`); process.exit(1); });
}
