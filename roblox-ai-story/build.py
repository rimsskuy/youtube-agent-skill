#!/usr/bin/env python3
"""Assemble the video: python3 build.py <take 1|2> <narration.mp3> <grandma.mp3> <out.mp4>"""
import json, subprocess, sys

take = int(sys.argv[1]); NARR, GRAN, OUT = sys.argv[2], sys.argv[3], sys.argv[4]
T = take - 1

# phrase: text, (start,end) take1, (start,end) take2, part 'A' or 'B'
P = [
 ("IN MY VILLAGE...", (0.08,1.6),(0.08,1.68)),
 ("YOU GET TO DIE {TWICE.}", (1.76,3.4),(1.76,3.16)),
 ("THE FIRST TIME,", (3.76,4.76),(3.867,4.96)),
 ("YOU WAKE UP...", (5.04,6.24),(5.04,6.16)),
 ("BUT {HALF} YOUR MEMORIES", (6.32,7.28),(6.2,7.12)),
 ("FALL OUT OF YOU.", (7.36,8.4),(7.2,8.4)),
 ("THEY LAND EVERYWHERE.", (8.8,10.4),(8.48,9.92)),
 ("IN WELLS.", (10.44,11.52),(10.0,11.04)),
 ("IN PUMPKINS.", (11.56,12.68),(11.08,12.4)),
 ("WE RETURN THEM", (13.04,13.76),(12.48,13.12)),
 ("LIKE LOST KEYS.", (13.84,15.0),(13.2,14.36)),
 ("YESTERDAY, MY {GRANDMA}", (15.36,17.04),(14.72,16.32)),
 ("FELL FROM THE WINDMILL.", (17.16,18.64),(16.44,17.76)),
 ("SHE WOKE UP THIS MORNING...", (18.72,20.32),(17.84,19.25)),
 ("AND ASKED ME {WHO I WAS.}", (20.36,21.76),(19.31,20.8)),
 ("SO I {RAN.}", (22.07,22.84),(20.88,21.76)),
 ("ROOFTOPS. PONDS.", (23.04,24.24),(21.84,23.2)),
 ("CHICKEN COOPS.", (24.32,25.2),(23.32,24.08)),
 ("I FOUND HER WEDDING DAY.", (25.28,26.4),(24.16,25.36)),
 ("HER FIRST GARDEN.", (26.48,27.52),(25.44,26.48)),
 ("HER SECRET PIE RECIPE.", (27.56,28.91),(26.56,28.16)),
 ("BUT {NONE} OF THEM...", (29.44,30.64),(28.24,29.44)),
 ("HAD {ME} IN IT.", (30.76,31.6),(29.56,30.4)),
 ("THE KEEPER LAUGHED.", (32.15,33.28),(30.95,32.24)),
 ("HE SAID,", (33.52,34.0),(32.32,33.04)),
 ("\"KID, YOU DON'T LOSE MEMORIES", (34.32,36.0),(33.15,34.64)),
 ("AT RANDOM.", (36.08,37.12),(34.72,35.6)),
 ("YOU DROP THE HALF", (37.2,38.0),(35.68,36.4)),
 ("YOU CAN {LIVE WITHOUT.\"}", (38.04,38.96),(36.44,37.68)),
 ("SHE DIDN'T DROP ME.", (39.44,40.48),(37.76,39.12)),
 ("SHE {KEPT ME.}", (40.8,41.68),(39.24,40.24)),
 ("SHE JUST COULDN'T", (42.16,42.64),(40.32,40.96)),
 ("FIND MY NAME YET.", (42.72,43.68),(41.08,42.24)),
 ("SHE WAS BAKING", (44.24,44.96),(42.32,42.88)),
 ("MY FAVORITE PIE...", (45.08,46.4),(42.96,44.29)),
 ("AND SHE DIDN'T EVEN KNOW WHY.", (46.44,47.76),(44.35,46.0)),
]
PB = [
 ("THERE'S ONE THING", (48.39,48.96),(46.08,46.72)),
 ("I NEVER TOLD HER...", (49.04,50.56),(46.88,48.16)),
 ("I ALREADY USED", (50.64,51.44),(48.24,48.96)),
 ("MY {WAKE-UP.}", (51.52,52.4),(49.04,49.84)),
]
# scene anchors (narration time) per take
ANCH = {
 1: dict(s2=3.6, s3=8.65, s4=15.2, s5=21.95, s6=29.3, s7=32.0, s8=39.25, cutA=48.0, bStart=48.3, bEnd=52.7),
 2: dict(s2=3.15, s3=8.4, s4=14.55, s5=20.85, s6=28.15, s7=30.8, s8=37.69, cutA=46.03, bStart=46.04, bEnd=50.2),
}[take]

def dur(f):
    return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]).decode().strip())

GL = dur(GRAN)
sG = ANCH['cutA'] + 0.1
s9 = sG + 0.25 + GL + 0.45
bOff = s9 + 0.3 - ANCH['bStart']          # shift applied to part-B narration times
sEnd = ANCH['bEnd'] + bOff
total = round(sEnd + 3.2, 2)
tl = dict(s1=0, s2=ANCH['s2'], s3=ANCH['s3'], s4=ANCH['s4'], s5=ANCH['s5'], s6=ANCH['s6'], s7=ANCH['s7'], s8=ANCH['s8'], sG=sG, s9=s9, sEnd=sEnd, total=total)
json.dump(tl, open('tl.json','w'), indent=1)
print('timeline', tl, 'grandma', GL)

# ---------- captions ----------
def ts(x):
    h=int(x//3600); m=int(x%3600//60); s=x%60
    return f"{h}:{m:02d}:{s:05.2f}"
YEL = r"{\c&H00D7FF&}"; WHT = r"{\c&HFFFFFF&}"
def kara(text, a, b):
    # split into words; {} marks emphasis words (yellow)
    import re
    toks = re.findall(r'\{[^}]*\}|\S+', text)
    words = []
    for t in toks:
        if t.startswith('{'):
            for w in t[1:-1].split(): words.append((w, True))
        else: words.append((t, False))
    total_ch = sum(len(w) + 2 for w, _ in words)
    out = r"{\fscx70\fscy70\t(0,90,\fscx100\fscy100)}"
    for w, emph in words:
        cs = max(1, round((b - a) * 100 * (len(w) + 2) / total_ch))
        col = r"\1c&H00D7FF&" if emph else r"\1c&HFFFFFF&"
        out += "{\\k%d%s}%s " % (cs, col, w)
    return out.strip()

lines = []
def add(text, a, b, style='Cap'):
    lines.append(f"Dialogue: 0,{ts(a)},{ts(b)},{style},,0,0,0,,{text}")
import re
def words_of(text):
    out=[]
    for tkn in re.findall(r'\{[^}]*\}|\S+', text):
        if tkn.startswith('{'): out += [(w, True) for w in tkn[1:-1].split()]
        else: out.append((tkn, False))
    return out
def word_events(text, a, b, nxt, style='Cap', col='&HFFFFFF&'):
    ws = words_of(text); tot = sum(len(w) + 1.5 for w, _ in ws); cur = a
    for i, (w, emph) in enumerate(ws):
        d = (b - a) * (len(w) + 1.5) / tot
        st = cur; en = cur + d if i < len(ws) - 1 else max(b + 0.2, cur + 0.35)
        if i == len(ws) - 1: en = min(en, nxt)
        c = '&H00D7FF&' if emph else col
        add(r"{\c" + c + r"\fscx75\fscy75\t(0,70,\fscx108\fscy108)\t(70,140,\fscx100\fscy100)}" + w, st, max(en, st + 0.12), style)
        cur += d
for i,(txt, t1, t2) in enumerate(P):
    a, b = (t1, t2)[T]
    nxt = (P[i+1][1+T][0] if i+1 < len(P) else ANCH['cutA'])
    word_events(txt, a, b, nxt)
g0 = sG + 0.25
word_events("I DON'T REMEMBER YOUR NAME...", g0, g0 + GL*0.55, g0 + GL*0.6, 'Gran', '&HF7C6FF&')
word_events("BUT MY HANDS {REMEMBER YOU.}", g0 + GL*0.6, g0 + GL, g0 + GL + 0.4, 'Gran', '&HF7C6FF&')
for i,(txt, t1, t2) in enumerate(PB):
    a, b = (t1, t2)[T]; a += bOff; b += bOff
    nxt = (PB[i+1][1+T][0] + bOff if i+1 < len(PB) else sEnd + 0.4)
    word_events(txt, a, b, nxt)
# hook title + end card
add(r"{\fad(150,200)}IN THIS WORLD...", 0.0, 3.5, 'Top')
add(r"{\fad(300,0)\fscx60\fscy60\t(0,300,\fscx100\fscy100)}WHICH HALF\NWOULD {\c&H00D7FF&}YOU{\c&HFFFFFF&} KEEP?", sEnd + 0.4, total, 'End')
add(r"{\fad(400,0)}PART 2?", sEnd + 1.2, total, 'End2')

ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Archivo Black,76,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,0,0,0,0,100,100,1,0,1,5,4,5,40,40,0,1
Style: Gran,Archivo Black,76,&H00F7C6FF,&H00FFFFFF,&H00401030,&H90000000,0,0,0,0,100,100,1,0,1,5,4,5,40,40,0,1
Style: Top,Anton,74,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,2,0,1,6,3,8,40,40,120,1
Style: End,Archivo Black,72,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,1,0,1,6,3,5,40,40,0,1
Style: End2,Anton,64,&H0000D7FF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,2,0,1,5,2,2,40,40,380,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + "\n".join(lines) + "\n"
open('captions.ass','w').write(ass)

# ---------- render frames ----------
subprocess.run(['node','render.mjs','raw.mp4','30','0',str(total),'tl.json'], check=True)

# ---------- audio ----------
# synthesized bed: soft pad (A minor -> F) + bell toll at start + chime at well + low boom at the twist
boom_t = (PB[2][1+T][0] + bOff)
chime_t = tl['s3'] + 1.0
pad = ("0.05*(sin(2*PI*220*t)+0.7*sin(2*PI*261.63*t)+0.6*sin(2*PI*329.63*t)+0.4*sin(2*PI*110*t))"
       "*(0.6+0.4*sin(2*PI*0.15*t))")
bell = "0.5*exp(-1.2*(t-0.3))*(sin(2*PI*392*(t-0.3))+0.6*sin(2*PI*784.6*(t-0.3))+0.35*sin(2*PI*1180*(t-0.3)))*gte(t,0.3)"
chime = f"0.35*exp(-4*(t-{chime_t}))*(sin(2*PI*1318*(t-{chime_t}))+0.5*sin(2*PI*1976*(t-{chime_t})))*gte(t,{chime_t})"
boom = f"0.9*exp(-2.5*(t-{boom_t}))*sin(2*PI*48*(t-{boom_t}))*gte(t,{boom_t})"
expr = f"{pad}+{bell}+{chime}+{boom}"
A_end = ANCH['cutA']
fc = (
  f"aevalsrc='{expr}':s=44100:d={total},volume=0.55,afade=t=in:d=1.5,afade=t=out:st={total-1.5}:d=1.5[bed];"
  f"[0:a]atrim=0:{A_end},asetpts=PTS-STARTPTS,afade=t=out:st={A_end-0.08}:d=0.08[na];"
  f"[0:a]atrim={ANCH['bStart']},asetpts=PTS-STARTPTS,adelay={int((s9+0.3)*1000)}|{int((s9+0.3)*1000)}[nb];"
  f"[1:a]adelay={int(g0*1000)}|{int(g0*1000)}[gr];"
  f"[na][nb][gr]amix=inputs=3:normalize=0,volume=1.0,apad=whole_dur={total}[vox];"
  f"[vox]asplit[v1][v2];[bed][v2]sidechaincompress=threshold=0.05:ratio=6:attack=20:release=400[duck];"
  f"[v1][duck]amix=inputs=2:normalize=0,alimiter=limit=0.95[aout]"
)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',NARR,'-i',GRAN,'-filter_complex',fc,'-map','[aout]','-ac','2','-ar','44100','-t',str(total),'mix.wav'], check=True)

# ---------- final mux: captions + fade + audio ----------
vf = f"drawbox=x=0:y=0:w=iw:h=ih:color=black@0.6:t=fill:enable='gte(t,{sEnd+0.3:.2f})',ass=captions.ass,fade=t=in:st=0:d=0.4,eq=saturation=1.08"
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','raw.mp4','-i','mix.wav','-vf',vf,
  '-filter_complex_threads','2','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p',
  '-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT], check=True)
print('OK', OUT, total)
