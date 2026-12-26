import sys,json;sys.path.insert(0,'/tmp')
from base import *
k=open('/tmp/kpm.py').read();exec(k[k.index("ms=open"):k.index("LV=[")])
CTL=r"""
window.__su=(()=>{let sd=1;const R0=Math.random;@@return setup})();window.__k=0;{const f=kill;kill=(m,r)=>{window.__k++;return f(m,r)}}
gainExp=()=>{};PET.on=null;PET.s.active=null;
window.__prep=(j,lv,mp)=>{let q=j;__su(q,lv,{e:10,l:3,cls:1},3);derive();P.hp=P.mhp;P.mp=P.mmp;SUMS=[];P.cd={};enterMap(mp,900);const H=macPick('h');P.mac=macClean([H]);
 const mv=lineage(q).flatMap(j=>JOBS[j].skills).filter(k=>P.sk[k]>0&&(SK[k].t==='mv'||SK[k].t==='tele')),D=k=>skUp(k)||SK[k];
 const v=k=>{const s=D(k);return s.t==='tele'?230/.25:(s.dist||s.r*.6)/Math.max(.1,s.cd)};
 window.__mvs=mv.filter(k=>SK[k].t==='tele'||/^(flash|rush|warp|blink|far|multi|leap)$/.test(SK[k].mv)).sort((a,b)=>v(b)-v(a)).slice(0,2);
 window.__fly=mv.filter(k=>SK[k].mv==='fly').pop();window.__T=null;window.__tt=0;window.__dist=0;window.__lx=P.x;window.__ly=P.y;return H.length+'|'+__mvs.map(k=>SK[k].name)+(__mvs.length<1||SK[__mvs[0]].mv==='leap'?'+'+(SK[__fly]||{}).name:'')};
window.__step=()=>{P.god=9;P.hp=P.mhp;P.mp=P.mmp;for(const m of mobs)if(m.d.boss){m.dead=1;m.resp=999}
 keys['mc:0']=1;if(!mcR)macGo(0);__dist+=Math.hypot(P.x-__lx,P.y-__ly);__lx=P.x;__ly=P.y;
 const a=mobs.filter(m=>!m.dead&&!m.dying);keys.left=keys.right=keys.up=keys.down=0;if(!a.length)return;
 const near=a.filter(m=>Math.abs(m.x-P.x)<260&&Math.abs(m.y-P.y)<90).length;
 if((__tt-=.033)<=0||!__T||__T.dead||__T.dying){let bs=-1;__tt=.4;for(const m of a){const n=a.filter(o=>Math.abs(o.x-m.x)<300&&Math.abs(o.y-m.y)<160).length,d=Math.abs(m.x-P.x)/800+Math.abs(m.y-P.y)/500,s=Math.min(n,20)/(.4+d);if(s>bs){bs=s;__T=m}}}
 const dx=__T.x-P.x,dy=__T.y-P.y;const dir=dx>0?1:-1;if(Math.abs(dx)>40)keys[dir>0?'right':'left']=1;
 if(near>=3&&Math.abs(dx)<260)return;
 if(P.pull)return;
 const plat=M.plats.some(q=>P.x>=q.x&&P.x<=q.x+q.w&&P.y-q.y>16&&P.y-q.y<=620);
 if(dy<-90&&Math.abs(dx)<420&&plat&&P.sk.tsukikusari!==0&&!(P.cd.tsukikusari>0)&&SK.tsukikusari){P.sk.tsukikusari=1;useSkill('tsukikusari');return}
 if(dy>90&&P.ground&&onSurf(P.x,P.y)!=='g'&&Math.abs(dx)<500){keys.down=1;pressed.jump=1;return}
 let did=0;if(Math.abs(dx)>130)for(const k of __mvs)if(!(P.cd[k]>0)){useSkill(k);did=1;break}
 if((!__mvs.length||SK[__mvs[0]].mv==='leap')&&Math.abs(dx)>200){if(__fly&&!(P.cd[__fly]>0)&&!(P.flyT>0))useSkill(__fly);else if(!(P.flyT>0)&&!did&&!isMageLine(P.job)){pressed['sk:airstep']=1;useSkill('airstep')}}
 if(P.flyT>0){if(dy<-60)keys.up=1;else if(dy>60)keys.down=1}};0"""
CLK=r"""(()=>{let now=performance.now(),d0=Date.now()-now,id=1e6;const T=new Map(),A=new Map();
window.requestAnimationFrame=f=>{A.set(++id,f);return id};window.cancelAnimationFrame=i=>A.delete(i);
window.setTimeout=(f,ms=0,...a)=>{T.set(++id,{f,a,t:now+Math.max(0,+ms||0)});return id};window.setInterval=(f,ms=0,...a)=>{T.set(++id,{f,a,t:now+ms,e:Math.max(10,ms)});return id};window.clearTimeout=window.clearInterval=i=>T.delete(i);
performance.now=()=>now;Date.now=()=>now+d0;
window.__tick=ms=>{const e=now+ms;for(;;){let b=null,bi=0;for(const[i,t]of T)if(t.t<=e&&(!b||t.t<b.t)){b=t;bi=i}if(!b)break;now=Math.max(now,b.t);if(b.e)b.t=now+b.e;else T.delete(bi);if(typeof b.f==='function')b.f(...b.a)}now=e;const L=[...A.values()];A.clear();for(const f of L)f(now)}})();0"""
def init(E):E(CTL.replace('@@',st))
if __name__=='__main__':
 I=int(sys.argv[1]);MP=sys.argv[2].split(',');S=int(sys.argv[3])
 with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);pg.set_viewport_size({'width':420,'height':300});E=lambda c:pg.evaluate("c=>__e(c)",c)
  init(E);E("window.__nd=1;OPT.fxMe=0;OPT.dmg=0;0")
  J=E("Object.keys(JOBS).filter(j=>JOBS[j].tier===10)")[I::2]
  if len(sys.argv)>4:J=J[:int(sys.argv[4])]
  pg.evaluate(CLK);pg.wait_for_timeout(300)
  for j in J:
   for mp in MP:
    info=E("__prep('%s',1000,'%s')"%(j,mp))
    run=lambda n:E("for(let i=0;i<%d;i++){fx=[];texts=[];coins=[];drops=[];__step();__tick(33)}0"%n)
    run(120);k0=E("window.__dist=0;__k")
    for q in range(S):run(30)
    print(json.dumps([j,E("JOBS['%s'].name"%j),mp,round((E("__k")-k0)*60/(S*.99)),round(E("__dist")/S),E("mapId+' '+mobs.filter(m=>!m.d.boss).length"),info],ensure_ascii=False),flush=True)
  print(pg.errs[:3])
