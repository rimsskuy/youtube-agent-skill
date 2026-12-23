# Analisis naskah 45 Short Rilo (C35): fase, video ≥1 jt, perbandingan dengan Format G v2

Sumber:
- 45 transkrip `riset/continuous/transkrip/C35-*.txt` (panel "Show transcript" YouTube).
- Baris per video di `sum-b3.md` dan `sum-b4.md`. Views dibaca 22 Des 2026.
- Angka otomatis (kata, wpm, posisi "You see,", "aku", "you") dihitung skrip `parse.py` / `analyze*.py`.
- **Tafsiran:** posisi twist, kelas penutup, nada, taruhan, jenis twist, pengecualian narator, dan "kemenangan publik" adalah coding manual satu pembaca (`coded.py`). Toleransinya ±1 segmen panel, kira-kira ±4–8 dtk.
- Tanda `*` di tanggal = umur < 7 hari saat dibaca. Views tebal = ≥ 1 jt.
- Format angka: min / median / maks.

## 1. Tabel per video (urut upload)

| # | tgl | judul | views | dtk | kata | wpm | pembuka | 'You see,' ≤10 dtk | twist utama % | kelas penutup | nada |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 10-26 | In This Town, You Become Your Costume 🎃 | 178 rb | 90 | 324 | 216.0 | In this town | ya (3 dtk) | 89 | komik-ironi | komedi |
| 2 | 10-27 | In This Town, Say Someone’s Name And They Appear 😳 | 965 rb | 63 | 229 | 218.1 | In this town | ya (3 dtk) | 75 | komik | komedi |
| 3 | 10-29 | In This Town, Nobody Can Pull The Sword Out ⚔️ | 213 rb | 99 | 383 | 232.1 | In this town | tidak | 93 | twist-akhir | komedi |
| 4 | 10-30 | In This Town, Lucky Blocks Fall From The Sky 🎁 | **1.30 jt** | 76 | 291 | 229.7 | Every day at four | tidak | 79 | hangat | komedi |
| 5 | 11-01 | In This Town, Nobody Enters the Cave ⛏️ | 33 rb | 113 | 414 | 219.8 | cold open This is me | tidak | 87 | komik | komedi |
| 6 | 11-02 | In This Town, A Wheel Picks Daily Disasters 🎡 | 44 rb | 99 | 357 | 216.4 | cold open This is me | tidak | 71 | komik | komedi |
| 7 | 11-04 | In This Town, A Creature Lives In The Forest 🦌 | 10 rb | 76 | 290 | 228.9 | In this town | tidak | — | komik | komedi |
| 8 | 11-05 | In This Town, Shadows Walk One Night A Year 🌑 | 509 rb | 126 | 449 | 213.8 | One night a year | tidak | 44 | hangat-ganjil | gelap/horor |
| 9 | 11-06 | In This Town, Yawning Puts Everyone To Sleep 🥱 | 38 rb | 95 | 323 | 204.0 | In this town | tidak | 78 | komik | komedi |
| 10 | 11-07 | In This Town, Holding Your Breath Stops Time ⏳ | **1.72 jt** | 79 | 287 | 218.0 | In this town | tidak | 68 | hangat | komedi |
| 11 | 11-09 | In This Kingdom, Only Knights Fight Dragons 🐉 | 196 rb | 104 | 400 | 230.8 | In this kingdom | tidak | 75 | kemenangan-publik | fantasi-petualangan |
| 12 | 11-10 | In This Town, You Get Admin For A Day 🔨 | 66 rb | 74 | 276 | 223.8 | In this town | tidak | 59 | komik-ironi | komedi |
| 13 | 11-11 | In This Desert, Build A Pyramid Or Become It 🏜️ | 198 rb | 134 | 504 | 225.7 | In this desert | tidak | 87 | ironi | fantasi-petualangan |
| 14 | 11-12 | In This Town, Hide And Seek Lasts Forever 🙈 | 97 rb | 121 | 443 | 219.7 | In this town | tidak | 58 | hangat | gelap/horor |
| 15 | 11-12 | In This Town, A Rope Comes Out Of The Fog 🪢 | 59 rb | 123 | 467 | 227.8 | In this town | tidak | 61 | cliffhanger | gelap/horor |
| 16 | 11-14 | In This Town, Never Stop Digging ⛏️ | 501 rb | 120 | 469 | 234.5 | In this town | tidak | 56 | cliffhanger | gelap/horor |
| 17 | 11-15 | In This Town, Nobody Wakes The Giant 🤫 | 58 rb | 121 | 455 | 225.6 | In this town | tidak | 51 | hangat-komik | fantasi-petualangan |
| 18 | 11-16 | In This Town, Don’t Blink At The Scarecrow 👁️ | 92 rb | 113 | 454 | 241.1 | In this town | tidak | 81 | twist-akhir | gelap/horor |
| 19 | 11-18 | In This Town, You Can Walk On Clouds ☁️ | 29 rb | 77 | 344 | 268.1 | In this town | tidak | — | hangat-komik | komedi |
| 20 | 11-19 | In This World, A Mask Follows Everyone 🎭 | **3.18 jt** | 160 | 700 | 262.5 | In this world | tidak | 55 | cliffhanger | gelap/horor |
| 21 | 11-20 | In This World, We’re The Last Bunker Left 📻 | 118 rb | 153 | 651 | 255.3 | In this world | tidak | 72 | kemenangan | gelap/horor |
| 22 | 11-21 | In This City, Nobody Ever Moves Up 🪜 | 92 rb | 164 | 714 | 261.2 | In this city | tidak | 67 | terbuka-pahit | gelap/horor |
| 23 | 11-23 | In This Spaceship, One Of Us Is Already Dead 🚀 | 74 rb | 158 | 686 | 260.5 | In this spaceship | tidak | 55 | hangat | gelap/horor |
| 24 | 11-24 | In This Town, Walkers Take You After Dark 🌑 | 35 rb | 149 | 684 | 275.4 | In this town | tidak | 62 | gelap | gelap/horor |
| 25 | 11-25 | A Mask Follows Everyone... (Part 2) 🎭 | 65 rb | 162 | 723 | 267.8 | In this world (rekap) | tidak | 38 | cliffhanger | gelap/horor |
| 26 | 11-26 | In This World, A Giant Leads Every Zombie 🧟 | 514 rb | 144 | 674 | 280.8 | In this world | tidak | 66 | pahit-manis | gelap/horor |
| 27 | 11-27 | In This Town, Every Attic Has A Guest 👁️ | 58 rb | 142 | 612 | 258.6 | In this town | tidak | 85 | gelap | gelap/horor |
| 28 | 11-28 | Lights On 🔦 | 214 rb | 163 | 699 | 257.3 | In this town | tidak | 58 | gelap | gelap/horor |
| 29 | 11-29 | The Train In The Fog... 🚂 | 40 rb | 126 | 584 | 278.1 | In this town | tidak | 62 | gelap | gelap/horor |
| 30 | 11-30 | The Snow Is Alive... ❄️ | 46 rb | 153 | 706 | 276.9 | In this town | tidak | 79 | gelap | gelap/horor |
| 31 | 12-01 | In This Town, Never Count Her Legs 🕷️ | 256 rb | 149 | 596 | 240.0 | In this town | tidak | 78 | gelap | gelap/horor |
| 32 | 12-02 | In This Town, Never Finish Your Plate 🍕 | 128 rb | 152 | 628 | 247.9 | In this town | tidak | 76 | gelap | gelap/horor |
| 33 | 12-05 | The RAVENS... | 86 rb | 163 | 701 | 258.0 | In this town | tidak | 67 | hangat | gelap/horor |
| 34 | 12-06 | The Empty LANTERN... | 50 rb | 147 | 633 | 258.4 | In this town | ya (6 dtk) | 59 | hangat-komik | fantasi-petualangan |
| 35 | 12-08 | Born With A KEY… | 155 rb | 146 | 633 | 260.1 | In this town | tidak | 50 | ironi | gelap/horor |
| 36 | 12-10 | Class ZERO... | 48 rb | 140 | 602 | 258.0 | In this world | tidak | 49 | twist-akhir | fantasi-petualangan |
| 37 | 12-10 | The ZERO Kill Knight... | 59 rb | 140 | 603 | 258.4 | In this kingdom | tidak | 71 | kemenangan-publik | fantasi-petualangan |
| 38 | 12-12 | I got the WORST egg... | 92 rb | 144 | 623 | 259.6 | In this world | tidak | 58 | twist-akhir | fantasi-petualangan |
| 39 | 12-13 | Ninth BELL... | 49 rb | 146 | 627 | 257.7 | In this town | ya (5 dtk) | 62 | hangat | fantasi-petualangan |
| 40 | 12-15 | The FISH You Catch... | 302 rb | 145 | 632 | 261.5 | In this town | ya (4 dtk) | 73 | ironi | fantasi-petualangan |
| 41 | 12-16* | Potion WORLD... | **1.77 jt** | 166 | 727 | 262.8 | In this world | ya (7 dtk) | 70 | kemenangan-publik | fantasi-petualangan |
| 42 | 12-17* | Bone World 💀 | **2.21 jt** | 169 | 757 | 268.8 | In this world | ya (8 dtk) | 66 | terbuka-hangat | fantasi-petualangan |
| 43 | 12-18* | Desert World 🏜️ | **4.33 jt** | 168 | 694 | 247.9 | In this world | ya (8 dtk) | 55 | kemenangan-publik | fantasi-petualangan |
| 44 | 12-20* | JUNGLE World… 🐾 | **2.35 jt** | 161 | 701 | 261.2 | In this world | ya (4 dtk) | 70 | kemenangan-publik | fantasi-petualangan |
| 45 | 12-22* | Cave World... ☄️ | 39 rb | 151 | 659 | 261.9 | In this world | ya (6 dtk) | 81 | kemenangan-publik | fantasi-petualangan |

Catatan tabel:
- Twist "—" berarti tidak ada twist utama yang jelas (#7, #19).
- "Pembuka" = kata awal kalimat 1. #25 adalah Part 2 yang membuka dengan rekap "In this world".
- Kode nada:
  - komedi = taruhan rendah, banyak lelucon.
  - gelap/horor = taruhan nyawa, suasana mencekam.
  - fantasi-petualangan = dunia ajaib, ada bahaya, tapi nadanya hangat dan lucu.

## 2. Median per fase

Fase dipisah menurut bentuk judul dan durasi, mengikuti urutan upload.

| fitur | A: "In This Town" pendek (26 Okt–18 Nov, n=19) | B: panjang, judul "In This …" (19 Nov–2 Des, n=9) | C: panjang, judul misteri "The X…" (25 Nov–15 Des, n=12) | D: "<Thing> World" (16–22 Des, n=5, semua *) |
|---|---|---|---|---|
| views | 10 rb / 97 rb / 1,72 jt | 35 rb / 118 rb / 3,18 jt | 40 rb / 62 rb / 302 rb | 39 rb / **2,21 jt** / 4,33 jt |
| durasi (dtk) | 63 / 99 / 134 | 142 / 152 / 164 | 126 / 146 / 163 | 151 / 166 / 169 |
| kata | 229 / 383 / 504 | 596 / 674 / 714 | 584 / 632 / 723 | 659 / 701 / 757 |
| wpm | 204 / 226 / 268 | 240 / 260 / 281 | 257 / 259 / 278 | 248 / 262 / 269 |
| twist utama % (tafsiran) | 44 / 75 / 93 | 55 / 67 / 85 | 38 / 60,5 / 79 | 55 / 70 / 81 |
| pembalikan terakhir % (tafsiran) | 84 / 91 / 95 | 81 / 92 / 97 | 81 / 88 / 96 | 84 / 86 / 97 |
| "You see," ≤ 10 dtk | 2/19 | 0/9 | 3/12 | **5/5** |
| pengecualian/kelemahan narator di kalimat 1–4 | 1/19 | 1/9 | 5/12 | **5/5** |
| kalimat "aku" pertama (% durasi) | 0 / 7 / 25 | 0 / 21 / 29 | 0 / 6 / 20 | **2 / 3 / 4** |
| orang dipertaruhkan disebut (% durasi) | 5 / 21,5 / 50 | 16 / 25,5 / 41 | 6 / 22 / 43 | 4 / 21 / 23 |
| tanpa orang lain yang dipertaruhkan | 9/19 | 1/9 | 1/12 | 2/5 |
| taruhan nyawa | 8/19 | 9/9 | 11/12 | 3/5 |
| nada (komedi / gelap / fantasi) | 11 / 5 / 3 | 0 / 9 / 0 | 0 / 6 / 6 | 0 / 0 / 5 |
| penutup "kemenangan publik" (kerumunan yang dulu meremehkan kini menghormati narator) | 1/19 | 0/9 | 1/12 | **4/5** (+1 terbuka-hangat) |
| akhir gelap/kalah | 0/19 | 5/9 | 3/12 | 0/5 |

Ringkasan per fase:
- **A:** tempo pelan (~226 wpm), komedi, pembuka "In this town", tanpa "You see,".
  - Dua hit: Lucky Blocks 1,30 jt dan Holding Breath 1,72 jt. Keduanya hangat-komik, 76–79 dtk.
- **B:** sudah memakai panjang Format G (674 kata, 260 wpm), tetapi gelap/horor dan "aku" masuk telat (21%).
  - Satu hit: Mask Follows 3,18 jt, hook "In this world" + pengecualian di kalimat 1.
- **C:** judul misteri. Median views terendah dari semua fase (62 rb).
- **D:** semua fitur khasnya muncul bersamaan:
  - "In this world" + "You see," ≤ 8 dtk;
  - pengecualian narator di kalimat 2–4;
  - anomali narator "satu-satunya/legendaris";
  - 3–5 lelucon deadpan;
  - nada fantasi hangat;
  - penutup kemenangan publik.
- Views per hari (median, pengelompokan `analyze3.py`: 26 Okt–18 Nov / 19 Nov–2 Des / 5–15 Des / 16–22 Des): 2,6 rb · 3,0 rb · 5,2 rb · 762 rb. Lonjakan D sangat besar, tetapi tercampur momentum kanal (lihat §3).

## 3. Video ≥ 1 jt vs sisanya

Sampelnya kecil (7 vs 38). **4 dari 7 video ≥ 1 jt berumur < 7 hari** (Potion, Bone, Desert, Jungle).
- Hanya 3 hit yang sudah dewasa: Lucky Blocks dan Holding Breath (pendek, Okt–Nov) dan Mask Follows (panjang, 33 hari).
- Cave World (umur 0 hari, 39 rb) belum bisa dinilai, jadi dikeluarkan dari pembanding.

| fitur | ≥ 1 jt (n=7) | < 1 jt, panjang ≥ 140 dtk (n=20) |
|---|---|---|
| durasi / kata / wpm | 161 / 700 / 261 | 149 / 642 / 259 |
| twist utama % | 68 (55–79) | 66,5 (38–85) |
| pembalikan terakhir % | 91 | 89,5 |
| "aku" pertama % | **3** | 14 |
| orang dipertaruhkan % | 16 | 23,5 |
| tanpa orang lain dipertaruhkan | 2/7 | 2/20 |
| "You see," ≤ 10 dtk | 4/7 | 4/20 |
| pengecualian narator kalimat 1–4 | **5/7** | 6/20 |
| "In this world" | 5/7 | 3/20 |
| taruhan nyawa | **3/7** | 19/20 |
| nada (K/H/F) | 2/1/4 | 0/13/7 |
| akhir gelap/kalah | **0/7** | 7/20 |
| kemenangan publik | 4/7 | 2/20 |
| anomali narator "satu-satunya/langka" | 5/7 | 4/37 (seluruh sisa) |

Hitungan fitur panjang (E pengecualian, W world, R anomali langka, S kemenangan publik, J lelucon ≥3, L ≥160 dtk, Y You see), median views per jumlah fitur:
- 0 fitur → 74 rb (n=7)
- 1 → 86 rb (n=5)
- 2 → 136 rb (n=4)
- 3 → 197 rb (n=2)
- 4 → 1,62 jt (n=2)
- 7 → 2,28 jt (n=4, semuanya *)

Arahnya rapi, tetapi ini paket fitur yang muncul bersamaan dalam satu minggu. Jadi tidak bisa dipisahkan fitur mana yang bekerja.

Tafsiran:
1. Sinyal paling konsisten: **narator dan kelainannya masuk di kalimat 2–4** ("aku" 3% vs 14%). Sinyal ini juga yang terkuat di Gneef (ρ −0,34). Jadi dua kanal menunjuk ke arah yang sama.
2. Hit Rilo **tidak butuh taruhan nyawa atau akhir gelap.** 0/7 hit berakhir gelap. Ini berbeda dengan Gneef, di mana akhir buruk tidak menurunkan views.
3. Judul: "<Thing> World"/"In This World" n=8, median 1,99 jt. "In This Town/…" n=25, median 92 rb. Judul misteri "The X…" n=12, median 62 rb. **Korelasi, tercampur waktu dan umur.**

## 4. Hit Desember Rilo vs Gneef Format G v2

| aspek | Format G v2 (Gneef 48, PLAYBOOK §15) | Rilo D (5 World) + Mask Follows | cocok? |
|---|---|---|---|
| kata / durasi / wpm | 650–790 / 145–176 / 255–290 | 659–757 / 151–169 / 248–269 | cocok. Desert 247,9 wpm sedikit di bawah pita |
| kalimat 1 + "You see," | "In this world, <hukum>." + "You see," 1,5–6 dtk | 5/5 "In this world"; "You see," 3,7–8,5 dtk | cocok. Rilo sedikit lebih lambat (median ~7 dtk) |
| narator masuk | beat 4, ≤ 14% | kalimat 2–4, 2–4% dengan pengecualian/kelemahan langsung | **beda: Rilo lebih awal** |
| orang dipertaruhkan | wajib (46/48), ≤ 17% | 3/5 ada (4–23%); Potion & Jungle tanpa orang lain, yang dipertaruhkan desa/suku | **beda** |
| pemicu | 20–32% | 18–43% (median 32) | sebagian. Rilo lebih telat |
| twist utama | 53–68% (median 61) | 55–81% (median 70) | **Rilo lebih telat** |
| pembalikan terakhir | 81–91% | 84–97% (median 86) | cocok |
| jenis twist | BT pengkhianatan 30/48 dominan | RR tafsir ulang 3/5, ID 3/5, BT 2/5, LH 2/5. Seluruh 45 video: RR 25, LH 14, ID 12, BT hanya 5 | **beda: Rilo jarang pengkhianatan** |
| "I'm sorry" | sering di twist BT | hanya Bone World (2:16) | beda |
| solusi klimaks dari tanaman | wajib | 5/5 (sifat anomali narator) | cocok |
| penutup | ironi 16 / hangat 15 / gelap 7; komik-kemenangan 3/48 | kemenangan publik 4/5 + terbuka-hangat 1 | **beda besar** |
| nada | dominan gelap/pengkhianatan | fantasi-petualangan hangat, 3–5 lelucon deadpan | beda |
| callback kalimat akhir | 44/48 | 5/5 | cocok |
| judul | 1–3 kata + 1 emoji | "<Thing> World" 2 kata + emoji/elipsis | cocok |

Kesimpulan: kerangka luarnya sama, yaitu panjang, tempo, "In this world" + "You see,", tanaman → klimaks, dan callback. Isinya berbeda.
- **Rilo** memakai busur "underdog bertanda aneh → diremehkan → kelainannya menyelamatkan dunia → dihormati publik".
- **Gneef** memakai busur "orang dipercaya berkhianat".

Keduanya mencapai jutaan views. Format G v2 sebaiknya menampung dua busur ini sebagai pilihan.

## 5. Usulan tambahan/koreksi aturan (semua tafsiran, perlu uji A/B)

1. **Tambahkan busur pilihan "Underdog World" (G-U) di §15.1**, di samping busur pengkhianatan:
   - kalimat 2–4: narator lahir/terpilih dengan kelainan "satu-satunya" (Rilo D 5/5; ≥ 1 jt 5/7 vs sisa 4/37);
   - kelainan itu ditertawakan;
   - kelainan itu menjadi solusi klimaks;
   - penutup kemenangan publik + callback.
   - Bukti: Potion 1,77 jt, Bone 2,21 jt, Desert 4,33 jt, Jungle 2,35 jt (semua *).
2. **Longgarkan "narator masuk ≤ 14%".** Untuk G-U, narator dan pengecualiannya boleh masuk sejak kalimat 2. Rilo ≥ 1 jt median 3% vs < 1 jt 14%, dan arahnya sama dengan ρ Gneef. Jadikan target "≤ 14%, idealnya ≤ 5% bila busur G-U".
3. **"Orang dipertaruhkan wajib" → "wajib, kecuali di G-U".** Di G-U, desa/suku/kota boleh menjadi yang dipertaruhkan (2/5 hit tanpa orang lain). Tetap pakai satu sahabat/ayah sebagai default.
4. **Pita twist utama diperlebar menjadi 53–75%** untuk G-U. Rilo D median 70%; ≥ 1 jt median 68%. Busur pengkhianatan tetap di sekitar median 61%.
5. **Pita wpm Format G: batas bawah 245.** Desert World 4,33 jt di 247,9 wpm.
6. **Nada:** jangan mewajibkan gelap. Fantasi hangat + 3–5 lelucon deadpan adalah satu-satunya nada di D, sedangkan horor panjang Rilo (n=13) bermedian 92 rb. Ini tercampur waktu, jadi hanya alasan untuk A/B, bukan larangan horor.
7. **Judul:** hindari judul misteri "The <X>…" tanpa kata kunci dunia (Rilo n=12, median 62 rb). Ini menguatkan §15.2. Tetap korelasi.
8. **Short pendek komedi (60–80 dtk) masih bisa hit** (Lucky Blocks 1,30 jt, Holding Breath 1,72 jt; dewasa). Simpan sebagai format terpisah. Jangan dicampur dengan Format G.
9. **Cek ulang 2–4 minggu lagi:** D seluruhnya berumur < 7 hari. Ukur views 4 video World saat ≥ 14 hari dan Cave World (39 rb di hari 0) sebelum aturan 1–4 dijadikan wajib.

Keterbatasan:
- Coding manual satu pembaca, dan dilakukan setelah views diketahui (rawan bias).
- n kecil.
- Fitur D muncul sebagai satu paket dalam satu minggu, sehingga efek fitur tidak bisa dipisahkan dari momentum kanal atau efek algoritma.
- Transkrip ASR bisa keliru memecah kalimat.
