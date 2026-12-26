import sys,json;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw,1280,760);enter(pg);pg.set_viewport_size({'width':420,'height':300});E=lambda c:pg.evaluate("c=>__e(c)",c)
 pg.clock.install();pg.clock.pause_at(pg.evaluate('Date.now()')+300);E("PET.s.active=null;PET.on=null;0")
 for j in('kon9','muk9','rei9'):
  o=[]
  for mode in('one','two','random','best'):
   E("(()=>{const j='%s';P.job=j;P.lv=895;P.sk={bash:1,airstep:1};for(const c of lineage(j))for(const k of JOBS[c].skills)P.sk[k]=SK[k].max;P.bhp=6e4;P.bmp=9e6;P.eq={};derive();P.hp=P.mhp;P.mp=P.mmp;SUMS=[];P.cd={};enterBoss(0,'endthrone')})();0"%j)
   [pg.clock.fast_forward(40) for _ in range(110)]
   E("window.__m=mobs.find(m=>m.d.room);__m.d={...__m.d,hp:1e14};__m.hp=__m.mhp=1e14;myBD=0;__m.bT=1e9;P.x=__m.x-200;P.dir=1;window.__L=lineage(P.job).flatMap(j=>JOBS[j].skills).filter(k=>SK[k].m&&!/pas|summon/.test(SK[k].t)&&P.sk[k]&&SK[k].t!=='mv');window.__v=k=>{const s=skUp(k);return s.m*(s.hits||1)*(s.mh||1)*(1+(s.gr||.06)*(s.max-1))};window.__F=__L.filter(k=>!SK[k].ult).sort((a,b)=>__v(b)/Math.max(.24,skUp(b).cd)-__v(a)/Math.max(.24,skUp(a).cd));0")
   for i in range(1250):
    E("P.god=1;P.mp=P.mmp;__m.bT=1e9;P.x=__m.x-200;P.y=M.ground;P.dir=1;P.knock=0;{let S='%s'==='one'?__F.slice(0,1):'%s'==='two'?__F.slice(0,2):__L;S=S.filter(k=>!(P.cd[k]>0));if(S.length){const k='%s'==='random'?S[Math.floor(Math.random()*S.length)]:S.sort((a,b)=>__v(b)-__v(a))[0];useSkill(k)}}0"%(mode,mode,mode))
    pg.clock.fast_forward(16)
   o.append(E("myBD")/20)
  print(j,[round(x/o[0],2) for x in o],'%.3g'%o[0],pg.errs[:1],flush=True)
