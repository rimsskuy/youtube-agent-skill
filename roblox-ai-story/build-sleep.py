#!/usr/bin/env python3
"""Episode build: "The monster that moves when you sleep" (narrator: BIMO).
usage: python3 build-sleep.py <words.json> <narration.wav> <step: tl|subs|audio|mux|all> [out.mp4]
words.json / narration.wav come from align.py (narration from the ElevenLabs flow of the 'roblox video' chat)."""
import json, re, subprocess, sys

WJ, NARR, STEP = sys.argv[1], sys.argv[2], sys.argv[3]
OUT = sys.argv[4] if len(sys.argv) > 4 else 'bimo-monster-sleep.mp4'
D = json.load(open(WJ)); words = D['words']; groups = D['groups']; NT = D['total']

def g(prefix):
    for x in groups:
        if x['text'].startswith(prefix): return x
    raise KeyError(prefix)
def w(word, after=0.0, sent=None):
    for x in words:
        if x['a'] >= after and x['w'].strip('.,') .lower() == word.lower() and (sent is None or sent in x['sent']): return x
    raise KeyError(word)

tl = dict(
  b1=0, b2=g('So nobody')['a'] - 0.2, b3=g('The bakery')['a'] - 0.15, b4=g('School starts')['a'] - 0.15, b5=g("Even the mayor")['a'] - 0.15,
  b6=g('My name is Bimo')['a'] - 0.2, b7=g('Grandma says')['a'] - 0.2, b8=g('The clock stopped')['a'] - 0.2, b8b=w('Every', 30, 'siren')['a'] - 0.1,
  b9=g('That means stay')['a'] - 0.15, b10=g('My best friend')['a'] - 0.2, b11=g('My neighbor')['a'] - 0.2, b12=g('Nobody has ever')['a'] - 0.2,
  b13=g('Then one night')['a'] - 0.15, b14=g('No lights')['a'] - 0.1, b15=g('Just dark')['a'] - 0.15, b15b=w('People', 60)['a'] - 0.1,
  b15c=w('Weeoo', 74)['a'] - 0.1, b16=g('The footprints come')['a'] - 0.15, b17=g('Max falls')['a'] - 0.15, b18=g('Mrs. Kim finally')['a'] - 0.15,
  b19=g("Now I'm the last")['a'] - 0.15, b20=g('I count every')['a'] - 0.15, b21=g('At the top')['a'] - 0.2, b22=g('The clock still')['a'] - 0.2,
  b23=w('Weeoo', 110)['a'] - 0.1, b24=g('Behind me')['a'] - 0.1, b25=g('I turn around')['a'] - 0.1, b26=g("That's when")['a'] - 0.15,
  b27=g('And right now')['a'] - 0.15)
tl['end'] = round(NT + 0.05, 2)
tl['total'] = round(NT + 2.6, 2)
tl = {k: round(max(0, v), 3) for k, v in tl.items()}
TOTAL = tl['total']

if STEP in ('tl', 'all'):
    json.dump(tl, open('tl-sleep.json', 'w'), indent=1); print('timeline', tl)

# ---------- captions (PLAYBOOK: one bold word, black outline, keyword yellow; horror = uppercase) ----------
def ts(x):
    h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f"{h}:{m:02d}:{s:05.2f}"
KEY = {'monster', 'sleeps', 'eleven', 'years', 'bimo', 'twelve', 'yawns', 'grandma', 'clock', 'tower', 'hundred', 'forty-four', 'two', 'seventeen', 'weeoo',
       'awake', 'max', 'thousand', 'kim', 'blinked', 'footprints', 'bigger', 'explodes', 'dark', 'asleep', 'closer', 'closed', 'last', 'forty', 'ninety',
       'bed', 'tiny', 'blue', 'blanket', 'born', 'footsteps', 'size', 'pajamas', 'yawning', 'i', 'sleep', 'closing', 'whispering', 'fifty', 'cents'}
lines = []
def add(text, a, b, style='Cap'):
    lines.append(f"Dialogue: 0,{ts(a)},{ts(b)},{style},,0,0,0,,{text}")
for i, x in enumerate(words):
    word = re.sub(r'[.,;:]+$', '', x['w'].upper()); core = re.sub(r'[^a-z0-9-]', '', x['w'].lower())
    a = x['a']; nxt = words[i + 1]['a'] if i + 1 < len(words) else x['b'] + 0.4
    b = min(max(x['b'] + 0.12, a + 0.22), nxt) if nxt - x['b'] < 0.5 else x['b'] + 0.25
    col = r'\c&H00D7FF&' if core in KEY else r'\c&HFFFFFF&'
    add(r"{" + col + r"\fscx72\fscy72\t(0,70,\fscx108\fscy108)\t(70,140,\fscx100\fscy100)}" + word, a, max(b, a + 0.14))
def over(text, a, b, style='Big'): add(r"{\fad(80,120)\fscx60\fscy60\t(0,140,\fscx100\fscy100)}" + text, a, b, style)
add(r"{\fad(150,200)}IN THIS TOWN...", 0.0, 2.6, 'Top')
add(r"{\fad(120,200)}BIMO{\c&H2B6AFF&}  ·  12", tl['b6'] + 0.25, tl['b6'] + 3.4, 'Name')
over('144 STEPS', w('One', tl['b7'] + 2)['a'], w('Nobody', tl['b7'] + 2)['a'] + 0.3)
over('2:17', w('two', tl['b8'])['a'], tl['b8b'])
for x in words:
    if x['w'].lower().startswith('weeoo'): over(r"{\c&H3C3CFF&}WEEOO!", x['a'], x['b'] + 0.25, 'Alert')
over('50¢', w('Fifty', tl['b10'])['a'], w('He', tl['b10'])['a'])
over('11,000 CANS', w('thousand', tl['b10'])['a'] - 0.3, tl['b11'])
over('40', w('Forty', tl['b20'])['a'], w('Ninety', tl['b20'])['a'], 'Huge')
over('90', w('Ninety', tl['b20'])['a'], w('One', tl['b20'] + 3)['a'], 'Huge')
over('144', w('One', tl['b20'] + 3)['a'], tl['b21'], 'Huge')
over('2:17', w('two', tl['b22'])['a'], tl['b23'])
add(r"{\fad(400,0)\fscx60\fscy60\t(0,300,\fscx100\fscy100)}PART 2?", tl['end'] + 0.3, TOTAL, 'End')
add(r"{\fad(500,0)}{\c&H2B6AFF&}FOLLOW BIMO", tl['end'] + 0.9, TOTAL, 'End2')

ASS = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Archivo Black,90,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,0,0,0,0,100,100,1,0,1,6,3,2,40,40,330,1
Style: Top,Anton,76,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,2,0,1,6,3,8,40,40,150,1
Style: Name,Archivo Black,64,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,2,0,1,6,2,7,56,40,170,1
Style: Big,Anton,104,&H0000D7FF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,2,0,1,7,3,8,40,40,260,1
Style: Alert,Anton,110,&H003C3CFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,3,0,1,7,3,8,40,40,240,1
Style: Huge,Anton,260,&H0000D7FF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,2,0,1,10,4,5,40,40,0,1
Style: End,Anton,150,&H0000D7FF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,3,0,1,8,3,5,40,40,0,1
Style: End2,Archivo Black,54,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,2,0,1,5,2,2,40,40,380,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + "\n".join(lines) + "\n"
if STEP in ('subs', 'all'):
    open('captions-sleep.ass', 'w').write(ASS); print('captions', len(lines))

# ---------- audio: narration + dark pulse beat (ducked, drops out on the silent beats) + siren/boom/steps SFX ----------
if STEP in ('audio', 'all'):
    weeoo = [x['a'] for x in words if x['w'].lower().startswith('weeoo')]
    boom = tl['b13'] + 0.9 + 0.15
    steps = [tl['b24'] + (k + 1) * (tl['b25'] - tl['b24']) / 7 for k in range(6)] + [tl['b16'] + (k + 1) * 0.12 for k in range(9)]
    drops = [(w('One', tl['b20'] + 3)['b'] + 0.1, tl['b21'] + 0.6), (tl['b25'] - 0.1, tl['b25'] + 1.3), (tl['b27'], TOTAL)]
    gate = '*'.join(f"(1-between(t,{a:.2f},{b:.2f}))" for a, b in drops)
    beat = 0.58  # ~103 bpm
    music = (f"(0.55*sin(2*PI*52*mod(t,{beat}))*exp(-9*mod(t,{beat}))"
             f"+0.10*(2*random(0)-1)*exp(-45*mod(t+{beat/2},{beat/2}))"
             f"+0.11*sin(2*PI*55*t)*(0.55+0.45*sin(2*PI*t/{beat*8}))+0.06*sin(2*PI*82.4*t)*(0.5+0.5*sin(2*PI*t/{beat*16})))*{gate}")
    siren = '+'.join(f"0.22*sin(2*PI*(850*(t-{a:.2f})+220*sin(2*PI*2.2*(t-{a:.2f}))/(2*PI*2.2)*2*PI))*between(t,{a:.2f},{a+0.95:.2f})" for a in weeoo)
    boomx = f"0.9*exp(-1.6*(t-{boom:.2f}))*(sin(2*PI*38*(t-{boom:.2f}))+0.5*(2*random(1)-1))*gte(t,{boom:.2f})"
    stepx = '+'.join(f"0.5*exp(-30*(t-{a:.2f}))*sin(2*PI*90*(t-{a:.2f}))*gte(t,{a:.2f})" for a in steps)
    fc = (f"aevalsrc='{music}':s=44100:d={TOTAL},volume=0.5,afade=t=in:d=1.0[mus];"
          f"aevalsrc='{siren}+{boomx}+{stepx}':s=44100:d={TOTAL},volume=0.9[sfx];"
          f"[0:a]atempo=1.0,apad=whole_dur={TOTAL},asplit[v1][v2];"
          f"[mus][v2]sidechaincompress=threshold=0.04:ratio=5:attack=15:release=350[duck];"
          f"[v1][duck][sfx]amix=inputs=3:normalize=0,alimiter=limit=0.95[aout]")
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', NARR, '-filter_complex', fc, '-map', '[aout]', '-ac', '2', '-ar', '44100', '-t', str(TOTAL), 'mix-sleep.wav'], check=True)
    print('audio ok', TOTAL)

if STEP in ('mux', 'all'):
    vf = "ass=captions-sleep.ass,fade=t=in:st=0:d=0.3"
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', 'raw-sleep.mp4', '-i', 'mix-sleep.wav', '-vf', vf, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19',
                    '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', OUT], check=True)
    print('OK', OUT)
