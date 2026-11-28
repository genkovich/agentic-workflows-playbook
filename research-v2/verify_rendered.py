import re,os,sys,glob,subprocess,html
sys.argv=['render.py','/dev/null']
src=open('render.py').read().split("t=expand(open(sys.argv[1]).read())")[0]
exec(src)
R2=os.path.join('repo','docs')
parts=[]
dirs=[]
for d in dirs:
    for p in glob.glob(os.path.join(R2,d,'**','*.md'),recursive=True):
        if 'copilot-sdk' in p: continue
        try: parts.append(expand(open(p).read()))
        except Exception as e: pass
for p in glob.glob('raw/pages/*.md')+glob.glob('raw/*.txt'):
    parts.append(open(p,errors='ignore').read())
corpus='\n'.join(parts)
def norm(s):
    s=re.sub(r'\{%-?\s*octicon "([\w-]+)"[^%]*%\}',r'[\1]',s)
    s=re.sub(r'<[^>]+>','',s)
    s=html.unescape(s)
    s=re.sub(r'\[(gear|copilot|agent|mcp|plus|sliders|home|sync|play|codescan|organization|kebab-horizontal|link-external|mark-github|paper-airplane)\]','',s); s=s.replace('\\','').replace('> [!WARNING] ','').replace('**','').replace('*','').replace('_','').replace('`',''); s=re.sub(r'\[AUTOTITLE\]\([^)]*\)','',s); s=re.sub(r'\]\([^)]*\)',']',s); s=re.sub(r'^\s*(\d+\.|-|>)\s*','',s); return re.sub(r'\s+','',s)
C=norm(corpus)
md=open('github.md').read()
blocks=re.findall(r'```[^\n]*\n(.*?)```',md,flags=re.S)
bad=0;tot=0
for b in blocks:
    for line in b.split('\n'):
        l=norm(line)
        if not l: continue
        tot+=1
        if l not in C:
            bad+=1; print('MISS:',l[:200])
print('lines',tot,'missing',bad)
pl=set(open('raw/pagelist-ec.txt').read().split())|set(open('raw/pagelist.txt').read().split())
for u in sorted(set(re.findall(r'https://docs\.github\.com(/en/[^\s)#`]+)',md))):
    u2=u.rstrip('.,')
    if u2 not in pl and u2.replace('/en/','/en/enterprise-cloud@latest/') not in pl and u2.replace('/en/enterprise-cloud@latest/','/en/') not in pl:
        print('URL?',u2)
