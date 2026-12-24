// Studio renderer for the mascot character sheet. window.shot(opts) -> PNG data URL.
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { pose, V } from './charlib.js';
import { makeBimo, BIMO_POSES } from './mascot.js';

const S = 1024;
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true, alpha: true });
renderer.setSize(S, S); renderer.setPixelRatio(1);
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 0.95;
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
document.body.appendChild(renderer.domElement);

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(22, 1, 0.1, 500);
const composer = new EffectComposer(renderer);
composer.addPass(new RenderPass(scene, camera));
composer.addPass(new UnrealBloomPass(new THREE.Vector2(S, S), 0.12, 0.4, 0.95));
composer.addPass(new OutputPass());

// soft studio: gradient backdrop, key/fill/rim lights, shadow-catching floor
const bgTex = (() => { const c = document.createElement('canvas'); c.width = 4; c.height = 256; const g = c.getContext('2d');
  const gr = g.createLinearGradient(0, 0, 0, 256); gr.addColorStop(0, '#fff3e6'); gr.addColorStop(1, '#ffd9bf'); g.fillStyle = gr; g.fillRect(0, 0, 4, 256);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
scene.background = bgTex;
scene.add(new THREE.HemisphereLight('#fff6ec', '#c9a48a', 1.4));
const key = new THREE.DirectionalLight('#fff1dc', 2.6); key.position.set(6, 12, 10); key.castShadow = true;
key.shadow.mapSize.set(2048, 2048); Object.assign(key.shadow.camera, { left: -8, right: 8, top: 10, bottom: -4 }); key.shadow.radius = 6; scene.add(key);
const rim = new THREE.DirectionalLight('#bfd6ff', 1.6); rim.position.set(-8, 8, -8); scene.add(rim);
const fill = new THREE.DirectionalLight('#ffe2cc', 0.6); fill.position.set(-6, 4, 8); scene.add(fill);
const floor = new THREE.Mesh(new THREE.PlaneGeometry(60, 60), new THREE.ShadowMaterial({ opacity: 0.22 }));
floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; scene.add(floor);

const bimo = await makeBimo(); scene.add(bimo);
bimo.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });

window.shot = ({ rot = 0, face = 'deadpan', poseName = 'idle', frame = 'full', transparent = false } = {}) => {
  scene.background = transparent ? null : bgTex; floor.visible = !transparent;
  bimo.rotation.set(0, rot, 0);
  pose(bimo, { walk: 0, ...(BIMO_POSES[poseName] || {}), face });
  if (frame === 'head') { camera.position.set(Math.sin(rot) * 0 + 0, 5.15, 11.5); camera.lookAt(V(0, 4.95, 0)); camera.fov = 14; }
  else { camera.position.set(0, 4.2, 26); camera.lookAt(V(0, 3.05, 0)); camera.fov = 22; }
  camera.updateProjectionMatrix();
  composer.render();
  return renderer.domElement.toDataURL('image/png');
};
window.ready = true;
