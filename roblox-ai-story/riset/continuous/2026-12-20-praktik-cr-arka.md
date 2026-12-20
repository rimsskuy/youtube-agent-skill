# Praktik semua teknik Reels CR1–CR13 pada Arka (20 Des 2026)

Pemilik minta setiap hal yang dibahas di Reels **dilakukan**, bukan hanya ditulis. Semua dirender di workspace cloud dengan Blender 5.3.1 (`bpy`, Cycles CPU) memakai `mc-arka/arka.glb`. Skrip ada di `uji-cr/praktik/` (pembantu `arkalib.py`), hasil di `uji-cr/praktik/hasil/`.

## Per Reel: yang dipelajari, alat yang disebut, status

| No | Yang dipelajari | Alat/repo yang disebut | Status di kita | Bukti |
|---|---|---|---|---|
| CR1 dodoships | Set 6 lapis: ukuran → bentuk → bahan → clutter → satu lampu → push-in | Claude + Blender script | **Dipraktikkan**: kamar Arka 6 tahap | `hasil/cr1-kamar-6-lapis.jpg` |
| CR2 science_in_8bit | Timing (antisipasi + follow-through), satu cahaya hangat, bunyi tiap kontak + hening sebelum lompat | Animated Shorts Studio (berbayar) | **Dipraktikkan**: Arka melompat ke peti, robot vs directed, dengan suara | `hasil/cr2-lompat-robot-vs-directed.mp4`, `hasil/cr2-lompat-frame.jpg` |
| CR3 thinxai | 6 baris berangka untuk pendaratan | Claude (prompt) | **Dipraktikkan + kode**: `directed.js` (10 tes) dan render pendaratan | `uji-cr/pendaratan-prompted-vs-directed.mp4` |
| CR4 addictive.storytelling | 4 langkah naskah: stakes, big question, head fake, re-hook | Claude (prompt) | **Dipraktikkan**: naskah Arka sebelum/sesudah | `contoh-naskah-4-langkah-arka.md` |
| CR5 lucasmill.dev | Lembar karakter, catatan Fix/Keep, self-score loop, rig headless Blender → idle/walk/attack, viewer HTML 360° | skill `/ccs`, Codex, Blender | **Dipraktikkan**: rig Arka di Blender headless → klip idle/jalan/pukul + putaran 360°; `mc-arka/NOTES.md`; `mc-arka/viewer.html` (Three.js, semua pose/ekspresi/klip) | `hasil/cr5-rig-idle-jalan-pukul-360.jpg` |
| CR6 aisenseii | Subjek sama, gaya diganti lewat bahan/cahaya | Claude (prompt) | **Dipraktikkan**: Arka dalam 4 gaya: Cinematic Realism, Shadow Theatre, Chinese Ink, Low-poly/toon bergaris | `hasil/cr6-gaya.jpg` |
| CR7 getkeyframes | Paket keluaran (video + caption + cover), 1 sumber per fakta | Keyframes / Full Visual (berbayar) | Tidak dibeli (butuh uang); pola keluaran sudah di SKILL langkah 8 | — |
| CR8 aishift R34 | Realisme Three.js: aspal basah memantul, kabut, cahaya lampu, kamera rendah | Codex + Three.js | **Dipraktikkan versi Blender**: Arka di jalan basah malam (render Three.js tidak bisa di cloud: tanpa Chrome) | `hasil/cr8-jalan-basah.jpg` |
| CR9 aishift Sculta | Prop keras dari resep pendek | Sculta | **Terpasang di cloud + teruji**: peti + lampu → GLB 0,46 dtk → Blender | `uji-cr/sculta-preview-vs-blender.jpg` |
| CR10 ridho | 5 skill Claude | Frontend Design, Grill Me, HyperFrames, Agent Browser, Find Skills | **Terpasang di akun pemilik** (dicek 20 Des): plugin `hyperframes` aktif, plugin `rimsskuy-skills` aktif (memuat frontend-design dan agent-browser), `find-skills` dan `grilling` sudah ada. HyperFrames belum dirender di cloud (butuh Chrome + Node 22) | daftar plugin akun |
| CR11 superclaudee | Repo game; yang relevan: meshoptimizer, FastNoise Lite, Effekseer | 10 repo | **meshoptimizer dipraktikkan**: `gltfpack` pada Arka (di bawah). Sisanya untuk game, bukan video | tabel gltfpack |
| CR12 reelsuniai | Wan 2.2 + Claude sebagai sutradara | Wan 2.2 (Apache 2.0) | Tidak dijalankan: model 5B butuh GPU ±24 GB, cloud hanya CPU; gaya Roblox kita tetap dirender dari kode | — |
| CR13 aishift studio | Studio produk: dinding bilah gelap, garis LED hangat, lantai mengkilap, maskot kontras | (Three.js/Blender) | **Dipraktikkan**: Arka di studio bilah kayu + LED oranye + lantai reflektif | `hasil/cr13-studio.jpg` |

## meshoptimizer (gltfpack) pada Arka

| File | Ukuran | Node utuh (`body`, `legL`, `armR`, `headPiv`, `face`…) | Impor Blender | Catatan |
|---|---|---|---|---|
| `arka.glb` asli | 11,5 MB | ya | ya | — |
| `gltfpack -kn -km` | **6,6 MB (−43%)** | ya | ya | aman untuk Blender dan Three.js tanpa decoder |
| `gltfpack -kn -km -cc` | **1,25 MB (−89%)** | ya | tidak (bpy pip tanpa decoder meshopt) | untuk Three.js: `loader.setMeshoptDecoder(MeshoptDecoder)` dari `three/addons/libs/meshopt_decoder.module.js` |
| `gltfpack` tanpa `-kn` | 1,24 MB | **tidak** (node digabung) | — | jangan dipakai: merusak kontrak node `makeArka()` |

Aturan: render Three.js memakai versi `-kn -km -cc` + MeshoptDecoder; Blender memakai versi `-kn -km`. Selalu cek nama node setelah kompres.

## Temuan baru dari praktik (tidak ada di Reel, terbukti saat mengerjakan)

1. **GLB diimpor Blender dengan rotasi quaternion**: `rotation_euler` diam-diam tidak berpengaruh sampai `rotation_mode = 'XYZ'`. Render pertama semua pose terlihat diam karena ini. Sudah diperbaiki di `arkalib.py`.
2. **Arah sumbu lengan Arka**: rotasi `+x` lengan = ke depan/atas. Antisipasi (tangan ke belakang) = `x` negatif.
3. **Reset pose tidak boleh menyentuh root**, kalau tidak arah hadap ikut hilang.
4. **Freestyle (garis tepi bawaan Blender) tidak ada di bpy versi pip**. Ganti dengan inverted hull (solidify terbalik + bahan hitam hanya sisi hadap kamera), lihat `arkalib.outline()`. Sama persis dengan cara game toon membuat garis tepi.
5. **Shadow Theatre**: emisi layar kertas > 1,5 dengan AgX jadi pucat; pakai view transform Standard dan emisi ±1,3 supaya oranye pekat.
6. Jalan basah: roughness aspal 0,08 + noise skala 6 sudah memberi pantulan genangan; kabut volume 0,012 cukup, 0,025 menghapus semua detail.
7. Wajah MC di adegan malam tetap butuh key termotivasi (etalase, monitor); tanpa itu wajah tenggelam (terlihat di tahap 5 kamar).

## Rating setelah praktik

| Area | Sebelum praktik | Sesudah praktik | Alasan |
|---|---|---|---|
| Grafis / realisme 3D | 9,5 (pemahaman) | **9,5 (terbukti di render)** | 6 lapis, studio, jalan basah, 4 gaya jadi di Arka |
| Animasi | 9,5 | **9,5** | lompat berantisipasi + follow-through + suara, rig idle/jalan/pukul, 360° |
| Naskah | 9,5 | **9,5** | contoh naskah Arka sebelum/sesudah 4 langkah |
| Alat / repo / skill | 9,5 | **9,5** | Sculta & gltfpack terpasang dan teruji; HyperFrames/agent-browser/frontend-design aktif di akun |
| Narasi / suara | 8,5 | **8,5** | Audio Reel tetap tidak bisa ditranskrip (ditolak pengecekan keamanan walau pemilik setuju). Aturan suara CR2 sudah dipraktikkan di klip lompat |
