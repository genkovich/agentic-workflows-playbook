import re,glob,os
norm=lambda s: re.sub(r'\s+',' ',s).strip()
files={}
for f in glob.glob('raw/cur/*')+glob.glob('raw/cr/*'):
    if f.endswith('.html'): continue
    t=open(f,errors='ignore').read()
    files[os.path.basename(f)]=norm(t)+' '+norm(re.sub(r'(?m)^>\s?','',t))
def key(url):
    u=url.split('#')[0].rstrip('/').rstrip(':').rstrip(')')
    if 'coderabbit' in u: return u.split('docs.coderabbit.ai/')[1].replace('/','_')+'.md'
    if 'schemas/' in u: return 'environment.schema.json'
    if '/docs/' in u: return u.split('/docs/')[1].replace('/','_')+'.md'
    if '/help/' in u: return 'help_spend-limits.md'
    return 'site_'+u.split('cursor.com/')[1]+'.txt'
lines=open('cursor.md').read().split('\n')
infence=False; urls=[]; bad=0; lasttext_i=0
alltext=' '.join(files.values()).replace('\\_','_').replace('\\.','.')
for i,l in enumerate(lines,1):
    if l.startswith('```'):
        infence=not infence; continue
    if not infence:
        u=re.findall(r'https://[^\s`)|,]+',l)
        u=[x for x in u if 'cursor.com' in x or 'coderabbit.ai' in x]
        if u: urls=u
        continue
    t=norm(l)
    if not t: continue
    hits=[f for f,c in files.items() if t in c]
    exp=[]
    for x in urls:
        try: exp.append(key(x))
        except Exception: pass
    if not set(hits)&set(exp):
        bad+=1; print(i,'| cited',exp,'| found in',hits[:4],'|',t[:70])
print('attribution mismatches',bad)
# prose backticks/bold
miss=set(); infence=False
for i,l in enumerate(lines,1):
    if l.startswith('```'): infence=not infence; continue
    if infence: continue
    for m in re.findall(r'`([^`]+)`',l)+re.findall(r'\*\*([^*]+)\*\*',l):
        if norm(m) not in alltext: miss.add((i,m))
for x in sorted(miss): print('PROSE',x)
