/* ===== v253 星詠み：星・彗星・惑星・銀河・黒い星・天球儀・蠍・星の弾8種。弾は先が(0,0)で右向き ===== */
globalThis.HY=(()=>{const D=DT,{O,cl,hh,mx,pg,el,ln,al,loc,star,plate,gem}=D,W='#ffffff',PI=Math.PI;
const PAL=[0,0,
{g:['#3a5ad0','#8ab4ff','#f0f6ff'],s:'#ffe46a'},
{g:['#6a3ad0','#c08aff','#f8eaff'],s:'#ffd0ff'},
{g:['#1a8a9a','#6ae8e0','#f0ffff'],s:'#ffe08a'},
{g:['#a02a9a','#ff7ae0','#fff0fc'],s:'#8ae0ff'},
{g:['#2a3ab8','#7a9aff','#eef2ff'],s:'#ffe46a'},
{g:['#c04a2a','#ffa86a','#fff2e0'],s:'#ff9ad0'},
{g:['#b08a1a','#ffd84a','#fffbe0'],s:'#ffffff'},
{g:['#b01a1a','#ff6a4a','#ffeee0'],s:'#ffd84a'},
{g:['#3a9a5a','#a8f0a0','#ffffff'],s:'#ffe46a'}];
const both=f=>{f();cx.save();cx.scale(1,-1);f();cx.restore()};
/* 五つの角の星：面を明暗でぬり分ける */
const st5=(x,y,r,c='#ffe46a',a=-PI/2,q=.44)=>{const P=[];for(let i=0;i<10;i++){const b=a+i*PI/5,z=i%2?r*q:r;P.push([x+Math.cos(b)*z,y+Math.sin(b)*z])}pg(O,P,Math.max(1.2,r*.12),O);pg(c,P);for(let i=0;i<5;i++){const t=P[i*2],l=P[(i*2+9)%10],rr=P[i*2+1];pg(mx(c,W,.55),[[x,y],l,t]);pg(mx(c,'#a0501a',.28),[[x,y],t,rr])}el(W,x-r*.1,y-r*.12,r*.1,r*.08)};
/* 小さなきらめき */
const tw=(x,y,r,c,a=0)=>{star(x,y,r,c,a,4,.18);star(x,y,r*.5,W,a+.78,4,.3)};
/* 黒い星：まわる光の輪つき */
const bhole=(x,y,r,T=0,g=['#c04a2a','#ffa86a','#fff2e0'])=>{D.glow(x,y,r*2.6,r*2.6,g[0],g[1]);cx.save();cx.translate(x,y);cx.rotate(-.35);for(const[w,c,z]of[[r*.5,g[0],2.1],[r*.3,g[1],2.05],[r*.12,W,2]]){cx.beginPath();cx.ellipse(0,0,r*z,r*z*.3,0,PI,2*PI);cx.strokeStyle=c;cx.lineWidth=w;cx.stroke()}cx.restore();el(g[1],x,y,r*1.2,r*1.2);el(W,x,y,r*1.1,r*1.1);el('#05030c',x,y,r,r);el('#160a2c',x-r*.25,y-r*.25,r*.5,r*.46);cx.save();cx.translate(x,y);cx.rotate(-.35);for(const[w,c,z]of[[r*.5,g[0],2.1],[r*.3,g[1],2.05],[r*.12,W,2]]){cx.beginPath();cx.ellipse(0,0,r*z,r*z*.3,0,0,PI);cx.strokeStyle=c;cx.lineWidth=w;cx.stroke()}for(let i=0;i<6;i++){const a=T*5+i*1.047;el(W,Math.cos(a)*r*2.05,Math.sin(a)*r*.62,r*.09,r*.06)}cx.restore()};
/* 惑星 */
const PLN={saturn:['#e8c878',['#c8a050','#f4dc9a','#b88a40','#f0d48a'],'#d8b870'],jup:['#e0a870',['#b86a3a','#f4d0a0','#c88050','#f0c090'],0],mars:['#d8603a',['#b84a2a','#e88a5a'],0],earth:['#3a8ae0',[],0],venus:['#f0d890',['#e0b860','#fff0c0'],0],merc:['#a8a8b0',['#88889a'],0],uran:['#8ae0e0',['#6ac8d0','#c8f8f8'],'#c8f8f8'],nept:['#4a6ae0',['#3a50c0','#7a9aff'],0],sun:['#ffb02a',['#ff8a1a','#ffd84a'],0]};
const planetD=k=>{const[c,B,rg]=PLN[k],r=40;if(k==='sun'){for(let i=0;i<16;i++){const a=i*.3927,z=i%2?58:50;pg(O,[[Math.cos(a-.13)*41,Math.sin(a-.13)*41],[Math.cos(a)*(z+2),Math.sin(a)*(z+2)],[Math.cos(a+.13)*41,Math.sin(a+.13)*41]],2.4,O);pg(i%2?'#ffd84a':'#ff8a1a',[[Math.cos(a-.13)*41,Math.sin(a-.13)*41],[Math.cos(a)*z,Math.sin(a)*z],[Math.cos(a+.13)*41,Math.sin(a+.13)*41]])}}
 const ring=(a0,a1)=>{if(!rg)return;cx.save();cx.rotate(-.3);for(const[w,cc,z]of[[13,O,1.78],[10,rg,1.78],[3,mx(rg,O,.4),1.72],[2.4,mx(rg,W,.5),1.9]]){cx.beginPath();cx.ellipse(0,0,r*z,r*z*.3,0,a0,a1);cx.strokeStyle=cc;cx.lineWidth=w;cx.stroke()}cx.restore()};ring(PI,2*PI);
 el(O,0,0,r+2.4,r+2.4);el(c,0,0,r,r);cx.save();cx.beginPath();cx.arc(0,0,r,0,7);cx.clip();B.forEach((b,i)=>{const y=-r+ (i+.6)*2*r/(B.length+.4);el(b,(hh(i)-.5)*10,y,r*1.3,r*(.1+hh(i,2)*.08))});if(k==='earth'){for(const[x,y,a,b]of[[-14,-12,15,11],[-22,6,8,12],[14,8,13,9],[20,-18,9,6],[2,26,10,5]]){el('#2a7a3a',x+1,y+1,a,b);el('#5ac86a',x,y,a*.9,b*.86)}for(const[x,y,a]of[[-4,-26,16],[10,-4,12],[-18,18,12]])el('rgba(255,255,255,.8)',x,y,a,3)}if(k==='jup'){el(O,14,10,9,6);el('#c84a2a',14,10,7.6,4.8);el('#f08a5a',13,9,4,2.4)}if(k==='mars'||k==='merc')for(const[x,y,s]of[[-12,-8,7],[10,12,6],[14,-16,4],[-18,16,4]]){el(mx(c,O,.3),x,y,s,s*.8);el(mx(c,W,.2),x-1,y-1,s*.6,s*.5)}if(k==='sun')for(let i=0;i<7;i++)el('#ffd84a',(hh(i)-.5)*60,(hh(i,2)-.5)*60,9,6);
 cx.globalAlpha=.4;el('#10082a',16,18,r*1.02,r*1.02);cx.globalAlpha=.4;el(W,-12,-14,r*.62,r*.56);cx.globalAlpha=1;el(c,0,0,0,0);cx.restore();el(W,-17,-19,6,4);ring(0,PI)};
const planet=(k,x,y,r=40,a=0)=>{cx.save();cx.translate(x,y);cx.rotate(a);cx.scale(r/40,r/40);D.draw(D.spr('hypl'+k,[-80,-62,80,62],2.2,()=>planetD(k)));cx.restore()};
/* 銀河：うずの腕を点で描く */
const galD=c=>{for(let p=0;p<3;p++)for(let a=0;a<2;a++)for(let i=0;i<70;i++){const t=i/70,an=a*PI+t*5.4,r=6+t*92,s=(1-t)*10+3,x=Math.cos(an)*r+(hh(i,a)-.5)*5,y=Math.sin(an)*r+(hh(i,a+2)-.5)*5;if(p===0)el(mx(c[0],'#0c0830',.4),x,y,s+2.4,s+2.4);else if(p===1)el(i%3?c[1]:c[0],x,y,s,s);else if(i%2)el(c[2],x-s*.2,y-s*.2,s*.5,s*.5)}for(let i=0;i<60;i++){const t=hh(i,5),an=(i%2)*PI+t*5.4+(hh(i,6)-.5)*.9,r=10+t*90;tw(Math.cos(an)*r,Math.sin(an)*r,2.4+hh(i,7)*3.4,i%4?W:'#ffe46a',i)}el(c[1],0,0,20,20);el(c[2],0,0,15,15);el(W,0,0,9,9)};
const galaxy=(x,y,r,a,c,sq=.5,key='a')=>{cx.save();cx.translate(x,y);cx.scale(r/100,r/100*sq);cx.rotate(a);D.draw(D.spr('hyga'+key,[-106,-106,106,106],2.1,()=>galD(c)));cx.restore()};
/* 彗星：頭は(x,y)、尾は a の逆へ */
const comet=(x,y,a,L,r,g)=>loc(x,y,a,()=>{for(const[w,c,l]of[[r*1.9,g[0],1],[r*1.3,g[1],.86],[r*.7,g[2],.7],[r*.3,W,.5]])pg(c,[[r*.4,-w*.5],[-L*l*.4,-w*.42],[-L*l,0],[-L*l*.4,w*.42],[r*.4,w*.5]]);for(let i=0;i<5;i++){const u=hh(i,Math.abs(x|0)%7);tw(-L*(.2+u*.7),(hh(i,2)-.5)*r*2.4,r*.36,W,i)}el(O,0,0,r+1.6,r+1.6);el(g[1],0,0,r,r);el(g[2],-r*.15,-r*.15,r*.72,r*.72);el(W,-r*.28,-r*.3,r*.36,r*.32)});
/* 天球儀の輪 */
const armil=(x,y,r,T,sq=1)=>{cx.save();cx.translate(x,y);cx.scale(1,sq);const B='#e0b04a';for(let i=0;i<4;i++){const a=T*(1+i*.4)+i*.8,k=Math.abs(Math.cos(a))*.9+.1;cx.save();cx.rotate(i*.785+T*.3);for(const[w,c]of[[7,O],[4.4,i%2?B:'#f4dc8a'],[1.4,'#fff6d0']]){cx.beginPath();cx.ellipse(0,0,r*(1-i*.05),r*(1-i*.05)*k,0,0,7);cx.strokeStyle=c;cx.lineWidth=w;cx.stroke()}for(let j=0;j<4;j++){const b=j*PI/2+T;el(O,Math.cos(b)*r*(1-i*.05),Math.sin(b)*r*(1-i*.05)*k,4,4);el('#6ae8e0',Math.cos(b)*r*(1-i*.05),Math.sin(b)*r*(1-i*.05)*k,2.6,2.6)}cx.restore()}ln([[-r*1.1,r*.3],[r*1.1,-r*.3]],O,5);ln([[-r*1.1,r*.3],[r*1.1,-r*.3]],B,2.6);cx.restore();st5(x,y,r*.22,'#ffe46a',T*2)};
/* 星の弾8種 */
const AR={
lance:p=>{plate([[-84,-2.4],[-34,-3.4],[-34,3.4],[-84,2.4]],mx(p.g[1],W,.25),1.3);ln([[-82,0],[-36,0]],W,.9);for(const x of[-72,-58])el(null,x,0,2.2,6.5,1.4,p.g[0]);st5(-26,0,10,'#ffe46a',0);plate([[12,0],[-4,-6.5],[-16,-3.4],[-16,3.4],[-4,6.5]],p.g[2],1.5);pg(W,[[9,-.5],[-4,-5],[-13,-2.6]]);ln([[10,0],[-14,0]],p.g[0],.8);both(()=>plate([[-84,-2],[-94,-9],[-80,-7]],p.g[1],1))},
zodiac:p=>{plate([[-70,-1.8],[-30,-2.6],[-30,2.6],[-70,1.8]],'#fff0fc',1.2);ln([[-68,0],[-32,0]],p.g[1],1);el(null,-28,0,5,15,2.6,O);el(null,-28,0,5,15,1.4,'#ffe46a');for(let i=0;i<12;i++){const a=i*.5236;el(i%3?W:p.s,-28+Math.cos(a)*5,Math.sin(a)*15,1.5,1.5)}st5(-10,0,9,p.s,0);plate([[8,0],[0,-3.6],[-2,0],[0,3.6]],W,1);both(()=>plate([[-70,-1.5],[-80,-8],[-64,-6]],p.g[1],1))},
scorp:p=>{const C='#c8387a',C2='#ff8ab8';for(let i=0;i<5;i++){const x=-96+i*17,h=9-i*1.1;plate([[x,-h],[x+15,-h*.9],[x+17,0],[x+15,h*.9],[x,h]],i%2?C:mx(C,W,.15),1.4);ln([[x+4,-h*.7],[x+4,h*.7]],mx(C,O,.4),.9)}plate([[-12,-5.4],[-2,-3],[12,0],[-2,3],[-12,5.4]],'#fff0f6',1.5);pg(W,[[9,-.4],[-2,-2.2],[-10,-4]]);ln([[10,0],[-10,0]],C,.8);el(O,-13,0,5.4,6.4);el(C2,-13,0,4.2,5.2);both(()=>{plate([[-96,-4],[-108,-12],[-100,-20],[-92,-14],[-98,-10],[-90,-6]],C,1.2)});const S=[[-88,-3],[-70,2],[-54,-2],[-37,1],[-20,-1],[4,0]];ln(S,'rgba(255,255,255,.75)',.8);for(const[x,y]of S)tw(x,y,3.4,'#ffe46a',x)},
red:p=>{for(let i=0;i<10;i++){const a=PI+(i-4.5)*.3,l=22+hh(i)*12;pg(i%2?'#ff9a3a':'#ff5a2a',[[-12+Math.cos(a-.2)*11,Math.sin(a-.2)*11],[-12+Math.cos(a)*l,Math.sin(a)*l],[-12+Math.cos(a+.2)*11,Math.sin(a+.2)*11]],1.2,O)}el(O,-12,0,13.4,13.4);el('#c8201a',-12,0,12,12);el('#ff5a3a',-13,-1,9.6,9.6);el('#ffb06a',-15,-3,5,4.6);for(const[x,y,s]of[[-6,4,2.6],[-16,6,2],[-9,-6,1.6]])el('#8a0a0a',x,y,s,s*.8);el(W,-17,-5,1.6,1.4)},
seed:p=>{const R=[[-22,2],[-30,5],[-37,1],[-44,4]];ln(R,O,2.4);ln(R,'#fff4dc',1.2);st5(-11,0,12,'#ffe46a',0);ln([[-11,-10],[-11,-17]],O,2.6);ln([[-11,-10],[-11,-17]],'#7ad05a',1.4);SE.leaf(-11,-17,-2.3,11,'#7ad05a');SE.leaf(-11,-17,-.84,11,'#a8f0a0');el(O,-14,1,1.3,1.6);el(O,-8,1,1.3,1.6);ln([[-13,5],[-11,6.4],[-9,5]],O,.9)}};
const arS=(k,t,z=1)=>{const q=z>1.6?3:1.8;return D.spr('hya'+k+t+'_'+q,[-112,-30,18,30],q,()=>AR[k](PAL[t]))};
return{PAL,st5,tw,bhole,planet,PLN,galaxy,comet,armil,arS,AR}})();
