/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */
const kp=()=>{fx[fx.length-1].keep=1};
AN7.last=(q,g)=>C=>{const X=C.x,Y=C.y,c=q.c,c2=LT(c,.45),W=['#ffffff',c,c2],R=C.rem?.45:1,ex=(i,m)=>((i*379+137)%1000)/1000*m-m/2,D=5;
 C.fl('#ffffff',.9,0,.45);C.cir(X,Y,560,c,14,D);kp();C.cir(X,Y,400,'#ffffff',10,D,.1);kp();C.cir(X,Y-250,300,c2,12,D-.2,.15,1);kp();
 C.a(0,D,k=>{const a=Math.min(1,k*14,(1-k)*9);cx.save();cx.globalAlpha*=.4*a;cx.fillStyle=tint(c,-.82);cx.fillRect(cam.x-60,cam.y-60,VW+120,VH+120);cx.restore();for(let i=0;i<14;i++){const q0=i*.449+k*5.2,x=X+Math.cos(q0)*1000,y=Y-250+Math.sin(q0)*900;cx.save();cx.globalAlpha*=.17*a;cx.fillStyle=i%2?c2:'#ffffff';cx.beginPath();cx.moveTo(X,Y-250);cx.lineTo(x-60*Math.sin(q0),y+60*Math.cos(q0));cx.lineTo(x+60*Math.sin(q0),y-60*Math.cos(q0));cx.fill();cx.restore()}});kp();
 C.a(.05,D,k=>{const a=Math.min(1,k*12,(1-k)*8),b=1+Math.abs(Math.sin(k*D*9))*.07,s=(3.6+eo(Math.min(1,k*3))*1.6+(k>.93?(k-.93)*22:0))*b;cx.globalAlpha*=a;glow(X,Y-250,330,c,.9);mB(q.mo,X,Y-250-Math.sin(k*18)*10,s,Math.sin(k*13)*.05,k*3,C.d)});kp();
 C.a(.2,D-.3,k=>{const a=Math.min(1,k*9,(1-k)*8);for(let r=0;r<2;r++)for(let i=0;i<(r?14:9);i++){const n=r?14:9,q0=i*6.2832/n+k*(r?-9:13),d=(r?560:330)+Math.sin(k*20+i)*26;cx.save();cx.globalAlpha*=a;mB(q.mo,X+Math.cos(q0)*d,Y-190+Math.sin(q0)*d*.42,(r?.95:1.25)*g*.8,q0,k*2,i%2?1:-1);cx.restore()}});kp();
 const V=Math.round(44*R);for(let i=0;i<V;i++){const t=.2+i*(D-.75)/V,x=X+ex(i,1500),y=Y-60-((i*173)%420);C.pil(x,Y,40+(i%3)*22,820,W[i%3],t,.42).b(x,Y-20,74+(i%4)*20,W[(i+1)%3],t+.06,12,.3);if(i%2)C.b(X+ex(i+7,1300),y,96+(i%3)*30,W[i%3],t+.03,14,.32);const s=i%2?1:-1;C.a(t,.34,k=>comet(X-s*900+s*1800*k,y+k*110,s>0?.06:Math.PI-.06,2.1,W[i%3],i%3?'star':'spark'))}
 C.each((t,i)=>{for(let w=0;w<(C.rem?4:12);w++)C.b(t.x+((w*53)%60)-30,T3(t)+((w*37)%50)-25,64+(w%3)*18,W[w%3],.22+w*.3+i*.011,11,.26);C.ln(t.x-90,T3(t)-70,t.x+90,T3(t)+70,'#ffffff',22,.5+i*.05,.22)},8);
 for(let i=0;i<9;i++)C.sh(X,Y,640+(i%3)*190,W[i%3],.35+i*.5,.6,30).quake(.34,.35+i*.5);
 C.p({k:'star',c:W,n:C.rem?20:80,x:X,y:Y-260,w:1500,hh:520,v:[40,240],l:1.4,st:3.4}).p({k:'spark',c:W,n:C.rem?16:70,x:X,y:Y-10,w:1500,a:[-1.9,-1.24],v:[200,760],l:1.1,st:3.6});
 const E0=4.72;C.fl('#ffffff',1,E0,.6);for(let i=0;i<6;i++)C.sh(X,Y,1250-i*130,W[i%3],E0+i*.05,.75,46-i*5).b(X+ex(i,900),Y-200-(i*61)%200,250,W[i%3],E0+i*.04,20,.6);crackAt(C,c,E0);C.p({k:'rock',c:[c,'#ffffff'],n:C.rem?12:50,x:X,y:Y-10,w:1300,a:[-2.8,-.35],v:[300,980],g:850,l:1.3,dl:E0}).quake(.95,E0);
 C.s(q.s[0],1,.7).s('gravity',1,.6).s('boom',1,.55,.2);for(let i=0;i<14;i++)C.s([q.s[0],'boom',q.s[1],'bolt',q.s[2]][i%5],.62,.8+(i%4)*.14,.35+i*.31);C.s('boom',1,.45,E0).s('holy',1,.6,E0).s('bolt',1,.5,E0+.05)};
const crackAt=(C,c,dl)=>C.a(dl,.9,k=>{for(let i=0;i<22;i++){const d=i%2?1:-1,x=C.x+d*(30+i*34*eo(k*2)),h=(260-i*8)*hump(k);A(`M${x-20} ${C.y}L${x+d*18} ${C.y-h}L${x+20} ${C.y}Z`,i%3?c:'#ffffff',null)}});
/* 転職するほど派手に：5次から、次が上がるたびに光・柱・流れ星・魔法陣がふえる（続けて撃つ時は間引いて重くしない） */
let flT=0;
function flair(C,q,t){if(C.rem||t<5||OPT.fxMe<=0)return;const n=performance.now();if(n-flT<130||fx.length>210)return;flT=n;const u=t-4,c=q.c,W=['#ffffff',c,LT(c,.45),q.c2||c],X=C.x+C.d*Math.min(420,C.r*.55),Y=C.y,w=300+u*150;
 for(let i=0;i<u+1;i++)C.pil(X+(((i*379+97)%1000)/1000-.5)*w,Y,30+u*7,300+u*80,W[i%4],.05+i*.045,.45);
 for(let i=0;i<u;i++)C.b(X+(((i*613+31)%1000)/1000-.5)*w,Y-40-((i*97)%(120+u*30)),54+u*13,W[i%3],.04+i*.05,10+u,.32);
 C.sh(X,Y,200+u*95,c,.08,.5,12+u*3);if(t>=6)C.cir(C.x,Y,90+u*34,c,6+u,.8,0);if(t>=7)C.cir(X,Y-120,110+u*22,'#ffffff',8,.75,.06,1).sh(X,Y,160+u*70,'#ffffff',.2,.5,10+u);
 if(t>=8)for(let i=0;i<u-1;i++){const s=i%2?1:-1,y=Y-70-i*62;C.a(.04+i*.06,.36,k=>comet(X-s*620+s*1240*k,y+k*70,s>0?.06:Math.PI-.06,1.5,W[i%3],'star'))}
 if(t>=9)C.fl(LT(c,.5),.2,.06,.3).quake(.2,.1);
 if(t>=10){for(let i=0;i<8;i++){const a=i*.785;C.a(.05,.6,k=>{const r=80+eo(k)*380;cx.globalAlpha*=1-k;mB(q.mo,X+Math.cos(a+k*2)*r,Y-120+Math.sin(a+k*2)*r*.6,.85,a+k*4,k,C.d)})}C.fl('#ffffff',.3,.12,.35).sh(X,Y,900,W[2],.14,.6,30).quake(.32,.16)}
 C.p({k:'star',c:W,n:8+u*7,x:X,y:Y-60,w:w*.7,v:[80,260+u*70],l:.9})}
