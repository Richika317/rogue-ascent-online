# 前のバグで見習いに戻されたキャラが、元の職業に戻るか（全職業）
import sys;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 print(E("""(()=>{const b=[];let n=0;for(const j in JOBS){if(JOBS[j].tier<1)continue;const C=lineage(j),sk={bash:1,airstep:1,tsukikusari:1};for(const l of C)for(const k of JOBS[l].skills)sk[k]=1;
  for(const from of ['beginner',C[1]]){const c={job:from,lv:Math.max(JOBS[j].req,1),sk:{...sk}};__jobFix(c);n++;if(c.job!==j)b.push(from+'→'+c.job+' のはずが '+j)}
  const o={job:'mage',lv:1000,sk:{...sk}};__jobFix(o);if(o.job!=='mage'&&!C.includes('mage'))b.push('別の職業なのに変わった '+j);
  const u={job:j,lv:1000,sk:{...sk}};__jobFix(u);if(u.job!==j)b.push('上がってしまった '+j+'→'+u.job)}
 const z={job:'beginner',lv:9,sk:{bash:5,airstep:1,tsukikusari:1}};__jobFix(z);if(z.job!=='beginner')b.push('新しいキャラ');return n+' '+JSON.stringify(b).slice(0,900)})()"""));print(pg.errs)
