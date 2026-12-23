# Coding ulang lelucon + twist dengan codebook §16.6 (v2) — 23 Des 2026

Cakupan: **semua** transkrip Gneef C34 (48), Rilo C35 (45), SensBlox C29–C31 (3) = 96 video, dibaca ulang baris per baris.
File:
- `jokes_v2.tsv` — 409 lelucon (kolom video_id, m:ss, line, type, flag). `flag = haru` = callback penutup yang pahit-manis/hangat tanpa punchline (tetap CB sesuai §16.6, ditandai agar bisa dihitung dua cara). Rilo `XxV-Zf8JB2k` = 0 lelucon (baris `-`).
- `twists_v2.tsv` — m:ss reveal pertama, twist utama, pembalikan akhir + catatan isi; `twists_v2_pct.tsv` — versi persen.
- `stats_v2.py` (ada self-check `assert` untuk Spearman/rank) → `stats_v2.json`. Jalankan dari `riset/continuous/`: `python3 -I audit-2026-12-22/jokes2/stats_v2.py transkrip audit-2026-12-22/irr/sample.txt` (dicek ulang 23 Des setelah disalin: hasil identik).

## 0. Aturan coding yang dipakai (dan keputusan tambahan)
- §16.6: satu gag (meski beberapa kalimat) = 1; kalimat deskriptif "imut" bukan lelucon (mis. "fire pup about the size of a loaf of bread", "baby shoes… I left them" tidak dihitung); callback penutup pahit-manis = CB; prioritas CB > AL > SD/SC > IR > DU > OT; MR hanya meme eksplisit (hasil: 0 MR); deadpan penjahat = DU.
- **Keputusan tambahan (codebook §7.2 meminta dipilih):** daftar adaptasi paralel yang berurutan tanpa narasi di antaranya = **1 unit per daftar** (mis. "Floods… Earthquakes… Lightning…" = 1). Ini menurunkan kepadatan Rilo dibanding hitung per butir.
- Twist: reveal pertama = pertama kali pemahaman tentang hukum/tokoh berbalik; twist utama = yang paling membalik makna (yang dirujuk judul/penutup); pembalikan akhir = belokan nasib terakhir. Untuk video dengan "sting" setelah resolusi (Family Faceoff, Smile!, Mask, Class Zero, Rope, Digging) yang dipakai adalah sting; alternatifnya ada di kolom catatan.
- m:ss = awal segmen panel (konvensi c1), jadi posisi bisa ±4–8 dtk lebih awal dari ucapan sebenarnya.

**Batas kejujuran:** satu pembaca (saya), **tidak buta views** (header transkrip memuat views), sudah membaca angka terbitan PLAYBOOK dan beberapa baris c1 sebelum mulai. Jadi ini pembaca ketiga dengan definisi baru, bukan uji IRR.

## 1. Tabel utama: angka lama → angka baru

| Ukuran | Angka terbit (PLAYBOOK §16.1 / §15) | Pembaca kedua (sampel 12 G + 8 R) | **v2 penuh** (sampel yang sama di v2) | Status |
|---|---|---|---|---|
| Gneef lelucon/menit, median | 1,4 | 1,15 | **1,42** (Q1–Q3 1,04–2,01); tanpa penutup haru 1,20 (sampel 1,15) | bertahan |
| Gneef lelucon/video | 3–6 (median 4) | 3,0 | **4** (3–5) | bertahan |
| Rilo lelucon/menit | 1,8 (tidak pasti) | 1,45 | **1,88** (0,86–3,03); ≤ 100 dtk 4,71 (n 10), > 100 dtk 1,57 (n 35) (sampel 1,66) | 1,8 bertahan; beda per mode |
| SensBlox lelucon/menit | 2,5 | — | **1,76** (n 3) | turun |
| Lelucon pertama Gneef, median | 15 dtk | 24 dtk | **15,5 dtk** (8–40,5) (sampel 31,5) | bertahan |
| Lelucon pertama 9 hit Gneef ≥ 10 jt | median ±42 dtk | — | **33 dtk** (8–61) | ganti angka |
| Hit Gneef ≥ 10 jt, lelucon/menit | 0,37–2,28, median 1,07 | — | **0,69–3,06, median 1,33** (Sorry 3,06: 3 dari 8 lelucon deadpan ayah) | ganti; klaim "tidak ada hit > 3/mnt" gugur tipis |
| Gneef lelucon ≤ 20 dtk vs tidak (median views, umur ≥ 7 hr) | 4,15 jt vs 7,07 jt | — | **4,18 jt (n 21) vs 6,39 jt (n 16)** | arah bertahan |
| Porsi lelucon di 25% awal | 35–40% | — | **Gneef 31%, Rilo 34%** | turun sedikit |
| Porsi sebelum twist utama (Gneef) | lama 66% → terbit "49–60%" | 49% | **54%** (60% tanpa haru); sebelum reveal pertama 45% (sampel 51%) | bertahan (rentang terbit benar) |
| Lembah 70–80% | Gneef 7/204, Rilo 9/211 | 1/41 | **Gneef 7/203, Rilo 7/195** (desil terendah) | bertahan |
| Lelucon di 70–85% | aturan "tanpa lelucon baru" | — | **Gneef 15 lelucon di 13/48 video**: 7 CB (bayar tanam di klimaks), 3 DU penjahat, 3 IR, 1 AL, 1 SC. Rilo 14 di 13/45 (7 CB) | **aturan perlu dilonggarkan** |
| Video dengan lelucon sesudah pembalikan akhir (Gneef) | 19/48 | 10/12 (c1 8/12) | **43/48** (31/48 tanpa penutup haru) (sampel 12/12) | **19/48 salah** |
| Tipe sesudah pembalikan | hanya CB/IR | 11/11 CB/IR | **50 CB, 4 IR, 1 SC** dari 55 | bertahan |
| Jumlah per video sesudah pembalikan (Gneef) | maks. 1 | — | 0: 5, 1: 32, 2: 10, 3: 1 (tanpa haru: 0: 17, 1: 26, 2: 5) | "maks. 1" ≈ 2/3 video; 11/48 punya 2–3 |
| Tipe terbanyak Gneef | DU 27%, AL 16%, SC 14%, IR 14%, CB 13% | CB terbanyak (12/41) | **CB 36%, AL 18%, SC 13%, SD 12%, DU 11%, IR 9%**; 5 kelompok: CB 36, SC+SD 25, DU+IR 21, AL 18 | **ganti** (c2 benar) |
| Tipe Rilo | — | — | CB 33%, SD 21%, SC 21%, AL 16%, IR 7%, DU 3% | baru |
| Jumlah callback (tanam → bayar) | Gneef 26, Rilo 32 | — | **Gneef 74 (55 tanpa haru), Rilo 64** | ganti |
| MR (meme) | Gneef 3/204 | — | **0** (definisi ketat) | ganti |
| Deadpan penjahat/video | aturan maks. 1–2 | — | Gneef DU: 0 di 33 video, 1 di 11, 2–4 di 4 (Sorry 3, Snake Tales 4, Family Faceoff 3, Medication 2) | aturan tetap masuk akal |
| Spearman lelucon/menit vs views (umur ≥ 7 hr) | +0,07 G, +0,05 R | — | **−0,02 G (n 37, p 0,93), +0,00 R (n 40, p 0,99)**; tanpa haru −0,02 / +0,00 | bertahan: tidak ada korelasi |
| Twist utama Gneef | 61% (53–68) | 54% (utama) | **61% (Q1–Q3 55–70)**; 26/48 di pita 53–68 (sampel 62,5%) | bertahan |
| Reveal pertama Gneef | ±40–50% (§16.6), beat 7 40% (32–45) | 49% | **44% (36–51)** (sampel 44%) | ganti angka beat 7 |
| Pembalikan akhir Gneef | 86% (81–91) | 89% | **88% (83–90)**; 37/48 di 81–91 (sampel 88,6%) | median +2 poin; pita bertahan |
| Rilo twist utama | 70% (§15.8), sampel c1 66% | 65% | **68% (56–76)**; reveal pertama 58%; pembalikan 87% (82–90) | bertahan |
| SensBlox | — | — | reveal 48%, twist 54%, pembalikan 82% (n 3) | — |

Catatan Rilo: pada 21/45 video reveal pertama = twist utama (satu pengungkapan saja); di Gneef 7/48. Pada 5 Rilo + 1 Gneef pembalikan akhir jatuh **sebelum** twist utama (twist datang sebagai reveal di penutup: Worst Egg, Sword, Costume, Cave World, Walkers; Arms & Legs).

## 2. Apa yang berubah dan kenapa
1. **"19/48 punya lelucon sesudah pembalikan akhir" tidak bisa dipertahankan.** Dengan definisi §16.6 (callback penutup pahit-manis = CB) angkanya 43/48; tanpa penutup haru pun 31/48. Penyebabnya definisi: 44/48 video Gneef memang ditutup kalimat callback (§15.1), dan §16.6 sekarang menghitungnya sebagai lelucon. Jadi butir 5 harus ditulis sebagai "1 kalimat callback/ironi penutup (hampir semua video)", bukan "kadang".
2. **Tipe terbanyak = callback, bukan deadpan.** DU turun dari 27% ke 11% karena (a) deskripsi imut tidak lagi dihitung, (b) prioritas CB > AL > SD/SC > IR > DU memindahkan deadpan yang memakai ulang tanaman ke CB dan deadpan tentang narator/tokoh ke SD/SC. Persentase per tipe tetap bergantung definisi; pakai 5 kelompok.
3. **70–85% bukan nol lelucon.** Lembah 70–80% nyata (3,4% lelucon Gneef di desil yang "seharusnya" 10%), tetapi 80–85% berisi bayaran tanam di klimaks ("Big Linda", "Frogs can't talk", "Keeps", kentut Oops) dan satu kalimat penjahat. Lelucon **baru** (bukan CB) di 70–85% hanya 8 di 7/48 video Gneef.
4. **Kepadatan stabil.** Gneef 1,42/mnt sama dengan angka terbit 1,4; selisih pembaca kedua (1,15) hampir seluruhnya dari penutup haru (tanpa haru: 1,20). Rilo 1,88 dekat 1,8, tetapi Rilo adalah dua mode: komedi pendek ≤ 100 dtk 4,71/mnt (lelucon pertama 4,5 dtk) vs cerita > 100 dtk 1,57/mnt.
5. **Posisi twist bertahan.** Twist utama 61% dan pita 53–68% tetap; reveal pertama 44% (bukan 40%); pembalikan akhir 88% (selisih +2 sebagian dari definisi "belokan nasib terakhir/sting").

## 3. Baris PLAYBOOK yang perlu diubah (usulan teks)
- **§16 "Bukti"**: tambahkan "Coding ulang v2 (definisi §16.6, satu pembaca, tidak buta views): 409 lelucon di 96 video, `riset/continuous/audit-2026-12-22/jokes2/`."
- **§16.1 "Angka"**: "Per menit (median): Gneef 1,4, Rilo 1,9 (komedi ≤ 100 dtk 4,7; cerita > 100 dtk 1,6), SensBlox 1,8 (n 3). Kepadatan tidak berkorelasi dengan views (ρ −0,02 Gneef, +0,00 Rilo). Tipe Gneef (v2): callback 36%, akibat harfiah 18%, gag tokoh 13%, gag narator 12%, deadpan 11%, ironi 9%. Posisi: 30–35% lelucon di 25% awal, lembah di 70–80% (Gneef 7/203, Rilo 7/195), naik lagi di 90–100%."
- **§16.1 butir 1**: "9 hit Gneef ≥ 10 jt: 0,69–3,06, median 1,33" dan ganti "tidak ada hit Gneef di sana" → "hanya satu hit (Sorry 3,06/mnt, 3 dari 8 lelucon berupa deadpan penjahat)".
- **§16.1 butir 2**: "hit Gneef median ±33 dtk (8–61)"; perbandingan "≤ 20 dtk median 4,18 jt (n 21) vs 6,39 jt (n 16)".
- **§16.1 butir 3**: boleh tetap "separuh sampai dua pertiga"; tambahkan angka v2 "54% (60% tanpa penutup haru), 45% sebelum reveal pertama".
- **§16.1 butir 4**: "70–80% durasi: tanpa lelucon baru (lembah). 80–85%: hanya bayaran tanam (CB) yang menyelesaikan klimaks atau 1 kalimat penjahat; gag baru di 70–85% hanya 7/48 video Gneef."
- **§16.1 butir 5**: ganti seluruh kurung jadi "(v2: 43/48 video Gneef punya kalimat seperti ini, 31/48 kalau penutup haru tidak dihitung; tipe 50/55 CB, 4 IR, 1 SC). Target: 1 kalimat; 2 masih wajar (10/48), 3 jarang (1/48)."
- **§16.1 butir 6**: "Gneef 74 callback (55 tanpa penutup haru), Rilo 64".
- **§16.1 butir 8**: "Meme internet/anime 0–1 per video (v2: 0 rujukan meme eksplisit di 96 video)".
- **§16.1 butir 9**: "Rilo komedi ≤ 100 dtk: 4,7/mnt, lelucon pertama median 4,5 dtk (n 10)" (mengganti 8,5 dtk); 5–9/mnt tetap kisaran mode komedi (v2 dengan aturan daftar: Yawning 5,7, Lucky Blocks 5,5; Creature 3,9).
- **§15.1 tabel 12 beat, beat 7**: "Ungkapan pertama 44% (36–51)". Beat 9 tetap 61% (53–68). Beat 11: "88% (83–90); pita 81–91 tetap (37/48)".
- **§15.1 daftar cek**: "ungkapan pertama 36–51%"; twist 53–68% dan pembalikan 81–91% tetap.
- **§15.7 "Posisi twist"**: "+ pembalikan terakhir 81–91% (median 88%)".
- **§16.6 tabel**: baris "Deteksi lelucon" tambahkan "v2 penuh selesai: kepadatan Gneef sama (1,42), Rilo 1,88; dua kolom twist dicatat untuk 96 video". Baris "Tipe lelucon": "pakai 5 kelompok; v2 CB terbanyak". Tambah aturan daftar: "daftar adaptasi paralel berurutan = 1 unit".
- **Tidak perlu diubah**: pita 1,0–2,3/mnt, 3–6 lelucon/video, ρ ≈ 0, lembah 70–80%, twist 53–68%, pembalikan 81–91%, larangan aturan "gag ≤ 20 dtk" untuk Format G (arah tetap).

## 4. Sisa ketidakpastian
- Batas "haru vs lucu" adalah sumber terbesar variasi (19 Gneef + 8 Rilo + 1 SensBlox penutup haru). Laporkan angka dua cara bila memakai butir 5/6.
- "Sting" vs "belokan nasib" untuk pembalikan akhir menggeser posisi 5–15 poin di 6 video; median tidak banyak berubah.
- Korelasi tetap n 37/40 dengan banyak uji; |ρ| di bawah 0,03 berarti "tidak ada sinyal", bukan "terbukti nol".
