/* ===== v075 ドット絵の人 =====
   「メニー・フェイツ」の立ち絵から切り出したパーツ（頭・髪・体・腕・足）を4倍の大きさで組み立て、
   1ドット＝ゲームの1単位に縮めて、色の段階をそろえ、ふちを付ける。できた絵は覚えておいて使い回す */
const DOT=(()=>{
const IM={},SS=DOTD.SS;let need=3,ready=0,fails=0;for(const k in DOTS){const i=new Image();i.onload=()=>{if(!--need){ready=1;onReady()}};i.onerror=()=>{fails=1};i.src=DOTS[k];IM[k]=i}
let PC,PG;function mk(w,h){const c=document.createElement('canvas');c.width=w;c.height=h;return c}
function onReady(){const g=k=>{const c=mk(IM[k].naturalWidth,IM[k].naturalHeight),x=c.getContext('2d',{willReadFrequently:true});x.drawImage(IM[k],0,0);return x};PC=g('c');PG=g('g')}
const hex=c=>{if(c[0]!=='#')return[128,128,128];if(c.length===4)c='#'+[...c.slice(1)].map(q=>q+q).join('');const n=parseInt(c.slice(1,7),16);return[n>>16&255,n>>8&255,n&255]};
const BODY={beginner:'gori',warrior:'astral',paladin:'gra',valkyrie:'val',kensei:'astral',mage:'elfin',sage:'elfin',hoshiyomi:'ast',bishop:'iya',majokko:'ast',shoukan:'elfin',archer:'gori',sniper:'gori',spiritarcher:'ast',karakuri:'zev',makyu:'iya',thief:'zev',assassin:'zev',entertainer:'gori',kaitou:'astral'};
const HEAD=['zev','astral','gra','zev','ast','zev','astral','zev'],NP={astral:'astral',elfin:'elfin',iya:'iya',zev:'zev',val:'val',gra:'gra',asutera:'ast',shop:'shop'};
/* 色を塗りかえたパーツ */
const pcache=new Map(),lru=(m,k,f,n)=>{let v=m.get(k);if(v){m.delete(k);m.set(k,v);return v}v=f();m.set(k,v);if(m.size>n)m.delete(m.keys().next().value);return v};
const BS=hex('#ffe4d0');
function ramp(c){const K=[[0,c.map((v,i)=>v*.2+[14,8,18][i])],[.35,c.map((v,i)=>v*[.66,.55,.6][i])],[.68,c],[1,c.map(v=>v+(255-v)*.55)]],t=[];for(let q=0;q<64;q++){const u=q/63;let i=0;while(i<2&&u>K[i+1][0])i++;const a=(u-K[i][0])/(K[i+1][0]-K[i][0]);t.push(K[i][1].map((v,j)=>v+(K[i+1][1][j]-v)*a))}return t}
function part(id,mode,c1,c2,sk){return lru(pcache,[id,mode,c1,c2,sk].join(),()=>{const [x,y,w,h]=DOTD.p[id],d=PC.getImageData(x,y,w,h),g=PG.getImageData(x,y,w,h).data,p=d.data,S=hex(sk).map((v,i)=>v/BS[i]),A=hex(c1),M=hex(c2),R=mode==='h'?ramp(A):null;
  const AL=(A[0]*.3+A[1]*.59+A[2]*.11),ak=AL<60?1.5:1;
  for(let i=0;i<p.length;i+=4){if(!p[i+3])continue;const b=g[i+2]/255;if(b>.1)for(let j=0;j<3;j++)p[i+j]=Math.min(255,p[i+j]*(1+(S[j]-1)*b));
   if(R){const m=g[i+1]/255;if(m>.05){const c=R[Math.min(63,g[i]>>2)];for(let j=0;j<3;j++)p[i+j]+=(c[j]-p[i+j])*m}}
   else{const L=p[i]*.3+p[i+1]*.59+p[i+2]*.11,a=g[i]/255,m=g[i+1]/255;if(a>.05){const f=L/92*ak,o=Math.max(0,f-1.15)*70;for(let j=0;j<3;j++){const v=Math.min(255,A[j]*Math.min(1.25,f)+o);p[i+j]+=(v-p[i+j])*a}}
    if(m>.05){const q=mode==='l'?L/235:L/104;for(let j=0;j<3;j++){const v=Math.min(255,M[j]*q);p[i+j]+=(v-p[i+j])*m*(mode==='l'?.5:.6)}}}}
  const c=mk(w,h);c.getContext('2d').putImageData(d,0,0);return c},420)}
const W=150,H=136,OX=70,OY=122;let big,mid,X;
const at=(c,id)=>{const p=DOTD.p[id];X.drawImage(c,p[4],p[5],p[2]/SS,p[3]/SS)};
const path=(d,f,s,w)=>{const p=new Path2D(d);if(f){X.fillStyle=f;X.fill(p)}if(s){X.strokeStyle=s;X.lineWidth=w||1;X.lineCap='round';X.lineJoin='round';X.stroke(p)}};
const ell=(a,b,rx,ry,f)=>{X.beginPath();X.ellipse(a,b,rx,ry,0,0,7);X.fillStyle=f;X.fill()};
const mixc=(c,a)=>tint(c,a);
/* 足りない髪型（つんつん・ポニーテール・くるくる・おだんご）を足す */
function lockP(ax,ay,bx,by,cx1,cy1,w,hair,l){const dx=bx-ax,dy=by-ay,L=Math.hypot(dx,dy)||1,nx=-dy/L*w/2,ny=dx/L*w/2,g=X.createLinearGradient(ax,ay,cx1,cy1);g.addColorStop(0,mixc(hair,-.42+l));g.addColorStop(.55,mixc(hair,l));g.addColorStop(1,mixc(hair,.22+l));
 path(`M${ax+nx} ${ay+ny}Q${bx+nx} ${by+ny} ${cx1} ${cy1}Q${bx-nx} ${by-ny} ${ax-nx} ${ay-ny}Z`,g,mixc(hair,-.62),.8);path(`M${ax+dx*.4} ${ay+dy*.4}Q${bx} ${by} ${cx1*.8+bx*.2} ${cy1*.8+by*.2}`,null,mixc(hair,.42),.8)}
function hairBack(hs,hair,sw){
 if(hs===5){for(const [a,b,c,d,w,l] of [[-24,-34,-36,-8,9,-.2],[-28,-26,-31,4,10,-.06],[-20,-20,-24,8,9,-.14],[-24,-26,-27,-2,7,.06]])lockP(-10,-29,a,b,c+sw,d,w,hair,l)}
 if(hs===3)for(const [ax,ay,a,b,c,d,w,l] of [[-6,-10,-18,-7,-25,-1,11,-.2],[-5,-15,-20,-15,-30,-9,13,-.12],[-3,-20,-18,-25,-29,-23,14,-.05],[0,-22,-10,-34,-21,-36,14,0],[4,-22,4,-36,-5,-42,14,.05],[8,-21,14,-33,14,-38,12,.02],[10,-18,20,-26,25,-26,11,-.05],[11,-13,21,-15,26,-9,9,-.12]])lockP(ax,ay,a,b,c,d,w,hair,l);
 if(hs===7)for(const [a,b] of [[-13,-31],[11,-32]])bun(a,b,7,hair)}
function bun(a,b,r,hair){const g=X.createRadialGradient(a-r*.3,b-r*.4,1,a,b,r);g.addColorStop(0,mixc(hair,.3));g.addColorStop(.5,hair);g.addColorStop(1,mixc(hair,-.45));ell(a,b,r+.7,r+.7,mixc(hair,-.62));ell(a,b,r,r,g);path(`M${a-r*.6} ${b+r*.3}Q${a} ${b-r*.7} ${a+r*.7} ${b-r*.1}M${a-r*.2} ${b+r*.6}Q${a+r*.2} ${b} ${a+r*.8} ${b+r*.3}`,null,mixc(hair,-.5),.9)}
function hairFront(hs,hair,acc){
 if(hs===3)for(const [ax,ay,a,b,c,d,w,l] of [[2,-28,-5,-34,-13,-32,6,.1],[5,-28,9,-36,7,-39,6,.08]])lockP(ax,ay,a,b,c,d,w,hair,l);
 if(hs===5){path('M-11 -31Q-18 -39 -20 -32Q-19 -26 -11 -30Q-6 -25 -3 -29Q-4 -37 -11 -31Z',acc,mixc(acc,-.6),.9);ell(-11,-30.5,1.8,2,mixc(acc,.3))}
 if(hs===6)for(const [a,b,r] of [[-17,-10,6],[-19,-19,6.4],[-15,-27,6.6],[-7,-33,7],[3,-35,7],[12,-31,6.6],[17,-23,6.2],[18,-14,5.6],[-15,-2,5.4],[16,-5,5]])bun(a,b,r,hair)}
const IR=['#9a5a34','#9a5a34','#d03a38','#9a5a34','#4a7ee0','#e0a020','#30a0c0','#f0609c'];
function face(e,o,sk,hair){const [E1,E2]=e[0][0]<e[1][0]?e:[e[1],e[0]],y=(E1[1]+E2[1])/2+.4,a=E1[0],b=E2[0],K='#2c1420',sh=mixc(sk,-.1),fc=o.fc;
 for(const q of [a,b])ell(q,y,4,3.2,sk);const st=(d,w=1.1,c=K)=>path(d,null,c,w);
 if(o.hit){st(`M${a-2.4} ${y-2}L${a+2} ${y}L${a-2.4} ${y+2.2}M${b+2.4} ${y-2}L${b-2} ${y}L${b+2.4} ${y+2.2}`,1.2)}
 else if(o.bl||fc===3)st(`M${a-3} ${y}Q${a} ${y+2.6} ${a+3} ${y}M${b-3} ${y}Q${b} ${y+2.6} ${b+3} ${y}`,1.3);
 else if(fc===1)st(`M${a-3} ${y+1.4}Q${a} ${y-3} ${a+3} ${y+1.4}M${b-3} ${y+1.4}Q${b} ${y-3} ${b+3} ${y+1.4}`,1.3);
 else{const ir=o.iris||IR[fc]||IR[0],h=(fc===2||fc===6?2.6:fc===4||fc===7?3.6:3.2)*1.14,w=(fc===4?2.6:2.3)*1.16;for(const [q,s] of [[a,-1],[b,1]]){ell(q,y,w+.5,h+.2,'#fff');const g=X.createLinearGradient(0,y-h,0,y+h);g.addColorStop(0,mixc(ir,-.72));g.addColorStop(.5,mixc(ir,-.1));g.addColorStop(1,mixc(ir,.5));ell(q+.2*s,y+.1,w-.1,h,g);ell(q+.2*s,y-.1,w*.4,h*.45,mixc(ir,-.8));ell(q-w*.3,y-h*.42,.95,.95,'#fff');if(fc===7)ell(q+w*.35,y+h*.45,.6,.6,'#fff');
   st(`M${q-w-.6} ${y-h*.35}Q${q} ${y-h-1.5} ${q+w+.6} ${y-h*.35}`,1.4);st(`M${q+s*(w+.4)} ${y-h*.4}l${s*.9} -.7`,1);if(fc===2)st(`M${q-2.6*s*-1} ${y-h-2.6}L${q+2.4*s*-1} ${y-h-.8}`,1.1,mixc(hair,-.5))}}
 ell(a-2,y+4.6,2,1,'rgba(255,110,120,.38)');ell(b+.6,y+4.8,1.6,.9,'rgba(255,110,120,.34)');const m=(a+b)/2,my=y+5.8;if(o.atk||fc===1||fc===7)path(`M${m-1.8} ${my-.8}H${m+1.8}Q${m+1.4} ${my+1.6} ${m} ${my+1.6}Q${m-1.4} ${my+1.6} ${m-1.8} ${my-.8}Z`,'#b83a4a',K,.6);else if(fc===5)st(`M${m-2} ${my-.4}Q${m-1} ${my+1} ${m} ${my-.2}Q${m+1} ${my+1} ${m+2} ${my-.4}`,.8,'#8a3a3a');else if(fc===2)st(`M${m-1.5} ${my+.4}Q${m} ${my-.6} ${m+1.5} ${my+.4}`,.9,'#8a3a3a');else st(`M${m-1.5} ${my-.2}Q${m} ${my+1} ${m+1.5} ${my-.2}`,.9,'#9a4a4a')}
/* 1枚を組み立てる。ps＝ポーズ、f＝コマ */
function build(lk,ps,f,bl){
 if(!big){big=mk(W*SS,H*SS);mid=mk(W,H)}
 X=big.getContext('2d');X.setTransform(1,0,0,1,0,0);X.clearRect(0,0,big.width,big.height);X.setTransform(SS,0,0,SS,OX*SS,OY*SS);X.imageSmoothingEnabled=true;X.imageSmoothingQuality='high';
 const bn=BODY[lk.bd]||BODY[lk.ol]||'gori',B=DOTD.b[bn],hs=lk.hs|0,hn=HEAD[hs],HD=DOTD.h[hn],sk=lk.skin||'#ffe4d0',hair=lk.hair||'#6a4a34',lt=bn==='val'||bn==='iya'?'l':'d',acc=lk.cape||'#9e2336',col=lk.col||'#444';
 const P1=k=>B.L[k]!=null&&at(part(B.L[k],lt,acc,col,sk),B.L[k]),rot=(p,a)=>{X.translate(p[0],p[1]);X.rotate(a);X.translate(-p[0],-p[1])},gr=fn=>{X.save();fn();X.restore()};
 const wk=ps==='walk',ph=wk?f/6*6.283:0,s=Math.sin(ph),atk=ps==='attack'||ps==='crouchatk',cr=ps==='crouch'||ps==='crouchatk',jump=ps==='jump',sit=ps==='sit',climb=ps==='climb',hit=ps==='hit';
 const br=ps==='stand'?[0,.5,1,.5][f&3]:0,bob=wk?-Math.abs(Math.cos(ph))*1.6:br*.6,sw=wk?-3-Math.abs(s)*2:jump?-4:[0,.6,1.1,.6][f&3],BK=1.1,HK=.8/BK,yb=(-B.foot+(cr?15:sit?9:0))*BK;
 if(sit){X.fillStyle='#4a2c18';X.fillRect(-15,-16,28,5);X.fillStyle='#c88a4a';X.fillRect(-14,-15,26,3);X.fillStyle='#8a5a2e';X.fillRect(-13,-11,3,11);X.fillRect(8,-11,3,11);X.fillStyle='#a8703a';X.fillRect(-17,-38,4,26)}
 const lean=atk?[-.08,0,.09,.06][f]:hit?-.14:jump?.05:0;
 X.translate(0,yb);X.save();X.scale(BK,BK);X.translate(0,B.foot*.5);X.rotate(lean);X.translate(0,-B.foot*.5);
 const hy=bob+br*.5,drawBk=()=>gr(()=>{X.translate(0,hy+.6);X.scale(HK,HK);if(HD.L.bk!=null){X.transform(1,0,sw*.02,1,0,0);at(part(HD.L.bk,'h',hair,hair,sk),HD.L.bk)}hairBack(hs,hair,sw)});
 if(!climb)drawBk();
 gr(()=>{X.translate(0,bob*.6);if(wk||jump){X.translate(0,18);X.transform(1,0,sw*.012*(jump?-1:1),jump?.94:1,0,0);X.translate(0,-18)}P1('back')});
 const A=wk?[s*.3,-s*.3]:jump?[.42,-.3]:atk?[.1,-.16]:[0,0],leg=(k,p,a)=>gr(()=>{if(cr||sit){X.translate(0,p[1]);X.transform(1,0,sit?.9:(a>0?-.35:.35),(B.foot-p[1]-(cr?15:9))/(B.foot-p[1]),0,0);X.translate(0,-p[1])}else rot(p,a);P1(k)});
 const front1=B.hL[0]>B.hR[0];leg('legR',B.hR,front1?A[1]:A[0]);leg('legL',B.hL,front1?A[0]:A[1]);
 const S=B.S,Hd=B.H,a0=Math.atan2(Hd[1]-S[1],Hd[0]-S[0]),w=lk.wpn,thr=w==='spear'||w==='fist'||w==='dagger',bow=w==='bow';
 let ra=wk?-s*.16:br*.03,wr=/staff|spear|hammer|rod/.test(w)?-.55:bow?-.75:-.7,ax=0;
 if(atk){if(bow){ra=-a0;wr=-.08}else if(thr){ra=[.5,.2,-.05,.05][f]-a0;wr=.06;ax=[-3,2,8,5][f]}else{const q=[-2.2,-1.5,-.1,.5][f];ra=q-a0;wr=q+.1}}else if(jump){ra-=.7;wr-=.3}else if(climb)ra=-2.6-a0*.0;else if(hit)ra=.4;
 const wpn=()=>{if(climb)return;gr(()=>{X.translate(ax,bob);rot(S,ra);X.translate(Hd[0],Hd[1]);X.rotate(-ra+wr);X.scale(.86,.86);const o=cx;cx=X;try{drawWpn(w,atk,lk.wl)}finally{cx=o}})},arm=()=>gr(()=>{X.translate(ax,bob);rot(S,ra);P1('arm')});
 gr(()=>{X.translate(0,bob*.7);P1('front')});if(!atk){wpn();arm()}
 gr(()=>{X.translate(0,hy+.6);X.scale(HK,HK);if(climb){at(part(HD.L.front,'h',hair,hair,sk),HD.L.front);const g=X.createLinearGradient(0,-36,0,2);g.addColorStop(0,mixc(hair,.18));g.addColorStop(.5,hair);g.addColorStop(1,mixc(hair,-.3));path('M-17 -16Q-17 -35 0 -35Q17 -35 17 -16Q17 -3 11 1Q0 5 -11 1Q-17 -3 -17 -16Z',g,mixc(hair,-.6),1);path('M-9 -28Q-12 -10 -8 0M-2 -31Q-4 -12 -2 2M5 -30Q8 -12 5 1M11 -25Q13 -10 9 0',null,mixc(hair,-.4),1);path('M-11 -24Q0 -31 12 -24',null,mixc(hair,.5),1.6)}
  else{if(lk.ear)path('M-14 -13Q-19 -15 -24 -20Q-24 -12 -19 -8Q-16 -6 -13 -8Z',sk,mixc(sk,-.55),.9);at(part(HD.L.front,'h',hair,hair,sk),HD.L.front);face(HD.eyes,{fc:lk.fc|0,iris:lk.iris,bl,atk,hit},sk,hair);if(lk.ear)path('M13 -12Q17 -14 22 -18Q22 -11 18 -7Q15 -5 12 -7Z',mixc(sk,-.06),mixc(sk,-.55),.9)}
  hairFront(climb?0:hs,hair,acc);
  if(lk.hat){const q=lk.hl|0,hj=lk.hj,im=ICO.himgT(q,hj);if(im&&im.complete&&im.naturalWidth){const g=hj==='mage'?[48,-5,.84,80]:hj==='archer'?[45,-7,.83,80]:hj==='thief'?[40,-5,.86,51.5]:hj==='warrior'?(q>5?[56,-10,.62,80]:[40,-4,.8,51.5]):q<1?[45,-6,.82,80]:q===3||q===5?[48,-5,.84,80]:q>5?[56,-10,.62,80]:[40,-4,.8,51.5];X.save();X.translate(0,-15+g[1]);X.scale(g[2],g[2]);X.drawImage(im,0,0,im.naturalWidth,im.naturalHeight*g[3]/80,-38,-g[0]-10,76,g[3]);X.restore()}}});
 if(atk){wpn();arm()}
 X.restore();return pix(big)}
/* 縮めて、くっきりさせて、色の段階をそろえて、ふちを付ける */
function pix(src){const m=mid.getContext('2d',{willReadFrequently:true});m.clearRect(0,0,W,H);m.imageSmoothingEnabled=true;m.imageSmoothingQuality='high';const h2=mk(W*2,H*2),hx=h2.getContext('2d');hx.imageSmoothingEnabled=true;hx.drawImage(src,0,0,W*2,H*2);m.drawImage(h2,0,0,W,H);
 const d=m.getImageData(0,0,W,H),p=d.data,N=W*H,q=new Float32Array(N*3),al=new Uint8Array(N);for(let i=0;i<N;i++)al[i]=p[i*4+3]>92?1:0;
 for(let k=0;k<2;k++)for(let i=W+1;i<N-W-1;i++)if(al[i]&&al[i-1]+al[i+1]+al[i-W]+al[i+W]+al[i-W-1]+al[i-W+1]+al[i+W-1]+al[i+W+1]<2)al[i]=0;
 for(let y=1;y<H-1;y++)for(let x=1;x<W-1;x++){const i=y*W+x;if(!al[i])continue;for(let c=0;c<3;c++){let s=0,n=0;for(const o of [-1,1,-W,W])if(al[i+o]){s+=p[(i+o)*4+c];n++}const v=p[i*4+c];q[i*3+c]=n?v+(v-s/n)*.55:v}}
 const o=m.createImageData(W,H),t=o.data;for(let i=0;i<N;i++){const k=i*4;if(al[i]){const r=q[i*3],g=q[i*3+1],b=q[i*3+2],L=r*.3+g*.59+b*.11,Q=Math.round(L/15)*15,f=Q-L,z=v=>Math.max(0,Math.min(255,Math.round((v+f)/12)*12));t[k]=z(r);t[k+1]=z(g);t[k+2]=z(b);t[k+3]=255}
  else if(i>W&&i<N-W&&(al[i-1]||al[i+1]||al[i-W]||al[i+W])){t[k]=38;t[k+1]=24;t[k+2]=40;t[k+3]=255}}
 const c=mk(W,H);c.getContext('2d').putImageData(o,0,0);return c}
const cache=new Map();
const loaded=lk=>{const a=ICO.wimgT(lk.wpn,lk.wl|0),b=lk.hat?ICO.himgT(lk.hl|0,lk.hj):1;return(!a||a.complete)&&(b===1||!b||b.complete)};
function draw(x,y,dir,pose,walkT,lk,alpha,key){
 if(!ready)return false;const t=performance.now()/1000,nk=key&&key.slice(0,4)==='npc_'?NP[key.slice(4)]:null;
 cx.save();cx.translate(x,y);cx.globalAlpha=alpha*cx.globalAlpha;E(0,0,15,3.6,'rgba(30,20,40,.28)',null);cx.scale(dir,1);cx.imageSmoothingEnabled=false;
 if(nk){const [sx,sy,w,h,c]=DOTD.n[nk],b=Math.sin(t*2.4+x)>0?1:0,u=Math.round(h*.62);/* 立ち絵の人は左を向いているので、向きを合わせる */cx.scale(-1,1);cx.drawImage(IM.n,sx,sy+u,w,h-u,-c,-(h-u),w,h-u);cx.drawImage(IM.n,sx,sy,w,u,-c,-h+b,w,u);cx.restore();return true}
 let f=0;if(pose==='walk')f=Math.floor(walkT*11/6.283*6)%6;else if(pose==='attack'||pose==='crouchatk')f=lk.at!=null?Math.max(0,Math.min(3,Math.floor((1-lk.at/.24)*4))):Math.floor(t*14)%4;else if(pose==='stand'||pose==='sit')f=Math.floor(t*3.2)&3;if(f<0)f=0;
 const bl=pose!=='attack'&&(t*1.05+(lk.hs|0)*.4)%3.7<.12?1:0;
 const K=[lk.bd||lk.ol,lk.hs,lk.fc,lk.hair,lk.skin,lk.col,lk.cape,lk.wpn,lk.wl,lk.hat?lk.hl+(lk.hj||''):'-',lk.ear?1:0,lk.iris||'',pose,f,pose==='stand'||pose==='walk'?bl:0].join('|');
 let s=cache.get(K);if(s){cache.delete(K);cache.set(K,s)}else{s=build(lk,pose,f,bl);if(loaded(lk)){cache.set(K,s);if(cache.size>500)cache.delete(cache.keys().next().value)}}
 cx.drawImage(s,-OX,-OY,W,H);
 const n=Math.max(lk.wl|0,lk.hl|0);if(n>8&&pose!=='climb'){cx.fillStyle=n>10?'#ffe98a':'#d8b8ff';for(let i=0;i<4;i++){const u=(t*.5+i*.27)%1,a=Math.round(Math.cos(i*1.9+t*.3)*20),b=Math.round(-12-u*60);cx.globalAlpha=alpha*Math.sin(u*3.14);cx.fillRect(a-1,b,3,1);cx.fillRect(a,b-1,1,3)}}
 cx.restore();return true}
return{draw,get ready(){return ready},cache,build}})();
function drawChibi(x,y,dir,pose,walkT,lk,alpha,imgKey){if(playing&&cx.canvas===cv&&(x<cam.x-110||x>cam.x+VW+110))return;if(!DOT.draw(x,y,dir,pose,walkT,lk,alpha,imgKey))drawChibiV(x,y,dir,pose,walkT,lk,alpha,imgKey)}
{const c=document.querySelector('#dlg canvas');c.width=300;c.height=200;const s=document.createElement('style');s.textContent='#dlg canvas{left:-4px!important;top:auto!important;bottom:calc(100% + 14px)!important;width:300px!important;height:200px!important;pointer-events:none;filter:drop-shadow(0 3px 4px #0008)}#dlg{padding-left:40px!important}@media(max-height:520px),(max-width:560px){#dlg canvas{width:180px!important;height:120px!important}}';document.body.append(s)}
