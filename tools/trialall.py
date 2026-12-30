# 職業体験を全職業で：始めて・技を出して・やめて、元のキャラが変わらないか
import sys,json;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw,1280,720);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 E("P.lv=60;P.job='mage';P.gold=12345;fixSp();derive();P.hp=P.mhp;persist();0");a=json.loads(E("JSON.stringify(save)"));bad=[]
 fn=E("typeof trialEnd==='function'?'trialEnd':typeof trialStop==='function'?'trialStop':'trialQuit'")
 L=json.loads(E("JSON.stringify(Object.keys(JOBS).filter(j=>JOBS[j].tier))"))
 for j in L[::int(sys.argv[1]) if len(sys.argv)>1 else 1]:
  try:
   E("closeAll();trialStart('%s');0"%j);pg.wait_for_timeout(60)
   q=json.loads(E("(()=>{for(const k of JOBS['%s'].skills)if(SK[k].t!=='pas'&&P.sk[k]>0){useSkill(k);break}return JSON.stringify([P.job,mapId,!!TRIAL,P.mhp>0,P.mmp,JOBS['%s'].skills.filter(k=>!(P.sk[k]>0)&&!SK[k].bup),Object.values(P.eq).filter(Boolean).length])})()"%(j,j)))
   if q[0]!=j or not q[2] or q[5]:bad.append((j,q))
   pg.wait_for_timeout(60);E("%s();0"%fn);pg.wait_for_timeout(30)
   r=json.loads(E("persist(),JSON.stringify(save)"));d=[k for k in a if a[k]!=r.get(k) and k not in('x','pet')]
   if d or E("!!TRIAL"):bad.append((j,'もどらない',d,[(a[k],r.get(k)) for k in d][:1]))
  except Exception as e:bad.append((j,str(e)[:200]));
  if pg.errs:bad.append((j,pg.errs[:1]));pg.errs.clear()
 print(len(L),'わるい所',len(bad));[print(str(x)[:300]) for x in bad[:20]]
