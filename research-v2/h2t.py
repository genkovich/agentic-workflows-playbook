import re,sys,html
t=open(sys.argv[1],errors='ignore').read()
t=re.sub(r'<(script|style|svg|nav|header|footer).*?</\1>','',t,flags=re.S)
t=re.sub(r'</(p|dd|dt|h\d|li|pre|div|tr|section)>','\n',t)
t=html.unescape(re.sub(r'<[^>]+>','',t))
print(re.sub(r'\n\s*\n+','\n',re.sub(r'[ \t]+',' ',t)))
