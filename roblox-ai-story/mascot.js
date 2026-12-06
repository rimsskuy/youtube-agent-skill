// BIMO: the channel mascot. Appears in every video as the narrator ("except me").
// Look is locked: change the story around him, never his costume. See MASCOT.md.
import * as THREE from 'three';
import { at, rm, box, tmat, makeChar } from './charlib.js';

export const BIMO = {
  name: 'Bimo',
  age: 12,
  colors: {
    skin: '#e0a578',
    hoodie: '#ff6a2b',     // tomato orange: reads in day and night scenes
    hoodieDark: '#d9521c',
    hat: '#1d2742',        // navy bucket hat
    hatBand: '#ff6a2b',
    pants: '#22304f',
    shoes: '#f4f1ea',
    hair: '#2a1a10',
    emblem: '#ffffff',
  },
  catchphrase: 'Totally normal.',
};

const C = BIMO.colors;

function bimoExtras(p) {
  const hm = tmat(C.hair, { amt: 22, spots: 700 });
  // hair tufts under the hat: back, sides, side-swept fringe
  p.head.add(at(rm(1.44, 0.9, 0.38, 0.14, hm), 0, 0.2, -0.56));
  [-1, 1].forEach(s => p.head.add(at(rm(0.3, 0.62, 1.1, 0.1, hm), s * 0.6, 0.22, -0.06)));
  const fr = at(rm(0.62, 0.22, 0.26, 0.08, hm), 0.34, 0.5, 0.6); fr.rotation.z = -0.35; p.head.add(fr);

  // bucket hat: crown, orange band, sloped brim, front pin
  const hatM = tmat(C.hat, { amt: 16, spots: 600 });
  const hat = new THREE.Group(); hat.position.set(0, 0.74, 0.02); p.head.add(hat);
  hat.add(at(rm(1.46, 0.5, 1.46, 0.2, hatM), 0, 0.12, 0));
  hat.add(at(rm(1.5, 0.15, 1.5, 0.06, tmat(C.hatBand, { amt: 10 })), 0, -0.06, 0));
  const brim = new THREE.Mesh(new THREE.CylinderGeometry(1.02, 1.32, 0.18, 4, 1, true), hatM);
  brim.material = hatM.clone(); brim.material.side = THREE.DoubleSide;
  brim.rotation.y = Math.PI / 4; brim.position.y = -0.2; hat.add(brim);
  const pin = new THREE.Group(); pin.position.set(0.42, 0.12, 0.74); hat.add(pin);
  pin.add(at(box(0.3, 0.22, 0.05, '#ffffff'), 0, 0, 0));
  pin.add(at(box(0.07, 0.07, 0.03, C.hoodie), -0.08, 0, 0.03));
  pin.add(at(box(0.07, 0.07, 0.03, C.hoodie), 0.0, 0, 0.03));
  pin.add(at(box(0.07, 0.07, 0.03, C.hoodie), 0.08, 0, 0.03));
  p.hat = hat;

  // hood rolled behind the neck
  p.torso.add(at(rm(1.8, 0.55, 0.6, 0.22, tmat(C.hoodieDark, { amt: 14 })), 0, 1.02, -0.38));
  // white shoe stripe + orange heel tab (signature sneakers)
  [p.legL, p.legR].forEach(l => {
    l.add(at(box(1.1, 0.12, 0.9, C.hoodie), 0, -1.68, 0.06));
  });
}

export function makeBimo() {
  const ch = makeChar({
    skin: C.skin, shirt: C.hoodie, sleeve: C.hoodie, pants: C.pants, shoes: C.shoes,
    top: 'bimo-hoodie', bottom: 'cargo', extras: [bimoExtras],
    faceOpts: { brows: true, freckles: true, browColor: C.hair },
  });
  ch.name = 'Bimo';
  ch.setFace('deadpan');
  return ch;
}

// Signature gesture: tugs the hat brim down with the right hand (embarrassed / "totally normal").
export const BIMO_POSES = {
  idle: { face: 'deadpan' },
  hatTug: { face: 'embarrassed', armR: -2.55, armRz: -0.75, headX: 0.14, headY: -0.15 },
  wave: { face: 'smile', armR: -2.7, armRz: 0.5 },
  shrug: { face: 'deadpan', armL: -1.1, armR: -1.1, armLz: -0.4, armRz: 0.4, headZ: 0.12 },
  point: { face: 'determined', armR: -1.55 },
  shocked: { face: 'surprised', armL: -2.6, armR: -2.6, armLz: -0.3, armRz: 0.3, lean: -0.1 },
};
