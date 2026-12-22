# Folder riset Roblox AI Story (indeks)

Riset terakhir: 23 Des 2026 (audit lengkap: `continuous/AUDIT-2026-12-22.md`; plus riset berkelanjutan di `continuous/`: YouTube C1–C35 termasuk batch 4–10 21–23 Des (R6Rants, Xenost, MemeBlock, blockcast, demonetisasi, saturasi, SensBlox, data tren Virlo, Gneef/Rilo Format G, 48/48 transkrip Gneef + Format G v2 + cara produksi kanal top W10–W17), TikTok CT1–CT12, 38 Reels Instagram, 2 tutorial T1–T2). Total yang dibedah: **38 video YouTube** (V1–V38, 2,8–44 jt view)
+ **20 video TikTok** (13 pada 6 Des, 7 pada 19 Des, 4–113 jt view) + 331 Shorts untuk
format unggah + 7 tutorial + alat/pipeline kreator.

Baca sesuai kebutuhan saat membuat video:

| File | Isi |
|---|---|
| `NASKAH.md` | Rumus pembuka, teknik membangun dunia, tipe tokoh, tanam-bayar, twist, penutup, kerangka per durasi |
| `NARASI_INTONASI.md` | Angka kecepatan, jeda, nada per genre, multi-suara, arahan ElevenLabs/Google AI Studio/Kokoro, mix |
| `ANIMASI_KAMERA_MODEL.md` | Kenapa video kita kaku (angka), aturan kamera, 12 aturan gerak karakter, bentuk model, cahaya, hook visual, QC |
| `TIKTOK.md` | Pola khusus TikTok + bedah TT1–TT7 |
| `TOOLS_AND_PIPELINES.md` | Town Story Engine (aturan pegas, kamera, QC, mix), kursus, plugin, prompt ide |
| `VIDEO_BREAKDOWNS_1.md` | Bedah V1–V20 per kalimat dan per detik |
| `VIDEO_BREAKDOWNS_2.md` | Bedah V21–V38 + metrik gerak, nada, jeda |
| `GRAPHICS_STUDY.md` | Frame asli 4K: cahaya, kamera, caption per kreator, format unggah vs view |
| `continuous/` | Riset berkelanjutan (C1, C2, …): batch per tanggal + transkrip lengkap |
| `cmp/metrics.py` | Alat ukur video kita (gerak dalam shot, frame diam, nada) |

## Lima temuan terpenting

1. **Gerak.** Video top YouTube: gerak dalam shot median 8,3 dan hanya 6% frame diam. Pedang
   Terkutuk v3: 1,6 dan 32%. Kamera harus selalu bergerak dan karakter harus "hidup"
   (napas, kedip, berat badan, pegas, antisipasi). Target QC: ≥ 6 dan ≤ 12%.
2. **Narasi.** ~270 kata/menit, jeda hanya 0,45–0,6 dtk, maksimal 3 jeda panjang (setelah
   angka kejutan, punchline, sebelum kalimat akhir). Suara dinaikkan nadanya (F0 ~186 Hz).
3. **Naskah.** Aturan + pengecualian ≤ 3,5 dtk; satu teknik membangun dunia; minimal dua
   tanam-bayar; titik balik 35–47%; twist yang membalik arti aturan; penutup bookend atau CTA
   bertema.
4. **Hook visual.** Frame 0 sudah bergerak dan menunjukkan aturan dunia.
5. **TikTok.** Lotre per unggahan, audio/meme tren, judul berupa aturan atau pertanyaan.
