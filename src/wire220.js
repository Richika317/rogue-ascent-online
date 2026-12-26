/* ===== v220 兵団のワイヤー：瞬間移動ではなく、ワイヤーに引かれて空中を滑る。巻き取った勢いが残り、次のワイヤーへそのままつながる ===== */
/* v221 転職するたびに速くなる：速さの倍率 */
const SWX=()=>[1,1,1,1.12,1.28,1.46,1.64,1.82,2,2.18,2.4][JOBS[P.job].tier]||1,swCh=s=>JOBS[P.job].tier>8?1e9:Math.round(s.ch*SWX());
const trlL=[];let swSp=0; /* trlL＝2本の刃が引く光の線、swSp＝回転斬りの残り時間 */
const wireL=[]; /* wireL＝今はっているワイヤー（絵だけ） */
const swStop=()=>{if(P)P.sw=null;for(const w of wireL)if(w.e<0)w.e=w.t};
function swWire(ax,ay,T,quiet){for(const w of wireL)if(w.e<0)w.e=w.t;if(wireL.length>5)wireL.shift();wireL.push({ax,ay,t:0,T,e:-1,m:mapId});if(quiet)return;
 stage(P.x,P.y,P.dir).gl(ax,ay,26,'#ffffff',.05,.2).p({k:'spark',c:['#ffe0a0','#fff'],n:6,x:ax,y:ay,v:[60,190],l:.35,dl:.05}).p({k:'smoke',c:['#ffffff','#d8ecf4'],n:8,y:P.y-26,v:[50,170],a:P.dir>0?[2.5,3.8]:[-.7,.7],l:.55,s:.9,grow:1}).s('chain',.4,1.7).s('wind',.4,1.6,.03)}
/* 押している方向へワイヤーを撃つ */
function swGo(id,s,lv,a,b){const p=P,x0=p.x,y0=p.y,L=Math.hypot(a,b)||1,X=SWX(),T=.5/(1+(X-1)*.5),D=(s.dist+lv*1.5)*X*T/.5,g=p.ground;p.cd[id]*=T/.5;
 p.sw={id,s,T,X,t:0,a:a/L,b:b/L,V:D/T*1.19,lift:g&&b<=0?1:0,dive:b>0?1:0,hit:new Set(),n:p.mvU[id]=g?1:(p.mvU[id]||0)+1};
 p.ground=false;p.airT=.1;p.mvL=.15;p.slide=0;p.drop=b>0?.09:.12;if(s.gd)p.inv=Math.max(p.inv,.08);if(p.vy>200&&b<=0)p.vy*=.4;
 swWire(x0+a/L*(D*1.35)+(a?0:p.dir*60),Math.max(-40,b>0?Math.min(M.ground,y0+D*.9):y0-(b<0?D*1.15:215)),T);return true}
/* ワイヤーなしで、勢いのまま滑る */
function swGlide(){P.sw={id:'',s:null,T:.5,X:SWX(),t:.5,a:0,b:0,V:600,hit:new Set()};for(const w of wireL)if(w.e<0)w.e=w.t}
/* v222 刃を飛び散らせながら滑る：敵は追わない。折れた刃が、まわりへまっすぐ飛ぶ */
const bldL=[];
function bldPut(a,v,s,R){bldL.push({x:P.x,y:P.y-34,a,v,t:0,L:R/v,s,m:mapId,rot:Math.random()*6});if(bldL.length>90)bldL.shift()}
function swBurst(id,s,lv,a,b){const p=P;swGo(id,s,lv,a,b);const q=p.sw;q.sc=1;q.sT=0;q.sN=0;q.co=.75;q.n=2;swSp=q.T+.25;
 stage(p.x,p.y,p.dir).cir(p.x,p.y-34,70,s.ic,6,.4).p({k:'spark',c:['#ffe08a','#ffffff'],n:14,x:p.x,y:p.y-34,v:[180,520],l:.4}).quake(.18).s('blade',.7,1.3).s('slash2',.6,1.2,.05);return true}
/* 飛び散る刃：1回に8枚。届く広さは技の範囲と同じ */
function swScat(q,dt){const p=P,s=q.s;q.sT-=dt;if(q.sT>0||q.sN>=5)return;q.sT=(q.T+.12)/5;const w=q.sN++,R=s.r*.5;for(let i=0;i<8;i++)bldPut(i*.785+w*.3,1150+(i%3)*160,.44+(i%2)*.12,R*(.8+(i%3)*.12));
 const ts=boxMobs(p.x-R,p.x+R,p.y-34-s.h*.5,p.y-34+s.h*.5,99).filter(m=>!q.hit.has(m)).slice(0,Math.max(0,s.n-q.hit.size));for(const m of ts){q.hit.add(m);const d=Math.hypot(m.x-p.x,m.y-m.d.h*.5-p.y+34);for(let i=0;i<2;i++)setTimeout(()=>{if(alive(m))damage(m,s,s.m*(s.hits||1)*.5,i)},d/1.25+i*70)}
 sfx('blade',.45,1.25+w*.07)}
/* ボス用の技：ねらった敵へワイヤーで飛びこみ、斬りぬけた勢いで通りすぎる。続けて使うと、折り返して何度も斬る */
const HEIB=/^hei([5-9]|10)a$/;
function swHome(id){const p=P,s=SK[id];if(p.rope||p.pull||p.slam||p.hp<=0)return;const c=tg().filter(m=>alive(m)&&Math.abs(m.x-p.x)<=s.r&&Math.abs(m.y-p.y)<=s.h);if(!c.length)return;
 const t=c.sort((a,b)=>(b.d.boss?1:0)-(a.d.boss?1:0)||Math.abs(a.x-p.x)-Math.abs(b.x-p.x))[0],X=SWX(),T=.36/Math.sqrt(X),dx=t.x-p.x,d=Math.abs(dx)>8?Math.sign(dx):p.dir,ty=Math.min(t.y-6,t.y-t.d.h*(.25+Math.random()*.4)+34),gx=Math.max(30,Math.min(M.w-30,t.x+d*(t.d.w*.5+120+X*30)));
 p.dir=d;p.sw={id,s,T,X,t:0,a:d,b:0,V:Math.abs(gx-p.x)/T,hm:1,vy:(ty-p.y)/(T*.55),up:Math.random()<.6?-420:-120,hit:new Set(),n:2,co:.28};p.ground=false;p.drop=.2;p.airT=.1;p.mvL=.15;swSp=T+.16;
 swWire(t.x+d*150,Math.min(p.y,ty)-190-Math.random()*70,T,1);sfx('chain',.3,1.8);for(let i=0;i<4;i++)setTimeout(()=>bldPut((d<0?3.14:0)+(i-1.5)*.55,1000+i*120,.4,230),T*550)}
function bldTick(dt){for(let i=bldL.length;i--;){const b=bldL[i];b.t+=dt;if(b.t>=b.L||b.m!==mapId){bldL.splice(i,1);continue}b.x+=Math.cos(b.a)*b.v*dt;b.y+=Math.sin(b.a)*b.v*dt}}
/* 硬質剣の刃（四角く折れる板の刃） */
function bldDraw(){if(!bldL.length||!(OPT.fxMe>0))return;cx.save();for(const b of bldL){const k=b.t/b.L,g=b.s*(1+(1-k)*.3);cx.save();cx.globalAlpha=(k>.65?(1-k)/.35:1)*Math.min(1,OPT.fxMe*1.2);cx.translate(b.x,b.y);cx.rotate(b.a);cx.lineCap='round';for(const[w,c]of[[10*g,'#6acfff'],[4*g,'#ffffff']]){cx.strokeStyle=c;cx.lineWidth=w;cx.beginPath();cx.moveTo(-70*g*Math.min(1,b.t*14),0);cx.lineTo(0,0);cx.stroke()}cx.rotate(k*5+b.rot*.1);cx.scale(g,g);cx.lineJoin='round';cx.fillStyle='#dfeaf4';cx.strokeStyle='#22303c';cx.lineWidth=5;cx.beginPath();cx.moveTo(-22,-7);cx.lineTo(16,-7);cx.lineTo(27,7);cx.lineTo(-22,7);cx.closePath();cx.stroke();cx.fill();cx.fillStyle='#9ab4c8';cx.fillRect(-21,1,44,5);cx.strokeStyle='#5a7488';cx.lineWidth=1.6;cx.beginPath();for(const x of[-10,2,14]){cx.moveTo(x,-7);cx.lineTo(x+7,7)}cx.stroke();cx.restore()}cx.restore()}
function swTick(dt){const p=P;
 for(let i=wireL.length;i--;){const w=wireL[i];w.t+=dt;if(w.e<0&&w.t>=w.T)w.e=w.t;if(w.m!==mapId||w.e>=0&&w.t-w.e>.2)wireL.splice(i,1)}
 bldTick(dt); swSp=Math.max(0,swSp-dt);{const n=performance.now();while(trlL.length&&(n-trlL[0][2]>170||n<trlL[0][2]||trlL[0][3]!==mapId))trlL.shift()}const q=p.sw;if(!q){p.swA=(p.swA||0)*Math.max(0,1-dt*14);return false}
 if(p.rope||p.pull||p.slam||p.flyT>0||p.hp<=0){swStop();return false}
 if(p.ground&&q.t>.06){p.slide=p.vx*.9;swStop();return false}
 if(pressed.jump&&q.t<q.T){q.t=q.T;for(const w of wireL)if(w.e<0)w.e=w.t}
 q.t+=dt;if(Math.hypot(p.vx,p.vy)>420)swTrl();const dn=keys.down&&!keys.up,h=(keys.right?1:0)-(keys.left?1:0);p.airT=.1;p.mvL=Math.max(p.mvL,.05);
 if(q.hm&&q.t<q.T){const u=q.t/q.T;p.vx=q.a*q.V;p.vy=(u<.55?q.vy:q.up)-GRAV*dt;p.drop=Math.max(p.drop,.03);if(p.y>=M.ground-2&&p.vy>0)p.vy=-GRAV*dt;p.airT=.1}else if(q.sc)swScat(q,dt);if(q.hm&&q.t<q.T);else if(q.t<q.T){const u=q.t/q.T;p.vx+=(q.a*q.V-p.vx)*Math.min(1,dt*13*q.X);if(q.t>.12*q.T/.5&&(q.a&&(keys.left||keys.right)&&!(q.a>0?keys.right:keys.left)))q.t=q.T;
  const vy=q.b<0?q.b*q.V*.95*(1-u*.35):q.b>0?q.b*q.V:q.lift?-430*(1-u*.95):340*Math.cos(u*3.14)-88;
  p.vy+=(vy-p.vy)*Math.min(1,dt*(q.b?16:12)*q.X);p.vy-=GRAV*dt;if(!q.dive)p.drop=Math.max(p.drop,.03);
  if(p.y<70){p.y=70;p.vy=Math.max(0,p.vy)}
  const s=q.s;if(!q.sc&&q.hit.size<s.n){const ts=boxMobs(p.x-48-Math.max(0,p.vx*dt),p.x+48-Math.min(0,p.vx*dt),p.y-s.h,p.y+10,99).filter(m=>!q.hit.has(m)).slice(0,s.n-q.hit.size);if(ts.length){if(!q.hit.size&&!s.norf)p.mvU[q.id]=Math.max(0,p.mvU[q.id]-(q.n>1?2:1));swSp=Math.max(swSp,.3);for(const m of ts)q.hit.add(m);if(bldL.length<60)for(let i=0;i<3;i++)bldPut((q.a<0?3.14:0)+(i-1)*.7+Math.random()*.5-.25,900+i*140,.3,150);comboHit(ts,s,0)}}
  if(Math.random()<dt*46)stage(p.x-p.dir*12,p.y-24,p.dir).p({k:'smoke',c:['#ffffff','#e4f2f8'],n:1,v:[10,50],a:p.vx>0?[2.7,3.6]:[-.45,.45],l:.5,s:.75,grow:1})
 }else{if(q.hm){q.hm=0;p.vx=q.a*Math.min(q.V*.6,900+q.X*260)} /* 巻き取ったあと：重さが軽くなり、勢いのまま滑る */
  if(!dn){p.vy-=GRAV*dt*.55;p.vy=Math.min(p.vy,430)}
  const v=Math.abs(p.vx);if(h&&h*p.vx<0)p.vx+=h*4200*dt;else if(h)p.vx=h*Math.max(270,v*(1-dt*(v>850?2.4:.9)));else p.vx*=1-Math.min(1,dt*(q.co>0?1.1:3.2));if(q.co>0)q.co-=dt}
 p.swA=(p.swA||0)+((p.vx*.00125+(p.vx>0?1:-1)*p.vy*.0004)-(p.swA||0))*Math.min(1,dt*13);return false}
const swTrl=()=>{trlL.push([P.x,P.y-32,performance.now(),mapId]);if(trlL.length>40)trlL.shift()};
/* 体を進む方へたおす。斬る時は、体ごと回る */
function swTilt(o,me,fn){let a=0;if(me)a=P.swA||0;else if(o.pose==='jump'&&lineage(o.job).includes('hei2')){a=o.swA=(o.swA||0)+(((o.tx-o.x)*.011)-(o.swA||0))*.2}else if(o.swA)o.swA=0;
 a=Math.max(-1.15,Math.min(1.15,a));if(me&&swSp>0&&(P.sw))a+=(P.vx<0?-1:1)*(performance.now()%200)/200*6.283;if(Math.abs(a)<.03||o.pose==='climb'||o.pose==='sit'||(o.pose==='stand'||o.pose==='walk'))return fn();cx.save();cx.translate(o.x,o.y-34);cx.rotate(a);cx.translate(-o.x,-o.y+34);fn();cx.restore()}
/* 腰の2か所から出る鋼線。もどる時は、たるみながら巻きもどる */
function swDraw(){bldDraw();
 if(trlL.length>2){const n=performance.now();if(P.sw){const z=trlL[trlL.length-1];if(z[0]!==P.x)trlL.push([P.x,P.y-32,n,mapId])}const N=trlL.length;cx.save();cx.lineCap='round';for(const[o,c,w]of[[-11,'#7ad8ff',9],[11,'#7ad8ff',9],[-11,'#ffffff',3.6],[11,'#ffffff',3.6]]){cx.strokeStyle=c;for(let i=1;i<N;i++){const A=trlL[i-1],B=trlL[i],k=Math.max(0,1-(n-B[2])/170)*i/N;if(Math.hypot(B[0]-A[0],B[1]-A[1])>260)continue;cx.globalAlpha=k*.85;cx.lineWidth=w*k+.6;cx.beginPath();cx.moveTo(A[0],A[1]+o);cx.lineTo(B[0],B[1]+o);cx.stroke()}}cx.restore()}
 if(swSp>0&&(P.sw)){const d=P.vx<0?-1:1,a0=(performance.now()%200)/200*6.283*d,R=54+JOBS[P.job].tier*2.4;cx.save();cx.translate(P.x,P.y-34);cx.globalAlpha=Math.min(1,swSp*7);for(const h of[0,3.1416])for(const[rr,w,c]of[[R,17,'#5ac8ff'],[R-2,9,'#c8f2ff'],[R-3,3.6,'#ffffff']])for(let j=0;j<9;j++){cx.strokeStyle=c;cx.lineWidth=w*(1-j/9)+.4;cx.beginPath();cx.ellipse(0,0,rr,rr*.8,0,a0+h-d*j*.2,a0+h-d*(j+1.15)*.2,d>0);cx.stroke()}cx.restore()}
 if(!wireL.length)return;const X=P.x,Y=P.y-28;cx.save();cx.lineCap='round';for(const w of wireL){const f=w.e>=0?Math.min(1,(w.t-w.e)/.2):0,u=eo(w.t/.09)*(1-f*f);for(const[ox,oy,hx]of[[0,0,7],[-P.dir*50,-30,-7]]){const x0=X+hx,gx=x0+(w.ax+ox-x0)*u,gy=Y+(w.ay+oy-Y)*u,mx=(x0+gx)/2,my=(Y+gy)/2+f*70;cx.globalAlpha=1-f*.75;for(const[W,c]of[[4.2,'#22303c'],[1.8,'#e8f4ff']]){cx.strokeStyle=c;cx.lineWidth=W;cx.beginPath();cx.moveTo(x0,Y);cx.quadraticCurveTo(mx,my,gx,gy);cx.stroke()}
  cx.save();cx.translate(gx,gy);cx.rotate(Math.atan2(gy-my,gx-mx));for(const[W,c]of[[5,'#22303c'],[2.2,'#cfdce8']]){cx.strokeStyle=c;cx.lineWidth=W;cx.beginPath();cx.moveTo(-5,-8);cx.lineTo(8,0);cx.lineTo(-5,8);cx.stroke()}cx.restore()}}
 cx.restore()}
