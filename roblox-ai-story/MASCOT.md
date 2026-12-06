# BIMO: maskot channel (character bible)

Bimo muncul di **setiap video** sebagai narator dan tokoh utama ("aku"). Ceritanya, kotanya, aturan
dunianya, dan pemain lainnya berganti setiap video, tapi **Bimo tidak pernah berubah**. Konsistensi inilah
yang membuat penonton mengenali channel dalam satu detik, sama seperti tokoh berkostum tetap milik
@synelite1 atau tokoh "Huss" milik @neyroblox23 (lihat `PLAYBOOK.md`).

- Kode: `mascot.js` (`makeBimo()`, `BIMO`, `BIMO_POSES`), dibangun di atas `charlib.js`.
- Lembar karakter: `node render-mascot.mjs mascot` → PNG tampak 360°, pose, 8 ekspresi, hero transparan.
- Referensi gambar: folder `mascot/`.

## Identitas

| | |
|---|---|
| Nama | **Bimo** (mudah diucapkan di Indonesia dan internasional) |
| Umur | 12 tahun |
| Peran | Narator "aku" di setiap cerita; si "...except me" di kota yang aneh |
| Kepribadian | Tenang, datar (deadpan), penasaran, baik hati, diam-diam berani |
| Kalimat khas | **"Totally normal."**, diucapkan datar setelah kekacauan, sekali per video |
| Gestur khas | Menarik pinggiran topi ke bawah saat malu atau kacau (`BIMO_POSES.hatTug`) |
| Wajah default | `deadpan`; ekspresi besar disimpan untuk twist dan klimaks |

## Tampilan (TERKUNCI)

| Bagian | Detail | Warna |
|---|---|---|
| Topi | Bucket hat navy, pita oranye, pin putih dengan tiga titik oranye | #1d2742 / #ff6a2b |
| Rambut | Coklat gelap, jumbai pendek di bawah topi, poni miring ke kanan | #2a1a10 |
| Wajah | Kulit sawo matang hangat, bintik halus, alis tebal ekspresif | #e0a578 |
| Hoodie | Oranye tomat besar, tali putih, lambang **gelembung bicara "…"** di dada, kantong depan, tudung tergulung di leher | #ff6a2b / #d9521c |
| Celana | Cargo navy dengan kantong samping | #22304f |
| Sepatu | Sneakers putih tebal dengan garis oranye | #f4f1ea |

Oranye tomat sengaja dipilih supaya Bimo tetap menonjol di semua preset cahaya: siang, senja, malam,
dan horor bulan purnama.

## Aturan pemakaian di cerita

1. Kostum tidak pernah diganti. Properti cerita (payung, senter, ransel, piyama di atas hoodie) boleh ditambahkan.
2. Bimo selalu "aku". Untuk cerita yang menurut PLAYBOOK butuh narator perempuan atau dewasa, Bimo tetap
   narator dan tokoh lain jadi pusat konflik.
3. Hook tetap mengikuti PLAYBOOK; Bimo muncul di frame dalam 3 detik pertama.
4. "Totally normal." dipakai sekali per video, tepat setelah momen paling kacau.
5. Gestur tarik topi minimal sekali per video.
6. Pemeran pendukung berganti tiap episode, kecuali kalau user ingin tokoh berulang.

## Prompt konsisten untuk jalur video AI (Kling / Seedance / Veo)

```
Bimo, a 12-year-old blocky Roblox-style boy, warm tan skin, light freckles, thick dark eyebrows,
short dark-brown hair. Navy bucket hat with an orange band and a small white pin with three orange
dots. Oversized tomato-orange hoodie (#ff6a2b) with white drawstrings, a white speech-bubble emblem
with three dots on the chest, kangaroo pocket. Navy cargo pants, chunky white sneakers with an orange
stripe. Calm, deadpan expression.
```

Selalu sertakan gambar referensi `mascot/turn-front.png` dan `mascot/turn-34.png` sebagai image reference.

## Pemakaian di renderer

```js
import { makeBimo, BIMO_POSES } from './mascot.js';
import { pose } from './charlib.js';
const bimo = makeBimo(); scene.add(bimo);
pose(bimo, { ...BIMO_POSES.hatTug });          // gestur khas
pose(bimo, { walk: 1, phase: t * 14, face: 'determined' });
```

Ekspresi tersedia: deadpan, smile, smirk, surprised, worried, sad, embarrassed, determined, closed, neutral, cry.
