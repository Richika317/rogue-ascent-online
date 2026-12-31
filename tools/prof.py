# どの関数が重いか： prof.py 10次id
import sys,json,collections;sys.path.insert(0,'/tmp')
from base import *
j=sys.argv[1]
src=open('fps.py').read();js=src[src.index('E("(()=>{P.job=')+3:src.rindex('"%j)')]
with sync_playwright() as pw:
 b,pg=start(pw,1280,720);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 E(js%j);pg.wait_for_timeout(1500);c=pg.context.new_cdp_session(pg);c.send('Profiler.enable');c.send('Profiler.setSamplingInterval',{'interval':500});c.send('Profiler.start');pg.wait_for_timeout(8000);p=c.send('Profiler.stop')['profile']
 N={n['id']:n for n in p['nodes']};par={}
 for n in p['nodes']:
  for k in n.get('children',[]):par[k]=n['id']
 self=collections.Counter();tot=collections.Counter()
 nm=lambda n:(n['callFrame']['functionName'] or 'anon')+':'+str(n['callFrame']['lineNumber']+1)
 for s,d in zip(p['samples'],p['timeDeltas']):
  self[nm(N[s])]+=d;seen=set();x=s
  while x in N:
   k=nm(N[x])
   if k not in seen:seen.add(k);tot[k]+=d
   if x not in par:break
   x=par[x]
 T=sum(p['timeDeltas'])
 print('SELF',[(k,round(v/T*100,1)) for k,v in self.most_common(22)]);print('TOTAL',[(k,round(v/T*100,1)) for k,v in tot.most_common(46)])
