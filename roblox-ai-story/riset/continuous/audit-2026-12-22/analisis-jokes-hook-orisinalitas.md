# Audit humor, hook, keorisinilan, keunikan, narasi (teks transkrip) — 23 Des 2026

Sumber: 100 transkrip di `riset/continuous/transkrip/`: C34 Gneef 48, C35 Rilo 45, C29–C31 SensBlox 3, C16–C18 R6Rants 3, C19 Xenost 1. Views dari header file (dibaca 22 Des 2026). Skrip: `audit-2026-12-22/jh/` (parse.py, stats.py, sec2.py, sec4.py, sec4b.py, sec1.py). Analisis yang sudah ada (`audit-2026-12-22/analisis-naskah-48-gneef.md`, `analisis-naskah-45-rilo.md`, PLAYBOOK §8–§15) tidak diulang; posisi twist diambil dari Lampiran C Gneef dan tabel §1 Rilo.

Catatan urutan: bagian ditulis sesuai urutan selesai (2 dan 4 dulu karena otomatis, lalu 1 dan 3 yang butuh baca manual, lalu 5). Nomor bagian mengikuti permintaan.

Peringatan umum:
- "Umur ≥ 7 hari" dipakai untuk korelasi (Gneef n = 37, Rilo n = 40), karena video muda belum selesai naik.
- Spearman ρ dengan n ≈ 37–40: |ρ| ≥ 0,33 ≈ p 0,05 untuk satu uji. Banyak uji dijalankan, jadi satu-dua hasil "kuat" bisa kebetulan.
- Waktu kata diinterpolasi rata di dalam satu segmen panel (segmen 4–8 dtk, cap waktu bulat detik). Semua angka detik ±1–2 dtk.

---

## 2. HOOK (kalimat 1–2 semua 100 video)

### 2.1 Kode tipe hook
Kode Gneef diambil dari Lampiran B analisis lama; kode untuk 52 video lain saya isi dengan definisi yang sama, plus 3 kode baru.

| kode | bentuk kalimat 1 | contoh persis |
|---|---|---|
| a | syarat/ancaman maut | "In this world, if you ever cut your hair, you die." (Tangled, uhjYl95nK3M, 0:00) |
| b | larangan/kewajiban | "In this world, there's only one rule. Never say sorry." (Sorry, EuOvHh3rUIw, 0:00) |
| c | kategori lahir | "In this world, every kid is born either a new soul or an old soul." (Old Souls, c6WMDv-vQ2c, 0:00) |
| d | syarat → akibat (bukan maut) | "In this house, anything that stays on the floor for 5 seconds belongs to the floor." (4J9jkz03LyM, 0:00) |
| e | struktur dunia/sistem | "In this world, once every 100 years, the ocean pulls back for one whole day…" (C29 YC7kiScw35Q, 0:00) |
| f | batas hitungan | "…only allowed to take 1 million breaths." (dB6RtmH9rDc) |
| g | ritual/umur | "In this world, when you turn 13, whatever answers your drum first is what you ride…" (Desert World, QF8XEUrnmhI) |
| h | misteri tokoh/benda | "In this town, a train comes once a year." (UZng2WfshGI) |
| i (baru) | cold open "This is me …" | "This is me getting sucked up by a tornado." (8vcNd-Ja1u4) |
| j (baru) | eskalasi "Every time X, Y" | "Every time someone roasts me, my dad gets bigger." (C19 qHepekW6cLs) |
| k (baru) | aturan + "kecuali aku" di kalimat 1 | "In this world, a mask follows everyone except me." (7Sjl-iHvOak) |

Kalimat 2 (hanya non-Gneef, karena Gneef 47/48 "You see,"): M = cara kerja/akibat, W = gambaran dunia, P = narator/pengecualian, K = contoh lucu/daftar, S = taruhan/tenggat, R = melengkapi aturan.

### 2.2 Panjang hook (kata dan detik)
| kanal | kata kalimat 1 (min/median/maks) | kalimat 1 selesai (dtk) | kata kalimat 1+2 | kalimat 2 selesai (dtk) |
|---|---|---|---|---|
| Gneef (48) | 6 / 12 / 23 | 1,5 / 2,5 / 5,6 | 8 / 24 / 42 | 1,7 / 5,1 / 9,0 |
| Rilo (45) | 5 / 12 / 22 | 1,0 / 2,6 / 5,0 | 11 / 21 / 42 | 2,4 / 4,9 / 9,5 |
| SensBlox+R6+Xenost (7) | 7 / 11 / 25 | 1,8 / 2,5 / 6,9 | 13 / 22 / 40 | 3,6 / 4,4 / 11,0 |

- Panjang kalimat 1 **tidak** berkorelasi dengan views: Gneef ρ −0,03 (kata) / −0,04 (detik), n = 37; Rilo ρ −0,06 / −0,02, n = 40.
- Bukti tandingan: video terbesar di seluruh korpus, C29 "The Ocean Pulls Back" (38,6 jt), kalimat 1-nya 25 kata dan selesai di 6,9 dtk. Hook pendek bukan syarat; gambarnya yang harus kuat.
- Batas praktis dari data: kalimat 1 ≤ 16 kata dan selesai ≤ 4 dtk mencakup 44/48 Gneef dan 41/45 Rilo. Kalimat 1+2 selesai ≤ 9 dtk di 95/100.

### 2.3 Tipe hook vs views (hanya umur ≥ 7 hari)
| kanal | tipe (n, median views) |
|---|---|
| Gneef (n = 37) | a 2 = 19,87 jt (Tangled, Spinning); b 6 = 7,51 jt; h 1 = 7,07 jt; c 8 = 4,62 jt; d 5 = 4,40 jt; e 13 = 4,27 jt; g 2 = 3,29 jt |
| Rilo (n = 40) | k 2 = 1,62 jt (Mask 3,18 jt, Zero Kill 0,06 jt); c 1 = 0,16 jt; b 5 = 0,13 jt; e 11 = 0,12 jt; a 2 = 0,12 jt; d 7 = 0,10 jt; g 6 = 0,08 jt; h 4 = 0,05 jt; i 2 = 0,04 jt |
| Rilo kalimat 2 | S 3 = 0,20 jt; M 10 = 0,14 jt; P 4 = 0,12 jt; W 17 = 0,09 jt; K 5 = 0,07 jt |
| lain (7) | e 3 SensBlox = 33,29 jt; a Granter 16,06; b Level Up 15,39; j Xenost 10,03; d Mice 9,27 |

Temuan yang lebih kuat daripada kode bentuk: **hukum yang dibangun di atas tindakan/kata sehari-hari** (kata "sorry", potong rambut, bersin, "5 second rule", kalah main game, jelek, bikin salah, "finders keepers", foto malam). Gneef umur ≥ 7 hari: kelompok ini median **10,01 jt (n = 9, 5 di antaranya ≥ 10 jt)** vs premis benda/dunia fantasi **4,34 jt (n = 28, 4 ≥ 10 jt)**. Lima video "sehari-hari" yang masih muda: Keep Swimming 5,17 jt/4 hr, Stolen Treasure 6,65 jt/6 hr, Hold Your Breath 1,88/1, No Speaking 1,47/3, Upgrade 1,38/2. R6Rants juga sehari-hari (pacaran, rahasia, roasting). SensBlox justru dunia fantasi (laut surut, dua kerajaan elemen), jadi ini kecenderungan Gneef, bukan hukum umum. Coding dilakukan setelah melihat views (rawan bias).

Rilo: narator di 2 kalimat pertama (12 video) median 0,13 jt vs 0,09 jt (33 video); ≥ 1 jt: 4/12 vs 3/33. Searah dengan temuan lama (narator masuk cepat, Rilo hit median 3%).

Tidak membedakan: bentuk "In this world" vs "In this town" (bercampur dengan era kanal Rilo), panjang kalimat 1, kalimat 2 berupa contoh lucu (Rilo K median 0,07 jt; tetapi Xenost K = 10 jt dan Level Up memakai contoh lucu di kalimat 3–5).

### 2.4 10 hook terbaik (persis, dengan alasan)
1. "In this world, there's only one rule. Never say sorry." — Sorry, EuOvHh3rUIw, 0:00–0:02, 21,56 jt. 7+3 kata, selesai 2,2 dtk. Melarang kata paling sopan yang diucapkan semua orang tiap hari; penonton langsung bertanya "kenapa?" dan "You see," menjawab di 0:02.
2. "In this world, if you ever cut your hair, you die." — Tangled, uhjYl95nK3M, 0:00, 21,28 jt. Tindakan biasa + maut + gambar instan (rambut panjang semua orang).
3. "In this world, every kid is born either a new soul or an old soul." — Old Souls, c6WMDv-vQ2c, 0:00, 19,05 jt. Dua kategori, penonton langsung memilih "aku yang mana".
4. "In this world, if you ever stop spinning, you die." — Spinning, _p8LvTLi4GU, 0:00, 18,45 jt. Kata kerja satu, gerak yang bisa digambar, tanpa penjelasan.
5. "In this world, once every 100 years, the ocean pulls back for one whole day, and you can walk on the bottom of the sea." — C29 YC7kiScw35Q, 0:00–0:06, 38,6 jt. Panjang, tetapi berupa satu gambar spektakuler + kelangkaan (100 tahun, satu hari) yang sekaligus memasang jam bahaya.
6. "In this town, once a year, a monster grants one person any wish they want, and then it eats you. Unless you wish for something it can't do, then it disappears forever. It's never happened." — C16 afV4GJC0Nig, 0:00–0:06, 16,06 jt. Celah diucapkan di kalimat 2, kalimat 3 menantang ("It's never happened").
7. "In this world, you can only date someone at your level. … The mayor is level 80. My grandpa is level three. He's been level three since 1974." — C17 E5pbXk7EHvg, 0:00–0:06, 15,39 jt. Hook + tiga bukti angka; angka ketiga sudah lelucon.
8. "In this house, anything that stays on the floor for 5 seconds belongs to the floor. Food, toys, shoes." — 4J9jkz03LyM, 0:00–0:04, 11,25 jt. Pepatah anak dibuat harfiah; daftar 3 benda yang naik taruhannya (makanan → mainan → sepatu, lalu kemudian orang).
9. "In this world, nobody is ever allowed to sneeze." — Achoo!, uyetGJXuepA, 0:00, 12,95 jt. Melarang refleks yang tak bisa ditahan = ketegangan otomatis.
10. "Every time someone roasts me, my dad gets bigger." — C19 qHepekW6cLs, 0:00, 10,03 jt (video 37 dtk). Hook komedi eskalasi; tiap contoh berikutnya otomatis menjadi lelucon.

Catatan kontra: "In this town, you always leave one bite on your plate. It's not manners, it's rent." (Rilo e_Uo0iQSens, 0:00–0:03) adalah hook paling cerdas secara kalimat, tetapi hanya 0,13 jt. Kalimat cerdas tidak menggantikan premis yang menjanjikan taruhan besar.

### 2.5 Aturan hook (angka)
1. Kalimat 1 = satu hukum, ≤ 16 kata, selesai ≤ 4 dtk (44/48 Gneef, 41/45 Rilo). Boleh sampai 25 kata hanya kalau kalimatnya satu gambar spektakuler (C29).
2. Utamakan hukum atas **tindakan/kata/refleks sehari-hari** atau pepatah yang dibuat harfiah (Gneef median 10,0 jt vs 4,3 jt). Uji: apakah penonton melakukan tindakan itu hari ini? Kalau ya, hook kuat.
3. Kalimat 2 menjawab "kenapa/bagaimana" dalam ≤ 9 dtk total (95/100): "You see," + akibat, atau celah (Granter), atau narator pengecualian (Rilo).
4. Kalau format pendek (≤ 100 dtk) atau gaya Rilo: narator/pengecualian masuk di kalimat 1–2 (Rilo 4/12 hit vs 3/33). Format G Gneef tetap ≤ 14% (PLAYBOOK §15.7).
5. Kalimat 3–5 boleh berisi tiga bukti dengan angka, bukti ketiga lucu (Level Up 0:03–0:08). Ini satu-satunya tempat lelucon di hook yang terbukti di korpus ini.
6. Jangan andalkan kecerdasan kalimat (e_Uo0iQSens 0,13 jt) atau cold open "This is me…" (Rilo 2 video, 0,03–0,04 jt).

---

## 4. NARASI dari teks

Semua dihitung mesin (skrip sec4.py, sec4b.py). "Kalimat" = pemisahan tanda baca ASR YouTube; "jeda-proksi" = segmen panel yang durasinya ≥ 1,5 dtk lebih panjang dari jumlah kata × detik-per-kata median video itu.

### 4.1 Panjang kalimat dan baris
| kanal | kata/kalimat Q1/median/Q3 | % kalimat 1–3 / 4–7 / 8–12 / 13–20 / 21+ kata | terpanjang | kata per baris panel (Q1/med/Q3) |
|---|---|---|---|---|
| Gneef | 4 / 7 / 11 | 16 / 36 / 28 / 17 / 3 | 35 | 27 / 35 / 38 |
| Rilo | 5 / 7 / 11 | 12 / 40 / 32 / 14 / 2 | 34 | 25 / 32 / 36 |
| SensBlox | 4 / 6 / 9 | 20 / 41 / 28 / 9 / 2 | 25 | 21 / 27 / 31 |
| R6Rants+Xenost | 4 / 6 / 9 | 24 / 41 / 25 / 8 / 2 | 26 | 22 / 31 / 35 |

- Kanal yang lebih lambat (SensBlox 188–210 wpm, R6Rants) memakai kalimat lebih pendek dan lebih banyak fragmen 1–3 kata (20–24% vs 12–16%).
- Kalimat 21+ kata hanya 2–3%; batas 25 kata cukup aman sebagai larangan keras.
- Kalimat terakhir: Gneef 5 / 7 / 10 kata, Rilo 4 / 6 / 9, R6 5 / 5,5 / 8, SensBlox 8 / 14 / 22 (SensBlox menutup dengan kalimat panjang yang melambat).

### 4.2 Tanya, "you", "aku", kata emosi
| kanal | tanya per video (Q1/med/Q3) | video dgn ≥1 tanya | "you" per 100 kata (tanpa "you see") | "you" 25% awal vs sisa | I/me per 100 | kata emosi per 100 | sebaran kata emosi per kuartal |
|---|---|---|---|---|---|---|---|
| Gneef | 0 / 1 / 2 | 26/48 | 0,6 / 1,0 / 1,6 | 2,8 vs 0,6 | 4,8 / 5,8 / 7,6 | 0,3 / 0,5 / 0,9 | 17 / 26 / 31 / 26% |
| Rilo | 0 / 0 / 1 | 18/45 | 0,3 / 0,7 / 1,4 | 2,1 vs 0,2 | 4,4 / 5,5 / 6,6 | 0,1 / 0,3 / 0,6 | 27 / 29 / 23 / 21% |
| SensBlox | 0 / 0 / 1 | 1/3 | 0 / 0,5 / 1,0 | 1,8 vs 0,3 | 4,3 / 4,3 / 9,8 | 0,5 | — |
| R6+Xenost | 0 / 0,5 / 2,5 | 2/4 | 0,6 / 1,3 / 2,4 | 1,9 vs 1,0 | 5,0 / 5,5 / 7,9 | 0,5 / 0,7 / 1,2 | — |

Kata emosi = love, scared, afraid, terrified, cry/cried/tears, heart, hate, alone, happy, sad, miss, scream, smile, hug, hurt, lonely, sorry, shaking, froze, panic, proud, laugh(ed).

- Emosi hampir tidak pernah **dinamai**: median 0,5 per 100 kata (≈ 3–4 kata per video Gneef). Perasaan dibawa aksi ("He just looked out the window at mom." Rolling 0Xt6fzpILhM 1:17; "That night, I sat on the dock alone." Ugly -tZ70v_ORU4 1:08).
- "you" umum dipakai untuk menerangkan hukum di 25% awal (Gneef 2,8 per 100 kata), lalu hampir hilang (0,6). Cocok dengan cek repo (§15.1).
- Kalimat tanya sedikit: median 1 (Gneef) dan 0 (Rilo). Yang ada biasanya ucapan tokoh atau satu tanya batin narator.
- Korelasi dengan views (umur ≥ 7 hari): Gneef semua |ρ| ≤ 0,23 (tanya +0,23; you −0,01; emosi +0,09; kata/kalimat −0,08; wpm −0,02). Rilo "you" per 100 kata +0,32 semua / +0,23 dewasa, tanya +0,26 / +0,12. Tidak ada yang cukup kuat untuk jadi aturan tegas.

### 4.3 Tempo per 10% durasi dan di sekitar twist
wpm median per desil durasi (0–10% … 90–100%):
- Gneef: 269 275 272 275 270 273 268 271 263 **258**
- Rilo: 257 245 249 250 247 254 241 249 250 **243**
- SensBlox: 203 212 213 194 181 182 189 194 203 **175**
- R6+Xenost: 259 245 254 252 242 241 241 257 234 **214**

10% awal vs 10% akhir: Gneef 269 → 258 (akhir lebih lambat di 29/48), Rilo 257 → 243 (36/45), SensBlox 203 → 175 (3/3), R6 259 → 214 (4/4). **Melambat di penutup adalah pola umum**; makin lambat kanalnya, makin besar perlambatannya (−4% Gneef, −14% SensBlox, −17% R6).

Sekitar twist (posisi twist dari coding lama):
- Gneef (48): 10% sebelum twist 260 wpm (Q1–Q3 272–288), 10% sesudah 273 (254–281), seluruh video 268. Sesudah lebih lambat dari sebelum hanya di 26/48: **tidak ada perlambatan sistematis di twist**.
- Rilo (43): sebelum 246, sesudah 246, video 257. Sama: datar.
- Kalimat ≤ 3 kata di ±5% twist: Gneef 18% vs 16% di tempat lain, Rilo 11% vs 12%. Twist **tidak** ditandai fragmen pendek; twist diucapkan sebagai kalimat biasa yang isinya mengejutkan ("The ghosts don't take people. The ghosts are the people." Ghosts -TksAvtf-GI 1:18).

### 4.4 Jeda-proksi
- Gneef median 0 per video (Q3 1), Rilo 1 (Q3 1), SensBlox 1, R6 1 (Q3 2,8). Cap waktu bulat detik membuat ini kasar.
- Sebaran Gneef per desil: 3 3 3 2 2 4 1 6 **9** 1 → jeda menumpuk di 70–90% (klimaks/pembalikan terakhir), bukan di twist (3/34 dalam ±8% twist). Rilo menyebar rata (5 2 8 2 4 3 5 3 3 0).
- Contoh jeda di 80–90%: biasanya kalimat bunyi atau kalimat pendek dramatis sebelum pembalikan terakhir.

### 4.5 Aturan narasi (angka)
1. Rata-rata 7 kata/kalimat (Q1–Q3 4–11); 12–20% kalimat 1–3 kata; ≤ 3% kalimat ≥ 21 kata; tidak ada kalimat > 25 kata di format < 200 wpm, > 35 kata di format G.
2. Baris naskah/caption ≈ 25–38 kata per blok 4–8 dtk (ukuran segmen panel); satu kalimat per shot tetap berlaku (§15.5).
3. "you" umum ≤ 3 per 100 kata di 25% awal, ≤ 1 per 100 kata sesudahnya; "I/me" 4,5–7,5 per 100 kata.
4. Kalimat tanya 0–2 per video.
5. Kata emosi yang menamai perasaan ≤ 1 per 100 kata (median 0,5); emosi lewat aksi/benda.
6. Tempo datar dari awal sampai twist (selisih ≤ ±5%); **perlambat 4–15% di 10% terakhir** (Gneef −4%, Rilo −5%, SensBlox −14%). Jangan memperlambat di twist itu sendiri.
7. Jeda dramatis (≥ 1,5 dtk lebih dari normal) maksimal 1–2 per video, ditaruh di 70–90% durasi, bukan di twist.

---

## 1. JOKES / HUMOR

Metode: semua 100 transkrip dibaca manual baris per baris (C34 48, C35 45, C29–C31 3, plus C16–C19 4 sebagai pembanding). Setiap kalimat yang jelas ditulis untuk lucu dicatat dengan m:ss, tipe, dan kutipan. Daftar lengkap (472 lelucon + 7 baris "tidak ada lelucon") ada di `audit-2026-12-22/jh/jokes.tsv` (kolom: id, m:ss, tipe, kutipan). Satu pembaca, jadi ini tafsiran; batasnya: ironi gelap yang diucapkan seperti punchline ("They pay me really well.") dihitung, ungkapan horor ("My brother was the wind.") tidak.

Kode tipe: DU deadpan understatement, AL akibat harfiah aturan, CB callback, SC gag tokoh samping, CN angka lucu, MR referensi meme, IR ironi/pembalikan, SD merendah diri, OT lain (slapstick, ritme bunyi, permainan kata).

### 1.1 Angka per kanal
| kanal | lelucon total | per video (min/med/maks) | per menit Q1/med/Q3 | video tanpa lelucon | lelucon pertama (dtk) Q1/med/Q3 | video dgn lelucon ≤ 20 dtk |
|---|---|---|---|---|---|---|
| Gneef (48) | 204 | 0 / 4 / 17 | 0,8 / 1,4 / 2,0 | 2 (Ghosts, Light Of Life) | 8 / 15 / 35 | 29/48 |
| Rilo (45) | 211 | 0 / 5 / 14 | 0,8 / 1,8 / 4,3 | 5 | 4 / 8,5 / 16 | 34/45 |
| SensBlox (3) | 15 | 4 / 5 / 6 | 1,8 / 2,5 / 2,8 | 0 | 7 / 18 / 21 | 2/3 |
| R6Rants+Xenost (4, pembanding) | 42 | 7 / 11 / 13 | 4,5 / 5,3 / 12,3 | 0 | 1 / 6,5 / 11,5 | 4/4 |

Komposisi tipe:
- Gneef: deadpan 27%, akibat harfiah 16%, gag tokoh samping 14%, ironi 14%, callback 13%, merendah diri 9%, slapstick/ritme 4%, meme 1%, angka 1%.
- Rilo: gag tokoh samping 23%, akibat harfiah 17%, callback 15%, merendah diri 15%, deadpan 12%, slapstick 8%, ironi 6%, angka 3%, meme 1%.
- SensBlox: merendah diri 33% (narator "mud boy", "most boring hobby"), tokoh samping 20%, deadpan 20%, callback 13%.
- R6+Xenost: akibat harfiah 24%, tokoh samping 24%, callback 14%, **meme 12%** (Bankai, Gear 5, Domain expansion, "Nah, I'd win", "Roast me in the comments"), ironi 10%, angka 7%.

### 1.2 Posisi dalam durasi
Sebaran lelucon per desil durasi (0–10% … 90–100%):
- Gneef: 30 27 32 20 16 16 14 **7** 14 28. 35% lelucon ada di 25% awal; lembah di 70–80% (klimaks); naik lagi di 90–100% (kalimat akhir callback/ironi).
- Rilo: 35 34 28 21 17 16 **9 9** 16 26. 40% di 25% awal; lembah di 60–80%.
- R6+Xenost: rata (5 7 4 4 6 4 4 1 3 4), median posisi 43%: komedi dipakai sepanjang cerita, termasuk di klimaks ("But a mouse that big can't whisper." C18 1:24).

Relatif terhadap twist (posisi twist dan pembalikan akhir dari coding lama):
- Gneef: 134 lelucon (66%) sebelum twist, 42 (21%) di antara twist dan pembalikan akhir, 28 (14%) sesudah pembalikan akhir. 28 lelucon terakhir itu ada di 19 video dan hampir semuanya CB/IR penutup ("Now he's the one who can't." p5zF93fK1Rw 2:44; "Somebody farts in class every single day. And nobody has ever been happier." Zm9RVXzR4Po 2:28).
- Rilo: 151 (76%) sebelum twist, 48 sesudah twist.
- Jenis yang muncul sesudah twist hampir hanya CB dan IR. AL dan SD muncul di babak dunia/pengenalan.

### 1.3 Korelasi dengan views (umur ≥ 7 hari)
| uji | Gneef (n = 37) | Rilo (n = 40) |
|---|---|---|
| ρ lelucon/menit vs views | **+0,07** | **+0,05** |
| ρ jumlah lelucon vs views | +0,08 | +0,07 |
| tertil kepadatan rendah / tengah / tinggi (lel/menit → median views) | 0,74 → 4,30 jt; 1,40 → 4,68 jt; 2,46 → 4,54 jt | 0,41 → 0,09 jt; 1,68 → 0,09 jt; 5,71 → 0,18 jt |
| ada lelucon ≤ 20 dtk vs tidak | 4,15 jt (22) vs **7,07 jt (15)** | 0,10 jt (29) vs 0,09 jt (11) |
| punya SD (merendah diri) | 6,35 jt (11) vs 4,30 jt (26) | 0,09 vs 0,09 |
| punya AL (akibat harfiah) | 4,11 jt (16) vs 6,35 jt (21) | 0,21 jt (19) vs 0,07 jt (21) |

Kesimpulan jujur:
- **Kepadatan lelucon tidak menjelaskan views** di dua kanal (ρ ≈ 0).
- Di Gneef, 9 video ≥ 10 jt punya 0,37–2,28 lelucon/menit (median 1,07). Video Gneef paling lucu justru di tengah: Snake Tales 6,0/menit 2,80 jt, Family Faceoff 4,4/menit 4,68 jt, Oops! 3,9/menit 2,68 jt. Untuk Format G gelap, komedi berat bukan pengungkit.
- Hit Gneef memasang lelucon pertama lebih lambat: Sorry 13 dtk, 5 Second Rule 8, Achoo 24, Girl In The Tower 33, Tangled 42, Game Over 43, Old Souls 44, Spinning 46, Stitched 61 (median ±42 dtk, sesudah narator + orang dipertaruhkan masuk). Aturan "gag di 20 dtk pertama" **tidak didukung** untuk Format G (4,15 vs 7,07 jt).
- Di Rilo, dua mode berbeda: komedi pendek 60–100 dtk dengan 5–9 lelucon/menit (Holding Your Breath 6,8/menit 1,72 jt; Lucky Blocks 7,9/menit 1,30 jt; Say Someone's Name 5,7/menit 0,97 jt) dan "World" 2:40–2:50 dengan 1,4–2,9/menit (Desert 4,33 jt, Mask 3,18 jt, Jungle 2,35 jt, Bone 2,21 jt, Potion 1,77 jt). Kepadatan menyesuaikan durasi dan nada.

### 1.4 15 lelucon terbaik (persis) dan kenapa berhasil
1. "Why did the astronaut break up with the moon? He needed space." — Old Souls c6WMDv-vQ2c 0:44 (19,05 jt). Lelucon ayah membuat ayah terasa hangat dan bisa dipercaya; 1:26 ayah memotong tali. Lelucon dipakai untuk menaikkan rasa sakit pengkhianatan.
2. "I love three things. My wife, my kids, and my grill. Her name is Big Linda." — Family Faceoff OMpp7L1T2oI 0:36 → "Big Linda. The tile flipped. Big Linda." 2:24. Lelucon tokoh samping yang menjadi jawaban penyelamat; tanam lucu → bayar dramatis.
3. "Four times they hanged me. You know what I learned? … Ropes are itchy." — Snake Tales _ohndlUHEFI 0:52. Penjahat meremehkan maut sendiri; deadpan di mulut tokoh, bukan narator.
4. "We use coins as doormats." — Rats OjoDV3PgnD0 0:24. Satu kalimat membalik nilai benda; dunia langsung terasa lain tanpa penjelasan.
5. "Last week, a kid got grounded for wasting a molar on a slingshot." — Rats 0:31. Hukuman orang tua yang biasa dipakai pada ekonomi fantasi.
6. "Brutus dragged Jordan to the edge… Jordan gave him the bike." — The Upgrade GEY1G8ewak8 1:12. Ancaman besar, balasan 5 kata.
7. "Nobody trips. Nobody even farts." — Oops! Zm9RVXzR4Po 0:14 → "The biggest fart in the history of the world. It blasted us straight up out of the crack" 2:13. Lelucon jorok yang ditanam lalu menjadi solusi klimaks.
8. "Then dad's voice, calm, like he was asking me to take out the trash. Bud, move the dresser." — Sorry EuOvHh3rUIw 1:05 (21,56 jt). Horor lewat nada rumah tangga yang biasa; lucu dan ngeri sekaligus.
9. "Mr. Finch found a treasure chest. It was full of sand. He's still happy about it." — C29 YC7kiScw35Q 0:18 (38,6 jt). Tiga kalimat: harapan, kekecewaan, deadpan. Satu-satunya lelucon di 20 dtk pertama video terbesar korpus.
10. "Santa doesn't use our chimneys. He leaves the presents on the lawn and runs. … Knock-knock jokes have been illegal since 1971." — Lights On 5C0n2M3x598 0:17–0:24. Aturan diterapkan ke budaya yang semua orang kenal; tahun 1971 ditanam dan muncul lagi di helm tertua 1:50.
11. "Grandma hasn't yawned in 40 years. She's very proud." — Yawning C5I2JDZ2lwo 0:21 → "Ms. Fern, the mayor, grandma. There went 40 years." 1:24. Angka sebagai setup, korban di klimaks sebagai payoff.
12. "I've lost 200 arm wrestles. One was to a baby." — Rope SDzzGCwDzRU 0:20 → "Nobody listens to a kid who lost to a baby." 0:46. Merendah diri dengan angka, lalu dipakai ulang sebagai alasan tidak didengar.
13. "The lunch lady is level 9,000. Nobody knows why. Nobody asks." — C17 E5pbXk7EHvg 0:06 → "Finally, someone at my level." 2:23. Callback terpanjang di korpus (2 menit 17 dtk), menutup video dengan tawa.
14. "Somebody wished to live forever. It turned him into a statue. Statues live forever." — C16 afV4GJC0Nig 0:27. Akibat harfiah yang sekaligus mengajari penonton cara kerja hukum (jin selalu "membuktikan" permintaan).
15. "But a mouse that big can't whisper. The whole town heard it." — C18 nn3_MOuxoho 1:24. Lelucon di puncak emosi: hukum dunia yang lucu membuat pengakuan tulus menjadi publik.

Pola yang sama di 15 lelucon ini:
- 9/15 adalah **setup → payoff** (ditanam lalu kembali, atau angka/aturan yang nanti dipakai: #1, 2, 7, 10, 11, 12, 13, 14, 15).
- 13/15 terdiri dari ≤ 3 kalimat pendek dengan kalimat terakhir ≤ 7 kata.
- 0/15 menjelaskan leluconnya.

### 1.5 Aturan menulis humor (angka)
Format G (cerita gelap 2:15–2:58, gaya Gneef):
1. 3–6 lelucon per video, **1,0–2,3 per menit** (hit Gneef 0,37–2,28; median 1,07). Lebih dari 3 per menit = mode komedi, tidak ada hit Gneef di sana.
2. Lelucon pertama sesudah hukum + "You see," + narator masuk: **target 8–45 dtk** (hit median ±42 dtk). Jangan memaksa gag sebelum taruhan jelas.
3. 60–70% lelucon sebelum twist; taruh di bukti dunia (AL: 1–2 adaptasi sosial lucu dari 3) dan perkenalan tokoh (DU/SD/SC).
4. **70–85% durasi bebas lelucon baru** (Gneef 7/204 lelucon di 70–80%, Rilo 9/211 di 70–80%).
5. Sesudah pembalikan akhir: hanya **1 kalimat CB atau IR** yang memakai ulang tanaman (19/48 video Gneef). Tidak ada tipe lelucon baru.
6. Minimal 1 lelucon tanam → bayar yang menjadi solusi atau penutup (Big Linda, kentut, "sour milk", katak, kopi "two sugars"). Gneef 26 CB, Rilo 32.
7. Deadpan dari tokoh dewasa yang jahat atau santai ("Bud, move the dresser.", "They pay me really well.", "Ropes are itchy.") adalah warna khas hit gelap. Maksimal 1–2 per video supaya penjahat tetap menakutkan.
8. Meme internet/anime: 0–1 per video di Format G (Gneef 3/204). Hanya gaya R6 yang memakainya 12%.

Komedi pendek (60–100 dtk, gaya Rilo "In This Town" / R6 / Xenost):
9. **5–9 lelucon per menit**, lelucon pertama ≤ 10 dtk (Rilo median 8,5 dtk; R6 6,5 dtk).
10. Bukti dunia = daftar 3–5 akibat harfiah yang makin absurd ("Floods, so my dad rows to work. Earthquakes, so grandma glues her teacups to the table. Lightning, so Mrs. Snoot charges her phone on the roof." 8vcNd-Ja1u4 0:09–0:14), lalu **setiap item dibayar lagi di klimaks** (1:01 dan 1:12).
11. Penutup = tag lucu 4–10 kata yang membalik hukum ("Now the mayor's new wheel only has one slot." 1:32; "On Monday, Miss Fern gave the test again in sunglasses." C5I2JDZ2lwo 1:31).

Semua format:
12. Lelucon ≤ 3 kalimat, kalimat punchline ≤ 7 kata, tidak dijelaskan.
13. Sumber utama: kebiasaan sehari-hari yang dipaksa hukum (sekolah, nenek, bus, makan siang), bukan referensi pop.

### 1.6 Lampiran: lelucon per video (urut views per kanal)
Kolom: kode | judul | id | views (jt) | dtk | jumlah | per menit | tipe | twist % | pembalikan akhir % | lelucon pertama (dtk)

| kode | judul | id | views jt | dtk | n | /menit | tipe | twist% | akhir% | pertama |
|---|---|---|---|---|---|---|---|---|---|---|
| C34 | Sorry ⚡️ | EuOvHh3rUIw | 21.56 | 157 | 5 | 1.91 | DU,IR,SC | 34 | 82 | 13 |
| C34 | Tangled 🎀 | uhjYl95nK3M | 21.28 | 135 | 2 | 0.89 | DU,SD | 70 | 93 | 42 |
| C34 | Old Souls 🪐 | c6WMDv-vQ2c | 19.05 | 172 | 2 | 0.70 | IR,SC | 55 | 84 | 44 |
| C34 | Spinning 🌀 | _p8LvTLi4GU | 18.45 | 168 | 3 | 1.07 | OT,SC,SD | 69 | 90 | 46 |
| C34 | Stitched Together 💔 | MeSyYr4VRHM | 13.86 | 174 | 4 | 1.38 | DU,IR,SD | 59 | 76 | 61 |
| C34 | Achoo! 🦠 | uyetGJXuepA | 12.95 | 163 | 5 | 1.84 | DU,IR,SC | 68 | 94 | 24 |
| C34 | 5 Second Rule ⏳ | 4J9jkz03LyM | 11.25 | 158 | 6 | 2.28 | AL,CB,DU,SC | 56 | 73 | 8 |
| C34 | The Girl In The Tower 🏰 | 5OxjRPkkWMA | 10.34 | 164 | 1 | 0.37 | DU | 54 | 98 | 33 |
| C34 | Game Over 🕹️ | 412lMN2Z1ts | 10.01 | 177 | 2 | 0.68 | DU,MR | 77 | 93 | 43 |
| C34 | The Potter 🧱 | Vl38CWFF9UE | 7.13 | 152 | 1 | 0.39 | AL | 66 | 86 | 7 |
| C34 | The Medication ❤️‍🩹 | p5zF93fK1Rw | 7.07 | 166 | 7 | 2.53 | CB,DU,IR,SD | 55 | 85 | 27 |
| C34 | Arms & Legs 🪵 | fJe4GZR7vIU | 6.70 | 152 | 2 | 0.79 | DU | 77 | 88 | 46 |
| C34 | Stolen Treasure ✨ | Tr-tOEWXCVI | 6.65 | 150 | 5 | 2.00 | AL,CB,DU | 47 | 83 | 7 |
| C34 | Zeniths 🦉 | ohWBYV0Nd2k | 6.42 | 168 | 7 | 2.50 | CB,DU,SC,SD | 65 | 90 | 28 |
| C34 | Fruits & Veggies 🥦 | Y0UoLqhnh9Q | 6.35 | 172 | 8 | 2.79 | AL,CB,DU,OT,SD | 65 | 88 | 16 |
| C34 | The Mars Project 📡 | 5G4Ze_X--hQ | 6.35 | 159 | 3 | 1.13 | IR,SC | 64 | 79 | 59 |
| C34 | Bad Karma 🕷️ | arfKgO3tQLE | 5.20 | 154 | 4 | 1.56 | AL,DU,IR | 67 | 81 | 8 |
| C34 | Keep Swimming 🐳 | 2HOEwWK429s | 5.17 | 158 | 1 | 0.38 | AL | 58 | 70 | 7 |
| C34 | Senses 🦋 | TIF6CRz5FgY | 5.05 | 165 | 6 | 2.18 | AL,CB,DU,IR,SC | 73 | 85 | 6 |
| C34 | Closing Storm ☔️ | rWu0XI8iUi4 | 4.85 | 147 | 5 | 2.04 | AL,CB,MR,SC | 71 | 88 | 8 |
| C34 | Family Faceoff 🌟 | OMpp7L1T2oI | 4.68 | 176 | 13 | 4.43 | AL,CB,CN,DU,IR,OT,SC | 53 | 92 | 10 |
| C34 | Ugly ✨ | -tZ70v_ORU4 | 4.68 | 176 | 4 | 1.36 | DU,OT | 58 | 86 | 20 |
| C34 | A Rotating World 🪐 | hBRQZ70F-fw | 4.47 | 173 | 3 | 1.04 | AL,CB | 64 | 91 | 23 |
| C34 | The League ❄️ | AeYtq_m8Hl8 | 4.40 | 165 | 6 | 2.18 | AL,DU,IR,SD | 80 | 91 | 7 |
| C34 | Origami 📌 | 1rpouxziuWk | 4.27 | 176 | 6 | 2.05 | CB,IR,SC,SD | 47 | 89 | 15 |
| C34 | Flavors 🍋 | ZSNxvsoXAV8 | 4.18 | 148 | 3 | 1.22 | DU,SD | 40 | 93 | 8 |
| C34 | The Mole 🫟 | ml7stI0ljDg | 4.13 | 173 | 3 | 1.04 | CB,DU,OT | 55 | 95 | 20 |
| C34 | Hexed 🪄 | NMUYzlVO9-E | 3.81 | 174 | 7 | 2.41 | AL,CB,DU,SC | 61 | 79 | 8 |
| C34 | Diagonal Love 💞 | mZeHYcFkNcs | 3.49 | 168 | 4 | 1.43 | AL,CB,IR,OT | 64 | 89 | 44 |
| C34 | Snake Tales 🐍 | _ohndlUHEFI | 2.80 | 170 | 17 | 6.00 | AL,CB,DU,IR,SC,SD | 47 | 92 | 8 |
| C34 | Playground Plains 🛝 | SckQoL0qjN8 | 2.75 | 167 | 5 | 1.80 | AL,CB,DU,IR,SC | 59 | 77 | 8 |
| C34 | Oops! ⚠️ | Zm9RVXzR4Po | 2.68 | 156 | 10 | 3.85 | AL,CB,DU,IR,OT | 74 | 85 | 8 |
| C34 | The Body Store 🛍️ | UNQ0EMOPtVc | 2.45 | 159 | 4 | 1.51 | AL,DU,SC | 40 | 92 | 8 |
| C34 | Finder's Keepers 🎣 | QjNQDZ65k6I | 2.43 | 150 | 2 | 0.80 | CB,DU | 75 | 88 | 13 |
| C34 | The Machine 🥤 | tl83ETIgU4c | 2.34 | 171 | 4 | 1.40 | AL,DU,IR | 61 | 84 | 18 |
| C34 | Skins 🔑 | Vazct-xUKM0 | 2.21 | 168 | 3 | 1.07 | DU,SC | 64 | 71 | 54 |
| C34 | Paper & Ink 🖋️ | rz88un4WtlA | 2.09 | 152 | 3 | 1.18 | AL,DU | 55 | 72 | 13 |
| C34 | Marbles 🫧 | Wb65YXFMrXE | 1.93 | 176 | 6 | 2.05 | CB,DU,SC,SD | 49 | 80 | 24 |
| C34 | Hold Your Breath 🫁 | dB6RtmH9rDc | 1.88 | 144 | 1 | 0.42 | CN | 62 | 88 | 10 |
| C34 | Rats 🐀 | OjoDV3PgnD0 | 1.75 | 158 | 6 | 2.28 | AL,DU,IR,SC,SD | 65 | 80 | 15 |
| C34 | Ghosts 👻 | -TksAvtf-GI | 1.68 | 175 | 0 | 0.00 | — | 42 | 81 | - |
| C34 | The Stack 📈 | 9r-KlDJaLGE | 1.65 | 149 | 2 | 0.81 | DU,IR | 68 | 85 | 48 |
| C34 | No Speaking 🗣️ | 43k_gN5KCEM | 1.47 | 154 | 3 | 1.17 | AL,IR,SC | 48 | 81 | 8 |
| C34 | The Upgrade 💎 | GEY1G8ewak8 | 1.38 | 155 | 5 | 1.94 | DU,IR,SC | 73 | 86 | 72 |
| C34 | The Beanstalk 🌱 | F-g3PMAjQ_A | 1.22 | 143 | 1 | 0.42 | DU | 56 | 76 | 20 |
| C34 | Smile! 📸 | uxqrY5sZROg | 1.08 | 154 | 2 | 0.78 | IR,MR | 80 | 95 | 0 |
| C34 | Light Of Life 🕯️ | F6Fzt-SPAwY | 0.94 | 152 | 0 | 0.00 | — | 39 | 90 | - |
| C34 | Rolling 🌪️ | 0Xt6fzpILhM | 0.74 | 149 | 2 | 0.81 | AL,SD | 52 | 89 | 8 |
| C35 | Desert World 🏜️ #shorts #r | QF8XEUrnmhI | 4.33 | 168 | 4 | 1.43 | IR,OT,SD | 55 | — | 0 |
| C35 | In This World, A Mask Foll | 7Sjl-iHvOak | 3.18 | 160 | 4 | 1.50 | AL,CB,IR,SD | 55 | — | 14 |
| C35 | JUNGLE World… 🐾 #shorts #r | Ec-bTH6lJ8c | 2.35 | 161 | 5 | 1.86 | AL,SC,SD | 70 | — | 8 |
| C35 | Bone World 💀 #shorts #robl | dz0dotoxtIs | 2.21 | 169 | 7 | 2.49 | CB,CN,SC,SD | 66 | — | 5 |
| C35 | Potion WORLD... #shorts #r | L6_ckX08_Pc | 1.77 | 166 | 8 | 2.89 | CB,CN,DU,SD | 70 | — | 0 |
| C35 | In This Town, Holding Your | rnaYZtbLLhE | 1.72 | 79 | 9 | 6.84 | AL,CB,CN,DU,OT,SC,SD | 68 | — | 7 |
| C35 | In This Town, Lucky Blocks | ID8xYo3h75Y | 1.30 | 76 | 10 | 7.89 | AL,CB,CN,DU,IR | 79 | — | 4 |
| C35 | In This Town, Say Someone’ | 1Kgv0B37uks | 0.97 | 63 | 6 | 5.71 | AL,CB,OT,SC | 75 | — | 5 |
| C35 | In This World, A Giant Lea | fqTc4luYQcg | 0.51 | 144 | 1 | 0.42 | AL | 66 | — | 19 |
| C35 | In This Town, Shadows Walk | 7biUhHeMDbs | 0.51 | 126 | 7 | 3.33 | AL,CB,IR,SC,SD | 44 | — | 0 |
| C35 | In This Town, Never Stop D | jkwXzwjxUAc | 0.50 | 120 | 1 | 0.50 | AL | 56 | — | 19 |
| C35 | The FISH You Catch... #sho | C39OefgzcmU | 0.30 | 145 | 3 | 1.24 | DU,IR,SD | 73 | — | 74 |
| C35 | In This Town, Never Count  | VnPW-HvbYY0 | 0.26 | 149 | 3 | 1.21 | AL,DU | 78 | — | 16 |
| C35 | Lights On 🔦 | 5C0n2M3x598 | 0.21 | 163 | 5 | 1.84 | AL,SD | 58 | — | 15 |
| C35 | In This Town, Nobody Can P | H-boJy2KzLU | 0.21 | 99 | 9 | 5.45 | AL,CB,OT,SC | 93 | — | 4 |
| C35 | In This Desert, Build A Py | 8k-1fk5ldV4 | 0.20 | 134 | 6 | 2.69 | CB,OT,SC,SD | 87 | — | 12 |
| C35 | In This Kingdom, Only Knig | 0GZ2yNb3Yg0 | 0.20 | 104 | 8 | 4.62 | CB,DU,IR,SC,SD | 75 | — | 8 |
| C35 | In This Town, You Become Y | gAkzZtIxM-k | 0.18 | 90 | 8 | 5.33 | CB,IR,OT,SC,SD | 89 | — | 13 |
| C35 | Born With A KEY… #shorts # | og_UYI6W0Jc | 0.16 | 146 | 1 | 0.41 | DU | 50 | — | 41 |
| C35 | In This Town, Never Finish | e_Uo0iQSens | 0.13 | 152 | 5 | 1.97 | AL,DU,SC | 76 | — | 0 |
| C35 | In This World, We’re The L | 3fg6oGmXWcI | 0.12 | 153 | 1 | 0.39 | SD | 72 | — | 135 |
| C35 | In This Town, Hide And See | CpbdtrGXjN4 | 0.10 | 121 | 5 | 2.48 | AL,CB,DU,SC | 58 | — | 7 |
| C35 | In This City, Nobody Ever  | 3Wj7uV0kWL0 | 0.09 | 164 | 2 | 0.73 | DU | 67 | — | 24 |
| C35 | In This Town, Don’t Blink  | BQ-dw4x1Eqo | 0.09 | 113 | 0 | 0.00 | — | 81 | — | - |
| C35 | I got the WORST egg... #sh | 4TqIsm8VX4w | 0.09 | 144 | 4 | 1.67 | DU,SC,SD | 58 | — | 14 |
| C35 | The RAVENS... #shorts #rob | qCjI-Yuhfd8 | 0.09 | 163 | 0 | 0.00 | — | 67 | — | - |
| C35 | In This Spaceship, One Of  | GgSnAyF14ew | 0.07 | 158 | 0 | 0.00 | — | 55 | — | - |
| C35 | In This Town, You Get Admi | SJrfuY0T8DQ | 0.07 | 74 | 8 | 6.49 | CB,CN,DU,MR,OT,SC | 59 | — | 0 |
| C35 | A Mask Follows Everyone... | XxV-Zf8JB2k | 0.07 | 162 | 0 | 0.00 | — | 38 | — | - |
| C35 | The ZERO Kill Knight... #s | y_fewx-cBug | 0.06 | 140 | 2 | 0.86 | CB,SC | 71 | — | 13 |
| C35 | In This Town, A Rope Comes | SDzzGCwDzRU | 0.06 | 123 | 5 | 2.44 | AL,CB,DU,OT,SD | 61 | — | 8 |
| C35 | In This Town, Every Attic  | GNyNuRpdlxQ | 0.06 | 142 | 4 | 1.69 | AL,DU | 85 | — | 5 |
| C35 | In This Town, Nobody Wakes | ymXY--RDP8g | 0.06 | 121 | 6 | 2.98 | AL,CB,IR,SD | 51 | — | 11 |
| C35 | The Empty LANTERN... #shor | 9IrDGlYQCEY | 0.05 | 147 | 2 | 0.82 | CB,DU | 59 | — | 70 |
| C35 | Ninth BELL... #shorts #rob | 10zCy5GbpAs | 0.05 | 146 | 2 | 0.82 | SD | 62 | — | 48 |
| C35 | Class ZERO... #shorts #rob | a4HYp_9Bmy0 | 0.05 | 140 | 2 | 0.86 | DU,SD | 49 | — | 20 |
| C35 | The Snow Is Alive... ❄️ | vcOd_FNPfAs | 0.05 | 153 | 2 | 0.78 | AL | 79 | — | 12 |
| C35 | In This Town, A Wheel Pick | 8vcNd-Ja1u4 | 0.04 | 99 | 10 | 6.06 | AL,CB,IR,OT,SD | 71 | — | 9 |
| C35 | The Train In The Fog... 🚂 | UZng2WfshGI | 0.04 | 126 | 2 | 0.95 | SC,SD | 62 | — | 12 |
| C35 | Cave World... ☄️ #shorts # | d7LtT2E8VUM | 0.04 | 151 | 6 | 2.38 | AL,DU,IR,SC,SD | 81 | — | 0 |
| C35 | In This Town, Yawning Puts | C5I2JDZ2lwo | 0.04 | 95 | 14 | 8.84 | AL,CB,CN,OT,SC,SD | 78 | — | 8 |
| C35 | In This Town, Walkers Take | 8FMvIBLsZlo | 0.04 | 149 | 0 | 0.00 | — | 62 | — | - |
| C35 | In This Town, Nobody Enter | KcHS4Ekiqas | 0.03 | 113 | 12 | 6.37 | CB,DU,IR,OT,SC,SD | 87 | — | 0 |
| C35 | In This Town, You Can Walk | dkXHQOX8uB0 | 0.03 | 77 | 5 | 3.90 | AL,CB,SC,SD | — | — | 4 |
| C35 | In This Town, A Creature L | 8Ju6NmreppI | 0.01 | 76 | 7 | 5.53 | CB,DU,OT,SC | — | — | 5 |
| C29 | The Ocean Pulls Back 🌊 | YC7kiScw35Q | 38.60 | 136 | 4 | 1.76 | DU,IR,SC,SD | — | — | 18 |
| C30 | Water And Fire Don't Mix ❌ | XgHrK-zRj2k | 33.29 | 127 | 6 | 2.83 | AL,CB,SD | — | — | 7 |
| C31 | Don't Cross The Blue Line  | kVLq4xxQKUE | 27.82 | 119 | 5 | 2.52 | DU,SC,SD | — | — | 21 |
| C16 | The Granter 🧞 | afV4GJC0Nig | 16.06 | 150 | 13 | 5.20 | AL,CB,DU,IR,MR,SC | — | — | 12 |
| C17 | Level Up📈 | E5pbXk7EHvg | 15.39 | 146 | 13 | 5.34 | CB,CN,IR,MR,SC,SD | — | — | 3 |
| C19 | Every time someone roasts  | qHepekW6cLs | 10.03 | 37 | 9 | 14.59 | AL,IR,MR,OT,SC,SD | — | — | 0 |
| C18 | In This Town Secrets Turn  | nn3_MOuxoho | 9.27 | 100 | 7 | 4.20 | AL,CB,IR,SC | — | — | 10 |

---

## 3. KEORISINILAN dan KEUNIKAN CERITA

### 3.1 48 premis Gneef (satu kalimat, label)
Label (coding saya sesudah membaca seluruh transkrip): **baru** = mekanik inti belum saya kenal sebagai trope umum; **campuran** = trope umum yang diberi mekanik baru; **daur** = premis inti adalah trope dikenal (kutukan, belahan jiwa, tukar tubuh, reinkarnasi, kuis maut, terjebak di game, A Quiet Place, Truman Show, dsb.).

| # | judul | id | views jt | umur hr | premis satu kalimat | trope / mekanik | label |
|---|---|---|---|---|---|---|---|
| 1 | Sorry | EuOvHh3rUIw | 21.56 | 17 | Mengucap "sorry" memindahkan sakit orang lain ke dirimu; ayah memakai remote chip untuk memaksa anak bilang sorry; ayah akhirnya bilang sorry. | kata sehari-hari jadi hukum; anak cadangan | baru |
| 2 | Tangled | uhjYl95nK3M | 21.28 | 11 | Memotong rambut = mati; kepang yang kusut menyatukan dua anak dan hanya bisa dipisah dengan memotong salah satu. | mekanik baru (kusut rambut sebagai ikatan) | baru |
| 3 | Old Souls | c6WMDv-vQ2c | 19.05 | 14 | Jiwa lama ingat kehidupan sebelumnya di umur 18; narator ternyata insinyur yang dibunuh ayahnya di luar angkasa. | trope: reinkarnasi + ingatan kehidupan lalu | daur |
| 4 | Spinning | _p8LvTLi4GU | 18.45 | 14 | Tiap orang hidup di gasing; gasing yang dihentikan jadi debu masuk ke pemenang; "suara" di dalam gasing ternyata suara narator sendiri. | trope: duel gasing (Beyblade) + suara batin | campuran |
| 5 | Stitched Together | MeSyYr4VRHM | 13.86 | 14 | Anak lahir setengah badan (kiri/kanan); dua yang saling cinta menyatu dengan garis emas; pasangan kaya dijahit dan dicat emas, hujan membongkar. | trope: belahan jiwa (soulmate) + mekanik setengah badan baru | campuran |
| 6 | Achoo! | uyetGJXuepA | 12.95 | 16 | Pasca-wabah; bersin sekali = dilempar ke luar tembok setelah "Bless you"; kebanyakan yang dibuang tidak sakit; ibu ternyata tertular. | trope: kota bertembok pasca-wabah; "bless you" sebagai vonis baru | campuran |
| 7 | 5 Second Rule | 4J9jkz03LyM | 11.25 | 16 | Benda di lantai 5 detik diambil lantai; piring kebal; narator turun ke bawah lantai menyelamatkan ayah. | pepatah sehari-hari dibuat harfiah | baru |
| 8 | The Girl In The Tower | 5OxjRPkkWMA | 10.34 | 11 | Melihat wajah gadis menara = melihat saat matimu; penjaga perahu menyembunyikan anaknya sendiri dan membunuh saksi. | trope: Rapunzel + ibu penculik | daur |
| 9 | Game Over | 412lMN2Z1ts | 10.01 | 15 | Kalah game = tersedot; tokoh game Apex sengaja kalah lalu bertukar tempat dengan pemain. | trope: terjebak di game / tukar tubuh | daur |
| 10 | The Potter | Vl38CWFF9UE | 7.13 | 8 | Semua orang dari tanah liat dan dibentuk tukang tembikar sampai dibakar umur 16; panas oven roti mengeraskan lebih dulu. | mekanik baru (tanah liat + panas) | baru |
| 11 | The Medication | p5zF93fK1Rw | 7.07 | 17 | Dokter keluarga membuat narator lumpuh dengan pil agar jantungnya utuh untuk anak dokter. | trope: Munchausen by proxy + panen organ | daur |
| 12 | Arms & Legs | fJe4GZR7vIU | 6.70 | 2 | Lahir hanya punya lengan atau kaki; anak berlengan digendong pasangan berkaki; boneka kayu meminjamkan kaki pasangan dan mengutuk yang menyimpannya lewat fajar. | trope: boneka terkutuk/monkey's paw; dunia setengah tubuh baru | campuran |
| 13 | Stolen Treasure | Tr-tOEWXCVI | 6.65 | 6 | Barang curian yang disembunyikan 7 tahun jadi sah milik pencuri (angka hitung mundur menyala); narator ternyata bayi curian dan pulang sendiri sebelum lonceng. | hukum baru dari pepatah "finders keepers"; anak curian | baru |
| 14 | Zeniths | ohWBYV0Nd2k | 6.42 | 15 | Anak bertarung dengan tim tiga monster; tetangga baik ternyata pemilik monster legendaris yang mengincar monster narator; kura-kura lemah menang. | parodi Pokémon | daur |
| 15 | Fruits & Veggies | Y0UoLqhnh9Q | 6.35 | 14 | Lahir buah atau sayur; bayi goblin raksasa memakan yang paling manis; sahabat wortel menandai tempat persembunyian dengan selai; brokoli melumuri diri cokelat. | trope: raksasa pemakan anak (dongeng) + kategori makanan baru | campuran |
| 16 | The Mars Project | 5G4Ze_X--hQ | 6.35 | 17 | 12 remaja di kubah uji Mars; udara sengaja dikurangi; pin nama = kamera; sahabat ternyata mata-mata. | trope: Truman Show / eksperimen rahasia | daur |
| 17 | Bad Karma | arfKgO3tQLE | 5.20 | 2 | Orang jahat bereinkarnasi jadi serangga; koin menukar nasib; nenek baik ternyata menipu narator agar menanggung nasibnya. | trope: karma/reinkarnasi + benda terkutuk | daur |
| 18 | Keep Swimming | 2HOEwWK429s | 5.17 | 4 | Berhenti berenang = mati; monster buta pendengar; "drummer" memancing; pasangan drummer ternyata dikorbankan. | trope: monster buta peka suara (A Quiet Place) + pengkhianat | daur |
| 19 | Senses | TIF6CRz5FgY | 5.05 | 17 | Tiap orang hanya punya satu indra (tubuhnya menunjukkan); ngengat raksasa mengejar cahaya; bukit mengirim lampu umpan ke kaum gelap. | mekanik satu indra baru + konflik kelas | campuran |
| 20 | Closing Storm | rWu0XI8iUi4 | 4.85 | 16 | Kota di dalam badai ungu yang mengecil tiap tahun; badai ternyata berhenti di cat garis terbaru; juru ukur korup. | meme game (lingkaran badai battle royale) dibuat harfiah + mekanik "badai ikut cat" baru | campuran |
| 21 | Family Faceoff | OMpp7L1T2oI | 4.68 | 8 | Kuis TV keluarga; tiga strike saat iklan = jadi debu dan jadi wajah "100 orang yang disurvei". | trope: kuis maut; "jadi bagian survei" baru | campuran |
| 22 | Ugly | -tZ70v_ORU4 | 4.68 | 15 | Ular emas "finder" mengambil benda tercantik tiap purnama; semua orang melumuri wajah dengan lumpur; dikalahkan lewat cermin. | trope: naga penimbun + jatuh cinta pada bayangan sendiri; aturan "harus jelek" baru | campuran |
| 23 | A Rotating World | hBRQZ70F-fw | 4.47 | 18 | Dunia bola yang selalu berguling sampai sisi terberat di bawah; orang kaya di dasar; "berat" ternyata anak-anak yang dirantai. | mekanik fisika baru + konflik kelas | baru |
| 24 | The League | AeYtq_m8Hl8 | 4.40 | 7 | Kekuatan super lahir dari hari terburuk dan cocok dengan harinya; perekrut ternyata merancang hari terburuk; kekuatannya membuat semua lupa. | mekanik baru (hari terburuk → kekuatan); penjahat perekrut | baru |
| 25 | Origami | 1rpouxziuWk | 4.27 | 15 | Dunia kertas berperang dengan lipatan; narator hanya bisa melipat pesawat kertas; dijadikan umpan oleh jenderal sendiri. | trope: si payah dengan satu keahlian; dunia kertas baru | campuran |
| 26 | Flavors | ZSNxvsoXAV8 | 4.18 | 10 | Lahir manis, pedas, atau asam (bau); pelukan memindahkan rasa; narator mencuri rasa manis sahabat lalu mengembalikannya. | mekanik baru (bau sosial berpindah lewat pelukan) | baru |
| 27 | The Mole | ml7stI0ljDg | 4.13 | 12 | Tiap tahun kota memilih satu orang lewat cap jempol tinta di punggung untuk tikus tanah buta yang mencium tinta basah; sahabat menukar posisi. | trope: undian pengorbanan (The Lottery) + mekanik tinta basah baru | campuran |
| 28 | Hexed | NMUYzlVO9-E | 3.81 | 13 | Dua keluarga penyihir berebut sihir tiap bulan merah; dua cucu bertukar tubuh; narator membuat keduanya kehilangan sihir. | trope: keluarga bermusuhan (Romeo & Juliet) + tukar tubuh | daur |
| 29 | Diagonal Love | mZeHYcFkNcs | 3.49 | 16 | Semua orang bidak catur; bishop putih dan hitam tak boleh bersentuhan; sahabat kuda menyembunyikan surat; lari diagonal. | trope: cinta terlarang (Romeo & Juliet) dengan aturan catur | campuran |
| 30 | Snake Tales | _ohndlUHEFI | 2.80 | 7 | Semua orang berekor ular dan berganti kulit setahun sekali; penjahat koboi memakai kulit orang lain; narator dibuang dan pulang mendapati "dirinya" di rumah. | trope: pemakai kulit (skinwalker) dalam latar koboi | campuran |
| 31 | Playground Plains | SckQoL0qjN8 | 2.75 | 9 | Anak hidup liar di taman bermain raksasa dan difilmkan seperti dokumenter alam; badai ternyata buatan produser. | parodi dokumenter alam + Truman Show | campuran |
| 32 | Oops! | Zm9RVXzR4Po | 2.68 | 17 | 500 tahun tanpa kesalahan; narator menjatuhkan bintang, makhluk kesalahan keluar; ayah memutus tali; kentut raksasa menyelamatkan. | trope: utopia sempurna + makhluk kekacauan; komedi | campuran |
| 33 | The Body Store | UNQ0EMOPtVc | 2.45 | 7 | Umur 18 membeli tubuh dewasa di toko; penjahit menyisakan dirinya di tiap tubuh dan mengambil alih tiap 10 tahun. | trope: perampas tubuh (body snatcher) | campuran |
| 34 | Finder's Keepers | QjNQDZ65k6I | 2.43 | 11 | Dunia es; danau memberi kubus es berisi benda; kakak yang tenggelam kembali sebagai anak-ikan dan ingin membawa narator. | trope: orang tenggelam kembali sebagai makhluk | campuran |
| 35 | The Machine | tl83ETIgU4c | 2.34 | 12 | Suku gurun pasca-bom menyembah mesin minuman sebagai Tuhan; "peminum" mengarang mimpi; narator jadi nabi palsu yang mengorbankan sahabat. | trope: kultus kargo / nabi palsu | daur |
| 36 | Skins | Vazct-xUKM0 | 2.21 | 14 | Kunci tubuh di leher; orang kaya "memakai" orang miskin; hukum menghukum tubuh; narator memakai si kaya untuk mengaku. | trope: perasukan tubuh + kelas (Get Out/Altered Carbon) | daur |
| 37 | Paper & Ink | rz88un4WtlA | 2.09 | 2 | Anak lahir kertas atau tinta; gambar anak tinta di anak kertas jadi nyata; pacar menggambar rantai agar narator tak bisa pergi; sungai menghapus semuanya. | trope: gambar yang jadi nyata; kategori kertas/tinta baru | campuran |
| 38 | Marbles | Wb65YXFMrXE | 1.93 | 6 | Semua orang tinggal di kelereng kaca di pulau awan yang bisa miring; kelereng raksasa jatuh dari langit; pulau ternyata arena main kelereng raksasa ("keeps"). | mekanik baru (permainan anak dibuat dunia) | baru |
| 39 | Hold Your Breath | dB6RtmH9rDc | 1.88 | 1 | Tiap orang hanya punya 1 juta napas (angka di dada); makhluk rawa menyimpan sisa napas korban; narator mencuri napas tak terbatas dan terjebak hidup di perut makhluk. | trope: jatah hidup berangka (In Time) + harga keabadian | campuran |
| 40 | Rats | OjoDV3PgnD0 | 1.75 | 9 | Peri gigi sebesar jempol membangun kota dari gigi anak karena tikus raksasa tak bisa menggigit enamel; sahabat mencungkil gigi tembok kota. | folklor (peri gigi) diberi mekanik ekonomi baru | baru |
| 41 | Ghosts | -TksAvtf-GI | 1.68 | 15 | Dunia labirin; hantu seprai membawa orang saat malam; bintang pelangi sekali pakai mengembalikan satu korban; twist: hantu = orang yang hilang. | trope: monster = manusia yang berubah | daur |
| 42 | The Stack | 9r-KlDJaLGE | 1.65 | 10 | Sembilan lantai cincin; kalau "above"-mu mati kau naik menggantikan hidupnya; kembar menukar gelang. | trope: hierarki vertikal (The Platform) + tukar kembar | daur |
| 43 | No Speaking | 43k_gN5KCEM | 1.47 | 3 | Bicara = jadi debu; monster takut cahaya; penjaga memalsukan debu untuk menutupi kelalaiannya. | trope: dunia sunyi + monster (A Quiet Place) | daur |
| 44 | The Upgrade | GEY1G8ewak8 | 1.38 | 2 | Lempar orang yang kau benci ke "rift", keluar versi yang lebih baik; anjing yang disiksa jadi raksasa tapi tetap sayang narator dan membalas pemiliknya. | trope: transformasi a la monkey's paw + anjing setia membalas | campuran |
| 45 | The Beanstalk | F-g3PMAjQ_A | 1.22 | 11 | Pohon kacang memanggil dengan suara orang tercinta; "ibu" di atas dibuat dari ingatan; nyanyian salah lirik membongkar. | trope: Jack & pohon kacang + peniru orang mati | daur |
| 46 | Smile! | uxqrY5sZROg | 1.08 | 11 | Silau putih di foto malam = masuk "grup chat" makhluk; hari ke-7 harus memotret orang lain untuk dikorbankan. | trope: kutukan berantai (The Ring/It Follows) + budaya ponsel | daur |
| 47 | Light Of Life | F6Fzt-SPAwY | 0.94 | 3 | Matahari meledak; lilin hanya bisa dinyalakan lilin lain; kakak mematikan lilin pelari lain demi lilin adiknya. | trope: dunia gelap + monster di luar cahaya; mekanik lilin warna-lapis baru | campuran |
| 48 | Rolling | 0Xt6fzpILhM | 0.74 | 2 | Berhenti berguling = jadi batu; patung diberi makan ke "grinder"; patung yang terus digulingkan hidup lagi. | mekanik baru (gerak terus atau mati), twist "orang dewasa tahu" | baru |

### 3.2 Trope yang didaur Gneef (dari 48)
- Tukar/rasuk tubuh: 5 (Game Over, Hexed, The Body Store, Skins, Snake Tales).
- Kelas/hierarki vertikal: 4 (The Stack, A Rotating World, Senses, Skins).
- Monster buta/sunyi (A Quiet Place): 2 (Keep Swimming, No Speaking).
- Eksperimen/tontonan rahasia (Truman Show): 2 (The Mars Project, Playground Plains).
- Benda terkutuk/monkey's paw/tawar-menawar: 3 (The Upgrade, Arms & Legs, Bad Karma).
- Reinkarnasi/karma: 2 (Old Souls, Bad Karma). Cinta terlarang (Romeo & Juliet): 2 (Diagonal Love, Hexed). Belahan jiwa: 1 (Stitched Together). Kuis maut: 1 (Family Faceoff). Undian pengorbanan: 1 (The Mole). Kutukan berantai: 1 (Smile!). Dongeng (Rapunzel, Jack): 2 (The Girl In The Tower, The Beanstalk). Parodi Pokémon: 1 (Zeniths). Lingkaran badai game: 1 (Closing Storm).
- Time loop dan "wish" klasik: 0. Gneef tidak memakai keduanya; "wish" hanya muncul di R6Rants (C16 The Granter).

### 3.3 Apakah kebaruan berkorelasi dengan views?
| label | n (umur ≥ 7 hr) | median views | ≥ 10 jt |
|---|---|---|---|
| baru | 8 | **5,80 jt** | 3 (Sorry, Tangled, 5 Second Rule) |
| campuran | 16 | 4,48 jt | 3 (Spinning, Stitched Together, Achoo!) |
| daur | 13 | 3,81 jt | 3 (Old Souls, The Girl In The Tower, Game Over) |

Spearman (daur 0 / campuran 1 / baru 2) vs views: **ρ +0,26, n = 37**, lemah dan tidak signifikan. Arahnya: premis baru sedikit lebih tinggi, tetapi trope lama yang dieksekusi kuat tetap bisa 10–19 jt (Old Souls 19,05 jt). Yang lebih membedakan hit adalah **hukum atas tindakan sehari-hari** (§2.3: median 10,0 jt vs 4,3 jt). Tiga premis "baru" teratas semuanya hukum sehari-hari (kata maaf, potong rambut, "5 second rule").

### 3.4 Tanda tangan keunikan tiap kanal (perangkat yang membuatnya dikenali)
**Gneef** (gelap, 2:15–2:58)
- "In this world," + "You see," (46/48 menurut grep; 47/48 di analisis lama).
- Narator tanpa nama (0/48).
- Sahabat/keluarga bernama 1–2 suku kata (Jace, Rosie, Ox, Tess…).
- Pengkhianatan + "Sorry"/"I'm sorry" di 14 video ("I'm sorry, Jonah." c6WMDv-vQ2c 1:26; "Sorry, somebody has to be the weight." hBRQZ70F-fw 1:58 → dibalik di 2:47).
- Kalimat akhir memakai ulang frasa tanam (44/48).
- Kata bunyi satu kata ("Click.", "Splash!").
- Humor jarang dan kering, sering keluar dari mulut penjahat.
- Dunia satu unsur (kertas, tanah liat, kelereng, catur).

**Rilo** (komedi pendek → "World")
- **Pemeran tetap lintas video**: Miss Fern (guru, 8 video), Pip (adik, 6), Officer Dunk (4), Tuck (sahabat, 4), Brax (perundung, 3), Old Gus (3), Mayor Busby (2). Pemeran ini muncul di 10 video 26 Okt–10 Nov; median 195 rb vs 92 rb untuk 35 video lain (bercampur era kanal, bukan bukti).
- Kalimat "Me? I'm …" (6 video): "Me? I'm the smallest kid in town." 5C0n2M3x598 0:41; "Me? 3 seconds. The worst in town." rnaYZtbLLhE 0:17.
- Daftar adaptasi kota yang absurd ("So, in our town, …", 4 video).
- Penutup tag satu kalimat yang membalik hukum.
- Era "World": narator pengecualian di kalimat 2 ("I was raised by nothing." Ec-bTH6lJ8c 0:02).

**SensBlox** (188–210 wpm, hangat)
- "My name is Sens." di C29 0:30 dan C30 0:27 (narator bernama, sama di dua video).
- "And there's only one rule." + "But here's the weird part." (C29 0:22/0:25, C30 0:17/0:19).
- Pepatah mentor diulang lalu jadi kunci: "Water puts out fire. Fire boils water. Together they make something new." C30 0:38 → 1:25.
- Kelemahan narator menyelamatkan semua (kerang, lumpur, insang).
- Akhir komunal ("Now everybody wants to be Mud Boy." C30 2:02).

**R6Rants** (komedi-twist)
- Refrein lintas video "Almost. Almost. Almost." (C16 0:24 dan 1:12; C17 1:31). Ini catchphrase kanal, bukan hanya catchphrase tokoh.
- Angka lucu (level 9,000; "since 1974"; "Banned since 1950").
- Referensi anime (Bankai, Gear 5, Domain expansion, "Nah, I'd win").
- Kalimat kakek ditafsir ulang di akhir: "He just never said it had to be cardboard." C16 2:24.
- Celah/paradoks sebagai klimaks.

### 3.5 Risiko aturan repo membuat salinan
1. **Format G v2 meniru tanda tangan Gneef, bukan hanya fungsinya.** Yang diwajibkan antara lain:
   - "In this world," + "You see," pada 1,5–6 dtk (§15.1);
   - "My best friend <Nama 1–2 suku kata>" + rutinitas berdua (beat 5);
   - "Then one…/Until one…" (beat 6), "Wait," (beat 7), "Okay, think." (beat 10);
   - bentuk penutup "Sorry, <Nama>. <kalimat si pengkhianat>." (beat 12).

   Itu justru perangkat yang membuat Gneef dikenali (§3.4). Video kita akan terdengar seperti Gneef tanpa Gneef. §12.1 sendiri mencatat video yang "terlihat seperti punya orang lain tidak didorong".
2. **Contoh premis di repo dekat dengan premis yang sudah ada.**
   - "Full Moon 🌕" (`analisis-naskah-48-gneef.md` §9.3: bulan menampilkan rahasia) berbagi inti "rahasia terbongkar" dengan R6Rants Mice (9,27 jt).
   - "Bells 🔔" memakai kata judul yang sama dengan Rilo "Ninth BELL" dan "sorry ditulis di tangan" yang menggemakan "Sorry ⚡️".
   - Keduanya lolos larangan meniru kalimat, tetapi belum diuji dengan cek judul/premis §12.2.
3. **Template 12 beat dengan persentase ketat** (twist 53–68%, pembalikan 81–91%) akan membuat semua video kita berbentuk sama. Gneef sendiri bervariasi:
   - twist 39–80%;
   - Sorry memakai twist di 34% dan hasilnya 21,6 jt.
4. **"Pengkhianatan + I'm sorry" (30/48) dijadikan pilihan twist nomor satu.** Kalau dipakai tiap video, penonton bisa menebak twist sejak sahabat diperkenalkan.
5. Daftar 12 beat tidak punya langkah "uji trope". §12.2 hanya meminta cek judul, tidak cek **mekanik**. Judul baru dengan mekanik lama tetap salinan.
6. Varian G-U (§15.8) menyalin rumus Rilo "<Benda> World". Seri dengan pola judul yang sama di kanal kita akan dibaca sebagai tiruan Rilo.

Usulan perbaikan: wajibkan **fungsi** beat, bukan kata pemicunya. Untuk kata khas, pakai milik Arka sendiri:
- pembuka khas Arka sebagai ganti "You see,";
- "Noted." sebagai ganti "Okay, think.";
- refrein kanal sendiri sebagai ganti "Almost. Almost.".

### 3.6 Daftar cek "premis original" (semua harus lulus)
1. **Uji satu kalimat:** tulis premis dalam 1 kalimat ≤ 20 kata tanpa nama. Kalau kalimat itu bisa diisi judul film/dongeng/game terkenal ("seperti A Quiet Place tapi…"), premis = daur. Ganti mekaniknya, bukan latarnya.
2. **Uji mekanik:** sebutkan 1 aturan fisik dunia yang belum ada di §3.1/§3.2 (48 Gneef), 45 Rilo, C16–C33. Cocokkan kata kerja inti (berhenti/mengucap/menukar/menyentuh/memotong) dan benda inti. Sama keduanya dengan satu video = buang.
3. **Uji judul:** cari judul 1–3 kata kita + "roblox" dan + "in this world" di YouTube dan TikTok. Ada Short ≥ 100 rb dengan kata judul yang sama = ganti judul **dan** cek premisnya (§12.2: ide yang sudah ada dibuang).
4. **Uji sehari-hari:** hukum harus menyentuh tindakan yang penonton lakukan hari ini (minta maaf, bersin, potong rambut, makan, tidur, foto, PR). Kalau tidak, butuh gambar dunia yang spektakuler setara C29.
5. **Uji twist tak tertebak:** bacakan beat 1–6 ke orang lain, minta 3 tebakan twist. Kalau salah satu tepat, ganti tipe twist. Pengkhianatan sahabat maksimal 1 dari 3 video berturut-turut.
6. **Uji tanda tangan sendiri:** naskah memakai minimal 2 perangkat milik kita (pembuka Arka, "Noted.", pinTap, pemeran tetap kita, refrein kanal kita) dan **0** frasa khas kanal lain ("You see," wajib Gneef, "Almost. Almost.", "My name is Sens", "But here's the weird part", "Me? I'm…" sebagai pembuka gag).
7. **Uji lokal:** 1 unsur yang hanya kita punya (benda, makanan, permainan, atau tempat Indonesia yang tetap bisa dipahami global). Contoh bentuk: hukum atas "gotong royong", "ronda", atau "jam karet" dibuat harfiah.
8. **Uji tanam lucu → bayar:** ada 1 lelucon/benda di 25% awal yang menjadi solusi atau penutup (§1.5 aturan 6). Ini membuat cerita terasa dirancang, bukan dirakit dari template.

---

## 5. Skor cakupan repo sekarang (1–10) dan yang kurang

Dinilai dari PLAYBOOK §1–§15, STYLE_GUIDE, dan dua analisis audit 22 Des. Skor = seberapa lengkap, terukur, dan bisa langsung dipakai penulis naskah.

| aspek | skor | yang sudah ada | yang kurang (diisi dokumen ini) |
|---|---|---|---|
| Narasi | 7 | wpm per format, kata/kalimat, rasio you/I, pita pitch per mood, kalimat ≤ 3 kata, bunyi sebagai kalimat | Tempo per desil (datar sampai twist, **melambat 4–15% di 10% akhir**); tidak ada perlambatan di twist; jeda di 70–90%; batas kata emosi ≤ 1/100; distribusi panjang kalimat lintas kanal |
| Cerita | 8 | 12 beat Format G, taksonomi twist, tanam-bayar, posisi beat, varian G-U | Variasi posisi twist (Gneef 34–80%) belum ditegaskan sebagai izin; rotasi tipe twist; trope map 48 premis |
| Hook | 7 | Bank rumus §2, bentuk hook §14, aturan Format G (kalimat 1 ≤ 3,5 dtk, "You see," ≤ 6 dtk, akibat ≤ 10 dtk) | Tabel tipe hook vs views lintas 100 video; sinyal **hukum tindakan sehari-hari** (10,0 vs 4,3 jt); bukti tandingan hook panjang (C29 25 kata, 38,6 jt); 10 hook terbaik dengan alasan |
| Jokes/humor | **3** | Kata "lelucon deadpan" di beat 3, Format B komedi absurd, refrein lucu→sedih (opsi), "kelemahan lucu" §12.4 | Belum ada angka kepadatan, posisi, tipe, hubungan dengan twist, aturan per format, dan contoh terbaik. Dokumen ini menambah 472 lelucon berkode, 1,0–2,3/menit untuk Format G, 5–9/menit untuk komedi pendek, zona bebas lelucon 70–85%, CB/IR saja sesudah pembalikan akhir |
| Keorisinilan | 5 | §12.2 cek judul vs kanal besar, "copy the structure, never the story", larangan meniru kalimat/premis Gneef, catatan peniru 1–2 rb views | Uji mekanik (bukan hanya judul), peta trope 48 premis, label baru/campuran/daur vs views, 8 uji premis original; risiko contoh "Full Moon" dan "Bells" belum dicek |
| Keunikan | 5 | Identitas Arka (wajah, "//", "Noted.", pinTap), suara sendiri, pemeran/semesta bersama §14 | Analisis tanda tangan 4 kanal; aturan repo masih mewajibkan frasa khas Gneef ("You see," dsb.) sehingga video kita bisa terbaca tiruan; belum ada pemeran tetap Arka (guru, adik, perundung) dan refrein kanal sendiri |

Prioritas perbaikan untuk menuju 10/10:
1. Tambah bagian **Humor** ke PLAYBOOK (aturan §1.5 dokumen ini) dan checklist SKILL (jumlah lelucon per menit, posisi, 1 tanam lucu → bayar).
2. Ubah §15 agar beat wajib berupa **fungsi**. Ganti "You see," / "Okay, think." / "Sorry, <Nama>." dengan versi khas Arka.
3. Tambah **uji mekanik + 8 uji premis** (§3.6) ke §12.2, dan jalankan pada contoh "Bells" dan "Full Moon" sebelum dipakai.
4. Tambah ke STYLE_GUIDE narasi: perlambat 10% akhir, jeda dramatis 1–2 di 70–90%, tanpa perlambatan di twist.
5. Buat **pemeran tetap Arka** (3–5 tokoh pendukung yang muncul lintas video) dan satu refrein kanal. Rilo memberi sinyal, tetapi bercampur era kanal; uji A/B.
6. Bukti yang masih lemah dan perlu data, bukan tafsiran:
   - audio asli untuk jeda/intonasi (dokumen ini hanya memakai teks);
   - coding humor dan kebaruan oleh pembaca kedua;
   - umur video ≥ 14 hari untuk video Desember.

---

## Ringkasan angka kunci
- **Humor**:
  - 472 lelucon di 100 video (Gneef 204, Rilo 211, SensBlox 15, R6+Xenost 42).
  - Per menit: Gneef 1,4, Rilo 1,8, SensBlox 2,5, R6 5,3, Xenost 14,6.
  - Tidak berkorelasi dengan views (ρ +0,07 Gneef, +0,05 Rilo).
  - Hit Gneef ≥ 10 jt: 0,37–2,28/menit (median 1,07), lelucon pertama ±42 dtk.
  - 66–76% lelucon sebelum twist; lembah di 70–80% durasi; sesudah pembalikan akhir hanya CB/IR (19/48 video Gneef).
- **Hook**:
  - Kalimat 1 median 12 kata, selesai 2,5 dtk; panjang tidak berkorelasi (ρ ≈ 0).
  - Hukum atas tindakan sehari-hari: Gneef median 10,0 jt (n = 9) vs 4,3 jt (n = 28).
  - Syarat maut "if you ever X, you die": 2 dewasa, keduanya ~20 jt.
  - Video terbesar (C29, 38,6 jt) memakai kalimat 1 sepanjang 25 kata.
- **Keorisinilan**:
  - 48 premis Gneef: baru 11, campuran 21, daur 16.
  - Dewasa: median 5,80 / 4,48 / 3,81 jt; ρ +0,26 (lemah).
  - Trope terbanyak: tukar/rasuk tubuh 5, kelas vertikal 4.
- **Narasi**:
  - 7 kata/kalimat (Q1–Q3 4–11); 12–24% kalimat ≤ 3 kata; kalimat ≥ 21 kata hanya 2–3%.
  - "you" 2,8 → 0,6 per 100 kata sesudah 25% awal.
  - Kata emosi median 0,5 per 100 kata; tanya median 0–1 per video.
  - Tempo datar sampai twist; 10% akhir lebih lambat di 72/100 video (Gneef −4%, Rilo −5%, SensBlox −14%, R6 −17%).
- **Skor repo**: narasi 7, cerita 8, hook 7, jokes 3, keorisinilan 5, keunikan 5.
