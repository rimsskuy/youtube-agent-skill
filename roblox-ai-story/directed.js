// directed.js — "Don't describe it. Direct it." Angka konkret untuk gerak, dari riset Reels CR3 (thinxai) & CR2 (science_in_8bit).
// Murni matematika (tanpa three.js), jadi bisa dipakai di scene Three.js, di Blender (port 1:1) dan diuji dengan `node --test directed.test.mjs`.
// Pakai di scene: const L = landing({fps:60,height:6,fallFrames:30}); tiap frame f: const p = L.at(f - fStart); obj.position.y = p.y; obj.scale.set(p.sx, p.sy, p.sx);

const clamp01 = x => Math.max(0, Math.min(1, x));
const easeOutCubic = u => 1 - Math.pow(1 - u, 3);

// Pendaratan berat 6 baris (CR3):
// 1 bayangan tumbuh 10 frame sebelum mendarat (pakai shadowGrow) · 2 satu gravitasi (lambat di atas, tercepat saat benturan)
// 3 squash 15% tahan 7 frame + guncang 20 px di frame benturan (cameraShake) · 4 cincin debu & retakan (dustRing)
// 5 semua benda meloncat, dekat dulu, jauh lebih kecil (hopRipple) · 6 tahan jongkok 1 detik lalu bangkit pelan
export function landing({ fps = 60, height = 6, fallFrames = 30, squash = 0.15, freezeFrames = 7, crouchSec = 1, riseSec = 0.6, crouch = 0.1 } = {}) {
  const crouchF = Math.round(crouchSec * fps), riseF = Math.max(1, Math.round(riseSec * fps));
  const keep = s => Math.sqrt(1 / s);                     // jaga volume: memipih -> melebar
  return {
    impactFrame: fallFrames,
    at(f) {
      if (f < fallFrames) {                                // y = H(1 - t^2): percepatan konstan; frame fallFrames = benturan
        const t = clamp01(f / fallFrames);
        return { y: height * (1 - t * t), sy: 1, sx: 1 };
      }
      const fl = f - fallFrames;
      if (fl < freezeFrames) { const sy = 1 - squash; return { y: 0, sy, sx: keep(sy) }; }
      if (fl < freezeFrames + crouchF) { const sy = 1 - crouch; return { y: 0, sy, sx: keep(sy) }; }
      const u = clamp01((fl - freezeFrames - crouchF) / riseF);
      const sy = (1 - crouch) + crouch * easeOutCubic(u);
      return { y: 0, sy: u >= 1 ? 1 : sy, sx: u >= 1 ? 1 : keep(sy) };
    },
  };
}

// 0..1: skala bayangan kontak. Mulai `lead` frame sebelum benturan, penuh saat benturan.
export function shadowGrow(f, impactFrame, lead = 10) {
  if (lead <= 0) return f >= impactFrame ? 1 : 0;
  return clamp01((f - (impactFrame - lead)) / lead);
}

// Offset kamera dalam piksel layar; frame 0 = frame benturan. Arah tetap (diagonal) supaya terbaca, mereda linear.
export function cameraShake(fl, { px = 20, decayFrames = 8 } = {}) {
  if (fl < 0 || fl >= decayFrames) return { x: 0, y: 0 };
  const a = px * (1 - fl / decayFrames) * (fl % 2 === 0 ? 1 : -1);
  return { x: a * 0.8, y: a * 0.6 };
}

// Cincin debu: radius ease-out r0 -> r1, opasitas turun ke 0 di akhir.
export function dustRing(fl, { frames = 14, r0 = 0.3, r1 = 2.2 } = {}) {
  if (fl < 0) return { r: r0, opacity: 0 };
  const u = clamp01(fl / frames);
  return { r: r0 + (r1 - r0) * (1 - (1 - u) * (1 - u)), opacity: u >= 1 ? 0 : 1 - u };
}

// Riak loncatan benda di sekitar titik benturan: delay sebanding jarak, tinggi berbanding terbalik jarak.
export function hopRipple(distance, { delayPerUnit = 2, amp = 0.5, hopFrames = 8 } = {}) {
  const delay = Math.round(distance * delayPerUnit), peak = amp / (1 + distance);
  return { delay, peak, at: fl => { const p = fl - delay; return p >= 0 && p < hopFrames ? peak * Math.sin(Math.PI * p / hopFrames) : 0; } };
}

// Follow-through (CR2 "bells keep swinging"): pegas teredam. step(target, dt) -> posisi; ekor/lonceng/rambut/hoodie tali.
export function followThrough({ stiffness = 120, damping = 6 } = {}) {
  let x = 0, v = 0, prevTarget = null;   // null: langkah pertama tanpa lonjakan kecepatan
  return {
    step(target, dt) {
      if (!(dt > 0)) return x;                                       // frame ganda / jam berhenti
      const vel = prevTarget === null ? 0 : (target - prevTarget) / dt; prevTarget = target;   // gaya inersia dari gerak induk
      const a = -stiffness * x - damping * v - vel * 4;
      v += a * dt; x += v * dt; return x;
    },
  };
}

// Antisipasi (CR2 "crouches before it leaps"): sebelum aksi besar, gerak berlawanan arah kecil dulu.
// Mengembalikan faktor 0..1..-1: turun (jongkok) selama `antiF`, lalu lepas.
export function anticipation(f, { antiF = 8, depth = 0.12 } = {}) {
  if (f < 0) return 0;
  if (f < antiF) return -depth * Math.sin((Math.PI / 2) * (f / antiF)) || 0;   // || 0 hindari -0
  return 0;
}
