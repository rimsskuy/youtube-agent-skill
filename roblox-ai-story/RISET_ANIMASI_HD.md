# Riset 20 video Roblox story 1M–17,5M views: animasi, cahaya, model, HD, naskah

**Dibuat 19 Des 2026** setelah review video "Bimo Pedang Terkutuk" (dinilai kaku, terlalu oranye, bentuk benda/orang kasar).
**WAJIB dibaca bersama `QUALITY_SETTINGS.md` dan `riset/README.md` (riset 30+ video dari Claude Duet) sebelum membuat video Roblox apa pun.** Kalau angka di sini bertentangan dengan angka terukur di `riset/`, angka `riset/` yang menang. Kalau ada yang bertentangan,
file ini menang untuk animasi, framing, cahaya dan bentuk model.

Metode: 20 Shorts dari `research/data.tsv` (996K–17,5M views) diambil 8 frame merata per video (resolusi asli 1080x1920),
plus 2 video dicek frame beruntun tiap 0,12 dtk untuk melihat cara gerak, plus transkrip 4 video (Gelo 17,5M,
GreenBroRants 10M, R6Rants 9,1M, cannonanimates 5,5M) untuk naskah.

| # | Channel | Views | Look |
|---|---|---|---|
| 1 | Gelo Stories `VTJLSVSIfkQ` | 17,5M | siang cerah, rumput lebat berbunga, langit biru berawan |
| 2 | GreenBroRants `dhlhN9yYEGk` | 10M | salju abu, siang netral, kontras warna lewat cat |
| 3 | OddlyBlox `HwSX4fLgFJQ` | 9,3M | laut berkabut + interior mercusuar hangat, model detail |
| 4 | R6Rants `nn3_MOuxoho` | 9,1M | siang cerah lalu badai salju putih, wajah syok mata besar |
| 5 | Tyler `gPImLgszB1A` | 8,1M | kelas putih terang, rim light biru dari jendela |
| 6 | Gneef `crvPRFMpKLA` | 6,9M | siang suburb → klimaks merah satu warna |
| 7 | cannonanimates `Miqjydp1ulM` | 5,5M | kota siang + malam ungu untuk monster |
| 8 | Kip Stories `A_x9mHo0kfE` | 5,4M | interior hangat, papan nama kuningan, rumah malam lampu jendela |
| 9 | Flupzzy `47J1l3p1Abc` | 5,2M | sekolah siang, VFX petir untuk momen kekuatan |
| 10 | Kip Stories `gzGATcOnUYw` | 4,9M | siang, interior kotak-kotak, rumput + bukit |
| 11 | WikoTales `8jPo4p5n5BU` | 3,5M | epik: langit biru, istana batu, api/petir |
| 12 | TeamDeam `d37ytByOrtU` | 3,4M | malam Halloween gelap, lampu praktis hangat |
| 13 | DarkX Halls `gZ98wwtnvqU` | 1,9M | siang kartun, kerumunan padat, bubble teks |
| 14 | Kip Stories `GW5wTfl5PRo` | 1,8M | siang biru pekat, monster kuning, taman bermain |
| 15 | In This Town `3eL4UWdLGd8` | 1,4M | interior warna-warni, satu malam sepi |
| 16 | Kip Stories `iEANjlabJig` | 1,3M | kota Eropa warna-warni, malam biru + jendela kuning |
| 17 | Remy'sTown `IdZ8itxXVzY` | 1,2M | rumah sakit & festival, terang |
| 18 | Ryex `RvaEBKl_MKw` | 1,1M | labirin siang abu, monster hijau neon |
| 19 | Ryex `TXag4Wr_0W4` | 1M | suburb siang cerah, bukit hijau |
| 20 | TimmyStories `NSz5-0Jwuvo` | 996K | horor senja merah + timer di layar |

## 1. Diagnosis video lama (Bimo Pedang Terkutuk, 50 dtk)

| Masalah di video kita | Yang dilakukan 20 video viral |
|---|---|
| Seluruh frame dicat oranye/merah (grade hangat + bloom di semua shot) | 16/20 siang netral langit biru; warna datang dari **benda** (baju, rumput, rumah), bukan dari filter |
| ±1/3 shot close-up wajah ekstrem, wajah kotak polos memenuhi layar | Mayoritas medium shot (pinggang–seluruh badan + lingkungan); close-up wajah hanya untuk momen syok (≈1 dari 8 shot) |
| Banyak shot gelap keruh, objek tenggelam | Kunci terang, isian (fill) tinggi, bayangan lembut tapi jelas; gelap hanya di beat klimaks/horor dengan 1 warna kode |
| Model kotak tanpa bevel, prop sedikit, lantai batu berulang | Prop padat: pagar, jendela berbingkai, rumput berbunga, kerumunan, papan nama; bentuk silinder/wedge; tepi plastik halus |
| Gerakan kaku: badan diam lalu meluncur | Pose jelas per shot + napas idle + 1 gestur per kalimat, kamera pelan push-in |
| Glow/bloom berlebih (pedang, lampu) membuat kabur | Bloom tipis, hanya pada benda yang memancarkan cahaya |

## 2. Cahaya (aturan baru)

1. **Default siang netral:** matahari putih-kekuningan (#fff4e0) 45° di belakang-samping karakter, hemisphere langit biru (#9cc8ff) / tanah hijau-coklat, intensitas fill ≥ 45% key. Langit biru gradasi + awan putih.
2. **Grade netral:** saturasi 1.05–1.15, kontras 1.05, TANPA tint oranye global. Warna hangat hanya dari lampu praktis, api, atau golden hour di ending bahagia.
3. **Cahaya ganti = cerita ganti:** siang (setup) → senja (ketegangan) → malam biru + jendela kuning atau 1 warna kode merah/ungu (klimaks) → kembali terang/tetap gelap sesuai twist. Maksimal 2 perubahan look per 60 dtk.
4. **Rim light** biru muda/putih tipis di belakang karakter agar siluet lepas dari latar (Tyler, OddlyBlox).
5. **Bloom** threshold tinggi (0,85), strength ≤ 0,35, hanya emissive. Fog hanya untuk kedalaman jauh.
6. Exposure dicek: rata-rata luma frame siang 0,50–0,62; malam 0,22–0,32 dengan titik terang (jendela/lampu) wajib ada.

## 3. Model dan bentuk benda

1. Karakter tetap R6 blok (identitas Roblox) tapi: **bevel 0,04–0,06** di semua part, lengan/kaki sedikit membulat, tangan terlihat, baju bertekstur (garis, logo, jahitan, denim), aksesori rambut berlapis/topi. Arka dari `mc-arka/arka.glb` (jangan model lama).
2. Wajah: decal ekspresi jelas dengan mata besar ber-highlight; ganti ekspresi **tepat di kata kunci**; mata berkedip tiap 2,5–4 dtk (2 frame tertutup di 60 fps = 4 frame).
3. Prop: setiap shot punya ≥ 5 jenis prop di latar; bentuk silinder (tiang, tong, menara), wedge (atap), bevel; variasi skala dan warna; tidak ada lantai satu tekstur sejauh mata memandang (tambahkan rumput, bunga, jalur, genangan).
4. Kerumunan 6–20 NPC dengan baju beragam (palet komplementer: merah/biru/kuning/hijau), masing-masing idle beda fase.
5. Benda penting (pedang, pintu, piala) dimodelkan detail: gagang dibungkus, pelindung tangan, batu berretak; ukurannya terbaca dalam medium shot.

## 4. Animasi manusiawi (yang membuat video lama terasa kaku)

**Koreksi 19 Des (diukur di `riset/ANIMASI_KAMERA_MODEL.md` dengan `riset/cmp/metrics.py`):** kesan "tokoh tidak banyak bergerak" dari potongan frame ternyata salah. Video top selalu bergerak: gerak dalam shot p50 **≥ 6**, frame diam **≤ 12%** (median top 8,3 / 6%). Kamera dan tokoh bergerak terus; pose tetap terbaca karena geraknya jelas, bukan karena diam. Gerbang ini WAJIB lolos sebelum sampel dikirim. Cara membuatnya hidup:
1. **Napas idle selalu jalan:** torso naik-turun 1,5% tinggi, periode 3–4 dtk; lengan ayun ±3°; kepala mikro-gerak ±2° (noise pelan). Fase acak per karakter.
2. **Pose-ke-pose:** satu pose kuat per kalimat (angkat tangan syok, tunjuk, tangan di kepala, tangan di pinggang). Transisi 6–10 frame dengan **ease-out + overshoot 8–12%** lalu settle 6 frame (prinsip anticipation + follow-through).
3. **Antisipasi** 3–5 frame berlawanan arah sebelum gerak besar (jongkok sedikit sebelum lompat, tarik lengan ke belakang sebelum menunjuk).
4. **Overlap:** kepala menyusul badan 2–3 frame, lengan menyusul bahu 3–4 frame, rambut/jubah menyusul 4–6 frame.
5. **Berat badan:** saat berdiri, pinggul sedikit miring ke satu kaki (contrapposto 3–5°); berat pindah saat menoleh.
6. **Kepala & mata dulu:** sebelum badan berbalik, mata (decal lookLeft/lookRight) lalu kepala, baru badan.
7. **Jalan:** kaki menapak tanpa meluncur (langkah = kecepatan × durasi), pinggul naik-turun 2 kali per siklus, lengan berlawanan kaki.
8. **Lip/jaw tidak wajib** (video viral tidak pakai lip sync); ganti ekspresi + anggukan kecil pada kata tekanan cukup.
9. **Kamera:** tiap shot bergerak (push-in 6–12%, orbit 4–8°, atau dolly samping); diam total hanya jeda dramatis ≤ 1 dtk; handheld noise hanya untuk panik/horor. Ganti shot di awal kata pertama kalimat.

## 5. Framing

- Komposisi vertikal: wajah/kepala di 30–40% tinggi layar, caption di 66%, tanah terlihat di sepertiga bawah.
- Rasio shot per 60 dtk: 50% medium, 25% wide/establishing (drone, top-down untuk skala), 15% close-up reaksi, 10% insert benda (pedang, catatan, layar).
- Lensa 28–35 mm ekuivalen, kamera setinggi pinggang/sedikit rendah. Ultra-wide hanya horor.

## 6. Setting HD (ditambahkan ke QUALITY_SETTINGS)

- Master 2160x3840 60 fps (pixelRatio 2 dari 1080x1920 tidak cukup: render native 2160x3840), SMAA + MSAA 4x, motion blur 2 subframe hanya untuk gerak cepat.
- Tekstur karakter ≥ 1024 px per wajah decal; shadow map 4096, shadow radius 3–4 (lembut tapi tegas).
- Tanpa DOF di shot biasa (video viral tajam semua); DOF tipis hanya close-up reaksi.
- Encode upload: H.264 High, CRF 14, -preset veryfast tidak dipakai untuk master (pakai slow), 4:2:0, audio AAC 320k.

## 7. Naskah (dari 4 transkrip, cocok dengan 20 data)

1. **Rantai bukti visual 5–8 contoh, ±1 dtk per contoh**, bukan cuma 3 (Gelo: egrang, jembatan tali, nenek naik zipline, anjing pakai 4 egrang, tukang pos pakai pancing, pertandingan bola sudah 3 hari dan belum ada yang sampai bola). Contoh terakhir paling absurd.
2. **Kalimat janji (open loop) saat narator memperkenalkan diri:** "Namaku Rex, dan aku alasan seluruh kota hampir jadi milikku." Penonton bertahan untuk tahu caranya.
3. **Taruhan emosional di 30–45%:** ayah hilang (cannon), sahabat hilang di badai (R6Rants). Tanpa taruhan, twist terasa datar.
4. **Detail lucu yang ditanam jadi alat plot:** rahasia Milo (lampu tidur bebek, tidak bisa ikat tali sepatu) dipakai untuk menyelamatkannya.
5. **Narator memakai aturan dunia secara cerdik** di klimaks (bukan diselamatkan orang lain).
6. Angka spesifik (100 tahun, 300 tikus, 312 rumah, 3 hari) minimal 3 per video.
7. Satu kalimat = satu shot = satu gambar yang bisa dilukis; kata kerja konkret.
8. Akhir: potong di tengah kalimat atau twist + "Part 2?" (5 dari 6 video di atas 60 dtk berakhir menggantung).

## 8. Checklist sebelum render penuh

- [ ] Tidak ada tint global; frame siang luma 0,50–0,62.
- [ ] Close-up wajah ≤ 15% shot; setiap shot ≥ 5 prop.
- [ ] Setiap karakter bernapas & berkedip; setiap kalimat punya pose/gestur dengan antisipasi + overshoot.
- [ ] Hook berisi 5–8 contoh visual; ada janji narator; ada taruhan emosional; detail tertanam dibayar.
- [ ] Sampel 4 dtk 4K60 disetujui pemilik sebelum render penuh.
