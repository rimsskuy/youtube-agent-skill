// node --test directed.test.mjs  (tanpa WebGL: menguji angka, bukan gambar)
import test from 'node:test';
import assert from 'node:assert/strict';
import { landing, hopRipple, followThrough, shadowGrow, cameraShake, dustRing } from './directed.js';

const FPS = 60;

test('baris 2: satu gravitasi, pelan di atas, paling cepat saat menyentuh tanah', () => {
  const L = landing({ fps: FPS, height: 6, fallFrames: 30 });
  assert.equal(L.at(0).y, 6);
  assert.equal(L.at(30).y, 0);
  const v = f => L.at(f).y - L.at(f + 1).y;          // jarak turun per frame
  assert.ok(v(1) < v(15) && v(15) < v(29), 'kecepatan harus terus naik');
});

test('baris 3: squash 15% dan tahan tepat 7 frame setelah benturan', () => {
  const L = landing({ fps: FPS, height: 6, fallFrames: 30, squash: 0.15, freezeFrames: 7 });
  for (let f = 30; f < 37; f++) assert.equal(L.at(f).sy, 0.85, `frame ${f}`);
  assert.notEqual(L.at(37).sy, 0.85);
  assert.ok(L.at(30).sx > 1, 'volume dijaga: melebar saat memipih');
});

test('baris 6: tahan jongkok 1 detik lalu bangkit pelan sampai normal', () => {
  const L = landing({ fps: FPS, height: 6, fallFrames: 30, freezeFrames: 7, crouchSec: 1, riseSec: 0.6 });
  const crouchEnd = 30 + 7 + FPS;
  assert.ok(L.at(30 + 7 + 10).sy < 1 && L.at(crouchEnd - 1).sy < 1);
  assert.ok(Math.abs(L.at(crouchEnd + 0.6 * FPS + 5).sy - 1) < 1e-9);
  assert.ok(L.at(crouchEnd + 10).sy < L.at(crouchEnd + 20).sy, 'bangkit naik terus');
});

test('baris 1: bayangan mulai tumbuh 10 frame sebelum mendarat dan penuh saat mendarat', () => {
  assert.equal(shadowGrow(19, 30, 10), 0);
  assert.ok(shadowGrow(25, 30, 10) > 0 && shadowGrow(25, 30, 10) < 1);
  assert.equal(shadowGrow(30, 30, 10), 1);
});

test('guncangan kamera 20 px di frame benturan lalu mereda', () => {
  const s0 = cameraShake(0, { px: 20, decayFrames: 8 });
  assert.equal(Math.hypot(s0.x, s0.y), 20);
  assert.ok(Math.hypot(...Object.values(cameraShake(4, { px: 20, decayFrames: 8 }))) < 20);
  assert.deepEqual(cameraShake(8, { px: 20, decayFrames: 8 }), { x: 0, y: 0 });
});

test('baris 4: cincin debu membesar lalu memudar', () => {
  const a = dustRing(2, { frames: 14, r0: 0.3, r1: 2.2 }), b = dustRing(10, { frames: 14, r0: 0.3, r1: 2.2 });
  assert.ok(b.r > a.r && b.opacity < a.opacity);
  assert.equal(dustRing(14, { frames: 14 }).opacity, 0);
});

test('baris 5: semua benda meloncat, yang dekat lebih dulu, yang jauh lebih kecil', () => {
  const near = hopRipple(1, { delayPerUnit: 2, amp: 0.5 }), far = hopRipple(4, { delayPerUnit: 2, amp: 0.5 });
  assert.ok(near.delay < far.delay && near.peak > far.peak);
  assert.equal(near.at(near.delay - 1), 0);
  assert.ok(near.at(near.delay + 4) > 0);
});

test('follow-through: benda gantung terus berayun setelah tubuh berhenti lalu mereda', () => {
  const ft = followThrough({ stiffness: 120, damping: 6 });
  const seq = []; let x = 0;
  for (let f = 0; f < 240; f++) { x = ft.step(f < 30 ? 1 : 0, 1 / 60); seq.push(x); }
  const after = seq.slice(31, 120);
  assert.ok(after.some(v => v < 0) && after.some(v => v > 0), 'harus melewati nol (berayun)');
  assert.ok(Math.abs(seq[239]) < 0.02, 'akhirnya diam');
});

test('antisipasi: turun dulu berlawanan arah sebelum aksi, lalu lepas', async () => {
  const { anticipation } = await import('./directed.js');
  assert.equal(anticipation(0), 0);
  assert.ok(anticipation(4) < 0 && anticipation(7) < anticipation(4));
  assert.equal(anticipation(8), 0);
});

test('follow-through: langkah pertama tidak melonjak, dt 0 tidak merusak', async () => {
  const { followThrough, shadowGrow } = await import('./directed.js');
  const ft = followThrough();
  assert.equal(ft.step(3, 1 / 60), 0);
  assert.ok(Number.isFinite(ft.step(3, 0)));
  assert.equal(shadowGrow(30, 30, 0), 1);
  assert.equal(shadowGrow(29, 30, 0), 0);
});
