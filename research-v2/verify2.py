import re,glob,os
norm=lambda s: re.sub(r'\s+',' ',s.replace('’',"'").replace('“','"').replace('”','"')).strip()
files=[f for f in glob.glob('raw/*') if os.path.isfile(f) and (f.endswith('.md') or os.path.basename(f).startswith(('x_','t_')))]
corpus=''
for f in files:
    t=open(f,encoding='utf-8',errors='ignore').read().replace(' theme={null}','')
    t=re.sub(r'^> ?','',t,flags=re.M); corpus+=norm(t)+' '
doc=open('claude.md',encoding='utf-8').read()
body=re.sub(r'```.*?```','',doc,flags=re.S)
body=body.split('## UNCONFIRMED / changed')[0]
miss=0;tot=0
for q in re.findall(r'«(.*?)»',body):
    tot+=1
    if norm(q) not in corpus: miss+=1; print('MISS «»:',q[:150])
for line in body.split('\n'):
    if line.startswith('NOTE:'): continue
    for q in re.findall(r'"([^"]{25,})"',line):
        tot+=1
        if norm(q) not in corpus and norm(q.rstrip('.')) not in corpus: miss+=1; print('MISS "":',q[:150])
    if line.startswith('|') and not set(line)<=set('|-: '):
        tot+=1
        if norm(line) not in corpus: print('row?:',line[:110])
print(len(files),'files',tot,'checked',miss,'missed')
