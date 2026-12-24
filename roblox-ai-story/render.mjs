// usage: node render.mjs <out.mp4|stills> <fps> [startSec] [endSec] [tl.json]
import http from 'http';
import fs from 'fs';
import path from 'path';
import { spawn } from 'child_process';
import puppeteer from 'puppeteer-core';

const [, , out = 'out.mp4', fpsArg = '24', s0 = '0', s1 = '', tlFile = ''] = process.argv;
const fps = +fpsArg;
const root = path.resolve('.');
const types = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript' };
const server = http.createServer((req, res) => {
  const p = path.join(root, decodeURIComponent(req.url.split('?')[0]));
  fs.readFile(p, (e, d) => { if (e) { res.writeHead(404); res.end(); return; } res.writeHead(200, { 'Content-Type': types[path.extname(p)] || 'application/octet-stream' }); res.end(d); });
}).listen(8765);

const browser = await puppeteer.launch({
  executablePath: '/usr/bin/google-chrome', headless: true,
  args: ['--no-sandbox', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--disable-dev-shm-usage'],
});
const page = await browser.newPage();
page.on('console', m => console.log('[page]', m.text()));
page.on('pageerror', e => console.log('[pageerror]', e.message));
const VW = +(process.env.W || 720);   // sword.html renders natively at ?w=VW (2160 = 4K master)
await page.setViewport({ width: VW, height: Math.round(VW * 16 / 9) });
await page.goto(`http://localhost:8765/${process.env.PAGE || 'index.html'}?w=${VW}`);
await page.waitForFunction('window.ready === true', { timeout: 60000 });
let tl = null;
if (tlFile) { tl = JSON.parse(fs.readFileSync(tlFile, 'utf8')); await page.evaluate(o => window.setTL(o), tl); }
const total = s1 ? +s1 : (tl ? tl.total : 60);
const grab = t => page.evaluate(t => { window.renderAt(t); return document.querySelector('canvas').toDataURL('image/jpeg', 0.92); }, t);

if (out === 'stills') {
  const times = s0.split(',').map(Number);
  fs.mkdirSync('stills', { recursive: true });
  for (const t of times) { const d = await grab(t); fs.writeFileSync(`stills/t${t.toFixed(1)}.jpg`, Buffer.from(d.split(',')[1], 'base64')); console.log('still', t); }
} else {
  const start = +s0; const n = Math.round((total - start) * fps);
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', process.env.PRESET || 'veryfast', '-crf', process.env.CRF || '18', '-pix_fmt', 'yuv420p', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  const t0 = Date.now();
  for (let i = 0; i < n; i++) {
    const d = await grab(start + i / fps);
    const ok = ff.stdin.write(Buffer.from(d.split(',')[1], 'base64'));
    if (!ok) await new Promise(r => ff.stdin.once('drain', r));
    if (i % 48 === 0) console.log(`frame ${i}/${n}  ${((Date.now() - t0) / 1000 / (i + 1)).toFixed(2)}s/frame`);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r));
  console.log('done', out);
}
await browser.close(); server.close();
