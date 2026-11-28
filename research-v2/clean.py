import re,sys
t=open(sys.argv[1]).read()
def svg(m):
    s=m.group(0)
    return '[YES]' if 'octicon-check' in s else ('[NO]' if 'octicon-x' in s else '[icon]')
t=re.sub(r'<svg.*?</svg>',svg,t,flags=re.S)
t=re.sub(r'</tr>','\n',t); t=re.sub(r'</t[dh]>',' | ',t); t=re.sub(r'<[^>]+>','',t)
t=re.sub(r'\?ref_product[^)]*','',t)
t=re.sub(r'[ \t]{2,}',' ',t); t=re.sub(r'-{4,}','---',t)
t=re.sub(r'\n\s*\n+','\n',t)
sys.stdout.write(t)
