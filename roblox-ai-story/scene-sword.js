// "The Sword Picks" (Arka ep. 1) — look sample built on RISET_ANIMASI_HD.md:
// neutral daylight (no global tint), dense bevelled props, idle breathing + blinks, pose-to-pose with anticipation/overshoot.
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { GTAOPass } from 'three/addons/postprocessing/GTAOPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { SMAAPass } from 'three/addons/postprocessing/SMAAPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { lerp, clamp, prog, rnd, RB, tmat, canvasTex, makeChar, pose } from './charlib.js';
import { makeArka } from './mc-arka/arka.js';

const W = +(new URLSearchParams(location.search).get('w') || 1080), H = W * 16 / 9;
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
renderer.setSize(W, H); renderer.setPixelRatio(1);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.05;
document.body.appendChild(renderer.domElement);

const scene = new THREE.Scene();
const cam = new THREE.PerspectiveCamera(42, 9 / 16, 0.1, 600);   // ~32 mm equivalent on 9:16

// ---------- sky + light (look "cerah": neutral sun, blue sky, high fill) ----------
scene.background = canvasTex(64, 512, (g, w, h) => {
  const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#3f86e0'); gr.addColorStop(0.55, '#8cc2f5'); gr.addColorStop(1, '#d9ecfb');
  g.fillStyle = gr; g.fillRect(0, 0, w, h);
});
scene.fog = new THREE.Fog(0xcfe3f5, 120, 420);
scene.add(new THREE.HemisphereLight(0xa9d1ff, 0x6f7a52, 1.25));
const sun = new THREE.DirectionalLight(0xfff4e0, 3.2);
sun.position.set(-40, 70, 35); sun.castShadow = true;
sun.shadow.mapSize.set(4096, 4096); sun.shadow.radius = 3.5; sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.03;
Object.assign(sun.shadow.camera, { left: -60, right: 60, top: 60, bottom: -60, near: 1, far: 220 });
scene.add(sun);
const rim = new THREE.DirectionalLight(0xdbeaff, 1.3); rim.position.set(20, 18, -40); scene.add(rim);   // separates silhouettes

// ---------- helpers ----------
const M = (c, o = {}) => new THREE.MeshStandardMaterial({ color: c, roughness: 0.6, ...o });
const add = (geo, mat, x, y, z, par = scene) => { const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; par.add(m); return m; };
const cyl = (rt, rb, h, s = 20) => new THREE.CylinderGeometry(rt, rb, h, s);

// cobbles: two-tone stones with mortar, not one repeated tile
const cobble = canvasTex(1024, 1024, (g, w, h) => {
  g.fillStyle = '#8d8579'; g.fillRect(0, 0, w, h);
  for (let y = 0; y < 16; y++) for (let x = 0; x < 16; x++) {
    const r = rnd(x * 31 + y * 17), off = (y % 2) * 32;
    g.fillStyle = `hsl(${32 + r * 14},${10 + r * 10}%,${52 + rnd(x + y * 9) * 16}%)`;
    g.beginPath(); g.roundRect(x * 64 + off + 3, y * 64 + 3, 58, 58, 14); g.fill();
    g.fillStyle = 'rgba(255,255,255,0.08)'; g.beginPath(); g.roundRect(x * 64 + off + 8, y * 64 + 6, 40, 14, 7); g.fill();
  }
});
cobble.wrapS = cobble.wrapT = THREE.RepeatWrapping; cobble.repeat.set(10, 10); cobble.colorSpace = THREE.SRGBColorSpace; cobble.anisotropy = 16;
const ground = add(new THREE.PlaneGeometry(160, 160), new THREE.MeshStandardMaterial({ map: cobble, roughness: 0.92 }), 0, 0, 0);
ground.rotation.x = -Math.PI / 2;
const grass = add(new THREE.PlaneGeometry(400, 400), M('#5f9a3c', { roughness: 1 }), 0, -0.02, 0); grass.rotation.x = -Math.PI / 2;

// grass tufts + flowers around the square edge (instanced)
{
  const tuft = new THREE.ConeGeometry(0.12, 0.7, 4), flower = new THREE.SphereGeometry(0.16, 6, 5);
  const tm = new THREE.InstancedMesh(tuft, M('#6dae43'), 2400), fm = new THREE.InstancedMesh(flower, M('#ffffff'), 400);
  const o = new THREE.Object3D(), cols = ['#ffd84a', '#ff6f91', '#ffffff', '#8fb8ff'];
  for (let i = 0; i < 2400; i++) {
    const a = rnd(i) * Math.PI * 2, r = 40 + rnd(i + 7) * 40; o.position.set(Math.cos(a) * r, 0.3, Math.sin(a) * r);
    o.rotation.set((rnd(i + 3) - 0.5) * 0.5, rnd(i + 5) * 6, (rnd(i + 9) - 0.5) * 0.5); o.updateMatrix(); tm.setMatrixAt(i, o.matrix);
  }
  for (let i = 0; i < 400; i++) {
    const a = rnd(i + 99) * Math.PI * 2, r = 41 + rnd(i + 77) * 30; o.position.set(Math.cos(a) * r, 0.55, Math.sin(a) * r); o.rotation.set(0, 0, 0);
    o.updateMatrix(); fm.setMatrixAt(i, o.matrix); fm.setColorAt(i, new THREE.Color(cols[i % 4]));
  }
  tm.receiveShadow = true; scene.add(tm, fm);
}

// ---------- houses around the square (bevelled walls, framed windows, wedge roofs) ----------
const wallCols = ['#e9dcc3', '#f2e6cf', '#d8c3a5', '#e7d2b4', '#cfe0d8', '#f0d9c4'], roofCols = ['#b4473a', '#3f5f9e', '#5c7a3a', '#8a4a2e', '#2f6f73'];
function house(x, z, rotY, i) {
  const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = rotY; scene.add(g);
  const w = 10 + rnd(i) * 4, h = 9 + rnd(i + 1) * 6, d = 9;
  add(RB(w, h, d, 0.35), tmat(wallCols[i % 6], { amt: 10, spots: 300 }), 0, h / 2, 0, g);
  add(RB(w + 0.6, 0.8, d + 0.6, 0.2), M('#6b5440'), 0, 0.4, 0, g);                       // plinth
  const roof = new THREE.Shape(); roof.moveTo(-w / 2 - 0.8, 0); roof.lineTo(0, 4.5); roof.lineTo(w / 2 + 0.8, 0); roof.lineTo(-w / 2 - 0.8, 0);
  const rg = new THREE.ExtrudeGeometry(roof, { depth: d + 1.4, bevelEnabled: true, bevelSize: 0.15, bevelThickness: 0.15, bevelSegments: 2 });
  add(rg, M(roofCols[i % 5], { roughness: 0.75 }), 0, h, -(d + 1.4) / 2, g);
  const frame = M('#f7f3ea'), glass = M('#7fb2d9', { roughness: 0.15, metalness: 0.2 }), shutter = M(roofCols[(i + 2) % 5]);
  for (let fy = 0; fy < 2; fy++) for (let fx = -1; fx <= 1; fx += 2) {
    const wx = fx * w * 0.24, wy = 3.4 + fy * (h * 0.4);
    if (wy > h - 1.5) continue;
    add(RB(2.2, 2.6, 0.3, 0.08), frame, wx, wy, d / 2 + 0.05, g);
    add(new THREE.BoxGeometry(1.8, 2.2, 0.1), glass, wx, wy, d / 2 + 0.22, g);
    add(new THREE.BoxGeometry(0.12, 2.2, 0.12), frame, wx, wy, d / 2 + 0.28, g);
    add(RB(0.7, 2.6, 0.15, 0.05), shutter, wx - 1.5, wy, d / 2 + 0.1, g); add(RB(0.7, 2.6, 0.15, 0.05), shutter, wx + 1.5, wy, d / 2 + 0.1, g);
    add(RB(2.4, 0.5, 0.7, 0.1), M('#7a5a3c'), wx, wy - 1.55, d / 2 + 0.4, g);                 // flower box
    for (let k = 0; k < 4; k++) add(new THREE.SphereGeometry(0.28, 8, 6), M(['#ff6f91', '#ffd84a', '#ffffff'][k % 3]), wx - 0.8 + k * 0.55, wy - 1.15, d / 2 + 0.5, g);
  }
  add(RB(2.4, 4, 0.4, 0.12), M('#5a3d29'), 0, 2, d / 2 + 0.1, g);                           // door
  add(new THREE.SphereGeometry(0.14, 8, 6), M('#d4b04a', { metalness: 0.8, roughness: 0.3 }), 0.8, 2, d / 2 + 0.35, g);
}
for (let i = 0; i < 14; i++) { const a = -Math.PI * 0.95 + i * (Math.PI * 1.9 / 13); house(Math.sin(a) * 52, -Math.cos(a) * 52, -a, i); }

// bunting between houses
{
  const flagG = new THREE.ConeGeometry(0.55, 1.2, 3); const cols = ['#e94b3c', '#f4c542', '#3d7bd9', '#ffffff', '#4caf50'];
  for (let line = 0; line < 4; line++) {
    const a0 = -1.1 + line * 0.75, A = new THREE.Vector3(Math.sin(a0) * 46, 13, -Math.cos(a0) * 46), B = new THREE.Vector3(Math.sin(a0 + 0.6) * 46, 13, -Math.cos(a0 + 0.6) * 46);
    for (let k = 0; k <= 14; k++) {
      const p = A.clone().lerp(B, k / 14); p.y -= Math.sin(Math.PI * k / 14) * 2.2;
      const f = add(flagG, M(cols[k % 5], { side: THREE.DoubleSide }), p.x, p.y - 0.7, p.z); f.rotation.x = Math.PI; f.userData.flag = k + line * 20;
    }
  }
}

// lamp posts, market stall, barrels, crates, trees, fountain
const iron = M('#2b2f36', { metalness: 0.6, roughness: 0.4 });
for (const [x, z] of [[-14, 6], [14, 6], [-16, -14], [16, -14]]) {
  add(cyl(0.22, 0.3, 7), iron, x, 3.5, z); add(cyl(0.6, 0.6, 0.3), iron, x, 0.15, z);
  add(RB(1.1, 1.4, 1.1, 0.15), M('#fff3c4', { emissive: '#ffcf6a', emissiveIntensity: 0.25 }), x, 7.6, z); add(new THREE.ConeGeometry(0.9, 0.7, 4), iron, x, 8.6, z);
}
{
  const st = new THREE.Group(); st.position.set(-20, 0, -4); st.rotation.y = 0.5; scene.add(st);
  add(RB(6, 2.2, 3, 0.15), M('#8a5a35'), 0, 1.1, 0, st);
  for (const sx of [-2.8, 2.8]) add(cyl(0.15, 0.15, 5), M('#6b4428'), sx, 2.5, 1.3, st);
  const aw = canvasTex(256, 64, (g, w, h) => { for (let i = 0; i < 8; i++) { g.fillStyle = i % 2 ? '#ffffff' : '#d9443a'; g.fillRect(i * 32, 0, 32, h); } });
  aw.colorSpace = THREE.SRGBColorSpace; const awm = add(RB(6.6, 0.25, 3.6, 0.08), new THREE.MeshStandardMaterial({ map: aw, roughness: 0.8 }), 0, 5, 0.6, st); awm.rotation.x = -0.2;
  for (let k = 0; k < 9; k++) add(new THREE.SphereGeometry(0.35, 10, 8), M(['#e8452f', '#f4b63f', '#7cc242'][k % 3]), -2 + (k % 5) * 1, 2.55, -0.6 + Math.floor(k / 5) * 0.8, st);
}
const wood = tmat('#8b6239', { amt: 18 });
for (const [x, z] of [[18, -2], [19.4, -1.2], [-24, 8]]) { add(cyl(0.9, 0.8, 1.8), wood, x, 0.9, z); add(cyl(0.95, 0.95, 0.12), iron, x, 0.4, z); add(cyl(0.95, 0.95, 0.12), iron, x, 1.45, z); }
for (const [x, z, r] of [[21, 2, 0.3], [21.6, 3.5, -0.2], [-22, 11, 0.6]]) { const c = add(RB(1.6, 1.6, 1.6, 0.12), wood, x, 0.8, z); c.rotation.y = r; }
function tree(x, z, s) {
  add(cyl(0.5 * s, 0.7 * s, 5 * s), M('#6b4a2e'), x, 2.5 * s, z);
  for (let k = 0; k < 4; k++) add(new THREE.IcosahedronGeometry((2.2 + rnd(k + x) * 0.8) * s, 1), M(['#4f8f35', '#5ea13f', '#467f30'][k % 3], { flatShading: true }), x + (rnd(k + z) - 0.5) * 2 * s, (5.5 + k * 0.8) * s, z + (rnd(k * 3 + x) - 0.5) * 2 * s);
}
[[-30, 12, 1.2], [31, 10, 1.1], [-34, -22, 1.3], [35, -24, 1.2], [-10, -34, 1], [12, -36, 1.1]].forEach(a => tree(...a));
{ // fountain behind the rock
  const stone = tmat('#b9b2a4', { amt: 12 });
  add(cyl(5.5, 5.8, 1.4, 32), stone, 0, 0.7, -16); add(cyl(4.8, 4.8, 0.2, 32), M('#5fa8d6', { roughness: 0.05, metalness: 0.3 }), 0, 1.25, -16);
  add(cyl(0.7, 1, 4, 16), stone, 0, 2.5, -16); add(cyl(2, 1.4, 0.6, 24), stone, 0, 4.6, -16);
}

// ---------- the rock + the sword (detailed: wrapped grip, crossguard, cracks) ----------
const rockG = new THREE.DodecahedronGeometry(3.2, 1); const rp = rockG.attributes.position;
for (let i = 0; i < rp.count; i++) { const k = 1 + (rnd(i * 7.3) - 0.5) * 0.22; rp.setXYZ(i, rp.getX(i) * k, rp.getY(i) * k * 0.72, rp.getZ(i) * k); }
rockG.computeVertexNormals();
const rock = add(rockG, tmat('#8f8a80', { amt: 26, spots: 900, rough: 0.95 }), 0, 1.7, 0); rock.material.flatShading = true;
add(cyl(4.2, 4.6, 0.5, 9), tmat('#a39d90', { amt: 14 }), 0, 0.25, 0);                     // stone base ring
const sword = new THREE.Group(); sword.position.set(0, 3.4, 0); scene.add(sword);
const steel = M('#dfe6ee', { metalness: 1, roughness: 0.22 }), gold = M('#d2a845', { metalness: 1, roughness: 0.3 });
const bladeShape = new THREE.Shape(); bladeShape.moveTo(-0.32, 0); bladeShape.lineTo(-0.26, 4.2); bladeShape.lineTo(0, 4.9); bladeShape.lineTo(0.26, 4.2); bladeShape.lineTo(0.32, 0);
const blade = add(new THREE.ExtrudeGeometry(bladeShape, { depth: 0.06, bevelEnabled: true, bevelSize: 0.05, bevelThickness: 0.04, bevelSegments: 2 }), steel, 0, -2.2, -0.03, sword);
blade.rotation.z = 0;
add(RB(2.4, 0.32, 0.42, 0.12), gold, 0, 2.75, 0, sword);
for (let k = 0; k < 6; k++) add(new THREE.TorusGeometry(0.17, 0.06, 6, 14), M('#4a2c1f'), 0, 3.1 + k * 0.2, 0, sword).rotation.x = Math.PI / 2;
add(cyl(0.15, 0.15, 1.3, 10), M('#3a2218'), 0, 3.55, 0, sword);
add(new THREE.SphereGeometry(0.3, 16, 12), gold, 0, 4.35, 0, sword);
add(new THREE.OctahedronGeometry(0.18), M('#3fd0c8', { emissive: '#3fd0c8', emissiveIntensity: 0.6, roughness: 0.2 }), 0, 2.75, 0.24, sword);

// ---------- crowd (varied palettes, idle breathing with random phase) ----------
const palettes = [['#d9443a', '#2c3e66'], ['#3d7bd9', '#3a3a3a'], ['#f4c542', '#5a4632'], ['#4caf50', '#2f3b52'], ['#ffffff', '#36506e'],
  ['#8e5bd6', '#2b2b2b'], ['#ff8fa3', '#40506a'], ['#2f8f8a', '#5b4636'], ['#e8803a', '#334'], ['#c7d64f', '#3c3c55']];
const skins = ['#f1c9a5', '#d99a6c', '#a86b45', '#f6d7b8', '#7d4b2f'];
const crowd = [];
for (let i = 0; i < 16; i++) {
  const [shirt, pants] = palettes[i % palettes.length];
  const c = makeChar({ shirt, pants, skin: skins[i % 5], top: ['tee', 'hoodie', 'polo', 'tee'][i % 4], shoes: ['#222', '#f3f0ea', '#6b3b22'][i % 3] });
  const a = -2.2 + (i / 15) * 4.4, r = 9 + rnd(i + 4) * 4;
  c.position.set(Math.sin(a) * r, 0, Math.cos(a) * r * 0.8 - 1); c.lookAt(0, 0, 0); c.rotation.y += (rnd(i) - 0.5) * 0.5;
  c.traverse(o => { if (o.isMesh) o.castShadow = o.receiveShadow = true; });
  c.userData.ph = rnd(i + 21) * 6.28; scene.add(c); crowd.push(c);
}

// ---------- Arka + broom ----------
const arka = await makeArka(); scene.add(arka);
const broom = new THREE.Group();
add(cyl(0.09, 0.09, 5.2, 10), tmat('#a0743f', { amt: 12 }), 0, 0, 0, broom);
add(cyl(0.25, 0.8, 1.7, 14), M('#d8b46a', { roughness: 0.95 }), 0, -3.2, 0, broom);
add(cyl(0.22, 0.22, 0.2, 12), M('#b33a2e'), 0, -2.4, 0, broom);
arka.userData.armR.add(broom); broom.position.set(0, -1.9, 0.35); broom.rotation.x = 0.25;

// ---------- motion helpers (RISET_ANIMASI_HD §4) ----------
const back = (k, s = 1.9) => 1 + (s + 1) * Math.pow(k - 1, 3) + s * Math.pow(k - 1, 2);   // ease-out with ~10% overshoot
const sn = (t, f, ph = 0) => Math.sin(t * f + ph);
const noise = (t, s) => (sn(t, 1.3, s) + sn(t, 2.1, s * 2) * 0.5 + sn(t, 3.7, s * 3) * 0.25) / 1.75;
// value of a pose channel at time t: keys [[time, value]], each move = 3-frame anticipation + back-ease + settle
function key(t, keys, dur = 0.22) {
  let v = keys[0][1];
  for (let i = 1; i < keys.length; i++) {
    const [tk, val] = keys[i], from = v, k = (t - tk) / dur;
    if (k <= 0) { const ant = clamp((t - (tk - 0.06)) / 0.06); v = from - (val - from) * 0.08 * Math.sin(ant * Math.PI); break; }
    v = k >= 1 ? val : lerp(from, val, back(k));
  }
  return v;
}
function breathe(ch, t, ph) {
  const p = ch.userData; const b = sn(t, 1.8, ph);
  p.torso && (p.torso.scale.y = 1 + b * 0.012);
  p.headPiv.position.y += b * 0.025;
  p.armL.rotation.z += -0.03 - b * 0.02; p.armR.rotation.z += 0.03 + b * 0.02;
  p.headPiv.rotation.y += noise(t * 0.6, ph) * 0.035; p.headPiv.rotation.x += noise(t * 0.5, ph + 3) * 0.025;
}
const headY0 = new Map();
function resetHead(ch) { const p = ch.userData; if (!headY0.has(ch)) headY0.set(ch, p.headPiv.position.y); p.headPiv.position.y = headY0.get(ch); }
const blinkAt = (t, list) => list.some(b => t >= b && t < b + 0.07);   // 4 frames at 60 fps

// ---------- shots ----------
const shots = [
  { a: 0, b: 2.0, cam: t => { const k = prog(t, 0, 2.0); const e = 1 - Math.pow(1 - k, 2);
      cam.position.set(lerp(-6, -3, e), lerp(44, 14, e), lerp(46, 22, e)); cam.lookAt(0, lerp(2, 3.5, e), 0); cam.fov = 46; } },
  { a: 2.0, b: 4.0, cam: t => { const k = prog(t, 2.0, 4.0);
      cam.position.set(lerp(17.6, 16.9, k), 4.3 + noise(t, 5) * 0.02, lerp(26.6, 25.4, k)); cam.lookAt(10.3, 2.7, 15.3); cam.fov = 40; } },
];

const composer = new EffectComposer(renderer);
composer.addPass(new RenderPass(scene, cam));
const gtao = new GTAOPass(scene, cam, W, H); gtao.updateGtaoMaterial({ radius: 0.6, distanceFallOff: 1, thickness: 1.2 }); gtao.blendIntensity = 0.8; composer.addPass(gtao);
composer.addPass(new UnrealBloomPass(new THREE.Vector2(W / 2, H / 2), 0.28, 0.5, 0.86));
composer.addPass(new SMAAPass(W, H));
composer.addPass(new OutputPass());

window.renderAt = t => {
  const shot = shots.find(s => t < s.b) || shots.at(-1); shot.cam(t); cam.updateProjectionMatrix();
  scene.traverse(o => { if (o.userData.flag !== undefined) o.rotation.z = Math.sin(t * 3 + o.userData.flag * 0.7) * 0.15; });
  // crowd: idle, a few glance at the sword / each other
  crowd.forEach((c, i) => { resetHead(c); pose(c, { headY: Math.sin(t * 0.4 + i) * 0.15, armR: i % 5 === 0 ? -0.35 : 0 }); breathe(c, t, c.userData.ph);
    c.setFace(blinkAt(t, [0.8 + rnd(i) * 2, 2.9 + rnd(i + 1) * 1]) ? 'closed' : (i % 3 ? 'smile' : 'neutral')); });
  sword.rotation.y = Math.sin(t * 0.7) * 0.03;
  sword.children.at(-1).material.emissiveIntensity = 0.5 + Math.max(0, Math.sin(t * 6)) * 0.6;
  // Arka: walks 2 steps in, plants feet, settles, broom tap, glance (eyes -> head), smirk
  const p = arka.userData; resetHead(arka);
  const walkK = prog(t, 2.0, 2.75), stepPh = walkK * Math.PI * 2;      // 2 steps = 1 cycle, stride matches travel
  arka.position.set(lerp(8.6, 10.4, back(walkK, 1.2)), 0, lerp(14.2, 15.4, back(walkK, 1.2)));
  arka.rotation.y = lerp(1.0, 0.55, back(prog(t, 2.6, 2.9)));
  pose(arka, { walk: walkK < 1 ? 1 - walkK * 0.3 : 0, phase: stepPh,
    armR: key(t, [[0, -0.5], [3.0, -0.9], [3.18, -0.45]], 0.16),                       // broom tap down/up
    lean: key(t, [[0, 0.06], [2.75, -0.03], [3.0, 0.02]]),                              // stop -> slight lean back -> settle
    tilt: key(t, [[0, 0], [2.9, 0.06]], 0.3),                                           // contrapposto
    headY: key(t, [[0, -0.1], [3.25, 0.32]], 0.2), headX: key(t, [[0, 0], [3.25, -0.05]]) });
  p.hair.rotation.x = -key(t, [[0, 0], [2.75, 0.05], [2.95, 0]], 0.25) * 0.5;           // hair lags the stop
  breathe(arka, t, 1.7);
  const face = t < 3.05 ? 'cool' : t < 3.2 ? 'lookRight' : 'smirk';
  arka.setFace(blinkAt(t, [2.45, 3.6]) ? 'happyClosed' : face);
  composer.render();
};
window.ready = true;
