/* ===== v252 魔弓士：月の矢11種・月・三日月・月の木・兎・舟・すすき・月見草。矢は先が(0,0)で右向き ===== */
globalThis.MK=(()=>{const D=DT,{O,cl,hh,mx,pg,el,ln,al,loc,star,plate,gem}=D,W='#ffffff',PI=Math.PI;
/* g 光[濃,中,明] / m 月の色 */
const PAL=[0,0,
{g:['#3a7ac8','#a8d8ff','#f4fbff'],m:'#eaf4ff'},
{g:['#7a4ad0','#c8a8ff','#f8f0ff'],m:'#f4eaff'},
{g:['#b08a1a','#ffe68a','#fffbe0'],m:'#fff4c0'},
{g:['#4a5ad0','#b0bcff','#f4f4ff'],m:'#e8ecff'},
{g:['#a88a3a','#fff0b0','#ffffff'],m:'#fffbe8'},
{g:['#b0401a','#ffa85a','#fff0d8'],m:'#ffd8a0'},
{g:['#1a7aa8','#7ae0f0','#f0ffff'],m:'#dffbff'},
{g:['#4a2a90','#b08aff','#f0e8ff'],m:'#d8c8ff'},
{g:['#4a4a5a','#d8d8e8','#ffffff'],m:'#ffffff'}];
const RB=['#ff5a5a','#ffa03a','#ffe04a','#5ae06a','#4ac8ff','#5a7aff','#b06aff'];
const both=f=>{f();cx.save();cx.scale(1,-1);f();cx.restore()};
/* 満月：くぼみつき */
const moon=(x,y,r,c='#fff4c0')=>{const w=Math.max(1.4,r*.035);el(O,x,y,r+w,r+w);el(mx(c,'#7a6a5a',.38),x,y,r,r);el(c,x-r*.04,y-r*.04,r*.94,r*.94);el(mx(c,W,.6),x-r*.2,y-r*.22,r*.66,r*.62);for(const[a,b,s]of[[.32,-.2,.2],[-.36,.3,.16],[.1,.48,.12],[-.48,-.24,.1],[.52,.26,.09],[-.04,-.52,.08],[.02,.04,.07]]){el(mx(c,'#6a5a8a',.34),x+a*r,y+b*r,s*r,s*r*.9);el(mx(c,'#6a5a8a',.13),x+a*r-s*r*.16,y+b*r-s*r*.16,s*r*.72,s*r*.62)}el(W,x-r*.46,y-r*.5,r*.1,r*.07)};
const mo=(x,y,r,c='#fff4c0')=>{cx.save();cx.translate(x,y);cx.scale(r/100,r/100);D.draw(D.spr('mkmo'+c,[-106,-106,106,106],2.1,()=>moon(0,0,100,c)));cx.restore()};
/* 三日月：ふくらみが右。t＝細さ */
const cresP=(r,t=.5)=>{const P=[],N=14,c0=-t*r,ri=Math.hypot(-.416*r-c0,.909*r),b0=Math.atan2(.909*r,-.416*r-c0);for(let i=0;i<=N;i++){const b=-2+i*4/N;P.push([Math.cos(b)*r,Math.sin(b)*r])}for(let i=N;i>=0;i--){const b=-b0+i*2*b0/N;P.push([c0+Math.cos(b)*ri,Math.sin(b)*ri])}return P};
const cres=(x,y,r,a,c,t=.5)=>loc(x,y,a,()=>{const P=cresP(r,t);pg(O,P,Math.max(1.3,r*.08),O);pg(c,P);const H=[],S=[];for(let i=0;i<=10;i++){const b=-1.5+i*.3;H.push([Math.cos(b)*r*.9,Math.sin(b)*r*.9]);S.push([-t*r*.86+Math.cos(b*.8)*r*.82,Math.sin(b*.8)*r*.8])}ln(H,mx(c,W,.75),Math.max(.7,r*.09));ln(S.slice(2,9),mx(c,'#4a3a8a',.3),Math.max(.5,r*.05))});
/* 月の満ち欠け：p＝0新月〜.5満月〜1 */
const phase=(x,y,r,p,c='#fff4c0')=>{el(O,x,y,r+1.6,r+1.6);el('#2a2244',x,y,r,r);cx.save();cx.beginPath();cx.arc(x,y,r,0,7);cx.clip();const k=Math.cos(p*2*PI),s=p<.5?1:-1;cx.beginPath();cx.arc(x,y,r,-PI/2,PI/2,s<0);cx.ellipse(x,y,Math.abs(k)*r,r,0,PI/2,-PI/2,s>0===k>0);cx.fillStyle=c;cx.fill();el(mx(c,'#6a5a8a',.3),x+s*r*.4,y-r*.2,r*.16,r*.14);el(mx(c,'#6a5a8a',.3),x+s*r*.2,y+r*.4,r*.12,r*.1);cx.restore();el(null,x,y,r,r,1.2,mx(c,W,.5))};
/* しずく */
const drop=(x,y,r,c)=>{const P=[[x,y-r*2],[x+r*.5,y-r*.9],[x+r*.94,y-r*.1],[x+r*.8,y+r*.6],[x,y+r],[x-r*.8,y+r*.6],[x-r*.94,y-r*.1],[x-r*.5,y-r*.9]];pg(O,P,Math.max(1.3,r*.1),O);pg(c,P);el(mx(c,W,.7),x-r*.3,y+r*.05,r*.3,r*.46);el(W,x-r*.36,y-r*.16,r*.12,r*.18)};
/* 月見草：4枚の花びら */
const prim=(x,y,r,a=0,c='#fff08a')=>{for(let i=0;i<4;i++)loc(x,y,a+i*PI/2,()=>{const P=[[0,0],[r*.5,-r*.5],[r*.9,-r*.42],[r*.86,-r*.1],[r,0],[r*.86,r*.1],[r*.9,r*.42],[r*.5,r*.5]];pg(O,P,Math.max(1,r*.1),O);pg(c,P);pg(mx(c,W,.6),[[r*.1,0],[r*.5,-r*.36],[r*.8,-r*.3],[r*.6,0]]);ln([[r*.1,0],[r*.7,0]],mx(c,'#c88a1a',.4),.6)});el('#e0a02a',x,y,r*.2,r*.2);for(let i=0;i<4;i++){const b=a+.78+i*PI/2;el('#fff8d0',x+Math.cos(b)*r*.26,y+Math.sin(b)*r*.26,r*.07,r*.07)}};
/* すすき：根もと(x,y)、高さ H、かたむき s */
const susuki=(x,y,H,s,c='#f4e8c0')=>{const P=[];for(let i=0;i<=8;i++){const v=i/8;P.push([x+s*v*v*H*.32,y-H*v])}ln(P,O,5.5);ln(P,'#c8b868',3);for(let j=0;j<3;j++){const L=[];for(let i=0;i<=5;i++){const v=i/5;L.push([x+(j-1)*v*H*.16+s*v*v*H*.1,y-H*.46*v])}ln(L,O,4.4);ln(L,'#9aaa4a',2.4)}const[tx,ty]=P[8],Q=[[0,0],[.06,-.035],[.15,-.03],[.24,.03],[.3,.13],[.31,.2],[.24,.15],[.15,.1],[.07,.07]].map(([a,b])=>[tx+s*a*H,ty+b*H]);pg(O,Q,3.6,O);pg(c,Q);pg('#ffffff',[Q[0],Q[1],Q[2],Q[3],[tx+s*.17*H,ty+.04*H],[tx+s*.07*H,ty+.02*H]]);for(let i=0;i<7;i++){const v=i/6;ln([[tx+s*(.03+v*.2)*H,ty+(.02+v*.08)*H],[tx+s*(.07+v*.21)*H,ty+(.05+v*.12)*H]],'#c8b070',1.1)}};
/* 矢11種 */
const AR={
moon:p=>{D.shaft([[-66,0],[-48,0],[-30,0],[-14,0]],1.4,'#dfe8f6',{ring:[[.2,p.g[1]],[.8,p.g[1]]]});SE.leaf(-70,0,-.5,16,'#7ad0a0');SE.leaf(-70,0,.5,16,'#7ad0a0');cres(-8,0,10,0,p.m,.55);el(p.g[1],-16,0,2,2)},
prism:(p,c)=>{plate([[4,0],[-10,-6],[-44,-4],[-56,0],[-44,4],[-10,6]],c,1.4);pg(mx(c,W,.7),[[2,-.5],[-10,-4.6],[-42,-3],[-20,-1]]);ln([[2,0],[-54,0]],mx(c,O,.35),.8);for(const x of[-22,-34])ln([[x,-4.6],[x+4,0],[x,4.6]],mx(c,W,.5),.7);both(()=>plate([[-52,-1],[-66,-8],[-58,-1]],mx(c,W,.4),1))},
pierce:p=>{plate([[-86,-2.2],[-20,-3.2],[-20,3.2],[-86,2.2]],mx(p.g[1],W,.3),1.3);ln([[-84,0],[-22,0]],W,1);for(const x of[-70,-54,-38])el(null,x,0,2.4,7.5,1.6,p.g[0]);for(const x of[-70,-54,-38])el(null,x,0,2.4,7.5,.7,p.g[2]);gem(-24,0,4,p.g[1]);plate([[12,0],[-6,-7.5],[-20,-4],[-20,4],[-6,7.5]],p.m,1.5);pg(W,[[9,-.5],[-6,-5.8],[-17,-3]]);ln([[10,0],[-18,0]],p.g[0],.8);both(()=>cres(-88,-5,7,-2.2,p.m,.6))},
tmoon:p=>{D.shaft([[-60,0],[-44,0],[-30,0],[-20,0]],1.4,'#f0e0a0',{ring:[[.3,'#ffd84a']]});both(()=>plate([[-60,-1],[-72,-8],[-56,-7],[-50,-1]],p.g[1],1));moon(-12,0,8,p.m);plate([[5,0],[-3,-3.6],[-5,0],[-3,3.6]],W,1)},
cres:p=>{cres(-15,0,16,0,p.m,.5);for(const y of[-11,11])star(-30,y*.9,3.2,p.g[2],.3,4,.25)},
full:p=>{D.shaft([[-70,0],[-52,0],[-38,0],[-26,0]],1.6,'#f6ecc0',{ring:[[.2,'#ffd84a'],[.7,'#ffd84a']]});both(()=>{plate([[-70,-1],[-84,-10],[-66,-9],[-58,-1]],'#fff0b0',1.1);plate([[-26,-3],[-32,-11],[-22,-8]],'#ffd84a',.9)});moon(-13,0,11.5,p.m);el(null,-13,0,14.5,14.5,1,'#ffd84a');plate([[8,0],[-1,-4],[-3,0],[-1,4]],W,1.1)},
fang:p=>{const P=[[8,0],[-8,-6],[-30,-12],[-56,-10],[-74,-2],[-52,-3],[-30,-1],[-10,3]];pg(O,P,2.6,O);pg(p.m,P);pg(W,[[6,-.4],[-8,-5],[-30,-10.4],[-50,-9],[-30,-6],[-10,-1.6]]);ln([[-70,-2.4],[-30,-.6],[4,.6]],p.g[0],1);for(const x of[-58,-44])star(x,6,3,p.g[1],.4,4,.25)},
needle:p=>{plate([[10,0],[-10,-2.6],[-70,-2.2],[-78,0],[-70,2.2],[-10,2.6]],'#eef4fa',1.3);ln([[6,-.5],[-68,-1]],W,.9);el(O,-70,0,3.6,1.6);el(p.g[1],-70,0,2.4,.8);ln([[-10,2],[-66,1.6]],'#9aa8b8',.6)},
newm:p=>{D.shaft([[-70,0],[-52,0],[-38,0],[-28,0]],1.3,'#6a5a9a',{});both(()=>plate([[-70,-1],[-82,-8],[-66,-7],[-60,-1]],'#4a3a7a',1));el(O,-14,0,12.6,12.6);el('#1a1030',-14,0,11.4,11.4);el('#2a1c48',-16,-2,7,6.4);el(null,-14,0,11.4,11.4,1.6,p.g[1]);ln([[-14+Math.cos(-.9)*11.4,Math.sin(-.9)*11.4],[-14+Math.cos(-.3)*11.4,Math.sin(-.3)*11.4]],W,1.6);plate([[6,0],[-2,-3.4],[-4,0],[-2,3.4]],p.g[2],1)},
brush:p=>{const P=cresP(20,.42).map(([x,y])=>[x-18,y]);pg(O,P,3.4,O);pg(W,P);for(let i=0;i<9;i++){const b=-1.7+i*.42,r0=14+hh(i)*4;ln([[-18+Math.cos(b)*r0,Math.sin(b)*r0],[-18+Math.cos(b+.34)*r0,Math.sin(b+.34)*r0]],i%3?'#c8c8d8':'#8a8a9a',.8+hh(i,2))}for(let i=0;i<5;i++){const y=17+i*1.4;ln([[-30-i*3,-y+2],[-38-i*5,-y-3-i]],O,1.4-i*.2);ln([[-30-i*3,y-2],[-40-i*4,y+2+i]],O,1.2-i*.2)}el(O,-44,-23,1.6,1.6);el(O,-50,22,1.2,1.2)}};
const arS=(k,t,z=1,c)=>{const q=z>1.6?3:1.8;return D.spr('mka'+k+t+(c||'')+'_'+q,[-98,-28,18,28],q,()=>AR[k](PAL[t],c))};
const IT={
/* 月兎：右向き。0＝のびて跳ぶ、1＝ちぢむ */
rab0:()=>IT.rab(0),rab1:()=>IT.rab(1),
rab:f=>{const L=f?0:6,B='#fffaf2';for(const[x,y,a]of f?[[-14,8,.2],[10,9,-.1]]:[[-22,4,.9],[18,6,-.9]]){loc(x,y,a,()=>{el(O,0,0,8.5,4.4);el(B,0,0,7.2,3.2)})}el(O,-19-L,-4,6,6);el(W,-19-L,-4,4.8,4.8);el(O,-2,-3,17+L,11.5-L*.3);el(B,-2,-3,15.6+L,10.2-L*.3);el(W,-5,-6,10+L,5);el(O,15+L,-11,9.6,8.6);el(B,15+L,-11,8.4,7.4);for(const[a,r]of[[-1.9,0],[-1.5,3]]){loc(13+L+r,-17,a,()=>{const P=[[0,-3],[14,-4.4],[21,0],[14,4],[0,3]];pg(O,P,2.4,O);pg(B,P);pg('#ffb4c8',[[3,-1.2],[13,-2.2],[17,0],[13,1.8],[3,1.2]])})}el(O,18.5+L,-12,1.7,2);el('#e0284a',18.5+L,-12,1.1,1.4);el(W,18+L,-12.6,.5,.5);el('#ffb4c8',23+L,-9,1.3,1);el('#ffd0dc',14+L,-7.6,2.2,1.4)},
/* 月の舟：三日月を横にした舟 */
boat:()=>{const P=cresP(100,.34);cx.save();cx.rotate(PI/2);pg(O,P,5,O);pg('#ffe68a',P);const H=[];for(let i=0;i<=12;i++){const b=-1.6+i*.267;H.push([Math.cos(b)*91,Math.sin(b)*91])}ln(H,'#fffbe0',7);ln(H.map(([x,y])=>[x*.86,y*.86]),'#e0b03a',3);for(let i=0;i<7;i++){const b=-1.3+i*.43;el('#c89a2a',Math.cos(b)*80,Math.sin(b)*80,3,3)}cx.restore();ln([[0,54],[0,-34]],O,5);ln([[0,54],[0,-34]],'#c8a070',2.6);plate([[3,-32],[52,8],[3,22]],'#f4fbff',2);pg('#a8d8ff',[[6,-20],[40,8],[6,16]]);ln([[3,-6],[46,6]],'#7ab0e0',1);el(O,-22,46,8,10);el('#ffd84a',-22,46,6.4,8.4);el('#fff8c0',-23.5,44,3,4.4);ln([[-22,36],[-22,30]],O,2)},
/* 月の木：白い幹と、光る葉 */
tgold:()=>IT.tree(['#8a6a1a','#e0b83a','#fff0a0'],'#fff8c0'),tsilver:()=>IT.tree(['#3a4aa8','#8a9cf0','#dfe6ff'],'#ffffff'),
tree:(c,lt)=>{const T=[[-26,2],[-13,-26],[-9,-150],[-22,-250],[-14,-254],[-3,-200],[0,-290],[4,-200],[16,-256],[24,-250],[9,-150],[13,-26],[28,2],[12,-5],[0,0],[-12,-5]];plate(T,'#e8e4f0',2.4);for(let i=0;i<8;i++){const y=-20-i*30;ln([[-9,y],[0,y-8],[9,y-3]],'#9a94b8',1.1)}el(O,-1,-110,4.4,7);el('#4a4468',-1,-110,3.2,5.6);const B=[];for(let i=0;i<26;i++){const v=hh(i,3),a=hh(i,4)*6.283,lvl=i%4;B.push([Math.cos(a)*(34+lvl*22)*(.4+v*.6),-390+lvl*56+Math.sin(a)*22,24+lvl*5+hh(i,5)*10])}B.sort((p,q)=>p[1]-q[1]);for(const[x,y,r]of B)el(O,x,y,r+2.6,r*.78+2.6);for(const[x,y,r]of B)el(c[0],x,y,r,r*.78);for(const[x,y,r]of B)el(c[1],x-r*.1,y-r*.14,r*.8,r*.58);for(const[x,y,r]of B)el(c[2],x-r*.26,y-r*.3,r*.4,r*.24);for(let i=0;i<18;i++){const a=hh(i,9)*6.283,lvl=i%4,x=Math.cos(a)*(30+lvl*22)*hh(i,8),y=-390+lvl*56+Math.sin(a)*20;el(O,x,y,3.6,3.6);el(lt,x,y,2.6,2.6);ln([[x,y-9],[x,y-4]],O,1)}}};
const IB={rab0:[-40,-44,44,18],rab1:[-40,-44,44,18],boat:[-112,-44,112,112],tgold:[-140,-446,140,10],tsilver:[-140,-446,140,10]};
const itS=(k,q=1.8)=>D.spr('mki'+k+q,IB[k],q,IT[k]);
const it=(k,x,y,z=1,r=0,q)=>{cx.save();cx.translate(x,y);cx.rotate(r);cx.scale(z,z);D.draw(itS(k,q||(z>1.6?2.4:1.8)));cx.restore()};
return{PAL,RB,moon,mo,cres,cresP,phase,drop,prim,susuki,arS,it,itS,AR,IT}})();
