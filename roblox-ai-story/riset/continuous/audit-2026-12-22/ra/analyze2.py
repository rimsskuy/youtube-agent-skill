"""Merge auto metrics + manual codes; phase medians; hit vs rest. Writes /tmp/audit/ra/table.md and prints summaries."""
import json, sys, statistics as st
sys.path.insert(0, "/tmp/audit/ra")
from coded import C
A = json.load(open("/tmp/audit/ra/auto.json"))
for r in A: r.update(C[r["n"]])

def phase(r):
    n = r["n"]
    return "F1" if n <= 19 else "F2" if n <= 32 else "F3" if n <= 40 else "F4"
for r in A: r["ph"] = phase(r)

def med(xs):
    xs = [x for x in xs if x is not None]
    return round(st.median(xs), 1) if xs else None
def mmm(xs):
    xs = [x for x in xs if x is not None]
    return f"{min(xs)} / {med(xs)} / {max(xs)}" if xs else "-"
def share(rs, f):
    return f"{sum(1 for r in rs if f(r))}/{len(rs)}"

KEYS = [("views", "views"), ("length", "durasi dtk"), ("words", "kata"), ("wpm", "wpm"), ("sents", "kalimat"), ("wps", "kata/kalimat"),
        ("short_pct", "% kalimat ≤3 kata"), ("said", "kata kerja ujaran"), ("digits", "angka digit"), ("first_I_pct", "'aku' pertama %"),
        ("first_I_sent", "'aku' pertama, kalimat ke-"), ("you25", "you/100 kata 25% awal"), ("IR", "I/100 kata sisa"),
        ("rev1", "ungkapan pertama %"), ("twist", "twist utama %"), ("last", "pembalikan terakhir %"), ("pl", "tanaman dibayar"),
        ("n_reps", "frasa 4–7 kata diulang ≥30 dtk"), ("jk", "lelucon deadpan"), ("last_words", "kata kalimat terakhir"), ("like_pct", "like/views %")]
def stake_pct(r): return r["stake"][1] if r["stake"] else None
def inc_pct(r): return r["inc"][1]

def block(name, rs):
    print(f"\n## {name} (n={len(rs)})")
    for k, lab in KEYS:
        print(f"- {lab}: {mmm([r[k] for r in rs])}")
    print(f"- orang dipertaruhkan %: {mmm([stake_pct(r) for r in rs])}  | tanpa orang lain: {share(rs, lambda r: r['stake'] is None)}")
    print(f"- pemicu %: {mmm([inc_pct(r) for r in rs])}")
    print(f"- 'You see,' ≤10 dtk: {share(rs, lambda r: r['you_see_t'] is not None and r['you_see_t'] <= 10)}")
    print(f"- pengecualian/kelemahan narator di kalimat 1–4: {share(rs, lambda r: r['exc'] is not None)}")
    print(f"- 'In this world': {share(rs, lambda r: r['op'].startswith('In this world'))}")
    print(f"- nada K/H/F: {sum(r['tone']=='K' for r in rs)}/{sum(r['tone']=='H' for r in rs)}/{sum(r['tone']=='F' for r in rs)}")
    print(f"- taruhan nyawa (stk=2): {share(rs, lambda r: r['stk']==2)}")
    print(f"- akhir gelap/kalah: {share(rs, lambda r: r['out']=='kalah')}; menang: {share(rs, lambda r: r['out']=='menang')}")
    print(f"- callback akhir: {share(rs, lambda r: r['cb'])}; kemenangan publik (srev): {share(rs, lambda r: r['srev'])}; anomali langka (rare): {share(rs, lambda r: r['rare'])}")
    print(f"- cast kota bersama (Pip/Brax/Tuck/Fern/Dunk/Bsby/Gus ≥2): {share(rs, lambda r: r['n_cast']>=2)}")

if __name__ == "__main__":
    for p, lab in [("F1", "Fase 1: 'In This Town' pendek/2 menit, 26 Okt–18 Nov"), ("F2", "Fase 2: panjang 'In This …' + 3 judul tanpa aturan, 19 Nov–2 Des"),
                   ("F3", "Fase 3: judul misteri + #shorts #roblox #viral, 5–15 Des"), ("F4", "Fase 4: '<Thing> World', 16–22 Des")]:
        block(lab, [r for r in A if r["ph"] == p])
    hits = [r for r in A if r["views"] >= 1_000_000]
    block("≥1 jt (8)", hits)
    block("< 1 jt tanpa Cave (36)", [r for r in A if r["views"] < 1_000_000 and r["n"] != 45])
    longs = [r for r in A if r["length"] >= 140]
    block("Panjang ≥140 dtk, ≥1 jt (5)", [r for r in longs if r["views"] >= 1_000_000])
    block("Panjang ≥140 dtk, <1 jt tanpa Cave (20)", [r for r in longs if r["views"] < 1_000_000 and r["n"] != 45])
    block("F3 kelompok 'underdog sistem' (Lantern, Key, ClassZero, Knight, Egg, Fish)", [r for r in A if r["n"] in (34, 35, 36, 37, 38, 40)])
    json.dump(A, open("/tmp/audit/ra/merged.json", "w"), ensure_ascii=False, indent=0, default=str)
