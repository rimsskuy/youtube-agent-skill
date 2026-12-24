# Uji render material batch 11 (STYLE_GUIDE §19 vs aturan lama), 23 Des 2026

Tujuan: cek resep "Bahan Blender" baru di QUALITY_SETTINGS (KULIT 0.50, RAMBUT, PLASTIK 0.35, RAJUT) terhadap aturan lama (kulit + rambut = PLASTIK roughness 0.35), lalu ukur waktu render Cycles di mesin cloud ini.

Alat: `bpy` 5.3.1 dari PyPI (Blender sebagai modul), Cycles CPU, mesin cloud **4 CPU** (`nproc`), RAM 15 GB, tanpa GPU. Skrip: `uji_material.py` (bangun adegan + render), `ukur.py` (pengukuran). Angka mentah: `times.json`, `ukur.json`.

## 1. Adegan
- Tokoh R6 blocky (kubus ber-bevel): kepala 1,2 (bevel 0,15), torso 2×1×2, lengan/kaki 1×1×2. Kulit #F1C39C, celana #2E3F66.
- Sweater di torso: albedo #C9A27A + pola rajut prosedural (Wave bands X skala 14 × Wave saw Z skala 40 + Noise 80) → node Bump (Strength = nilai "normal").
- Rambut 6 keping blok #3B2A20. Wajah = 2 mata + mulut kotak gelap tipis (pengganti decal).
- Lantai interior #9C7A58, dinding belakang krem (albedo linear ±0,65 di B).
- Sun hangat 3,5, sudut 0,75°, dari kiri-depan atas; langit Sky Texture `MULTIPLE_SCATTERING` (pengganti Nishita di Blender 5.x) strength 0,15, tanpa cakram matahari. Tanpa unduhan HDRI.
- Kamera 50 mm, 9:16, medium close-up kepala + dada. AgX, exposure −0,3.

## 2. Varian
| | A (lama) | B (§19 baru) |
|---|---|---|
| Kulit | rough 0,35, Specular IOR Level 0,5 | rough 0,50, spec 0,4 |
| Rambut | rough 0,35, spec 0,5 | rough 0,38, coat 0,25, sheen 0,2, anisotropic 0,6 |
| Sweater | rough 0,85, normal 0,6, sheen 0 | rough 0,9, normal 0,9, sheen 0,3 (sheen rough 0,5) |
| Lantai | rough 0,12 | rough 0,5 |
| Dinding | albedo ±0,35 | albedo ±0,65 |

Render: 1080×1920, 64 sampel (adaptive off), OIDN, bounce total/diffuse/glossy 8/4/4. B juga di 16 sampel bounce 6/3/2. Satu frame B 2160×3840 64 sampel.

## 3. Waktu render (wall clock, sudah termasuk sinkron adegan + BVH + denoise; kernel sudah dimuat lewat render pemanasan)
| Render | Detik/frame |
|---|---|
| A 1080p 64 spp 8/4/4 | 72,3 |
| B 1080p 64 spp 8/4/4 | 74,6 |
| B 1080p 16 spp 6/3/2 | 20,1 |
| **B 4K (2160×3840) 64 spp 8/4/4** | **294,5** |

Material baru hanya +3% lebih lambat dari lama (sheen/coat murah). 4K = 3,95× 1080p (sesuai jumlah piksel).

**Perkiraan video 60 dtk 4K60 (3600 frame) di mesin ini (4 CPU):**
- 64 spp 8/4/4: 294,5 × 3600 = 1.060.200 dtk ≈ **294,5 jam ≈ 12,3 hari**.
- 16 spp 6/3/2 (ekstrapolasi 20,1 × 3,95 ≈ 79 dtk/frame, tidak diukur langsung di 4K): ≈ **79 jam ≈ 3,3 hari**.
- Adegan uji ini sangat sederhana (±16 objek, tanpa HDRI, tanpa prop). Adegan nyata dengan 10–15 prop, HDRI, DOF dan motion blur akan **lebih lambat**, jadi angka di atas = batas bawah.

## 4. Pengukuran objektif (`ukur.py`)
Masker objek dibuat dengan render emisi polos (Workbench gagal: butuh GPU/EGL). Luminans = Rec.709 pada PNG hasil AgX (0–1).

| Ukuran | A 64 | B 64 | B 16 |
|---|---|---|---|
| Hotspot wajah (% piksel kepala lum > 0,92), sudut kamera normal | 0,0 | 0,0 | 0,0 |
| Lum maks kepala | 0,709 | 0,710 | 0,716 |
| Lum rata-rata kulit (kepala + lengan) | 0,636 | 0,639 | 0,639 |
| R/B kulit (kehangatan) | 1,194 | 1,200 | 1,201 |
| Lum dinding | 0,621 | 0,721 | 0,721 |
| R/B dinding | 1,033 | 1,026 | 1,026 |
| Std high-pass sweater (tekstur + noise) | 0,0480 | 0,0593 | 0,0579 |
| Rata-rata RGB sweater | .551/.470/.396 | .500/.435/.383 | .501/.435/.383 |
| R/B sweater | 1,393 | 1,305 | 1,310 |

Ambang 0,92 ternyata **tidak membedakan** apa-apa: muka depan kepala datar, jadi pantulan matahari tidak pernah mengarah ke kamera di sudut ini, dan AgX menekan sorotan. Karena itu ditambah **uji kasus terburuk** (`hotspot_A.png`, `hotspot_B.png`): kubus kulit yang muka depannya diputar tepat ke vektor tengah matahari–kamera (pantulan matahari pasti masuk kamera), 540×960, 64 spp:

| Kasus terburuk | A (0,35/0,5) | B (0,50/0,4) |
|---|---|---|
| Lum maks muka | 0,774 | 0,741 |
| Kontras kilap p99 − p50 | **0,051** | **0,019** |
| % piksel lum > 0,92 | 0 | 0 |

B 2,7× lebih datar. Di A terlihat noda kilap putih lebar yang lembut; di B muka hampir rata.

## 5. Yang terlihat di gambar (dilihat sendiri)
- `kontak_A_B64_B16.png` (A | B64 | B16): komposisi sama. Di sudut kamera normal kulit A dan B hampir tidak bisa dibedakan; tidak ada sorotan keras di wajah keduanya. Perbedaan terbesar justru **dinding** (B lebih terang krem-abu) dan **sweater** (B lebih abu/kurang jenuh, alur rib lebih dalam). B16 hampir identik dengan B64.
- `crop_wajah_A_B.png`: rambut A punya garis kilap tajam di tepi bevel; rambut B lebih lembut dengan pita pantulan horizontal (coat + anisotropic). Kulit sama-sama matte di muka depan.
- `hotspot_A_B.png`: A jelas berkilap (bercak terang di tengah muka), B matte. Ini satu-satunya tempat kulit A vs B berbeda tegas.
- `crop_sweater_B64_B16.png`: alur rajut vertikal terbaca jelas di keduanya; tidak ada noise/fireflies yang terlihat di B16 (OIDN). B16 sedikit lebih halus di serat kecil (std high-pass −2,4%), bukan lebih bising.
- `B_64_4k_crop_wajah.png`: 4K tajam, bayangan rambut di dahi bersih. **Temuan:** "decal" mata/mulut (rough 0,6, spec default 0,5) tetap menampakkan bercak kilap abu, padahal studi 6 video mencatat decal **tanpa specular**.
- Adegan secara umum terasa netral-dingin (langit biru + AgX), belum "hangat" seperti Gneef.

## 6. Mana yang cocok dengan referensi
Target dari `audit-2026-12-22/studi-shader-tekstur-6-video.md`: kulit matte tanpa titik specular, pantulan hangat, rajut terlihat.

| Ciri | A (lama) | B (§19) |
|---|---|---|
| Kulit matte, tanpa hotspot | Hanya di sudut normal; di sudut terburuk muncul kilap lebar | **Ya**, juga di sudut terburuk |
| Pantulan hangat ke kulit | Tidak terukur (R/B 1,194) | Tidak terukur (R/B 1,200, +0,5%) |
| Rajut terlihat | Ya, dangkal | **Ya, lebih dalam** (high-pass +24%) |
| Dinding interior terang | Tidak (0,62) | **Ya** (0,72) |

**B lebih cocok** untuk kulit matte, rajut dan dinding. Pantulan hangat **tidak tercapai di kedua varian**: dinding di belakang tokoh tidak bisa memantulkan cahaya ke muka yang menghadap kamera, jadi albedo dinding 0,35 → 0,65 hanya menaikkan R/B kulit 0,5%.

## 7. Rekomendasi
1. **Pertahankan** KULIT 0,50 / spec 0,4 dan RAMBUT 0,38 + coat/sheen/aniso. Biaya waktu +3%, kulit tetap matte di sudut terburuk.
2. **RAJUT:** pertahankan roughness 0,9 + normal 0,9, tapi **sheen 0,3 dengan tint putih membuat sweater lebih abu** (R/B 1,39 → 1,31). Usul: Sheen Tint = warna kain (atau sheen 0,15) supaya warna tetap hangat. Perlu dicek di render sampel.
3. **Decal wajah:** tambahkan `Specular IOR Level 0` (atau emisi/alpha di atas kulit) di resep; roughness 0,6 saja masih memberi bercak kilap.
4. **Pantulan hangat bukan urusan material kulit.** Untuk dapat GI hangat seperti Gneef: (a) taruh permukaan terang hangat di **samping/depan** tokoh (dinding samping, lantai terang, bidang pantul tak terlihat di luar frame), (b) Sun lebih hangat, (c) kurangi biru langit (strength ≤ 0,15 atau HDRI interior). Tambahkan catatan ini di §19.2.
5. **Lantai 0,5 dan dinding 0,65:** pertahankan (dinding terang terukur, lantai tidak memantul tajam).
6. **Waktu render: 64 spp 8/4/4 di 4K60 tidak realistis di mesin cloud 4 CPU** (±12 hari untuk 60 dtk, adegan sesederhana ini). Usul: master 4K60 tetap, tapi close-up pakai 16–32 spp + OIDN (B16 tidak tampak lebih bising dari B64 di uji ini, ±3,3 hari/60 dtk) atau render di PC/GPU pengguna; 64 spp hanya untuk frame diam/thumbnail. Tetap di bawah aturan "selalu 4K60 kualitas penuh", jadi yang diubah jumlah sampel, bukan resolusi/fps. Perlu diputuskan oleh pengguna.

## Batas uji
- Satu adegan sederhana, satu posisi matahari, langit prosedural (bukan HDRI foto). Tidak ada DOF, motion blur, prop.
- Pola rajut = prosedural, bukan normal map foto; decal = geometri, bukan tekstur alpha.
- Angka 4K 16 spp diekstrapolasi, tidak dirender.
- Render 4K penuh tidak disimpan (11,6 MB); hanya potongan wajah 1000×1000.

> Catatan repo: A_64.png, B_64.png, B_16.png dan mask.png (render penuh 1080×1920) dihapus agar repo tidak membengkak; buat ulang dengan `uji_material.py`. Lembar kontak dan crop tetap disimpan.
