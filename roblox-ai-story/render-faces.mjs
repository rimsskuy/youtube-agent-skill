// usage: node render-faces.mjs -> mascot/faces/face-<expr>.png (transparent decals, used by build-bimo.py)
import http from 'http';
import fs from 'fs';
import path from 'path';
import puppeteer from 'puppeteer-core';

const root = path.resolve('.');
const server = http.createServer((req, res) => {
  const p = path.join(root, decodeURIComponent(req.url.split('?')[0]));
  fs.readFile(p, (e, d) => { if (e) { res.writeHead(404); res.end(); return; } res.writeHead(200, { 'Content-Type': p.endsWith('.html') ? 'text/html' : 'text/javascript' }); res.end(d); });
}).listen(8767);
const browser = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: true, args: ['--no-sandbox'] });
const page = await browser.newPage();
page.on('pageerror', e => console.log('[pageerror]', e.message));
await page.goto('http://localhost:8767/mascot.html?faces');
await page.waitForFunction('window.faces', { timeout: 60000 });
const faces = await page.evaluate(() => window.faces);
fs.mkdirSync('mascot/faces', { recursive: true });
for (const [e, d] of Object.entries(faces)) fs.writeFileSync(`mascot/faces/face-${e}.png`, Buffer.from(d.split(',')[1], 'base64'));
console.log('faces:', Object.keys(faces).join(' '));
await browser.close(); server.close();
