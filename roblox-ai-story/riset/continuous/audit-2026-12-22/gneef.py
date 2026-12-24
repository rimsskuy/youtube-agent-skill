import statistics as s
rows="""Hold Your Breath|1060543|2:25
Rolling|678785|2:29
Paper & Ink|1940735|2:32
Arms & Legs|6215086|2:32
The Upgrade|1261791|2:35
Bad Karma|5046998|2:34
No Speaking|1412490|2:35
Light Of Life|897114|2:32
Keep Swimming|5031862|2:39
Stolen Treasure|6539788|2:31
Marbles|1916790|2:56
The Body Store|2442757|2:40
The League|4352844|2:46
Snake Tales|2771954|2:50
The Potter|7083987|2:32
Family Faceoff|4654115|2:57
Playground Plains|2735964|2:47
Rats|1740187|2:38
Flavors|4171119|2:29
The Stack|1640608|2:31
The Beanstalk|1217447|2:24
Tangled|21260278|2:15
Finder's Keepers|2418783|2:31
Smile!|1072756|2:35
The Girl In The Tower|10332286|2:45
The Machine|2331148|2:52
The Mole|4123483|2:54
Hexed|3804332|2:55
Skins|2200325|2:49
Old Souls|19019991|2:52
Stitched Together|13847143|2:54
Spinning|18444709|2:48
Fruits & Veggies|6343089|2:53
Origami|4266924|2:57
Zeniths|6416589|2:49
Ghosts|1672999|2:56
Ugly|4671548|2:57
Game Over|10004311|2:58
Diagonal Love|3483525|2:49
Achoo!|12948641|2:44
5 Second Rule|11247617|2:38
Closing Storm|4846580|2:28
The Mars Project|6335851|2:40
Sorry|21545113|2:37
Senses|5049917|2:46
The Medication|7064333|2:47
Oops!|2679355|2:37
A Rotating World|4463445|2:54"""
d=[]
for l in rows.splitlines():
    t,v,du=l.split('|'); m,sec=du.split(':'); d.append((t,int(v),int(m)*60+int(sec)))
assert len(d)==48
v=[x[1] for x in d]; du=[x[2] for x in d]
print("n",len(d),"median views",s.median(v),"min",min(v),"max",max(v))
print("dur min",min(du),"max",max(du),"median",s.median(du))
print(">=10M",sum(x>=10_000_000 for x in v), ">=5M",sum(x>=5_000_000 for x in v))
ds=sorted(d,key=lambda x:-x[1])
print("top8 dur",sorted(x[2] for x in ds[:8]),"bottom8 dur",sorted(x[2] for x in ds[-8:]))
print("bottom8",[(x[0],x[1]) for x in ds[-8:]])
print("5M-10M",[(x[0],x[1]) for x in ds if 5e6<=x[1]<1e7])
