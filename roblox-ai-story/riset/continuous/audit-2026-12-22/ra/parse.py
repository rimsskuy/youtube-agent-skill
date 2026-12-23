"""Parse Rilo C35 transcripts (Oct-Dec 2026) into records with word/sentence timing."""
import re, glob, os, datetime
TDIR = "/home/user/youtube-agent-skill/roblox-ai-story/riset/continuous/transkrip/"
TAG = re.compile(r"\[[a-z ]+\]")
MON = {"Oct": 10, "Nov": 11, "Dec": 12}
READ = datetime.date(2026, 12, 22)

def mmss(s):
    m, s2 = s.split(":"); return int(m) * 60 + int(s2)

def parse(path):
    lines = open(path, encoding="utf-8").read().splitlines()
    h = lines[0]
    title = re.search(r'"(.+?)"', h).group(1)
    vid = os.path.basename(path)[4:-4]
    views = int(re.search(r"([\d,]+) views", h).group(1).replace(",", ""))
    likes = int(re.search(r"([\d,]+) likes", h).group(1).replace(",", ""))
    mo, dd, ln = re.search(r"(Oct|Nov|Dec) (\d+) 2026, (\d:\d\d)", h).groups()
    date = datetime.date(2026, MON[mo], int(dd)); length = mmss(ln)
    segs = []
    for l in lines[2:]:
        m = re.match(r"^(\d+:\d\d) ?(.*)$", l)
        if m:
            txt = re.sub(r"\s+", " ", TAG.sub(" ", m.group(2))).strip()
            segs.append((mmss(m.group(1)), txt))
    words = []
    for i, (t, txt) in enumerate(segs):
        t2 = segs[i + 1][0] if i + 1 < len(segs) else length
        ws = txt.split()
        for j, w in enumerate(ws):
            words.append((t + (t2 - t) * j / max(len(ws), 1), w))
    sents, cur, ct = [], [], None
    for t, w in words:
        if ct is None: ct = t
        cur.append(w)
        if re.search(r"[.!?][\"”']?$", w) and not re.fullmatch(r"(Dr|Mr|Mrs|Ms|St)\.", w):
            sents.append((ct, " ".join(cur))); cur, ct = [], None
    if cur: sents.append((ct, " ".join(cur)))
    return dict(title=title, id=vid, views=views, likes=likes, date=date, age=(READ - date).days,
                length=length, segs=segs, words=words, text=" ".join(w for _, w in words), sents=sents)

def all_videos():
    return sorted((parse(p) for p in glob.glob(TDIR + "C35-*.txt")), key=lambda v: (v["date"], v["id"]))

if __name__ == "__main__":
    vs = all_videos(); assert len(vs) == 45, len(vs)
    for v in vs: assert v["sents"] and v["length"] > 60, v["id"]
    for i, v in enumerate(vs):
        print(i + 1, v["date"], v["id"], v["views"], v["length"], len(v["words"]), v["title"][:50])
