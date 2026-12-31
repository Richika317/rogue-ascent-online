for(let t=4;t<11;t++)SK7['omo'+t+(t<6?'e':'c')].md=t;
for(const k of['gza','gzb','gzl','gzt','gzo'])AN7[k]=()=>()=>{};
/* ===== v284 重力の魔女：技のアイコンの絵 ===== */
{const D=DT,{O,pg,el,ln,al,loc,star,mx,hh}=D,W='#ffffff',PI=Math.PI,{PAL,item,thing,orb,well,para,KIT}=GV;
const ar=(x,y,s,g,v=1)=>loc(x,y,v>0?0:PI,()=>{pg(g[1],[[-s*.36,-s],[s*.36,-s],[s*.36,0],[s*.86,0],[0,s],[-s*.86,0],[-s*.36,0]],4,O);pg(W,[[-s*.12,-s*.86],[s*.1,-s*.86],[s*.1,.1*s],[-s*.12,.1*s]])});
for(let t=2;t<11;t++){const g=PAL[t].g;Object.assign(MO,{
['xoa'+t]:()=>{well(0,42,78,30,0,t,2.200);for(const s of[-1,1])ar(s*56,-18,24,g);item(t,0,0,-22,50,.1)},
['xob'+t]:()=>{for(const r of[76,60]){el(null,0,0,r,r*.92,8,O);el(null,0,0,r,r*.92,4,r>70?g[1]:g[2])}for(let i=0;i<6;i++){const a=i*PI/3+.3;item(t,i,Math.cos(a)*62,Math.sin(a)*57,21,a)}orb(0,0,30,.3,t)},
['xol'+t]:()=>{for(let i=0;i<4;i++){const x=-62+i*42,r=17+i*6;ln([[x,46],[x,-60]],O,9);ln([[x,46],[x,-60]],g[1],4);item(t,i,x,30-i*5,r,i*.2)}pg(g[2],[[-74,56],[52,56],[52,44],[82,62],[52,80],[52,68],[-74,68]],5,O)},
['xoe'+t]:()=>{for(const[r,w]of[[74,4],[56,2.500]]){el(null,0,0,r,r,w+5,O);el(null,0,0,r,r,w,g[1])}for(let i=0;i<4;i++)loc(0,0,i*PI/2,()=>pg(W,[[0,-40],[-10,-62],[10,-62]],3.500,O));orb(0,0,34,0,t);item(t,0,46,-44,27,.3)},
['xou'+t]:()=>{for(let i=0;i<18;i++)loc(0,0,i*PI/9,()=>pg(i%2?g[1]:g[2],[[-6,-44],[0,-86],[6,-44]],2,O));for(let i=0;i<8;i++){const a=i*PI/4+.4;item(t,i,Math.cos(a)*60,Math.sin(a)*60,17,a)}orb(0,0,38,.6,t);item(t,0,0,0,25,0)}})}
Object.assign(MO,{
xoride:()=>{para(2,0,58,1.150,.18);for(const s of[-1,1])for(let i=0;i<2;i++)ln([[s*(48+i*16),62-i*8],[s*(48+i*16),26-i*8]],W,5)},
xoward:()=>{const P=[[0,-62],[52,-44],[46,20],[0,64],[-46,20],[-52,-44]];pg('#7a4ac0',P,7,O);pg('#b07aff',P.map(([x,y])=>[x*.8,y*.8]));pg('#5a2a9a',[[0,-50],[42,-35],[37,16],[0,51]]);cx.save();cx.scale(1.150,1.150);GV.IT.weight();cx.restore()},
xobook:()=>{cx.save();cx.scale(2.100,2.100);GV.IT.book();cx.restore();cx.save();cx.translate(44,-40);cx.scale(.9,.9);GV.IT.apple();cx.restore()},
xosig:()=>{para(2,-8,56,1.250,-.2);star(48,-44,18,'#ffe08a',.2,5,.45);star(52,18,12,W,0,4,.3);star(-58,-50,11,W,0,4,.3)}})}
