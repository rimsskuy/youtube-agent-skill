# Cara produksi kreator top "In this world / In this town" — riset web (22 Des 2026)

Legenda: **✓** = saya baca langsung di sumber (teks/berkas asli); **?** = sumber samar, tidak menyebut cara mengukur, klaim pihak ketiga, atau halaman pemasaran.
Tanggal = tanggal terbit/update sumber (atau tanggal aturan di dalam berkasnya); "diambil" = tanggal saya membaca.

**Catatan penting soal sumber.** Tidak ada wawancara, utas Reddit/Discord, atau unggahan pribadi dari Gneef, Rilo, SensBlox, R6Rants, Xenost, GreenBroRants, Noobified, ItsGuestCap, LuckyDuck, talesbyyoshi, synelite/HUSS, atau neyroblox23 yang menjelaskan alat mereka (pencarian web, Reddit, Know Your Meme, shapes.inc, vidIQ: nihil). Sumber terkuat yang ditemukan adalah **berkas skill/repo terbuka yang mengukur video top secara frame-per-frame**:
- **S1 Snx style measurements** — `snx/snx-style/reference/style_measurements.json` + `snx/snx-style*/SKILL.md` di https://github.com/PlotBloxYT/plotblox-town-story-engine (salinan dari https://github.com/CocajolaOffical/town-story-engine, MIT). Klaim: diukur dari **20 Short "In this town" paling banyak ditonton (18–36 jt views)**, 17 diukur tiap frame 60 fps (±131 rb frame, 1.448 shot), 8 dicek mata (846 shot). Aturan bertanggal 2026-11-17 s.d. 2026-12-11. Nama video referensi disamarkan (ref-01…ref-17), jadi **tidak bisa dicek ulang per kanal** → semua angka S1 bertanda ✓ untuk "tertulis begitu", tetapi kebenarannya "?" sampai kita ukur sendiri.
- **S2 rblx-animates** — https://github.com/Harishisonline/rblx-animates-skill (`skills/rblx-animates/SKILL.md`, `references/LOOK.md`), terdaftar di https://www.skillsdirectory.com/skills/harishisonline-rblx-animates tgl 19 Nov 2026; isi bertanggal 17–20 Nov 2026. Meniru IG @rblxanimates, patokan @DripDyl; mengukur 4–6 Short 16–34 jt dengan demucs + faster-whisper + Praat.
- **S3 Potemer "bounce bible"** — `bounce/STYLE.md` di repo S1, v1 17 Nov 2026, dibedah dari 3 Short Potemer (85 jt total), 967 frame.
- S4 khai-ta/inthistown https://github.com/khai-ta/inthistown (diambil 24 Nov 2026; tanggal repo tidak tertera).
- Blog/alat: tryclico (12 Des 2026), inthistown.io (±1 Des 2026), Clippie (2/4/12 Des 2026), Oakgen (28 Nov), Atlas Cloud (18 Des), Renoise (3 Des), Makeable (10 Des), SimplyAzan via videohighlight (tanpa tanggal), Virlo length study (20 Nov), YouTube Help.

---

## 1. Pipeline, alat, render, karakter

- Jalur kreator AI top saat ini = **Claude Code + Blender (headless, skrip Python per lokasi) + ffmpeg**, bukan Roblox Studio; Studio dipakai jalur lain (Claude ↔ Studio via MCP lalu rekam layar). — S1 snx-style SKILL (11 Des 2026) ✓; SimplyAzan "How to Make Viral In This Town Roblox Shorts Using Claude" https://videohighlight.com/v/qGhhl_mp5Pk (tanpa tanggal; Studio + Claude Code via MCP, Google AI Studio/ElevenLabs suara) ✓; S4 (Blender 5.3, Eevee default, Cycles opsional, 540×960 24 fps standar) ✓.
- **Semua 17 video referensi S1 berukuran 2160×3840 @60 fps** (field `per_video.size`). Menguatkan aturan 4K60 kita. — S1 style_measurements.json ✓ (angka) / ? (identitas video).
- Render "final16nb" S1: **Cycles 16 sampel, adaptive threshold 0.045, denoise GPU (OptiX/OIDN) RGB+albedo+normal, bounces 6/3/2, motion blur vektor di compositor (bukan 3D), persistent data, texture limit 2048, frame JPEG q93**; ±4–5 dtk/frame interior, ±7 dtk eksterior di RTX 12 GB. — S1 snx-style SKILL §Pipeline 7 ✓. (S1 sendiri bilang "1080p only, never 4K" → untuk kita tetap 4K60.)
- Warna S1: **AgX** (eksterior "Medium High Contrast", interior "Punchy"), bloom **fog-glow compositor threshold 0.85**, kabut tipis. — S1 snx-style SKILL tabel "The look" ✓.
- Look S2 (rblxanimates): key hangat dari sisi kamera + rim dingin dari belakang + fill rendah; Glare bloom → saturasi/kontras → split-tone (bayangan dingin, highlight hangat); DOF f/2–3.5 orang, f/5–8 wide; saturasi ≤1.25 agar kulit tidak hijau/ungu; tiap lokasi 6–10 prop berbeda. — S2 references/LOOK.md ✓.
- Render S2: 1080×1920; satu job Blender per shot, ±1,4 menit render per detik video; 60 fps hanya "tes". — skillsdirectory S2 ✓.
- Karakter top: **R6 klasik saja (bukan R15)**, wajah **decal 2D garis hitam tebal, diganti tiap 1–2 shot dan di kata kunci, tanpa lip-sync**, baju 3D berlapis bertekstur kain, rambut mesh. — S1 json `characters` ✓.
- Sumber aset yang dipakai alur-alur ini: **Roblox Starter Rigs (SoftGB, gratis di Gumroad) + folder "Roblox HD Faces"**; animasi CC0 **Quaternius Universal Animation Library 1+2** dan **KayKit**; animasi R6 Roblox sendiri (laugh, clap, cheer, dance, wave, point…); opsional Mixamo "Looking Around"/"Terrified", CMU mocap BVH; tekstur **ambientCG 2K**; HDRI **Poly Haven** (`kloofendal_48d_partly_cloudy_puresky` siang, `kloppenheim_02` malam); rumah/pohon/mobil Sketchfab CC-BY (kredit di deskripsi). — S1 snx/GUIDE.md + snx-style SKILL ✓. Kreelux (C32, sudah di repo) juga memakai Starter Rigs.
- Cahaya: **matahari dari belakang kamera ke wajah**; tes pertama dengan matahari di belakang rumah = wajah gelap, gambar abu-abu dingin. — S1 snx/GUIDE.md §4 ✓.
- Alur khai-ta: tokoh dari avatar resmi **Blocky R15** Roblox; Studio MCP bisa menyisipkan rig R6/R15 (opsional). — S4 ✓ (bertentangan dengan S1 "R6 only", lihat Konflik).
- Alat AI lain yang dipakai/ditawarkan: three.js di Remotion (roblox-reels-skill, 1440×2560 30 fps, Kokoro + faster-whisper) https://skillsllm.com/skill/roblox-reels-skill (terdaftar 17 Des 2026) ✓; three.js "blocky engine" + Kokoro/Google AI Studio (hackerlolord) https://skillsllm.com/skill/roblox-shorts-skill-suite (16 Des 2026) ✓; model video Seedance 2.5 720p (Atlas Cloud) https://www.atlascloud.ai/blog/tips/huss-huss-huss (18 Des 2026) ✓; MAGI-2 1080p (Renoise) https://renoise.ai/features/in-this-town-ai (3 Des 2026) ✓; Makeable $34 "Roblox Stories" Blender lokal https://makeable-app.com/ (10 Des 2026) ? (pemasaran).
- Waktu produksi: S2 ±5 jam/episode (2,5 jam render tanpa ditunggui) ✓ (README S2); S1/TSE 60 dtk = 5–30 menit render 1080 ✓.

## 2. Suara

- **Belum ada kreator top yang mengonfirmasi suaranya.** Tebakan umum: ElevenLabs "Adam" dipercepat di CapCut, "Hey Its Brad", atau TTS komputer gratis. — inthistown.io https://inthistown.io/in-this-town-ai-voice (±1 Des 2026) ✓; Clippie https://clippie.ai/blog/roblox-rant-voice (4/12 Des 2026: "Adam" paling sering disebut; CapCut "Liam"/"Jane"; tidak ada suara rant resmi) ✓.
- Ukuran tempo 3 video asli "In this town": **226, 240, 263 wpm**; preset "Classic" mereka 1,3× ≈ 264 wpm, "Faster" 1,4×. — inthistown.io ✓ (video yang diukur tidak disebut → ?).
- **Gerbang suara S2 (diukur pada 4 Short 16–34 jt, semua lolos):** 4,05–4,65 kata/dtk (243–279 wpm); jeda setelah titik ±0,18 dtk (0,13–0,24); ≤10% akhir kalimat berjeda >0,3 dtk; ≤3,5 jeda 0,3–0,6 dtk per menit; **rentang nada ≥12 semitone ("Adam" polos hanya 8–10 = terdengar robot)**; kata pertama ≤0,06 dtk. — S2 SKILL §3 "Viral numbers the gate holds" ✓.
- **Jangan percepat take lebih dari 1,35×** (1,6–1,9× terukur 9,3 st dan terdengar robot); lebih baik regenerasi lebih cepat. — S2 SKILL ✓.
- Resep S2 narator In-this-town: ElevenLabs premade **"Adam – Dominant, Firm" `pNInz6obpgDQGcFmaJgB`** + efek "alien": `asetrate=44100*1.1892,aresample=44100,atempo=0.8409,vibrato=f=5.5:d=0.08` (= +3 semitone, tempo tetap, getar halus). Narasi "v3": **eleven_v3, stability 0.0, similarity 0.75, style 0.35, speaker boost**, satu request per paragraf, jeda dalam dipotong ke 0,12 dtk, target 4,75 kata/dtk (faktor 0,80–1,35), loudnorm −14 LUFS. — S2 skillsdirectory + SKILL ✓.
- Rute melodi S2 yang diuji: `v2` multilingual_v2 **stability 0.30, style 0.45, speed 1.2**; `v3` dengan tag emosi per bagian; **`sts` = pemilik membaca naskah dengan energi ke HP → Speech-to-Speech ke Adam** (timing + melodi asli, paling orisinal). Riwayat: Adam v2 stability 0.45/style 0.10/speed 1.2 + atempo. — S2 SKILL ✓.
- Arahan baca S2 (dari studi Gemini atas DripDyl): ekspresif di setup, **datar di baris absurd**; angkat kata benda/angka ("FIFTY firefighters"); setup naik, payoff turun datar; koma napas sebelum angka/twist; titik + ketukan sebelum punchline datar lalu cepat lanjut; aturan/taruhan sedikit lebih lambat, aksi cepat; baris pertama paling berenergi. Tag `[excited] [deadpan] [whispers] [shouting] [sad]`. — S2 SKILL ✓ (? karena berdasar penilaian Gemini).
- khai-ta: episode memakai **Adam tempo 1,35–1,4 dengan pitch dipertahankan** (ffmpeg), timing kata ikut diskalakan; default George multilingual v2. — S4 ✓.
- PlotBlox (kanal kecil, bukan bukti viral): Kokoro `am_adam` speed 1,12, **pitch 1,35 (pemilik: jangan di atas 1,35, ×1,5 "sakit telinga")**, mode pitch halus; horor pakai edge `en-US-BrianMultilingualNeural` dengan mood per baris. — repo PlotBlox `.claude/skills/plotblox-video/SKILL.md` §5 (8–9 Des 2026) ✓.
- tryclico: preset Adam/Charlie/Jessica (komedi), Liam/Will/Bella (horor); **komedi 1,15–1,35× + naik 2–5 semitone; horor ±1,0×**; jeda dipotong <0,08 dtk; ±3,5 kata/dtk; tokoh kedua suara/pitch beda + boost 2–4 kHz agar jelas di speaker HP. — https://tryclico.com/blog/how-to-make-roblox-story-videos (12 Des 2026) ✓ / ? (blog alat).
- Clippie: mulai 1,1×, naikkan bertahap; **jangan mempercepat dua kali (di TTS dan di editor)**; pitch default dulu, geser besar = robot. — Clippie roblox-rant-voice ✓.
- Suara ElevenLabs "Little Dude II" (yang disebut Sajawal mirip tren): ID `fBD19tfE58bkETeiwUoC`, pria muda, nada tinggi energik kartun, sedikit logat Selatan, rilis Jan 2026. — https://json2video.com/ai-voices/elevenlabs/voices/fBD19tfE58bkETeiwUoC/ ✓.
- Fish Audio "roblox rant" (model `b5868a29…`): 2.586 generasi, 23 like, deskripsi bertentangan (perempuan paruh baya vs tag pria) → bukan suara pasti kreator. — https://fish.audio/es/m/b5868a2979e24e7c8e43a49af1630077 ✓.

## 3. Caption

- Ukuran S1 (20 video top): **1 kata, huruf kecil sesuai ucapan, Open Sans ExtraBold** (alternatif Nunito Black / Montserrat ExtraBold), **isi putih #FFFFFF tanpa warna kata kunci**, outline 6–8 px pada lebar 1080, bayangan gelap lembut 6–10 px ke bawah, tinggi ascender→baseline 3,5% tinggi frame, **x-height 2,6%**, baseline 69,5%, **tengah 68% dari atas**, **tanpa animasi**, 3,5–4,3 kata/dtk. — S1 json `captions` ✓ / ? (video tak dinamai). Versi snx-style SKILL: DM Sans SemiBold, ±69%.
- S2: 1–2 kata per caption, tengah ±65–68% tinggi, margin samping 12%, maks 2 baris; gaya putih Poppins "dipensiunkan"; referensi viral: 1–3 kata kuning/putih dengan outline hitam tebal. — S2 skillsdirectory ✓.
- TSE/PlotBlox: 1 kata, huruf kecil, **Fredoka Bold** putih, outline hitam tebal, bayangan lembut, pop-in, cap height 34/540 lebar, baseline 61%; kata `--hi` besar kuning. — PlotBlox bounce/STORY_PIPELINE.md + snx/GUIDE.md ✓ (sudah sebagian di repo `riset/TOOLS_AND_PIPELINES.md`).
- tryclico: pop satu kata, Fredoka Bold, kuning untuk kata punch, sepertiga bawah. Clippie: 1–3 kata, tengah atau sepertiga bawah, warna/ukuran berubah di "except me". Atlas: huruf bulat tebal besar di tengah. — tryclico ✓, https://clippie.ai/blog/how-to-make-in-this-town-video-ai (2/11 Des 2026) ✓, Atlas ✓.
- Alat CapCut/Submagic: tidak ada sumber yang menyebut kreator top memakai Submagic; CapCut disebut untuk caption otomatis di kanal Roblox gameplay (Bolt) — https://lilys.ai/en/notes/ai-monetization-20251028/hidden-ai-youtube-channel-made-100k ? (tanpa tanggal video).

## 4. Editing, kamera, suara efek, musik

- **Shot median 1,4 dtk** (p10 0,65 · p25 0,97 · p75 1,88 · p90 2,4), **±40 cut/menit**, cut di kata narasi, hard cut; dua video referensi lebih cepat (median 0,8–0,88 dtk, 11–12 cut/10 dtk). — S1 json `edit`/`per_video` ✓.
- **Hook frame 0: sudah di tengah whip, roll −14…−32°, kabur, mapan dalam 3–5 frame**; caption muncul di frame 0; **hard cut pertama di 1,5–2,0 dtk**. — S1 json `hook` ✓.
- Kamera: **0% shot diam**; 80% push-in, 12% pull-out; push median **+16,6%/shot** (p25 10,6 · p75 24,9), **12,7%/dtk**; **interpolasi LINEAR tanpa easing** (kecuali crash push yang mulai cepat lalu mapan); crash push 11% dari push (+40% s.d. +290%) di wajah kaget/prop kunci, sering bersama ganti wajah; roll ≥2° di 37% shot, median 4,6°, 3,3°/dtk, arah acak; tilt 36% (64% ke atas); pan 29%; **whip 8,6%**; shake hanya benturan/aksi/klimaks (±15–25% shot, ±0,5% lebar, 0,2–0,5 dtk); handheld 0,2–0,3° di shot tenang. Rumus dolly: `jarak_akhir = jarak_awal / (1 + push)` (contoh 3 m → 2,57 m dalam 1,4 dtk), FOV ikut menyempit 2–4°. — S1 json `camera` + snx-style-camera-movement SKILL ✓.
- Ukuran shot: MS 25%, WS 15%, CU 10%, insert 10%, FS 9%, MCU 8%, ECU 3%, EWS 2%. Sudut: mata 58%, low 17%, high 11%. Tinggi kamera: mata 36%, pinggang 19%, dada 16%, tinggi 12%. Lensa normal 77%, wide 21%; **FOV vertikal default 70°, wide 80–90°, close-up wajah 45–55°**; **DOF tidak ada di 82% shot, ringan 15%**. Pejalan kaki: kamera di depan setinggi lutut/pinggang, mundur ±70% kecepatan pejalan. — S1 ✓.
- Transisi: hard cut; **flash putih (ramp 2–3 frame, tahan 0,2 dtk) untuk belokan besar, tidak pernah fade hitam**; wipe di dalam dunia (pintu, tubuh lewat lensa) menyembunyikan cut. Larangan: shot diam, ease Bezier, DOF kuat, slow-mo/speed ramp/freeze, dissolve, caption berwarna/multi-kata, emoji, overlay UI. — S1 ✓.
- Gerak tokoh (60 fps): jalan anak 21–25 frame/langkah, dewasa 25–29, jog 17–19 (versi json: jalan 16–18, lari 7–12); 38% waktu jalan/lari terus, 44% ledakan gerak, 18% diam; jangan percepat klip 2–4×; kerumunan ±48 pejalan, 60% anak, 70% membawa barang. — S1 ✓.
- Gaya Potemer (pegas): pose-ke-pose sangat cepat (1,5–3 frame @30 fps), lewat 7–20%, ayun balik sekali, diam 3–6 frame lalu tahan sampai pose berikut ±9–10 frame; urutan wajah → badan → kepala → lengan, masing-masing ±1 frame; ganti wajah 1 frame sebelum badan bereaksi; kelas pegas std 6 Hz ζ0,45 (15% overshoot), pop 3,2 Hz ζ0,55, heavy 2,2 Hz ζ1,28, light 6,5 Hz ζ0,7; kamera mulai bergerak penuh lalu ease-out eksponensial 0,85/frame, beat punch +8–15% dalam 6–10 frame tanpa kembali; shot 0,5–1,8 dtk (median 1,1). — S3 bounce/STYLE.md ✓ (berlaku untuk gaya Potemer, bukan pasti untuk kanal narator).
- SFX: whoosh/pop di **setiap cut dan ganti wajah**, hit di setiap benturan; 15–20 isyarat meme per episode (maks 8 dengan jeda 0,24 dtk), ±30 SFX cerita (ding tiap "charge", power-down tiap "mati"); SFX dari ElevenLabs/disintesis, **klip meme bajakan dilarang**. — S2 ✓. Whoosh di swoop/pan, pop/ding di label harga/peringatan, thud bass di kaget/reveal, record scratch/musik putus sebelum punchline, hindari sirene keras (pecah di HP). — tryclico ✓.
- Mix: **bed ±7 dB di bawah suara, dip 8 dB di bawah tiap hit, true peak ≤ −1,5 dB, −14 LUFS** (S2 ✓); musik −22…−18 dB di bawah suara + auto-duck, hening 0,5–1 dtk sebelum baris akhir horor (tryclico ✓); bed 21 dB di bawah + duck, tanpa ambience (TSE ✓, sudah di repo); gain musik 0,26–0,30 (khai-ta ✓).
- Musik: **"Numbers" — TEMPOREX** adalah bed bawaan di S2, khai-ta, roblox-reels-skill (`numbers-bgm.mp3`) dan disebut tryclico; S2 melarang lagu CC BY-NC dan Kevin MacLeod; tryclico juga menyebut Toby Fox "Fallen Down", Øneheart & reidenshi "Snowfall", The Caretaker, "Huss Huss Huss Funk". Di YouTube tanam lagu aman hak cipta; lagu tren ditambahkan di TikTok/Reels. — S2 ✓, S4 ✓, skillsllm ✓, tryclico ✓.
- **Aturan YouTube: Short > 1 menit dengan klaim hak cipta aktif apa pun diblokir global (tidak bisa diputar, direkomendasikan, dimonetisasi)**; lagu Shorts Audio Library biasanya maks 90 dtk di Short 3 menit (sebagian 60/30 dtk); musik YouTube Audio Library bebas klaim. — https://support.google.com/youtube/answer/15424877?hl=en (berlaku sejak 15 Okt 2024) ✓.

## 5. Naskah

- Hasil ukur S2 pada **6 transkrip viral (16–34 jt)**: **549–708 kata**; pemicu **"Then one night / Last Friday at sunset" 6/6**; mekanik **"You see," / "The rule is simple." 5/6**; **"Me? I'm 12, and …" / "My name is X, and …" 4/6**; **ada jam/tenggat 6/6**; kalimat mengalir seperti bercerita ke teman, digabung and/so/but **3,9–6,7 per 100 kata**; fragmen 1–3 kata hanya **9–11%** (DripDyl; naskah AI mereka 30–49%). — S2 SKILL §3 ✓ / ? (video tak dinamai).
- Urutan S2: aturan → "You see," mekanik + kata bunyi → 4–6 contoh dunia bernama/berangka sebagai reaksi berantai kecil → **"Me?" + bukti** → orang saya dengan detail tertanam → pemicu → rantai cepat + jam → narator memakai celah aturan → detail tanam terbayar → **baris akhir sinis 3–12 kata, hard cut**. — S2 ✓.
- Hook S2: seluruh janji dalam satu napas, **kata twist mendarat ≤2,5 dtk**, SFX tajam ≤0,5 dtk, suara mulai penuh tanpa hening, 2–3 cut atau satu gerak kamera besar sebelum 3 dtk, taruhan terbaca tanpa suara; frame 0 = gerak atau gambar teraneh (gambar klimaks). — S2 ✓.
- Penutup In-this-town: **tanpa like/share/follow dan tanpa "Comment X or Y"**; akhiri di baris cerita (callback 3–8 kata, kalimat kebenaran, twist pembalikan aturan, cliffhanger). Kanal "Blox City" yang alur bersambung tetap memakai CTA + pertanyaan satu kata dua pilihan ("Comment TRUST or BLOCK"). — S2 ✓.
- Durasi S2: In-this-town penuh 100–165 dtk (450–720 kata), lite 60–78 dtk (250–340 kata); aturan cerita murni 37–57 dtk vs cerita alur/game 135–180 dtk. — S2 ✓.
- Tren 2,5–3 menit untuk "In This Town" (watch time); struktur: aturan → hidup di bawah aturan → tokoh unik → konflik → resolusi/cliffhanger; aturan sederhana yang memancing "lalu bagaimana?". — SimplyAzan ✓.
- Format meme pendek 15–30 dtk: aturan 2–3 dtk → 3 contoh 6–12 dtk → pengecualian 3–5 dtk → baris datar 2–4 dtk; cut tiap contoh 2–3 dtk; hard cut di "except me"; akhiri di wajah, bukan fade. — Oakgen https://oakgen.ai/blog/in-this-town-roblox-meme-ai-video (28 Nov 2026) ✓; Clippie (6 baris, 57 kata) ✓.
- Prompt/template terbit: SimplyAzan "free prompt, ganti satu baris" (videohighlight) ? (isi prompt tidak terbaca); Finn (@finnardley) "claude code is animating roblox stories… prompt away for free" https://x.com/finnardley/status/2116504270199554078 ? (X menolak diambil, hanya judul dari hasil pencarian).

## 6. Upload dan kemasan

- Judul S2: **2–4 kata + tepat 1 emoji yang menamai benda aturan, ≤32 karakter, Title Case**, tanpa tagar, tanpa "In this town", "PART 2", "ROBLOX STORY". Ukur 19 Nov 2026: kanal yang sedang naik **13–18 karakter, 98–100% satu emoji, 0% tagar**. — S2 SKILL ✓.
- Aturan belajar S2: ambil angka **hanya dari outlier** (views ≥10× subscriber atau ≥5× median kanal); dari 10 tautan yang dikirim, hanya 1 pemenang (8,5 jt). — S2 SKILL ✓.
- Panjang Short (Virlo, 10.827 Short 13–31 Okt 2026): 90 dtk–3 mnt rasio 1,04× (median 3.722 views, tertinggi mentah), 60–90 dtk terlemah 0,95×; untuk kanal 100 rb–1 jt subs, 2–3 menit = 2,01× (n=124). — https://virlo.ai/data/how-long-should-a-youtube-short-be (20 Nov 2026) ✓ / ? (sampel bias, korelasi).
- Short ≥60 dtk butuh retensi ±80–90% untuk kuat (aturan praktis, tanpa data). — https://www.toptal.com/creator/post/youtube-shorts-length ?.
- Pertumbuhan: Part 2 sekuel; jahit 5–8 Short jadi kompilasi 5–10 menit; terjemahkan ke Spanyol, Portugis, **Indonesia**, Vietnam. — tryclico ✓ (klaim blog).
- Unggah native per platform tanpa watermark aplikasi lain; aturan baru tiap video; label AI di TikTok. — Clippie ✓ (sudah di repo §8.1).
- Paket upload kanal kecil PlotBlox: 3 opsi judul ("Everyone In This Town Is <X>… Except Me 😳"), deskripsi + 7 tagar, **komentar tersemat** "Be honest… what did you think it was at first? 😭👇", thumbnail = frame wajah kaget yang tidak membocorkan reveal, end card 2 dtk LIKE & SUBSCRIBE. — PlotBlox SKILL §6 ✓ (kanal kecil; S2 justru melarang CTA di In-this-town).
- Frekuensi kreator top: tidak ada sumber web baru selain data vidIQ yang sudah di repo (Gneef ±2,7/hari).

---

## Baru dibanding repo (belum ada di PLAYBOOK §8–15 / STYLE_GUIDE / QUALITY_SETTINGS / batch 6–9)

1. **Tabel angka kamera dari 20 Short top (S1):** 80% push-in LINEAR, +16,6%/shot (12,7%/dtk), roll 37% (median 4,6°, 3,3°/dtk), tilt 36% (64% naik), whip 8,6%, crash push 11% (+40…+290%), 0% shot diam, rumus dolly `d/(1+push)`, FOV default 70° (wide 80–90°, wajah 45–55°). Repo baru punya "push-in 2–5%/dtk", "5–15% jarak/dtk", "orbit/follow/crane/quick zoom".
2. **Hook frame 0 = tengah whip dengan roll −14…−32°**, caption di frame 0, cut pertama 1,5–2,0 dtk.
3. **Shot median 1,4 dtk / 40 cut per menit** dengan distribusi lengkap (p10–p90) + **flash putih untuk belokan besar, tidak pernah fade hitam**.
4. **Target grade terukur:** siang (66% layar) luma 0,42, kontras 0,225, saturasi 0,54, black 0,038, white 0,855, highlight hangat +0,163; malam (34%) luma 0,19, kontras 0,156, saturasi 0,69, hue 234°, white 0,62; vignette 0,91. AgX MHC/Punchy, fog-glow 0,85.
5. **Render Cycles 16 sampel + denoise albedo/normal + bounces 6/3/2 + vector blur compositor** sebagai profil final yang terbukti cepat.
6. **Caption terukur: putih polos tanpa kata kunci berwarna, huruf kecil, x-height 2,6%, tengah 68%, tanpa animasi** (Open Sans ExtraBold). Repo default: Montserrat 900 120 px kuning #FFD400 di 66%.
7. **Gerbang suara S2:** rentang nada ≥12 semitone, jeda setelah titik ±0,18 dtk, kata pertama ≤0,06 dtk, ≤10% akhir kalimat >0,3 dtk; **tempo maksimal 1,35×**; efek "alien" (+3 st + vibrato 5,5 Hz d 0,08); eleven_v3 stability 0.0/sim 0.75/style 0.35; rute **Speech-to-Speech dari bacaan sendiri** sebagai suara paling orisinal (cocok dengan §12.1 "suara sendiri").
8. **Statistik naskah 6 viral:** pemicu "Then one night" 6/6, jam/tenggat 6/6, "Me?"/"My name is" 4/6, kata sambung and/so/but 3,9–6,7 per 100 kata, fragmen 1–3 kata ≤11%.
9. **Tanpa CTA sama sekali di format In-this-town** (S2), berbeda dari §8.8 butir 6 (CTA bertema).
10. **Judul ≤32 karakter, ideal 13–18, 0 tagar.**
11. **Aturan YouTube: Short >1 menit dengan klaim apa pun diblokir global** → Format G (2:15–2:58) tidak boleh memuat musik/meme yang bisa diklaim; repo baru bilang "jangan tanam lagu populer" (§12.5).
12. **Aset gratis konkret:** SoftGB Starter Rigs + Roblox HD Faces, Quaternius UAL1+2, KayKit, ambientCG, Poly Haven (nama HDRI), Mixamo; ganti wajah 1–2 shot sekali di kata kunci tanpa lip-sync.
13. **Ritme jalan per frame @60 fps** dan komposisi kerumunan (±48 pejalan, 60% anak).
14. **Tabel pegas Potemer** (std/pop/heavy/light) dan "ganti wajah 1 frame sebelum badan bereaksi".
15. **Musik "Numbers" TEMPOREX = bed de facto** di banyak alur + daftar trek lain; larangan CC BY-NC/Kevin MacLeod (S2).
16. **Mix S2:** bed 7 dB di bawah suara, dip 8 dB tiap hit, TP ≤ −1,5 dB.
17. **Matahari dari belakang kamera** (wajah selalu kena cahaya utama) sebagai aturan eksplisit.
18. Ukuran wpm 3 video asli 226/240/263 (inthistown.io) dan suara Little Dude II ID `fBD19tfE58bkETeiwUoC`.

## Konflik dan klaim pemasaran

- **Warna caption:** S1 (20 video top) = putih polos, larang caption berwarna; S2 referensi viral = kuning/putih; tryclico/TSE = kata punch kuning; repo default kuning #FFD400. → Perlu A/B sendiri; default repo bertentangan dengan pengukuran S1.
- **Posisi/ukuran caption:** S1 tengah 68% (x-height 2,6%); repo STYLE_GUIDE §16 (Gneef/Rilo diamati) 55–60% dan ±3%; repo default 66% 120 px; TSE baseline 61%; tryclico sepertiga bawah.
- **Easing kamera:** S1 LINEAR tanpa easing; S3 Potemer ease-out eksponensial 0,85/frame; repo QUALITY "kamera menyusul target lewat pegas 1,5–2,5 Hz". Mungkin beda gaya kanal (narator vs Potemer).
- **Push-in pelan:** S1 = 80% shot push-in dan itu default; C27 (di repo) "versi pertama hanya zoom-in pelan → terasa mati". Rekonsiliasi: push-in linear + roll/tilt + cut tiap 1,4 dtk, bukan push lambat panjang.
- **DOF:** S1 tidak ada DOF di 82% shot, larang DOF kuat; S2 memakai DOF f/2–3,5; repo QUALITY `hangat`/`malam` memakai DOF dan §16 (Old Souls) mengamati DOF di momen penting.
- **FOV:** S1 70° vertikal default; repo CAMERA normal 55°, close-up 38°.
- **Rig:** S1 "R6 only, never R15"; khai-ta memakai Blocky R15.
- **Resolusi:** S1 menyuruh 1080p saja padahal semua video referensinya 4K60; S2 1080; PlotBlox unggah 720p. Repo tetap 4K60 (aturan pemilik + data 4K60 di repo).
- **Jarak musik:** S2 7 dB, STYLE_GUIDE §12.3 ±12 dB, tryclico 18–22 dB, QUALITY/TSE 21 dB.
- **CTA akhir:** S2 tanpa CTA untuk In-this-town; repo §8.8 butir 6 punya CTA bertema; PlotBlox pakai end card LIKE & SUBSCRIBE.
- **Tempo:** S2 4,05–4,65 kata/dtk; tryclico ±3,5 kata/dtk; S1 4,0; inthistown.io 226–263 wpm; repo punya empat gaya tempo (175–295 wpm). Angka tryclico lebih lambat dari semua pengukuran lain.
- **Batas musik Shorts:** Google Help "biasanya sampai 90 dtk" vs Toptal "60 dtk" → pakai Google Help.
- **Identitas suara:** tidak ada konfirmasi kreator; "Adam" hanya tebakan berulang di blog alat.
- **Klaim pemasaran (jangan dipakai sebagai aturan):** Clippie "5 miliar views/1,2 jt kreator"; tryclico "65–70% swipe dalam 3 dtk", "klon macet di 200 views", "render 3× lebih cepat"; Makeable "pull millions of views", pendapatan $30–100/jt, "117 creators"; Renoise "300 rb kreator", perbandingan kredit; Oakgen "ratusan klip"; Atlas "CapCut tidak punya template In This Town (cek 87 TikTok)"; GhostShorts "rant dalam satu menit"; Virlo (data otomatis, bias sampel).
- **Tidak terverifikasi:** identitas 20 video S1 dan 6 transkrip S2 (disamarkan); kanal "Snx" tidak bisa diidentifikasi lewat pencarian; isi prompt SimplyAzan dan Finn (X diblokir robots); penghasilan kanal.

Catatan teknis: halaman GitHub PlotBlox dua kali kena batas fetch layanan WebFetch; isinya dibaca lewat raw.githubusercontent.com (README, snx/GUIDE.md, snx-style SKILL, camera SKILL, bugs-check SKILL, style_measurements.json, bounce/STYLE.md, STORY_PIPELINE.md, plotblox-video SKILL). API GitHub untuk daftar file dan commit tidak bisa diakses di sesi ini.
