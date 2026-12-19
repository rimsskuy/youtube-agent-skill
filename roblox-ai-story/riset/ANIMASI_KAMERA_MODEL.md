# Animasi, kamera, model, dan cahaya: aturan supaya tidak kaku (riset 19 Des 2026)

Dasar: 33 video YouTube (V1–V33, 2,8–44 jt view), 7 video TikTok (TT1–TT7, 4–113 jt view),
studi frame asli, Town Story Engine (open source), dan pengukuran video kita sendiri
(Pedang Terkutuk v3) dengan alat ukur yang sama. Detail mentah per video ada di
`VIDEO_BREAKDOWNS_1.md`, `VIDEO_BREAKDOWNS_2.md`, `TIKTOK.md`, `GRAPHICS_STUDY.md`.

Pelengkap `../RISET_ANIMASI_HD.md` (studi frame 20 video oleh sesi lain, 19 Des): keduanya sejalan
untuk cahaya netral tanpa tint oranye global, bevel, prop padat, napas, kedip, pose-ke-pose. Bedanya
di kamera: pengukuran gerak di sini menunjukkan video top hampir tidak pernah diam total (median
frame diam 6%), jadi shot yang benar-benar terkunci hanya untuk jeda dramatis ≤ 1 dtk, dan
handheld noise halus boleh di semua shot (bukan hanya horor).

## 1. Angka: kenapa video kita terasa kaku

Alat ukur: beda luma rata-rata gambar 24x24 antar frame yang berjarak ~33 ms, dihitung hanya
di dalam shot (frame potongan dibuang). Angka besar = gambar terus bergerak (kamera atau
karakter). "Frame diam" = beda < 1.

| Kelompok | Gerak dalam shot (median p50) | Frame diam | Rata-rata shot |
|---|---|---|---|
| 13 video YouTube top V21–V33 (5,5–44 jt) | **8,3** (rentang 4,5–18,1) | **6%** (1–18%) | 0,98 dtk (0,55–1,23) |
| 6 video TikTok top TT1–TT6 (4–17,8 jt) | 3,9 (2,3–4,8) | 30% (19–39%) | 1,45 dtk |
| **Pedang Terkutuk v3 (kita)** | **1,6** | **32%** | 1,41 dtk |

Kesimpulan terukur:
- Gambar kita bergerak **5 kali lebih sedikit** daripada median YouTube top, dan masih kalah
  dari TikTok top yang grafisnya jauh lebih sederhana.
- Sepertiga frame kita praktis diam. Di YouTube top, kamera hampir tidak pernah diam
  (ItsGuestCap 44 jt: hanya 6% frame diam; GreenBroRants 24 jt dan ItsGuestCap 35 jt: 1%).
- Video top TikTok yang lebih diam menutupinya dengan lagu tren, lelucon kata, dan meme.
  Kita tidak punya itu, jadi gerak harus menanggungnya.
- Di kode `scene-pedang.js`, ayunan tangan memakai satu sinus frekuensi tetap
  (`Math.sin(t*7)`), napas `sin(T*2.2)*0.02`, kamera bergeser ±0,5–1 m per shot dengan satu
  `ease`. Tidak ada pegas, antisipasi, overshoot, pergeseran berat badan, kedip, tatapan,
  atau variasi antar karakter. Itulah sumber rasa "robot".

**Target wajib (QC sebelum render penuh, ukur dengan `cmp/metrics.py` atau setara):**
gerak dalam shot p50 **≥ 6**, frame diam **≤ 12%**, tidak ada shot > 3 dtk tanpa gerak kamera.

## 2. Kamera: selalu bergerak, selalu punya alasan

Pola yang terlihat di strip gerak (10 frame per 1/12 dtk) video top:
- **Follow-cam** di belakang/depan tokoh yang berjalan (V21 lorong sekolah, V33 atap gedung).
- **Push-in pelan** ke wajah saat emosi (V21 anak menangis: wajah membesar ±8% dalam 0,8 dtk).
- **Dolly lateral** melewati deretan orang atau benda di latar depan (V21 deret murid, V23
  tong di latar depan saat perahu lewat = lapisan kedalaman).
- **Orbit** pelan mengelilingi tokoh saat kalimat penting.
- **Low dutch angle** menatap ke atas untuk tokoh jahat atau raksasa (V23).
- **Drone naik/turun** untuk pembuka dunia (aturan yang terlihat dalam satu frame).
- Horor: lensa ultra-wide rendah, gerak lambat tapi terus (monster "tidak mempercepat" = ngeri).

Aturan implementasi (three.js, per shot):
1. Setiap shot punya **gerak dasar** (salah satu: push-in, pull-out, dolly, orbit, follow,
   crane) dengan perpindahan **5–15% jarak kamera–subjek per detik**, bukan 0,5 m per shot.
2. Tambahkan **handheld noise** halus di atasnya: rotasi 0,3–0,8° dan posisi 1–3 cm,
   dari noise berlapis (bukan satu sinus), frekuensi 0,3–1,2 Hz. Horor/aksi: 1,5–3°.
3. Kamera mengikuti target lewat **pegas** (lag), bukan menempel: frekuensi 1,5–2,5 Hz,
   redaman 0,8–1,0. Saat tokoh berhenti, kamera "menyusul" lalu tenang.
4. Awal shot jangan dari keadaan diam total: kamera sudah bergerak di frame pertama
   (Town Story Engine: 6 frame pertama video tidak boleh terlihat seperti foto).
5. Transisi cepat: whip-pan 4–6 frame dengan motion blur saat pindah tempat; potongan keras
   biasa untuk kalimat dalam satu tempat.
6. Framing (QC Town Story Engine): wajah tidak membelakangi lensa > 80°, subjek ≥ 12% tinggi
   frame, kepala tidak terpotong, tidak ada orang/benda menghalangi lensa (putar kamera
   ±45/90/135° sampai bersih), kamera tidak masuk ke dalam badan atau benda.
7. Setiap benda yang disebut naskah harus terlihat di shot kalimat itu (aturan PICTURE).

Contoh rig (tempel di scene):
```js
// pegas kritis-teredam untuk kamera dan anggota badan
function spring(state, target, dt, freq = 2.0, damp = 0.9) {
  const w = 2 * Math.PI * freq;
  const a = w * w * (target - state.x) - 2 * damp * w * state.v;
  state.v += a * dt; state.x += state.v * dt; return state.x;
}
// noise berlapis (fbm) supaya gerak tidak berulang
const fbm = (t, s = 0) => Math.sin(t*1.1+s)*0.5 + Math.sin(t*2.3+s*1.7)*0.3 + Math.sin(t*4.7+s*2.9)*0.2;
function handheld(cam, t, deg = 0.5, cm = 2) {
  const r = THREE.MathUtils.degToRad(deg);
  cam.rotation.x += fbm(t*0.7, 1) * r; cam.rotation.y += fbm(t*0.6, 5) * r; cam.rotation.z += fbm(t*0.5, 9) * r * 0.5;
  cam.position.x += fbm(t*0.8, 3) * cm / 100; cam.position.y += fbm(t*0.9, 7) * cm / 100;
}
```

## 3. Karakter: 12 aturan gerak supaya manusiawi

Video top memakai tubuh R6 kotak yang geraknya sebenarnya sedikit, tetapi **tidak pernah
benar-benar diam dan tidak pernah serempak**. Terapkan semua ini di `pose()` / `P()`:

1. **Napas**: dada/badan naik 1–1,5% tinggi badan, 0,22–0,3 Hz (13–18 napas per menit),
   bahu ikut 30%. Saat takut/lari: 0,5–0,8 Hz dan amplitudo 2×.
2. **Pergeseran berat badan**: tiap 3–6 dtk (acak), pinggul geser 2–4 cm ke satu kaki,
   badan miring 2–4°, transisi 0,4–0,6 dtk dengan ease in-out.
3. **Kedip**: interval acak 2–6 dtk, durasi 120–160 ms (tutup 2 frame, buka 3 frame di 30
   fps), kadang kedip ganda (15%). Wajib di semua karakter yang kelihatan wajahnya.
   Toonwright dan Town Story Engine sama-sama menjadikan wajah yang berkedip standar.
4. **Tatapan dan kepala**: mata (decal) bergeser dulu, kepala menyusul 80–150 ms kemudian,
   badan menyusul lagi (urutan mata → kepala → badan). Sakade kecil ±2° tiap 1–3 dtk.
5. **Antisipasi**: sebelum gerak besar (melompat, menunjuk, menangkap), tarik dulu ke arah
   berlawanan 15–25% amplitudo selama 3–6 frame.
6. **Overshoot dan settle**: semua gerak besar berhenti lewat pegas (redaman 0,5–0,7),
   melewati target 5–12% lalu kembali. Tangan, kepala, rambut, aksesoris paling terlihat.
7. **Overlapping action**: rambut, tas, jubah, ekor, telinga terlambat 2–4 frame dari
   badan; pakai pegas terpisah per bagian (frekuensi 3–5 Hz, redaman 0,4–0,6).
8. **Jalan**: bukan sekadar sinus tangan-kaki. Badan naik-turun 2× per siklus (2–4 cm),
   pinggul berputar ±4–6°, bahu berlawanan pinggul, kepala sedikit lebih stabil dari badan,
   tangan berayun berlawanan kaki dengan lag 2 frame, kecepatan langkah sesuai jarak tempuh
   (kaki tidak meluncur). Lari: condong 10–15°, siklus 1,5–2× lebih cepat.
9. **Variasi kerumunan**: setiap karakter dapat fase acak, frekuensi ±15–25%, amplitudo
   ±20%, dan pose dasar sedikit berbeda. Kerumunan yang bergerak serempak langsung terasa
   robot. Reaksi kerumunan dibuat bergelombang (mulai 0–300 ms acak per orang).
10. **Reaksi tubuh untuk tiap emosi** (wajah saja tidak cukup): kaget = badan tersentak
    mundur 5–10 cm + tangan naik dalam 4 frame; sedih = kepala turun 10–15°, bahu turun;
    takut = mengecil, lutut menekuk, gemetar 6–9 Hz amplitudo kecil; senang = memantul
    (squash/stretch 3–6% di badan), tertawa = bahu naik-turun 4–5 Hz. Kerumunan tertawa di
    V21 = tangan terangkat + badan memantul, murah tapi terbaca.
11. **Ekspresi wajah per kata**: ganti ekspresi pada kata yang memicunya (bukan per shot),
    dengan 1–2 frame ekspresi antara (misalnya netral → setengah kaget → kaget). Satu atlas
    25–35 ekspresi per tokoh, jangan "spam" satu wajah kaget (temuan laSenu).
12. **Kontak dan sebab-akibat**: setiap gerak punya akibat yang terlihat: debu saat mendarat,
    benda bergoyang saat ditabrak, kamera sedikit berguncang saat benda berat jatuh
    (2–4 frame, 1–2°), bayangan kontak di kaki.

Contoh penjadwal kedip dan berat badan:
```js
function makeLife(seed) {
  const r = (n) => { const x = Math.sin(seed * 999 + n * 77.7) * 43758.5; return x - Math.floor(x); };
  let nextBlink = 1 + r(1) * 4, blinkT = -1, nextShift = 2 + r(2) * 3, shiftFrom = 0, shiftTo = 0, shiftT = 1;
  return function update(t, dt, ch) {
    // napas
    const br = Math.sin(t * 2 * Math.PI * (0.24 + r(3) * 0.05) + seed);
    ch.torso.scale.y = 1 + br * 0.012; ch.torso.position.y += br * 0.01;
    // kedip
    if (t > nextBlink) { blinkT = 0; nextBlink = t + 2 + r(t) * 4 + (r(t + 1) < 0.15 ? 0.25 : 0); }
    if (blinkT >= 0) { blinkT += dt; ch.setEyes(blinkT < 0.06 ? 'closed' : 'open'); if (blinkT > 0.14) blinkT = -1; }
    // pergeseran berat badan
    if (t > nextShift) { shiftFrom = shiftTo; shiftTo = (r(t) - 0.5) * 0.06; shiftT = 0; nextShift = t + 3 + r(t + 2) * 3; }
    shiftT = Math.min(1, shiftT + dt / 0.5); const e = shiftT * shiftT * (3 - 2 * shiftT);
    const hip = shiftFrom + (shiftTo - shiftFrom) * e; ch.root.position.x += hip; ch.torso.rotation.z = -hip * 0.8;
  };
}
```

## 4. Bentuk model dan benda

Yang terlihat di video jutaan view (frame 4K):
- Tubuh R6/blocky tetap kotak, tetapi **sudut dibulatkan** (bevel 4–8% ukuran sisi), tidak
  ada kubus tajam sempurna; kepala silinder/rounded box.
- **Baju bertekstur**: flanel kotak-kotak, denim, hoodie dengan lipatan, jaket; bukan warna
  polos. Kulit dan rambut plastik (roughness 0,35), kain kasar (0,85 + normal map).
- **Rambut berlapis ala anime** atau aksesoris besar (beanie, topi, jepit) = siluet mudah
  dikenali dari jauh. Setiap tokoh utama harus bisa dikenali dari siluet saja.
- **Wajah**: decal ekspresif mata besar (ItsGuestCap, Kailan), Dynamic Head kartun
  (ItsBeans), atau decal realistis dengan alis dan janggut tipis (Gneef). Ekspresi berlebihan
  lebih terbaca di layar HP.
- **Benda**: dibangun "per tempat, bukan per shot" (laSenu): satu lokasi penuh barang
  (poster, meja, tanaman, lampu, sampah, kabel, papan nama), lalu ambil banyak sudut di dalamnya.
  Latar kosong = terlihat murah (Town Story Engine menandainya di QC).
- **Material PBR** untuk batu/jalan/kayu (normal map kuat), lantai mengkilap (roughness 0,12)
  di koridor; benda ajaib diberi emissive + bloom.
- **Makhluk/monster** dideskripsikan presisi di naskah lalu dimodelkan persis (V30: "Skinny,
  gray, no fur, legs way too long for its body, eyes like two shiny coins"). Skala dibuktikan
  dengan pembanding (lampu jalan, menara jam, atap rumah).
- **Kelas visual dari aturan** (V23): tiap golongan dunia punya warna + ciri tubuh + peran
  (tenggelam = biru + insang, terbakar = merah + bara, digigit = mata kuning + jalan merangkak).

## 5. Cahaya dan warna per adegan

- Grade ikut emosi per adegan, bukan satu look per video: sedih/tegang biru, hangat jingga,
  bahaya merah (V28 lantai jadi merah saat bahaya; TT1 frame monster merah penuh).
- Kontras terang-gelap yang disengaja: V30 paling gelap (lum 67), V21 terang (lum 146);
  V31 paling jenuh (sat 0,72, filter tajam ala CapCut HD). Pilih satu arah per video dan
  konsisten.
- Partikel kecil yang selalu bergerak (debu bercahaya, kunang-kunang, hujan, salju, riak air)
  menambah gerak tanpa menggerakkan kamera; riak melebar di air (V23) dan hujan di latar
  depan wajah (TT2) sangat efektif.
- Latar depan (foreground occlusion) memberi kedalaman: tong, tirai, kusen jendela.
- Nilai cahaya detail (tiga look `cerah/hangat/malam`) tetap di `QUALITY_SETTINGS.md`.

## 6. Hook visual detik pertama

Dari 40 video: aturan dunia **terlihat** sebelum dipahami.
- V28: frame 0 tokoh terbalik handstand; detik 1–2 satu jalan penuh orang berjalan pakai
  tangan; detik 3,6 rahang monster.
- TT2: frame 0 jalan dibelah dua, kiri badai hujan, kanan cerah.
- TT1: frame 0 monster raksasa bermata satu menari di atas kota.
- V4/V5 (riset lama): monster atau raksasa muncul di detik 2–3.
- Town Story Engine: dalam detik pertama orang bergerak ≥ 2,5 stud atau benda berpindah
  ≥ 2,5 stud atau badan berubah ukuran; maksimal satu potongan dalam 1,5 dtk pertama.

## 7. Checklist QC animasi (sebelum render penuh)

- [ ] Gerak dalam shot p50 ≥ 6, frame diam ≤ 12% (ukur sampel 4 dtk dan full preview).
- [ ] Semua karakter bernapas, berkedip, bergeser berat, dengan fase berbeda.
- [ ] Gerak besar punya antisipasi + overshoot; rambut/aksesoris overlap.
- [ ] Jalan tidak meluncur; badan naik-turun 2× per siklus.
- [ ] Ekspresi berganti pada kata pemicu, dengan frame antara.
- [ ] Kamera bergerak di setiap shot + handheld noise; tidak ada shot statis > 1 dtk kecuali
      jeda dramatis yang disengaja (V25: tahan pendek untuk rasa ngeri).
- [ ] Benda yang disebut naskah terlihat; tidak ada kamera tembus badan; subjek ≥ 12% frame.
- [ ] Frame 0 sudah bergerak dan menunjukkan aturan dunia.
