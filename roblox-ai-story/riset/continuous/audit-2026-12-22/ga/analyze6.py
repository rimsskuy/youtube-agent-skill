"""Objective title check: does the title's key word(s) occur in the transcript, in the first 10 s, and in the last 20%?"""
import sys, re, statistics as st
sys.path.insert(0, "/home/user/youtube-agent-skill/roblox-ai-story/riset/continuous/audit-2026-12-22/ga")
from analyze import V, dist
STEM = {"Ghosts":"ghost","Ugly":"ugl","Rolling":"roll","Origami":"fold|paper","Keep Swimming":"swim","Game Over":"game|lose|lost","No Speaking":"word|talk|speak","5 Second Rule":"second|floor|five|5",
"The Mars Project":"mars","The Girl In The Tower":"girl in the tower|tower","The Stack":"stack","The League":"league","Sorry":"sorry","The Beanstalk":"beantock|beanstalk","Light Of Life":"light|candle",
"The Upgrade":"better version|trade|upgrade","Stitched Together":"stitch","Hexed":"hex|spell","Family Faceoff":"face off|faceoff","Rats":"rat","Finder's Keepers":"finders keepers|keeps|yours","Playground Plains":"planes|plains|playground",
"Senses":"sense","Stolen Treasure":"stole|stolen","The Body Store":"body store","Skins":"skin","The Potter":"potter","Marbles":"marble","Fruits & Veggies":"fruit|veggie|vegetable","Flavors":"flavor|sweet|sour",
"Oops!":"oops|mistake","Snake Tales":"snake|tail","Spinning":"spin","Bad Karma":"bad life|bug|karma","Old Souls":"old soul|soul","Hold Your Breath":"breath","Arms & Legs":"arms|legs","A Rotating World":"rotat|roll|ball",
"Diagonal Love":"diagonal","The Mole":"mole","Zeniths":"zenith","The Medication":"pill|medic","Closing Storm":"storm|circle","Paper & Ink":"paper|ink","The Machine":"machine","Tangled":"tangle","Smile!":"smile|picture|photo","Achoo!":"sneez"}
def base(t): return re.sub(r"\s*[^\w!&' ]+\s*$", "", t).strip()
rows = []
for v in V:
    b = base(v["title"]); p = re.compile(r"\b(" + STEM[b] + ")", re.I)
    L = v["length"]
    hits = [t for t, w in v["words"] if p.search(w)] if " " not in STEM[b] else [t for t, s in v["sents"] for _ in p.findall(s)]
    first10 = any(t <= 10 for t in hits); last20 = any(t >= 0.8 * L for t in hits)
    lastline = bool(p.search(" ".join(s for _, s in v["sents"][-2:])))
    v.update(t_n=len(hits), t_f10=first10, t_l20=last20, t_ll=lastline)
    rows.append(v)
print("| judul | views jt | umur | kata kunci judul muncul (x) | <=10 dtk | di 20% akhir | di 2 kalimat akhir |\n|---|---|---|---|---|---|---|")
for v in rows:
    print(f"| {v['title']} | {v['views']/1e6:.2f} | {v['age']} | {v['t_n']} | {int(v['t_f10'])} | {int(v['t_l20'])} | {int(v['t_ll'])} |")
m = [v for v in rows if v["age"] >= 7]
for k in ("t_f10", "t_l20", "t_ll"):
    y = [v["views"] for v in m if v[k]]; n = [v["views"] for v in m if not v[k]]
    print(f"{k}: ya n={len(y)} median {st.median(y)/1e6:.2f} jt | tidak n={len(n)} median {st.median(n)/1e6:.2f} jt (mature)")
both = [v["views"] for v in m if v["t_f10"] and v["t_l20"]]; nb = [v["views"] for v in m if not (v["t_f10"] and v["t_l20"])]
print(f"title word in first 10 s AND last 20%: n={len(both)} median {st.median(both)/1e6:.2f} | otherwise n={len(nb)} median {st.median(nb)/1e6:.2f}")
print("all 48: f10", sum(v['t_f10'] for v in rows), "l20", sum(v['t_l20'] for v in rows), "ll", sum(v['t_ll'] for v in rows), "zero hits", [v['title'] for v in rows if v['t_n']==0])
