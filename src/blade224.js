/* ===== v224 飛剣士：体のまわりの剣と、剣を投げてそこへ飛ぶ移動 =====
   剣の数＝2次3本 … 10次30本。敵が近くにいる間、それぞれが敵をつらぬいて帰ってくるのを、ずっとくり返す */
const TSN=[0,0,3,5,8,11,15,19,23,27,30],TSB=[],TSK={id:'tsublade',name:'飛剣',ic:'#a8d0ff',t:'melee',r:60,h:60,n:1,kb:20};
const tsKind=i=>{for(let t=2;t<11;t++)if(i<TSN[t])return t;return 10},tsUi=o=>lineage(o.job)[2]==='tsu2'?TSN[JOBS[o.job].tier]:0;
let tsV=0,tsVt=0,tsH=0,tsQ=0;
/* 1秒あたりの威力の目安：覚えている技でいちばん強いもの */
function tsPow(){const n=performance.now();if(tsV&&n>=tsVt&&n-tsVt<900)return tsV;tsVt=n;const p=P;let v=0;const f=(s,l)=>{if(s&&s.m)v=Math.max(v,s.m*(s.hits||1)*(s.mh||1)*(1+(s.gr||.06)*(l-1))/s.cd)};f(JOBS[p.job].basic,1);for(const j of lineage(p.job).slice(1))for(const k of JOBS[j].skills){const s=SK[k],l=p.sk[k]||0;if(l&&!s.ult&&/^(melee|zone)$/.test(s.t))f(s,l)}return tsV=v||.1}
/* 剣の輪の中の場所：10本ずつ3つの輪。奥の剣は体のうしろを通る */
function tsPos(o,i,n,T){const r=i%3,m=Math.ceil((n-r)/3)||1,j=(i-r)/3,a=j*6.2832/m+T*(r===1?-1.15:1.35-r*.2)+r*.9,R=38+r*(12+n*.62)+n*.55;return[o.x+Math.cos(a)*R,o.y-42+Math.sin(a)*R*.36-r*7,Math.sin(a),Math.cos(a)]}
/* v225 剣は1本ずつ別々に動く：敵をまっすぐつらぬいて通りぬけ、弧を描いて帰り、すぐまた飛ぶ。範囲に敵がいる間、ずっとくり返す */
function tsAim(b,i,c,q){/* ほかの剣があまり向かっていない敵をえらぶ */const N=new Map();for(const o of TSB)if(o.s===1&&o.m)N.set(o.m,(N.get(o.m)||0)+1);const bs=c.filter(m=>m.d.boss);let best=null,v=1e9;for(const m of bs.length?bs:c){const z=(N.get(m)||0)*190+Math.abs(m.x-q[0])*.28+Math.abs(m.y-q[1])*.34+Math.random()*190;if(z<v){v=z;best=m}}const m=best;
 Object.assign(b,{s:1,t:0,x:q[0],y:q[1],px:q[0],py:q[1],x0:q[0],y0:q[1],m,oy:.2+Math.random()*.55,ov:95+Math.random()*75,h:new Set()});tsEnd(b);b.d=.05+Math.hypot(b.x1-b.x0,b.y1-b.y0)/(2700+JOBS[P.job].tier*90+Math.random()*600)}
function tsEnd(b){const m=b.m,tx=m.x,ty=m.y-m.d.h*b.oy,L=Math.hypot(tx-b.x0,ty-b.y0)||1,e=b.ov+m.d.w*.3;b.x1=tx+(tx-b.x0)/L*e;b.y1=Math.min(M.ground-8,ty+(ty-b.y0)/L*e*.6);b.hu=L/(L+e)}
function tsTick(dt){const p=P,n=p&&p.hp>0?tsUi(p):0;if(!n){TSB.length=0;return}while(TSB.length<n)TSB.push({s:0,t:0,c:Math.random()*.35,l:0});TSB.length=n;
 const N=performance.now(),T=N/1000,t=JOBS[p.job].tier,R=520+t*52,UP=360+t*26,DN=180+t*20;let c=null;const V=M.safe?0:.43*tsPow()/n;
 const hit=(b,m)=>{if(b.h.has(m)||b.h.size>2||!alive(m))return;const cy=b.h.size?b.cy:b.cy=b.l&&N>b.l?Math.max(.2,Math.min(1.1,(N-b.l)/1000)):.45;if(!b.h.size)b.l=N;b.h.add(m);damage(m,TSK,V*cy,(tsH=(tsH+1)%8))};
 for(let i=0;i<n;i++){const b=TSB[i];
  if(!b.s){if(!V||(b.c-=dt)>0)continue;c=c||tg().filter(m=>alive(m)&&Math.abs(m.x-p.x)<R+m.d.w*.5&&m.y>p.y-UP&&m.y-m.d.h<p.y+DN);if(!c.length){b.c=.08+Math.random()*.1;continue}tsAim(b,i,c,tsPos(p,i,n,T));if(T-tsQ>.16||T<tsQ){tsQ=T;sfx('blade',.12,1.5+Math.random()*.25)}continue}
  b.t+=dt;b.px=b.x;b.py=b.y;const u=Math.min(1,b.t/b.d);
  if(b.s===1){if(alive(b.m)&&!b.h.size)tsEnd(b);const e=u*(.55+.45*u);b.x=b.x0+(b.x1-b.x0)*e;b.y=b.y0+(b.y1-b.y0)*e;if(e>=b.hu)hit(b,b.m);
   if(c||(c=tg().filter(m=>alive(m)&&Math.abs(m.x-p.x)<R+m.d.w*.5&&m.y>p.y-UP&&m.y-m.d.h<p.y+DN)))for(const m of c)if(m!==b.m&&b.h.size<3&&Math.abs(m.x-b.x)<m.d.w*.5+Math.abs(b.x-b.px)*.5&&b.y>m.y-m.d.h&&b.y<m.y)hit(b,m);
   if(u>=1){hit(b,b.m);const q=tsPos(p,i,n,T),D=Math.hypot(q[0]-b.x,q[1]-b.y);b.s=2;b.t=0;b.x0=b.x;b.y0=b.y;b.d=.1+D/(3300+t*110);const k=(i%2?1:-1)*(85+D*.34);b.cx=b.x+(b.x-b.px)/(dt||.016)*.07;b.cy2=b.y-Math.abs(k)*(i%3?1:-.35)}}
  else{const q=tsPos(p,i,n,T),e=u*u*(3-2*u)*.6+u*.4,a=(1-e)*(1-e),k=2*e*(1-e),z=e*e;b.x=a*b.x0+k*b.cx+z*q[0];b.y=Math.min(M.ground-6,a*b.y0+k*b.cy2+z*q[1]);if(u>=1){b.s=0;b.c=Math.random()*.05}}
  if(Math.abs(b.x-b.px)+Math.abs(b.y-b.py)>.5)b.a=Math.atan2(b.y-b.py,b.x-b.px)}}
/* 剣の小さな絵（2ドット単位） */
const TSI={};function tsImg(t){if(TSI[t])return TSI[t];const n=76,c=document.createElement('canvas');c.width=c.height=n/2;const x=c.getContext('2d',{willReadFrequently:true}),a=PXF.act;PXF.act=0;PXF.sp=1;try{swapCtx(x,()=>{x.translate(n/4,n/4);x.scale(.27,.27);x.lineJoin='round';MO['xt'+t](0)})}catch(e){}PXF.act=a;PXF.sp=0;const im=x.getImageData(0,0,n/2,n/2),q=im.data;for(let i=0;i<q.length;i+=4){if(q[i+3]<105)q[i+3]=0;else{q[i+3]=255;for(let j=0;j<3;j++)q[i+j]=Math.min(255,Math.round(q[i+j]/32)*32)}}x.setTransform(1,0,0,1,0,0);x.putImageData(im,0,0);return TSI[t]=c}
const TSC=[,,'#8ac8ff','#ff8a9a','#ffd86a','#8ae8ff','#8ae8a8','#c08aff','#ff9a4a','#dce6ff','#ffb8f0'];
function tsPut(t,x,y,r,s,al){const g=tsImg(t);cx.save();cx.globalAlpha=al;cx.translate(Math.round(x),Math.round(y));if(r)cx.rotate(Math.round(r*12)/12);cx.imageSmoothingEnabled=false;const z=g.width*2*s;cx.drawImage(g,-z/2,-z/2,z,z);cx.restore()}
/* fr＝手前の半分 */
function tsDraw(o,me,fr){const n=tsUi(o);if(!n||o.hp<=0||o.pose==='climb'||o.pose==='sit')return;const T=performance.now()/1000,A=me?1:Math.min(1,OPT.fxOther+.3);for(let i=0;i<n;i++){const b=me&&TSB[i];if(b&&b.s)continue;const q=tsPos(o,i,n,T),f=q[2]>0;if(f!==!!fr)continue;tsPut(tsKind(i),q[0],q[1]+Math.sin(T*2.6+i)*2,q[3]*.32,.78+q[2]*.1,(f?1:.82)*A)}
 if(!me||!fr)return;for(let i=0;i<n;i++){const b=TSB[i];if(!b||!b.s)continue;if(b.a===undefined)continue;const c=TSC[tsKind(i)],L=b.s===1?96:54,x=Math.cos(b.a),y=Math.sin(b.a);if(OPT.fxMe>0){cx.save();cx.lineCap='round';for(const[w,q,a]of[[7,c,.55],[2.6,'#ffffff',.9]]){cx.globalAlpha=a*(b.s===1?1:.5);cx.strokeStyle=q;cx.lineWidth=w;cx.beginPath();cx.moveTo(b.x-x*L,b.y-y*L);cx.lineTo(b.x,b.y);cx.stroke()}cx.restore()}tsPut(tsKind(i),b.x,b.y,b.a+1.571,.86,1)}
 const w=P.tp;if(w){const u=Math.min(1,w.t/w.d),x=w.x0+(w.x1-w.x0)*u,y=w.y0-34+(w.y1-w.y0)*u,c=TSC[w.k],a=Math.atan2(w.y1-w.y0,w.x1-w.x0);cx.save();cx.lineCap='round';for(const[W,q]of[[12,c],[4,'#ffffff']]){cx.strokeStyle=q;cx.lineWidth=W;cx.globalAlpha=.8;cx.beginPath();cx.moveTo(w.x0+(x-w.x0)*.35,w.y0-34+(y-w.y0+34)*.35);cx.lineTo(x,y);cx.stroke()}cx.restore();tsPut(w.k,x,y,a+1.571+w.t*0,1.5,1)}}
/* 剣を投げて、剣の所へ一瞬で飛ぶ */
const TSW={tsu2f:1,tsu3g:1,tsu4d:1,tsu5d:1};
function tsThrow(id,s,lv,a,b,u){const p=P,x0=p.x,y0=p.y,L=Math.hypot(a,b)||1,D=s.dist+lv*1.5;let x=Math.max(20,Math.min(M.w-20,x0+a/L*D)),y=y0+b/L*D*.85,tm=null;
 if(s.tg){const c=tg().filter(m=>alive(m)&&m!==p.lastB&&Math.abs(m.x-x0)<=s.r&&Math.abs(m.y-y0)<=s.h&&(!a||(m.x-x0)*a>10)&&(!b||(m.y-y0)*b>20)&&(b||Math.abs(m.y-y0)<150)).sort((m,n)=>Math.hypot(m.x-x0,m.y-y0)-Math.hypot(n.x-x0,n.y-y0));tm=c.find(m=>m.d.boss)||(a||b?c[c.length-1]:c[0])||null;if(tm){const d=tm.x>=x0?1:-1;x=Math.max(20,Math.min(M.w-20,tm.x-d*(tm.d.w*.5+16)));y=Math.min(M.ground,tm.y-(tm.d.boss?Math.min(120,tm.d.h*.4):30))}p.lastB=tm}
 if(!tm){if(b>0){let ly=null;for(const q of M.plats)if(x>=q.x&&x<=q.x+q.w&&q.y>y0+4&&q.y<=y&&(ly===null||q.y<ly))ly=q.y;y=Math.min(ly??y,M.ground)}else if(b<0)y=Math.max(70,y)}
 p.tp={id,s,t:0,d:.075+Math.hypot(x-x0,y-y0)/5200,x0,y0,x1:x,y1:y,k:JOBS[p.job].tier,u,b,tm,m:mapId};p.mvL=.2;p.hang=0;sfx('blade',.55,1.35);sfx('wind',.3,1.8);return true}
function tsWarp(dt){const p=P,w=p.tp;if(w){if(w.m!==mapId||p.hp<=0){p.tp=null;return}w.t+=dt;if(w.t<w.d)return;p.tp=null;const s=w.s,x0=p.x,y0=p.y,x=w.x1,y=w.y1,d=x>=x0?1:-1;p.x=x;p.y=y;settle(p);if(!p.ground){p.vy=-70;p.hang=w.tm?.42:.24;p.dj=0}if(s.gd)p.inv=Math.max(p.inv,.3);
  const ts=boxMobs(Math.min(x0,x)-44,Math.max(x0,x)+44,Math.min(y0,y)-s.h,Math.max(y0,y)+10,s.n);if(w.tm&&alive(w.tm)&&!ts.includes(w.tm))ts.unshift(w.tm);p.mvU[w.id]=p.ground?0:ts.length?Math.max(0,w.u-1):w.u+1;comboHit(ts,s,0);const c=TSC[w.k],C=stage(x0,y0,d);
  C.ln(x0,y0-36,x,y-36,c,18,0,.24).ln(x0,y0-36,x,y-36,'#ffffff',6,0,.2);for(const[X,Y,D]of[[x0,y0,0],[x,y,.02]])C.p({k:'shard',c:[c,'#ffffff','#a8c8ff'],n:15,x:X,y:Y-40,w:26,hh:50,v:[60,300],l:.55,dl:D});C.p({k:'shard',c:[c,'#ffffff'],n:10,x:(x0+x)/2,y:(y0+y)/2-36,w:Math.abs(x-x0)*.8,hh:Math.abs(y-y0)*.8,v:[10,90],l:.6}).s('glass',.4,1.6).s('tele',.4,1.5).s('slash2',.45,1.4,.03);
  for(let i=0;i<4;i++){const a=i*1.571+.785;lfAdd({k:'swd',c:Math.max(2,w.k-i%3),x:x+Math.cos(a)*22,y:y-38+Math.sin(a)*22,vx:Math.cos(a)*420,vy:Math.sin(a)*420,dr:5,r:a+1.571,vr:0,L:.34,s:.8})}}
 if(p.hang>0){p.hang-=dt;if(p.ground||p.rope||keys.down)p.hang=0;else{p.vy=-GRAV*dt;p.vx*=Math.max(0,1-dt*9)}}}
