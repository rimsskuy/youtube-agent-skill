import re, sys
# usage: wc.py file duration_seconds ; counts words in lines after headers, excluding [bracket] tags
path, dur = sys.argv[1], float(sys.argv[2])
words = 0
for line in open(path, encoding='utf-8'):
    if line.startswith('#'): continue
    m = re.match(r'^\d+:\d{2}\s+(.*)$', line.strip())
    if not m: continue
    text = re.sub(r'\[[^\]]*\]', ' ', m.group(1))
    words += len([w for w in text.split() if re.search(r'[A-Za-z0-9]', w)])
print(words, round(words / (dur / 60.0), 1))
