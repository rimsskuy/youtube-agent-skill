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
- (Format G v2 is the exception to the name/age, last-line-twist and Part 2 rules above: see the batch 10 checklist.)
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
  rule loophole, loop twist, hidden ally). Format G uses its own positions (batch 10 checklist).
- Ending: bookend paraphrase, identity line, joke callback, last-line twist, Part 1 cliff, or a themed CTA question
  (Format G: no CTA).
- Visuals: in-world text in many shots, a prop for every concrete noun said, a glowing floor circle for the rule's
  forced action, keyword caption colour = colour of the named thing.
- Never: adult innuendo with a naive kid narrator, swearing, gore, or copying another creator's lines.

### Batch 4 checklist (PLAYBOOK §10, STYLE_GUIDE §11 — check every item too)
- Third narration style allowed: story-dialogue 235–260 wpm (short quoted lines, first person). Never slow the
  voice to fill time; add story instead.
- Someone the MC risks something for is named in lines 2–4, with what can be lost and a deadline (Format G: by 17%
  of the runtime is enough, see batch 10).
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
- Arka names himself every Format F video (in Format G the name is optional, one line in beat 4); plan videos as a
  series in one world.
- Rehook about every 10 s.
- Word timings before animation; no key on a cut frame; camera on the side the character faces; rider and ridden share keyframe type; a fill light per character, warm key; first 40 s approved before the rest; 3 stills per shot in the proof sheet.

### Batch 8 checklist (PLAYBOOK §14, STYLE_GUIDE §15 — check every item too)
- Premise is a dystopian town rule + moral dilemma, or a power with a numeric limit, or "Ever since <Name> was a kid, he/she could…"; death/loss signs score best.
- Social conflict or betrayal lands before second 5.
- Twist at 60–77% of the runtime (Format G: main twist 53–68% + last reversal 81–91%, batch 10).
- Mission text (≤5 words, top of frame) appears when the conflict starts and leaves when the goal is reached.
- A serialised episode ends with a dilemma question to the viewer.
- Supporting characters use fixed universe names across videos.
- A split town gives each zone its own palette and weather; deadpan Arka only 1–2 times per video.

### Batch 9 checklist (PLAYBOOK §15, STYLE_GUIDE §16 — check every item too)
- Pick the format on purpose: E (<45 s), F (~2 min, 10 beats), "In this town" (60–100 s), or G v2 (2:15–2:58, 12 beats, 650–790 words at 255–290 wpm, "You see," at 1.5–6 s; full checklist in batch 10 below). Always under 3:00.
- Format G title: 1–3 words + 1 emoji; world series use "<Thing> World"; never another channel's title or premise.
- One-element world with at least 1 scale shot (creature 5–20× the character's height) and 1 sunset shot riding toward the horizon.
- One sentence per shot; change prop, action or location every 1–2 sentences; visible action, not feelings.
- Hard scenes (mirrors, crowd fights) become reaction close-ups + sound. Short formats cut right after the twist;
  Format G ends after the last reversal + 1–3 consequence lines + 1 callback line (batch 10).
- The camera moves slowly in every shot; no static shots.
- (Optional A/B test) small white centred caption vs our default; measured position is 62–74% height over 9 videos, not 55–60% (batch 11).

### Batch 10 checklist (Format G v2, camera/grade/caption; PLAYBOOK §15, STYLE_GUIDE §17, NARASI_INTONASI §8 — check every item too)
Script (48 Gneef transcripts; beat positions are one reader's manual coding, so treat them as targets, not laws):
- 650–790 words, 145–176 s, 255–290 wpm (Gneef 234–293, median 268); never slow the voice to fill time.
- Line 1 = "In this world/town/house/city, <rule>." done by 3.5 s; a rule-explaining line (the function of Gneef's
  "You see,", in our own words, batch 11) + how it works + the consequence at 1.5–6 s; the consequence is said by 10 s. One world element.
- World proof (6–14%): 3 drawable social adaptations + 1 hard physical property that later solves the climax
  (+ optional one rare object/legend, one deadpan joke).
- Narrator "I" enters by 14% with his place in the system (the "except me" comes here, not in the hook); the person
  at stake + a concrete shared routine by 17%. Arka's name is optional (one line in beat 4 if used).
- Trigger with a time marker ("Then one night…", "Last week…", a birthday deadline) at 20–32%; first realisation =
  a concrete wrong detail + "Wait," at 36–51% (v2 recode median 44%); plan with an ally + a promise at 45–61%.
- Main twist at 53–68% in ≤ 2 short sentences (betrayal by a trusted person + "I'm sorry" is the most common, 30/48;
  also rule faked by those in power, identity, narrator caused it, rule reinterpreted).
- Climax at 61–86% uses the beat-3 property or turns the rule on the villain; a plan line in our own words ("Noted." + pinTap, not Gneef's "Okay, think.", batch 11); 1–3
  sound-word sentences. Last reversal (price, villain's answer, or new info) at 81–91% (v2 median 88%).
- Ending: 1–3 consequence lines, then a 4–10 word last line that reuses a planted phrase (44/48). No CTA. Warm,
  ironic and dark endings are all fine (16/48 end badly for the narrator); no gore (PLAYBOOK §8.11).
- At least one 4–7 word phrase said twice ≥ 30 s apart; 2–5 plants; average 7–10 words per sentence, 10–20% of
  sentences ≤ 3 words, 0–3 questions, 3–8 speech verbs; supporting names 1–2 syllables, ≤ 3 named non-family people.
- "You" (general) only in the first 25%, then "I". No SensBlox markers ("only one rule", "weird part").
- Title 1–3 words + 1 emoji, the rule's core word, ideally also the twist/ending keyword; short "The X" is fine.
- Never reuse a Gneef premise, name, key object, title or line; check the premise against big channels first.
Production (W10/W11 numbers come from anonymised videos; our defaults stay unless marked):
- 4K60 master, always (W10's own references are all 2160×3840 @60 fps).
- Format G shots median ~1.4 s (p25–p75 0.97–1.88 s), cut on the spoken word, hard cuts; white flash (2–3 frame
  ramp, 0.2 s hold) for big turns, never a fade to black or a dissolve.
- Frame 0 mid-whip with −14…−32° roll settling in 3–5 frames, caption on frame 0, first hard cut at 1.5–2.0 s.
- No static shot; push-in +10–25% per shot (`d_end = d_start / (1 + push)`), linear on still subjects, spring
  follow on moving ones; roll ≥ 2° on about a third of shots, some tilt/pan, ~9% whips, crash push (+40% or more)
  on shock faces/key props with a face swap; shake only on impacts.
- Sun/key from behind the camera onto faces. Blender route: AgX (exterior Medium High Contrast, interior Punchy),
  fog-glow bloom threshold 0.85; Three.js route keeps ACES and our LOOKS. Compare frame luma/contrast/saturation
  with the W10 day/night targets in STYLE_GUIDE §17.3.
- A/B options only (default stays ours): FOV 70° vs our 55°/38°; DOF only on close-ups; caption white lowercase
  Open Sans ExtraBold at 68% with no keyword colour vs our Montserrat 900 + yellow keyword at 66% (measured setup in batch 11).
- Face decal changes every 1–2 shots and on key words, 1 frame before the body reacts; whoosh/pop on every cut and
  face change, hit on every impact.
- Voice: never speed a take past 1.35× (regenerate faster instead), never speed twice; pitch range ≥ 12 semitones;
  first word by 0.06 s; sentence-end pause default 0.45–0.6 s, W11's 0.13–0.24 s only as an A/B test. Prefer our own
  read + Speech-to-Speech over a stock voice as-is. Ask the owner which voice source first.
- Music/SFX in the file must be claim-free: any active copyright claim blocks a > 1 min Short worldwide (W17). Mix:
  music ~12 dB under the voice with ducking (default), −14 LUFS, true peak ≤ −1.5 dB.

### Batch 11 checklist (humor, hook, originality, measured graphics; PLAYBOOK §15–§16, STYLE_GUIDE §18 — check every item too)
Evidence: 100 transcripts read line by line (472 coded jokes, 48 labelled premises), 18 new-channel transcripts
(C36–C41), and our own frame study of 9 Shorts (6 + 3). Jokes/twists recoded for all 96 Gneef/Rilo/SensBlox
videos with the §16.6 codebook (v2: 409 jokes, `riset/continuous/audit-2026-12-22/jokes2/`); the humor numbers below are v2. Coding is one reader's, partly after seeing views; narration numbers
are text proxies, not audio. Treat numbers as targets.
Originality (before writing):
- Run all 8 premise tests (PLAYBOOK §16.4): one-sentence test (no "like <famous film/game> but…"), mechanic test
  (core verb + core object vs 48 Gneef, 45 Rilo, C16–C41), title search on YouTube + TikTok, everyday-act test,
  twist-guess test (3 guesses from beats 1–6), own-signature test, local element, planted joke that pays off.
- Betrayal-by-friend twist at most 1 in 3 consecutive videos. Twist position may leave 53–68% when the story needs it.
- Beats are FUNCTIONS. Write Gneef's signature lines in our own words: rule-explaining line (not "You see," every
  time), realisation line (not always "Wait,"), plan line ("Noted." + pinTap, not "Okay, think."), apology/echo
  close (not "Sorry, <Name>." verbatim). 0 fixed phrases from other channels ("Almost. Almost.", "My name is Sens",
  "But here's the weird part", "Me? I'm…"). Use at least 2 of our own devices (Arka look + "//", pinTap, "Noted.",
  our opener, our channel refrain, a local element).
- Do not use the "Bells" or "Full Moon" sample premises (too close to Rilo/R6Rants/Gneef); replacements in §16.4
  still need the title and twist tests.
- Arka episode list (`audit-2026-12-22/usulan-tanda-tangan-arka.md` §4): the YouTube title test found 4 of 9 first
  premises TAKEN (Leftovers, Pens, Kites, Ant); use the rewritten list, whose new premises are not web-checked yet.
  The "In this town" niche gets dozens of small-channel uploads a day: open line 1 and the title with the local
  element, and re-run the title search right before production. TikTok search needs sign-in (not run).
Hook:
- Line 1 = one rule, ≤ 16 words, done ≤ 4 s (up to 25 words only if it is one spectacular image). Lines 1+2 done ≤ 9 s.
- Prefer a rule on an everyday act/word/reflex the viewer does today (Gneef median 10.0 M vs 4.3 M; biased coding,
  Gneef-only tendency); otherwise the world image must be spectacular. A clever line without big stakes is not enough.
- Short formats/G-U: narrator or exception in lines 1–2. Format G: narrator at beat 4.
Humor:
- Format G: 3–6 jokes (v2 median 4), 1.0–2.3 per minute (Gneef 1.4; hits ≥ 10 M 0.69–3.06, median 1.33); joke
  density does not track views (ρ −0.02 Gneef, +0.00 Rilo). First joke at 8–45 s (after the rule, the explaining
  line and the narrator; hits median ~33 s). About half to two thirds of jokes before the main twist (v2 54%, 60%
  without "warm" closers). 70–80%: no new joke (the dip); 80–85%: only a planted payoff (callback) that solves the
  climax or one villain line. After the last reversal: 1 callback/irony line (43/48 Gneef have one, 31/48 if
  bittersweet "warm" closers are not counted; 2 is still normal 10/48, 3 rare 1/48); no new joke type. At least 1
  planted joke that becomes the solution or the close (Gneef 74 callbacks, 55 without warm closers; Rilo 64);
  villain deadpan ≤ 2; memes 0–1 (v2: 0 explicit memes in 96 videos). Most common Gneef type = callback (36%), not
  deadpan (11%); use the 5 groups (CB 36, SC+SD 25, DU+IR 21, AL 18).
- Short comedy (60–100 s): 5–9 jokes per minute (Rilo ≤ 100 s v2: 4.7/min, first joke median 4.5 s, n 10), first joke ≤ 10 s, a list of 3–5 literal consequences that each pay
  off again in the climax, a 4–10 word closing tag that flips the rule.
- Every joke ≤ 3 sentences, punchline ≤ 7 words, never explained; source = daily habits forced by the rule.
Narration (text proxies):
- Average ~7 words per sentence (Q1–Q3 4–11), 12–24% of sentences ≤ 3 words, ≤ 3% ≥ 21 words, none > 35 (Format G).
- General "you" ~3 per 100 words in the first 25%, then ≤ 1; "I/me" 4.5–7.5 per 100 words; 0–2 questions; named
  emotion words ≤ 1 per 100 words.
- Flat tempo up to the twist; do NOT slow down at the twist; slow the last 10% by 4–15%; 1–2 dramatic pauses only,
  at 70–90% of the runtime.
New channels (C36–C41), notes only:
- 2:01–2:30 rule stories also reach 7–40 M (Blocko, VoidCast 2:04–2:10, ToasterRants); Blocko turned its biggest
  Short into a long film (sequels from hits).
- First-person power format ("everyone can … except me", power unlocked at ~30%) works (Peter 17–18 M).
- Some channels end with a like/subscribe CTA; do not adopt it as a rule (Gneef 0/48, Blocko 0/4, VoidCast 0/5);
  Format G stays CTA-free.
- 45–55 s third-person power stories ("Ever since <Name> was a kid…", one twist at 82–95%) still work (15–17 M).
Graphics (measured from 9 Shorts: 6 + Peter, ToasterRants, cannonanimates; defaults unchanged; shot length only measured on 4):
- Caption 1 word (8/9; cannonanimates uses 3–7 word caps phrases), lower third; measured centre 62–74% (median ~68%;
  ours 66% is inside), x-height 1.4–2.7% of frame height (ours ~3.2%, the largest; A/B candidate 2.4%), plain white
  in 6/9. All-yellow captions with a thick black stroke at 12 M (ToasterRants), so our yellow default has evidence;
  red emphasis on one word 2/9. A/B only: Montserrat 800, 180 px at 2160×3840, white, 14 px black stroke, soft or
  hard shadow, centre 68%, lowercase (optional red #FF2A1A for rule words/numbers).
- No top hook text (0/9): the old STYLE_GUIDE §6 top hook is optional/A-B only. No decorative UI or mission text in
  Format G; an overlay is fine only when it serves the story (over-head rule counter, POV HUD during POV shots only,
  one explainer insert).
- Frame 0: camera already moving (8/9; whip with 15–30° roll on the core object 4/9); caption on frame 0 is a target
  (6/9), not a must.
- Devices: in-world counter printed on clothing for "only X times" stories; small 2D stickers by the head (shock
  lines, "Zz", tears) for one shot; one fixed identity colour across ages; saturated red key for the climax after
  warm amber; big round sun in frame for world stories; 80–90° wide lens only for low-angle running/action shots;
  over-head billboard counter (ToasterRants timer pill); POV overlay only during POV shots; progressive makeover
  (new costume/texture per beat, Peter); climax "sea of the core object" (instanced thousands of it). Mascot logo
  on clothing (ToasterRants) is a note only: changing Arka's outfit needs the owner's decision via MASCOT.md.
  Never show Arka's "//" in a monospace HUD style (Peter's HUD uses "//" as a separator).
- Simple renders still reach 17–40 M: never delay a video for material detail. 3:4 seen in 2/6 hits = test note
  only; master stays 9:16 4K60.

Measured shots and materials (STYLE_GUIDE §19–§20):
- Shot median ~1.0 s (middle half 0.7–1.4 s, about a quarter quick 0.3–0.6 s cuts; character shots max 2.0 s); ≥2 s only for VFX, rule beats, opening drone/crane and one slow push before the twist.
- Twist pattern: slow push 1.6–2.7 s → 2–3 cuts of 0.3–0.65 s on the action word → wide ≥ 0.9 s. Hard cuts only; white flash optional.
- ≥ 60% of shots have camera motion; a static shot needs big motion inside the frame (comedy-UI exception: near-static camera with in-frame action and story overlays, comedy only).
- Caption default: plain word swap (no pop), ~68% from top; pop 140 ms only as A/B. Sound words in caps, held ~0.9 s.
- Materials: skin roughness 0.50 (specular 0.4), hair 0.38 + coat, knit 0.9 with sheen tint = fabric colour, face decals specular 0; warmth from a warm surface beside/in front of the character, not from the back wall.

### Batch 12 checklist (PurpleHat recipe; PLAYBOOK §17, STYLE_GUIDE §21 — check every item too)
Evidence: 3 PurpleHat hits (20.0 M, 16.4 M, 10.6 M) + 1 flop from the same channel and month (160 K), full
transcripts C42–C45; new channel "In This Town" data (CH2); tubestats outliers (W18). Hit vs flop n = 1.
- Dark story hook: lines 1–2 (≤ 8 s) = age/life moment + 2 options + 1 big reward + 1 permanent loss, our own words.
- A society lie + a numbered "coincidence" at 15–21% ("exactly one kid every year for 40 years"); the twist names who.
- One small shared gesture/phrase between narrator and a close person, planted ≤ 50 s, used 3–4 times, the last time
  with the opposite meaning (Arka may use pinTap). Narrator counts/observes; early numbers become evidence later.
- Two twist layers (physical ~37%, meaning ~54–57%), failed escape attempts with numbers at 57–76%, final reversal ~89%.
- Twist goes darker, not kinder (a kind-monster reveal = 160 K flop on the same recipe). Cycle ending (narrator repeats
  the act or becomes the next victim) at most 1 in 3 consecutive videos.
- Last line = line 1 repeated + 1–5 words that flip it.
- Sentences average 5–7 words, at least 6 sentences of 1–3 words; 245–265 wpm, 575–640 words for 2:15–2:35.
- Title: 2–5 words taken from the story + 1 emoji + "#roblox #robloxstory"; empty description is fine.
- New channel: also test a 47–66 s version titled "Di kota ini, <rule>… <personal surprise>"; no "Part 2+" serials before a hit.
- No hole/well/pit premise until Feb 2027 (3 of 12 Roblox Shorts outliers in Dec 2026). Never reuse PurpleHat lines.

## Notes

- ElevenLabs file URLs cannot be fetched from the cloud workspace. Get the audio files
  through the owner's computer, or ask him to attach them.
- A full render takes about 0.7 s per frame on 2 CPUs. Run it in the background and poll it.
