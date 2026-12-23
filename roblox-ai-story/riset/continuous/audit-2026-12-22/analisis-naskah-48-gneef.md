# Analisis naskah 48 Short Gneef (C34): angka, kerangka, twist, penutup, resep "Format G v2"

Dibuat 22 Des 2026. Sumber: 48 transkrip di `roblox-ai-story/riset/continuous/transkrip/C34-*.txt` (panel "Show transcript" YouTube, ASR, tag [music] dibuang). Semua 48 transkrip dibaca utuh, lalu dihitung dengan Python (`audit-2026-12-22/ga/parse.py`, `analyze.py` … `analyze6.py`; coding manual di `audit-2026-12-22/ga/coded.py`, catatan baca di `audit-2026-12-22/ga/notes1.md`).

**Cara baca angka.**
- "min / median / maks" selalu dalam urutan itu.
- Waktu m:ss diambil dari awal segmen panel, lalu diinterpolasi per kata. Akurasinya ±1 segmen, sekitar 4–8 dtk.
- % = persen dari durasi pemutar.
- Jumlah kalimat bergantung pada tanda baca otomatis YouTube, jadi angka kalimat dan rata-rata panjang kalimat hanya perkiraan.
- Tanda kutip di ASR tidak konsisten. Kolom "kutip" adalah batas bawah, jadi saya juga menghitung kata kerja ujaran (said/whispered/yelled…).
- Posisi beat, jenis twist, dan kelas penutup adalah **coding manual saya** (tafsiran yang konsisten untuk 48 video), bukan hitungan mesin.
- **Umur video**: 11 dari 48 baru berumur < 7 hari saat dibaca, jadi views-nya belum final: Arms & Legs, Stolen Treasure, Bad Karma, Keep Swimming, Paper & Ink, Marbles, Hold Your Breath, No Speaking, The Upgrade, Light Of Life, Rolling. Ditandai * di tabel.

Koreksi data audit sebelumnya: di `tabel ringkasan batch B (sesi audit)`, Senses 🦋 ditulis "You see," = yes. Transkripnya berbunyi "You can either see, hear…", jadi **Senses tidak memakai "You see,"**. Hasilnya 47/48, bukan 48/48.

---

## 1. Angka per video dan distribusinya

### 1.1 Distribusi 48 video, top 12 vs bottom 12 menurut views

| fitur | 48 video | top 12 | bottom 12 (7 dari 12 berumur < 7 hari) |
|---|---|---|---|
| durasi (dtk) | 135 / 161 / 177 | 135 / 163,5 / 177 | 143 / 153 / 176 |
| kata | 636 / 727 / 793 | 654 / 741 / 785 | 636 / 695 / 793 |
| wpm | 233,9 / 267,9 / 292,9 | 259,0 / 270,6 / 290,7 | 247,2 / 270,8 / 292,9 |
| kalimat (ASR) | 55 / 84,5 / 119 | 58 / 93,5 / 119 | 55 / 71 / 92 |
| rata-rata kata per kalimat | 6,2 / 8,6 / 11,6 | 6,2 / 8,1 / 11,4 | 7,7 / 9,8 / 11,6 |
| porsi kalimat 1–3 kata | 3% / 13,5% / 29,5% | 3% / 14,3% / 25% | 4% / 11,3% / 21% |
| kalimat tanya | 0 / 1 / 6 | 0 / 1 / 6 | 0 / 0 / 3 |
| pasangan kutip (batas bawah) | 0 / 3 / 14 | 0 / 2,5 / 10 | 1 / 4,5 / 14 |
| kata kerja ujaran (said, whispered…) | 1 / 7,5 / 17 | 4 / 9,5 / 17 | 1 / 6,5 / 15 |
| angka digit | 0 / 2 / 11 | 0 / 2 / 10 | 0 / 1 / 11 |
| kata bilangan (one, two, first…) | 3 / 10 / 28 | 6 / 10,5 / 20 | 3 / 11,5 / 23 |
| orang pertama (I/me/my…) | 21 / 41 / 71 | 36 / 53,5 / 68 | 25 / 39,5 / 71 |
| orang kedua (you/your…) | 2 / 9 / 30 | 2 / 11,5 / 30 | 2 / 8,5 / 14 |
| "You see," | 0 / 1 / 1 | 1 / 1 / 1 | 1 / 1 / 1 |
| "but" (semua) / "But" pembuka kalimat | 0/3/7 dan 0/1/3 | 0/3/7 dan 0/1/3 | 0/3/6 dan 0/1/3 |
| "then" (semua) / "Then" pembuka kalimat | 0/4/12 dan 0/4/8 | 3/4,5/7 dan 2/4/7 | 2/6/11 dan 1/4/8 |
| "Then one…" / "Until one…" | 0 / 0,5 / 5 | 0 / 1 / 3 | 0 / 1 / 5 |
| "every" | 2 / 6 / 14 | 3 / 6 / 9 | 3 / 4,5 / 8 |
| "nobody/never" | 0 / 4 / 14 | 1 / 4,5 / 11 | 0 / 4,5 / 7 |
| "you" per 100 kata, 25% awal | 0,5 / 2,9 / 7,9 | 0,5 / 2,9 / 7,9 | 0,6 / 3,6 / 4,6 |
| "you" per 100 kata, sisa video | 0 / 0,6 / 2,7 | 0,2 / 0,7 / 2,7 | 0 / 0,4 / 1,4 |
| "I/my" per 100 kata, 25% awal | 0 / 2,3 / 9,4 | 0,5 / 3,8 / 9,4 | 0 / 2,2 / 7,3 |
| "I/my" per 100 kata, sisa video | 2,8 / 7,2 / 11,7 | 6,0 / 8,4 / 10,7 | 3,9 / 6,5 / 11,7 |

Ringkasan per penanda di 48 video (jumlah / video yang memakainya):
- "You see," 47 kali di 47 video (tidak ada di Senses).
- "Then one/Until one" 32 kali di 24 video.
- "my best friend" atau "best friend" 32 kali di 24 video.
- "Wait," di 12 video, "Okay, think" di 4 video.
- "sorry" 26 kali di 16 video.
- "Turns out" 2 kali (Old Souls, Origami, keduanya di kalimat terakhir).
- "And the creepy part" 1 kali (Old Souls 0:08). Tidak ada "weird part".
- "My name" 4 kali, tetapi **tidak satu pun berupa "My name is <narator>"**. Satu-satunya pemakaian sebagai nama diri adalah twist: "My name used to be Jonah" (Old Souls 1:34).
- Total orang pertama 2.123 vs orang kedua 445.

Tafsiran: "you" dipakai sebagai "kamu umum" untuk menjelaskan hukum di 25% awal (median 2,9 per 100 kata), lalu hampir hilang (0,6). Setelah itu cerita berganti menjadi "aku" (7,2 per 100 kata).

### 1.2 Angka per video
Tabel lengkap 48 baris (views, umur, durasi, kata, wpm, kalimat, panjang kalimat, fragmen, tanya, kutip, digit, aku, kamu) ada di **Lampiran A**. Kelompoknya:
- Top 12 menurut views: Sorry 21,56 jt, Tangled 21,28, Old Souls 19,05, Spinning 18,45, Stitched Together 13,86, Achoo! 12,95, 5 Second Rule 11,25, The Girl In The Tower 10,34, Game Over 10,01, The Potter 7,13, The Medication 7,07, Arms & Legs* 6,70.
- Bottom 12: Rolling* 0,74, Light Of Life* 0,94, Smile! 1,08, The Beanstalk 1,22, The Upgrade* 1,38, No Speaking* 1,47, The Stack 1,65, Ghosts 1,68, Rats 1,75, Hold Your Breath* 1,88, Marbles* 1,93, Paper & Ink* 2,09.
- Views 48 video: 0,74 / 4,34 / 21,56 jt; 9 video ≥ 10 jt. Like/views: 1,9% / 3,4% / 4,8%.

Distribusi tempo: wpm < 250 ada 2 video (Family Faceoff 233,9; Marbles 247,2); 250–259 ada 8; 260–269 ada 18; 270–279 ada 10; 280–293 ada 10. Yang masuk rentang 260–290 ada 34/48. Kata dalam rentang 650–790 ada 46/48 (di luar: Hold Your Breath 636, Ghosts 793).

---

## 2. Pembuka

### 2.1 Kata pembuka
- "In this world," 40/48.
- "In this town," 4: The Girl In The Tower, Hexed, The Mole, Closing Storm.
- "In this house," 1 (5 Second Rule), "In this city," 1 (Skins), "In our town," 1 (Smile!).
- Tanpa hukum 1: The Medication, "There was always something strange about Dr. Finch."
- Kalimat pertama selesai ≤ 3,5 dtk di 44/48 (awal kalimat ke-2: 1,5 / 2,5 / 5,6 dtk).

### 2.2 Tipe hook (bentuk kalimat pertama, coding manual)
| kode | bentuk | n | contoh kalimat pertama (persis) |
|---|---|---|---|
| e | struktur dunia | 15 | "In this world, everyone lives on nine levels." (The Stack); "In this world, the most powerful thing in the entire world is paper." (Origami) |
| c | kategori lahir | 10 | "In this world, every kid is born either a left or a right." (Stitched Together); "…born either a new soul or an old soul." (Old Souls) |
| d | syarat → akibat (bukan maut) | 8 | "In this world, if you ever lose a video game, you get sucked inside it." (Game Over); "In this house, anything that stays on the floor for 5 seconds belongs to the floor." (5 Second Rule) |
| b | larangan/kewajiban | 6 | "In this world, there's only one rule. Never say sorry." (Sorry); "In this world, nobody is ever allowed to sneeze." (Achoo!) |
| a | syarat maut "if you ever X, you die" | 5 | "In this world, if you ever cut your hair, you die." (Tangled); "…stop spinning, you die." (Spinning) |
| g | ritual/umur | 2 | "In this world, you don't grow up." (Body Store); "In this town, once a year, we lower one person to the mole." (The Mole) |
| f | batas hitungan | 1 | "In this world, every person is only allowed to take 1 million breaths." (Hold Your Breath) |
| h | misteri tokoh | 1 | "There was always something strange about Dr. Finch." (The Medication) |

Variasi "kalimat ke-2 langsung personal/kejadian": Marbles ("And this morning, the sky dropped one that wasn't ours."), Closing Storm ("This year, my house is outside it."), The Mars Project ("the whole world is watching me 24/7"), Family Faceoff ("and nobody at home ever sees what happens during the commercials"). Kalimat aturan diikuti "there's only one rule. Never…" sebagai kalimat kedua di 3 video (Sorry, The Girl In The Tower, The Beanstalk). Lampiran B memuat kalimat pertama semua 48 video.

### 2.3 "You see,"
- Muncul di 47/48 video pada detik 1,5 / 2,9 / 6,0. Selalu menjadi kalimat ke-2 atau ke-3.
- Isi setelah "You see," (coding manual):
  - cara kerja hukum (mekanisme + akibat): 25. Contoh: Sorry 0:02 "if you say sorry to someone, whatever's wrong with them becomes yours."
  - gambaran dunia/tempat: 14. Contoh: The Stack 0:03 "it's nine giant rings of land stacked down…"
  - latar sejarah/sosial: 8. Contoh: Achoo! 0:02 "15 years ago, a virus wiped out almost everybody."; Oops! "nobody's made one in 500 years."
  - tidak ada: 1 (Senses).

### 2.4 Waktu sampai akibat hukum diucapkan (coding manual)
Akibat yang dimaksud: apa yang hilang/terjadi kalau hukum berlaku atau dilanggar.
- Waktunya 0 / 7 / 38 dtk. ≤ 3 dtk di 21/48, ≤ 10 dtk di 29/48, > 20 dtk di 8/48.
- Yang > 20 dtk: Zeniths 23, Senses 22, Hexed 25, Diagonal Love 26, Playground Plains 25, The Stack 28, A Rotating World 31, The Machine 38.
- Median top 12 = 4,5 dtk, bottom 12 = 8 dtk.

### 2.5 Narator masuk
- Kalimat pertama yang memakai I/me/my muncul di 0 / 21 dtk / 57 dtk, atau 0 / 14% / 33% (Q1–Q3 8–21%).
- Narator sudah ada di 2 kalimat pertama hanya di 4/48 (Medication, Mars Project, Closing Storm, Family Faceoff), dan di 3 kalimat pertama di 6/48.
- Gneef **tidak** memakai pola "aturan + kecuali aku" di hook. Pola "kecuali aku" muncul belakangan sebagai posisi narator:
  - The League 0:16 "I'm the only kid in my class without a power."
  - Origami 0:15 "I'm the worst folder in the whole army."
  - Game Over 0:05 "But not me. I've never lost a game in my life."
- Narator tidak pernah memperkenalkan namanya (0/48).

---

## 3. Peta beat

### 3.1 Posisi tiap beat (% durasi; coding manual kecuali "aku")
| beat | min / median / maks | Q1–Q3 | median top 12 | median bottom 12 |
|---|---|---|---|---|
| kalimat "aku" pertama (otomatis) | 0 / 14 / 33 | 8–21 | 10 | 18 |
| orang yang dipertaruhkan disebut | 0 / 17 / 42 | 11–24 | 14 | 19 |
| pemicu ("Then one…/Until one…") | 11 / 27 / 43 | 20–32 | 24 | 23 |
| ungkapan pertama | 26 / 40 / 60 | 32–45 | 37 | 40 |
| twist utama | 34 / 61 / 80 | 53–68 | 62 | 55 |
| pembalikan terakhir | 70 / 86 / 98 | 81–91 | 87 | 83 |

- Twist utama di 60–80% ada pada 25/48, di 55–59% pada 7/48, dan di < 55% pada 16/48. Contoh < 55%: Sorry 34%, Flavors 40%, Light Of Life 39%, Body Store 40%, Ghosts 42%.
- Sisa durasi setelah twist utama: 31 / 64,5 / 103 dtk. Setelah pembalikan terakhir: 4 / 21,5 / 48 dtk.
- Orang yang dipertaruhkan disebut pada kalimat ke-1 / 12 / 43 (median kalimat ke-12). Hanya 3/48 menyebutnya di kalimat 1–4.

### 3.2 Anggaran kata dan kalimat per beat (median; rentang)
| beat (batas) | kalimat | kata |
|---|---|---|
| 1. Hukum + "You see," + dunia (0 → kalimat "aku" pertama) | 9 (0–28) | 94 (0–242) |
| 2. Narator: posisi/kelemahan, orang dipertaruhkan, rutinitas (→ pemicu) | 9 (0–41) | 76 (0–260) |
| 3. Pemicu → ungkapan pertama | 10 (0–34) | 86 (0–248) |
| 4. Penyelidikan/rencana → twist utama | 16 (0–51) | 140 (0–378) |
| 5. Twist utama → klimaks → pembalikan terakhir | 20 (6–53) | 159 (58–390) |
| 6. Resolusi + kalimat terakhir | 10 (2–31) | 92 (18–215) |

Jumlah median per beat = 647 kata. Median total sebenarnya 727 kata, jadi resep di §9 menskalakan angka ini ×1,12.

### 3.3 Template kanonik Gneef (dari median 48 video, durasi acuan 160 dtk)
1. **0–2,5 dtk (0–2%)**: kalimat hukum "In this world, …" (selesai ≤ 3,5 dtk di 44/48).
2. **~3 dtk**: "You see," + cara kerja/akibat. Akibat sudah diucapkan pada median 7 dtk.
3. **~3–22 dtk (2–14%)**: bukti dunia (~9 kalimat, ~94 kata):
   - daftar 3 contoh/adaptasi sosial ("So, we eat with one hand under our plates. We take our shoes off sitting on the stairs…");
   - 1 sifat fisik keras yang akan menjadi kunci klimaks (contoh: "On ice, you can't stop"; "until it's dry, it rubs off on everything"; "Rooks only walk in straight lines");
   - sering 1 legenda/benda langka ("rainbow stars… only works once").
4. **~22 dtk (14%)**: narator "aku" masuk dengan posisinya di sistem (paling rendah, satu-satunya tanpa X, pekerja malam, anak penjaga).
5. **~27 dtk (17%)**: orang yang dipertaruhkan disebut, paling sering "My best friend <Nama>" (24/48), plus satu **rutinitas** berdua (sign lewat jendela, surat lewat sudut jendela, main kelereng tiap pagi). Rutinitas ini nanti menjadi callback emosional.
6. **~43 dtk (27%)**: pemicu dengan penanda waktu:
   - "Then one/Until one + day/night/morning/afternoon/Sunday/Monday" 23/48;
   - jangkar waktu ("Last week/Last year/Last summer/This year/This spring/This morning/That week/Then last month") 12/48;
   - tonggak/tenggat ("The night before my 18th birthday", "On my 18th birthday", "One week before the red moon", "Then came the World Championship", "Years later… Our first mission") 5/48;
   - "Then + kejadian" lain 8/48.
7. **~64 dtk (40%)**: ungkapan pertama berupa **detail konkret yang salah**. Contoh: abu abu-abu yang berbau asap, bukan debu putih (No Speaking 0:56); sepatu merah (Smile 1:32); kurcaci taman (Closing Storm 1:11); jaring laba-laba di lensa (Mars 0:51). Penanda sadar: "Wait," / "That's when" / "it hit me" / "I knew" / "Okay, think" ada 46 kali di 30 video, posisi 6 / 59 / 98%.
8. **40–61%**: narator menyelidiki/membuat rencana bersama sekutu, sering dengan **janji** ("I'll hold it, she said. I promise." 5 Second Rule 1:16; "He swore it was over." Diagonal Love 1:16).
9. **~98 dtk (61%)**: twist utama, mayoritas pengkhianatan orang yang dipercaya (30/48). Pengkhianat sering mengucapkan "Sorry/I'm sorry" tepat saat berkhianat, di 14 video (median ~72%).
10. **61–86%**: klimaks. Narator memakai sifat/benda yang ditanam di beat 3 atau aturan dunia dibalik ke penjahat (LH 26/48). "Okay, think." muncul di 4 video tepat sebelum solusi (Girl In The Tower 2:15, Game Over 2:28, Medication 2:21, Beanstalk 1:46).
11. **~138 dtk (86%)**: pembalikan terakhir (harga, balasan penjahat, atau info baru) ada di 40/48.
12. **~138–160 dtk**: resolusi median 21,5 dtk (~10 kalimat), lalu kalimat terakhir 2 / 7 / 25 kata yang **memakai ulang frasa yang ditanam** (44/48).

### 3.4 Variasi yang tercatat
- **Twist sangat awal (34–42%) lalu cerita berpindah ke "akibat"**:
  - Sorry: twist 0:54 "It was never me. It was always him.", lalu 60% sisanya perlawanan dan ayah mengucapkan sorry di 84%.
  - Light Of Life 0:59 "My brother was the wind."
  - Flavors 0:59, Ghosts 1:13, Body Store 1:03.
- **Pemicu sudah ada di hook**: Marbles (kalimat 2), Closing Storm (kalimat 2), Rolling (kecelakaan ibu 0:34 sebagai kilas balik "Last week").
- **Pengakuan dosa narator di awal**: Bad Karma 0:16 ("I got mad and shoved him… and I ran.").
- **Twist identitas kalimat terakhir**: The Girl In The Tower 2:40 "It was Lena holding my hand."
- **Narator menjadi penjahat**: Spinning, The Machine, Closing Storm, Light Of Life.
- **Berakhir sebagai monster yang sama**: Body Store, Smile, Arms & Legs.

---

## 4. Taksonomi twist

Coding multi-label per video (semua 48 di Lampiran C):

| kode | jenis | n video | contoh (m:ss) |
|---|---|---|---|
| BT | pengkhianatan orang dipercaya | 30 | Sorry 0:54 ayah; Keep Swimming 1:32 mentor Grant; Diagonal Love 1:47 sahabat Rafe; Tangled 1:34 Kayla pegang pisau |
| LH | celah aturan / aturan berbalik ke penjahat | 26 | The Mole 2:45 tinta basah ke punggung Tobin; Diagonal Love 2:06 "Run diagonal"; Skins 2:00 memakai kunci Sterling untuk mengaku |
| RF | aturan dipalsukan/disalahgunakan penguasa | 16 | Playground Plains 1:34 badai palsu; Mars 1:07 pin = kamera; Closing Storm 1:19 badai berhenti di cat |
| ID | tukar/ungkap identitas | 11 | Old Souls 1:34 "My name used to be Jonah"; Stolen Treasure 1:11 narator = bayi curian; Game Over 2:45 jadi Apex |
| NC | narator penyebab/pelaku | 10 | Spinning 1:56 "Craig never told you about Benny's rim"; Flavors 0:44 bau berpindah; The Stack 2:06 terjebak oleh pertukaran gelangnya sendiri |
| RR | aturan ditafsir ulang | 10 | Ghosts 1:13 "The ghosts are the people"; Beanstalk 1:26 ibu dibuat dari ingatan; Marbles 1:27 kerumunan memanggil kelereng |
| SA | pengorbanan | 8 | Fruits & Veggies 2:32 berlumur cokelat; Potter 1:40 terlalu besar untuk masuk; Flavors 2:13 mengembalikan bau dan dipenjara |

**Siapa pengkhianatnya (coding manual, 48 video):**
- tidak ada pengkhianatan 10.
- sahabat 8: Ghosts, Mars, Body Store, Fruits & Veggies, Rotating World, Diagonal Love, Mole, Smile.
- orang tua 4: Sorry, Old Souls, Oops!, Achoo!.
- saudara 4: 5 Second Rule, The Stack, Light Of Life, Finder's Keepers.
- narator sendiri 3: Spinning, Arms & Legs, The Machine.
- pacar/gebetan 2, sekutu 2, orang tua terpercaya 2, mentor 2, institusi 2.
- masing-masing 1: dokter + ibu + sahabat (Medication), tetangga (Zeniths), teman baru (Senses), tokoh publik (League), pasukan sendiri (Origami), nenek (Hexed), rekan kerja (Skins), penjaga (No Speaking), orang dewasa satu kota (Rolling).

**Ganda/tripel:**
- Jumlah jenis twist per video: 1 jenis 3 video, 2 jenis 27, 3 jenis 18.
- Pembalikan lanjutan ≥ 80% setelah twist utama (DT) ada di 40/48.
- Kalimat terakhir membawa info baru (LL) di 9/48: Game Over, Girl In The Tower, League, Hexed, Body Store, Snake Tales, Tangled, Smile, Achoo!.
- Contoh tripel:
  - Achoo!: ibu hidup 0:59 → ayah berbohong 1:51 → ibu ternyata abu-abu 2:22 dan bersin di depan kota 2:33.
  - Family Faceoff: laser 1:13 → survei 101 1:33 → "Big Linda" 2:24 → keluarga Baker sudah di layar 2:42.
  - Snake Tales: Jack tak pernah digantung 1:04 → kulit narator diambil 1:20 → siulan membongkar 2:00 → bayi ular 2:36.

**Hasil cerita untuk narator:** menang 25, pahit-manis 7, kalah/mati 12, rusak menjadi penjahat 4. Jadi **16/48 (33%) berakhir buruk untuk narator**, termasuk Tangled (21,3 jt, narator dibunuh), Spinning (18,5 jt, narator membunuh sahabat), dan Game Over (10,0 jt).

---

## 5. Penutup

Daftar dua kalimat terakhir semua 48 video ada di **Lampiran D**. Ringkasannya:
- **Kelas penutup**:
  - ironi/simetri 16. Contoh: "The one time he said it himself, it was the last thing he ever said." (Sorry); "I spent my whole life wanting everything my brother had. I got it." (The Stack).
  - hangat/tenang 15. Contoh: "She didn't put it back on. Neither did I." (Ugly); "Ada still knows it's me." (Potter).
  - gelap/ganjil 7. Contoh: "It didn't have to. It had me." (Machine); "I was the only one left." (Achoo!).
  - twist kalimat terakhir 6. Contoh: "It was Lena holding my hand."; "Now he's playing as me."; "Too late. Smile Cole."
  - komik/kemenangan 3. Contoh: "Somebody farts in class every single day. And nobody has ever been happier." (Oops!).
  - cliffhanger 1: "And now she's planning my worst day." (League).
- **Callback** (kalimat terakhir memakai ulang frasa/benda yang ditanam): **44/48**. Pengecualian: Keep Swimming, Bad Karma, The Machine, Achoo!.
- **Panjang**: kalimat terakhir 2 / 7 / 25 kata; dua kalimat terakhir 4 / 17 / 39 kata.
- **Pola yang berulang**:
  - "<X> spent my whole life / <N> years … Now / The one time …": Sorry, Medication ("Dr. Finch spent 12 years making sure I could never get up. Now he's the one who can't."), Game Over ("For 6 years, I played as Apex. Now he's playing as me.").
  - "My whole life …" dalam dua kalimat terakhir 5 kali: Tangled, Origami, Fruits & Veggies, The Stack, Sorry.
  - **"Sorry, <Nama>." + kalimat si pengkhianat dipakai balik**, 2 kali dan selalu kalimat terakhir:
    - Rotating World 2:51 "Sorry, Nathan. Somebody has to be the weight." Ini kalimat Nathan sendiri di 1:57.
    - The Mole 2:51 "Sorry, Tobin. The mole doesn't smell names." Ini kalimat Tobin di 1:40.
  - "Turns out …" 2 kali (Old Souls, Origami).
  - "To this day …" 2 kali (Beanstalk, Mars).
  - "Two years ago, … This time …" (Ghosts).
- Tidak ada CTA ("like/subscribe") di 48/48.

---

## 6. Perangkat berulang (dengan timestamp)

**Tanam → bayar.** Setiap video punya 2–5 tanaman dalam catatan manual saya (Lampiran G). Mesin menemukan **frasa 4–7 kata yang diulang berjarak ≥ 30 dtk di 40/48 video** (median 1, maks 6). Contoh:
- Tangled "never let anybody get close enough to tangle with me" 0:20 → 2:10 (kalimat terakhir).
- Upgrade "against the crystal fence on my side" 0:37 → 2:33 (kalimat terakhir).
- Mole "it never goes back down hungry" 0:37 → 2:21; "the mole doesn't smell names" 1:40 → 2:51.
- Playground Plains "nature must take its course" 0:28 / 1:18 / 2:12.
- Finder's Keepers "every line in town came up" 1:26 → 2:26.
- Arms & Legs "how a girl who couldn't walk got away" 0:31 → 2:13; "tiny bead bracelet on its wrist" 0:46 → 2:11.
- Origami "you just have to keep going" 0:32 → 1:43.
- Ghosts "whistled two little notes" 0:49 → 2:42.
- Hexed "magic lives in your blood" 1:09 → 2:02.

**Benda yang ditanam lalu menjadi kunci:**
- 5 Second Rule: piring 0:24 → pintu dapur sebagai "piring terbesar" 1:59.
- Medication: kopi "black coffee, two sugars" 0:07 → pil dicampur ke kopi 2:21.
- Ugly: cermin 1:20 → finder mengejar bayangannya ke jurang 2:32.
- Stitched: payung di hari cerah 1:12 → hujan mencuci cat 2:12.
- Old Souls: "he always hid a backup valve" 2:24, ditanam di 0:25 ("He could fix anything with a roll of tape and a paper clip").
- Origami: tali jembatan 0:47 → dipotong 2:37.
- Rats: sayap berisik 0:57 → memancing tikus 2:06.
- Zeniths: Moss "never won a fight" 0:45 → menang terakhir 2:32.
- Oops!: "Nobody even farts." 0:14 → kentut raksasa 2:13.

**Angka:**
- Digit 0 / 2 / 11 per video; kata bilangan 3 / 10 / 28.
- Jam persis: Old Souls 4:12 (1:00, 1:10, 1:34 "Jonah's air ran out at 412. I was born at 412."); Stolen Treasure 10:40 → 11:50 → 11:57 → 11:59 (hitung mundur 1:38–2:04); Smile 3:33; The Stack 9:00; Beanstalk 2:00.
- Hitungan:
  - 5 Second Rule "1 2 3 … On four" 0:55, 1:20, 2:05;
  - No Speaking korek "once, twice. On the third" 2:19;
  - Family Faceoff skor 280 vs 260, "101 people";
  - Hold Your Breath 80,000 / 212,000 / 48,000 / 500 / 3,000;
  - The Mole "1 10 50" jempol 1:44.
- Kurun waktu: 7 tahun (Stolen Treasure), 6 tahun (Game Over), 12 tahun (Medication), 30 tahun (Machine), 200 tahun (Body Store), 500 tahun (Oops!), 300 tahun (Hexed).

**Nama:** tokoh pendukung pendek, 1–2 suku kata: Jace, Rosie, Ox, Grant, Paige, Walt, Tess, Ivy, Lena, Jake, Joe, Kayla, Ada, Eli, Pip, Leo, Maya, Sophie, Jack, Logan, Frank, Nolan, Rook, Otto, Micah, Dex, Kit, Zoe, Rafe, Tobin, Fern, Nathan, Moss, Cinder. Panjangnya 3 / 4,5 / 10 huruf (yang 10 huruf: Sidewinder). Narator tidak bernama di semua 48 video.

**Lelucon:**
- Lelucon ayah "Why did the astronaut break up with the moon? He needed space." (Old Souls 0:44).
- "Big Linda" (Family Faceoff 0:36, dibayar di 2:24).
- "Ropes are itchy." (Snake Tales 0:55).
- "Jordan gave him the bike." (Upgrade 1:12).
- "Last week, a kid got grounded for wasting a molar on a slingshot." (Rats 0:30).
- Detail deadpan dunia: "We use coins as doormats." (Rats); "Nobody has ever thrown a surprise party." (Marbles).

**Kata bunyi** sebagai kalimat 1–4 kata: ±72 kali di 26 video (median 2 di video yang memakainya; Senses 10, Keep Swimming 8, Ugly 7).
- Terbanyak: Click (21), Splash (8), Knock (5), Crash (4), Flash (4), Slam (4), Snap (3), Tink (3), Pew (3).
- Contoh:
  - Old Souls "Snap." 1:26 (tali putus) dan "Clunk" 2:11 (pintu);
  - Sorry "Click." 0:48 dan 1:43 (rahang terkunci, dua kali di titik siksa);
  - The Mole "Slam, run, crunch." 2:05 dan 2:10 (refrein aksi);
  - Ugly "Clack, gold, mud, clack" 2:23 (refrein bolak-balik);
  - Body Store "Tap tap tap tap" 0:33 / 0:55 / 0:58 / 2:06 (motif penjahat yang menjadi kalimat akhir).

**Refrein/motif suara** di ±10 video. Ini motif, bukan refrein lucu→sedih: Keep Swimming "Click, click", Body Store "tap tap tap tap", 5 Second Rule "Knock, knock, knock", Senses "Flump!", Smile "Pop", Playground "Nature must take its course" ×3, Flavors "See you after" 0:16 → 2:25.

**"Sorry" pengkhianat** (14 video, menjelang/saat pengkhianatan):
- Ghosts 2:05, Mars 1:45, Senses 2:03, Fruits & Veggies 2:07, Medication 2:09, Finder's Keepers 1:57, Smile 2:04, Tangled 1:37.
- Old Souls 1:26 dan 2:17 (sama persis dua kali: "I'm sorry, Jonah.").
- Rotating World 1:57, Snake Tales 1:30, Diagonal Love 0:57 ("Sorry, man." saat berbohong).
- Bad Karma 1:48 ("I'm so sorry." di surat), Skins 2:33 ("She said she was sorry.").

**Janji dilanggar:** 5 Second Rule ("I promise."), Diagonal Love ("He'd sworn. He promised."), Sorry ("tonight. Then we're done. I promise." 1:24), Fruits & Veggies ("You'll come right back, right? I promise.", narator mati).

---

## 7. Judul vs hukum vs twist

- **Jumlah kata judul** (tanpa emoji): 1 kata 17, 2 kata 21, 3 kata 9, 5 kata 1 (The Girl In The Tower, 10,34 jt). Semua 48 memakai tepat 1 emoji di akhir.
- **Kelas (coding manual)**:
  - R = kata benda/kerja inti hukum, 20 judul: Ghosts, Ugly, Rolling, Origami, Keep Swimming, No Speaking, 5 Second Rule, Finder's Keepers, Senses, Skins, Fruits & Veggies, Flavors, Snake Tales, Spinning, Bad Karma, Hold Your Breath, Arms & Legs, Closing Storm, Paper & Ink, Achoo!.
  - R+T = kata inti hukum yang **juga menjadi kata kunci twist/penutup**, 11 judul: Sorry, Tangled, Old Souls, Stitched Together, Game Over, Stolen Treasure, Zeniths, Oops!, Marbles, The Upgrade, Smile!.
  - S = tempat/lembaga/makhluk/tokoh, 14 judul: The Mars Project, The Girl In The Tower, The Stack, The League, The Beanstalk, Light Of Life, Family Faceoff, Rats, Playground Plains, The Body Store, The Potter, A Rotating World, The Mole, The Machine.
  - T = hanya kata twist/solusi, 3 judul: Hexed, Diagonal Love, The Medication.
- **Cek objektif** (Lampiran E): kata kunci judul muncul di transkrip pada 48/48, dalam 10 dtk pertama pada 40/48, di 20% akhir pada 26/48, dan di dua kalimat terakhir pada 8/48.
- Judul diawali "The " ada 11/48. Video yang sudah ≥ 7 hari: median 4,27 jt (n = 10) vs judul lain 4,68 jt (n = 27). Bedanya kecil.

---

## 8. Cek korelasi (hati-hati)

Catatan dulu soal sampel:
- Sampelnya kecil.
- 7 dari 12 video terbawah baru berumur < 7 hari, sedangkan di top 12 hanya 1. Jadi perbandingan top vs bottom **tercampur umur**.
- Karena itu saya juga menghitung Spearman ρ hanya untuk 37 video berumur ≥ 7 hari. Dengan n = 37, |ρ| ≈ 0,33 setara p ≈ 0,05 untuk satu uji. Saya menjalankan ±26 uji, jadi satu atau dua hasil "signifikan" bisa muncul karena kebetulan.

| fitur | ρ vs views (48) | ρ (≥ 7 hari, n = 37) | median top 12 | median bottom 12 |
|---|---|---|---|---|
| durasi | +0,21 | +0,10 | 164 | 153 |
| kata | +0,31 | +0,14 | 741 | 695 |
| wpm | +0,03 | −0,02 | 271 | 271 |
| rata-rata kata per kalimat | −0,16 | −0,09 | 8,1 | 9,8 |
| pasangan kutip | −0,26 | −0,26 | 2,5 | 4,5 |
| kalimat tanya | +0,12 | +0,23 | 1 | 0 |
| kalimat "aku" pertama (%) | −0,35 | −0,34 | 10 | 18 |
| orang dipertaruhkan disebut (%) | −0,28 | −0,40 | 14 | 19 |
| pemicu (%) | −0,01 | −0,15 | 24 | 23 |
| ungkapan pertama (%) | −0,06 | −0,21 | 37 | 40 |
| twist utama (%) | +0,13 | −0,02 | 62 | 55 |
| pembalikan terakhir (%) | +0,12 | +0,15 | 87 | 83 |
| jumlah jenis twist | +0,09 | +0,07 | 2,5 | 2 |

Kategori (hanya video ≥ 7 hari):
- Kelas judul: R+T n = 8, median 11,93 jt; R n = 13, 4,68 jt; S n = 13, 4,13 jt; T n = 3, 3,81 jt.
- Top 10 vs bottom 10 dewasa: judul S 2 vs 5, judul R+T 5 vs 2.
- Ada pengkhianatan: 5,05 jt (n = 25) vs tidak ada: 4,29 jt (n = 12). Top 10 vs bottom 10 dewasa sama-sama 8/10 memakai BT, jadi tidak membedakan.
- Pengkhianatan **orang tua** yang serius: Sorry 21,6, Old Souls 19,1, Achoo! 13,0 (ditambah Medication 7,1 dengan ibu ikut menyembunyikan). Pengkhianatan sahabat (8 video): median 3,81 jt.
- Hasil cerita untuk narator: menang 4,47 jt (n = 21), kalah 4,40 (n = 9), pahit-manis 4,43 (n = 4), rusak 4,85 (n = 3). Tidak ada beda.
- Kelas penutup: ironi 5,70 jt (n = 10), gelap 4,68 (n = 5), hangat 3,83 (n = 12), twist kalimat terakhir 3,30 (n = 6).
- Tipe hook "syarat maut" n = 2 dewasa (Tangled, Spinning, keduanya ~20 jt). Tiga video "syarat maut" lain masih muda (Keep Swimming 5,2 jt dalam 4 hari, No Speaking 1,5 jt dalam 3 hari, Rolling 0,74 jt dalam 2 hari). Belum bisa disimpulkan.
- Kata kunci judul ada di dua kalimat terakhir: median 7,13 jt (n = 7) vs 4,43 jt (n = 30). Sinyalnya lemah dan sebagian tumpang tindih dengan kelas R+T.

Yang **tidak** membedakan: wpm (ρ ≈ 0), pembuka "In this world" + "You see," (dipakai hampir semua), posisi pemicu, jumlah twist, hasil cerita (menang/kalah).

Tafsiran (bukan aturan):
1. Video teratas memasukkan **"aku" dan orang yang dipertaruhkan lebih cepat** (median 10% dan 14% vs 18% dan 19%; ρ −0,34 dan −0,40 pada video dewasa). Ini sinyal terkuat dan konsisten di dua cara hitung, tetapi tetap bisa kebetulan.
2. **Judul yang menjadi kata kunci twist/penutup** (R+T) cenderung lebih tinggi. Coding R+T saya lakukan setelah tahu views-nya, jadi rawan bias. Cek objektifnya hanya menunjukkan sinyal lemah. Pakai sebagai penentu pilihan judul, bukan aturan.
3. **Pengkhianatan orang tua** muncul di 3 dari 6 video teratas. n = 3, jadi ini hanya hipotesis untuk diuji.
4. Video teratas sedikit lebih panjang (741 vs 695 kata). Di video dewasa korelasinya hampir hilang (+0,14), jadi kemungkinan besar efek umur.
5. Akhir gelap atau narator kalah **tidak menurunkan views** (Tangled 21,3 jt, Spinning 18,5 jt).

---

## 9. Resep "Format G v2" (untuk menulis cerita ORIGINAL dalam gaya ini)

Larangan:
- Jangan memakai premis, nama, benda kunci, atau kalimat dari 48 video ini.
- Ambil hanya fungsi tiap beat dan angkanya.
- Cek premis terhadap judul Gneef/Xenost/SensBlox/R6Rants (PLAYBOOK §12.2) sebelum menulis.

### 9.1 Langkah (durasi acuan 160 dtk ≈ 725 kata pada ~270 wpm)
| # | beat | target waktu (% / dtk) | kata | kalimat | isi wajib |
|---|---|---|---|---|---|
| 1 | Hukum | 0–2% / 0–3 | 8–16 | 1 | "In this world/town/house/city, <hukum>." Pilih satu bentuk: syarat maut, larangan, kategori lahir, syarat → akibat, struktur dunia, batas hitungan. Satu unsur dunia saja. |
| 2 | "You see," | 2–6% / 1,5–6 | 25–45 | 2–4 | Cara kerja + **akibat** (≤ 10 dtk, idealnya ≤ 3). Pakai "you" umum. |
| 3 | Bukti dunia | 6–14% / 6–22 | 60–90 | 5–9 | 3 adaptasi sosial yang bisa digambar + **1 sifat fisik keras** yang akan menyelesaikan klimaks + (opsional) 1 benda/legenda langka "only works once". Satu lelucon deadpan. |
| 4 | Narator masuk | ≤ 14% / ≤ 22 | 15–35 | 2–3 | "I"/"my" + posisinya di sistem (terendah, satu-satunya tanpa X, kelemahan yang nanti berguna). Tanpa salam. Nama narator opsional (lihat §10 butir 6). |
| 5 | Orang dipertaruhkan + rutinitas | ≤ 17% / ≤ 27 | 50–80 | 5–8 | "My best friend <Nama 1–2 suku kata>" atau ayah/ibu/kakak. Satu **rutinitas berdua** yang konkret (akan menjadi callback akhir). Satu janji atau kalimat khas tokoh. |
| 6 | Pemicu | 20–32% / 32–51 | 80–110 | 8–12 | "Then one <hari/malam>…" / "Until one…" / jangkar waktu / tenggat ulang tahun. Bahaya ditunjukkan pada orang lain dulu. |
| 7 | Ungkapan pertama | 32–45% / 51–72 | — | — | **Detail konkret yang salah** + "Wait," / "That's when …". Narator mulai menyelidiki. |
| 8 | Rencana/penyelidikan | 45–61% / 72–98 | 130–170 | 14–18 | Rencana dengan sekutu, satu janji ("I promise."), satu bukti kedua. Re-hook tiap 10–15 dtk (pertanyaan baru, bunyi, ganti tempat). |
| 9 | Twist utama | 53–68% / 85–109 | — | — | Pilih satu: pengkhianatan orang dipercaya + "I'm sorry" (paling sering, 30/48); hukum dipalsukan penguasa (16); hukum ditafsir ulang (10); narator penyebab (10); identitas (11). Ucapkan dalam ≤ 2 kalimat pendek ("He wasn't losing them. He was feeding them to it."). |
| 10 | Klimaks | 61–86% / 98–138 | 150–180 | 16–22 | "Okay, think." → narator memakai **sifat fisik/benda dari beat 3** atau membalik hukum ke penjahat (26/48). 1–3 kata bunyi sebagai kalimat sendiri. |
| 11 | Pembalikan terakhir | 81–91% / 130–146 | — | — | Harga yang dibayar, balasan penjahat, atau info baru (40/48 punya). |
| 12 | Resolusi + kalimat akhir | 86–100% / 138–160 | 60–100 | 6–10 | 1–3 kalimat akibat, lalu **kalimat terakhir 4–10 kata yang memakai ulang frasa beat 1/3/5** (44/48), boleh dengan bentuk "<Dia> spent my whole life … Now …", "Sorry, <Nama>. <kalimat si pengkhianat>.", atau "Two years ago … This time …". Tanpa CTA. |

### 9.2 Daftar cek terukur (semua harus lulus)
- [ ] Kata 650–790; durasi 145–176 dtk; tempo 255–290 wpm (Gneef 234–293, median 268). Jangan pelankan suara untuk mengisi durasi.
- [ ] Kalimat 1 selesai ≤ 3,5 dtk (Gneef 44/48); "You see," pada 1,5–6 dtk (47/48).
- [ ] Akibat hukum diucapkan ≤ 10 dtk (29/48; median 7 dtk).
- [ ] "you" umum hanya di 25% awal (~3 per 100 kata), lalu "I" (~7 per 100 kata).
- [ ] Kalimat "aku" pertama ≤ 14% durasi; orang dipertaruhkan disebut ≤ 17% (sinyal korelasi terkuat, tafsiran).
- [ ] Pemicu di 20–32% dengan penanda waktu.
- [ ] Ungkapan pertama di 32–45%; twist utama di 53–68%; pembalikan terakhir di 81–91%.
- [ ] 2–5 tanaman. Minimal 1 frasa 4–7 kata diucapkan dua kali berjarak ≥ 30 dtk (40/48).
- [ ] Solusi klimaks berasal dari tanaman (bukan dari luar).
- [ ] Rata-rata 7–10 kata per kalimat; 10–20% kalimat ≤ 3 kata; 0–3 kalimat tanya; 1–4 kata bunyi sebagai kalimat sendiri; 3–8 kata kerja ujaran.
- [ ] Nama tokoh 1–2 suku kata; maksimal 3 tokoh bernama selain keluarga.
- [ ] Kalimat terakhir 4–10 kata (Gneef median 7), memakai ulang frasa yang ditanam.
- [ ] Judul 1–3 kata + 1 emoji = kata benda/kerja inti hukum; sebisa mungkin kata itu juga muncul di twist atau penutup.
- [ ] Kekerasan tetap di luar layar dan disampaikan lewat bunyi ("The jaws slammed shut.", "Gulp."), sesuai PLAYBOOK §8.11.

### 9.3 Dua kerangka contoh (premis original, bukan dari 48 video)

**Catatan 23 Des 2026: kedua contoh di bawah ditandai terlalu dekat dengan premis yang sudah ada (Full Moon ≈ inti R6Rants "Secrets Turn To MICE"; Bells = kata judul Rilo "Ninth BELL" + "sorry" ala Gneef "Sorry ⚡️"). Jangan dipakai; contoh pengganti di `PLAYBOOK.md` §16.4.**

**Contoh A — "Bells 🔔"** (hook kategori lahir/syarat; twist RF + BT; penutup ironi + callback). Durasi target 160 dtk.
| beat | dtk | kata | isi (EN contoh, ditulis baru) |
|---|---|---|---|
| 1 | 0–3 | 18 | "In this town, everyone is born with a tiny bell in their chest, and it rings when someone lies to them." |
| 2 | 3–9 | 30 | "You see, the ring is soft, but the whole room hears it. Lie three times and the Bell Keeper walks you up to the Quiet House. Nobody comes back talking." |
| 3 | 9–22 | 75 | 3 adaptasi: toko tanpa label harga; "I'm fine" dilarang di pemakaman; janji nikah 10 detik. Sifat keras: "Bells hear voices, not writing." Benda: garpu tala perak milik Keeper "to keep the bells in tune" tiap Senin. |
| 4 | 22–27 | 22 | "My bell is cracked. It has never rung. Not once. So I'm the only kid in town anyone can lie to." |
| 5 | 27–43 | 70 | Sahabat **Sekar** yang gagap; mereka menulis di punggung tangan. Kalimat khas Sekar: "If it's written, it's true." Neneknya, Uti, membuat kue untuk Keeper tiap Senin. |
| 6 | 43–64 | 95 | "Then one Monday," Uti dituduh tiga kali berbohong dan dibawa. Narator ada di sana: Uti hanya bilang "I put in too much sugar." |
| 7 | ~64 | — | "Wait," setiap kali lonceng berdering, tangan Keeper ada di saku mantelnya. |
| 8 | 64–98 | 150 | Rencana: di penyetelan hari Senin, Sekar mengangkat papan tulisan, narator merebut garpu tala. Sekar berjanji: "I'll hold it up. I promise." |
| 9 | ~98 | — | Sekar menyerahkan papan ke Keeper: "I'm sorry. He said Uti comes home if I bring you." Keeper: "Three lies." |
| 10 | 98–138 | 170 | Lonceng narator retak, jadi tidak bisa berdering. "Okay, think." Narator menulis pertanyaan di papan ("Did you ring them?"), sehingga Keeper harus **menjawab dengan suara**. Garpu tala jatuh dari saku, berdenting, dan semua lonceng kota berdering bersamaan. |
| 11 | ~138 | — | Keeper ditarik ke Quiet House oleh aturan yang ia jaga. Uti pulang, tetapi tidak bisa bicara lagi. |
| 12 | 138–160 | 60 | Sekar menulis "Sorry" di punggung tangan. Kalimat akhir (callback ke "If it's written, it's true"): "My bell still doesn't ring. It didn't have to. She wrote it." |

**Contoh B — "Full Moon 🌕"** (hook struktur dunia; twist NC + SA; penutup gelap-tenang + callback). Durasi target 165 dtk.
| beat | dtk | kata | isi |
|---|---|---|---|
| 1 | 0–3 | 18 | "In this world, the moon is a mirror, and every full moon it shows the whole town one secret." |
| 2 | 3–9 | 32 | "You see, the secret appears across the sky in silver letters until sunrise. Whoever it belongs to leaves on the morning boat. Nobody rows back." |
| 3 | 9–23 | 75 | 3 adaptasi: orang berbisik hanya ke dalam toples; buku harian dibakar saat senja; anak berlatih wajah datar. Sifat keras: "The moon only shows a secret that was said out loud at least once." |
| 4 | 23–27 | 20 | "My dad rows the morning boat. I sit in the back and count who doesn't wave." |
| 5 | 27–45 | 70 | Kakak **Bima**, yang tidak bisa menyimpan apa pun. Rutinitas: melempar batu di dermaga, "three skips means good luck". Ibu pergi dengan perahu dua tahun lalu. |
| 6 | 45–66 | 95 | "The night before the full moon," narator mendengar Bima berbisik ke toples di belakang rumah wali kota. |
| 7 | ~66 | — | "Wait," semua rahasia yang pernah muncul pernah diucapkan di sumur yang sama. Sumur itu ternyata pipa ke mercusuar. |
| 8 | 66–101 | 150 | Mercusuar: penjaganya menulis rahasia di kaca lensa (RF). Ada tumpukan kertas, salah satunya tulisan tangan anak kecil. |
| 9 | ~101 | — | Kertas yang membuat ibu pergi adalah bisikan narator sendiri waktu umur enam tahun (NC): "She took the money." |
| 10 | 101–142 | 175 | Malam ini kertas rahasia Bima sudah di lensa. "Okay, think." Narator mengganti kertas itu dengan pengakuannya sendiri, diucapkan keras-keras ke sumur agar sah (SA). |
| 11 | ~142 | — | Langit menampilkan rahasia narator. Ayah harus mendayung anaknya sendiri. |
| 12 | 142–165 | 60 | Di perahu, Bima melempar batu: tiga loncatan. Kalimat akhir: "Every full moon, the town looks up to see who's leaving. This time, I didn't have to look." |

---

## 10. Perbedaan dan konflik dengan aturan repo

1. **PLAYBOOK §15.1 (7 ketukan)**: "hukum → 'You see,' cara kerja hukum → dunia/rutinitas → orang yang dipertaruhkan → hukum dilanggar → eskalasi (2–3 tingkat) → twist pada cara kerja hukum atau dilema terbuka".
   - Bukti: twist "pada cara kerja hukum" (RR) hanya 10/48. Twist terbanyak adalah pengkhianatan orang dipercaya (30/48) dan hukum dipalsukan penguasa (16/48). Dilema terbuka sebagai akhir hanya 1/48 (League).
   - Yang hilang dari 7 ketukan: posisi narator (14%), pemicu dengan penanda waktu (27%), ungkapan pertama berupa detail salah (40%), klimaks memakai tanaman (LH 26/48), pembalikan terakhir (40/48), dan kalimat akhir callback (44/48).
   - Usul: ganti dengan 12 beat di §9.1.
2. **§15.1 angka**: "±650–790 kata, ±260–290 wpm" dan "Buka dengan 'In this world, …' lalu 'You see,' dalam 10 dtk pertama (9 dari 9)".
   - Bukti 48 video: kata 636–793 (46/48 di 650–790); wpm 233,9–292,9, dengan 34/48 di 260–290 dan 10/48 di bawah 260; "In this world" 40/48 (sisanya town/house/city/our town/tanpa); "You see," 47/48 pada 1,5–6,0 dtk.
   - Usul: tulis "wpm 234–293, median 268" dan "47/48".
3. **§15.5**: "Potong tepat setelah twist, tanpa kalimat ringkasan (kecuali format yang memang memakai baris penutup aturan dengan makna baru, §10)."
   - Bukti: setelah twist utama Gneef masih bercerita 31 / 64,5 / 103 dtk. Setelah pembalikan terakhir masih ada resolusi 4 / 21,5 / 48 dtk (~10 kalimat). 44/48 ditutup kalimat callback/refleksi (dua kalimat terakhir median 17 kata).
   - Untuk Format G, "pengecualian" itu adalah norma. Usul: "Potong setelah pembalikan terakhir + maksimal 1–3 kalimat akibat + 1 kalimat callback."
4. **§8.7.1**: "Titik balik di 31–37% … twist di 55–60% atau kalimat terakhir". **§10.4**: "Twist utama di 60–80% durasi". **§14.3**: "Twist di 60–77%".
   - Bukti: pemicu median 27% (Q1–Q3 20–32); ungkapan pertama 40% (32–45); twist utama 61% (53–68); hanya 7/48 di 55–60%, 25/48 di 60–80%, dan 16/48 < 55% (termasuk hit terbesar, Sorry 34%).
   - Usul untuk Format G: "twist utama 53–68% (median 61) + pembalikan terakhir 81–91% (median 86)".
5. **NASKAH §8 kerangka 130–175 dtk**: "~35–47% titik balik · 47–70% eskalasi … · 70–85% klimaks memakai tanaman · 85–95% twist · 95–100% penutup".
   - Bukti: Gneef menaruh twist besar di tengah (61%) lalu klimaks memakai tanaman **sesudah** twist (61–86%). "Twist 85–95%" hanya cocok dengan pembalikan terakhir (median 86%). Penutup mulai ~86%, bukan 95%.
   - Kerangka NASKAH tidak punya twist tengah.
6. **§13.3**: "Narator = Arka, menyebut nama sendiri di ketukan 6 setiap video ('My name is Arka.')".
   - Bukti: Gneef (median 4,34 jt, 9 video ≥ 10 jt) tidak pernah menyebut nama narator (0/48). Narator selalu "I" tanpa nama. Satu-satunya "My name …" adalah twist identitas (Old Souls).
   - Ini bukan bukti bahwa menyebut nama merugikan, hanya bahwa nama tidak diperlukan. Keputusan merek (Arka, "Noted.") tetap milik pemilik kanal. Untuk Format G, nama sebaiknya opsional atau diletakkan di beat 4 dalam satu kalimat.
7. **§13.1 ketukan 4–5 (SensBlox)**: "And there's only one rule. …" / "But here's the weird part. …".
   - Bukti Gneef: "only one rule" sebagai kalimat 2 hanya di 3/48. "one law/only law/one rule for the crew" di tengah dunia ada 4 (Diagonal Love 0:22, Rats 0:40, Finder's Keepers 0:20, Playground 0:23). "creepy part" 1/48, "weird part" 0/48.
   - Jangan mencampur penanda SensBlox ke Format G.
8. **§13.2**: "Tempo keempat: cerita-dunia epik 185–210 wpm (±420 kata/2 menit)".
   - Bukti: Gneef juga cerita-dunia, tetapi 2:15–2:57 dan 234–293 wpm (0/48 di bawah 230).
   - Istilah "cerita-dunia" bertabrakan. Usul: beri nama terpisah "Format F (SensBlox) 185–210" vs "Format G (Gneef) 234–293".
9. **§8.4.2**: "Pengecualian MC dalam 1–2 kalimat berikutnya, total hook ≤ 4,3 dtk" dan **NASKAH §1.1**: "Aturan + pengecualian dalam satu napas (paling sering)".
   - Bukti: narator muncul dalam 2 kalimat pertama hanya di 4/48. Kalimat "aku" pertama median 21 dtk (14%). Hook Gneef = hukum + "You see," + akibat (median 7 dtk).
   - Untuk Format G, pola "kecuali aku" datang di beat 4 (contoh League 0:16, Origami 0:15, Game Over 0:05).
10. **§10.2**: "Tulis di kalimat 2–4: siapa orangnya + apa yang bisa hilang + tenggat".
    - Bukti: orang yang dipertaruhkan disebut pada median kalimat ke-12 (17%). Hanya 3/48 di kalimat 1–4. Tenggat jarang ada di hook (Stolen Treasure 0:45, Hold Your Breath 0:24).
    - Prinsip "orang dipertaruhkan wajib" tetap didukung: 46/48 punya orang lain yang disebut dan dipertaruhkan. Pengecualian Game Over dan Bad Karma (diri sendiri).
    - Usul untuk Format G: "≤ 17% durasi" dengan tafsiran "lebih cepat lebih baik" (ρ −0,40 pada video dewasa).
11. **§13.1 ketukan 10 dan §12.4**: "akhir = ejekan berbalik / benda jadi ritual / rahasia jadi kebanggaan; kalimat terakhir pendek, hangat" dan "Pola andalan: … kelemahan itu menyelamatkan semua orang".
    - Bukti: 16/48 narator kalah/mati/rusak; penutup ironi + gelap 23/48; 4 video teratas = ironi (Sorry), ironi + narator mati (Tangled), ironi (Old Souls), gelap + narator jadi pelaku (Spinning).
    - Akhir hangat bukan syarat untuk Format G. Batas tetap PLAYBOOK §8.11 (tanpa darah; Gneef memakai "Gulp", "The jaws slammed shut").
12. **§15.2**: "Judul YouTube 1–3 kata + 1 emoji" dan "Judul misteri 'The <BENDA>…' di kanal kecil lemah (median 62 rb); hindari sebagai judul utama".
    - Bukti: 47/48 memakai 1–3 kata. Pengecualian The Girl In The Tower (5 kata, 10,34 jt). Di Gneef, 11/48 judul memakai "The X" dengan median 4,27 jt (dewasa n = 10) vs 4,68 jt untuk lainnya. Hampir sama.
    - Aturan "hindari The <BENDA>" berlaku untuk kanal kecil (Rilo), bukan untuk Format G secara umum. Perlu dicatat sebagai bergantung pada kanal.
13. **§10.5**: "Refrein satu kata/frasa diulang tiap kali aturan memakan korban … berubah makna dari lucu ke sedih" dan "Catchphrase antagonis 2–3×".
    - Bukti: Gneef jarang memakai refrein lucu→sedih. Yang dipakai adalah frasa tanam yang diulang 2× berjarak ≥ 30 dtk (40/48) dan motif bunyi (±10 video). Catchphrase antagonis ≥ 2× hanya di beberapa video (Body Store "tap tap tap tap" ×4, Playground "Nature must take its course" ×3, Old Souls "I'm sorry, Jonah." ×2).
    - Bukan konflik keras. Untuk Format G, "frasa tanam diulang 2× + callback akhir" lebih representatif daripada refrein ×3.
14. **§8.3 dan §10.1 (pita tempo)**: "Gaya cepat 270–295" dan "cerita-dialog 235–260".
    - Bukti: Gneef median 268 dan melintasi kedua pita (10/48 < 260, 20/48 ≥ 270) dengan gaya yang sama.
    - Untuk Format G, pakai satu pita 255–290. Jangan memaksa memilih "cepat" vs "dialog".
15. **Aturan yang didukung data** (bukan konflik):
    - §8.4.1 kalimat pertama ≤ 3,5 dtk (44/48);
    - §8.6 tanam-bayar ≥ 2 (48/48 menurut catatan manual);
    - §10.3 solusi dari tanaman (LH 26/48, ditambah SA/RR yang juga memakai tanaman);
    - §8.8 dan §10.8 bookend/callback (44/48);
    - §15.3 dunia satu unsur (48/48 dibangun di sekitar satu unsur: kertas, tanah liat, kelereng, catur, lilin…);
    - NARASI §5 kalimat 5–12 kata (median 8,6);
    - "tanpa CTA" untuk cerita (48/48 tanpa CTA). Ini berbeda dengan §8.8.6 CTA bertema: Gneef tidak memakai CTA sama sekali.
16. **Data audit**: `tabel ringkasan batch B (sesi audit)` mencatat Senses "You see" = yes, padahal transkripnya tidak memakai "You see," ("You can either see…"). Angka repo "9 dari 9" (§15.1) benar untuk 9 teratas, tetapi untuk 48 video angkanya 47/48.

---

## Keterbatasan
- ASR: nama kadang ditulis berbeda (Jace/Jayce/Jacece, Mera/Meera, Kane/Cain, Nah/Nina). Tanda baca dan kutip otomatis membuat jumlah kalimat dan kutip hanya perkiraan.
- Posisi beat, twist, penutup, kelas judul, dan tipe hook adalah coding satu orang. Kelas judul R+T rawan bias karena views sudah diketahui.
- 11 video berumur < 7 hari. Korelasi dihitung ulang tanpa mereka (n = 37). Dengan ±26 uji, hasil |ρ| ≈ 0,35–0,40 masih bisa kebetulan.
- Hanya teks yang dianalisis. Visual, suara, musik, dan thumbnail tidak.


---

# Lampiran

## Lampiran A — Angka per video (urut views; * = umur < 7 hari saat dibaca 22 Des)

kal = kalimat menurut tanda baca otomatis YouTube (ASR); kutip = pasangan tanda kutip di panel (tidak konsisten di ASR, batas bawah); aku = I/me/my/mine/I'm/I'd/I've; kamu = you/your/you're/…

| # | judul | views | umur hr | dtk | kata | wpm | kal | rata2 kata/kal | % frag<=3 | tanya | kutip | digit | aku | kamu |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Sorry ⚡️ | 21,557,070 | 17 | 157 | 735 | 280.9 | 103 | 7.1 | 25 | 6 | 2 | 2 | 65 | 15 |
| 2 | Tangled 🎀 | 21,281,124 | 11 | 135 | 654 | 290.7 | 58 | 11.3 | 3 | 0 | 2 | 1 | 49 | 14 |
| 3 | Old Souls 🪐 | 19,053,427 | 14 | 172 | 770 | 268.6 | 91 | 8.5 | 12 | 1 | 7 | 8 | 51 | 9 |
| 4 | Spinning 🌀 | 18,451,283 | 14 | 168 | 743 | 265.4 | 108 | 6.9 | 25 | 5 | 1 | 2 | 59 | 30 |
| 5 | Stitched Together 💔 | 13,857,638 | 14 | 174 | 781 | 269.3 | 78 | 10.0 | 13 | 0 | 2 | 0 | 41 | 3 |
| 6 | Achoo! 🦠 | 12,952,123 | 16 | 163 | 710 | 261.3 | 101 | 7.0 | 16 | 1 | 10 | 10 | 41 | 21 |
| 7 | 5 Second Rule ⏳ | 11,250,313 | 16 | 158 | 744 | 282.5 | 96 | 7.8 | 21 | 0 | 3 | 9 | 56 | 2 |
| 8 | The Girl In The Tower 🏰 | 10,343,295 | 11 | 164 | 785 | 287.2 | 69 | 11.4 | 6 | 1 | 4 | 2 | 47 | 5 |
| 9 | Game Over 🕹️ | 10,008,570 | 15 | 177 | 764 | 259.0 | 99 | 7.7 | 18 | 2 | 4 | 5 | 67 | 20 |
| 10 | The Potter 🧱 | 7,127,659 | 8 | 152 | 690 | 272.4 | 79 | 8.7 | 11 | 0 | 4 | 3 | 36 | 14 |
| 11 | The Medication ❤️‍🩹 | 7,068,477 | 17 | 166 | 739 | 267.1 | 119 | 6.2 | 25 | 2 | 0 | 2 | 68 | 4 |
| 12 | Arms & Legs 🪵 | 6,703,236 | 2* | 152 | 689 | 272.0 | 69 | 10.0 | 12 | 0 | 2 | 1 | 60 | 6 |
| 13 | Stolen Treasure ✨ | 6,653,512 | 6* | 150 | 704 | 281.6 | 73 | 9.6 | 19 | 0 | 1 | 10 | 59 | 10 |
| 14 | Zeniths 🦉 | 6,424,531 | 15 | 168 | 738 | 263.6 | 86 | 8.6 | 14 | 2 | 0 | 3 | 21 | 5 |
| 15 | Fruits & Veggies 🥦 | 6,347,696 | 14 | 172 | 723 | 252.2 | 79 | 9.2 | 10 | 2 | 0 | 0 | 35 | 5 |
| 16 | The Mars Project 📡 | 6,347,532 | 17 | 159 | 752 | 283.8 | 74 | 10.2 | 7 | 2 | 5 | 8 | 40 | 5 |
| 17 | Bad Karma 🕷️ | 5,199,543 | 2* | 154 | 689 | 268.4 | 69 | 10.0 | 7 | 0 | 3 | 6 | 47 | 9 |
| 18 | Keep Swimming 🐳 | 5,171,430 | 4* | 158 | 718 | 272.7 | 87 | 8.3 | 25 | 3 | 10 | 4 | 40 | 13 |
| 19 | Senses 🦋 | 5,052,100 | 17 | 165 | 727 | 264.4 | 112 | 6.5 | 24 | 1 | 7 | 0 | 34 | 9 |
| 20 | Closing Storm ☔️ | 4,849,191 | 16 | 147 | 654 | 266.9 | 76 | 8.6 | 7 | 0 | 5 | 1 | 33 | 6 |
| 21 | Family Faceoff 🌟 | 4,684,806 | 8 | 176 | 686 | 233.9 | 105 | 6.5 | 30 | 0 | 3 | 9 | 21 | 7 |
| 22 | Ugly ✨ | 4,677,453 | 15 | 176 | 749 | 255.3 | 96 | 7.8 | 15 | 0 | 7 | 0 | 37 | 4 |
| 23 | A Rotating World 🪐 | 4,467,692 | 18 | 173 | 733 | 254.2 | 96 | 7.6 | 19 | 1 | 8 | 1 | 29 | 8 |
| 24 | The League ❄️ | 4,401,950 | 7 | 165 | 727 | 264.4 | 84 | 8.7 | 13 | 1 | 3 | 1 | 32 | 10 |
| 25 | Origami 📌 | 4,273,654 | 15 | 176 | 755 | 257.4 | 84 | 9.0 | 18 | 0 | 1 | 0 | 48 | 9 |
| 26 | Flavors 🍋 | 4,178,782 | 10 | 148 | 718 | 291.1 | 73 | 9.8 | 12 | 2 | 8 | 2 | 60 | 16 |
| 27 | The Mole 🫟 | 4,128,680 | 12 | 173 | 739 | 256.3 | 79 | 9.4 | 19 | 0 | 1 | 9 | 33 | 6 |
| 28 | Hexed 🪄 | 3,809,140 | 13 | 174 | 754 | 260.0 | 96 | 7.9 | 21 | 2 | 0 | 4 | 52 | 7 |
| 29 | Diagonal Love 💞 | 3,488,066 | 16 | 168 | 746 | 266.4 | 106 | 7.0 | 26 | 2 | 9 | 0 | 28 | 12 |
| 30 | Snake Tales 🐍 | 2,795,893 | 7 | 170 | 736 | 259.8 | 114 | 6.5 | 18 | 5 | 1 | 6 | 59 | 13 |
| 31 | Playground Plains 🛝 | 2,747,429 | 9 | 167 | 743 | 266.9 | 77 | 9.6 | 9 | 0 | 3 | 0 | 30 | 7 |
| 32 | Oops! ⚠️ | 2,682,435 | 17 | 156 | 654 | 251.5 | 103 | 6.3 | 25 | 0 | 6 | 3 | 34 | 5 |
| 33 | The Body Store 🛍️ | 2,452,647 | 7 | 159 | 743 | 280.4 | 84 | 8.8 | 6 | 2 | 4 | 8 | 55 | 13 |
| 34 | Finder's Keepers 🎣 | 2,425,707 | 11 | 150 | 731 | 292.4 | 77 | 9.5 | 8 | 1 | 10 | 2 | 54 | 11 |
| 35 | The Machine 🥤 | 2,335,017 | 12 | 171 | 744 | 261.1 | 103 | 7.2 | 17 | 0 | 5 | 6 | 57 | 4 |
| 36 | Skins 🔑 | 2,205,163 | 14 | 168 | 758 | 270.7 | 95 | 8.0 | 11 | 1 | 3 | 2 | 61 | 10 |
| 37 | Paper & Ink 🖋️ | 2,092,842 | 2* | 152 | 702 | 277.1 | 68 | 10.3 | 4 | 1 | 2 | 2 | 71 | 6 |
| 38 | Marbles 🫧 | 1,931,926 | 6* | 176 | 725 | 247.2 | 92 | 7.9 | 21 | 0 | 2 | 0 | 25 | 2 |
| 39 | Hold Your Breath 🫁 | 1,876,374 | 1* | 144 | 636 | 265.0 | 55 | 11.6 | 5 | 0 | 1 | 11 | 50 | 4 |
| 40 | Rats 🐀 | 1,746,039 | 9 | 158 | 704 | 267.3 | 91 | 7.7 | 12 | 2 | 3 | 0 | 39 | 8 |
| 41 | Ghosts 👻 | 1,675,417 | 15 | 175 | 793 | 271.9 | 87 | 9.1 | 11 | 0 | 10 | 3 | 39 | 10 |
| 42 | The Stack 📈 | 1,647,086 | 10 | 149 | 686 | 276.2 | 62 | 11.1 | 6 | 0 | 6 | 7 | 40 | 13 |
| 43 | No Speaking 🗣️ | 1,467,157 | 3* | 154 | 696 | 271.2 | 71 | 9.8 | 7 | 1 | 3 | 0 | 40 | 6 |
| 44 | The Upgrade 💎 | 1,379,262 | 2* | 155 | 673 | 260.5 | 63 | 10.7 | 11 | 0 | 9 | 1 | 25 | 6 |
| 45 | The Beanstalk 🌱 | 1,221,988 | 11 | 143 | 698 | 292.9 | 71 | 9.8 | 10 | 0 | 14 | 1 | 45 | 10 |
| 46 | Smile! 📸 | 1,075,890 | 11 | 154 | 694 | 270.4 | 85 | 8.2 | 19 | 0 | 2 | 3 | 31 | 9 |
| 47 | Light Of Life 🕯️ | 936,473 | 3* | 152 | 682 | 269.2 | 85 | 8.0 | 18 | 3 | 8 | 1 | 46 | 14 |
| 48 | Rolling 🌪️ | 741,155 | 2* | 149 | 684 | 275.4 | 69 | 9.9 | 16 | 2 | 7 | 1 | 33 | 10 |

## Lampiran B — Kalimat pertama, tipe hook, 'You see,'

Kode hook: a = syarat maut ("if you ever X, you die"), b = larangan/kewajiban ("only one rule. Never…", "nobody is allowed…"), c = kategori lahir ("every kid is born either X or Y"), d = syarat-akibat bukan maut, e = struktur dunia, f = batas hitungan, g = ritual/umur, h = misteri tokoh. Kolom terakhir = deteksi otomatis kata akibat (kasar; angka resmi waktu-akibat ada di §2 hasil coding manual).

| # | judul | kalimat pertama | tipe hook | 'You see,' (m:ss) + 10 kata berikutnya | kalimat akibat pertama (m:ss) |
|---|---|---|---|---|---|
| 1 | Sorry ⚡️ | In this world, there's only one rule. | b | 0:02 — if you say sorry to someone, whatever's wrong with them | 0:02: You see, if you say sorry to someone, whatever's wrong with them becomes yours. |
| 2 | Tangled 🎀 | In this world, if you ever cut your hair, you die. | a | 0:02 — every person you've ever met has had the same hair | 0:00: In this world, if you ever cut your hair, you die. |
| 3 | Old Souls 🪐 | In this world, every kid is born either a new soul or an old soul. | c | 0:03 — a new soul is brand new. | 0:07: When someone dies, their soul jumps into a brand new baby somewhere. |
| 4 | Spinning 🌀 | In this world, if you ever stop spinning, you die. | a | 0:02 — the day you're born, you're put inside your very own | 0:00: In this world, if you ever stop spinning, you die. |
| 5 | Stitched Together 💔 | In this world, every kid is born either a left or a right. | c | 0:02 — a left is only the left half of a person. | 0:10: And when a left and a right, who truly love each other pressed together, |
| 6 | Achoo! 🦠 | In this world, nobody is ever allowed to sneeze. | b | 0:02 — 15 years ago, a virus wiped out almost everybody. | 0:18: You sneeze once, you go over the wall. |
| 7 | 5 Second Rule ⏳ | In this house, anything that stays on the floor for 5 seconds belongs to the floor. | d | 0:04 — the second something lands, the floor starts counting. | 0:00: In this house, anything that stays on the floor for 5 seconds belongs to |
| 8 | The Girl In The Tower 🏰 | In this town, there's only one rule. | b | 0:03 — if you see her face, you see the exact moment | 0:03: You see, if you see her face, you see the exact moment you're going |
| 9 | Game Over 🕹️ | In this world, if you ever lose a video game, you get sucked inside it. | d | 0:03 — that's why most kids are scared to play. | 0:00: In this world, if you ever lose a video game, you get sucked inside |
| 10 | The Potter 🧱 | In this world, everyone is made of clay, and the potter can reshape anyone he wants. | e | 0:03 — when you're a kid, you're soft. | — |
| 11 | The Medication ❤️‍🩹 | There was always something strange about Dr. Finch. | h | 0:01 — he's been my doctor since the day I was born. | 0:34: The whole bottle gone. |
| 12 | Arms & Legs 🪵 | In this world, every person is either born with arms or with legs. | c | 0:02 — legs people can run anywhere, but they can't hold a | 0:06: And arms people can hold anything, but they can't take one step. |
| 13 | Stolen Treasure ✨ | In this world, if you hide something you stole for 7 years, it's legally yours. | d | 0:03 — the second something gets stolen, a glowing number appears on | 0:00: In this world, if you hide something you stole for 7 years, it's legally |
| 14 | Zeniths 🦉 | In this world, the luckiest thing that can ever happen to you is finding the zenith. | e | 0:03 — a zenith is the rarest beast alive. | 0:23: Win the final, and you become champion. |
| 15 | Fruits & Veggies 🥦 | In this world, everyone is born either a fruit or a vegetable. | c | 0:02 — fruits are sweet and delicious, and veggies are bitter and | 1:14: The morning after the Ruby twins were taken, I walked past the house they |
| 16 | The Mars Project 📡 | In this world, the whole world is watching me 24/7. | e | 0:02 — I was selected to be one of the 12 teenagers | 0:20: The speaker said, "Never take your pin off. |
| 17 | Bad Karma 🕷️ | In this world, if you live a bad life, you come back as a bug. | d | 0:03 — 3 days after you're buried, something crawls out of your | 0:42: On her mantle, she keeps an old silver coin under a glass dome. |
| 18 | Keep Swimming 🐳 | In this world, if you ever stop swimming, you die. | a | 0:02 — the second you stop swimming, you've only got 10 seconds | 0:00: In this world, if you ever stop swimming, you die. |
| 19 | Senses 🦋 | In this world, everyone is born with only one sense. | c | — | 0:21: But down here, the dark keeps us alive because of the moths. |
| 20 | Closing Storm ☔️ | In this town, the circle gets smaller every year. | e | 0:03 — our whole town sits inside a purple storm wall, taller | 0:03: You see, our whole town sits inside a purple storm wall, taller than the |
| 21 | Family Faceoff 🌟 | In this world, Family Face Off is the happiest show on TV, and nobody at home ever sees what happens during the commercials. | e | 0:05 — my family has watched it every Sunday since I was | 0:59: Take melatonin. |
| 22 | Ugly ✨ | In this world, everyone has to be as ugly as possible. | b | 0:02 — something lives on top of our mountain. | 0:10: We call it the finder because whatever the finder finds, it keeps. |
| 23 | A Rotating World 🪐 | In this world, everyone lives inside a giant ball floating in the middle of space. | e | 0:03 — it always rolls until its heaviest side is at the | 0:12: That's where the rich families live in giant stone houses with gold roofs and |
| 24 | The League ❄️ | In this world, everyone gets a superpower on the worst day of their life. | d | 0:02 — your power always matches the day. | — |
| 25 | Origami 📌 | In this world, the most powerful thing in the entire world is paper. | e | 0:02 — everything here is made of paper. | — |
| 26 | Flavors 🍋 | In this world, every person is born with a flavor. | c | 0:03 — you can smell it on people from across the room. | — |
| 27 | The Mole 🫟 | In this town, once a year, we lower one person to the mole. | g | 0:02 — on vote night, the whole town stands in the square, | 0:02: You see, on vote night, the whole town stands in the square, and everyone |
| 28 | Hexed 🪄 | In this town, two witch families have been at war for 300 years. | e | 0:02 — Hollow is split in half by a river. | 0:18: That night, the whole town packs into a stone circle in the woods, and |
| 29 | Diagonal Love 💞 | In this world, everyone is born as a chess piece. | c | 0:02 — our whole town is one giant chessboard. | 0:26: If they do, you get taken. |
| 30 | Snake Tales 🐍 | In this world, everyone is born with a snake tail. | c | 0:05 — four times our town has hanged him. | 0:15: Mom keeps mine in the attic. |
| 31 | Playground Plains 🛝 | In this world, kids live in the wild, and grown-ups are only allowed to film us. | e | 0:03 — when you turn five, they let you go on the | 0:28: Nature must take its course. |
| 32 | Oops! ⚠️ | In this world, nobody is allowed to make any mistakes. | b | 0:02 — nobody's made one in 500 years. | 0:46: It bonked its head on the tower, then sat down on a fountain, then |
| 33 | The Body Store 🛍️ | In this world, you don't grow up. | g | 0:04 — there's only one place to get one, the body store. | 1:24: It takes 10 years, Loot said. |
| 34 | Finder's Keepers 🎣 | In this world, whatever you fish out of the lake is yours. | d | 0:02 — the whole world is ice, and the only water that | 0:00: In this world, whatever you fish out of the lake is yours. |
| 35 | The Machine 🥤 | In this world, there is one light left in the whole desert, and we pray to it. | e | 0:03 — when the bombs destroyed our city, our grandparents crawled out | 0:26: Night belongs to God. |
| 36 | Skins 🔑 | In this city, every baby is born holding the key to its own body. | c | 0:02 — we all have a glowing gem in the back of | 0:05: Click someone else's key into yours, and your body drops like a puppet with |
| 37 | Paper & Ink 🖋️ | In this world, every kid is born either paper or ink. | c | 0:02 — paper kids are born blank, white from head to toe, | 0:11: Draw a bandage on a cut, and it heals. |
| 38 | Marbles 🫧 | In this world, everyone lives inside their own glass marble. | e | 0:04 — our town sits on an island floating in the clouds. | 0:34: Keeps. |
| 39 | Hold Your Breath 🫁 | In this world, every person is only allowed to take 1 million breaths. | f | 0:02 — every baby is born with a number glowing on their | 0:00: In this world, every person is only allowed to take 1 million breaths. |
| 40 | Rats 🐀 | In this world, rats the size of houses circle our town every night. | e | 0:04 — I'm a tooth fairy. | 0:11: So, rats gnaw or they die. |
| 41 | Ghosts 👻 | In this world, we all live inside a giant maze. | e | 0:03 — the maze goes on forever, and every part of it | 0:20: If one touches you, you're gone. |
| 42 | The Stack 📈 | In this world, everyone lives on nine levels. | e | 0:03 — it's nine giant rings of land stacked down and down | 0:25: When you're born, you get matched with one other baby born on the exact |
| 43 | No Speaking 🗣️ | In this world, if you ever say a single word, you die. | a | 0:02 — the second a word slips out of your mouth, you | 0:00: In this world, if you ever say a single word, you die. |
| 44 | The Upgrade 💎 | In this world, if you ever hate someone, you can trade them for a better version. | d | 0:03 — our whole world is made of crystal. | — |
| 45 | The Beanstalk 🌱 | In this world, there's only one rule. | b | 0:02 — at night, if you ever stand near it, you can | 0:14: My mom died last winter. |
| 46 | Smile! 📸 | In our town, if you ever see a white glare in the back of a night photo, it's already too late. | d | 0:05 — it's tall, long, black coat, and where its face should | 0:10: You only ever see it in the back of pictures taken after dark. |
| 47 | Light Of Life 🕯️ | In this world, light doesn't exist. | e | 0:01 — the sun exploded just 5 years ago. | 0:20: When mom was taken, my big brother Logan promised her I'd never go dark. |
| 48 | Rolling 🌪️ | In this world, if you ever stop rolling, you die. | a | 0:02 — the second you stop, you start turning to stone, starting | 0:00: In this world, if you ever stop rolling, you die. |

## Lampiran C — Peta beat per video (% durasi; coding manual, ±1 segmen panel = ±4–8 dtk)

Kolom 'aku%' = kalimat pertama yang memakai I/me/my (otomatis). Kode twist: BT pengkhianatan orang dipercaya, NC narator penyebab/pelaku, RR aturan ditafsir ulang, RF aturan dipalsukan/disalahgunakan penguasa, ID tukar/ungkap identitas, SA pengorbanan, LH celah aturan/aturan berbalik ke penjahat. DT = pembalikan lanjutan ≥80%, LL = 1–2 kalimat terakhir membawa info baru.

| judul | aku% | stake% | pemicu% | ungkap1% | twist% | akhir% | twist types | DT | LL |
|---|---|---|---|---|---|---|---|---|---|
| Sorry ⚡️ | 4 | 8 | 13 | 26 | 34 | 82 | BT LH | 1 | 0 |
| Tangled 🎀 | 5 | 17 | 17 | 37 | 70 | 93 | BT NC | 1 | 1 |
| Old Souls 🪐 | 12 | 13 | 35 | 45 | 55 | 84 | ID BT LH | 1 | 0 |
| Spinning 🌀 | 17 | 42 | 18 | 27 | 69 | 90 | NC | 1 | 0 |
| Stitched Together 💔 | 12 | 17 | 26 | 39 | 59 | 76 | RF BT LH | 1 | 0 |
| Achoo! 🦠 | 19 | 17 | 26 | 36 | 68 | 94 | RF BT | 1 | 1 |
| 5 Second Rule ⏳ | 9 | 10 | 28 | 28 | 56 | 73 | RR BT LH | 0 | 0 |
| The Girl In The Tower 🏰 | 17 | 16 | 24 | 45 | 54 | 98 | ID BT LH | 1 | 1 |
| Game Over 🕹️ | 3 | 3 | 11 | 29 | 77 | 93 | BT RR ID | 1 | 1 |
| The Potter 🧱 | 14 | 18 | 35 | 40 | 66 | 86 | SA LH | 1 | 0 |
| The Medication ❤️‍🩹 | 1 | 11 | 16 | 29 | 55 | 85 | RF BT LH | 1 | 0 |
| Arms & Legs 🪵 | 8 | 9 | 24 | 49 | 77 | 88 | NC ID | 1 | 0 |
| Stolen Treasure ✨ | 15 | 15 | 30 | 35 | 47 | 83 | ID SA | 0 | 0 |
| Zeniths 🦉 | 18 | 17 | 41 | 52 | 65 | 90 | BT ID LH | 1 | 0 |
| Fruits & Veggies 🥦 | 24 | 27 | 38 | 43 | 65 | 88 | BT SA | 1 | 0 |
| The Mars Project 📡 | 0 | 15 | 19 | 42 | 64 | 79 | RF BT LH | 0 | 0 |
| Bad Karma 🕷️ | 10 | 10 | 34 | 59 | 67 | 81 | NC BT | 1 | 0 |
| Keep Swimming 🐳 | 26 | 21 | 30 | 49 | 58 | 70 | BT LH | 0 | 0 |
| Senses 🦋 | 20 | 22 | 28 | 55 | 73 | 85 | RF BT LH | 1 | 0 |
| Closing Storm ☔️ | 1 | 0 | 28 | 48 | 71 | 88 | RF NC | 1 | 0 |
| Family Faceoff 🌟 | 3 | 6 | 41 | 41 | 53 | 92 | RF ID | 1 | 0 |
| Ugly ✨ | 21 | 19 | 25 | 45 | 58 | 86 | LH | 1 | 0 |
| A Rotating World 🪐 | 33 | 24 | 29 | 38 | 64 | 91 | RF BT LH | 1 | 0 |
| The League ❄️ | 9 | 32 | 28 | 28 | 80 | 91 | RF NC | 1 | 1 |
| Origami 📌 | 10 | 12 | 27 | 41 | 47 | 89 | BT LH | 1 | 0 |
| Flavors 🍋 | 7 | 9 | 14 | 30 | 40 | 93 | NC SA | 1 | 0 |
| The Mole 🫟 | 12 | 42 | 42 | 45 | 55 | 95 | BT LH | 1 | 0 |
| Hexed 🪄 | 5 | 22 | 32 | 36 | 61 | 79 | ID RF SA | 1 | 1 |
| Diagonal Love 💞 | 9 | 20 | 28 | 40 | 64 | 89 | BT LH | 1 | 0 |
| Snake Tales 🐍 | 9 | 9 | 12 | 38 | 47 | 92 | ID RR LH | 1 | 1 |
| Playground Plains 🛝 | 21 | 19 | 31 | 50 | 59 | 77 | RF LH | 0 | 0 |
| Oops! ⚠️ | 14 | 35 | 14 | 30 | 74 | 85 | BT LH | 1 | 0 |
| The Body Store 🛍️ | 22 | 21 | 20 | 35 | 40 | 92 | RF BT ID | 1 | 1 |
| Finder's Keepers 🎣 | 15 | 34 | 13 | 34 | 75 | 88 | RR BT SA | 1 | 0 |
| The Machine 🥤 | 26 | 25 | 38 | 46 | 61 | 84 | RF NC | 1 | 0 |
| Skins 🔑 | 15 | 26 | 30 | 32 | 64 | 71 | BT LH | 0 | 0 |
| Paper & Ink 🖋️ | 15 | 22 | 38 | 41 | 55 | 72 | BT SA | 0 | 0 |
| Marbles 🫧 | 16 | 9 | 21 | 30 | 49 | 80 | RR SA LH | 1 | 0 |
| Hold Your Breath 🫁 | 7 | 17 | 18 | 51 | 62 | 88 | RR | 1 | 0 |
| Rats 🐀 | 3 | 29 | 36 | 41 | 65 | 80 | BT RF LH | 1 | 0 |
| Ghosts 👻 | 26 | 25 | 33 | 42 | 42 | 81 | RR BT LH | 1 | 0 |
| The Stack 📈 | 27 | 28 | 43 | 48 | 68 | 85 | NC BT | 1 | 0 |
| No Speaking 🗣️ | 25 | 15 | 20 | 36 | 48 | 81 | RF BT LH | 1 | 0 |
| The Upgrade 💎 | 21 | 17 | 23 | 33 | 73 | 86 | RR LH | 1 | 0 |
| The Beanstalk 🌱 | 14 | 9 | 14 | 29 | 56 | 76 | RR LH | 0 | 0 |
| Smile! 📸 | 21 | 20 | 23 | 60 | 80 | 95 | BT ID | 1 | 1 |
| Light Of Life 🕯️ | 13 | 11 | 21 | 31 | 39 | 90 | BT NC | 1 | 0 |
| Rolling 🌪️ | 26 | 23 | 23 | 39 | 52 | 89 | RR RF | 1 | 0 |

## Lampiran D — Dua kalimat terakhir semua 48 video

Kelas: IR ironi/simetri, QE hangat/emosional tenang, DK gelap/ganjil, LLT twist kalimat terakhir, CO komik/kemenangan, CL cliffhanger. callback = kalimat terakhir memakai ulang frasa/benda yang ditanam.

| judul | 2 kalimat terakhir | kata kal. terakhir | kelas | callback |
|---|---|---|---|---|
| Sorry ⚡️ | Dad spent my whole life making me say sorry. The one time he said it himself, it was the last thing he ever said. | 15 | IR | 1 |
| Tangled 🎀 | My whole life, I never let anybody get close enough to tangle with me. The one summer somebody did was my last. | 8 | IR | 1 |
| Old Souls 🪐 | Dad had to choose between his son and his best friend. Turns out there was only ever one of us. | 9 | IR | 1 |
| Spinning 🌀 | Everyone blames the voices. They should blame me. | 4 | DK | 1 |
| Stitched Together 💔 | Half this city is held together with thread. Our line doesn't wash off. | 5 | QE | 1 |
| Achoo! 🦠 | Hours turned into days. I was the only one left. | 6 | DK | 0 |
| 5 Second Rule ⏳ | In this house, nothing stays on the floor anymore. Somebody always picks it up. | 5 | QE | 1 |
| The Girl In The Tower 🏰 | That's when I realized who the old woman in my vision was. It was Lena holding my hand. | 6 | LLT | 1 |
| Game Over 🕹️ | For 6 years, I played as Apex. Now he's playing as me. | 5 | LLT | 1 |
| The Potter 🧱 | Out of everyone, the potter changes my face every week. Ada still knows it's me. | 5 | QE | 1 |
| The Medication ❤️‍🩹 | Dr. Finch spent 12 years making sure I could never get up. Now he's the one who can't. | 6 | IR | 1 |
| Arms & Legs 🪵 | A few hours later, Marco's mom came looking for me and found two little wooden dolls on my bed. She carried us to the bridge and threw us both into the reeds. | 13 | DK | 1 |
| Stolen Treasure ✨ | He hid me for seven years. In the end, he's the one who let me go. | 10 | IR | 1 |
| Zeniths 🦉 | Jasper asked if he could have her back. I told him he'd have to beat Moss first. | 9 | CO | 1 |
| Fruits & Veggies 🥦 | My whole life I was the grossest kid in town. For one night, I got to be the sweetest. | 9 | QE | 1 |
| The Mars Project 📡 | My pin is still buried at the bottom of that lake to this day. And as far as they know, so am I. | 9 | IR | 1 |
| Bad Karma 🕷️ | She screamed and slammed the door. She didn't know it was me and she never will. | 10 | DK | 0 |
| Keep Swimming 🐳 | I thought about the baby, the bag, and the three partners nobody would ever know about. "The listener got him," I said, "Nobody will ever know what really happened. | 13 | IR | 0 |
| Senses 🦋 | Terra said it was us or them. She was right. | 3 | IR | 1 |
| Closing Storm ☔️ | It bends around his brother's house, and it goes right down the middle of Rose's street. I painted that part myself. | 5 | IR | 1 |
| Family Faceoff 🌟 | A new family stood on the left cheering. And on the right, in a sweater that matched everyone else's, smiling and clapping for every answer, was dad. | 19 | DK | 1 |
| Ugly ✨ | She didn't put it back on. Neither did I. | 3 | QE | 1 |
| A Rotating World 🪐 | Sorry, Nathan. Somebody has to be the weight. | 6 | IR | 1 |
| The League ❄️ | I gave the most dangerous woman in the world the one thing she didn't have. And now she's planning my worst day. | 7 | CL | 1 |
| Origami 📌 | My whole life, all I could fold was a paper airplane. Turns out, that's all I ever needed. | 7 | CO | 1 |
| Flavors 🍋 | She didn't say, "See you after." I wouldn't have either. | 4 | QE | 1 |
| The Mole 🫟 | Sorry, Tobin. The mole doesn't smell names. | 5 | IR | 1 |
| Hexed 🪄 | The next morning, our granny's were just two old ladies yelling across the bridge. And when I sat down at my desk, there was a frog doodled on my homework in pencil with a little heart next to it. | 25 | LLT | 1 |
| Diagonal Love 💞 | He just stood there alone on the edge of the board. Zoe took my hand and we walked away in a straight line. | 12 | QE | 1 |
| Snake Tales 🐍 | He said he'd take me with him. He just didn't say all at once. | 7 | LLT | 1 |
| Playground Plains 🛝 | The young male is safe. His father isn't going anywhere. | 5 | QE | 1 |
| Oops! ⚠️ | Somebody farts in class every single day. And nobody has ever been happier. | 6 | CO | 1 |
| The Body Store 🛍️ | My fingers started tapping on the counter. I'm not the one doing it. | 6 | LLT | 1 |
| Finder's Keepers 🎣 | The next morning, every line in town came up with something again. All except for mine. | 4 | QE | 1 |
| The Machine 🥤 | It didn't have to. It had me. | 3 | DK | 0 |
| Skins 🔑 | But in the pit, every time Sterling feels a chill on the back of his neck, he freezes. And I fell asleep with my own key in my fist, just like the day I was born. | 18 | QE | 1 |
| Paper & Ink 🖋️ | She drew me into everything I wanted to be. The river showed me what was left underneath. | 8 | QE | 1 |
| Marbles 🫧 | Fair is fair. The first one I ever won back. | 7 | QE | 1 |
| Hold Your Breath 🫁 | I came out here because I didn't want to die. Now I never will. | 4 | IR | 1 |
| Rats 🐀 | He never opens his eyes, not once. Every time Otto loses a tooth, he squeezes his eyes shut so I can stay. | 15 | QE | 1 |
| Ghosts 👻 | Two years ago, dad went out into the dark to find me. This time I found him. | 5 | QE | 1 |
| The Stack 📈 | I spent my whole life wanting everything my brother had. I got it. | 3 | IR | 1 |
| No Speaking 🗣️ | In the morning, the town found a pile of dust outside the gate. And for once, it was actually white. | 7 | IR | 1 |
| The Upgrade 💎 | That night, Brutus didn't sleep in Nolan's yard. He walked into mine and curled up against the crystal fence on my side. | 14 | QE | 1 |
| The Beanstalk 🌱 | The next morning, Dad made just one cup of tea, and he slid it across the table to me. To this day, I still hear her every night calling from above. | 12 | DK | 1 |
| Smile! 📸 | Too late. Smile Cole. | 2 | LLT | 1 |
| Light Of Life 🕯️ | I walked home holding the half that was still lit. It isn't the tallest candle in town anymore. | 8 | IR | 1 |
| Rolling 🌪️ | The grinder picked him up in its teeth and carried him down into the dark. I got my mom back that night and the grinder still got its number. | 14 | IR | 1 |

## Lampiran E — Cek objektif kata judul di transkrip

| judul | views jt | umur | kata kunci judul muncul (x) | <=10 dtk | di 20% akhir | di 2 kalimat akhir |
|---|---|---|---|---|---|---|
| Sorry ⚡️ | 21.56 | 17 | 8 | 1 | 1 | 1 |
| Tangled 🎀 | 21.28 | 11 | 4 | 0 | 1 | 1 |
| Old Souls 🪐 | 19.05 | 14 | 6 | 1 | 0 | 0 |
| Spinning 🌀 | 18.45 | 14 | 3 | 1 | 1 | 0 |
| Stitched Together 💔 | 13.86 | 14 | 5 | 0 | 1 | 0 |
| Achoo! 🦠 | 12.95 | 16 | 9 | 1 | 0 | 0 |
| 5 Second Rule ⏳ | 11.25 | 16 | 24 | 1 | 1 | 1 |
| The Girl In The Tower 🏰 | 10.34 | 11 | 2 | 1 | 0 | 0 |
| Game Over 🕹️ | 10.01 | 15 | 18 | 1 | 1 | 0 |
| The Potter 🧱 | 7.13 | 8 | 9 | 1 | 1 | 1 |
| The Medication ❤️‍🩹 | 7.07 | 17 | 9 | 0 | 1 | 0 |
| Arms & Legs 🪵 | 6.70 | 2 | 20 | 1 | 1 | 0 |
| Stolen Treasure ✨ | 6.65 | 6 | 5 | 1 | 0 | 0 |
| Zeniths 🦉 | 6.42 | 15 | 7 | 1 | 1 | 0 |
| Fruits & Veggies 🥦 | 6.35 | 14 | 11 | 1 | 0 | 0 |
| The Mars Project 📡 | 6.35 | 17 | 2 | 0 | 0 | 0 |
| Bad Karma 🕷️ | 5.20 | 2 | 4 | 1 | 0 | 0 |
| Keep Swimming 🐳 | 5.17 | 4 | 8 | 1 | 0 | 0 |
| Senses 🦋 | 5.05 | 17 | 1 | 1 | 0 | 0 |
| Closing Storm ☔️ | 4.85 | 16 | 18 | 1 | 1 | 0 |
| Family Faceoff 🌟 | 4.68 | 8 | 1 | 1 | 0 | 0 |
| Ugly ✨ | 4.68 | 15 | 3 | 1 | 0 | 0 |
| A Rotating World 🪐 | 4.47 | 18 | 2 | 1 | 0 | 0 |
| The League ❄️ | 4.40 | 7 | 6 | 0 | 1 | 0 |
| Origami 📌 | 4.27 | 15 | 31 | 1 | 1 | 1 |
| Flavors 🍋 | 4.18 | 10 | 16 | 1 | 1 | 0 |
| The Mole 🫟 | 4.13 | 12 | 8 | 1 | 1 | 1 |
| Hexed 🪄 | 3.81 | 13 | 4 | 0 | 1 | 0 |
| Diagonal Love 💞 | 3.49 | 16 | 2 | 0 | 0 | 0 |
| Snake Tales 🐍 | 2.80 | 7 | 8 | 1 | 1 | 0 |
| Playground Plains 🛝 | 2.75 | 9 | 6 | 1 | 1 | 0 |
| Oops! ⚠️ | 2.68 | 17 | 11 | 1 | 1 | 0 |
| The Body Store 🛍️ | 2.45 | 7 | 1 | 1 | 0 | 0 |
| Finder's Keepers 🎣 | 2.43 | 11 | 3 | 1 | 0 | 0 |
| The Machine 🥤 | 2.34 | 12 | 3 | 1 | 1 | 0 |
| Skins 🔑 | 2.21 | 14 | 7 | 0 | 0 | 0 |
| Paper & Ink 🖋️ | 2.09 | 2 | 18 | 1 | 0 | 0 |
| Marbles 🫧 | 1.93 | 6 | 9 | 1 | 1 | 0 |
| Hold Your Breath 🫁 | 1.88 | 1 | 12 | 1 | 1 | 0 |
| Rats 🐀 | 1.75 | 9 | 8 | 1 | 1 | 0 |
| Ghosts 👻 | 1.68 | 15 | 12 | 1 | 0 | 0 |
| The Stack 📈 | 1.65 | 10 | 2 | 1 | 0 | 0 |
| No Speaking 🗣️ | 1.47 | 3 | 7 | 1 | 0 | 0 |
| The Upgrade 💎 | 1.38 | 2 | 5 | 1 | 0 | 0 |
| The Beanstalk 🌱 | 1.22 | 11 | 3 | 1 | 0 | 0 |
| Smile! 📸 | 1.08 | 11 | 17 | 1 | 1 | 1 |
| Light Of Life 🕯️ | 0.94 | 3 | 33 | 1 | 1 | 1 |
| Rolling 🌪️ | 0.74 | 2 | 12 | 1 | 1 | 0 |
t_f10: ya n=29 median 4.47 jt | tidak n=8 median 5.37 jt (mature)
t_l20: ya n=21 median 4.40 jt | tidak n=16 median 4.57 jt (mature)
t_ll: ya n=7 median 7.13 jt | tidak n=30 median 4.43 jt (mature)
title word in first 10 s AND last 20%: n=16 median 4.23 | otherwise n=21 median 4.68
all 48: f10 40 l20 26 ll 8 zero hits []

## Lampiran F — 'sorry', penanda sadar, kata bunyi, frasa berulang, angka, nama (keluaran skrip)

### 'sorry' (kalimat, m:ss, % durasi)
- Sorry ⚡️: 0:01 (1%) Never say sorry. | 0:02 (1%) You see, if you say sorry to someone, whatever's wrong with them becomes yours. | 0:11 (7%) If your mouth ever starts to say sorry, click. | 0:19 (12%) And dad never says sorry. | 0:50 (32%) Sorry. | 1:43 (66%) Sorry. | 2:12 (84%) I'm sorry. | 2:31 (96%) Dad spent my whole life making me say sorry.
- Tangled 🎀: 1:37 (72%) I'm sorry, she whispered.
- Old Souls 🪐: 1:26 (50%) I'm sorry, Jonah. | 2:17 (80%) "I'm sorry, Jonah."
- The Medication ❤️‍🩹: 1:14 (45%) I'm sorry, baby. | 2:09 (78%) I'm sorry, he said.
- Fruits & Veggies 🥦: 2:07 (74%) I'm sorry.
- The Mars Project 📡: 1:45 (66%) "Sorry," Ivy said.
- Bad Karma 🕷️: 1:48 (70%) I'm so sorry.
- Senses 🦋: 2:03 (75%) I'm sorry, she said.
- A Rotating World 🪐: 1:57 (68%) "Sorry, somebody has to be the wait. | 2:51 (99%) Sorry, Nathan.
- The Mole 🫟: 2:51 (99%) Sorry, Tobin.
- Diagonal Love 💞: 0:57 (34%) Sorry, man.
- Snake Tales 🐍: 1:30 (53%) Sorry, kid.
- Finder's Keepers 🎣: 1:57 (78%) "I'm sorry," he whispered.
- Skins 🔑: 2:33 (91%) She said she was sorry.
- Ghosts 👻: 2:05 (71%) "Sorry," Jayce said, and he ran straight for pink, holding the star out in front of him, l
- Smile! 📸: 2:04 (81%) I'm sorry, he whispered.
videos with sorry: 16

### penanda sadar ('Wait,' / 'Okay, think' / 'it hit me' / 'That's when' / 'realized' / 'understood' / 'I knew')
- Tangled 🎀: 1:42 (76%) Wait,
- Old Souls 🪐: 1:10 (41%) It hit me | 1:32 (54%) Wait, | 2:23 (83%) I knew
- Spinning 🌀: 2:05 (75%) Wait, | 2:30 (90%) I knew
- Stitched Together 💔: 2:14 (77%) understood | 2:24 (83%) I knew
- The Girl In The Tower 🏰: 1:15 (46%) Wait, | 2:15 (83%) Okay, think | 2:40 (98%) That's when
- Game Over 🕹️: 1:30 (51%) I knew | 2:11 (74%) That's when | 2:28 (84%) Okay, think | 2:29 (85%) I knew
- The Medication ❤️‍🩹: 1:02 (38%) Wait, | 2:21 (85%) Okay, think
- Arms & Legs 🪵: 1:19 (52%) Wait, | 1:21 (54%) I knew | 2:08 (85%) that's when
- Zeniths 🦉: 1:49 (65%) Wait,
- Bad Karma 🕷️: 1:48 (71%) understood | 2:05 (81%) Wait,
- Keep Swimming 🐳: 1:31 (58%) it hit me
- Senses 🦋: 1:28 (53%) that's when
- Closing Storm ☔️: 1:16 (52%) That's when
- Family Faceoff 🌟: 2:26 (83%) I knew
- The League ❄️: 2:06 (76%) realized
- Flavors 🍋: 0:32 (22%) that's when | 0:52 (35%) I knew
- Hexed 🪄: 2:02 (70%) it hit me
- Diagonal Love 💞: 1:08 (40%) that's when
- Snake Tales 🐍: 1:08 (40%) it hit me
- Playground Plains 🛝: 1:21 (49%) that's when
- The Body Store 🛍️: 1:53 (71%) I knew
- Finder's Keepers 🎣: 0:51 (34%) that's when
- Hold Your Breath 🫁: 1:14 (51%) That's when
- Rats 🐀: 1:35 (60%) And then it hit
- Ghosts 👻: 0:10 (6%) that's when
- No Speaking 🗣️: 1:01 (40%) Wait,
- The Upgrade 💎: 1:23 (54%) that's when | 1:58 (76%) Wait,
- The Beanstalk 🌱: 1:19 (56%) That's when | 1:46 (75%) Okay, think
- Light Of Life 🕯️: 0:46 (30%) Wait,
- Rolling 🌪️: 1:23 (56%) Wait,
total 46 in 30 videos; posisi %: 5.751 / 59.1 / 97.56

### kata bunyi (kalimat 1–3 kata yang berupa onomatope/seru)
- Sorry ⚡️ (2): 0:48 Click., 1:43 Click.
- Old Souls 🪐 (2): 1:26 Snap., 2:11 Clunk through the glass.
- Spinning 🌀 (7): 0:49 It was crack., 1:40 Tink., 1:44 Tink and again., 1:44 Tink., 2:03 You saw the crack., 2:07 The crack., 2:33 Clang.
- Stitched Together 💔 (1): 2:48 Snap.
- Achoo! 🦠 (1): 1:38 Dong dong dong.
- 5 Second Rule ⏳ (2): 0:47 Knock, knock, knock., 1:06 Knock knock.
- Game Over 🕹️ (1): 0:32 Crash.
- The Medication ❤️‍🩹 (2): 0:58 Crash., 2:37 Thud.
- Zeniths 🦉 (2): 2:17 Flash., 2:27 Boom.
- Fruits & Veggies 🥦 (2): 0:15 Sh., 2:41 Gulp.
- The Mars Project 📡 (2): 0:43 Clunk., 2:05 Splash!
- Bad Karma 🕷️ (1): 1:35 Crunch.
- Keep Swimming 🐳 (8): 0:21 Click, click., 1:15 Grant said, "Splash!, 1:16 Splash!, 1:17 Splash!, 1:19 Click, click., 1:31 Click, click, click., 1:51 Click, click, click., 2:16 Click, click, click.
- Senses 🦋 (10): 1:19 Flump!, 1:19 Flump!, 1:22 Crash., 1:36 Dun., 1:43 Clank., 2:02 Slam., 2:03 Click., 2:28 Whoosh!, 2:36 Flump!, 2:36 Fump!
- Family Faceoff 🌟 (1): 1:55 Flash dust.
- Ugly ✨ (7): 0:31 Splash into the lake., 1:47 Splash!, 2:12 "Splat.", 2:18 Clack!, 2:20 Splat!, 2:23 Clack!, 2:48 Splash.
- A Rotating World 🪐 (3): 1:38 "Plash!", 2:14 Click., 2:15 Click.
- Origami 📌 (5): 1:12 Crumple., 2:03 Pew, pew, pew., 2:08 Shing!, 2:44 Snap!, 2:51 Splash!
- The Mole 🫟 (2): 2:05 Slam, run, crunch., 2:10 Slam, run, crunch.
- Hexed 🪄 (1): 1:03 Flash.
- Diagonal Love 💞 (3): 1:45 "Click, click, click., 2:20 Crash., 2:34 "Thud grass!
- Snake Tales 🐍 (1): 2:08 Bang.
- Oops! ⚠️ (3): 0:34 Crack!, 0:45 "Hick!", 2:21 Slam!
- Rats 🐀 (1): 2:02 A crack split open.
- Ghosts 👻 (2): 1:13 Poof., 2:29 Flash.
- Smile! 📸 (2): 0:47 Pop., 2:05 Pop.
- Rolling 🌪️ (2): 1:01 Thump!, 1:02 Thump!
total 76; videos with any: (bug skrip; hitung manual: 26 video, ±72 kalimat bunyi setelah membuang 'crack' = ASR untuk 'Craig' di Spinning dan 'A crack split open' di Rats); most common: [('click', 21), ('splash', 8), ('crack', 5), ('knock', 5), ('crash', 4), ('flash', 4), ('slam', 4), ('snap', 3), ('tink', 3), ('dong', 3), ('crunch', 3), ('flump', 3), ('pew', 3), ('clunk', 2), ('thud', 2)]

### frasa berulang (n-gram 4–7 kata muncul >=2x berjarak >=30 dtk) = tanam→bayar verbal
- Tangled 🎀 (5): "i never let anybody get close enough" 0:20/2:10 ; "never let anybody get close enough to" 0:20/2:10 ; "let anybody get close enough to tangle" 0:21/2:10 ; "anybody get close enough to tangle with" 0:21/2:11 ; "get close enough to tangle with me" 0:21/2:11
- Old Souls 🪐 (3): "the space center and" 0:42/1:45 ; "i was born at 412" 1:03/1:37 ; "he looked at me" 2:01/2:42
- Spinning 🌀 (2): "you can't say no" 0:13/1:36 ; "and the whole town" 1:26/2:37
- Stitched Together 💔 (4): "right down the middle" 0:19/1:10 ; "woman in white gloves" 0:25/2:05 ; "didn't love her either" 1:02/1:54 ; "with a gold line" 1:09/1:44
- Achoo! 🦠 (2): "me up the wall" 0:54/1:57 ; "every night she checked my arms" 1:18/2:26
- 5 Second Rule ⏳ (2): "stays on the floor" 0:01/2:35 ; "on the kitchen floor" 1:19/2:21
- The Girl In The Tower 🏰 (1): "a white stuffed rabbit" 0:24/1:13
- Game Over 🕹️ (1): "never lost a race" 0:21/1:23
- The Potter 🧱 (1): "every kid in town" 0:08/0:45
- Arms & Legs 🪵 (3): "how a girl who couldn't walk got" 0:31/2:13 ; "a girl who couldn't walk got away" 0:32/2:13 ; "tiny bead bracelet on its wrist" 0:46/2:11
- Stolen Treasure ✨ (1): "number on my chest" 0:34/2:10
- Zeniths 🦉 (4): "three winters ago i" 0:30/1:50 ; "the bottom of the mountains" 0:33/1:46/1:49 ; "never won a fight" 0:45/2:05 ; "told me to sign up" 1:10/1:55
- The Mars Project 📡 (1): "the doors open and" 0:24/1:25
- Bad Karma 🕷️ (1): "i lifted the glass dome and" 1:07/1:42
- Senses 🦋 (2): "she said my dad" 0:52/2:03 ; "i grabbed the lamp" 1:40/2:25
- Closing Storm ☔️ (1): "where the storm will stop" 0:36/1:18
- Family Faceoff 🌟 (1): "we'll be right back" 1:14/1:54
- Ugly ✨ (1): "the prettiest thing it" 0:15/2:41
- A Rotating World 🪐 (1): "somebody has to be the" 1:57/2:51
- The League ❄️ (4): "the worst day of" 0:01/2:04 ; "came to our school she walked straight" 0:53/2:34 ; "and pinned a gold star on my" 0:55/2:36 ; "on every screen in the city" 1:11/2:00
- Origami 📌 (1): "you just have to keep going" 0:32/1:43
- Flavors 🍋 (2): "at the school gate" 0:18/2:23 ; "a little further away" 0:42/1:26
- The Mole 🫟 (2): "and it never goes back down hungry" 0:37/2:21 ; "the mole doesn't smell names" 1:40/2:51
- Hexed 🪄 (1): "magic lives in your blood" 1:09/2:02
- Diagonal Love 💞 (1): "the edge of the board" 0:29/2:44
- Snake Tales 🐍 (2): "the trap door dropped and" 0:07/2:31 ; "old lady from tulsa" 1:02/2:21
- Playground Plains 🛝 (2): "nature must take its course" 0:28/1:18/2:12 ; "the young male is" 1:10/2:44
- Oops! ⚠️ (1): "the whole city and" 0:26/1:26
- The Body Store 🛍️ (5): "years every 10 years" 0:27/1:29 ; "picks a new body" 0:28/1:30 ; "tap tap tap tap" 0:33/0:55/0:58/2:06 ; "a jar of coins" 0:37/2:25 ; "picked the cheapest thing on" 0:43/2:27
- Finder's Keepers 🎣 (3): "the next morning every line in town" 1:26/2:26 ; "next morning every line in town came" 1:26/2:26 ; "morning every line in town came up" 1:26/2:26
- The Machine 🥤 (2): "the dune at night" 0:25/2:04 ; "then the old drinker" 1:04/1:39
- Skins 🔑 (2): "and the law judges the body" 0:21/1:53 ; "the law judges the body his" 1:53/2:27
- Paper & Ink 🖋️ (3): "muscles in my legs" 0:45/1:54 ; "fins on my ankles" 0:49/1:52 ; "me the drawn boy" 0:52/2:21
- Marbles 🫧 (1): "i rolled to the edge" 0:56/2:31
- Ghosts 👻 (2): "whistled two little notes" 0:49/2:42 ; "in front of him" 2:07/2:48
- The Stack 📈 (1): "blank band on his wrist" 1:34/2:24
- The Upgrade 💎 (6): "through the crystal fence" 0:34/1:57 ; "against the crystal fence on my side" 0:37/2:33 ; "out over the rift" 1:12/1:48 ; "by the shirt and" 1:21/2:16 ; "came flying back up and" 1:27/2:22 ; "the same way rat used to" 1:55/2:27
- The Beanstalk 🌱 (1): "then one night they don't come back" 0:12/1:14
- Smile! 📸 (2): "on the seventh night" 0:19/1:10 ; "a picture of him" 0:35/1:24/1:45
- Light Of Life 🕯️ (1): "i'd never go dark" 0:22/1:52
repeated phrases per video: 0 / 1 / 6; videos with >=1: 40

### angka eksplisit (digit) dan waktu jam
- Sorry ⚡️: 30, 12
- Old Souls 🪐: 18, 18, 4:12, 412, 412, 412, 18
- Spinning 🌀: 10, 20
- Achoo! 🦠: 15, 5, 5, 5, 30, 30, 30, 30, 30, 15
- 5 Second Rule ⏳: 5, 5, 10, 1, 2, 3, 1, 2, 3
- The Girl In The Tower 🏰: 3, 10
- Game Over 🕹️: 6, 1, 6, 6, 6
- The Potter 🧱: 14, 6
- The Medication ❤️‍🩹: 12, 12
- Arms & Legs 🪵: 6
- Stolen Treasure ✨: 7, 7, 7, 7, 10:40, 7, 11:50, 11:57, 11:59
- Zeniths 🦉: 100, 10, 10
- The Mars Project 📡: 24, 7, 12, 2, 12, 4, 12, 30
- Bad Karma 🕷️: 3, 3, 94, 94, 18, 3
- Keep Swimming 🐳: 10, 16, 2, 10
- Closing Storm ☔️: 12
- Family Faceoff 🌟: 100, 300, 10, 101, 101, 280, 260, 101
- A Rotating World 🪐: 6
- The League ❄️: 2
- Flavors 🍋: 11, 2
- The Mole 🫟: 1, 20, 100, 40, 1, 10, 50, 1, 1
- Hexed 🪄: 300, 13, 13, 13
- Snake Tales 🐍: 12, 12, 3, 10, 20, 30
- Oops! ⚠️: 500, 100, 500
- The Body Store 🛍️: 200, 10, 10, 10, 10, 10
- Finder's Keepers 🎣: 7, 12
- The Machine 🥤: 30, 10, 20, 30, 30, 40
- Skins 🔑: 3, 14
- Paper & Ink 🖋️: 12, 4
- Hold Your Breath 🫁: 1, 13, 80,000, 4, 212,000, 48,000, 500, 3,000, 8, 80,000, 8
- Ghosts 👻: 10, 50, 2
- The Stack 📈: 9, 9, 1, 8, 8, 9:00, 3
- The Upgrade 💎: 16
- The Beanstalk 🌱: 2:00
- Smile! 📸: 3:33, 16, 3:33
- Light Of Life 🕯️: 5
- Rolling 🌪️: 5
jam: [('Old Souls 🪐', '4:12'), ('Stolen Treasure ✨', '10:40'), ('Stolen Treasure ✨', '11:50'), ('Stolen Treasure ✨', '11:57'), ('Stolen Treasure ✨', '11:59'), ('The Stack 📈', '9:00'), ('The Beanstalk 🌱', '2:00'), ('Smile! 📸', '3:33'), ('Smile! 📸', '3:33')]

### nama tokoh (kata kapital non-awal-kalimat, >=2x)
- Sorry ⚡️: 
- Tangled 🎀: Kayla
- Old Souls 🪐: Jupiter, Jonah, Gus
- Spinning 🌀: Craig, Leo
- Stitched Together 💔: Kane, Cain
- Achoo! 🦠: 
- 5 Second Rule ⏳: Tess
- The Girl In The Tower 🏰: Ruth, Dany, Lena
- Game Over 🕹️: Trailblaze, Apex, Roxy
- The Potter 🧱: Ada
- The Medication ❤️‍🩹: Dr, Sunday, Eli, Friday
- Arms & Legs 🪵: Marco
- Stolen Treasure ✨: Ashford
- Zeniths 🦉: Cinder, Drip, Moss, Jasper, Biscuit
- Fruits & Veggies 🥦: Leo, Ruby
- The Mars Project 📡: Mars, Ivy
- Bad Karma 🕷️: Meredith
- Keep Swimming 🐳: Grant
- Senses 🦋: Dex
- Closing Storm ☔️: Hollik, Roses
- Family Faceoff 🌟: TV, Sunday, Linda
- Ugly ✨: Rosie
- A Rotating World 🪐: Nathan, Lord, Mavis
- The League ❄️: Meera, Mera, Joe
- Origami 📌: Ox
- Flavors 🍋: Sophie
- The Mole 🫟: Tobin
- Hexed 🪄: Hollow, Thornwood, Fern
- Diagonal Love 💞: Zoe, Rafe
- Snake Tales 🐍: Sidewinder, Jack, Tulsa
- Playground Plains 🛝: 
- Oops! ⚠️: 
- The Body Store 🛍️: Loot
- Finder's Keepers 🎣: Micah
- The Machine 🥤: Jonah
- Skins 🔑: Kit, Sterling
- Paper & Ink 🖋️: Nure
- Marbles 🫧: Pip
- Hold Your Breath 🫁: 
- Rats 🐀: Rook, Otto
- Ghosts 👻: Jace, Jacece, Red
- The Stack 📈: Jake, David
- No Speaking 🗣️: Black, M, Walt, Paige
- The Upgrade 💎: Nolan, Rat, Brutus, Jordan
- The Beanstalk 🌱: 
- Smile! 📸: Danny, Cole, Mason
- Light Of Life 🕯️: Logan, Frank
- Rolling 🌪️: 
panjang huruf nama: 1 / 4.5 / 10

### pola kalimat akhir
[('every', 7), ('now', 4), ('my whole life', 3), ('spent my', 2), ('whole life', 2), ('turns out', 2), ('to this day', 2), ('the one time', 1), ('for 6 years', 1), ('spent 12', 1), ('in the end', 1), ('this time', 1)]

## Lampiran G — Catatan baca manual per video (catatan kerja, bahasa campur)

| video | hook | orang dipertaruhkan | pemicu | twist (m:ss) | akhir | tanam → bayar (m:ss) | judul |
|---|---|---|---|---|---|---|---|
| Ghosts | hook law+mechanism | stake dad(taken,narr fault)+friend Jace | incite "Until one day" 0:57 | twists: rule reinterpreted 1:13 (ghosts=people); friend betrayal 1:58 (rigged coin); reversal 2:22 | end quiet emotional bookend-inversion | plants: whistle 0:46->1:13,2:38; coin 1:37->1:58,2:44; orb 0:22->1:04,2:14; ice 1:29->2:22 | title=central noun |
| Ugly | law+mech | Rosie friend | "until one full moon" 0:44 | apparent betrayal->plan 1:42-2:07; loophole mirror 2:32 | callback to planted wish 0:44->2:50 quiet | plants mirror 1:20->2:32; "doesn't shine doesn't stay" 0:28->2:41 | title=rule word |
| Rolling | law+mech | mom | "Last week" 0:34 (cold open accident) ; "The night before" 0:50 | grown-ups know 1:17; dad taken 2:12 | ironic callback "still got its number" (phrase 1:25,1:33) | plants pigeon 1:05; "only eats statues" 0:34->2:01 | title=rule verb |
| Origami | law | flaw worst folder only planes never miss; grandpa | "Years later" 0:38; "Then at sunset" 0:55 | army betrayal letter 1:22; final loophole rope 2:37 | callback "Turns out..." | plants grandpa line 0:30->1:38; Ox "plane save our butts" 0:47; rope 0:47->2:37; letter 0:55->1:22 | title=central noun |
| KeepSwimming | law+mech | Grant mentor | "Then the big clicking came" 1:03 | mentor betrayal 1:32; revenge 1:51 | quiet coverup | plants baby 0:47->1:17; bag "for luck" 1:10; 3 partners 0:36->1:32,2:07 | title=rule phrase |
| GameOver | law | flaw arrogance/"always go left" 1:07->2:39 | "Then came the World Championship" 0:20 | Roxy betrayal 2:01; Apex crashed on purpose 2:16 (rule cause); identity swap 2:45 | identity swap last line | plants "Hey player one" 0:20->0:59; snap 1:43->2:30 | title=rule phrase |
| NoSpeaking | law+mech | Paige friend; Walt guardian | "Then a kid named Calvin" 0:31; "Then one night" 0:39 | guardian betrayal 1:14; Paige alive 1:38; Walt 2nd betrayal 2:05 | ironic callback white dust | plants ash 0:56; lantern 0:16->2:05,2:19; match once twice third | title=rule |
| 5SecondRule | "In this house" law+mech | dad, sister Tess | "Last year" 0:16; "Then one night" 0:45 | sister broke promise 1:20 + confession; dad alive (rule reinterpreted: taken things alive) 1:56 | bookend rule phrase new meaning happy | plants plate 0:24->1:59; knock 0:45->2:20 | title=rule phrase |
| MarsProject | law (watched 24/7) | Ivy friend | "until the voice came back on" 0:31; "Then one day" 0:51 | pins=cameras 1:07; we were the test 1:15; Ivy betrayal 1:41; fake death 2:05 | quiet cliff-ish "so am I" | plants heartbeat rule 0:15->1:23->2:15; spot by door 0:43->1:46 | title=setting |
| GirlTower | "In this town, there's only one rule. Never look at" law+mech | Lena; Miss Ruth | "Last summer" 0:26 | rabbit=Lena 1:14; Ruth killed Dany 1:28; drowning attempt; last-line twist old woman=Lena 2:40 | last-line twist warm | plants photo rabbit 0:18->1:14; lantern 0:26->2:03; Ruth can't swim 0:18->2:23; vision 1:06->2:12 | title=central character |
| Stack | law+mech (above) | twin Jake | "Then one night last winter" 1:04 | Jake pushed David 1:41; narrator framed by own swap 2:06 (narrator cause) | ironic "I got it." | plants band 0:48; muddy shoes 1:04->1:50->2:06 | title=world noun |
| League | law+mech | Joe friend; Meera | "And one morning, I noticed" 0:46 | Meera makes bad days 0:46/1:25; power=forget 2:12; narrator caused her worst day; Joe joins | cliffhanger "now she's planning my worst day" | plants powerless immunity 0:16->2:12; gold pin 0:38->2:30 | title=org noun |
| Sorry | "there's only one rule. Never say sorry." law+mech | dad | "Until one morning" 0:20 | dad uses kid 0:54; dad says sorry 2:12 (rule turns on villain) | ironic symmetry | plants remote 0:32; promise 1:24 | title=rule word |
| Beanstalk | "there's only one rule. Never climb the B." law+mech (voice of someone you miss; first times return, then one night don't) | mom dead, dad | "Then one night in March" 0:20; "A week later" 0:33 | dad's tea secret 0:42; mom made of memories (rule reinterpreted) 1:20; narrator pretends to stay (narrator trick) 1:48 | quiet eerie "still hear her" (no death/betrayal) | plants two cups 0:15->0:42->2:14; boat song wrong words 0:20->1:20; "then one night they don't come back" 0:08->1:12 | title=central noun |
| LightOfLife | law+mech (no light; candle from candle; hollow) | brother Logan | "lately the runs keep coming home one person short" 0:32; "So one night" | brother is the killer 0:47 ("My brother was the wind"); wax colours = people 1:08; "you pick who" -> narrator steps back (narrator chooses death of brother) 2:17 | ironic callback "isn't the tallest candle anymore" | plants "wind on the bridge" 0:32->0:59; tallest candle 0:24->2:25; "I pick who" 1:22->2:17; promise to mom 0:16->1:46 | title=central noun |
| Upgrade | law+mech (trade hated person) | dog Rat; Nolan bully | "Then one afternoon" 0:35 | Rat transformed 0:51; "Dogs can hate people too" 1:20; Brutus remembers love 1:53 (rule reinterpreted loophole) ; Nolan thrown -> becomes scared like Rat (ironic) | warm callback "curled up against the crystal fence on my side" (0:35) | plants scraps through fence 0:27->1:53->2:30; shaking 0:27->2:22 | title=rule noun |
| Stitched | law+mech (left/right join, gold line) | Nina | "Then one night, she came in crying" 0:46 | they joined after failing 1:08; note "It's not real" 1:26; stitching room 1:42; Kane betrayal 2:04; umbrella->rain washes paint 2:12 | callback/identity line "Our line doesn't wash off." | plants umbrella sunny 1:12->2:12; gold paint; cameras on screen 0:21->2:30 | title=rule concept |
| Hexed | "In this town, two witch families at war 300y" law+mech (claiming, 'Mine', red moon) | Fern rival; little sister | "One week before the red moon" 0:56 | body swap 1:03; "We were weapons" 1:47; narrator turns Fern into frog (sacrifice/loophole: nobody says it) 2:18 | warm reveal last line frog doodle heart (callback to frog prank 0:50) | plants frog prank 0:50->2:18->2:49; "if nobody says it, moon takes magic" 0:30->2:34; "magic lives in blood" 1:11->2:02 | title=central concept |
| FamilyFaceoff | law: happiest show + nobody sees commercials | dad, family | "So when we got picked" 0:10 | laser dust at commercial 1:13; survey 101 1:33; answer Big Linda = dad (callback joke) 2:24; Bakers were already in survey 2:42 (double twist) | eerie ending dad on screen | plants Big Linda joke 0:36->2:24; matching sweaters 0:42->2:42->2:51; 100 people 0:10->1:33 | title=central noun |
| Rats | law+mech (rat can't chew child's tooth) ; narr tooth fairy | Rook mentor/friend; Otto human kid | "Then one night, I noticed" 0:57 | Rook's teeth from the wall 1:04/1:35; set up to be seen 1:12/1:42 (friend betrayal) ; loud wings flaw used 2:06 | warm callback "squeezes his eyes shut so I can stay" (law never be seen) | plants loud wings 0:57->1:22->2:06; necklace 0:32->2:23; never be seen law 0:40->2:31 | title=central noun |
| FindersKeepers | law (whatever you fish is yours) + world | brother Micah | "Then one morning" 0:20 | boy = brother 0:51; lake people send cubes (world reveal) 1:07; town demands 1:32; Micah drags narrator 1:53 (loved-one betrayal); Micah lets go (sacrifice) 2:12 | quiet sad callback "All except for mine" | plants scarf 0:48->2:01 ("It floats"); tug=holding hand 1:17->2:28; "nobody swims" 2:08 | title=rule phrase |
| PlaygroundPlains | law (kids wild, grown-ups only film) + rule "Nature must take its course" | dad (crew) | "Last week, I tripped" 0:43; "That night, the storm came" 0:51 | storm fake 1:24-1:34; note "Ratings are down" 1:39; producer steps in himself (rule turns on villain) 2:09; parents step out | warm callback dad whisper "young male is safe" | plants pipe nozzle 0:43->1:24; dad whisper 0:36->1:11->2:37; rule phrase 0:25->1:19->2:09 | title=setting |
| Senses | law (one sense) + world + moths | Dex friend; Tara | "Until one morning, a girl came" 0:47 | lamps = bait 1:30; Tara betrayal (locks them) 2:01; narrator burns oil (reversal) 2:20 | ironic callback "It's you or us... She was right." | plants Dex smells fear 0:42->1:12->1:50->2:13; lock on lamp 1:04->1:43; oil 1:15->2:20 | title=rule concept |
| StolenTreasure | law (hide stolen 7y legally yours) + mechanism number/bell | Pops | "This morning I woke up and it said one day" 0:45 (deadline) | narrator is the stolen thing 0:53-1:11; Pops confession 1:19; narrator walks to Ashfords (choice) ; Pops lets go | warm ironic "In the end, he's the one who let me go." | plants barbecue chips 0:28->2:23; missing poster 0:53; birthmark 1:11->2:05; times 10:40, 11:50, 11:57, 11:59 | title=rule noun |
| BodyStore | law (buy grown-up body at 18) | Juno friend; mom | "On my 18th birthday" 0:32 | Loot leaves himself in bodies 1:03; every 10 years he finishes a kid 1:27; Juno is also tailor-filled 2:03 (friend not herself); narrator becomes Loot 2:27 (identity swap, villain wins) | eerie last-line "I'm not the one doing it." | plants tap tap 0:32->0:55->2:03->2:37; clearance 0:16->2:27; drawer kid body 0:16->1:52 | title=setting |
| Skins | "In this city" law + mech (key, wearing) | Kit coworker; mom | "My first night" 0:50; "Then one night" 1:08 | Sterling wears narrator 0:54; framed jewelry 1:08; Kit betrayal 1:48; narrator wears Sterling & confesses (rule turned on villain) 2:00 | warm callback own key in fist "like the day I was born" (0:00) | plants "only a wearer's confession can save you" 0:28->2:03; vault code 0:43->1:42; "law judges the body" 0:16->2:27; mom yanking key 1:00 | title=rule noun |
| Potter | law (clay, potter reshapes) + mech kiln 16 | Ada friend | "One night at the bakery" 0:53 | drying room hardens 1:01; Lyra hardened at 8 1:13; narrator too big (sacrifice) 1:40; potter reshapes narrator weekly as punishment 2:10 | warm callback "Ada still knows it's me." | plants made broad 0:21->1:40; tap own arm thumbprint 0:03->2:03; Lyra untouched 0:45->1:13 | title=central character |
| Marbles | law (live inside own glass marble) + "this morning, the sky dropped one that wasn't ours" (event in line 2!) | Pip friend, mom | event already in hook 0:00; "Then the clouds tore open" 0:37 | victims pulled up 0:53; crowd calls marbles (rule reinterpreted) 1:27; narrator sacrifices own house 2:03; island is a marble ring of giant hand 2:20 | warm callback "Fair is fair. The first one I ever won back." (0:32 keeps rule) | plants keeps rule 0:32->2:29->2:44; mom rails brakes 0:15->1:39; Pip jar 1:19->2:44 | title=central noun |
| FruitsVeggies | law (fruit or veg) + mech gobbler | Maya strawberry; Leo friend | "Then, night after night" 1:05 | jam marks 1:14; own door marked 1:44; Leo is marker (friend betrayal) 1:52; narrator covers self in chocolate & is eaten (sacrifice) 2:32 | warm-tragic identity "For one night, I got to be the sweetest." | plants chocolate fountain 0:51->2:17; Leo hates gobbler/"monster" 0:59/1:23->1:52; "goes home for a nap" 0:23->2:42; promise "I'll come right back" (broken) | title=rule nouns |
| Flavors | law (born with flavor) | Sophie neighbor | "Then one freezing Monday" 0:21 | smell moves not rubs 0:44 (narrator is cause); Sophie recorded sour 0:59; narrator gives it back, goes to hold (sacrifice) 2:05-2:17 | callback refrain "She didn't say, See you after. I wouldn't have either." | plants "See you after" 0:16->2:25; nurse sniff test 0:52->1:57; school gate 0:16->2:22 | title=rule noun |
| Oops | law (no mistakes) | dad; monster Oops | "This year, I was picked for perfect day" 0:22 | monster harmless 0:47; crack grows 1:13; dad cuts rope (parent betrayal) 1:56; fart saves 2:13 (comedic) | comedic bookend list "nobody has ever been happier" (0:08 list callback) | plants "Nobody even farts" 0:14->2:13->2:31; "never made a mistake" 0:22->1:56; trains/toast list 0:08->0:57->2:28 | title=central character/rule |
| SnakeTales | law (snake tail) + Jack cold-open "hang him, only catch skin" | Mom; Jack villain | "That week, my eyes went cloudy" 0:20 | town never hanged Jack 1:04; Jack takes narrator's skin 1:20; Jack impersonates narrator 1:37; whistling tell 2:00; hanged 2:31; snake babies last-line twist 2:36 | last-line twist + dark joke callback "He said he'd take me with him. He just didn't say all at once." | plants whistling 0:37->2:00; Flapjack dog 0:46->1:50; mom hugs too long 0:46->1:37; "I always talk when scared" 0:37->1:50 | title=central noun |
| Spinning | law+mech (stop spinning die; dust; voices) | friend Leo | "Then one day he challenged me" 0:31 | voices; Leo challenges 1:25; "Craig never told you" 1:56 (narrator is cause, voices are self) ; narrator kills Leo 2:31 (villain-narrator) | confessional twist "They should blame me." | plants voices at night 0:23->0:46; Benny's rim 0:51->1:56; "you can't say no" 0:15->1:35 | title=rule verb |
| BadKarma | law+mech (bad life -> bug) | Jesse (killed by narrator!), Meredith | "Then last month, Meredith got sick" 0:52 | narrator killed Jesse (cold confession 0:16); coin trade works 1:31; note: Meredith tricked kids (trusted elder betrayal) 1:43; narrator becomes monster alive 2:05 | quiet dark "She didn't know it was me and she never will." | plants coin story 0:46->1:14->1:43; golden dog 0:30; mom | title=central concept |
| OldSouls | law (new soul/old soul) + "the creepy part" + reveal at 18 exact minute | dad astronaut; Jonah; Gus | "The night before my 18th birthday" 1:00 | dad cut line 1:18; narrator = Jonah 1:34 (identity swap/narrator is victim); dad tries to kill again 2:11 (parent betrayal) ; Jonah's hidden valve 2:24 | ironic callback "Turns out there was only ever one of us." | plants Jonah fixes anything/backup 0:25->2:24; 4:12 1:00->1:10->1:34; Gus sign "Ask him who cut the line" 0:48->2:38; dad joke 0:44; "I'm sorry, Jonah" 1:26->2:16 | title=rule concept |
| HoldBreath | law+mech (1M breaths, number) | mom | "That night" 0:26 (bad lungs, 4 months = deadline) | bubbles=remaining breaths 1:08; infinity 1:30; swallowed but can't die 2:08 (wish backfire, eternal) | dark ironic "Now I never will." | plants hush doesn't have a number 0:34->1:14; mom holding hand 0:26->2:16; numbers 80,000, 212,000 | title=rule phrase |
| ArmsLegs | law+mech (arms or legs, partner) | Marco | "Then one morning, Marco tripped" 0:37 | doll 0:46; walking on Marco's legs 1:14 (narrator cause); legs stay -> turns to wood 2:00; Abby was doll 2:13 | dark last line "threw us both into the reeds" (callback reeds 0:37) | plants Abby poster bracelet 0:22->0:46->2:06; scab knee 0:37->1:37; "keep them past sunrise" 0:51->1:52 | title=rule nouns |
| RotatingWorld | law (ball, heaviest side bottom) | Nathan friend; Kenzie | "this spring, she picked Nathan" 0:42 | chained kids 1:06; "bottom isn't heavy, we are" 1:22; Nathan betrayal 1:50; key hidden in Kenzie's lap (narrator trick) 2:06; rich lock themselves (rule turned) 2:37 | ironic callback "Sorry, Nathan. Somebody has to be the weight." (Nathan's line 1:58) | plants wave 0:55->1:04; key on belt 1:22->1:38; Nathan's "somebody has to be the weight" 1:58->2:47; crown/spring | title=world description |
| DiagonalLove | law (chess piece) + "one law nobody breaks: black and white never touch" | Zoe; Rafe friend | "until one day her notes stopped" 0:47; "A week later" 1:16 | Rafe kept notes 1:08; Rafe betrayal 1:47; run diagonal (rule loophole) 2:06; off board grass 2:33; Rafe can't land (ironic) | warm callback "walked away in a straight line" | plants rooks straight lines 0:13->2:06; knights land only on squares 0:44->2:41; nobody returns from edge 0:30->2:29 | title=rule concept |
| Mole | "In this town, once a year we lower one person" law + mech (ink, mole smells wet ink) | Tobin friend | "Last year, somebody stole gold" 1:13; vote night 1:31 | Tobin framed Hail 1:22; Tobin swaps stones (friend betrayal) 1:35; narrator wipes ink on walls (loophole) 1:51; mole never goes back hungry -> narrator inks Tobin 2:45 | ironic callback "Sorry, Tobin. The mole doesn't smell names." (Tobin's line 1:38) | plants wet ink rubs off 0:20->1:51; 1 hour dry 0:12->1:51; "never goes down hungry" 0:36->2:22; cauldron ladle 0:58->2:38 | title=central creature |
| Zeniths | law (luckiest = finding zenith) | team Cinder Drip Moss; Jasper | "This summer" 1:09; "Then came the final" 1:25 | Biscuit = zenith, Jasper = lucky one 1:28-1:35; Cinder is the new zenith 1:49; Cinder evolves 2:13; Moss wins 2:32 | warm comedic callback "beat Moss first" | plants Moss never wins 0:43->2:32; Jasper checks flame 0:59->1:49; winner keeps team 0:23->2:39; Cinder found in snow 0:28->1:45 | title=central creature |
| Medication | NO law: "There was always something strange about Dr. Finch." (character-mystery hook) | Eli friend; mom | "Until one Sunday night" 0:27 | pills cause 0:51; mom knew 0:58; file heart for Eli 1:32 (doctor = villain); Eli betrayal 2:04; pills in coffee (planted object turned on villain) 2:21 | ironic symmetry "Now he's the one who can't." | plants coffee two sugars 0:07->2:03->2:29; listens to heart long 0:07->1:19; sock of pills 1:26->2:21; "Perfect" 0:14->1:19; heart buddies 0:27->2:11 | title=central object |
| ClosingStorm | "In this town, the circle gets smaller every year. This year, my house is outside it." law + personal stake in line 2 | Rosa friend; mom | stake in hook 0:00; "This year, his line cuts" 0:41 | paint controls storm 1:19 (rule reinterpreted); narrator paints wider 1:27; Hollik paints tiny circle 1:44 (villain counter); narrator becomes Hollik's painter (narrator corrupted) 2:10 | dark ironic "I painted that part myself." (callback bends around brother's house 0:46) | plants gnome 0:46->1:11; brother's house 0:46->2:18; burn arm 1:03 | title=rule concept |
| PaperInk | law (paper or ink) + water weakness | Nure | "Then one night, I pulled off my socks" 0:58 | chains 1:02; Nure drew chains (lover betrayal/possessive) 1:23; narrator swims, loses all drawings (sacrifice of self) 1:49 | quiet reflective "The river showed me what was left underneath." | plants scars from swimming 0:22->2:03; water washes ink 0:17->1:46; bridge 1:15->1:40 | title=rule nouns |
| Machine | law (one light, pray to it) | Jonah friend; mom | "Then the old drinker got sick" 1:05 | narrator's dreams real 1:18; old drinker never dreamed, chose victims (incl mom) 1:45; narrator sacrifices Jonah, becomes the one who names (narrator becomes villain) 2:24 | dark "It had me." | plants "I remember the sound" 0:42->2:32; tabs on crown 0:34->1:45->2:46; empty tray = hungry 0:38->2:07 | title=central object |
| Tangled | law (cut hair die) + tangle | Kayla | "Then, on the first day of summer" 0:23 | narrator secretly untangling 0:50; keeps them tied 1:16; Kayla knife 1:34 (lover betrayal); Kayla kills narrator anyway 2:06 | ironic bookend "never let anybody get close enough... The one summer somebody did was my last." | plants "never let anybody close enough to tangle" 0:15->2:06; cutting legal only if tangled 0:15->1:59 | title=rule concept |
| Smile | "In our town" law (white glare in night photo -> group chat) | Cole friend; Danny; Mason | "Last year, Cole's brother Danny" 0:31; "This October" 0:35 | red sneakers = Danny 1:32 (late reveal 60%); Cole using narrator 1:43; Cole photographs narrator (friend betrayal) 2:03; narrator becomes the creature, takes Cole 2:27 | dark last-line "Too late. Smile Cole." | plants red sneakers photo 0:35->1:32->2:11; tape flash 0:13->2:19; "last kid walks back" 0:28->2:16 | title=central phrase (photo) |
| Achoo | law (never sneeze) + Bless you | dad warden; mom | "Until one day, I found mom's old red scarf" 0:42 | mom alive outside 0:59 ; most never sick 1:06; dad lies 1:51 (parent betrayal); mom was gray all along 2:22 ; mom infects town (double twist) 2:33 | bleak last line "I was the only one left." | plants scarf dust 0:42->2:00; gloves 1:16->2:22; "gray cloud, hold your breath and run" 1:25->2:37; bless you 0:24 | title=rule sound |
