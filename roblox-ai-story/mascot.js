// BIMO v2: the channel mascot. Appears in every video as the narrator ("except me").
// Look is locked: change the story around him, never his look. See MASCOT-BIMO.md (archived; the channel MC is now Arka, MASCOT.md).
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { canvasTex } from './charlib.js';

export const BIMO = {
  name: 'Bimo',
  age: 15,
  colors: {
    skin: '#d99a6c',       // warm tan
    top: '#3b3d44',        // dark heather-grey crewneck sweatshirt, tone-on-tone chest mark
    pants: '#1c1d22',      // black cargo
    shoes: '#f2efe8',      // white sneakers, grey accents
    hair: '#1b110b',       // near-black brown
    iris: '#4a2a14',
  },
  catchphrase: 'Totally normal.',
};

const C = BIMO.colors;

// ---------- face: almond eyes with iris, angular brows, nose shade ----------
// expression -> [lid open 0..1, brow inner dy, brow outer dy, mouth]
const EXPR = {
  deadpan: [0.74, 6, 0, 'flat'], neutral: [0.95, 0, 0, 'flat'], smile: [0.85, -4, -6, 'smile'],
  smirk: [0.9, 0, -12, 'smirk'], surprised: [1.2, -26, -18, 'o'], worried: [1.0, -20, 6, 'wobble'],
  sad: [0.85, -18, 10, 'frown'], embarrassed: [0.8, -14, 6, 'wobble'], determined: [0.82, 16, -10, 'tight'],
  closed: [0, 0, 0, 'smile'], yawn: [0, -10, -4, 'yawn'], cool: [0.95, 6, -6, 'smirk'],
};

export function bimoFace(expr, opts = {}) {
  const [open, bi, bo, mouth] = EXPR[expr] || EXPR.neutral;
  return canvasTex(512, 512, (g, w, h) => {
    g.lineCap = 'round'; g.lineJoin = 'round';
    const ey = 236, EX = [168, 344];

    EX.forEach((x, i) => {
      const s = i ? 1 : -1;                         // outer corner side
      const ew = 62, eh = 44 * open;
      // brow: thick tapered wedge, outer end flicks down slightly
      g.fillStyle = C.hair; g.beginPath();
      g.moveTo(x - s * 40, ey - 62 + bi);           // inner top
      g.lineTo(x + s * 50, ey - 66 + bo);           // outer top
      g.lineTo(x + s * 56, ey - 56 + bo);           // outer tip
      g.lineTo(x - s * 38, ey - 46 + bi);           // inner bottom
      g.closePath(); g.fill();
      if (open <= 0.01) {                           // closed: curved lash line
        g.strokeStyle = '#120a06'; g.lineWidth = 9;
        g.beginPath(); g.moveTo(x - ew, ey); g.quadraticCurveTo(x, ey + 16, x + ew, ey - 2); g.stroke();
        return;
      }
      // almond eye shape (outer corner lifted)
      const eye = new Path2D();
      eye.moveTo(x - s * ew, ey + 4);
      eye.quadraticCurveTo(x, ey - eh * 1.55, x + s * ew, ey - 2);
      eye.quadraticCurveTo(x, ey + eh * 1.3, x - s * ew, ey + 4);
      g.fillStyle = '#fbf7f2'; g.fill(eye);
      g.save(); g.clip(eye);
      const ir = 32, ix = x - s * 2, iy = ey - 2;
      const ig = g.createRadialGradient(ix, iy + 6, 4, ix, iy, ir);
      ig.addColorStop(0, '#8a5530'); ig.addColorStop(0.7, C.iris); ig.addColorStop(1, '#1a0d05');
      g.fillStyle = ig; g.beginPath(); g.arc(ix, iy, ir, 0, 7); g.fill();
      g.fillStyle = '#0a0503'; g.beginPath(); g.arc(ix, iy, 13, 0, 7); g.fill();
      g.fillStyle = 'rgba(0,0,0,0.18)'; g.fillRect(x - 70, ey - 70, 140, 48 - eh * 0.5); // lid shadow
      g.restore();
      g.fillStyle = '#fff'; g.beginPath(); g.arc(ix + 9, iy - 10, 7, 0, 7); g.fill();
      g.beginPath(); g.arc(ix - 7, iy + 8, 2.6, 0, 7); g.fill();
      // heavy upper lash line with outer flick, thin lower line
      g.strokeStyle = '#120a06'; g.lineWidth = 9;
      g.beginPath(); g.moveTo(x - s * ew, ey + 4); g.quadraticCurveTo(x, ey - eh * 1.55, x + s * ew, ey - 2); g.lineTo(x + s * (ew + 8), ey - 8); g.stroke();
      g.lineWidth = 3; g.strokeStyle = 'rgba(40,18,8,0.6)';
      g.beginPath(); g.moveTo(x - s * (ew - 10), ey + 8); g.quadraticCurveTo(x, ey + eh * 1.3 + 2, x + s * (ew - 4), ey + 2); g.stroke();
    });

    // nose: soft side shadow + tip
    g.strokeStyle = 'rgba(110,50,25,0.55)'; g.lineWidth = 5;
    g.beginPath(); g.moveTo(262, 262); g.quadraticCurveTo(270, 300, 256, 318); g.stroke();
    g.fillStyle = 'rgba(110,50,25,0.35)'; g.beginPath(); g.ellipse(250, 320, 12, 5, 0, 0, 7); g.fill();

    if (expr === 'embarrassed') { g.fillStyle = 'rgba(230,70,60,0.35)'; [140, 372].forEach(x => { g.beginPath(); g.ellipse(x, 300, 40, 16, 0, 0, 7); g.fill(); }); }

    // mouth
    g.strokeStyle = '#3a160c'; g.fillStyle = '#3a160c'; g.lineWidth = 7;
    const my = 372;
    if (mouth === 'flat') { g.beginPath(); g.moveTo(224, my); g.lineTo(288, my - 2); g.stroke(); }
    else if (mouth === 'smile') { g.beginPath(); g.moveTo(210, my - 8); g.quadraticCurveTo(256, my + 26, 302, my - 10); g.stroke(); }
    else if (mouth === 'smirk') { g.beginPath(); g.moveTo(222, my + 2); g.quadraticCurveTo(272, my + 6, 300, my - 16); g.stroke(); }
    else if (mouth === 'tight') { g.beginPath(); g.moveTo(222, my); g.lineTo(290, my - 4); g.stroke(); g.lineWidth = 3; g.beginPath(); g.moveTo(286, my - 10); g.lineTo(296, my - 2); g.stroke(); }
    else if (mouth === 'frown') { g.beginPath(); g.moveTo(214, my + 10); g.quadraticCurveTo(256, my - 14, 298, my + 10); g.stroke(); }
    else if (mouth === 'wobble') { g.beginPath(); g.moveTo(214, my); for (let i = 1; i <= 6; i++) g.lineTo(214 + i * 14, my + (i % 2 ? -7 : 0)); g.stroke(); }
    else if (mouth === 'o') { g.beginPath(); g.ellipse(256, my + 4, 20, 26, 0, 0, 7); g.fill(); }
    else if (mouth === 'yawn') { g.beginPath(); g.ellipse(256, my + 6, 30, 38, 0, 0, 7); g.fill(); }
    if (opts.tear) { g.fillStyle = 'rgba(120,210,255,0.9)'; g.beginPath(); g.ellipse(344, 290, 9, 15, 0, 0, 7); g.fill(); }
  });
}

// ---------- fabric normal map (twill weave) ----------
let _fabricN;
function fabricNormal() {
  if (_fabricN) return _fabricN;
  const S = 128, hgt = new Float32Array(S * S);
  for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) hgt[y * S + x] = Math.sin((x + y) * 0.9) * 0.5 + Math.sin(x * 2.1) * 0.15 + Math.sin(y * 1.7 + x * 0.3) * 0.15;
  _fabricN = canvasTex(S, S, (g) => {
    const im = g.createImageData(S, S);
    for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) {
      const dx = hgt[y * S + (x + 1) % S] - hgt[y * S + (x + S - 1) % S];
      const dy = hgt[((y + 1) % S) * S + x] - hgt[((y + S - 1) % S) * S + x];
      const k = (y * S + x) * 4;
      im.data[k] = 128 - dx * 60; im.data[k + 1] = 128 - dy * 60; im.data[k + 2] = 255; im.data[k + 3] = 255;
    }
    g.putImageData(im, 0, 0);
  });
  _fabricN.colorSpace = THREE.NoColorSpace;
  _fabricN.wrapS = _fabricN.wrapT = THREE.RepeatWrapping; _fabricN.repeat.set(6, 6);
  return _fabricN;
}

export const FACES = Object.keys(EXPR).concat('cry');

// ---------- model: built in Blender (build-bimo.py) -> mascot/bimo.glb ----------
const GLB = new URL('./mascot/bimo.glb', import.meta.url).href;
let _gltf;

// async because the Blender model is a file: `const bimo = await makeBimo();`
export async function makeBimo() {
  _gltf ??= await new GLTFLoader().loadAsync(GLB);
  const root = _gltf.scene.clone(true);
  const g = n => root.getObjectByName(n);
  const p = { root, body: g('body'), legL: g('legL'), legR: g('legR'), armL: g('armL'), armR: g('armR'),
    torso: g('torso'), headPiv: g('headPiv'), head: g('head'), hair: g('hair'), face: g('face') };
  for (const [k, v] of Object.entries(p)) if (!v) throw new Error(`bimo.glb is missing node "${k}"`);
  // expression decals: one material per face, swapped on the decal plane
  const base = p.face.material;
  p.faceMats = {};
  for (const e of FACES) {
    const t = bimoFace(e === 'cry' ? 'sad' : e, { tear: e === 'cry' }); t.flipY = false; // glTF UV convention
    const m = base.clone(); m.map = t; m.transparent = true; m.depthWrite = false; p.faceMats[e] = m;
  }
  // fabric weave on cloth (Blender's procedural bump does not export)
  const n = fabricNormal();
  root.traverse(o => {
    if (!o.isMesh) return;
    o.castShadow = o.receiveShadow = o !== p.face;
    if (['sweatshirt', 'cargo', 'rib'].includes(o.material.name)) { o.material.normalMap = n; o.material.normalScale = new THREE.Vector2(0.08, 0.08); }
  });
  root.userData = p;
  root.setFace = e => { p.face.material = p.faceMats[e] || p.faceMats.neutral; };
  root.name = 'Bimo';
  root.setFace('cool');
  return root;
}

// Signature gesture: runs his right hand through the fringe (embarrassed / "totally normal").
export const BIMO_POSES = {
  idle: { face: 'cool' },
  hairSwipe: { face: 'smirk', armR: -2.85, armRz: -0.55, headX: -0.08, headY: -0.12, headZ: 0.06 },
  wave: { face: 'smile', armR: -2.7, armRz: 0.5 },
  shrug: { face: 'deadpan', armL: -1.1, armR: -1.1, armLz: -0.4, armRz: 0.4, headZ: 0.12 },
  point: { face: 'determined', armR: -1.55 },
  shocked: { face: 'surprised', armL: -2.6, armR: -2.6, armLz: -0.3, armRz: 0.3, lean: -0.1 },
};
