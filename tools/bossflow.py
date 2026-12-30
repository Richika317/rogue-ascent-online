# ボス部屋を本物の流れで：入口の人に話す→入る→たおす→結果の窓→もどる
import sys,json;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw,1280,720);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 E("(()=>{P.job='muk9';P.lv=1000;P.bmp=1e5;P.bhp=1e6;P.sk={bash:1,airstep:1};for(const x of lineage(P.job))for(const q of JOBS[x].skills)P.sk[q]=SK[q].max;derive();P.hp=P.mhp;PET.on=null;PET.s.active=null})()")
 G=json.loads(E("JSON.stringify(Object.entries(MAPS).flatMap(([m,M])=>(M.npcs||[]).filter(n=>roomOfGate(n[0])).map(n=>[m,n[0],n[1]])))"));print(len(G),'つの入口')
 for m,n,x in G:
  try:
   E("closeAll();enterMap('%s',%d);P.god=9999;0"%(m,x));pg.wait_for_timeout(350);E("talk(npcs.find(n=>n.id==='%s'));0"%n);pg.wait_for_timeout(150)
   t=pg.evaluate("(()=>{const d=document.getElementById('dlg');const r=d.getBoundingClientRect();return [d.innerText.replace(/\\n+/g,' ').slice(0,90),[...d.querySelectorAll('button')].map(b=>b.textContent),Math.round(r.top),d.style.display]})()")
   bt=[x for x in t[1] if '入' in x or '挑' in x or 'ひとり' in x]
   if not bt:print(n,'入るボタンなし',t);continue
   pg.click('#dlg button:has-text("%s")'%bt[0]);pg.wait_for_timeout(700)
   mp=E("mapId+' '+!!M.bossRoom+' '+mobs.filter(m=>m.d.boss).map(m=>m.d.name+Math.round(m.hp/m.d.hp*100)).join()+' '+Math.round(bossT)")
   E("P.god=9999;for(const q of mobs)if(q.d.boss){q.hp=Math.min(q.hp,5);if(q.mhp)q.hp=5;P.x=q.x-60;P.dir=1}0")
   ok=0
   for i in range(30):
    E("(()=>{P.god=9999;P.hp=P.mhp;P.mp=P.mmp;P.cd={};const q=mobs.find(q=>q.d.boss&&!q.dead&&!q.dying);if(q){q.hp=Math.min(q.hp,5);P.x=Math.max(30,q.x-60);P.y=q.y>M.ground-10?M.ground:P.y;P.dir=1;const ks=JOBS[P.job].skills.filter(k=>SK[k].t==='zone'||SK[k].t==='melee');useSkill(ks[%d%%ks.length])}})()"%i);pg.wait_for_timeout(300)
    if E("bossClear?1:0"):ok=1;break
   pg.wait_for_timeout(2600);r=pg.evaluate("(()=>{const b=document.getElementById('brs');return b.style.display+' '+b.innerText.replace(/\\n+/g,' ').slice(0,80)})()")
   dr=E("drops.length+coins.length");ex=E("JSON.stringify(M.portals.map(p=>p.to))");
   if ok:
    pg.wait_for_timeout(300)
   print(n,'|',mp,'| たおせた',ok,'|',r,'| 落とし物',dr,'出口',ex,pg.errs[:1]);pg.errs.clear()
  except Exception as e:print(n,'EX',str(e)[:300])
