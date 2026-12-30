# 本当に育てた時のMPで、技を何回出せるか
import sys,json;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 print(E("""(()=>{const o=[];for(const leaf of Object.keys(JOBS).filter(j=>!Object.values(JOBS).some(k=>k.from===j))){const C=lineage(leaf).slice(1);P.job='beginner';P.lv=1;P.exp=0;P.sk={bash:1,airstep:1,tsukikusari:1};P.bhp=50;P.bmp=20;P.st={str:4,dex:4,int:4,vit:4};const r=[];
  for(const j of C){while(P.lv<JOBS[j].req)gainExp(expNeed(P.lv));P.job=j;fixSp();derive();for(let i=0;i<30&&P.lv<MAX_LV;i++)gainExp(expNeed(P.lv));for(const k of JOBS[j].skills)P.sk[k]=SK[k].max;derive();const ks=JOBS[j].skills.filter(k=>SK[k].mp&&SK[k].t!=='pas'&&!SK[k].ult&&!SK[k].u5&&SK[k].t!=='pbuff'),mx=Math.max(...ks.map(k=>SK[k].mp*(1+.01*(SK[k].max-1))/Math.max(.24,SK[k].cd)));const reg=P.mmp;r.push(JOBS[j].tier+':'+Math.round(P.mmp/mx)+'秒')}
  o.push(JOBS[leaf].name+' ['+P.mmp+'] '+r.join(' '))}return o.join('\\n')})()"""))
