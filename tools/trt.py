import sys;sys.path.insert(0,'/tmp')
from spd import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.wait_for_timeout(300);pg.set_viewport_size({'width':1280,'height':800})
 E("trialStart('mas4')");pg.wait_for_timeout(1500);E("openWin('trw')");pg.wait_for_timeout(500);pg.screenshot(path='/tmp/t1.png');E("closeWin('trw');openWin('skw')");pg.wait_for_timeout(500);pg.screenshot(path='/tmp/t2.png');E("closeWin('skw');trialEnd()");pg.wait_for_timeout(500)
 pg.evaluate(CLK)
 print(E("""(()=>{const o=[];for(const e of Object.keys(JOBS).filter(j=>JOBS[j].tier===10)){__prep(e,1000,'dawnhill');const r=[];for(const k of lineage(e).slice(2).flatMap(j=>JOBS[j].skills).filter(k=>SK[k].t==='mv')){const m=mobs.find(m=>!m.d.boss&&!m.dead&&!m.dying);if(!m)break;m.hp=m.mhp=1e15;P.pull=null;P.rope=null;P.flyT=0;P.knock=0;P.slam=null;P.god=0;P.x=Math.max(60,m.x-300);P.y=m.y;settle(P);P.dir=1;P.cd={};P.actT=0;P.mp=P.mmp;P.hp=P.mhp;const x=P.x;try{useSkill(k)}catch(q){r.push(k+' ERR '+q.message);continue}for(let i=0;i<30;i++)__tick(33);r.push(SK[k].mv+Math.round(P.x-x)+(P.flyT>0?'飛':''))}o.push(e+' '+JOBS[lineage(e)[2]].name+' 歩'+(trLn()==='nin2'?1.25:trOf().mv||1)+' '+r.join(' '))}return o.join('\\n')})()"""));print(pg.errs)
