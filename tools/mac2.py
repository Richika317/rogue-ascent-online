import sys,json;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 print('マクロ',E("""(()=>{const o=[];for(const j in JOBS){if(!JOBS[j].tier)continue;P.job=j;P.sk={};for(const c of lineage(j))for(const k of JOBS[c].skills)P.sk[k]=SK[k].max;for(const q of'hb')for(const k of macPick(q))if(SK[k].ult||/buff|pas/.test(SK[k].t))o.push(k)}const pb=Object.keys(SK).find(k=>SK[k].t==='pbuff');P.mac=macClean([[pb,'smwolf']]);const a=P.mac[0].filter(Boolean);macSet(0,3,pb);return JSON.stringify(['おまかせにバフ・奥義',o.length,'前から入っていたバフは消える',a,'手で入れる',P.mac[0][3]])})()"""),pg.inner_text('#toast'))
 E("openWin('macw');0");pg.wait_for_timeout(500);pg.mouse.click(300,200);pg.wait_for_timeout(800);c0=E("window.__hv||0")
 for s in('#machunt','#macboss','#machunt'):pg.hover(s);pg.wait_for_timeout(200)
 print('ホバー音',c0,E("window.__hv"),pg.errs)
 E("closeAll();0");pg.set_viewport_size({'width':420,'height':300});pg.clock.install();pg.clock.pause_at(pg.evaluate('Date.now()')+300);E("PET.s.active=null;PET.on=null;0")
 for j in('kon9','muk9','shi9','hasha'):
  o=[];mx=0
  for mode in('one','best','mac'):
   E("(()=>{const j='%s';P.job=j;P.lv=JOBS[j].tier>8?895:390;P.sk={bash:1,airstep:1};for(const c of lineage(j))for(const k of JOBS[c].skills)P.sk[k]=SK[k].max;P.bhp=6e4;P.bmp=9e6;P.eq={};derive();P.hp=P.mhp;P.mp=P.mmp;SUMS=[];P.cd={};mcR=null;enterBoss(0,'endthrone')})();0"%j)
   [pg.clock.fast_forward(40) for _ in range(110)]
   E("window.__m=mobs.find(m=>m.d.room);__m.d={...__m.d,hp:1e14};__m.hp=__m.mhp=1e14;myBD=0;P.mac=macClean([macPick('b')]);window.__L=lineage(P.job).flatMap(j=>JOBS[j].skills).filter(k=>SK[k].m&&!/pas|summon/.test(SK[k].t)&&P.sk[k]&&SK[k].t!=='mv');window.__v=k=>{const s=skUp(k);return s.m*(s.hits||1)*(s.mh||1)*(1+(s.gr||.06)*(s.max-1))};window.__F=__L.filter(k=>!SK[k].ult).sort((a,b)=>__v(b)/Math.max(.24,skUp(b).cd)-__v(a)/Math.max(.24,skUp(a).cd));0")
   for i in range(560):
    E("P.god=1;P.mp=P.mmp;__m.bT=1e9;P.x=__m.x-200;P.y=M.ground;P.dir=1;P.knock=0;"+("keys['mc:0']=1;if(!mcR)macGo(0);" if mode=='mac' else "{let S='%s'==='one'?__F.slice(0,1):__L;S=S.filter(k=>!(P.cd[k]>0));if(S.length)useSkill(S.sort((a,b)=>__v(b)-__v(a))[0])}"%mode)+"0");pg.clock.fast_forward(20)
    if mode=='mac':mx=max(mx,E("fx.length"))
   E("keys['mc:0']=0;mcR=null;0");o.append(E("myBD"))
  print(j,'1つの技:うまく全部:マクロ一斉',[round(x/o[0],2) for x in o],'エフェクト最多',mx,pg.errs[:1],flush=True)
