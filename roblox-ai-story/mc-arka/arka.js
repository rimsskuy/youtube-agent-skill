// ARKA: proposed new channel MC (see MC-ARKA.md). Same node contract as Bimo, so charlib.pose() works on him.
// usage: import { makeArka, ARKA_POSES } from './mc-arka/arka.js';  const arka = await makeArka(); arka.setFace('noticing');
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';

export const ARKA = {
  name: 'Arka', age: 15,
  colors: { skin: '#d99a6c', hair: '#151b2f', hairAccent: '#2a9d98', hoodie: '#1f5b62', pants: '#2a2c31', shoes: '#f3f0ea' },
  catchphrase: 'Noted.',
};

export const FACES = ['neutral', 'cool', 'smirk', 'smile', 'grin', 'laugh', 'happyClosed', 'wink', 'surprised', 'shocked',
  'worried', 'scared', 'sad', 'cry', 'angry', 'determined', 'suspicious', 'deadpan', 'annoyed', 'embarrassed', 'sleepy',
  'thinking', 'noticing', 'lookLeft', 'lookRight', 'yell'];

const BASE = new URL('./', import.meta.url).href;
let _gltf, _tex;

export async function makeArka() {
  _gltf ??= await new GLTFLoader().loadAsync(BASE + 'arka.glb');
  if (!_tex) {   // expression decals drawn by make-faces.py
    const L = new THREE.TextureLoader();
    _tex = Object.fromEntries(await Promise.all(FACES.map(async e => {
      const t = await L.loadAsync(`${BASE}faces/face-${e}.png`);
      t.flipY = false; t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return [e, t];
    })));
  }
  const root = _gltf.scene.clone(true);
  const g = n => root.getObjectByName(n);
  const p = { root, body: g('body'), legL: g('legL'), legR: g('legR'), armL: g('armL'), armR: g('armR'),
    torso: g('torso'), headPiv: g('headPiv'), head: g('head'), hair: g('hair'), face: g('face') };
  for (const [k, v] of Object.entries(p)) if (!v) throw new Error(`arka.glb is missing node "${k}"`);
  const base = p.face.material;
  p.faceMats = {};
  for (const e of FACES) { const m = base.clone(); m.map = _tex[e]; m.transparent = true; m.depthWrite = false; p.faceMats[e] = m; }
  root.traverse(o => { if (o.isMesh) o.castShadow = o.receiveShadow = o !== p.face; });
  root.userData = p;
  root.setFace = e => { p.face.material = p.faceMats[e] || p.faceMats.neutral; };
  root.name = 'Arka';
  root.setFace('cool');
  return root;
}

// Signature gesture: taps the two hair pins when he notices a clue ("Noted.").
export const ARKA_POSES = {
  idle: { face: 'cool' },
  pinTap: { face: 'noticing', armR: -2.75, armRz: -0.35, headX: -0.05, headY: 0.12 },
  wave: { face: 'smile', armR: -2.7, armRz: 0.5 },
  shrug: { face: 'deadpan', armL: -1.1, armR: -1.1, armLz: -0.4, armRz: 0.4, headZ: 0.12 },
  point: { face: 'determined', armR: -1.55 },
  shocked: { face: 'shocked', armL: -2.6, armR: -2.6, armLz: -0.3, armRz: 0.3, lean: -0.1 },
};
