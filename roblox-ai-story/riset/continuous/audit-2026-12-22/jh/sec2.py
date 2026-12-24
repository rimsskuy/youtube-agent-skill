from stats import *
V=all_videos()
txt=open(A+'analisis-naskah-48-gneef.md').read().split('## Lampiran B')[1].split('## Lampiran C')[0]
G={}
for l in txt.splitlines():
    c=[x.strip() for x in l.split('|')]
    if len(c)>5 and c[1].isdigit(): G[c[2]]=c[4]
R={'0GZ2yNb3Yg0':'b P','10zCy5GbpAs':'e P','1Kgv0B37uks':'d M','3Wj7uV0kWL0':'e W','3fg6oGmXWcI':'e W','4TqIsm8VX4w':'g W','5C0n2M3x598':'e W','7Sjl-iHvOak':'k M','7biUhHeMDbs':'g K','8FMvIBLsZlo':'a W','8Ju6NmreppI':'h W','8k-1fk5ldV4':'a S','8vcNd-Ja1u4':'i W','9IrDGlYQCEY':'g P','BQ-dw4x1Eqo':'d W','C39OefgzcmU':'d P','C5I2JDZ2lwo':'d S','CpbdtrGXjN4':'d M','Ec-bTH6lJ8c':'d P','GNyNuRpdlxQ':'b R','GgSnAyF14ew':'h W','H-boJy2KzLU':'e W','ID8xYo3h75Y':'e M','KcHS4Ekiqas':'i K','L6_ckX08_Pc':'e M','QF8XEUrnmhI':'g K','SDzzGCwDzRU':'h W','SJrfuY0T8DQ':'g K','UZng2WfshGI':'h W','VnPW-HvbYY0':'b M','XxV-Zf8JB2k':'e M','a4HYp_9Bmy0':'g K','d7LtT2E8VUM':'g K','dkXHQOX8uB0':'e M','dz0dotoxtIs':'e K','e_Uo0iQSens':'b K','fqTc4luYQcg':'e W','gAkzZtIxM-k':'g M','jkwXzwjxUAc':'e W','og_UYI6W0Jc':'c W','qCjI-Yuhfd8':'d W','rnaYZtbLLhE':'d S','vcOd_FNPfAs':'b M','y_fewx-cBug':'k W','ymXY--RDP8g':'e M',
'YC7kiScw35Q':'e M','XgHrK-zRj2k':'e W','kVLq4xxQKUE':'e R','afV4GJC0Nig':'a M','E5pbXk7EHvg':'b W','nn3_MOuxoho':'d M','qHepekW6cLs':'j K'}
NAR={'0GZ2yNb3Yg0','10zCy5GbpAs','7Sjl-iHvOak','8vcNd-Ja1u4','9IrDGlYQCEY','C39OefgzcmU','C5I2JDZ2lwo','Ec-bTH6lJ8c','KcHS4Ekiqas','QF8XEUrnmhI','rnaYZtbLLhE','y_fewx-cBug'}
rows=[]
for v in V:
    S=sentences(v); code=(G.get(v['title'],'?') if v['code']=='C34' else R[v['id']].split()[0])
    l2=R[v['id']].split()[1] if v['id'] in R else ''
    e1=S[1][0] if len(S)>1 else v['dur']
    rows.append(dict(v=v,code=code,l2=l2,w1=len(S[0][1].split()),t1=e1,w12=len(S[0][1].split())+len(S[1][1].split()),t2=S[2][0] if len(S)>2 else 0,age=age_days(v)))
for ch,codes in [('Gneef',['C34']),('Rilo',['C35']),('lain',['C29','C30','C31','C16','C17','C18','C19'])]:
    rr=[r for r in rows if r['v']['code'] in codes]
    print(f"\n{ch}: kata kal1 {q3([r['w1'] for r in rr]) if False else ''}")
    import statistics as s
    def q(a): a=sorted(a); return f"{a[0]:.1f}/{s.median(a):.1f}/{a[-1]:.1f}"
    print(" kata kal1 min/med/max",q([r['w1'] for r in rr])," dtk akhir kal1",q([r['t1'] for r in rr]), " kata kal1+2",q([r['w12'] for r in rr]),"dtk akhir kal2",q([r['t2'] for r in rr]))
    mature=[r for r in rr if r['age']>=7]
    from collections import defaultdict
    d=defaultdict(list)
    for r in mature: d[r['code']].append(r['v']['views'])
    print(" tipe hook (umur>=7 hr): ", '; '.join(f"{k} n={len(x)} med {s.median(x)/1e6:.2f}jt" for k,x in sorted(d.items(),key=lambda z:-s.median(z[1]))))
    if ch!='Gneef':
        d=defaultdict(list)
        for r in mature: d[r['l2']].append(r['v']['views'])
        print(" tipe kal2 (umur>=7): ", '; '.join(f"{k} n={len(x)} med {s.median(x)/1e6:.2f}jt" for k,x in sorted(d.items(),key=lambda z:-s.median(z[1]))))
    vw=[r['v']['views'] for r in mature]
    print(" rho kata kal1 vs views", f"{spear([r['w1'] for r in mature],vw):+.2f}", " rho dtk kal1", f"{spear([r['t1'] for r in mature],vw):+.2f}", "n",len(mature))
    if ch=='Rilo':
        a=[r['v']['views'] for r in rr if r['v']['id'] in NAR]; b=[r['v']['views'] for r in rr if r['v']['id'] not in NAR]
        print(" narator di 2 kalimat pertama: n",len(a),"med",s.median(a)/1e6,"vs",len(b),s.median(b)/1e6, "| >=1jt:",sum(1 for x in a if x>=1e6),"vs",sum(1 for x in b if x>=1e6))
    w1=[r for r in mature if r['w1']<=10]; w2=[r for r in mature if r['w1']>10]
    print(" kal1 <=10 kata: n",len(w1),"med",s.median([r['v']['views'] for r in w1])/1e6 if w1 else 0," | >10 kata: n",len(w2),"med",s.median([r['v']['views'] for r in w2])/1e6 if w2 else 0)
import json; json.dump([{**{k:r[k] for k in('code','l2','w1','t1','w12','t2','age')},'id':r['v']['id'],'title':r['v']['title'],'views':r['v']['views']} for r in rows],open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'hooks.json'),'w'))
