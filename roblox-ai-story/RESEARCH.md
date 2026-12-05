# Riset Roblox Story Telling di TikTok (6 Desember 2026)

Sumber utama untuk `STYLE_GUIDE.md`. Sembilan video dari tujuh kreator dibedah lewat transkrip
auto-caption TikTok dan 10 frame per video. Video diambil dari hashtag #inthistown (79 video,
sekitar 25 kreator) dan dari akun-akun terbesar di niche ini. View count dicatat pada 6 Desember 2026.

## Data

| Kreator | Cerita | View | Durasi | Share/view | Gaya visual |
|---|---|---|---|---|---|
| @neyroblox23 | Anak yang tidak mirip ayahnya | 15,9 jt | 71 dtk | 3,0% | Senja keemasan, cerah |
| @neyroblox23 | Dapat $1 tiap namamu disebut | 14,1 jt | 86 dtk | 2,8% | Siang → malam → spotlight |
| @bellhollow.stories | Satu kota sleepwalking jam 3 pagi (Part 1) | 11,4 jt | 178 dtk | 0,9% | Horor bulan purnama, paling realistis |
| @jexario | Jejak kaki menyala di malam hari | 10,3 jt | 137 dtk | 1,3% | Malam neon, objek glow |
| @sailorbloxstoryy | Monster muncul saat hujan | 7,0 jt | 62 dtk | 1,1% | Kabut abu-abu, monster raksasa |
| @whatifstoriess_ | Semua orang punya malaikat pelindung | 4,4 jt | 134 dtk | 2,2% | Roblox klasik, hangat |
| @goopie.yt | Tak ada yang pernah ke luar (144 lantai) | 2,8 jt | 124 dtk | 1,0% | Dunia mustahil, spiral |
| @redvelvix.yt | Monster hanya bisa melihat merah | 0,6 jt | 132 dtk | 0,3% | Warna merah sebagai kode |
| @noobertrants | Hati pink muncul di atas kepala | 0,5 jt | 140 dtk | 0,4% | Sekolah cerah, avatar anime |

Pembanding: @inthisworldrobloxgame (referensi awal) adalah akun promosi game Roblox, bukan pembuat
cerita viral. View-nya sekitar 1–15 ribu per video dan memakai mood malam ungu dengan bulan raksasa.

## Temuan utama

1. **Hook.** Aturan dunia yang mustahil, lalu tiga contoh kilat, lalu "…except me". Semua video
   di atas 2 juta view memakai pola ini dalam 5 detik pertama. Variasi seram memakai aturan
   peringatan ("If you're awake, pretend", "never follow them").
2. **Narator.** Anak umur 7–16 tahun yang menyebut nama dan umurnya ("I'm Kel. I'm 11.").
3. **Detail angka spesifik** (11 bulu emas, 144 lantai, $3 dalam 12 tahun, 400 orang) membuat
   dunianya terasa nyata.
4. **Benih twist ditanam di awal**, misalnya kakak yang selalu pakai sarung tangan, adik yang
   "berkedip lagi" di setiap selfie, atau orang tua yang "berangkat kerja" tiap tengah malam.
5. **Klimaks hampir selalu malam hari**, saat narator melanggar aturan.
6. **Twist di kalimat terakhir, lalu Part 2.** Lima tipe twist:
   - Narator ternyata sudah mati (whatif, 4,4 jt).
   - Orang terdekat ternyata monsternya (jexario, 10,3 jt).
   - Ancaman ternyata pelindung, dan ada ancaman yang lebih besar (sailor, 7 jt).
   - Dunianya palsu (goopie, 2,8 jt).
   - Narator polos tidak paham, penonton paham duluan (neyro, 15,9 jt).
7. **Durasi 70–180 detik.** Video panjang tidak menghalangi viral (Bellhollow 3 menit → 11,4 jt).
8. **Cahaya mengikuti emosi cerita.** Setup terang, titik terendah malam ungu, momen tekad atau
   terungkapnya rahasia memakai spotlight di ruang gelap.
9. **Kualitas grafis bukan penentu utama.** Sailor dan Whatif yang grafisnya sederhana tetap
   tembus 4–7 juta view. Cerita dan twist yang menentukan, sedangkan grafis bagus menaikkan
   kesan premium.
10. **Tokoh dan kata khas yang berulang** (misalnya "Huss" milik Neyro, yang bahkan dipakai
    kreator lain) membangun rasa serial.
11. **Tools para kreator:** Roblox Studio dengan plugin Moon Animator (atau Claude Code lewat MCP
    Studio), ElevenLabs untuk suara, CapCut untuk editing. Banyak kreator (Jexario, Goopie, Neyro)
    menjual tutorial, artinya permintaan tinggi dan persaingan makin ramai.

## Contoh pembuka (untuk dipelajari, jangan disalin)

- "In this town, every kid looks exactly like their dad… except me." (Neyro, 15,9 jt)
- "In this town, everyone sleepwalks at 3 in the morning. If you're awake, pretend." (Bellhollow, 11,4 jt)
- "In this town, everyone's footprints glow at night, but their color reveals what they really are." (Jexario, 10,3 jt)
- "In this town, when it rains, the monsters come out." (Sailor Blox, 7 jt)

## Keterbatasan

Sampel hanya 9 video dan condong ke yang sudah viral. Hook di niche ini berganti cepat,
jadi riset sebaiknya diulang berkala.

## Tambahan: teknik grafik & cahaya (riset web, 6 Desember 2026)

### A. Cara kreator membuatnya

- **Roblox Studio** (gratis) untuk membangun set dan karakter. Ada kreator yang menyambungkan **Claude Code ke Roblox Studio lewat MCP**, sehingga Claude bisa menaruh part dan menjalankan script.
- Alur kerja: buat versi abu-abu sederhana dulu untuk mengecek layout, baru setelah itu detailnya.
- Animasi karakter memakai **Moon Animator** (plugin Roblox Studio berbasis timeline). Efek seperti depth of field harus diatur di Lighting, lalu direkam saat playtest dengan grafik level 8–10.
- Suara: Google AI Studio (gratis) atau **ElevenLabs**, yang lebih natural.
- Editing: menyelaraskan rekaman dengan naskah, lalu menambah caption dan efek suara. Kualitas editing berpengaruh langsung ke retensi.

### B. Grafik & cahaya

- **Lighting Mode "Future"** di Roblox Studio dengan EnvironmentSpecularScale = 1, untuk pantulan dan specular yang realistis, plus material **PBR**.
- **Sudut matahari rendah** untuk bayangan dramatis.
- Untuk render GFX, kreator Roblox biasanya memakai **Blender**: HDRI sebagai cahaya utama, ditambah key, fill, dan rim light. Eevee untuk tampilan lembut atau kartun, Cycles untuk realisme. Cahaya oranye hangat terasa nyaman atau senja, sedangkan biru dingin terasa misterius.
- Dari video referensi milik pemilik repo (TikTok @inthisworldrobloxgame), ciri-ciri yang terlihat:
  - Avatar R6 klasik dengan kulit krem, baju bertekstur (rompi bersaku, jeans, sepatu), dan kepala membulat.
  - Lingkungan bertekstur: rumput detail, pohon pinus berlapis, gunung, rumah Tudor, langit realistis.
  - Kamera close-up dan sudut rendah, dengan cut setiap ±1,5–2,5 detik.
  - **Caption satu kata di tengah layar**, putih tebal dengan bayangan.

### C. Cara kita meniru tanpa Roblox Studio

Ditulis langsung dalam kode di `scene.js`. Detailnya ada di STYLE_GUIDE §2–6.

| Roblox / Blender | Padanan di renderer ini |
|---|---|
| Future lighting + PBR | MeshStandardMaterial + env map PMREM dari langit |
| Atmosphere / Sky | three.js `Sky` (Rayleigh/Mie), matahari 6–10° |
| Shadows | DirectionalLight, shadow map 4096, PCF soft |
| Bloom | UnrealBloomPass, threshold 0,93 |
| DepthOfField | BokehPass, fokus = jarak kamera→subjek |
| ColorCorrection | Shader grade: saturasi, kontras, warm, vignette |
| Moon Animator | Pose & kurva ease per adegan di `scene.js` |

### Sumber riset teknis

- Virlo — Roblox Storytelling trend report: https://virlo.ai/agents/roblox-storytelling-cg2spb
- How to Make Viral "In This Town" Roblox Shorts Using Claude (ringkasan): https://videohighlight.com/v/qGhhl_mp5Pk
- Realistic Roblox Lighting (DevForum): https://devforum.roblox.com/t/realistic-roblox-lighting/3144291
- Help with Moon Animator — DOF & graphics (DevForum): https://devforum.roblox.com/t/help-with-moon-animator/3066796
- Easy Roblox GFX Lighting Tutorial: https://roblox-gfx-lighting-tutorial.pages.dev
- Roblox rant hooks 2026 (GhostShorts): https://ghostshorts.com/blog/roblox-rant-hooks-that-stop-the-scroll-2026
