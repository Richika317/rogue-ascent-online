import sys,json;sys.path.insert(0,'/tmp')
from spd import *
G=json.load(open('/tmp/g1.json.g'));G.update(json.load(open('/tmp/g2.json.g')))
LV=[int(x) for x in sys.argv[1].split(',')];OUT=sys.argv[2];out=[]
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);E("OPT.fxMe=0;OPT.dmg=0;0");pg.set_viewport_size({'width':420,'height':300});pg.evaluate(CLK);pg.wait_for_timeout(300)
  J=E("Object.keys(JOBS).filter(j=>JOBS[j].tier===10)")
  for lv in LV:
   mp=E("(()=>{const f=m=>{const L=(MAPS[m].spawns||[]).map(s=>MOBS[s[0]]).filter(d=>d&&!d.boss&&d.exp>0);return L.length?Math.abs(Math.max(...L.map(d=>d.lv))-%d):1e9};return Object.keys(MAPS).sort((a,b)=>f(a)-f(b))[0]})()"%lv)
   for j in J:
    q=E("(()=>{const lin=lineage('%s');let q=lin[1];for(const j of lin)if(JOBS[j].tier&&JOBS[j].req<=%d)q=j;return q})()"%(j,lv))
    E("__prep('%s',%d,'%s')"%(q,lv,mp))
    pg.evaluate("g=>{window.__g=g}",G[str(lv)+j]);E("P.eq=__g;derive();P.hp=P.mhp;P.mp=P.mmp;0")
    r=json.loads(E(r"""(()=>{const D=[];const tk=n=>{for(let i=0;i<n;i++){fx=[];texts=[];drops=[];coins=[];P.god=9;P.hp=P.mhp;P.mp=P.mmp;__tick(33)}};tk(25);
     for(let z=0;z<4;z++){P.cd={};SUMS=[];mcR=null;const L=mobs.filter(m=>!m.d.boss);if(!L.length)break;const b=L[z*7%L.length];P.x=b.x-90;P.y=b.y;P.vy=0;P.dir=1;P.face=1;tk(3);
      const off=[60,130,200,-60,-130];const T=[];L.forEach((m,i)=>{m.dead=0;m.dying=0;m.hp=1e14;m.mhp=1e14;if(i<8){m.x=P.x+off[i%5]+(i>4?25:0);m.y=P.y;T.push(m)}});
      keys['mc:0']=1;macGo(0);tk(30);keys['mc:0']=0;for(const m of T)D.push((1e14-m.hp));P.cd={};mcR=null;tk(25)}
     return JSON.stringify([D,L0=mobs.find(m=>!m.d.boss)?.d.hp])})()""".replace('L0=','')))
    out.append([lv,j,mp,r[1],r[0]])
   print(lv,mp,pg.errs[:1],flush=True)
  json.dump(out,open(OUT,'w'))
