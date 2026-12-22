# Verifikasi browser — batch 5–9 (C21–C35, CH1), dibaca langsung dari YouTube 22 Des 2026

Metode: browser cloud → halaman video → "more" (Video details: tanggal/views/likes) → "Show transcript" (panel resmi). Hitungan kata Short pakai skrip `audit-2026-12-22/wc.py` (tanpa tag [music] dsb.). Video tidak bisa diputar di browser cloud, jadi klaim grafis/audio tidak bisa dicek.
Legenda: ✓ cocok (cap waktu sumber) · ✗ salah (dengan isi sumber) · ? tidak ada/tidak bisa dicek di sumber · ~ benar tapi tafsiran/pembulatan.
Semua views/likes repo sedikit lebih rendah dari hari ini = pertumbuhan wajar, bukan salah.

File transkrip baru (semua ditulis audit ini, tidak ada file lama yang diubah): roblox-ai-story/riset/continuous/transkrip/ C21…C33 (C29–C31 transkrip penuh + "# Kata/wpm"; lainnya catatan format T1; C33 hanya header + catatan "video dihapus").

## Ringkasan hitungan (per kelompok klaim)
| Kode | ✓ | ✗ | ? | ~ | Catatan |
|---|---|---|---|---|---|
| C21 | 23 | 1 | 0 | 2 | |
| C22 | 14 | 0 | 2 | 0 | banyak hal penting hilang dari repo |
| C23 | 17 | 0 | 0 | 2 | |
| C24 | 8 | 0 | 0 | 0 | |
| C25 | 8 | 0 | 0 | 1 | |
| C26 | 16 | 0 | 0 | 4 | |
| C27 | 20 | 0 | 0 | 0 | sebagian angka dari DESKRIPSI |
| C28 | 12 | 0 | 0 | 0 | video promosi Higgsfield |
| C29 | 17 | 0 | 0 | 1 | 438 kata/193 wpm terbukti |
| C30 | 16 | 1 | 0 | 1 | 397 kata/188 wpm terbukti |
| C31 | 11 | 1 | 0 | 0 | 417 kata/210 wpm terbukti; ✗ = pola lintas sumber batch 7 |
| C32 | 16 | 0 | 0 | 1 | |
| C33 | 0 | 0 | semua (±16) | 0 | VIDEO DIHAPUS (klaim hak cipta) |
| C34 | 5 | 0 | 1 | 0 | |
| C35 | 4 | 0 | 1 | 0 | |
| CH1 | 5 | 2 | 2 | 0 | |
| **Total** | **192** | **5** | **±22** | **12** | |

## Semua ✗ dan koreksinya
1. **C21 (batch 5)** — kutipan "this is the whole video" ditempel ke bentuk naskah 7 ketukan. Sumber (3:17): kalimat itu tentang langkah ATURAN (rule step), bukan bentuk naskah.
2. **C30 (batch 7)** — "'You see,' 2 contoh lucu". Sumber punya **3** contoh: marshmallow dipanggang di jari, payung, dan "The river between the kingdoms boils half the year" (0:02–0:10). Cocok dengan rumus Kreelux "three quick examples".
3. **C31 / batch 7 pola lintas sumber #1** — "3 hit memakai kalimat penanda identik 'You see,' / 'And there's only one rule.' / 'But here's the weird part.' / 'My name is …'". Sumber C31: tidak ada "But here's the weird part", tidak ada "My name is …", dan aturannya "And there's one rule" (tanpa "only") diucapkan SEBELUM "You see". Keempat penanda lengkap hanya di C29 dan C30 (2 dari 3). Koreksi: "2 dari 3 hit memakai 4 penanda lengkap; C31 memakai aturan + 'You see' + petunjuk bertumpuk tanpa 'weird part'/'My name is'."
4. **CH1 (batch 7)** — "Satu pengecualian: I BECAME A ROMAN SOLDIER... 17 jt". Di 10 teratas Popular ada **dua** judul kapital gaya lama: ROMAN SOLDIER 17M (no. 5) dan "I WOKE UP ON A GIGANTIC SHIP..." 7.8M (no. 9) — itulah sebabnya 8/10, bukan 9/10.
5. **CH1 (batch 7)** — "narator menyebut diri 'My name is Sens.'" (tersirat di semua video). Ada di C29 (0:28) dan C30 (0:27), **tidak ada** di C31.

## Temuan besar non-✗
- **C33 `SH5icP5HeFE` sudah dihapus**: "Video unavailable — It was removed following a copyright removal request by @voidcastrants". Ringkasan batch 8 berasal dari videohighlight.com (pihak ketiga) dan kini tidak bisa diverifikasi; kompilasi itu kemungkinan re-upload cerita milik channel lain. Aturan batch 8 yang bersandar pada C33 (nama tokoh lintas cerita, twist 58–77%, 4/12 akhir keluarga) perlu label "sumber terhapus, tidak terverifikasi".
- **C22** kehilangan isi paling penting untuk proyek ini (lihat bagian C22).
- **RPM bertentangan**: C27 (deskripsi) $0,03–0,06/1.000 vs C28 (0:57) ±12 sen/1.000; keduanya klaim pihak ketiga.

---

## C21 `Mx8CFgM8EM4` — batch 5
Angka: repo 1.013 views / 21 likes → hari ini **1,122 / 25**, Dec 11 2026, 8:05, channel 70.2K subs.
- ✓ Gneef 2,41 jt subs (deskripsi; halaman Gneef hari ini 2.49M); 36/35/33 jt (0:22); Short remake 4,2 jt (0:00); 230 Hz / 250 wpm (4:40); pitch ×1,6 / speed ×1,25 (4:48); ±900 kredit (deskripsi, 4:58); 2 naskah (1:12, 7:07); 31 menit (7:00); cut di kata (5:28); shot tiap 1,5 dtk (5:35); still QA "Is this the look?" (5:43); musik quirky → piano (5:56); energi musik (6:03); SFX di kata aksi (6:11); cek flicker (6:29); langkah 8 judul/deskripsi/pinned (6:36); upload manual (6:40); stack remotion/three.js/ffmpeg (2:54–3:09); cari YouTube + 3 judul (3:40); jangan menyalin (6:44); ±150 kata < 45 dtk (4:12).
- ✗ "this is the whole video" → lihat daftar ✗ no. 1.
- ~ "umur 6–7" dan "benda kecil" = generalisasi dari 2 contoh (sumber: "one small moment from when they were a kid", 3:32).
- Hilang: render ±1 menit vs 2,5 jam Blender (6:21); Claude berhenti menunggu OK di tiap langkah (2:09).

## C22 `XUiPZK5hYc4` — batch 5 (catatan saja)
Angka: repo 103.284 / 1.582 → hari ini **119,352 / 1,775**, Dec 4 2026, 20:24.
- ✓ onca 1 jt subs + jaringan channel (0:11–0:19); rename kebijakan 15 Jul 2025 (2:31); 5 alasan (3:52–7:00); 4 mitos (12:18–13:04); Cartoon Brew 20 jt/10 jt per 90 hari (13:22–13:31); formula vs template (14:46); 7 langkah (13:50–16:59); banding 7/21 hari (17:12); video banding < 5 menit, unlisted, link channel di 30 dtk pertama (17:36); timeline 14/30/90 hari (18:28); tes 5 pertanyaan (18:55); contoh generik dan tanpa busur cerita (3:08–3:36).
- ? "Tubefilter 13 Jul 2026" — transkrip hanya "in July of this year" (2:47); tanggal sumber lain (YouTube Help, Cartoon Brew 17 Agu, Wisevoter 28 Nov) tidak ada di deskripsi hari ini.
- ? "Shorts Feed + Premium; tidak dikeluarkan dari YPP; video panjang tak terpengaruh" — tidak ada di video ini.
- Hilang (PENTING): onca adalah channel **cerita animasi Roblox** (0:25): 224 video, 1,5 M views, ±5 upload/minggu, ±70 jt views/7 hari; Desember lalu channel Roblox/Minecraft massal kena flag "harmful content involving minors" + banding ditolak otomatis (5:36); makalah Google: deteksi **kelompok** channel dengan template AI sama, ±130.000 channel/6 bulan (11:06); seri dengan tokoh sama diizinkan bila alur/fokus/konsep tiap video berbeda (13:58) — relevan langsung untuk Arka; reviewer melihat tema utama, video top, terbaru, About (15:39); 2 level: demonetisasi vs terminasi spam (10:13).

## C23 `JVskIm_HykQ` — batch 6
Angka: repo 107.621 / 2.077 → hari ini **109,204 / 2,117**, Nov 27 2026, 8:03.
- ✓ semua klaim: riset ±2 jt subs (0:35–0:44); 27 dtk Roblox Studio (1:07–1:16); penilaian (1:44–1:49); 2 koreksi suara + shake (2:00–2:07); skill 5 naskah 5 Short (2:36–2:44); kamera "kind of sucks" (2:51); branding → Illustrator (3:21–3:38); suara Adam dominant firm v4 dipercepat (3:53–4:08); 3 hook (1:55, 1:58, 4:15); "2 to 3 hours" (4:52); 528/836 setelah 2 jam (5:12); 3 rb/4 jam (5:40); 6 rb (6:03); 9 rb (6:21); 12 rb (6:40); 25 rb/1 hari (7:12, 7:43); video ke-6 4 views + dugaan shadowban + dihapus (7:18–7:28).
- ~ "diperbaiki manual" (2:51): sumber "I'm going to go ahead and fix that" — tidak jelas manual. ~ logo Illustrator dibuat lewat Claude, bukan digambar kreator (3:28).
- Hilang: model "Fable 5.2" (0:21); referensi Gneef + Baseplate (3:06); jeda upload ±2,5 jam (5:27).

## C24 `DqdgiZqN-kE` — batch 6
Angka: repo 73.072 / 1.439 → hari ini **74,603 / 1,469**, Nov 30 2026, 3:00.
- ✓ kutipan 110.000 (0:00); ±10 tutorial/hari, ribuan video/hari (0:21–0:25); 15.000 channel (0:40–0:47); "got in early" (0:56); "This format is saturated… Even a new voice can do it" (1:05–1:19); Fish Audio Roblox Rant, ElevenLabs Little Dude 2 (1:26–1:33); "In This Town music" (1:44); "starting point" (2:02–2:11).
- Hilang: 2 skill (Roblox Studio vs di dalam Claude, 1:53).

## C25 `rVN6aNUIkR8` — batch 6
Angka: repo 19.231 / 474 → hari ini **20,275 / 492**, Dec 7 2026, 6:28.
- ✓ kutipan "Everyone is now using…" (0:13–0:29); kamera/wajah (0:49–1:02); langkah 3 terpenting, hook lebih kuat/twist lebih gelap (1:44–2:27); kutipan naskah (2:51); contoh Emosi (3:03–3:34), Identitas (3:34–4:09), Loop (4:09–4:33); "One good video a day beats 10 copies" (4:40–4:49); skill 70–80% (5:42).
- ~ repo "macet di ±1.000 views"; transkrip "stuck at 1,200 views" (0:21).
- Hilang: alur gratis claude.ai (Settings → Capabilities → code execution → upload skill zip, 1:27); edit di CapCut (2:34).

## C26 `I7N37t9CVmo` — batch 6
Angka: repo 67.909 / 1.386 → hari ini **69,910 / 1,416**, Dec 3 2026, 10:40.
- ✓ 30 jt Blender (0:00–0:05); Roblox Studio datar (0:36); Blender ≥4.2 + add-on MCP + Claude desktop Pro (1:23–1:37); folder film/audio/sfx (3:02–3:20); 8 langkah (3:35–5:48) termasuk caption 1–3 kata, uji taruhan 1 kalimat, timing MP3, "new shot on almost every line", proof sheet + kutipan shot 12, render latar bisa dilanjut, 1.800 frame ≈ 30 menit GPU; semua bug/fix (6:01–7:52); "Save this to my style" (8:38); kutipan penutup (8:47).
- ~ GPU ditulis sebagai syarat; sumber: GPU hanya mempercepat, PC apa pun bisa (1:44). ~ "bloom" tafsiran dari "a color filter at the end" (6:14). ~ "recalculate normals" tafsiran dari "built inside out… one line of code" (7:30). ~ Fish Audio hanya di deskripsi.
- Hilang: loop Claude menulis Python → Blender menjalankan → Claude melihat hasil (1:00); paket gratis Claude kena batas sesi (1:37).

## C27 `tnRuz-X4OEc` — batch 6
Angka: repo 17.172 / 374 → hari ini **17,215 / 376**, Nov 13 2026, 11:43.
- ✓ Gneef 32/30/24/24 jt (0:48–0:57); 47 jt/±5 hari, ≈350 jt/bulan, RPM $0,03–0,06, estimasi $10–21 rb (semua dari DESKRIPSI); Xenost 1,37 jt / 150 Short > 700 jt (1:04–1:12); Sensbloxx 30 Short 124 jt 174 rb subs (1:21–1:28); alasan berhasil (1:37–1:55); 40 dtk–3 menit, 45–60 dtk ≈ 120 kata (3:48); prompt ide/naskah (4:13–4:47); naskah naga + struktur pecundang (5:03–5:53); "build only what the camera will see" (7:01); streaming off / jendela terlihat (3:26, 10:26–10:42); shot director (7:43–7:53); "felt dead" (10:50); cut di "the volcano woke up" (8:10); trik vertikal (8:25); suara muda (8:52); "Pauses kill these videos" + 0,1 dtk (8:57–9:13); caption (9:25); musik (9:35–9:52); 5 kesalahan (10:10–11:00).
- Hilang: Roblox Studio punya MCP server bawaan (2:47); "Same characters, same camera system, new idea" (11:28) — baca bersama peringatan template C22.

## C28 `GrFez9F0TF4` — batch 7
Angka: repo 477.167 / 6.686 → hari ini **480,339 / 6,735**, Nov 27 2026, 10:49.
- ✓ 3 gaya ≥10 jt (1:17–1:26); aturan 2D-di-3D + kutipan cahaya/kamera (5:33–5:45); 5 ide + 61 dtk (3:47); vidIQ (4:23); rehook ±10 dtk (5:54); 61 vs 30 dtk, dua channel (9:03–9:16); "1,000 subscribers and 10 million views in 90 days" (8:45); label AI (9:30–9:36); nilai dari 10 video (10:16); TikTok/IG/FB (10:20); 2 hook (4:46, 7:36–7:41); 3 topik evergreen (1:44–2:22).
- Hilang: RPM ±12 sen/1.000 (0:57, bertentangan dengan C27); voice-over dipakai ulang lintas gaya (8:03); lokasi penonton memengaruhi tarif (9:24); "same visual style doesn't mean telling the same stories" (2:44); video ini promosi Higgsfield (bias).

## C29 `YC7kiScw35Q` — batch 7
Angka: repo 38.557.124 / 567.270 → hari ini **38,599,184 / 567,770**, Nov 10 2026, 2:16 (tanpa deskripsi).
- ✓ 438 kata, 193 wpm (dihitung ulang dari panel).
- ✓ semua kutipan (0:00–2:11), termasuk "My name is Sens" (0:28) dan twist di 1:08 (= 50% ✓).
- ~ cap waktu repo (0:06, 0:26, 0:30, 0:40, 0:48) = perkiraan di dalam segmen panel (0:00, 0:22, 0:28, 0:37, 0:45); isi benar.

## C30 `XgHrK-zRj2k` — batch 7
Angka: repo 33.270.293 / 429.759 → hari ini **33,285,757 / 429,866**, Nov 8 2026, 2:07.
- ✓ 397 kata, 188 wpm. ✓ semua kutipan (0:00–1:57); twist "The war made the volcano" ±58% ✓.
- ✗ "2 contoh lucu" → 3 contoh (lihat ✗ no. 2).
- ~ cap waktu repo perkiraan dalam segmen.

## C31 `kVLq4xxQKUE` — batch 7
Angka: repo 27.807.072 / 318.002 → hari ini **27,824,541 / 318,064**, Oct 31 2026, 1:59.
- ✓ 417 kata, 210 wpm. ✓ aturan + larangan di kalimat 1–2, garis biru, petunjuk bertumpuk (0:00–0:33), lompat (0:49), twist 1 "Gills" ±50% (0:57), ratu (1:20), twist 2 kalung ±73% (1:27), "I never stopped watching you swim" (1:43), akhir hangat (1:52).
- ✗ pola lintas sumber #1 (lihat ✗ no. 3).

## C32 `Aghs7MBdv6M` — Kreelux, batch 7
Angka: repo 147.150 / 3.315, 19 Nov 2026, 8:01 → hari ini **147,713 / 3,327**, Nov 19 2026, 8:01; channel 4.66K subs.
- ✓ ±30 video, $14–17K/bulan (0:08, klaim Kreelux — repo benar menandai estimasi); cara cari rumus (1:01–1:17); kutipan "It's the same 10 every time… Copy the structure, never the story." kata per kata (1:25–1:48); kutipan "Pick a world rule…" (1:53); ±410 kata = 2 menit, shot breakdown, tag whispers/excited, 5 ide judul (2:09–2:17); ElevenLabs v3, young storyteller, 0.5/0.8/0.3/1.05, regenerate per baris (2:34–2:50); Whisper align_words.py sebelum animasi + "Every cut… lands on one of these words." (2:58–3:18); 5 folder + aturan proyek (3:24–3:48); Starter Rigs blocky + rig facts + kutipan staging (4:16–4:24); >300 wajah, ganti di kata (4:33); contact sheet hood + rambut (4:49); Polyhaven/Sketchfab + token di file + 3 still (5:06–5:26); kutipan cahaya hangat (5:44–5:54); 40 dtk pertama, kamera per shot, 3 aturan (6:03–6:20); preview 25% 2 sampel MP4, 3 still, QA round (6:30–6:48); Eevee 16 sampel (6:58–7:04); ffmpeg (7:17–7:23); caption/musik/judul 3–6 kata + 1 emoji (7:31–7:39); seri (7:47).
- ~ "1080×1920, 24 fps" = tafsiran transkrip rusak "1x 1,920 100% 24 frames" (7:04). Catatan: deskripsi menulis "first 40 frames", transkrip "first 40 seconds" — repo ikut transkrip (benar).
- Hilang: Claude Pro $20/bulan + ElevenLabs kredit gratis (0:54); tidak perlu Roblox Studio (0:17); baju dari katalog Roblox asli lalu dipetakan ke template (4:40–4:58); "Same video without this and it won't get the views." (7:39).

## C33 `SH5icP5HeFE` — batch 8
Angka: repo "12 cerita, 27 menit" → hari ini **video dihapus** (klaim hak cipta oleh @voidcastrants). Tidak ada judul, angka, deskripsi, atau transkrip.
- ? semua klaim cerita dan cap waktu (0:30, 0:58, 1:22, 1:50, 2:03, 2:20, 8:36, 11:39, 21:09) dan persentase twist 77%/58%/28%.
- Saran: tandai C33 "sumber terhapus/tidak terverifikasi"; jangan jadikan dasar aturan tanpa sumber lain.

## C34 `c6WMDv-vQ2c` "Old Souls 🪐" (Gneef) — batch 9, spot check
Angka: repo 19 jt / 668 rb / 2:52, kanal 2,49 jt → hari ini **19,053,055 / 668,267 / 2:52**, Dec 8 2026; Gneef **2.49M** subs. ✓ semua; rasio like 3,51% ✓.
- ? klaim grafis "frame 25%" (video tidak bisa diputar di browser cloud).

## C35 `QF8XEUrnmhI` "Desert World 🏜️" (Rilo) — batch 9, spot check
Angka: repo 4,3 jt / 115 rb / 2:48, kanal 43,9 rb → hari ini **4,327,071 / 115,925 / 2:48**, Dec 18 2026; Rilo **43.9K** subs. ✓ semua.
- ? jumlah video kanal "47" tidak dicek.

## CH1 @SensBloxx/shorts — batch 7
Angka: repo 285 rb subs, 49 video → hari ini **285K subscribers, 49 videos** ✓.
- ✓ urutan + views Popular: 38M · 33M · 27M · 22M · 17M · 14M · 11M · 10M · 7.8M · 6.7M (repo 6,6) · 6.1M (repo 5,9) · 5.5M · 4.7M · 3.8M · 3.6M · 3.1M (repo 3) · 2.9M.
- ✓ judul drama lama: MY SISTER… 361K, MY TEACHER… 747K (repo 746 rb), I ESCAPED MY CRAZY MOM! 286K, Karen… 156K. ✓ 8 dari 10 teratas bergaya baru.
- ✗ "Satu pengecualian" → dua (lihat ✗ no. 4). ✗ "My name is Sens" di semua video → tidak ada di C31 (lihat ✗ no. 5).
- ? kompilasi 21:42 / 178 rb dan bukti peniru "golden needle" tidak dicek.
