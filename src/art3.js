let TBG=null;const TLOOK={hair:'#efd58c',col:'#5a2434',cape:'#a02438',wpn:'sword',wl:6,skin:'#ffe4d0',hs:0,fc:0,leg:'#3a2c3c',shoe:'#4a3440',glove:null,hat:null,hl:0};
function drawTitleBG(t){
 const W=VW,H=VH,mx=W*.86,my=H*.17;if(!TBG||TBG.lw!==Math.ceil(W))TBG=cvs(Math.ceil(W),H,1.5,()=>{const r=rng(77);
  cx.fillStyle=LG(0,H,'#0c1238','#1e2a6c','#5a4c94','#b487b4');cx.fillRect(0,0,W,H);
  for(let i=0;i<150;i++){const a=r();cx.fillStyle=`rgba(255,255,255,${.25+a*.7})`;cx.beginPath();cx.arc(r()*W,r()*H*.6,.5+a*1.3,0,7);cx.fill()}
  E(mx,my,170,170,RG(mx,my,170,'rgba(228,224,255,.6)','rgba(200,200,255,0)'),null);E(mx,my,54,54,LG(my-54,my+54,'#fff','#dcd8f4'),null);for(const [u,v,q] of [[-16,-10,11],[14,8,15],[-8,22,7],[22,-22,7],[-30,10,5]])E(mx+u,my+v,q,q*.9,'rgba(160,160,212,.4)',null);
  for(let i=0;i<10;i++){const x=i*W/9,h=70+r()*90;A(`M${x-150} ${H*.84}L${x-50} ${H*.78-h*.7}L${x} ${H*.78-h}L${x+60} ${H*.78-h*.6}L${x+150} ${H*.84}Z`,LG(H*.5,H*.85,'#38488c','#5c64a8'),'#2c3876',2)}
  const hill=(f,c0,c1,k)=>{cx.beginPath();cx.moveTo(-5,H+5);for(let x=-5;x<=W+20;x+=8)cx.lineTo(x,f(x));cx.lineTo(W+20,H+5);cx.closePath();cx.fillStyle=LG(H*.6,H,c0,c1);cx.fill();cx.strokeStyle=k;cx.lineWidth=2.5;cx.stroke()};
  const f1=x=>H*.76-Math.exp(-Math.pow((x-mx)/(W*.15),2))*H*.12-Math.sin(x*.009)*10;hill(f1,'#42609c','#34508c','#24386c');S0.arches(mx-W*.24,H*.75,.8,'#6470b0');S0.cathedral(mx,H*.65,.92);for(let i=0;i<W/40;i++){const x=i*41+r()*20;if(Math.abs(x-mx)>120)S0.pine(x,f1(x)+8,.4+r()*.35,'#3a5c90','#24386c')}
  const f2=x=>H*.83-Math.sin(x*.005+2)*14;hill(f2,'#3c7c7c','#2c5c64','#1c3c4c');for(let i=0;i<W/74;i++){const x=i*76+r()*40;if(x<W*.52||x>W*.68)S0.tree(x,f2(x)+8,.42+r()*.34,'#3a7480','#1e3c50')}
  const f3=x=>H*.89-Math.sin(x*.006+1)*12;hill(f3,'#5c9c58','#2c6450','#1c4438');
  A(`M${W*.2} ${H+4}Q${W*.36} ${H*.95} ${W*.52} ${H*.93}Q${W*.62} ${H*.915} ${W*.64} ${H*.885}L${W*.665} ${H*.885}Q${W*.66} ${H*.93} ${W*.56} ${H*.95}Q${W*.46} ${H*.97} ${W*.42} ${H+4}Z`,LG(H*.88,H,'#e8d0a0','#a08c84'),'#5c5060',2);
  for(let i=0;i<W/30;i++){const x=14+i*30+r()*16,k=r(),y=f3(x)+8+r()*34;if(x>W*.24&&x<W*.6&&y>H*.92)continue;if(k<.3)S0.flower(x,y,.9,FLC[i%5]);else if(k<.62)S0.lav(x,y,1);else if(k<.8)S0.grass(x,y,.9,'#5c9c58');else S0.rose(x,y,.7)}
  S0.fence(W*.88,H*.965,1.2,'#8a6448');S0.fence(W*.965,H*.965,1.2,'#8a6448');S0.rose(W*.93,H*.99,1.3);S0.rock(W*.77,H*.98,1.2,'#7c80a4');
  // つたの門とランタン
  const st='#b8aec8';BX(-20,H*.12,W*.062+20,H*.9,4,LG(H*.1,H,'#d4c8dc','#8c84a8'),INK,3);for(let y=H*.18;y<H*.92;y+=38)A(`M0 ${y}H${W*.06}`,null,'#8078a0',2);
  A(`M${W*.05} ${H*.17}Q${W*.07} ${H*.03} ${W*.19} ${-8}H${W*.13}Q${W*.03} ${-8} -10 ${H*.03}V${H*.17}Z`,st,INK,3);BX(-20,H*.14,W*.072+20,16,4,'#e0d8e8',INK,2.6);
  for(let i=0;i<46;i++){const u=i/46,x=u<.5?W*.015+r()*W*.05:W*.03+(u-.5)*W*.34,y=u<.5?H*.12+r()*H*.72:H*.05+Math.sin(u*20)*14-(u-.5)*H*.09;E(x,y,8+r()*4,5+r()*2,r()<.5?'#4a8a5c':'#5ca064',INK,1.4,r()*3)}
  for(const [u,v,q] of [[.02,.12,10],[.058,.24,9],[.012,.42,10],[.055,.6,9],[.02,.74,10],[.11,.05,9],[.165,.02,8]]){E(W*u,H*v,q,q,'#fff',INK,2);cx.strokeStyle='#b4a8d0';cx.lineWidth=1.6;cx.beginPath();cx.arc(W*u,H*v,q*.5,.4,4.8);cx.stroke()}
  S0.rose(W*.03,H*.99,1.6);S0.rose(W*.085,H*1.0,1.1)});
 cx.drawImage(TBG,0,0,TBG.lw,TBG.lh);
 const k=cloudCv('#8c90d0');cx.globalAlpha=.5;for(let i=0;i<5;i++){const s=1+(i%3)*.4,x=((i*310+t*(4+i%3*3))%(W+460))-230;cx.drawImage(k,x,10+(i*61)%150,220*s,74*s)}cx.globalAlpha=1;
 const lx=W*.1,ly=H*.24+Math.sin(t*1.3)*2;A(`M${lx} ${H*.1}V${ly-20}`,null,INK,3);E(lx,ly,90,90,RG(lx,ly,90,`rgba(255,206,110,${.55+Math.sin(t*3)*.08})`,'rgba(255,200,100,0)'),null);A(`M${lx-10} ${ly-14}H${lx+10}L${lx+13} ${ly+14}H${lx-13}Z`,'#ffe9a0',INK,2.4);A(`M${lx-14} ${ly-13}L${lx} ${ly-27}L${lx+14} ${ly-13}ZM${lx-15} ${ly+13}H${lx+15}V${ly+18}H${lx-15}Z`,'#c89a4a',INK,2.2);
 cx.save();cx.translate(W*.235,H*.955);cx.scale(1.75,1.75);drawChibi(0,0,1,'stand',0,TLOOK,1,'');cx.restore();
 for(let i=0;i<30;i++){const x=(i*151+Math.sin(t*.5+i)*34)%W,y=H*.5+(i*47)%(H*.46)+Math.sin(t*.9+i*2)*12,a=.3+.7*Math.abs(Math.sin(t*1.1+i));E(x,y,7,7,RG(x,y,7,`rgba(255,240,150,${a})`,'rgba(255,230,120,0)'),null)}
}
