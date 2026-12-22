"""Hand-coded opening details: time the rule's consequence/stake is first stated; what follows 'You see,'; inciting sentence."""
import sys, re, statistics as st, collections
sys.path.insert(0, "/home/user/youtube-agent-skill/roblox-ai-story/riset/continuous/audit-2026-12-22/ga")
from analyze import V, dist
CONS = {"Sorry":2,"Tangled":0,"Old Souls":13,"Spinning":0,"Stitched Together":10,"Achoo!":18,"5 Second Rule":0,"The Girl In The Tower":3,
"Game Over":0,"The Potter":15,"The Medication":14,"Arms & Legs":6,"Stolen Treasure":0,"Zeniths":23,"Fruits & Veggies":20,"The Mars Project":20,
"Bad Karma":0,"Keep Swimming":0,"Senses":22,"Closing Storm":8,"Family Faceoff":0,"Ugly":13,"A Rotating World":31,"The League":0,"Origami":12,
"Flavors":6,"The Mole":0,"Hexed":25,"Diagonal Love":26,"Snake Tales":0,"Playground Plains":25,"Oops!":3,"The Body Store":0,"Finder's Keepers":0,
"The Machine":38,"Skins":5,"Paper & Ink":8,"Marbles":10,"Hold Your Breath":8,"Rats":0,"Ghosts":20,"The Stack":28,"No Speaking":0,"The Upgrade":0,
"The Beanstalk":12,"Smile!":0,"Light Of Life":14,"Rolling":0}
YS = dict(M="Sorry Tangled|Old Souls|Spinning|Stitched Together|5 Second Rule|The Girl In The Tower|The Potter|Arms & Legs|Stolen Treasure|Zeniths|Fruits & Veggies|Bad Karma|Keep Swimming|The League|Flavors|The Mole|Skins|Paper & Ink|Hold Your Breath|No Speaking|The Beanstalk|Smile!|Rolling|The Body Store",
          W="The Mars Project|Closing Storm|Ugly|A Rotating World|Origami|Hexed|Diagonal Love|Playground Plains|Marbles|The Stack|Ghosts|The Upgrade|Finder's Keepers|Rats",
          B="Achoo!|Light Of Life|Oops!|The Machine|Snake Tales|Family Faceoff|The Medication|Game Over")
YS["M"] = YS["M"].replace("Sorry Tangled", "Sorry|Tangled")
ysmap = {n: k for k, s in YS.items() for n in s.split("|")}
def base(t): return re.sub(r"\s*\S+$", "", t) if not t[-1].isalnum() else t
cons = []
for v in V:
    b = base(v["title"]); v["cons_t"] = CONS[b]; v["ysc"] = ysmap.get(b, "-"); cons.append(CONS[b])
print("consequence stated (s):", dist(cons), "; <=3 s:", sum(1 for c in cons if c <= 3), "; <=10 s:", sum(1 for c in cons if c <= 10), "; >20 s:", sum(1 for c in cons if c > 20))
print("You see -> ", collections.Counter(v["ysc"] for v in V))
top, bot = V[:12], V[-12:]
print("cons median top/bot:", st.median([v['cons_t'] for v in top]), st.median([v['cons_t'] for v in bot]))
print("\n## kalimat pemicu (kalimat yang dimulai <= waktu pemicu+3 dtk, terakhir)")
mk = collections.Counter()
for v in V:
    s = [ (t, x) for t, x in v["sents"] if t <= v["inc"] + 3][-1]
    m = re.match(r"\W*(\w+(?: \w+){0,3})", s[1]).group(1)
    print(f"- {v['title']}: {int(s[0])//60}:{int(s[0])%60:02d} {s[1][:110]}")
    for p in ("Then one", "Until one", "Then on", "Then, on", "Last week", "Last year", "Last summer", "This year", "The night before", "One night", "Then at", "Then came", "This morning", "Then,", "Then", "So,", "Until"):
        if s[1].startswith(p) or (" " + p.lower() + " ") in (" " + s[1].lower() + " ")[:30]:
            mk[p] += 1; break
print(mk)
