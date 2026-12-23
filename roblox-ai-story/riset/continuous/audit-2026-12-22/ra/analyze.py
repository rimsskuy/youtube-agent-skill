"""Automatic per-video metrics for 45 Rilo Shorts. Output: /tmp/audit/ra/auto.json + printed table."""
import re, json, sys, statistics as st
sys.path.insert(0, "/tmp/audit/ra")
from parse import all_videos

FIRSTP = re.compile(r"^(i|i'm|i've|i'd|i'll|me|my|mine|myself)$", re.I)
SAID = re.compile(r"\b(said|says|say|whispered|yelled|shouted|asked|told|screamed|laughed|cried|called)\b", re.I)
RARE = re.compile(r"(in (\d[\d,]*|a hundred|a thousand) years|nobody('s| has)? ever|no kid has ever|nobody had (ever )?seen|never been|first [a-z ]{0,20}ever|only [a-z ]{0,12}in existence|once every hundred|once a lifetime)", re.I)
CAST = {"Pip": r"\bPip\b", "Brax": r"\bBra(x)?\b", "Tuck": r"\bTuck\b", "Fern": r"\b(Miss|Ms\.|M\.) Fern\b", "Dunk": r"\bDunk\b",
        "Bsby": r"\bBsby\b", "Gus": r"\bGus\b"}

def m(t): return f"{int(t)//60}:{int(t)%60:02d}"

def ngram_repeats(v, nmin=4, nmax=7, gap=30):
    toks = [(t, re.sub(r"[^a-z0-9']", "", w.lower())) for t, w in v["words"]]
    toks = [(t, w) for t, w in toks if w]
    found = {}
    for n in range(nmax, nmin - 1, -1):
        seen = {}
        for i in range(len(toks) - n + 1):
            g = " ".join(w for _, w in toks[i:i + n]); t = toks[i][0]
            if g in seen and t - seen[g] >= gap:
                if not any(g in k for k in found):
                    found[g] = (seen[g], t)
            seen.setdefault(g, t)
    return found

out = []
for i, v in enumerate(all_videos(), 1):
    L = v["length"]; sents = v["sents"]; W = len(v["words"])
    lens = [len(s.split()) for _, s in sents]
    fp = next(((t, k) for k, (t, s) in enumerate(sents) if any(FIRSTP.match(re.sub(r"[^A-Za-z']", "", w)) for w in s.split())), (None, None))
    ys = next((t for t, s in sents if re.search(r"\bYou see,", s)), None)
    rare = [(m(t), RARE.search(s).group(0)) for t, s in sents if RARE.search(s)]
    sorry = [m(t) for t, s in sents if re.search(r"\bsorry\b", s, re.I)]
    then1 = [m(t) for t, s in sents if re.match(r"(Then|Until) one\b", s)]
    q25 = [w for t, w in v["words"] if t < 0.25 * L]; rest = [w for t, w in v["words"] if t >= 0.25 * L]
    per100 = lambda ws, rx: round(100 * sum(1 for w in ws if re.fullmatch(rx, re.sub(r"[^A-Za-z']", "", w), re.I)) / max(len(ws), 1), 1)
    cast = sorted(k for k, rx in CAST.items() if re.search(rx, v["text"]))
    reps = ngram_repeats(v)
    rec = dict(n=i, date=str(v["date"]), age=v["age"], id=v["id"], title=v["title"], views=v["views"], likes=v["likes"],
               like_pct=round(100 * v["likes"] / v["views"], 2), length=L, words=W, wpm=round(W / L * 60, 1),
               sents=len(sents), wps=round(W / len(sents), 1), short_pct=round(100 * sum(1 for x in lens if x <= 3) / len(sents), 1),
               q=sum(s.count("?") for _, s in sents), quotes=v["text"].count('"') // 2, said=len(SAID.findall(v["text"])),
               digits=len(re.findall(r"\b\d[\d,]*\b", v["text"])),
               first_I_t=fp[0], first_I_pct=None if fp[0] is None else round(100 * fp[0] / L), first_I_sent=None if fp[1] is None else fp[1] + 1,
               you_see_t=None if ys is None else round(ys, 1), best_friend=len(re.findall(r"best friend", v["text"], re.I)),
               you25=per100(q25, r"you|your|you're|yours"), youR=per100(rest, r"you|your|you're|yours"),
               I25=per100(q25, r"i|me|my|i'm|mine"), IR=per100(rest, r"i|me|my|i'm|mine"),
               rare=rare, sorry=sorry, then_one=then1, cast=cast, n_cast=len(cast), reps={k: [m(a), m(b)] for k, (a, b) in reps.items()},
               n_reps=len(reps), last=sents[-1][1], last_words=len(sents[-1][1].split()), first=sents[0][1])
    out.append(rec)
json.dump(out, open("/tmp/audit/ra/auto.json", "w"), indent=1, ensure_ascii=False)
assert len(out) == 45
for r in out:
    print(r["n"], r["date"][5:], r["views"], r["length"], r["words"], r["wpm"], r["sents"], r["wps"], r["short_pct"], r["q"], r["quotes"], r["said"],
          r["digits"], "I@", r["first_I_pct"], r["first_I_sent"], "YS", r["you_see_t"], "bf", r["best_friend"], "cast", r["n_cast"], "reps", r["n_reps"], "rare", len(r["rare"]), "last", r["last_words"])
