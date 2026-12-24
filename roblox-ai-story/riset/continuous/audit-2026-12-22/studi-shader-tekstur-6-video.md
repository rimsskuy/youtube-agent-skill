# Studi shader, tekstur, material dan detail — 6 Short Roblox (23 Des 2026)

Metode: browser cloud 1920×992, mode theater (video tampil ±461×818 px CSS = ±0,43× dari 1080×1920), seek tombol angka + k-k, screenshot region + zoom 2–3×.
**Batas penting:** kualitas stream YouTube dipilih otomatis oleh player (tidak diubah, sesuai aturan "jangan ubah setelan"); kompresi stream melunakkan tekstur halus, jadi "blur" kecil bisa berasal dari stream, bukan dari render. Semua penilaian resolusi tekstur = relatif antar-video. "Tafsiran" = dugaan.

---

## 1. Gneef — "Sorry ⚡️" (EuOvHh3rUIw, 2:36, 21 jt view)
Frame dilihat: 0:01 papan aturan, ±0:03 kulkas + kotak "SafeWord", 0:31 tempat sampah dapur, 1:18 ayah di ranjang anak, 1:49 dapur (wide), 2:20 ayah marah close-up.

**Shader/material**
- **PBR penuh, bukan toon.** Tidak ada garis tepi (outline) pada mesh; tepi terbaca dari shading + bevel. Bahan berbeda bereaksi berbeda terhadap cahaya yang sama.
- **Kulit plastik:** krem/oranye hangat, gradasi halus, **tanpa titik specular keras** di wajah → roughness tinggi (tafsiran 0,5–0,6), specular rendah. Ujung lengan (end-cap kotak) memerah di cahaya matahari = warna kulit jenuh + GI hangat; bukan SSS sungguhan (tafsiran).
- **Rambut:** dua jenis. (a) "cap" padat satu mesh (ayah) — warna gelap dengan **kilap kebiruan** di sisi atas (pantulan langit/env, roughness tafsiran 0,3–0,4); di shot lain rambut ayah malah dicat di tekstur kepala. (b) rambut anime oranye = **banyak potongan low-poly datar** (flat-shaded, tiap keping punya sisi terang/gelap tegas), bukan helai.
- **Mata/wajah:** decal 2D gaya kartun/meme (garis hitam tebal, mata oval hitam **tanpa highlight putih** di tokoh ayah, mulut merah + gigi). Tidak ada specular pada decal (decal ikut roughness kulit). Janggut = decal goresan "stubble" tangan.
- **Kain:** sweater **cable-knit** krem (pola anyaman tergambar di albedo dengan shading terpanggang; silhuet tetap kotak = tidak ada displacement), flanel kotak-kotak (pola + serat), denim biru dengan pudar, selimut **bergaris rib/handuk** yang jelas menangkap cahaya (normal map kuat), bedcover quilt bermotif belah ketupat jahitan. Semua matte (roughness tafsiran 0,8–0,95), tidak terlihat sheen.
- **Kayu:** kabinet dapur merah-cokelat dengan serat + panel beralur; papan kepala ranjang bilah kayu. Semi-matte, sedikit kilap varnish (tafsiran roughness 0,45–0,55).
- **Batu/keramik:** meja dapur **marmer/granit** krem bertekstur bintik; backsplash keramik putih dengan nat; lantai keramik krem dengan variasi warna per ubin. Papan aturan dari beton/batu abu bertekstur.
- **Logam:** tempat sampah pedal stainless (abu terang, refleksi sangat kabur, tafsiran metallic 1 roughness 0,4) — tidak cermin.
- **Emisi/bloom:** lampu LED bawah kabinet (garis putih menyala), lampu tidur bertudung kain (glow lembut), LED merah mesin kopi, api/efek merah di adegan marah (bloom kuat, jenuh).

**Tekstur**
- Resolusi: tajam untuk kategori Roblox story (pola rajut, kotak-kotak, serat kayu terbaca jelas walau di stream). Tafsiran: tekstur 1K–2K per bahan.
- Tiling: ubin lantai/backsplash jelas berulang (memang ubin); kain tidak terlihat seam.
- Normal/bump: ada di selimut, quilt, rajut (lemah), kayu (lemah). Tidak ada studs Roblox; permukaan halus.
- Wear/grime: rendah; dunia bersih "rumah rapi". Variasi warna ada di ubin dan marmer.
- Bevel: semua kotak (badan, kulkas, tempat sampah, meja) bertepi bulat kecil (tafsiran 2–5% ukuran) yang menangkap highlight tipis.

**Efek cahaya**
- **GI/bounce hangat** jelas: dinding krem memantulkan oranye ke kulit dan langit-langit.
- **Matahari keras** dari jendela (bayangan tegas berpinggir lembut di dinding), plus isi lembut. Interior malam (kamar tidur) = lampu praktis hangat + jendela gelap biru tua.
- **AO/contact shadow:** garis gelap di bawah tempat sampah, sudut dinding–langit-langit, di bawah kepala tokoh. Lembut, bukan SSAO berbintik.
- **Motion blur vektor** kuat di gerak cepat (lengan, badan saat marah, whip kamera).
- **DOF** ringan: latar sedikit lunak di close-up; tidak ada bokeh bulat besar.
- **Partikel debu** = titik putih bulat kecil melayang (kulkas) — tafsiran: emissive sprite + bloom.
- Bloom halus di area terang; vignette tidak kentara; grain/CA tidak terlihat (bisa hilang oleh kompresi).

**Kepadatan detail**
- Prop per frame dapur: ±10–15 (kabinet atas/bawah, mesin kopi, toaster, wadah sumpit, tempat sampah, LED strip, jendela, pot kaktus, meja, kursi, karpet). Kulkas: magnet warna-warni + gambar anak "ME + DAD" + kotak produk "SafeWord — THE SORRY LOCK" (teks di dalam dunia).
- Kerumunan: tidak ada (2–3 tokoh).
- Gerak sekunder: debu, efek api, garis aksi 2D, stiker "Zz". Kain tidak bergerak (tidak ada simulasi kain).
- Ekspresi: senyum klasik, senyum lebar mulut terbuka, kaget, mata "><" + gigi (marah/ngotot), tidur (mata garis + Zz), teriak — ≥6 ekspresi di 6 frame (studi sebelumnya juga mencatat sedih/kaget bayi).

**Renderer (tafsiran):** **Blender Cycles** (atau Eevee Next dengan raytracing) — alasannya: GI warna antar-permukaan konsisten, bayangan lembut-ke-tegas sesuai jarak, AO halus tanpa artefak layar, motion blur vektor, refleksi kabur logam. Bukan Roblox Studio: tidak ada skybox/lighting khas Roblox, tekstur kain 1–2K dengan normal map, dan bevel model.

---

## 2. Gneef — "Old Souls 🪐" (c6WMDv-vQ2c, 2:51, 669K like)
Frame dilihat: 0:00 ruang bayi rumah sakit, 0:51 pria "Gus" malam di hutan, 1:25 astronot di luar angkasa, 2:00 kelas sore hari, 2:34 lorong sci-fi merah "CHAMBER 1". (Thumbnail: astronot + planet oranye + kilatan "snap".)

**Shader/material**
- PBR + post-proses "mimpi" yang lebih kuat dari "Sorry": bloom besar, glow hangat.
- **Kulit plastik:** sama dengan "Sorry" (matte, tafsiran roughness 0,5). Di ruang bayi dagu kepala bayi **menyala oranye** dari pantulan lantai oranye → terlihat seperti SSS; tafsiran: GI kuat + warna jenuh, mungkin subsurface kecil (weight 0,05–0,1).
- **Kaca/akrilik:** boks bayi akrilik transparan (tepi putih-buram, isi terlihat), **gelembung kaca** di dinding dengan pantulan lampu bulat + fresnel di tepi, visor helm astronot (kaca bening dengan highlight garis tipis di tepi). Tafsiran: Principled transmission 1, roughness 0–0,05, IOR 1,45.
- **Rambut:** tiga gaya dalam satu video — (a) potongan low-poly datar oranye (anak), (b) **mesh rambut UGC detail** (rambut menyamping beruntai, ada alur helai di tekstur, kilap garis) pada "Gus", (c) rambut hitam berlapis dengan **highlight merah** (sci-fi). Ini menunjukkan mereka memakai aset aksesori Roblox/UGC apa adanya.
- **Kain:** pakaian astronot = kanvas tenun kasar dengan normal map jelas; hoodie "Gus" = **tekstur shirt Roblox klasik dengan lipatan/kerutan terpanggang** (zip, tali, saku kangguru), sweater Natal **fair-isle** (rusa, salju, pohon) yang terlihat sedikit berkilau di cahaya keras; kasur bayi = kain handuk/quilt halus.
- **Plastik keras:** alat pegangan astronot (krem + hitam) dengan highlight lembut (tafsiran roughness 0,35–0,45); lorong sci-fi = plastik merah semi-gloss dengan gradasi cahaya; lantai lorong memantulkan merah samar (roughness tafsiran 0,25–0,35).
- **Kayu:** dinding wainscot dan meja kelas dengan serat jelas.
- **Emisi:** layar monitor detak jantung (garis hijau 142 / 98%), lampu panel langit-langit putih membakar (bloom besar), papan neon "CHAMBER 1" oranye, LED hijau di panel, bintang di langit, kilau sparkle 2D/3D di ruang bayi.

**Tekstur**
- Resolusi sedang-tinggi; tekstur kain dan kayu terbaca; tekstur shirt Roblox (hoodie) resolusi lebih rendah dari kain buatan sendiri (tafsiran 512–1K).
- Tiling: lantai ruang bayi (ubin besar), dinding sci-fi polos tanpa tekstur (bersih, mengandalkan cahaya).
- Langit malam hutan = pohon realistis gelap (siluet daun detail) → tafsiran: aset pohon foto-realistis atau HDRI malam. Luar angkasa = **starfield padat** (ribuan titik putih ukuran beragam), tafsiran gambar latar atau partikel.
- Wear/grime: rendah (bersih), kecuali hoodie (kotor terpanggang).

**Efek cahaya**
- **Color-coding per lokasi:** ruang bayi oranye-emas, hutan malam biru-hitam, luar angkasa hitam + rim hangat, kelas emas sore (matahari rendah dari kanan), lorong merah monokrom.
- **Bloom besar** pada lampu panel dan neon; **DOF kuat** di foreground (gelembung kaca dan lampu kabur jadi lingkaran bokeh lembut; meja kelas depan kabur).
- Rim light hangat di rambut/helm; GI jelas; bayangan lembut.
- Grain/CA tidak terlihat (kompresi).

**Kepadatan detail**
- Ruang bayi: 2 bayi + 4 boks akrilik ber-kartu nama ("IT'S A BOY! BABY LINDQVIST"), monitor, mural bukit + awan 3D, gelembung, sparkle = ±12 prop.
- Kelas: papan tulis, bendera, wainscot, meja, karpet merah, pintu = ±8.
- Sci-fi: papan neon, pintu bulat, panel dengan LED, tabung merah, stiker hazard kuning-hitam, astronot di dalam = ±8.
- Gerak sekunder: sparkle, debu bercahaya.
- Ekspresi: senyum, tidur senyum, marah (alis tajam, mulut kotak), sedih (mulut ∩), seringai sebelah = ≥5.

**Renderer (tafsiran):** **Blender (Cycles atau Eevee Next) + compositor glare/bloom**. Alasan: transmisi kaca yang benar (boks akrilik, gelembung), bokeh DOF fisik, GI berwarna. Aset karakter/aksesori jelas diambil dari Roblox (rambut UGC, shirt klasik) lalu dirender di Blender.

---

## 3. SensBlox — "The Ocean Pulls Back 🌊" (YC7kiScw35Q, 2:15, 568K like)
Frame dilihat: ±0:03 pantai surut + kapal karam, 0:05 kamar MC (close-up), 0:41 MC duduk di pasir basah, 1:08 cakrawala laut surut + bokeh, 1:35 keluarga di dataran pasir, 1:48 tangga di tebing + ombak kembali, 2:02 kota hujan + pelangi, frame awal gelap: tangga di gua senja.

**Shader/material** — paling "fotoreal" dari 6 video; dunia hampir realistis, hanya tokoh yang Roblox.
- **Kulit/tokoh:** MC = kepala marshmallow putih **matte halus** (tafsiran roughness 0,6–0,7, tanpa specular), wajah decal **gambar tangan** (mata lingkaran garis hitam + pupil titik, mulut garis) — gaya "doodle" yang kontras dengan dunia realistis. Figuran: tekstur shirt Roblox klasik (kemeja garis biru-putih, kaos bola "10"), wajah decal meme kaget.
- **Baju MC:** jaket biru dengan **lipatan/bayangan dicat tangan** di tekstur (gaya ilustrasi, bukan normal map) + rib biru di manset; celana ungu polos matte.
- **Pasir basah:** riak pasir (sand ripples) dengan **displacement/normal sungguhan** (bayangan di tiap riak, mengikuti arah matahari), lapisan air tipis yang **memantulkan langit** (biru di lekukan) → tafsiran roughness 0,05–0,15 di genangan, 0,6–0,8 di pasir kering. Genangan memantulkan tokoh dengan jelas (refleksi cermin — kemungkinan ray-traced/SSR).
- **Batu kerikil:** batu oval abu/cokelat/putih dengan **specular lembut basah** (tafsiran roughness 0,25–0,35), bayangan kontak + pantulan di air. Ratusan kerikil + kerang tersebar (scatter/instancing).
- **Logam berkarat:** lambung kapal karam = karat oranye-cokelat bernoda + cat gelap mengelupas, tetesan/teritip putih di garis air, pagar besi tipis, jangkar + rantai. PBR penuh (metallic campur, roughness tinggi 0,7–0,9 di karat).
- **Kapal kecil:** lambung biru keabuan kusam dengan **teritip/buih putih** di bawah.
- **Tebing:** tebing pasir berlapis (strata vertikal), rumput kering di puncak; di dekat tangga = batu basah dengan **lumut/rumput laut gelap bercak**, noda oranye (karang/lichen). Tekstur foto-scan (tafsiran: Quixel/Poly Haven).
- **Kayu:** tangga kayu lapuk dengan rel biru (cat), papan pecah tumpuk di bawah; **lentera** logam dengan kaca.
- **Air/ombak:** air hijau-toska keruh, **buih putih** bergaris mengikuti arus, ombak menghantam tebing (buih = tekstur/partikel putih lunak), tanpa caustics terlihat. Laut jauh = garis cakrawala biru dengan kilau.
- **Interior kamar:** rak kayu putih dengan **lampu LED strip** di bawah tiap rak (emisi lembut), ratusan kerang/fosil 3D, kotak kayu berpetak berisi kerang, kaca pembesar (gagang hitam, bingkai emas metalik, lensa gelap reflektif), lampu meja biru, buku/papan ungu, gantungan kerang di jendela, karpet pelangi, lantai kayu. Dinding biru tua bertekstur kain.
- **Emisi/bloom:** LED rak, kilau matahari di air; bokeh partikel kuning.

**Tekstur**
- Resolusi tinggi untuk lingkungan (strata tebing, karat, riak pasir, kayu meja terbaca jelas). Tokoh sengaja rendah-detail (flat + cat tangan).
- Tiling: riak pasir sangat teratur di dataran luas (tafsiran: displacement prosedural, sedikit pola berulang di kejauhan).
- Normal/displacement: kuat (riak, tebing, batu).
- Wear/grime: tinggi di lingkungan (karat, lumut, teritip, papan lapuk); bersih di tokoh.
- **Langit:** awan kumulus volumetrik/foto — tafsiran **HDRI foto langit siang** (awan realistis dengan pencahayaan konsisten) + matahari tinggi.
- Kota hujan: rumah dengan atap genteng (tekstur genteng berulang), pohon payung (stone pine) dengan kanopi hijau lunak, kota diulang ke kejauhan (instancing), tanah datar hijau-kuning sebagai horizon (tanpa kabut tebal).

**Efek cahaya**
- Matahari siang keras + skylight biru (bayangan biru dingin, highlight hangat) = pencahayaan langit fisik.
- **Refleksi air** jelas; **AO** di sela kerikil.
- **DOF/bokeh**: frame 1:08 penuh **bokeh bulat kuning** (partikel/kilau pasir di depan lensa) — DOF kuat sebagai efek "momen ajaib". Close-up kamar: latar (rak) kabur lembut.
- **Hujan** = garis putih vertikal motion-blur (partikel), **pelangi** 2D/3D transparan melengkung di atas kota.
- Motion blur kamera di shot cepat.
- Grade: natural, sedikit hangat, kontras sedang; malam/gua senja oranye.

**Kepadatan detail**
- Sangat padat: ratusan kerikil/kerang per frame pantai, 6–8 figuran di dataran (kerumunan kecil dengan jaring ikan), kota puluhan rumah, rak ratusan kerang.
- Gerak sekunder: hujan, ombak/buih, kepiting kecil merah berjalan, partikel bokeh.
- Ekspresi MC: datar, senyum kecil, kaget (mata besar) — decal sederhana; figuran: tertawa lebar, teriak ngeri.

**Renderer (tafsiran):** **Blender Cycles** dengan aset foto-scan + scatter (Geometry Nodes) + HDRI langit. Alasan: refleksi air akurat, displacement pasir, bayangan langit biru, kedalaman ruang besar tanpa artefak layar, bokeh fisik.

---

## 4. Blocko — "Slowpoke 🐢" (iFfrPSpYHaY, 2:14, 547K like, kanal 345K sub)
Frame dilihat: 0:00 dua tokoh di depan rumah (jam angka "4"/"5" di perut), ±0:01 close-up anak kaos garis, 0:27 punggung tokoh dengan kertas "IT", 0:54 gadis sepatu roda + toko "BAKERY", 1:20 tokoh dengan jam "1" dan kotak "70,000", 1:47 kejar-kejaran di jalan pertokoan dengan anjing dan rubah.

**Shader/material** — **paling "Roblox asli"** dari 6 video.
- **Plastik kulit:** kuning-krem/peach **SmoothPlastic** khas Roblox: warna rata, shading lembut, sedikit specular lebar (tafsiran roughness 0,4–0,5). Tidak ada tekstur kulit.
- **Baju:** tekstur shirt/pants **Roblox klasik** (kaos garis oranye-putih, kaos putih dengan kerah, celana cokelat dengan sabuk hitam) — 2D, resolusi rendah-sedang, tanpa normal map; lipatan tidak ada. Baju pink gadis = warna polos dengan garis.
- **Rambut:** aksesori Roblox standar (rambut cokelat beruas, rambut ikat pink + kuncir kuning, rambut runcing klasik) — mesh low-poly bertekstur halus.
- **Wajah:** decal Roblox klasik (mata titik, mulut "o", alis marah satu garis, mulut gelombang takut, mata kaget dengan pupil kecil) — gaya resmi Roblox, bukan gambar tangan.
- **Prop sihir (jam di perut):** cakram logam dengan **cincin emisi hijau/kuning menyala** (bloom kuat), angka digital LCD hijau/biru; versi "rusak" = cincin batu/karat cokelat bergerigi dengan sparkle putih. Ini satu-satunya material "efek" kuat.
- **Hewan:** anjing abu-putih dan rubah oranye dengan mata kartun besar (bola mata 3D putih + pupil hitam + highlight), plastik halus (tafsiran roughness 0,4), gaya mainan.
- **Lingkungan:** dinding siding vinyl abu, bata merah dengan nat (tekstur bata berulang jelas), jendela biru polos tanpa refleksi (kaca = warna biru datar), kerb beton abu polos, aspal gelap dengan noise halus, garis jalan kuning/putih, rumput dengan **tekstur foto + bunga kecil putih** (bukan helai 3D), pohon pinus dan pohon daun standar.
- **Emisi:** jam perut, papan neon merah di ujung jalan.

**Tekstur**
- Resolusi lingkungan sedang (bata, rumput terbaca; siding agak lembut). Karakter rendah (tekstur Roblox 128–512 px, tafsiran).
- Tiling jelas di bata dan rumput; aspal tanpa variasi.
- Normal/bump: hampir tidak ada (bata sedikit). Tidak ada studs.
- Wear/grime: tidak ada; dunia bersih, warna jenuh.
- **Langit:** **gradien biru pekat** tanpa awan (skybox Roblox polos / tafsiran: Atmosphere default dengan Density rendah).

**Efek cahaya**
- Matahari siang + bayangan lembut-tegas (**shadow map**, ujung bayangan agak lembut); bayangan tokoh di kerb.
- AO lemah; GI terbatas (bayangan abu kebiruan netral, tidak ada pantulan warna kuat).
- **Motion blur** kuat (lengan, hewan berlari, debu) + **DOF** di latar (ujung jalan kabur, rumah belakang lunak).
- Bloom pada emisi jam; asap/debu abu di bawah sepatu roda (partikel lembut).
- Grade: jenuh, kontras sedang, cerah "kartun" — tidak ada split-tone.

**Kepadatan detail**
- Jalan pertokoan: ±10 toko dengan papan nama (FABRIC, LAUNDRY, BAKERY), tiang lampu, kanopi merah = padat tapi berulang (modular).
- Gerak sekunder: debu sepatu roda, puing bata terbang (kotak merah kecil), sparkle jam.
- Ekspresi: kaget "o", senyum, marah satu alis, cemberut miring, takut mulut zigzag, teriak — ≥6 (semua dari katalog wajah Roblox).
- Teks di dunia: kertas "IT" berpita di punggung dengan coretan "2nd/3rd/4th grade" (lelucon visual), jam angka.

**Renderer (tafsiran):** **Roblox Studio (Future lighting) direkam/ditangkap**, lalu diedit (motion blur + DOF tambahan di editing atau Moon Animator + plugin). Alasan: material SmoothPlastic, kaca jendela datar tanpa refleksi, langit gradien Roblox, tekstur baju Roblox resmi, bayangan shadow map. Kemungkinan lain: aset Roblox diimpor ke Blender **Eevee** dengan setelan sederhana — tetapi tidak ada GI warna/AO halus, jadi Roblox Studio lebih mungkin.

---

## 5. VoidCast — "You Can Only Say Sorry 10 Times 🙏" (TAYxdugYgzg, 2:04, 287K like, kanal 566K sub)
Frame dilihat: 0:00 tokoh rambut duri hitam di depan rumah siding, ±0:02 tokoh rambut merah jalan di trotoar (angka "0"), 0:37 gadis "Pearl" di padang rumput dekat tiang warna-warni, 1:02 permukaan ungu + pagar kayu, 1:27 "Dad" kepala putih dengan gergaji + papan "1", 1:52 dermaga kayu dengan tiang foreground.

**Shader/material**
- **Plastik Roblox polos (SmoothPlastic)** pada tokoh: kulit pink/cokelat rata, baju warna polos tanpa tekstur (kuning, merah, pink) → tafsiran roughness 0,5, specular rendah. Kaki "Dad" berujung bulat (bevel lebar) dan **lengan R6 dengan tangan berjari** (paket tubuh Roblox).
- **Wajah:** decal Roblox resmi + decal meme (mata melotot, gigi terkatup "grimace", mata miring sinis). Tidak ada specular.
- **Rambut:** aksesori Roblox (duri hitam anime, merah acak-acakan, rambut bob kuning dengan pita pink) — low-poly, tekstur sederhana.
- **Material Roblox 2022 (PBR material set)** jelas terlihat: **Wood** (pagar/tiang kayu dengan serat kasar bergelombang dan normal map, tampak sangat diperbesar di close-up = tekstur tiling skala besar), **WoodPlanks** (dek dermaga), **Slate/Rock** ungu (permukaan berbintik), siding vinyl rumah, **Grass** material dengan bunga kecil (tekstur foto, bukan helai).
- **Pohon:** pohon pinus **low-poly faceted** (batang cokelat faset tajam, daun hijau berlapis kerucut) — gaya model gratis Roblox, flat-shaded.
- **Kaca jendela:** putih buram/terang (tidak ada refleksi nyata).
- Emisi: hampir tidak ada.

**Tekstur**
- Resolusi: tekstur material Roblox ±1K tiling; di close-up (tiang dermaga) terlihat **besar dan lembek** — butir serat tampak terlalu besar untuk ukuran tiang (skala tekstur tidak cocok).
- Tiling: rumput dan dek berulang, tapi dipecah oleh tambalan tanah.
- Normal: ada di Wood/Slate (bawaan material Roblox); plastik tanpa normal.
- Wear: tidak ada.
- **Langit:** gradien biru muda polos, kabut tipis di cakrawala (Roblox Atmosphere), tanpa awan.

**Efek cahaya**
- Matahari siang + **shadow map** lembut (bayangan pohon di rumput, bayangan pagar di dek).
- **Grade ungu/lavender** di adegan rumah (dinding, trotoar dan kotak surat semuanya kebiruan-ungu) — tafsiran: color correction/tint sengaja (bukan bug) untuk mood "pagi".
- **DOF kuat** di foreground (tiang kayu kabur besar di 1:52; daun/objek melayang kabur di 0:37) dan **motion blur** pada daun yang jatuh.
- AO lemah; GI minim.

**Kepadatan detail**
- Rendah-sedang: rumah + 2–3 pohon + kotak surat + mainan (kereta pink); padang rumput kosong dengan barisan pohon berulang. Prop per frame 3–6.
- Gerak sekunder: daun jatuh (motion blur), angka mengambang di atas kepala (UI dunia).
- Ekspresi: datar, kesal sebelah mata, grimace, kaget — ±4–5.
- **Caption:** satu kata putih tebal + **kata kunci merah** ("Zero") dengan garis hitam — beda dari Gneef/Rilo (putih polos).

**Renderer (tafsiran):** **Roblox Studio (Future lighting) + material PBR Roblox**, direkam lalu diberi DOF/blur/grade di editor. Alasan: material set Roblox 2022 sangat khas (Wood, Slate, Grass), pohon low-poly gratis, langit Atmosphere, kaca tanpa refleksi.

---

## 6. Rilo — "Desert World 🏜️" (QF8XEUrnmhI, 2:47, 116K like, kanal 44,6K sub)
Frame dilihat: ±0:17 kilas balik sepia (penunggang kuda/antelop di depan istana), ±0:18 matahari senja + jejak kaki + bendera, 0:50 tokoh menunggangi "hiu pasir" biru, 1:24 close-up genderang + kaki, 1:57 mata makhluk dengan pantulan kota, 2:14 lentera menyala dalam gelap. (Studi grafis sebelumnya: kota senja, kepala kadal raksasa, permadani.)

**Shader/material**
- **Plastik Roblox** pada tokoh: SmoothPlastic matte (tafsiran roughness 0,5–0,6), warna polos (merah, hitam), tekstur baju tipis; rambut gelap mesh low-poly dengan kilap lembut.
- **Kain/kulit prop:** genderang = badan kayu merah dengan tali **tekstur foto kain/rami** (anyaman serat jelas), cincin kuning polos; **resolusi tekstur rendah-sedang** dan sedikit blur.
- **Pasir:** riak pasir sebagai **tekstur + normal halus** (bukan displacement), jejak kaki = decal bulat gelap berulang (seperti stempel), lembut di kejauhan; lantai pasir close-up terlihat kabur/smear (tekstur rendah + DOF).
- **Makhluk:** "hiu pasir" biru tua dengan **bintik emas emisi kecil** + sisik bulat kabur; mata makhluk = iris oranye low-poly + pupil vertikal dengan **pantulan kota tertempel** (komposit/overlay semi-transparan, bukan refleksi fisik). Batu gua di sekitar mata = balok hijau-abu low-poly faceted.
- **Emisi:** matahari bulat (sprite terang dengan halo), lentera = kotak putih emisi kuat + bloom kuning, partikel kotak kuning menyala (bara).
- Bendera kain = mesh tipis dengan gerak (cloth/animasi), tekstur pudar.

**Tekstur**
- Resolusi keseluruhan **paling rendah** di 6 video: tekstur lembek, awan senja terlihat **berpiksel/bergerigi** (skybox resolusi rendah, tafsiran 512–1K per sisi).
- Tiling: riak pasir teratur, jejak kaki berulang sama persis.
- Normal/bump: tipis; tidak ada wear.
- **Langit:** skybox senja buatan (merah muda-oranye → biru keabuan) dengan matahari sprite besar — bukan HDRI foto.
- **Grade kilas balik:** sepia penuh (monokrom cokelat) + **vignette gelap tebal** di sisi frame (pita hitam-cokelat kiri-kanan) = penanda "masa lalu".

**Efek cahaya**
- Backlight senja, rim hangat; ambient ungu-merah muda; kabut atmosfer tipis.
- **DOF kuat** di close-up (lantai depan kabur), **motion blur** di gerak (tokoh menunggang).
- Bloom pada lentera/matahari; tidak terlihat GI warna yang jelas; AO lemah.
- Grade kontras rendah + hitam terangkat (pastel), split-tone hangat/dingin.

**Kepadatan detail**
- Sedang: bendera 3 tiang + jejak, kota bunting (studi sebelumnya), alun-alun dengan penjaga; banyak shot close-up/insert (genderang, kaki, mata) yang menutupi detail rendah.
- Gerak sekunder: bendera berkibar, pasir terlempar, bara melayang.
- Ekspresi: wajah anime (mata hijau, alis tegas) — sedikit varian terlihat.

**Renderer (tafsiran):** **Roblox Studio (Future lighting + Atmosphere + skybox kustom)** atau Blender **Eevee** dengan aset Roblox apa adanya. Petunjuk ke Roblox Studio: skybox berpiksel, decal jejak, tekstur rendah, material SmoothPlastic; post-proses (DOF, blur, sepia, vignette) di editor.

---

## 7. Tabel perbandingan

| | Gneef Sorry | Gneef Old Souls | SensBlox Ocean | Blocko Slowpoke | VoidCast Sorry×10 | Rilo Desert |
|---|---|---|---|---|---|---|
| Renderer (tafsiran) | Blender Cycles | Blender Cycles/Eevee Next + glare | Blender Cycles + foto-scan + HDRI | Roblox Studio Future | Roblox Studio Future + material 2022 | Roblox Studio / Eevee sederhana |
| Shading | PBR, tanpa outline | PBR + bloom besar | PBR fotoreal | Plastik Roblox | Plastik + material Roblox | Plastik + skybox |
| Kulit (rough tafsiran) | 0,5–0,6, matte | 0,5 + GI hangat | 0,6–0,7 matte | 0,4–0,5 | 0,5 | 0,5–0,6 |
| Kain | rajut, flanel, rib handuk, quilt (normal) | kanvas, fair-isle, shirt Roblox | cat-tangan di tekstur | shirt Roblox 2D | warna polos | tekstur tipis |
| Kaca/air | logam kabur | transmisi kaca benar | genangan reflektif, buih | kaca datar biru | kaca putih datar | komposit pantulan |
| Langit | biru cerah / jendela | latar foto/starfield | HDRI awan foto | gradien biru pekat | gradien + Atmosphere | skybox senja berpiksel |
| GI/bounce | kuat hangat | kuat berwarna per lokasi | fisik (bayangan biru) | lemah | lemah | lemah |
| AO/contact | halus | halus | halus | lemah | lemah | lemah |
| DOF | ringan | kuat + bokeh | kuat (bokeh partikel) | sedang | kuat foreground | kuat close-up |
| Motion blur | kuat | ada | ada | kuat | ada | ada |
| Bloom | sedang | besar | lembut | di emisi | minim | di emisi |
| Grade | hangat netral | per lokasi (oranye/biru/merah) | natural | jenuh kartun | tint lavender | pastel, sepia kilas balik |
| Prop/frame | 10–15 | 8–12 | puluhan–ratusan | 6–10 (modular) | 3–6 | 4–8 |
| Ekspresi teramati | ≥6 | ≥5 | 3 MC + 2 figuran | ≥6 | 4–5 | 2–3 |
| View/like | 21 jt / 523K | — / 669K | 38 jt* / 568K | — / 547K | 17 jt* / 287K | 4,3 jt / 116K |
\* angka view dari studi grafis sebelumnya.

**Kesimpulan jujur:** realisme material **tidak** menentukan view: Blocko dan VoidCast (Roblox Studio polos) setara jumlah like dengan Gneef. Yang sama di semua 6: (1) tokoh blocky + decal wajah ekspresif, (2) DOF/motion blur sebagai "sinematik murah", (3) satu sumber cahaya utama yang jelas, (4) emisi + bloom hanya pada benda penting (jam, lentera, layar), (5) teks di dalam dunia. Yang membedakan kanal "premium" (Gneef/SensBlox): GI hangat, kain bertekstur dengan normal map, AO halus, kepadatan prop, langit HDRI.

---

## 8. Resep shader/tekstur untuk kita (Blender → GLB → Three.js)

Target: gaya **Gneef + SensBlox** (kanal dengan view tertinggi per video) tetapi realistis untuk pipeline kita. Nilai Principled BSDF Blender 4.x; padanan Three.js `MeshPhysicalMaterial`. Semua nilai = titik awal dari pengamatan (tafsiran), cek dengan render sampel 4 dtk berdampingan dengan frame referensi.

### 8.1 Material (Blender Principled BSDF)
| Bahan | Base / Roughness / Metallic | Lain | Tekstur |
|---|---|---|---|
| **Kulit plastik Roblox** | krem `#F1C39C` atau warna tokoh / **0,50** (rentang 0,45–0,6) / 0 | Specular IOR Level 0,4; Coat 0; Subsurface Weight 0,05, Radius (1,0,0,0,4,0,2), Scale 0,05 (hanya untuk "glow" hangat di ujung lengan — opsional) | tanpa tekstur; noise warna ±3% skala besar |
| Rambut mesh potongan | warna rambut / 0,38 / 0 | Coat 0,25, Sheen 0,2, Anisotropic 0,6 (sudah di `build-arka.py`) | gradasi akar→ujung (vertex color) |
| Decal wajah | tekstur wajah / 0,6 / 0 | Alpha blend di atas kulit; **tanpa specular sendiri** | 1K per ekspresi |
| **Kain rajut (sweater)** | albedo pola rajut / **0,85–0,92** / 0 | Sheen Weight 0,3, Sheen Roughness 0,5; Normal map strength 0,6–1,0 | pola cable-knit 2K tiling 4–6×, AO terpanggang |
| Flanel/denim | albedo kotak/denim / 0,85 / 0 | Sheen 0,15; Normal 0,4 | 1–2K, pudar di lutut/siku |
| Handuk/selimut rib | albedo / 0,95 / 0 | Normal 1,0 (rib terlihat) | 2K |
| **Batu/tebing** | albedo foto-scan / **0,85–0,95** / 0 | Normal 1,0 + Displacement (Cycles: Displacement & Bump, midlevel 0,5, scale 0,05–0,1 m) | ambientCG 2K; variasi warna ±15% |
| Batu basah/kerikil | albedo / **0,25–0,35** / 0 | Coat 0,3 (rough 0,1) untuk lapisan air | scatter Geometry Nodes |
| Kayu varnish | albedo serat / 0,45–0,55 / 0 | Coat 0,2 | 2K |
| Logam stainless | `#BFC3C7` / 0,35–0,45 / 1 | Anisotropic 0,3 | goresan halus |
| Karat | albedo karat / 0,75–0,9 / 0,3–0,6 (mask) | | 2K + mask cat terkelupas |
| **Air laut/genangan** | `#2F6F6A` / **0,02–0,08** / 0 | Transmission 1,0, IOR 1,333; Normal dari Noise/Wave (strength 0,2); buih = mask putih rough 0,9 | |
| Pasir basah | albedo pasir / 0,15 di lekukan, 0,7 di punggung riak (mask dari displacement) / 0 | Displacement riak (Wave Texture bands, scale 6–10) | |
| Kaca/akrilik | putih / 0,0–0,05 / 0 | Transmission 1, IOR 1,45; tepi Fresnel | |
| Emisi (lentera, layar, jam) | — | Emission Strength 5–20 (Cycles) / 2–6 (Eevee) | |

### 8.2 Dunia dan render
- **World:** HDRI Poly Haven (`kloofendal_48d_partly_cloudy_puresky` siang, `kloppenheim_02` malam) **strength 0,8–1,2** siang, 0,1–0,3 malam + Sun lamp 3–5 (siang) sudut 0,5–1° (bayangan tegas berpinggir lembut seperti Gneef).
- **View transform:** AgX "Medium High Contrast" (eksterior) / "Punchy" (interior) — sudah §17.3.
- **Cycles (rekomendasi untuk master):** 64–128 sampel + denoise OIDN (albedo+normal), adaptive threshold 0,02–0,045, bounces 8/4/4 (diffuse 4 penting untuk GI hangat Gneef), caustics off, motion blur shutter 0,5, persistent data.
- **Eevee Next (cadangan cepat):** Raytracing on (method Screen-Trace, resolusi 1/2), Fast GI on, AO distance 0,5 m, Shadows ray count 2, Volumetrics on untuk kabut tipis, motion blur 0,5, bloom lewat compositor Glare.
- **AO:** Cycles sudah alami; Eevee AO distance 0,3–0,5 m, faktor 1,0.
- **Bloom (compositor Glare):** Fog Glow, threshold **0,85–1,0**, size 7–8, mix −0,7…−0,5 (lembut); hanya emisi yang menyala. Old Souls: threshold 0,7 untuk adegan "mimpi".
- **DOF:** f-stop **2,8–4** di close-up (latar lunak seperti Gneef), f/1,4–2 hanya untuk momen ajaib (bokeh partikel SensBlox), WS f/8+ (tanpa DOF). Blade 0 (bokeh bulat).
- Vignette 0,2–0,35, grain 0,02–0,04, CA 0 (kecuali horor).

### 8.3 Padanan Three.js (`MeshPhysicalMaterial`, renderer ACES/AgX)
```js
// tafsiran dari studi 23 Des 2026; uji di sampel 4 dtk
export const MATS = {
  skinPlastic: { color: '#F1C39C', roughness: 0.5, metalness: 0, specularIntensity: 0.4, clearcoat: 0 },
  hairCut:     { roughness: 0.38, metalness: 0, clearcoat: 0.25, clearcoatRoughness: 0.4, sheen: 0.2, anisotropy: 0.6 },
  faceDecal:   { roughness: 0.6, transparent: true, alphaTest: 0.5, polygonOffset: true, polygonOffsetFactor: -1 },
  knit:        { roughness: 0.9, sheen: 0.3, sheenRoughness: 0.5, sheenColor: '#ffffff', normalScale: [0.8, 0.8] },
  flannel:     { roughness: 0.85, sheen: 0.15, normalScale: [0.4, 0.4] },
  stone:       { roughness: 0.9, normalScale: [1, 1], aoMapIntensity: 1 },
  wetPebble:   { roughness: 0.3, clearcoat: 0.3, clearcoatRoughness: 0.1 },
  woodVarnish: { roughness: 0.5, clearcoat: 0.2, clearcoatRoughness: 0.3 },
  steel:       { color: '#BFC3C7', roughness: 0.4, metalness: 1 },
  water:       { color: '#2F6F6A', roughness: 0.05, transmission: 1, ior: 1.333, thickness: 1.5, attenuationColor: '#1E5C57', attenuationDistance: 2 },
  glass:       { roughness: 0.02, transmission: 1, ior: 1.45, thickness: 0.05 },
  emissive:    { emissiveIntensity: 2.5 }, // + UnrealBloom threshold 0.9
};
// Lingkungan: scene.environment = PMREM(HDRI) dengan envMapIntensity 0.8–1.0 (siang), 0.2 (malam)
// Post: GTAOPass (radius 0.5, distanceExponent 1, thickness 1) ; UnrealBloomPass(strength 0.3–0.6, radius 0.5, threshold 0.9)
// BokehPass hanya close-up (aperture 0.0007–0.002, maxblur 0.008) ; motion blur subframe 4–8
```
Catatan ekspor GLB: glTF mendukung `KHR_materials_sheen`, `_transmission`, `_clearcoat`, `_ior`, `_volume`, `_specular`, `_anisotropy` → Principled BSDF Blender terekspor ke nilai di atas. **Subsurface dan displacement tidak terekspor**: di Three.js ganti SSS dengan warna emisi kecil hangat (emissive `#ff8866` intensitas 0,03) atau abaikan; displacement dipanggang jadi normal map (Bake → Normal) sebelum ekspor.

---

## 9. Perbandingan dengan QUALITY_SETTINGS.md dan STYLE_GUIDE.md — konflik

| # | Aturan kita sekarang | Temuan studi | Usulan |
|---|---|---|---|
| 1 | QUALITY "Bahan Blender": `PLASTIK = roughness 0.35, specular 0.5` untuk kulit, rambut, sepatu | Kulit di 6/6 video **matte, tanpa titik specular** (tafsiran 0,45–0,6); STYLE_GUIDE (bagian Gneef) sendiri menulis ±0,42; `charlib.js` 0,42; `build-arka.py` kulit 0,5 | **Konflik**: pisahkan — kulit 0,5 (0,45–0,6), rambut 0,38, sepatu/plastik keras 0,35. Ubah QUALITY setelah render sampel A/B. |
| 2 | QUALITY `KAIN = roughness 0.85, normal_strength 0.6` | Cocok untuk flanel/denim; rajut & rib butuh normal 0,8–1,0 + sheen 0,3 | Tambah baris `RAJUT` (0,9, normal 0,8–1,0, sheen 0,3) — melengkapi, bukan bentrok |
| 3 | STYLE_GUIDE §10.1 lapis 3: "variasi noise warna ±10–35%, roughness ±0,15–0,2" untuk **setiap** permukaan | Gneef/SensBlox: kulit dan baju tokoh **bersih tanpa noise**; noise/wear hanya di lingkungan | Kecualikan kulit/decal/rambut tokoh dari noise (≤ ±3%); aturan tetap untuk set |
| 4 | STYLE_GUIDE §4 DOF "fokus selalu di subjek, aperture ±0,0007" (semua shot) + LOOKS `malam` DOF di semua shot | 4/6 video memakai DOF kuat tapi hanya di close-up/insert/foreground; WS tajam (SensBlox, Gneef) | Sejalan dengan §17.2 (DOF ≤ ±20% shot): DOF hanya close-up + momen ajaib; `malam` ikut aturan ini |
| 5 | QUALITY LOOKS bloom threshold 0,7–0,9; §4 threshold 0,93 | Bloom hanya pada emisi di 6/6; Old Souls memakai bloom besar untuk "mimpi" | Tidak bentrok; tambah catatan: bloom besar (threshold 0,7) hanya untuk adegan mimpi/surga |
| 6 | QUALITY "Efek: lantai mengkilap" + §10.3 lantai basah roughness 0,15–0,3 | Gneef dapur: lantai keramik **matte** (0,5–0,6); kilap hanya di genangan/air (SensBlox) | Lantai kilap hanya bila cerita butuh (koridor sekolah, malam basah); default lantai interior 0,5 |
| 7 | Grade §4: "saturasi ×1,12, kontras ×1,08" global | Gneef Old Souls memakai **warna kunci per lokasi** (oranye, biru, merah); VoidCast tint lavender; Rilo sepia untuk kilas balik | Tambah: **kilas balik = sepia + vignette tebal** (Rilo) dan satu warna kunci per lokasi. Tidak bentrok dengan LOOKS |
| 8 | §10.2 "dinding terang ... albedo dinding ≈ 0,35" | Gneef interior siang: dinding krem terang (albedo ±0,6–0,7) memantulkan GI hangat ke kulit | Aturan 0,35 hanya untuk adegan **satu lampu malam**; interior siang boleh albedo 0,6–0,7 (justru sumber bounce hangat) |
| 9 | QUALITY "baju bertekstur (flanel, denim)" + §18.3 "render sederhana pun 17–40 jt" | Terkonfirmasi: plastik polos Roblox (Blocko/VoidCast) tetap viral | Tidak bentrok; realisme material = nilai tambah, bukan syarat |
| 10 | QUALITY Cycles W10 "16 sampel, bounces 6/3/2" (§17.3) | GI hangat Gneef butuh diffuse bounce ≥ 4 agar warna dinding sampai ke kulit; 16 sampel + denoise di kain rajut cenderung "lumer" | Usul: 64 sampel (bukan 16) untuk shot close-up kain; bounces 8/4/4. Shot WS boleh 16–32. Perlu uji waktu render 4K60 |

**Tidak ada perubahan file repo dalam tugas ini** (hanya catatan ini). Semua angka material = tafsiran visual dari stream terkompresi; verifikasi dengan render sampel 4 dtk berdampingan sebelum mengubah QUALITY_SETTINGS.
