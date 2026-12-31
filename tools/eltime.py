import sys,json;sys.path.insert(0,'/tmp')
from spd import *
G=json.load(open('/tmp/gx.json.g'))
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);E("OPT.fxMe=0;OPT.dmg=0;0");pg.set_viewport_size({'width':420,'height':300});pg.evaluate(CLK);pg.wait_for_timeout(300)
  for lv,m in((60,'forest'),(130,'skygarden'),(300,'mirrorwood'),(495,'eclipsekeep'),(790,'sanctum'),(995,'dawnhill')):
   for j in('gou10','omo10','tom10'):
    if str(lv)+j not in G:continue
    q=E("(()=>{const lin=lineage('%s');let q=lin[1];for(const j of lin)if(JOBS[j].tier&&JOBS[j].req<=%d)q=j;return q})()"%(j,lv))
    E("__prep('%s',%d,'%s')"%(q,lv,m));pg.evaluate("g=>{window.__g=g}",G[str(lv)+j])
    print(lv,j,E("""(()=>{derive();P.qs._v={};const v=qvG(mapId);for(const t of qKinds(mapId))v.k[t]=999;mapIn=-1e9;qET=0;P.mac=macClean([macPick('b')]);for(let i=0;i<30;i++)__tick(33);qwEl();const m=mobs.find(m=>m.d.qe);if(!m)return'なし';for(const q of mobs)if(q!==m){q.dead=1;q.resp=1e9}let n=0,hit=0;while(!m.dying&&!m.dead&&n++<3000){fx=[];texts=[];P.god=0;P.inv=0;const h0=P.hp;P.x=m.x-90;P.y=m.y;P.vy=0;P.ground=true;P.dir=1;P.rope=null;keys['mc:0']=1;P.mp=P.mmp;if(!mcR)macGo(0);__tick(33);if(P.hp<h0)hit+=(h0-P.hp)/P.mhp;P.hp=P.mhp}return (n/30).toFixed(1)+'秒 受けた合計 '+(hit*100|0)+'%'})()"""),flush=True)
