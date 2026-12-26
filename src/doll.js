/* ===== v076 ドット人形 =====
   約2.2頭身。頭と髪で約6割、目は低めで離す、鼻と首なし、1色3段階、外側だけ濃いふち。
   4倍で面を描いて1単位=1ドットに縮める。目と口は最初から1ドット単位で置く。右向き */
const WEARS=['職業に合わせる','旅のコート','騎士の上着','白銀のよろい','戦乙女','魔法使いのローブ','聖衣','フリルドレス','影の装束'];
const DOT=(()=>{
const SS=4,W=150,H=132,OX=70,OY=112,IK='#1d1420';let big,mid,X;
const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
const BD=['','gori','astral','gra','val','elfin','iya','ast','zev'],BODY={beginner:'gori',warrior:'astral',paladin:'gra',valkyrie:'val',kensei:'zev',mage:'elfin',sage:'elfin',hoshiyomi:'ast',bishop:'iya',majokko:'ast',shoukan:'elfin',archer:'gori',sniper:'gori',spiritarcher:'elfin',karakuri:'zev',makyu:'iya',thief:'zev',assassin:'zev',entertainer:'gori',kaitou:'astral'};
const NP={astral:'astral',elfin:'elfin',iya:'iya',zev:'zev',val:'val',gra:'gra',asutera:'ast',shop:'ast'};
const t3=tint,T=(a,f)=>{X.save();f();X.restore()};
/* 面：影→本体→明るい面の3段階＋内側の線 */
function S(d,c,o={}){const p=new Path2D(d);X.save();X.fillStyle=t3(c,-(o.k||.3));X.fill(p);X.clip(p);X.translate(-(o.x??1.6),-(o.y??1.3));X.fillStyle=c;X.fill(p);if(o.h!==0){X.translate(-(o.hx??2.6),-(o.hy??1.4));X.fillStyle=t3(c,o.h||.26);X.globalAlpha=.75;X.fill(p);X.globalAlpha=1}X.restore();if(o.l!==0){X.strokeStyle=o.lc||t3(c,-.72);X.lineWidth=o.l||1;X.lineJoin=X.lineCap='round';X.stroke(p)}}
const L=(d,c,w=1)=>{X.strokeStyle=c;X.lineWidth=w;X.lineJoin=X.lineCap='round';X.stroke(new Path2D(d))},F=(d,c)=>{X.fillStyle=c;X.fill(new Path2D(d))},R=(x,y,w,h,c)=>{X.fillStyle=c;X.fillRect(x,y,w,h)};
/* 髪の面：毛の流れの線とつやの帯 */
function hairS(d,c,cx0,cy0,ends,o={}){const p=new Path2D(d);X.save();X.fillStyle=c;X.fill(p);X.clip(p);const g=X.createLinearGradient(-16,-66,14,-28);g.addColorStop(0,t3(c,.1));g.addColorStop(.55,c);g.addColorStop(1,t3(c,-.34));X.fillStyle=g;X.fill(p);
 ends.forEach((e,i)=>{const [a,b,mx,my]=e,qx=mx??(cx0+a)/2+(a-cx0)*.32,qy=my??cy0+(b-cy0)*.28;L(`M${cx0} ${cy0}Q${qx} ${qy} ${a} ${b}`,t3(c,-.42),.9);L(`M${cx0-1.6} ${cy0}Q${qx-1.8} ${qy+.4} ${a-2} ${b}`,t3(c,.3),.9)});
 if(o.shine)for(const [a,b,w,q] of o.shine)L(`M${a} ${b}l${q||0} 4`,t3(c,.62),w);X.restore();L(d,t3(c,-.74),1)}
/* ---- 髪型 [後ろ, 前] ---- */
const CAP='M15 -44Q18 -52 14.500 -58Q9 -66 -1 -66Q-12 -66 -16.500 -57Q-19 -50 -17 -42',SH=[[-10,-59,1.7,-1],[-6.500,-61,1.7,-.6],[-2.500,-61.500,1.6],[2,-61,1.7,.5],[6,-60,1.4,1],[9.500,-58,1.3,1]];
const EN=[[-15,-40],[-10,-46],[-6,-47],[-1,-47],[4,-47],[9,-47],[13,-46]];
const FR={
 0:c=>hairS(CAP+'L-15.500 -34L-13 -37L-11 -32.500L-9 -40L-7 -46L-4.500 -47L-3 -43.500L0 -48L3 -44L5.500 -48.500L9 -44.500L11 -48.500L13 -44Z',c,0,-65,EN,{shine:SH}),
 1:c=>{hairS(CAP+'Q-19.500 -35 -15.500 -29.500Q-11 -28 -9 -31Q-9 -40 -8 -46Q-3 -44.500 0 -47Q4 -44.500 7 -47Q10 -45 12.500 -47Q13 -38 14.500 -33Q17.500 -37 15 -44Z',c,0,-65,[...EN,[-14,-30],[-11,-30]],{shine:SH})},
 2:c=>hairS(CAP+'Q-18 -34 -14 -28L-10 -32Q-9 -40 -8 -46L-4 -45L-2 -47L2 -44.500L5 -47.500L8 -45L11 -48L12.500 -40L14 -34Q17 -38 15 -44Z',c,0,-65,EN,{shine:SH}),
 3:c=>hairS('M15 -45L19 -50L14.500 -52L20 -59L12 -58.500L14 -67L6 -63L4 -71L-2 -64.500L-8 -71L-9 -63L-18 -66L-14.500 -58.500L-23 -57L-17 -52L-24 -46L-17 -45.500L-20 -38L-14 -40L-12.500 -33.500L-9 -41L-7 -46.500L-4 -42.500L-1 -48L2.500 -43L6 -48.500L9 -44L12 -48.500Z',c,0,-62,[[-20,-56],[-20,-46],[-15,-38],[-9,-68],[3,-69],[13,-65],[17,-58],[-4,-44],[2,-44],[9,-45]],{shine:[[-9,-60,1.6,-1],[-4,-61,1.6],[1,-61,1.6],[6,-60,1.5,1]]}),
 4:c=>{hairS(CAP+'L-14.500 -36L-11.500 -37L-9 -46L-6 -44.500L-3 -47L0 -44.500L3 -47L6 -44.500L9 -47L12.500 -45L13.500 -36L15 -38Z',c,0,-65,EN,{shine:SH})},
 5:c=>hairS(CAP+'L-14 -37L-10.500 -45L-6 -50Q-1 -44 4 -43Q8 -45 9 -50L12 -45L13.500 -37L15 -40Z',c,-2,-65,[[-15,-44,-14,-60],[-12,-46,-10,-60],[-4,-46],[2,-44],[8,-46],[13,-44]],{shine:SH}),
 6:c=>{hairS('M15 -42Q20 -45 17 -50Q21 -55 15.500 -58Q15 -64 8.500 -64Q5 -69 -1 -66.500Q-7 -69.500 -11 -64.500Q-18 -64 -18 -57Q-23 -53 -19.500 -48Q-23 -42 -18.500 -39Q-19 -32 -13 -32Q-9 -33 -9.500 -39Q-10 -44 -7 -45.500Q-4 -43 -2 -46Q1 -43.500 4 -46.500Q7 -44 9.500 -47Q12 -46 12 -42Q12 -37 15 -36Q19 -38 15 -42Z',c,0,-65,[[-14,-34],[-18,-46],[16,-46],[-5,-46],[2,-46],[9,-47]],{shine:SH});for(const [a,b] of [[-15,-55],[-16,-43],[-8,-61],[3,-62],[13,-54]])L(`M${a-2.500} ${b}q2.500 -4 5 0q-.5 3.500 -3 2.500`,t3(c,-.4),.9)},
 7:c=>hairS(CAP+'L-15 -36L-12 -39L-9.500 -45Q0 -43.500 12 -46L13.500 -37L15 -39Z',c,0,-65,EN,{shine:SH})};
const lockS=(d,c,e)=>hairS(d,c,e[0],e[1],e[2]);
const BK={
 0:c=>S('M-14 -46Q-16 -34 -12 -31L8 -31L12 -40Z',t3(c,-.35),{h:0}),
 1:c=>S('M-16 -48Q-20 -33 -13 -28H10Q16 -33 13 -46Z',t3(c,-.35),{h:0}),
 2:(c,w)=>lockS(`M-15 -52Q-21 -36 ${-20-w} -22Q${-22-w} -14 ${-17-w} -8L${-13-w*.8} -11L${-10-w*.7} -7L${-5-w*.4} -10L2 -9L7 -13Q14 -24 12 -44Z`,t3(c,-.12),[-8,-56,[[-18-w,-10],[-14-w*.8,-11],[-9-w*.6,-9],[-4,-10],[3,-11]]]),
 3:c=>0,
 4:(c,w)=>{lockS(`M-15 -54Q-27 -53 ${-28-w} -38Q${-30-w} -24 ${-25-w} -14L${-22-w} -19L${-19-w} -14Q${-16-w} -26 -17 -36Q-17 -44 -12 -48Z`,c,[-15,-53,[[-25-w,-17,-26,-44],[-21-w,-18,-22,-42],[-18-w,-18,-18,-40]]]);lockS(`M12 -54Q21 -53 ${21-w} -38Q${22-w} -26 ${18-w} -17L${15-w} -22L${13-w} -18Q12 -34 11 -46Z`,t3(c,-.14),[13,-53,[[18-w,-20,20,-42],[14-w,-22,16,-42]]])},
 5:(c,w)=>lockS(`M-10 -60Q-22 -68 -28 -57Q${-32-w} -44 ${-28-w} -28Q${-26-w} -20 ${-21-w} -15L${-20-w} -21L${-16-w} -19Q${-18-w*.6} -34 -17 -46Q-16 -53 -11 -56Z`,c,[-12,-59,[[-24-w,-20,-30,-50],[-20-w,-22,-25,-48],[-17-w*.8,-24,-20,-48]]]),
 6:c=>S('M-17 -48Q-24 -36 -16 -30Q-8 -26 0 -28Q14 -28 15 -44Z',t3(c,-.32),{h:0}),
 7:c=>{for(const [a,b] of [[-13,-63],[12,-63]]){S(`M${a-7} ${b}a7 6.500 0 1 0 14 0a7 6.500 0 1 0 -14 0Z`,c);L(`M${a-4} ${b+1}q3 -6 7 -1q0 4 -4 3`,t3(c,-.42),.9)}}};
/* ---- 顔（1ドット単位） ---- */
const IRC=['#6a4430','#6a4430','#a82c34','#6a5a70','#3460b0','#c08414','#2c7c96','#b8407c'];
function eye(x,y,s,fc,ir,o){const D='#24141c',I=ir,I2=t3(ir,.45),W0='#fff',q=(a,b,w,h,c)=>R(s>0?x+a:x+5-a-w,y+b,w,h,c);
 if(o.hit){for(const [a,b] of [[0,0],[1,1],[2,2],[1,3],[0,4]])q(4-a-0,b,1,1,D);return}
 if(o.bl||fc===3&&o.bl){q(0,3,5,1,D);return}
 if(fc===1){q(0,3,1,1,D);q(1,2,3,1,D);q(4,3,1,1,D);return}
 if(fc===3){q(0,1,5,1,D);q(-0,2,5,1,'#c89078');q(1,2,3,1,D);q(1,3,3,1,I);q(0,3,1,1,W0);q(4,3,1,1,W0);return}
 const top=fc===2?1:0;q(0,0,5,1,D);if(fc===2)q(0,1,3,1,D);q(5,fc===5?-1:fc===6?1:0,1,1,D);
 q(0,1+top,1,3-top,W0);q(4,1,1,3,W0);q(1,1,3,1,D);if(top)q(0,1,2,1,D);q(1,2,3,1,fc===5?I:t3(I,-.35));q(1,3,3,1,I);q(2,2,1,1,D);q(s>0?1:3,1,1,1,W0);q(s>0?3:1,3,1,1,I2);q(1,4,3,1,fc===4||fc===7?I2:t3(I2,.2));if(fc===7)q(s>0?3:1,2,1,1,W0);if(fc!==2){q(0,-1,4,1,'rgba(200,96,60,.28)')}}
function head(sk,c,lk,o,sw){const hs=lk.hs|0;
 F('M-13 -52Q-16 -42 -12 -36Q-6 -30.500 2 -30.500Q11 -30.500 14 -37Q16 -45 13 -54Q0 -62 -13 -52Z',IK);
 {const p=new Path2D('M-12 -52Q-15 -42 -11 -37Q-5 -31.500 2 -31.500Q10 -31.500 13 -37.500Q15 -45 12 -54Q0 -61 -12 -52Z');X.save();X.fillStyle=sk;X.fill(p);X.clip(p);X.fillStyle=t3(sk,-.16);X.fill(new Path2D('M-15 -50Q-14 -36 -4 -30H-20Z'));X.fillStyle='rgba(214,120,72,.3)';X.fillRect(-14,-50,30,5);X.restore()}
 // 耳
 if(lk.ear){S('M-10 -43L-21 -49Q-22 -41 -11 -37Z',sk,{h:0})}else if(hs!==1&&hs!==2&&hs!==6){S('M-10 -42Q-15 -45 -15.500 -40.500Q-15 -36.500 -10 -37Z',sk,{h:0,lc:t3(sk,-.6)})}
 const ir=lk.iris||IRC[lk.fc|0]||IRC[0],y=-42;eye(-6,y,-1,lk.fc|0,ir,o);eye(7,y,1,lk.fc|0,ir,o);
 R(-7,-36,3,1,'rgba(255,120,110,.4)');R(11,-36,2,1,'rgba(255,120,110,.4)');
 if(o.atk){R(2,-35,3,2,'#8a2c30');R(3,-34,1,1,'#e08078')}else if(o.hit){R(2,-35,3,1,'#8a2c30')}else if((lk.fc|0)===1){R(1,-36,1,1,'#a04a40');R(2,-35,3,1,'#a04a40');R(5,-36,1,1,'#a04a40')}else R(3,-35,2,1,'#a8483c')}
/* ---- 服 ---- */
function legs(b,lk,a1,a2,cr,sk){const lc=b==='val'||b==='ast'?sk:lk.leg||'#4a4a60',sh=lk.shoe||'#5a3c2c',boot=b!=='gori'&&b!=='iya';
 const one=(x,a,dk)=>T(0,()=>{X.translate(x,-14);if(cr){X.translate(0,8);X.scale(1,.45)}X.rotate(a);const c=dk?t3(lc,-.2):lc,s=dk?t3(sh,-.18):sh;S('M-3.500 -2H3.500L3.300 12H-3Z',c);if(boot)S('M-3.700 5H3.800L4 11Q7 11 7 14H-3.700Z',s);else S('M-3.700 9.500Q3 8.500 5 10.500Q7.200 11.500 7 14H-3.700Z',s);R(-3,12.700,9,1,t3(s,-.45))});
 one(3.500,a2,1);one(-3.500,a1,0)}
function wear(b,lk,sw){const m=lk.col||'#5a6a90',a=lk.cape||'#9e2336',go='#e8bc58',wh='#f4eee6',dk=t3(m,-.45);
 if(b==='gori'){S('M-7.500 -32Q-9.500 -20 -9 -8L-3 -7L0 -13L4 -7L8 -8Q9 -20 7 -32Z',m);L('M0 -30V-14',t3(m,-.6));S('M-8.500 -18H8V-14.500H-8.500Z','#6a4630',{h:0});R(-1,-18,4,3,go);F('M-6 -32L0 -25L6 -32Z',wh);L('M-6 -32L0 -25L6 -32',t3(m,-.6));R(-6,-12,1,3,go);R(6,-12,1,3,go);S('M-7 -33Q0 -27 7 -33L6 -29Q0 -25 -6 -29Z',a,{h:0})}
 else if(b==='astral'){S('M-8 -17L-11 -7L-7 -9L-4 -6L0 -9L4 -6L7 -9L10 -7L8 -17Z',t3(m,-.12));S('M-7 -32Q-8 -23 -7.500 -16H7.500Q8 -24 6.500 -32Z',m);L('M-6 -30L5 -18M5 -30L-3 -23',go);S('M-8 -18.500H8V-15H-8Z','#5a3a2c',{h:0});R(-2,-19,4,4,go);S('M-6.500 -33Q0 -28 7 -33L5 -28L0 -26L-5 -28Z',a,{h:0});R(-10,-8.500,2,1,go)}
 else if(b==='gra'){const s=mix(m,'#dfe6f2',.62);S('M-8 -17L-9 -8H-3L0 -15L3 -8H8L8 -17Z',s);S('M-3 -18H4L5 -5L.5 -3L-3.500 -5Z',a);R(0,-13,1,7,go);R(-1.500,-11,4,1,go);S('M-8 -32Q-10 -22 -7.500 -16H7.500Q10 -23 7 -32Z',s);L('M-7 -26Q0 -21 7 -26',t3(s,-.45));R(-1,-29,3,4,a);S('M-8 -18H8V-15H-8Z',go,{h:0});S('M-6 -33H7L5 -30H-4Z',go,{h:0})}
 else if(b==='val'){S('M-7 -18L-11 -10L-7 -12L-5 -7L0 -11L5 -7L7 -12L10 -10L7 -18Z',wh,{k:.2});S('M-7 -32Q-7.500 -23 -6 -16H6.500Q8 -24 6.500 -32Z',m);S('M-6.500 -27Q0 -20 7 -27L6.500 -21Q0 -16 -6 -21Z',mix(m,'#e8ecf6',.7));R(-1,-24,3,3,a);S('M-6.500 -18H7V-15.500H-6.500Z',go,{h:0});L('M-5 -32L0 -28L6 -32',wh,1.4)}
 else if(b==='elfin'){S('M-7 -32Q-9 -18 -12 -4L-5 -2.500L0 -4L5 -2.500L11 -4Q9 -18 7 -32Z',m);S('M-2.500 -32H4L5.500 -3L0 -4L-3.500 -3Z',mix(m,wh,.72),{k:.18});L('M-12 -5L-5 -3.500L0 -5L5 -3.500L11 -5',go);S('M-7.500 -19Q0 -16 7.500 -19V-16Q0 -13 -7.500 -16Z',a,{h:0});R(0,-18,2,2,go);S('M-7 -33Q0 -26 7 -33L8 -27Q0 -22 -8 -27Z',a)}
 else if(b==='iya'){S('M-7 -32Q-8 -18 -11 -3Q0 0 10 -3Q8 -18 7 -32Z',mix(m,wh,.84),{k:.2});S('M-5.500 -32L-6 -5H-2.500L-1 -28Z',a,{h:0});S('M5.500 -32L6.500 -5H3.500L2 -28Z',a,{h:0});R(-5,-10,2,1,go);R(4,-10,2,1,go);L('M-10.500 -4.500Q0 -1.500 9.500 -4.500',go);S('M-7.500 -20H7.500V-17.500H-7.500Z',go,{h:0});R(0,-28,1,5,go);R(-1,-27,3,1,go)}
 else if(b==='ast'){S('M-6 -20Q-14 -13 -13 -7L-10 -5L-6.500 -7L-3 -4.500L1 -7L4.500 -4.500L8 -7L11.500 -5.500L12 -8Q12 -14 6.500 -20Z',wh,{k:.2});S('M-6 -20Q-13 -14 -12 -9.500Q0 -6 11.500 -9.500Q11 -15 6.500 -20Z',m);S('M-6.500 -32Q-7.500 -24 -6 -18H6.500Q8 -25 6.500 -32Z',m);S('M-2.500 -30H3.500L3 -19H-2Z',wh,{k:.16,l:.8});S('M0 -29L-5 -32V-26ZM0 -29L6 -32V-26Z',a,{h:0});R(0,-24,1,1,dk);R(0,-21,1,1,dk);S('M-6.500 -19.500H6.500V-17.500H-6.500Z',a,{h:0})}
 else{S('M-7 -32Q-8.500 -20 -8 -11L-3 -9L0 -13L4 -9L8 -11Q8.500 -22 7 -32Z',m);L('M-5 -30L5 -18M6 -30L-5 -18',t3(m,.35));S('M-8 -19H8V-15.500H-8Z',a,{h:0});S('M3 -16L8 -16L9 -8L6 -9L4 -7Z',a);R(-6,-18,3,3,go);S('M-8.500 -33.500Q0 -26 8.500 -33.500L8 -27.500Q0 -23 -8 -27.500Z',a)}}
function cape(b,lk,sw){const a=lk.cape;if(b==='zev'){const c=a||'#9e2336';S(`M-6 -31Q-16 -32 ${-22-sw*1.500} ${-27+sw}L${-19-sw*1.200} ${-24+sw}L${-23-sw*1.500} ${-20+sw}Q-13 -23 -5 -26Z`,c);return}
 if(!a||b==='ast'||b==='iya')return;S(`M-6 -31Q-13 -20 ${-15-sw*1.300} -5L${-11-sw} -7L${-8-sw*.8} -3.500L-3 -6.500L3 -4L8 -8Q9 -22 6 -31Z`,t3(a,-.1),{x:3})}
function arm(b,lk,sk,far){const m=lk.col||'#5a6a90',g=lk.glove||sk,go='#e8bc58',c=b==='gra'?mix(m,'#dfe6f2',.62):b==='iya'?mix(m,'#f4eee6',.84):b==='val'?sk:far?t3(m,-.2):m;/* 肩(0,0)から手(0,12) */
 if(b==='elfin'||b==='iya'){S('M-3 -1.500Q0 -4 3 -1.500L6 9Q1 12 -5.500 9Z',c);L('M-5 8Q1 10.500 5.500 8',go)}else S('M-3 -1.500Q0 -4.500 3.300 -1.500L3.500 8H-3Z',c);
 if(b==='astral'||b==='gori')S('M-3.500 5H4V8.500H-3.500Z',b==='gori'?t3(m,-.3):go,{h:0});if(b==='ast')S('M-4 -1Q0 -6 4.500 -1L4 4Q0 6 -4 4Z',m);if(b==='val')S('M-3.300 3H3.500V9H-3.300Z','#e8ecf6',{h:0});
 S('M-3.300 10Q-3.500 7 0 7Q3.700 7 3.700 10.500Q3.500 14 0 14Q-3.300 13.800 -3.300 10Z',g,{hx:1.500,hy:1});if(b==='gra')S('M-5 -1Q-4 -6.500 1 -6Q6 -5 5 1Q0 3 -5 1Z',c)}
/* 1枚を組み立てる */
function build(lk,ps,f,bl){
 if(!big){big=mk(W*SS,H*SS);mid=mk(W,H)}
 X=big.getContext('2d');X.setTransform(1,0,0,1,0,0);X.clearRect(0,0,big.width,big.height);X.setTransform(SS,0,0,SS,OX*SS,OY*SS);
 const b=(lk.cs|0)&&BD[lk.cs]||lk.bdn||BODY[lk.bd]||BODY[lk.ol]||'gori',hs=lk.hs|0,sk=lk.skin||'#ffe4d0',c=lk.hair||'#6a4a34';
 const wk=ps==='walk',ph=f/6*6.283,s=wk?Math.sin(ph):0,atk=ps==='attack'||ps==='crouchatk',cr=ps==='crouch'||ps==='crouchatk',jump=ps==='jump',sit=ps==='sit',cl=ps==='climb',hit=ps==='hit';
 const br=ps==='stand'||sit?[0,0,1,1][f&3]:0,bob=wk?(f%3?-1:0):0,sw=wk?2.500+Math.abs(s)*2:jump?4:[0,.7,1.300,.7][f&3],dy=cr?8:sit?5:0;
 if(sit){S('M-16 -34H-11V0H-16Z','#a8703a');S('M-15 -13H12V-8H-15Z','#c88a4a');S('M8 -9H12V0H8Z','#8a5a2e')}
 const hx=atk?[-2,0,2,1][f]:hit?-2:0,hy=dy+bob+br,tx=atk?[-1,0,1,1][f]:hit?-1:0;
 if(!cl)T(0,()=>{X.translate(hx,hy);BK[hs](c,sw)});
 T(0,()=>{X.translate(tx,dy+bob);cape(b,lk,sw)});
 const thr=/spear|fist|dagger/.test(lk.wpn),bow=lk.wpn==='bow';
 let a1=.32,a2=-.3,wr=0;/* 手前の腕・奥の腕。0が真下、-で前へ */
 if(wk){a1=.1+s*.5;a2=-.1-s*.5}if(jump){a1=.9;a2=-1.400}
 let hand=0;if(!cl){hand=-.62;if(wk)hand=-.5-s*.3;if(jump)hand=-1.300;if(hit)hand=-.2;if(atk)hand=bow?-1.250:thr?[-.6,-1.200,-1.570,-1.500][f]:[-3.300,-2.600,-1.300,-.7][f]}
 wr=atk?(bow?-.08:thr?.03:[-2.100,-1.400,.05,.55][f]):/staff|spear|hammer|rod/.test(lk.wpn)?-1.050:bow?-.35:-.55;if(wk)wr+=s*.06;
 const px=atk&&thr?[-2,2,5,3][f]:atk&&bow?6:0,hx0=-1+Math.sin(-hand)*11+px,hy0=-28+Math.cos(hand)*11;
 // 奥の腕
 if(cl)T(0,()=>{X.translate(6,-29);X.rotate(3.500+(f?.2:0));arm(b,lk,sk,1)});else T(0,()=>{X.translate(5.500+tx,-29+dy+bob);X.rotate(atk&&bow?-1.500:a2);arm(b,lk,sk,1)});
 if(sit)T(0,()=>{X.translate(2,0);X.translate(0,-9);X.rotate(0);legs(b,lk,-1.100,-1.250,0,sk)});else legs(b,lk,wk?-s*.55:jump?.55:atk?.22:.02,wk?s*.55:jump?-.5:atk?-.3:-.04,cr,sk);
 T(0,()=>{X.translate(tx,dy+bob);if(cr){X.translate(0,-0);X.beginPath();X.rect(-40,-70,80,62);X.clip()}wear(b,lk,sw)});
 const wpn=()=>{if(cl||sit)return;T(0,()=>{X.translate(Math.round(hx0+tx),Math.round(hy0+dy+bob));X.rotate(wr);X.scale(lk.wpn==='bow'?.7:.8,lk.wpn==='bow'?.7:.8);const o=cx;cx=X;try{drawWpn(lk.wpn,atk,lk.wl)}finally{cx=o}})},near=()=>T(0,()=>{X.translate(-1+tx+px,-28+dy+bob);X.rotate(hand);arm(b,lk,sk,0)}),rear=()=>T(0,()=>{X.translate(-6.500+tx,-29+dy+bob);X.rotate(a1);arm(b,lk,sk,0)});
 if(cl){}else{rear();if(!atk){wpn();near()}}
 T(0,()=>{X.translate(hx,hy);
  if(cl){hairS('M-17 -48Q-19 -34 -11 -30Q0 -26 11 -30Q19 -34 17 -48Q15 -66 0 -66Q-15 -66 -17 -48Z',c,0,-64,[[-14,-34],[-9,-30],[-4,-29],[1,-29],[6,-30],[11,-31],[15,-38]],{shine:SH});if(hs===2||hs===4||hs===5||hs===7)BK[hs](c,sw)}
  else{head(sk,c,lk,{bl,atk,hit},sw);FR[hs](c);if(lk.ear){S('M-11 -42L-22 -48Q-22 -40 -12 -36.500Z',sk,{h:0});}
   if(hs===4||hs===5){const r=lk.cape||'#d04a60';for(const [a,e] of hs===4?[[-16,-53],[14,-54]]:[[-13,-59]])S(`M${a} ${e}L${a-5} ${e-4}V${e+4}ZM${a} ${e}L${a+5} ${e-4}V${e+4}Z`,r,{h:0})}}
  if(lk.hat){const q=lk.hl|0,hj=lk.hj,im=ICO.himgT(q,hj);if(im&&im.complete&&im.naturalWidth){const g=hj==='mage'?[48,-5,.84,80]:hj==='archer'?[45,-7,.83,80]:hj==='thief'?[40,-5,.86,51.500]:hj==='warrior'?(q>5?[56,-10,.62,80]:[40,-4,.8,51.500]):q<1?[45,-6,.82,80]:q===3||q===5?[48,-5,.84,80]:q>5?[56,-10,.62,80]:[40,-4,.8,51.500];T(0,()=>{X.translate(0,-42+g[1]);X.scale(g[2]*1.040,g[2]*1.040);X.drawImage(im,0,0,im.naturalWidth,im.naturalHeight*g[3]/80,-38,-g[0]-10,76,g[3])})}}});
 if(cl)T(0,()=>{X.translate(-6,-29);X.rotate(2.800-(f?.2:0));arm(b,lk,sk,0)});
 if(atk){wpn();near()}
 return pix(big)}
/* 4倍の絵を1ドットずつに。色の段階をそろえ、外側に濃いふち */
function pix(src){const m=mid.getContext('2d',{willReadFrequently:true}),S0=src.getContext('2d',{willReadFrequently:true}).getImageData(0,0,W*SS,H*SS).data,o=m.createImageData(W,H),t=o.data,N=W*H,al=new Uint8Array(N),w4=W*SS;
 for(let y=0,i=0;y<H;y++)for(let x=0;x<W;x++,i++){let r=0,g=0,b=0,a=0;for(let v=0;v<SS;v++){let k=((y*SS+v)*w4+x*SS)*4;for(let u=0;u<SS;u++,k+=4){const q=S0[k+3];if(q){r+=S0[k]*q;g+=S0[k+1]*q;b+=S0[k+2]*q;a+=q}}}
  if(a>1836){al[i]=1;r/=a;g/=a;b/=a;const L0=r*.3+g*.59+b*.11,q=Math.round(L0/14)*14-L0,k=i*4;t[k]=Math.max(0,Math.min(255,r+q));t[k+1]=Math.max(0,Math.min(255,g+q));t[k+2]=Math.max(0,Math.min(255,b+q));t[k+3]=255}}
 for(let i=W;i<N-W;i++)if(!al[i]&&(al[i-1]||al[i+1]||al[i-W]||al[i+W])){const k=i*4;t[k]=29;t[k+1]=20;t[k+2]=32;t[k+3]=255}
 const c=mk(W,H);c.getContext('2d').putImageData(o,0,0);return c}
const cache=new Map(),loaded=lk=>{const a=ICO.wimgT(lk.wpn,lk.wl|0),b=lk.hat?ICO.himgT(lk.hl|0,lk.hj):1;return(!a||a.complete)&&(b===1||!b||b.complete)};
function draw(x,y,dir,pose,walkT,lk,alpha,key){
 const t=performance.now()/1000,nk=key&&key.slice(0,4)==='npc_'?NP[key.slice(4)]:null;if(nk)lk={...lk,bdn:nk};
 cx.save();cx.translate(x,y);cx.globalAlpha=alpha*cx.globalAlpha;E(0,0,14,3.500,'rgba(30,20,40,.28)',null);cx.scale(dir,1);cx.imageSmoothingEnabled=false;
 let f=0;if(pose==='walk')f=Math.floor(walkT*11/6.283*6)%6;else if(pose==='attack'||pose==='crouchatk')f=lk.at!=null?Math.max(0,Math.min(3,Math.floor((1-lk.at/.24)*4))):Math.floor(t*14)%4;else if(pose==='stand'||pose==='sit')f=Math.floor(t*3.200)&3;else if(pose==='climb')f=Math.floor(y/16)&1;if(!(f>=0))f=0;
 const bl=pose!=='attack'&&(t*1.050+(lk.hs|0)*.4)%3.700<.12?1:0;
 const K=[lk.cs|0,lk.bdn||lk.bd||lk.ol,lk.hs,lk.fc,lk.hair,lk.skin,lk.col,lk.cape,lk.leg,lk.shoe,lk.glove,lk.wpn,lk.wl,lk.hat?lk.hl+(lk.hj||''):'-',lk.ear?1:0,lk.iris||'',pose,f,pose==='stand'||pose==='walk'?bl:0].join('|');
 let s=cache.get(K);if(s){cache.delete(K);cache.set(K,s)}else{s=build(lk,pose,f,bl);if(loaded(lk)){cache.set(K,s);if(cache.size>500)cache.delete(cache.keys().next().value)}}
 cx.drawImage(s,-OX,-OY,W,H);
 const n=Math.max(lk.wl|0,lk.hl|0);if(n>8&&pose!=='climb'){cx.fillStyle=n>10?'#ffe98a':'#d8b8ff';for(let i=0;i<4;i++){const u=(t*.5+i*.27)%1,a=Math.round(Math.cos(i*1.900+t*.3)*20),b=Math.round(-12-u*60);cx.globalAlpha=alpha*Math.sin(u*3.140);cx.fillRect(a-1,b,3,1);cx.fillRect(a,b-1,1,3)}}
 cx.restore();return true}
return{draw,cache,build}})();
function drawChibi(x,y,dir,pose,walkT,lk,alpha,imgKey){if(playing&&cx.canvas===cv&&(x<cam.x-110||x>cam.x+VW+110))return;DOT.draw(x,y,dir,pose,walkT,lk,alpha,imgKey)}
{const c=document.querySelector('#dlg canvas');c.width=300;c.height=200;const s=document.createElement('style');s.textContent='#dlg canvas{left:-4px!important;top:auto!important;bottom:calc(100% + 14px)!important;width:300px!important;height:200px!important;pointer-events:none;filter:drop-shadow(0 3px 4px #0008)}#dlg{padding-left:40px!important}@media(max-height:520px),(max-width:560px){#dlg canvas{width:180px!important;height:120px!important}}';document.body.append(s)}
