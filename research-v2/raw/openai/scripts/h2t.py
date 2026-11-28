import sys,re,html
t=open(sys.argv[1],encoding='utf-8',errors='replace').read()
t=re.sub(r'(?is)<(script|style|noscript|svg)\b.*?</\1>',' ',t)
t=re.sub(r'(?i)<(br|/p|/div|/li|/h[1-6]|/tr|/section|/td|/th)\s*/?>','\n',t)
t=re.sub(r'(?s)<[^>]+>',' ',t)
t=html.unescape(t)
t=re.sub(r'[ \t\xa0]+',' ',t)
t=re.sub(r'\n\s*\n+','\n',t)
print(t.strip())
