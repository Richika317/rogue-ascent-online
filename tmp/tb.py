import re,sys,json
p='/home/claude/ra-online/trait217.js';t=open(p).read()
def s(k,f,v):
  global t
  m=re.search(r"\n"+k+r":\{[^\n]*",t);l=m.group(0)
  if re.search(r"[{,]"+f+":",l):n=re.sub(r"([{,]"+f+r":)-?[\d.]+",lambda q:q.group(1)+str(v),l,count=1)
  else:n=l.replace("{",'{'+f+':'+str(v)+',',1)
  t=t.replace(l,n,1)
D=json.loads(sys.argv[1])
for k,d in D.items():
  for f,v in d.items():s(k,f,v)
t=t.replace("ボスへの威力が22%上がる。","雑魚より、ボスへの威力が高い（約20%）。")
open(p,'w').write(t)
