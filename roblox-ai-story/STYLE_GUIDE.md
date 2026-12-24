# Roblox AI Story — Style Guide

Panduan tetap untuk membuat video cerita bergaya Roblox ("In this world...") untuk TikTok, Reels, dan Shorts.
Disusun dari video referensi milik pemilik repo dan riset format Roblox story yang sedang viral (Desember 2026).

---

## 00. Riset terbaru 19–23 Des 2026: `riset/README.md` dan `riset/continuous/` (audit: `riset/continuous/AUDIT-2026-12-22.md`)

33 video YouTube + 20 video TikTok dibedah per kalimat, dengan ukuran gerak, nada, dan jeda.
Aturan wajib ada di `riset/NASKAH.md`, `riset/NARASI_INTONASI.md`, `riset/ANIMASI_KAMERA_MODEL.md`,
dan `riset/TIKTOK.md`. Ringkasnya juga di bagian atas `QUALITY_SETTINGS.md`.
Riset yang terus berjalan ditambahkan di `riset/continuous/` (C1, C2, …); aturan barunya sudah
dimasukkan ke `riset/NASKAH.md`, `riset/NARASI_INTONASI.md`, dan `PLAYBOOK.md`.

## 0. Wajib baca: `QUALITY_SETTINGS.md` (riset Des 2026, tampilan default)

**Juga wajib: `RISET_ANIMASI_HD.md`** (19 Des 2026, 20 video 1M–17,5M): aturan animasi manusiawi (napas idle, pose-ke-pose dengan antisipasi + overshoot, overlap, kedip), cahaya siang netral tanpa tint oranye global, close-up wajah ≤15%, prop padat + bevel, rantai 5–8 contoh di hook. Untuk animasi, framing, cahaya dan bentuk model, file itu yang menang.

Sebelum menulis naskah atau menyentuh scene, baca **`QUALITY_SETTINGS.md`** di folder ini. File itu adalah
tampilan default untuk setiap video baru (riset 351 Shorts 1 juta+ view, 18 Desember 2026):

- **Master unggah 4K 60fps** (2160x3840). Render asli 4K, atau upscale frame 1080 dengan lanczos.
- **Tiga look cahaya**: `cerah`, `hangat`, `malam` (nilai lengkap di `LOOKS`). Warna ikut emosi: sedih/tegang ke biru, senang ke hangat.
- **Wajah besar muncul di detik pertama** (2,5 detik sudah telat). Satu shot per kalimat, 0,9–1,6 detik.
- **Caption** Montserrat 900, 120 px, putih dengan kata kunci `#FFD400`, satu kata per kartu, posisi 66% (horor 18%).
- **Suara**: pitch naik `asetrate=48000*1.12` lalu `atempo=1.07` sebagai titik awal; F0 akhir harus mendarat di pita mood (§12.2).
- **Rumus cerita 7 langkah** dan tempo ±242 kata/menit.

Kalau ada aturan lama di bawah yang berbeda, **keduanya tetap berlaku sebagai pilihan**, dan yang di
`QUALITY_SETTINGS.md` adalah yang lebih baru (riset Desember 2026). Perbedaan yang perlu diingat:

| Hal | Aturan lama (file ini) | Riset Des 2026 (`QUALITY_SETTINGS.md`) |
|---|---|---|
| Resolusi | 1080x1920 | Master 4K60 2160x3840 |
| Hook | "In this world / In this town..." | Aturan dunia dengan kata-kata sendiri, tanpa salam |
| Durasi | 70–140 detik | 40–59 detik (1 twist) atau 131–173 detik (2–3 twist) |
| Ganti shot | 1,0–1,4 detik | 0,9–1,6 detik, satu shot per kalimat |
| Caption | Archivo Black 76 pt, kuning `#FFD700` | Montserrat 900 120 px, kuning `#FFD400` |
| Suara | atempo ±1,3× | asetrate ×1,12 lalu atempo 1,07 |
| Cahaya | Preset per genre (§4), exposure 0,82 | Tiga look `cerah` / `hangat` / `malam` |
| Gerak (19 Des) | Tidak diatur | Gerak dalam shot p50 ≥ 6, frame diam ≤ 12% (`riset/ANIMASI_KAMERA_MODEL.md`) |
| Jeda narasi (19 Des) | Tanpa jeda "..." sama sekali | Jeda 0,45–0,6 dtk di akhir kalimat, maksimal 3 jeda ≥ 0,8 dtk (`riset/NARASI_INTONASI.md`) |
| Naskah (19 Des) | Rumus 7 langkah | Tambahan: 6 rumus pembuka, ≥ 2 tanam-bayar, katalog twist (`riset/NASKAH.md`) |

---

## 10. Realisme dan gerak terarah (riset CR1–CR13, 19 Des 2026, wajib)

Sumber: `riset/continuous/2026-12-19-batch3-instagram-14-reels-cr.md`. Bukti uji: `riset/continuous/uji-cr/`.

### 10.1 Enam lapis set (CR1)
1. **Ukuran:** kotak polos dengan skala benar (pintu 2,1 m, meja 0,75 m, MC 1,5–1,6 m).
2. **Bentuk:** ganti kotak jadi bentuk sebenarnya; cek dalam abu-abu tanah liat (tanpa warna) dulu.
3. **Bahan:** setiap permukaan punya variasi noise pada warna (±10–35%) dan roughness (±0,15–0,2), bump halus; bevel 0,03 di tepi keras.
4. **Clutter:** minimal 8 barang kecil yang menjelaskan siapa pemilik tempat (buku miring, mug, kabel, kotak, poster, noda). Harus **di dalam frame**.
5. **Satu lampu praktis** yang terlihat (lampu meja, jendela bulan, obor), hangat; isi dingin redup. Malam: rasio kunci:isi ≈ 8:1.
6. **Kamera:** push-in pelan (2–5% per detik) atau dolly kecil; jangan diam.

### 10.1b Prop keras pakai Sculta (teruji 20 Des)
- Peti, lampu, mesin, perabot: tulis resep Sculta (`box(...) | bevel(all, 0.04) | mat(...)`, alas pakai `z0=`), ekspor `--scene --out x.glb`, cek `--critique`, lalu tata di Blender/Three.js dengan cahaya kita. Contoh: `riset/continuous/uji-cr/sculta-peti-lampu.sculta`. Tokoh dan set organik tetap Blender.

### 10.2 Aturan cahaya hasil uji (bukan dari Reel, terbukti saat render)
- Ruang dalam **tertutup** (plafon + 4 dinding) dan kamera di dalam; celah membuat cahaya langit bocor.
- Dinding terang di ruang tertutup menghapus kesan satu lampu: albedo dinding ≈ 0,35, cahaya langit ≤ 0,03.
- Rim light dari belakang tokoh (biru dingin) memisahkan MC dari latar.
- **Wajah MC selalu dapat key light termotivasi** (monitor, lampu, jendela) supaya ekspresi terbaca.

### 10.3 Bahan realisme Three.js (CR8, render final kita)
- Lantai basah/mengkilap: `MeshPhysicalMaterial` roughness 0,15–0,3 + env map; kabut `FogExp2` untuk kedalaman; bloom pada sumber cahaya (EffectComposer + UnrealBloomPass, threshold tinggi supaya hanya lampu yang menyala); motion blur ringan untuk kamera cepat; latar padat (pohon/gedung berlapis).
- Studio produk ala CR13/CR12: dinding bilah gelap, garis LED hangat, lantai reflektif, satu maskot berwarna kontras.

### 10.4 Gerak terarah (CR2, CR3) — pakai `directed.js`
- Antisipasi sebelum aksi, follow-through setelahnya, tahan setelah benturan. Angka default: squash 15% / tahan 7 frame / guncang 20 px / jongkok 1 dtk / bangkit 0,6 dtk ease-out.
- Squash kecil tidak terbaca dari kamera jauh: frame benturan memakai kamera dekat/rendah.
- Debu dan percikan: sprite/partikel alfa yang memudar, bukan mesh padat.

### 10.5 Suara (CR2)
- Bunyi di setiap kontak, satu ketukan hening (0,3–0,6 dtk) sebelum aksi besar, lalu benturan keras.

### 10.6 Caption (pola dari 10 Reel bernarasi)
- Kata yang ditekan narator diberi warna/kotak (kuning atau kotak biru) tepat saat diucapkan; kata lain putih atau abu. Gaya kita (STYLE_GUIDE §6) tetap; tambahkan sorotan kata kunci 1 per kalimat.

### 10.7 Lihat juga §11 (akting, potongan, QA dari riset batch 4) dan §12 (suara, musik, potongan per kata dari riset batch 5)

## 11. Akting, potongan, dan QA (riset batch 4, 21 Des 2026, wajib)

Sumber: tutorial mr miro (58 Shorts hit vs flop; versi browser vs Blender dinilai kritikus, skor terendah keduanya = gerak), RandomAI, dan 5 hit di `riset/continuous/2026-12-21-batch4-r6rants-xenost-memeblock.md`.

### 11.1 Akting (penyebab skor terendah adalah gerak, bukan mesin render)
- **Kaki menapak** saat berjalan: kaki yang menyentuh lantai diam di tempatnya sampai diangkat (tanpa meluncur). Cek dengan menandai posisi telapak di 3 frame berturut-turut.
- **Mata bergerak dulu, kepala menyusul** 3–6 frame kemudian, badan menyusul setelahnya.
- **Semua tokoh di frame bereaksi di setiap kalimat** (kedip, tolehan, bahu, ekspresi), bukan hanya yang bicara.
- Wajah MC sudah terlihat saat kalimat aturan diucapkan di 0:00.

### 11.2 Shot dan potongan
- Hard cut rata-rata **~1,5 dtk**; **separuh shot adalah close-up wajah**; kamera tidak pernah benar-benar diam (gabung dengan push-in §10.1 butir 6).
- Pose kunci di frame potong memakai interpolasi **CONSTANT/step** supaya gerak shot sebelumnya tidak bocor melewati cut (praktik internal; audit 22 Des tidak menemukan sumber web untuk aturan ini).
- Aturan dunia harus **bisa digambar** dalam satu shot (angka di atas kepala, tikus muncul dari mulut, ayah membesar). Kalau tidak bisa digambar, penonton tanpa suara tidak paham.

### 11.3 Suara
- Whoosh di setiap cut, pop di setiap aksi/kemunculan (tikus "Poof!", angka "+1"), di samping aturan §10.5.
- Suara narator: dipercepat + pitch naik (QUALITY_SETTINGS: `asetrate ×1,12` lalu `atempo 1,07`); tempo naskah mengikuti PLAYBOOK §10.1.

### 11.4 QA sebelum render panjang
- Render **frame uji tunggal** per shot dulu, perbaiki, baru render penuh di akhir.
- Cek dengan angka di frame uji: kamera di dalam dinding? wajah tertutup objek? dua tokoh saling tembus? kaki meluncur?
- Pratinjau: periksa **setiap frame ke-6** (10 frame per detik pada 60 fps) untuk popping, tembus, dan pose rusak (praktik internal; audit 22 Des tidak menemukan sumber web untuk aturan ini).

### 11.5 HUD dan teks dunia
- Angka di atas kepala (level, ukuran, hitungan) dan perubahannya ("+1", "Minus 5", "Level 100") tampil sebagai teks dunia yang beranimasi pop, sesuai §5 dan PLAYBOOK §8.10.

## 12. Suara, musik, dan potongan per kata (riset batch 5, 21 Des 2026, wajib)

Sumber: `riset/continuous/2026-12-21-batch5-blockcast-monetisasi.md` (C21 blockcast, W1 atlascloud).

### 12.1 Potongan dan aksi di kata
- Setiap potongan dan setiap aksi jatuh tepat di kata yang diucapkan (pakai waktu per kata dari STT): saat narator bilang "shrank", tokoh menyusut di kata itu dan pop-up angka ("−3 ft", "+60 W") muncul bersamaan. Shot ±1,5 dtk (sama dengan §11.2).
- Framing 9:16 diukur dari **lebar** dunia yang harus muat, bukan tinggi. Color management three.js wajib menyala (tanpa itu warna pucat). Sembunyikan objek penghalang kamera di wide shot. Cek teks papan nama tidak terbalik dari sisi kamera, kepala tidak melayang di atas bahu, tokoh tidak terpotong di tepi frame.

### 12.2 Pitch narator diukur per mood (faktor ×1,12 hanya titik awal)
- Ukur F0 median suara dasar, lalu pilih faktor pitch supaya hasil akhir mendarat di pita mood (`riset/NARASI_INTONASI.md`): komedi absurd 224–250 Hz (narator channel jenis Gneef ~230 Hz, ~250 wpm; perkiraan batch 5, transkrip 48 Short Gneef memberi median 268 wpm, lihat NARASI_INTONASI §8), haru 190–207 Hz, gelap 168–186 Hz. Contoh blockcast: suara storyteller biasa pitch ×1,6, speed ×1,25.
- Ukur F0 dan wpm file akhir sebelum render; kalau di luar pita (atau di luar gaya tempo PLAYBOOK §8.3/§10.1), ulangi.

### 12.3 Musik dan SFX
- Satu lagu ceria/quirky untuk aturan + contoh; pindah ke piano lembut tepat di kilas balik sampai akhir.
- Ukur energi musik di pita suara (±300 Hz–3,4 kHz); kalau menutupi narator, potong pita itu atau turunkan musik (patokan ±12 dB di bawah suara + ducking saat narator bicara).
- SFX di kata aksi yang sama: jatuh kartun saat menyusut, squeak saat pop-up, gasp kerumunan.

### 12.4 QA tambahan
- Sebelum render: contact sheet 15–20 still untuk persetujuan tampilan. Setelah render: cari frame berkedip, buat salinan kecil untuk dicek di layar HP. Caption dan wajah tetap di atas zona bawah YouTube (judul, tombol, nama channel).

## 13. Kamera, proof sheet, cahaya wajah (riset batch 6, 22 Des 2026, wajib)

### 13.1 Kamera ikut cerita
- Close-up saat sesuatu menghantam (reveal, kaget, twist); wide saat kota/dunia penting. Wajah membaca kaget, marah, takut, gembira dalam satu detik.
- Variasi gerak per shot: orbit, follow, crane, quick zoom (ditambah push-in §10.1). Gerak yang sama tidak boleh dua kali berturut-turut; jangan hanya zoom-in pelan ("terasa mati"). Shot ≤2 dtk (patokan §5 tetap 0,9–1,6 dtk).
- Kamera mengikuti tokoh yang bergerak dan ikut berputar saat tokoh berbalik supaya wajah tetap terlihat; tokoh tidak boleh berjalan melewati kamera diam sampai terlihat belakang kepala.
- Kamera tidak pernah di bawah lantai (clamp y di atas tanah untuk low angle) dan tidak pernah di dalam tokoh/objek.
- Goyangan kamera kecil (handheld shake) seperti semua channel besar; amplitudo kecil, naik di momen kaget/aksi.
- Efek (api, ledakan, asap) tidak pernah diarahkan ke kamera; rekam dari samping.

### 13.2 Proof sheet otomatis sebelum render penuh
- Render satu still kecil per shot, susun jadi satu lembar, cek: frame kosong, terlalu gelap, tokoh melayang, kamera di balik tembok/di dalam objek, wajah tertutup. Perbaiki dan render ulang shot itu sebelum render penuh (melengkapi contact sheet §5/§12.4).
- Render penuh di proses terpisah di latar belakang yang bisa dilanjutkan dari frame terakhir kalau terputus.

### 13.3 Cahaya dan wajah
- Kulit abu-abu = cahaya terlalu kuat mencuci warna → turunkan intensitas sampai kulit terlihat seperti kulit. Kilau biru pada highlight = bloom/glare di pasca-proses → turunkan/matikan.
- Marah: ujung dalam alis turun (kalau terbalik terlihat sedih). Tertawa: gigi terlihat, tidak tertutup garis mulut. Rambut jangan berbentuk seperti headphone. Cek ekspresi Arka terhadap aturan ini.
- Mesh efek (asap) yang tidak muncul tanpa error: cek normal terbalik (recalculate normals).

### 13.4 Suara
- Tidak ada jeda panjang setelah kalimat; jeda antar kata ±0,1 dtk kecuali ketukan diam yang direncanakan (§10.5). Kalau TTS mengucapkan kata berbeda dari naskah, ubah teks caption agar sama dengan audio.
- Caption 1–3 kata per potongan dengan kata penting ditandai (warna/pop), satu kata per kali untuk momen cepat.

## 14. Produksi gaya SensBlox (riset batch 7, 22 Des 2026, wajib)

- Timing per kata (Whisper/forced alignment) dibuat SEBELUM animasi; setiap cut dan setiap ganti ekspresi jatuh di sebuah kata.
- Tidak pernah ada keyframe di frame cut (melengkapi kunci CONSTANT §11).
- Kamera selalu di sisi arah hadap tokoh (jangan merekam dari belakang); simpan "rig facts" Arka (arah hadap, sumbu tiap tulang) di prompt sebelum staging.
- Benda yang ditunggangi (perahu, kuda, kereta) dan penunggangnya memakai tipe interpolasi keyframe yang sama supaya tidak bergeser.
- Tiap tokoh punya lampu sendiri (fill kecil) supaya wajah tidak pernah gelap; cahaya utama hangat (paling terbaca di HP), dalam batas §13.3 (bukan kulit abu-abu).
- Bangun 40 dtk pertama dulu sampai benar, baru sisanya. QA: preview resolusi 25%, lalu 3 still per shot (awal, tengah, akhir) masuk proof sheet §13.2; perbaiki penyebab di skrip, render ulang shot yang salah saja. Render final tetap 4K60.
- Caption satu kata besar, putih outline hitam, tepat di suara; musik pelan di bawah narasi.
- Gaya 2D-di-3D (jika dipakai): cahaya, bayangan, dan blur dunia juga mengenai tokoh; kamera tidak pernah diam.

## 15. Teks layar dan kontras deadpan (riset batch 8, 22 Des 2026, wajib)

- Mission text: saat konflik dimulai, tampilkan teks tujuan kecil di bagian atas layar (≤5 kata, mis. "Temukan ibu sebelum fajar"); hilang setelah tujuan tercapai. Jangan menutup wajah dan tetap di luar zona bawah YouTube (§12.4).
- Kontras deadpan: di momen komedi, Arka boleh diam tanpa ekspresi saat semua orang panik, 1–2 kali per video, bukan sepanjang video. Di bagian non-komedi tetap pakai aturan akting §11 dan wajah §13.3.

## 16. Grafis Format G dan caption gaya kanal besar (riset batch 9, 22 Des 2026)

- Cahaya: dunia terang dan hangat; momen hidup penting (kelahiran, pulang) pakai amber hangat + depth of field (latar kabur); perjalanan pakai senja kuning-oranye dengan siluet kota.
- Sudut: kamera tinggi menukik untuk bayi/benda kecil di tengah ruang; low angle untuk makhluk raksasa; wide shot tokoh di punggung makhluk menuju cakrawala.
- Skala makhluk 5–20× tinggi tokoh; makhluk low-poly bersaturasi tinggi (merah, hijau) di dunia blocky.
- Kamera selalu bergerak (push-in/drift) di setiap shot; angka terukur ada di §17.2. Shot Format G: median ±1,4 dtk (§17.1, menggantikan perkiraan kasar "1–3 dtk"); patokan §5 0,9–1,6 dtk tetap untuk Format E/F.
- Caption alternatif (teramati di Gneef dan Rilo): satu kata putih tebal, garis hitam tipis + bayangan lembut, tengah horizontal di **62–74% tinggi layar** (diukur 23 Des di 9 video: Gneef 68%, Rilo 63%, Peter 62%, ToasterRants 73%; angka lama "±55–60%" dari 3 frame kasar, salah), x-height 2,2–2,7% tinggi frame (§18.1). Gaya kita (Montserrat 900, 120 px, kata kunci kuning `#FFD400`, posisi 66%) tetap default; uji A/B gaya kecil ini di 2–3 video Format G sebelum mengganti. Uji ini digabung dengan opsi caption W10 di §17.4.
- Narasi: tetap aturan §11–15. Suara narator asli "In this town" tidak pernah dikonfirmasi (bukan pasti "Adam"); musik/suara latar ±15% di bawah narasi cocok dengan aturan musik pelan kita (§12.3).

## 17. Kamera, potongan, grade, caption gaya kanal top (batch 10, 23 Des 2026)

Sumber: W10 (skill terbuka yang mengukur 20 Short "In this town" 18–36 jt frame per frame, 1.448 shot), W11 (skill rblx-animates, 4–6 Short 16–34 jt), W12 (gaya pegas Potemer), W17 (YouTube Help). Detail dan URL: `riset/continuous/2026-12-23-batch10-gneef-48-format-g-v2.md`, `riset/continuous/audit-2026-12-22/cara-produksi-web.md`.
**Kekuatan bukti:** video yang diukur W10/W11 disamarkan, jadi angka ini belum bisa dicek per kanal dan belum kita ukur sendiri. Pakai sebagai target QC dan bahan uji A/B. Kalau bentrok dengan default kita, baris "Konflik" menyebut mana yang dipakai. Aturan 4K60 tidak berubah: W10 menyuruh render 1080p, padahal semua 17 video referensinya sendiri 2160×3840 @60 fps.

### 17.1 Potongan dan transisi
- Shot median **1,4 dtk** (p10 0,65 · p25 0,97 · p75 1,88 · p90 2,4), ±40 cut per menit; dua video referensi lebih cepat (median 0,8–0,88 dtk). Cut di kata narasi (sama dengan §12.1), hard cut.
- Belokan besar (twist, pembalikan): **flash putih (opsional; 0/4 video terukur memakainya, lihat §20)** (naik 2–3 frame, tahan 0,2 dtk). **Tidak pernah fade hitam**, tanpa dissolve. Wipe di dalam dunia (pintu, tubuh lewat lensa) boleh untuk menyembunyikan cut.
- Hook: **frame 0 sudah di tengah whip dengan roll −14…−32°**, kabur, mapan dalam 3–5 frame; caption muncul di frame 0 (terukur di 6/9 video kanal top, jadi target, §18.2); hard cut pertama di 1,5–2,0 dtk (cocok dengan aturan "maksimal satu cut dalam 1,5 dtk pertama").
- Dilarang di W10: shot diam, ease Bezier, DOF kuat, slow-mo/speed ramp/freeze, dissolve, emoji, overlay UI.
- Konflik: §16 menulis "shot berganti tiap 1–3 dtk" untuk Format G (diamati dari 3 frame per video, kasar). **Default Format G sekarang: median ±1,4 dtk dengan p25–p75 0,97–1,88 dtk**, satu kalimat per shot (8,6 kata ≈ 1,9 dtk; kalimat panjang dipecah jadi 2 shot). Format E/F tetap §5 (0,9–1,6 dtk).

### 17.2 Kamera
| Ukuran (W10) | Nilai |
|---|---|
| Shot diam | 0% |
| Push-in / pull-out | 80% / 12% shot |
| Besar push | median +16,6% per shot (p25 10,6 · p75 24,9), 12,7% per dtk |
| Rumus dolly | `jarak_akhir = jarak_awal / (1 + push)` (3 m → 2,57 m dalam 1,4 dtk); FOV ikut menyempit 2–4° |
| Interpolasi | linear tanpa easing, kecuali crash push (cepat lalu mapan) |
| Crash push | 11% dari push, +40% s.d. +290%, di wajah kaget/prop kunci, sering bersamaan dengan ganti wajah |
| Roll | ≥ 2° di 37% shot, median 4,6°, 3,3°/dtk, arah acak |
| Tilt / pan / whip | 36% (64% ke atas) / 29% / 8,6% |
| Shake | hanya benturan/aksi/klimaks, ±15–25% shot, ±0,5% lebar frame, 0,2–0,5 dtk; handheld 0,2–0,3° di shot tenang |
| Ukuran shot | MS 25%, WS 15%, CU 10%, insert 10%, FS 9%, MCU 8%, ECU 3%, EWS 2% |
| Sudut / tinggi | mata 58%, low 17%, high 11% / mata 36%, pinggang 19%, dada 16%, tinggi 12% |
| Lensa | normal 77%, wide 21%; FOV vertikal default 70°, wide 80–90°, wajah 45–55° |
| DOF | tidak ada di 82% shot, ringan 15% |
| Pejalan kaki | kamera di depan setinggi lutut/pinggang, mundur ±70% kecepatan pejalan |

Konflik dengan default kita:
- **Kecepatan push**: QUALITY_SETTINGS "5–15% jarak per detik" cocok dengan 12,7%/dtk. Tambahan: target per shot +10–25% (median +16,6%).
- **Easing**: W10 linear vs QUALITY_SETTINGS "kamera menyusul target lewat pegas 1,5–2,5 Hz" vs W12 Potemer ease-out eksponensial 0,85/frame. **Default: pegas tetap untuk kamera yang mengikuti tokoh bergerak; push-in/pull-out pada subjek yang diam memakai linear (W10).** Ease-out W12 hanya untuk gaya pegas/komedi Potemer.
- **"Push-in pelan terasa mati" (§13.1, C27)**: tidak bertentangan dengan W10 kalau push-in linear digabung roll/tilt acak dan cut ±1,4 dtk; yang mati adalah push lambat panjang tanpa variasi.
- **FOV**: default kita normal 55°, close-up 38° (QUALITY `CAMERA`). W10 70° / wajah 45–55°. **Default tetap 55°/38°**; uji A/B 70° di 2–3 video Format G.
- **DOF**: W10 tanpa DOF di 82% shot; look `hangat` kita DOF hanya close-up, `malam` DOF di semua shot, §4 dan §16 memakai DOF di momen penting. **Default tetap LOOKS kita**; uji A/B Format G dengan DOF hanya di close-up dan momen kunci (≤ ±20% shot).
- **Shake/handheld**: QUALITY 0,3–0,8° (horor 1,5–3°) vs W10 0,2–0,3°. Default tetap QUALITY; jangan di bawah 0,2°.

### 17.3 Cahaya, grade, render
- **Matahari dari belakang kamera ke wajah** (W10: tes pertama dengan matahari di belakang rumah membuat wajah gelap dan gambar abu-abu dingin). Tidak bentrok; menguatkan §10.2 dan §13.3 (wajah selalu kena key).
- Jalur Blender: **AgX** (eksterior "Medium High Contrast", interior "Punchy"), bloom fog-glow compositor **threshold 0,85**, kabut tipis. Jalur Three.js kita tetap ACES exposure 0,82 dan bloom threshold 0,9–0,93 (§4, QUALITY `LOOKS`). Konflik hanya beda mesin, bukan beda arah: **default per mesin**.
- Target grade json W10 (skala 0–1 dari json; cara hitungnya tidak dijelaskan, jadi pakai untuk membandingkan frame kita, bukan untuk menyalin):

| | porsi layar | luma | kontras | saturasi | black | white | lain |
|---|---|---|---|---|---|---|---|
| Siang | 66% | 0,42 | 0,225 | 0,54 | 0,038 | 0,855 | highlight hangat +0,163 |
| Malam | 34% | 0,19 | 0,156 | 0,69 | — | 0,62 | hue 234° |
| Vignette | | | | | | | 0,91 |

- W11: key hangat dari sisi kamera + rim dingin dari belakang + fill rendah; bloom → saturasi/kontras → split-tone (bayangan dingin, highlight hangat); saturasi ≤ 1,25 agar kulit tidak hijau/ungu; 6–10 prop berbeda per lokasi.
- Profil render Blender W10 yang terbukti cepat: Cycles 16 sampel, adaptive threshold 0,045, denoise GPU (OptiX/OIDN) RGB + albedo + normal, bounces 6/3/2, motion blur vektor di compositor, persistent data, texture limit 2048. Untuk kita tetap output 4K60.

### 17.4 Caption
- **Opsi W10**: 1 kata, huruf kecil sesuai ucapan, **Open Sans ExtraBold** (alternatif Nunito Black / Montserrat ExtraBold), **putih #FFFFFF tanpa kata kunci berwarna**, outline 6–8 px pada lebar 1080 (±12–16 px pada 2160), bayangan gelap lembut 6–10 px ke bawah, x-height 2,6% tinggi frame (ascender→baseline 3,5%), baseline 69,5%, **tengah 68% dari atas**, tanpa animasi.
- **Default kita tetap**: Montserrat 900, 120 px, putih dengan kata kunci kuning `#FFD400`, posisi 66%, pop (QUALITY "Teks Remotion", §6). Alasan: W10 tidak bisa dicek per kanal; W11 dan blog alat justru memakai kuning/putih atau kata punch kuning; posisi 68% hampir sama dengan 66% kita.
- **Uji A/B**: satu uji di 2–3 video Format G yang memakai **alternatif terukur §18.1** (putih polos lowercase, x-height ±2,5%, tengah 68%; menggabungkan opsi §16 yang sudah dikoreksi dan opsi W10) melawan default. Ganti default hanya kalau retensi/views menang jelas di ketiga platform.

### 17.5 Musik, SFX, mix
- **Aturan klaim (W17)**: Short > 1 menit dengan klaim hak cipta aktif apa pun diblokir global. Format G dan semua cerita > 60 dtk hanya memakai musik/SFX bebas klaim; lagu tren ditambahkan di TikTok/Reels saat upload (PLAYBOOK §15.6).
- W11: SFX whoosh/pop di **setiap cut dan setiap ganti wajah**, hit di setiap benturan (cocok dengan §11.3). SFX dari ElevenLabs atau disintesis; klip meme bajakan dilarang.
- Mix W11: bed ±7 dB di bawah suara, dip 8 dB di tiap hit, true peak ≤ −1,5 dB, −14 LUFS. Konflik: §12.3 ±12 dB dengan ducking; QUALITY/NARASI 21 dB; W15 18–22 dB. **Default tetap §12.3 (±12 dB + ducking)**; master −14 LUFS dan TP ≤ −1,5 dB sama di semua sumber.
- Trek "Numbers" (TEMPOREX) adalah bed bawaan di beberapa alur terbuka (W11, W13). Arah beat ritmisnya tetap boleh (§7), tetapi trek itu sendiri sudah dipakai banyak kanal; pilih trek bebas klaim yang belum umum (PLAYBOOK §12.1).

### 17.6 Wajah dan aset (jalur Blender)
- Wajah decal diganti tiap 1–2 shot dan di kata kunci, tanpa lip-sync (W10). Cocok dengan 26 decal Arka dan aturan QUALITY "ganti per shot"; ganti wajah 1 frame sebelum badan bereaksi (W12).
- Aset gratis yang dipakai alur-alur ini: SoftGB Starter Rigs + "Roblox HD Faces", Quaternius Universal Animation Library 1+2, KayKit, ambientCG 2K, HDRI Poly Haven (`kloofendal_48d_partly_cloudy_puresky` siang, `kloppenheim_02` malam), Mixamo opsional; model Sketchfab CC-BY dengan kredit di deskripsi. Arka tetap model kita sendiri (`MASCOT.md`).
- W10 "R6 saja" vs W13 Blocky R15: tokoh pendukung kita tetap proporsi R6 (§2).

## 18. Grafis terukur dari 9 video (6 + 3 kanal tambahan, 23 Des 2026)

Sumber: studi frame kita sendiri, 8 frame per video (0%, 1 dtk, 2 dtk, ±26/50/61/74/95%) dari 6 Short di browser cloud: Gneef "Sorry ⚡️" (21 jt) dan "Old Souls 🪐" (19 jt), Rilo "Desert World 🏜️" (4,3 jt), SensBlox "The Ocean Pulls Back 🌊" (38 jt), Blocko "Slowpoke 🐢" (40 jt), VoidCast "You Can Only Say Sorry 10 Times 🙏" (17 jt). Detail per frame dan tabel lintas kanal: `riset/continuous/audit-2026-12-22/studi-grafis-6-video.md`.
**Tambahan 3 kanal (23 Des, 6–7 frame per video di 0/10/20/30/50/70/90%):** Peter "Upgrading to ELEMENTAL Iron Man 🦸‍♂️⚡️" (18 jt), ToasterRants "The Five Second Rule is Real 🤯" (12 jt), cannonanimates "The Boy Who Could Borrow People's Talent" (15 jt, 0:55). Detail: `riset/continuous/audit-2026-12-22/cek-judul-arka-dan-grafis-3-kanal.md` bagian B–C. Panjang shot 3 video ini **tidak diukur**; posisi ±1% tinggi frame; render dan font tafsiran visual.
**Kekuatan bukti:** ukuran diambil dari screenshot pemutar (±1% tinggi frame), font hanya ditebak dari bentuk huruf, "Blender vs Roblox Studio" adalah tafsiran dari tampilan, animasi caption dan panjang shot tidak diukur. Tekstur, shader, dan detail close-up belum dipelajari (studi close-up sedang berjalan). Ini bukti pertama yang kita ukur sendiri, jadi angka di sini mengoreksi perkiraan §16 dan menguatkan W10 (§17).

### 18.1 Caption terukur
| | Gneef ×2 | Rilo | SensBlox | Blocko | VoidCast |
|---|---|---|---|---|---|
| Kata per caption | 1 | 1 | 1 | 1 | 1 |
| Huruf | kecil (+awal kalimat, "I'm") | kecil (+awal kalimat) | kecil | kecil | **Title Case** |
| Warna | putih polos | putih polos | putih polos | putih polos | putih + **merah** `±#FF2A1A` di kata aturan/angka/emosi |
| Font (tebakan) | sans humanis tebal (≈ Open Sans ExtraBold) | sama | geometris bulat (≈ Montserrat ExtraBold) | geometris bulat | geometris bulat (≈ Montserrat ExtraBold/Poppins Bold) |
| Garis hitam | tipis ±0,5% lebar | tipis | sedang ±0,6% | sedang | **tebal ±1%** |
| Bayangan | lembut kanan-bawah | lembut | **keras 3D** | lembut | **keras 3D** |
| x-height (tinggi frame) | 2,7% | 2,2% | 2,3% | 2,3% | 2,5% |
| Tengah caption (dari atas) | **68%** | **63%** | **69%** | **70%** | **67%** |
| Baseline | 69,5% | 64,7% | 70,6% | 71,6% | 68,6% |
| Caption di frame 0 | Sorry ya, Old Souls tidak (muncul ±0:01) | tidak (fade putih) | ya | ya | ya (frame utuh pertama) |

| 3 kanal tambahan | Peter (18 jt) | ToasterRants (12 jt) | cannonanimates (15 jt) |
|---|---|---|---|
| Kata per caption | 1 | 1 | **frasa 3–7 kata, 1–2 baris** |
| Huruf | kecil | Kapital awal kata pertama, lalu kecil | **KAPITAL semua** |
| Warna | putih polos | **kuning ±#FFE94A** + garis hitam tebal | putih + **merah** untuk 1 kata penekanan |
| Font (tebakan) | sans bulat tebal (≈ Montserrat/Gotham Rounded ExtraBold) | bulat sangat tebal (≈ Fredoka/Lilita One) | sans tebal (≈ Montserrat Bold/ExtraBold) |
| x-height (tinggi frame) | **±1,4–1,6%** | ±2,4% (cap ±3,1%) | cap ±2% |
| Tengah caption (dari atas) | **±62%** | **±73%** | **±73–74%** |
| Caption di frame 0 | ya | ya | tidak (whip dulu) |

- **8/9 satu kata per caption** (pengecualian: cannonanimates, frasa kapital 3–7 kata; default satu kata tetap). Pusat di sepertiga bawah **62–74%** (9 video, median ±68%); **0/9 teks hook di atas**.
- Warna: putih polos 6/9. **Kuning penuh 1/9: ToasterRants (12 jt) seluruh caption kuning + garis hitam tebal**, jadi default kuning kita (`#FFD400`) sekarang punya bukti terukur, bukan hanya selera. **Merah penekanan 2/9** (VoidCast untuk kata aturan/angka/emosi, cannonanimates untuk satu kata), selalu satu warna, bukan warna benda. Huruf kecil 7/9 (Toaster: hanya kata pertama kapital awal).
- Ukuran nyata **lebih kecil dari default kita**: x-height 2,2–2,7% di 6 video pertama, Peter bahkan ±1,4–1,6% (18 jt); kita ±3,2%, terbesar dari semua. Kandidat A/B: x-height 2,4%. Pada 2160×3840: x-height 84–104 px, setara font-size ±170–200 px Montserrat ExtraBold (85–100 px di 1080×1920). Garis 0,5–1% lebar = 11–22 px di 2160.
- **Default kita tetap** (QUALITY_SETTINGS "Teks Remotion": Montserrat 900, putih + kata kunci kuning `#FFD400`, 66%, pop) sampai uji A/B §17.4. Posisi 66% kita sudah di dalam rentang terukur.
- **Alternatif terukur untuk A/B** (menggantikan opsi §16 "55–60%"): Montserrat ExtraBold 800 (atau Open Sans ExtraBold), 180 px di 2160×3840 (90 px di 1080), putih `#FFFFFF`, stroke 14 px hitam (7 px di 1080), bayangan lembut `0 6px 10px rgba(0,0,0,.5)` atau keras `4px 6px 0 rgba(0,0,0,.6)`, tengah 68%, huruf kecil kecuali awal kalimat dan "I". Varian warna opsional: kata aturan/angka merah `#FF2A1A` (VoidCast) atau kuning `#FFD400` (kita). Posisi uji boleh di mana saja dalam 62–74%.

### 18.2 Frame 0
- **Whip miring dengan roll 15–30° dan motion blur penuh: 4/6** (Sorry −25°, Old Souls +30°, SensBlox +20°, Blocko +15°), mapan dalam ±1 dtk. VoidCast memakai gerak vertikal cepat ke rumah + bola melayang ke jendela. Rilo (views terendah dari 6, korelasi saja) membuka dengan **fade dari putih ±1 dtk**.
- Objek di frame 0 = objek inti cerita: papan aturan "NEVER SAY SORRY" (Gneef), alat kekuatan menyala (Blocko), kerumunan menatap laut yang akan surut (SensBlox), bola yang akan memecah jendela (VoidCast). Dalam 1 dtk dunia + aturan sudah terlihat.
- 3 kanal tambahan: Peter tanpa whip (tampak statis/berjalan pelan), ToasterRants kamera rendah setinggi lantai dengan motion blur kuat, cannonanimates **whip pan horizontal** dengan motion blur bertingkat. Total: **kamera bergerak di frame 0 8/9**, **caption di frame 0 6/9** (tidak: Old Souls, Rilo, cannonanimates).
- Default kita tetap §17.1 (whip, roll −14…−32°, caption di frame 0). Caption di frame 0 terlihat di 6/9, jadi target, bukan syarat mutlak. Fade putih di frame 0 tidak dilarang §17.1 (yang dilarang fade hitam), tetapi tidak dipakai sebagai default.

### 18.3 Render, cahaya, grade per kanal
| Kanal | Render (tafsiran) | Cahaya | Grade | DOF |
|---|---|---|---|---|
| Gneef | Blender: kain rajut/flanel dengan normal map, serat kayu, janggut tekstur, GI lembut, motion blur kamera | siang hangat interior (key jendela samping, bounce oranye-krem); Old Souls amber + **merah jenuh di klimaks** | hangat, saturasi sedang-tinggi, hitam sedikit terangkat | ringan |
| Rilo | Roblox Studio (Future) atau Eevee sederhana, langit gradien dicat, sedikit grain | **senja di hampir semua frame**, matahari bulat besar di layar, rim hangat, kabut tipis | hangat, **kontras rendah, hitam terangkat** (pastel), split-tone oranye/teal | ya di WS kota |
| SensBlox | Blender **fotoreal**: langit HDRI foto, air/ombak, pasir basah PBR, interior kayu GI + sinar matahari keras | senja → siang berawan → sinar jendela keras | natural, saturasi sedang, putih awan tidak clip | close-up saja |
| Blocko | tampilan game Roblox: plastik datar, warna jenuh, glow emissive di alat kekuatan | siang keras, **langit biru sangat pekat** | saturasi tinggi kartun, warna primer | tidak |
| VoidCast | Roblox Studio: pinus low-poly, air terrain, shading datar | siang netral, tint lavender | netral, saturasi sedang-tinggi | tidak |
| Peter | Roblox Studio (material bawaan bata/marmer/slate, Future lighting, bloom matahari) | siang keras, langit biru pekat, matahari putih besar dengan bloom | jenuh, kontras sedang | tidak terlihat |
| ToasterRants | Blender (tafsiran: tepi membulat, AO lembut, GI hangat, jahitan kain, instancing ribuan prop) | interior hangat merata | hangat-krem, kontras rendah, saturasi kartun | tidak terlihat |
| cannonanimates | Roblox Studio + aset UGC realistis + sisipan grafis 2D/3D stok | siang netral; lampu sorot magenta volumetrik di panggung | netral-hangat, saturasi sedang | tidak menonjol |

- Tokoh 9/9: R6 blocky dengan **decal wajah ekspresif yang diganti per emosi** (meme/anime, atau decal Roblox asli di Blocko); rambut low-poly beruas.
- **Render sederhana pun 17–40 jt** (VoidCast, Blocko; Peter 18 jt dan cannonanimates 15 jt juga Roblox Studio: 5/9 bukan Blender). Cerita + caption + kamera bergerak lebih menentukan daripada realisme material; jangan menunda video demi detail. Arah realisme kita (§10, QUALITY `LOOKS`) tetap, tapi bukan alasan menunda unggah.
- DOF jarang (2/6 tanpa DOF sama sekali, sisanya ringan atau hanya close-up/WS): cocok dengan uji A/B §17.2 (DOF ≤ ±20% shot).

### 18.4 Perangkat visual yang terbukti (teknik, bukan aset)
1. **Penghitung di dalam dunia**: angka sisa dicetak di lengan baju (VoidCast "10" → "0"). Untuk cerita "hanya bisa X kali", ganti overlay UI dengan angka di baju/tubuh/prop.
2. **Stiker 2D kecil di dekat kepala** selama 1 shot (Gneef): garis kaget merah, "Zz", uap napas putih, air mata biru, petir putih. Gaya manga datar yang menempel ke kepala tokoh.
3. **Satu warna identitas tetap lintas umur** (Gneef Old Souls: rambut oranye bayi → anak → dewasa, janggut ditambah). Untuk cerita lompatan waktu, satu warna rambut/aksesori tidak berubah. Arka: rambut navy+teal dan jepit "//" tetap.
4. **Key merah jenuh untuk klimaks/bahaya** (Gneef Old Souls), sesudah amber hangat untuk hidup normal. Melengkapi §16 (amber + senja).
5. **Matahari bulat besar di frame untuk cerita dunia** (Rilo senja di hampir semua frame, SensBlox pembuka senja): sinyal "dunia satu unsur" Format G (PLAYBOOK §15.3).
6. **Lensa lebar 80–90° low angle untuk lari/aksi** (Blocko) dan benda raksasa (tsunami, tiang kapal SensBlox). Default FOV tetap QUALITY `CAMERA` 55°/38°; 80–90° khusus shot lari/aksi low angle (sama dengan baris lensa W10 §17.2).
7. **Top-down/high angle untuk tokoh kecil, bayi, korban** (6/6 kanal).
8. **Teks di dalam dunia** (papan aturan, buku panduan, label boks bayi, toko "GROCER"): aturan dibaca di set, sama dengan §5 dan §11.5.
9. **Langit HDRI foto + tokoh blocky polos** (SensBlox 38 jt): kontras dunia fotoreal vs tokoh "blank". HDRI Poly Haven di §17.6 cukup.

Aturan overlay (dari 3 kanal tambahan): overlay di layar **boleh bila melayani cerita** (penghitung aturan, sudut pandang tokoh, penjelas satu konsep), bukan UI dekor permanen, misi, atau teks hook. 2/3 video tambahan memakainya; 6 video pertama tidak.
10. **Penghitung aturan sebagai billboard di atas kepala** (ToasterRants: pil timer kuning berangka desimal "2.4", abu-abu "5.0" saat diam, gaya sama dengan caption). Alternatif angka di baju (butir 1). Pakai untuk cerita hitungan/batas waktu.
11. **Overlay diegetik sudut pandang** (Peter: HUD helm dengan braket sudut + status "PWR 12%") **hanya selama shot POV**, lalu hilang.
12. **Makeover progresif** (Peter: kostum/zirah dengan tekstur baru tiap beat: tanah → api → galaksi) sebagai tangga visual yang membuat penonton menunggu tampilan berikutnya. Cocok untuk cerita "naik level"/kekuatan bertahap.
13. **Klimaks "lautan benda inti"** (ToasterRants: ribuan irisan roti, tokoh terbenam): instancing benda inti cerita sampai memenuhi frame = versi spektakuler "dunia satu unsur" (PLAYBOOK §15.3). Three.js `InstancedMesh` / Blender geometry nodes.
14. **Logo/merek kanal di baju maskot** (ToasterRants: hoodie "Toasted." pada maskot kepala roti di setiap frame). **Catatan saja**: menaruh "//" atau tulisan di jaket Arka mengubah desain maskot, jadi butuh keputusan pemilik lewat MASCOT.md; jangan diterapkan tanpa itu.
- **Jaga motif "//" Arka beda dari HUD**: Peter memakai "//" sebagai pemisah teks monospace di HUD ("MARK 0 // SYSTEMS ONLINE // PWR 12%"). Bukan bentrok identitas, tetapi jangan tampilkan "//" Arka dalam gaya HUD monospace (font mono, braket sudut, status teknis); tetap sebagai jepit/coretan buku saku.

### 18.5 Rasio 3:4 (catatan, hanya uji)
- 2/6 video viral memakai **3:4, bukan 9:16** (SensBlox 38 jt, VoidCast 17 jt; kotak pemutar 523×697 vs 392×697). Di aplikasi Shorts tampil dengan pita hitam atau di-zoom, tetap viral.
- **Jangan ubah default**: master tetap 9:16 2160×3840 @60 fps (QUALITY_SETTINGS). 3:4 hanya boleh sebagai uji terpisah (1–2 video, dibandingkan dengan video 9:16 sejenis) dan hanya kalau caption dan wajah tetap aman bila platform memotong/zoom ke 9:16. Asal 3:4 di dua kanal itu tidak diketahui (mungkin dari format lain/kompilasi).

### 18.6 Konflik yang diselesaikan
- **§6 "Hook ditaruh di bagian atas ('IN THIS WORLD...') selama 3 detik pertama"**: **0/9** video memakai teks hook di atas. Sekarang **opsional, hanya untuk A/B**, bukan wajib. Hook default = gambar frame 0 + caption kata pertama + kalimat 1 narasi.
- **§6 font Archivo Black 76 pt**: sudah diganti QUALITY_SETTINGS "Teks Remotion" (Montserrat 900). Satu sumber: QUALITY_SETTINGS.
- **§16 caption alternatif "±55–60% tinggi layar, ±3%"**: perkiraan dari 3 frame, salah. Terukur **62–74%** di 9 video (Gneef 68%, Rilo 63%, Peter 62%, ToasterRants 73%, cannonanimates 73–74%), x-height 1,4–2,7%. §16 sudah dikoreksi.
- **§17.1 "caption muncul di frame 0"**: 6/9, jadi target, bukan syarat mutlak (Old Souls 19 jt dan cannonanimates 15 jt tanpa caption di frame 0).
- **§15 mission text di atas layar**: tidak terlihat di 0/9. Tetap opsi untuk format asalnya (VL2, cerita misi), bukan default Format G. Overlay yang melayani cerita (billboard penghitung, HUD POV, satu sisipan penjelas) boleh, lihat §18.4 butir 10–11.
- **QUALITY master 9:16**: tetap; 3:4 hanya catatan uji (§18.5).
- **"Kata kunci = warna benda" (§6, PLAYBOOK §8.10)** vs VoidCast/cannonanimates satu warna merah untuk kata penekanan: tidak bentrok, dua cara sama-sama ada; default tetap kuning kita sampai A/B (kuning penuh terlihat di ToasterRants 12 jt).

## 19. Shader, tekstur, detail dari 34 frame close-up (23 Des 2026)

Sumber: `riset/continuous/audit-2026-12-22/studi-shader-tekstur-6-video.md` (Gneef Sorry + Old Souls, SensBlox Ocean, Blocko Slowpoke, VoidCast Sorry×10, Rilo Desert; jendela 1920×992 mode theater, region diperbesar 1,5–3×). Semua nilai material = tafsiran visual dari stream terkompresi; cek dengan render sampel 4 dtk berdampingan dengan frame referensi sebelum dipakai di video.

### 19.1 Yang sama di 6/6 video (wajib)
1. Tokoh blocky + decal wajah ekspresif (≥5 ekspresi per video di kanal top).
2. DOF dan motion blur sebagai "sinematik murah", DOF hanya close-up/insert/foreground; wide shot tajam.
3. Satu sumber cahaya utama yang jelas per shot.
4. Emisi + bloom hanya pada benda penting (jam, lentera, layar).
5. Teks di dalam dunia (papan, angka di baju).
- Realisme material **bukan syarat viral**: Blocko dan VoidCast (Roblox Studio Future, plastik polos) setara like dengan Gneef. Realisme = nilai tambah kita (pembeda), bukan pengganti cerita.

### 19.2 Pembeda kanal "premium" (Gneef, SensBlox), target kita
- GI hangat: dinding interior siang terang (albedo 0,6–0,7) + diffuse bounce ≥4. Uji render 23 Des (`riset/continuous/uji-cr/uji-material-b11/`): dinding **di belakang** tokoh hanya menaikkan kehangatan kulit 0,5%. Kehangatan datang dari cahaya: taruh permukaan terang hangat di **samping/depan** tokoh (bounce card, meja kayu, dinding samping), matahari lebih hangat (±4500–5000 K), langit kurang biru.
- Kain bertekstur dengan normal map (rajut, flanel, rib, quilt); kulit dan baju tokoh **bersih tanpa noise**, wear/noise hanya di lingkungan.
- AO halus, langit HDRI foto (SensBlox), kepadatan prop 10–15 per frame (Gneef) sampai puluhan (SensBlox: kerikil, teritip, lumut, karat).
- Satu warna kunci per lokasi (Old Souls: oranye, biru, merah). Kilas balik = sepia + vignette tebal (Rilo). Bloom besar (threshold 0,7) hanya adegan mimpi/surga.

### 19.3 Resep material (Blender Principled BSDF → GLB → Three.js)
| Bahan | Roughness | Lain | Three.js `MeshPhysicalMaterial` |
|---|---|---|---|
| Kulit plastik | **0,50** (0,45–0,6) | Specular IOR level 0,4, tanpa coat | `roughness .5, specularIntensity .4` |
| Rambut mesh | 0,38 | Coat 0,25, Sheen 0,2, Anisotropic 0,6 | `clearcoat .25, sheen .2, anisotropy .6` |
| Decal wajah | 0,6 | alpha di atas kulit, **Specular IOR level 0** (uji render: specular bawaan 0,5 memberi bercak abu-abu di mata/mulut) | `alphaTest .5, polygonOffset -1, specularIntensity 0` |
| Rajut | 0,9 | Sheen 0,3 (rough 0,5) dengan **sheen tint = warna kain** (tint putih membuat sweater abu-abu, uji render R/B 1,39→1,31), normal 0,8–1,0, tiling 4–6× | `sheen .3, sheenColor = warna kain, sheenRoughness .5, normalScale .8` |
| Flanel/denim | 0,85 | Sheen 0,15, normal 0,4 | `sheen .15, normalScale .4` |
| Batu/tebing | 0,85–0,95 | normal 1,0; displacement **dipanggang ke normal map** sebelum ekspor | `roughness .9, aoMapIntensity 1` |
| Batu basah | 0,25–0,35 | Coat 0,3 (rough 0,1) | `clearcoat .3, clearcoatRoughness .1` |
| Kayu varnish | 0,45–0,55 | Coat 0,2 | `clearcoat .2` |
| Logam | 0,35–0,45, metallic 1 | | `metalness 1, roughness .4` |
| Air | 0,02–0,08 | Transmission 1, IOR 1,333, buih = mask rough 0,9 | `transmission 1, ior 1.333, thickness 1.5` |
| Kaca | 0,0–0,05 | Transmission 1, IOR 1,45 | `transmission 1, ior 1.45` |
| Emisi | — | Strength 5–20 (Cycles) / 2–6 (Eevee) | `emissiveIntensity 2.5` + bloom threshold 0,9 |
- Subsurface dan displacement tidak ikut glTF: ganti SSS dengan emisi hangat kecil (`#ff8866`, 0,03) atau abaikan.

### 19.4 Dunia dan render
- HDRI Poly Haven strength 0,8–1,2 siang, 0,1–0,3 malam + Sun 3–5 dengan sudut 0,5–1°.
- Cycles master: 64–128 sampel + OIDN, bounce 8/4/4 untuk close-up kain; wide shot boleh 16–32 sampel (§17.3). Waktu render 4K60 dengan 64 sampel **belum diuji**; uji di sampel 4 dtk dulu.
- Eevee Next cadangan: raytracing screen-trace 1/2, Fast GI, AO 0,3–0,5 m.
- Bloom: Glare Fog Glow threshold 0,85–1,0; DOF f/2,8–4 close-up, f/1,4–2 hanya momen ajaib; vignette 0,2–0,35, grain 0,02–0,04.
- Three.js: `scene.environment` = PMREM(HDRI) envMapIntensity 0,8–1,0 siang; GTAOPass radius 0,5; UnrealBloom strength 0,3–0,6, threshold 0,9; BokehPass hanya close-up.

### 19.4b Hasil uji render (23 Des 2026, Blender 5.3.1 Cycles CPU, 4 CPU)
- Kulit 0,50 vs 0,35: di sudut kamera normal hampir sama; di sudut pantul terburuk kontras highlight 0,051→0,019 (2,7× lebih matte). Rambut 0,38 + coat menghilangkan garis kilap tajam di bevel.
- Rajut normal 0,9: detail 24% lebih dalam dari aturan lama. 16 spp + OIDN hampir identik dengan 64 spp di kain (tidak lebih bernoise).
- Waktu: 1080×1920 64 spp = 75 dtk/frame; 16 spp = 20 dtk; 4K 64 spp = 295 dtk/frame → video 60 dtk 4K60 ±295 jam di mesin cloud 4 CPU (adegan uji sederhana; adegan nyata lebih lama). 4K60 tetap wajib; yang bisa diturunkan hanya sampel (16–32 spp + OIDN, terbukti cukup) atau render di GPU/PC.

### 19.5 Konflik dengan aturan lama (diputuskan)
| Aturan lama | Keputusan |
|---|---|
| QUALITY `PLASTIK roughness 0.35` untuk kulit+rambut+sepatu | Dipisah: kulit 0,5, rambut 0,38, plastik keras/sepatu 0,35 (lihat QUALITY_SETTINGS batch 11). |
| §10.1 lapis 3 noise warna/roughness di setiap permukaan | Kecuali kulit, decal, rambut tokoh (noise ≤ ±3%); set tetap pakai noise. |
| §4 dan look `malam`: DOF di semua shot | DOF hanya close-up + momen ajaib (sejalan §17.2). |
| §10.3 lantai mengkilap default | Lantai interior default roughness 0,5; kilap hanya bila cerita butuh (malam basah, koridor). |
| §10.2 albedo dinding 0,35 | Hanya adegan malam satu lampu; interior siang 0,6–0,7. |
| §17.3 Cycles 16 sampel bounce 6/3/2 | Wide shot tetap; close-up kain 64 sampel, bounce 8/4/4 (uji waktu dulu). |

## 20. Panjang shot, gerak kamera, animasi caption terukur (23 Des 2026)

Sumber: `riset/continuous/audit-2026-12-22/ukur-shot-caption-4-video.md` + log mentah `shot/` (Gneef Sorry, Blocko Slowpoke, SensBlox Ocean, VoidCast Sorry×10; 360p, 0,5× (0,25× di detik awal Gneef), satu frame tiap 0,13–0,35 dtk video; 30 dtk awal + jendela twist 6–8 dtk; 96 shot). Batas tepi shot ±0,2 dtk; potongan atau pop < 0,23 dtk bisa terlewat. 3 video tambahan §18 (Peter, ToasterRants, cannonanimates) **tidak** diukur panjang shotnya: angka shot di bawah tetap n = 4.

| | Gneef Sorry | Blocko Slowpoke | SensBlox Ocean | VoidCast Sorry×10 |
|---|---|---|---|---|
| Shot di 30 dtk awal | 29 | 24 | 18 | 25 |
| Median shot (rentang) | 1,00 (0,50–1,75) | 1,18 (0,70–2,05) | 1,68 (0,35–3,40) | 1,10 (0,50–2,00) |
| Median shot di jendela twist | 0,8 | ±0,6 | ±0,5 | ±0,75 |
| Shot dengan kamera bergerak | 72% | 67% | 94% | 60% |

Tambahan 5 video (`riset/continuous/audit-2026-12-22/ukur-shot-5-video-tambahan.md`, frame tiap ±0,40–0,45 dtk): Gneef Old Souls median 1,05 (68% bergerak), Rilo Desert World 0,85 (71%), Peter ELEMENTAL 1,10 (**11%**), ToasterRants 5-Second 0,80 (**35%**), VoidCast Sibling's Pain 0,85 (73%). **Gabungan 9 video, 208 shot: median 1,00 dtk, p25–p75 0,74–1,38, 62% shot bergerak.**

Aturan (menggantikan angka lama di §5, §13.1, §17.1, §6 bila berbeda):
1. **Shot median ±1,0 dtk** (antarkanal 0,8–1,2); separuh tengah 0,7–1,4 dtk; **±seperempat shot potongan cepat 0,3–0,6 dtk** (aksi, reaksi, insert benda, montase satu kata). Shot tokoh maks 2,0 dtk; shot ≥2 dtk hanya untuk VFX, beat hukum, drone/crane pembuka, dan satu push pelan menjelang twist. (Angka lama "median 1,1, sebagian besar 0,8–1,4" dari 4 video: hanya 51% shot gabungan masuk pita itu.)
2. **Pola twist (3/4 video):** satu push pelan 1,6–2,7 dtk → 2–3 potongan 0,3–0,65 dtk tepat di kata aksi (benturan, wajah, benda) → wide ≥0,9 dtk. Flash putih opsional.
3. **Semua potongan hard cut** (0 dissolve, 0 fade, 0 flash di 208 shot, 9/9 video; Rilo menyamarkan 2 potongan dengan wipe di dalam dunia: tirai, jubah lewat lensa, dibolehkan §17.1). Potongan jatuh di kata baru, biasanya kata pertama klausa.
4. **Kamera:** ≥60% shot bergerak (7/9 video; push-in pelan paling umum; SensBlox drone/crane). Shot diam boleh bila ada gerak besar di dalam frame (puing, kerumunan, efek). 1–2 push-in cepat per 30 dtk. **Pengecualian "komedi-UI":** Peter (11%) dan ToasterRants (35%) tetap viral dengan kamera hampir diam karena gerak ada di dalam frame (zirah terbang, api jetpack, jatuh) plus overlay cerita (stopwatch di dunia, label "FALL #6", grafis "SLAP!"). Pakai hanya untuk komedi aksi, bukan Format G gelap.
5. **Caption:** satu kata, muncul penuh di frame pertamanya, ganti tiap 0,2–0,35 dtk, tanpa animasi terlihat di 4/4; posisi 62–74% dari atas (9 video, median ±68%, §18.1). Default kita jadi ganti kata polos; pop 140 ms jadi opsi A/B. Kata bunyi (BOOM, CRASH) kapital dan ditahan ±0,9 dtk.
6. Campuran shot: MS terbanyak, lalu WS, CU, dan 1–4 insert benda per 30 dtk (±1 insert per kalimat).
7. Frame 0: kamera sudah bergerak di 4/4 (8/9 di studi frame §18.2); whip miring ±25° hanya Gneef (opsional).
8. **Pola baru:** montase pembuka satu kata per shot (Rilo: 7 potongan ±0,45 dtk); ritme "shot hukum panjang 1,1–2,35 dtk → 2–4 potongan cepat 0,4–0,5 dtk" berulang (VoidCast); insert benda jatuh tepat di kata yang menyebut benda itu (Peter "MARK 0", Gneef "BORN AT 9:41 PM").

## 21. Caption dan frame PurpleHat (riset batch 12, 23 Des 2026, pengamatan, bukan ukuran)

Dari frame halaman tonton 4 Short PurpleHat (C42–C45, 10–20 jt + flop 160 rb). Belum diukur piksel; pakai sebagai arah.
- Caption 2–3 kata per layar, sans tebal **miring**, putih dengan garis hitam tebal, **1 kata kunci kuning**, sekitar dua pertiga tinggi layar. Ini bukti tambahan untuk default kita (Montserrat 900 + kata kunci kuning, §6/§18) selain Gneef yang putih polos: dua gaya sama-sama mencapai 10–20 jt, jadi pilihan kita tidak perlu diganti; A/B miring vs tegak boleh diuji.
- Close-up wajah setinggi dada mendominasi; mata besar, seringai gigi lebar untuk momen menyeramkan; latar detail (kota, lautan awan, kamar kayu redup) dengan cahaya lembut.
- Poster/thumbnail = frame tengah cerita dengan caption tampak, bukan kartu judul. Pilih frame poster dari momen twist dengan wajah tokoh dan 1 kata kunci kuning.
- Deskripsi kosong tidak merugikan (3 hit ≥ 10 jt tanpa deskripsi).

## 1. Format cerita (hook & struktur)

**Hook utama: "In this world / In this town..."** Satu aturan aneh yang mengubah kehidupan normal.
Contoh: *"In my village, you get to die twice."*

Data dan contoh lengkap ada di `RESEARCH.md` (riset 9 video viral, 6 Desember 2026).

**Rumus hook (5 detik pertama):** aturan dunia yang mustahil, lalu **tiga contoh kilat**, lalu **"…except me"**.
Variasi seram: tambahkan **aturan peringatan** yang pasti dilanggar ("If you're awake, pretend.", "Never follow them.").

Struktur yang terbukti:
1. **Aturan dunia** di 0–3 detik pertama, diucapkan dan ditulis di layar.
2. **Kehidupan di bawah aturan itu**: tiga contoh visual cepat, sebaiknya dengan angka spesifik (11 bulu, 144 lantai, 400 orang).
3. **Narator anak 7–16 tahun** yang menyebut nama dan umurnya ("I'm Pip. I'm 10."), dengan masalah pribadi akibat aturan tersebut.
4. **Benih twist ditanam di awal**: satu detail aneh yang tampak sepele (sarung tangan, selfie yang "berkedip", orang tua yang "kerja" tiap tengah malam).
5. **Konflik / pencarian**: montase cepat. Klimaks di **malam hari**, saat aturan dilanggar.
6. **Twist di kalimat terakhir.** Pilih satu tipe:
   - narator ternyata sudah mati,
   - orang terdekat ternyata monsternya,
   - ancaman ternyata pelindung (dan ada ancaman yang lebih besar),
   - dunianya palsu,
   - narator polos tidak paham, penonton paham duluan.
7. **Cliffhanger dan "Part 2"**, plus **CTA pertanyaan** di layar penutup ("Which half would YOU keep?").

Tokoh atau kata khas yang muncul berulang di tiap episode membangun rasa serial.

Catatan durasi:
- Sweet spot **70–140 detik**. Video sampai 180 detik tetap bisa viral (Bellhollow 11,4 jt).
- Shorts / Reels pendek: minimal 60 detik. Untuk seri atau Part 2 boleh 2,5–3 menit.

**Tempo wajib (diukur dari video 11–101 juta view, lihat `DEEP_RESEARCH.md`):**
- 230–270 kata per 60 detik; 3,8–4,5 kata/detik saat bicara; suara mengisi ≥ 90% durasi.
- **Tanpa jeda dramatis "..."**. Satu-satunya hening yang boleh: tepat setelah kemenangan atau twist (musik ikut berhenti).
- Kalimat 4–10 kata. Delivery datar/deadpan; humor dari nada tenang melawan isi absurd.
- Satu kata atau suara khas yang diulang 3–4 kali sepanjang video (seperti "huss, huss, huss").
- Ending: twist kalimat terakhir, callback ke detail awal, atau **dipotong di tengah kalimat**. Jangan menutup dengan resolusi yang tuntas.

Narasi: orang pertama, kalimat pendek. Suara dari ElevenLabs model `eleven_v4`, lalu dipercepat ±1,3× (atempo) dengan pitch sedikit naik, meniru gaya tren. Tag emosi seperti `[whispering]` dan `[sad]` hanya untuk satu-dua kalimat kunci.
- Narator anak muda: **Leo** (`TLC61WvtioR7PrhxZ1RH`)
- Nenek: **Nan** (`jVMsZEw3hfmEAe9OUUtS`)

## 2. Karakter (model 3D)

Proporsi avatar Roblox klasik (R6):
- Kaki 1×2×1, torso 2×2×1, lengan 1×2×1, kepala ±1,3. Semua **rounded box** (radius 0,14–0,38), bukan kotak tajam.
- Kulit krem `#f1c39c` (bukan kuning klasik). Material agak mengilap (roughness ±0,42), seperti plastik Roblox dengan "Future lighting".
- Wajah berupa decal: mata oval hitam dengan titik putih, mulut garis. Ekspresi: smile, neutral, sad, cry, surprised, worried, closed.
- Baju bertekstur (canvas texture): hoodie dengan saku kangguru, tali, dan badge; jeans dengan jahitan oranye dan lutut pudar; cardigan; jubah dengan sabuk tali; kemeja kotak-kotak.
- Wajib ada sepatu dan sol putih. Rambut berupa beberapa rounded box (poni, sisi, belakang). Aksesori: tas, kacamata, topi jerami, lentera.
- Pengecualian: MC **ARKA** memakai model Blender `mc-arka/arka.glb` lewat `makeArka()` (rambut anime dua warna, 26 decal wajah, lihat `MASCOT.md`), bukan `makeChar`. Bimo (`mascot/bimo.glb`) hanya untuk episode lama.

## 3. Lingkungan

- Rumput bertekstur noise ditambah ribuan helai rumput (instanced cone). Jalan tanah juga bertekstur.
- Rumah gaya **Tudor**: dinding krem dengan balok kayu gelap, atap genteng bertingkat, pintu merah, jendela berbingkai dengan pot bunga.
- Pohon pinus bertingkat dan pohon rimbun (icosahedron, flat shading). Batang bertekstur kulit kayu.
- Latar belakang: pegunungan low-poly bersalju dan awan rounded box.
- Prop cerita (kubus memori, labu, sumur, kincir) memakai rounded box dan tekstur supaya tidak terlihat seperti primitif.

## 4. Cahaya & warna (bagian terpenting untuk realisme)

- **Langit atmosferik** (three.js `Sky`, Rayleigh/Mie scattering). Matahari **rendah**, elevasi 6–10°, agar bayangan panjang dan dramatis. Siang memakai ±32°.
- **Environment map dari langit** (PMREM) dengan intensitas ±0,55, supaya material memantulkan warna langit.
- **Bayangan asli** dari matahari: PCF soft, shadow map 4096.
- **Bloom** hanya untuk objek yang menyala (kubus memori, lentera, jendela malam), dengan threshold tinggi ±0,93 agar baju putih tidak ikut bersinar.
- **Depth of field**: fokus selalu di subjek (jarak kamera→target), aperture ±0,0007.
- **Color grade**: saturasi ×1,12, kontras ×1,08, warm tint ±0,03 (malam dingin −0,03), vignette 0,32.
- Tone mapping ACES, exposure 0,82.
- Mood per adegan: dawn (oranye-merah muda) untuk kebangkitan, day untuk eksposisi, golden hour untuk aksi dan emosi, interior hangat oranye, malam biru tua dengan bintang dan bulan.
- **Cahaya mengikuti emosi cerita**: setup terang, titik terendah tokoh di malam ungu, momen tekad atau terungkapnya rahasia memakai spotlight di ruang gelap.

### Preset visual per genre (dari riset)

| Genre | Preset | Ciri |
|---|---|---|
| Komedi / drama keluarga | **Senja suburban** (Neyro) | Matahari rendah, langit lavender, rim light hangat, rumput hijau saturasi tinggi |
| Horor / misteri / kematian | **Horor bulan purnama** (Bellhollow) | Cahaya bulan biru-teal, jalan basah memantulkan cahaya, jendela dan lentera oranye hangat, kain bertekstur. Paling realistis. |
| Supernatural | **Neon malam** (Jexario) | Gelap dengan objek emissive yang menyala, bokeh lampu jalan, mata merah |
| Monster | **Kabut desaturasi** (Sailor Blox) | Abu-abu biru, kabut tebal, siluet raksasa untuk skala |
| Aturan berbasis warna | **Kode warna** (Redvelvix) | Dunia kusam, hanya satu warna yang menyala |

**Default untuk cerita kematian/desa ("The Village Where You Die Twice"): Horor bulan purnama.**

## 5. Kamera & editing

- **Ganti shot setiap 1,0–1,4 detik** (diukur ulang 23 Des, §20: median 1,1 dtk, sebagian besar 0,8–1,4, tokoh maks 2,0) (horor maksimal 1,5). Video top terukur 0,75–1,47 detik per shot. Angka lama 2,4 detik terbukti terlalu lambat. Variasi: wide → close-up → sudut rendah → over-the-shoulder → wide. Kamera jangan diam.
- Karakter selalu bergerak. Isi frame dengan banyak karakter (kerumunan, warga) supaya dunia terasa hidup.
- Tokoh utama punya **kostum maskot** yang sama di setiap episode.
- Sudut rendah dan close-up wajah untuk emosi. Kamera tracking untuk aksi.
- Kamera sedikit bergoyang seperti handheld (amplitudo ±0,05).
- **Shot pembuka selalu establishing**: drone fly-in di atas kota, atau dolly menyusuri jalan. Punchline visual muncul di detik ke-3.
- Close-up ekstrem (mata, pintu, jendela) untuk momen tegang. Speed lines putih saat punchline komedi.
- Hindari objek menutupi subjek. Selalu cek still di setiap adegan sebelum render penuh.
- **Frame 0 (riset berkelanjutan 19 Des):** sudah bergerak dan memperlihatkan taruhan terbesar dari akhir cerita tanpa
  membocorkan (tangan pelaku menempel poster, monster di tengah kota, tempat klimaks dari udara). Ini menggantikan
  "punchline visual di detik ke-3": punchline harus ada di frame 0.
- **Teks di dalam dunia** di banyak shot (spanduk judul, baliho, rambu, papan angka, poster, papan nama pintu, balon angka
  umur, papan kelas). Aturan dan nama tokoh ditulis di set, bukan hanya di caption.
- **Prop per kalimat**: setiap kata benda konkret di narasi terlihat di shot yang sama.
- **Lingkaran panggung bercahaya** di lantai untuk aksi yang diwajibkan aturan dunia.
- **Satu warna dominan + satu warna bahaya** per adegan; **grade berubah total** saat pengungkapan atau waktu berhenti.

## 6. Caption

- **Satu kata per layar, di tengah**, dengan font tebal, outline hitam, dan shadow. (Archivo Black 76 pt lama diganti QUALITY_SETTINGS "Teks Remotion": Montserrat 900; ukuran terukur kanal top dan alternatif A/B di §18.1.)
- Kata kunci berwarna **kuning** `#FFD700`. Dialog karakter lain memakai warna sendiri (Nenek: pink).
- Animasi pop: skala 75% → 108% → 100% dalam 140 ms. (§20: 0/4 video terukur memperlihatkan pop; default kini ganti kata polos, pop jadi opsi A/B.)
- ~~Hook ditaruh di bagian atas ("IN THIS WORLD...") selama 3 detik pertama.~~ Opsional, hanya untuk A/B: 0/9 video kanal top yang kita ukur memakai teks hook di atas (§18.6). Hook default = gambar frame 0 + caption kata pertama.
- Gaya alternatif untuk horor (Bellhollow): 2–3 kata HURUF KAPITAL dengan kata kunci kuning, misalnya "IN **THIS** TOWN".
- Kartu penutup: layar digelapkan 60%, pertanyaan CTA, dan "PART 2?".
- **Riset berkelanjutan 19 Des (22 video baru + 24 Reels):** caption 1–3 kata putih tebal dengan garis/bayangan di
  50–78% tinggi frame; kata kunci berwarna, dan paling kuat kalau **warna kata kunci = warna benda yang disebut**
  ("GREEN" hijau, "RED" merah, "EYES" oranye, "GOLD" emas). Onomatope ("BOOM", "CRACK", "CLUNK") HURUF BESAR lebih
  besar dari kata biasa. Nama tokoh, angka, dan "except me" selalu diwarnai. Detail: `PLAYBOOK.md` §8.10.

## 7. Audio

- Narasi sebagai suara utama. Musik **beat ritmis** bertipe "Numbers" (TEMPOREX), bukan pad lembut, sekitar −10 dB di bawah suara, dan **berhenti total** di momen hening setelah kemenangan atau twist.
- Efek suara: lonceng di awal, denting saat kubus mendarat, bass boom saat twist.

## 8. Pipeline teknis (repo ini)

```
scene.js      – dunia 3D, karakter, adegan, kamera, lighting (Three.js r170)
render.mjs    – render frame di headless Chrome (SwiftShader) → ffmpeg
build.py      – timeline dari timing kata ElevenLabs → caption ASS → mix audio → MP4 final
```

Perintah:
```
npm i three@0.170 puppeteer-core@23
python3 build.py 1 narasi-leo.mp3 suara-nenek.mp3 output.mp4
node render.mjs stills 24 "5,12,20" tl.json   # cek still cepat
```

Render ±0,7 detik per frame dengan DOF dan shadow 4096, jadi 60 detik @30fps ≈ 22 menit di 2 CPU.

## 9. Ide peningkatan berikutnya

- Animasi tangan dan jalan yang lebih halus (kurva ease, overlap gerak kepala).
- Rig wajah: kedip mata dan gerak mulut yang mengikuti timing kata.
- SSAO untuk kedalaman di sudut ruangan.
- Lebih banyak variasi shot per adegan (over-the-shoulder, low angle).
