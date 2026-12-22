"""Parse Gneef C34 transcripts into per-video records (json) with sentence timings."""
import re, json, glob, os, sys

TDIR = "/home/user/youtube-agent-skill/roblox-ai-story/riset/continuous/transkrip/"
TAG = re.compile(r"\[[a-z ]+\]")


def mmss(s):
    m, s2 = s.split(":")
    return int(m) * 60 + int(s2)


def parse(path):
    lines = open(path, encoding="utf-8").read().splitlines()
    h = lines[0]
    title = re.search(r'"(.+?)"', h).group(1)
    vid = os.path.basename(path)[4:-4]
    views = int(re.search(r"([\d,]+) views", h).group(1).replace(",", ""))
    lm = re.search(r"([\d,]+) likes", h)
    likes = int(lm.group(1).replace(",", "")) if lm else None
    day = int(re.search(r"Dec (\d+) 2026", h).group(1))
    length = mmss(re.search(r"Dec \d+ 2026, (\d:\d\d)", h).group(1))
    segs = []
    for ln in lines[2:]:
        m = re.match(r"^(\d+:\d\d) ?(.*)$", ln)
        if not m:
            continue
        txt = TAG.sub(" ", m.group(2))
        txt = re.sub(r"\s+", " ", txt).strip()
        segs.append((mmss(m.group(1)), txt))
    # word-level timing: interpolate inside each segment
    words = []
    for i, (t, txt) in enumerate(segs):
        t2 = segs[i + 1][0] if i + 1 < len(segs) else length
        ws = txt.split()
        for j, w in enumerate(ws):
            words.append((t + (t2 - t) * j / max(len(ws), 1), w))
    text = " ".join(w for _, w in words)
    # sentence split on . ! ? (keep quote marks attached)
    sents, cur, cur_t = [], [], None
    for t, w in words:
        if cur_t is None:
            cur_t = t
        cur.append(w)
        if re.search(r"[.!?][\"”']?$", w) and not re.fullmatch(r"(Dr|Mr|Mrs|Ms|St)\.", w):
            sents.append((cur_t, " ".join(cur)))
            cur, cur_t = [], None
    if cur:
        sents.append((cur_t, " ".join(cur)))
    return dict(title=title, id=vid, views=views, likes=likes, day=day, age=22 - day,
                length=length, segs=segs, words=words, text=text, sents=sents)


def all_videos():
    return [parse(p) for p in sorted(glob.glob(TDIR + "C34-*.txt"))]


if __name__ == "__main__":
    vs = all_videos()
    assert len(vs) == 48, len(vs)
    for v in vs:
        assert v["sents"] and v["length"] > 100
    print(len(vs), "ok")
