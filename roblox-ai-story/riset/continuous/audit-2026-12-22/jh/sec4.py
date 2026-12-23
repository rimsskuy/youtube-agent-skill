from stats import *
V=all_videos(); tg=twist_gneef(); tr=twist_rilo()
groups={'Gneef C34':[v for v in V if v['code']=='C34'],'Rilo C35':[v for v in V if v['code']=='C35'],'SensBlox C29-31':[v for v in V if v['code'] in('C29','C30','C31')],'R6Rants+Xenost C16-19':[v for v in V if v['code'] in('C16','C17','C18','C19')]}
def tw(v):
    if v['code']=='C34': return tg[v['title']][0]
    if v['code']=='C35': return tr.get(norm(v['title']))
    return None
def q3(a):
    a=sorted(a); 
    if len(a)<3: return '/'.join(str(round(x,1)) for x in a)
    qs=st.quantiles(a,n=4); return f"{qs[0]:.1f} / {st.median(a):.1f} / {qs[2]:.1f}"
for g,vs in groups.items():
    N=[narr(v) for v in vs]
    allL=[l for x in N for l in x['sent']]
    b=[sum(1 for l in allL if lo<=l<=hi)/len(allL)*100 for lo,hi in [(1,3),(4,7),(8,12),(13,20),(21,999)]]
    print(f"\n## {g} n={len(vs)}")
    print("kata/kalimat Q1/med/Q3:",q3(allL),"| % kalimat 1-3/4-7/8-12/13-20/21+:",' / '.join(f"{x:.0f}" for x in b))
    print("kalimat terpanjang:",max(allL))
    print("kata per baris panel:",q3([w for x in N for w in x['segw']]))
    print("tanya per video:",q3([x['q'] for x in N]),"| video dgn >=1 tanya:",sum(1 for x in N if x['q']),"/",len(N))
    print("you per100 (tanpa 'you see'):",q3([(len(x['you'])-x['yousee'])/x['n']*100 for x in N]))
    print("you per100 di 25% awal vs sisa:",q3([sum(1 for t in x['you'] if t<v['dur']*.25)/max(1,x['n']*.25)*100 for x,v in zip(N,vs)]),'vs',q3([sum(1 for t in x['you'] if t>=v['dur']*.25)/max(1,x['n']*.75)*100 for x,v in zip(N,vs)]))
    print("I/me per100:",q3([len(x['me'])/x['n']*100 for x in N]))
    print("emosi per100:",q3([len(x['emo'])/x['n']*100 for x in N]))
    eq=[0]*4
    for x,v in zip(N,vs):
        for t in x['emo']: eq[min(int(t/v['dur']*4),3)]+=1
    print("sebaran kata emosi per kuartal durasi (%):",[round(c/sum(eq)*100) for c in eq])
    wd=[st.median([x['wpm_dec'][i] for x in N]) for i in range(10)]
    print("wpm median per desil 0-10..90-100%:",' '.join(f"{w:.0f}" for w in wd))
    # around twist
    pre=[];post=[];base=[]
    for x,v in zip(N,vs):
        t=tw(v)
        if not t: continue
        wt=words_timed(v); D=v['dur']; T=[b for _,b in wt]
        def rate(a,b2): 
            a=max(0,a);b2=min(D,b2); c=sum(1 for z in T if a<=z<b2); return c/(b2-a)*60 if b2>a else None
        tt=t/100*D
        pre.append(rate(tt-0.1*D,tt)); post.append(rate(tt,tt+0.1*D)); base.append(x['wpm'])
    if pre: print("wpm 10% sebelum twist / 10% sesudah / video:",q3(pre),'|',q3(post),'|',q3(base), "| n",len(pre), "| sesudah<sebelum:",sum(1 for a,b in zip(pre,post) if b<a))
    P=[x['pauses'] for x in N]
    print("jeda-proksi per video:",q3([len(p) for p in P]))
    pq=[0]*10; 
    for p,v in zip(P,vs):
        for t,_,_ in p: pq[min(int(t/v['dur']*10),9)]+=1
    print("sebaran jeda-proksi per desil:",pq)
    if pre:
        near=0;tot=0
        for p,v in zip(P,vs):
            t=tw(v)
            if not t: continue
            for a,_,_ in p:
                tot+=1
                if abs(a/v['dur']*100-t)<=8: near+=1
        print("jeda-proksi dalam ±8% dari twist:",near,"/",tot)
    # correlations
    if len(vs)>20:
        vw=[v['views'] for v in vs]
        for nm,f in [('kata/kalimat',lambda x:st.mean(x['sent'])),('tanya',lambda x:x['q']),('you/100',lambda x:(len(x['you'])-x['yousee'])/x['n']*100),('emosi/100',lambda x:len(x['emo'])/x['n']*100),('jeda',lambda x:len(x['pauses'])),('wpm',lambda x:x['wpm'])]:
            vals=[f(x) for x in N]
            mat=[i for i,v in enumerate(vs) if age_days(v)>=7]
            print(f"rho {nm}: semua {spear(vals,vw):+.2f} | umur>=7hr n={len(mat)} {spear([vals[i] for i in mat],[vw[i] for i in mat]):+.2f}")
