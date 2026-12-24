// usage: node render-mascot.mjs [outDir]  -> BIMO pose + expression sheet from the Blender GLB (three.js)
import http from 'http';
import fs from 'fs';
import path from 'path';
import puppeteer from 'puppeteer-core';

const outDir = process.argv[2] || 'mascot/three';
const root = path.resolve('.');
const types = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript' };
const server = http.createServer((req, res) => {
  const p = path.join(root, decodeURIComponent(req.url.split('?')[0]));
  fs.readFile(p, (e, d) => { if (e) { res.writeHead(404); res.end(); return; } res.writeHead(200, { 'Content-Type': types[path.extname(p)] || 'application/octet-stream' }); res.end(d); });
}).listen(8766);

const browser = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: true,
  args: ['--no-sandbox', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--disable-dev-shm-usage'] });
const page = await browser.newPage();
page.on('pageerror', e => console.log('[pageerror]', e.message));
await page.setViewport({ width: 1024, height: 1024 });
await page.goto('http://localhost:8766/mascot.html');
await page.waitForFunction('window.ready === true', { timeout: 60000 });
fs.mkdirSync(outDir, { recursive: true });

const shots = [
  ['turn-front', { rot: 0 }], ['turn-34', { rot: -0.6 }], ['turn-side', { rot: -Math.PI / 2 }], ['turn-back', { rot: Math.PI }],
  ['pose-hairswipe', { rot: -0.35, poseName: 'hairSwipe', face: 'smirk' }], ['pose-wave', { rot: -0.3, poseName: 'wave', face: 'smile' }],
  ['pose-shrug', { rot: 0.25, poseName: 'shrug', face: 'deadpan' }], ['pose-shocked', { rot: -0.2, poseName: 'shocked', face: 'surprised' }],
  ['hero', { rot: -0.45, face: 'cool', transparent: true }],
];
for (const e of ['cool', 'deadpan', 'smile', 'smirk', 'surprised', 'worried', 'sad', 'embarrassed', 'determined']) shots.push([`face-${e}`, { frame: 'head', face: e, rot: 0 }]);
for (const [name, o] of shots) {
  const d = await page.evaluate(o => window.shot(o), o);
  fs.writeFileSync(path.join(outDir, name + '.png'), Buffer.from(d.split(',')[1], 'base64'));
  console.log('rendered', name);
}
await browser.close(); server.close();
