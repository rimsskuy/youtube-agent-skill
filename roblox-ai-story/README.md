# roblox-ai-story

Renderer video cerita AI bergaya Roblox ("In this world...") untuk TikTok, Reels, dan Shorts.
Semua dibuat dengan kode: Three.js, lalu headless Chrome, lalu ffmpeg. Tidak memakai kredit video AI.

- **STYLE_GUIDE.md**: aturan hook, karakter, lingkungan, cahaya, kamera, caption, dan audio. Baca ini dulu sebelum membuat video baru.
- `scene.js`: dunia 3D, karakter, dan adegan.
- `render.mjs`: render frame menjadi MP4.
- `build.py`: menyusun timeline, caption, mix audio, dan video final.
- `script/`: naskah dan timeline cerita pertama, "The Village Where You Die Twice".

```
npm install
python3 build.py 1 narasi-leo.mp3 suara-nenek.mp3 output.mp4
```
Butuh: Node 20+, Google Chrome, ffmpeg (dengan libass), font Archivo Black dan Anton.
