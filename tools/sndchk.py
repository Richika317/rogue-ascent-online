# 全部の技・ボスで、名前のない音を呼んでいないか、音のしない技がないか
from spd import *
with sync_playwright() as pw:
 b,pg=start(pw,560,330);enter(pg);pg.mouse.click(300,100);pg.wait_for_timeout(4000);E=lambda c:pg.evaluate("c=>__e(c)",c)
 E("window.__ns={};window.__cn=0;window.__bn=new Set(Object.keys(BUF));sfx=(k)=>{if(k==='btn')return;__cn++;if(!__bn.has(k)&&k!=='fire')__ns[k]=(__ns[k]||0)+1};PET.on=null;PET.s.active=null;toast=()=>{};enterMap('field1',1500);0");pg.wait_for_timeout(500);pg.evaluate(CLK)
 J=json.loads(E("JSON.stringify(Object.keys(JOBS).map(j=>[j,JOBS[j].name,JOBS[j].skills.filter(k=>SK[k].t!=='pas')]))"));quiet=[]
 for j,nm,S in J:
  E("P.job='%s';P.lv=1000;P.sk={bash:1,airstep:1};for(const x of lineage(P.job))for(const q of JOBS[x].skills)P.sk[q]=SK[q].max;derive();P.god=99;0"%j)
  for k in S:
   E("fx=[];projs=[];SUMS=[];P.cd={};P.actT=0;P.mp=P.mmp=1e6;P.hp=P.mhp;P.x=1420;P.y=M.ground;P.dir=1;P.ground=true;P.vx=P.vy=0;P.knock=0;P.flyT=0;P.rope=P.pull=null;P.kr=P.az=0;P.gat=0;mobs=mobs.slice(0,3);mobs.forEach((m,i)=>{m.d={...m.d,hp:1e18};m.hp=1e18;m.dead=m.dying=0;m.x=P.x+60000;m.y=M.ground;m.cast=9});__cn=0;useSkill('%s');0"%k)
   for i in range(4):E("__tick(150);0")
   if E("__cn")==0:quiet.append(nm+'/'+E("SK['%s'].name"%k)+'('+k+')')
 print('ない音',E("JSON.stringify(__ns)"));print('音のしない技',len(quiet),quiet[:60],pg.errs[:3])
