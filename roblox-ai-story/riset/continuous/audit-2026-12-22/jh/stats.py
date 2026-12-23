import re, statistics as st
from parse import *
def rank(a):
    s=sorted(range(len(a)),key=lambda i:a[i]); r=[0]*len(a); i=0
    while i<len(a):
        j=i
        while j+1<len(a) and a[s[j+1]]==a[s[i]]: j+=1
        for k in range(i,j+1): r[s[k]]=(i+j)/2+1
        i=j+1
    return r
def spear(x,y):
    rx,ry=rank(x),rank(y); mx,my=st.mean(rx),st.mean(ry)
    num=sum((a-mx)*(b-my) for a,b in zip(rx,ry)); den=(sum((a-mx)**2 for a in rx)*sum((b-my)**2 for b in ry))**.5
    return num/den if den else 0
def age_days(v):
    import datetime
    d=datetime.datetime.strptime(v['date'],'%b %d %Y'); return (datetime.datetime(2026,12,22)-d).days
EMO=set('love loved scared afraid terrified cry cried crying tears heart hate hated alone happy sad miss missed screamed scream smile smiled hug hugged hurt lonely sorry shaking froze panic proud laughed laugh'.split())
YOU=re.compile(r"^(you|your|you're|you've|you'd|you'll|yourself|yours)$",re.I)
ME=re.compile(r"^(i|me|my|mine|i'm|i'd|i've|i'll|myself)$",re.I)
def clean(w): return re.sub(r"[^a-z']","",w.lower().replace('’',"'"))
def narr(v):
    wt=words_timed(v); W=[clean(w) for w,_ in wt]; T=[t for _,t in wt]; D=v['dur']; n=len(W)
    S=sentences(v); L=[len(s.split()) for _,s in S]
    q=sum(1 for _,s in S if s.rstrip('"”').endswith('?'))
    you=[T[i] for i,w in enumerate(W) if YOU.match(w)]
    yousee=len(re.findall(r'\byou see\b',' '.join(W)))
    me=[T[i] for i,w in enumerate(W) if ME.match(w)]
    emo=[T[i] for i,w in enumerate(W) if w in EMO]
    dec=[0]*10
    for t in T: dec[min(int(t/D*10),9)]+=1
    wpm_dec=[c/(D/10)*60 for c in dec]
    segw=[len(x.split()) for _,x in v['segs']]
    # pause proxy: seconds per word of segment vs video median
    sp=[]
    S2=v['segs']
    for i,(t,x) in enumerate(S2[:-1]):
        w=len(x.split()); g=S2[i+1][0]-t
        if w: sp.append((t,g,w,g/w))
    med=st.median([a[3] for a in sp]) if sp else 0
    pauses=[(t,g,w) for t,g,w,r in sp if g-w*med>=1.5]
    return dict(n=n,sent=L,q=q,you=you,yousee=yousee,me=me,emo=emo,wpm_dec=wpm_dec,segw=segw,pauses=pauses,wpm=n/D*60)
