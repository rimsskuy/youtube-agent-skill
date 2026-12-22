"""Quantitative analysis of 48 Gneef transcripts. Prints markdown blocks used in the report."""
import re, statistics as st, sys, json
sys.path.insert(0, "/home/user/youtube-agent-skill/roblox-ai-story/riset/continuous/audit-2026-12-22/ga")
from parse import all_videos
from coded import C

V = all_videos()
for v in V:
    v.update(C[v["id"]])
V.sort(key=lambda v: -v["views"])

NUMW = r"\b(one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|twenty|thirty|forty|fifty|hundred|thousand|million|first|second|third|fourth)\b"
# patterns counted case-insensitively at sentence start or anywhere
PAT = {
    "You see,": r"\byou see,",
    "But (kalimat)": r"(?:^|[.!?\"] )But\b",
    "Then (kalimat)": r"(?:^|[.!?\"] )Then\b",
    "Then one/Until one": r"\b(then one|until one)\b",
    "creepy/weird part": r"\b(creepy|weird) part\b",
    "Turns out": r"\bturns out\b",
    "My name": r"\bmy name\b",
    "best friend": r"\bbest friend\b",
    "That's when / And that's when": r"\bthat's when\b",
    "Wait,": r"\bwait,",
    "Okay, think": r"\bokay, think\b",
    "sorry": r"\bsorry\b",
    "Every (kata)": r"\bevery\b",
    "nobody/never": r"\b(nobody|never)\b",
    "only": r"\bonly\b",
}
FIRST = r"\b(i|me|my|mine|myself|i'm|i'd|i've|i'll)\b"
SECOND = r"\b(you|your|you're|yours|yourself|you've|you'll|you'd)\b"
QUOTE = re.compile(r"[\"“][^\"”]{2,}[\"”]")
SPEECH = r"\b(said|says|say|whispered|yelled|screamed|asked|told|hissed|begged|shouted|called)\b"
SFX = re.compile(r"^(?:[A-Z][a-z]{1,8}[!.](?: |$))+$")  # one-word exclamations like "Snap." "Clunk!"


def feats(v):
    t = v["text"]
    sents = [s for _, s in v["sents"]]
    lens = [len(s.split()) for s in sents]
    f = dict(length=v["length"], words=len(v["words"]), wpm=len(v["words"]) / v["length"] * 60,
             sents=len(sents), msl=st.mean(lens), frag=sum(1 for l in lens if l <= 3) / len(lens),
             q=sum(1 for s in sents if s.rstrip("\"”'").endswith("?")),
             quotes=len(QUOTE.findall(t)), speech=len(re.findall(SPEECH, t, re.I)),
             digits=len(re.findall(r"\d[\d,:.]*", t)), numw=len(re.findall(NUMW, t, re.I)),
             first=len(re.findall(FIRST, t, re.I)), second=len(re.findall(SECOND, t, re.I)))
    for k, p in PAT.items():
        f[k] = len(re.findall(p, t, 0 if k.endswith("(kalimat)") else re.I))
    f["but"] = len(re.findall(r"\bbut\b", t, re.I))
    f["then"] = len(re.findall(r"\bthen\b", t, re.I))
    f["sfx"] = sum(1 for s in sents if SFX.match(s) and len(s.split()) <= 3)
    # second-person share inside first 25% vs rest
    cut = 0.25 * v["length"]
    w1 = " ".join(w for tt, w in v["words"] if tt < cut)
    w2 = " ".join(w for tt, w in v["words"] if tt >= cut)
    f["you_q1"] = len(re.findall(SECOND, w1, re.I)) / max(len(w1.split()), 1) * 100
    f["you_rest"] = len(re.findall(SECOND, w2, re.I)) / max(len(w2.split()), 1) * 100
    f["i_q1"] = len(re.findall(FIRST, w1, re.I)) / max(len(w1.split()), 1) * 100
    f["i_rest"] = len(re.findall(FIRST, w2, re.I)) / max(len(w2.split()), 1) * 100
    return f


for v in V:
    v["f"] = feats(v)


def dist(xs):
    xs = sorted(xs)
    return f"{xs[0]:.4g} / {st.median(xs):.4g} / {xs[-1]:.4g}"


def pct(v, t):
    return 100 * t / v["length"]


if __name__ == "__main__":
    out = []
    P = out.append
    top, bot = V[:12], V[-12:]
    P("## distribusi angka (min / median / maks)\n")
    P("| fitur | 48 video | top 12 | bottom 12 |\n|---|---|---|---|")
    keys = ["length", "words", "wpm", "sents", "msl", "frag", "q", "quotes", "speech", "digits", "numw", "first", "second",
            "You see,", "but", "But (kalimat)", "then", "Then (kalimat)", "Then one/Until one", "creepy/weird part", "Turns out",
            "My name", "best friend", "That's when / And that's when", "Wait,", "Okay, think", "sorry", "sfx", "Every (kata)", "nobody/never", "only",
            "you_q1", "you_rest", "i_q1", "i_rest"]
    for k in keys:
        P(f"| {k} | {dist([v['f'][k] for v in V])} | {dist([v['f'][k] for v in top])} | {dist([v['f'][k] for v in bot])} |")
    P("\n## totals over 48")
    for k in ["You see,", "Then one/Until one", "creepy/weird part", "Turns out", "My name", "best friend", "Wait,", "Okay, think", "sorry", "quotes", "sfx"]:
        n = sum(1 for v in V if v["f"][k] > 0)
        P(f"- {k}: total {sum(v['f'][k] for v in V)}, videos with >=1: {n}")
    P(f"- first-person total {sum(v['f']['first'] for v in V)} vs second-person {sum(v['f']['second'] for v in V)}")
    P("\n## per video")
    P("| # | judul | views | umur hr | dtk | kata | wpm | kal | rata2 kata/kal | % frag<=3 | tanya | kutip | digit | aku | kamu |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for i, v in enumerate(V, 1):
        f = v["f"]
        P(f"| {i} | {v['title']} | {v['views']:,} | {v['age']}{'*' if v['age']<7 else ''} | {f['length']} | {f['words']} | {f['wpm']:.1f} | {f['sents']} | {f['msl']:.1f} | {100*f['frag']:.0f} | {f['q']} | {f['quotes']} | {f['digits']} | {f['first']} | {f['second']} |")
    json.dump([{k: v[k] for k in ("title", "id", "views", "likes", "day", "age", "length")} | {"f": v["f"]} for v in V],
              open("/home/user/youtube-agent-skill/roblox-ai-story/riset/continuous/audit-2026-12-22/ga/feats.json", "w"), indent=0, ensure_ascii=False)
    print("\n".join(out))
