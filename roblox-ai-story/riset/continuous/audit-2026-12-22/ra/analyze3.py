"""Report tables: per-video markdown, long-video feature matrix, title-group medians (batch 9 check), F3 vs F4 diff."""
import json, statistics as st
A = json.load(open("/tmp/audit/ra/merged.json"))
def m(t): return "-" if t is None else f"{int(t)//60}:{int(t)%60:02d}"
def k(v): return f"{v/1e6:.2f} jt" if v >= 1e6 else f"{round(v/1e3)} rb"
TONE = {"K": "komedi", "H": "gelap/horor", "F": "fantasi"}
STK = {0: "rendah", 1: "sedang", 2: "nyawa"}
rows = ["| # | tgl | judul | views | dtk | kata | wpm | pembuka | 'You see,' | aku % (kal.) | dipertaruhkan % | pemicu (%) | ungkapan 1 % | twist % | pembalikan akhir % | penutup | callback | nada | taruhan | tanaman |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
for r in A:
    t = r["title"].replace(" #shorts #roblox #viral", "").replace("|", "/")
    st_ = f"{r['stake'][0]} {r['stake'][1]}" if r["stake"] else "— (diri/kota)"
    ys = "-" if r["you_see_t"] is None else f"{r['you_see_t']:.0f} dtk"
    rows.append(f"| {r['n']} | {r['date'][5:]} | {t} | {k(r['views'])} | {r['length']} | {r['words']} | {r['wpm']} | {r['op']} | {ys} | {r['first_I_pct']} ({r['first_I_sent']}) | {st_} | \"{r['inc'][0]}\" {r['inc'][1]} | {r['rev1']} | {r['twist'] if r['twist'] is not None else '-'} | {r['last']} | {r['end']} | {'y' if r['cb'] else 'n'} | {TONE[r['tone']]} | {STK[r['stk']]} | {r['pl']} |")
open("/tmp/audit/ra/table.md", "w").write("\n".join(rows) + "\n")
print("table rows", len(rows) - 2)

# long-video feature matrix
print("\nLONG >=140s: E=exc s1-4, W=In this world, R=rare, S=public reversal, J=jokes>=3, L>=160s, Y=You see<=10s")
longs = sorted([r for r in A if r["length"] >= 140], key=lambda r: -r["views"])
for r in longs:
    f = dict(E=r["exc"] is not None, W=r["op"].startswith("In this world"), R=bool(r["rare"]), S=bool(r["srev"]), J=r["jk"] >= 3, L=r["length"] >= 160,
             Y=r["you_see_t"] is not None and r["you_see_t"] <= 10)
    r["feat"] = f
    print(f"{r['n']:>2} {k(r['views']):>9} age{r['age']:>3} {''.join(x if f[x] else '.' for x in 'EWRSJLY')} sum={sum(f.values())} tone={r['tone']} out={r['out']} {r['title'][:38]}")
print("Spearman-like check: views median by feature count")
from collections import defaultdict
g = defaultdict(list)
for r in longs:
    if r["n"] != 45: g[sum(r["feat"].values())].append(r["views"])
for s in sorted(g): print(s, len(g[s]), round(st.median(g[s])))

# title groups (batch 9 check) with header views
def grp(r):
    t = r["title"]
    if "World" in t or "WORLD" in t: return "World"
    if t.startswith("In This"): return "InThis"
    return "other"
for gname in ["InThis", "other", "World"]:
    rs = [r for r in A if grp(r) == gname]
    print(gname, len(rs), "median", round(st.median([r["views"] for r in rs])), [r["n"] for r in rs])
w4 = [r["views"] for r in A if r["n"] in (41, 42, 43, 44)]; print("World4 median", st.median(w4))
oth = [r for r in A if grp(r) == "other"]; print("other titles:", [(r["n"], r["title"][:30]) for r in oth])
the = [r["views"] for r in A if r["title"].startswith("The ")]; print("starts 'The ' n", len(the), st.median(the))
# 'In This' by length
it = [r for r in A if grp(r) == "InThis"]
print("InThis <140s", len([r for r in it if r['length'] < 140]), st.median([r['views'] for r in it if r['length'] < 140]),
      "InThis >=140s", len([r for r in it if r['length'] >= 140]), st.median([r['views'] for r in it if r['length'] >= 140]))
# long videos by opener scope
lw = [r["views"] for r in longs if r["op"].startswith("In this world") and r["n"] != 45]
lt = [r["views"] for r in longs if not r["op"].startswith("In this world")]
print("long world-scope", len(lw), st.median(lw), max(lw), "| long town/other", len(lt), st.median(lt), max(lt))
# views/day
for p in ["F1", "F2", "F3", "F4"]:
    rs = [r for r in A if r["ph"] == p and r["n"] != 45]
    print(p, "age", min(r["age"] for r in rs), max(r["age"] for r in rs), "views/day median", round(st.median([r["views"] / max(r["age"], 1) for r in rs])))
# tone medians
for t in "KHF":
    rs = [r["views"] for r in A if r["tone"] == t and r["n"] != 45]; print("tone", t, len(rs), round(st.median(rs)))
for t in "KHF":
    for p in ["F1", "F2", "F3", "F4"]:
        rs = [r["views"] for r in A if r["tone"] == t and r["ph"] == p and r["n"] != 45]
        if rs: print("  ", t, p, len(rs), round(st.median(rs)))
# ending outcome among long
for o in ["kalah", "menang", "pahit-manis", "terbuka"]:
    rs = [r["views"] for r in longs if r["out"] == o and r["n"] != 45]
    if rs: print("long out", o, len(rs), round(st.median(rs)))
# You see adoption
print("You see videos:", [(r["n"], r["date"][5:], k(r["views"])) for r in A if r["you_see_t"] is not None])
print("exc hook videos:", [(r["n"], r["date"][5:], k(r["views"]), r["exc"]) for r in A if r["exc"] is not None])
