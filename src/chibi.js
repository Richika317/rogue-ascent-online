/* ----- 人の絵（v073：細い手足・大きな目・職業ごとの服） ----- */
const HAIRG=(c)=>LG(-26,26,tint(c,.24),c,tint(c,-.26));
function drawChibi(x,y,dir,pose,walkT,lk,alpha,imgKey){
 if(playing&&cx.canvas===cv&&(x<cam.x-90||x>cam.x+VW+90))return;
 const k=pose==='walk'?(Math.floor(walkT*8)%2?'walk1':'walk2'):pose,im=imgKey&&(IMG[imgKey+'_'+k]||IMG[imgKey+'_stand']);
 cx.save();cx.translate(x,y);cx.globalAlpha=alpha;E(0,0,17,4.4,'rgba(30,20,40,.26)',null);cx.scale(dir,1);
 if(im){const h=78,w=im.width*h/im.height;cx.drawImage(im,-w/2,-h,w,h);cx.restore();return}
 const t=performance.now()/1000,cr=pose==='crouch'||pose==='crouchatk',atk=pose==='attack'||pose==='crouchatk',climb=pose==='climb',wk=pose==='walk',jump=pose==='jump',sit=pose==='sit',hurtP=pose==='hit';
 const skin=lk.skin||'#ffe4d0',SK2=tint(skin,-.16),col=lk.col||'#9e2336',C2=tint(col,-.28),C3=tint(col,.3),cape=lk.cape||'#3a2a3a',hair=lk.hair,HI=tint(hair,-.62),hs=lk.hs|0,I=tint(col,-.72),IS='#6a3a34',W=1.35,ol=lk.ol||'',n=Math.max(lk.wl|0,lk.hl|0),trim=lk.trim||(n>5?'#ffd86a':n>2?'#e8eef8':C3),gem=lk.gem||'#6ae0ff';
 if(sit){BX(-17,-15,32,7,3,'#c88a4a','#4a2c18',1.8);A('M-16 -14.4H14',null,'#e8b87a',1.4);BX(-14,-8,5,8,1,'#8a5a2e','#4a2c18',1.4);BX(8,-8,5,8,1,'#8a5a2e','#4a2c18',1.4);BX(-18,-37,5,24,2,'#a8703a','#4a2c18',1.6);cx.translate(0,-7)}
 const ph=wk?walkT*11:0,st=Math.sin(ph),bob=wk?Math.abs(Math.cos(ph))*2.2:pose==='stand'?Math.sin(t*2.6)*.7:0,sway=wk?-5-Math.abs(st)*2:jump?-3:Math.sin(t*2)*1.1,ap=atk?(lk.at!=null?1-Math.min(1,lk.at/.24):.55+Math.sin(t*26)*.25):0;
 const dy=cr?9:0,hipY=-19+dy,bodyY=dy-bob;
 /* 足：もも・すね・くつを別々に */
 const LG1=lk.leg||'#5a4238',S1=lk.shoe||'#6a4630',LI=tint(LG1,-.6),SI=tint(S1,-.62);
 const leg=(hx,fx1,fy,far)=>{const kx=(hx+fx1)/2+(cr?5:jump?2.5:1.2),ky=(hipY+fy-5)/2+(cr?2:0),c=far?tint(LG1,-.2):LG1,s=far?tint(S1,-.2):S1,d=`M${hx} ${hipY}L${kx} ${ky}L${fx1} ${fy-5}`;cx.lineCap='round';cx.lineJoin='round';A(d,null,LI,8.4);A(d,null,c,5.9);if(!far)A(`M${hx-1.3} ${hipY+2}L${kx-1.2} ${ky}`,null,tint(c,.26),1.5);
  const bt=n>1||ol==='warrior'?4.4:2.4;A(`M${fx1-3.7} ${fy-5-bt}H${fx1+3.5}L${fx1+3.9} ${fy-4.4}Q${fx1+8.6} ${fy-3.8} ${fx1+8.2} ${fy}H${fx1-4.1}Q${fx1-4.6} ${fy-4} ${fx1-3.7} ${fy-5-bt}Z`,s,SI,W);A(`M${fx1-3.4} ${fy-4.6-bt+1.6}H${fx1+3.3}`,null,tint(s,.42),1.5);A(`M${fx1-3.8} ${fy-.9}H${fx1+7.8}`,null,tint(s,-.45),1.5);A(`M${fx1+3} ${fy-3.3}Q${fx1+5.6} ${fy-3.2} ${fx1+6.6} ${fy-2.2}`,null,tint(s,.5),1)};
 const F0=jump?[-7,-2,5,2]:wk?[-3-st*7,-Math.max(0,Math.cos(ph))*3.4,3+st*7,-Math.max(0,-Math.cos(ph))*3.4]:sit?[3,6,9,6]:cr?[-7,0,6,0]:atk?[-7,0,8,0]:[-3.4,0,4.2,0];
 /* うしろ髪・マント・背中の物 */
 const Hy=-57+dy*1.15-bob*1.1+(atk?1:0),Hx=(atk?2.5:0)+(cr?1.5:0)+(hurtP?-2:0);
 const H=(d,f,w=1.35)=>A(d,f||HAIRG(hair),HI,w),hl=(d,w=1.1,a=.34)=>A(d,null,tint(hair,a),w),hd=(d,w=1.1)=>A(d,null,tint(hair,-.36),w);
 cx.save();cx.translate(0,bodyY);
 if(!climb){A(`M-6 -38Q${-15+sway} -26 ${-19+sway*1.4} -7Q${-15+sway*1.2} -9.4 ${-11.6+sway} -5Q${-7+sway*.6} -8.4 -3 -4.6L6 -37Z`,LG(-38,-4,tint(cape,.1),tint(cape,-.18)),tint(cape,-.66),W);A(`M-7 -33Q${-12+sway} -22 ${-14.6+sway*1.2} -9M-3.4 -30Q${-7+sway*.6} -18 ${-8+sway*.7} -8`,null,tint(cape,-.38),1.2);if(n>4)A(`M${-18.4+sway*1.4} -9.6Q${-15+sway*1.2} -12 ${-11.6+sway} -8Q${-7+sway*.6} -11 -3 -7.4`,null,trim,1.3);
  if(ol==='archer'){cx.save();cx.translate(-9,-31);cx.rotate(-.42);for(const a of [-3,0,3])A(`M${a} -8V-15M${a-1.6} -15.6L${a} -11L${a+1.6} -15.6Z`,'#fff4d8','#7a5a3a',1.1);BX(-5,-9,10,20,3,'#a8703a','#4a2c18',W);A('M-4.6 -5H4.6M-4.6 7H4.6',null,trim,1.6);cx.restore()}
  if(ol==='thief'){A(`M-5 -39Q${-16+sway} -42 ${-25+sway*2} ${-34+Math.sin(t*5)*2}Q${-19+sway*1.6} -32 ${-22+sway*1.8} -26Q${-12+sway} -30 -3 -34Z`,cape===col?C3:tint(cape,.18),tint(cape,-.6),W)}}
 cx.restore();
 cx.save();cx.translate(Hx,Hy);
 if(!climb){
  if(hs===1){H(`M-20 -8Q-28 10 ${-22+sway*.3} 22Q-15 25 -9 22L-10 26Q0 24 8 19L10 0Z`);hd('M-20 6Q-21 15 -17 21M-14 8Q-14 17 -10 21')}
  if(hs===2){H(`M-19 -8Q-29 14 ${-25+sway} 40Q${-20+sway} 38 ${-17+sway} 45Q${-13+sway*.8} 40 ${-9+sway*.7} 45Q${-3+sway*.4} 36 1 38Q8 26 11 4Z`);hd(`M-19 8Q-23 26 ${-19+sway} 39M-13 10Q-15 28 ${-12+sway*.8} 40M-6 14Q-6 28 -4 36`);hl(`M-22 8Q-25 22 ${-22+sway} 33`)}
  if(hs===4){for(const [a,b] of [[-1,0],[1,0]])if(a<0){H(`M-15 -12Q-36 -14 ${-35+sway} 10Q${-37+sway*1.3} 26 ${-29+sway*1.4} 34Q${-28+sway*1.2} 26 ${-24+sway} 27Q-18 12 -12 0Z`);hd(`M-22 -6Q-31 4 ${-30+sway} 25M-18 0Q-24 12 ${-25+sway} 22`);hl(`M-26 -6Q-33 4 ${-32+sway} 16`)}H(`M10 -4Q24 6 ${20+sway*.5} 24Q${17+sway*.4} 30 14 32Q14 24 9 20Z`)}
  if(hs===5){H(`M-10 -17Q-36 -24 ${-37+sway} 2Q${-38+sway*1.4} 18 ${-28+sway*1.4} 28Q${-28+sway} 18 ${-23+sway*.7} 14Q-20 2 -11 -5Z`);hd(`M-20 -14Q-32 -8 ${-31+sway} 18M-15 -9Q-25 0 ${-26+sway*.8} 13`);hl(`M-25 -14Q-33 -8 ${-34+sway} 4`)}
  if(hs===6)for(const [a,b,r] of [[-21,2,8.4],[-22,12,8.6],[-15,20,8.8],[-5,22,7.4],[8,19,7],[14,10,6]]){E(a,b,r,r,HAIRG(hair),HI,W);A(`M${a-r*.5} ${b-r*.2}Q${a} ${b-r*.8} ${a+r*.5} ${b-r*.1}`,null,tint(hair,.34),1.1)}
  if(hs===7){for(const [a,b,r] of [[-14,-20,8.6],[9,-22,7.4]]){E(a,b,r,r,HAIRG(hair),HI,W);A(`M${a-r*.6} ${b+1}Q${a-1} ${b-r*.8} ${a+r*.6} ${b-1}M${a-r*.4} ${b+4}Q${a+1} ${b} ${a+r*.5} ${b+3}`,null,tint(hair,.34),1.1)}H('M-19 -4Q-23 10 -18 18Q-12 20 -8 17L-8 0Z')}
  if(hs===0){H('M-19 -6Q-24 8 -19 16L-15 13L-13 19L-8 14L-6 0Z')}
  if(hs===3){H('M-16 -8Q-26 4 -26 15L-20 12L-17 20L-12 14L-6 17L-6 0Z')}}
 cx.restore();
 leg(-2.6,F0[0]+(sit?0:0),F0[1],1);
 cx.save();cx.translate(0,bodyY);
 /* 奥のうで（武器を持つ方は手前） */
 const arm=(ax,ay,ex,ey,hx,hy,far)=>{const c=far?tint(col,-.2):col;cx.lineCap='round';cx.lineJoin='round';const d=`M${ax} ${ay}L${ex} ${ey}L${hx} ${hy}`,d1=ol==='mage'?`M${ax} ${ay}L${ex} ${ey}L${hx} ${hy}`:`M${ax} ${ay}L${ex} ${ey}`;A(d,null,far?IS:IS,6.6);A(d,null,far?SK2:skin,4.3);A(d1,null,I,ol==='mage'?8.8:7.6);A(d1,null,c,ol==='mage'?6.3:5.2);if(ol==='mage'){E(hx-(hx-ex)*.16,hy-(hy-ey)*.16,4.6,4.8,c,I,W);A(`M${hx-3.6} ${hy-1}Q${hx} ${hy+3.6} ${hx+3.6} ${hy-1}`,null,trim,1.4)}
  E(hx,hy,3.5,3.4,lk.glove||(far?SK2:skin),lk.glove?tint(lk.glove,-.6):IS,1.2);if(lk.glove)A(`M${hx-2.4} ${hy-2}L${hx+1.4} ${hy-2.8}`,null,tint(lk.glove,.5),1.1)};
 if(!climb&&!atk)arm(-6,-34,-9.5+st*2.4,-28,-10-st*5,-21.5-(jump?6:0),1);else if(atk)arm(-6,-34,-11,-30,-12.5,-24,1);
 cx.restore();
 leg(2.6,F0[2],F0[3],0);
 cx.save();cx.translate(0,bodyY);if(atk)cx.transform(1,0,-.06,1,-1,0);
 /* 胴：首・上着・職業ごとの形 */
 BX(-3.4,-42,7,6,1.5,SK2,null);
 const G=LG(-39,-14,tint(col,.16),tint(col,-.14)),hem=Math.sin(t*2)*.4+(wk?st*1.2:0);
 if(ol==='mage'){A(`M-8 -38Q-10 -26 -10.6 -18L${-14.6+hem} ${-3-dy*.55}Q${-9+hem} ${-.4-dy*.55} -4 ${-2.6-dy*.55}Q1 ${.2-dy*.55} 6 ${-2.4-dy*.55}Q${11+hem} ${-.4-dy*.55} ${14.6+hem} ${-3-dy*.55}L10.6 -18Q10 -28 8.4 -38Q0 -41 -8 -38Z`,G,I,W);A(`M${-14+hem} ${-5.4-dy*.55}Q${-9+hem} ${-2.8-dy*.55} -4 -5Q1 -2.2 6 -4.8Q${11+hem} -2.8 ${14+hem} ${-5.4-dy*.55}`,null,trim,1.9);A(`M-5.6 -16Q-7 -10 -9 -5M7 -16Q8 -10 9.6 -5M1.6 -16V-4`,null,C2,1.2);A('M-4.6 -39.4L1.2 -29L7 -39.4L9 -36L3.6 -26.6L3 -17.6H-.8L-.6 -26.6L-7.6 -36.4Z',tint(col,.46),I,1.1);E(1.3,-27.6,2.6,2.6,gem,'#5a3a1a',1.1);E(.6,-28.4,.8,.8,'#fff',null)}
 else{A(`M-8.2 -38Q-9.8 -28 -8.2 -21L-10.4 ${-12.6}Q0 -9.6 10.8 ${-12.6}L8.4 -21Q10 -28 8.6 -38Q0 -41 -8.2 -38Z`,G,I,W);A('M-7.4 -20.4Q-8.6 -16 -9 -13.6M-3 -19Q-3.4 -14 -3.6 -12M5.4 -19Q6 -15 6.4 -12.4',null,C2,1.1);
  if(ol==='warrior'){const M1=n?col:tint(col,.1);A('M-7.8 -37.6Q0 -34 8.4 -37.6L8 -26Q4 -22.6 .6 -21.8Q-4 -22.6 -7.8 -26Z',LG(-38,-22,tint(M1,.42),tint(M1,-.06)),I,W);A('M.8 -35.4V-22.4M-7 -29.6Q.6 -26 7.8 -29.6',null,C2,1.1);A('M-7.6 -36.6Q0 -33 8.2 -36.6',null,trim,1.5);A('M-5.4 -34.2Q-6.4 -30.6 -5.8 -28',null,'#fff',1.3);A('M-10.6 -13.4L-9.6 -20L-3.4 -19.4L-3.8 -11.4ZM-3 -19.4L3.6 -19.4L4.2 -10.6Q0 -9.6 -3.4 -10.8ZM4.2 -19.4L9.4 -20L11 -13.4L5 -11.2Z',LG(-20,-10,tint(M1,.3),tint(M1,-.18)),I,1.15);if(n>3){A('M.6 -33L3.4 -29.6L.6 -26.2L-2.2 -29.6Z',gem,'#5a3a1a',1);E(-.2,-30.6,.8,.8,'#fff',null)}}
  else if(ol==='archer'){A('M-8 -37.4Q0 -31 8.6 -37.4L9 -33.4Q0 -27.4 -8.4 -33.4Z',tint(col,-.3),I,1.1);A('M-7.6 -34L7.6 -20.4',null,'#4a2c18',3.4);A('M-7.6 -34L7.6 -20.4',null,'#b87a42',1.8);A(`M-10.6 -12.8L-7.4 ${-8.4+hem*.5}L-3.8 -11.8L.2 ${-7.6+hem*.5}L4 -11.8L7.6 ${-8.4+hem*.5}L11 -12.8`,G,I,1.1);E(-1,-28.2,1.9,1.9,trim,'#5a3a1a',1);if(n>4)A('M4 -31L6.6 -29L5.8 -25.8L3 -27.4Z',gem,'#3a5a3a',1)}
  else if(ol==='thief'){A('M-7.8 -37.8L4.6 -20.6L8.4 -24L8.8 -37.8L2 -33Z',tint(col,.2),I,1.1);A('M8.4 -37.8L-6.6 -21',null,I,2.8);A('M8.4 -37.8L-6.6 -21',null,trim,1.5);A('M-9 -20L9.6 -15M-9.4 -15.6L9 -20',null,'#3a2430',3);A('M-9 -20L9.6 -15M-9.4 -15.6L9 -20',null,'#8a5a4a',1.6);A('M-8 -40.6Q0 -35.4 8.6 -40.4L8.8 -36.4Q0 -31.8 -8.6 -36.4Z',cape===col?C3:tint(cape,.18),tint(cape,-.6),1.2)}
  else{A('M-4.8 -39.2L1 -30.4L7 -39.2Z',climb?col:'#fff8ea',I,1.1);A('M1 -30V-21M-4.6 -39L.8 -30L7 -39',null,C2,1.2);E(1,-26.4,.9,.9,trim,null);A(`M-10.2 -14.4Q0 -11.2 10.6 -14.4`,null,C3,1.6)}
 }
 /* ベルト */
 if(ol!=='mage'){A('M-8.4 -22.2Q0 -18.9 8.6 -22.2L8.9 -18.9Q0 -15.6 -8.8 -18.9Z','#7a4e30','#3a2014',1.1);A('M-7.8 -21Q0 -18 8 -21',null,'#a8744a',.9);if(!climb){BX(-.8,-21.6,4.6,4.6,1,'#ffd24a','#5a3a10',1);BX(.5,-20.3,2,2,.4,'#7a4e30',null)}}
 else{A('M-10 -21.4Q0 -18.4 10 -21.4L10.3 -17.8Q0 -14.8 -10.4 -17.8Z',tint(cape,.1),tint(cape,-.6),1.1);E(3.4,-18,2.2,2.2,trim,'#5a3a1a',1);A(`M3 -16Q${1.6+hem} -11 ${3+hem*1.5} -7M4.6 -16Q${5.6+hem} -11 ${7+hem*1.5} -8`,null,tint(cape,.1),2)}
 if(climb){A('M-6 -35Q-15 -44 -13 -53',null,I,8);A('M-6 -35Q-15 -44 -13 -53',null,col,5.4);A('M7 -35Q14 -38 13 -46',null,I,8);A('M7 -35Q14 -38 13 -46',null,col,5.4);E(-13,-54,3.5,3.4,lk.glove||skin,IS,1.2);E(13,-47,3.5,3.4,lk.glove||skin,IS,1.2)}
 cx.restore();
 /* 頭 */
 cx.save();cx.translate(Hx,Hy);
 if(climb){H('M-21 -2Q-22 -23 0 -23Q22 -23 21 -1Q21 15 9 18Q0 21 -10 18Q-21 14 -21 -2Z');hd('M-12 -14Q-15 2 -11 16M-4 -18Q-6 0 -4 18M5 -18Q8 0 5 18M13 -13Q16 3 12 15');hl('M-15 -8Q-2 -17 14 -9',2.2);if(lk.hat)hatD();cx.restore();cx.restore();return}
 A('M-19.5 -3Q-20 -20 0 -20.6Q20.4 -20 20.6 -3Q21 9.4 12.4 15.4Q6 19 -2 17.8Q-17.4 16 -19.5 -3Z',skin,IS,W+.1);
 cx.save();cx.beginPath();cx.ellipse(.6,-1,19.6,18.6,0,0,7);cx.clip();A('M-20 -20H21V-3Q12 -6.4 4 -4.4Q-6 -6 -14 1Q-15 8 -13 14L-22 14Z',SK2,null);A('M-15 10Q-6 19 6 18L-4 22L-20 18Z',tint(skin,-.1),null);cx.restore();
 /* 顔 */
 const blink=(t*1.05+x*.013)%3.7<.11,fc=lk.fc|0,K='#3a1e2c',ln=(d,w=1.4,c=K)=>{cx.lineCap='round';A(d,null,c,w)};
 const eye=(a,b,w,h,ir,o={})=>{cx.save();cx.beginPath();cx.ellipse(a,b,w,h,0,0,7);cx.fillStyle='#fffdfa';cx.fill();cx.clip();cx.fillStyle=LG(b-h,b+h,tint(ir,-.66),tint(ir,-.2),tint(ir,.42));cx.beginPath();cx.ellipse(a+.5,b+.3,w*.86,h*.98,0,0,7);cx.fill();E(a+.6,b+.1,o.cat?w*.2:w*.42,h*(o.cat?.7:.42),'#22101c',null);E(a+.5,b+h*.62,w*.5,h*.26,tint(ir,.62),null);cx.restore();E(a-w*.28,b-h*.38,w*.36,h*.28,'#fff',null);E(a+w*.42,b+h*.34,w*.17,h*.13,'#fff',null);if(o.star){cx.save();cx.translate(a+.5,b+.6);A('M0 -2.6L.8 -.8L2.6 0L.8 .8L0 2.6L-.8 .8L-2.6 0L-.8 -.8Z','#fff6b0',null);cx.restore()}
  ln(`M${a-w-.7} ${b-h*.3}Q${a-w*.4} ${b-h-1.3} ${a+w*.5} ${b-h-.5}Q${a+w} ${b-h*.75} ${a+w+.2} ${b-h*.3}`,1.75);ln(`M${a-w-.6} ${b-h*.32}L${a-w-1.8} ${b-h*.62}`,1.3);ln(`M${a-w*.5} ${b+h+.3}Q${a} ${b+h+.8} ${a+w*.55} ${b+h+.1}`,.8,'#8a4a4a')};
 const Y=4.7,brow=(a,b,l,s)=>ln(`M${a-l} ${b+s}Q${a} ${b-1.4} ${a+l} ${b-s*.6}`,1.5,tint(hair,-.5));
 if(hurtP){ln('M1.4 0L7.4 3.6L1.4 7.4M17.6 0L12 3.6L17.6 7.4',2)}
 else if(blink||fc===3){ln(`M1 ${Y+.6}Q4.8 ${Y+4} 8.4 ${Y+.8}M11.8 ${Y+.8}Q14.8 ${Y+3.8} 17.8 ${Y+.4}`,2);if(fc===3)ln(`M.4 ${Y+1}L-1 ${Y+2.4}M18.4 ${Y+.8}L19.4 ${Y+2.2}`,1.1)}
 else if(fc===1)ln(`M1 ${Y+2.4}Q4.8 ${Y-3.8} 8.4 ${Y+2.2}M11.8 ${Y+2.2}Q14.8 ${Y-3.6} 17.8 ${Y+2}`,2.1);
 else{const q={0:['#a8623a',3.9,6],2:['#d0483c',3.9,5.1],4:['#6a92e0',4.5,6.3],5:['#e0a82a',4,5.9,{cat:1}],6:['#4aa0c0',4,5],7:['#f07ab0',4.4,6.5,{star:1}]}[fc]||['#a8623a',3.9,6];const ir=lk.iris||q[0];eye(4.2,Y,q[1]*.9,q[2]*.9,ir,q[3]);eye(15.4,Y,q[1]*.76,q[2]*.87,ir,q[3]);if(fc===2)ln(`M.2 ${Y-6.4}L8.8 ${Y-4}M19 ${Y-6.2}L12 ${Y-4.2}`,1.9);if(fc===6)ln(`M.4 ${Y-3.6}Q5 ${Y-6.4} 9.4 ${Y-1.8}M11 ${Y-2.6}Q15 ${Y-6} 19 ${Y-2}`,2)}
 if(fc!==2&&!hurtP){brow(4.2,-4.6,3.2,.8);brow(15.4,-4.7,2.4,.5)}
 for(const [a,b] of [[.6,11.6],[17,11.2]]){E(a,b,3.2,1.9,'rgba(255,110,120,.4)',null);ln(`M${a-1.4} ${b+.7}L${a-.7} ${b-.7}M${a+.4} ${b+.7}L${a+1.1} ${b-.7}`,.7,'rgba(230,80,100,.65)')}
 if(hurtP)A('M7.6 12.4Q10 9.8 12.4 12.4Q11.8 15.6 10 15.6Q8 15.4 7.6 12.4Z','#b83a4a',K,1);else if(atk){A('M7 10.4Q10 9.4 13 10.4Q12.8 15.6 10 15.8Q7.2 15.4 7 10.4Z','#b83a4a',K,1.1);A('M8 13.6Q10 12.4 12 13.6Q11.4 15.4 10 15.4Q8.4 15.2 8 13.6Z','#ff9aa0',null)}else if(fc===5)ln('M6.8 11Q8.6 13.2 10.2 11.4Q11.8 13.2 13.4 11',1.2);else if(fc===2)ln('M7.8 12.4Q10 11 12.4 12.2',1.3);else if(fc===7||fc===1){A('M7.4 10.8Q10.2 12 13 10.8Q12.2 14.6 10.2 14.6Q8 14.4 7.4 10.8Z','#c84a5a',K,1)}else ln('M7.8 11.4Q10.2 13.6 12.6 11.3',1.3);
 ln('M10.6 7.9L11 8.5',.9,'rgba(170,90,80,.7)');
 /* 前髪 */
 const fr=[
  'M-20.4 6Q-26 -20 -5 -24.6Q17 -28 22.4 -9Q23.4 -2 20.8 3.6Q20.4 -3 17 -8Q16 -3 12.6 -.6Q12.6 -5 10.4 -8.4Q8 -2 2.4 .6Q3.4 -3.6 2 -7Q-3 .4 -9.4 2.4Q-8.4 -1.4 -9.2 -4Q-14 1.6 -14.8 9.4Q-14.6 13 -16.4 15.4Q-19.8 11 -20.4 6Z',
  'M-20.6 9Q-26 -20 -4 -24.4Q18 -27.4 22.6 -7Q23.6 3 21.4 10Q19 4 18.4 -2.4L15 .4L12.4 -3.6L8.4 1L4.8 -3.4L.8 1.2L-3 -3L-8 1.6L-11.4 -2Q-14.6 6 -14 16Q-19 14 -20.6 9Z',
  'M-20.6 8Q-26.4 -20 -4 -24.6Q19 -27.6 22.8 -6Q24 6 20.8 15Q18.6 6 17.8 -2.6Q13.6 -7 7.4 -14Q6 -5 -.6 1.4Q-.2 -2.4 -1.4 -5.4Q-7.4 1.4 -13 4Q-14.6 10 -13.6 18Q-19 15 -20.6 8Z',
  'M-20.4 7Q-25 -2 -32 -6L-24 -8.6Q-29.4 -18 -29.4 -24Q-21 -21 -16.4 -20Q-16 -30 -10.4 -35.6Q-6 -27.6 -1.4 -25Q5 -33 13.6 -33Q11.4 -26 12.4 -21.4Q21 -22.6 27.6 -17.4Q22 -13.4 22.2 -3.4L19.4 3Q19.6 -3 15.8 -7.8Q14 -2.6 9.8 -.4Q10.4 -5 8 -8.8Q5 -2 -1 1Q0 -3 -1.6 -6.4Q-7 .6 -12.6 2.6Q-13.6 8 -16.8 14Q-19.8 11 -20.4 7Z',
  'M-20.4 6Q-26 -20 -4.6 -24.6Q18 -27.8 22.6 -7Q23.4 0 21.2 6Q19.8 0 17 -4.6Q13.4 -8 9.4 -13.4Q8.8 -5.4 5 -.4Q3.8 -5 1.8 -7.4Q-3 0 -9 3Q-8.4 -.6 -9.4 -3.2Q-14 3 -14.6 12L-17.4 14.6Q-19.8 11 -20.4 6Z',
  'M-20.4 5Q-26 -21 -5 -24.8Q17 -28 22.4 -9Q23.2 -2 20.8 4Q20.4 -4 14.6 -9.8Q8 -5 -2 -5.6Q-9.4 -3.6 -13.4 1.6Q-14.4 8 -16.6 13Q-19.8 10 -20.4 5Z',
  null,
  'M-20.4 5Q-26 -20 -4.6 -24.6Q17 -27.6 22.4 -8Q23.4 0 21 7Q19 1 18 -4Q14 -1.4 10 -2L8.6 -6Q5.6 -.6 .4 .2L-.4 -4Q-5 .4 -9.6 1.4L-9.8 -2Q-14 3 -14.4 11L-17 14Q-19.8 10 -20.4 5Z'];
 if(hs===6){for(const [a,b,r] of [[-18,-3,7.6],[-15,-12,8.4],[-6,-19,9],[5,-20,9],[15,-14,8.4],[19.4,-4,6.4],[12.4,-7.6,6],[4,-7.6,6.4],[-4.4,-7.2,6.6],[-12,-3,6]]){E(a,b,r,r*.94,HAIRG(hair),HI,W);A(`M${a-r*.55} ${b-r*.1}Q${a-r*.1} ${b-r*.74} ${a+r*.5} ${b-r*.2}`,null,tint(hair,.4),1.2)}}
 else{cx.save();cx.translate(0,-1);H(fr[hs]);cx.restore();hd({0:'M-6 -20Q-12 -10 -11 -3M5 -20Q6 -13 4 -7M14 -17Q18 -10 18 -5',1:'M-9 -20Q-15 -9 -13 1M1 -21Q0 -12 1 -3M11 -19Q14 -11 13 -4',2:'M6 -20Q-4 -14 -9 0M9 -19Q16 -10 18.6 3',3:'M-8 -21Q-13 -11 -12 -3M2 -20Q3 -13 1 -6M12 -17Q17 -11 17 -5',4:'M8 -20Q-2 -14 -8 0M10 -18Q17 -11 19 0',5:'M-8 -19Q3 -14 13 -14M-14 -13Q-6 -9 4 -9',7:'M-7 -20Q-12 -11 -11 -2M4 -20Q5 -12 3 -4M13 -17Q17 -10 17.4 -4'}[hs]);
  if(!lk.hat){A('M-17 -9Q-14 -17 -7 -18.6L-6 -15.6Q-12 -13.6 -14.6 -7.6ZM-3 -19.4Q4 -20.8 10 -18.4L9 -15.6Q3 -17.4 -2.6 -16.4ZM13 -17Q17.6 -14 19 -9L16.6 -9.4Q15.4 -12.8 12 -14.6Z',tint(hair,.5),null)}}
 if(hs===4||lk.bow){const bw=(a,b,s)=>{cx.save();cx.translate(a,b);cx.scale(s,s);A('M0 0Q-10 -9 -11 -2Q-11 6 0 1Q10 6 11 -2Q10 -9 0 0Z',lk.bow?'#2a2230':'#ff6a8a',lk.bow?'#0c0810':'#7a1a34',1.3);E(0,0,2.6,2.8,lk.bow?'#ffd24a':'#ff9ab0','#5a2a2a',1);cx.restore()};bw(-17,-11,1);if(lk.bow){bw(6,-23,1.15);cx.save();cx.translate(6,-23);A('M0 -5L1.5 -1.6L5 -1.4L2.2 .8L3.2 4.4L0 2.4L-3.2 4.4L-2.2 .8L-5 -1.4L-1.5 -1.6Z','#ffe04a','#a8640e',.9);cx.restore()}}
 if(hs===5){E(-13,-13,3.6,3.8,'#ff6a5a','#7a1a1a',1.2);E(-14,-14,1.2,1.2,'#ffc0b0',null)}
 if(lk.ear){A('M-9.6 3Q-17 .6 -25.6 -5.6Q-24.4 4 -18 8.4Q-13.4 11 -9.6 8.6Z',skin,IS,W);A('M-12 5Q-17.4 3 -21.6 -1.4Q-20.4 4.4 -15.8 6.6Z',SK2,null)}
 else if(hs!==1&&hs!==2&&hs!==6){A('M-11 2Q-17 0 -16.6 6Q-15.6 11 -10.6 9.6Z',skin,IS,1.1);A('M-12.4 5Q-14.4 4.6 -14 7.4',null,'#c88a7a',.9)}
 function hatD(){const q=lk.hl|0,hj=lk.hj,im=ICO.himg(q,hj);if(im&&im.complete&&im.naturalWidth){const g=hj==='mage'?[48,-5,.88,80]:hj==='archer'?[45,-7,.87,80]:hj==='thief'?[40,-5,.9,51.5]:hj==='warrior'?(q>5?[56,-10,.66,80]:[40,-4,.85,51.5]):q<1?[45,-6,.86,80]:q===3||q===5?[48,-5,.88,80]:q>5?[56,-10,.66,80]:[40,-4,.85,51.5];cx.save();cx.translate(.6,g[1]);cx.scale(g[2],g[2]);cx.drawImage(im,0,0,im.naturalWidth,im.naturalHeight*g[3]/80,-38,-g[0]-10,76,g[3]);cx.restore()}else E(0,-14,22,10,lk.hat,I,W)}
 if(lk.hat)hatD();
 cx.restore();
 /* 手前のうでと武器：構え→振りぬき */
 cx.save();cx.translate(0,bodyY);
 {const w=lk.wpn,bowW=w==='bow',thr=w==='spear'||w==='fist'||w==='dagger';let hx,hy,ex,ey,r;
  if(atk){if(bowW){hx=16;hy=-32;ex=11;ey=-33;r=-.1}else if(thr){hx=9+ap*11;hy=-31;ex=8+ap*4;ey=-30;r=.12}else{const a=-2.3+Math.min(1,ap*1.5)*2.7;hx=6+Math.cos(a)*12;hy=-33+Math.sin(a)*12;ex=6+Math.cos(a)*6;ey=-32+Math.sin(a)*6+1;r=a+.12}}
  else if(jump){hx=13;hy=-34;ex=11;ey=-32;r=-1.15}else{hx=12.4-st*4;hy=-20;ex=10.8-st*1.4;ey=-27;r=(/staff|spear|hammer|rod/.test(w)?-.5:bowW?-.75:-.72)+st*.12}
  cx.save();cx.translate(hx,hy);cx.rotate(r);cx.scale(.9,.9);drawWpn(w,atk,lk.wl);cx.restore();arm(5.8,-34.4,ex,ey,hx,hy,0);
  if(ol==='warrior'){for(const s of n>5?[1,0]:[0]){A(`M${1.4-s} ${-37-s*3}Q${8} ${-42.4-s*3} ${12.6+s} ${-35.6-s*2.4}Q${12.4+s} ${-31.4-s*3} ${8.6} ${-30.2-s*3}Q${2.6} ${-31-s*3} ${1.4-s} ${-37-s*3}Z`,LG(-42,-29,tint(col,.5),tint(col,-.04)),I,1.2)}A('M4 -38.4Q7.6 -40.4 10.4 -37.6',null,'#fff',1.1);A('M2.4 -33Q7 -30 11.4 -32.4',null,trim,1.3)}
  if(ol==='archer')A(`M${ex+1.6} ${ey+1.4}L${hx-1.4} ${hy-2.4}`,null,'#8a5a34',5.4),A(`M${ex+.4} ${ey+2.6}L${ex+4} ${ey+2.4}`,null,trim,1.1)}
 cx.restore();
 if(n>8&&!climb){const c=n>10?'#ffe98a':'#c8a8ff';for(let i=0;i<4;i++){const u=(t*.55+i*.27)%1,a=i*1.9+t*.3;cx.save();cx.globalAlpha*=Math.sin(u*3.14)*.9;cx.translate(Math.cos(a)*20,-14-u*56);cx.scale(.55+u*.2,.55+u*.2);A('M0 -5L1.2 -1.2L5 0L1.2 1.2L0 5L-1.2 1.2L-5 0L-1.2 -1.2Z',c,null);cx.restore()}}
 cx.restore();
}
