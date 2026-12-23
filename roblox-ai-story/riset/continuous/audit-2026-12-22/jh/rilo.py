import statistics as s
rows="""Cave World|22821|2:32|12-22
JUNGLE World|2326959|2:42|12-20
Desert World|4320798|2:48|12-18
Bone World|2196933|2:49|12-17
Potion WORLD|1758719|2:47|12-16
The FISH You Catch|299944|2:26|12-15
Ninth BELL|48093|2:27|12-13
I got the WORST egg|91024|2:25|12-12
The ZERO Kill Knight|58204|2:21|12-10
Class ZERO|48007|2:21|12-10
Born With A KEY|154693|2:27|12-08
The Empty LANTERN|50063|2:28|12-06
The RAVENS|86048|2:44|12-05
In This Town, Never Finish Your Plate|125479|2:32|12-02
In This Town, Never Count Her Legs|251982|2:30|12-01
The Snow Is Alive|45905|2:34|11-30
COMP2|1873|11:51|11-29
The Train In The Fog|40103|2:07|11-29
Lights On|213369|2:44|11-28
In This Town, Every Attic Has A Guest|58415|2:23|11-27
In This World, A Giant Leads Every Zombie|511367|2:25|11-26
A Mask Follows Everyone (Part 2)|65177|2:43|11-25
In This Town, Walkers Take You After Dark|35271|2:30|11-24
In This Spaceship, One Of Us Is Already Dead|73670|2:39|11-23
In This City, Nobody Ever Moves Up|92217|2:45|11-21
In This World, We're The Last Bunker Left|117840|2:34|11-20
In This World, A Mask Follows Everyone|3177096|2:41|11-19
In This Town, You Can Walk On Clouds|28631|1:18|11-18
In This Town, Don't Blink At The Scarecrow|91624|1:54|11-16
In This Town, Nobody Wakes The Giant|57519|2:02|11-15
In This Town, Never Stop Digging|501436|2:01|11-14
COMP1|30661|11:30|11-14
In This Town, A Rope Comes Out Of The Fog|58465|2:04|11-12
In This Town, Hide And Seek Lasts Forever|97111|2:02|11-12
In This Desert, Build A Pyramid Or Become It|197693|2:15|11-11
In This Town, You Get Admin For A Day|66142|1:15|11-10
In This Kingdom, Only Knights Fight Dragons|196242|1:45|11-09
In This Town, Holding Your Breath Stops Time|1716329|1:20|11-07
In This Town, Yawning Puts Everyone To Sleep|38204|1:36|11-06
In This Town, Shadows Walk One Night A Year|509289|2:07|11-05
In This Town, A Creature Lives In The Forest|10233|1:16|11-04
In This Town, A Wheel Picks Daily Disasters|43784|1:40|11-02
In This Town, Nobody Enters the Cave|32850|1:54|11-01
In This Town, Lucky Blocks Fall From The Sky|1302528|1:17|10-30
In This Town, Nobody Can Pull The Sword Out|212986|1:39|10-29
In This Town, Say Someone's Name And They Appear|965221|1:04|10-27
In This Town, You Become Your Costume|177702|1:31|10-26"""
d=[]
for l in rows.splitlines():
    t,v,du,dt=l.split('|'); m,sec=du.split(':'); d.append((t,int(v),int(m)*60+int(sec),dt))
print("rows",len(d))
inthis=[x for x in d if x[0].startswith("In This")]
world=[x for x in d if x[0] in("JUNGLE World","Desert World","Bone World","Potion WORLD")]
rest=[x for x in d if x not in inthis and x not in world and not x[0].startswith("COMP") and x[0]!="Cave World"]
for name,g in [("InThis",inthis),("World4",world),("rest",rest)]:
    print(name,len(g),"median",s.median([x[1] for x in g]),"dates",min(x[3] for x in g),max(x[3] for x in g),"dur",min(x[2] for x in g),max(x[2] for x in g))
print([x[0] for x in rest])
# batch grouping variant: include 'A Mask Follows Everyone (Part 2)' in InThis group
v2=inthis+[x for x in rest if "Mask" in x[0]]
print("InThis+MaskP2",len(v2),s.median([x[1] for x in v2]))
r2=[x for x in rest if "Mask" not in x[0]]
print("rest-Mask",len(r2),s.median([x[1] for x in r2]))
the=[x for x in d if x[0].startswith("The ")]
print("The* titles",len(the),s.median([x[1] for x in the]),[x[0] for x in the])
