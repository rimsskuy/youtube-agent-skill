# Roblox AI Story — Style Guide

Panduan tetap untuk membuat video cerita bergaya Roblox ("In this world...") untuk TikTok, Reels, dan Shorts.
Disusun dari video referensi milik pemilik repo dan riset format Roblox story yang sedang viral (Desember 2026).

---

## 1. Format cerita (hook & struktur)

**Hook utama: "In this world / In this town..."** Satu aturan aneh yang mengubah kehidupan normal.
Contoh: *"In my village, you get to die twice."*

Struktur yang terbukti:
1. **Aturan dunia** di 0–3 detik pertama, diucapkan dan ditulis di layar.
2. **Kehidupan di bawah aturan itu**: 2–3 contoh visual yang cepat.
3. **Tokoh unik** dengan masalah pribadi akibat aturan tersebut.
4. **Konflik / pencarian**: montase aksi yang cepat.
5. **Twist emosional**: aturan ternyata berarti lain dari dugaan.
6. **Cliffhanger**: satu kalimat yang mengancam ("I already used my wake-up.").
7. **CTA pertanyaan** di layar penutup ("Which half would YOU keep?").

Catatan durasi:
- Shorts / Reels pendek: 60–75 detik.
- Video Roblox story yang sedang tren lebih panjang, sekitar 2,5–3 menit, untuk menaikkan watch time. Gunakan durasi ini untuk seri atau Part 2.

Narasi: orang pertama, kalimat pendek, jeda dramatis ("..."). Suara dari ElevenLabs model `eleven_v4` dengan tag emosi, misalnya `[whispering]` dan `[sad]`.
- Narator anak muda: **Leo** (`TLC61WvtioR7PrhxZ1RH`)
- Nenek: **Nan** (`jVMsZEw3hfmEAe9OUUtS`)

## 2. Karakter (model 3D)

Proporsi avatar Roblox klasik (R6):
- Kaki 1×2×1, torso 2×2×1, lengan 1×2×1, kepala ±1,3. Semua **rounded box** (radius 0,14–0,38), bukan kotak tajam.
- Kulit krem `#f1c39c` (bukan kuning klasik). Material agak mengilap (roughness ±0,42), seperti plastik Roblox dengan "Future lighting".
- Wajah berupa decal: mata oval hitam dengan titik putih, mulut garis. Ekspresi: smile, neutral, sad, cry, surprised, worried, closed.
- Baju bertekstur (canvas texture): hoodie dengan saku kangguru, tali, dan badge; jeans dengan jahitan oranye dan lutut pudar; cardigan; jubah dengan sabuk tali; kemeja kotak-kotak.
- Wajib ada sepatu dan sol putih. Rambut berupa beberapa rounded box (poni, sisi, belakang). Aksesori: tas, kacamata, topi jerami, lentera.

## 3. Lingkungan

- Rumput bertekstur noise ditambah ribuan helai rumput (instanced cone). Jalan tanah juga bertekstur.
- Rumah gaya **Tudor**: dinding krem dengan balok kayu gelap, atap genteng bertingkat, pintu merah, jendela berbingkai dengan pot bunga.
- Pohon pinus bertingkat dan pohon rimbun (icosahedron, flat shading). Batang bertekstur kulit kayu.
- Latar belakang: pegunungan low-poly bersalju dan awan rounded box.
- Prop cerita (kubus memori, labu, sumur, kincir) memakai rounded box dan tekstur supaya tidak terlihat seperti primitif.

## 4. Cahaya & warna (bagian terpenting untuk realisme)

- **Langit atmosferik** (three.js `Sky`, Rayleigh/Mie scattering). Matahari **rendah**, elevasi 6–10°, agar bayangan panjang dan dramatis. Siang memakai ±32°.
- **Environment map dari langit** (PMREM) dengan intensitas ±0,55, supaya material memantulkan warna langit.
- **Bayangan asli** dari matahari: PCF soft, shadow map 4096.
- **Bloom** hanya untuk objek yang menyala (kubus memori, lentera, jendela malam), dengan threshold tinggi ±0,93 agar baju putih tidak ikut bersinar.
- **Depth of field**: fokus selalu di subjek (jarak kamera→target), aperture ±0,0007.
- **Color grade**: saturasi ×1,12, kontras ×1,08, warm tint ±0,03 (malam dingin −0,03), vignette 0,32.
- Tone mapping ACES, exposure 0,82.
- Mood per adegan: dawn (oranye-merah muda) untuk kebangkitan, day untuk eksposisi, golden hour untuk aksi dan emosi, interior hangat oranye, malam biru tua dengan bintang dan bulan.

## 5. Kamera & editing

- **Ganti shot setiap ±2,4 detik**: wide → push-in close-up → wide. Kamera jangan diam.
- Sudut rendah dan close-up wajah untuk emosi. Kamera tracking untuk aksi.
- Kamera sedikit bergoyang seperti handheld (amplitudo ±0,05).
- Hindari objek menutupi subjek. Selalu cek still di setiap adegan sebelum render penuh.

## 6. Caption

- **Satu kata per layar, di tengah**, dengan font tebal (Archivo Black 76 pt), outline hitam, dan shadow.
- Kata kunci berwarna **kuning** `#FFD700`. Dialog karakter lain memakai warna sendiri (Nenek: pink).
- Animasi pop: skala 75% → 108% → 100% dalam 140 ms.
- Hook ditaruh di bagian atas ("IN THIS WORLD...") selama 3 detik pertama.
- Kartu penutup: layar digelapkan 60%, pertanyaan CTA, dan "PART 2?".

## 7. Audio

- Narasi sebagai suara utama. Musik pad lembut di-*duck* (sidechain) saat ada narasi.
- Efek suara: lonceng di awal, denting saat kubus mendarat, bass boom saat twist.

## 8. Pipeline teknis (repo ini)

```
scene.js      – dunia 3D, karakter, adegan, kamera, lighting (Three.js r170)
render.mjs    – render frame di headless Chrome (SwiftShader) → ffmpeg
build.py      – timeline dari timing kata ElevenLabs → caption ASS → mix audio → MP4 final
```

Perintah:
```
npm i three@0.170 puppeteer-core@23
python3 build.py 1 narasi-leo.mp3 suara-nenek.mp3 output.mp4
node render.mjs stills 24 "5,12,20" tl.json   # cek still cepat
```

Render ±0,7 detik per frame dengan DOF dan shadow 4096, jadi 60 detik @30fps ≈ 22 menit di 2 CPU.

## 9. Ide peningkatan berikutnya

- Animasi tangan dan jalan yang lebih halus (kurva ease, overlap gerak kepala).
- Rig wajah: kedip mata dan gerak mulut yang mengikuti timing kata.
- SSAO untuk kedalaman di sudut ruangan.
- Lebih banyak variasi shot per adegan (over-the-shoulder, low angle).
