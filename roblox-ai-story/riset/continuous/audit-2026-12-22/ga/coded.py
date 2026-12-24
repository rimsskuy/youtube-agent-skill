"""Hand coding of the 48 Gneef Shorts (from reading every transcript in full, 22 Dec 2026).
Times in seconds from the transcript segment timestamps (+-4 s, one panel segment).
Keys = video id. Fields:
 hook: a death-cond | b prohibition | c born-category | d conditional-consequence | e world-structure | f limit | g ritual/age | h character-mystery
 stake: who the narrator fights for/loses (first person at stake), stake_t: first mention
 inc: inciting event (start of plot), rev1: first reveal, tw: main twist, fin: last reversal
 tw_types: BT betrayal by trusted person, NC narrator is cause/wrongdoer, RR rule reinterpreted,
           RF rule faked/abused by authority, ID identity swap/reveal, SA sacrifice, LH loophole/rule turned on villain
 dt: further reversal after the main twist at >=80% ; ll: last 1-2 sentences carry new information
 end: IR ironic reversal | QE quiet/warm emotional | LLT last-line twist | DK dark/eerie coda | CL cliffhanger | CO comic/triumph
 cb: last line re-uses a phrase/object planted earlier
 out: W win | B bittersweet | L lose/dies | C narrator corrupted
 title: R rule's central noun/verb | S setting/institution/creature | T word pays off at twist/end (may combine)
 betrayer: relation of the person who betrays (None if no betrayal)
"""
C = {
 "-TksAvtf-GI": dict(name="Ghosts", hook="e", stake="parent+friend", stake_t=44, inc=57, rev1=73, tw=73, fin=142, tw_types="RR BT LH", dt=1, ll=0, end="QE", cb=1, out="W", tcls="R", betrayer="best friend"),
 "-tZ70v_ORU4": dict(name="Ugly", hook="b", stake="friend", stake_t=34, inc=44, rev1=80, tw=102, fin=152, tw_types="LH", dt=1, ll=0, end="QE", cb=1, out="W", tcls="R", betrayer=None),
 "0Xt6fzpILhM": dict(name="Rolling", hook="a", stake="parent", stake_t=34, inc=34, rev1=58, tw=77, fin=132, tw_types="RR RF", dt=1, ll=0, end="IR", cb=1, out="B", tcls="R", betrayer="parents/adults"),
 "1rpouxziuWk": dict(name="Origami", hook="e", stake="friend+grandparent", stake_t=22, inc=47, rev1=72, tw=82, fin=157, tw_types="BT LH", dt=1, ll=0, end="CO", cb=1, out="W", tcls="R", betrayer="own army"),
 "2HOEwWK429s": dict(name="Keep Swimming", hook="a", stake="mentor", stake_t=33, inc=47, rev1=77, tw=92, fin=111, tw_types="BT LH", dt=0, ll=0, end="IR", cb=0, out="W", tcls="R", betrayer="mentor"),
 "412lMN2Z1ts": dict(name="Game Over", hook="d", stake="self", stake_t=5, inc=20, rev1=51, tw=136, fin=165, tw_types="BT RR ID", dt=1, ll=1, end="LLT", cb=1, out="L", tcls="R T", betrayer="ally"),
 "43k_gN5KCEM": dict(name="No Speaking", hook="a", stake="friend", stake_t=23, inc=31, rev1=56, tw=74, fin=125, tw_types="RF BT LH", dt=1, ll=0, end="IR", cb=1, out="W", tcls="R", betrayer="guardian"),
 "4J9jkz03LyM": dict(name="5 Second Rule", hook="d", stake="parent+sibling", stake_t=16, inc=45, rev1=45, tw=88, fin=116, tw_types="RR BT LH", dt=0, ll=0, end="QE", cb=1, out="W", tcls="R", betrayer="sibling"),
 "5G4Ze_X--hQ": dict(name="The Mars Project", hook="e", stake="friend", stake_t=24, inc=31, rev1=67, tw=101, fin=125, tw_types="RF BT LH", dt=0, ll=0, end="IR", cb=1, out="W", tcls="S", betrayer="best friend"),
 "5OxjRPkkWMA": dict(name="The Girl In The Tower", hook="b", stake="friend", stake_t=26, inc=40, rev1=74, tw=88, fin=160, tw_types="ID BT LH", dt=1, ll=1, end="LLT", cb=1, out="W", tcls="S", betrayer="trusted elder"),
 "9r-KlDJaLGE": dict(name="The Stack", hook="e", stake="sibling", stake_t=41, inc=64, rev1=72, tw=101, fin=126, tw_types="NC BT", dt=1, ll=0, end="IR", cb=1, out="L", tcls="S", betrayer="sibling"),
 "AeYtq_m8Hl8": dict(name="The League", hook="d", stake="friend", stake_t=53, inc=46, rev1=46, tw=132, fin=150, tw_types="RF NC", dt=1, ll=1, end="CL", cb=1, out="L", tcls="S", betrayer="trusted public figure"),
 "EuOvHh3rUIw": dict(name="Sorry", hook="b", stake="parent", stake_t=13, inc=20, rev1=41, tw=54, fin=128, tw_types="BT LH", dt=1, ll=0, end="IR", cb=1, out="W", tcls="R T", betrayer="parent"),
 "F-g3PMAjQ_A": dict(name="The Beanstalk", hook="b", stake="parent", stake_t=13, inc=20, rev1=42, tw=80, fin=108, tw_types="RR LH", dt=0, ll=0, end="DK", cb=1, out="W", tcls="S", betrayer=None),
 "F6Fzt-SPAwY": dict(name="Light Of Life", hook="e", stake="sibling", stake_t=16, inc=32, rev1=47, tw=59, fin=137, tw_types="BT NC", dt=1, ll=0, end="IR", cb=1, out="C", tcls="S", betrayer="sibling"),
 "GEY1G8ewak8": dict(name="The Upgrade", hook="d", stake="pet", stake_t=27, inc=35, rev1=51, tw=113, fin=134, tw_types="RR LH", dt=1, ll=0, end="QE", cb=1, out="W", tcls="R T", betrayer=None),
 "MeSyYr4VRHM": dict(name="Stitched Together", hook="c", stake="love interest", stake_t=29, inc=46, rev1=68, tw=102, fin=132, tw_types="RF BT LH", dt=1, ll=0, end="QE", cb=1, out="W", tcls="R T", betrayer="ally"),
 "NMUYzlVO9-E": dict(name="Hexed", hook="e", stake="rival+sibling", stake_t=38, inc=56, rev1=63, tw=107, fin=138, tw_types="ID RF SA", dt=1, ll=1, end="LLT", cb=1, out="W", tcls="T", betrayer="grandparents"),
 "OMpp7L1T2oI": dict(name="Family Faceoff", hook="e", stake="parent", stake_t=10, inc=73, rev1=73, tw=93, fin=162, tw_types="RF ID", dt=1, ll=0, end="DK", cb=1, out="B", tcls="S", betrayer=None),
 "OjoDV3PgnD0": dict(name="Rats", hook="e", stake="friend", stake_t=46, inc=57, rev1=64, tw=102, fin=126, tw_types="BT RF LH", dt=1, ll=0, end="QE", cb=1, out="W", tcls="S", betrayer="mentor"),
 "QjNQDZ65k6I": dict(name="Finder's Keepers", hook="d", stake="sibling", stake_t=51, inc=20, rev1=51, tw=113, fin=132, tw_types="RR BT SA", dt=1, ll=0, end="QE", cb=1, out="B", tcls="R", betrayer="sibling"),
 "SckQoL0qjN8": dict(name="Playground Plains", hook="e", stake="parent", stake_t=32, inc=51, rev1=84, tw=99, fin=129, tw_types="RF LH", dt=0, ll=0, end="QE", cb=1, out="W", tcls="S", betrayer="institution"),
 "TIF6CRz5FgY": dict(name="Senses", hook="c", stake="friend", stake_t=36, inc=47, rev1=90, tw=121, fin=140, tw_types="RF BT LH", dt=1, ll=0, end="IR", cb=1, out="W", tcls="R", betrayer="new friend"),
 "Tr-tOEWXCVI": dict(name="Stolen Treasure", hook="d", stake="parent", stake_t=22, inc=45, rev1=53, tw=71, fin=125, tw_types="ID SA", dt=0, ll=0, end="IR", cb=1, out="B", tcls="R T", betrayer=None),
 "UNQ0EMOPtVc": dict(name="The Body Store", hook="g", stake="friend", stake_t=34, inc=32, rev1=55, tw=63, fin=147, tw_types="RF BT ID", dt=1, ll=1, end="LLT", cb=1, out="L", tcls="S", betrayer="best friend"),
 "Vazct-xUKM0": dict(name="Skins", hook="c", stake="parent+coworker", stake_t=43, inc=50, rev1=54, tw=108, fin=120, tw_types="BT LH", dt=0, ll=0, end="QE", cb=1, out="W", tcls="R", betrayer="coworker"),
 "Vl38CWFF9UE": dict(name="The Potter", hook="e", stake="friend", stake_t=27, inc=53, rev1=61, tw=100, fin=130, tw_types="SA LH", dt=1, ll=0, end="QE", cb=1, out="B", tcls="S", betrayer=None),
 "Wb65YXFMrXE": dict(name="Marbles", hook="e", stake="friend+parent", stake_t=15, inc=37, rev1=53, tw=87, fin=140, tw_types="RR SA LH", dt=1, ll=0, end="QE", cb=1, out="W", tcls="R T", betrayer=None),
 "Y0UoLqhnh9Q": dict(name="Fruits & Veggies", hook="c", stake="love interest", stake_t=46, inc=65, rev1=74, tw=112, fin=152, tw_types="BT SA", dt=1, ll=0, end="QE", cb=1, out="L", tcls="R", betrayer="best friend"),
 "ZSNxvsoXAV8": dict(name="Flavors", hook="c", stake="friend", stake_t=13, inc=21, rev1=44, tw=59, fin=137, tw_types="NC SA", dt=1, ll=0, end="QE", cb=1, out="B", tcls="R", betrayer=None),
 "Zm9RVXzR4Po": dict(name="Oops!", hook="b", stake="creature", stake_t=55, inc=22, rev1=47, tw=116, fin=133, tw_types="BT LH", dt=1, ll=0, end="CO", cb=1, out="W", tcls="R T", betrayer="parent"),
 "_ohndlUHEFI": dict(name="Snake Tales", hook="c", stake="parent", stake_t=15, inc=20, rev1=64, tw=80, fin=156, tw_types="ID RR LH", dt=1, ll=1, end="LLT", cb=1, out="L", tcls="R", betrayer=None),
 "_p8LvTLi4GU": dict(name="Spinning", hook="a", stake="friend", stake_t=70, inc=31, rev1=46, tw=116, fin=151, tw_types="NC", dt=1, ll=0, end="DK", cb=1, out="C", tcls="R", betrayer="narrator"),
 "arfKgO3tQLE": dict(name="Bad Karma", hook="d", stake="self", stake_t=16, inc=52, rev1=91, tw=103, fin=125, tw_types="NC BT", dt=1, ll=0, end="DK", cb=0, out="L", tcls="R", betrayer="trusted elder"),
 "c6WMDv-vQ2c": dict(name="Old Souls", hook="c", stake="parent", stake_t=22, inc=60, rev1=78, tw=94, fin=144, tw_types="ID BT LH", dt=1, ll=0, end="IR", cb=1, out="W", tcls="R T", betrayer="parent"),
 "dB6RtmH9rDc": dict(name="Hold Your Breath", hook="f", stake="self+parent", stake_t=24, inc=26, rev1=74, tw=90, fin=126, tw_types="RR", dt=1, ll=0, end="IR", cb=1, out="L", tcls="R", betrayer=None),
 "fJe4GZR7vIU": dict(name="Arms & Legs", hook="c", stake="friend", stake_t=13, inc=37, rev1=74, tw=117, fin=133, tw_types="NC ID", dt=1, ll=0, end="DK", cb=1, out="L", tcls="R", betrayer="narrator"),
 "hBRQZ70F-fw": dict(name="A Rotating World", hook="e", stake="friend", stake_t=42, inc=51, rev1=66, tw=110, fin=157, tw_types="RF BT LH", dt=1, ll=0, end="IR", cb=1, out="W", tcls="S", betrayer="best friend"),
 "mZeHYcFkNcs": dict(name="Diagonal Love", hook="c", stake="love interest", stake_t=33, inc=47, rev1=68, tw=107, fin=149, tw_types="BT LH", dt=1, ll=0, end="QE", cb=1, out="W", tcls="T", betrayer="best friend"),
 "ml7stI0ljDg": dict(name="The Mole", hook="g", stake="friend", stake_t=72, inc=73, rev1=78, tw=95, fin=165, tw_types="BT LH", dt=1, ll=0, end="IR", cb=1, out="W", tcls="S", betrayer="best friend"),
 "ohWBYV0Nd2k": dict(name="Zeniths", hook="e", stake="pet team", stake_t=28, inc=69, rev1=88, tw=109, fin=152, tw_types="BT ID LH", dt=1, ll=0, end="CO", cb=1, out="W", tcls="R T", betrayer="trusted neighbor"),
 "p5zF93fK1Rw": dict(name="The Medication", hook="h", stake="friend", stake_t=19, inc=27, rev1=48, tw=92, fin=141, tw_types="RF BT LH", dt=1, ll=0, end="IR", cb=1, out="W", tcls="T", betrayer="doctor+mom+friend"),
 "rWu0XI8iUi4": dict(name="Closing Storm", hook="e", stake="self+friend", stake_t=0, inc=41, rev1=71, tw=104, fin=130, tw_types="RF NC", dt=1, ll=0, end="IR", cb=1, out="C", tcls="R", betrayer="institution"),
 "rz88un4WtlA": dict(name="Paper & Ink", hook="c", stake="love interest", stake_t=33, inc=58, rev1=62, tw=83, fin=109, tw_types="BT SA", dt=0, ll=0, end="QE", cb=1, out="B", tcls="R", betrayer="love interest"),
 "tl83ETIgU4c": dict(name="The Machine", hook="e", stake="friend+parent", stake_t=42, inc=65, rev1=78, tw=105, fin=144, tw_types="RF NC", dt=1, ll=0, end="DK", cb=0, out="C", tcls="S", betrayer="narrator"),
 "uhjYl95nK3M": dict(name="Tangled", hook="a", stake="love interest", stake_t=23, inc=23, rev1=50, tw=94, fin=126, tw_types="BT NC", dt=1, ll=1, end="IR", cb=1, out="L", tcls="R T", betrayer="love interest"),
 "uxqrY5sZROg": dict(name="Smile!", hook="d", stake="friend", stake_t=31, inc=35, rev1=92, tw=123, fin=147, tw_types="BT ID", dt=1, ll=1, end="LLT", cb=1, out="L", tcls="R T", betrayer="best friend"),
 "uyetGJXuepA": dict(name="Achoo!", hook="b", stake="parent", stake_t=27, inc=42, rev1=59, tw=111, fin=153, tw_types="RF BT", dt=1, ll=1, end="DK", cb=0, out="L", tcls="R", betrayer="parent"),
}
assert len(C) == 48
