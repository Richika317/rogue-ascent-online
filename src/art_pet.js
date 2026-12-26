/* ===== ペット（連れ歩く姿とアイコンは同じ絵・右向き） ===== */
const PX={hoshineko:'star',kageneko:'shade',kodanuki:'mask',kazeusa:'leaf',tsukiusa:'moon',honoguma:'fire',chuusuke:'mouse',morinosei:'sprout',watage:'fluff',iwamaru:'rock',kumohitsuji:'sheep',hougame:'turtle',shizukun:'drop',hotarun:'fly',soyokaze:'wind',puchi:'dragon'};
function petBody(id,t,mv){
 const d=PETS[id],b=d.body,r=d.ear,x=PX[id],s=d.sh,I=INK,w=1.7,wk=mv?Math.sin(t*12)*2.4:0,wag=Math.sin(t*(mv?10:4))*.22,HI=tint(b,.4),dark=parseInt(b.slice(1,3),16)<100;
 const grad=(a,c)=>LG(a,c,tint(b,.2),tint(b,-.12)),eyes=(a,c,q=1)=>{for(const k of [a-4.4*q,a+5*q]){E(k,c,2.1*q,3*q,dark?'#fff0a0':'#2c1c2c',dark?I:null,1);E(k-.6*q,c-1.1*q,.9*q,1*q,'#fff',null)}E(a-7.4*q,c+4*q,2*q,1.2*q,'rgba(255,110,130,.5)',null);E(a+8*q,c+4*q,2*q,1.2*q,'rgba(255,110,130,.5)',null);A(`M${a-1.6} ${c+3.4*q}Q${a+.2} ${c+5.4*q} ${a+2} ${c+3.4*q}`,null,'#2c1c2c',1.3)};
 const star5=(a,c,q,f)=>{let p='';for(let i=0;i<10;i++){const g=-1.571+i*.6283,h=i%2?q*.45:q;p+=(i?'L':'M')+(a+Math.cos(g)*h).toFixed(1)+' '+(c+Math.sin(g)*h).toFixed(1)}A(p+'Z',f,I,1.1)};
 if(s==='blob'){const q=Math.sin(t*5)*.9;
  if(x==='turtle'){E(13,-9,8.5,8,'#8ad0a0',I,w);E(-9,-2.5,4.4,3.4,'#8ad0a0',I,w);E(6,-2.5,4.4,3.4,'#8ad0a0',I,w);A('M-19 -5Q-18 -25 -2 -26Q14 -25 13 -5Q-3 0 -19 -5Z',grad(-26,-3),I,w);for(const [a,c,f] of [[-10,-13,r],[-1,-19,'#6ae0ff'],[6,-11,'#ffe06a']])A(`M${a} ${c-4}L${a+3.4} ${c}L${a} ${c+4}L${a-3.4} ${c}Z`,f,I,1.2);eyes(14,-10,.72);return}
  if(x==='rock'){A('M-16 -2L-18 -12L-11 -23L2 -26L14 -20L18 -9L15 -1Q0 2 -16 -2Z',grad(-26,0),I,w);A('M-11 -23L2 -26L5 -18L-5 -16Z',HI,null);A('M-12 -23Q-5 -29 2 -26Q-2 -21 -12 -23Z','#7cc860',I,1.2);eyes(4,-11);return}
  if(x==='sheep'||x==='fluff'){for(const [a,c,q] of [[-13,-10,8],[-7,-20,8.5],[5,-23,8.5],[14,-14,8],[8,-5,7.5],[-6,-4,7.5]])E(a,c,q,q,b,I,w);E(0,-13,13,11,b,null);if(x==='sheep'){E(6,-12,9.5,8.5,'#f8dcc8',I,w);E(-4,-15,3.6,2.2,'#f8dcc8',I,1.2,.5);eyes(7,-13,.86);E(6,-22,6,4.4,b,I,1.3)}else{A('M0 -30V-25',null,'#7aa84a',2);for(const a of [-.9,-.45,0,.45,.9])A(`M0 -30L${Math.sin(a)*8} ${-30-Math.cos(a)*8}`,null,'#d8c880',1.4);eyes(5,-13)}return}
  A(`M0 ${-33+q}Q19 -16 ${17+q} -7Q14 0 0 0Q-14 0 ${-17-q} -7Q-19 -16 0 ${-33+q}Z`,grad(-32,0),I,w);E(-8,-15,2.4,5,'rgba(255,255,255,.75)',null,0,.4);eyes(4,-10);return}
 if(s==='bird'){if(x==='fly')E(-9,-7,12,12,RG(-9,-7,12,'rgba(230,255,110,.9)','rgba(230,255,110,0)'),null);
  E(-9,-9,7,6,x==='fly'?'#f4ff8a':r,I,w,.4);E(0,-14,13.5,13,grad(-27,-2),I,w);E(3,-8,8,5.6,'rgba(255,255,255,.55)',null);const f=Math.sin(t*14)*5;
  if(x==='fly'){A(`M-3 -20Q-18 ${-34-f} -20 ${-22-f*.6}Q-14 -14 -3 -18ZM0 -21Q-8 ${-38-f} -14 ${-34-f}Q-12 -22 0 -19Z`,'rgba(230,250,255,.85)',I,1.3);A('M3 -26Q4 -34 10 -34M7 -25Q11 -31 17 -30',null,I,1.5);E(10,-34,1.8,1.8,'#f4ff8a',I,1);E(17,-30,1.8,1.8,'#f4ff8a',I,1)}
  else{A(`M-2 -15Q-14 ${-22-f} -19 ${-13-f*.5}Q-13 -5 -2 -9Z`,tint(b,-.12),I,1.4);A(x==='wind'?'M-2 -26Q-10 -36 -16 -34Q-10 -30 -6 -25M2 -27Q-2 -38 -7 -40Q-2 -34 -1 -27Z':'M0 -26Q-3 -32 1 -33Q1 -29 4 -30Q3 -27 4 -26Z',r,I,1.3);A('M12 -15L20 -12L12 -9Z','#ffa03a',I,1.3);A('M-3 -2V1M4 -2V1',null,'#e8922a',2.4)}
  eyes(6,-16,.86);return}
 // 四つ足の子（頭が大きい）
 const long=x==='mouse';
 cx.save();cx.translate(-11,-8);cx.rotate(wag);if(s==='fox'&&!long){A('M0 2Q-14 4 -17 -8Q-17 -16 -11 -19Q-4 -10 3 -5Z',b,I,w);A('M-17 -8Q-17 -16 -11 -19Q-8 -14 -9 -9Q-13 -10 -17 -8Z',r,I,1.2)}else if(long)A('M0 0Q-12 4 -14 -6Q-15 -12 -20 -12',null,I,4.4),A('M0 0Q-12 4 -14 -6Q-15 -12 -20 -12',null,'#f0b8c0',2.2);else if(s==='cat')A('M0 0Q-13 0 -11 -11Q-10 -17 -15 -20',null,I,6.4),A('M0 0Q-13 0 -11 -11Q-10 -17 -15 -20',null,b,3.6);else if(s==='dragon'){A('M4 -4Q-12 0 -17 -12Q-7 -9 2 -9Z',b,I,w);A('M-17 -12L-22 -19L-12 -17Z',r,I,1.2)}else if(x==='mask'){A('M2 2Q-14 2 -14 -9Q-10 -16 -3 -13Q3 -8 4 -4Z',b,I,w);A('M-13 -5L-6 -13M-9 0L-1 -9',null,r,2.6)}else if(x==='fire'){A('M2 0Q-12 0 -11 -10Q-8 -8 -8 -12Q-7 -18 -2 -22Q-2 -16 2 -13Q6 -6 2 0Z','#ff8a2a',I,1.4);A('M0 -1Q-6 -3 -4 -9Q2 -7 0 -1Z','#ffe670',null)}else E(-2,-2,4.4,4.4,HI,I,1.4);cx.restore();
 if(s==='dragon'){const f=Math.sin(t*9)*4;A(`M-4 -14Q-10 ${-32-f} -24 ${-31-f}Q-20 ${-25-f*.6} -22 ${-19-f*.4}Q-16 ${-20-f*.3} -15 -13Q-9 -14 -4 -10Z`,r,I,w)}
 for(const [a,o] of [[-6+wk,1],[5-wk,1],[-9-wk,0],[2+wk,0]])E(a,-2,3.4,3.2,o?tint(b,-.2):b,I,1.4);
 E(-3,-9,10.5,8.5,grad(-18,0),I,w);
 const ear=(a,g)=>{if(s==='bunny'){E(a,-38,4.2,11,b,I,w,g*.22+(mv?wag*.5:0));E(a,-37,2,7,r,null,0,g*.22+(mv?wag*.5:0))}else if(long){E(a+g*3,-31,6.6,6.6,b,I,w);E(a+g*3,-31,4,4,r,null)}else if(s==='bear'){E(a,-31,4.8,4.8,b,I,w);E(a,-31,2.4,2.4,r,null)}else if(s==='dragon')A(`M${a-3} -29L${a-5*-g*-.6} -39L${a+4} -29Z`,'#fff0c8',I,1.4);else{A(`M${a-5} -27L${a+g*2.4} -40L${a+6} -26Z`,b,I,w);A(`M${a-2} -29L${a+g*1.6} -35L${a+3} -28Z`,s==='fox'?'#6a4030':r,null)}};ear(-6,-1);ear(10,1);
 E(3,-21,14,12,grad(-33,-9),I,w);
 if(x==='mask'){E(-1.8,-20,5.4,4.6,r,null);E(8.6,-20,4.8,4.6,r,null);for(const k of [-1.4,8.4]){E(k,-20.6,2.4,3,'#fff',null);E(k+.3,-20.4,1.5,2.1,'#1c1420',null)}E(4,-14.6,5,3.6,'#e8dcc8',null);E(5,-16,1.8,1.3,'#2c1c2c',null)}
 else{if(s==='fox'&&!long){A('M-9 -16Q-3 -20 4 -14Q10 -20 16 -16Q13 -9 3.6 -9Q-6 -9 -9 -16Z',r,null)}if(s==='bear')E(5,-15.5,5.4,4,r,null);if(s==='dragon')E(9,-15,6,4,tint(b,.35),null);eyes(4,-20,.94);if(s!=='dragon')E(5,-17,1.5,1.1,s==='bunny'||long?'#ff8aa0':'#2c1c2c',null)}
 if(s==='cat')A('M-5 -16L-12 -18M-5 -14L-12 -13M14 -16L20 -18M14 -14L20 -13',null,dark?'#c8b8e8':I,1);
 if(x==='star'){star5(3,-30,5,'#ffe06a');star5(-6,-9,2.8,'#fff0a0')}
 if(x==='moon')A('M6 -33A5 5 0 1 0 9 -25A4.2 4.2 0 1 1 6 -33Z','#ffe98a',I,1.1);
 if(x==='leaf'||x==='sprout'){A('M3 -32Q-8 -34 -8 -43Q3 -43 3 -32Z','#8ad860',I,1.3);A('M3 -32Q12 -35 13 -42Q4 -43 3 -32Z','#b0f080',I,1.3)}
 if(x==='shade')E(2,-31,3,1.6,'#a884e0',null);
 if(x==='fire')A('M3 -31Q-4 -35 1 -42Q2 -38 5 -40Q10 -34 3 -31Z','#ffd24a',I,1.2)}
function drawPet(id,x,y,dir){const d=PETS[id];if(!d||x<cam.x-60||x>cam.x+VW+60)return;const t=performance.now()/1000+x*.0007,air=d.sh==='bird',m=petMv(id,x),im=IMG['pet_'+id],hop=air?9+Math.sin(t*3)*3.5:m?Math.abs(Math.sin(t*9))*4:0;
 cx.save();cx.translate(x,y);E(0,0,14-hop*.3,4,'rgba(30,20,40,.24)',null);cx.translate(0,-hop);cx.scale(dir,1);if(im){const h=40,w=im.width*h/im.height;cx.drawImage(im,-w/2,-h,w,h)}else petBody(id,t,m);cx.restore()}
const pmv={};function petMv(id,x){const n=performance.now(),k=id+Math.round(x/140),o=pmv[k]||(pmv[k]={x,t:0});if(Math.abs(x-o.x)>.35)o.t=n+160;o.x=x;return o.t>n}
const petIc={};function petIcon(id){if(!petIc[id])petIc[id]=cvs(64,64,2,()=>{cx.translate(32,PETS[id].sh==='bunny'?60:58);const k=PETS[id].sh==='bunny'?1.12:1.3;cx.scale(k,k);cx.translate(PETS[id].sh==='blob'||PETS[id].sh==='bird'?0:2,0);petBody(id,.3,0)}).toDataURL();return`<i class="ic pic pet"><img src="${petIc[id]}" alt=""></i>`}
