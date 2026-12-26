import sys,json;sys.path.insert(0,'/tmp')
from base import *
I=int(sys.argv[1]);src=open('/tmp/bal9.py').read();
ms=open('/tmp/mb6.py').read();JS=ms[ms.index('r"""')+4:ms.index('"""',ms.index('r"""')+4)]
st=JS[JS.index('const setup='):JS.index('const dmg=')];a=st.index("const jj=l<=10?");b=st.index(",J=JOBS[jj]",a);st=st[:a]+"const jj=jobAtLv(lin,l)"+st[b:]
st=st.replace("if(OLD)P.cri+=(P.st.dex+P.eqb.dex)*.002;","")
LV=[300,390,450,500,600,700,800,890]
J=["warrior","mage","archer","thief"]
runs=[(l,j) for l in LV for j in J][I::2]
with sync_playwright() as pw:
 b,pg=start(pw,960,600);enter(pg);pg.set_viewport_size({'width':420,'height':300});E=lambda c:pg.evaluate("c=>__e(c)",c)
 E("window.__su=(()=>{let sd=1;const R0=Math.random;"+st+"return setup})();window.__k=0;{const f=kill;kill=(m,r)=>{window.__k++;return f(m,r)}}gainExp=()=>{};collect=()=>false;PET.on=null;0")
 pg.clock.install();pg.clock.pause_at(pg.evaluate('Date.now()')+300)
 for lv,j0 in runs:
  r=E(r"""(()=>{const lv=%d;let q='%s';if(lv<10)q='beginner';else for(;;){const n=Object.keys(JOBS).filter(k=>JOBS[k].from===q&&JOBS[k].req<=lv);if(!n.length)break;q=n[0]}
   if(q==='beginner'){P.job=q;P.lv=lv;derive()}else __su(q,lv,{e:lv>=100?10:lv>=45?5:0,l:lv>=200?3:0,cls:1},3);
   const mp=Object.keys(MAPS).filter(k=>!MAPS[k].bossRoom&&!MAPS[k].safe&&k!=='trial'&&MAPS[k].spawns&&MAPS[k].spawns.some(s=>MOBS[s[0]]&&!MOBS[s[0]].boss&&MOBS[s[0]].exp>1)).map(k=>{const L=MAPS[k].spawns.map(s=>MOBS[s[0]]).filter(m=>m&&!m.boss);const a=L.reduce((x,m)=>x+m.lv,0)/L.length;return[k,Math.abs(a-lv),a]}).sort((a,b)=>a[1]-b[1])[0];
   P.hp=P.mhp;P.mp=P.mmp;enterMap(mp[0],600);P.god=999;window.__k=0;window.__s=lineage(q).flatMap(j=>JOBS[j].skills).filter(k=>SK[k].m&&!/pas|summon|mv|pbuff/.test(SK[k].t)&&P.sk[k]);window.__mt=0;return[q,mp[0],Math.round(mp[2]),mobs.length]})()"""%(lv,j0))
  STEP=r"""(()=>{P.god=999;P.hp=P.mhp;P.mp=P.mmp;for(const m of mobs)if(m.d.boss){m.dead=1;m.resp=999}
   const al=mobs.filter(m=>!m.dead&&!m.dying);if(!al.length)return;P.actT=Math.min(P.actT,.3);
   const c=__s.filter(k=>!(P.cd[k]>0)).map(k=>skUp(k)?[k,skUp(k)]:0).filter(Boolean);
   if(__mt>0){__mt-=.12;return}
   const near=(R,H)=>al.filter(m=>(m.x-P.x)*P.dir>-20&&(m.x-P.x)*P.dir<R&&Math.abs(m.y-P.y)<H).length;
   const nr=near(260,60);
   if(nr<1||nr<2&&al.length>12&&Math.random()<.3){let best=null,bs=-1;for(const m of al){const n=al.filter(o=>Math.abs(o.x-m.x)<260&&Math.abs(o.y-m.y)<30).length,d=Math.abs(m.x-P.x)/500+(Math.abs(m.y-P.y)>40?.7:0),s=Math.min(n,14)/(.8+d);if(s>bs){bs=s;best=m}}
     __mt=Math.min(3,Math.max(.1,(Math.abs(best.x-P.x)-150)/450)+(Math.abs(best.y-P.y)>40?.6:0));const sd=best.x>P.x?1:-1;P.x=Math.max(30,Math.min(M.w-30,best.x-sd*110));P.y=best.y;P.dir=sd;P.ground=true;P.vy=0;P.rope=null;return}
   if(P.actT>0)return;const L=c.sort((a,b)=>{const v=s=>s.m*(s.hits||1)*Math.min(s.n||1,Math.max(1,near(s.r||200,(s.h||80))));return v(b[1])-v(a[1])})[0];if(L)useSkill(L[0]);else useSkill('basic')})()"""
  k0=0
  for i in range(750+200):
   if i==200:k0=E("__k")
   if i%3==0:E(STEP)
   pg.clock.fast_forward(40)
  print(json.dumps([lv,r[0],r[1],r[2],r[3],E("__k")-k0],ensure_ascii=False),flush=True)
 print(pg.errs[:3])
