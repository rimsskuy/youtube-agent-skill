# Riset batch 3 (19 Des 2026): 14 Reels Instagram kiriman pemilik, CR1–CR13

Penomoran **CR** = "Claude/creator Reels" (tidak bentrok dengan C, CT, CI). Pemilik mengirim 14 link; satu link (DhH7elVoSVb) muncul dua kali, jadi **13 Reel unik**. Tema Reel ini bukan cerita "In this world" melainkan **cara membuat** video animasi dengan AI (Claude, Codex, Blender, Three.js), cara menulis naskah, skill, repo, dan alat. Semua yang baru ditanam di dokumen ini lalu ke `PLAYBOOK.md` §9, `STYLE_GUIDE.md` §10, `QUALITY_SETTINGS.md`, `directed.js`, dan `skills/yt-roblox-story/SKILL.md`.

## Cara ambil data (dan batasnya, jujur)

- Dibuka di Chrome pemilik (sudah masuk Instagram). Angka dan caption dari API web Instagram per Reel (putar, suka, komentar, durasi, tanggal, jenis audio).
- **Gambar:** setiap Reel dibuat lembar frame (14 frame per lembar, 1,4–5 dtk sekali), lalu **teks yang ditempel di video dibaca per 0,45 dtk** (pita caption dipotong dan disusun 6–8 kolom). Transkrip per Reel ada di `transkrip/CR*.txt`.
- **Suara:** audio tidak bisa diambil (pengecekan keamanan menolak unduh audio dari halaman Instagram). Jadi:
  - 10 Reel yang narasinya ditempel di layar (CR2, CR4, CR5, CR7, CR9, CR10, CR11, CR12, CR13, dan teks CR3/CR1 yang berupa panel) **isi ucapannya tertangkap**, kecuali kata yang hidup < 0,45 dtk di antara dua sampel (ditandai `[ ]`).
  - **Intonasi, warna suara, dan efek suara belum didengar langsung.** Yang tertangkap dari layar: kata yang ditekan (diberi warna/kotak), tempo pergantian kata, dan jeda (frame tanpa teks).
  - CR1, CR3, CR6, CR8: tanpa narasi tertempel (teks grafis + musik; CR6 musik berlisensi "STRUCT").

## Tabel angka

| No | Akun | Kode | Putar | Suka | Komen | Durasi | Tanggal | Isi |
|---|---|---|---|---|---|---|---|---|
| CR1 | dodoships.ai | DhHIQLtBZ62 | 112.447 | 3.167 | 2.150 | 28 dtk | 19 Des | Garasi Blender dari skrip Claude, 6 lapis |
| CR2 | science_in_8bit | DhIRiXPBwws | 11.915 | 147 | 45 | 40 dtk | 19 Des | "Animasi AI kelihatan murah": timing, cahaya, suara |
| CR3 | thinxai.channel | DgsOaHcAY1w | 47.296 | 930 | 8 | 38 dtk | 8 Des | Prompted vs directed: 6 baris berangka |
| CR4 | addictive.storytelling | Dg-T_nhon82 | 117.710 | 1.683 | 42 | 128 dtk | 15 Des | 4 langkah naskah (dopamine loop) |
| CR5 | lucasmill.dev | DhGbeCZPM-c | 26.027 | 701 | 312 | 82 dtk | 18 Des | Aset Roblox bukan "AI slop": skill lembar karakter, catatan .md, rig Blender |
| CR6 | aisenseii | DgopyGKv52Y | 156.843 | 3.317 | 734 | 23 dtk | 7 Des | 10 gaya animasi Claude (naga sama) |
| CR7 | getkeyframes | DhGrNj4OW_3 | 13.154 | 177 | 19 | 30 dtk | 18 Des | Produk berbayar "Keyframes" / Full Visual |
| CR8 | aishift.id | DhAKyl-AB9I | 90.903 | 3.243 | 89 | 20 dtk | 16 Des | Codex + Three.js: R34 blockout → HD, render 10 menit tanpa GPU |
| CR9 | aishift.id | Dg46nCFyD29 | 37.273 | 1.688 | 15 | 59 dtk | 13 Des | Sculta vs Blender |
| CR10 | ridho.kreator | DhH7elVoSVb | 14.429 | 441 | 158 | 71 dtk | 19 Des | 5 skill Claude |
| CR11 | superclaudee | DhFHYP-MJhr | 4.522 | 132 | 31 | 74 dtk | 18 Des | 10 repo game gratis (gaya visual blok Roblox) |
| CR12 | reelsuniai | DhH1HvryAP9 | 80.559 | 3 | 291 | 20 dtk | 19 Des | Wan 2.2 + Claude sebagai sutradara |
| CR13 | aishift.id | DhCXoPiAVOz | 22.108 | 697 | 17 | 76 dtk | 17 Des | Qwen4 vs Claude Haiku (studio 3D realistis) |

Pola distribusi: **komentar kata kunci untuk DM** ("Comment GARAGE/SLEIGH/ANIMATION/prompt/GAME/WAN/Claude AI") di 9 dari 13 Reel; CR1 punya 2.150 komentar dari 112 rb putar (1,9%) dan CR12 291 komentar dari 3 suka. Untuk channel kita: CTA komentar kata kunci boleh dipakai di Instagram (bukan untuk minta like).

---

## CR1 — dodoships.ai: garasi yang "membangun diri" dalam 6 langkah (112 rb, 28 dtk)

Caption: "No AI video: every frame is a 3D render from a Blender script Claude wrote." Isi layar (bilah progres 6 segmen di atas, label "Claude + Blender"):

| Dtk | Layar |
|---|---|
| 0–6 | Hook **FROM THIS / TO THIS**: layar dibelah, kiri blockout kotak warna polos, kanan render jadi (Porsche merah di garasi gelap, lampu gantung). |
| 6–10 | **1 · boxes — sizes first**: semua benda kotak warna, ukuran dulu. |
| 10–14 | **2 · shapes — bench, shelves, the car**: semua abu-abu tanah liat (clay), bentuk sungguhan. |
| 14–16 | **3 · materials — concrete, steel, rubber**: beton retak, logam, karet. |
| 16–22 | **4 · clutter — what makes it a garage**: rak penuh alat, ban, dongkrak, selang oranye, noda oli, kaleng. |
| 22–24 | **5 · light — one lamp**: satu lampu hangat, sisanya gelap, pool cahaya di lantai. |
| 24–26 | **6 · camera — a slow push in**. |
| 26–28 | "Which step changed it the most?" + daftar 6 langkah + COMMENT GARAGE. |

Pelajaran:
1. **Realisme datang dari lapisan, bukan dari prompt.** Urutan wajib untuk setiap set kita: ukuran → bentuk → bahan → barang berserakan → satu lampu → kamera pelan.
2. **Clutter** (barang kecil yang membuat tempat terasa dipakai) adalah lapisan yang paling mengubah kesan "murah" ke "nyata".
3. **Satu lampu praktis** (lampu yang terlihat di adegan) + kegelapan di sekitarnya, bukan cahaya rata.
4. Format "FROM THIS / TO THIS" + pertanyaan "langkah mana yang paling mengubah?" memancing komentar.

## CR2 — science_in_8bit: "Your AI animations look cheap." (12 rb, 40 dtk)

Transkrip lengkap: `transkrip/CR2-science_in_8bit.txt`. Inti:
- "It's not a longer prompt. It's the hundred choices no prompt makes. So the AI plays it safe." Prompt yang ditunjukkan: *"a reindeer in the snow, cinematic, 4k, ultra detailed"* → hasilnya rusa stok kaku yang sama "every time".
- **Timing:** "Before a reindeer leaps, it crouches. When it lands, the bells keep swinging. Skip it, and it's a robot." (antisipasi + follow-through; label FOLLOW-THROUGH di layar)
- **Light:** "One warm glow, the rest in shadow, so you know where to look." (bulan besar sebagai rim light hangat, latar biru gelap)
- **Sound:** "A hit on every hoof. And a beat of silence before the jump." (gelombang suara ditampilkan: diam lalu ledakan)
- Ringkasan grafis: **1 · TIMING 2 · LIGHT 3 · SOUND**. Klaim 61,4 jt view, "every frame drawn by code · no AI video model".

## CR3 — thinxai.channel: "Don't describe it. Direct it." (47 rb, 38 dtk)

Diorama desa low-poly di pulau melayang; raksasa batu mendarat di alun-alun. Toggle PROMPTED / DIRECTED, panel kode di bawah, ditayangkan SLOW-MO lalu "Full speed."
- PROMPT: "Make a stone giant land in a village square." → "Your Claude animations have no weight… and it's not Claude's fault."
- DIRECTED PROMPT: "Same request, plus 6 lines. Every line has a number."
  1. **Shadow:** "His shadow grows 10 frames before he lands."
  2. **Fall:** "Fall on one gravity: slow at the top, fastest at impact."
  3. **Impact:** "Squash 15%, freeze 7 frames. Shake 20 px on the hit frame."
  4. "A dust ring rolls out. Cracks race from his feet."
  5. **Ripple:** "Everything hops: closest first, farther ones smaller."
  6. **Recover:** "Hold the crouch 1 second. Then rise slowly."
- Pelajaran: setiap arahan gerak **harus berangka** (frame, persen, piksel, detik). Sudah dibuat jadi modul teruji `directed.js` (lihat bagian Uji).

## CR4 — addictive.storytelling: 4 langkah naskah (118 rb, 128 dtk)

Transkrip lengkap: `transkrip/CR4-addictive-storytelling.txt`. Visual: jalan berbentuk angka 8 (infinity loop) dengan titik 1–4, bilah progres bab di bawah (STAKES / BIG Q / HOOKED / STEP 4 / THE CARD), caption pil hitam 2–3 kata.
- Dasar: studi di *Science* (Fiorillo, Tobler & Schultz, 2003): neuron dopamin monyet paling aktif saat hadiahnya **tidak pasti** (50/50). Analogi blackjack: "kartu berikutnya apa?"
1. **Stakes** = tiga hal: tokoh yang bisa didukung, sesuatu yang dipertaruhkan, **urgensi**. Contoh: "I'll have to sell my house if I can't finish a project in two weeks." Taruhan tidak harus hidup-mati, cukup relevan bagi penonton.
2. **Big question**: "Seventeen days ago I started a new account. My goal was ten thousand followers." → pertanyaan pertama di kepala: "Did I hit ten thousand?"
3. **Head fake**: bangun harapan A lewat stakes + pertanyaan, lalu belokkan ke B. "The art of contrast." Seperti novel misteri: "Then one detail changed everything."
4. **Re-hook**: begitu satu pertanyaan dijawab, buka yang berikutnya secepat kasino membagi kartu. "Good stories have one loop… great stories have cascading loops."
- Prompt siap pakai (dari caption, dipakai di skill kita):
  > Rewrite my script in four steps. 1. Give me someone to root for, what they could lose and how much time they have. 2. Make me wonder what happens next. 3. Find a real detail that changes what I expect. 4. As soon as you answer one question, open the next one. Keep the facts. If anything's missing, ask me for it.
- Uji: "Read the first two lines out loud. What question would you want answered?"

## CR5 — lucasmill.dev: aset Roblox tanpa "AI slop" (26 rb, 82 dtk)

Transkrip: `transkrip/CR5-lucasmill-roblox-asset.txt`. Alur yang ditunjukkan:
1. **Skill khusus** `/ccs` "Creature Character Sheet": agen harus paham **warna** (6 swatch palet), **geometri** (body views FRONT/LEFT), dan **exploded view** (bagian tubuh dipisah). "That's it."
2. Claude membuat model asli; Codex mengecat tekstur (klaim: lebih efisien, hasil lebih baik). Ia kini memakai "Astra 6.3" (nama model, tidak diverifikasi).
3. **Kunci terpenting:** "ask your AI to keep notes of this entire process… in a .md file so that it records the mistakes it makes and the things I liked for future iterations." Contoh `Gorecrest.md`: `# Model notes` / **Fix:** Mask covers nostrils / **Keep:** Cracks in the skull.
4. **Self-score, loop a few times** sampai membaik.
5. **Rig di headless Blender** → klip Idle / Walk / Attack / Hop / Roar / Death ("self-learning loop").
6. **HTML viewer 360°** (`Geode Pets.html`): semua animasi + perbandingan Original/Painted di satu layar.
7. Tambah **VFX dan lighting** lalu masuk game.
- Diterapkan ke kita: catatan model per tokoh (`mc-arka/NOTES.md` pola Fix/Keep), lembar karakter wajib sebelum model tokoh baru, viewer HTML untuk QC pose/ekspresi.

## CR6 — aisenseii: 10 gaya animasi Claude (157 rb, 23 dtk)

Naga yang sama dirender dalam 10 gaya, label "10 Claude Animation styles": 1 Cinematic Realism, 2 Stained Glass, 3 Illuminated Manuscript, 4 Celtic Knotwork, 5 Tarot Card, 6 Chinese Ink, 7 Shadow Theatre, 8 Low-Poly, 9 Medieval Tapestry, 10 Storybook Watercolour. Prompt hanya lewat DM (tidak didapat). Pelajaran: subjek dan gerak tetap, **gaya** diganti lewat bahan/cahaya/post-process; untuk kita ini bahan "episode spesial" (mis. kilas balik bergaya Shadow Theatre atau Chinese Ink) tanpa membuat ulang animasi.

## CR7 — getkeyframes: "Keyframes" (13 rb, 30 dtk)

Transkrip: `transkrip/CR7-getkeyframes.txt`. Perbandingan Claude polos (diagram datar) vs "with Keyframes" (makro 3D fotoreal: korek piezo, pegas, kristal) + timeline dengan gelombang suara narasi. Klaim 3 video pertama 24,9 jt view. Produk **berbayar sekali beli**, perintah `/full-visual` (1 kalimat/link/transkrip → reel bersuara + `caption.txt`, `cover.jpg`, riset 1 link per fakta). **Tidak dibeli** (butuh uang dan persetujuan pemilik); tidak ada halaman resmi selain situs penjual yang bisa diverifikasi dari sini. Yang kita ambil: (a) setiap fakta dalam naskah punya 1 sumber, (b) paket keluaran per video = video + caption.txt + cover.jpg (sudah sejalan dengan SKILL langkah 8).

## CR8 — aishift.id: Codex + Three.js, R34 blockout → HD (91 rb, 20 dtk)

Mobil low-poly pastel di hutan kotak → versi HD: aspal basah memantul, kabut, pohon lebat, lampu depan bersinar, kamera kejar rendah. Angka mereka (laptop i5-1135G7, Iris Xe, 16 GB, 600 frame 1080p): **Three.js ±10 menit**, Blender EEVEE ±15 jam, Cycles ±5,5 hari. "Zero footage. Semua scene ditulis pakai kode."
- Ini **membenarkan jalur kita** (Three.js untuk render final). Bahan realisme yang terlihat: lantai basah reflektif, kabut eksponensial, bloom pada lampu, motion blur, kamera rendah, latar padat.

## CR9 — aishift.id: Sculta vs Blender (37 rb, 59 dtk)

Transkrip: `transkrip/CR9-aishift-sculta.txt`. Sculta = mesin pemodelan 3D untuk agen AI ("AI tinggal nulis resep pendek: kotak, bulatin sudut, lubangin tiga, pasang kipas"). Klaim tim Sculta: lebih jarang gagal (95% vs 79%), token 3× lebih hemat, 148 baris Blender vs 41 baris Sculta. Penutup jujur mereka: "Yang bikin kartunya kelihatan mahal tadi, tetap Blender."
- Cek sumber resmi/ulasan (andrew.ooo, Des 2026): Rust, headless, lisensi GPL-3.0, ekspor GLB/STEP/3MF/STL/OBJ/SVG/PNG, `npx -y sculta-3d eval --strict --out x.glb --render x.png`, server MCP `sculta-mcp`. **Batas:** mesh poligon (bukan CAD sejati), tanpa animasi/rig/shader node; uji agen dingin memakai ~2,2× token dibanding bpy; proyek baru (2 Des 2026).
- Keputusan untuk kita: **Blender tetap** untuk tokoh dan set (butuh bahan, rig, GLB animasi). **Sculta dipakai untuk prop keras** (peti, lampu, mesin, perabot) lalu GLB-nya ditata di Blender/Three.js.
- **Uji 20 Des 2026 (dipasang di workspace cloud atas izin pemilik, `npm i sculta-3d`, versi 0.4.7 WASM):** `uji-cr/sculta-peti-lampu.sculta` (peti harta + lampu meja, 9 bagian) → `npx sculta-3d eval --scene --critique --out props.glb --render props.png --view iso props.sculta` selesai **0,46 dtk**, semua bagian WT=ok (kedap), GLB 27 KB dengan bahan logam/kayu/emisif. GLB diimpor ke Blender 5.3.1 dan dirender dengan satu lampu hangat (`uji-cr/sculta-render-blender.py`, hasil `uji-cr/sculta-preview-vs-blender.jpg`).
- Jebakan yang ditemukan saat uji: (1) primitif berpusat di titik asal, jadi pakai `z0=` (alas) supaya benda berdiri di lantai, bukan `move` tebakan; (2) tanpa `--scene` hanya bagian terakhir yang diekspor; (3) `--critique` memberi peringatan `PART_INTERSECTION` untuk bagian yang saling tembus (pita besi pada peti): aman untuk render, tapi gabungkan dengan `union` kalau mau satu mesh; (4) Sculta Z-up, glTF jadi Y-up otomatis, impor Blender benar tanpa rotasi manual; (5) preview Sculta datar (tanpa bayangan) hanya untuk cek bentuk, tampilan akhir tetap dari Blender/Three.js.

## CR10 — ridho.kreator: 5 skill Claude (14 rb, 71 dtk)

Transkrip: `transkrip/CR10-ridho-5-skill.txt`. Angka install dari layar:
5. **Frontend Design** (1,2 jt): website yang tidak kelihatan buatan AI.
4. **Grill Me** (1,7 jt): Claude bertanya sampai "nggak ada celah yang tersisa" sebelum membuat apa pun.
3. **HyperFrames** (1,9 jt, "lagi viral tiga bulan terakhir"): video lewat kode, lengkap caption, narasi, animasi.
2. **Agent Browser** dari Vercel (2,1 jt): Claude membuka browser, klik, isi formulir, ambil data.
1. **Find Skills** (hampir 5 jt, layar akhir 4,8 jt): mencari skill yang cocok lalu memasangnya.
- Status di akun pemilik: `find-skills` dan `grilling` (setara Grill Me) **sudah terpasang**. HyperFrames, Agent Browser, Frontend Design **belum** (butuh izin).
- HyperFrames (repo resmi heygen-com/hyperframes, Apache 2.0): komposisi HTML + GSAP/Three.js → MP4 deterministik lewat headless Chrome + FFmpeg; pasang `claude plugin marketplace add heygen-com/hyperframes` lalu `claude plugin install hyperframes@hyperframes`, atau `npx skills add heygen-com/hyperframes`; CLI `npx hyperframes init|preview|render`, Node 22+. Posisi untuk kita: **pengganti/pelengkap Remotion untuk lapisan caption & motion graphics**, bukan untuk 3D utama (Three.js kita sudah berjalan).

## CR11 — superclaudee: 10 repo game gratis (4,5 rb, 74 dtk)

Transkrip: `transkrip/CR11-superclaudee-10-repo.txt`. Visual **gaya blok Roblox** (karakter kotak, maskot kotak oranye, langit cerah), caption **satu kata huruf kecil di tengah-bawah** ganti tiap ~0,4 dtk. Repo: Jolt Physics, Terrain3D (Godot), Effekseer (VFX), Godot Voxel, Recast Navigation, Material Maker, ozz-animation, meshoptimizer, FastNoise Lite, bgfx. Relevan untuk kita: **meshoptimizer** (GLB lebih ringan → render 4K60 lebih cepat; tersedia lewat `gltfpack`), **FastNoise Lite** (medan/awan prosedural di Three.js), **Effekseer** (referensi gaya VFX ledakan/sihir). Sisanya untuk game, bukan video.

## CR12 — reelsuniai: Wan 2.2 (81 rb, 20 dtk)

Transkrip: `transkrip/CR12-reelsuniai-wan.txt`. Wan 2.2 (Alibaba, Apache 2.0, model TI2V-5B 720p 24fps di satu RTX 4090; sumber resmi Hugging Face Wan-AI/Wan2.2-TI2V-5B). "Claude jadi sutradara: sudut kamera, cahaya, gerak." Untuk kita: **tidak dipakai** sebagai pengganti (gaya Roblox 3D kita dirender dari kode supaya tokoh konsisten); cukup diketahui sebagai pilihan b-roll lokal bila suatu hari dibutuhkan. Gaya visual Reel ini (ikon produk 3D mengkilap di lantai reflektif gelap) sama keluarga dengan CR13.

## CR13 — aishift.id: Qwen4 vs Claude (22 rb, 76 dtk)

Transkrip: `transkrip/CR13-aishift-qwen4.txt`. Paling penting dari Reel ini adalah **tampilan studio 3D realistis**: dinding bilah kayu gelap, garis LED oranye horizontal, lantai mengkilap memantulkan, maskot bola merah bersirip dengan mata putih, prop baru tiap ±2,5 dtk (chip, router, laptop, grafik batang 88,5 vs 90,5). Judul hook huruf yang menyusun diri, subtitle kecil putih di bawah. Naskah: hook pertanyaan provokatif → kenalan → angka → "tapi gimana" → "terlalu bagus? di sinilah masalahnya" (head fake) → CTA pilihan A/B.

---

## Aturan baru (ringkas; detail di atas dan di PLAYBOOK §9 / STYLE_GUIDE §10)

1. **Direct, jangan describe** (CR2, CR3): setiap gerak penting punya angka: frame antisipasi, kurva gravitasi, persen squash, frame tahan, piksel guncang, detik pulih. Pakai `directed.js`.
2. **Tiga sumbu kualitas per adegan: TIMING · LIGHT · SOUND** (CR2). Timing = antisipasi + follow-through; Light = satu cahaya hangat utama + sisanya gelap; Sound = bunyi di setiap kontak + satu ketukan hening sebelum aksi besar.
3. **Enam lapis set** (CR1): ukuran → bentuk → bahan → clutter → satu lampu → push-in pelan. Set tanpa clutter dan tanpa lampu praktis = gagal QC.
4. **4 langkah naskah** (CR4) dijalankan pada setiap naskah "In this world" sebelum rekam suara: stakes (tokoh + taruhan + waktu), big question, head fake (satu detail nyata), re-hook berantai.
5. **Catatan iterasi per aset** (CR5): setiap tokoh/set punya `NOTES.md` dengan **Fix** dan **Keep**; dibaca sebelum iterasi berikutnya.
6. **Lembar karakter sebelum model baru** (CR5): palet 6 warna, tampak depan/samping, exploded view.
7. **Viewer HTML** (CR5) untuk QC semua pose/ekspresi/animasi tokoh di satu layar.
8. **Distribusi Instagram**: CTA "komentar KATA" boleh di akhir untuk Reels; pertanyaan pilihan A/B di penutup (CR1, CR13).

## Uji yang dilakukan di workspace cloud (bukti, bukan klaim)

- **Modul `directed.js` + `directed.test.mjs`**: 10 uji `node --test` lulus (gravitasi satu kurva, squash 15% tahan 7 frame, jongkok 1 dtk lalu bangkit, bayangan 10 frame, guncang 20 px mereda, cincin debu, riak loncat dekat-dulu, follow-through berayun lalu diam). Ditulis tes dulu (merah), lalu kode (hijau).
- **Render pendaratan Arka** (Blender 5.3.1 `bpy`, Cycles CPU, 360×640, 84 frame): `uji-cr/pendaratan-prompted-vs-directed.mp4` (kiri prompted: turun linear dan berhenti; kanan directed: 6 baris). Frame kunci: `uji-cr/pendaratan-directed-frame.jpg`. Kritik jujur: cincin debu masih torus padat (versi final pakai partikel/sprite alfa), loncatan peti terlalu kecil pada jarak kamera ini, squash 15% kurang terbaca dari kamera jauh → **pakai kamera lebih dekat/rendah di frame benturan**.
- **Uji realisme set** (`uji-cr/realisme-blockout-vs-6lapis.jpg`, skrip `uji-cr/realism_test.py`), 4 iterasi; temuan yang tidak ada di Reel tapi terbukti saat mencoba:
  1. Lantai/dinding yang tidak tertutup membuat cahaya langit bocor → tampak murah. Ruang dalam harus tertutup (plafon + 4 dinding) dan kamera di dalam.
  2. Ruang tertutup berdinding terang memantulkan cahaya ke mana-mana sehingga "satu lampu" hilang. Turunkan albedo dinding (≈0,35) dan cahaya isi; rasio kunci:isi sekitar 8:1 untuk malam.
  3. Rim light dari belakang memisahkan tokoh dari latar; **wajah MC butuh key light sendiri yang termotivasi** (lampu meja/monitor), kalau tidak wajah gelap.
  4. Kamera harus membingkai clutter; clutter di luar frame tidak menambah apa pun.
  5. Bevel kecil (0,03) + variasi noise pada warna dan roughness membuat permukaan menangkap cahaya.
- Tidak bisa diuji di sini: render Three.js (sandbox tanpa Chrome; unduhan browser diblokir jaringan).
- **Audio Reel (20 Des, setelah pemilik setuju "Pasang semua"):** unduh audio dari halaman Instagram lalu transkrip di Chrome pemilik tetap ditolak pengecekan keamanan meski pemilik sudah setuju. Tidak dicari jalan lain. Rating narasi tetap 8,5; isi kata sudah lengkap dari teks layar, yang belum adalah intonasi dan warna suara.

## Rating pemahaman (jujur)

| Area | Sebelum (setelah nonton pertama) | Celah | Yang dilakukan | Sesudah |
|---|---|---|---|---|
| Grafis / realisme 3D | 6,5 | Tahu ciri visual, belum tahu cara mencapainya di set kita | 4 iterasi render Blender, 5 temuan terbukti, resep 6 lapis + angka cahaya ditulis | **9,5** (pemahaman). Catatan: bagian Three.js (kabut, lantai basah, bloom) belum dirender di sini |
| Animasi | 7 | 6 baris CR3 dan aturan CR2 masih kalimat | Diubah jadi `directed.js` teruji + render demo Arka | **9,5** |
| Cerita / naskah | 8 | Baru caption; 128 dtk narasi belum terbaca | Transkrip penuh CR4, dasar studi dicek, dipetakan ke template "In this world" (PLAYBOOK §9.3) | **9,5** |
| Narasi / suara | 5 | Audio tidak terdengar | Semua kata dari 10 Reel bernarasi dibaca dari layar, kata tekanan & jeda dicatat, aturan suara CR2 ditulis | **8,5** (jujur; intonasi dan warna suara tetap belum didengar). Bisa jadi 9,5 kalau audio boleh ditranskrip |
| Alat / repo / skill / pengaturan | 6,5 | Nama saja | Sumber resmi dicek (HyperFrames, Sculta, Wan 2.2, skills.sh, 10 repo), status terpasang dicek, keputusan pakai/tidak per alat | **9,5** |

## Yang butuh izin pemilik (belum dilakukan)

| Alat | Fungsi | Sumber | Status |
|---|---|---|---|
| HyperFrames (plugin Claude Code) | Video dari HTML: caption kinetik, motion graphics, narasi | github heygen-com/hyperframes (Apache 2.0) | belum dipasang |
| Agent Browser (skill) | Claude mengendalikan browser | skills.sh vercel-labs/agent-browser | belum dipasang |
| Frontend Design (skill) | Desain halaman/viewer yang tidak "AI banget" | skills.sh (anthropics/skills) | belum dipasang |
| Sculta (npm `sculta-3d` + MCP) | Prop 3D keras dari resep pendek → GLB | github wrong-nebula/sculta (GPL-3.0) | **terpasang di workspace cloud dan teruji 20 Des** (lihat CR9) |
| Keyframes / Animated Shorts Studio | Produk berbayar | situs penjual | tidak dibeli |
| Find Skills, Grill Me | — | — | sudah terpasang (`find-skills`, `grilling`) |
