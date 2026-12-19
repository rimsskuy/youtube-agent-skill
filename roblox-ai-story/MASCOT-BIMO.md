# BIMO: maskot lama (arsip)

> **Arsip.** Sejak 19 Des 2026 MC channel adalah **Arka** (`MASCOT.md`). Bimo hanya dipakai untuk episode lama
> (`scene.js`, pedang terkutuk) dan tidak muncul di video baru.

Bimo muncul di **setiap video** sebagai narator dan tokoh utama ("aku"). Ceritanya, kotanya, aturan
dunianya, dan pemain lainnya berganti setiap video, tapi **Bimo tidak pernah berubah**. Konsistensi inilah
yang membuat penonton mengenali channel dalam satu detik, sama seperti tokoh berkostum tetap milik
@synelite1 atau tokoh "Huss" milik @neyroblox23 (lihat `PLAYBOOK.md`).

- Model 3D: dibangun di **Blender** oleh `build-bimo.py` → `mascot/bimo.glb` (dipakai semua video).
- Kode: `mascot.js` (`await makeBimo()`, `BIMO`, `BIMO_POSES`, `bimoFace`). Ekspresi = decal wajah transparan yang diganti per shot.
- Bangun ulang: `node render-faces.mjs && python3 build-bimo.py --render` (render Blender tampak 360° + close-up), lalu `node render-mascot.mjs` (pose + ekspresi three.js ke `mascot/three/`).
- Referensi gambar: folder `mascot/` (render Blender) dan `mascot/three/` (pose/ekspresi).

## Identitas

| | |
|---|---|
| Nama | **Bimo** (mudah diucapkan di Indonesia dan internasional) |
| Umur | 15 tahun |
| Peran | Narator "aku" di setiap cerita; si "...except me" di kota yang aneh |
| Kepribadian | Tenang, datar (deadpan), penasaran, baik hati, diam-diam berani |
| Kalimat khas | **"Totally normal."**, diucapkan datar setelah kekacauan, sekali per video |
| Gestur khas | Menyibak poni dengan tangan kanan saat malu atau kacau (`BIMO_POSES.hairSwipe`) |
| Wajah default | `cool` (senyum tipis percaya diri); ekspresi besar disimpan untuk twist dan klimaks |

## Tampilan v2 (TERKUNCI sejak 18 Des 2026)

| Bagian | Detail | Warna |
|---|---|---|
| Rambut | Messy-fluffy bervolume, banyak helaian tipis ujung tumpul; poni jatuh menyamping sampai di atas alis, sisi menutupi telinga, siluet bulat mengembang | coklat-hitam #1b110b |
| Wajah | Kulit sawo matang hangat, rahang sedikit meruncing, mata almond besar (tidak sipit) dengan iris coklat dan dua kilau, alis tegas | #d99a6c / iris #4a2a14 |
| Atasan | Sweatshirt crewneck abu tua polos, kerah dan manset rib, lambang kecil gelembung "…" senada di dada kiri | #3b3d44 |
| Lapisan | Kaus panjang abu muda mengintip di bawah sweatshirt | #9e9a92 |
| Celana | Cargo hitam dengan kantong samping dan manset di mata kaki | #1c1d22 |
| Sepatu | Sneakers putih tebal, aksen abu di tumit dan ujung | #f2efe8 |

Tidak ada topi dan tidak ada warna mencolok. Rambut adalah ciri utamanya. Rambut terinspirasi gaya anime
messy, tapi sengaja dibuat berbeda dari karakter anime terkenal: bukan putih/perak, mata coklat (bukan biru),
dan bukan kerah tinggi hitam.

## Aturan pemakaian di cerita

1. Kostum tidak pernah diganti. Properti cerita (payung, senter, ransel, piyama di atas hoodie) boleh ditambahkan.
2. Bimo selalu "aku". Untuk cerita yang menurut PLAYBOOK butuh narator perempuan atau dewasa, Bimo tetap
   narator dan tokoh lain jadi pusat konflik.
3. Hook tetap mengikuti PLAYBOOK; Bimo muncul di frame dalam 3 detik pertama.
4. "Totally normal." dipakai sekali per video, tepat setelah momen paling kacau.
5. Gestur menyibak poni minimal sekali per video.
6. Pemeran pendukung berganti tiap episode, kecuali kalau user ingin tokoh berulang.

## Prompt konsisten untuk jalur video AI (Kling / Seedance / Veo)

```
Bimo, a 15-year-old blocky Roblox-style boy (R6 avatar), warm tan skin, slightly tapered jaw,
large almond brown eyes with two catchlights, defined dark eyebrows, confident half-smile.
Messy, fluffy, voluminous near-black-brown hair made of many thin soft locks, side-swept fringe
falling just above the brows, sides covering the ears, rounded silhouette. Plain dark-heather-grey
crewneck sweatshirt with ribbed collar and cuffs and a tiny tone-on-tone speech-bubble mark on the
chest, light-grey longline tee peeking below the hem, black cargo pants, chunky white sneakers.
No hat. Muted colours, no orange.
```

Selalu sertakan gambar referensi `mascot/turn-front.png`, `mascot/turn-34.png` dan `mascot/face-cool.png` sebagai image reference.

## Pemakaian di renderer

```js
import { makeBimo, BIMO_POSES } from './mascot.js';
import { pose } from './charlib.js';
const bimo = await makeBimo(); scene.add(bimo);   // memuat mascot/bimo.glb
pose(bimo, { ...BIMO_POSES.hairSwipe });       // gestur khas
pose(bimo, { walk: 1, phase: t * 14, face: 'determined' });
```

Ekspresi tersedia: cool, deadpan, smile, smirk, surprised, worried, sad, embarrassed, determined, closed, neutral, yawn, cry.
