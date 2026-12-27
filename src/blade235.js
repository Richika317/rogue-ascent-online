/* ===== v235 隕星師：くぼ地に、小さい隕石が落ちつづける ===== */
const INB=[],INSK={id:'insume',name:'追い隕石',ic:'#ffb86a',t:'zone',mag:1,r:60,h:60,n:1,kb:20};let INV=0;
const inIs=o=>lineage(o.job)[2]==='ins2',inN=t=>t<4?1:t<7?2:3;
/* 技が当たった時に、くぼ地を作る。多すぎる時は古いものから消える */
function inPit(x,y,w,h){const t=JOBS[P.job].tier;INB.push({x,y,w,h,t,u:performance.now()+3600,c:.35,mp:mapId});while(INB.length>inN(t))INB.shift()}
function inTick(dt){if(inIs(P))metWarm(JOBS[P.job].tier);if(!INB.length)return;const N=performance.now(),p=P;if(p.hp<=0||!inIs(p)){INB.length=0;return}for(let i=INB.length-1;i>=0;i--){const b=INB[i];if(b.mp!==mapId||N>b.u){INB.splice(i,1);continue}b.c-=dt;if(b.c>0)continue;const iv=.42;b.c+=iv;if(b.c<0)b.c=iv;if(M.safe)continue;
 const L=boxMobs(b.x-b.w,b.x+b.w,b.y-b.h,b.y+20,14);let x=b.x+(Math.random()-.5)*b.w*1.5,y=b.y;const bs=L.find(m=>m.d.boss),m=bs||L[Math.random()*L.length|0];if(m){x=m.x;y=m.y}
 const R=70+b.t*9,V=.36*tsPow()*iv/inN(b.t),mp=mapId;if(OPT.fxMe>0){const C=stage(x,y,p.dir),g=.55+b.t*.025;inRock(C,b.t,x,y,17+b.t*1.6,.2,.2,(Math.random()<.5?-1:1)*110,{H:360,L:3.4});inBoom(C,b.t,x,y,R,R,R*1.2,.2,g,{pn:2,cl:.3})}sfx('slam',.16,1.5+Math.random()*.3);
 setTimeout(()=>{if(mapId!==mp||P.hp<=0)return;for(const m of boxMobs(x-R,x+R,y-R*1.6,y+20,8))for(let j=0;j<3;j++)setTimeout(()=>damage(m,INSK,V/3,j),j*45)},200)}}
/* くぼ地の絵：地面にくっついて光る */
function inDraw(){const N=performance.now();for(const b of INB){if(b.mp!==mapId)continue;const c=MC[b.t],f=Math.min(1,(b.u-N)/400),w=Math.min(150,b.w*.36),s=.9+.1*Math.sin(N/130);cx.save();cx.globalAlpha=f;metPit(b.x,b.y+1,w*(.98+.02*s),b.t,N/1000,1);cx.restore()}}
/* 移動：隕石に乗る */
const INM={ins2c:1,ins3d:1,ins4d:1,ins5d:1};
function inMv(s,x0,y0,x1,y1,d,rem){const t=+/\d+/.exec(s.id)[0],p=MC[t],C=stage(x0,y0,d,{rem});if(s.mv==='fly'){C.sh(x0,y0,90,p[0]).p({k:'rock',c:[p[0],p[1],p[2]],n:14,x:x0,y:y0,w:50,a:[-2.6,-.5],v:[120,360],g:900,l:.5}).s('fall',.4,1.4).s('wind',.5,1);return}
 C.a(0,.4,k=>{const u=Math.min(1,k/.42),x=rem?x0+(x1-x0)*eo(u*.9):P.x-d*6;for(let i=0;i<9;i++){const v=(i-4)/4;DT.flm(x+d*8,y0-8+v*20,-d,-.04+v*.05,6,(60+150*(1-k))*(1-Math.abs(v)*.45)*(.8+.3*Math.sin(k*60+i*2)),[[1.150,'#0e0a18'],[1,p[2]],[.82,p[0]],[.56,p[1]],[.28,'#ffffff']],Math.sin(k*40+i)*.1)}cx.save();cx.translate(x+d*8,y0-6);inPut(t,.42,k*7*d);cx.restore()}).p({k:'rock',c:[p[0],p[1],p[2]],n:16,x:(x0+x1)/2,y:y0-6,w:Math.abs(x1-x0),a:[-2.4,-.7],v:[100,340],g:900,l:.5,st:.18}).quake(.12,0).s('fall',.45,1.5).s('slam',.35,1.4,.05)}
function inRide(o){if(!inIs(o)||o.hp<=0||!(o.flyT>0))return;const t=JOBS[o.job].tier,p=MC[t],T=performance.now()/1000,d=o.dir;cx.save();cx.translate(o.x-d*2,o.y+15+Math.sin(T*7)*1.5);for(let i=0;i<9;i++){const v=(i-4)/4;DT.flm(0,v*17,-d,v*.06,5,(66)*(1-Math.abs(v)*.45)*(.8+.3*Math.sin(T*34+i*2)),[[1.150,'#0e0a18'],[1,p[2]],[.82,p[0]],[.56,p[1]],[.28,'#ffffff']],Math.sin(T*20+i)*.12)}inPut(t,.46,t===9?0:Math.sin(T*2)*.12);cx.restore()}
