---
name: yt-roblox-story
description: >-
  Make a Roblox-style AI story video ("In this world..." / "In this town..." format)
  for TikTok, Reels and Shorts, rendered with code (Three.js + ffmpeg) in the owner's
  established look. Use for "make a roblox story", "video cerita roblox", "AI roblox
  story", "in this world video", or a Part 2 of an earlier Roblox story.
---

# yt-roblox-story

**Step 0, every time (owner's rule, 19 Dec 2026):** research is added by both regular Claude chat and Claude Duet (scheduled task "Riset terus video Roblox AI", 4x a day). Before using these files, run `git fetch origin` and merge into `claude/roblox-ai-story` any branch that adds Roblox research (`roblox-ai-story/riset/`, `RISET_*.md`, rule changes in PLAYBOOK/STYLE_GUIDE/QUALITY_SETTINGS/SKILL) and is not merged yet; also read the owner's memory note for the project. Measured numbers in `riset/` win over older visual impressions.

**Newest research, read first (19 Dec 2026): `roblox-ai-story/riset/README.md`.** 33 YouTube videos
(2.8–44M views) and 20 TikTok videos (4–113M) dissected line by line, plus measured motion, pitch and
pauses. It holds four detailed guides that every new video must follow:
`riset/NASKAH.md` (script), `riset/NARASI_INTONASI.md` (voice and intonation),
`riset/ANIMASI_KAMERA_MODEL.md` (animation, camera, model shapes, light) and `riset/TIKTOK.md`.
Gates from it (a video that fails one is not finished):
- **Motion:** in-shot motion p50 ≥ 6 and still frames ≤ 12%, measured with
  `python3 roblox-ai-story/riset/cmp/metrics.py out.mp4` on the 4-second sample and the preview.
  Top YouTube median is 8.3 / 6%; Pedang Terkutuk v3 measured 1.6 / 32% (that is why it looked stiff).
  Every shot has a moving camera (push-in, dolly, orbit, follow) plus handheld noise and spring lag;
  every character breathes, blinks every 2–6 s, shifts weight every 3–6 s, moves with anticipation,
  overshoot and overlapping hair/accessories, with random phase per character (code in the guide).
- **Frame 0 moves and shows the world rule** (no still first frame; at most one cut in 1.5 s).
- **Voice:** ~270 words/min (Indonesian: 5.5–6.5 syllables/s), sentence-end pauses 0.45–0.6 s,
  at most three pauses ≥ 0.8 s (after a shock number, a punchline, before the last line);
  pitched-up narrator; short sentences with the key word last; 3–5 short character voices for
  comedy/adventure; villains speak calmly. Ask which voice source to use first (owner rule).
- **Script:** rule + exception ≤ 3.5 s; one world-building technique; at least two plant/payoffs;
  turning point at 35–47%; a twist that flips the rule's meaning; bookend line or story-themed CTA.
- **Models:** rounded (beveled) blocky bodies, textured clothes, readable silhouettes, dense
  "built per place" sets with props; every noun the script names is on screen.
`roblox-ai-story/RISET_ANIMASI_HD.md` (another 19 Dec study of 20 videos) agrees on lighting, model
shape and idle life; on the camera, the measured data here says top videos are almost never fully
still (median 6% still frames), so a fully locked shot is only for a short deliberate beat (≤ 1 s)
and subtle handheld noise is allowed in every shot.
Where these differ from older notes below, the 19 Dec guides are newer and win (for example the
older "no pauses at all" becomes "pauses only at the three key moments").

**Required reading, and the default look for every new video:** `roblox-ai-story/RISET_ANIMASI_HD.md` (wins on animation, framing, lighting, model shape: idle breathing + blinks, pose-to-pose with anticipation/overshoot/overlap, neutral daylight with no global orange tint, face close-ups at most 15%, dense bevelled props, hook with 5-8 visual examples + narrator promise + emotional stake) and `roblox-ai-story/QUALITY_SETTINGS.md`
(Dec 2026 research, 351 Shorts with 1M+ views): 4K60 master (2160x3840), three lighting looks
(`cerah`, `hangat`, `malam`), a big face on screen within the first second, Montserrat 900 captions,
voice pitch `asetrate=48000*1.12` then `atempo=1.07`, and the 7-step story formula. Where it differs from
an older rule, both stay valid as options and QUALITY_SETTINGS.md is the newer one (comparison table in
`STYLE_GUIDE.md` §0).

The renderer, the style guide and the first finished story live in this repo at
`roblox-ai-story/`. Read `roblox-ai-story/STYLE_GUIDE.md` **before** writing a script or
touching the scene, because it records the look the owner approved: graphics, lighting,
3D models, camera rhythm, captions and audio. `roblox-ai-story/RESEARCH.md` holds the
evidence behind it: nine viral TikTok Roblox stories (Dec 2026) with views, hooks, twist
types and visual presets.

Non-negotiables from that research:
- Hook = impossible world rule + three quick examples + "…except me", inside 5 seconds.
- Child narrator (7–16) who states name and age; specific numbers; a twist seeded early.
- Climax at night; twist on the last line; end on a cliffhanger and "Part 2".
- Pick the lighting preset by genre (STYLE_GUIDE §4). Death, horror and mystery stories
  default to the moonlit-horror preset. Light follows the emotional arc.
- Story beats views more than graphics: never trade a sharper script for prettier frames.

**The channel MC ARKA stars in every video** as the narrator ("me"): load him with `await makeArka()` (Blender model `mc-arka/arka.glb`, 26 face decals) from `roblox-ai-story/mc-arka/arka.js` and follow `roblox-ai-story/MASCOT.md` (locked look: navy hair with hidden teal layer, two "//" hair pins, deep teal hoodie; catchphrase "Noted." once per video, `pinTap` gesture, his face big on screen in the first second, AI-video prompt block). Change the story around him, never his look. Bimo (`MASCOT-BIMO.md`, `mascot.js`) is archived and only used for old episodes.

**Start with `roblox-ai-story/PLAYBOOK.md`.** It merges all research into five proven
sub-genres (epic/monster "In this town", absurd-comedy "In this town", secret identity at
school, crush-POV IG shorts, "In this world" romance series with A/B choices), a hook bank,
a fill-in script template, tempo numbers per sub-genre, recurring visual devices and three
production routes. Pick the sub-genre first, then fill the template.

Tempo targets from `roblox-ai-story/DEEP_RESEARCH.md` (measured on 11–101M-view videos).
The first remake felt weak mainly because it missed these:
- 230–270 words per 60 s; 3.8–4.5 words/s while speaking; voice covers ≥ 90% of runtime.
- ElevenLabs voice sped up ~1.3× with a slight pitch lift; flat, deadpan delivery; no "..." pauses.
- Average shot 1.0–1.4 s (horror up to 1.5 s). Never 2.4 s.
- One signature sound or word repeated 3–4 times; rhythmic beat music at about −10 dB that
  drops out for the one silent beat after the win or twist.
- End on a last-line twist, a callback, or a cut mid-sentence; no tidy resolution.
- Check every script against these numbers before recording the voice.

## Steps

0. **Read** `roblox-ai-story/riset/README.md` and the four guides; ask the owner which voice
   source to use (ElevenLabs, Google AI Studio in his Chrome, or OpenMontage TTS on his PC).
1. **Script.** Follow the hook structure in STYLE_GUIDE §1: a world rule in the first 3
   seconds, life under that rule, the character, the conflict, the twist, a cliffhanger,
   and a question as the CTA. Write a scene table with time, visual, narration and
   on-screen word. Then run the four-step rewrite from PLAYBOOK §9.3 (stakes = someone to
   root for + what they lose + time; big question; head fake from one real detail; re-hook
   chain of at least 3 loops), keeping every world fact. Read the first two lines aloud: they
   must raise one question.
2. **Voice.** Use ElevenLabs `eleven_v4` with emotion tags. Keep the word timings the
   tool returns, because `build.py` turns them into captions and scene cuts.
3. **Scene.** Copy `roblox-ai-story/` to a working folder. Add or adjust scene
   functions in `scene.js`, reusing `makeChar`, the texture helpers and the lighting
   presets. Do not drop back to sharp-edged boxes, flat colours, or a missing
   sky, shadows, DOF or grade. Build every set in the six layers of STYLE_GUIDE §10.1
   (sizes, shapes, materials, clutter in frame, one practical lamp + MC face key, slow push-in).
   Write every important motion as numbered lines with `directed.js` (anticipation, one-gravity
   fall, squash 15% hold 7 frames, 20 px shake, dust ring, near-first hop ripple, 1 s crouch,
   follow-through on hoodie strings and hair pins). Read `mc-arka/NOTES.md` (Fix/Keep) first
   and add what the owner says after each video.
4. **Check motion**: render the 4-second sample, run `riset/cmp/metrics.py`, and fix the
   animation until in-shot motion p50 ≥ 6 and still frames ≤ 12% (see `riset/ANIMASI_KAMERA_MODEL.md` §7).
5. **Check stills** for every scene with `node render.mjs stills 24 "t1,t2,..." tl.json`
   and fix any shot where an object hides the subject.
6. **Render and build** with `python3 build.py <take> narration.mp3 second-voice.mp3 out.mp4`.
7. Deliver the MP4 directly to the owner. He does not want to go looking for files.
8. **Prepare three native uploads** (YouTube Shorts, TikTok, Instagram Reels) from the same clean
   4K60 file, no other app's watermark. Give the owner one title per platform = either the world rule as a
   sentence or a short noun + one emoji ("The Granter 🧞"; both proven 9–16M, PLAYBOOK §10.11), never a copied
   viral title, 2–5 hashtags, and for TikTok a caption question that uses a story detail. After ~8 Shorts, also
   prepare an own 10–40 min YouTube compilation (PLAYBOOK §10.12).
   The same video got 1.4M on TikTok and 10.77M on Instagram (`riset/continuous/2026-12-19-batch2-tiktok-instagram.md`),
   so never judge an idea from one platform. If a video takes off, make the sequel within 1–3 days.

### Per-scene check from Reels research CR1–CR13 (PLAYBOOK §9, STYLE_GUIDE §10)
- TIMING: anticipation before every big action, follow-through after, a hold after impacts.
- LIGHT: one warm key, the rest in shadow; MC face has its own motivated key; rim light separates MC.
- SOUND: a hit on every contact; a 0.3–0.6 s silence before the jump, reveal or twist.
- SET: closed room, clutter inside the frame, bevelled edges, noise in colour and roughness.
- PRACTICE REFERENCE: `riset/continuous/2026-12-20-praktik-cr-arka.md` shows every Reel technique done on Arka (jump with anticipation + sound, rig clips, 6-layer room, styles, wet street, studio). Reuse `uji-cr/praktik/arkalib.py` for Blender work and `mc-arka/arka.meshopt.glb` (needs MeshoptDecoder) for Three.js.
- NEW CHARACTER: character sheet first (6-colour palette, front/side, exploded view), self-score and loop 2–3 times,
  rig, then an HTML viewer of all poses/expressions for QC; keep a NOTES.md with Fix/Keep.

### Script checklist from continuous research (PLAYBOOK §8, check every item before recording)
- Pick the format: micro (7–15 s), short (39–56 s) or story (100–177 s, must be > 60 s to earn on TikTok).
- Pick ONE narration style: fast (270–295 wpm, ≤ 3 pauses ≥ 0.9 s after a shock number, joke or tense time)
  or punchline (175–210 wpm, ~1 s pause right after every onomatopoeia line, joke or reveal, flat delivery).
- Hook: world rule ≤ 3.5 s + MC exception (total ≤ 4.3 s), or the rule revealed piece by piece with rising stakes;
  frame 0 already moving and showing the biggest stake from the end without spoiling it.
- World: one technique (rarity ladder, colour legend, class list, three-step escalation with an absurd third,
  concrete drawable consequences, exact numbers); a hard rule planted for the climax; a second rule may open at 30–35%.
- Write character/monster descriptions in the narration as 3D model specs (size, colours, face, limbs, prop).
- At least 2 plant-payoffs, target 4 (hide one in the middle of a 3-item list; reverse a planted line's speaker;
  pay a phrase off literally; pay the opening joke at the climax; combine two plants into the MC's plan; turn the
  MC's weakness into the weapon); a story-format epilogue pays every plant off in one sentence each.
- Turning point at 31–37%; twist at 55–60% or the last line (closest person as the secret, misunderstood monster,
  rule loophole, loop twist, hidden ally).
- Ending: bookend paraphrase, identity line, joke callback, last-line twist, Part 1 cliff, or a themed CTA question.
- Visuals: in-world text in many shots, a prop for every concrete noun said, a glowing floor circle for the rule's
  forced action, keyword caption colour = colour of the named thing.
- Never: adult innuendo with a naive kid narrator, swearing, gore, or copying another creator's lines.

### Batch 4 checklist (PLAYBOOK §10, STYLE_GUIDE §11 — check every item too)
- Third narration style allowed: story-dialogue 235–260 wpm (short quoted lines, first person). Never slow the
  voice to fill time; add story instead.
- Someone the MC risks something for is named in lines 2–4, with what can be lost and a deadline.
- Main twist at 60–80% of a 100–150 s story (optional second twist at 85–95%); twist uses the world rule against
  its owner or makes it run backwards; the solution comes from a planted object or line.
- A one-word refrain repeated on every failure/victim (best if it turns from funny to sad); an antagonist
  catchphrase 2–3×; Arka's "Noted." 1–2×.
- 3–6 failed tries, one setup line + one break line each, 1–3 of them current memes; a numbered ladder if the rule
  has a scale; the twist's secret planted 3 times in different ways.
- Last line = the rule phrase or a planted line with a new meaning.
- Micro option: title = rule = line 1, two absurd escalations, MC tries the loophole, rule runs backwards, a comment
  CTA that is part of the rule. Optional wordless POV format (≤ 40 s, one repeated reaction sound) for reach only.
- Acting/QA: planted feet, eyes lead head by 3–6 frames, every character reacts every line, half the shots face
  close-ups, cut ~1.5 s, CONSTANT keys at cut frames, whoosh on cuts + pop on actions, single test frames checked
  by numbers (camera in wall, face hidden, overlap, sliding feet), preview every 6th frame before the full render.

### Batch 5 checklist (PLAYBOOK §11, STYLE_GUIDE §12 — check every item too)
- Format E option (~150 words, <45 s): rule = title = line 1 (everyday habit tied to a visible change) → two
  examples with rising numbered cost → the extreme person ("Not once.") → "Well, except one time." + a childhood
  flashback with one small visible object → the rule goes off in public with a big number, "Everyone gasped." →
  a 2–4 word last line from another character that flips the meaning. Search YouTube first so the rule is unused.
- Every cut and every action lands on its spoken word (word timings from STT); number pop-ups appear on that word.
- Narrator pitch chosen by mood: the ×1.12 factor is only a start; measure base F0, pick the factor that lands in
  the band (comedy 224–250 Hz, heartfelt 190–207 Hz, dark 168–186 Hz), measure F0 and wpm of the final file.
- Quirky track until the flashback, soft piano from the flashback on; check music energy in the voice band;
  music ~12 dB under the voice with ducking; SFX on the action word.
- Frame 9:16 by the width that must fit; three.js colour management on; contact sheet of 15–20 stills before render;
  flicker check and a small phone copy after.
- Monetisation safety before upload: one-sentence summary must not match any of the last 10 videos (change
  situation AND outcome); setup-problem-payoff; Arka's own voice/jokes; keep script, project file and voice file as
  proof; no clone channels, no re-uploads, no Roblox logo. From 1 Feb 2027 Shorts-only YPP needs 20M qualified
  Shorts views/90 days for new channels (10M to keep Shorts revenue), so keep long videos/compilations too.

### Batch 6 checklist (PLAYBOOK §12, STYLE_GUIDE §13 — check every item too)
- Anti-saturation: the video has one thing only we have (Arka, our own narrator voice, our own opening line, 6-layer realism). Never the stock Fish Audio "Roblox Rant" voice or the "In This Town music" track as-is.
- Idea check before writing: 10 ideas (strange rule + one kid + twist), each checked against big channels' titles (Gneef, Xenost, Sensbloxx, R6Rants) and a YouTube search; drop ideas that exist.
- At least one of EMOTION (real-life stake: grandparent, parent, friend, pet), IDENTITY (Arka's opening, "Noted.", pinTap), LOOP (key object faintly visible from the first shots, revealed at the end → rewatch).
- Script approved before voice; one-sentence stake test passes; ~120 words for 45–60 s.
- Camera: close-up when something hits, wide when the world matters; orbit/follow/crane/quick zoom, never the same move twice in a row; follow moving characters and swing round when they turn; never below the floor or inside a body; small handheld shake; effects never aimed at the camera.
- Proof sheet of one still per shot checked (empty, too dark, floating, camera behind a wall) before the full render; full render in a resumable background process.
- Light/face: no grey skin (light too strong), no blue bloom glow, angry = inner brows down, laugh shows teeth.
- No long pauses (~0.1 s between words except planned beats); captions match the audio words.
- Upload: one good video a day; ≥3 h apart if more; no popular song baked into the file.

### Batch 7 checklist (PLAYBOOK §13, STYLE_GUIDE §14 — check every item too)
- Format F script follows the 10 SensBlox beats: "In this world…" → "You see," 2–3 visual examples → one small joke → "And there's only one rule." → "But here's the weird part." omen → "My name is Arka." + weakness/loser hobby + nickname → planted object/line from a parent or grandparent → disaster where every strong power fails → twist that explains the omen (~50–60%) → weakness/planted object saves everyone; parent at the critical second; ending flips the nickname / turns the object into a ritual / turns the secret into pride.
- The omen is paid off by the twist; the useless power is the only thing that works.
- Epic world-story tempo: 185–210 wpm, ~400–440 words for ~2:00, 6–8 words per sentence, one style per video.
- Title: 3–6 words + exactly 1 emoji (world rule/event); no all-caps drama titles.
- Arka names himself every video; plan videos as a series in one world.
- Rehook about every 10 s.
- Word timings before animation; no key on a cut frame; camera on the side the character faces; rider and ridden share keyframe type; a fill light per character, warm key; first 40 s approved before the rest; 3 stills per shot in the proof sheet.

### Batch 8 checklist (PLAYBOOK §14, STYLE_GUIDE §15 — check every item too)
- Premise is a dystopian town rule + moral dilemma, or a power with a numeric limit, or "Ever since <Name> was a kid, he/she could…"; death/loss signs score best.
- Social conflict or betrayal lands before second 5.
- Twist at 60–77% of the runtime.
- Mission text (≤5 words, top of frame) appears when the conflict starts and leaves when the goal is reached.
- A serialised episode ends with a dilemma question to the viewer.
- Supporting characters use fixed universe names across videos.
- A split town gives each zone its own palette and weather; deadpan Arka only 1–2 times per video.

### Batch 9 checklist (PLAYBOOK §15, STYLE_GUIDE §16 — check every item too)
- Pick the format on purpose: E (<45 s), F (~2 min, 10 beats), "In this town" (60–100 s), or G (2:15–2:58, 7 beats, 650–790 words at ~260–290 wpm, "You see," within 10 s, first reveal at 26–45%, 2–3 escalation steps). Always under 3:00.
- Format G title: 1–3 words + 1 emoji; world series use "<Thing> World"; never another channel's title or premise.
- One-element world with at least 1 scale shot (creature 5–20× the character's height) and 1 sunset shot riding toward the horizon.
- One sentence per shot; change prop, action or location every 1–2 sentences; visible action, not feelings.
- Hard scenes (mirrors, crowd fights) become reaction close-ups + sound; cut right after the twist.
- The camera moves slowly in every shot; no static shots.
- (Optional A/B test) small white centred caption at 55–60% height vs our default.

## Notes

- ElevenLabs file URLs cannot be fetched from the cloud workspace. Get the audio files
  through the owner's computer, or ask him to attach them.
- A full render takes about 0.7 s per frame on 2 CPUs. Run it in the background and poll it.
