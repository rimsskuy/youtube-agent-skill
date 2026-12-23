import re, glob, json, os
D='/home/user/youtube-agent-skill/roblox-ai-story/riset/continuous/transkrip/'
A='/home/user/youtube-agent-skill/roblox-ai-story/riset/continuous/audit-2026-12-22/'
def secs(t):
    p=[int(x) for x in t.split(':')]; return p[0]*60+p[1]
def load(path):
    L=open(path).read().splitlines()
    h=L[0]
    m=re.match(r'# (C\d+) (\S+) — "(.*?)" — (\S+) — ([\d,]+) views.*?, ([A-Z][a-z]{2} \d+ \d{4}), (\d+:\d\d)',h)
    code,ch,title,vid,views,date,dur=m.groups()
    segs=[]
    for l in L[1:]:
        mm=re.match(r'^(\d+:\d\d) (.*)',l)
        if mm:
            txt=re.sub(r'\[[a-z ]+\]','',mm.group(2)); txt=re.sub(r'\s+',' ',txt).strip()
            segs.append((secs(mm.group(1)),txt))
    return dict(code=code,ch=ch,title=title,id=vid,views=int(views.replace(',','')),date=date,dur=secs(dur),segs=segs,file=os.path.basename(path))
def words_timed(v):
    """list of (word, est_time) interpolated within segments"""
    out=[]; S=v['segs']
    for i,(t,txt) in enumerate(S):
        t2=S[i+1][0] if i+1<len(S) else v['dur']
        w=txt.split()
        for j,x in enumerate(w): out.append((x,t+(t2-t)*j/max(len(w),1)))
    return out
def sentences(v):
    """sentences with start time"""
    wt=words_timed(v); sents=[]; cur=[]; st=None
    for w,t in wt:
        if not cur: st=t
        cur.append(w)
        if re.search(r'[.!?]["”]?$',w): sents.append((st,' '.join(cur))); cur=[]
    if cur: sents.append((st,' '.join(cur)))
    return sents
def twist_gneef():
    T={}; txt=open(A+'analisis-naskah-48-gneef.md').read()
    sec=txt.split('## Lampiran C')[1].split('## Lampiran D')[0]
    for l in sec.splitlines():
        c=[x.strip() for x in l.split('|')]
        if len(c)>8 and re.match(r'\d+$',c[6] or ''): T[c[1]]=(int(c[6]),int(c[7]))
    return T
def norm(t): return re.sub(r'[^a-z]','',t.lower().replace('#shorts','').replace('#roblox','').replace('#viral',''))[:24]
def twist_rilo():
    T={}; txt=open(A+'analisis-naskah-45-rilo.md').read().split('## 2.')[0]
    for l in txt.splitlines():
        c=[x.strip() for x in l.split('|')]
        if len(c)>10 and re.match(r'\d+$',c[1]): T[norm(c[3])]=int(c[10]) if c[10].isdigit() else None
    return T
def all_videos():
    V=[]
    for pat in ['C34-*','C35-*','C29-*','C30-*','C31-*','C16-*','C17-*','C18-*','C19-*']:
        for f in sorted(glob.glob(D+pat+'.txt')): V.append(load(f))
    return V
if __name__=='__main__':
    V=all_videos(); tg=twist_gneef(); tr=twist_rilo()
    print(len(V), len(tg), len(tr))
    miss=[v['title'] for v in V if v['code']=='C34' and v['title'] not in tg]; print('miss g',miss)
    miss=[v['title'] for v in V if v['code']=='C35' and norm(v['title']) not in tr]; print('miss r',miss[:5])
