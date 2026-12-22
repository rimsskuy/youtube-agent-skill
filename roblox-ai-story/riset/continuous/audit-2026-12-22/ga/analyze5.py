import sys, re, statistics as st, collections
sys.path.insert(0, "/home/user/youtube-agent-skill/roblox-ai-story/riset/continuous/audit-2026-12-22/ga")
from analyze import V, dist
for v in V:
    v["narr_t"] = next((t for t, s in v["sents"] if re.search(r"\b(I|me|my|mine|I'm|I'd|I've)\b", s)), 0)
    for k in ("stake_t", "inc", "rev1", "tw", "fin", "narr_t"):
        v["p_" + k] = 100 * v[k] / v["length"]
FIRSTSG = re.compile(r"\b(I|me|my|mine|I'm|I'd|I've)\b")
d1 = [v["sents"][1][0] for v in V]
print("first sentence duration (start of sentence 2), s:", dist(d1), "; <=3.5 s:", sum(1 for x in d1 if x <= 3.5))
print("narrator I/my in first 2 sentences:", [v["title"] for v in V if any(FIRSTSG.search(s) for _, s in v["sents"][:2])])
print("narrator I/my in first 3 sentences:", sum(1 for v in V if any(FIRSTSG.search(s) for _, s in v["sents"][:3])))
idx = [sum(1 for t, _ in v["sents"] if t < v["stake_t"]) + 1 for v in V]
print("sentence index of stake intro:", dist(idx), "; <=4:", sum(1 for i in idx if i <= 4))
w = [v["f"]["wpm"] for v in V]
print("wpm bins: <250", sum(1 for x in w if x < 250), "250-259", sum(1 for x in w if 250 <= x < 260), "260-269", sum(1 for x in w if 260 <= x < 270), "270-279", sum(1 for x in w if 270 <= x < 280), "280-295", sum(1 for x in w if x >= 280), "; in 260-290:", sum(1 for x in w if 260 <= x <= 290))
ws = [v["f"]["words"] for v in V]
print("words in 650-790:", sum(1 for x in ws if 650 <= x <= 790), "outside:", [(v['title'], v['f']['words']) for v in V if not 650 <= v['f']['words'] <= 790])
for k in ("p_inc", "p_rev1", "p_tw", "p_fin", "p_narr_t", "p_stake_t"):
    xs = sorted(v[k] for v in V); q = st.quantiles(xs, n=4)
    print(k, "Q1/med/Q3:", [round(x) for x in q])
print("tw in 60-80:", sum(1 for v in V if 60 <= v['p_tw'] <= 80), "; tw in 55-60:", sum(1 for v in V if 55 <= v['p_tw'] < 60), "; tw<55:", sum(1 for v in V if v['p_tw'] < 55))
print("resolution length after fin (s):", dist([v['length'] - v['fin'] for v in V]))
print("time after main twist (s):", dist([v['length'] - v['tw'] for v in V]))
top, bot = V[:12], V[-12:]
print("outcome top12", collections.Counter(v['out'] for v in top), "bot12", collections.Counter(v['out'] for v in bot))
print("end top12", collections.Counter(v['end'] for v in top), "bot12", collections.Counter(v['end'] for v in bot))
print("hook top12", collections.Counter(v['hook'] for v in top), "bot12", collections.Counter(v['hook'] for v in bot))
print("tcls top12", collections.Counter(v['tcls'] for v in top), "bot12", collections.Counter(v['tcls'] for v in bot))
print("BT top12", sum('BT' in v['tw_types'] for v in top), "bot12", sum('BT' in v['tw_types'] for v in bot))
print("NC top12", sum('NC' in v['tw_types'] for v in top), "bot12", sum('NC' in v['tw_types'] for v in bot))
print("stake top12", collections.Counter(v['stake'] for v in top))
print("stake bot12", collections.Counter(v['stake'] for v in bot))
print("betrayer top12", [v['betrayer'] for v in top])
print("betrayer bot12", [v['betrayer'] for v in bot])
mature = [v for v in V if v['age'] >= 7]
mt = sorted(mature, key=lambda v: -v['views'])
print("mature top10:", [v['title'] for v in mt[:10]], "\nmature bottom10:", [v['title'] for v in mt[-10:]])
for k in ('narr_t', 'stake_t', 'cons'):
    pass
print("mature top10 vs bottom10 median narr%", st.median([v['p_narr_t'] for v in mt[:10]]), st.median([v['p_narr_t'] for v in mt[-10:]]))
print("mature top10 vs bottom10 median stake%", st.median([v['p_stake_t'] for v in mt[:10]]), st.median([v['p_stake_t'] for v in mt[-10:]]))
print("mature top10 vs bottom10 words", st.median([v['f']['words'] for v in mt[:10]]), st.median([v['f']['words'] for v in mt[-10:]]))
print("mature top10 vs bottom10 tcls", collections.Counter(v['tcls'] for v in mt[:10]), collections.Counter(v['tcls'] for v in mt[-10:]))
print("mature top10 vs bottom10 out", collections.Counter(v['out'] for v in mt[:10]), collections.Counter(v['out'] for v in mt[-10:]))
print("mature top10 vs bottom10 BT", sum('BT' in v['tw_types'] for v in mt[:10]), sum('BT' in v['tw_types'] for v in mt[-10:]))
print("mature top10 vs bottom10 rev1%", st.median([v['p_rev1'] for v in mt[:10]]), st.median([v['p_rev1'] for v in mt[-10:]]))
print("likes/views top12 vs bot12:", st.median([v['likes']/v['views'] for v in top if v['likes']]), st.median([v['likes']/v['views'] for v in bot if v['likes']]))
print("likes/views all:", dist([100*v['likes']/v['views'] for v in V if v['likes']]))
print("views:", dist([v['views'] for v in V]), " >=10M:", sum(1 for v in V if v['views'] >= 1e7))
print("days:", collections.Counter(v['day'] for v in V))
