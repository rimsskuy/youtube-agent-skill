# ARKA: MC channel (character bible)

**Terkunci sejak 19 Des 2026** (keputusan pemilik channel: "Ya, pakai Arka"). Arka menggantikan Bimo
(arsip: `MASCOT-BIMO.md`) mulai video berikutnya. Arka muncul di **setiap video** sebagai narator dan tokoh utama
("aku"). Cerita, kota, aturan dunia dan pemain lain berganti tiap video, tapi **Arka tidak pernah berubah**.
Alasan desain dan riset MC kreator lain: `MC-ARKA.md`.

- Model 3D: dibangun di **Blender** oleh `mc-arka/build-arka.py` → `mc-arka/arka.glb` (dipakai semua video).
- Wajah: 26 decal transparan dari `mc-arka/make-faces.py` → `mc-arka/faces/face-<ekspresi>.png` (lembar: `faces/atlas.png`).
- Kode: `mc-arka/arka.js` (`await makeArka()`, `ARKA`, `ARKA_POSES`, `FACES`). Nama node sama dengan Bimo, jadi `charlib.pose()` langsung jalan.
- Bangun ulang: `python3 mc-arka/make-faces.py && python3 mc-arka/build-arka.py --render --out=DIR` (bpy 4.2, lihat `MC-ARKA.md` §6).
- Referensi gambar: `mc-arka/ref/` (turn-front, turn-34, face-cool, close-hangat, lembar ekspresi/look/vs Bimo).

## Identitas

| | |
|---|---|
| Nama | **Arka** (pendek, enak diucap di Indonesia dan internasional) |
| Umur | 15 tahun |
| Peran | Narator "aku" di setiap cerita; si "…kecuali aku" di dunia yang aneh |
| Kepribadian | Pengamat yang tenang, deadpan, sarkas tipis, diam-diam baik dan berani; "aku memperhatikan semuanya" |
| Kalimat khas | **"Noted."**, diucapkan datar saat menemukan hal janggal, sekali per video |
| Gestur khas | Mengetuk dua jepit rambutnya saat menyadari petunjuk (`ARKA_POSES.pinTap`, wajah `noticing`) |
| Wajah default | `cool`; ekspresi besar (`shocked`, `scared`, `laugh`, `yell`) disimpan untuk twist dan klimaks |

## Tampilan (TERKUNCI)

| Bagian | Detail | Warna |
|---|---|---|
| Rambut | Helaian anime lebar berlapis, ujung runcing tapi tidak tajam jarum, volume membulat; poni tebal tersibak, berhenti di garis alis; sisi membingkai pipi; satu cowlick di ubun-ubun | navy hampir hitam #151b2f |
| Warna tersembunyi | Lapisan bawah di sisi dan tengkuk teal, dua ujung poni memudar ke teal | teal #2a9d98 |
| Ciri khas | Dua jepit rambut logam ramping berenamel teal di poni sisi kanan-nya, membentuk "//" | logam #cfd6dc |
| Wajah | Kulit sawo matang, mata almond besar (tidak sipit) iris amber-coklat, dua kilau, bulu mata atas tebal, alis navy tegas | #d99a6c |
| Atasan | Hoodie teal tua, kantong kanguru, tali off-white berujung logam, hood tergulung di leher, cetakan "//" di dada kiri | #1f5b62 |
| Lapisan | Kaus off-white mengintip di bawah hoodie | #ece6da |
| Celana | Cargo arang, kantong samping bertutup, jahitan lutut, manset | #2a2c31 |
| Sepatu | Sneakers putih, tab tumit dan garis samping teal | #f3f0ea |

Tidak ada topi dan tidak ada baju oranye. Motif "//" (jepit, dada, sepatu) adalah merek channel.

## Aturan pemakaian di cerita

1. Kostum tidak pernah diganti. Properti cerita (payung, senter, ransel, piyama di atas hoodie) boleh ditambahkan.
2. Arka selalu "aku". Untuk cerita yang butuh narator perempuan atau dewasa, Arka tetap narator dan tokoh lain jadi pusat konflik.
3. Hook tetap mengikuti PLAYBOOK; **wajah Arka besar di frame dalam detik pertama**.
4. "Noted." dipakai sekali per video, saat petunjuk ditemukan (bukan di akhir).
5. Gestur `pinTap` minimal sekali per video.
6. Ganti ekspresi per shot (26 tersedia); jangan memakai satu ekspresi terus-menerus.
7. Di look `hangat` (cahaya oranye kuat) teal terlihat hijau tua: beri rim light dingin atau satu shot `cerah`/`malam` di awal supaya warna khasnya terbaca.
8. Pemeran pendukung berganti tiap episode, kecuali kalau user ingin tokoh berulang.

## Prompt konsisten untuk jalur video AI (Kling / Seedance / Veo)

```
Arka, a 15-year-old blocky Roblox-style boy (R6 avatar), warm tan skin, large almond amber-brown eyes with two
catchlights, bold upper lash line, defined navy eyebrows. Voluminous layered anime hair made of wide pointed locks,
near-black navy with a hidden teal under-layer at the sides and nape and two teal-tipped fringe locks, thick fringe
swept to one side stopping at the brows, a single cowlick on the crown, two slim silver hair pins with teal enamel
forming "//" on the right side of the fringe. Deep teal pullover hoodie with kangaroo pocket, off-white drawstrings
with metal tips, small "//" print on the left chest, off-white tee peeking at the hem, charcoal cargo pants with side
pockets, white sneakers with teal heel tab. No hat. No orange.
```

Selalu sertakan `mc-arka/ref/turn-front.jpg`, `mc-arka/ref/turn-34.jpg` dan `mc-arka/ref/face-cool.jpg` sebagai image reference.

## Pemakaian di renderer

```js
import { makeArka, ARKA_POSES } from './mc-arka/arka.js';
import { pose } from './charlib.js';
const arka = await makeArka(); scene.add(arka);     // memuat mc-arka/arka.glb + 26 decal wajah
pose(arka, { ...ARKA_POSES.pinTap });             // gestur khas
pose(arka, { walk: 1, phase: t * 14, face: 'determined' });
arka.setFace('shocked');                          // ganti ekspresi per shot
```

Ekspresi: neutral, cool, smirk, smile, grin, laugh, happyClosed, wink, surprised, shocked, worried, scared, sad, cry,
angry, determined, suspicious, deadpan, annoyed, embarrassed, sleepy, thinking, noticing, lookLeft, lookRight, yell.
