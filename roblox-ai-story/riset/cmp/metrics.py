import subprocess, numpy as np, sys, json
f=sys.argv[1]
# video: 24x24 gray at 30fps (frames ~33ms apart like the browser scan)
p=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf','fps=30,scale=24:24,format=gray','-f','rawvideo','-'],capture_output=True)
fr=np.frombuffer(p.stdout,np.uint8).reshape(-1,576).astype(np.float32)
d=np.abs(np.diff(fr,axis=0)).mean(1); t=np.arange(1,len(fr))/30
cuts=[];last=-1
for ti,di in zip(t,d):
    if di>28 and ti-last>0.25: cuts.append(ti); last=ti
dur=len(fr)/30
cutset=np.array(cuts)
mask=np.array([not (len(cutset) and np.min(np.abs(cutset-ti))<0.05) for ti in t])
md=d[mask]
sh=np.diff([0]+cuts+[dur])
# lum/sat from small rgb
p2=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf','fps=2,scale=24:24','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True)
rgb=np.frombuffer(p2.stdout,np.uint8).reshape(-1,3).astype(np.float32)
lum=(rgb@np.array([0.3,0.59,0.11])).mean(); mx=rgb.max(1); mn=rgb.min(1); sat=np.where(mx>0,(mx-mn)/np.maximum(mx,1),0).mean()
# audio pitch 22.05k mono
a=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','24000','-f','f32le','-'],capture_output=True)
x=np.frombuffer(a.stdout,np.float32)
F=[];L=[]
for i in range(0,len(x)-1024,720):  # 30ms hop
    s=x[i:i+1024]; rms=np.sqrt((s*s).mean()); L.append(20*np.log10(rms+1e-6))
    if rms<0.01: continue
    best=0;bl=0
    ac=np.correlate(s,s,'full')[1023:]
    for lag in range(60,343):
        a1=s[:1024-lag]; b1=s[lag:]
        r=(a1*b1).sum()/np.sqrt((a1*a1).sum()*(b1*b1).sum()+1e-9)
        if r>best: best=r;bl=lag
    if best>0.6: F.append(24000/bl)
F=np.array(F); L=np.array(L)
q=lambda a,k: float(np.quantile(a,k)) if len(a) else 0
print(json.dumps(dict(file=f.split('/')[-1],dur=round(dur,1),shots=len(sh),avg=round(dur/len(sh),2),med=round(float(np.median(sh)),2),max=round(float(sh.max()),1),
 motion_p50=round(q(md,.5),1),motion_p90=round(q(md,.9),1),static_pct=round(100*float((md<1).mean()),0),lum=round(float(lum),1),sat=round(float(sat),2),
 f0=[round(q(F,.1)),round(q(F,.5)),round(q(F,.9))],range_st=round(12*np.log2(q(F,.9)/q(F,.1)),1) if len(F) else 0,level_p50=round(q(L[L>-60],.5),1))))
