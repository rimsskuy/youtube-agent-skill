# Riset berkelanjutan, batch 1 (19 Des 2026): 8 video baru C1–C8

Sesi riset terus-menerus (thread terpisah dari remake). Penomoran **C1, C2, …** ("continuous") supaya tidak bentrok dengan V1–V38 dan TT1–TT20 di PR #3. Semua video di sini **belum pernah dibedah** sebelumnya (dicek terhadap semua ID di `riset/*.md` dan `DEEP_RESEARCH.md`).

Transkrip lengkap per kalimat dengan detik, penanda suara tokoh, dan jeda ada di `continuous/transkrip/C*.txt`.

## Cara ukur (sama dengan PR #3 supaya angkanya bisa dibandingkan)

- Sumber: Chrome pengguna, halaman YouTube, alat di dalam halaman (`loadVideoById` supaya alat tidak hilang saat ganti video).
- Teks: caption otomatis YouTube (ASR) format json3, waktu per kata.
- **wpm** = jumlah kata ÷ (waktu kata terakhir − kata pertama) × 60.
- **Jeda** = selisih waktu mulai antar kata. `gap_p50` = jeda biasa, `gap_p90` = jeda 10% terpanjang. "Jeda panjang" = ≥ 0,9 dtk.
- **Gerak** = beda luma rata-rata 24×24 piksel antar frame berurutan saat diputar 2×; beda > 28 dihitung "potongan atau kilatan". `inShot` = gerak di dalam shot (dinormalisasi ke 33 ms). `still%` = persentase frame dalam shot yang hampir diam (< 0,5).
- **Catatan jujur:** di video yang penuh api, kilat, ledakan, atau whip-pan, angka "cuts" ikut menghitung kilatan VFX, jadi lebih tinggi dari jumlah shot asli. Pakai `inShot_p50` dan `still%` sebagai angka utama; pakai jumlah cut hanya sebagai indikator "seberapa ramai".
- Visual: lembar 18 frame per video (posisi caption, warna, cahaya, set, kostum).

## Tabel ringkas angka

| # | ID | Kreator | View (umur) | Durasi | Resolusi | wpm | gap p50/p90 | Jeda ≥0,9 dtk | inShot p50/p90 | still% |
|---|---|---|---|---|---|---|---|---|---|---|
| C1 | 7dWHTwMrS_w | Noobified | 13,6 jt (3 hari) | 171 dtk | 4K60 | 283 | 0,20/0,36 | 0 | 6,1/12,5 | 0 |
| C2 | JtTLQU8jRwk | Nubz | 7,2 jt (2 mgg) | 40 dtk | 1440p | 255 | 0,20/0,50 | 0 | 6,4/13,8 | 2 |
| C3 | 3gQZT52ntMM | LuckyDuck | 9,4 jt (1 bln) | 136 dtk | 4K | 293 | 0,19/0,36 | 0 | 2,8/7,1 | 2 |
| C4 | GyWVIAIqRYI | cannonanimates | 9,7 jt (4 bln) | 51 dtk | 1080p | 233 | 0,24/0,48 | 0 | 9,8/18,1 | 1 |
| C5 | 8jPo4p5n5BU | WikoTales | 3,5 jt (3 mgg) | 165 dtk | 4K | 177 | 0,30/0,70 | 8 | 6,4/16,0 | 1 |
| C6 | QTH5DJVbYGk | Spok Stories | 2 jt (1 bln) | 140 dtk | 1080p | 209 | 0,24/0,56 | 11 | 4,8/13,2 | 3 |
| C7 | sZ0BvA8osyU | ZerO | 918 rb (4 hari) | 177 dtk | 4K | 281 | 0,20/0,36 | 1 | 5,8/16,4 | 2 |
| C8 | dzky5bf6bvw | PS44MOVIES | 989 rb (2 mgg) | 120 dtk | 1080p | 183 | 0,28/0,56 | 5 | 10,0/21,5 | 0 |

Pembanding: target QC di PR #3 = inShot p50 ≥ 6 dan still ≤ 12%. Pedang Terkutuk v3 = 1,6 dan 32%.

---

## C1 — Noobified, "Fire World…🔥" (13,6 jt dalam 3 hari, 4K60, 171 dtk)

**Temuan terbesar batch ini: kreator memakai ulang kerangka hit lamanya sendiri, kalimat demi kalimat, dan hasilnya 13,6 jt dalam 3 hari.**
Bandingkan dengan V23 "Death World" (Noobified, 33 jt) yang sudah dibedah di PR #3:

| Bagian | V23 Death World | C1 Fire World |
|---|---|---|
| Aturan | "whenever you die, whatever killed you is what you become" | "when you turn 10, you walk into the fire. Whatever walks out is what you are" |
| Pengecualian MC (≤ 4,3 dtk) | "And I'm the only kid in town who hasn't died yet." | "I walked out, and the fire didn't." |
| Taksonomi kelas (warna + ciri tubuh + peran sosial) | tenggelam → biru, insang, tinggal di danau; terbakar → bara; digigit → mata kuning, tentara | ember → tangan hangat, bertani; salamander → kulit merah, tahan api, pandai besi; phoenix → bangkit dari abu, penjaga |
| Kelas langka yang memerintah | "once in a hundred years lightning kills a kid… runs the town" | "once in a hundred years, a kid walks out a dragon, and that's who runs the town" |
| Aturan keras | "You get one death. The second one is forever." | "the fire gives once. Walk in twice, and it takes back what it gave." |
| Daftar ejekan tiga negatif | "No gills, no embers, no street, no table." | "No glow, no red, nothing." |
| Rahasia ibu dari tempat lain | ibu mendayung lewat pelampung, tidak kembali | ibu dari kota pantai tanpa api, "came out tide" |
| Penutup | "It's my family." | "I'm not wet. I'm tide." |

**Naskah per bagian (detik):**
- 0,1–4,3 Hook: aturan (2,5 dtk) + aturan turunan (1,7 dtk) + pengecualian MC "I walked out, and the fire didn't." = tiga kalimat pendek, total 4,3 dtk.
- 6,0–34,6 Dunia: lokasi konkret ("a pit in the middle of the square… burning since the town was built"), 4 kelas + 1 kelas gagal yang mengerikan ("What's left of them is what the Smiths sweep out in the morning"), lalu aturan keras (walk in twice) yang **ditanam** untuk klimaks.
- 34,6–56,5 Luka MC: api padam di depan seluruh kota; julukan "wet"; tiga contoh harian yang bisa digambar ("Candles gutter when I come in a room", "The forge won't draw if I'm in the yard", "Kids hold a match up near my face and watch it go out"); "We eat cold."; ayah diam ("He's never said a word about it." = tanam misteri).
- 57,8 (34%) Titik balik: anak wali kota jadi naga, membakar atap balai, "That was the whole coronation."
- 71,6–93,8 Penjahat punya masalah logis: "A dragon's only weapon is fire, and half the town is fireproof." Solusinya memakai aturan yang ditanam (memasukkan orang dua kali). Batas waktu: "By winter, there won't be anyone in town his fire can't hurt." Taruhan pribadi: "My friend Reed is a salamander. The dragon told him Tuesday."
- 96,6–131,4 Klimaks: MC berdiri di depan naga; api naga **padam di udara** ("like a match in the wind. Not around me, out.") = kelemahan MC jadi senjata (pola V37 juga). MC mendorong naga masuk api untuk kedua kalinya = aturan yang ditanam dipakai **oleh MC**, bukan penjahat. Naga jadi ember "same as his father" (hukuman ironis tanpa kekerasan). MC masuk lagi, api padam untuk selamanya ("Nobody's relit it. Nobody's going to.").
- 136,7–170 Pengungkapan + penutup: ayah menjelaskan ibu dari kota laut ("salt or wave or deep… She walked in and came out tide"), ibu satu-satunya yang tertawa saat api padam, "I wanted you to have nine years of being a kid." Kalimat akhir: "Everybody in town is what the fire made them. It's not making anybody else."

**Narasi:** 283 wpm, jeda biasa 0,20 dtk, tidak ada satu pun jeda ≥ 0,9 dtk. Gaya sastra: kalimat pendek deklaratif, gambar indrawi.

**Visual (lembar frame):**
- Frame 0,1: close-up ekstrem bergerak dengan motion blur, anak melangkah ke api = aksi dari frame pertama.
- Set: alun-alun kota abad pertengahan bersalju, menara jam, bendera segitiga (bunting), lubang api besar di tengah dikelilingi **puluhan figuran** berdiri melingkar.
- Kelas digambar lewat **tekstur kostum**: kulit lava bercahaya, sayap phoenix, sisik naga. Penonton bisa membaca kelas tanpa narasi.
- Setiap kalimat punya prop yang persis: "candles" → deretan lilin di lantai; "wet" → close-up badan meneteskan air.
- Akhir: pantai biru, perahu layar, burung = palet berubah total dari oranye ke biru saat pengungkapan ibu.
- Caption: satu kata, huruf kecil, putih tebal dengan garis hitam, tengah, sekitar 62% tinggi frame.
- Kursor mouse terlihat di frame 55 dtk (perekaman layar Roblox Studio tidak dibersihkan), tetap 13,6 jt.

---

## C2 — Nubz, "In this world STARING is FREAKY!" (7,2 jt, 40 dtk, 1440p)

**Format pendek 40 detik komedi tetap tembus 7 jt.** Akhir menggantung tanpa resolusi.

- 0,0–5,0 Hook: aturan + konsekuensi dalam satu napas ("if someone catches you staring, you're forced to do whatever you were thinking, every single thing."). Visual pembuka **bukan MC**: kakek dan nenek di sofa saling menatap (lelucon contoh sebelum cerita utama).
- 5,0–17,2 Dua contoh cepat: menyontek, teman "used his flash" → tertangkap; MC menunduk sambil jalan, lalu melamun menatap gadis tercantik.
- 17,2–23,5 Balik keadaan: gadis sengaja menatap balik supaya MC "tertangkap"; dialog dua suara ("Come to mommy." / "Oh, hell no. I'm out of here.").
- 25,1–39,5 Eskalasi ke teman yang menatap MC "dead silent", "Look away, bro. You can't handle what's coming.", kaki menyeretnya ke meja, "Niso, back up. Niso!" → video habis.
- Teknik: akhir terpotong di puncak tegang = penonton menonton ulang dan menebak di komentar.
- **Peringatan untuk channel kita:** kelucuannya bergantung pada sindiran dewasa dan kata kasar. Ambil strukturnya (aturan sosial + salah paham + akhir menggantung), jangan ambil isinya.
- Narasi 255 wpm; tiga suara (narator MC, gadis, teman).
- Visual: peta gaya Brookhaven (rumah, kelas, lorong loker biru), seragam sekolah hitam, rambut layered, pipi merah (blush) di wajah; frame 0 buram lalu tajam (rack focus); caption **HURUF BESAR di ATAS** (sekitar 15% tinggi), putih tipis. Kursor mouse terlihat di 23 dtk.

---

## C3 — LuckyDuck, "In This World, The Streets Move🏢" (9,4 jt, 136 dtk, 4K)

**Naskah paling rapi tanam-bayarnya di batch ini.**

- 0,0–15,0 Hook dan dunia: "In this **city**, the streets move." (variasi pembuka). Aturan teknis jelas ("Every night at exactly midnight, every building slides around like a puzzle piece"), satu contoh pribadi ("You go to bed next to the bakery and you wake up next to the ocean"), tiga akibat lucu dan bisa digambar ("nobody here goes out after dark", "Mailmen carry compasses", "Pizza takes 3 days to arrive"), satu pengecualian dunia ("the old clock tower in the center" = tempat klimaks nanti).
- 16,2–24,3 **Tanam 1**: ayah menggambar panah kapur kuning, "Follow these, kiddo. They'll always bring you home."
- 25,3–33 Luka: ayah keluar membeli obat jam 11:50, tidak kembali. "But I didn't believe them."
- 34,6–45 Kegigihan MC: ratusan peta di dinding kamar; "The city wasn't moving randomly… every seven nights it started over." (**Tanam 2**: MC hafal pola).
- 46,2 (34%) Titik balik: panah kapur ayah muncul di depan pintu, tiap pagi, menunjuk ke menara jam. Ibu membakar peta: "Stop looking." → "But I didn't need the maps anymore. I'd memorized them."
- 66–96 Penyelidikan: masuk menara 11:55, engkol besi raksasa "still warm", "The city doesn't move by itself. Somebody moves it by hand." → ayah di bawah terowongan memutar engkol.
- 96–106 Pengungkapan sedih: ayah dua tahun mencoba memutar rumah kembali; setiap pagi naik dan menggambar satu panah.
- 106–130 Klimaks dengan batas waktu ("We had 7 minutes before the buildings locked into place"): **Bayar Tanam 2** ("I knew the pattern, every single move. Follow me."), teriakan arah cepat "Left! Wait! Now right! Jump!".
- 131–135 **Bayar Tanam 1 sebagai penutup bookend**: "There was a big yellow chalk arrow on the step. This time it was pointing inside."
- Pola baru yang berguna: **pembalikan peran pada kalimat tanam** ("Follow these, kiddo" diucapkan ayah → "Follow me" diucapkan anak).
- Narasi 293 wpm (tercepat di batch), tanpa jeda panjang.
- Visual: kota pastel jenuh (gedung pink, ungu, biru), langit gradasi, cahaya lembut; frame 0 = tembakan udara menara jam (tempat klimaks diperlihatkan di detik pertama); sisipan jam raksasa menunjukkan 11:59 pada kata "midnight"; malam biru dengan jendela hangat; dinding penuh kertas peta dengan benang merah. Caption satu kata huruf kecil putih tebal, tengah, sekitar 67%. Kursor mouse terlihat di 72 dtk.
- Gerak: inShot p50 hanya 2,8 (kamera lebih tenang dari rata-rata), tetap 9,4 jt → di naskah emosional, ketenangan kamera bisa diterima asal shot berganti sekitar tiap 1 dtk (median shot 1,0 dtk).

---

## C4 — cannonanimates, "Mirrors Showed People's Happiest Moment" (9,7 jt, 51 dtk, 1080p)

**Twist arti dalam 51 detik, orang ketiga, grafis sederhana.**

- 0–11 Hook: cermin menunjukkan momen paling bahagia di masa depan; tiga contoh umum (penghargaan, pernikahan, keluarga).
- 11–18 Pengecualian: Isaac melihat dirinya **duduk sendirian di bangku**; semua orang kasihan.
- 18–30 Montase hidup: "He made friends, built a career, started a family" (tiga kata kerja + objek); gambar di cermin tidak berubah.
- 31–41 "Decades later": bangku yang sama, "the same tree, the same view" (pengulangan tiga kali), jantung berdebar, duduk pelan.
- 41–50 Twist arti (sama seperti formula ItsGuestCap V21/V22): "The mirror wasn't showing the moment Isaac lost everyone. It was showing the first moment in his life where he finally appreciated everything he had."
- Narasi 233 wpm, lebih lambat dari rata-rata (cerita renungan). Satu suara.
- Visual: aset campuran dan sederhana (avatar klasik, set bergaya blok, sisipan makhluk meme di 4 dtk untuk kejutan); caption **kalimat penuh** gaya subtitle, HURUF BESAR putih kecil, sekitar 72%; whip-pan cepat (inShot p50 9,8, tertinggi kedua). Kursor terlihat di 35 dtk.
- Pelajaran: untuk video di bawah 60 dtk, satu twist arti cukup; tidak perlu dunia rumit.

---

## C5 — WikoTales, "Dragons Hatch With a Rarity…🐉" (3,5 jt, 165 dtk, 4K)

**Tren baru: bahasa tingkat kelangkaan game (common, rare, epic, legendary, mythic) + cerita balapan.**

- 0–22 Hook: "In **my** world, every dragon hatches in fire. The color of its first light decides its rarity forever." Lalu daftar warna = kelangkaan: "Gray is common, blue is rare, purple is epic, gold is legendary, red is mythic." (anak-anak penonton Roblox langsung paham dari game gacha). Statue naga terlangka "Celestial… Nobody has hatched one in 500 years." (**tanam** gelar akhir).
- 22–46 Underdog: telur MC retak setengah, naga sebesar kucing "wearing half his shell like a helmet", "The hatch keeper wrote down three question marks.", nama lucu "Peanut". Rival: juara 5 musim, naga mythic "bigger than a bus", ejekan "Even the fire gave up on that egg."
- 48–153 Balapan dengan rintangan bertahap: 300 pilar batu (Peanut kecil menyelinap "like a squirrel"), air terjun, badai petir, ngarai sempit (aturan fisik "too narrow for big dragons" ditanam lalu dibayar di akhir: "Scorch got stuck like a cork").
- 121–137 Kebangkitan: Peanut terbang ke api, cangkang terbakar habis, "finally finished hatching", cahaya semua warna = Celestial (bayar tanam).
- Penutup: hadiah, lonceng 500 tahun berbunyi, ejekan dibalik ("Thanks for finishing my egg, Riker."), **CTA pertanyaan bertema**: "What rarity would your dragon be? Tell me in the comments."
- **Narasi berbeda dari pola umum:** 177 wpm (lambat), dengan **onomatope satu kata sebagai kalimat sendiri** ("Boom!", "Thunk!", "Crash!", "Whoosh!", "Crack!") dan jeda sekitar 1 dtk setelahnya; aba-aba bersahutan "Fireball! Dodge! Lightning! Dodge!". Delapan jeda ≥ 0,9 dtk, hampir semua tepat setelah onomatope atau pengungkapan ("Celestial.").
- Visual: cincin penetasan neon bercahaya, pilar cahaya warna kelangkaan, label "EPIC" melayang di atas naga (bahasa UI game), lereng vulkanik, kamera kejar dan sudut pandang pengendara, ledakan dan partikel; onomatope di caption HURUF BESAR ("CRACK"), kata lain huruf awal besar, putih, bayangan tipis, sekitar 68%. Kursor terlihat di 96 dtk.

---

## C6 — Spok Stories, "EVERYONE gets a MONSTER 😱" (2 jt, 140 dtk, 1080p)

**Kelangkaan lagi (common, rare, legendary, mythical) + humor lelucon yang dibayar di klimaks.**

- 0–24 Hook dan dunia: monster datang dalam kotak saat ulang tahun ke-10; tiap Jumat bertarung, tiap menang +1 level. Contoh lucu per tokoh: "Ben got a common rock giant. It sat on the house." / "Kit got a rare slime that eats homework. Teachers have to believe him." / kakek punya naga legendaris "level 300, and sleeps all day."
- 24–47 Luka MC: kotak terkecil, "Nothing glowed." (jeda 0,9), bola kuning tersenyum, "The whole street laughed." (jeda 1,0), "The arena scanner agreed." (jeda 1,2). Tiga pukulan pendek masing-masing diberi jeda.
- 47–75 Montase "It smiled…" diulang empat kali (pengulangan sebagai irama komedi), nasihat kakek ("It will fight when it's ready") yang juga cerita masa lalu kakek = **ramalan**.
- 75,6 (54%) Titik balik puitis: "Then one Friday, the hills smiled back." (jeda 1,2).
- 79–118 Raksasa kuning menyerang, semua monster kalah "They lasted 4 seconds."; naga sahabat berkorban "folded it like a napkin, legendary and all"; "And my monster stopped smiling." → tumbuh besar. **Bayar lelucon awal**: "It sat on another one like Ben's rock giant sat on his house."
- 120–137 Parade, scanner menyala lagi "mythical rarity" (jeda 1,3), penutup tenang "smiling at the hills", **CTA bertema**: "Like and subscribe, or it stops smiling."
- Narasi 209 wpm, 11 jeda ≥ 0,9 dtk, semuanya tepat setelah kalimat punchline. Jadi: **cepat di kalimat biasa, berhenti satu detik setelah kalimat lucu atau kejutan.**
- Visual: jalan pagi berkabut di frame 0 (atmosfer), kotak hadiah berpita, papan "MONSTER ARENA" (teks di dalam dunia), raksasa kuning bergaya makhluk horor internet; caption 2–3 kata huruf kecil miring putih dengan **satu kata kunci KUNING**, sekitar 62%. Kursor terlihat di 80 dtk.

---

## C7 — ZerO, "Spirit Power World" (918 rb dalam 4 hari, 177 dtk, 4K)

**Gaya anime shonen: roh pendamping + nama jurus diteriakkan + kabur sebagai akhir.**

- 0–22 Hook: setiap orang lahir dengan roh mini yang melayang; tumbuh saat bahaya. Contoh teman (kumbang besi, ngengat cahaya). Pengecualian: "Mine isn't mini. Mine is Mara." + deskripsi visual lengkap dalam narasi ("three times my size with a white face, black eyes, and a smile that goes from ear to ear. Her arms are so long they drag on the floor"). Kalimat ini sekaligus **spesifikasi model 3D**.
- 23–40 Insiden: perundung dengan roh banteng api menyerang sahabat; Mara melempar banteng menembus air mancur; "Lily was safe, but nobody saw that part." (ketidakadilan).
- 42–58 Antagonis yang simpatik: kapten ksatria kristal dengan alasan pribadi ("My little sister had a spirit like yours… I locked it in crystal with my own hands.").
- 62–107 Pertarungan: tiap ksatria punya roh dengan satu kemampuan (ular rantai, kura-kura perisai, burung hantu kristal); teman ikut membantu; **nama jurus** "Crystal prison." / "Black embrace!"; momen hati: "She wasn't trying to destroy anything. She was scared of losing me."
- 108–162 Penyatuan ("Mara, together." → lengan Mara jadi armor), kemenangan, lalu 20 ksatria datang, Mara tumbuh lima kali, jeritan memecah semua jendela (satu-satunya jeda panjang, 1,1 dtk), "That's not a spirit. That's a monster.", sahabat menyuruh kabur.
- 164–176 Akhir pahit-manis (diasingkan, tapi bersama Mara) + **CTA pilihan dua**: "Would you run away with a spirit like Mara or let them lock her away? Tell me in the comments."
- Narasi 281 wpm, banyak suara (MC, Lily, Brad, Aldrich, ksatria).
- Visual: kota Eropa berbatu cerah dengan gunung salju di belakang, roh mini lucu melayang di samping pemiliknya, Mara tinggi hitam dengan wajah senyum putih, VFX kristal dan rantai; caption 3 kata kecil miring putih dengan **kata kunci HIJAU**, sekitar 78%. Kursor terlihat di 98 dtk.

---

## C8 — PS44MOVIES, "your number can kill you 🔢" (989 rb, 120 dtk, 1080p)

**MC terlalu kuat dengan humor datar (understatement), mirip gaya anime "satu pukulan".**

- 0–8 Hook: angka di atas kepala = tingkat bahaya; "Above 300, the guns fire automatically, and fear makes your number go up." (dua aturan, yang kedua ditanam untuk konflik).
- 8–29 Pengecualian lucu: "My number has always been zero. According to the government, I'm the safest person alive. That's adorable." (jeda 0,9) → "The scanners only have three digits. Mine went around." Contoh kecil yang berlebihan: "When I was six, I sneezed and destroyed our living room. At 10, I opened a bottle. The bottle didn't make it."
- 29–37 Pemicu emosional: gadis yang takut, angkanya naik karena alarm; "Close your eyes. I'll be right back." (jeda 1,9 dtk sebelum adegan ini, terpanjang).
- 37–90 Aksi beruntun dengan komentar datar: "I moved it about 2 kilometers.", "Still zero. Great software, by the way.", "I broke the sound barrier and most of the windows.", "40 times. I counted those.", "I punched it once from the bottom. The top found out last."
- 90–110 Pengungkapan: sistem = "2,000 brains in jars" → "Anyway, they're in orbit now."; angka gadis berhenti di 299 lalu semua angka hilang (tema: boleh takut tanpa dihukum).
- 111–114 Kalimat akhir lelucon yang membayar aturan pembuka: "What was your real name?" / "You don't have enough digits."
- Narasi 183 wpm, 5 jeda panjang, setiap lelucon diberi waktu. Gaya baca **datar dan santai**, bukan heboh.
- Visual: kualitas paling tinggi di batch (terlihat dirender di Blender/mesin film, bukan Studio): **zoom kosmik** di 0–3 dtk (luar angkasa → bumi → kota, 29 kilatan dalam 5 dtk pertama), kota putih futuristik dengan lantai mengilap, aksen neon merah, kedalaman ruang (DOF), motion blur, **angka HUD bercahaya di atas kepala** (300, 250, 299, ∞), ribuan drone. Caption 1–2 kata huruf bulat tebal **warna lavender** dengan garis gelap, sekitar 75%. Kursor terlihat di 75 dtk.

---

## Pola lintas 8 video (aturan baru dan penguatan)

1. **Pakai ulang kerangka hit sendiri.** C1 = V23 dengan elemen diganti (mati → api), urutan beat sama, frasa kunci dipertahankan. Hasil 13,6 jt dalam 3 hari. Aturan: setelah satu video kita berhasil, video berikutnya boleh memakai kerangka yang sama dengan elemen baru (ganti unsur, tokoh, dan tempat; pertahankan urutan beat, posisi titik balik, dan jenis penutup).
2. **Bahasa kelangkaan game sedang naik** (C5, C6; juga label "EPIC" di layar). Daftar 4–5 tingkat dengan warna (abu, biru, ungu, emas, merah) langsung dimengerti penonton anak. MC selalu tidak tercatat atau "nol", lalu di akhir ternyata tingkat tertinggi yang tidak ada di daftar ("mythical", "Celestial", angka yang "went around").
3. **Dua gaya tempo yang sama-sama berhasil:**
   - Gaya cepat tanpa jeda (C1, C3, C7: 281–293 wpm, jeda ≥ 0,9 dtk nol atau satu). Cocok untuk drama dan misteri.
   - Gaya punchline (C5, C6, C8: 177–209 wpm, 5–11 jeda sekitar 1 dtk). Jeda hanya **tepat setelah** onomatope, kalimat lucu, atau pengungkapan, tidak di tempat lain. Cocok untuk komedi dan aksi.
   - Pilih satu gaya per video sesuai genre; jangan dicampur.
4. **Onomatope sebagai kalimat sendiri** ("Boom!", "Crash!", "Crack!", "Whoosh!") + caption HURUF BESAR + jeda sekitar 1 dtk + efek suara. Dipakai di adegan aksi.
5. **Variasi pembuka:** "In this world" tetap dominan (6/8), tetapi "In my world" (C5, C7) dan "In this city" (C3) juga jutaan. Yang wajib adalah aturan dunia dalam kalimat pertama, bukan kata persisnya.
6. **CTA bertema di akhir** (3/8): pertanyaan yang memakai istilah dunia cerita ("What rarity would your dragon be?", "Would you run away with … or let them lock her away?") atau ancaman lucu ("Like and subscribe, or it stops smiling."). Ini mendorong komentar tanpa terasa jualan.
7. **Lelucon awal yang dibayar di klimaks** (C6 "sat on the house"), **kalimat tanam yang dibalik perannya** (C3 "Follow these, kiddo" → "Follow me"), **aturan fisik yang ditanam lalu jadi jebakan penjahat** (C5 ngarai sempit). Ketiganya varian tanam-bayar; minimal dua per video tetap berlaku.
8. **Deskripsi visual di narasi = spesifikasi model.** C7 menyebut ukuran, warna wajah, mata, senyum, dan panjang lengan dalam satu kalimat; C1 menyebut warna dan ciri tubuh tiap kelas. Saat menulis naskah, tulis deskripsi yang bisa langsung dipakai sebagai spek model 3D.
9. **Durasi:** 6/8 berada di 120–177 dtk (sesuai temuan sebelumnya 2–3 menit), tetapi C2 (40 dtk, 7,2 jt) dan C4 (51 dtk, 9,7 jt) membuktikan video di bawah 1 menit masih bisa besar kalau isinya satu twist atau satu lelucon dengan akhir menggantung.
10. **Kursor mouse terlihat di 8/8 video** (semua direkam dari layar). Penonton tidak peduli. Artinya kualitas teknis kecil bukan penentu; naskah, tempo, dan gerak kamera yang menentukan. Untuk kita tetap bersihkan (render dari kode, jadi otomatis bersih).
11. **Caption kata kunci berwarna** (kuning di C6, hijau di C7, lavender seluruh kata di C8) makin umum di kreator baru. Kombinasi yang paling banyak: putih tebal + satu kata kunci berwarna, 1–3 kata, 62–78% tinggi frame.
12. **Prop per kalimat** (C1 lilin, C3 jam 11:59, C6 kotak hadiah, C8 angka HUD): kata benda konkret yang diucapkan harus terlihat di shot yang sama. Ini menguatkan aturan PICTURE dari Town Story Engine di PR #3.

## Tren format lain yang terlihat (belum dibedah, catat untuk batch berikut)

- Kompilasi panjang 1 jam ("1 Hour Of The Best "In This World" Stories To Fall Asleep To", GreenBroRants, 563 rb dalam 4 hari) dan kompilasi 20 menit oleh akun pengumpul (Skepy Reacts 504 rb). Kreator besar mulai mengemas ulang Shorts jadi video panjang untuk penghasilan iklan video panjang.
- Video panjang 21 menit bergaya cerita Roblox (Xenost "They messed with the wrong BABY!", 6,9 jt dalam 2 minggu, 4K).
- Video meta "In this world, I make 'In this world' videos" (30 rb dalam 13 jam) dan "There's a World 🌍🔁" (67 rb dalam 1 hari): format mulai menertawakan dirinya sendiri = tanda pasar jenuh; ide segar makin penting.
- Seri bersambung "(Part 1)", "(Part 2)" di judul (contoh: "If You Lie, You Turn To Stone (Part 1)", "Throwing My Grandma Beyond the Wall (Part 2)").
