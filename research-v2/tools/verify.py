import re,glob,sys
norm=lambda s: re.sub(r'\s+',' ',s).strip()
raw=''
for f in glob.glob('raw/cur/*')+glob.glob('raw/cr/*'):
    if f.endswith('.html'): continue
    raw+=' '+norm(open(f,errors='ignore').read())
# also version with "> " quote prefixes stripped (mintlify tabs)
raw2=norm(re.sub(r'(?m)^>\s?','',' '.join(open(f,errors='ignore').read() for f in glob.glob('raw/cr/*'))))
infence=False; miss=0; n=0; skip=False
for i,l in enumerate(open('cursor.md').read().split('\n'),1):
    if l.startswith('```'):
        infence=not infence; continue
    if not infence: continue
    t=norm(l)
    if not t: continue
    n+=1
    if t in raw or t in raw2: continue
    miss+=1; print(i,'|',t[:160])
print('lines',n,'miss',miss)
