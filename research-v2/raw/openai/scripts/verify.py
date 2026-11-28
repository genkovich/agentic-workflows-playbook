import sys,re,glob,os
base=sys.argv[1]
norm=lambda s: re.sub(r'\s+',' ',s).strip()
corpus=''
for p in glob.glob(base+'/raw/openai/**/*',recursive=True):
    if os.path.isfile(p) and '/scripts/' not in p and not p.endswith('.html'):
        corpus+=' '+open(p,encoding='utf-8',errors='replace').read()
for p in [base+'/raw/openai/gh/action.yml']:
    corpus+=' '+open(p).read()
corpus=norm(corpus)
t=open(base+'/openai.md').read()
blocks=re.findall(r'```[a-z]*\n(.*?)```',t,flags=re.S)
miss=0;tot=0
for b in blocks:
    for line in b.split('\n'):
        l=norm(line)
        if len(l)<30: continue
        tot+=1
        if l in corpus: continue
        # try pieces split on ' ... ' / '...'
        parts=[norm(x) for x in re.split(r'\.\.\.',l) if len(norm(x))>=25]
        if parts and all(x in corpus for x in parts): continue
        miss+=1; print('MISS:',l[:230])
print(tot,'lines checked;',miss,'missing')
