# Riset batch 6 (22 Des 2026, run rutin 12:13 WIB)

> Audit 22 Des 2026: semua angka dan klaim dicek ulang terhadap halaman YouTube/web dan transkrip (`transkrip/`); hasil per sumber dan koreksi di `AUDIT-2026-12-22.md`.

Semua angka dan kutipan dibaca langsung dari panel Show transcript + deskripsi YouTube di browser cloud (22 Des 2026) oleh run rutin; ditanam ke repo oleh thread riset pada 22 Des 2026. Semua ID dicek dengan grep: belum ada di repo.

| No | Video | Angka (22 Des) | Isi |
|---|---|---|---|
| C23 | Soggywaffle, "I Asked AI to Make Viral Roblox Stories" `JVskIm_HykQ` (27 Nov 2026, 8:03) | 107.621 views, 2.077 likes | Eksperimen channel baru 100% Claude: 25 rb views hari pertama, jeda upload, suara |
| C24 | Sajawal Gigabyte, "Stop Making 'In This Town' Videos" `DqdgiZqN-kE` (30 Nov 2026, 3:00) | 73.072 views, 1.439 likes | Matematika saturasi, jalan keluar = identitas sendiri, suara yang dipakai semua orang |
| C25 | Sajawal Gigabyte, "Why Your 'In This Town' Videos Get 1,000 Views (And How to Fix It)" `rVN6aNUIkR8` (7 Des 2026, 6:28) | 19.231 views, 474 likes | Kenapa macet di ±1.000 views; 3 contoh viral: Emosi, Identitas, Loop |
| C26 | Sajawal Gigabyte, "How to Make Viral 'In This Town' 3D Animations With Claude + Blender (FREE SKILL)" `I7N37t9CVmo` (3 Des 2026, 10:40) | 67.909 views, 1.386 likes | Short 30 jt views ternyata dibuat di Blender; 8 langkah Claude; proof sheet; daftar bug + perbaikan |
| C27 | Full YT Tutorial, "I Cloned a $10K/Month Roblox Channel With Claude Code (Full Workflow)" `tnRuz-X4OEc` (13 Nov 2026, 11:43) | 17.172 views, 374 likes | Angka Gneef/Xenost/Sensbloxx, prompt lengkap, shot director, naskah "The Dragons Choose Their Kid" |

Kreator baru yang belum pernah dicatat: Sensbloxx (@sensbloxx): hanya 30 Shorts = 124 jt views, 174 rb subs (≈4 jt/video), per 13 Nov 2026 menurut C27.

## C23 — Soggywaffle: channel baru 100% Claude
- 0:00–0:59: Claude diberi gambar referensi + disuruh meriset channel besar (±2 jt subs), cara mereka menulis cerita, animasi, model.
- 1:07–1:49: percobaan pertama 27 dtk, dibangun penuh di Roblox Studio (cut, kamera, caption, suara, naskah). Penilaian: kamera bagus, caption bagus, animasi lumayan, cerita lumayan, suara salah.
- 2:00–2:07: dua koreksi: (1) berikan suara yang tepat ke Claude, jangan biarkan Claude mencari sendiri; (2) tambahkan "that little shake effect that all the other videos do" (goyangan kamera kecil).
- 2:44–2:59: Claude membuat skill sendiri → 5 naskah → 5 Short. Masalah: beberapa model rusak, gerak kamera "kind of sucks" → diperbaiki manual.
- 3:21: nama/logo/banner buatan Claude dinilai "garbage" → dibuat ulang di Illustrator.
- 3:53–4:08: suara = ElevenLabs "Adam – dominant, firm", model v4, paket gratis, lalu dipercepat → mirip channel besar.
- Hook: "In this town, a little raincloud follows everyone around." / "In this world, everyone lives on their own tiny planet." / "In this town, everybody falls asleep at 9:00."
- 4:45–6:50: jeda upload ±2–2,5 jam siang-malam ("wait 2 to 3 hours"). Video 1 = 528 views (836 di Studio) setelah 2 jam; 3 rb dalam 4 jam; channel 6 rb, 9 rb, 12 rb; pagi berikutnya 25 rb views dalam 1 hari.
- 7:18–7:28: video ke-6 → 4 views; dugaan "did I upload too fast? ... shadow[banned]" → dihapus.
Pelajaran: suara dan goyangan kamera langsung membuat video terasa salah kalau tidak ada; kualitas AI cukup untuk ribuan views tapi tidak meledak; upload beruntun menurunkan distribusi (satu kasus).

## C24 — Sajawal Gigabyte: format sudah jenuh
- 0:00 "My in this town tutorial just passed 110,000 views. And honestly, that's a problem. Not for me, for you."
- 0:11–0:33: ±10 tutorial baru per hari, "thousands of new in this town videos go up every day".
- 0:40–0:47: kalau 15 rb dari 110 rb penonton membuat channel = 15 rb channel baru dari satu tutorial.
- 0:56: channel besar "got in early. They're settled and their quality gets better with every video".
- 1:05–1:19: "This format is saturated... Keep the same story line, but give them your own identity, your own style, one thing that's only yours. Even a new voice can do it."
- 1:26–1:44: suara tren: Fish Audio "Roblox Rant" (persis), ElevenLabs "Little Dude 2" (mirip, akses terbatas). Musik: "In This Town music" (dipakai semua orang).
- 2:02: "if you just download my skill and post exactly what it makes, thousands of people are already doing that... treat it as a starting point."

## C25 — Sajawal Gigabyte: kenapa macet di 1.000 views
- 0:13–0:29: "Everyone is now using the exact same method. Same characters, same camera, same kind of story... it's not because your video is bad. It's because it looks like everyone else's."
- 0:49–1:02: kamera "moves with the story. Close-ups when something hits. Wide shots when the town matters. Look at the faces. shock, anger, fear, joy."
- 1:44–2:27: langkah 3 "write your story... the most important step": satu baris ide → naskah dulu → baca → minta "a stronger hook", "a darker twist" sampai suka. Langkah 5 perbaikan dengan kalimat biasa ("Make her face sad in scene three. Make the camera slower.").
- 2:51: "Your animation does not decide if your video goes viral. Your script does. Simple animation with a great story will beat amazing animation with a boring story every single time."
- Tiga video viral orang lain:
  1. EMOSI — "Would you follow the one you love?": nenek + firasat buruk sejak awal; takut kehilangan nenek = pemicu emosi yang terhubung ke hidup nyata → ditonton sampai habis. "Normal stories don't work anymore."
  2. IDENTITAS — "First day at a call center": meme "Do not redeem it"; aksen India di kalimat pembuka + tokoh India jadi tanda tangan; orang berhenti scroll karena itu. "A voice, an accent, a type of character, a way you always open your videos."
  3. LOOP — "Everybody digs for one golden needle": video terus menyinggung jarum emas; di akhir ternyata ada di rambut nenek sejak awal → tonton ulang → retensi tinggi. "Plant something early. Pay it off at the end."
- 4:40–4:49: jangan unggah hal yang sama dengan ribuan orang; jangan spam 10 video sehari: "One good video a day beats 10 copies." Skill hanya 70–80%.

## C26 — Sajawal Gigabyte: Claude + Blender
- 0:00: Short 30 jt views "looks like Roblox... It's not... made in Blender. Real lighting, real camera, real render." Roblox Studio: cahaya datar, harus screen record. → membenarkan jalur kita.
- Kebutuhan: Blender ≥4.2 + add-on resmi Blender MCP server, Claude desktop (Pro karena sesi panjang), voice-over ElevenLabs/Fish Audio, GPU.
- Folder: simpan film.blend dulu, buat audio/ dan sfx/; render disimpan di samping .blend.
- 8 langkah: (1) cerita satu baris → naskah dalam potongan caption 1–3 kata, kata penting ditandai; cek "Can a first-time viewer say what's at stake in one sentence?" lalu minta OK. (2) suara ElevenLabs, MP3 dilampirkan. (3) waktu tiap kata dari MP3; kalau TTS beda, baris naskah diubah agar cocok. (4) satu file rencana: siapa, di mana, melakukan apa di kata mana, posisi tiap kamera; "a new shot on almost every line". (5) bangun set lalu mainkan cerita. (6) PROOF SHEET (terpenting): satu still kecil per shot dalam satu lembar, cek frame kosong, terlalu gelap, tokoh melayang, kamera di balik tembok → perbaiki, render ulang shot itu. "Without it, you render for an hour, then find out shot 12 is black." (7) render di proses Blender latar belakang (render di Blender terhubung membuatnya beku dan MCP putus), bisa dilanjutkan; 60 dtk = 1.800 frame ≈ 30 menit di GPU. (8) finishing: suara, musik, SFX, caption besar satu kata per kali, MP4 vertikal.
- Bug + perbaikan: kulit abu-abu = terlalu terang → turunkan cahaya; kilau biru = filter/bloom bereaksi ke highlight → satu setelan; cahaya paling lama disetel. Marah terlihat sedih karena alis terbalik (ujung dalam harus turun); tertawa gigi tertutup → 17 ekspresi terbaca dalam 1 dtk. Rambut seperti headphone → dibentuk ulang. Kamera tidak mengikuti tokoh (terlihat belakang kepala), kamera di dalam tokoh → kamera mengikuti tokoh bergerak dan berputar saat tokoh berbalik; low angle masuk tanah → kamera tidak boleh di bawah lantai. Asap tak muncul = normal terbalik → recalculate normals. Bola api membuat layar putih karena kamera di titik jatuh → jangan arahkan efek ke kamera, rekam dari samping.
- "Save this to my style" → diingat untuk video berikutnya. "The animation gets you in the door, but your story is what gets the views."

## C27 — Full YT Tutorial: klon channel $10K/bulan
- Angka (13 Nov 2026): Gneef ±2 jt subs, Short 32/30/24/24 jt; 16 Short terbaru ≈47 jt views/±5 hari (≈350 jt/bulan) → RPM Shorts $0,03–0,06/1.000 ≈ $10–21 rb/bulan (estimasi). Xenost 1,37 jt subs, 150 Short terbaru >700 jt views, terbesar 25 jt. Sensbloxx 30 Short = 124 jt views, 174 rb subs.
- Kenapa berhasil: anak/remaja berhenti scroll di tokoh Roblox; hook 2 dtk pertama; cut cepat; ditonton habis → didorong.
- Panjang 40 dtk–3 menit; mulai 45–60 dtk ≈ 120 kata.
- Prompt ide: "Give me ten story ideas in this pattern. A strange rule about the world, one kid, a twist at the end. Check that none of them already exist on the big Roblox story channels." Episode awalnya terlalu mirip channel lain "and people noticed" → cek judul channel besar + pencarian YouTube sebelum menulis.
- Prompt naskah: "60-second script, about 120 words. Start with the rule in the first sentence, build up to a problem, and end with a twist."
- Naskah "The Dragons Choose Their Kid": "In this world, every kid gets a dragon." / tiap bayi naga terbang ke anak pilihannya: api→pemberani, petir→cepat, emas→kaya / "My egg was the very last one to hatch." / naga terkecil, tak bisa terbang, tak bisa menyembur api, "every time it tried, it just sneezed snow" / gunung berapi bangun, naga lava memakan api naga-naga api / "And the tiny dragon sneezed. The biggest sneeze in history. A blizzard. The lava dragon froze solid." Struktur: aturan baris 1 → anak pecundang → masalah besar → kelemahan yang ditanam menyelamatkan semua.
- Adegan: "build only what the camera will see". Studio: matikan streaming workspace, jendela harus terlihat, matikan notifikasi.
- Shot director: "Use orbit, follow, crane, and quick zoom moves. Never hold a shot longer than two seconds, and never use the same move twice in a row." Versi pertama hanya zoom-in pelan → "felt dead". Cut tepat di kata ("the volcano woke up" = cut ke gunung).
- Trik vertikal: kamera diputar 90° di jendela lebar, rekaman diputar balik → lebih tajam.
- Suara muda, sedikit cepat, "like a kid telling you a story". "Pauses kill these videos" → jeda antar kata 0,1 dtk; simpan detik tiap kata.
- Caption satu kata, besar, putih, tengah. Musik tidak dimasukkan ke file; lagu tren ditambahkan di YouTube saat upload (berlisensi, tanpa klaim).
- 5 kesalahan: tidak menyimpan; merekam saat diminimalkan (putih); notifikasi; kamera membosankan; ide terlalu mirip channel lain.

## Pola lintas sumber (aturan baru)
1. Format jenuh → pembeda wajib (Arka, suara sendiri, pembuka sendiri, realisme 6 lapis); jangan pakai "Roblox Rant"/"In This Town music" apa adanya.
2. Cek keunikan ide terhadap judul channel besar + pencarian YouTube.
3. Minimal satu dari Emosi/Identitas/Loop, idealnya tiga.
4. Uji taruhan satu kalimat sebelum suara.
5. Naskah disetujui dulu, baru visual.
6. Kamera ikut cerita; orbit/follow/crane/quick zoom, tidak sama dua kali berturut; ikuti tokoh, putar saat berbalik; tidak di bawah lantai/di dalam tokoh; shake kecil; efek tidak ke kamera.
7. Proof sheet otomatis sebelum render penuh.
8. Cahaya/wajah: abu-abu = terlalu terang; biru = bloom; marah = alis dalam turun; tertawa = gigi terlihat.
9. Render latar belakang yang bisa dilanjutkan.
10. Upload: satu video bagus per hari; ≥3 jam jarak bila lebih.
11. Lagu populer tidak ditanam di file.
12. Jeda antar kata ±0,1 dtk kecuali ketukan diam yang direncanakan.
13. Pola pecundang-menyelamatkan dengan kelemahan yang ditanam.

## Keterbatasan
- Video tidak bisa diputar di browser cloud; semua dari transkrip resmi + deskripsi, tanpa analisis frame.
- Tiga video contoh C25 belum dicari ID/angkanya. Kasus "4 views" C23 satu kejadian.
- Belum dibedah: Higgsfield AI `GrFez9F0TF4` (dibedah di batch 7 sebagai C28), Baptiste ODonovan `BmPheKM-Jgc` (181 rb), Nafay 3D `RjovnAJ-Fh0` (135 rb), Roger `bmtLbhGWywQ` (suara Roblox gratis), Sajawal `IYUm4mQKxIQ`, channel Sensbloxx (dibedah di batch 7 sebagai CH1).
