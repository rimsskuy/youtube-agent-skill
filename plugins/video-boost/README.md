# video-boost

Skill pihak ketiga pilihan untuk pipeline video Roblox AI (Blender → GLB → Three.js → Remotion/HyperFrames → ffmpeg, suara ElevenLabs). Dipilih 23 Des 2026 dari papan peringkat skills.sh / claudeskills.info, lalu dicek isinya satu per satu.

## Pasang

```
/plugin install video-boost --marketplace rimsskuy/youtube-agent-skill
/plugin install remotion-skills --marketplace rimsskuy/youtube-agent-skill
```

`remotion-skills` ditarik langsung dari repo resmi `remotion-dev/skills` (tidak disalin ke sini karena memakai lisensi Remotion sendiri).

## Isi (36 skill)

| Kelompok | Skill | Sumber (commit) | Dipakai untuk |
|---|---|---|---|
| HyperFrames (HTML → video) | hyperframes, hyperframes-cli, hyperframes-registry, media-use, reverse-any-video, style-sampling, motion-doctrine, seam-craft, cut-the-curve, captions-overlay | heygen-com/hyperframes `018e93a`, Apache-2.0, 36,5 rb bintang | gerak kamera dan transisi mulus, ±450 blok siap pakai, caption overlay, musik/SFX, membongkar video viral jadi proyek yang bisa diedit |
| 3D | blender | digitalsamba/claude-code-video-toolkit `b8e01af`, MIT | karakter rig, akting per kata narasi, cek kamera; jalan penuh butuh repo toolkit-nya di-clone (`tools/blender_render.py`) |
| three.js | threejs-fundamentals, -animation, -lighting, -materials, -textures, -geometry, -loaders, -asset-pipeline, -postprocessing, -shaders, -performance | CloudAI-X/threejs-skills `208aaaf`, MIT | pencahayaan, bayangan, bloom/DOF, animasi skeletal, kompres GLB |
| Edit & render | ffmpeg, moviepy, video-design | digitalsamba/claude-code-video-toolkit, MIT | konversi, mix audio, teks di atas klip, tata warna dan tipografi 9:16 |
| Edit & render | video-editing, short-video-distribution | affaan-m/ecc `40de59a`, MIT | struktur potongan, distribusi Shorts/TikTok/Reels |
| Suara | text-to-speech, sound-effects, music, speech-to-text, voice-isolator, voice-changer | elevenlabs/skills `0b96c47`, MIT (resmi ElevenLabs) | narasi, SFX di kata aksi, musik, transkrip untuk caption, bersihkan suara |
| QA & riset | watch | bradautomates/claude-video `03ceb42`, MIT | Claude "menonton" video (frame + transkrip) untuk QA hasil render dan riset video viral |
| QA & riset | baoyu-youtube-transcript | JimLiu/baoyu-skills `bf1ff07`, MIT | ambil transkrip, subtitle, thumbnail YouTube |
| QA & riset | youtube-stats | digitalsamba/claude-code-video-toolkit, MIT | performa video yang sudah tayang |

Lisensi asli ada di `third-party-licenses/`.

## Sengaja tidak diambil

- inference-sh (ai-video-generation, remotion-render, ai-avatar-video): butuh CLI dan kredit inference.sh berbayar.
- runcomfy, pexo, seedance2-api, ltx2, runpod: butuh API/GPU berbayar.
- slack-gif-creator, figma, slideshow, changelog-video: tidak relevan untuk video cerita.
- text-to-lottie: butuh pemutar Skia Skottie lokal.

## Catatan

- Skill ElevenLabs memakai API key; di Claude juga ada konektor ElevenLabs.
- Skill hyperframes juga mungkin sudah terpasang sebagai plugin HyperFrames resmi; namanya berbeda awalan (`video-boost:` vs `hyperframes:`), jadi tidak bentrok.
- Untuk memperbarui: clone ulang repo sumber dan salin folder skill yang sama.
