import csv, json, re, statistics as st, sys
from collections import Counter, defaultdict
T='/home/user/youtube-agent-skill/roblox-ai-story/riset/continuous/transkrip/'
A='/home/user/youtube-agent-skill/roblox-ai-story/riset/continuous/audit-2026-12-22/'
def sec(s): m,s2=s.split(':'); return int(m)*60+int(s2)
def kappa(pairs):
    n=len(pairs)
    if n==0: return float('nan'),0
    po=sum(a==b for a,b in pairs)/n
    ca=Counter(a for a,_ in pairs); cb=Counter(b for _,b in pairs)
    pe=sum(ca[k]*cb[k] for k in set(ca)|set(cb))/n/n
    return ((po-pe)/(1-pe) if pe<1 else 1.0), po
# coder2
rows=list(csv.DictReader(open('/home/user/youtube-agent-skill/roblox-ai-story/riset/continuous/audit-2026-12-22/irr/coder2.tsv'),delimiter='\t'))
ch={};dur={};hook2={};nov2={};tw2={};rv2={};j2=defaultdict(list)
for r in rows:
    i=r['id'];ch[i]=r['ch']
    k=r['kind']
    if k=='dur': dur[i]=sec(r['mss'])
    elif k=='hook': hook2[i]=r['code']
    elif k=='nov': nov2[i]=r['code']
    elif k=='twist': tw2[i]=sec(r['mss'])
    elif k=='rev': rv2[i]=sec(r['mss'])
    elif k=='joke' and r['mss']!='-': j2[i].append((sec(r['mss']),r['code']))
ids=list(dur)
# segment starts
seg={}
for i in ids:
    pre='C34-' if ch[i]=='G' else 'C35-'
    seg[i]=sorted({sec(l.split()[0]) for l in open(T+pre+i+'.txt') if re.match(r'^\d+:\d\d ',l)})
def sidx(i,t): return max(k for k,s in enumerate(seg[i]) if s<=t)
# coder1
j1=defaultdict(list)
for l in open(A+'jh/jokes.tsv'):
    p=l.rstrip('\n').split('\t')
    if p[0] in dur and p[1]!='-': j1[p[0]].append((sec(p[1]),p[2]))
hook1={d['id']:d['code'] for d in json.load(open(A+'jh/hooks.json')) if d['id'] in dur}
nov1={}
for l in open(A+'jh/premis.tsv'):
    p=l.rstrip('\n').split('\t')
    if p[0] in dur: nov1[p[0]]=p[4]
# twist coder1: Gneef Lampiran C by title, Rilo §1 table by title
title={r['id']:r['note'] for r in rows if r['kind']=='dur'}
tw1={};rv1={}
g=open(A+'analisis-naskah-48-gneef.md').read().split('## Lampiran C')[1].split('## Lampiran D')[0]
for l in g.splitlines():
    c=[x.strip() for x in l.strip('|').split('|')]
    if len(c)>=7:
        for i in ids:
            if ch[i]=='G' and re.sub(r'[^\w ]','',c[0]).strip()==title[i]: tw1[i]=float(c[5]); rv1[i]=float(c[6])
rmap={'1Kgv0B37uks':'Say Someone','10zCy5GbpAs':'Ninth BELL','4TqIsm8VX4w':'WORST egg','9IrDGlYQCEY':'Empty LANTERN','BQ-dw4x1Eqo':'Scarecrow','d7LtT2E8VUM':'Cave World','jkwXzwjxUAc':'Never Stop Digging','y_fewx-cBug':'ZERO Kill'}
for l in open(A+'analisis-naskah-45-rilo.md'):
    c=[x.strip() for x in l.strip().strip('|').split('|')]
    if len(c)>=12:
        for i,k in rmap.items():
            if k in c[2]: tw1[i]=float(c[9])
out=[]
P=lambda *a: out.append(' '.join(str(x) for x in a))
# joke matching, greedy nearest within +-1 segment
def match(i):
    a=sorted(j1[i]); b=sorted(j2[i]); used=set(); m=[]
    cand=sorted(((abs(sidx(i,x[0])-sidx(i,y[0])),abs(x[0]-y[0]),ia,ib) for ia,x in enumerate(a) for ib,y in enumerate(b) if abs(sidx(i,x[0])-sidx(i,y[0]))<=1))
    ua=set();ub=set()
    for _,_,ia,ib in cand:
        if ia in ua or ib in ub: continue
        ua.add(ia);ub.add(ib);m.append((a[ia],b[ib]))
    return m,[a[k] for k in range(len(a)) if k not in ua],[b[k] for k in range(len(b)) if k not in ub]
res={}
for grp,sel in [('Gneef',[i for i in ids if ch[i]=='G']),('Rilo',[i for i in ids if ch[i]=='R']),('Semua',ids)]:
    M=[];n1=n2=0;FN=[];FP=[]
    for i in sel:
        m,fn,fp=match(i); M+=m; n1+=len(j1[i]); n2+=len(j2[i]); FN+=[(i,)+x for x in fn]; FP+=[(i,)+x for x in fp]
    p=len(M)/n2; r=len(M)/n1; f=2*p*r/(p+r)
    k,po=kappa([(a[1],b[1]) for a,b in M])
    res[grp]=dict(n1=n1,n2=n2,tp=len(M),P=p,R=r,F1=f,kappa=k,po=po,conf=Counter((a[1],b[1]) for a,b in M if a[1]!=b[1]),FN=FN,FP=FP)
    P(grp,'c1',n1,'c2',n2,'match',len(M),'P %.2f R %.2f F1 %.2f'%(p,r,f),'kappa tipe %.2f (agree %.2f, n=%d)'%(k,po,len(M)))
    P('  beda tipe:',dict(res[grp]['conf']))
    P('  hanya c1:',FN); P('  hanya c2:',FP)
kh,ph=kappa([(hook1[i],hook2[i]) for i in ids]); P('hook kappa %.2f agree %.2f n=%d'%(kh,ph,len(ids)))
P('  hook beda:',[(title[i],hook1[i],hook2[i]) for i in ids if hook1[i]!=hook2[i]])
gn=[i for i in ids if i in nov1]
kn,pn=kappa([(nov1[i],nov2[i]) for i in gn]); P('novelty kappa %.2f agree %.2f n=%d'%(kn,pn,len(gn)))
ordv={'daur':0,'campuran':1,'baru':2}
# weighted (linear) kappa
def wkappa(pairs,cats):
    n=len(pairs); k=len(cats); w=lambda a,b:abs(cats.index(a)-cats.index(b))/(k-1)
    ca=Counter(a for a,_ in pairs); cb=Counter(b for _,b in pairs)
    do=sum(w(a,b) for a,b in pairs)/n; de=sum(ca[a]*cb[b]*w(a,b) for a in cats for b in cats)/n/n
    return 1-do/de
P('novelty weighted kappa %.2f'%wkappa([(nov1[i],nov2[i]) for i in gn],['daur','campuran','baru']))
P('  novelty beda:',[(title[i],nov1[i],nov2[i]) for i in gn if nov1[i]!=nov2[i]])
P('  sebaran c1',Counter(nov1[i] for i in gn),'c2',Counter(nov2[i] for i in gn))
# twist
dt=[];dr=[]
for i in ids:
    t2=100*tw2[i]/dur[i]; r2=100*rv2[i]/dur[i]
    P('twist',ch[i],title[i],'c1',tw1.get(i),'c2 %.0f'%t2,'| rev c1',rv1.get(i),'c2 %.0f'%r2)
    dt.append((ch[i],abs(tw1[i]-t2)))
    if i in rv1: dr.append(abs(rv1[i]-r2))
for g in 'GR': P('MAD twist',g,'%.1f'%st.mean([d for c,d in dt if c==g]),'median %.1f'%st.median([d for c,d in dt if c==g]))
P('MAD twist semua %.1f'%st.mean(d for _,d in dt)); P('MAD rev (Gneef) %.1f median %.1f'%(st.mean(dr),st.median(dr)))
P('twist <=10 poin: %d/%d'%(sum(d<=10 for _,d in dt),len(dt)))
# recompute published numbers on sample
for g in 'GR':
    sel=[i for i in ids if ch[i]==g]
    jm1=[len(j1[i])/(dur[i]/60) for i in sel]; jm2=[len(j2[i])/(dur[i]/60) for i in sel]
    P(g,'jokes/menit median c1 %.2f c2 %.2f'%(st.median(jm1),st.median(jm2)),'| jokes/video median c1',st.median([len(j1[i]) for i in sel]),'c2',st.median([len(j2[i]) for i in sel]))
    P(g,'twist median c1 %.0f c2 %.0f'%(st.median([tw1[i] for i in sel]),st.median([100*tw2[i]/dur[i] for i in sel])))
    if g=='G': P(g,'rev median c1 %.0f c2 %.0f'%(st.median([rv1[i] for i in sel]),st.median([100*rv2[i]/dur[i] for i in sel])))
    f1=[min(t for t,_ in j1[i]) for i in sel if j1[i]]; f2=[min(t for t,_ in j2[i]) for i in sel if j2[i]]
    P(g,'lelucon pertama median dtk c1',st.median(f1),'c2',st.median(f2))
    # share in 70-80% and after twist
    for nm,J in (('c1',j1),('c2',j2)):
        allp=[100*t/dur[i] for i in sel for t,_ in J[i]]
        bt=sum(1 for i in sel for t,_ in J[i] if 100*t/dur[i]<(tw1[i] if nm=='c1' else 100*tw2[i]/dur[i]))
        P(g,nm,'n',len(allp),'di 70-80%%: %d'%sum(70<=p<80 for p in allp),'sebelum twist %d (%.0f%%)'%(bt,100*bt/len(allp)))
    for nm,J in (('c1',j1),('c2',j2)):
        P(g,nm,'komposisi tipe',dict(Counter(c for i in sel for _,c in J[i]).most_common()))
# per-video counts
for i in ids: P('per-video',ch[i],title[i],len(j1[i]),len(j2[i]))
print('\n'.join(out))
json.dump({k:{kk:(vv if not isinstance(vv,Counter) else dict(vv)) for kk,vv in v.items() if kk not in('FN','FP','conf')} for k,v in res.items()},open('/home/user/youtube-agent-skill/roblox-ai-story/riset/continuous/audit-2026-12-22/irr/joke_stats.json','w'),indent=1)
# sensitivity: main-twist alternates noted before comparison
twm=dict(tw2)
for r in rows:
    if r['kind']=='twistm': twm[r['id']]=sec(r['mss'])
d=[(ch[i],abs(tw1[i]-100*twm[i]/dur[i])) for i in ids]
print('SENS twist utama-alt MAD G %.1f R %.1f semua %.1f; <=10 poin %d/20'%(st.mean(x for c,x in d if c=='G'),st.mean(x for c,x in d if c=='R'),st.mean(x for _,x in d),sum(x<=10 for _,x in d)))
for g in 'GR':
    sel=[i for i in ids if ch[i]==g]
    print('SENS',g,'twist median alt c2 %.0f'%st.median([100*twm[i]/dur[i] for i in sel]))
    bt=sum(1 for i in sel for t,_ in j2[i] if t<twm[i]); n=sum(len(j2[i]) for i in sel)
    print('SENS',g,'c2 sebelum twist(alt) %d/%d = %.0f%%'%(bt,n,100*bt/n))
# exclude contaminated joke videos
ex={'-tZ70v_ORU4','F6Fzt-SPAwY'}
M=0;n1=n2=0;pairs=[]
for i in ids:
    if i in ex: continue
    m,_,_=match(i); M+=len(m); n1+=len(j1[i]); n2+=len(j2[i]); pairs+=[(a[1],b[1]) for a,b in m]
p=M/n2;r=M/n1;print('SENS jokes tanpa Ugly/Light: P %.2f R %.2f F1 %.2f kappa %.2f n=%d'%(p,r,2*p*r/(p+r),kappa(pairs)[0],M))
clean=[i for i in ids if i not in {'4J9jkz03LyM','c6WMDv-vQ2c','y_fewx-cBug'}]
print('SENS hook tanpa 3 terkontaminasi: kappa %.2f agree %.2f n=%d'%(kappa([(hook1[i],hook2[i]) for i in clean])+(len(clean),)))
# collapsed joke types: DU/IR/AL vs SC/SD vs CB vs OT/MR/CN
col={'DU':'deadpan-ironi','IR':'deadpan-ironi','AL':'AL','SC':'tokoh','SD':'tokoh','CB':'CB','OT':'lain','MR':'lain','CN':'lain'}
allp=[]
for i in ids:
    m,_,_=match(i); allp+=[(col[a[1]],col[b[1]]) for a,b in m]
print('SENS kappa tipe 5 kelompok (DU+IR, AL, SC+SD, CB, lain): %.2f agree %.2f'%kappa(allp))
