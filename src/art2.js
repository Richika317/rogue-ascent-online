/* ===== キャラクター（2.5頭身・ふちどり） ===== */
const WG={sword:[51,.78],dagger:[48,.62],spear:[44,.95],staff:[44,.86],rod:[48,.78],hammer:[52,.82],fist:[46,.42],bow:[32,.72]};
function drawWpn(w,atk,n){const im=ICO.wimgT(w,n|0),g=WG[w];if(!im||!g||!im.complete||!im.naturalWidth)return;cx.save();const k=g[1]*(atk?1.12:1);
 if(w==='bow'){cx.scale(k,k);cx.translate(-44,-32)}else{cx.rotate(Math.PI/2);cx.scale(k,k);cx.translate(-32,-g[0])}cx.drawImage(im,-6,-10,76,80);cx.restore()}
/* ----- 人の絵（v074：正面寄りの顔・1房ずつの髪・細い線・職業と段階で変わる服） ----- */
const HLOCKS={
 /* [根元x,根元y, 途中x,途中y, 先x,先y, 太さ, 明るさ] 後ろから順に重ねる */
 0:[[-9,-17,-20,-10,-20,6,6,-.1],[-7,-18,-17,-9,-16.5,2,6,0],[12,-17,20,-9,21,5,5.5,-.1],[10,-18,17.5,-11,18.4,-.4,5.4,0],[2,-20,-10,-14,-12,-.6,6.4,.04],[4,-20,-3,-12,-6.6,1.2,6,.1],[6,-20,14,-14,14.6,-.6,6,.04],[5,-21,5,-12,1,1.6,6.2,.12],[7,-21,10,-12,8.4,-.4,5.6,.06]],
 1:[[-9,-17,-22,-6,-19,14,7,-.1],[12,-17,24,-6,20.6,14,6.6,-.1],[-7,-19,-15,-9,-14.4,1,6,0],[-2,-20,-10,-10,-9.4,1.4,6,.08],[2,-21,-4,-10,-4,1.6,6,.02],[5,-21,3,-10,1.6,1.8,6,.1],[8,-20,10,-10,7.4,1.6,6,.02],[11,-19,16,-10,13.2,1.2,5.6,.08],[13,-18,20,-9,18.2,.8,5,0]],
 2:[[-9,-18,-22,-8,-19.4,18,6.4,-.1],[12,-18,24,-8,21,18,6,-.1],[-4,-20,-17,-14,-16.6,6,7,0],[0,-21,-11,-14,-13,1,6.6,.1],[8,-20,20,-14,18.8,6,6.4,0],[7,-21,15,-14,15.6,0,6,.1],[1,-21,-6,-14,-8.6,-.6,6,.04],[2,-21,-1,-13,-3.6,.8,6,.1],[4,-21,5,-13,1.6,.4,5.6,.02],[6,-21,10,-14,7.4,.6,5.6,.1],[8,-21,15,-14,12.6,-.4,5.4,.04]],
 3:[[-6,-4,-20,2,-29,11,11,-.16],[-5,-10,-22,-8,-35,-3,13,-.1],[-2,-13,-20,-18,-33,-19,14,-.04],[13,-6,22,-2,25,6,9,-.12],[12,-12,23,-14,28,-9,10,-.08],[2,-14,-8,-28,-23,-34,14.6,0],[11,-14,19,-24,26,-23,11,-.02],[8,-15,6,-31,-3,-39,15,.05],[-8,-17,-18,-8,-17,5,6,-.04],[0,-20,-9,-12,-12,-.4,6.6,.06],[4,-20,-1,-12,-5.6,2,6.6,.12],[7,-20,8,-12,4,.6,6.4,.05],[9,-19,15,-12,13,-.2,6,.1],[12,-17,20,-9,19.4,3,5.6,0]],
 4:[[-8,-18,-20,-10,-18.6,8,5.4,-.1],[12,-18,22,-10,20.4,8,5.2,-.1],[-3,-20,-15,-13,-15,3,6,0],[1,-21,-8,-13,-9.6,.4,6,.1],[4,-21,-2,-13,-3.4,1.6,5.6,.03],[6,-21,5,-13,3,.6,5.4,.1],[8,-20,12,-13,9.4,.8,5.4,.03],[10,-19,18,-12,15.6,.6,5.4,.08]],
 5:[[-8,-18,-19,-10,-18,7,5,-.1],[12,-17,21,-9,20.6,6,5,-.08],[11,-19,-2,-16,-14,1.6,7,0],[12,-19,2,-15,-8,1,6.6,.1],[13,-19,6,-14,-1,.2,6.4,.03],[13,-18,12,-12,7,-.6,6,.12],[13,-18,18,-11,15.4,-.8,5.4,.03]],
 7:[[-9,-17,-20,-8,-17.6,12,5.4,-.1],[12,-17,22,-8,20,12,5.2,-.1],[-6,-19,-14,-9,-13.4,1.6,6,.02],[-1,-20,-8,-10,-8,1.8,6,.1],[3,-21,-1,-10,-2.2,1.8,6,.02],[7,-21,5,-10,3.8,1.8,6,.1],[10,-20,12,-10,9.8,1.6,6,.02],[12,-18,18,-9,15.6,1.2,5.6,.08]]};
function drawChibi(x,y,dir,pose,walkT,lk,alpha,imgKey){
 if(playing&&cx.canvas===cv&&(x<cam.x-90||x>cam.x+VW+90))return;
 const k=pose==='walk'?(Math.floor(walkT*8)%2?'walk1':'walk2'):pose,im=imgKey&&(IMG[imgKey+'_'+k]||IMG[imgKey+'_stand']);
 cx.save();cx.translate(x,y);cx.globalAlpha=alpha;E(0,0,16,4,'rgba(30,20,40,.26)',null);cx.scale(dir,1);
 if(im){const h=78,w=im.width*h/im.height;cx.drawImage(im,-w/2,-h,w,h);cx.restore();return}
 const t=performance.now()/1000,cr=pose==='crouch'||pose==='crouchatk',atk=pose==='attack'||pose==='crouchatk',climb=pose==='climb',wk=pose==='walk',jump=pose==='jump',sit=pose==='sit',hurtP=pose==='hit';
 const skin=lk.skin||'#ffe4d0',SD=tint(skin,-.13),SX=tint(skin,-.27),IS=tint(skin,-.6),col=lk.col||'#9e2336',C2=tint(col,-.24),C3=tint(col,.26),C4=tint(col,.5),I=tint(col,-.68),cape=lk.cape||'#3a2a3a',hair=lk.hair,HI=tint(hair,-.58),hs=lk.hs|0,ol=lk.ol||'',n=Math.max(lk.wl|0,lk.hl|0),trim=lk.trim||(n>5?'#ffd86a':n>2?'#eef2fa':C4),TI=tint(trim,-.55),gem=lk.gem||'#6ae0ff',lea='#8a5632',LI='#3e2214',W=.95,F=.6;
 const ln=(d,c,w=F)=>{cx.lineCap='round';cx.lineJoin='round';A(d,null,c,w)},gemD=(a,b,r=1.7)=>{A(`M${a} ${b-r*1.3}L${a+r} ${b}L${a} ${b+r*1.3}L${a-r} ${b}Z`,gem,tint(gem,-.6),.7);A(`M${a} ${b-r*1.3}L${a-r} ${b}L${a-.1} ${b+.1}Z`,'rgba(255,255,255,.75)',null)};
 if(sit){BX(-17,-15,32,7,3,'#c88a4a','#4a2c18',1.4);ln('M-15 -13H13','#e8b87a',1.1);BX(-14,-8,5,8,1,'#8a5a2e','#4a2c18',1.1);BX(8,-8,5,8,1,'#8a5a2e','#4a2c18',1.1);BX(-18,-37,5,24,2,'#a8703a','#4a2c18',1.3);cx.translate(0,-7)}
 const ph=wk?walkT*11:0,st=Math.sin(ph),bob=wk?Math.abs(Math.cos(ph))*2.2:pose==='stand'?Math.sin(t*2.6)*.6:0,sway=wk?-5-Math.abs(st)*2:jump?-3:Math.sin(t*2)*1,ap=atk?(lk.at!=null?1-Math.min(1,lk.at/.24):.55+Math.sin(t*26)*.25):0;
 const dy=cr?9:0,hipY=-19.5+dy,bodyY=dy-bob,S1=lk.shoe||'#6a4630',L1=lk.leg||'#5a4238';
 /* ===== 足 ===== */
 const leg=(hx,fx1,fy,far)=>{const kx=(hx+fx1)/2+(cr?5:jump?2.5:.8),ky=(hipY+fy-5)/2+(cr?2:0),L=far?tint(L1,-.2):L1,S=far?tint(S1,-.18):S1,SI=tint(S1,-.62),d=`M${hx} ${hipY}L${kx} ${ky}L${fx1} ${fy-5}`;
  ln(d,tint(L1,-.6),7.6);ln(d,L,5.8);ln(`M${hx+1.6} ${hipY+1}L${kx+1.7} ${ky}L${fx1+1.6} ${fy-6}`,tint(L,-.22),1.7);if(!far)ln(`M${hx-1.5} ${hipY+2}L${kx-1.5} ${ky}`,tint(L,.3),1);
  const h=ol==='mage'?3.4:n>1||ol?7:3.4,T=fy-4.6-h;A(`M${fx1-3.5} ${T}Q${fx1} ${T+1} ${fx1+3.4} ${T}L${fx1+3.5} ${fy-4.2}Q${fx1+7.6} ${fy-3.8} ${fx1+7.6} ${fy-.4}Q${fx1+7.6} ${fy} ${fx1+7} ${fy}H${fx1-3.6}Q${fx1-4.2} ${fy-4} ${fx1-3.5} ${T}Z`,S,SI,W);
  A(`M${fx1+1} ${T+1}L${fx1+3} ${T+.7}L${fx1+3.2} ${fy-3.4}Q${fx1+6.6} ${fy-2.8} ${fx1+7} ${fy-1}H${fx1-1}Q${fx1+2} ${fy-4} ${fx1+1} ${T+1}Z`,tint(S,-.2),null);ln(`M${fx1-3.7} ${fy-.6}H${fx1+7.2}`,tint(S1,-.5),1.3);ln(`M${fx1-2.4} ${T+2.4}L${fx1-2.2} ${fy-3}`,tint(S,.42),1);
  A(`M${fx1-3.8} ${T-.6}Q${fx1} ${T+.8} ${fx1+3.7} ${T-.6}L${fx1+3.5} ${T+1.8}Q${fx1} ${T+3} ${fx1-3.6} ${T+1.8}Z`,n>2?trim:tint(S,.34),SI,.8);
  if(h>5){ln(`M${fx1-3.4} ${fy-6.4}L${fx1+3.4} ${fy-5.6}`,tint(S1,-.45),1.5);E(fx1+1.4,fy-5.9,.9,.9,trim,null)}
  if(ol==='warrior'&&!far)A(`M${kx-3} ${ky-1}Q${kx+.4} ${ky-4} ${kx+3.4} ${ky-.8}L${kx+2.6} ${ky+2.2}L${kx} ${ky+3.4}L${kx-2.6} ${ky+2}Z`,C3,I,.9),ln(`M${kx-1.6} ${ky-.8}L${kx} ${ky-1.8}`,'#fff',.8);
  if(ol==='thief'&&!far){ln(`M${hx-2.6} ${hipY+4.4}L${hx+3.4} ${hipY+5}`,LI,2);ln(`M${hx-2.6} ${hipY+4.4}L${hx+3.4} ${hipY+5}`,lea,1.1)}};
 const F0=jump?[-7,-2,5,2]:wk?[-3-st*7,-Math.max(0,Math.cos(ph))*3.4,3+st*7,-Math.max(0,-Math.cos(ph))*3.4]:sit?[3,6,9,6]:cr?[-7,0,6,0]:atk?[-7,0,8,0]:[-4,0,3.8,0];
 const Hy=-56+dy*1.15-bob*1.1,Hx=(atk?2:0)+(cr?1.5:0)+(hurtP?-2:0);
 /* ===== 髪の1房 ===== */
 const G1=LG(-26,24,tint(hair,.26),tint(hair,.04),tint(hair,-.2)),lock=(a,s=0)=>{const [ax,ay,bx,by,qx,qy,w,l=0]=a,ex=qx+s,dx=bx-ax,dY=by-ay,L=Math.hypot(dx,dY)||1,nx=-dY/L*w*.5,ny=dx/L*w*.5,dx2=ex-ax,dy2=qy-ay,L2=Math.hypot(dx2,dy2)||1,mx=-dy2/L2*w*.62,my=dx2/L2*w*.62,B=bx+s*.4;
  const d=`M${(ax+nx).toFixed(1)} ${(ay+ny).toFixed(1)}Q${(B+mx).toFixed(1)} ${(by+my).toFixed(1)} ${ex.toFixed(1)} ${qy}Q${(B-mx).toFixed(1)} ${(by-my).toFixed(1)} ${(ax-nx).toFixed(1)} ${(ay-ny).toFixed(1)}Z`;
  A(d,l<-.07?tint(hair,l*1.6):G1,null);A(`M${ax} ${ay}Q${B.toFixed(1)} ${by} ${ex.toFixed(1)} ${qy}Q${(B+mx*(mx>0?1:-1)).toFixed(1)} ${(by+my*(mx>0?1:-1)).toFixed(1)} ${(ax+Math.abs(nx)).toFixed(1)} ${ay}Z`,tint(hair,-.24+l),null);
  ln(`M${(ax-Math.abs(nx)*.4).toFixed(1)} ${(ay+dY*.25).toFixed(1)}Q${(B-Math.abs(mx)*.45).toFixed(1)} ${by} ${(ex*.8+B*.2).toFixed(1)} ${(qy*.8+by*.2).toFixed(1)}`,tint(hair,.36+l),.75);
  ln(`M${(ax+nx*.5+dx*.3).toFixed(1)} ${(ay+dY*.3).toFixed(1)}M${(ax+nx+dx*.25).toFixed(1)} ${(ay+ny+dY*.25).toFixed(1)}Q${(B+mx).toFixed(1)} ${(by+my).toFixed(1)} ${ex.toFixed(1)} ${qy}Q${(B-mx).toFixed(1)} ${(by-my).toFixed(1)} ${(ax-nx+dx*.25).toFixed(1)} ${(ay-ny+dY*.25).toFixed(1)}`,HI,.85)};
 const locks=(L,m=0)=>L.forEach((a,i)=>lock(a,m?sway*m*(1+i%3*.18):0));
 /* ===== マント・背中の物 ===== */
 cx.save();cx.translate(0,bodyY);
 if(!climb&&(n>0||ol)){const cs=tint(cape,-.62),e=sway;A(`M-7 -38Q${-16+e} -26 ${-21+e*1.5} -8L${-17+e*1.4} -10.6L${-15.4+e*1.3} -5.4L${-11.4+e} -9.4L${-9+e*.8} -4.2L${-5.4+e*.5} -8.4L-2 -4L3 -8L7 -36Z`,LG(-38,-4,tint(cape,.14),tint(cape,-.16)),cs,W);A(`M-3 -34Q${-8+e*.6} -20 ${-9.4+e*.8} -5.6L${-5.4+e*.5} -8.8L-2 -5L2 -30Z`,tint(cape,-.3),null);ln(`M-7 -34Q${-14+e} -22 ${-17+e*1.3} -11.4M-5 -31Q${-10+e*.8} -20 ${-11.6+e} -10M0 -28Q-3 -16 -3.6 -7`,tint(cape,-.44),.8);ln(`M-8 -35Q${-16.6+e} -24 ${-20+e*1.4} -10`,tint(cape,.4),.8);if(n>3)ln(`M${-20.4+e*1.5} -10L${-17+e*1.4} -12.4L${-15.2+e*1.3} -7.4L${-11.4+e} -11.4L${-9+e*.8} -6.2L${-5.4+e*.5} -10.4L-2 -6L2.6 -9.6`,trim,1.1)}
 if(!climb&&ol==='archer'){cx.save();cx.translate(-9,-31);cx.rotate(-.42);for(const [a,b] of [[-3,0],[0,-2],[3,.4]]){ln(`M${a} ${-7+b}V${-16+b}`,'#7a5a3a',1.1);A(`M${a} ${-17.4+b}L${a-1.9} ${-15+b}L${a-1.7} ${-10+b}L${a} ${-11.4+b}L${a+1.7} ${-10+b}L${a+1.9} ${-15+b}Z`,b<0?C3:'#fff6e0',LI,.7);ln(`M${a} ${-16+b}V${-11.6+b}`,LI,.5)}BX(-5,-9,10,20,3,lea,LI,W);BX(1,-8,3.4,18,1.6,tint(lea,-.25),null);ln('M-4.6 -5.4H4.6M-4.6 6.6H4.6',trim,1.4);ln('M-3.4 -3V5',tint(lea,.4),.8);cx.restore()}
 if(!climb&&ol==='thief'){const sc=cape===col?C3:tint(cape,.2),s2=tint(cape,-.6),q=Math.sin(t*5)*2;A(`M-4 -39Q${-14+sway} -43 ${-27+sway*2} ${-35+q}L${-23+sway*1.8} -33L${-25+sway*1.9} ${-28+q*.6}Q${-13+sway} -32 -2 -35Z`,sc,s2,W);A(`M-4 -37Q${-13+sway} -36 ${-21+sway*1.7} ${-24-q*.6}L${-17+sway*1.5} -24.4L${-17.6+sway*1.5} -20Q${-9+sway*.6} -28 -1 -33Z`,tint(sc,-.18),s2,W);ln(`M-6 -38.6Q${-14+sway} -40 ${-23+sway*1.9} ${-33.6+q}`,tint(sc,.4),.8)}
 if(!climb&&ol==='mage'&&n>2){/* 腰の本 */cx.save();cx.translate(-9.5,-16);cx.rotate(.18+st*.08);BX(-4,-4.6,8,9.6,1,tint(gem,-.35),I,.9);BX(-3.2,3.2,6.6,1.6,.4,'#fff8e4',null);ln('M-2.6 -3.4V2.6',tint(gem,.2),.8);A('M.6 -2.6L2.2 -.4L.6 1.8L-1 -.4Z',trim,null);cx.restore()}
 cx.restore();
 /* ===== うしろ髪 ===== */
 cx.save();cx.translate(Hx,Hy);
 if(!climb){const s=sway;
  if(hs===0)locks([[-10,-6,-21,4,-20,14,8,-.16],[-6,0,-14,12,-13.4,18,8,-.2],[12,-6,21,3,19.6,12,7,-.16],[0,2,-4,12,-5,18.4,8,-.22]]);
  if(hs===1){A('M-20 -8Q-26 12 -19 21Q-6 26 6 23Q20 24 21.4 14L22 -8Z',tint(hair,-.26),HI,W);locks([[-14,-4,-25,10,-18,22.6,8,-.16],[-9,2,-15,16,-11,24,8,-.1],[14,-4,25,10,18,21,7.6,-.16],[-2,4,-6,18,-3,24.6,8,-.16]])}
  if(hs===2){A(`M-19 -10Q-30 14 ${-24+s} 38L${-12+s*.7} 41L2 37L14 38Q24 24 21 -8Z`,tint(hair,-.28),HI,W);locks([[-14,-6,-29,14,-26,38,9,-.12],[-11,0,-22,22,-19.6,44,9,-.08],[-7,4,-14,24,-12,42.6,9,-.14],[-2,6,-6,24,-4.6,40,9,-.1],[14,-6,26,10,21,33,8,-.14],[10,4,16,22,13.6,38,8,-.18]],1)}
  if(hs===4){locks([[-14,-13,-33,-14,-36,16,9,-.12],[-15,-11,-31,-4,-30,30,9.4,-.02],[-15,-10,-25,2,-25,34,8.6,-.1],[-14,-9,-20,6,-22,24,7,-.16]],1.1);locks([[17,-11,30,-8,30,16,8,-.14],[16,-9,25,2,25.6,28,8,-.08]],.6);A('M-17 -6Q-20 8 -14 16L-6 8Z',tint(hair,-.24),HI,.8)}
  if(hs===5){locks([[-9,-19,-34,-28,-38,6,10,-.12],[-10,-17,-33,-16,-33,22,10,-.02],[-11,-15,-26,-8,-28,28,9,-.1],[-11,-13,-21,-2,-23,18,7.6,-.16]],1.2);A('M-18 -4Q-20 8 -13 16L-6 6Z',tint(hair,-.24),HI,.8)}
  if(hs===6)for(const [a,b,r] of [[-20,4,7],[-23,-5,6.4],[-20,14,7],[-13,20,7],[-4,22,6.6],[22,-3,6],[21,6,6.4],[17,15,6.4],[8,21,6.4]])curl(a,b,r,-.14);
  if(hs===7){for(const [a,b] of [[-14,-21],[16,-21]]){E(a,b,8,7.8,G1,HI,W);A(`M${a+7.6} ${b+1}Q${a+4} ${b+8} ${a-4} ${b+6.6}Q${a+4} ${b+5} ${a+5} ${b-3}Z`,tint(hair,-.24),null);ln(`M${a-6} ${b+2}Q${a-3} ${b-6} ${a+5} ${b-4}M${a-4} ${b+5}Q${a} ${b-1} ${a+6} ${b+1}`,HI,.7);ln(`M${a-5} ${b-1}Q${a-3} ${b-5} ${a+1} ${b-6}`,tint(hair,.45),1);ln(`M${a-6} ${b+6.6}Q${a} ${b+9} ${a+6} ${b+6}`,'#ff6a7a',1.8)}locks([[-10,-2,-19,8,-14,18,7,-.16],[12,-2,21,8,16,17,7,-.16]])}
  if(hs===3)locks([[-10,-2,-22,8,-20,17,7,-.2],[-5,2,-12,14,-11,20,7,-.22],[12,-2,22,8,20,15,7,-.2]])}
 cx.restore();
 function curl(a,b,r,l=0){E(a,b,r,r*.96,G1,HI,.85);A(`M${a+r*.9} ${b-r*.2}Q${a+r*.7} ${b+r*.9} ${a-r*.4} ${b+r*.8}Q${a+r*.5} ${b+r*.4} ${a+r*.4} ${b-r*.5}Z`,tint(hair,-.24+l),null);ln(`M${a-r*.62} ${b+r*.1}Q${a-r*.5} ${b-r*.66} ${a+r*.2} ${b-r*.66}`,tint(hair,.42),.9);ln(`M${a-r*.1} ${b+r*.3}Q${a+r*.5} ${b+r*.2} ${a+r*.3} ${b-r*.3}Q${a} ${b-r*.5} ${a-r*.2} ${b-r*.1}`,HI,.6)}
 leg(-3,F0[0],F0[1],1);
 /* ===== うで ===== */
 const arm=(ax,ay,ex,ey,hx,hy,far)=>{const c=far?tint(col,-.2):col,sk=far?SD:skin,lg=ol==='mage'||ol==='thief',g=lk.glove,gc=g?(far?tint(g,-.16):g):null,ux=(ex-hx)*.5,uy=(ey-hy)*.5;
  ln(`M${ax} ${ay}L${ex} ${ey}L${hx} ${hy}`,IS,5.8);ln(`M${ax} ${ay}L${ex} ${ey}L${hx} ${hy}`,sk,4);const d=lg?`M${ax} ${ay}L${ex} ${ey}L${hx+ux*.3} ${hy+uy*.3}`:`M${ax} ${ay}L${ax+(ex-ax)*.9} ${ay+(ey-ay)*.9}`;ln(d,I,ol==='mage'?8:6.8);ln(d,c,ol==='mage'?6.2:5);ln(`M${ax+1} ${ay+1.6}L${ex+1.2} ${ey+1}`,tint(c,-.24),1.4);if(!far)ln(`M${ax-1.2} ${ay}L${ex-1.2} ${ey-.4}`,C3,.9);
  if(ol==='mage'){const m=hx+ux*.45,q=hy+uy*.45;A(`M${m-4.4} ${q-2.6}Q${m} ${q-4.4} ${m+4.4} ${q-2.6}L${m+5} ${q+2.6}Q${m} ${q+5} ${m-5} ${q+2.6}Z`,c,I,W);ln(`M${m-4.8} ${q+1.6}Q${m} ${q+3.8} ${m+4.8} ${q+1.6}`,trim,1.3)}
  else if(!lg){ln(`M${ax+(ex-ax)*.9-2.6} ${ay+(ey-ay)*.9}L${ax+(ex-ax)*.9+2.4} ${ay+(ey-ay)*.9+.6}`,trim,1.2)}
  if(g||ol==='warrior'||ol==='archer'){const b=gc||(ol==='warrior'?C3:lea),bI=tint(b,-.6);ln(`M${ex+(hx-ex)*.35} ${ey+(hy-ey)*.35}L${hx} ${hy}`,bI,6.4);ln(`M${ex+(hx-ex)*.35} ${ey+(hy-ey)*.35}L${hx} ${hy}`,b,4.6);ln(`M${ex+(hx-ex)*.35-2} ${ey+(hy-ey)*.35-.4}L${ex+(hx-ex)*.35+2.2} ${ey+(hy-ey)*.35+.6}`,n>2?trim:tint(b,.4),1.3)}
  E(hx,hy,3,2.9,gc||sk,gc?tint(gc,-.6):IS,.9);ln(`M${hx+.2} ${hy-1.4}Q${hx+1.8} ${hy-.6} ${hx+1.6} ${hy+1}`,gc?tint(gc,-.35):SX,.7)};
 cx.save();cx.translate(0,bodyY);if(!climb)atk?arm(-6,-34.5,-11,-30,-12.5,-24,1):arm(-6.4,-34.5,-10+st*2.4,-28,-10.6-st*5,-21.6-(jump?6:0),1);cx.restore();
 leg(3,F0[2],F0[3],0);
 cx.save();cx.translate(0,bodyY);if(atk)cx.transform(1,0,-.06,1,-1,0);
 /* ===== 胴 ===== */
 BX(-2.8,-42,6,6,1.4,SD,null);
 const G=LG(-39,-12,C3,col,C2),hm=Math.sin(t*2)*.4+(wk?st*1.4:0),yb=-3-dy*.55;
 if(ol==='mage'){
  A(`M-7.4 -38Q-9 -27 -9.6 -20L${-15+hm} ${yb}L${-11.4+hm} ${yb+2}L${-7.6+hm*.8} ${yb+.4}L-3.6 ${yb+2.4}L.6 ${yb+.6}L4.8 ${yb+2.4}L${8.6+hm*.8} ${yb+.4}L${12+hm} ${yb+2}L${15+hm} ${yb}L9.8 -20Q9.4 -28 8 -38Q0 -41 -7.4 -38Z`,G,I,W);
  A(`M5 -36Q6.4 -26 7 -18L${11+hm} ${yb+1.4}L${14.6+hm} ${yb-.2}L9.4 -20Q9 -30 7.6 -37Z`,C2,null);A(`M-6 -16L${-11+hm} ${yb+1.4}L${-8+hm} ${yb+.4}L-3.4 -14Z`,C2,null);
  A(`M-3 -19L${-5+hm*.4} ${yb+1.6}L.6 ${yb}L${6+hm*.4} ${yb+1.6}L4.4 -19Z`,tint(cape,.3),I,.8);ln(`M-2.2 -13L.7 -10.6L3.8 -13M-2.8 -8.6L.7 -6L4.6 -8.6`,trim,.9);if(n>4)gemD(.7,-14.6,1.3);
  ln(`M${-14.5+hm} ${yb-1.6}L${-11.4+hm} ${yb+.2}L${-7.4+hm*.8} ${yb-1.4}M${6.6+hm*.6} ${yb-1.2}L${8.6+hm*.8} ${yb-1.4}L${12+hm} ${yb+.2}L${14.5+hm} ${yb-1.6}`,trim,1.2);ln(`M-7.4 -17Q-9.4 -10 ${-12+hm} ${yb-1}M8 -17Q9.8 -10 ${11.6+hm} ${yb-1}`,I,.6);
  /* 肩かけ */A('M-8.6 -38.6Q0 -42 9.2 -38.6L11.4 -31.6L7.8 -29.6L5 -31.6L.8 -27.6L-3.4 -31.6L-7 -29.6L-10.4 -31.6Z',n>1?tint(cape,.12):C3,tint(n>1?cape:col,-.62),W);A('M4 -38Q9 -38 9 -38L10.8 -31.8L7.8 -30.2L5 -32.4Z',tint(n>1?cape:col,-.2),null);ln('M-9.8 -32L-7 -30.6L-3.4 -32.8L.8 -28.8L5 -32.8L7.8 -30.6L10.8 -32',trim,1);
  A('M-9 -21.6Q0 -18.8 9.2 -21.6L9.6 -18.4Q0 -15.6 -9.4 -18.4Z',lea,LI,.8);E(.6,-18.6,1.9,1.7,trim,TI,.8);A(`M2.4 -17.6Q${2+hm} -12 ${4+hm*1.4} -7.6L${6.4+hm*1.4} -8.6Q${5+hm} -13 5 -17.6Z`,trim,TI,.7);gemD(.8,-34.4,2.1)}
 else if(ol==='warrior'){
  A(`M-8 -38Q-9.4 -28 -7.8 -21L-9.8 -12.4H10.4L8.2 -21Q9.6 -28 8.4 -38Q0 -41 -8 -38Z`,tint(L1,-.1),I,W);
  A('M-8.2 -38Q0 -35.4 8.6 -38Q9.8 -30 7.8 -24.4L4.4 -21.6H-3.6L-7.4 -24.4Q-9.4 -30 -8.2 -38Z',LG(-38,-21,C4,col,C2),I,W);A('M1 -36.6Q8 -36.8 8.4 -37.6Q9.4 -30 7.6 -24.8L4.4 -22H1Z',C2,null);A('M-7 -30Q-3.4 -26.6 .4 -28.4Q4.6 -26.6 8 -30L7.4 -25.6Q4 -23.6 .6 -24.6Q-3 -23.4 -6.8 -25.6Z',tint(col,-.12),I,.7);
  ln('M-7.6 -36.4Q0 -33.6 8 -36.4M.6 -34.6V-28.6',trim,1.1);ln('M-5.8 -34.4Q-6.8 -31.6 -6 -29.4',"#fff",1);for(const [a,b] of [[-5.6,-24],[-2,-23],[3,-23],[6.4,-24]])E(a,b,.6,.6,trim,null);
  for(const [a,b,c] of [[-10.4,-4.4,0],[-4.6,1,1],[.8,6.4,0],[5.6,11,1]])A(`M${a+.8} -20.6H${b}L${b+.6} ${-11.4+c}L${(a+b)/2} ${-9.6+c}L${a-.4} ${-11.4+c}Z`,LG(-20,-9,c?col:C3,C2),I,.8),ln(`M${a+.2} ${-12.2+c}L${(a+b)/2} ${-10.4+c}L${b+.2} ${-12.2+c}`,trim,.8);
  A('M-8.4 -22.4Q0 -19.6 8.8 -22.4L9 -19.2Q0 -16.4 -8.8 -19.2Z',lea,LI,.8);BX(-1.8,-21.8,5,4.4,1,trim,TI,.8);if(n>3)gemD(.7,-19.6,1.3);if(n>5)gemD(.6,-32,1.8);
  A('M-4.8 -40.4Q0 -38 5.8 -40.4L5.8 -37.4Q0 -35 -4.8 -37.4Z',C3,I,.8);ln('M-4 -39.2Q0 -37.2 5 -39.2','#fff',.7)}
 else if(ol==='archer'){
  A(`M-8 -38Q-9.2 -28 -7.6 -21L-10.4 -12L-7 ${-7.6+hm*.5}L-4.4 -11.4L-1.6 ${-6.4+hm*.5}L1.4 -11L4.6 ${-6.4+hm*.5}L7 -11.4L9.8 ${-7.6+hm*.5}L11 -12L8.2 -21Q9.6 -28 8.4 -38Q0 -41 -8 -38Z`,G,I,W);A(`M3 -20L4.6 ${-7+hm*.5}L7 -12L9.6 ${-8.4+hm*.5}L10.6 -12L8 -21Q9.2 -28 8.2 -37L4 -37Z`,C2,null);ln('M-6 -18L-7.4 -10M-1.4 -18L-1.6 -9M4 -18L4.8 -9',I,.6);
  A('M-7.4 -37Q-8 -28 -6.8 -22.4H-1.2L.4 -30L2.2 -22.4H7.4Q8.6 -28 8 -37L.6 -31Z',lea,LI,.8);A('M4 -35L7.6 -36.6Q8.2 -28 7 -23H4.4Z',tint(lea,-.24),null);ln('M-1.4 -29.4L2.4 -27.6M2.2 -29.4L-1.2 -27.4M-1.2 -26.4L2 -24.6M2 -26.4L-1.2 -24.4',trim,.7);ln('M-5.8 -34Q-6.4 -28 -5.6 -24',tint(lea,.4),.8);
  A('M-9.4 -38Q0 -42.6 10 -38L10.6 -34Q6 -31 .6 -30.4Q-5 -31 -10 -34Z',n>1?tint(cape,.14):C3,tint(n>1?cape:col,-.6),W);ln('M-9.4 -34.8Q-4.6 -32 .6 -31.6Q6 -32 10 -34.8',trim,1);ln('M-8 -36.8Q0 -40 8 -37',tint(n>1?cape:col,.45),.8);A('M.6 -34.6L3 -32L.6 -28.6L-1.8 -32Z',n>4?gem:trim,TI,.8);
  A('M-8.2 -22Q0 -19.2 8.6 -22L8.8 -19Q0 -16.2 -8.6 -19Z','#6a4028',LI,.8);BX(-1.4,-21.2,4.4,4,.9,trim,TI,.8);BX(4.6,-19.8,4,4.6,1,lea,LI,.8);ln('M4.8 -18H8.4',LI,.7)}
 else if(ol==='thief'){
  A(`M-7.8 -38Q-9 -28 -7.4 -21L-13 ${-8+hm*.5}L-8 -10.4L-6.6 ${-6+hm*.4}L-1 -12H4L8.4 ${-6+hm*.4}L9.4 -10.4L13.4 ${-8+hm*.5}L8 -21Q9.4 -28 8.2 -38Q0 -41 -7.8 -38Z`,G,I,W);A(`M3.6 -36L1.6 -20L3.6 -12.4L8.2 ${-7+hm*.4}L9.4 -11L12.6 ${-8.6+hm*.5}L7.8 -21Q9 -28 8 -37Z`,C2,null);ln(`M-12 ${-8.6+hm*.5}L-7.8 -11.2L-6.4 ${-7.4+hm*.4}M8.2 ${-7.4+hm*.4}L9.6 -11.4L12.6 ${-8.8+hm*.5}`,trim,1);
  A('M-5.6 -39L.8 -26L7 -39L3.4 -37H-2Z',tint(cape,-.1),I,.8);ln('M-5.8 -38.6L.8 -25.6L7.2 -38.6M.8 -25.6V-21',trim,1);
  ln('M8 -36L-7 -22.4',LI,2.6);ln('M8 -36L-7 -22.4',lea,1.5);for(const q of [.3,.52,.74])A(`M${8-15*q-.9} ${-36+13.6*q-1.6}l1.8 1l-.6 3.4l-1.6 -1.2Z`,'#d8e0ee','#3a3a4a',.6);
  A('M-8 -22.2Q0 -19.4 8.4 -22.2L8.6 -19.2Q0 -16.4 -8.4 -19.2Z',lea,LI,.8);ln('M-8 -17.8L8.6 -13.8',LI,2.4);ln('M-8 -17.8L8.6 -13.8',tint(lea,-.1),1.4);BX(-.8,-21.6,4,4,.9,trim,TI,.8);BX(-7.4,-19.4,4.4,5,1.2,tint(lea,.1),LI,.8);ln('M-7 -17.4H-3.4',LI,.7);
  A('M-7.4 -41Q0 -36.4 8.4 -41L9 -36.6Q.4 -32.4 -8 -36.6Z',cape===col?C3:tint(cape,.2),tint(cape,-.6),W);ln('M-6.6 -39.6Q0 -36 7.6 -39.4M-5 -36.4Q0 -34.6 5 -35.8',tint(cape,.45),.7)}
 else{
  A('M-7.6 -38Q-9 -28 -7.4 -21L-9.8 -12Q0 -9 10.4 -12L8 -21Q9.4 -28 8 -38Q0 -41 -7.6 -38Z',G,I,W);A('M3.6 -37Q6 -26 4 -11L10 -12.6L7.8 -21Q9 -28 7.8 -37Z',C2,null);A('M-4.6 -39L.8 -31L6.4 -39Z',climb?col:'#fffaf0',I,.8);ln('M.8 -30.6V-22M-4.8 -38.8L.8 -30.4L6.6 -38.8',I,.7);ln('M-6 -18Q-7.4 -15 -7.8 -12.6M-1.4 -17V-11M5 -18Q6 -15 6.6 -12.4',I,.6);ln('M-9.4 -13.4Q0 -10.4 10 -13.4',C4,1.1);ln('M-6.6 -36Q-7.6 -30 -6.6 -24',C3,1);E(.9,-27.4,.7,.7,trim,null);E(.9,-24.4,.7,.7,trim,null);A('M-7 -31.6H-3.4V-28.4L-5.2 -27.4L-7 -28.4Z',C3,I,.6);
  A('M-7.8 -22.2Q0 -19.4 8.2 -22.2L8.4 -19.2Q0 -16.4 -8.2 -19.2Z',lea,LI,.8);ln('M-7.2 -21Q0 -18.4 7.6 -21','#b87a4a',.6);if(!climb)BX(-1,-21.4,4,4,.9,'#ffd24a','#5a3a10',.8)}
 if(climb){for(const s of [-1,1]){const d=s<0?'M-6 -35Q-15 -44 -13 -53':'M7 -35Q14 -38 13 -46';ln(d,I,7);ln(d,col,5)}E(-13,-54,3.1,3,lk.glove||skin,IS,.9);E(13,-47,3.1,3,lk.glove||skin,IS,.9)}
 cx.restore();
 /* ===== 頭 ===== */
 cx.save();cx.translate(Hx,Hy);
 const hatD=()=>{const q=lk.hl|0,hj=lk.hj,im=ICO.himgT(q,hj);if(im&&im.complete&&im.naturalWidth){const g=hj==='mage'?[48,-5,.88,80]:hj==='archer'?[45,-7,.87,80]:hj==='thief'?[40,-5,.9,51.5]:hj==='warrior'?(q>5?[56,-10,.66,80]:[40,-4,.85,51.5]):q<1?[45,-6,.86,80]:q===3||q===5?[48,-5,.88,80]:q>5?[56,-10,.66,80]:[40,-4,.85,51.5];cx.save();cx.translate(1,g[1]);cx.scale(g[2],g[2]);cx.drawImage(im,0,0,im.naturalWidth,im.naturalHeight*g[3]/80,-38,-g[0]-10,76,g[3]);cx.restore()}else E(0,-14,22,10,lk.hat,I,W)};
 const dome=()=>{A('M-19.6 2Q-23.6 -22 1 -23.6Q25.4 -22 21.6 2Q20 -8 1 -10Q-18 -8 -19.6 2Z',G1,HI,W);A('M14 -19Q25 -14 21.4 1.4Q20 -7 12 -9Z',tint(hair,-.2),null)};
 if(climb){A('M-20 -2Q-22 -23.6 .6 -23.6Q23 -23.6 21.4 -1Q21 14 10 17.4Q0 20 -9 17.4Q-20 13 -20 -2Z',G1,HI,W);locks([[-8,-16,-20,0,-15,16,8,-.06],[0,-18,-8,0,-7,18,8,.02],[6,-18,4,0,1,19,8,-.04],[10,-16,15,0,9,18,8,.04],[13,-13,22,2,17,14,7,-.08]]);ln('M-13 -13Q0 -20 14 -13',tint(hair,.5),2);if(lk.hat)hatD();cx.restore();cx.restore();return}
 /* 顔の形：ほおがふっくらした正面寄り */
 A('M-16.6 -4Q-17 -18 1.4 -18Q19.6 -18 19.2 -4Q20 4 17 9Q13.6 15.4 4.6 16.6Q0 17 -5 15.8Q-13.6 13.6 -15.8 7.4Q-17 2 -16.6 -4Z',skin,IS,W);
 A('M-16 -5Q-15 1 -9 1.8Q2 .4 10 1.4Q16.6 1.4 18.6 -4L18 -16H-15Z',SD,null);A('M-15.6 6Q-12 13 -4 15Q5 16.6 11 14Q5 14.6 -3 13Q-11 10.6 -15.6 6Z',SD,null);
 const Y=5.2,K='#3a1a28',fc=lk.fc|0,blink=(t*1.05+x*.013)%3.7<.11,IR={0:'#9a5a34',2:'#c83c34',4:'#5a88e0',5:'#d89a20',6:'#3a98b8',7:'#ee68a8'},ir=lk.iris||IR[fc]||'#9a5a34';
 const eye=(a,w,h,s)=>{const b=Y;cx.save();cx.beginPath();cx.ellipse(a,b,w,h,0,0,7);cx.clip();cx.fillStyle='#fff';cx.fillRect(a-9,b-9,18,18);cx.fillStyle=LG(b-h,b+h,tint(ir,-.72),tint(ir,-.12),tint(ir,.5));cx.beginPath();cx.ellipse(a+.35*s,b+.3,w*.84,h*1.02,0,0,7);cx.fill();cx.strokeStyle=tint(ir,-.7);cx.lineWidth=.7;cx.stroke();E(a+.35*s,b-.2,fc===5?w*.2:w*.36,h*(fc===5?.72:.4),tint(ir,-.86),null);E(a+.3*s,b+h*.6,w*.54,h*.26,tint(ir,.72),null);A(`M${a-w-1} ${b-h-1}H${a+w+1}V${b-h*.52}Q${a} ${b-h*.82} ${a-w-1} ${b-h*.52}Z`,'rgba(40,14,34,.34)',null);cx.restore();
  E(a-w*.34,b-h*.36,w*.36,h*.25,'#fff',null);E(a+w*.44,b+h*.3,w*.17,h*.12,'#fff',null);if(fc===7){cx.save();cx.translate(a+.4*s,b+.4);A('M0 -2.8L.7 -.7L2.8 0L.7 .7L0 2.8L-.7 .7L-2.8 0L-.7 -.7Z','#fff4b0',null);cx.restore()}
  ln(`M${a-w-.5} ${b-h*.16}Q${a-w*.9} ${b-h*.98} ${a} ${b-h-.4}Q${a+w*.9} ${b-h*.98} ${a+w+.5} ${b-h*.16}`,K,1.5);const o=s<0?-1:1;ln(`M${a+o*(w+.4)} ${b-h*.24}l${o*1.7} -1.5M${a+o*w*.86} ${b-h*.62}l${o*1.5} -1.5`,K,.9);ln(`M${a-w*.6} ${b+h*.96}Q${a} ${b+h+.6} ${a+w*.6} ${b+h*.96}`,tint(ir,-.6),.7);ln(`M${a-w*.7} ${b-h-2.1}Q${a} ${b-h-3} ${a+w*.7} ${b-h-2.1}`,SX,.6)};
 const LX=-5,RX=9.6;
 if(hurtP)ln(`M${LX-3.6} 2L${LX+2.6} 5.4L${LX-3.6} 8.6M${RX+3.6} 2L${RX-2.6} 5.4L${RX+3.6} 8.6`,K,1.5);
 else if(blink||fc===3){ln(`M${LX-3.8} ${Y+.6}Q${LX} ${Y+3.8} ${LX+3.8} ${Y+.6}M${RX-3.6} ${Y+.6}Q${RX} ${Y+3.8} ${RX+3.6} ${Y+.6}`,K,1.6);ln(`M${LX-3.6} ${Y+1}L${LX-4.8} ${Y+2.2}M${RX+3.4} ${Y+1}L${RX+4.6} ${Y+2.2}M${LX-1.4} ${Y+2.6}l-.5 1.3M${RX+1.4} ${Y+2.6}l.5 1.3`,K,.8)}
 else if(fc===1)ln(`M${LX-3.8} ${Y+2.4}Q${LX} ${Y-3.8} ${LX+3.8} ${Y+2.4}M${RX-3.6} ${Y+2.4}Q${RX} ${Y-3.8} ${RX+3.6} ${Y+2.4}`,K,1.7);
 else{const q={0:[3.5,5.4],2:[3.5,4.6],4:[4,5.8],5:[3.6,5.2],6:[3.6,4.6],7:[3.9,5.8]}[fc]||[3.5,5.4];eye(LX,q[0],q[1],-1);eye(RX,q[0]*.94,q[1]*.98,1)}
 {const B=tint(hair,-.42);if(fc===2&&!hurtP)ln(`M${LX-4} ${Y-7.2}L${LX+3} ${Y-5}M${RX+4} ${Y-7.2}L${RX-3} ${Y-5}`,B,1.4);else if(fc===6)ln(`M${LX-3.6} ${Y-5.4}Q${LX} ${Y-7.6} ${LX+3} ${Y-7}M${RX+3.6} ${Y-5.4}Q${RX} ${Y-7.6} ${RX-3} ${Y-7}`,B,1);else ln(`M${LX-3} ${Y-7.2}Q${LX} ${Y-8.8} ${LX+2.8} ${Y-7.6}M${RX+3} ${Y-7.2}Q${RX} ${Y-8.8} ${RX-2.6} ${Y-7.6}`,B,1)}
 for(const [a,b] of [[-10,11],[14.6,10.8]]){E(a,b,3,1.7,'rgba(255,110,120,.36)',null);ln(`M${a-1.6} ${b+.7}l.7 -1.4M${a} ${b+.7}l.7 -1.4M${a+1.5} ${b+.6}l.6 -1.2`,'rgba(228,80,100,.6)',.55)}
 ln('M3 8.4L3.4 8.9',SX,.8);{const M=2.6;if(hurtP)A(`M${M-2.6} 13Q${M} 10 ${M+2.6} 13Q${M+1.8} 15 ${M} 15Q${M-1.8} 15 ${M-2.6} 13Z`,'#b83a4a',K,.8);else if(atk){A(`M${M-3} 10.8Q${M} 9.8 ${M+3} 10.8Q${M+2.6} 15 ${M} 15.2Q${M-2.6} 15 ${M-3} 10.8Z`,'#a82e40',K,.9);A(`M${M-1.9} 13.6Q${M} 12.4 ${M+1.9} 13.6Q${M+1.2} 14.8 ${M} 14.8Q${M-1.2} 14.8 ${M-1.9} 13.6Z`,'#ff949c',null);ln(`M${M-2.2} 11.3Q${M} 10.7 ${M+2.2} 11.3`,'#fff',.9)}else if(fc===5)ln(`M${M-3} 11Q${M-1.6} 13 ${M} 11.4Q${M+1.6} 13 ${M+3} 11`,K,.9);else if(fc===2)ln(`M${M-2} 12.4Q${M} 11.2 ${M+2.2} 12.2`,K,1);else if(fc===7||fc===1){A(`M${M-2.8} 10.9Q${M} 11.9 ${M+2.8} 10.9Q${M+2} 14.2 ${M} 14.2Q${M-2} 14.2 ${M-2.8} 10.9Z`,'#c04454',K,.8);ln(`M${M-1.2} 13.4Q${M} 12.7 ${M+1.2} 13.4`,'#ff9aa0',.9)}else ln(`M${M-2.2} 11.4Q${M} 13.2 ${M+2.2} 11.4`,K,.95)}
 /* 耳 */
 if(lk.ear){A('M-15.4 2Q-22 -1 -29 -8Q-28 3 -21.4 7.6Q-18 9.4 -15 8Z',skin,IS,W);A('M-17 4Q-22 1.4 -25.4 -3.4Q-24 3 -19.4 6Z',SX,null);A('M18.6 2Q23 0 27.4 -5.6Q27 2 22.6 6.4Q20 8 18 7Z',SD,IS,W)}
 else if(hs!==1&&hs!==2&&hs!==6){A('M-15.4 2.4Q-19.8 .8 -19.4 5.4Q-18.6 9.4 -14.6 8.4Z',skin,IS,.8);ln('M-16.6 4.4Q-18.4 4.4 -17.6 6.6',SX,.7)}
 /* 前髪 */
 if(hs===6){dome();for(const [a,b,r] of [[-18,-6,6.4],[-15,-14,7],[-7,-20,7],[2,-22,7.2],[11,-20,7],[18,-13,6.8],[20.6,-5,6],[14,-8,6],[6.4,-9.4,6.2],[-1.4,-9.6,6.2],[-9.4,-8.4,6.2]])curl(a,b,r)}
 else{if(hs===3){const L=HLOCKS[3];L.slice(0,8).forEach(a=>lock(a));dome();L.slice(8).forEach(a=>lock(a))}else{dome();locks(HLOCKS[hs]||HLOCKS[0])}
  if(hs===4)ln('M4 -23Q3 -20 4 -17',HI,.7);if(hs===5)ln('M13 -20Q0 -17 -10 -8M12 -21Q2 -20 -12 -13',HI,.6);
  if(!lk.hat){/* つやの輪 */A('M-15.4 -10.6L-13.8 -14.6L-11.4 -13L-10 -17L-6.6 -14.6L-5 -18.6L-1.4 -15.4L1 -19.2L4.4 -15.6L7.4 -18.8L10 -14.8L13 -17L14.6 -13L17 -14.2L18.2 -10.4L15.6 -11.4L13 -14L10 -12.6L7 -16L4 -13.6L1 -16.8L-2 -13.4L-5 -16L-7.4 -12.6L-10.4 -14.6L-12 -11.4Z',tint(hair,.56),null)}
  if(hs===0||hs===1)lock([1,-22,-3,-28,-9,-27,3.6,.06])}
 const bow=(a,b,s,c1,c2)=>{cx.save();cx.translate(a,b);cx.scale(s,s);A('M0 0Q-11 -10 -12 -2Q-12 7 0 1Q12 7 13 -2Q12 -10 0 0Z',c1,c2,1);A('M-2 0L-10 3.6L-3 1.4ZM2 0L11 3.6L3 1.4Z',tint(c1,-.24),null);ln('M-3 -1.2L-9 -4.6M3 -1.2L10 -4.6',tint(c1,.4),.8);A('M-1 1L-5 9L-2 8L0 2L3 8L6 9L1.6 1Z',c1,c2,.8);E(0,0,2.5,2.7,tint(c1,.2),c2,.9);cx.restore()};
 if(lk.bow){bow(-17,-12,.95,'#2e2638','#0c0810');bow(19,-12,.8,'#2e2638','#0c0810');bow(4,-23.4,1.05,'#ffb0d4','#8a2a5a');cx.save();cx.translate(4,-23.4);A('M0 -5L1.5 -1.6L5 -1.4L2.2 .8L3.2 4.4L0 2.4L-3.2 4.4L-2.2 .8L-5 -1.4L-1.5 -1.6Z','#ffe04a','#a8640e',.8);cx.restore()}
 else if(hs===4){bow(-16,-12,.85,'#ff6a8a','#7a1a34');bow(18,-12,.72,'#ff6a8a','#7a1a34')}
 if(hs===5){bow(-13,-17,.8,'#ff6a5a','#7a1a1a')}
 if(lk.hat)hatD();
 cx.restore();
 /* ===== 手前のうでと武器 ===== */
 cx.save();cx.translate(0,bodyY);
 {const w=lk.wpn,bowW=w==='bow',thr=w==='spear'||w==='fist'||w==='dagger';let hx,hy,ex,ey,r;
  if(atk){if(bowW){hx=16;hy=-32;ex=11;ey=-33;r=-.1}else if(thr){hx=9+ap*11;hy=-31;ex=8+ap*4;ey=-30;r=.12}else{const a=-2.3+Math.min(1,ap*1.5)*2.7;hx=6+Math.cos(a)*12;hy=-33+Math.sin(a)*12;ex=6+Math.cos(a)*6;ey=-32+Math.sin(a)*6+1;r=a+.12}}
  else if(jump){hx=14;hy=-32;ex=11.4;ey=-31;r=-1.0}else{hx=12.6-st*4;hy=-20;ex=11-st*1.4;ey=-27;r=(/staff|spear|hammer|rod/.test(w)?-.5:bowW?-.75:-.72)+st*.12}
  cx.save();cx.translate(hx,hy);cx.rotate(r);cx.scale(.88,.88);drawWpn(w,atk,lk.wl);cx.restore();arm(6.2,-34.6,ex,ey,hx,hy,0);
  if(ol==='warrior')for(const [px,s] of [[-7,-1],[7.4,1]])for(const q of n>5?[1,0]:[0]){const T=-38.4-q*2.6,o=5.8+q*.8;A(`M${px-s*o*.7} ${T+1}Q${px} ${T-4.6} ${px+s*o} ${T+2.4}Q${px+s*(o+.6)} ${T+6} ${px+s*o*.55} ${T+7}Q${px-s*1.4} ${T+7.4} ${px-s*o*.7} ${T+1}Z`,LG(T-3,T+7,C4,col,C2),I,.9);if(!q){ln(`M${px-s*1.6} ${T+5.8}Q${px+s*2.4} ${T+7} ${px+s*o} ${T+4}`,trim,1.1);ln(`M${px-s*1.6} ${T}Q${px+s*1.6} ${T-1.8} ${px+s*3.4} ${T+.4}`,'#fff',.9);E(px+s*2.2,T+3,.9,.9,trim,TI,.5)}}}
 cx.restore();
 if(n>8&&!climb){const c=n>10?'#ffe98a':'#c8a8ff';for(let i=0;i<4;i++){const u=(t*.55+i*.27)%1,a=i*1.9+t*.3;cx.save();cx.globalAlpha*=Math.sin(u*3.14)*.9;cx.translate(Math.cos(a)*20,-14-u*56);cx.scale(.5+u*.2,.5+u*.2);A('M0 -5L1.2 -1.2L5 0L1.2 1.2L0 5L-1.2 1.2L-5 0L-1.2 -1.2Z',c,null);cx.restore()}}
 cx.restore();
}
/* 装備の見た目：段階ごとの色と形はアイコンと同じ */
const tierOf=lv=>[10,25,45,70,100,130,160,185].filter(x=>(lv||1)>=x).length;
function eqVis(eq){eq=eq||{};const v={},P5={head:'m',body:'m',bottom:'t',shoes:'h',glove:'t',cape:'g'};for(const k in P5){const it=eq[k];if(it){const c=ICO.T[tierOf(it.lv)][P5[k]];v[k]=k==='bottom'?tint(c,-.15):c}}if(eq.wpn&&eq.wpn.w){v.w=eq.wpn.w;v.wl=tierOf(eq.wpn.lv)}if(eq.head)v.hl=tierOf(eq.head.lv);return v}

/* ===== 敵の絵（左向き・100×100の枠に描いて大きさに合わせる） ===== */
const MOBART=(()=>{
let X=1,Y=1,U=1,LWm=2,F=0,K=INK;
const q=(d,f,s=K,w=LWm)=>{const p=new Path2D();p.addPath(p2(d),new DOMMatrix([X,0,0,Y,0,0]));if(f){cx.fillStyle=f;cx.fill(p)}if(s){cx.strokeStyle=s;cx.lineWidth=w;cx.lineJoin=cx.lineCap='round';cx.stroke(p)}};
const e=(x,y,a,b,f,s=K,w=LWm,r=0)=>E(x*X,y*Y,a*U,b*U,f,s,w,r);     // 丸（形がつぶれない）
const o=(x,y,a,b,f,s=K,w=LWm,r=0)=>E(x*X,y*Y,a*X,b*Y,f,s,w,r);     // 枠に合わせてのびる丸
const G=(c,y0=-100,y1=0)=>LG(y0*Y,y1*Y,tint(c,.24),c,tint(c,-.2));
const li=(d,c=K,w=LWm)=>q(d,null,c,w);
const at=(x,y,s,fn)=>{cx.save();cx.translate(x*X,y*Y);cx.scale(s,s);fn();cx.restore()};
/* 目：a=つり目 g=光る目 s=眠そう */
const eye=(x,y,r,m)=>{if(m==='g'){e(x,y,r*1.9,r*1.9,RG(x*X,y*Y,r*1.9*U,'rgba(255,240,140,.7)','rgba(255,240,140,0)'),null);e(x,y,r*.8,r*.9,'#fff6b0','#d87a1a',LWm*.6);return}
 if(m==='s'){li(`M${x-r*.9} ${y}Q${x} ${y+r*.9} ${x+r*.9} ${y}`,INK,LWm*1.2);return}
 e(x,y,r*.82,r*1.12,'#2c1c2c',null);e(x-r*.28*U/X*1,y-r*.42*U/Y,r*.34,r*.4,'#fff',null);e(x+r*.2,y+r*.5*U/Y,r*.2,r*.2,'#c8b8e8',null)};
const face=(x,y,r,gap,m,mo=1)=>{eye(x-gap,y,r,m);eye(x+gap*.8,y,r,m);const u=U/X,v=U/Y;
 if(m==='a'){const d=r*1.3;li(`M${x-gap-d*u} ${y-d*1.5*v}L${x-gap+d*.8*u} ${y-d*.95*v}`,INK,LWm*1.5);li(`M${x+gap*.8+d*u} ${y-d*1.5*v}L${x+gap*.8-d*.8*u} ${y-d*.95*v}`,INK,LWm*1.5)}
 if(m!=='g'){e(x-gap-r*1.1*u,y+r*1.5*v,r*.6,r*.36,'rgba(255,100,120,.4)',null);e(x+gap*.8+r*1.1*u,y+r*1.5*v,r*.6,r*.36,'rgba(255,100,120,.4)',null)}
 if(mo===1)li(`M${x-r*.6*u} ${y+r*1.35*v}Q${x-r*.1*u} ${y+r*2*v} ${x+r*.4*u} ${y+r*1.35*v}`,INK,LWm*.9);
 if(mo===2){q(`M${x-r*1.1*u} ${y+r*1.4*v}Q${x} ${y+r*3.1*v} ${x+r*.9*u} ${y+r*1.4*v}Z`,'#8a2a3e',INK,LWm*.8);q(`M${x-r*.5*u} ${y+r*1.5*v}L${x-r*.2*u} ${y+r*2.2*v}L${x+r*.1*u} ${y+r*1.5*v}Z`,'#fff',null)}};
const shine=(x,y,a,b)=>o(x,y,a,b,'rgba(255,255,255,.6)',null,0,-.4);
const glow=(x,y,r,c)=>e(x,y,r,r,RG(x*X,y*Y,r*U,c+'aa',c+'00'),null);
const S='M-47 -26Q-46 -88 0 -92Q46 -88 47 -26Q47 -1 0 -1Q-47 -1 -47 -26Z';
const slime=(c,fn,m)=>{q(S,G(c));q('M-38 -12Q0 6 38 -12Q34 -4 0 -4Q-34 -4 -38 -12Z',tint(c,-.25),null);shine(-22,-72,12,7);if(fn)fn(c);face(-6,-42,11,18,m)};
const leaf=(x,y,s,a,c='#6ad04a')=>{cx.save();cx.translate(x*X,y*Y);cx.rotate(a);cx.scale(s*U,s*U);A('M0 0Q-12 -12 0 -30Q12 -12 0 0Z',c,K,LWm/(s*U));A('M0 -3V-20',null,tint(c,-.35),LWm*.7/(s*U));cx.restore()};
const wing=(x,y,s,c,fl)=>{const u=F?-18:12;q(`M${x} ${y}Q${x+14*s} ${y-44*s+u} ${x+46*s} ${y-46*s+u}Q${x+44*s} ${y-30*s+u*.7} ${x+40*s} ${y-24*s+u*.6}Q${x+38*s} ${y-12*s+u*.4} ${x+30*s} ${y-10*s+u*.3}Q${x+18*s} ${y+4*s} ${x} ${y}Z`,G(c,y-60,y+10));li(`M${x+8*s} ${y-6*s}Q${x+22*s} ${y-24*s+u*.6} ${x+38*s} ${y-32*s+u*.8}`,tint(c,-.3),LWm*.8)};
const bwing=(x,y,s,c)=>{const u=F?-20:14;q(`M${x} ${y}Q${x+10*s} ${y-40*s+u} ${x+44*s} ${y-54*s+u}Q${x+40*s} ${y-34*s+u} ${x+48*s} ${y-18*s+u}Q${x+36*s} ${y-22*s+u*.6} ${x+30*s} ${y-4*s+u*.4}Q${x+20*s} ${y-12*s} ${x+12*s} ${y+6*s}Z`,G(c,y-60,y+10));li(`M${x+4*s} ${y-6*s}L${x+42*s} ${y-50*s+u}M${x+8*s} ${y-4*s}L${x+30*s} ${y-8*s+u*.4}`,tint(c,-.4),LWm*.8)};
const flame=(x,y,s,c='#ff8a2a')=>{const w=F?3:-3;q(`M${x-14*s} ${y}Q${x-22*s} ${y-20*s} ${x-6*s+w} ${y-38*s}Q${x-4*s} ${y-28*s} ${x+2*s} ${y-26*s}Q${x+8*s} ${y-38*s} ${x+3*s+w} ${y-52*s}Q${x+24*s} ${y-32*s} ${x+14*s} ${y}Z`,c);q(`M${x-7*s} ${y}Q${x-10*s} ${y-12*s} ${x+w*.5} ${y-24*s}Q${x+11*s} ${y-12*s} ${x+7*s} ${y}Z`,'#ffe670',null)};
/* ---- 四つ足 ---- */
function quad(c,z={}){const U0=U;U*=1.24;quad2(c,z);U=U0}
function quad2(c,z){const tl=z.tall?14:0,lg=z.leg||tint(c,-.3),hx=-27,hy=-56-tl,fx=F?4:-4;
 if(z.tail==='fox')q('M38 -50Q56 -58 50 -84Q70 -62 60 -40Q52 -26 36 -34Z',G(c));else if(z.tail==='long')li('M40 -48Q60 -44 56 -68Q54 -78 60 -82',K,LWm*2+5*U),li('M40 -48Q60 -44 56 -68Q54 -78 60 -82',z.tc||c,5*U);else if(z.tail==='fire')flame(50,-50,.8);else if(z.tail==='puff')e(47,-54,8,8,z.tc||'#fff6e8');else if(z.tail==='spike'){q('M36 -58Q62 -56 66 -26Q50 -28 36 -34Z',G(c));q('M64 -30L76 -34L68 -18Z',z.spk||'#fff0d0')}else li('M42 -54Q52 -58 50 -68',K,LWm*2.2),li('M42 -54Q52 -58 50 -68',c,LWm*1.1);
 for(const [a,b] of [[-6+fx,1],[32-fx,1],[-14-fx,0],[22+fx,0]])q(`M${a-6} -34H${a+6}L${a+7} -5Q${a+8} 0 ${a+2} 0H${a-9}Q${a-9} -5 ${a-6} -7Z`,b?tint(lg,-.2):lg);
 if(z.wing)bwing(8,-66,1.05,z.wing);
 if(z.wool){for(const [a,b,r] of [[-10,-36,15],[8,-32,15],[26,-36,15],[38,-50,14],[28,-66,15],[8,-70,16],[-10,-64,15]])e(a,b,r,r,c);o(12,-50,30,22,c,null);for(const [a,b] of [[0,-50],[18,-44],[26,-58],[8,-62]])li(`M${a-5} ${b}Q${a} ${b-7} ${a+5} ${b}`,tint(c,-.2),LWm*.9)}
 else{o(12,-48,36,25,G(c,-78,-20));if(z.belly)o(10,-34,26,10,z.belly,null)}
 if(z.spikes)for(const [a,b] of [[-4,-70],[10,-75],[24,-72],[37,-63]])q(`M${a-8} ${b+6}L${a+2} ${b-15}L${a+9} ${b+7}Z`,z.spikes);
 if(z.rocks)for(const [a,b,r] of [[-2,-68,9],[14,-74,12],[31,-67,10]])q(`M${a-r} ${b+7}L${a-r*.6} ${b-r*.7}L${a+r*.4} ${b-r}L${a+r} ${b+4}Z`,z.rocks);
 if(z.grass)for(const a of [-4,10,24])at(a,-68,U*.75,()=>S0.grass(0,0,1.1,'#6cc850'));
 if(z.stripe)li('M4 -72L8 -58M18 -74L20 -58M32 -68L31 -55',z.stripe,LWm*2.2);
 if(z.stars)for(const [a,b,r] of [[4,-54,4],[20,-62,3],[28,-44,4.4],[12,-38,2.6]])at(a,b,U*r/4,()=>A('M0 -5L1.4 -1.4L5 0L1.4 1.4L0 5L-1.4 1.4L-5 0L-1.4 -1.4Z','#fff6c0',null));
 if(tl)q(`M-20 -72L-36 -70Q-28 -48 -16 -36L2 -52Z`,G(c));
 if(z.mane){for(let i=0;i<9;i++){const a=i*.7+.2;e(hx+Math.cos(a)*20*U/X+3,hy+Math.sin(a)*20*U/Y,10,10,z.mane)}}
 const er=(a,sg)=>{if(z.ear==='pt')q(`M${hx+a-9} ${hy-13}L${hx+a+sg*3} ${hy-38}L${hx+a+9} ${hy-11}Z`,c),q(`M${hx+a-4} ${hy-16}L${hx+a+sg*2} ${hy-29}L${hx+a+4} ${hy-15}Z`,'#ffb0b8',null);else if(z.ear==='rd')e(hx+a,hy-20*U/Y,8,8,c),e(hx+a,hy-20*U/Y,4,4,'#ffb0b8',null);else if(z.ear==='fl')q(`M${hx+a} ${hy-12}Q${hx+a+sg*18} ${hy-22} ${hx+a+sg*22} ${hy-6}Q${hx+a+sg*12} ${hy-3} ${hx+a} ${hy-12}Z`,c)};er(12,1);
 if(z.horn==='antler')for(const g of [-1,1])li(`M${hx+g*7} ${hy-15}Q${hx+g*10} ${hy-32} ${hx+g*22} ${hy-38}M${hx+g*10} ${hy-26}L${hx+g*4} ${hy-38}`,K,LWm*2+3*U),li(`M${hx+g*7} ${hy-15}Q${hx+g*10} ${hy-32} ${hx+g*22} ${hy-38}M${hx+g*10} ${hy-26}L${hx+g*4} ${hy-38}`,'#d8a870',3.4*U);
 e(hx,hy,21,20,G(z.hc||c,hy-24,hy+22));
 if(z.horn==='curl')for(const g of [16]){e(hx+g,hy-7,11,11,z.hrc||'#e8d8b0');e(hx+g,hy-7,5,5,tint(z.hrc||'#e8d8b0',-.25))}
 if(z.horn==='big')q(`M${hx-9} ${hy-13}Q${hx-32} ${hy-26} ${hx-26} ${hy-52}Q${hx-14} ${hy-34} ${hx+3} ${hy-20}Z`,z.hrc||'#fff0cc'),q(`M${hx+7} ${hy-16}Q${hx+6} ${hy-38} ${hx+26} ${hy-48}Q${hx+24} ${hy-26} ${hx+19} ${hy-11}Z`,z.hrc||'#fff0cc');
 if(z.horn==='goat')q(`M${hx-6} ${hy-16}Q${hx-2} ${hy-36} ${hx+20} ${hy-36}Q${hx+8} ${hy-28} ${hx+5} ${hy-15}Z`,'#e8dcc0');
 er(-10,-1);
 const snx=hx-15*U/X;if(z.snout!=='none'){e(snx,hy+8*U/Y,z.snout==='wolf'?12:10,z.snout==='wolf'?7:8,z.sc||tint(c,.35));if(z.snout==='wolf'||z.snout==='cat')e(snx-9*U/X,hy+4*U/Y,3.6,2.8,'#33202c',null);else{e(snx-4,hy+7*U/Y,1.6,2.4,INK,null);e(snx+2,hy+7*U/Y,1.6,2.4,INK,null)}}
 if(z.tusk)q(`M${snx-3} ${hy+13*U/Y}Q${snx-13} ${hy+11*U/Y} ${snx-11} ${hy-3*U/Y}Q${snx-5} ${hy+4*U/Y} ${snx+4} ${hy+9*U/Y}Z`,'#fff6e0');
 if(z.whisk)li(`M${snx+4} ${hy+8}L${snx-14} ${hy+3}M${snx+4} ${hy+11}L${snx-13} ${hy+13}`,INK,LWm*.6);
 eye(hx-9*U/X,hy-2,z.er||4.6,z.eye);eye(hx+6*U/X,hy-2,z.er||4.6,z.eye);if(z.eye==='a')li(`M${hx-16*U/X} ${hy-13*U/Y}L${hx-4*U/X} ${hy-8*U/Y}M${hx+13*U/X} ${hy-13*U/Y}L${hx+2*U/X} ${hy-8*U/Y}`,INK,LWm*1.4);
 if(z.beard)q(`M${snx} ${hy+14}L${snx+4} ${hy+30}L${snx+12} ${hy+13}Z`,'#fff6e8');
 if(z.collar)q(`M${hx-4} ${hy+17}Q${hx+16} ${hy+18} ${hx+22} ${hy+2}L${hx+26} ${hy+6}Q${hx+20} ${hy+26} ${hx-4} ${hy+24}Z`,z.collar);
 if(z.gem)e(hx-2,hy-14*U/Y,4.4,5.4,z.gem)}
/* ---- 鳥 ---- */
function bird(c,z={}){const w=z.w2||tint(c,-.15);q('M34 -48L62 -62L56 -46L66 -40L52 -34L56 -24L32 -30Z',w);li('M-4 -16L-8 -1M10 -16L10 -1M-14 -1H-2M4 -1H16','#e8922a',LWm*1.7);
 q('M-34 -44Q-30 -72 4 -72Q42 -68 46 -46Q34 -14 4 -12Q-28 -14 -34 -44Z',G(c));o(-2,-28,24,13,z.belly||'#fff4e0',null);e(-24,-66,20,19,G(z.hd||c,-90,-46));
 if(z.crest)q('M-20 -84Q-18 -102 0 -108Q-8 -96 -4 -92Q6 -98 14 -96Q2 -88 -6 -78Z',z.crest);q('M-41 -68L-60 -58L-40 -53Z','#ffb03a');eye(-30,-70,z.er||5,z.eye);eye(-17,-70,z.er||5,z.eye);if(z.eye==='a')li('M-37 -82L-27 -77M-10 -82L-20 -77',INK,LWm*1.4);wing(-6,-44,1.15,w);if(z.bolt)q('M14 -58L2 -40H10L4 -26L22 -46H13L20 -58Z','#fff08a',K,LWm*.8)}
function bat(c,z={}){cx.save();cx.scale(-1,1);bwing(8,-46,1.05,z.w||tint(c,-.1));cx.restore();bwing(8,-46,1.05,z.w||tint(c,-.1));q('M-17 -66L-19 -92L-3 -74ZM17 -66L19 -92L3 -74Z',c);e(0,-48,22,21,G(c,-74,-22));face(0,-52,5.5,9,'a',2);if(z.metal)li('M-14 -36Q0 -28 14 -36',tint(c,.5),LWm)}
/* ---- 虫 ---- */
function beetle(c,z={}){li('M-24 -14L-34 0M-4 -12L-8 0M18 -12L24 0M34 -16L44 0',K,LWm*2);q('M-30 -12Q-32 -84 12 -86Q50 -80 48 -12Z',G(c));li('M4 -85Q-4 -46 0 -12',tint(c,-.45),LWm);if(z.dots)for(const [a,b] of [[18,-62],[32,-40],[14,-34]])o(a,b,6,8,z.dots,null);shine(16,-72,12,6);e(-30,-38,17,17,G(z.hd||tint(c,-.3),-60,-18));if(z.horn)q('M-38 -56Q-58 -70 -56 -100Q-46 -78 -26 -60Z',z.horn);else li('M-34 -60Q-38 -80 -50 -82M-22 -60Q-18 -82 -28 -92',K,LWm);eye(-37,-40,5,z.eye);eye(-24,-40,5,z.eye);li('M-36 -26Q-31 -22 -27 -26',INK,LWm*.8);if(z.cry)for(const [a,b,s] of [[6,-80,.34],[24,-76,.44],[38,-62,.3]])at(a,b,U*s*1.5,()=>S0.crystal(0,6,1,z.cry))}
function spider(c){for(const g of [-1,1])for(const [a,b,d] of [[14,-60,46],[16,-46,50],[14,-34,44],[10,-26,34]])li(`M${g*a} ${b}Q${g*d} ${b-28} ${g*(d+(F?2:-2))} -1`,K,LWm*2.1);o(8,-52,32,34,G(c));q('M8 -76L16 -64L8 -52L0 -64Z','#ff6a6a',K,LWm*.8);e(-14,-36,18,16,G(tint(c,.1),-54,-20));for(const [a,b,r] of [[-22,-40,5],[-8,-40,5],[-18,-50,2.6],[-11,-50,2.6]])eye(a,b,r);q('M-22 -26L-19 -16L-16 -26ZM-12 -26L-9 -16L-6 -26Z','#fff',K,LWm*.7)}
function scorp(c){li('M30 -30Q62 -40 50 -74Q42 -92 22 -86',K,LWm*2+11*U);li('M30 -30Q62 -40 50 -74Q42 -92 22 -86',c,10*U);q('M26 -94L4 -84L24 -74Z','#b0484a');li('M-12 -10L-20 0M4 -10L2 0M18 -10L24 0',K,LWm*1.8);o(6,-26,36,20,G(c,-50,-4));li('M2 -44Q-4 -26 2 -8M18 -42Q14 -26 18 -10',tint(c,-.3),LWm);for(const [a,b] of [[-44,-34],[-34,-54]])q(`M${a+14} ${b+10}Q${a-14} ${b+12} ${a-12} ${b-8}Q${a-4} ${b-18} ${a+6} ${b-14}L${a-1} ${b-4}L${a+14} ${b-9}Q${a+18} ${b+2} ${a+14} ${b+10}Z`,tint(c,.12));eye(-22,-30,5);eye(-10,-30,5)}
/* ---- 植物 ---- */
function plant(c,z={}){const st='#5cb04a';li('M0 -2Q-6 -24 0 -46',K,LWm*2+8*U);li('M0 -2Q-6 -24 0 -46',st,8*U);leaf(-6,-6,1.05,-1.15,st);leaf(6,-6,1.05,1.15,st);if(z.petal){for(let i=0;i<z.n;i++){const a=i*2*Math.PI/z.n+(F?.12:-.06);E(Math.cos(a)*26*U,-64*Y+Math.sin(a)*24*U,13*U,(z.fat?13:8)*U,z.petal,K,LWm,a)}}e(0,-64,23,21,G(c,-88,-40));if(z.top)z.top();face(-3,-64,6.6,10,z.eye,z.mo||1)}
/* ---- 人型 ---- */
function hum(z){const bc=z.robe,sk=z.skin||'#f8d8bc',R=z.R||25,hy=-70,fx=F?3:-3;
 if(z.wing){cx.save();cx.scale(-1,1);bwing(10,-46,1,z.wing);cx.restore();bwing(10,-46,1,z.wing)}
 if(z.cape)q(`M-22 -52Q${-42+fx} -20 -40 -3Q-20 2 0 -4Q22 2 42 -3Q${40+fx} -24 22 -52Z`,G(z.cape));
 if(z.hairb)q(`M-30 -76Q-46 -40 ${-36+fx} -16Q-20 -8 -8 -20L10 -20Q24 -8 38 -18Q46 -42 30 -76Z`,G(z.hairb));
 if(z.gown)q(`M-20 -52Q-24 -24 -44 -2Q-22 5 0 0Q22 5 44 -2Q24 -24 20 -52Z`,G(bc)),li('M-14 -40Q-14 -18 -22 -4M12 -40Q14 -18 22 -4',tint(bc,-.3),LWm*.9),li('M-40 -5Q-20 2 0 -3Q22 2 40 -5',z.trim||'#ffe08a',LWm*1.3);
 else{for(const g of [-1,1]){const a=g*12+g*fx*.5;q(`M${a-9} -24H${a+9}L${a+8} -7H${a-9}Z`,z.pants||tint(bc,-.35));q(`M${a-14} 0Q${a-15} -11 ${a-4} -11H${a+9}V0Z`,z.boot||'#7a5238')}
  q('M-22 -52Q-28 -36 -26 -18Q0 -10 26 -18Q28 -36 22 -52Z',G(bc,-60,-10));q('M-26 -26Q0 -18 26 -26L26 -20Q0 -12 -26 -20Z',z.belt||'#8a5a34',K,LWm*.8)}
 if(z.plate){li('M0 -50V-28M-16 -44Q0 -34 16 -44',tint(bc,-.35),LWm);q('M-6 -44L0 -36L6 -44L0 -50Z',z.gem||'#6ae0ff',K,LWm*.8);for(const g of [-1,1])q(`M${g*16} -54Q${g*40} -58 ${g*36} -36Q${g*24} -34 ${g*16} -42Z`,tint(bc,.18))}
 const ears=z.ears;if(ears)q(`M-22 -74Q-44 -92 -56 -84Q-48 -62 -20 -60ZM22 -74Q44 -92 56 -84Q48 -62 20 -60Z`,sk);
 e(0,hy,R,R*.92,G(sk,-96,-46));
 if(z.hair)q('M-30 -62Q-36 -98 0 -99Q36 -98 31 -62Q27 -70 24 -80Q14 -74 6 -84Q-4 -72 -14 -78Q-26 -72 -30 -62Z',G(z.hair,-100,-60));
 const m=z.eye||'a';
 if(z.helm){q('M-32 -58Q-36 -100 0 -101Q36 -100 32 -58L24 -48V-68Q0 -78 -24 -68V-48Z',G(z.helm,-102,-46));q('M-24 -68Q0 -78 24 -68V-56Q0 -48 -24 -56Z','#2a2034',K);eye(-9,-63,4,'g');eye(8,-63,4,'g');if(z.plume)q(`M-2 -100Q${10+fx} -126 34 -112Q26 -104 30 -92Q14 -100 4 -96Z`,z.plume);li('M0 -100V-74',tint(z.helm,.45),LWm)}
 else if(z.hood){q('M-34 -52Q-40 -96 -2 -104Q40 -98 35 -52L24 -46Q28 -84 0 -84Q-28 -84 -24 -46Z',G(z.hood,-104,-46));if(z.mask)q('M-24 -64Q0 -56 24 -64Q24 -46 0 -46Q-24 -46 -24 -64Z',z.mask);face(-2,-69,6,10,m,z.mask?0:1)}
 else face(-2,-66,6.6,11,m,z.mo??2);
 if(z.crown)q('M-24 -88L-30 -112L-14 -100L0 -118L14 -100L30 -112L24 -88Q0 -80 -24 -88Z','#ffd24a'),e(0,-94,4,4,'#ff5a7a',K,LWm*.7);
 if(z.witch)q(`M-40 -84Q0 -72 40 -84Q36 -94 22 -95Q16 -118 ${28+fx} -130Q0 -128 -18 -95Q-36 -94 -40 -84Z`,G(z.witch,-130,-76)),q('M-19 -93Q0 -86 22 -93L23 -99Q0 -92 -17 -99Z','#ffd24a',K,LWm*.7);
 if(z.horns)q('M-18 -90Q-36 -96 -32 -116Q-20 -106 -6 -95ZM18 -90Q36 -96 32 -116Q20 -106 6 -95Z',z.horns);
 if(z.tuft)q('M-8 -90Q-10 -104 2 -110Q2 -100 12 -104Q8 -96 10 -90Z',z.tuft);
 // 腕と武器
 const hx=-32,hy2=-32,A1=(a,b)=>e(a,b,7,7,z.hand||sk);A1(30,-32);
 const W=z.wpn;cx.save();cx.translate(hx*X,hy2*Y);cx.rotate(F?-.12:.06);const k=U*(z.wk||1);cx.scale(k,k);const D=(d,f)=>A(d,f,K,LWm/k);
 if(W==='club')D('M-4 10L-8 -34Q-8 -48 3 -48Q14 -46 10 -32L4 10Z','#a8713e'),E(1,-38,2.4,2.4,'#e8dcc0',K,1);
 if(W==='sword')D('M-4 -8V-50L0 -60L5 -50V-8Z',z.wc||'#d8e4f0'),D('M-12 -10H13V-4H-12Z','#ffc84a'),D('M-3 -4H4V9H-3Z','#6a4632');
 if(W==='pick')D('M-3 12V-46H3V12Z','#a8713e'),D('M-24 -34Q0 -56 24 -34Q0 -42 -24 -34Z','#a8b0c0');
 if(W==='lance')D('M-2 26V-46H3V26Z','#8a5c3a'),D('M0 -74L10 -52L0 -42L-9 -52Z',z.wc||'#d8e4f0');
 if(W==='staff'){D('M-2 28V-42H3V28Z','#8a5c3a');E(0,-50,20,20,RG(0,-50,20,(z.wc||'#c88aff')+'cc',(z.wc||'#c88aff')+'00'),null);E(0,-50,9,9,z.wc||'#c88aff',K,LWm/k)}
 if(W==='dagger')D('M-3 -5L-5 -26Q0 -36 6 -38L5 -5Z','#d8e0ea'),D('M-8 -6H9V-1H-8Z','#8a5a34');
 if(W==='mace'){D('M-3 14V-32H4V14Z','#7a6a5a');for(let i=0;i<8;i++){const a=i*.785;D(`M${Math.cos(a-.3)*13} ${-42+Math.sin(a-.3)*13}L${Math.cos(a)*24} ${-42+Math.sin(a)*24}L${Math.cos(a+.3)*13} ${-42+Math.sin(a+.3)*13}Z`,'#c8ccd8')}E(0,-42,14,14,'#8a90a0',K,LWm/k)}
 if(W==='bag'){D('M-14 6Q-20 24 0 26Q20 24 14 6Q6 0 -14 6Z','#d0a05a');E(0,16,5,5,'#ffd24a',K,1)}
 if(W==='lamp'){D('M0 0V10',null);E(0,20,20,20,RG(0,20,20,'#a0f0a0cc','#a0f0a000'),null);BX(-7,10,14,18,3,'#c8ffb0',K,LWm/k)}
 cx.restore();A1(hx,hy2)}
const gob=(c,z={})=>hum({skin:c,robe:'#a8784a',ears:1,R:27,wpn:'club',pants:tint(c,-.2),boot:tint(c,-.3),eye:'a',mo:2,...z});
/* ---- 岩の巨人 ---- */
function golem(c,z={}){const g=z.g||'#6ae8ff',fx=F?2:-2;
 q('M-34 -28H-8L-6 0H-38ZM8 -28H34L38 0H6Z',G(tint(c,-.14),-30,0));
 q(`M30 -70Q56 -76 58 -50L62 ${-22+fx}Q62 -8 48 -8Q36 -8 36 ${-22+fx}L32 -44Z`,G(tint(c,-.08)));
 q('M-40 -74Q-30 -88 0 -86Q32 -88 42 -72L36 -34Q20 -20 0 -20Q-22 -20 -36 -34Z',G(c,-88,-20));li('M-22 -72L-14 -58L-24 -46M20 -74L26 -60M8 -32L14 -42',tint(c,-.4),LWm);
 glow(0,-50,24,g);q('M0 -64L13 -50L0 -36L-13 -50Z',g);q('M0 -61L-9 -50H0Z','#fff',null);
 q('M-24 -100Q0 -112 24 -100L26 -78Q0 -68 -26 -78Z',G(tint(c,.08),-110,-70));q('M-20 -93Q0 -99 20 -93V-83Q0 -78 -20 -83Z',tint(c,-.6),K,LWm*.8);e(-9,-88,3.6,3.6,g,null);e(8,-88,3.6,3.6,g,null);
 q(`M-32 -76Q-58 -80 -60 -52L-64 ${-22-fx}Q-64 -6 -48 -6Q-36 -6 -36 ${-22-fx}L-32 -48Z`,G(tint(c,.05)));li(`M-54 ${-18-fx}V${-9-fx*.5}M-46 ${-18-fx}V${-9-fx*.5}`,tint(c,-.4),LWm);shine(-46,-66,6,4);
 if(z.moss)for(const [a,b] of [[-44,-76],[16,-86],[44,-70]])at(a,b,U*1.1,()=>S0.grass(0,0,1,z.moss));
 if(z.fire){flame(0,-102,1.1);flame(-46,-76,.6);flame(46,-72,.6)}
 if(z.cloud)for(const [a,b,r] of [[-40,-82,15],[-24,-92,13],[40,-80,15],[24,-90,13],[-30,-8,13],[-16,-4,12],[16,-4,12],[32,-8,13]])e(a,b,r,r*.8,'#ffffff');
 if(z.crown)q('M-24 -102L-32 -126L-14 -114L0 -132L14 -114L32 -126L24 -102Q0 -110 -24 -102Z','#fff0a0'),e(0,-112,4.5,4.5,'#ff5a6a',K,LWm*.7);
 if(z.gear){e(-26,-34,8,8,'#c8a050');e(-26,-34,3,3,INK,null);e(26,-38,6,6,'#c8a050');e(26,-38,2.4,2.4,INK,null)}
 if(z.helm)q('M-28 -92Q-26 -122 0 -122Q26 -122 28 -92Q0 -102 -28 -92Z',z.helm),q('M-2 -120Q14 -138 28 -124Q16 -122 8 -112Z','#c8503a')}
function croc(c){const j=F?-7:0;q('M34 -44Q70 -40 76 -10Q56 -12 34 -16Z',G(c));q('M18 -14H32V0H14ZM-10 -14H4V0H-14Z',tint(c,-.25));q('M-20 -50Q10 -66 40 -48Q50 -18 30 -10H-10Q-28 -20 -20 -50Z',G(c));q('M-14 -20Q10 -8 34 -20L30 -11H-10Z','#f0e8b8',null);for(const a of [-6,8,22,36,50])q(`M${a-6} ${-54+Math.abs(a-14)*.24}L${a} ${-74+Math.abs(a-14)*.3}L${a+7} ${-54+Math.abs(a-10)*.26}Z`,tint(c,-.2));
 q('M-22 -30Q-50 -26 -62 -20Q-60 -10 -40 -10Q-20 -10 -12 -20Z','#d8788a');q('M-22 -30Q-50 -26 -62 -20Q-60 -8 -40 -8Q-18 -8 -10 -20Z',tint(c,-.1));cx.save();cx.translate(0,j*Y*.7);q('M-10 -62Q-28 -70 -34 -50Q-60 -48 -66 -38Q-66 -28 -54 -29L-14 -28Q0 -40 -10 -62Z',G(tint(c,.1),-70,-24));for(const a of [-58,-49,-40,-31,-22])q(`M${a-4} -29L${a} -20L${a+4} -29Z`,'#fff',K,LWm*.6);eye(-22,-56,5.4,'n');li('M-32 -68L-18 -64',INK,LWm*1.3);e(-60,-42,2,2,INK,null);cx.restore()}
function turtle(c){q('M-26 -14H-8V0H-30ZM16 -14H34L38 0H14Z',tint('#e8a050',-.2));q('M40 -16L58 -10L38 -6Z','#e8a050');e(-36,-32,17,15,G('#f0b060',-50,-16));eye(-44,-35,4.4,'a');eye(-32,-35,4.4,'a');li('M-46 -23Q-40 -20 -36 -23',INK,LWm*.8);q('M-28 -18Q-30 -84 10 -88Q50 -82 50 -18Q10 -6 -28 -18Z',G(c));for(const d of ['M10 -76L26 -64L22 -44H-2L-6 -64Z','M-16 -56L-8 -42L-18 -24','M36 -58L30 -42L40 -24'])li(d,'#ffb03a',LWm*1.6);q('M-30 -20Q10 -6 52 -20V-12Q10 2 -30 -12Z',tint(c,-.3));flame(8,-84,.55)}
function serpent(c,z={}){const w=F?4:-4,d=`M-28 -58Q-8 -84 6 ${-46+w}Q18 -8 34 ${-34-w}Q46 -58 62 -30`;li(d,K,LWm*2+24*U);li(d,c,24*U);li(d,tint(c,.4),6*U);for(const [a,b] of [[-10,-78],[4,-60],[24,-32],[42,-52]])q(`M${a-6} ${b+4}L${a+4} ${b-16}L${a+9} ${b+6}Z`,z.fin||'#fff0a0');e(-34,-56,20,18,G(c,-80,-36));q('M-48 -54Q-66 -52 -64 -42Q-52 -36 -36 -42Z',tint(c,.25));q('M-28 -72Q-20 -94 -2 -96Q-10 -82 -16 -70ZM-40 -74Q-42 -94 -28 -102Q-30 -86 -28 -72Z','#fff0c8');eye(-42,-60,5,'a');eye(-29,-60,5,'a');li('M-52 -40Q-60 -28 -56 -18M-40 -38Q-44 -26 -38 -18',z.fin||'#ffe08a',LWm*1.2)}
const C=MOBS,D={
 leafslime:c=>slime(c,()=>{leaf(0,-88,1.1,-.55);leaf(2,-88,1.25,.4)}),
 fslime:c=>slime(c,()=>{q('M-40 -70Q-30 -100 0 -100Q34 -100 42 -66Q20 -76 0 -72Q-20 -76 -40 -70Z','#4a8a4a');at(16,-94,U*.7,()=>S0.shroom(0,4,.8,'#ff7a6a'));leaf(-14,-94,.8,-.5)}),
 rockling:c=>{q('M-44 -14L-46 -46L-28 -78L4 -90L34 -76L47 -40L40 -8Q0 4 -44 -14Z',G(c));q('M-28 -76L4 -88L10 -66L-14 -58Z',tint(c,.4),null);li('M20 -78L16 -62L28 -50M-38 -28L-26 -20',tint(c,-.4),LWm);face(-6,-38,10,17)},
 magmaslime:c=>slime(c,()=>{li('M-36 -58L-20 -66L-12 -80M22 -82L24 -64L40 -54M-30 -14L-16 -22L-4 -12L12 -20L30 -12','#ffe060',LWm*2.2);flame(4,-86,.62)},'a'),
 pixie:c=>{glow(0,-50,62,'#fff08a');cx.save();cx.scale(-1,1);wing(12,-50,.95,'#dff6ff');cx.restore();wing(12,-50,.95,'#dff6ff');e(0,-46,27,27,G(c));li('M-8 -76Q-14 -96 -24 -94M8 -76Q14 -96 24 -94',K,LWm);e(-24,-94,4,4,'#fff6a0');e(24,-94,4,4,'#fff6a0');face(-2,-44,6.6,11)},
 windfairy:c=>{glow(0,-50,56,'#c0fff0');cx.save();cx.scale(-1,1);wing(10,-46,1.05,'#e8fffa');cx.restore();wing(10,-46,1.05,'#e8fffa');q('M-14 -40Q-20 -14 -8 -2Q0 -10 8 -2Q20 -14 14 -40Z',tint(c,-.1));e(0,-58,23,22,'#ffeedd');q('M-26 -52Q-32 -88 0 -90Q32 -88 28 -50Q22 -60 18 -72Q4 -64 -8 -74Q-20 -66 -26 -52Z','#7adcc0');leaf(4,-86,.8,.4,'#c8f07a');face(-2,-54,5.8,9)},
 starjelly:c=>{for(const a of [-26,-9,9,26])li(`M${a} -38Q${a+(F?9:-9)} -22 ${a} -10Q${a+(F?-6:6)} -4 ${a+2} 0`,K,LWm*2+5*U),li(`M${a} -38Q${a+(F?9:-9)} -22 ${a} -10Q${a+(F?-6:6)} -4 ${a+2} 0`,tint(c,.4),5*U);q('M-46 -40Q-46 -96 0 -98Q46 -96 46 -40Q34 -30 23 -40Q12 -30 0 -40Q-12 -30 -23 -40Q-34 -30 -46 -40Z',G(c));shine(-20,-80,11,6);at(14,-78,U*1.1,()=>A('M0 -9L2.6 -2.6L9 0L2.6 2.6L0 9L-2.6 2.6L-9 0L-2.6 -2.6Z','#fff6a0',INK,1));face(-4,-58,7.6,14)},
 shade:c=>{q(`M-40 -40Q-42 -96 0 -98Q42 -96 40 -40L${44+(F?3:-3)} -4L26 -14L12 0L-2 -14L-16 0L-28 -14L${-44+(F?3:-3)} -4Z`,G('#5c5078'));shine(-18,-80,9,5);face(-4,-58,9,14,'g');li('M-14 -36Q-4 -28 8 -36','#ff9ab8',LWm*1.4)},
 sludge:c=>{q('M-50 -8Q-50 -30 -36 -36Q-42 -74 -10 -84Q14 -96 30 -74Q44 -58 38 -36Q52 -28 50 -8Q34 2 20 -4Q4 4 -12 -3Q-34 4 -50 -8Z',G('#8aa04a'));for(const [a,b,r] of [[22,-66,7],[-26,-22,6],[28,-20,8],[4,-78,4]])e(a,b,r,r,'#b8cc6a');li('M-16 -96Q-22 -104 -16 -112M12 -100Q6 -108 12 -118','#a8c85a',LWm*1.4);face(-6,-46,9,15,'s')},
 mimic:c=>{q('M-46 -38H46V-2H-46Z',G('#c07a3e',-40,0));q('M-38 -40H38L30 -52H-32Z','#5a1c34');for(let i=-3;i<=3;i++)q(`M${i*12-6} -40L${i*12} -54L${i*12+6} -40Z`,'#fff',K,LWm*.7);q('M-14 -40Q-26 -18 -16 -4Q2 0 6 -14Q8 -30 10 -40Z','#ff7a9a');const u=F?-4:0;cx.save();cx.translate(0,u*Y);q('M-48 -58Q-46 -98 0 -98Q46 -98 48 -58Q0 -66 -48 -58Z',G('#d08a4a',-98,-56));q('M-10 -98H10V-61H-10Z','#ffd24a');eye(-24,-76,9,'n');eye(24,-76,9,'n');li('M-36 -92L-14 -86M36 -92L14 -86',INK,LWm*1.5);cx.restore();li('M-46 -20H46','#ffd24a',LWm*2)},
 flamesprite:c=>{glow(0,-46,64,'#ffa040');flame(0,0,1.95,c);face(-2,-34,8,12,'a')},
 starshard:c=>{glow(0,-50,56,'#fff0a0');let d='';for(let i=0;i<10;i++){const a=-1.571+i*.6283,r=i%2?25:50;d+=(i?'L':'M')+(Math.cos(a)*r).toFixed(1)+' '+(-48+Math.sin(a)*r).toFixed(1)}q(d+'Z',G('#ffd84a'));face(-2,-48,7.4,11)},
 voidwisp:c=>{glow(0,-50,62,'#8a7aff');flame(0,-4,1.8,'#7a6af0');q('M-14 -14Q-22 -36 -2 -54Q20 -36 14 -14Q0 -4 -14 -14Z','#d8d0ff',null);face(-2,-32,7,10,'g')},
 abyssslime:c=>slime('#7a4ac0',()=>{for(const [a,b,r] of [[-26,-66,7],[28,-60,8],[10,-78,5],[30,-26,6]])e(a,b,r,r,'#a87af0');for(const a of [-30,0,30])li(`M${a} -86Q${a-6} -104 ${a+(F?6:-6)} -112`,K,LWm*2+4*U),li(`M${a} -86Q${a-6} -104 ${a+(F?6:-6)} -112`,'#9a6ae0',4*U)},'g'),
 bug:c=>beetle(c,{dots:'#6a8a20'}),ironbeetle:c=>beetle('#7a84a0',{horn:'#c8d0e0',hd:'#5a6484',eye:'g'}),crystalbug:c=>beetle('#7ac8e8',{cry:'#c0f4ff',hd:'#4a8ab8'}),scorpion:c=>scorp('#e0a04a'),cavespider:c=>spider('#8a7a9a'),
 harpychick:c=>bird('#ffd87a',{w2:'#ff9a6a',crest:'#ff9a6a',er:6}),galebird:c=>bird('#7ac8f0',{crest:'#3a8ad0',eye:'a'}),hawk:c=>bird('#b8783e',{hd:'#fff0dc',w2:'#8a5428',eye:'a'}),thunderbird:c=>bird('#ffdc4a',{w2:'#f0a02a',crest:'#ff8a2a',eye:'a',bolt:1}),roc:c=>bird('#7a9ad0',{w2:'#5470b0',hd:'#dce8f8',crest:'#ffd24a',eye:'a',er:4,bolt:1}),
 bat:c=>bat('#8a6ab0'),ironbat:c=>bat('#9aa4b8',{w:'#707a92',metal:1}),
 weed:c=>plant('#6cc04a',{eye:'a',top:()=>{leaf(-14,-82,1,-.6,'#4a9a3a');leaf(0,-84,1.2,0,'#5cb044');leaf(14,-82,1,.6,'#4a9a3a')}}),dandelion:c=>plant('#ffe060',{petal:'#fffbe4',n:12,top:()=>leaf(0,-84,.6,.3)}),
 thorn:c=>plant('#58a048',{eye:'a',mo:2,top:()=>{for(let i=0;i<8;i++){const a=i*.785+.4;at(Math.cos(a)*23*U/X,-64+Math.sin(a)*21*U/Y,U,()=>{cx.rotate(a);A('M-3 -5L11 0L-3 5Z','#fff0d0',K,LWm/U)})}e(4,-88,7,7,'#ff5a8a')}}),
 blossom:c=>plant('#fff0a8',{petal:'#ff9ac4',n:5,fat:1}),
 mandra:c=>{q('M-12 -8L-18 0M12 -8L18 0',null,K,LWm*2.4);q('M-24 -58Q-34 -26 -14 -6Q0 2 14 -6Q34 -26 24 -58Q0 -72 -24 -58Z',G('#dcae74',-70,0));li('M-26 -38L-42 -28M26 -38L42 -30',K,LWm*3);li('M-24 -24Q-14 -20 -8 -24M10 -16Q18 -14 22 -20',tint('#dcae74',-.35),LWm);leaf(-10,-60,1.25,-.7);leaf(0,-62,1.5,0);leaf(10,-60,1.25,.7);face(-2,-40,6.4,10,0,2)},
 vine:c=>{for(const g of [-1,1])li(`M${g*8} -6Q${g*44} -10 ${g*36} -40Q${g*28} -56 ${g*(44+(F?3:-3))} -66`,K,LWm*2+7*U),li(`M${g*8} -6Q${g*44} -10 ${g*36} -40Q${g*28} -56 ${g*(44+(F?3:-3))} -66`,'#4aa04a',7*U);leaf(-44,-64,.8,-.5);leaf(44,-64,.8,.5);plant('#8a5ac0',{eye:'a',mo:2,petal:'#b48ae0',n:6})},
 skybloom:c=>plant('#fff4c0',{petal:'#a4d8ff',n:7,fat:1}),tallgrass:c=>{for(const [a,r] of [[-30,-.5],[-16,-.25],[0,0],[16,.25],[30,.5]])leaf(a*.5,-30,2.3,r+(F?.05:-.05),a%4?'#b8d850':'#98c040');q('M-36 -4Q-40 -50 0 -54Q40 -50 36 -4Q0 6 -36 -4Z',G('#a8cc48',-54,0));face(-3,-28,7,12)},
 goblin:c=>gob('#8ccc4a',{belt:'#6a4a30'}),barkgob:c=>gob('#a87a4e',{robe:'#5c9a48',tuft:'#6cc850'}),stonegob:c=>gob('#b0a890',{robe:'#8a6a50',wpn:'pick',helm:0}),lakeimp:c=>gob('#6ac0e0',{robe:'#3a7ab0',wpn:'lance',horns:'#fff0d0'}),stormgob:c=>gob('#8a9ad0',{robe:'#4a5a9a',tuft:'#ffe060',wc:'#ffe060',wpn:'staff'}),cinderimp:c=>gob('#b8707a',{robe:'#5a4a54',horns:'#ffd0a0',wpn:'club',tuft:'#ff8a2a'}),
 gargo:c=>hum({skin:'#a4a8b8',robe:'#8a8ea0',wing:'#6c7088',horns:'#d8dce8',ears:1,pants:'#7a7e90',boot:'#6a6e80',belt:'#5a5e70',eye:'g',hand:'#a4a8b8'}),
 cutthroat:c=>hum({robe:'#7a5a4a',hood:'#a04848',mask:'#5a4a54',wpn:'dagger'}),smuggler:c=>hum({robe:'#4c6a58',hood:'#6a8a68',mask:'#3a4a44',cape:'#3c5246',wpn:'bag'}),nightstalker:c=>hum({robe:'#3c3458',hood:'#54488a',mask:'#2a2440',cape:'#2e2848',wpn:'dagger',eye:'g',skin:'#c8b8d8',wk:1.3}),
 sewerking:c=>hum({skin:'#b8c890',robe:'#7a4a7a',crown:1,cape:'#a03a4a',wpn:'mace',hair:0}),
 rustknight:c=>hum({robe:'#b8805a',plate:1,helm:'#c08860',plume:'#a0483a',wpn:'sword',wc:'#c89878',pants:'#8a6248',boot:'#7a5440',hand:'#8a6248'}),galeknight:c=>hum({robe:'#8ac0e0',plate:1,helm:'#b8e0f4',plume:'#ffffff',cape:'#3a7ab0',wpn:'lance',pants:'#5a8ab0',boot:'#4a70a0',hand:'#5a8ab0'}),astralknight:c=>hum({robe:'#5a58b0',plate:1,helm:'#7a78d0',plume:'#ffd24a',cape:'#2e2c70',wpn:'sword',wc:'#c0d0ff',gem:'#ffe070',pants:'#3e3c88',boot:'#34326c',hand:'#3e3c88'}),
 gardenmage:c=>hum({skin:'#f0dcc0',robe:'#6ab0a0',gown:1,witch:'#4a9080',wpn:'staff',wc:'#a0f0b0',eye:'n',mo:1}),ghoul:c=>hum({skin:'#a8bca0',robe:'#8a8070',pants:'#6a6458',boot:'#a8bca0',belt:'#5a5448',wpn:'lamp',eye:'g',hair:'#6a705c'}),
 lilith:c=>hum({skin:'#f4dcec',robe:'#5a3a9a',gown:1,hairb:'#d8b0ff',hair:'#e4c4ff',witch:'#3e2878',cape:'#2a1c5c',wpn:'staff',wc:'#ff8af0',eye:'n',mo:1}),sylvia:c=>hum({skin:'#fcecf4',robe:'#a8c0f0',gown:1,hairb:'#f4f8ff',hair:'#ffffff',cape:'#5a6ac0',wpn:'staff',wc:'#c0f0ff',trim:'#ffffff',crown:1,eye:'n',mo:1}),
 shadowking:c=>hum({skin:'#8a7ab0',robe:'#40305e',gown:1,cape:'#241838',crown:1,wpn:'sword',wc:'#c08aff',eye:'g',trim:'#c08aff',hair:'#2e2248'}),champion:c=>hum({skin:'#e0a880',robe:'#a83c34',plate:1,helm:'#c8a050',plume:'#e04a3a',cape:'#6a2424',wpn:'mace',pants:'#6a4a3a',gem:'#ffd24a',wk:1.15}),
 boar:c=>quad('#c08a5a',{snout:'pig',tusk:1,ear:'pt',spikes:'#8a5a38',eye:'a'}),grassboar:c=>quad('#94a854',{snout:'pig',tusk:1,ear:'pt',grass:1,eye:'a'}),cragboar:c=>quad('#a08a78',{snout:'pig',tusk:1,ear:'pt',rocks:'#b8b4bc',eye:'a'}),
 deer:c=>quad('#d8a468',{tall:1,horn:'antler',ear:'fl',belly:'#fff0d8',tail:'puff',snout:'cat',sc:'#fff0d8'}),cliffgoat:c=>quad('#f0ece0',{tall:1,horn:'goat',ear:'fl',beard:1,tail:'puff',leg:'#b0a898'}),
 fwolf:c=>quad('#84a48c',{snout:'wolf',ear:'pt',tail:'fox',belly:'#e8f0e0',eye:'a'}),emberwolf:c=>quad('#d85a3e',{snout:'wolf',ear:'pt',tail:'fire',belly:'#ffc890',mane:'#ff9a3a',eye:'a'}),wardog:c=>quad('#a0785a',{snout:'wolf',ear:'pt',tail:'fox',collar:'#c83a3a',belly:'#e8d4b8',eye:'a'}),
 mooncat:c=>quad('#a08ad8',{snout:'cat',sc:'#e8dcff',ear:'pt',tail:'long',whisk:1,gem:'#ffe880',er:5.4}),blackcat:c=>quad('#4a4058',{snout:'cat',sc:'#7a6e8c',ear:'pt',tail:'long',whisk:1,collar:'#ffc83a',eye:'g'}),rat:c=>quad('#b09ca4',{snout:'cat',sc:'#e8d0d0',ear:'rd',tail:'long',tc:'#f0a8b0',whisk:1}),
 cloudsheep:c=>quad('#ffffff',{wool:1,hc:'#f4dcc8',sc:'#fff0e4',ear:'fl',leg:'#d8b8a0',er:5}),ramhorn:c=>quad('#f4ecd8',{wool:1,hc:'#8a6a58',sc:'#b89080',horn:'curl',leg:'#7a5c4c',eye:'a'}),
 nebula:c=>quad('#7a5ac8',{snout:'wolf',sc:'#b49af0',ear:'pt',tail:'fox',mane:'#4a3a9a',stars:1,eye:'g'}),horn:c=>quad('#b07848',{snout:'pig',sc:'#e8c49a',horn:'big',mane:'#7a4a2c',tusk:1,tail:'spike',eye:'a',er:3.6}),elder:c=>quad('#6a9a6a',{snout:'wolf',sc:'#c0d8a8',horn:'big',mane:'#4a7048',grass:1,tail:'spike',spk:'#c8f0a0',gem:'#8affb0',eye:'g',er:3.6}),
 firedrake:c=>quad('#e0563a',{snout:'wolf',sc:'#ffb080',horn:'big',wing:'#c03a3a',tail:'fire',spikes:'#ffd070',belly:'#ffd8a0',eye:'a'}),volt:c=>quad('#f0c838',{snout:'wolf',sc:'#fff0a0',horn:'big',hrc:'#8ae8ff',wing:'#4a8ae0',tail:'spike',spk:'#8ae8ff',spikes:'#8ae8ff',belly:'#fff8d0',eye:'a',er:3.8}),
 crocling:c=>croc('#6cb85c'),mudcroc:c=>croc('#9a8a50'),lavaturtle:c=>turtle('#8a4038'),skyserpent:c=>serpent('#6ac4e0'),
 dummy:c=>{li('M0 -40V0M-16 0H16',K,LWm*2+7*U);li('M0 -40V0M-16 0H16','#8a5a34',7*U);li('M-44 -58H44',K,LWm*2+8*U);li('M-44 -58H44','#a8743e',8*U);q('M-24 -76Q0 -84 24 -76Q30 -46 22 -24Q0 -16 -22 -24Q-30 -46 -24 -76Z',G('#e0bc7c',-80,-18));e(0,-49,17,17,'#fff8e8');e(0,-49,11.5,11.5,'#e0503c');e(0,-49,5,5,'#fff8e8',null);o(0,-90,17,15,'#ecd098');li('M-9 -95L-4 -90M-4 -95L-9 -90M4 -95L9 -90M9 -95L4 -90M-5 -83Q0 -80 5 -83',INK,LWm)},
 golem:c=>golem('#a49c98',{moss:'#7ab85a'}),siegegolem:c=>golem('#b08a68',{gear:1,g:'#ffb03a'}),volga:c=>golem('#8a3c34',{fire:1,g:'#ffb42a'}),windgolem:c=>golem('#a4c0b0',{moss:'#a0dc60',g:'#a0ffd0'}),cloudgiant:c=>golem('#c0d8f0',{cloud:1,g:'#fff0a0'}),oldguard:c=>golem('#98a088',{helm:'#7a8090',g:'#ff8a5a'}),goldguard:c=>golem('#f0b838',{crown:1,g:'#ff5a7a'}),
 treant:c=>{li('M-14 -58Q-44 -60 -50 -84M14 -58Q44 -58 52 -78',K,LWm*2+8*U);li('M-14 -58Q-44 -60 -50 -84M14 -58Q44 -58 52 -78','#a0703e',8*U);q('M-20 -74Q-16 -30 -40 0L-16 -5L0 1L18 -5L40 0Q16 -30 20 -74Z',G('#a87a48',-80,0));li('M-10 -14Q-6 -24 -8 -34M12 -10Q8 -22 12 -34',tint('#a87a48',-.4),LWm);cx.save();puffs([[-32,-84,20],[32,-84,20],[-14,-100,22],[16,-102,22],[0,-86,22]].map(([a,b,r])=>[a*X,b*Y,r*U]),'#5cb050',K,LWm);cx.restore();for(const [a,b] of [[-24,-92],[14,-108],[30,-86]])e(a,b,4.4,4.4,'#ff6a5a',K,LWm*.7);face(-3,-48,6.4,10,'a',2)}
};
const cache={};
function sprite(type,d,f,white){const key=type+f+(white?'w':'');if(cache[key])return cache[key];const w=d.w,h=d.h,pw=w*1.8,ph=h*1.75,k=w>140?1.5:2;
 if(white){const s=sprite(type,d,f),c=document.createElement('canvas');c.width=s.width;c.height=s.height;const x=c.getContext('2d');x.drawImage(s,0,0);x.globalCompositeOperation='source-in';x.fillStyle='#fff';x.fillRect(0,0,c.width,c.height);c.lw=s.lw;c.lh=s.lh;return cache[key]=c}
 return cache[key]=cvs(pw,ph,k,()=>{X=w/100;Y=h/100;U=Math.min(X,Y)*(Math.max(X,Y)/Math.min(X,Y)>1.6?1.25:1.08);LWm=Math.max(1.9,Math.min(4.4,Math.min(w,h)/24));F=f;cx.translate(pw/2,ph-h*.12);const fn=D[type];if(fn)fn(d.col);else slime(d.col)})}
return{sprite,D};
})();
function mobShape(d,bob,m,white){const f=m.frz?0:Math.floor(m.bob*(d.sh==='bug'?7:3.4))%2,s=MOBART.sprite(m.type,d,f?1:0,white),q=d.sh==='slime'?bob*.018:bob*.007;cx.save();cx.scale(1+q,1-q);cx.drawImage(s,-s.lw/2,-s.lh+d.h*.12,s.lw,s.lh);cx.restore()}
