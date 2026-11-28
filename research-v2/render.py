import re,sys,os,functools
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'repo','docs')
try:
    import yaml
except Exception:
    yaml=None
@functools.lru_cache(None)
def varfile(name):
    p=os.path.join(R,'data','variables',name+'.yml')
    if not os.path.exists(p): return {}
    return yaml.safe_load(open(p)) or {}
def var(m):
    parts=m.group(1).split('.')
    d=varfile(parts[0])
    for k in parts[1:]:
        if isinstance(d,dict) and k in d: d=d[k]
        else: return m.group(0)
    return expand(str(d))
def reus(m):
    p=os.path.join(R,'data','reusables',*m.group(1).split('.'))+'.md'
    if not os.path.exists(p): return m.group(0)
    return expand(open(p).read().strip())
def expand(t,depth=0):
    for _ in range(6):
        n=re.sub(r'\{%-?\s*data reusables\.([\w.\-]+)\s*-?%\}',reus,t)
        n=re.sub(r'\{%-?\s*data variables\.([\w.\-]+)\s*-?%\}',var,n)
        if n==t: break
        t=n
    return t
t=expand(open(sys.argv[1]).read())
t=re.sub(r'\{%-?\s*octicon "([\w-]+)"[^%]*%\}',r'[\1]',t)
t=re.sub(r'\{%-?\s*(ifversion|elsif|else|endif|raw|endraw)([^%]*)%\}',lambda m:'{'+m.group(1)+m.group(2).rstrip()+'}',t)
t=re.sub(r'\n{3,}','\n\n',t)
sys.stdout.write(t)
