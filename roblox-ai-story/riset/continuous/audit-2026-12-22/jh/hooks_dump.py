from parse import *
V=all_videos()
for v in V:
    s=sentences(v)
    e1=s[1][0] if len(s)>1 else v['dur']; e2=s[2][0] if len(s)>2 else v['dur']
    print(f"{v['code']}|{v['id']}|{v['views']/1e6:.2f}|{v['title'][:30]}|{len(s[0][1].split())}w {e1:.1f}s|{s[0][1]} || {s[1][1]} ({e2:.1f}s)")
