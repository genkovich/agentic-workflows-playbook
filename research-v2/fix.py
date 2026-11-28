import re
p='claude.md'; out=[]; fence=False
for line in open(p,encoding='utf-8').read().split('\n'):
    if line.startswith('```'): fence=not fence; out.append(line); continue
    if not fence:
        line=line.replace('\\"','"')
        if line.startswith('Q: "') and line.rstrip().endswith('"') and line.count('"')>=2:
            line='Q: «'+line[4:].rstrip()[:-1]+'»'
    out.append(line)
open(p,'w',encoding='utf-8').write('\n'.join(out))
