/* ===== v261 技の絵の土台：残りの職業はこれを使う（弾・当たり・範囲・しめ・移動） ===== */
globalThis.JB={L:{},P:{},M:{}};
{const D=DT,{O,cl,hh,mx,pg,el,ln,al,loc,star,burst,rings,spark,glow,eo}=D,W='#ffffff',PI=Math.PI;
/* 横ふり・走る技は敵の位置が渡ってこないので、当たる範囲の中の敵を近い順に入れる */
JB.fill=C=>{if(!C.T.length&&C.bx){const b=C.bx;C.T=(C.rem?mobs:tg()).filter(m=>!m.dying&&!m.dead&&m.x+m.d.w/2>b.l&&m.x-m.d.w/2<b.r&&m.y>b.t&&m.y-m.d.h<b.b).sort((p,q)=>Math.abs(p.x-C.x)-Math.abs(q.x-C.x)).slice(0,8).map(m=>({x:m.x,y:m.y,h:Math.min(150,m.d.h)}))}return C};
JB.near=C=>aimM(C)||C.T[0]||{x:C.x+C.d*Math.min(150,C.r*.6),y:C.y,h:90};
JB.tm=()=>performance.now()/1000;
JB.arc=(x,y,a,b,r0,r1,c,w,ro=0)=>{cx.beginPath();cx.ellipse(x,y,a,b,ro,r0,r1);cx.strokeStyle=c;cx.lineWidth=w;cx.stroke()};
JB.tw=(x,y,r,c,a=0)=>{star(x,y,r,c,a,4,.18);star(x,y,r*.5,W,a+.78,4,.3)};
JB.T3=m=>m.y-Math.max(26,(m.h||60)*.55);
/* 先細りの曲線の帯：p＝3次曲線、w(u)＝はば */
JB.rib=(p,w,c,n=18)=>{const A=[],B=[];for(let i=0;i<=n;i++){const u=i/n,q=D.bz(p,u),a=D.bz(p,Math.max(0,u-.02)),b=D.bz(p,Math.min(1,u+.02)),dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy)||1,z=w(u);A.push([q[0]-dy/l*z,q[1]+dx/l*z]);B.unshift([q[0]+dy/l*z,q[1]-dx/l*z])}const P=A.concat(B);if(c)pg(c,P);return P};
/* かどを丸める */
JB.sm=(P,n=2)=>{for(;n--;){const Q=[];for(let i=0;i<P.length;i++){const a=P[i],b=P[(i+1)%P.length];Q.push([a[0]*.75+b[0]*.25,a[1]*.75+b[1]*.25],[a[0]*.25+b[0]*.75,a[1]*.25+b[1]*.75])}P=Q}return P};
/* 大きさに合わせて細かさをえらぶ */
JB.sp=(key,box,z,f)=>{const q=z>2.2?4.2:z>1.2?3:z>.6?2:1.2;return D.spr(key+'_'+q,box,q,f)};
JB.put=(key,box,f,x,y,z=1,a=0,fx=1)=>{cx.save();cx.translate(x,y);cx.rotate(a);cx.scale(z*fx,z);D.draw(JB.sp(key,box,z,f));cx.restore()};
/* 当たった所の細かい層：目もりの輪・細い光・その職業の小さなかけら */
JB.fine=(x,y,R,k,g,sd,n,bit,o={})=>{const u=eo(k*1.7),f=1-k,m=o.t||30;if(f<=0)return;for(let i=0;i<m;i++){const a=i*6.2832/m+sd+k*(o.r||0),b=i%(o.q||5)===0;ln([[x+Math.cos(a)*R*u*.84,y+Math.sin(a)*R*u*.72],[x+Math.cos(a)*R*u*(b?.99:.9),y+Math.sin(a)*R*u*(b?.85:.77)]],b?W:g[1],(b?1.2:.65)*f+.15)}for(const z of o.z||[.8,.58])al(f,()=>el(null,x,y,R*u*z,R*u*z*.86,.6,z>.7?W:g[2]));for(let i=0;i<11*n;i++){const a=hh(i,sd)*6.283,r0=R*(.25+hh(i,sd+1)*.5)*u,r1=r0+R*(.1+hh(i,sd+2)*.22)*f;ln([[x+Math.cos(a)*r0,y+Math.sin(a)*r0*.86],[x+Math.cos(a)*r1,y+Math.sin(a)*r1*.86]],i%2?W:g[2],.5+hh(i,3)*.6)}for(let i=0;i<8*n;i++){const a=hh(i,sd+5)*6.283,r=R*(.4+hh(i,sd+6)*.75)*u;al(cl(f*2.2),()=>bit(x+Math.cos(a)*r,y+Math.sin(a)*r*.8+k*k*16,i,a+k*6,.7+hh(i,8)*.7))}};
/* 大きなしめの光：太いとげを使わず、細い光を何重にも */
JB.spray=(x,y,R,k,g,sd=0,sq=.82)=>{const u=eo(k*2.2),f=1-cl((k-.2)/.8);if(f<=0)return;al(f*f,()=>glow(x,y,R*.95*u,R*.8*u,g[0],g[1]));for(let L=0;L<3;L++){const n=[84,64,46][L];for(let i=0;i<n;i++){const a=i*6.2832/n+(hh(i,sd+L)-.5)*.1,b=i%9===0,l=R*(b?1.12:.42+hh(i,sd+3+L)*.6)*u*(1-L*.16),r0=R*(.1+k*.5*(1+hh(i,sd+7)*.5)),w=(b?4.6-L*1.1:1.1+hh(i,sd+9)*1.7)*(.4+f*.6);if(l<=r0)continue;const c=Math.cos(a),s=Math.sin(a)*sq,m=r0+(l-r0)*.3;pg(L===0?g[0]:L===1?(i%3?g[1]:g[2]):W,[[x+c*r0,y+s*r0],[x+c*m-s*w,y+s*m+c*w],[x+c*l,y+s*l],[x+c*m+s*w,y+s*m-c*w]]);if(b&&!L)el(W,x+c*l,y+s*l,2.2*f+.3,2.2*f+.3)}}for(let i=0;i<5;i++){const r=R*u*(.3+i*.16);al(f,()=>{cx.setLineDash(i%2?[14,7,3,7]:[]);el(null,x,y,r,r*sq,i%2?1.3:.7,i%2?W:g[2]);cx.setLineDash([])})}if(k<.35){const q=1-k/.35;for(let i=0;i<8;i++){const a=i*.785,l=R*.34*q*(i%2?.5:1);pg(W,[[x-Math.sin(a)*4*q,y+Math.cos(a)*4*q],[x+Math.cos(a)*l,y+Math.sin(a)*l*sq],[x+Math.sin(a)*4*q,y-Math.cos(a)*4*q]])}el(W,x,y,R*.07*q,R*.06*q)}};
/* 職業を登録する。o:{L:文字, line:2次id, PAL, F:{技:[次数,形,大きさ]}, MV:{技:次数}, staff, bit, deco, shot, mv, spk, fo} */
JB.reg=o=>{const PL=o.PAL,H={PL,o};JB.L[o.L]=H;
for(const k in o.F)JB.P[k]=H;for(const k in o.MV||{})JB.M[k]=H;
for(const j in JOBS)if(JOBS[j].tier>1&&lineage(j)[2]===o.line)for(const s of JOBS[j].skills)if(!SK[s].uk){LFK[s]=o.L+JOBS[j].tier;delete SK[s].fz;if(typeof FXS==='object')delete FXS[s]}
H.scat=(x,y,R,k,n,sd,f)=>{const u=eo(k*1.6);for(let i=0;i<n;i++){const a=hh(i,sd)*6.283,r=R*(.3+hh(i,sd+1)*.8)*u;al(cl((1-k)*2.2),()=>f(x+Math.cos(a)*r,y+Math.sin(a)*r*.8+k*k*26*hh(i,sd+2),a+k*5,i))}};
H.fly=(n,T,L,w,sp,f)=>{for(let i=0;i<n;i++){const u=(hh(i)+T*sp)%1;al(1-u,()=>f(-18-u*L,(hh(i,2)-.5)*w*2.4+Math.sin(T*9+i)*3,T*(5+hh(i,3)*4)+i,i,u))}};
H.base=(L,w,T,g)=>{glow(-L*.3,0,L*.5,w*2.2,g[0],g[1]);for(let i=0;i<14;i++){const y=(hh(i,3)-.5)*w*2.5,u=(hh(i)+T*(2.4+hh(i,2)*2))%1,x=-14-u*L*1.1;al(1-u,()=>ln([[x,y],[x-(10+hh(i,4)*24)*(1-u*.5),y]],i%3?g[2]:W,.45+hh(i,5)*.8))}for(let i=0;i<11;i++){const v=(i-5)/5,l=L*(1-Math.abs(v)*.5)*(.75+hh(i,(T*15|0)%7)*.35),h=(i===5?2.2:.7+hh(i,3)*1.1)*w/15;pg(i%4===0?W:i%4===1?g[2]:i%4===2?g[1]:g[0],[[-l,v*w],[-l*.35,v*w*.8-h],[-8,v*w*.2],[-l*.35,v*w*.8+h]])}};
H.hit=(C,t,x,y,R,T=0,d=0,n=18)=>C.a(T,.36,k=>{const g=PL[t].g;burst(x,y,R,k,g,d,{n,sd:t});o.deco(t,x,y,R,k,d,H);JB.fine(x,y,R*.9,k,g,Math.abs(x|0)%7,R>70?1.3:.7,(X,Y,i,a,s)=>o.bit(t,X,Y,i,a,s),o.fo)});
H.fire=(C,t,z=1)=>{const X=C.x+C.d*34,Y=C.y-44,g=PL[t].g;C.a(0,.32,k=>{burst(X,Y,46*z+18,k,g,0,{n:14});o.cast&&o.cast(t,X,Y,z,k,C.d,H)});C.a(0,.44,k=>{cx.save();cx.globalAlpha*=cl((1-k)*3.5);cx.translate(C.x+C.d*(o.sx||24),C.y-(o.sy||28));cx.scale(C.d,1);o.staff(t,.78,k,C);cx.restore()});return C};
H.spots=(C,n,sd=0)=>{const b=C.bx,l=b.l+22,w=b.r-b.l-44;return Array.from({length:Math.round(n*(C.rem?.5:1))},(_,i)=>({x:l+w*((i*.61803+.09+sd)%1),h:hh(i,sd+1),i}))};
H.targets=(C,t,T0,T1,N=2,R=58)=>{JB.fill(C);for(let j=0;j<N;j++)C.each((m,i)=>H.hit(C,t,m.x+(j%2?14:-12),JB.T3(m),R,T0+(T1-T0)*j/N+i*.02,0,13),7)};
H.wave=(C,t,a,b,n,R=66)=>{JB.fill(C);for(let j=0;j<n;j++)C.each((m,i)=>H.hit(C,t,m.x+(j%3-1)*17,JB.T3(m)-(j%2)*10,R,a+(b-a)*j/n+i*.012,0,13),7)};
H.keep=()=>{const f=fx[fx.length-1];if(f)f.keep=1};
H.box=C=>{const b=C.bx,W0=b.r-b.l,Hh=b.b-b.t;return{b,G:C.y,W0,H:Hh,cm:(b.l+b.r)/2,cy:C.y-Hh/2,rx:W0/2-30,ry:Hh/2-28}};
H.beam=(x0,y0,x1,y1,w,g)=>KA.lbeam(x0,y0,x1,y1,w*.8,g,JB.tm(),(x0|0)%9);
H.bang=(C,t,x,y,R,T)=>C.a(T,.75,k=>{const g=PL[t].g;JB.spray(x,y,R*1.1,k,g,t);rings(x,y,R*1.25,R*.8,k,g,{n:8,t:60,w:1.1});rings(x,C.y,R*1.5,R*.2,k,g,{n:5,t:40});H.scat(x,y,R*1.3,k,30,t,(X,Y,a,i)=>o.bit(t,X,Y,i,a,1.8));JB.fine(x,y,R*.8,k,g,t,2,(X,Y,i,a,s)=>o.bit(t,X,Y,i+3,a,s*1.4),{...o.fo,t:64})});
H.proj=pr=>{const[t,k,z]=o.F[pr.sk.id],d=pr.dir||1,L=z>1?180:120,w=z>1?18:12,a=pr.vx?Math.atan2(pr.vy||0,Math.abs(pr.vx)):0;if(pr.jbc===undefined)pr.jbc=(H.pc=(H.pc||0)+1)%7;const T=JB.tm()+pr.jbc*.19;cx.save();cx.translate(pr.x,pr.y);cx.scale(d,1);cx.rotate(a);o.shot(t,k,z,L,w,T,pr,H);cx.restore()};
H.phit=(pr,x,y)=>{const[t,k,z]=o.F[pr.sk.id],q=pr.sk.pierce?0:(pr.o?mobs:tg()).filter(m=>!m.dying&&!m.dead&&(m.x-x)*pr.dir>-30&&(m.x-x)*pr.dir<170&&Math.abs(m.y-m.d.h*.5-y)<150).sort((a,b)=>Math.abs(a.x-x)-Math.abs(b.x-x))[0];if(q){x=q.x-pr.dir*q.d.w*.12+rnd(-12,12);y=q.y-Math.min(90,q.d.h*.5)+rnd(-13,13)}const C=stage(x,y+36,pr.dir,{rem:pr.o}),R=pr.sk.aoe?pr.sk.aoe*.72:z>1?86+t*4:56;H.hit(C,t,x,y,R,0,pr.dir,z>1?22:16);if(z>1){C.a(0,.4,k2=>rings(x,y,R*1.1,R*.8,k2,PL[t].g,{n:4,t:24}));o.bite&&o.bite(C,t,k,x,y,R,pr.dir,H)}return C};
H.mv=(s,x0,y0,x1,y1,d,rem)=>{const t=o.MV[s.id],C=stage(x0,y0,d,{rem});o.mv(C,t,s,x0,y0,x1,y1,d,['far','blink','pull','multi'].includes(s.mv)?78:Math.min(160,s.r||110),H)};
H.spk=(m,cr,id)=>{if(Math.random()>.3)return;const t=+LFK[id].slice(1),g=PL[t].g,x=m.x+rnd(-.35,.35)*m.d.w,y=m.y-m.d.h*rnd(.2,.85),C=stage(x,y,1);C.a(0,.22,k=>{burst(x,y,(cr?50:32)+t*1.5,k,g,0,{n:10,sd:Math.abs(x|0)});if(cr)al(1-k,()=>o.bit(t,x,y-k*20,Math.abs(x|0),k*3,1.6))})};
return H};
}
