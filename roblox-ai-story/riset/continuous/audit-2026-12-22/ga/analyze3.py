"""Devices: sorry lines, realisation markers, SFX, repeated phrases (plant->payoff), numbers, names, 'whole life' endings."""
import re, collections, statistics as st, sys
sys.path.insert(0, "/home/user/youtube-agent-skill/roblox-ai-story/riset/continuous/audit-2026-12-22/ga")
from analyze import V, dist

def mmss(t):
    return f"{int(t)//60}:{int(t)%60:02d}"

out = []
P = out.append
STOP = set("the a an and to of in on it i you he she we they my your his her our their was is be that this for with at as but so then just like up out down into one all".split())

P("## 'sorry' (kalimat, m:ss, % durasi)")
n_sorry_vid = 0
for v in V:
    hits = [(t, s) for t, s in v["sents"] if re.search(r"\bsorry\b", s, re.I)]
    if hits:
        n_sorry_vid += 1
        P(f"- {v['title']}: " + " | ".join(f"{mmss(t)} ({100*t/v['length']:.0f}%) {s[:90]}" for t, s in hits))
P(f"videos with sorry: {n_sorry_vid}")

P("\n## penanda sadar ('Wait,' / 'Okay, think' / 'it hit me' / 'That's when' / 'realized' / 'understood' / 'I knew')")
RE = re.compile(r"\b(wait,|okay, think|it hit me|hit me like|that's when|realized|understood|i knew|and then it hit)", re.I)
pos = []
for v in V:
    hits = [(t, s) for t, s in v["sents"] if RE.search(s)]
    pos += [100 * t / v["length"] for t, _ in hits]
    if hits:
        P(f"- {v['title']}: " + " | ".join(f"{mmss(t)} ({100*t/v['length']:.0f}%) {RE.search(s).group(0)}" for t, s in hits))
P(f"total {len(pos)} in {sum(1 for v in V if any(RE.search(s) for _, s in v['sents']))} videos; posisi %: {dist(pos)}")

P("\n## kata bunyi (kalimat 1–3 kata yang berupa onomatope/seru)")
SFXW = set("snap clunk click clank crash splash splat poof flash boom bang thud slam crunch crack clang tink thump knock pop whoosh flump fump shing pew thoom sh hick dong rip sniff dig gulp crumple clack splash! dun ding plash".split())
tot = 0
allw = collections.Counter()
for v in V:
    hits = []
    for t, s in v["sents"]:
        ws = [re.sub(r"[^a-z]", "", w.lower()) for w in s.split()]
        if 1 <= len(ws) <= 4 and any(w in SFXW for w in ws):
            hits.append((t, s))
            allw.update(w for w in ws if w in SFXW)
    tot += len(hits)
    if hits:
        P(f"- {v['title']} ({len(hits)}): " + ", ".join(f"{mmss(t)} {s}" for t, s in hits))
P(f"total {tot}; videos with any: {sum(1 for v in V if any(1 for _ in [0]))}; most common: {allw.most_common(15)}")

P("\n## frasa berulang (n-gram 4–7 kata muncul >=2x berjarak >=30 dtk) = tanam→bayar verbal")
nrep = []
for v in V:
    toks = [(t, re.sub(r"[^a-z0-9']", "", w.lower())) for t, w in v["words"]]
    found = {}
    for n in (7, 6, 5, 4):
        idx = collections.defaultdict(list)
        for i in range(len(toks) - n + 1):
            g = tuple(w for _, w in toks[i:i + n])
            if sum(1 for w in g if w not in STOP) < 2:
                continue
            idx[g].append(toks[i][0])
        for g, ts in idx.items():
            if len(ts) >= 2 and ts[-1] - ts[0] >= 30:
                key = " ".join(g)
                if not any(key in k for k in found):
                    found[key] = ts
    nrep.append(len(found))
    if found:
        items = sorted(found.items(), key=lambda x: x[1][0])[:6]
        P(f"- {v['title']} ({len(found)}): " + " ; ".join(f"\"{k}\" {'/'.join(mmss(t) for t in ts[:4])}" for k, ts in items))
P(f"repeated phrases per video: {dist(nrep)}; videos with >=1: {sum(1 for x in nrep if x)}")

P("\n## angka eksplisit (digit) dan waktu jam")
for v in V:
    nums = re.findall(r"\b\d[\d,:.]*\b", v["text"])
    if nums:
        P(f"- {v['title']}: {', '.join(nums)}")
clock = [(v['title'], m) for v in V for m in re.findall(r"\b\d{1,2}:\d\d\b", v['text'])]
P(f"jam: {clock}")

P("\n## nama tokoh (kata kapital non-awal-kalimat, >=2x)")
lens = []
for v in V:
    caps = collections.Counter(w.strip(".,!?\"'") for i, (t, w) in enumerate(v["words"]) if i and w[:1].isupper() and not re.search(r"[.!?\"]$", v["words"][i - 1][1]))
    names = [w for w, c in caps.items() if c >= 2 and w not in ("I", "I'm", "I'd", "I've", "I'll", "Dad", "Mom", "Mr", "Mrs", "Miss", "God") and w.isalpha()]
    lens += [len(n) for n in names]
    P(f"- {v['title']}: {', '.join(names)}")
P(f"panjang huruf nama: {dist(lens)}")

P("\n## pola kalimat akhir")
WL = re.compile(r"\b(my whole life|whole life|spent (?:my|\d+)|for \d+ years|every|now|this time|the one time|in the end|turns out|to this day)\b", re.I)
c = collections.Counter()
for v in V:
    tail = " ".join(s for _, s in v["sents"][-2:])
    for m in WL.findall(tail):
        c[m.lower()] += 1
P(str(c.most_common()))
print("\n".join(out))
