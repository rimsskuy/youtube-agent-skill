import sys; sys.path.insert(0, "/tmp/audit/ra")
from parse import all_videos
vs = all_videos()
a, b = int(sys.argv[1]), int(sys.argv[2])
for i, v in enumerate(vs[a-1:b], a):
    print(f"=== #{i} {v['date']} {v['title']} | {v['views']:,} | {v['length']}s | {len(v['words'])}w")
    for t, txt in v["segs"]:
        print(f"{t//60}:{t%60:02d} {round(100*t/v['length'])}% {txt}")
