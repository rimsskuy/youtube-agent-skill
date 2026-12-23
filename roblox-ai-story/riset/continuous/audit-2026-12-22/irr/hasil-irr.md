# Uji reliabilitas antar-penilai (IRR): jokes, premis, hook, posisi twist — 23 Des 2026

Penilai 1 (c1) = coding yang ada di repo (`audit-2026-12-22/jh/jokes.tsv`, `premis.tsv`, `hooks.json`, Lampiran C `analisis-naskah-48-gneef.md`, tabel §1 `analisis-naskah-45-rilo.md`).
Penilai 2 (c2) = saya, coding ulang dari transkrip `riset/continuous/transkrip/C34-*.txt` dan `C35-*.txt`.

File:
- `/tmp/audit/irr/sample.txt` — sampel acak (`random.Random(42).sample`: 12 dari 48 Gneef, lalu 8 dari 45 Rilo, daftar ID diurutkan dulu).
- `/tmp/audit/irr/coder2.tsv` — semua kode c2 (kolom: kind, id, kanal, m:ss, kode, catatan). kind = dur, hook, nov, twist, rev, joke, twistm.
- `/tmp/audit/irr/scripts/compare.py` — perbandingan (hasil mentah: `compare_out.txt`, `joke_stats.json`).

Sampel: Gneef — Zeniths, 5 Second Rule, Ugly, Hexed, The Upgrade, Light Of Life, The Mars Project, No Speaking, Old Souls, Game Over, A Rotating World, Marbles. Rilo — Say Someone's Name, Ninth Bell, Worst Egg, Empty Lantern, Scarecrow, Cave World, Never Stop Digging, Zero Kill Knight.

## 0. Kebutaan coding: tidak sempurna (wajib dibaca)
Saya hanya membaca bagian definisi/codebook, tetapi beberapa label c1 ikut terlihat:
- `head` pertama pada `jokes.tsv` dan `premis.tsv` menampilkan baris Ugly (2 lelucon DU di 0:20 dan 0:36, label premis "campuran").
- §2.1 codebook hook memakai 5 Second Rule (d) dan Old Souls (c) sebagai contoh; §2.3 menyebut Zero Kill = k.
- §3.2 ("trope yang didaur") dan §3.3 menyebut nama video per trope dan per label. Akibatnya **10 dari 12 label premis Gneef di sampel tidak buta** (hanya Light Of Life dan Marbles yang bersih).
- Tabel §1.1 menyebut Light Of Life tanpa lelucon; §3.1 menyebut twist Light Of Life 39%; codebook humor memakai "They pay me really well." sebagai contoh.

Semua baris yang terkena saya tandai `[TERKONTAMINASI]` di `coder2.tsv`. Untuk jokes dan hook saya juga menghitung ulang tanpa video yang terkena (§1, §3). Untuk premis, kebocoran membuat kappa yang ada menjadi **batas atas**: kesepakatan yang sebenarnya kemungkinan lebih rendah.

Perbedaan teknis: c1 mencatat m:ss = awal segmen panel; c2 menginterpolasi di dalam segmen. Lelucon dianggap cocok bila jaraknya ≤ 1 segmen panel (segmen 4–8 dtk), dipasangkan satu-satu dengan pasangan terdekat.

## 1. Deteksi lelucon

| kelompok | c1 | c2 | cocok | presisi* | recall* | F1 |
|---|---|---|---|---|---|---|
| Gneef (12) | 48 | 41 | 35 | 0,85 | 0,73 | 0,79 |
| Rilo (8) | 23 | 30 | 21 | 0,70 | 0,91 | 0,79 |
| Semua (20) | 71 | 71 | 56 | 0,79 | 0,79 | **0,79** |
| tanpa Ugly + Light Of Life (terkontaminasi) | — | — | 52 | 0,78 | 0,78 | 0,78 |

\*c1 sebagai acuan: presisi = cocok / lelucon c2, recall = cocok / lelucon c1.

Jumlah sama (71 vs 71), tetapi 15 lelucon hanya dicatat c1 dan 15 hanya dicatat c2. Polanya sistematis:
- **Hanya c1 (15):** kalimat deskripsi yang manis/meremehkan, yang c1 hitung DU: "a little fire pup about the size of a loaf of bread" (Zeniths 0:28), "a gray fluffball named Biscuit who sleeps on his counter all day" (0:59), "my baby shoes… way too small for me now. I left them." (5 Second Rule 1:46), "They were real now, and they remembered me." (Game Over 0:43). Juga 4 baris di The Upgrade (1:12, 1:27, 1:37, 2:05) dan "It's a glitch." (Game Over 1:34, dikode MR).
- **Hanya c2 (15):** baris penutup callback/ironi yang lebih haru daripada lucu: "Now he's playing as me." (Game Over 2:56), "You always go left when you panic… Six years, every single time." (2:39), "Ren taps my forehead. Eyes on the water." (Ninth Bell 2:24), "Nobody looked twice at me…" (Worst Egg 2:10); deadpan penjahat ("If they eat him, we know he lied." Zero Kill 1:15); dan satu gag yang c1 hitung satu tetapi saya pecah dua (Pip: "I'm out of the bath" / "My bike keeps going without me").
- Pemecahan berbeda: c1 memisah "eat with one hand under our plates" (0:08 AL) dan "nobody… has ever sat on the floor. Not once." (0:16 DU); saya menggabungnya jadi satu.

Jumlah lelucon per video berbeda ≥ 2 hanya di 3/20 video: The Upgrade (c1 5, c2 2), 5 Second Rule (6/4), Zero Kill (2/4). Light Of Life sepakat 0/0; Scarecrow 0 vs 1.

## 2. Tipe lelucon (hanya pada 56 pasangan yang cocok)

| skema | kappa Cohen | setuju mentah |
|---|---|---|
| 9 tipe (DU AL CB SC CN MR IR SD OT) | **0,58** (Gneef 0,52; Rilo 0,66) | 0,64 |
| 5 kelompok (DU+IR, AL, SC+SD, CB, lain) | 0,70 | 0,77 |

Ketidaksepakatan terbanyak (c1 → c2): DU→AL 3, SC→SD 3, SC→DU 3, IR→DU 2, lalu masing-masing 1: AL→DU, SD→SC, DU→IR, DU→CB, IR→CB, SC→OT, CB→OT, CB→DU, DU→OT. Batas DU/IR/AL dan SC/SD adalah sumber utama.

Komposisi tipe di sampel Gneef: c1 DU 15, SC 10, CB 8, AL 6, IR 5; c2 CB 12, DU 8, AL 7, SC 5, IR 5. Klaim terbitan "deadpan 27% = tipe terbanyak Gneef" **bergantung pada penilai**. Di c2, callback yang terbanyak.

## 3. Tipe hook (kalimat 1–2), n = 20

| | kappa | setuju |
|---|---|---|
| semua 20 | **0,87** | 0,90 |
| tanpa 3 yang terkontaminasi (5 Second Rule, Old Souls, Zero Kill) | 0,83 | 0,88 |

Hanya 2 yang beda: Zeniths (c1 e, c2 h: "the luckiest thing… is finding the zenith" bisa dibaca sebagai struktur dunia atau misteri benda) dan Empty Lantern (c1 g, c2 e: "when your grandparent dies, their ghost moves into your lantern"; apakah pewarisan saat kematian termasuk "ritual/umur"?).

## 4. Kelas kebaruan premis (hanya Gneef; c1 tidak memberi label premis Rilo), n = 12

| | nilai |
|---|---|
| kappa (3 kelas) | 0,62 (batas atas, lihat §0) |
| kappa berbobot linear (daur < campuran < baru) | 0,70 |
| setuju mentah | 9/12 |
| sebaran c1 | daur 6, campuran 3, baru 3 |
| sebaran c2 | daur 4, campuran 6, baru 2 |

Beda: Hexed (c1 daur, c2 campuran), No Speaking (daur/campuran), A Rotating World (baru/campuran). Walaupun §3.2 menyebut trope ketiga video itu, saya tetap tidak setuju. Masalahnya ada di definisi: "trope dikenal + mekanik baru" bisa jatuh ke daur maupun campuran, tergantung mana yang dianggap "inti". c1 condong ke "daur", c2 ke "campuran". Untuk Rilo, kode c2 ada di `coder2.tsv` (campuran 6, daur 1, baru 1) tanpa pembanding.

## 5. Posisi twist dan pembalikan akhir

Selisih mutlak rata-rata (MAD), dalam poin persen durasi:

| ukuran | Gneef (12) | Rilo (8) | semua |
|---|---|---|---|
| twist, c2 = "twist/reveal pertama" | 11,2 (median 8,0) | 8,6 (median 4,1) | **10,2**; ≤ 10 poin di 14/20 |
| twist, c2 = "twist utama" (alternatif yang saya catat di kolom catatan sebelum melihat c1, 4 video) | 8,3 | 4,4 | **6,7**; ≤ 10 poin di 16/20 |
| pembalikan akhir (c1 hanya punya untuk Gneef) | 5,9 (median 4,9) | — | — |

Selisih besar muncul hanya pada video yang punya lebih dari satu pengungkapan:
- Game Over: c1 77% (Apex mengaku 2:16) vs c2 33% ("Who's driving me now?" 0:59).
- The Mars Project: c1 64% (pengkhianatan Ivy) vs c2 41% (pin = kamera 1:05). Dengan alternatif "twist utama" c2 menjadi 64%, sama dengan c1.
- Zero Kill Knight: c1 71% (dia memberi makan monster) vs c2 36% (Bram berkhianat 0:51). Dengan alternatif c2 menjadi 71%, sama.
- A Rotating World 64 vs 46, No Speaking 48 vs 38, Say Someone's Name 75 vs 60.

Pembalikan akhir: c2 selalu sedikit lebih akhir (median +5 poin). Saya mengambil saat hasilnya benar-benar berbalik, misalnya "The tapping is back" atau saat pintu dikunci; c1 sering mengambil awal klimaks. Contoh: 5 Second Rule c1 73% vs c2 88%, Hexed 79 vs 89.

## 6. Angka terbitan dihitung ulang pada sampel

| angka terbitan (korpus penuh) | c1 di sampel | c2 di sampel | kesimpulan bertahan? |
|---|---|---|---|
| Gneef lelucon/menit median 1,4; aturan 1,0–2,3 | 1,27 | 1,15 | **Ya**. Dua penilai sama-sama di dalam pita |
| Gneef lelucon/video median 4 | 3,5 | 3,0 | Ya (sedikit lebih rendah di sampel) |
| Rilo lelucon/menit median 1,8 | 0,84 | 1,45 | **Tidak pasti**. c2 +73%; sampel didominasi video "World" panjang |
| Gneef lelucon pertama median 15 dtk | 24 | 24 | Penilai sepakat; sampel lebih lambat dari korpus |
| lembah 70–80% durasi | 1 dari 48 | 1 dari 41 | **Ya** |
| 66% lelucon Gneef sebelum twist; aturan 60–70% | 60% | 49% (twist pertama) / 49% (alternatif) | **Melemah**. Lebih jujur ditulis "sekitar separuh sampai dua pertiga" |
| sesudah pembalikan akhir hanya CB/IR | 11/13 CB/IR | 11/11 CB/IR | **Ya** untuk tipe |
| 19/48 video punya lelucon sesudah pembalikan akhir | 8/12 (67%) | 10/12 (83%) | **Perlu cek**: jauh di atas 40%, bahkan dengan data c1 sendiri |
| twist utama Gneef median 61%, pita 53–68% | 60% | 54% (utama) / 49% (pertama) | **Ya, dengan syarat** definisi "twist utama". Reveal pertama jatuh sekitar 40–50% |
| pembalikan akhir median 86% | 85% | 89% | Ya (±4 poin) |
| Rilo twist median | 66% | 65% (utama) / 62% (pertama) | Ya |
| korelasi kebaruan vs views ρ +0,26 (lemah) | — | sebaran label berubah (campuran 3 → 6) | Kesimpulan "kebaruan bukan penentu" bertahan; hitungan per label tidak andal |

## 7. Ketidaksepakatan yang perlu diperbaiki di codebook
1. **Ambang "lelucon".** Tulis uji eksplisit: hitung hanya bila kalimat punya inkongruitas/punchline yang membuat pendengar tersenyum. Deskripsi manis ("loaf of bread", "sleeps on his counter all day") tidak dihitung kecuali ada pembalikan. Putuskan juga aturan untuk **baris penutup callback yang haru** ("Now he's playing as me.", "Eyes on the water."): hitung sebagai CB, atau kode terpisah "penutup-gema" yang tidak ikut menghitung kepadatan humor. Ini sumber 2/3 ketidaksepakatan deteksi.
2. **Satuan lelucon.** Satu gag beberapa kalimat dengan satu punchline = 1. Daftar contoh paralel ("I'm out of the bath / My bike keeps going") = 1 per punchline atau 1 per daftar. Pilih salah satu dan beri contoh.
3. **Urutan prioritas tipe** bila tumpang tindih: CB (memakai ulang tanaman) > AL (akibat langsung hukum) > SD (sasaran = narator) / SC (sasaran = tokoh lain) > IR (pembalikan harapan) > DU (nada datar saja) > OT. Ini menyelesaikan DU↔AL, SC↔SD, IR↔DU.
4. **MR** hanya untuk rujukan meme/anime/internet yang eksplisit. "It's a glitch." bukan meme.
5. **Deadpan penjahat** ("Funny theory, kid. Go home.", "Stone farms, kid. Next."): c1 SC, c2 DU. Tetapkan satu (usul: DU, karena aturan §1.5 nomor 7 memang membahas deadpan penjahat).
6. **Kebaruan premis.** Uji yang bisa diulang: ceritakan premis dalam satu kalimat tanpa mekanik barunya. Kalau konflik inti dan twist masih berjalan sebagai cerita trope yang dikenal → daur. Kalau mekanik baru yang menggerakkan konflik/twist → campuran. Baru = tidak ada trope di inti. Sertakan daftar trope tertutup dengan 1 contoh per trope. Coding harus buta views dan dua penilai.
7. **Twist.** Catat dua kolom: (a) reveal pertama (pertama kali pemahaman tentang hukum/tokoh berbalik) dan (b) twist utama (reveal yang paling membalik makna, penentu: yang dirujuk judul/penutup). Pakai m:ss awal segmen. Video dengan ≥ 2 reveal (Game Over, Mars, Zero Kill) harus diberi catatan.
8. **Pembalikan akhir** = saat hasil akhir benar-benar berbalik, bukan awal klimaks. Isi juga untuk Rilo (sekarang kosong).
9. **Hook g vs e:** g hanya untuk ulang tahun/ritual umur. Pewarisan saat kematian (Empty Lantern) = e. "Hal paling beruntung = menemukan X" = h bila X adalah makhluk/benda tunggal yang misterius.

## 8. Vonis per aspek

| aspek | metrik | vonis |
|---|---|---|
| tipe hook | κ 0,87 (0,83 bersih) | **andal** |
| posisi pembalikan akhir (Gneef) | MAD 5,9 poin | **andal** (bias +5 poin dari definisi) |
| posisi twist | MAD 10,2 (reveal pertama) / 6,7 (twist utama) | **perlu hati-hati**: median aman ±5 poin, angka per video tidak aman di video multi-reveal |
| deteksi lelucon | F1 0,79 | **perlu hati-hati**: kepadatan Gneef stabil; kepadatan Rilo bisa berbeda ±70% antar penilai |
| tipe lelucon | κ 0,58 (9 tipe) / 0,70 (5 kelompok) | **perlu hati-hati**: persentase per tipe (mis. "deadpan 27%") tidak andal; pakai 5 kelompok |
| kebaruan premis | κ 0,62 / berbobot 0,70, n = 12, sebagian besar tidak buta | **tidak andal** sebagai hitungan per label sampai definisi §7.6 dan coding buta diulang; kesimpulan arah ("kebaruan bukan penentu views") tetap boleh |

Batas uji ini: n kecil (20 video, 12 untuk premis), satu penilai kedua, dan kebocoran label di §0. Kappa premis dan hook adalah batas atas.
