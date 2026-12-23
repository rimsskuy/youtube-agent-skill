"""Manual coding (one reader, tafsiran) for 45 Rilo Shorts, in upload order (#n = parse order).
Fields: op=opener; exc=sentence no. where narrator states own exception/weakness/odd assignment if within first 4 sentences, else None;
stake=(who, % first mention) of another person whose fate is at stake (None = only self/town);
inc=(marker, %); rev1/twist/last = % start of first reveal / main twist / last reversal (None = absent);
end=ending class; cb=last 1-2 sentences reuse a planted phrase/object; tone K=komedi H=horor/gelap F=fantasi-petualangan;
stk=stakes 0 rendah 1 sedang 2 nyawa/hilang selamanya; pl=planted items paid off; out=hasil narator;
srev=final 15% shows crowd/mocker now honoring narrator; rare=narrator's anomaly framed as first/only/legendary;
jk=deadpan jokes (rough count, long videos only meaningful); tw=twist types (Gneef taxonomy).
"""
C = {
1: dict(op="In this town", exc=None, stake=("Pip", 37), inc=("So, this year", 27), rev1=37, twist=89, last=89, end="komik-ironi", cb=1, tone="K", stk=0, pl=3, out="menang", srev=0, rare=0, jk=4, tw="RR"),
2: dict(op="In this town", exc=None, stake=None, inc=("Then Bra learned my name", 32), rev1=54, twist=75, last=84, end="komik", cb=1, tone="K", stk=0, pl=3, out="menang", srev=0, rare=0, jk=4, tw="LH"),
3: dict(op="In this town", exc=None, stake=("Tuck", 29), inc=("I grabbed the sword", 29), rev1=37, twist=93, last=93, end="twist-akhir", cb=1, tone="K", stk=1, pl=4, out="menang", srev=0, rare=0, jk=3, tw="ID"),
4: dict(op="Every day at four", exc=None, stake=("Tuck", 24), inc=("This year the rainbow block was mine", 22), rev1=70, twist=79, last=91, end="hangat", cb=1, tone="K", stk=0, pl=4, out="menang", srev=0, rare=0, jk=5, tw="LH"),
5: dict(op="cold open This is me", exc=None, stake=None, inc=("dare / So, that night", 12), rev1=58, twist=87, last=91, end="komik", cb=1, tone="K", stk=1, pl=3, out="menang", srev=0, rare=0, jk=5, tw="RR"),
6: dict(op="cold open This is me", exc=None, stake=None, inc=("But last Tuesday", 14), rev1=38, twist=71, last=86, end="komik", cb=1, tone="K", stk=0, pl=3, out="menang", srev=0, rare=0, jk=5, tw="LH"),
7: dict(op="In this town", exc=None, stake=None, inc=("So I went in", 24), rev1=43, twist=None, last=88, end="komik", cb=1, tone="K", stk=0, pl=4, out="menang", srev=0, rare=0, jk=4, tw="LH"),
8: dict(op="One night a year", exc=None, stake=("Mom", 9), inc=("This year, my shadow stood up", 16), rev1=22, twist=44, last=88, end="hangat-ganjil", cb=1, tone="H", stk=2, pl=5, out="menang", srev=0, rare=0, jk=3, tw="ID+LH"),
9: dict(op="In this town", exc=None, stake=None, inc=("So, I practiced / Friday 9:00", 26), rev1=39, twist=78, last=86, end="komik", cb=1, tone="K", stk=0, pl=3, out="menang", srev=0, rare=0, jk=6, tw="LH"),
10: dict(op="In this town", exc=None, stake=("Tuck", 5), inc=("Friday night", 37), rev1=57, twist=68, last=92, end="hangat", cb=1, tone="K", stk=1, pl=4, out="menang", srev=0, rare=0, jk=3, tw="LH"),
11: dict(op="In this kingdom", exc=2, stake=None, inc=("Then the dragon burned our wheat fields", 5), rev1=19, twist=75, last=90, end="kemenangan-publik", cb=1, tone="F", stk=1, pl=4, out="menang", srev=1, rare=0, jk=3, tw="RR+LH"),
12: dict(op="In this town", exc=None, stake=("Mom", 50), inc=("At 9:00, I kicked", 14), rev1=58, twist=59, last=93, end="komik-ironi", cb=1, tone="K", stk=2, pl=3, out="menang", srev=0, rare=0, jk=4, tw="RR"),
13: dict(op="In this desert", exc=None, stake=None, inc=("At sunset ... top stone roll away", 33), rev1=33, twist=87, last=90, end="ironi", cb=1, tone="F", stk=2, pl=5, out="menang", srev=0, rare=0, jk=2, tw="RF+LH"),
14: dict(op="In this town", exc=None, stake=("Mom", 6), inc=("Last Saturday", 6), rev1=15, twist=58, last=95, end="hangat", cb=1, tone="H", stk=2, pl=3, out="menang", srev=0, rare=0, jk=2, tw="RF"),
15: dict(op="In this town", exc=None, stake=("Dad", 24), inc=("This year, the pull came", 45), rev1=37, twist=61, last=94, end="cliffhanger", cb=1, tone="H", stk=2, pl=4, out="terbuka", srev=0, rare=0, jk=2, tw="RR+SA"),
16: dict(op="In this town", exc=None, stake=None, inc=("Then one day", 37), rev1=41, twist=56, last=94, end="cliffhanger", cb=1, tone="H", stk=2, pl=4, out="terbuka", srev=0, rare=0, jk=1, tw="RF+LH"),
17: dict(op="In this town", exc=None, stake=None, inc=("Last night at the quiet parade, I sneezed", 26), rev1=39, twist=51, last=87, end="hangat-komik", cb=1, tone="F", stk=2, pl=4, out="menang", srev=0, rare=0, jk=3, tw="RR"),
18: dict(op="In this town", exc=None, stake=("Mr. Fen", 19), inc=("At 10:00", 27), rev1=46, twist=81, last=95, end="twist-akhir", cb=1, tone="H", stk=2, pl=3, out="pahit-manis", srev=0, rare=0, jk=1, tw="RR"),
19: dict(op="In this town", exc=None, stake=("Grandpa", 14), inc=("This morning, grandpa fell asleep", 22), rev1=47, twist=None, last=94, end="hangat-komik", cb=1, tone="K", stk=1, pl=4, out="menang", srev=0, rare=0, jk=4, tw="LH"),
20: dict(op="In this world", exc=1, stake=("Grandpa/Kai", 16), inc=("On my 13th birthday", 29), rev1=30, twist=55, last=97, end="cliffhanger", cb=1, tone="H", stk=2, pl=5, out="terbuka", srev=0, rare=1, jk=1, tw="RR+SA"),
21: dict(op="In this world", exc=None, stake=("Dad", 26), inc=("On run 91", 48), rev1=58, twist=72, last=93, end="kemenangan", cb=1, tone="H", stk=2, pl=3, out="menang", srev=0, rare=0, jk=0, tw="RF+RR"),
22: dict(op="In this city", exc=None, stake=("Tam", 26), inc=("So this year, I climbed", 41), rev1=58, twist=67, last=90, end="terbuka-pahit", cb=0, tone="H", stk=2, pl=5, out="pahit-manis", srev=0, rare=0, jk=0, tw="RF+SA"),
23: dict(op="In this spaceship", exc=None, stake=("Ivy", 18), inc=("Then on day 143", 30), rev1=35, twist=55, last=97, end="hangat", cb=1, tone="H", stk=2, pl=4, out="menang", srev=0, rare=0, jk=0, tw="RR+RF+BT"),
24: dict(op="In this town", exc=None, stake=("Dad", 24), inc=("Until the night our dog slipped out", 29), rev1=57, twist=62, last=81, end="gelap", cb=1, tone="H", stk=2, pl=4, out="kalah", srev=0, rare=0, jk=0, tw="RR+SA"),
25: dict(op="In this world (rekap)", exc=3, stake=("Kai", 23), inc=("At night, the turned masks pulled", 19), rev1=30, twist=38, last=96, end="cliffhanger", cb=1, tone="H", stk=2, pl=4, out="terbuka", srev=0, rare=1, jk=0, tw="RR+SA"),
26: dict(op="In this world", exc=None, stake=("Pip", 26), inc=("This year, the crossing came 3 weeks late", 45), rev1=48, twist=66, last=81, end="pahit-manis", cb=1, tone="H", stk=2, pl=4, out="pahit-manis", srev=0, rare=1, jk=1, tw="ID+RR"),
27: dict(op="In this town", exc=None, stake=("Theo/Mom", 25), inc=("Then in March", 39), rev1=41, twist=85, last=96, end="gelap", cb=1, tone="H", stk=2, pl=5, out="kalah", srev=0, rare=0, jk=2, tw="BT+ID"),
28: dict(op="In this town", exc=None, stake=("Mom/Dad", 21), inc=("Then this spring", 34), rev1=53, twist=58, last=85, end="gelap", cb=1, tone="H", stk=2, pl=5, out="kalah", srev=0, rare=0, jk=3, tw="ID+RR"),
29: dict(op="In this town", exc=None, stake=("Mom", 22), inc=("Then on the first day of winter", 22), rev1=44, twist=62, last=81, end="gelap", cb=1, tone="H", stk=2, pl=4, out="kalah", srev=0, rare=0, jk=1, tw="ID"),
30: dict(op="In this town", exc=None, stake=("Mom/Ollie", 24), inc=("At the first snow this year", 25), rev1=41, twist=79, last=92, end="gelap", cb=1, tone="H", stk=2, pl=3, out="kalah", srev=0, rare=0, jk=2, tw="NC+RR"),
31: dict(op="In this town", exc=None, stake=("Ollie", 41), inc=("Then this year", 47), rev1=72, twist=78, last=92, end="gelap", cb=1, tone="H", stk=2, pl=5, out="kalah", srev=0, rare=0, jk=2, tw="RR+ID+SA"),
32: dict(op="In this town", exc=None, stake=None, inc=("On my first day", 31), rev1=49, twist=76, last=86, end="gelap", cb=1, tone="H", stk=2, pl=4, out="kalah", srev=0, rare=0, jk=1, tw="RF"),
33: dict(op="In this town", exc=None, stake=("Mom", 23), inc=("Then one night", 37), rev1=37, twist=67, last=87, end="hangat", cb=1, tone="H", stk=2, pl=4, out="menang", srev=0, rare=0, jk=0, tw="RR"),
34: dict(op="In this town", exc=2, stake=("Nan", 43), inc=("Then one winter night", 48), rev1=53, twist=59, last=93, end="hangat-komik", cb=1, tone="F", stk=1, pl=5, out="menang", srev=0, rare=0, jk=1, tw="RR+LH"),
35: dict(op="In this town", exc=None, stake=("Leo", 14), inc=("Last week was my best friend Leo's turn", 14), rev1=23, twist=50, last=89, end="ironi", cb=1, tone="H", stk=2, pl=4, out="menang", srev=0, rare=0, jk=0, tw="RF"),
36: dict(op="In this world", exc=None, stake=("Mom/Maya", 6), inc=("Then the night before the first", 34), rev1=47, twist=49, last=96, end="twist-akhir", cb=1, tone="F", stk=2, pl=3, out="menang", srev=0, rare=0, jk=0, tw="ID+RF"),
37: dict(op="In this kingdom", exc=1, stake=("Bram", 15), inc=("But the monsters are getting closer", 22), rev1=36, twist=71, last=87, end="kemenangan-publik", cb=1, tone="F", stk=2, pl=3, out="menang", srev=1, rare=0, jk=1, tw="BT+RR"),
38: dict(op="In this world", exc=4, stake=None, inc=("Then the long winter came", 27), rev1=46, twist=58, last=95, end="twist-akhir", cb=1, tone="F", stk=2, pl=3, out="menang", srev=0, rare=1, jk=1, tw="ID+RR"),
39: dict(op="In this town", exc=None, stake=("Ren", 27), inc=("This spring", 30), rev1=49, twist=62, last=84, end="hangat", cb=1, tone="F", stk=2, pl=4, out="pahit-manis", srev=0, rare=0, jk=1, tw="RR"),
40: dict(op="In this town", exc=2, stake=("Dad/Corin", 19), inc=("On my birthday", 24), rev1=50, twist=73, last=82, end="ironi", cb=1, tone="F", stk=2, pl=5, out="pahit-manis", srev=0, rare=1, jk=2, tw="NC+RR"),
41: dict(op="In this world", exc=3, stake=None, inc=("Until one morning, after the biggest thunderstorm", 24), rev1=29, twist=70, last=97, end="kemenangan-publik", cb=1, tone="F", stk=1, pl=5, out="menang", srev=1, rare=1, jk=5, tw="RR+LH"),
42: dict(op="In this world", exc=4, stake=("Ned", 4), inc=("A year later ... army", 43), rev1=27, twist=66, last=86, end="terbuka-hangat", cb=1, tone="F", stk=2, pl=4, out="terbuka", srev=1, rare=1, jk=4, tw="ID+BT"),
43: dict(op="In this world", exc=3, stake=("worm", 23), inc=("On the third evening", 18), rev1=20, twist=55, last=85, end="kemenangan-publik", cb=1, tone="F", stk=2, pl=5, out="menang", srev=1, rare=1, jk=3, tw="BT+LH"),
44: dict(op="In this world", exc=2, stake=None, inc=("The year my basket came down ... the tiger came", 40), rev1=24, twist=70, last=84, end="kemenangan-publik", cb=1, tone="F", stk=1, pl=4, out="menang", srev=1, rare=1, jk=4, tw="RR+ID"),
45: dict(op="In this world", exc=3, stake=("Dad", 21), inc=("So the chief pointed north", 32), rev1=18, twist=81, last=89, end="kemenangan-publik", cb=1, tone="F", stk=2, pl=4, out="menang", srev=1, rare=1, jk=4, tw="RR+ID"),
}
assert len(C) == 45
