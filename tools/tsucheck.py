import sys;sys.path.insert(0,'/tmp');sys.path.insert(0,'/home/claude/audit')
from spd import *
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c)
  E("enterMap('warrior_town',1590)");pg.wait_for_timeout(1500);pg.screenshot(path='/tmp/nx1.png')
  print('先生',E("JSON.stringify(M.npcs.map?M.npcs:0)")[:300])
  E("trialStart('tsu10')");pg.wait_for_timeout(1500);print('体験',E("JSON.stringify([!!TRIAL,JOBS[P.job].name,P.lv,P.eq.head.name])"));pg.screenshot(path='/tmp/nx2.png')
  init(E);pg.evaluate(CLK)
  print(E("""(()=>{if(TRIAL){try{trialEnd()}catch(e){}}const o=[];__prep('tsu10',1000,'dawnhill');let n=0;for(const k of lineage('tsu10').flatMap(j=>JOBS[j].skills)){const s=SK[k];if(s.t==='pas')continue;P.cd={};P.actT=0;P.mp=P.mmp;P.hp=P.mhp;P.rope=null;useSkill(k);n++;for(let i=0;i<20;i++)__tick(33)}
   o.push('技'+n);const m=mobs.find(m=>!m.d.boss&&!m.dead&&!m.dying);for(const q of mobs)if(q!==m){q.dead=1;q.resp=999}m.dead=m.dying=0;m.hp=1e15;m.mhp=1e15;P.pull=null;P.x=m.x-420;P.y=m.y;P.dir=1;P.cd={};P.actT=0;const x0=P.x;useSkill('tsu10a');o.push('瞬身 '+Math.round(x0-m.x)+'→'+Math.round(P.x-m.x));for(let i=0;i<30;i++)__tick(33);o.push('当たった '+(m.hp<1e15));
   m.hp=m.mhp*.31;const h=m.hp;m.mhp=h/.31;damage(m,SK.tsu2b,.0000001,0);o.push('31%→'+(m.hp/m.mhp).toFixed(2));m.dead=m.dying=0;m.hp=m.mhp*.299;damage(m,SK.tsu2b,.0000001,0);o.push('29.9%→'+(m.hp/m.mhp).toFixed(2));return o.join(' / ')})()"""))
  print(pg.errs)
