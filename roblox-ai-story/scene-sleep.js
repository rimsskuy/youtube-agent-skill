// "The monster that moves when you sleep" — episode with BIMO. Moonlit-horror preset (PLAYBOOK sub-genre A).
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import { lerp, clamp, ease, easeOut, prog, V, rnd, box, at, canvasTex, noiseTex, RB, tmat, makeChar, pose, rm } from './charlib.js';
import { makeBimo, BIMO_POSES } from './mascot.js';

const W = 720, H = 1280;
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
renderer.setSize(W, H); renderer.setPixelRatio(1);
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.0;
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
document.body.appendChild(renderer.domElement);

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(48, W / H, 0.1, 1200);
const composer = new EffectComposer(renderer);
composer.addPass(new RenderPass(scene, camera));
const bloom = new UnrealBloomPass(new THREE.Vector2(W, H), 0.75, 0.6, 0.82); composer.addPass(bloom);
composer.addPass(new OutputPass());
const grade = new ShaderPass({
  uniforms: { tDiffuse: { value: null }, uSat: { value: 1.12 }, uCon: { value: 1.1 }, uVig: { value: 0.42 }, uRed: { value: 0 }, uEye: { value: 0 }, uFade: { value: 0 } },
  vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }',
  fragmentShader: `uniform sampler2D tDiffuse; uniform float uSat,uCon,uVig,uRed,uEye,uFade; varying vec2 vUv;
    void main(){ vec3 c = texture2D(tDiffuse, vUv).rgb;
      float l = dot(c, vec3(0.299,0.587,0.114)); c = mix(vec3(l), c, uSat); c = (c-0.5)*uCon+0.5;
      c = mix(c, vec3(l*1.25, l*0.18, l*0.15), uRed*0.55); c += vec3(0.12,0.0,0.0)*uRed;
      vec2 d = vUv-0.5; d.x *= 0.62; c *= 1.0 - uVig*smoothstep(0.22,0.75,length(d)*1.35);
      float edge = 0.58*(1.0-uEye); c *= 1.0 - smoothstep(edge-0.06, edge, abs(vUv.y-0.5));
      c *= 1.0 - uFade;
      gl_FragColor = vec4(clamp(c,0.0,1.0),1.0); }`
});
composer.addPass(grade);

// ---------- sky, moon, fog, lights ----------
scene.fog = new THREE.FogExp2('#101a36', 0.0105);
const skyTex = canvasTex(64, 512, (g, w, h) => {
  const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#050816'); gr.addColorStop(0.55, '#0f1a3f'); gr.addColorStop(1, '#2b3a6b');
  g.fillStyle = gr; g.fillRect(0, 0, w, h);
});
const sky = new THREE.Mesh(new THREE.SphereGeometry(900, 32, 16), new THREE.MeshBasicMaterial({ map: skyTex, side: THREE.BackSide, fog: false }));
scene.add(sky);
const starGeo = new THREE.BufferGeometry(); const sp = [];
for (let i = 0; i < 900; i++) { const th = rnd(i) * Math.PI * 2, ph = 0.08 + rnd(i + 7) * 1.2; sp.push(Math.cos(th) * Math.cos(ph) * 850, Math.sin(ph) * 850, Math.sin(th) * Math.cos(ph) * 850); }
starGeo.setAttribute('position', new THREE.Float32BufferAttribute(sp, 3));
const stars = new THREE.Points(starGeo, new THREE.PointsMaterial({ color: '#cfe0ff', size: 2.2, sizeAttenuation: false, fog: false }));
scene.add(stars);
const moon = new THREE.Mesh(new THREE.SphereGeometry(26, 32, 16), new THREE.MeshBasicMaterial({ color: '#eef3ff', fog: false }));
moon.position.set(-260, 330, -620); scene.add(moon);
const hemi = new THREE.HemisphereLight('#6d8ad6', '#1b2440', 0.75); scene.add(hemi);
const moonL = new THREE.DirectionalLight('#a9c2ff', 1.6); moonL.position.set(-40, 70, -30); moonL.castShadow = true;
moonL.shadow.mapSize.set(1536, 1536); Object.assign(moonL.shadow.camera, { left: -70, right: 70, top: 70, bottom: -70, near: 1, far: 220 }); moonL.shadow.bias = -0.0008;
scene.add(moonL); scene.add(moonL.target);
const fillL = new THREE.PointLight('#9db4ff', 0, 26, 1.2); scene.add(fillL);
const redL = new THREE.PointLight('#ff2a2a', 0, 90, 1.4); redL.position.set(8, 13, -48); scene.add(redL);

// ---------- materials ----------
const snowM = new THREE.MeshStandardMaterial({ map: noiseTex('#dfe8f6', { size: 256, amt: 9, spots: 4000, rep: 40 }), roughness: 0.92 });
const roadM = new THREE.MeshStandardMaterial({ map: noiseTex('#b9c6dc', { size: 256, amt: 12, spots: 3000, rep: 20 }), roughness: 0.95 });
const winOn = () => new THREE.MeshStandardMaterial({ color: '#2a1a08', emissive: '#ffbf5e', emissiveIntensity: 2.2 });
const WINDOWS = []; const LAMPS = []; const LAMP_LIGHTS = [];

// ---------- groups ----------
const town = new THREE.Group(), stairs = new THREE.Group(), room = new THREE.Group();
scene.add(town, stairs, room);
stairs.position.set(-600, 0, 0); room.position.set(600, 0, 0);

const ground = new THREE.Mesh(new THREE.PlaneGeometry(700, 700), snowM); ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; town.add(ground);
const road = new THREE.Mesh(new THREE.PlaneGeometry(14, 160), roadM); road.rotation.x = -Math.PI / 2; road.position.set(0, 0.02, -15); road.receiveShadow = true; town.add(road);

function signTex(lines, bg, fg, w = 512, h = 160, glow) {
  return canvasTex(w, h, (g) => {
    g.fillStyle = bg; g.fillRect(0, 0, w, h); g.textAlign = 'center'; g.textBaseline = 'middle';
    if (glow) { g.shadowColor = glow; g.shadowBlur = 18; }
    lines.forEach(([txt, size, y]) => { g.fillStyle = fg; g.font = `900 ${size}px "Archivo Black", Arial Black, sans-serif`; g.fillText(txt, w / 2, y); });
  });
}
function clockTex(hh, mm, glow = '#fff3c4') {
  return canvasTex(512, 512, (g) => {
    g.fillStyle = '#20180f'; g.fillRect(0, 0, 512, 512);
    g.fillStyle = glow; g.beginPath(); g.arc(256, 256, 236, 0, 7); g.fill();
    g.strokeStyle = '#3a2a18'; g.lineWidth = 16; g.stroke();
    g.fillStyle = '#2b1f12';
    for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; g.save(); g.translate(256 + Math.sin(a) * 196, 256 - Math.cos(a) * 196); g.rotate(a); g.fillRect(-7, -22, 14, 44); g.restore(); }
    const hand = (ang, len, wd) => { g.save(); g.translate(256, 256); g.rotate(ang); g.fillRect(-wd / 2, -len, wd, len + 24); g.restore(); };
    hand(((hh % 12) + mm / 60) / 12 * Math.PI * 2, 120, 22); hand(mm / 60 * Math.PI * 2, 182, 14);
    g.beginPath(); g.arc(256, 256, 18, 0, 7); g.fill();
  });
}

// ---------- town builders ----------
function house(x, z, rotY, wall, roof, opts = {}) {
  const gp = new THREE.Group(); gp.position.set(x, 0, z); gp.rotation.y = rotY; gp.scale.setScalar(opts.s || 1.4); town.add(gp);
  const s = 1, hw = 10 * s, hh = 8 * s;
  const body = new THREE.Mesh(RB(hw, hh, 9, 0.25), tmat(wall, { amt: 16, spots: 900 })); body.position.y = hh / 2; body.castShadow = body.receiveShadow = true; gp.add(body);
  const r = new THREE.Mesh(new THREE.ConeGeometry(hw * 0.78, 4.5, 4), tmat(roof, { amt: 18 })); r.rotation.y = Math.PI / 4; r.scale.z = 0.9; r.position.y = hh + 2.25; r.castShadow = true; gp.add(r);
  const cap = new THREE.Mesh(new THREE.ConeGeometry(hw * 0.62, 2.4, 4), snowM); cap.rotation.y = Math.PI / 4; cap.scale.z = 0.9; cap.position.y = hh + 3.6; gp.add(cap);
  const ch = rm(1.2, 3, 1.2, 0.1, '#5a4a44'); ch.position.set(hw * 0.25, hh + 3.2, -1.5); gp.add(ch);
  const wins = [];
  [-hw * 0.28, hw * 0.28].forEach(wx => { [hh * 0.32, hh * 0.72].forEach(wy => { if (wy < hh * 0.4 && Math.abs(wx) < 2) return; const m = winOn(); const wmesh = new THREE.Mesh(RB(2, 1.9, 0.3, 0.08), m); wmesh.position.set(wx, wy, 4.55); gp.add(wmesh); wins.push(m); WINDOWS.push(m);
    const fr = rm(2.4, 0.25, 0.4, 0.05, '#efe6d8'); fr.position.set(wx, wy - 1.05, 4.6); gp.add(fr); }); });
  const door = rm(1.9, 3.4, 0.35, 0.1, opts.door || '#5b3a24'); door.position.set(0, 1.7, 4.55); gp.add(door);
  gp.userData.wins = wins; return gp;
}
function lamp(x, z, light) {
  const gp = new THREE.Group(); gp.position.set(x, 0, z); town.add(gp);
  const pole = box(0.35, 7, 0.35, '#262b38'); pole.position.y = 3.5; pole.castShadow = true; gp.add(pole);
  const arm = box(1.6, 0.2, 0.2, '#262b38'); arm.position.set(x > 0 ? -0.7 : 0.7, 7, 0); gp.add(arm);
  const m = new THREE.MeshStandardMaterial({ color: '#332211', emissive: '#ffd08a', emissiveIntensity: 3 }); LAMPS.push(m);
  const head = new THREE.Mesh(RB(1.1, 0.7, 1.1, 0.12), m); head.position.set(x > 0 ? -1.4 : 1.4, 6.6, 0); gp.add(head);
  if (light) { const pl = new THREE.PointLight('#ffc27a', 26, 24, 1.5); pl.position.copy(head.position).add(V(0, -0.6, 0)); gp.add(pl); LAMP_LIGHTS.push(pl); }
  return gp;
}
function pine(x, z, s = 1) {
  const gp = new THREE.Group(); gp.position.set(x, 0, z); gp.scale.setScalar(s); town.add(gp);
  gp.add(at(rm(0.9, 3, 0.9, 0.15, '#4a3222'), 0, 1.5, 0));
  for (let k = 0; k < 3; k++) { const c = new THREE.Mesh(new THREE.ConeGeometry(3.4 - k * 0.8, 3.4, 7), tmat('#1f4a3a', { amt: 14 })); c.position.y = 3.6 + k * 2; c.castShadow = true; gp.add(c);
    const sc = new THREE.Mesh(new THREE.ConeGeometry(2.4 - k * 0.6, 1.4, 7), snowM); sc.position.y = 4.8 + k * 2; gp.add(sc); }
}

// street layout: main street along z, clock tower at the end
const HOUSES = [];
[[16, 30, '#c9b8a3', '#7a3b2e'], [16, 10, '#8fa7c4', '#3a3f5c'], [16, -12, '#d9c48f', '#6b3a2a'], [-16, 30, '#b9cfb1', '#47334a'], [-16, -12, '#e0c6c0', '#3b4f6b'], [-16, -34, '#a9b8d4', '#6b3a2a'], [16, -34, '#cfa98c', '#2f3b52']]
  .forEach(([x, z, w, r]) => HOUSES.push(house(x, z, x > 0 ? -Math.PI / 2 : Math.PI / 2, w, r)));
for (let k = 0; k < 14; k++) { const side = k % 2 ? 1 : -1; house(side * (34 + rnd(k) * 8), 40 - k * 9, side > 0 ? -Math.PI / 2 : Math.PI / 2, ['#b7c3d6', '#d8c7a8', '#c4a7a7', '#a7c4b5'][k % 4], ['#3a3f5c', '#6b3a2a'][k % 2], { s: 1.25 }); }
[[-8, 34, 1], [8, 20, 1], [-8, 4, 1], [8, -6, 1], [-8, -22, 1], [8, -40, 1]].forEach(([x, z, l]) => lamp(x, z, l));
for (let k = 0; k < 40; k++) pine((rnd(k + 3) > 0.5 ? 1 : -1) * (48 + rnd(k) * 60), 60 - rnd(k + 9) * 170, 0.9 + rnd(k + 1) * 0.8);

// bakery (left, z=12)
const bakery = house(-16, 12, Math.PI / 2, '#f2d6a8', '#9b2d2d', { door: '#7a2a1a' });
const bakSign = new THREE.Mesh(new THREE.PlaneGeometry(8, 2.5), new THREE.MeshStandardMaterial({ map: signTex([['BAKERY', 64, 58], ['OPEN ALL NIGHT', 34, 122]], '#2a140c', '#ffd27a', 512, 160, '#ffae42'), emissive: '#ffffff', emissiveMap: signTex([['BAKERY', 64, 58], ['OPEN ALL NIGHT', 34, 122]], '#000000', '#ffb04a', 512, 160, '#ffae42'), emissiveIntensity: 1.6 }));
bakSign.position.set(0, 9.2, 4.7); bakery.add(bakSign);
const bakL = new THREE.PointLight('#ffb35a', 18, 16, 1.5); bakL.position.set(0, 3, 7); bakery.add(bakL);

// school (right, z=-30 behind the houses, facing street) + 3:00 clock
const school = new THREE.Group(); school.position.set(28, 0, -58); school.rotation.y = -Math.PI / 2; town.add(school);
school.add(at(new THREE.Mesh(RB(26, 11, 10, 0.3), tmat('#8c4a3a', { amt: 18 })), 0, 5.5, 0));
for (let i = -3; i <= 3; i++) for (const wy of [3.2, 7.6]) { const m = winOn(); WINDOWS.push(m); school.add(at(new THREE.Mesh(RB(2.4, 2, 0.3, 0.08), m), i * 3.4, wy, 5.05)); }
school.add(at(new THREE.Mesh(new THREE.PlaneGeometry(9, 2.2), new THREE.MeshStandardMaterial({ map: signTex([['SCHOOL', 80, 80]], '#1d2742', '#ffffff'), emissive: '#ffffff', emissiveIntensity: 0.25, emissiveMap: signTex([['SCHOOL', 80, 80]], '#1d2742', '#ffffff') })), 0, 12.4, 5.06));
const schClock = new THREE.Mesh(new THREE.CircleGeometry(1.8, 40), new THREE.MeshStandardMaterial({ map: clockTex(3, 0), emissive: '#ffffff', emissiveMap: clockTex(3, 0), emissiveIntensity: 0.6 }));
schClock.position.set(0, 15, 5.1); school.add(schClock); school.add(at(new THREE.Mesh(new THREE.ConeGeometry(4.2, 4, 4), tmat('#2f3b52')), 0, 13.6, 0));

// clock tower (end of street)
const tower = new THREE.Group(); tower.position.set(0, 0, -80); town.add(tower);
const stoneM = tmat('#6c7386', { amt: 20, spots: 1400, lines: (g, w, h) => { g.strokeStyle = 'rgba(0,0,0,0.25)'; g.lineWidth = 2; for (let y = 0; y < h; y += 16) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); for (let x = (y / 16) % 2 * 16; x < w; x += 32) { g.beginPath(); g.moveTo(x, y); g.lineTo(x, y + 16); g.stroke(); } } } });
const towerBody = new THREE.Mesh(RB(9, 34, 9, 0.3), stoneM); towerBody.position.y = 17; towerBody.castShadow = true; tower.add(towerBody);
const tClockTex = clockTex(2, 17, '#f6e7bf');
for (let k = 0; k < 4; k++) { const f = new THREE.Mesh(new THREE.CircleGeometry(3.6, 48), new THREE.MeshStandardMaterial({ map: tClockTex, emissive: '#ffe8b0', emissiveMap: tClockTex, emissiveIntensity: 0.9 })); const a = k * Math.PI / 2; f.position.set(Math.sin(a) * 4.62, 27, Math.cos(a) * 4.62); f.rotation.y = a; tower.add(f); }
tower.add(at(new THREE.Mesh(RB(10.5, 4.5, 10.5, 0.3), tmat('#3b4152')), 0, 36, 0));
const towerRoof = new THREE.Mesh(new THREE.ConeGeometry(8.2, 11, 4), tmat('#2a2f42')); towerRoof.rotation.y = Math.PI / 4; towerRoof.position.y = 43.8; tower.add(towerRoof);
const towerUp = new THREE.PointLight('#7f9cff', 60, 60, 1.3); towerUp.position.set(0, 6, 9); tower.add(towerUp);
const tDoor = rm(3.2, 5, 0.4, 0.1, '#2d1d12'); tDoor.position.set(0, 2.5, 4.62); tower.add(tDoor);
[[-1, 1.2], [1, 1.2], [-1, 3.6], [1, 3.6]].forEach(([s, y]) => { const c = box(4.2, 0.22, 0.12, '#8a8f99', { metalness: 0.8, roughness: 0.3 }); c.rotation.z = s * 0.45; c.position.set(0, y, 4.9); tower.add(c); });

// siren pole
const siren = new THREE.Group(); siren.position.set(8, 0, -48); town.add(siren);
siren.add(at(box(0.5, 13, 0.5, '#3a3f4b'), 0, 6.5, 0));
const sirenM = new THREE.MeshStandardMaterial({ color: '#400', emissive: '#ff2020', emissiveIntensity: 0.3 });
siren.add(at(new THREE.Mesh(new THREE.SphereGeometry(0.9, 16, 12), sirenM), 0, 13.6, 0));
[-1, 1].forEach(s => { const horn = new THREE.Mesh(new THREE.CylinderGeometry(0.3, 1.0, 1.8, 12), tmat('#c9ccd4')); horn.rotation.z = s * Math.PI / 2; horn.position.set(s * 1.4, 12.4, 0); siren.add(horn); });

// power plant (far left) + explosion rig
const plant = new THREE.Group(); plant.position.set(-62, 0, -95); town.add(plant);
plant.add(at(new THREE.Mesh(RB(24, 12, 16, 0.3), tmat('#4a5060')), 0, 6, 0));
[-6, 6].forEach((x, i) => { const st = new THREE.Mesh(new THREE.CylinderGeometry(1.8, 2.4, 26, 16), tmat('#7b808c')); st.position.set(x, 13, -3); plant.add(st);
  const tip = new THREE.Mesh(new THREE.SphereGeometry(0.5, 8, 8), new THREE.MeshStandardMaterial({ color: '#400', emissive: '#ff3b3b', emissiveIntensity: 2 })); tip.position.set(x, 26.4, -3); plant.add(tip); });
for (let i = -2; i <= 2; i++) { const m = winOn(); WINDOWS.push(m); plant.add(at(new THREE.Mesh(RB(2.6, 1.6, 0.3, 0.06), m), i * 4.2, 7, 8.05)); }
const fire = new THREE.Mesh(new THREE.SphereGeometry(1, 24, 16), new THREE.MeshBasicMaterial({ color: '#ffb347', transparent: true, opacity: 0, fog: false }));
const fireCore = new THREE.Mesh(new THREE.SphereGeometry(1, 24, 16), new THREE.MeshBasicMaterial({ color: '#fff2c0', transparent: true, opacity: 0, fog: false }));
fire.position.set(0, 14, 0); fireCore.position.copy(fire.position); plant.add(fire, fireCore);
const fireL = new THREE.PointLight('#ff8a2a', 0, 260, 1.2); fireL.position.set(0, 18, 10); plant.add(fireL);
const debris = []; for (let i = 0; i < 26; i++) { const d = box(0.8 + rnd(i) * 1.2, 0.8 + rnd(i + 1), 0.8 + rnd(i + 2), i % 3 ? '#3b3f48' : '#ff7a2a', i % 3 ? {} : { emissive: '#ff5a1a', emissiveIntensity: 2 }); d.visible = false; plant.add(d); debris.push(d); }

// footprints: trail along the street toward the camera, growing toward the tower
const footM = new THREE.MeshStandardMaterial({ color: '#8fa0bd', roughness: 1 });
function footprint(x, z, s, rot = 0) { const f = new THREE.Mesh(RB(0.9 * s, 0.05, 1.7 * s, 0.04), footM); f.position.set(x, 0.05, z); f.rotation.y = rot; f.receiveShadow = true; town.add(f); return f; }
const TRAIL = []; for (let i = 0; i < 26; i++) { const z = -70 + i * 3.6; const s = 2.6 - i * 0.07; TRAIL.push(footprint((i % 2 ? 1.2 : -1.2) * s * 0.6, z, s)); }
const NEAR = []; for (let i = 0; i < 10; i++) NEAR.push(footprint((i % 2 ? 0.8 : -0.8), 8 - i * 2.4, 1.5));

// snowfall
const flakes = 3500; const fp = new Float32Array(flakes * 3); const fBase = [];
for (let i = 0; i < flakes; i++) { fBase.push([(rnd(i) - 0.5) * 120, rnd(i + 3) * 40, (rnd(i + 5) - 0.5) * 160]); }
const flakeGeo = new THREE.BufferGeometry(); flakeGeo.setAttribute('position', new THREE.BufferAttribute(fp, 3));
const snowfall = new THREE.Points(flakeGeo, new THREE.PointsMaterial({ color: '#ffffff', size: 0.16, transparent: true, opacity: 0.85 }));
scene.add(snowfall);

// ---------- props ----------
const cans = new THREE.Group(); town.add(cans); cans.position.set(7.5, 0, -16);
cans.add(at(rm(5.5, 2.6, 2.4, 0.1, '#7a5638'), 0, 1.3, 0));
const canMs = ['#2fd16a', '#ffd23f', '#3fb6ff'].map(c => new THREE.MeshStandardMaterial({ color: c, metalness: 0.6, roughness: 0.35, emissive: c, emissiveIntensity: 0.15 }));
let ci = 0; for (let row = 0; row < 5; row++) for (let i = 0; i < 6 - row; i++) { const c = new THREE.Mesh(new THREE.CylinderGeometry(0.32, 0.32, 0.9, 12), canMs[ci++ % 3]); c.position.set((i - (5 - row) / 2) * 0.72, 3.05 + row * 0.92, 0); cans.add(c); }
const priceSign = new THREE.Mesh(new THREE.PlaneGeometry(2.6, 1.3), new THREE.MeshStandardMaterial({ map: signTex([['50¢', 110, 80]], '#ffffff', '#d9521c', 320, 160), emissive: '#ffffff', emissiveIntensity: 0.3, emissiveMap: signTex([['50¢', 110, 80]], '#ffffff', '#d9521c', 320, 160) }));
priceSign.position.set(-2.2, 2.1, 1.25); cans.add(priceSign);

// ---------- interiors ----------
// spiral stairs (stairs group)
const stairStone = tmat('#5f6576', { amt: 18 });
const wallCyl = new THREE.Mesh(new THREE.CylinderGeometry(11, 11, 70, 28, 1, true), new THREE.MeshStandardMaterial({ map: noiseTex('#3d4252', { size: 256, amt: 18, rep: 4 }), side: THREE.BackSide, roughness: 0.95 })); wallCyl.position.y = 35; stairs.add(wallCyl);
const STEPS = 90; for (let i = 0; i < STEPS; i++) { const a = i * 0.32, y = i * 0.62; const st = new THREE.Mesh(RB(7, 0.5, 2.2, 0.08), stairStone); st.position.set(Math.cos(a) * 6, y, Math.sin(a) * 6); st.rotation.y = -a; st.castShadow = st.receiveShadow = true; stairs.add(st); }
const candleLights = []; for (let k = 0; k < 4; k++) { const a = k * 1.9 + 0.8, y = 6 + k * 13; const fl = new THREE.Mesh(new THREE.SphereGeometry(0.25, 8, 8), new THREE.MeshStandardMaterial({ emissive: '#ffb04a', emissiveIntensity: 4, color: '#000' })); fl.position.set(Math.cos(a) * 10.4, y, Math.sin(a) * 10.4); stairs.add(fl);
  const pl = new THREE.PointLight('#ff9e45', 14, 22, 1.5); pl.position.copy(fl.position).multiplyScalar(0.9); stairs.add(pl); candleLights.push(pl); }
const stepNum = (i) => { const a = i * 0.32; return V(Math.cos(a) * 6, i * 0.62 + 0.25, Math.sin(a) * 6); };

// top room (room group): wooden floor, big clock from inside, tiny bed with blue blanket, moonbeam
room.add(at(new THREE.Mesh(RB(20, 0.6, 20, 0.1), tmat('#5a3c26', { amt: 22, lines: (g, w, h) => { g.strokeStyle = 'rgba(0,0,0,0.3)'; g.lineWidth = 2; for (let x = 0; x < w; x += 16) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke(); } } })), 0, -0.3, 0));
[[0, 9.5, -10, 20, 20, 0.6], [-10, 9.5, 0, 0.6, 20, 20], [10, 9.5, 0, 0.6, 20, 20], [0, 9.5, 10, 20, 20, 0.6]].forEach(([x, y, z, w, h, d]) => { const m = new THREE.Mesh(RB(w, h, d, 0.05), stoneM); m.position.set(x, y, z); m.receiveShadow = true; room.add(m); });
const inClockTex = canvasTex(512, 512, (g) => { g.fillStyle = '#1a1208'; g.fillRect(0, 0, 512, 512); g.fillStyle = 'rgba(255,230,170,0.85)'; g.beginPath(); g.arc(256, 256, 236, 0, 7); g.fill();
  g.save(); g.translate(512, 0); g.scale(-1, 1); g.fillStyle = '#2b1f12'; for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; g.save(); g.translate(256 + Math.sin(a) * 196, 256 - Math.cos(a) * 196); g.rotate(a); g.fillRect(-7, -22, 14, 44); g.restore(); }
  const hand = (ang, len, wd) => { g.save(); g.translate(256, 256); g.rotate(ang); g.fillRect(-wd / 2, -len, wd, len + 24); g.restore(); }; hand((2 + 17 / 60) / 12 * Math.PI * 2, 120, 22); hand(17 / 60 * Math.PI * 2, 182, 14); g.restore(); });
const inClock = new THREE.Mesh(new THREE.CircleGeometry(7, 64), new THREE.MeshStandardMaterial({ map: inClockTex, emissive: '#ffd99a', emissiveMap: inClockTex, emissiveIntensity: 1.4 })); inClock.position.set(0, 9, -9.6); room.add(inClock);
const gears = []; [[-6, 4, 2.2], [6, 5, 1.6], [-5, 14, 1.4], [5.5, 14.5, 2.0]].forEach(([x, y, r], i) => { const gm = new THREE.Mesh(new THREE.CylinderGeometry(r, r, 0.5, 14), new THREE.MeshStandardMaterial({ color: '#8a6a3a', metalness: 0.7, roughness: 0.35 })); gm.rotation.x = Math.PI / 2; gm.position.set(x, y, -9.2); room.add(gm); gears.push(gm); });
const bed = new THREE.Group(); bed.position.set(3.5, 0, -2); room.add(bed);
bed.add(at(rm(3.0, 0.8, 4.6, 0.12, '#6b4a2e'), 0, 0.6, 0)); bed.add(at(rm(3.0, 1.8, 0.4, 0.1, '#6b4a2e'), 0, 1.1, -2.3));
bed.add(at(rm(2.7, 0.5, 4.2, 0.18, '#f1ece0'), 0, 1.2, 0.05)); bed.add(at(rm(1.6, 0.45, 0.9, 0.2, '#ffffff'), 0, 1.6, -1.6));
const blanketM = tmat('#3d73d6', { amt: 14, lines: (g, w, h) => { g.fillStyle = 'rgba(255,255,255,0.25)'; for (let y = 0; y < h; y += 24) g.fillRect(0, y, w, 6); } });
bed.add(at(rm(2.9, 0.35, 2.8, 0.15, blanketM), 0, 1.5, 0.7));
const beam = new THREE.SpotLight('#cfe0ff', 160, 40, 0.42, 0.55, 1.2); beam.position.set(-8, 19, 6); beam.castShadow = true; room.add(beam); room.add(beam.target);
const beamCone = new THREE.Mesh(new THREE.ConeGeometry(4.2, 22, 24, 1, true), new THREE.MeshBasicMaterial({ color: '#bcd2ff', transparent: true, opacity: 0.07, depthWrite: false, side: THREE.DoubleSide })); room.add(beamCone);
const roomCandle = new THREE.PointLight('#ff9e45', 10, 20, 1.6); roomCandle.position.set(-6, 3, -6); room.add(roomCandle);
const dustPrints = []; for (let i = 0; i < 6; i++) { const f = new THREE.Mesh(RB(0.55, 0.04, 1.0, 0.03), new THREE.MeshStandardMaterial({ color: '#2a1d12' })); f.position.set((i % 2 ? 0.45 : -0.45) - 2, 0.02, 7 - i * 1.5); room.add(f); dustPrints.push(f); }

// ---------- characters ----------
const hairGran = p => { const hm = tmat('#cfcfd6', { amt: 20 }); p.head.add(at(rm(1.42, 0.42, 1.42, 0.2, hm), 0, 0.6, 0)); p.head.add(at(rm(1.42, 0.8, 0.35, 0.12, hm), 0, 0.28, -0.55));
  const bun = new THREE.Mesh(new THREE.SphereGeometry(0.42, 16, 12), hm); bun.position.set(0, 0.95, -0.45); p.head.add(bun); p.torso.add(at(rm(1.6, 1.75, 0.14, 0.05, '#f6f2ea'), 0, -0.1, 0.55)); };
const cap = col => p => { p.head.add(at(rm(1.46, 0.45, 1.46, 0.2, col), 0, 0.62, 0)); p.head.add(at(rm(1.3, 0.12, 0.8, 0.05, col), 0, 0.45, 0.85)); };
const hair = col => p => { p.head.add(at(rm(1.44, 0.45, 1.44, 0.2, col), 0, 0.6, 0)); p.head.add(at(rm(1.44, 0.9, 0.35, 0.12, col), 0, 0.25, -0.56)); };
const bob = col => p => { p.head.add(at(rm(1.5, 0.5, 1.5, 0.22, col), 0, 0.58, 0)); [-1, 1].forEach(s => p.head.add(at(rm(0.3, 1.2, 1.3, 0.1, col), s * 0.72, 0.05, -0.05))); p.head.add(at(rm(1.5, 1.2, 0.35, 0.12, col), 0, 0.05, -0.62)); };
const tophat = p => { p.head.add(at(rm(2.0, 0.12, 2.0, 0.05, '#111'), 0, 0.68, 0)); p.head.add(at(rm(1.2, 1.3, 1.2, 0.08, '#111'), 0, 1.35, 0)); p.torso.add(at(box(0.3, 1.6, 0.1, '#c9a227'), 0, 0.1, 0.52)); };
const chef = p => { p.head.add(at(rm(1.4, 0.4, 1.4, 0.15, '#ffffff'), 0, 0.68, 0)); const c = new THREE.Mesh(new THREE.SphereGeometry(0.85, 16, 12), new THREE.MeshStandardMaterial({ color: '#fff' })); c.position.y = 1.35; c.scale.y = 0.8; p.head.add(c); };
const nightcap = p => { const c = new THREE.Mesh(new THREE.ConeGeometry(0.8, 2.2, 12), tmat('#3d73d6')); c.position.set(0.15, 1.4, -0.1); c.rotation.z = -0.5; p.head.add(c); p.head.add(at(new THREE.Mesh(new THREE.SphereGeometry(0.28, 10, 8), new THREE.MeshStandardMaterial({ color: '#fff' })), 0.95, 1.9, -0.1)); };

const bimo = await makeBimo();
const gran = makeChar({ shirt: '#7b4fa3', pants: '#4b3a5e', top: 'cardigan', bottom: 'plain', shoes: '#5a3a2a', extras: [hairGran], faceOpts: { glasses: true, blush: true } });
const max = makeChar({ shirt: '#2f9e57', pants: '#3a3a44', top: 'tee', skin: '#c68a5e', extras: [cap('#e8c23a')], faceOpts: { brows: true } });
const kim = makeChar({ shirt: '#c94f9b', pants: '#333', top: 'cardigan', skin: '#f5d1b0', extras: [bob('#141414')], faceOpts: { brows: true } });
const mayor = makeChar({ shirt: '#2b2d42', pants: '#2b2d42', top: 'tee', extras: [tophat], faceOpts: { brows: true } });
const baker = makeChar({ shirt: '#f4f1ea', pants: '#5a5a66', top: 'tee', skin: '#e0b089', extras: [chef], faceOpts: { brows: true } });
const monster = makeChar({ skin: '#0b0b12', shirt: '#4a78c9', sleeve: '#4a78c9', pants: '#4a78c9', top: 'pj', bottom: 'pjpants', shoes: '#22263a', extras: [nightcap], faceOpts: { monster: true } });
Object.values(monster.userData.faceMats).forEach(m => { m.emissive = new THREE.Color('#ffffff'); m.emissiveMap = m.map; m.emissiveIntensity = 0.55; });
const VCOL = [['#3fa34d', '#444', '#222'], ['#e07b39', '#2d3a6b', '#8b5a2b'], ['#4aa3df', '#6b4a2e', '#e8d27a'], ['#c94f9b', '#333', '#111'], ['#8d6bd1', '#2f2f3a', '#5a3216'], ['#d6c14a', '#3c5fa8', '#222'], ['#5bc0be', '#4b3a5e', '#c9c9c9'], ['#e05a5a', '#2b2b2b', '#3a2210']];
const SKINS = ['#f1c39c', '#c68a5e', '#f5d1b0', '#8d5a3b'];
const villagers = VCOL.map((c, i) => makeChar({ shirt: c[0], pants: c[1], skin: SKINS[i % 4], extras: [hair(c[2])], faceOpts: { brows: i % 2 === 0 } }));
const kids = [0, 1, 2].map(i => { const k = makeChar({ shirt: ['#ff8fab', '#7bdff2', '#b2f7ef'][i], pants: '#2d3a6b', skin: SKINS[(i + 1) % 4], extras: [hair(['#5a3216', '#111', '#e8d27a'][i]), p => p.torso.add(at(rm(1.5, 1.6, 0.6, 0.2, ['#e05a5a', '#3a8b45', '#ffd23f'][i]), 0, 0, -0.8))] }); k.scale.setScalar(0.78); return k; });
// dog with a coffee mug
const dog = new THREE.Group(); { const fur = tmat('#c8955a', { amt: 20 });
  dog.add(at(new THREE.Mesh(RB(1.4, 1.2, 2.4, 0.3), fur), 0, 1.2, 0)); const hd = new THREE.Group(); hd.position.set(0, 2.0, 1.25); dog.add(hd); dog.userData.head = hd;
  hd.add(at(new THREE.Mesh(RB(1.1, 1.0, 1.1, 0.28), fur), 0, 0, 0)); hd.add(at(new THREE.Mesh(RB(0.6, 0.45, 0.5, 0.15), tmat('#e3c19a')), 0, -0.15, 0.62)); hd.add(at(box(0.18, 0.14, 0.1, '#111'), 0, 0, 0.88));
  [-1, 1].forEach(s => { const e = new THREE.Mesh(RB(0.3, 0.6, 0.2, 0.08), tmat('#8a5a32')); e.position.set(s * 0.45, 0.55, -0.1); e.rotation.z = s * 0.3; hd.add(e);
    const ey = new THREE.Mesh(new THREE.SphereGeometry(0.12, 10, 8), new THREE.MeshStandardMaterial({ color: '#111' })); ey.position.set(s * 0.25, 0.18, 0.56); hd.add(ey); });
  [[-0.45, -0.8], [0.45, -0.8], [-0.45, 0.8], [0.45, 0.8]].forEach(([x, z]) => dog.add(at(rm(0.35, 0.9, 0.35, 0.1, fur), x, 0.45, z)));
  const mug = new THREE.Group(); mug.add(new THREE.Mesh(new THREE.CylinderGeometry(0.3, 0.27, 0.6, 14), new THREE.MeshStandardMaterial({ color: '#ffffff' }))); mug.add(at(new THREE.Mesh(new THREE.CylinderGeometry(0.27, 0.27, 0.05, 14), new THREE.MeshStandardMaterial({ color: '#4a2a14' })), 0, 0.28, 0));
  const steamM = new THREE.MeshBasicMaterial({ color: '#ffffff', transparent: true, opacity: 0.4 }); for (let k = 0; k < 3; k++) { const s = new THREE.Mesh(new THREE.SphereGeometry(0.12, 8, 6), steamM); s.position.set((k - 1) * 0.12, 0.5 + k * 0.25, 0); mug.add(s); }
  mug.position.set(0, -0.2, 1.05); hd.add(mug); }
const CAST = [bimo, gran, max, kim, mayor, baker, monster, ...villagers, ...kids];
CAST.forEach(c => { c.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); scene.add(c); });
scene.add(dog);

// ---------- helpers ----------
function showGroup(name) { town.visible = name === 'town'; stairs.visible = name === 'stairs'; room.visible = name === 'room'; snowfall.visible = name === 'town'; }
function cast(list) { CAST.forEach(c => c.visible = list.includes(c)); dog.visible = list.includes(dog); }
function place(ch, x, z, rotY = 0, grp = 'town') { const o = grp === 'stairs' ? stairs.position : grp === 'room' ? room.position : V(0, 0, 0); ch.position.set(x + o.x, 0, z + o.z); ch.rotation.set(0, rotY, 0); ch.userData.body.position.set(0, 0, 0); ch.userData.body.rotation.set(0, 0, 0); }
let shake = 0;
function look(from, to, grp = 'town') { const o = grp === 'stairs' ? stairs.position : grp === 'room' ? room.position : V(0, 0, 0); camera.position.copy(from).add(o);
  if (shake) camera.position.add(V((rnd(T * 97) - 0.5) * shake, (rnd(T * 53) - 0.5) * shake, 0)); camera.lookAt(to.clone().add(o)); }
// cut list: each entry [from, to, drift] — a new angle every `len` seconds (PLAYBOOK: 0.9–1.5 s shots)
function shots(t, list, len = 1.3, grp = 'town') { const k = Math.min(list.length - 1, Math.floor(t / len)); const f = (t - k * len) / len; const [a, b, d = [0, 0, 0], fov = 48] = list[k];
  camera.fov = fov; camera.updateProjectionMatrix(); look(V(...a).add(V(...d).multiplyScalar(f)), V(...b), grp); return k; }
function env(mode) {
  const night = mode !== 'blackout';
  WINDOWS.forEach(m => m.emissiveIntensity = night ? 2.2 : 0); LAMPS.forEach(m => m.emissiveIntensity = night ? 3 : 0); LAMP_LIGHTS.forEach(l => l.intensity = night ? 26 : 0);
  bakL.intensity = night ? 18 : 0; hemi.intensity = mode === 'dawn' ? 1.3 : mode === 'blackout' ? 0.55 : 0.75; moonL.intensity = mode === 'dawn' ? 1.2 : mode === 'blackout' ? 0.9 : 1.6;
  hemi.color.set(mode === 'dawn' ? '#9fb4e0' : '#6d8ad6'); scene.fog.color.set(mode === 'dawn' ? '#6f82aa' : mode === 'blackout' ? '#070b18' : '#101a36');
  scene.fog.density = mode === 'blackout' ? 0.016 : 0.0105; sky.material.color.set(mode === 'dawn' ? '#9ab0de' : mode === 'blackout' ? '#4a5272' : '#ffffff');
  redL.intensity = 0; grade.uniforms.uRed.value = 0; sirenM.emissiveIntensity = 0.3; fillL.intensity = mode === 'blackout' ? 45 : 8;
}
function sirenFlash(t) { const p = 0.5 + 0.5 * Math.sin(t * 9); redL.intensity = 260 * p; sirenM.emissiveIntensity = 0.5 + 6 * p; grade.uniforms.uRed.value = 0.25 + 0.35 * p; }
function idleAll(t) { villagers.forEach((v, i) => pose(v, { face: 'surprised', headY: Math.sin(t * 0.7 + i) * 0.15, armL: Math.sin(t * 1.3 + i) * 0.05 })); }
function asleep(ch, k) { // tip over onto the snow, k = 0..1
  const e = easeOut(clamp(k)); ch.userData.body.rotation.x = -e * Math.PI / 2 * 0.98; ch.userData.body.position.set(0, e * 0.6, -e * 0.4); ch.setFace(k > 0.15 ? 'closed' : 'yawn'); }

// ---------- timeline ----------
let TL = null; let T = 0;
window.setTL = o => { TL = o; };
const B = n => TL[n];
const BEATS = ['b1', 'b2', 'b3', 'b4', 'b5', 'b6', 'b7', 'b8', 'b8b', 'b9', 'b10', 'b11', 'b12', 'b13', 'b14', 'b15', 'b15b', 'b15c', 'b16', 'b17', 'b18', 'b19', 'b20', 'b21', 'b22', 'b23', 'b24', 'b25', 'b26', 'b27', 'end'];

const S = {
  b1(t, d) { env('night'); showGroup('town'); cast([]);
    if (t < 2.2) { const k = ease(clamp(t / 2.2)); camera.fov = 50; camera.updateProjectionMatrix(); look(V(lerp(26, 6, k), lerp(46, 20, k), lerp(70, -18, k)), V(0, 24, -80)); }
    else shots(t - 2.2, [[[3.5, 1.4, 4], [0, 0, -14], [0, 0.4, -1.5], 52], [[-6, 9, -40], [0, 26, -80], [1, 0, -2], 44]], 1.1); },
  b2(t) { env('night'); showGroup('town'); cast(villagers); idleAll(t);
    villagers.forEach((v, i) => place(v, (i % 4 - 1.5) * 2.6, 12 - Math.floor(i / 4) * 3.5 - (i % 2), (rnd(i) - 0.5) * 0.4));
    shots(t, [[[0, 4.5, 26], [0, 3, 8], [0, -0.5, -2]], [[0.2, 4.7, 16.5], [-1.3, 4.6, 11], [0, 0, -0.4], 30], [[2.4, 4.6, 16], [3.9, 4.6, 11], [0, 0, -0.4], 30]], 1.0); },
  b3(t) { env('night'); showGroup('town'); cast([baker]); place(baker, -8.2, 12, Math.PI / 2); pose(baker, { face: 'smile', armL: -1.3, armR: -1.3 });
    shots(t, [[[-1, 6, 22], [-16, 7.5, 12], [0, 0, -1.5]], [[-3.8, 4.8, 13.5], [-8.2, 4.6, 12], [0, 0, -0.3], 34]], 0.95); },
  b4(t) { env('night'); showGroup('town'); cast(kids); kids.forEach((k, i) => { place(k, 14 + i * 1.6 + t * 2.2, -55 - i * 1.2, Math.PI / 2); pose(k, { walk: 1, phase: t * 12 + i, face: 'yawn' }); });
    shots(t, [[[6, 5, -44], [24, 9, -58], [1, 0, -1]], [[18, 13, -52], [28, 15, -58], [0.5, 0, 0], 30]], 0.86); },
  b5(t) { env('night'); showGroup('town'); cast([mayor, dog]); place(mayor, 4, 18, Math.PI); pose(mayor, { face: 'neutral', headX: 0.2 });
    dog.position.set(1.5, 0, 17); dog.rotation.set(0, Math.PI * 0.9, 0); dog.userData.head.rotation.x = -0.2 + Math.sin(t * 3) * 0.08;
    shots(t, [[[0.6, 2.4, 11.5], [1.8, 2.0, 17], [0, 0, 0.4], 40], [[5.5, 4.4, 13], [3.6, 4.5, 18], [0, 0, 0.3], 34]], 1.0); },
  b6(t, d) { env('night'); showGroup('town'); cast([bimo]); place(bimo, 0, 6, Math.PI - 0.25);
    const yawn = t > d - 2.0; pose(bimo, yawn ? { face: 'yawn', armL: -2.8, armR: -2.8, armLz: -0.3, armRz: 0.3, headX: -0.15 } : t < 2 ? { face: 'smirk' } : { face: 'deadpan', headY: 0.15 });
    if (t < 2) look(V(lerp(-2.2, -1.4, t / 2), 1.2, lerp(-1.5, -0.3, t / 2)), V(0, 4, 6)); else if (!yawn) { camera.fov = 40; look(V(1.6, 4.4, 0.6), V(0, 4.2, 6)); } else { camera.fov = 34; camera.updateProjectionMatrix(); look(V(0.5, 5.0, 1.0), V(0, 4.6, 6)); } },
  b7(t, d) { env('night'); showGroup('town'); cast([bimo, gran]); place(gran, -11, -12, Math.PI / 2 + 0.6); place(bimo, -8, -9.5, -Math.PI / 2 - 0.5);
    pose(gran, { face: 'worried', armR: t > 1.2 ? -1.6 : 0, armRz: t > 1.2 ? -0.3 : 0 }); pose(bimo, { face: 'worried' });
    if (t < 3.0) shots(t, [[[-6.5, 4.5, -11], [-11, 4.5, -12], [0, 0, 0.3], 30], [[-13, 4.6, -7], [-8, 4.4, -9.5], [0.2, 0, 0], 34]], 1.5);
    else if (t < 5.6) { camera.fov = 54; camera.updateProjectionMatrix(); const k = (t - 3) / 2.6; look(V(1, 1.2, -66 + k * 2), V(0, 34 + k * 6, -80)); }
    else shots(t - 5.6, [[[0.5, 3, -67], [0, 3, -80], [0, 0, -1.2], 40]], 1.3); },
  b8(t) { env('night'); showGroup('town'); cast([]); camera.fov = 22; camera.updateProjectionMatrix(); look(V(lerp(0, 0.4, t / 4), lerp(24, 26, t / 4), -48 + t * 1.6), V(0, 27, -80)); },
  b8b(t) { env('night'); showGroup('town'); cast([]); sirenFlash(t);
    shots(t, [[[3, 9, -36], [8, 13, -48], [0, 0.5, -1], 40], [[12, 10.5, -44], [8, 13.6, -48], [-0.4, 0, 0], 30], [[0, 6, -10], [6, 8, -48], [0, 0, -2], 50]], 1.2); },
  b9(t) { env('night'); showGroup('town'); cast([bimo, ...villagers.slice(0, 3)]); villagers.slice(0, 3).forEach((v, i) => { place(v, -3 + i * 3, 8, Math.PI); pose(v, { face: 'surprised', armL: -2.8, armR: -2.8 * (i % 2), headZ: Math.sin(t * 12 + i) * 0.12 }); });
    place(bimo, 0, 4, Math.PI); pose(bimo, { face: 'determined', headZ: Math.sin(t * 10) * 0.1 });
    shots(t, [[[0, 5, -2.5], [0, 4.6, 4], [0, 0, 0.3], 30], [[0, 6.5, -8], [0, 4, 6], [0, 0, 0.5]]], 0.8); },
  b10(t, d) { env('night'); showGroup('town'); cast([max, ...kids]); place(max, 10.5, -17.8, 0); pose(max, { face: t > 3.5 ? 'smirk' : 'smile', armR: t < 2.4 ? -1.4 : 0 });
    kids.forEach((k, i) => { place(k, 7 + i * 2.2, -12.5, Math.PI); pose(k, { face: 'yawn' }); });
    shots(t, [[[9, 4.5, -7], [9, 3.5, -17], [0, 0, -1.2]], [[12.5, 5.5, -12], [10.5, 4.7, -17.8], [0, 0, 0.3], 32], [[6, 3.4, -12.3], [7.5, 4, -16], [0.3, 0, 0], 36], [[13.5, 6, -10.5], [9, 4, -17], [-0.4, 0, 0]], [[11.2, 5.2, -13.2], [10.5, 4.8, -17.8], [0, 0, 0.2], 26]], 1.35); },
  b11(t) { env('night'); showGroup('town'); cast([kim]); place(kim, 8.4, 10, -Math.PI / 2); pose(kim, { face: 'surprised' });
    shots(t, [[[3.6, 4.8, 8], [8.4, 4.8, 10], [0.4, 0, 0.2], 34], [[5.6, 5, 10.2], [8.4, 4.95, 10], [0.4, 0, 0], 20]], 1.45); },
  b12(t, d) { env('dawn'); showGroup('town'); cast(t > d - 4 ? [bimo] : []); TRAIL.forEach(f => f.visible = true);
    if (t > d - 4) { place(bimo, 2.6, -55, -0.4); pose(bimo, { face: 'worried', headX: 0.4 }); }
    shots(t, [[[2, 1.2, 0], [0, 0, -20], [0, 0, -2]], [[-6, 14, -20], [0, 0, -45], [0, 0, -2]], [[1.5, 1.0, -40], [0, 0.5, -60], [0, 0, -1.5], 40], [[0, 30, -50], [0, 0, -58], [0, 0, -1], 40], [[7, 4, -48], [0, 1, -60], [-0.5, 0, 0]], [[0.8, 1.1, -44], [0, 0.4, -52], [0, 0, -1], 50], [[-2, 9, -40], [0, 0, -58], [0, 0, -1]], [[6.5, 2.6, -50], [2.6, 2.4, -56], [0, 0, 0], 40], [[5, 6.5, -49], [1.5, 1, -57], [0, 0, -0.4], 46]], 1.3); },
  b13(t) { env('night'); showGroup('town'); cast([]); const k = clamp((t - 0.9) / 1.4); shake = k > 0 && k < 1 ? 0.9 * (1 - k) : 0;
    fire.scale.setScalar(2 + k * 22); fire.material.opacity = k > 0 ? 0.85 * (1 - k * 0.5) : 0; fireCore.scale.setScalar(1 + k * 11); fireCore.material.opacity = k > 0 ? 1 - k : 0; fireL.intensity = k > 0 ? 9000 * (1 - k * 0.6) : 0;
    debris.forEach((dd, i) => { dd.visible = k > 0; const a = rnd(i) * Math.PI * 2, up = 18 + rnd(i + 4) * 22, sp = 12 + rnd(i + 2) * 16; dd.position.set(Math.cos(a) * sp * k, 14 + up * k - 20 * k * k, Math.sin(a) * sp * k); dd.rotation.set(k * 9 + i, k * 7, 0); });
    if (t < 1.6) shots(t, [[[-30, 10, -50], [-62, 12, -95], [0, 0, -2], 44]], 2); else shots(t - 1.6, [[[-10, 5, -30], [-62, 18, -95], [0, 0, 0], 50]], 2); shake = 0; },
  b14(t) { env('night'); showGroup('town'); cast([]); fire.material.opacity = 0; fireCore.material.opacity = 0; fireL.intensity = 0; debris.forEach(dd => dd.visible = false);
    const k = Math.floor(t / 0.95); HOUSES.forEach((h, i) => h.userData.wins.forEach(m => m.emissiveIntensity = (i <= k * 3) ? 0 : 2.2)); LAMPS.forEach(m => m.emissiveIntensity = t > 0.4 ? 0 : 3); LAMP_LIGHTS.forEach(l => l.intensity = t > 0.4 ? 0 : 26);
    shots(t, [[[-4, 6, 26], [8, 5, 18], [0, 0, -1]], [[4, 5, 18], [16, 5, 10], [0, 0, -0.5], 36], [[-4, 5, -2], [-16, 5, -12], [0, 0, -0.5], 36]], 0.95); },
  b15(t) { env('blackout'); showGroup('town'); cast(villagers); villagers.forEach((v, i) => { place(v, (i % 4 - 1.5) * 3, 12 - Math.floor(i / 4) * 4, (rnd(i) - 0.5) * 0.6); pose(v, { face: 'yawn' }); });
    shots(t, [[[0, 5, 28], [0, 3, 10], [0, 0, -2]], [[-0.4, 4.7, 17], [-1.5, 4.6, 12], [0, 0, -0.3], 30]], 1.3); },
  b15b(t, d) { env('blackout'); showGroup('town'); cast(villagers); villagers.forEach((v, i) => { place(v, (i % 4 - 1.5) * 3, 12 - Math.floor(i / 4) * 4, (rnd(i) - 0.5) * 0.6); asleep(v, (t - i * (d / 9)) / 0.6); });
    shots(t, [[[0, 6, 26], [0, 2, 10], [0, 0, -1]], [[6, 2.5, 20], [0, 1, 11], [-0.5, 0, 0], 40], [[-7, 3, 18], [0, 1, 10], [0.5, 0, 0], 40], [[0, 14, 14], [0, 0, 9], [0, 0, 0], 42]], 1.3); },
  b15c(t) { env('blackout'); showGroup('town'); cast(villagers); villagers.forEach((v, i) => { place(v, (i % 4 - 1.5) * 3, 12 - Math.floor(i / 4) * 4, (rnd(i) - 0.5) * 0.6); asleep(v, 1); }); sirenFlash(t);
    shots(t, [[[2, 10, -34], [8, 13.6, -48], [0, 0, -1], 40]], 2); },
  b16(t, d) { env('blackout'); showGroup('town'); cast([]); NEAR.forEach((f, i) => f.visible = t > (9 - i) * d / 11);
    shots(t, [[[0.5, 1.0, 14], [0, 0, -6], [0, -0.2, -1], 46]], 2); },
  b17(t) { env('blackout'); showGroup('town'); cast([max]); NEAR.forEach(f => f.visible = false); place(max, 10.5, -17.8, 0); max.userData.body.rotation.x = 0.5; max.setFace('closed');
    shots(t, [[[13.5, 5, -11.5], [10.5, 3.6, -17.5], [-0.4, 0, 0], 40], [[11.3, 5, -13.6], [10.5, 4.1, -17.2], [0, -0.1, 0.2], 30]], 1.1); },
  b18(t) { env('blackout'); showGroup('town'); cast([kim]); place(kim, 8.4, 10, -Math.PI / 2); const blink = t > 1.6; kim.setFace(blink ? 'closed' : t > 1.0 ? 'yawn' : 'surprised'); kim.userData.headPiv.rotation.x = blink ? clamp((t - 1.6) / 1.2) * 0.5 : 0;
    shots(t, [[[5.6, 5, 10.2], [8.4, 4.95, 10], [0.2, 0, 0], 20], [[4.0, 4.6, 8.4], [8.4, 4.5, 10], [0.2, 0, 0], 32], [[5.4, 4.9, 10.1], [8.4, 4.8, 10], [0.1, -0.1, 0], 22]], 1.2); },
  b19(t, d) { env('blackout'); showGroup('town'); cast([bimo]); NEAR.forEach(f => f.visible = true);
    if (t < 3.5) { place(bimo, 0, 2, Math.PI); pose(bimo, { face: t < 2.4 ? 'worried' : 'determined', headZ: Math.sin(t * 6) * 0.05 }); grade.uniforms.uRed.value = t < 2.4 ? 0.22 : 0;
      shots(t, [[[0.3, 4.8, -2.4], [0, 4.6, 2], [0, 0, 0.3], 32], [[1.0, 4.9, -1.3], [0, 4.8, 2], [0, 0, 0.2], 26], [[-0.8, 4.6, -1.8], [0, 4.7, 2], [0, 0, 0.2], 28]], 1.2); }
    else { const k = t - 3.5; place(bimo, 0, 2 - k * 7, Math.PI); pose(bimo, { walk: 1.4, phase: t * 16, face: 'determined', lean: 0.25 });
      shots(k, [[[2, 3, 6 - k * 7], [0, 3, -8 - k * 7], [0, 0, 0], 50], [[0, 1, -14 - k * 7], [0, 3, -k * 7], [0, 0, 0], 46]], 1.3); } },
  b20(t, d) { env('blackout'); showGroup('stairs'); cast([bimo]); const f = 4 + t / d * 80; const i = Math.min(STEPS - 2, Math.floor(f)); const p = stepNum(i); const a = i * 0.32;
    place(bimo, p.x, p.z, -a, 'stairs'); bimo.position.y = p.y; pose(bimo, { walk: 1.3, phase: t * 16, face: 'determined', lean: 0.2 });
    const ring = (da, r, dy) => [Math.cos(a + da) * r, p.y + dy, Math.sin(a + da) * r];
    shots(t, [[[0, p.y + 5, 0], [p.x, p.y + 4.2, p.z], [0, 0.6, 0], 56], [[0.01, p.y + 11, 0], [p.x, p.y, p.z], [0, 0.5, 0], 64], [ring(0.55, 6.2, 4.4), [p.x, p.y + 4.4, p.z], [0, 0, 0], 50], [[0, p.y + 2.5, 0], [p.x, p.y + 5.5, p.z], [0, 0.5, 0], 62]], 1.3, 'stairs'); bimo.position.y = p.y; },
  b21(t, d) { env('blackout'); showGroup('room'); cast([bimo]); place(bimo, -1, 7, Math.PI - 0.5, 'room'); pose(bimo, { face: t < 3 ? 'surprised' : 'worried' });
    beam.target.position.set(3.5, 0, -2); beamCone.position.set(-2.2, 9.5, 2); beamCone.lookAt(room.position.clone().add(V(3.5, 0, -2))); beamCone.rotateX(Math.PI / 2);
    shots(t, [[[-6.5, 5.5, 8.6], [3.5, 1.5, -2], [0.5, 0, -0.5], 46], [[0.5, 3.2, 3.5], [3.5, 1.3, -2], [0.3, 0, -0.3], 34], [[-2.6, 5, 2.4], [-1, 4.8, 7], [0, 0, 0], 40], [[6, 2.8, 1.5], [3.5, 1.4, -1], [-0.3, 0, 0], 32], [[-5, 6.5, 8.6], [2, 2, -2], [0.3, 0, 0], 46], [[-6, 7, 8], [2, 1.5, -2], [0.5, 0, 0], 46]], 1.4, 'room'); },
  b22(t) { env('blackout'); showGroup('room'); cast([bimo]); place(bimo, -1, 3, Math.PI, 'room'); pose(bimo, { face: 'surprised', headX: -0.3 }); gears.forEach((gm, i) => gm.rotation.y = 0);
    shots(t, [[[0, 9, -1], [0, 9, -9.6], [0, 0, -1], 40], [[-1, 4.8, -1.2], [-1, 4.8, 3], [0, 0, 0.2], 34], [[3, 3, 7], [0, 8, -9.6], [-0.5, 0, 0], 50], [[0.2, 9, -3], [0, 9, -9.6], [0, 0, -0.6], 24]], 1.3, 'room'); },
  b23(t) { env('blackout'); showGroup('room'); cast([bimo]); place(bimo, -1, 3, Math.PI, 'room'); pose(bimo, { face: 'worried' }); sirenFlash(t); beam.color.set('#ff6a6a');
    shots(t, [[[-1.8, 4.7, -1.2], [-1, 4.8, 3], [0, 0, 0], 36]], 2, 'room'); },
  b24(t, d) { env('blackout'); showGroup('room'); beam.color.set('#cfe0ff'); cast([bimo]); place(bimo, -1, 3, Math.PI, 'room'); pose(bimo, { face: 'worried', headY: -Math.min(0.35, t * 0.1) });
    dustPrints.forEach((f, i) => f.visible = t > (i + 1) * d / 7);
    shots(t, [[[-3.5, 2.2, 8.8], [-2, 0, 4], [0, 0, -0.6], 46], [[-0.6, 5, -2], [-1, 4.7, 3], [0, 0, 0.2], 30], [[-3.5, 0.8, 0.5], [-2, 0.2, 6], [0, 0, 0.3], 44], [[-1.2, 5, -1.4], [-1, 4.8, 3], [0, 0, 0.2], 26]], 1.25, 'room'); },
  b25(t, d) { env('blackout'); showGroup('room'); cast([bimo, monster]); const turn = ease(clamp(t / 0.7)); place(bimo, -1, 3, Math.PI * (1 - turn), 'room'); pose(bimo, { face: t > 0.7 ? 'surprised' : 'worried' });
    place(monster, -2, 7.5, Math.PI, 'room'); pose(monster, { face: t > d - 1.6 ? 'yawn' : 'neutral', armL: t > d - 1.6 ? -2.6 : 0, armLz: t > d - 1.6 ? -0.4 : 0 });
    beam.target.position.set(-2, 0, 7.5); beam.position.set(-6, 19, 14);
    shots(t, [[[-0.4, 5, -2.5], [-1, 4.7, 3], [0, 0, 0.3], 34], [[2.6, 7.6, -1.8], [-2, 4.6, 7.5], [0, 0, 0.4], 40], [[0.9, 4.9, 3.6], [-2, 4.6, 7.5], [0, 0, 0.3], 34], [[-1.8, 5.0, 4.6], [-2, 4.8, 7.5], [0, 0, 0.2], 32]], 1.15, 'room'); },
  b26(t) { env('blackout'); showGroup('room'); cast([bimo, monster]); place(bimo, -1, 3, 0, 'room'); const step = Math.floor(t / 1.5); const mz = 7.5 - step * 0.6; place(monster, -2, mz, Math.PI, 'room');
    pose(monster, { face: 'neutral' }); pose(bimo, { face: step % 2 ? 'sad' : 'worried' }); bimo.setFace(t % 1.5 < 0.18 ? 'closed' : (step % 2 ? 'sad' : 'worried'));
    shots(t, [[[0.9, 4.8, 6.4], [-1, 4.7, 3], [0, 0, 0], 34], [[0.4, 5.6, 0.8], [-2, 4.7, mz], [0, 0, 0], 36], [[0.6, 4.9, 6.0], [-1, 4.8, 3], [0, 0, 0], 28], [[-0.2, 5.4, 1.2], [-2, 4.9, mz], [0, 0, 0], 30]], 1.45, 'room'); },
  b27(t, d) { env('blackout'); showGroup('room'); cast([monster]); const k = clamp(t / d); place(monster, -2, 6.6 - k * 1.8, Math.PI, 'room'); pose(monster, { face: 'neutral', armR: -1.2 * k, armL: -1.2 * k });
    grade.uniforms.uEye.value = clamp(k * 0.95 + Math.sin(t * 5) * 0.08 * (1 - k)); camera.fov = 46; camera.updateProjectionMatrix(); look(V(-1, 4.6 - k * 0.5, 2.6), V(-2, 4.7, 6), 'room'); },
  end(t) { grade.uniforms.uFade.value = 1; },
};

window.renderAt = (t) => {
  T = t; if (!TL) return;
  grade.uniforms.uEye.value = 0; grade.uniforms.uFade.value = 0; grade.uniforms.uRed.value = 0; shake = 0; camera.fov = 48;
  beam.color.set('#cfe0ff'); beam.position.set(-8, 19, 6); beam.target.position.set(3.5, 0, -2);
  TRAIL.forEach(f => f.visible = true); NEAR.forEach(f => f.visible = false); dustPrints.forEach(f => f.visible = false);
  fire.material.opacity = 0; fireCore.material.opacity = 0; fireL.intensity = 0; debris.forEach(dd => dd.visible = false);
  let key = 'b1';
  for (const b of BEATS) if (TL[b] !== undefined && t >= TL[b]) key = b;
  const i = BEATS.indexOf(key); const nxt = BEATS.slice(i + 1).find(b => TL[b] !== undefined); const d = (nxt ? TL[nxt] : TL.total) - TL[key];
  S[key](t - TL[key], d);
  // snowfall follows the camera
  const pa = flakeGeo.attributes.position.array; for (let k = 0; k < flakes; k++) { const [x, y, z] = fBase[k]; pa[k * 3] = camera.position.x + x + Math.sin(t * 0.6 + k) * 0.6; pa[k * 3 + 1] = ((y - t * 2.2) % 40 + 40) % 40 + camera.position.y - 14; pa[k * 3 + 2] = camera.position.z + z; }
  flakeGeo.attributes.position.needsUpdate = true;
  fillL.position.copy(camera.position).add(V(-1.5, 2.5, 0));
  moonL.target.position.set(camera.position.x, 0, camera.position.z - 20); moonL.position.copy(moonL.target.position).add(V(-40, 70, -30));
  camera.updateProjectionMatrix();
  composer.render();
};
window._dbg = { grade, bloom, composer, renderer, scene, camera };
window.ready = true;
