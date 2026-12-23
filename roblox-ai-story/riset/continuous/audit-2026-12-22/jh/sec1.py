from stats import *
def q3(a):
    import statistics as st
    a=sorted(a)
    if len(a)<3: return "/".join(str(round(x,1)) for x in a)
    qs=st.quantiles(a,n=4); return f"{qs[0]:.1f} / {st.median(a):.1f} / {qs[2]:.1f}"
from collections import Counter, defaultdict
V={v['id']:v for v in all_videos()}; tg=twist_gneef(); tr=twist_rilo()
J=defaultdict(list)
for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'jokes.tsv')):
    i,t,ty,q=l.rstrip('\n').split('\t')
    if t!='-': J[i].append((secs(t),ty,q))
def tw(v):
    if v['code']=='C34': return tg[v['title']]
    if v['code']=='C35': return (tr.get(norm(v['title'])),None)
    return (None,None)
CH=[('Gneef',['C34']),('Rilo',['C35']),('SensBlox',['C29','C30','C31']),('R6Rants+Xenost (pembanding)',['C16','C17','C18','C19'])]
TN={'DU':'deadpan','AL':'akibat-harfiah','CB':'callback','SC':'gag-tokoh-samping','CN':'angka-lucu','MR':'meme','IR':'ironi/pembalikan','SD':'merendah-diri','OT':'lain(slapstick/ritme)'}
rows=[]
for nm,codes in CH:
    vs=[v for v in V.values() if v['code'] in codes]
    n=[len(J[v['id']]) for v in vs]; jpm=[len(J[v['id']])/v['dur']*60 for v in vs]
    allj=[(j,v) for v in vs for j in J[v['id']]]
    ty=Counter(j[1] for j,_ in allj)
    pos=[j[0]/v['dur']*100 for j,v in allj]
    dec=[0]*10
    for p in pos: dec[min(int(p/10),9)]+=1
    first=[min(j[0] for j in J[v['id']]) for v in vs if J[v['id']]]
    in20=sum(1 for v in vs if any(j[0]<=20 for j in J[v['id']]))
    print(f"\n### {nm} (n={len(vs)}) total lelucon {sum(n)}")
    import statistics as s
    print(" per video min/med/maks", min(n), s.median(n), max(n), "| per menit Q1/med/Q3", q3(jpm), "| video tanpa lelucon", sum(1 for x in n if x==0))
    print(" tipe:", ', '.join(f"{TN[k]} {c} ({c/sum(n)*100:.0f}%)" for k,c in ty.most_common()))
    print(" posisi % per desil:", dec, "| median posisi", round(s.median(pos)))
    print(" lelucon pertama (dtk) Q1/med/Q3:", q3(first), "| video dgn lelucon <=20 dtk:", in20,"/",len(vs))
    # vs twist
    pre=mid=post=0; aft_last=[]; vids_after_last=0
    for v in vs:
        t,last=tw(v)
        if not t: continue
        for j in J[v['id']]:
            p=j[0]/v['dur']*100
            if p<t-3: pre+=1
            elif last and p>last+1: post+=1
            else: mid+=1
        if last and any(j[0]/v['dur']*100>last+1 for j in J[v['id']]): vids_after_last+=1
    if pre+mid+post:
        lab='sebelum twist / twist..pembalikan akhir / sesudah pembalikan akhir' if nm=='Gneef' else 'sebelum twist / sesudah twist'
        print(" relatif twist:", lab, pre, mid, post, "| video dgn lelucon sesudah pembalikan akhir:", vids_after_last)
    # density in first 25% vs rest
    a=sum(1 for p in pos if p<25)/max(1,len(pos))*100
    print(f" % lelucon di 25% awal: {a:.0f}%")
    mat=[v for v in vs if age_days(v)>=7]
    if len(mat)>10:
        x=[len(J[v['id']])/v['dur']*60 for v in mat]; y=[v['views'] for v in mat]
        print(f" rho lelucon/menit vs views (umur>=7 hr, n={len(mat)}): {spear(x,y):+.2f}; semua n={len(vs)}: {spear(jpm,[v['views'] for v in vs]):+.2f}")
        cnt=[len(J[v['id']]) for v in mat]
        print(f" rho jumlah lelucon vs views: {spear(cnt,y):+.2f}")
        # early gag
        e=[v['views'] for v in mat if any(j[0]<=20 for j in J[v['id']])]; ne=[v['views'] for v in mat if not any(j[0]<=20 for j in J[v['id']])]
        print(f" lelucon <=20 dtk: n={len(e)} med {s.median(e)/1e6:.2f} jt vs tanpa n={len(ne)} med {s.median(ne)/1e6 if ne else 0:.2f} jt")
        # terciles
        srt=sorted(mat,key=lambda v:len(J[v['id']])/v['dur']*60)
        k=len(srt)//3
        for lab,grp in [('rendah',srt[:k]),('tengah',srt[k:-k]),('tinggi',srt[-k:])]:
            print(f"  tertil {lab}: lel/menit {s.median([len(J[v['id']])/v['dur']*60 for v in grp]):.2f}, median views {s.median([v['views'] for v in grp])/1e6:.2f} jt")
        # types present vs views
        for k2 in ['DU','AL','SC','SD','CB','IR']:
            w=[v['views'] for v in mat if any(j[1]==k2 for j in J[v['id']])]; wo=[v['views'] for v in mat if not any(j[1]==k2 for j in J[v['id']])]
            if w and wo: print(f"  punya {TN[k2]}: n={len(w)} {s.median(w)/1e6:.2f} jt vs tidak n={len(wo)} {s.median(wo)/1e6:.2f} jt")
# per video table
print("\n### per video")
for nm,codes in CH:
    for v in sorted([v for v in V.values() if v['code'] in codes],key=lambda v:-v['views']):
        t,last=tw(v); js=J[v['id']]
        print(f"{v['code']}|{v['title'][:26]}|{v['id']}|{v['views']/1e6:.2f}|{v['dur']}|{len(js)}|{len(js)/v['dur']*60:.2f}|{','.join(sorted(set(j[1] for j in js)))}|{t}|{last}|{min([j[0] for j in js],default='-')}")
