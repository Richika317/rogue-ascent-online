/* ===== v219 契約獣：1体ずつ、呼んだ人を中心に飛び回って攻撃する。強い獣ほど遠くまで飛ぶ ===== */
const BRK={sm_fawn:0,sm_wolf:1,sm_bird:2,sm_dragon:3,sm_raijuu:4,sm_pegasus:5,sm_seiryudragon:6,sm_griffonbird:7,sm_leo:8,sm_paperdragon:9},bR=s=>190+BRK[s.sk.beast]*52;
/* 攻撃に行く相手：呼んだ人から届く敵のうち、ほかの獣がねらっていない所を先に */
function bPick(s,w){const R=bR(s)+70,n=performance.now(),L=(s.o?mobs:tg()).filter(m=>alive(m)&&Math.abs(m.x-w.x)<R&&Math.abs(m.y-m.d.h*.5-(w.y-40))<Math.max(260,R*.62));let b=null,v=1e9;for(const m of L){const age=n-(m._bt||-1e9),q=Math.abs(m.x-s.x)*.5+Math.abs(m.y-s.y)*.5+(age>=0&&age<500?700:0)-Math.abs(m.x-w.x)*BRK[s.sk.beast]*.16+Math.random()*160;if(q<v){v=q;b=m}}if(b)b._bt=n;return b}
function beastFly(s,w,dt){const R=bR(s),k=BRK[s.sk.beast],x0=s.x,y0=s.y;
 if(Math.abs(s.x-w.x)>R+950||Math.abs(s.y-w.y)>900){s.x=w.x-w.dir*50;s.y=w.y-60;s.go=null;s.vx=s.vy=0}
 let hit=null;
 if(s.go){const g=s.go;g.t+=dt;const u=Math.min(1,g.t/g.d),e=u*u*(3-2*u);if(alive(g.m)){g.x1=g.m.x-g.s*Math.min(46,g.m.d.w*.4);g.y1=g.m.y-Math.min(30,g.m.d.h*.3)}
  s.x=(1-e)*(1-e)*g.x0+2*(1-e)*e*g.cx+e*e*g.x1;s.y=(1-e)*(1-e)*g.y0+2*(1-e)*e*g.cy+e*e*g.y1;
  if(u>=1){hit=g.m;s.go=null;const V=430+k*42;s.vx=g.s*V;s.vy=-V*(.35+Math.random()*.4);s.wt=0}}
 else{s.wt=(s.wt||0)-dt;if(s.wt<=0){s.an=(s.an??s.n*2.4)+(s.n%2?-1:1)*(1.1+Math.random()*1.5);const r=R*Math.min(1,.34+k*.045+Math.random()*(.5-k*.012));s.wx=Math.cos(s.an)*r;s.wy=-44-(Math.sin(s.an)*.5+.5)*r*.62;s.wt=.55+Math.random()*.6}
  const mw=M.w||4000,tx=Math.max(30,Math.min(mw-30,w.x+s.wx)),ty=Math.max(60,w.y+s.wy),dx=tx-s.x,dy=ty-s.y,q=Math.hypot(dx,dy)||1,V=Math.min(340+k*78,q*3.8+60);s.vx=(s.vx||0)+(dx/q*V-(s.vx||0))*Math.min(1,dt*4.6);s.vy=(s.vy||0)+(dy/q*V-(s.vy||0))*Math.min(1,dt*4.6);s.x+=s.vx*dt;s.y+=s.vy*dt}
 const mx=s.x-x0,my=s.y-y0;s.sp=Math.hypot(mx,my)/Math.max(dt,.001);if(Math.abs(mx)>.5)s.dir=mx>0?1:-1;s.tl=(s.tl||0)+((s.sp>60?Math.max(-.55,Math.min(.55,Math.atan2(my,Math.abs(mx)+1)*.7)):0)-(s.tl||0))*Math.min(1,dt*9);
 (s.tr=s.tr||[]).push([s.x,s.y]);if(s.tr.length>9)s.tr.shift();return hit}
/* 飛んだあとの光の筋 */
function beastTrail(s){const T=s.tr;if(!T||T.length<3||!(s.sp>150))return;const c=s.sk.ic,k=BRK[s.sk.beast],h=(MOBS[s.sk.beast]?.h||80)*.42;cx.save();cx.lineCap='round';cx.globalAlpha=Math.min(.6,s.sp/1100)*(s.o?.6:1);for(let i=1;i<T.length;i++){const u=i/T.length;for(const[w,q]of[[(6+k*1.5)*u,c],[(2+k*.5)*u,'#ffffff']]){cx.strokeStyle=q;cx.lineWidth=w;cx.beginPath();cx.moveTo(T[i-1][0],T[i-1][1]-h);cx.lineTo(T[i][0],T[i][1]-h);cx.stroke()}}cx.restore()}
