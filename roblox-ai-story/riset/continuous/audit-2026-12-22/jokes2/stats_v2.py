#!/usr/bin/env python3
"""Recompute joke/twist stats from jokes_v2.tsv + twists_v2.tsv (codebook PLAYBOOK §16.6).
Usage: python3 -I stats_v2.py <transkrip_dir>  -> prints JSON + writes stats_v2.json, twists_v2_pct.tsv"""
import sys, os, re, json, glob, random, statistics as st
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
TR = sys.argv[1]
READ_DAY = date(2026, 12, 22)          # transcripts read 22 Des; same basis as PLAYBOOK n=37/40
MON = {m: i for i, m in enumerate('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(), 1)}
GROUP = {'DU': 'DU+IR', 'IR': 'DU+IR', 'AL': 'AL', 'SC': 'SC+SD', 'SD': 'SC+SD', 'CB': 'CB'}

def sec(m):
    a, b = m.split(':'); return int(a) * 60 + int(b)

def rank(xs):
    o = sorted(range(len(xs)), key=lambda i: xs[i]); r = [0.0] * len(xs); i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and xs[o[j + 1]] == xs[o[i]]: j += 1
        for k in range(i, j + 1): r[o[k]] = (i + j) / 2 + 1
        i = j + 1
    return r

def spearman(x, y):
    rx, ry = rank(x), rank(y); mx, my = st.mean(rx), st.mean(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = (sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry)) ** .5
    return num / den if den else float('nan')

def perm_p(x, y, n=5000, seed=1):
    r0 = abs(spearman(x, y)); rnd = random.Random(seed); yy = list(y); hit = 0
    for _ in range(n):
        rnd.shuffle(yy); hit += abs(spearman(x, yy)) >= r0 - 1e-12
    return (hit + 1) / (n + 1)

assert abs(spearman([1, 2, 3, 4], [10, 20, 30, 40]) - 1) < 1e-9
assert abs(spearman([1, 2, 3, 4], [4, 3, 2, 1]) + 1) < 1e-9
assert rank([5, 1, 5]) == [2.5, 1.0, 2.5]

# headers: channel, views, date
meta = {}
for f in glob.glob(os.path.join(TR, 'C3[4-5]-*.txt')) + [glob.glob(os.path.join(TR, p))[0] for p in ('C29-*', 'C30-*', 'C31-*')]:
    h = open(f, encoding='utf-8').readline()
    ch = {'C34': 'Gneef', 'C35': 'Rilo'}.get(os.path.basename(f)[:3], 'SensBlox')
    vid = re.search(r'— ([\w-]{11}) —', h).group(1)
    views = int(re.search(r'— ([\d,]+) views', h).group(1).replace(',', ''))
    m = re.search(r'(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) (\d+) (\d{4})', h)
    meta[vid] = dict(ch=ch, views=views, date=date(int(m.group(3)), MON[m.group(1)], int(m.group(2))))

tw = {}
for line in open(os.path.join(HERE, 'twists_v2.tsv'), encoding='utf-8').read().splitlines()[1:]:
    v, dur, fr, mt, fin, note = line.split('\t')
    tw[v] = dict(dur=sec(dur), first=sec(fr), main=sec(mt), final=sec(fin))
jokes = {v: [] for v in tw}
for line in open(os.path.join(HERE, 'jokes_v2.tsv'), encoding='utf-8').read().splitlines()[1:]:
    v, mss, text, typ, flag = (line.split('\t') + [''])[:5]
    if typ == '-': continue
    jokes[v].append(dict(t=sec(mss), typ=typ, haru=flag == 'haru'))
assert set(tw) == set(meta), set(tw) ^ set(meta)

with open(os.path.join(HERE, 'twists_v2_pct.tsv'), 'w', encoding='utf-8') as o:
    o.write('video_id\tchannel\tfirst_reveal_pct\tmain_twist_pct\tfinal_reversal_pct\n')
    for v, d in sorted(tw.items(), key=lambda kv: meta[kv[0]]['ch']):
        o.write(f"{v}\t{meta[v]['ch']}\t" + '\t'.join(f"{100 * d[k] / d['dur']:.0f}" for k in ('first', 'main', 'final')) + '\n')

def q(xs):
    xs = sorted(xs); n = len(xs)
    if n < 2: return [round(x, 2) for x in xs * 3]
    qs = st.quantiles(xs, n=4, method='inclusive'); return [round(qs[0], 2), round(st.median(xs), 2), round(qs[2], 2)]

def channel_stats(vids, drop_haru=False):
    J = {v: [j for j in jokes[v] if not (drop_haru and j['haru'])] for v in vids}
    per_min = {v: len(J[v]) / (tw[v]['dur'] / 60) for v in vids}
    allj = [(v, j) for v in vids for j in J[v]]
    pos = [j['t'] / tw[v]['dur'] for v, j in allj]
    n = len(allj)
    before_main = sum(j['t'] < tw[v]['main'] for v, j in allj)
    before_first = sum(j['t'] < tw[v]['first'] for v, j in allj)
    after_fin = {v: [j['typ'] + ('*' if j['haru'] else '') for j in J[v] if j['t'] > tw[v]['final']] for v in vids}
    types = {}
    for _, j in allj: types[j['typ']] = types.get(j['typ'], 0) + 1
    groups = {}
    for k, c in types.items(): groups[GROUP.get(k, 'lain')] = groups.get(GROUP.get(k, 'lain'), 0) + c
    firsts = [min(j['t'] for j in J[v]) for v in vids if J[v]]
    old = [v for v in vids if (READ_DAY - meta[v]['date']).days >= 7]
    rho = spearman([per_min[v] for v in old], [meta[v]['views'] for v in old]) if len(old) > 3 else None
    deciles = [sum(int(min(p, 0.9999) * 10) == d for p in pos) for d in range(10)]
    return dict(
        n_videos=len(vids), n_jokes=n, jokes_per_video_q=q([len(J[v]) for v in vids]),
        jokes_per_min_q=q(list(per_min.values())),
        first_joke_s_q=q(firsts),
        share_first25=round(sum(p < .25 for p in pos) / n, 3) if n else None,
        share_before_main_twist=round(before_main / n, 3) if n else None,
        share_before_first_reveal=round(before_first / n, 3) if n else None,
        zone70_85=sum(.70 <= p < .85 for p in pos), zone70_80=sum(.70 <= p < .80 for p in pos),
        deciles=deciles,
        videos_joke_after_final=sum(bool(a) for a in after_fin.values()),
        types_after_final=sorted(sum(after_fin.values(), [])),
        types={k: types[k] for k in sorted(types, key=lambda k: -types[k])},
        type_pct={k: round(100 * types[k] / n) for k in sorted(types, key=lambda k: -types[k])},
        groups=groups,
        spearman_jpm_views=None if rho is None else dict(n=len(old), rho=round(rho, 3),
            p_perm=round(perm_p([per_min[v] for v in old], [meta[v]['views'] for v in old]), 3)),
        first_reveal_pct_q=q([100 * tw[v]['first'] / tw[v]['dur'] for v in vids]),
        main_twist_pct_q=q([100 * tw[v]['main'] / tw[v]['dur'] for v in vids]),
        final_reversal_pct_q=q([100 * tw[v]['final'] / tw[v]['dur'] for v in vids]),
        main_twist_in_53_68=sum(53 <= 100 * tw[v]['main'] / tw[v]['dur'] <= 68 for v in vids),
        final_in_81_91=sum(81 <= 100 * tw[v]['final'] / tw[v]['dur'] <= 91 for v in vids),
    )

out = {}
for ch in ('Gneef', 'Rilo', 'SensBlox'):
    vids = sorted(v for v in tw if meta[v]['ch'] == ch)
    out[ch] = channel_stats(vids)
    out[ch + ' (tanpa penutup haru)'] = channel_stats(vids, drop_haru=True)
# Gneef hits >= 10 jt
hits = [v for v in tw if meta[v]['ch'] == 'Gneef' and meta[v]['views'] >= 10_000_000]
out['Gneef hit >=10jt'] = dict(n=len(hits), jpm=sorted(round(len(jokes[v]) / (tw[v]['dur'] / 60), 2) for v in hits),
                               first_joke_s=sorted(min(j['t'] for j in jokes[v]) for v in hits if jokes[v]))
# joke <=20 s vs none, Gneef age>=7d
g_old = [v for v in tw if meta[v]['ch'] == 'Gneef' and (READ_DAY - meta[v]['date']).days >= 7]
early = [meta[v]['views'] for v in g_old if jokes[v] and min(j['t'] for j in jokes[v]) <= 20]
late = [meta[v]['views'] for v in g_old if not (jokes[v] and min(j['t'] for j in jokes[v]) <= 20)]
out['Gneef lelucon<=20dtk vs tidak (median views)'] = dict(n_early=len(early), med_early=st.median(early),
                                                         n_late=len(late), med_late=st.median(late))
# second-coder sample (seed 42), same videos
samp = [l.split()[1] for l in open(sys.argv[2]).read().split('\n') if l.strip()] if len(sys.argv) > 2 else []
if samp:
    for ch in ('Gneef', 'Rilo'):
        s = [v for v in samp if v in tw and meta[v]['ch'] == ch]
        out['sampel IRR ' + ch] = channel_stats(s)
json.dump(out, open(os.path.join(HERE, 'stats_v2.json'), 'w'), indent=1, default=str)
print(json.dumps(out, indent=1, default=str))
