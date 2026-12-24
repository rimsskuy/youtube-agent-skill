from sec4 import *
import io,contextlib
for g,vs in groups.items():
    sh_tw=[];sh_else=[];last=[];endw=[];firstw=[]
    for v in vs:
        S=sentences(v); D=v['dur']; t=tw(v)
        wt=words_timed(v);T=[b for _,b in wt]
        endw.append(sum(1 for z in T if z>=D*.9)/(D*.1)*60); firstw.append(sum(1 for z in T if z<D*.1)/(D*.1)*60)
        last.append(len(S[-1][1].split()))
        if t:
            for st0,s in S:
                p=st0/D*100; (sh_tw if abs(p-t)<=5 else sh_else).append(len(s.split())<=3)
    print(g, "| % kalimat<=3 kata di ±5% twist:", round(sum(sh_tw)/len(sh_tw)*100) if sh_tw else '-', "vs lainnya", round(sum(sh_else)/len(sh_else)*100) if sh_else else '-', "| kalimat terakhir kata:",q3(last),"| wpm 10% awal",q3(firstw),"| 10% akhir",q3(endw), "| akhir<awal",sum(1 for a,b in zip(firstw,endw) if b<a),"/",len(vs))
