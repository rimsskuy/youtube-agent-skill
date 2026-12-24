# Arka — catatan iterasi (pola Fix/Keep dari riset CR5)

Baca sebelum mengubah model, pose, wajah, atau render Arka. Tambahkan baris baru setelah pemilik memberi komentar. Tulis tanggal.

## Keep (yang disukai / sudah disetujui)
- 2026-12-19: Pemilik memilih Arka sebagai MC ("Ya, pakai Arka"): rambut navy + teal, 2 jepit "//", hoodie teal tua, 26 ekspresi, catchphrase "Noted.".

## Keep (dari praktik CR 20 Des)
- Studio bilah kayu gelap + LED oranye + lantai mengkilap (CR13) cocok untuk Arka: kontras teal vs oranye.
- Lompat dengan antisipasi tangan ke belakang + squash 15% saat mendarat terbaca jelas.

## Fix (kesalahan yang jangan diulang)
- 2026-12-19 (uji render CR): di ruang malam satu lampu, wajah Arka gelap bila lampu kunci ada di belakangnya → selalu beri key light termotivasi ke wajah (monitor/lampu/jendela).
- 2026-12-19 (uji render CR): squash 15% saat mendarat tidak terbaca dari kamera jauh → frame benturan pakai kamera dekat/rendah.
- 2026-12-19 (uji render CR): GLB diimpor ke Blender dengan skala besar (tinggi ≠ 1,5 m) → skalakan ke 1,5–1,6 m dari bounding box sebelum menata set.
- 2026-12-20 (praktik CR): di Blender rotasi GLB quaternion → set rotation_mode XYZ dulu; lengan +x = ke depan; reset pose jangan menyentuh root.
