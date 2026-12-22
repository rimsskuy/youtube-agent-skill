# Riset batch 10 (22–23 Des 2026, thread riset malam): 48/48 transkrip Gneef, Format G v2, cara produksi kanal top

Lanjutan audit 22 Des (`AUDIT-2026-12-22.md`, bagian "Lanjutan 23 Des"). Isi batch ini: semua 48 Short Gneef sudah ditranskrip dan dihitung, lalu riset web tentang cara produksi kanal "In this town/world" teratas. Analisis lengkap ada di dua file audit:
- `audit-2026-12-22/analisis-naskah-48-gneef.md`: angka per video, peta beat, taksonomi twist, penutup, perangkat, judul, korelasi, resep "Format G v2", dan daftar konflik dengan aturan repo (§10).
- `audit-2026-12-22/cara-produksi-web.md`: pipeline, suara, caption, kamera, editing, musik, naskah, upload, dengan legenda ✓/? per klaim dan daftar konflik.

Aturan: yang ditiru hanya teknik, gaya, dan kualitas. Premis, judul, nama, benda kunci, dan kalimat dari 48 video Gneef tidak boleh dipakai (PLAYBOOK §12.2). MC tetap Arka (`MASCOT.md`).

## Sumber

| Kode | Sumber | Tanggal | Isi | Status |
|---|---|---|---|---|
| C34 | @Gneef (2,49 jt subscriber), 48 Short 4–21 Des 2026, transkrip panel "Show transcript" YouTube | dibaca 22 Des 2026 | 48/48 transkrip penuh di `transkrip/C34-*.txt`; dihitung dengan `audit-2026-12-22/ga/*.py` | ✓ teks; posisi beat, jenis twist, kelas penutup, kelas judul = coding manual satu pembaca |
| C35 | @RiloHere, 45 Short + 2 kompilasi | dibaca 22 Des 2026 | 45/45 Short sudah ditranskrip (`transkrip/C35-*.txt`); analisis menyusul | ✓ teks; analisis belum ada |
| W10 | S1 "Snx style measurements": `snx/snx-style/reference/style_measurements.json` + `snx/snx-style*/SKILL.md` di https://github.com/PlotBloxYT/plotblox-town-story-engine (salinan dari https://github.com/CocajolaOffical/town-story-engine, MIT) | aturan bertanggal 17 Nov – 11 Des 2026; diambil 22 Des | klaim ukur frame-per-frame 20 Short "In this town" teratas (18–36 jt; 17 diukur tiap frame 60 fps, ±131 rb frame, 1.448 shot): kamera, potongan, grade, caption, render, aset | ✓ tertulis begitu; **?** benar atau tidak, karena video referensi disamarkan (ref-01…ref-17) dan tidak bisa dicek per kanal |
| W11 | S2 rblx-animates: https://github.com/Harishisonline/rblx-animates-skill (`skills/rblx-animates/SKILL.md`, `references/LOOK.md`); terdaftar di https://www.skillsdirectory.com/skills/harishisonline-rblx-animates | isi 17–20 Nov 2026; terdaftar 19 Nov 2026 | gerbang suara diukur pada 4 Short 16–34 jt (demucs + faster-whisper + Praat), statistik naskah 6 transkrip viral, judul, mix, look | ✓ tertulis; **?** video yang diukur disamarkan |
| W12 | S3 Potemer "bounce bible": `bounce/STYLE.md` di repo W10 | v1 17 Nov 2026 | 3 Short Potemer (85 jt total), 967 frame: pegas pose-ke-pose | ✓; berlaku untuk gaya Potemer, belum tentu kanal narator |
| W13 | S4 khai-ta/inthistown: https://github.com/khai-ta/inthistown | diambil 24 Nov 2026 (repo tanpa tanggal) | Blender 5.3, Adam 1,35–1,4×, R15 | ✓ |
| W14 | inthistown.io/in-this-town-ai-voice | ±1 Des 2026 | wpm 3 video asli 226/240/263, preset 1,3× | ✓ angka tertulis; ? video tak disebut |
| W15 | tryclico.com/blog/how-to-make-roblox-story-videos | 12 Des 2026 | preset suara, SFX, mix musik −22…−18 dB | blog alat; dipakai hanya sebagai pembanding |
| W16 | clippie.ai/blog/roblox-rant-voice dan /how-to-make-in-this-town-video-ai | 2–12 Des 2026 | "Adam" tebakan paling sering; jangan percepat dua kali | blog alat; klaim pemasaran tidak dipakai |
| W17 | YouTube Help https://support.google.com/youtube/answer/15424877 | berlaku sejak 15 Okt 2024 | Short > 1 menit dengan klaim hak cipta aktif apa pun diblokir global; lagu Shorts Audio Library biasanya maks 90 dtk di Short 3 menit | ✓ sumber resmi |

Nomor berikutnya setelah batch ini: **C36 / CT13 / CI4 / CR14 / W18 / VL3**.

## Temuan utama: naskah (C34, 48 video)

Semua angka ditulis min / median / maks. Detail dan contoh dengan timestamp ada di `analisis-naskah-48-gneef.md`.
1. **Ukuran.** Durasi 135 / 161 / 177 dtk; kata 636 / 727 / 793 (46/48 di 650–790); wpm 233,9 / 267,9 / 292,9 (34/48 di 260–290, 10/48 di bawah 260); rata-rata kata per kalimat 6,2 / 8,6 / 11,6; kalimat 1–3 kata 13,5% (median).
2. **Pembuka.** "In this world," 40/48 (sisanya town/house/city/our town; 1 tanpa hukum). Kalimat 1 selesai ≤ 3,5 dtk di 44/48. **"You see," 47/48** pada 1,5 / 2,9 / 6,0 dtk (koreksi: Senses tidak memakainya, jadi bukan 48/48). Akibat hukum diucapkan pada 0 / 7 / 38 dtk (≤ 10 dtk di 29/48).
3. **Narator.** Kalimat "aku" pertama di 0 / 14% / 33% durasi; hanya 4/48 menaruh narator di 2 kalimat pertama. Pola "kecuali aku" datang belakangan (beat 4), bukan di hook. **Narator tidak pernah menyebut namanya (0/48).** "you" umum 2,9 per 100 kata di 25% awal, lalu "I/my" 7,2 per 100 kata.
4. **Peta beat (% durasi, median; Q1–Q3).** Orang dipertaruhkan disebut 17% (11–24; median kalimat ke-12, hanya 3/48 di kalimat 1–4); pemicu 27% (20–32); ungkapan pertama 40% (32–45); **twist utama 61% (53–68)**; **pembalikan terakhir 86% (81–91)** di 40/48. Twist utama < 55% di 16/48, termasuk hit terbesar (Sorry 34%).
5. **Twist.** Pengkhianatan orang dipercaya 30/48 (pengkhianat sering bilang "Sorry/I'm sorry", 14 video); celah/aturan berbalik ke penjahat 26; aturan dipalsukan penguasa 16; identitas 11; narator penyebab 10; aturan ditafsir ulang 10 (twist "pada cara kerja hukum" hanya 10/48); pengorbanan 8. Dua jenis twist per video paling umum (27/48).
6. **Penutup.** Setelah twist utama masih 31 / 64,5 / 103 dtk cerita; setelah pembalikan terakhir resolusi 4 / 21,5 / 48 dtk (~10 kalimat). Kalimat terakhir 2 / 7 / 25 kata dan **memakai ulang frasa yang ditanam di 44/48**. Kelas: ironi 16, hangat 15, gelap 7, twist kalimat terakhir 6, komik 3, cliffhanger 1. **CTA 0/48.** 16/48 berakhir buruk untuk narator tanpa terlihat menurunkan views.
7. **Perangkat.** Frasa 4–7 kata diulang berjarak ≥ 30 dtk di 40/48; benda/sifat yang ditanam di dunia menyelesaikan klimaks; 1–3 kata bunyi sebagai kalimat sendiri (±72 kali di 26 video); nama tokoh pendukung 1–2 suku kata; "Okay, think." sebelum solusi (4 video).
8. **Judul.** 1 kata 17, 2 kata 21, 3 kata 9, 5 kata 1; semua tepat 1 emoji. Judul "The X" 11/48: median 4,27 jt vs 4,68 jt untuk lainnya (video ≥ 7 hari), praktis sama.
9. **Korelasi (lemah, n = 37 video ≥ 7 hari, ±26 uji).** Sinyal terkuat: "aku" dan orang dipertaruhkan lebih cepat di video teratas (ρ −0,34 dan −0,40). Judul yang juga menjadi kata kunci twist/penutup (R+T) median 11,93 jt (n = 8) tetapi coding dilakukan setelah tahu views, jadi rawan bias. wpm, pembuka, posisi pemicu, jumlah twist, dan hasil cerita tidak membedakan.

## Temuan utama: produksi (W10–W17)

Angka W10/W11 berasal dari video yang disamarkan; dipakai sebagai patokan uji, bukan kebenaran pasti.
1. **Format master.** Semua 17 video referensi W10 berukuran 2160×3840 @60 fps → menguatkan aturan 4K60 kita (W10 sendiri menyuruh render 1080p; kita tetap 4K60).
2. **Potongan.** Shot median 1,4 dtk (p10 0,65 · p25 0,97 · p75 1,88 · p90 2,4), ±40 cut/menit, cut di kata narasi, hard cut; flash putih (ramp 2–3 frame, tahan 0,2 dtk) untuk belokan besar, tidak pernah fade hitam. Hook: frame 0 di tengah whip dengan roll −14…−32°, mapan dalam 3–5 frame, caption di frame 0, hard cut pertama 1,5–2,0 dtk.
3. **Kamera.** 0% shot diam; 80% push-in, 12% pull-out; push median +16,6% per shot (p25 10,6 · p75 24,9), 12,7% per dtk; interpolasi linear (kecuali crash push); crash push 11% dari push (+40% s.d. +290%) di wajah kaget/prop kunci; roll ≥ 2° di 37% shot (median 4,6°); tilt 36% (64% ke atas); pan 29%; whip 8,6%; shake hanya di benturan/aksi (±15–25% shot). FOV vertikal default 70°, wide 80–90°, wajah 45–55°; tanpa DOF di 82% shot. Rumus dolly `jarak_akhir = jarak_awal / (1 + push)`.
4. **Grade.** AgX (eksterior Medium High Contrast, interior Punchy), bloom fog-glow threshold 0,85, kabut tipis; matahari dari belakang kamera ke wajah. Angka grade json W10: siang (66% layar) luma 0,42, kontras 0,225, saturasi 0,54, black 0,038, white 0,855, highlight hangat +0,163; malam (34%) luma 0,19, kontras 0,156, saturasi 0,69, hue 234°, white 0,62; vignette 0,91.
5. **Caption.** W10: 1 kata, huruf kecil sesuai ucapan, Open Sans ExtraBold, putih polos tanpa kata kunci berwarna, outline 6–8 px (lebar 1080), bayangan lembut, x-height 2,6% tinggi frame, tengah 68% dari atas, tanpa animasi. W11 dan blog alat memakai kuning/putih atau kata punch kuning.
6. **Suara (W11).** 4,05–4,65 kata/dtk (243–279 wpm); jeda setelah titik ±0,18 dtk (0,13–0,24); ≤ 10% akhir kalimat > 0,3 dtk; rentang nada ≥ 12 semitone; kata pertama ≤ 0,06 dtk; **jangan percepat take lebih dari 1,35×**; rute Speech-to-Speech dari bacaan sendiri dinilai paling orisinal. Identitas suara kreator top tetap tidak terkonfirmasi ("Adam" hanya tebakan, W14/W16).
7. **Naskah (W11, 6 transkrip viral disamarkan).** 549–708 kata; pemicu "Then one night" 6/6; jam/tenggat 6/6; "You see," / "The rule is simple." 5/6; kalimat terakhir sinis 3–12 kata, hard cut; tanpa CTA di format In-this-town.
8. **Mix dan musik.** W11: bed ±7 dB di bawah suara, dip 8 dB di tiap hit, TP ≤ −1,5 dB, −14 LUFS. W17: Short > 1 menit dengan klaim hak cipta aktif apa pun diblokir global → Format G tidak boleh memuat musik/meme yang bisa diklaim.
9. **Aset gratis yang dipakai alur-alur ini.** SoftGB Starter Rigs + "Roblox HD Faces", Quaternius UAL 1+2, KayKit, ambientCG 2K, Poly Haven HDRI, Mixamo; wajah decal diganti tiap 1–2 shot dan di kata kunci, tanpa lip-sync (W10).

## Yang berubah di aturan

| File / bagian | Sebelum | Sesudah |
|---|---|---|
| PLAYBOOK §15 | Format G 7 ketukan, ±260–290 wpm, "You see," 9/9, potong tepat setelah twist | **Format G v2**: 12 beat dengan posisi median dan anggaran kata, daftar cek terukur, 234–293 wpm (median 268), "You see," 47/48, resolusi + kalimat callback setelah pembalikan terakhir, tanpa CTA, aturan musik W17 |
| PLAYBOOK §8.7, §10.4, §14.3; NASKAH §5, §8 | twist 55–60% / 60–80% / 60–77%; kerangka 130–175 dtk "twist 85–95%" | tetap untuk format masing-masing; **Format G: twist utama 53–68% (median 61%) + pembalikan terakhir 81–91% (median 86%)** |
| PLAYBOOK §8.3, §10.1, §13.2 | pita tempo cepat/dialog; istilah "cerita-dunia" dipakai untuk 185–210 | Format G satu pita 255–290; Format F (SensBlox) disebut "cerita-dunia epik 185–210" agar tidak tertukar |
| PLAYBOOK §8.4, §10.2; NASKAH §1 | pengecualian MC dan orang dipertaruhkan di kalimat 2–4 | tetap untuk format lain; Format G: hook = hukum + "You see," + akibat ≤ 10 dtk, narator ≤ 14%, orang dipertaruhkan ≤ 17% |
| PLAYBOOK §8.8 butir 6; NASKAH §7 | CTA bertema | tetap opsi untuk format lain/seri bersambung; Format G tanpa CTA |
| PLAYBOOK §10.5 | refrein ×3 lucu→sedih, catchphrase antagonis 2–3× | tetap opsi; Format G: frasa tanam diulang 2× + callback akhir |
| PLAYBOOK §12.4, §13.1 | akhir hangat, "kelemahan menyelamatkan semua"; penanda "only one rule"/"weird part" | bukan syarat di Format G; jangan campur penanda SensBlox ke Format G |
| PLAYBOOK §13.3 | "My name is Arka." setiap video | Format G: nama opsional, kalau dipakai satu kalimat di beat 4 |
| PLAYBOOK §15.2 | hindari "The <BENDA>" | bergantung kanal: lemah di Rilo, netral di Gneef |
| STYLE_GUIDE §17 (baru) | — | angka kamera/potongan/grade/caption W10 sebagai opsi dan uji A/B; default kita tetap (4K60, caption Montserrat kuning, FOV 55°, DOF di close-up) |
| NARASI_INTONASI §8 (baru) | — | angka Gneef 234–293 wpm, kalimat 8,6 kata; gerbang suara W11 dengan label sumber |
| QUALITY_SETTINGS | — | catatan batch 10: default tidak berubah, lihat STYLE_GUIDE §17 |
| SKILL.md | checklist batch 9 Format G 7 beat | checklist batch 10 + baris Format G diperbarui ke v2 |

## Keterbatasan
- Posisi beat, jenis twist, kelas penutup, kelas judul, dan tipe hook adalah coding manual satu pembaca. Kelas judul R+T rawan bias.
- 11/48 video Gneef berumur < 7 hari saat dibaca; korelasi diulang untuk 37 video dewasa, tetapi dengan ±26 uji hasil |ρ| ≈ 0,35–0,40 masih bisa kebetulan.
- Hanya teks Gneef yang dianalisis; visual, suara, dan musik Gneef belum diukur. Angka visual/suara batch ini datang dari W10/W11 yang videonya disamarkan.
- Rilo: 45/45 Short ditranskrip; analisis menyusul.
