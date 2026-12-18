import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
// Shared character + helper library. Used by scene.js (stories) and mascot sheets.
// ---------- helpers ----------
const lerp = (a, b, k) => a + (b - a) * k;
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const ease = k => k < 0.5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2;
const easeOut = k => 1 - Math.pow(1 - k, 3);
const prog = (t, a, b) => clamp((t - a) / (b - a));
const V = (x, y, z) => new THREE.Vector3(x, y, z);
const vlerp = (a, b, k) => a.clone().lerp(b, k);
function rnd(seed) { const x = Math.sin(seed * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

function mat(color, opts = {}) { return new THREE.MeshStandardMaterial({ color, roughness: 0.55, metalness: 0.0, ...opts }); }
function box(w, h, d, color, opts) { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), typeof color === 'object' && color.isMaterial ? color : mat(color, opts)); return m; }
function at(o, x, y, z) { o.position.set(x, y, z); return o; }

function canvasTex(w, h, draw) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  const g = c.getContext('2d'); draw(g, w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t;
}


function noiseTex(base, opts = {}) {
  const { size = 128, amt = 18, spots = 900, rep = 1, lines = null, seed = 1 } = opts;
  const t = canvasTex(size, size, (g, w, h) => {
    g.fillStyle = base; g.fillRect(0, 0, w, h);
    for (let i = 0; i < spots; i++) {
      const v = (rnd(i * 3.1 + seed) - 0.5) * amt * 2;
      g.fillStyle = v > 0 ? `rgba(255,255,255,${v / 255 * 2})` : `rgba(0,0,0,${-v / 255 * 2})`;
      const s = 1 + rnd(i + seed * 7) * 3; g.fillRect(rnd(i + 11 + seed) * w, rnd(i + 23 + seed) * h, s, s);
    }
    if (lines) lines(g, w, h);
  });
  if (rep !== 1) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep, rep); }
  return t;
}
const RB = (w, h, d, r = 0.12) => new RoundedBoxGeometry(w, h, d, 3, Math.min(r, w / 2 - 0.01, h / 2 - 0.01, d / 2 - 0.01));
function tmat(base, opts = {}) { return new THREE.MeshStandardMaterial({ map: noiseTex(base, opts), roughness: opts.rough ?? 0.85 }); }

// ---------- faces ----------
const SKIN = '#f1c39c';
function faceTex(expr, opts = {}) {
  return canvasTex(256, 256, (g, w, h) => {
    g.fillStyle = opts.skin || SKIN; g.fillRect(0, 0, w, h);
    g.fillStyle = '#111'; g.strokeStyle = '#111'; g.lineCap = 'round';
    const ey = 105, ex1 = 88, ex2 = 168;
    if (opts.monster) {
      // void face: near-black skin, two glowing eyes, dark mouth (bigger when yawning)
      g.fillStyle = '#0b0b12'; g.fillRect(0, 0, w, h);
      g.shadowColor = '#fff3a0'; g.shadowBlur = 24; g.fillStyle = '#fff6c8';
      [ex1, ex2].forEach(x => { g.beginPath(); g.ellipse(x, ey, 15, expr === 'closed' ? 3 : 19, 0, 0, Math.PI * 2); g.fill(); });
      g.shadowBlur = 0; g.fillStyle = '#2a0610';
      if (expr === 'yawn' || expr === 'surprised') { g.beginPath(); g.ellipse(128, 190, 26, 34, 0, 0, Math.PI * 2); g.fill(); }
      else { g.fillRect(104, 182, 48, 8); }
      return;
    }
    if (opts.freckles) {
      g.fillStyle = 'rgba(150,80,40,0.55)';
      [[62, 150], [74, 162], [52, 164], [194, 150], [182, 162], [204, 164]].forEach(([x, y]) => { g.beginPath(); g.arc(x, y, 4, 0, 7); g.fill(); });
      g.fillStyle = '#111';
    }
    if (expr === 'deadpan') {
      // half-lidded: pupils with a flat lid line on top
      [ex1, ex2].forEach(x => { g.beginPath(); g.ellipse(x, ey + 6, 13, 13, 0, 0, Math.PI * 2); g.fill(); });
      g.fillStyle = opts.skin || SKIN; [ex1, ex2].forEach(x => g.fillRect(x - 20, ey - 30, 40, 30));
      g.fillStyle = '#111'; g.lineWidth = 8; [ex1, ex2].forEach(x => { g.beginPath(); g.moveTo(x - 19, ey); g.lineTo(x + 19, ey); g.stroke(); });
      g.fillStyle = '#fff'; [ex1, ex2].forEach(x => { g.beginPath(); g.arc(x + 4, ey + 4, 4, 0, Math.PI * 2); g.fill(); }); g.fillStyle = '#111';
    } else if (expr === 'closed' || expr === 'yawn') {
      g.lineWidth = 9;
      [ex1, ex2].forEach(x => { g.beginPath(); g.arc(x, ey, 16, 0.15 * Math.PI, 0.85 * Math.PI); g.stroke(); });
    } else {
      const r = expr === 'surprised' ? 17 : 13, rh = expr === 'surprised' ? 22 : 20;
      [ex1, ex2].forEach(x => { g.beginPath(); g.ellipse(x, ey, r, rh, 0, 0, Math.PI * 2); g.fill(); });
      g.fillStyle = '#fff';
      [ex1, ex2].forEach(x => { g.beginPath(); g.arc(x + 4, ey - 7, 5, 0, Math.PI * 2); g.fill(); });
      g.fillStyle = '#111';
    }
    if (opts.brows) {
      // thick expressive brows: [inner y offset, outer y offset] per expression
      const B = { yawn: [-46, -36], smile: [-40, -42], neutral: [-38, -38], deadpan: [-30, -30], sad: [-44, -32], worried: [-46, -34], surprised: [-54, -50],
        closed: [-38, -40], smirk: [-36, -46], embarrassed: [-44, -34], determined: [-28, -42] }[expr] || [-38, -38];
      g.lineWidth = 12; g.lineCap = 'round'; g.strokeStyle = opts.browColor || '#2a160a';
      g.beginPath(); g.moveTo(ex1 + 18, ey + B[0]); g.lineTo(ex1 - 22, ey + B[1]); g.stroke();
      g.beginPath(); g.moveTo(ex2 - 18, ey + B[0]); g.lineTo(ex2 + 22, ey + (expr === 'smirk' ? -36 : B[1])); g.stroke();
      g.strokeStyle = '#111';
    } else if (expr === 'sad' || expr === 'worried') {
      g.lineWidth = 7;
      g.beginPath(); g.moveTo(ex1 - 22, ey - 38); g.lineTo(ex1 + 14, ey - 30); g.stroke();
      g.beginPath(); g.moveTo(ex2 + 22, ey - 38); g.lineTo(ex2 - 14, ey - 30); g.stroke();
    }
    g.lineWidth = 9;
    if (expr === 'embarrassed') { g.fillStyle = 'rgba(255,90,90,0.5)'; [62, 194].forEach(x => { g.beginPath(); g.ellipse(x, 158, 22, 12, 0, 0, 7); g.fill(); }); g.fillStyle = '#111';
      g.beginPath(); g.moveTo(100, 182); for (let i = 0; i <= 4; i++) g.lineTo(100 + i * 14, 182 + (i % 2 ? -8 : 0)); g.stroke(); }
    else if (expr === 'yawn') { g.fillStyle = '#3a1010'; g.beginPath(); g.ellipse(128, 188, 22, 30, 0, 0, Math.PI * 2); g.fill(); g.fillStyle = '#111'; }
    else if (expr === 'smirk') { g.beginPath(); g.moveTo(104, 182); g.quadraticCurveTo(140, 186, 160, 166); g.stroke(); }
    else if (expr === 'determined') { g.beginPath(); g.moveTo(104, 182); g.lineTo(152, 178); g.stroke(); }
    else if (expr === 'deadpan') { g.beginPath(); g.moveTo(110, 182); g.lineTo(146, 182); g.stroke(); }
    else if (expr === 'smile' || expr === 'closed') { g.beginPath(); g.arc(128, 150, 42, 0.15 * Math.PI, 0.85 * Math.PI); g.stroke(); }
    else if (expr === 'sad') { g.beginPath(); g.arc(128, 205, 36, 1.2 * Math.PI, 1.8 * Math.PI); g.stroke(); }
    else if (expr === 'worried') { g.beginPath(); g.moveTo(100, 185); g.quadraticCurveTo(128, 172, 156, 185); g.stroke(); }
    else if (expr === 'surprised') { g.beginPath(); g.ellipse(128, 185, 14, 18, 0, 0, Math.PI * 2); g.fill(); }
    else { g.beginPath(); g.moveTo(102, 180); g.lineTo(154, 180); g.stroke(); }
    if (expr === 'sad' && opts.tear) { g.fillStyle = '#5ad1ff'; g.beginPath(); g.ellipse(ex2 + 6, ey + 40, 7, 11, 0, 0, Math.PI * 2); g.fill(); }
    if (opts.glasses) {
      g.strokeStyle = '#6b4a2b'; g.lineWidth = 6;
      [ex1, ex2].forEach(x => { g.beginPath(); g.arc(x, ey, 30, 0, Math.PI * 2); g.stroke(); });
      g.beginPath(); g.moveTo(ex1 + 30, ey); g.lineTo(ex2 - 30, ey); g.stroke();
    }
    if (opts.blush) { g.fillStyle = 'rgba(255,120,120,0.45)'; [60, 196].forEach(x => { g.beginPath(); g.ellipse(x, 160, 18, 10, 0, 0, Math.PI * 2); g.fill(); }); }
  });
}

// ---------- character ----------
function frontTex(base, kind) {
  return noiseTex(base, { size: 256, amt: 14, spots: 1600, seed: kind.length, lines: (g, w, h) => {
    const dk = 'rgba(0,0,0,0.28)', lt = 'rgba(255,255,255,0.35)';
    g.lineWidth = 5;
    if (kind === 'hoodie') {
      g.fillStyle = 'rgba(0,0,0,0.18)'; g.beginPath(); g.roundRect(40, 150, 176, 80, 18); g.fill();
      g.strokeStyle = 'rgba(0,0,0,0.3)'; g.stroke();
      g.strokeStyle = '#ddd'; g.lineWidth = 6; g.beginPath(); g.moveTo(100, 10); g.lineTo(96, 90); g.moveTo(156, 10); g.lineTo(160, 90); g.stroke();
      g.fillStyle = '#ffd23f'; g.beginPath(); g.arc(186, 60, 16, 0, 7); g.fill(); g.fillStyle = '#2a7de1'; g.beginPath(); g.arc(186, 60, 8, 0, 7); g.fill();
    }
    if (kind === 'cardigan') {
      g.strokeStyle = dk; g.beginPath(); g.moveTo(128, 0); g.lineTo(128, 256); g.stroke();
      for (let y = 0; y < 256; y += 10) { g.strokeStyle = 'rgba(0,0,0,0.08)'; g.beginPath(); g.moveTo(0, y); g.lineTo(256, y); g.stroke(); }
    }
    if (kind === 'robe') {
      g.fillStyle = '#c8a46a'; g.fillRect(0, 160, 256, 22);
      g.fillStyle = '#c8a46a'; g.fillRect(150, 175, 14, 70);
      g.strokeStyle = dk; for (let x = 30; x < 256; x += 45) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x + 8, 256); g.stroke(); }
    }
    if (kind === 'plaid') {
      g.strokeStyle = 'rgba(160,40,40,0.35)'; g.lineWidth = 10;
      for (let x = 0; x < 256; x += 40) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, 256); g.stroke(); g.beginPath(); g.moveTo(0, x); g.lineTo(256, x); g.stroke(); }
    }
    if (kind === 'bimo-hoodie') {
      // v2: black tee peeking at the neck, small chest emblem, drawstrings, kangaroo pocket, ribbed hem
      g.fillStyle = '#16171c'; g.beginPath(); g.moveTo(96, 0); g.lineTo(128, 34); g.lineTo(160, 0); g.fill();
      g.strokeStyle = 'rgba(0,0,0,0.35)'; g.lineWidth = 5; g.beginPath(); g.moveTo(88, 0); g.quadraticCurveTo(128, 52, 168, 0); g.stroke();
      g.strokeStyle = '#f4efe6'; g.lineWidth = 6; g.lineCap = 'round';
      g.beginPath(); g.moveTo(106, 18); g.lineTo(102, 92); g.moveTo(150, 18); g.lineTo(154, 84); g.stroke();
      g.fillStyle = '#d8d4cc'; [[102, 98], [154, 90]].forEach(([x, y]) => g.fillRect(x - 4, y - 6, 8, 12));
      g.fillStyle = '#ffffff'; g.beginPath(); g.roundRect(176, 62, 40, 26, 9); g.fill();
      g.beginPath(); g.moveTo(186, 86); g.lineTo(182, 96); g.lineTo(196, 87); g.fill();
      g.fillStyle = '#ff6a2b'; [187, 196, 205].forEach(x => { g.beginPath(); g.arc(x, 75, 3.4, 0, 7); g.fill(); });
      g.fillStyle = 'rgba(0,0,0,0.14)'; g.beginPath(); g.roundRect(50, 150, 156, 66, 14); g.fill();
      g.strokeStyle = 'rgba(0,0,0,0.3)'; g.lineWidth = 3; g.stroke();
      g.fillStyle = 'rgba(0,0,0,0.2)'; g.fillRect(0, 228, 256, 28);
      g.strokeStyle = 'rgba(0,0,0,0.18)'; g.lineWidth = 2; for (let x = 4; x < 256; x += 8) { g.beginPath(); g.moveTo(x, 230); g.lineTo(x, 256); g.stroke(); }
      g.strokeStyle = 'rgba(0,0,0,0.12)'; g.lineWidth = 3; [[70, 20, 60, 140], [186, 20, 196, 140]].forEach(([a, b, c, d]) => { g.beginPath(); g.moveTo(a, b); g.quadraticCurveTo((a + c) / 2 + 8, (b + d) / 2, c, d); g.stroke(); });
    }
    if (kind === 'pj') {
      g.fillStyle = 'rgba(255,255,255,0.55)'; for (let x = 8; x < 256; x += 40) g.fillRect(x, 0, 14, 256);
      g.fillStyle = '#f4f1ea'; [80, 150, 220].forEach(y => { g.beginPath(); g.arc(128, y, 7, 0, 7); g.fill(); });
    }
    if (kind === 'pjpants') { g.fillStyle = 'rgba(255,255,255,0.55)'; for (let x = 8; x < 256; x += 40) g.fillRect(x, 0, 14, 256); }
    if (kind === 'cargo') {
      g.strokeStyle = 'rgba(0,0,0,0.3)'; g.lineWidth = 4;
      g.beginPath(); g.roundRect(18, 120, 60, 70, 8); g.stroke(); g.beginPath(); g.roundRect(178, 120, 60, 70, 8); g.stroke();
      g.beginPath(); g.moveTo(128, 0); g.lineTo(128, 256); g.stroke();
    }
    if (kind === 'tee') { g.fillStyle = lt; g.beginPath(); g.arc(128, 120, 46, 0, 7); g.fill(); g.strokeStyle = dk; g.beginPath(); g.arc(128, 0, 50, 0, Math.PI); g.stroke(); }
    if (kind === 'jeans') { g.strokeStyle = 'rgba(255,220,150,0.55)'; g.lineWidth = 3; g.setLineDash([8, 6]); g.beginPath(); g.moveTo(40, 0); g.lineTo(40, 256); g.moveTo(216, 0); g.lineTo(216, 256); g.stroke(); g.setLineDash([]); g.fillStyle = 'rgba(255,255,255,0.12)'; g.beginPath(); g.ellipse(128, 140, 60, 40, 0, 0, 7); g.fill(); }
  } });
}
function makeChar(cfg) {
  const root = new THREE.Group();
  const body = new THREE.Group(); root.add(body);
  const skinM = new THREE.MeshStandardMaterial({ color: cfg.skin || SKIN, roughness: 0.42 });
  const side = tmat(cfg.shirt, { amt: 16, spots: 500 });
  const front = new THREE.MeshStandardMaterial({ map: frontTex(cfg.shirt, cfg.top || 'tee'), roughness: 0.85 });
  const pantsSide = tmat(cfg.pants, { amt: 20, spots: 600 });
  const pantsFront = new THREE.MeshStandardMaterial({ map: frontTex(cfg.pants, cfg.bottom || 'jeans'), roughness: 0.9 });
  const sleeveM = cfg.sleeve ? tmat(cfg.sleeve, { amt: 16 }) : side;
  const shoeM = new THREE.MeshStandardMaterial({ color: cfg.shoes || '#3a2a20', roughness: 0.7 });
  const mkLimb = (mats, x, y, len = 2, shoe = false) => {
    const piv = new THREE.Group(); piv.position.set(x, y, 0);
    const mesh = new THREE.Mesh(RB(0.98, len, 0.98, 0.14), mats); mesh.position.y = -len / 2; piv.add(mesh);
    if (shoe) { const sh = new THREE.Mesh(RB(1.06, 0.5, 1.22, 0.16), shoeM); sh.position.set(0, -len + 0.22, 0.1); piv.add(sh); const sole = new THREE.Mesh(RB(1.08, 0.14, 1.26, 0.05), new THREE.MeshStandardMaterial({ color: '#e8e2d6' })); sole.position.set(0, -len + 0.02, 0.1); piv.add(sole); }
    body.add(piv); return piv;
  };
  const legMats = [pantsSide, pantsSide, pantsSide, pantsSide, pantsFront, pantsSide];
  const legL = mkLimb(legMats, -0.5, 2, 2, true), legR = mkLimb(legMats, 0.5, 2, 2, true);
  const torso = new THREE.Mesh(RB(2, 2, 1, 0.16), [side, side, side, side, front, side]); torso.position.set(0, 3, 0); body.add(torso);
  const armL = mkLimb(sleeveM, -1.5, 4), armR = mkLimb(sleeveM, 1.5, 4);
  [armL, armR].forEach(a => { const hnd = new THREE.Mesh(RB(0.92, 0.5, 0.92, 0.2), skinM); hnd.position.set(0, -1.85, 0); a.add(hnd); });
  const headPiv = new THREE.Group(); headPiv.position.set(0, 4, 0); body.add(headPiv);
  const faceMats = {};
  for (const e of ['smile', 'neutral', 'sad', 'surprised', 'closed', 'worried', 'deadpan', 'smirk', 'embarrassed', 'determined', 'yawn', ...(cfg.faceExtra || [])]) faceMats[e] = new THREE.MeshStandardMaterial({ map: (cfg.faceFn || faceTex)(e, { skin: cfg.skin, ...(cfg.faceOpts || {}) }), roughness: 0.6 });
  faceMats['cry'] = new THREE.MeshStandardMaterial({ map: (cfg.faceFn || faceTex)('sad', { skin: cfg.skin, ...(cfg.faceOpts || {}), tear: true }), roughness: 0.6 });
  const headMats = [skinM, skinM, skinM, skinM, faceMats.smile, skinM];
  const head = new THREE.Mesh(RB(1.32, 1.3, 1.32, 0.38), headMats); head.position.set(0, 0.68, 0);
  headPiv.add(head);
  // neck
  body.add(at(new THREE.Mesh(RB(0.7, 0.2, 0.7, 0.05), skinM), 0, 4.02, 0));
  const parts = { root, body, legL, legR, armL, armR, torso, headPiv, head, faceMats, headMats };
  root.setFace = e => { headMats[4] = faceMats[e] || faceMats.smile; head.material = headMats; };
  (cfg.extras || []).forEach(fn => fn(parts));
  const sh = new THREE.Mesh(new THREE.CircleGeometry(1.4, 24), new THREE.MeshBasicMaterial({ color: 0x000000, transparent: true, opacity: 0.0, depthWrite: false }));
  sh.visible = false; root.add(sh); parts.shadow = sh;
  root.userData = parts;
  return root;
}
function pose(ch, o = {}) {
  const p = ch.userData;
  const walk = o.walk || 0, ph = o.phase || 0;
  const sw = Math.sin(ph) * 0.7 * walk;
  p.legL.rotation.x = sw; p.legR.rotation.x = -sw;
  p.armL.rotation.x = -sw + (o.armL || 0); p.armR.rotation.x = sw + (o.armR || 0);
  p.armL.rotation.z = o.armLz || 0; p.armR.rotation.z = o.armRz || 0;
  p.body.position.y = Math.abs(Math.cos(ph)) * 0.18 * walk + (o.lift || 0);
  p.headPiv.rotation.x = o.headX || 0; p.headPiv.rotation.y = o.headY || 0; p.headPiv.rotation.z = o.headZ || 0;
  p.body.rotation.x = o.lean || 0;
  p.body.rotation.z = o.tilt || 0;
  if (o.face) ch.setFace(o.face);
}

// extras
const rm = (w, h, d, r, m) => new THREE.Mesh(RB(w, h, d, r), typeof m === 'string' ? tmat(m, { amt: 14 }) : m);

export { lerp, clamp, ease, easeOut, prog, V, vlerp, rnd, mat, box, at, canvasTex, noiseTex, RB, tmat, SKIN, faceTex, frontTex, makeChar, pose, rm };
