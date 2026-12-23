import json,statistics as s
d=json.load(open('merged.json'))
def med(xs):
    xs=[x for x in xs if x is not None]; return (min(xs),s.median(xs),max(xs)) if xs else None
G={'A early short In This Town (26 Okt-18 Nov)':range(1,20),
   'B long In This... titles (19 Nov-2 Des)':[20,21,22,23,24,26,27,31,32],
   'C long mystery titles (25 Nov-15 Des)':[25,28,29,30,33,34,35,36,37,38,39,40],
   'D <Thing> World (16-22 Des)':range(41,46),
   'Dec all long (1-22 Des)':range(31,46),
   '>=1jt':[v['n'] for v in d if v['views']>=1e6],
   '<1jt long>=140':[v['n'] for v in d if v['views']<1e6 and v['length']>=140]}
by={v['n']:v for v in d}
for g,ns in G.items():
    V=[by[n] for n in ns]
    print('##',g,'n=',len(V))
    for k in ['views','length','words','wpm','twist','last','first_I_pct','I25','you25']:
        print(' ',k,med([v.get(k) for v in V]))
    print('  stake%',med([v['stake'][1] if v.get('stake') else None for v in V]),'no-other',sum(1 for v in V if not v.get('stake')))
    print('  YouSee<=10',sum(1 for v in V if v.get('you_see_t') is not None and v['you_see_t']<=10),'/',len(V))
    print('  stk nyawa',sum(1 for v in V if v.get('stk')==2),'exc',sum(1 for v in V if v.get('exc')),'tone',{t:sum(1 for v in V if v['tone']==t) for t in 'KHF'})
    print('  ends',[v['end'] for v in V])
    print('  age<7',[v['n'] for v in V if v['age']<7])
