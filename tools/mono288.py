import sys;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 for q in('muk','seijo','nin','shi'):
  print(q,E("(()=>{const o=[];for(const ty of['zone','melee']){let p=0;for(const j of lineage('%s10').slice(2)){const v=JOBS[j].skills.map(k=>SK[k]).filter(s=>s.m&&!s.ult&&!s.bs&&s.t===ty&&s.n>1).map(s=>s.r+(s.bk||0));if(!v.length)continue;const m=Math.max(...v);o.push(ty+JOBS[j].tier+':'+m+(m<=p?'★':''));p=m}}return o.join(' ')})()"%q))
