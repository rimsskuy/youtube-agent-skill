import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { BokehPass } from 'three/addons/postprocessing/BokehPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import { Sky } from 'three/addons/objects/Sky.js';

const W = 720, H = 1280;
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
renderer.setSize(W, H);
renderer.setPixelRatio(1);
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 0.82;
document.body.appendChild(renderer.domElement);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(50, W / H, 0.1, 900);
const composer = new EffectComposer(renderer);
composer.addPass(new RenderPass(scene, camera));
const bloom = new UnrealBloomPass(new THREE.Vector2(W, H), 0.55, 0.55, 0.93);
composer.addPass(bloom);
const bokeh = new BokehPass(scene, camera, { focus: 12, aperture: 0.0007, maxblur: 0.007 });
composer.addPass(bokeh);
composer.addPass(new OutputPass());
const grade = new ShaderPass({
  uniforms: { tDiffuse: { value: null }, uWarm: { value: 0.03 }, uSat: { value: 1.12 }, uCon: { value: 1.08 }, uVig: { value: 0.32 } },
  vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }',
  fragmentShader: `uniform sampler2D tDiffuse; uniform float uWarm, uSat, uCon, uVig; varying vec2 vUv;
    void main(){ vec4 c = texture2D(tDiffuse, vUv); vec3 col = c.rgb;
      float l = dot(col, vec3(0.299,0.587,0.114)); col = mix(vec3(l), col, uSat);
      col = (col - 0.5) * uCon + 0.5;
      col += vec3(uWarm, uWarm*0.4, -uWarm*0.6);
      vec2 d = vUv - 0.5; d.x *= 0.62; col *= 1.0 - uVig * smoothstep(0.25, 0.75, length(d) * 1.35);
      gl_FragColor = vec4(clamp(col,0.0,1.0), c.a); }`
});
composer.addPass(grade);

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
    if (expr === 'closed') {
      g.lineWidth = 9;
      [ex1, ex2].forEach(x => { g.beginPath(); g.arc(x, ey, 16, 0.15 * Math.PI, 0.85 * Math.PI); g.stroke(); });
    } else {
      const r = expr === 'surprised' ? 17 : 13, rh = expr === 'surprised' ? 22 : 20;
      [ex1, ex2].forEach(x => { g.beginPath(); g.ellipse(x, ey, r, rh, 0, 0, Math.PI * 2); g.fill(); });
      g.fillStyle = '#fff';
      [ex1, ex2].forEach(x => { g.beginPath(); g.arc(x + 4, ey - 7, 5, 0, Math.PI * 2); g.fill(); });
      g.fillStyle = '#111';
    }
    if (expr === 'sad' || expr === 'worried') {
      g.lineWidth = 7;
      g.beginPath(); g.moveTo(ex1 - 22, ey - 38); g.lineTo(ex1 + 14, ey - 30); g.stroke();
      g.beginPath(); g.moveTo(ex2 + 22, ey - 38); g.lineTo(ex2 - 14, ey - 30); g.stroke();
    }
    g.lineWidth = 9;
    if (expr === 'smile' || expr === 'closed') { g.beginPath(); g.arc(128, 150, 42, 0.15 * Math.PI, 0.85 * Math.PI); g.stroke(); }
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
  for (const e of ['smile', 'neutral', 'sad', 'surprised', 'closed', 'worried']) faceMats[e] = new THREE.MeshStandardMaterial({ map: faceTex(e, { skin: cfg.skin, ...(cfg.faceOpts || {}) }), roughness: 0.6 });
  faceMats['cry'] = new THREE.MeshStandardMaterial({ map: faceTex('sad', { skin: cfg.skin, ...(cfg.faceOpts || {}), tear: true }), roughness: 0.6 });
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
const hairPip = p => {
  const hm = tmat('#5a3216', { amt: 22, spots: 700 });
  p.head.add(at(rm(1.44, 0.5, 1.44, 0.22, hm), 0, 0.6, 0));
  p.head.add(at(rm(1.44, 1.0, 0.4, 0.15, hm), 0, 0.25, -0.55));
  const fr = at(rm(0.95, 0.38, 0.35, 0.12, hm), -0.22, 0.42, 0.6); fr.rotation.z = 0.25; p.head.add(fr);
  [[-0.5, 0.25], [0.5, 0.25]].forEach(([x, y]) => p.head.add(at(rm(0.35, 0.7, 1.2, 0.1, hm), x * 1.35, y, -0.08)));
  p.torso.add(at(rm(1.7, 0.55, 0.45, 0.18, '#a81c27'), 0, 1.05, -0.4));
  const bp = at(rm(1.6, 1.7, 0.7, 0.22, '#3a8b45'), 0, 0.0, -0.85); p.torso.add(bp);
  bp.add(at(rm(1.2, 0.6, 0.2, 0.08, '#2f7038'), 0, -0.4, -0.38));
  const glow = at(box(1.2, 0.25, 0.08, new THREE.MeshStandardMaterial({ color: '#5ff', emissive: '#2ef', emissiveIntensity: 0 })), 0, 0.4, -1.22);
  p.torso.add(glow); p.packGlow = glow;
};
const hairGran = p => {
  const hm = tmat('#cfcfd6', { amt: 20 });
  p.head.add(at(rm(1.42, 0.42, 1.42, 0.2, hm), 0, 0.6, 0));
  p.head.add(at(rm(1.42, 0.8, 0.35, 0.12, hm), 0, 0.28, -0.55));
  const bun = new THREE.Mesh(new THREE.SphereGeometry(0.42, 16, 12), hm); bun.position.set(0, 0.95, -0.45); p.head.add(bun);
  p.torso.add(at(rm(1.6, 1.75, 0.14, 0.05, '#f6f2ea'), 0, -0.1, 0.55));
  p.torso.add(at(rm(1.1, 0.45, 0.1, 0.04, '#eadfcf'), 0, -0.55, 0.64));
  for (let i = 0; i < 3; i++) p.torso.add(at(box(0.16, 0.16, 0.1, '#e8c25a'), -0.72, 0.6 - i * 0.5, 0.54));
};
const keeperX = p => {
  const robe = tmat('#6a4a2e', { amt: 18 });
  p.head.add(at(rm(1.6, 1.55, 1.5, 0.3, robe), 0, 0.15, -0.22));
  const beard = at(rm(1.05, 1.4, 0.4, 0.18, '#f2f2f2'), 0, -0.85, 0.55); p.head.add(beard);
  p.head.add(at(rm(0.9, 0.22, 0.2, 0.08, '#e8e8e8'), 0, -0.2, 0.68));
  p.torso.add(at(new THREE.Mesh(RB(2.25, 2.7, 1.25, 0.2), [robe, robe, robe, robe, new THREE.MeshStandardMaterial({ map: frontTex('#6a4a2e', 'robe') }), robe]), 0, -0.45, 0));
  const lant = new THREE.Group();
  lant.add(at(box(0.6, 0.8, 0.6, new THREE.MeshStandardMaterial({ color: '#ffd27a', emissive: '#ffb340', emissiveIntensity: 1.4 })), 0, 0, 0));
  lant.add(at(rm(0.78, 0.16, 0.78, 0.05, '#333'), 0, 0.47, 0));
  lant.add(at(rm(0.78, 0.16, 0.78, 0.05, '#333'), 0, -0.47, 0));
  const pl = new THREE.PointLight('#ffb050', 8, 18, 1.6); lant.add(pl);
  lant.position.set(0, -2.6, 0.3); p.armR.add(lant); p.lantern = lant;
};
const farmerX = p => {
  const hm = tmat('#e9cf7a', { amt: 26, lines: (g, w, h) => { g.strokeStyle = 'rgba(120,80,20,0.3)'; g.lineWidth = 2; for (let i = 0; i < w; i += 6) { g.beginPath(); g.moveTo(i, 0); g.lineTo(i, h); g.stroke(); } } });
  p.head.add(at(rm(2.5, 0.16, 2.5, 0.07, hm), 0, 0.7, 0));
  p.head.add(at(rm(1.4, 0.55, 1.4, 0.15, hm), 0, 0.98, 0));
  p.torso.add(at(rm(1.6, 1.4, 0.14, 0.05, '#3c5fa8'), 0, -0.3, 0.55));
  [-0.55, 0.55].forEach(x => p.torso.add(at(box(0.25, 0.9, 0.12, '#3c5fa8'), x, 0.6, 0.53)));
};

const pip = makeChar({ shirt: '#cf2b36', pants: '#2f56a8', top: 'hoodie', shoes: '#2b2b2b', extras: [hairPip], faceOpts: { tearable: true } });
const gran = makeChar({ shirt: '#7b4fa3', pants: '#4b3a5e', top: 'cardigan', bottom: 'plain', shoes: '#5a3a2a', extras: [hairGran], faceOpts: { glasses: true, blush: true } });
const keeper = makeChar({ shirt: '#6a4a2e', pants: '#4e3622', top: 'robe', bottom: 'plain', extras: [keeperX] });
const farmer = makeChar({ shirt: '#e8dcc0', pants: '#3c5fa8', top: 'plaid', extras: [farmerX] });
const villagers = [];
const vCols = [['#3fa34d', '#444'], ['#e07b39', '#2d3a6b'], ['#4aa3df', '#6b4a2e'], ['#c94f9b', '#333']];
for (let i = 0; i < 4; i++) villagers.push(makeChar({ shirt: vCols[i][0], pants: vCols[i][1], skin: ['#f1c39c', '#c68a5e', '#f5d1b0', '#8d5a3b'][i], extras: [p => p.head.add(at(rm(1.44, 0.45, 1.44, 0.2, ['#222', '#8b5a2b', '#e8d27a', '#111'][i]), 0, 0.6, 0))] }));
[pip, gran, keeper, farmer, ...villagers].forEach(c => scene.add(c));

// ---------- world ----------
const village = new THREE.Group(); scene.add(village);
const ground = new THREE.Mesh(new THREE.PlaneGeometry(600, 600), new THREE.MeshStandardMaterial({ map: noiseTex('#5db347', { size: 256, amt: 40, spots: 5000, rep: 90 }), roughness: 1 }));
ground.rotation.x = -Math.PI / 2; village.add(ground);
// grass tiles variation
// grass tufts
const tuftGeo = new THREE.ConeGeometry(0.18, 0.9, 3); const tuftMat = new THREE.MeshStandardMaterial({ color: '#4fa83a', roughness: 1 });
const tufts = new THREE.InstancedMesh(tuftGeo, tuftMat, 2500); const dm = new THREE.Object3D();
for (let i = 0; i < 2500; i++) { dm.position.set((rnd(i + 500) - 0.5) * 120, 0.4, (rnd(i + 900) - 0.5) * 120); dm.rotation.set((rnd(i) - 0.5) * 0.4, rnd(i + 3) * 6, (rnd(i + 4) - 0.5) * 0.4); dm.scale.setScalar(0.6 + rnd(i + 8) * 0.9); dm.updateMatrix(); tufts.setMatrixAt(i, dm.matrix); }
village.add(tufts);
const dirtMat = new THREE.MeshStandardMaterial({ map: noiseTex('#c39a62', { size: 128, amt: 34, spots: 1400 }), roughness: 1 });
// dirt paths
for (let i = -20; i <= 20; i++) village.add(at(new THREE.Mesh(RB(4.2, 0.12, 4.2, 0.05), dirtMat), i * 4, 0.04, 6));
for (let i = -10; i <= 5; i++) village.add(at(new THREE.Mesh(RB(4.2, 0.12, 4.2, 0.05), dirtMat), 0, 0.04, i * 4));

function tudorTex(wall) {
  return noiseTex(wall, { size: 256, amt: 12, spots: 1500, lines: (g, w, h) => {
    g.fillStyle = '#4a2f1c';
    g.fillRect(0, 0, w, 14); g.fillRect(0, h - 14, w, 14); g.fillRect(0, h / 2 - 7, w, 14);
    g.fillRect(0, 0, 14, h); g.fillRect(w - 14, 0, 14, h); g.fillRect(w / 2 - 7, 0, 14, h);
    g.save(); g.lineWidth = 12; g.strokeStyle = '#4a2f1c';
    g.beginPath(); g.moveTo(0, h / 2); g.lineTo(w / 2, 0); g.moveTo(w, h / 2); g.lineTo(w / 2, 0); g.stroke(); g.restore();
  } });
}
function roofTex(c) { return noiseTex(c, { size: 128, amt: 20, spots: 600, lines: (g, w, h) => { g.strokeStyle = 'rgba(0,0,0,0.3)'; g.lineWidth = 3; for (let y = 0; y < h; y += 16) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); for (let x = (y / 16) % 2 * 10; x < w; x += 20) { g.beginPath(); g.moveTo(x, y); g.lineTo(x, y + 16); g.stroke(); } } } }); }
const winMatDay = new THREE.MeshStandardMaterial({ color: '#9fc8e8', emissive: '#ffcf6a', emissiveIntensity: 0, roughness: 0.2, metalness: 0.3 });
function house(x, z, rot, wall, roof, s = 1) {
  const g = new THREE.Group();
  const wm = new THREE.MeshStandardMaterial({ map: tudorTex(wall), roughness: 0.9 });
  const rmM = new THREE.MeshStandardMaterial({ map: roofTex(roof), roughness: 0.8 });
  g.add(at(new THREE.Mesh(RB(8, 6.2, 8, 0.1), wm), 0, 3.1, 0));
  g.add(at(new THREE.Mesh(RB(8.4, 0.8, 8.4, 0.1), mat('#7d7468')), 0, 0.4, 0));
  for (let i = 0; i < 4; i++) g.add(at(new THREE.Mesh(RB(9.4 - i * 2.4, 1.2, 9.4, 0.12), rmM), 0, 6.7 + i * 1.15, 0));
  g.add(at(new THREE.Mesh(RB(2, 3.4, 0.4, 0.08), mat('#3b2414')), 0, 1.7, 4.0));
  g.add(at(new THREE.Mesh(RB(1.6, 3.0, 0.3, 0.12), mat('#c0262d')), 0, 1.6, 4.12));
  g.add(at(box(0.18, 0.18, 0.2, '#e8c25a'), 0.5, 1.6, 4.3));
  [-2.7, 2.7].forEach(wx => {
    g.add(at(new THREE.Mesh(RB(1.8, 1.8, 0.3, 0.06), mat('#4a2f1c')), wx, 4.0, 4.02));
    const wn = at(box(1.4, 1.4, 0.2, winMatDay), wx, 4.0, 4.12); g.add(wn);
    g.add(at(box(0.12, 1.4, 0.25, '#4a2f1c'), wx, 4.0, 4.15)); g.add(at(box(1.4, 0.12, 0.25, '#4a2f1c'), wx, 4.0, 4.15));
    g.add(at(new THREE.Mesh(RB(1.9, 0.45, 0.6, 0.08), mat('#6b3e1f')), wx, 2.95, 4.3));
    for (let k = 0; k < 4; k++) { const fl = new THREE.Mesh(new THREE.SphereGeometry(0.18, 6, 5), mat(['#ff5a7a', '#ffd23f', '#ff8a3a', '#c86bff'][k])); fl.position.set(wx - 0.6 + k * 0.4, 3.3, 4.35); g.add(fl); }
  });
  g.add(at(new THREE.Mesh(RB(1.2, 3.2, 1.2, 0.08), tmat('#8a8a8a', { amt: 30 })), 2.5, 9.2, -1.5));
  g.position.set(x, 0, z); g.rotation.y = rot; g.scale.setScalar(s);
  village.add(g); return g;
}
const houses = [
  house(-14, -2, 0.3, '#f0e2c0', '#b84a3a'), house(14, -4, -0.3, '#e6d3a8', '#3a6bb8'),
  house(-22, 16, 0.6, '#efe6d0', '#5a8f3a'), house(22, 18, -0.5, '#f2dcc0', '#b8743a'),
  house(-6, -30, 0.1, '#ead9b5', '#8a3ab8'), house(16, -26, -0.2, '#f0e2c0', '#b84a3a'),
  house(-30, -14, 0.9, '#e6d3a8', '#3a6bb8'), house(32, 2, -1.0, '#efe6d0', '#b84a3a'),
];
// bell tree
const bellTree = new THREE.Group();
const barkM0 = tmat('#6b4426', { amt: 30 });
bellTree.add(at(new THREE.Mesh(RB(2.6, 14, 2.6, 0.4), barkM0), 0, 7, 0));
[[0, 15, 0, 12], [-4, 13, 2, 7], [4, 13.5, -1, 7], [0, 19, 0, 8], [2, 12.5, 4, 6], [-3, 17, -3, 6]].forEach(([x, y, z, s]) => { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(s * 0.62, 1), new THREE.MeshStandardMaterial({ color: '#2f8f44', roughness: 0.9, flatShading: true })); m.position.set(x, y, z); bellTree.add(m); });
const leafGlow = []; for (let i = 0; i < 14; i++) { const m = at(box(0.7, 0.7, 0.7, new THREE.MeshStandardMaterial({ color: '#fff7b0', emissive: '#ffe066', emissiveIntensity: 1.4 })), (rnd(i) - 0.5) * 12, 11 + rnd(i + 3) * 9, (rnd(i + 5) - 0.5) * 10); bellTree.add(m); leafGlow.push(m); }
const bell = new THREE.Mesh(new THREE.CylinderGeometry(0.6, 1.3, 1.8, 8), new THREE.MeshStandardMaterial({ color: '#e6b422', metalness: 0.7, roughness: 0.3 }));
bell.position.set(3.5, 10.5, 2); bellTree.add(bell);
bellTree.add(at(box(0.15, 1.5, 0.15, '#333'), 3.5, 12, 2));
bellTree.position.set(0, 0, -12); village.add(bellTree);
// windmill
const windmill = new THREE.Group();
windmill.add(at(box(5, 14, 5, '#e8dcc0'), 0, 7, 0));
windmill.add(at(box(6, 2, 6, '#8a3a2a'), 0, 15, 0));
const blades = new THREE.Group(); blades.position.set(0, 13, 3.2);
for (let i = 0; i < 4; i++) { const b = at(box(1.4, 9, 0.3, '#f5f0e6'), 0, 4.8, 0); const piv = new THREE.Group(); piv.rotation.z = i * Math.PI / 2; piv.add(b); blades.add(piv); }
blades.add(at(box(1, 1, 1, '#555'), 0, 0, 0));
windmill.add(blades); windmill.position.set(-26, 0, -26); windmill.rotation.y = 0.5; village.add(windmill);
// well
const well = new THREE.Group();
well.add(at(box(4, 1.6, 4, '#9a9a9a'), 0, 0.8, 0));
well.add(at(box(3, 0.2, 3, '#2a5f9a'), 0, 1.5, 0));
[-1.8, 1.8].forEach(x => well.add(at(box(0.4, 4, 0.4, '#7a4e2a'), x, 3, 0)));
well.add(at(box(4.4, 0.8, 2.6, '#b84a3a'), 0, 5.2, 0));
well.position.set(9, 0, 10); village.add(well);
// pumpkins
const pumpkins = [];
const pumpM = tmat('#ec7a1c', { amt: 16, lines: (g, w, h) => { g.strokeStyle = 'rgba(120,40,0,0.35)'; g.lineWidth = 6; for (let x = 16; x < w; x += 32) { g.beginPath(); g.moveTo(x, 0); g.quadraticCurveTo(x + 8, h / 2, x, h); g.stroke(); } } });
for (let i = 0; i < 9; i++) { const s = 1 + rnd(i) * 0.6; const pm = at(new THREE.Mesh(RB(1.6 * s, 1.2 * s, 1.6 * s, 0.45 * s), pumpM), 2 + (i % 3) * 3.2, 0.6 * s, 16 + Math.floor(i / 3) * 3.2); pm.add(at(new THREE.Mesh(RB(0.3, 0.55, 0.3, 0.1), mat('#3f6a2a')), 0, 0.75 * s, 0)); village.add(pm); pumpkins.push(pm); }
// haystacks, fences, trees
[[-30, 24], [-34, 21], [26, -10]].forEach(([x, z]) => { village.add(at(box(3, 2.4, 3, '#e3c25a'), x, 1.2, z)); village.add(at(box(2.2, 1, 2.2, '#d9b24a'), x, 2.9, z)); });
for (let i = 0; i < 12; i++) { village.add(at(box(0.4, 1.8, 0.4, '#8b5a2b'), -40 + i * 3, 0.9, 28)); }
village.add(at(box(34, 0.3, 0.2, '#8b5a2b'), -23.5, 1.4, 28)); village.add(at(box(34, 0.3, 0.2, '#8b5a2b'), -23.5, 0.7, 28));
const barkM = tmat('#6b4426', { amt: 30, lines: (g, w, h) => { g.strokeStyle = 'rgba(0,0,0,0.3)'; g.lineWidth = 3; for (let x = 4; x < w; x += 12) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x + 3, h); g.stroke(); } } });
const pineM = new THREE.MeshStandardMaterial({ color: '#2f6b4a', roughness: 0.9, flatShading: true });
const pineM2 = new THREE.MeshStandardMaterial({ color: '#3b7f52', roughness: 0.9, flatShading: true });
const leafM = new THREE.MeshStandardMaterial({ color: '#4c9a3c', roughness: 0.9, flatShading: true });
function pine(x, z, s) { const tr = new THREE.Group(); tr.add(at(new THREE.Mesh(RB(1.1, 5, 1.1, 0.2), barkM), 0, 2.5, 0)); for (let k = 0; k < 4; k++) { const c = new THREE.Mesh(new THREE.ConeGeometry(4.2 - k * 0.85, 4, 7), k % 2 ? pineM2 : pineM); c.position.y = 5 + k * 2.3; c.rotation.y = k; tr.add(c); } tr.position.set(x, 0, z); tr.scale.setScalar(s); village.add(tr); return tr; }
function roundTree(x, z, s) { const tr = new THREE.Group(); tr.add(at(new THREE.Mesh(RB(1.2, 5, 1.2, 0.2), barkM), 0, 2.5, 0)); [[0, 6.5, 0, 3.2], [1.6, 5.6, 0.8, 2.2], [-1.5, 5.8, -0.6, 2.3], [0.3, 8.2, -0.4, 2.2]].forEach(([a, b, c, r]) => { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(r, 0), leafM); m.position.set(a, b, c); m.rotation.set(a, b, c); tr.add(m); }); tr.position.set(x, 0, z); tr.scale.setScalar(s); village.add(tr); return tr; }
for (let i = 0; i < 60; i++) { const a = rnd(i + 40) * Math.PI * 2, r = 42 + rnd(i + 41) * 60; (i % 3 ? pine : roundTree)(Math.cos(a) * r, Math.sin(a) * r, 0.9 + rnd(i + 2) * 0.8); }
// mountains + clouds
const mtnM = new THREE.MeshStandardMaterial({ color: '#6f86a8', roughness: 1, flatShading: true });
const snowM = new THREE.MeshStandardMaterial({ color: '#f4f7ff', roughness: 1, flatShading: true });
for (let i = 0; i < 14; i++) { const a = i / 14 * Math.PI * 2 + rnd(i) * 0.3, r = 230 + rnd(i + 5) * 60, h = 70 + rnd(i + 9) * 60; const m = new THREE.Mesh(new THREE.ConeGeometry(h * 0.9, h, 6), mtnM); m.position.set(Math.cos(a) * r, h / 2 - 2, Math.sin(a) * r); m.rotation.y = rnd(i) * 3; village.add(m); const sc = new THREE.Mesh(new THREE.ConeGeometry(h * 0.27, h * 0.3, 6), snowM); sc.position.set(m.position.x, h - h * 0.15 - 2, m.position.z); sc.rotation.y = m.rotation.y; village.add(sc); }
const cloudM = new THREE.MeshStandardMaterial({ color: '#ffffff', roughness: 1, emissive: '#ffffff', emissiveIntensity: 0.15 });
const clouds = new THREE.Group(); village.add(clouds);
for (let i = 0; i < 16; i++) { const c = new THREE.Group(); for (let k = 0; k < 4; k++) c.add(at(new THREE.Mesh(RB(10 + rnd(i * 4 + k) * 8, 4 + rnd(i + k) * 3, 7, 1.5), cloudM), k * 6 - 9, rnd(i * 7 + k) * 2, rnd(k) * 3)); const a = rnd(i + 70) * Math.PI * 2, r = 90 + rnd(i + 71) * 120; c.position.set(Math.cos(a) * r, 60 + rnd(i + 72) * 35, Math.sin(a) * r); clouds.add(c); }
// chickens
const chickens = [];
for (let i = 0; i < 4; i++) { const c = new THREE.Group(); c.add(at(box(0.9, 0.8, 1.2, '#fff'), 0, 0.7, 0)); c.add(at(box(0.6, 0.6, 0.6, '#fff'), 0, 1.3, 0.5)); c.add(at(box(0.25, 0.2, 0.3, '#f5a623'), 0, 1.25, 0.9)); c.add(at(box(0.2, 0.3, 0.3, '#e33'), 0, 1.7, 0.5)); village.add(c); chickens.push(c); }
// pond
const pond = at(box(9, 0.12, 7, new THREE.MeshStandardMaterial({ color: '#3a8fd0', roughness: 0.1, metalness: 0.2 })), -16, 0.07, 6); village.add(pond);
// stars + moon (night)
const starGeo = new THREE.BufferGeometry(); const sp = [];
for (let i = 0; i < 700; i++) { const a = rnd(i) * Math.PI * 2, e = 0.1 + rnd(i + 7) * 1.3, r = 300; sp.push(Math.cos(a) * Math.cos(e) * r, Math.sin(e) * r, Math.sin(a) * Math.cos(e) * r); }
starGeo.setAttribute('position', new THREE.Float32BufferAttribute(sp, 3));
const stars = new THREE.Points(starGeo, new THREE.PointsMaterial({ color: '#fff', size: 1.6, sizeAttenuation: false })); scene.add(stars);
const moon = at(box(14, 14, 14, new THREE.MeshBasicMaterial({ color: '#f4f1d0' })), 80, 140, -220); scene.add(moon);

// ---------- interiors ----------
function room(x, wallC, floorC) {
  const g = new THREE.Group(); g.position.set(x, 0, 0);
  g.add(at(box(30, 0.4, 30, floorC), 0, -0.2, 0));
  g.add(at(box(30, 16, 0.5, wallC), 0, 8, -10));
  g.add(at(box(0.5, 16, 30, wallC), -12, 8, 0));
  g.add(at(box(0.5, 16, 30, wallC), 12, 8, 0));
  g.add(at(box(30, 0.5, 30, '#4a3220'), 0, 16, 0));
  for (let i = -2; i <= 2; i++) g.add(at(box(0.6, 0.6, 30, '#5a3c22'), i * 5, 15.5, 0));
  scene.add(g); return g;
}
// lost & found hut
const hut = room(300, '#7a5634', '#5c3f26');
for (let r = 0; r < 3; r++) {
  hut.add(at(box(22, 0.4, 2.4, '#4a3220'), 0, 3 + r * 3.6, -8.6));
  for (let i = 0; i < 9; i++) { const jar = at(box(1.3, 1.7, 1.3, new THREE.MeshStandardMaterial({ color: '#9ff', emissive: '#2cf', emissiveIntensity: 0.6 + rnd(i + r * 9) * 1.2, transparent: true, opacity: 0.8 })), -9.5 + i * 2.4, 4.1 + r * 3.6, -8.6); hut.add(jar); }
}
hut.add(at(box(6, 9, 0.3, '#2a1a10'), 8, 4.5, -9.7)); // doorway dark
hut.add(at(new THREE.PointLight('#ffd9a8', 40, 45, 1.4), 0, 12, 7));
const doorLight = new THREE.PointLight('#ffb050', 0, 30, 1.5); doorLight.position.set(8, 6, -6); hut.add(doorLight);
// kitchen
const kitchen = room(600, '#e9d6b0', '#a8714a');
const oven = new THREE.Group();
oven.add(at(box(6, 6, 4, '#8a8a8a'), 0, 3, 0));
oven.add(at(box(3.6, 2.6, 0.2, new THREE.MeshStandardMaterial({ color: '#331100', emissive: '#ff6a1a', emissiveIntensity: 1.6 })), 0, 2.6, 2.05));
oven.add(at(box(2, 6, 2, '#777'), 0, 9, -0.5));
oven.position.set(-6, 0, -7.5); kitchen.add(oven);
const ovenLight = new THREE.PointLight('#ff8a3a', 30, 20, 1.5); ovenLight.position.set(-6, 3, -3); kitchen.add(ovenLight);
const table = new THREE.Group(); table.add(at(box(7, 0.5, 4, '#7a4e2a'), 0, 3.2, 0)); [[-3, -1.6], [3, -1.6], [-3, 1.6], [3, 1.6]].forEach(([x, z]) => table.add(at(box(0.5, 3, 0.5, '#6b3e1f'), x, 1.5, z)));
table.position.set(5, 0, -3); kitchen.add(table);
const pie = new THREE.Group();
pie.add(at(new THREE.Mesh(new THREE.CylinderGeometry(1.4, 1.2, 0.5, 12), mat('#d9a05a')), 0, 0, 0));
pie.add(at(new THREE.Mesh(new THREE.CylinderGeometry(1.25, 1.25, 0.1, 12), mat('#4a3fa8')), 0, 0.26, 0));
for (let i = 0; i < 4; i++) { const s = at(box(2.4, 0.12, 0.25, '#e6b06a'), 0, 0.33, -0.9 + i * 0.6); pie.add(s); }
kitchen.add(pie);
const steam = []; for (let i = 0; i < 6; i++) { const s = new THREE.Mesh(new THREE.BoxGeometry(0.4, 0.4, 0.4), new THREE.MeshBasicMaterial({ color: '#fff', transparent: true, opacity: 0.5 })); kitchen.add(s); steam.push(s); }
kitchen.add(at(box(4, 4, 0.2, new THREE.MeshStandardMaterial({ color: '#ffe7a8', emissive: '#ffcf70', emissiveIntensity: 1.2 })), 6, 9, -9.7)); // window
const sideLight = new THREE.PointLight('#ffd08a', 18, 30, 1.4); sideLight.position.set(6, 9, -5); kitchen.add(sideLight);

// ---------- memory cubes ----------
const cubeGeo = new THREE.BoxGeometry(0.6, 0.6, 0.6);
const cubeMat = new THREE.MeshStandardMaterial({ color: '#7ff', emissive: '#20e0ff', emissiveIntensity: 1.5, transparent: true, opacity: 0.9 });
const glowTex = canvasTex(128, 128, (g, w) => { const gr = g.createRadialGradient(64, 64, 0, 64, 64, 64); gr.addColorStop(0, 'rgba(120,255,255,0.9)'); gr.addColorStop(0.35, 'rgba(40,220,255,0.35)'); gr.addColorStop(1, 'rgba(0,150,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, w); });
const glowMat = new THREE.SpriteMaterial({ map: glowTex, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true });
const CUBES = [];
for (let i = 0; i < 140; i++) {
  const m = new THREE.Mesh(cubeGeo, cubeMat); const s = new THREE.Sprite(glowMat); s.scale.set(1.7, 1.7, 1); m.add(s); scene.add(m); m.visible = false; CUBES.push(m);
}
function hideCubes(from = 0) { for (let i = from; i < CUBES.length; i++) CUBES[i].visible = false; }

// hologram icons
function holo(kind) {
  const tex = canvasTex(256, 256, (g, w, h) => {
    g.clearRect(0, 0, w, h);
    g.strokeStyle = 'rgba(140,255,255,0.95)'; g.fillStyle = 'rgba(140,255,255,0.5)'; g.lineWidth = 8; g.lineJoin = 'round';
    g.strokeRect(10, 10, w - 20, h - 20);
    const fig = (x, y, s) => { g.fillRect(x - 14 * s, y - 70 * s, 28 * s, 28 * s); g.fillRect(x - 22 * s, y - 40 * s, 44 * s, 44 * s); g.fillRect(x - 20 * s, y + 4 * s, 16 * s, 36 * s); g.fillRect(x + 4 * s, y + 4 * s, 16 * s, 36 * s); };
    if (kind === 'dance' || kind === 'wedding') { fig(95, 150, 1); fig(161, 150, 1); g.beginPath(); g.moveTo(117, 130); g.lineTo(139, 130); g.stroke(); if (kind === 'wedding') { g.beginPath(); g.arc(128, 60, 16, 0, Math.PI * 2); g.stroke(); } }
    if (kind === 'garden') { for (let i = 0; i < 5; i++) { const x = 50 + i * 40; g.fillRect(x - 4, 140, 8, 60); g.beginPath(); g.arc(x, 130, 16, 0, Math.PI * 2); g.fill(); } g.fillRect(30, 200, 196, 12); }
    if (kind === 'pie') { g.beginPath(); g.ellipse(128, 150, 80, 34, 0, 0, Math.PI * 2); g.fill(); g.stroke(); for (let i = 0; i < 3; i++) { g.beginPath(); g.moveTo(80 + i * 30, 90); g.quadraticCurveTo(95 + i * 30, 70, 80 + i * 30, 50); g.stroke(); } }
    if (kind === 'gran') { g.fillRect(78, 60, 100, 100); g.fillStyle = 'rgba(0,40,60,0.9)'; g.beginPath(); g.arc(108, 100, 8, 0, 7); g.fill(); g.beginPath(); g.arc(148, 100, 8, 0, 7); g.fill(); g.strokeStyle = 'rgba(0,40,60,0.9)'; g.lineWidth = 5; g.beginPath(); g.arc(108, 100, 16, 0, 7); g.stroke(); g.beginPath(); g.arc(148, 100, 16, 0, 7); g.stroke(); g.beginPath(); g.arc(128, 122, 20, 0.2 * Math.PI, 0.8 * Math.PI); g.stroke(); g.fillStyle = 'rgba(140,255,255,0.6)'; g.fillRect(70, 40, 116, 24); g.fillRect(108, 20, 40, 26); }
  });
  const m = new THREE.Mesh(new THREE.PlaneGeometry(2.6, 2.6), new THREE.MeshBasicMaterial({ map: tex, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide }));
  scene.add(m); m.visible = false; return m;
}
const holos = { dance: holo('dance'), wedding: holo('wedding'), garden: holo('garden'), pie: holo('pie'), gran: holo('gran') };

// ---------- lights ----------
const hemi = new THREE.HemisphereLight('#bfe3ff', '#5a7a3a', 1.2); scene.add(hemi);
const sun = new THREE.DirectionalLight('#fff1d6', 2.4); sun.position.set(40, 60, 30); scene.add(sun); scene.add(sun.target);
sun.castShadow = true; sun.shadow.mapSize.set(4096, 4096); sun.shadow.radius = 3; sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.04;
Object.assign(sun.shadow.camera, { left: -60, right: 60, top: 60, bottom: -60, near: 1, far: 400 });
const fill = new THREE.AmbientLight('#ffffff', 0.25); scene.add(fill);

function skyGrad(top, bottom, fogC, fogNear = 60, fogFar = 260) {
  const tex = canvasTex(4, 256, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, top); gr.addColorStop(1, bottom); g.fillStyle = gr; g.fillRect(0, 0, w, h); });
  return { tex, fog: new THREE.Fog(fogC, fogNear, fogFar) };
}
const sky = new Sky(); sky.scale.setScalar(850); scene.add(sky);
const SUN = { dawn: [6, 120], day: [32, 200], golden: [9, 250] };
const sunVec = (el, az) => new THREE.Vector3().setFromSphericalCoords(1, THREE.MathUtils.degToRad(90 - el), THREE.MathUtils.degToRad(az));
const SKYU = { dawn: [3, 3.2, 0.005, 0.85], day: [2.2, 2.6, 0.003, 0.8], golden: [3.5, 3.4, 0.006, 0.86] };
function applySky(name) { const u = sky.material.uniforms; const [tb, ry, mc, mg] = SKYU[name]; u.turbidity.value = tb; u.rayleigh.value = ry; u.mieCoefficient.value = mc; u.mieDirectionalG.value = mg; u.sunPosition.value.copy(sunVec(...SUN[name])); }
const pmrem = new THREE.PMREMGenerator(renderer); const ENV = {};
{ const sc = new THREE.Scene(); const sk = new Sky(); sk.scale.setScalar(850); sc.add(sk);
  for (const n of ['dawn', 'day', 'golden']) { const u = sk.material.uniforms; const [tb, ry, mc, mg] = SKYU[n]; u.turbidity.value = tb; u.rayleigh.value = ry; u.mieCoefficient.value = mc; u.mieDirectionalG.value = mg; u.sunPosition.value.copy(sunVec(...SUN[n])); ENV[n] = pmrem.fromScene(sc).texture; } }
const SKY = {
  dawn: skyGrad('#3b5bb0', '#ffb88a', '#f2b9a0'),
  day: skyGrad('#5aa8ff', '#cfeaff', '#cfe6ff', 90, 300),
  golden: skyGrad('#4d78d6', '#ffd18a', '#ffd6a0', 80, 280),
  night: skyGrad('#050a24', '#1c2c66', '#101a40', 50, 240),
  inside: skyGrad('#1a120c', '#1a120c', '#1a120c', 200, 400),
};
function setEnv(name) {
  const s = SKY[name]; scene.background = s.tex; scene.fog = s.fog;
  const outdoor = name === 'dawn' || name === 'day' || name === 'golden';
  sky.visible = outdoor; if (outdoor) { applySky(name); scene.background = null; }
  scene.environment = outdoor ? ENV[name] : null; scene.environmentIntensity = 0.55;
  grade.uniforms.uWarm.value = name === 'night' ? -0.03 : name === 'inside' ? 0.045 : name === 'golden' ? 0.05 : 0.025;
  stars.visible = moon.visible = name === 'night';
  const night = name === 'night';
  winMatDay.emissiveIntensity = night ? 2.2 : 0; winMatDay.color.set(night ? '#ffe2a0' : '#9fc8e8');
  if (name === 'dawn') { hemi.color.set('#ffd0b0'); hemi.groundColor.set('#5a6a3a'); hemi.intensity = 1.0; sun.color.set('#ffb070'); sun.intensity = 2.0; sun.position.set(-60, 25, 40); }
  if (name === 'day') { hemi.color.set('#cfe8ff'); hemi.groundColor.set('#5a7a3a'); hemi.intensity = 1.3; sun.color.set('#fff4dc'); sun.intensity = 2.6; sun.position.set(40, 70, 30); }
  if (name === 'golden') { hemi.color.set('#ffe0b0'); hemi.groundColor.set('#6a6a3a'); hemi.intensity = 1.1; sun.color.set('#ffc47a'); sun.intensity = 2.6; sun.position.set(-50, 30, 35); }
  if (name === 'night') { hemi.color.set('#6a80d0'); hemi.groundColor.set('#10182a'); hemi.intensity = 0.55; sun.color.set('#9fb4ff'); sun.intensity = 0.7; sun.position.set(40, 80, -60); }
  if (name === 'inside') { hemi.color.set('#ffd9a8'); hemi.groundColor.set('#3a2412'); hemi.intensity = 0.7; sun.intensity = 0.0; }
  if (outdoor) { sun.position.copy(sunVec(...SUN[name]).multiplyScalar(120)); sun.intensity *= 1.25; }
}

function showOnly(groups) {
  village.visible = groups.includes('village'); hut.visible = groups.includes('hut'); kitchen.visible = groups.includes('kitchen');
}
function chars(list) { [pip, gran, keeper, farmer, ...villagers].forEach(c => c.visible = list.includes(c)); }
function hideHolos() { Object.values(holos).forEach(h => h.visible = false); }
let _t = 0, _st = 0, _rhythm = true;
function look(from, to) {
  let f = from.clone();
  if (_rhythm) {
    const shot = Math.floor(_st / 2.4) % 2;
    if (shot === 1) f.lerp(to, 0.32);
  }
  camera.position.copy(f).add(V(Math.sin(_t * 1.3) * 0.05, Math.sin(_t * 1.7 + 1) * 0.04, 0)); camera.lookAt(to);
  bokeh.uniforms.focus.value = camera.position.distanceTo(to);
}

// ---------- timeline ----------
let TL = { s1: 0, s2: 3.6, s3: 8.6, s4: 15.2, s5: 22.0, s6: 28.9, s7: 32.0, s8: 39.3, sG: 47.95, s9: 52.9, sEnd: 57.4, total: 60.2 };
window.setTL = o => { TL = { ...TL, ...o }; };

// ambient animation each frame
function ambient(t) {
  blades.rotation.z = t * 0.6;
  bell.rotation.z = Math.sin(t * 2.2) * 0.12 * Math.exp(-Math.max(0, t - 0.5) * 0.25);
  leafGlow.forEach((m, i) => { m.material.emissiveIntensity = 1 + Math.sin(t * 2 + i) * 0.6; });
  chickens.forEach((c, i) => { const a = t * 0.5 + i * 1.7; c.position.set(-6 + Math.cos(a) * 3 + i * 1.5, Math.abs(Math.sin(t * 8 + i)) * 0.15, 18 + Math.sin(a) * 2); c.rotation.y = -a; });
}

function renderAt(t) {
  _t = t; ambient(t); cubeMat.emissiveIntensity = 1.5; bloom.strength = 0.5;
  const sx = camera.position.x; sun.target.position.set(sx > 450 ? 600 : sx > 150 ? 300 : 0, 0, 0);
  hideCubes(); hideHolos();
  pip.userData.packGlow.material.emissiveIntensity = 0;
  pip.rotation.set(0, 0, 0); gran.rotation.set(0, 0, 0); keeper.rotation.set(0, 0, 0);
  gran.userData.body.rotation.set(0, 0, 0); pip.userData.body.rotation.set(0, 0, 0);
  const starts = [TL.s1, TL.s2, TL.s3, TL.s4, TL.s5, TL.s6, TL.s7, TL.s8, TL.sG, TL.s9];
  let si = 0; for (let i = 0; i < starts.length; i++) if (t >= starts[i]) si = i;
  _st = t - starts[si];
  _rhythm = ![2, 4, 8, 9].includes(si); // keep tracking shot, hug, and ending as single takes
  if (t < TL.s2) s1(t - TL.s1);
  else if (t < TL.s3) s2(t - TL.s2);
  else if (t < TL.s4) s3(t - TL.s3);
  else if (t < TL.s5) s4(t - TL.s4);
  else if (t < TL.s6) s5(t - TL.s5, TL.s6 - TL.s5);
  else if (t < TL.s7) s6(t - TL.s6);
  else if (t < TL.s8) s7(t - TL.s7, TL.s8 - TL.s7);
  else if (t < TL.sG) s8(t - TL.s8, TL.sG - TL.s8);
  else if (t < TL.s9) sG(t - TL.sG, TL.s9 - TL.sG);
  else s9(t - TL.s9, TL.total - TL.s9);
  composer.render();
}

// S1: grandma wakes under bell tree, cubes burst
function s1(t) {
  setEnv('dawn'); showOnly(['village']); chars([gran]);
  const base = V(1, 0, -6);
  // lying -> sitting up
  const up = easeOut(prog(t, 1.2, 2.6));
  gran.position.copy(base); gran.rotation.y = Math.PI * 0.5;
  gran.userData.body.rotation.z = 0; gran.userData.body.rotation.x = 0;
  gran.rotation.x = 0;
  gran.userData.body.rotation.set(-Math.PI / 2 * (1 - up), 0, 0);
  gran.userData.body.position.y = 0.6 * (1 - up);
  pose(gran, { face: t < 1.0 ? 'closed' : 'surprised', armL: -0.3 * up, armR: -0.3 * up });
  gran.userData.body.rotation.x = -Math.PI / 2 * (1 - up) * 1.0;
  // burst
  const b = prog(t, 0.9, 3.6);
  const head = V(base.x - 4.6 * (1 - up), base.y + 0.6 + 4.6 * up, base.z);
  for (let i = 0; i < 90; i++) {
    const c = CUBES[i]; if (b <= 0) break; c.visible = true;
    const a = rnd(i) * Math.PI * 2, el = 0.4 + rnd(i + 3) * 1.0, sp = 6 + rnd(i + 5) * 12;
    const k = easeOut(clamp(b * 1.3 - rnd(i + 9) * 0.3));
    c.position.set(head.x + Math.cos(a) * Math.cos(el) * sp * k, head.y + Math.sin(el) * sp * k * 1.2 + Math.sin(t * 3 + i) * 0.3, head.z + Math.sin(a) * Math.cos(el) * sp * k);
    c.rotation.set(t * 2 + i, t * 1.5 + i, 0);
  }
  const k = ease(prog(t, 0, 3.6));
  look(vlerp(V(6, 2.5, 3), V(8, 5, 8), k), V(-1, 1.5 + k * 3, -6));
}

// S2: cubes rain over village (wide)
function s2(t) {
  setEnv('dawn'); showOnly(['village']); chars(villagers);
  villagers.forEach((v, i) => { v.position.set(-10 + i * 7, 0, 8 + (i % 2) * 4); v.rotation.y = Math.PI + (i - 1.5) * 0.3; pose(v, { headX: -0.5, face: 'surprised', armR: -2.6 * ((i % 2) ? 1 : 0) }); });
  for (let i = 0; i < 120; i++) {
    const c = CUBES[i]; c.visible = true;
    const x = (rnd(i + 11) - 0.5) * 70, z = (rnd(i + 21) - 0.5) * 60 - 5;
    const start = rnd(i + 31) * 3.5, fall = clamp((t - start) / 1.6);
    c.position.set(x + (1 - fall) * 4, lerp(45 + rnd(i) * 15, 0.5, easeOut(fall)), z);
    c.rotation.set(t + i, t * 2 + i, 0);
  }
  const k = ease(prog(t, 0, 5));
  look(vlerp(V(0, 30, 50), V(0, 20, 38), k), V(0, 6 + k * 2, -6));
}

// S3: well & pumpkin close-ups, farmer picks cube, hologram
function s3(t, d) {
  setEnv('day'); showOnly(['village']); chars([farmer, villagers[1]]);
  const half = 2.6;
  if (t < half) {
    // cube plops into well, kid looks
    const v = villagers[1]; v.position.set(13, 0, 12.5); v.rotation.y = Math.atan2(-4, -2.5); pose(v, { headX: 0.4, face: 'surprised', armR: -1.2 });
    farmer.visible = false;
    const c = CUBES[0]; c.visible = true; const f = prog(t, 0, 1.0);
    c.position.set(9, lerp(14, 1.8, easeOut(f)) + (f >= 1 ? Math.sin(t * 4) * 0.15 : 0), 10); c.rotation.set(t, t * 2, 0);
    look(vlerp(V(4, 6, 20), V(5, 5.5, 18), t / half), V(9.5, 2.5, 10.5));
  } else {
    const tt = t - half;
    villagers[1].visible = false;
    const pm = pumpkins[4]; const pp = pm.position;
    farmer.position.set(pp.x - 3.2, 0, pp.z + 0.5); farmer.rotation.y = Math.PI / 2;
    const lift = easeOut(prog(tt, 0.4, 1.6));
    pose(farmer, { armR: -1.3 - lift * 0.6, armL: -0.4, face: lift > 0.5 ? 'smile' : 'surprised', headX: 0.3 });
    const c = CUBES[1]; c.visible = true;
    c.position.set(pp.x - 0.6 * lift, pp.y + 1 + lift * 2.6, pp.z); c.rotation.set(tt, tt * 1.5, 0);
    const h = holos.dance; h.visible = lift > 0.6; h.position.set(c.position.x, c.position.y + 2.2, c.position.z); h.scale.setScalar(clamp((lift - 0.6) * 2.5)); h.lookAt(camera.position);
    look(vlerp(V(pp.x + 0.5, 7, pp.z + 9), V(pp.x, 6.5, pp.z + 7.5), tt / 4), V(pp.x - 2, 3.4, pp.z));
  }
}

// S4: windmill, then grandma doesn't recognise Pip
function s4(t) {
  setEnv('day'); showOnly(['village']); chars([pip, gran]);
  const cut = 3.2;
  if (t < cut) {
    // windmill with gran silhouette falling (soft) — show windmill + fallen gran on ground waking
    pip.visible = false;
    gran.position.set(-22, 0, -18); gran.rotation.y = 0.3;
    const fall = prog(t, 0.3, 1.6);
    gran.userData.body.rotation.x = -Math.PI / 2 * easeOut(fall);
    gran.userData.body.position.y = lerp(10, 0.6, easeOut(fall)) * (fall < 1 ? 1 : 1);
    pose(gran, { face: 'closed', armL: -2.5 * (1 - fall), armR: -2.5 * (1 - fall) });
    gran.userData.body.rotation.x = -Math.PI / 2 * easeOut(fall);
    look(vlerp(V(-8, 7, -16), V(-10, 6, -15), t / cut), V(-23, 6 - fall * 3, -20));
  } else {
    const tt = t - cut;
    gran.position.set(-12, 0, 6.5); gran.rotation.y = 0.5;
    pip.position.set(lerp(-3, -6.5, easeOut(prog(tt, 0, 1.4))), 0, 8.5); pip.rotation.y = -Math.PI / 2 - 0.3;
    pose(pip, { walk: 1 - prog(tt, 1.0, 1.4), phase: tt * 12, face: tt < 2 ? 'smile' : 'worried', armR: tt > 1.2 && tt < 2.0 ? -2.6 : 0 });
    const tilt = Math.sin(clamp((tt - 1.6) / 1.2) * Math.PI) * 0.35;
    pose(gran, { face: tt < 1.8 ? 'neutral' : 'surprised', headZ: tilt, armL: -0.2 });
    const zoom = ease(prog(tt, 1.6, 3.6));
    look(vlerp(V(-9, 5.5, 22), V(-9.2, 4.8, 17.5), zoom), V(-9.2, 3.8, 7.5));
  }
}

// S5: parkour over rooftops collecting cubes
function s5(t, d) {
  setEnv('golden'); showOnly(['village']); chars([pip]);
  // path across roofs: houses[0] (-14,-2) -> houses[1] (14,-4) via ground hop, then pond, then haystack
  const P = [V(-30, 0, 6), V(-20, 0, 4), V(-14, 10.5, -2), V(-4, 0, 2), V(4, 0, 2), V(14, 10.5, -4), V(20, 0, 6), V(26, 3.6, -10), V(30, 0, -4)];
  const u = clamp(t / d) * (P.length - 1); const i = Math.min(P.length - 2, Math.floor(u)); const f = u - i;
  const a = P[i], b = P[i + 1];
  const pos = vlerp(a, b, f); const jumpH = Math.abs(b.y - a.y) > 1 || i % 2 === 1 ? 4 : 1.2;
  pos.y = lerp(a.y, b.y, f) + Math.sin(f * Math.PI) * jumpH;
  pip.position.copy(pos);
  const dir = b.clone().sub(a); pip.rotation.y = Math.atan2(dir.x, dir.z);
  const air = Math.sin(f * Math.PI) > 0.3;
  pose(pip, { walk: air ? 0.2 : 1.3, phase: t * 16, face: 'smile', armL: air ? -2.8 : 0, armR: air ? -2.8 : 0, lean: 0.25 });
  pip.userData.packGlow.material.emissiveIntensity = clamp(t / d) * 3;
  // cubes along path get collected
  for (let k = 0; k < 10; k++) {
    const c = CUBES[k]; const uu = (k + 0.6) * (P.length - 1) / 10; const ii = Math.min(P.length - 2, Math.floor(uu)); const ff = uu - ii;
    const cp = vlerp(P[ii], P[ii + 1], ff); cp.y = lerp(P[ii].y, P[ii + 1].y, ff) + 5;
    c.visible = u < uu + 0.05; c.position.copy(cp).add(V(0, Math.sin(t * 3 + k) * 0.3, 0)); c.rotation.set(t * 2, t * 3 + k, 0);
  }
  // hologram flashes: wedding, garden, pie
  const hk = ['wedding', 'garden', 'pie']; const ht = [0.45, 0.62, 0.8];
  hk.forEach((n, j) => { const s = Math.sin(clamp((t / d - ht[j]) / 0.12) * Math.PI); if (s > 0) { const h = holos[n]; h.visible = true; h.position.copy(pip.position).add(V(0, 8.5, 0)); h.scale.setScalar(s * 1.6); h.lookAt(camera.position); } });
  const cam = pip.position.clone().add(V(-9, 6, 14)); look(cam, pip.position.clone().add(V(0, 3, 0)));
}

// S6: lost & found hut, cubes on floor, despair
function s6(t) {
  bloom.strength = 0.22; cubeMat.emissiveIntensity = 0.7; setEnv('inside'); showOnly(['hut']); chars([pip]);
  const O = V(300, 0, 0);
  pip.position.copy(O).add(V(0, 0, 0)); pip.rotation.y = 0;
  const slump = easeOut(prog(t, 0.6, 2.2));
  pose(pip, { face: t > 1.2 ? 'cry' : 'sad', headX: 0.35 + slump * 0.2, armL: -0.6, armR: -0.9, lean: 0.25 * slump });
  pip.userData.body.position.y = -1.2 * slump;
  const names = ['wedding', 'garden', 'pie', 'dance'];
  for (let i = 0; i < 40; i++) { const c = CUBES[i]; c.visible = true; const a = rnd(i + 50) * Math.PI * 2, r = 1.8 + rnd(i + 51) * 4; c.position.set(O.x + Math.cos(a) * r, 0.3 + Math.floor(rnd(i + 3) * 2) * 0.6, O.z + Math.sin(a) * r + 1); c.rotation.set(0, a, 0); }
  // a few holograms flicker
  names.forEach((n, j) => { const h = holos[n]; const on = Math.sin(t * 5 + j * 1.7) > -0.2; h.visible = on; h.position.set(O.x - 4 + j * 2.7, 2.6 + (j % 2) * 0.6, O.z + 3.2); h.scale.setScalar(0.8); h.lookAt(camera.position); });
  const k = ease(prog(t, 0, 3));
  look(vlerp(V(O.x + 1, 9, O.z + 14), V(O.x + 0.5, 6, O.z + 9), k), V(O.x, 2.5, O.z));
}

// S7: Keeper enters with lantern, kneels
function s7(t, d) {
  bloom.strength = 0.22; cubeMat.emissiveIntensity = 0.7; setEnv('inside'); showOnly(['hut']); chars([pip, keeper]);
  const O = V(300, 0, 0);
  pip.position.copy(O); pip.rotation.y = 0.5;
  pose(pip, { face: t < 3 ? 'sad' : 'surprised', headX: t < 1.5 ? 0.4 : -0.1, headY: 0.4, armL: -0.6, armR: -0.9 });
  pip.userData.body.position.y = -1.2 * (1 - ease(prog(t, 3.5, 5)));
  const walkK = easeOut(prog(t, 0, 2.2));
  keeper.position.set(O.x + lerp(8, 2.8, walkK), 0, O.z + lerp(-6, -2.0, walkK)); keeper.rotation.y = lerp(-0.4, -0.95, walkK);
  const kneel = ease(prog(t, 2.2, 3.2));
  pose(keeper, { walk: 1 - walkK, phase: t * 9, face: t > 3 ? 'smile' : 'neutral', armR: -0.8, lean: kneel * 0.3, headX: kneel * 0.2 });
  keeper.userData.body.position.y = -1.0 * kneel;
  doorLight.intensity = 10 * (1 - walkK) + 2;
  for (let i = 0; i < 40; i++) { const c = CUBES[i]; c.visible = true; const a = rnd(i + 50) * Math.PI * 2, r = 1.8 + rnd(i + 51) * 4; c.position.set(O.x + Math.cos(a) * r, 0.3 + Math.floor(rnd(i + 3) * 2) * 0.6, O.z + Math.sin(a) * r + 1); }
  const k = ease(prog(t, 2.5, d));
  look(vlerp(V(O.x - 2, 7, O.z + 17), V(O.x + 1, 6, O.z + 13), k), V(O.x + 1.6, 3.2, O.z + 0.5));
}

// S8: Pip runs home, grandma pulls blueberry pie from oven
function s8(t, d) {
  const cut = 2.4;
  if (t < cut) {
    setEnv('golden'); showOnly(['village']); chars([pip]);
    pip.position.set(lerp(20, -8, t / cut), 0, 6); pip.rotation.y = -Math.PI / 2;
    pose(pip, { walk: 1.4, phase: t * 18, face: 'worried', lean: 0.3 });
    look(V(pip.position.x - 10, 4, 8.6), pip.position.clone().add(V(0, 3.2, 0)));
    return;
  }
  const tt = t - cut;
  setEnv('inside'); showOnly(['kitchen']); chars([pip, gran]);
  const O = V(600, 0, 0);
  gran.position.set(O.x - 4, 0, O.z - 3); gran.rotation.y = lerp(Math.PI, 0.6, ease(prog(tt, 0.5, 2.0)));
  const hold = ease(prog(tt, 0.3, 1.8));
  pose(gran, { armL: -1.4 * hold, armR: -1.4 * hold, face: tt > 2.6 ? 'smile' : 'neutral', headX: 0.1 });
  const handPos = gran.position.clone().add(V(Math.sin(gran.rotation.y) * 2.2, 3.4, Math.cos(gran.rotation.y) * 2.2));
  const piePos = vlerp(V(O.x - 6, 2.6, O.z - 5), handPos, hold);
  const toTable = ease(prog(tt, 3.2, 4.5));
  pie.position.copy(vlerp(piePos, V(O.x + 5, 3.75, O.z - 3), toTable)).sub(kitchen.position);
  steam.forEach((s, i) => { const ph = ((tt * 0.6 + i / steam.length) % 1); s.position.copy(pie.position).add(V(Math.sin(i * 2 + tt) * 0.6, 0.5 + ph * 4, Math.cos(i) * 0.4)); s.material.opacity = 0.55 * (1 - ph); s.rotation.set(tt, tt * 2, 0); });
  // pip in doorway
  pip.position.set(O.x + 9, 0, O.z + 6 - easeOut(prog(tt, 0, 1.2)) * 3); pip.rotation.y = -2.4;
  pose(pip, { walk: 1 - prog(tt, 0.8, 1.2), phase: tt * 14, face: tt > 1.2 ? 'surprised' : 'worried' });
  const k = ease(prog(tt, 0, d - cut));
  look(vlerp(V(O.x + 4, 7, O.z + 16), V(O.x + 1, 5.5, O.z + 9), k), V(O.x - 1, 3.5, O.z - 2));
}

// SG: grandma's line + hug
function sG(t, d) {
  bloom.strength = 0.3; setEnv('inside'); showOnly(['kitchen']); chars([pip, gran]);
  const O = V(600, 0, 0);
  pie.position.set(5, 3.75, -3);
  steam.forEach((s, i) => { const ph = ((t * 0.6 + i / steam.length) % 1); s.position.copy(pie.position).add(V(Math.sin(i * 2 + t) * 0.6, 0.5 + ph * 4, Math.cos(i) * 0.4)); s.material.opacity = 0.5 * (1 - ph); });
  const hug = ease(prog(t, d * 0.55, d * 0.8));
  gran.position.set(O.x - 0.8 + hug * 0.4, 0, O.z + 1); gran.rotation.y = Math.PI / 2;
  pip.position.set(O.x + 2.2 - hug * 0.6, 0, O.z + 1); pip.rotation.y = -Math.PI / 2;
  pose(gran, { face: t > d * 0.5 ? 'closed' : 'smile', headX: 0.35, headZ: Math.sin(t * 1.5) * 0.05, armL: -1.3 * hug - 0.2, armR: -1.3 * hug - 0.2, armLz: 0.6 * hug, armRz: -0.6 * hug });
  pose(pip, { face: hug > 0.5 ? 'closed' : 'surprised', headX: -0.25, armL: -1.5 * hug, armR: -1.5 * hug, armLz: 0.5 * hug, armRz: -0.5 * hug });
  // sparkles
  for (let i = 0; i < 12; i++) { const c = CUBES[i]; c.visible = hug > 0.3; const a = t * 0.8 + i; c.position.set(O.x + 0.6 + Math.cos(a) * 3, 4 + Math.sin(a * 1.3) * 1.5, O.z + 1 + Math.sin(a) * 3); c.scale.setScalar(0.4); }
  const k = ease(prog(t, 0, d));
  look(vlerp(V(O.x + 0.8, 6, O.z + 15), V(O.x + 0.6, 5.4, O.z + 12), k), V(O.x + 0.7, 4.0, O.z + 1));
}

// S9: night, pip on fence, cube slips from pocket with grandma's face
function s9(t, d) {
  CUBES.forEach(c => c.scale.setScalar(1));
  setEnv('night'); showOnly(['village']); chars([pip]);
  pip.position.set(-20, 1.5, 28.6); pip.rotation.y = 0;
  pose(pip, { face: t > 2.0 ? 'worried' : 'neutral', legs: 0, headX: t > 1.6 ? 0.45 : 0, armL: -0.4, armR: -0.4 });
  pip.userData.legL.rotation.x = -1.4; pip.userData.legR.rotation.x = -1.4;
  pip.userData.body.position.y = -0.4;
  const c = CUBES[0]; c.visible = true;
  const drop = easeOut(prog(t, 0.6, 1.6));
  const cp = pip.position.clone().add(V(1.5 + drop * 1.2, 2.4 - drop * 1.0, 0.8 + drop * 1.6));
  c.position.copy(cp); c.rotation.set(0, t * 0.8, 0);
  cubeMat.emissiveIntensity = 1.6 + Math.sin(t * 6) * 0.5;
  const h = holos.gran; const hs = ease(prog(t, 1.6, 2.6)); h.visible = hs > 0; h.position.copy(cp).add(V(0, 1.8, 0)); h.scale.setScalar(hs * 1.3); h.lookAt(camera.position);
  const k = ease(prog(t, 0, d));
  look(vlerp(V(-16, 4.5, 41), V(-18.5, 4.2, 36), k), V(-19.6, 3.6, 28.6));
  // bell tree glows faintly in bg
}

scene.traverse(o => { if (o.isMesh || o.isInstancedMesh) { o.castShadow = true; o.receiveShadow = true; } });
ground.castShadow = false; stars.castShadow = false; moon.castShadow = false; clouds.traverse(o => o.castShadow = false);
Object.values(holos).forEach(h => { h.castShadow = false; h.receiveShadow = false; });
CUBES.forEach(c => { c.castShadow = false; });
window.renderAt = renderAt;
window.ready = true;
