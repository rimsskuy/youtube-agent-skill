# QUALITY_SETTINGS — Roblox 3D story video (riset Des 2026)

Sumber: 351 Shorts 1 juta+ view di 17 channel, frame asli 17 video, 7 tutorial YouTube, plus bedah cerita 20 video (2,8–29 jt view).
Melengkapi baseline skill roblox-3d-video (1080x1920 60fps, motion blur, SMAA, GTAO, bloom, grade, vignette, grain). Jangan turunkan kualitas.

## Riset 19 Des 2026 (wajib, lebih baru): gerak, narasi, naskah
Detail di `riset/README.md` dan empat panduan di folder `riset/`.
- **Gerak dalam shot p50 ≥ 6, frame diam ≤ 12%** (ukur: `python3 riset/cmp/metrics.py video.mp4`).
  Median 13 video YouTube top 8,3 / 6%; Pedang Terkutuk v3 1,6 / 32%.
- Kamera: tiap shot bergerak 5–15% jarak kamera–subjek per detik + handheld noise 0,3–0,8°
  (horor 1,5–3°) + kamera menyusul target lewat pegas 1,5–2,5 Hz.
- Karakter: napas 0,22–0,3 Hz amplitudo 1–1,5%; kedip acak 2–6 dtk selama 120–160 ms;
  geser berat badan tiap 3–6 dtk; antisipasi 15–25% selama 3–6 frame; overshoot pegas redaman
  0,5–0,7; rambut/aksesoris pegas 3–5 Hz redaman 0,4–0,6; fase dan frekuensi acak ±15–25% per orang.
- Narasi: ~270 kata/menit, jeda akhir kalimat 0,45–0,6 dtk, maksimal 3 jeda ≥ 0,8 dtk;
  nada narator dinaikkan (median video top ~186 Hz); mix musik 21 dB di bawah suara,
  master −14 LUFS (video kita v3 terlalu panas, p50 −15 dBFS).
- Model: badan blocky dengan sudut dibulatkan (bevel 4–8%), baju bertekstur, siluet khas,
  set padat "per tempat".

## Riset berkelanjutan 19 Des 2026 (YouTube + TikTok + Instagram)
Aturan lengkap di `PLAYBOOK.md` §8: unggah native ke tiga platform; pilih format (mikro/pendek/cerita > 60 dtk);
pilih satu gaya narasi (cepat 270–295 wpm atau punchline 175–210 wpm); frame 0 bergerak dan memperlihatkan taruhan
dari akhir cerita; teks di dalam dunia; prop per kalimat; warna kata kunci caption = warna benda yang disebut.
Gerak video baru yang diukur: inShot p50 2,8–10,0 (median ~6), still 0–3% → target QC ≥ 6 dan ≤ 12% tetap berlaku.

## Riset CR1–CR13 (19 Des 2026, Reels kiriman pemilik): realisme dan gerak terarah
- Set wajib enam lapis (ukuran → bentuk → bahan → clutter → satu lampu → push-in), lihat STYLE_GUIDE §10.
- Gerak penting berangka lewat `directed.js` (10 uji `node --test directed.test.mjs`); TIMING · LIGHT · SOUND dicek per adegan.
- Naskah melewati 4 langkah (stakes, big question, head fake, re-hook) di PLAYBOOK §9.3 sebelum rekam suara.
- Setiap tokoh/set punya `NOTES.md` (Fix/Keep).
- GLB: Three.js memakai `mc-arka/arka.meshopt.glb` (gltfpack `-kn -km -cc`, 1,25 MB, perlu `MeshoptDecoder`); Blender memakai versi `-kn -km` (tanpa `-kn` nama node rusak). Bukti: `riset/continuous/2026-12-20-praktik-cr-arka.md`.
- Blender: GLB diimpor dengan rotasi quaternion; set `rotation_mode='XYZ'` sebelum mengubah `rotation_euler` (pakai `uji-cr/praktik/arkalib.py`). Lengan Arka: `+x` = ke depan. Garis tepi toon: inverted hull (`arkalib.outline`), Freestyle tidak ada di bpy pip.

## Batch 10 (23 Des 2026): angka kamera, potongan, grade, caption, suara dari kanal top
Detail di STYLE_GUIDE §17 dan `riset/NARASI_INTONASI.md` §8; naskah Format G v2 di PLAYBOOK §15.
- **Default di file ini tidak berubah**: master 4K60 (semua 17 video referensi W10 sendiri 2160×3840 @60 fps), `LOOKS`, `CAMERA` (55°/38°), caption Montserrat 900 + kuning `#FFD400` di 66%, pitch per mood.
- Yang baru menjadi target/batas: shot Format G median ±1,0 dtk, ±seperempat shot 0,3–0,6 dtk (208 shot dari 9 video, STYLE_GUIDE §20; semula ±1,4 lalu 1,1); push-in +10–25% per shot (cocok dengan 5–15% jarak/dtk di atas); push-in pada subjek diam boleh linear, kamera yang mengikuti tokoh tetap pegas; flash putih untuk belokan besar, tidak pernah fade hitam; matahari/key dari arah kamera ke wajah; suara tidak pernah dipercepat > 1,35×, rentang nada ≥ 12 semitone.
- Opsi uji A/B (bukan default): FOV 70°, DOF hanya di close-up, caption putih polos lowercase di 68% (setelan terukur di catatan batch 11 di bawah).

## Batch 11 (23 Des 2026 siang): caption dan grafis diukur sendiri dari 6 video
Detail di STYLE_GUIDE §18 dan `riset/continuous/audit-2026-12-22/studi-grafis-6-video.md`.
- **Default tidak berubah**: master 4K60 9:16, `LOOKS`, `CAMERA`, `CAPTION` di bawah (Montserrat 900, 120 px, kuning `#FFD400`, 66%).
- Terukur di 9 video (Gneef ×2, Rilo, SensBlox, Blocko, VoidCast, Peter, ToasterRants, cannonanimates; STYLE_GUIDE §18.1): 1 kata 8/9, putih polos 6/9, kuning penuh 1/9 (ToasterRants 12 jt), merah penekanan 2/9, huruf kecil 7/9, x-height 1,4–2,7% tinggi frame (default kita ±3,2%), tengah caption 62–74% (66% kita sudah di dalamnya), garis 0,5–1% lebar, tanpa teks hook atas 0/9.
- **Caption A/B (satu-satunya alternatif caption yang diuji)**: `{ fontFamily: 'Montserrat', fontWeight: 800, fontSize: 180 /* di 2160×3840; 90 di 1080 */, color: '#FFFFFF', keywordColor: null /* varian: '#FF2A1A' untuk kata aturan/angka */, stroke: '14px #000', shadow: '0 6px 10px rgba(0,0,0,.5)' /* varian keras: '4px 6px 0 rgba(0,0,0,.6)' */, topPct: 68, lowercase: true }`. Menggantikan opsi lama "§16 putih kecil 55–60%" (angka itu salah, terukur 62–74% di 9 video).
- FOV 80–90° hanya untuk shot lari/aksi low angle (Blocko); default 55°/38° tetap.
- Rasio 3:4 terlihat di 2 video viral (SensBlox 38 jt, VoidCast 17 jt): **catatan uji saja**, master tetap 9:16.
- Short > 1 menit dengan klaim hak cipta apa pun diblokir global di YouTube (W17): file video hanya memuat musik/SFX bebas klaim.

## Kualitas unggahan
- Master unggah 4K 60fps (2160x3840). 38 dari 50 video teratas 4K60; median 4,7 jt vs 2,4 jt untuk 720p.
- Render asli 4K kalau mesin kuat, kalau tidak upscale frame 1080 dengan lanczos.

## Tiga look cahaya (pilih sesuai mood; warna ikut emosi: sedih/tegang ke biru, senang ke hangat)
```js
export const LOOKS = {
  cerah: { exposure: 1.15, toneMapping: 'ACESFilmic',
    sun: { color: '#FFE2B5', intensity: 3.0, elevationDeg: 50 },
    hemi: { sky: '#CFE3FF', ground: '#8C7AA0', intensity: 0.8 },
    shadowMapSize: 4096, fog: null,
    bloom: { strength: 0.3, radius: 0.5, threshold: 0.9 }, dof: false,
    grade: { contrast: 0.05, saturation: 0.05, lift: 0.12, tint: '#E6E0FF' },
    vignette: 0.25, grain: 0.03, chromaticAberration: 0 },
  hangat: { exposure: 1.0, toneMapping: 'ACESFilmic',
    sun: { color: '#FFB070', intensity: 3.5, elevationDeg: 18 },
    hemi: { sky: '#FFD9A8', ground: '#5A3A2A', intensity: 0.5 },
    shadowMapSize: 4096, fog: { color: '#E8B888', density: 0.008 },
    bloom: { strength: 1.0, radius: 0.7, threshold: 0.8 },
    dof: { closeUpOnly: true, aperture: 0.004, maxblur: 0.008 },
    grade: { contrast: 0.1, saturation: 0.2, lift: 0.02, tint: '#FFE6C8' },
    particles: 'dust', vignette: 0.35, grain: 0.04, chromaticAberration: 0 },
  malam: { exposure: 0.75, toneMapping: 'ACESFilmic',
    moon: { color: '#9DB7FF', intensity: 0.8, elevationDeg: 35 },
    hemi: { sky: '#1B2A55', ground: '#0B0F1E', intensity: 0.35 },
    practicals: { color: '#FFB46B', intensity: 6, distance: 8 },
    fog: { color: '#0E1B3A', density: 0.02 },
    bloom: { strength: 1.6, radius: 0.8, threshold: 0.7 },
    dof: { aperture: 0.006, maxblur: 0.012 },
    grade: { contrast: 0.15, saturation: 0.3, lift: 0.0, tint: '#B8C8FF' },
    vignette: 0.5, grain: 0.05, chromaticAberration: 0.0015 }, // CA hanya horor
};
export const CAMERA = {
  normal:  { fov: 55, heightM: 1.0 },
  closeUp: { fov: 38, dof: true },
  horor:   { fov: 95, heightM: 0.4, motionBlurSubframes: 4 },
  shotLengthSec: [0.9, 1.6], firstFaceBySec: 1.0,
};
```

## Kamera, karakter, efek
- Kamera setinggi pinggang/mata kaki, lensa lebar. Horor: ultra-wide + motion blur berat. Close-up: latar blur.
- Satu shot per kalimat (rata-rata 1,27 dtk).
- Wajah besar wajib muncul di detik pertama (2,5 dtk sudah telat).
- Avatar R6 kotak, baju bertekstur (flanel, denim), rambut layered ala anime, wajah decal; 1 atlas per karakter ~35 ekspresi, ganti per shot.
- Efek: debu bercahaya, hujan, salju, asap tumbukan, bloom di benda menyala, lantai mengkilap.

## Bahan Blender (Principled BSDF) sebelum ekspor GLB
```python
# batch 11 (STYLE_GUIDE §19): kulit matte di 6/6 video kanal top; nilai = titik awal, cek render sampel 4 dtk
KULIT   = dict(roughness=0.50, specular=0.4)       # kulit plastik tokoh, tanpa noise > ±3%
RAMBUT  = dict(roughness=0.38, coat=0.25, sheen=0.2, anisotropic=0.6)
PLASTIK = dict(roughness=0.35, specular=0.5)       # sepatu, plastik keras
RAJUT   = dict(roughness=0.90, normal_strength=0.9, sheen=0.3, sheen_tint='warna kain')  # sweater, selimut rib
DECAL   = dict(roughness=0.6, specular=0.0)       # mata/mulut: tanpa specular (uji render b11)
KAIN    = dict(roughness=0.85, normal_strength=0.6) # flanel, denim
LANTAI_KILAP = dict(roughness=0.12)                 # koridor sekolah, hanya bila cerita butuh
LANTAI_DALAM = dict(roughness=0.5)                  # default lantai interior (dapur Gneef matte)
BATU_PBR = dict(roughness=0.9, normal_strength=1.0) # tebing, jalan batu
```

## Teks Remotion
```tsx
const CAPTION = { fontFamily: 'Montserrat', fontWeight: 900, fontSize: 120,
  color: '#FFFFFF', keywordColor: '#FFD400',
  stroke: '10px #000', shadow: '0 6px 0 rgba(0,0,0,.55)',
  topPct: 66, /* horor: 18 */ wordsPerCard: 1 };
```

## Suara dan master 4K60
```bash
ffmpeg -i voice.wav -af "asetrate=48000*1.12,aresample=48000,atempo=1.07" voice_rbx.wav
# 21 Des 2026: 1.12 hanya titik awal. Ukur F0 median hasil; sesuaikan faktor sampai masuk pita mood
# (komedi 224–250 Hz, haru 190–207 Hz, gelap 168–186 Hz). Lihat STYLE_GUIDE §12.2.
ffmpeg -framerate 60 -i frames/%05d.png -i mix.wav -vf "scale=2160:3840:flags=lanczos" \
  -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -g 120 \
  -c:a aac -b:a 320k -movflags +faststart out_4k60.mp4
```
- ElevenLabs: pakai Auto Tag untuk isyarat emosi (bisik, tawa kecil).
- Sebelum render penuh, jejerkan sampel 4 detik dengan video viral referensi.

## Rumus cerita (7 langkah)
1. Detik 0–3: satu aturan dunia yang aneh, tanpa salam/intro (kata-kata sendiri, bukan "In this town").
2. 2–6 contoh absurd di 15 detik pertama.
3. Satu tokoh beda dari semua orang ("semua begini, kecuali aku").
4. Detail kecil ditanam di awal, jadi kunci di akhir.
5. Titik balik di 40–60% durasi ("until one day..."), musik/bass naik.
6. Twist membalik arti aturan.
7. Penutup mengulang awal: video pendek berhenti di kalimat twist; video panjang ditutup lelucon atau ajakan subscribe yang nyambung.
- Narasi ~242 kata/menit (188–281). Durasi menang: 40–59 dtk (1 twist) atau 131–173 dtk (2–3 twist + lelucon).
- Subgenre terbukti: horor/twist pahit, haru/moral, komedi, detektif/keadilan, cliffhanger part 2.
- Pemicu komentar: penonton membayangkan dirinya, pertanyaan moral di akhir, cliffhanger, nada berubah drastis, suara TTS khas.
