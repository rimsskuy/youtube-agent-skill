"""Openings, beat map, endings, titles, correlations."""
import re, statistics as st, sys, collections
sys.path.insert(0, "/home/user/youtube-agent-skill/roblox-ai-story/riset/continuous/audit-2026-12-22/ga")
from analyze import V, dist

FIRSTSG = re.compile(r"\b(I|me|my|mine|I'm|I'd|I've)\b")
CONSEQ = re.compile(r"\b(die|dies|died|dead|death|gone|dust|stone|statue|taken|take|takes|deleted|sucked|crumble|heals|healed|yours|becomes|become|turns into|keeps|belongs|throws you|over the wall|stops)\b", re.I)


def spearman(x, y):
    def rank(a):
        o = sorted(range(len(a)), key=lambda i: a[i])
        r = [0] * len(a)
        i = 0
        while i < len(a):
            j = i
            while j + 1 < len(a) and a[o[j + 1]] == a[o[i]]:
                j += 1
            for k in range(i, j + 1):
                r[o[k]] = (i + j) / 2 + 1
            i = j + 1
        return r
    rx, ry = rank(x), rank(y)
    mx, my = st.mean(rx), st.mean(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = (sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry)) ** 0.5
    return num / den if den else 0.0


def mmss(t):
    return f"{int(t)//60}:{int(t)%60:02d}"


out = []
P = out.append
for v in V:
    L = v["length"]
    sents = v["sents"]
    # narrator first-person sentence
    v["narr_t"] = next((t for t, s in sents if FIRSTSG.search(s)), None)
    # You see time + following
    ys = next(((t, s) for t, s in sents if re.search(r"\byou see,", s, re.I)), None)
    v["ys"] = ys
    # first consequence sentence
    v["cons"] = next(((t, s) for t, s in sents if CONSEQ.search(s)), None)
    for k in ("stake_t", "inc", "rev1", "tw", "fin", "narr_t"):
        v["p_" + k] = 100 * v[k] / L if v[k] is not None else None
    # sentence and word budget per beat
    bounds = [0, v["narr_t"], v["inc"], v["rev1"], v["tw"], v["fin"], L + 1]
    bounds = [max(b, bounds[i - 1]) if i else b for i, b in enumerate(bounds)]
    v["beat_s"] = [sum(1 for t, _ in sents if bounds[i] <= t < bounds[i + 1]) for i in range(6)]
    v["beat_w"] = [sum(1 for t, _ in v["words"] if bounds[i] <= t < bounds[i + 1]) for i in range(6)]

P("## pembuka\n")
P("| # | judul | kalimat pertama | tipe hook | 'You see,' (m:ss) + 10 kata berikutnya | kalimat akibat pertama (m:ss) |\n|---|---|---|---|---|---|")
for i, v in enumerate(V, 1):
    first = v["sents"][0][1]
    ys = v["ys"]
    yst = f"{mmss(ys[0])} — " + " ".join(re.split(r"you see,", ys[1], flags=re.I)[1].split()[:10]) if ys else "—"
    c = v["cons"]
    cc = f"{mmss(c[0])}: {' '.join(c[1].split()[:14])}" if c else "—"
    P(f"| {i} | {v['title']} | {first} | {v['hook']} | {yst} | {cc} |")

hk = collections.Counter(v["hook"] for v in V)
P("\nhook counts: " + str(dict(hk)))
P("You see start (s): " + dist([v["ys"][0] for v in V if v["ys"]]))
P("narrator first-person sentence start (s): " + dist([v["narr_t"] for v in V]) + " ; %: " + dist([v["p_narr_t"] for v in V]))

P("\n## posisi beat (% durasi): min / median / maks; dan top12 / bottom12 median")
top, bot = V[:12], V[-12:]
for k in ("narr_t", "stake_t", "inc", "rev1", "tw", "fin"):
    P(f"- {k}: {dist([v['p_'+k] for v in V])} | top12 med {st.median([v['p_'+k] for v in top]):.0f} | bot12 med {st.median([v['p_'+k] for v in bot]):.0f}")
names = ["aturan+mekanisme+dunia (0→kalimat 'aku' pertama)", "narator, posisi, orang dipertaruhkan, rutinitas (→pemicu)", "pemicu→ungkapan pertama", "eskalasi→twist utama", "twist utama→pembalikan akhir", "resolusi+kalimat akhir"]
P("\n## anggaran per beat (median; min–maks)")
for i, n in enumerate(names):
    ss = [v["beat_s"][i] for v in V]
    ws = [v["beat_w"][i] for v in V]
    P(f"- {n}: kalimat {st.median(ss):.0f} ({min(ss)}–{max(ss)}), kata {st.median(ws):.0f} ({min(ws)}–{max(ws)})")

P("\n## per video beat table")
P("| judul | aku% | stake% | pemicu% | ungkap1% | twist% | akhir% | twist types | DT | LL |\n|---|---|---|---|---|---|---|---|---|---|")
for v in V:
    P(f"| {v['title']} | {v['p_narr_t']:.0f} | {v['p_stake_t']:.0f} | {v['p_inc']:.0f} | {v['p_rev1']:.0f} | {v['p_tw']:.0f} | {v['p_fin']:.0f} | {v['tw_types']} | {v['dt']} | {v['ll']} |")

P("\n## twist taxonomy")
tc = collections.Counter(t for v in V for t in v["tw_types"].split())
P(str(dict(tc)))
P(f"DT (pembalikan lanjutan >=80%): {sum(v['dt'] for v in V)} ; LL (kalimat akhir membawa info baru): {sum(v['ll'] for v in V)}")
P("jumlah jenis twist per video: " + str(collections.Counter(len(v['tw_types'].split()) for v in V)))
P("betrayer: " + str(collections.Counter(v['betrayer'] for v in V)))
P("stake: " + str(collections.Counter(v['stake'] for v in V)))
P("outcome: " + str(collections.Counter(v['out'] for v in V)))

P("\n## endings")
P("| judul | 2 kalimat terakhir | kata kal. terakhir | kelas | callback |\n|---|---|---|---|---|")
for v in V:
    last2 = " ".join(s for _, s in v["sents"][-2:])
    P(f"| {v['title']} | {last2} | {len(v['sents'][-1][1].split())} | {v['end']} | {v['cb']} |")
P("end class: " + str(collections.Counter(v['end'] for v in V)) + f" ; callback {sum(v['cb'] for v in V)}/48")
P("last sentence words: " + dist([len(v['sents'][-1][1].split()) for v in V]))
P("last two sentences words: " + dist([len(v['sents'][-1][1].split()) + len(v['sents'][-2][1].split()) for v in V]))

P("\n## judul")
for v in V:
    w = len([x for x in re.sub(r"[^\w&' ]", " ", v["title"]).split()])
    v["tw_n"] = w
P("title words: " + str(collections.Counter(v['tw_n'] for v in V)))
P("title class: " + str(collections.Counter(v['tcls'] for v in V)))

P("\n## korelasi")
mature = [v for v in V if v["age"] >= 7]
P(f"mature (>=7 hari) n={len(mature)}; baru (<7 hari) n={48-len(mature)}: " + ", ".join(f"{v['title']} ({v['age']}h, {v['views']/1e6:.2f}jt)" for v in V if v['age'] < 7))
P(f"bottom12 berisi {sum(1 for v in bot if v['age']<7)} video <7 hari; top12 berisi {sum(1 for v in top if v['age']<7)}")
num = {k: (lambda v, k=k: v["f"][k]) for k in ("length", "words", "wpm", "sents", "msl", "frag", "q", "quotes", "speech", "digits", "numw", "first", "second", "sfx", "Then (kalimat)", "then", "best friend")}
num.update({k: (lambda v, k=k: v["p_" + k]) for k in ("narr_t", "stake_t", "inc", "rev1", "tw", "fin")})
num["n_twist_types"] = lambda v: len(v["tw_types"].split())
num["dt"] = lambda v: v["dt"]
num["ll"] = lambda v: v["ll"]
P("| fitur | rho Spearman vs views (48) | rho (mature n=%d) | median top12 | median bottom12 |\n|---|---|---|---|---|" % len(mature))
for k, g in num.items():
    r_all = spearman([g(v) for v in V], [v["views"] for v in V])
    r_m = spearman([g(v) for v in mature], [v["views"] for v in mature])
    P(f"| {k} | {r_all:+.2f} | {r_m:+.2f} | {st.median([g(v) for v in top]):.3g} | {st.median([g(v) for v in bot]):.3g} |")
for cat in ("hook", "end", "out", "tcls", "cb"):
    P(f"\n{cat}: median views per category (mature only)")
    groups = collections.defaultdict(list)
    for v in mature:
        groups[v[cat]].append(v["views"])
    for g, xs in sorted(groups.items(), key=lambda x: -st.median(x[1])):
        P(f"- {g}: n={len(xs)}, median {st.median(xs)/1e6:.2f} jt")
P("\nBT present (mature): " + str({b: (len(xs), round(st.median(xs)/1e6, 2)) for b, xs in [("ya", [v['views'] for v in mature if 'BT' in v['tw_types']]), ("tidak", [v['views'] for v in mature if 'BT' not in v['tw_types']])]}))
P("parent-betrayal (mature): " + str([(v['title'], round(v['views']/1e6, 1)) for v in mature if v['betrayer'] and 'parent' in v['betrayer']]))
print("\n".join(out))
