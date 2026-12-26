import sys,json;sys.path.insert(0,'/tmp')
from base import *
k=open('/tmp/kpm.py').read();exec(k[k.index("ms=open"):k.index("LV=[")])
I,N=int(sys.argv[1]),int(sys.argv[2])
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);pg.set_viewport_size({'width':420,'height':300});E=lambda c:pg.evaluate("c=>__e(c)",c)
 E("window.__su=(()=>{let sd=1;const R0=Math.random;"+st+"return setup})();window.__k=0;{const f=kill;kill=(m,r)=>{window.__k++;return f(m,r)}}gainExp=()=>{};collect=()=>false;PET.on=null;PET.s.active=null;OPT.fxMe=0;OPT.dmg=0;0")
 M=E("Object.keys(MAPS).filter(k=>!MAPS[k].safe&&!MAPS[k].bossRoom&&k!=='trial').map(k=>{const L=MAPS[k].spawns.map(s=>MOBS[s[0]]).filter(m=>!m.boss);return[k,Math.round(L.reduce((a,m)=>a+m.lv,0)/L.length)]}).sort((a,b)=>a[1]-b[1])")
 pg.clock.install();pg.clock.pause_at(pg.evaluate('Date.now()')+300)
 for mp,lv in [m for m in M if m[0] in 'alley sewer lakeside moonshore undercity ghostroad stardesert voidsea shadowchapel deepgreen dragongrave cliff timerift bloodrose'.split()][I::N]:
  E("(()=>{const lin=lineage('muk9');let q='warrior';for(const j of lin)if(JOBS[j].tier&&JOBS[j].req<=%d)q=j;__su(q,%d,{e:%d>=100?10:%d>=45?5:0,l:%d>=200?3:0,cls:1},3);P.hp=P.mhp;derive();P.mp=P.mmp;SUMS=[];P.cd={};enterMap('%s',600);P.mac=macClean([macPick('h')]);window.__mv=0})();0"%(lv,lv,lv,lv,lv,mp));k0=0
  for i in range(920):
   if i==80:k0=E("__k")
   E("P.god=9;P.hp=P.mhp;P.mp=P.mmp;P.knock=0;for(const m of mobs)if(m.d.boss){m.dead=1;m.resp=999}keys['mc:0']=1;if(!mcR)macGo(0);if((__mv-=.03)<=0){const a=mobs.filter(m=>!m.dead&&!m.dying);const nr=a.filter(m=>Math.abs(m.x-P.x)<240&&Math.abs(m.y-P.y)<70).length;if(a.length&&nr<2){let bs=-1,t=null;for(const m of a){const n=a.filter(o=>Math.abs(o.x-m.x)<260&&Math.abs(o.y-m.y)<40).length,d=Math.abs(m.x-P.x)/600+Math.abs(m.y-P.y)/500,s=Math.min(n,14)/(.4+d);if(s>bs){bs=s;t=m}}__mv=Math.min(3,Math.abs(t.x-P.x)/600+Math.abs(t.y-P.y)/500);P.dir=t.x>P.x?1:-1;P.x=Math.max(40,Math.min(M.w-40,t.x-P.dir*90));P.y=t.y;P.ground=true;P.vy=0}}0");pg.clock.fast_forward(30)
  print(json.dumps([lv,mp]+E("[M.name,M.ter||'もと',mobs.length,__k,Math.round(lvKills(%d)),expNeed(%d),P.job]"%(lv,lv))+[k0],ensure_ascii=False),flush=True)
  E("keys['mc:0']=0;mcR=null;0")
 print(pg.errs)
