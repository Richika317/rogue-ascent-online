/* ===== 絵のエンジン：背景・地形・飾り（全部コードで描くオリジナル） ===== */
const INK='#3a2a3c';
const tint=(h,a)=>{const n=parseInt(h.slice(1,7),16);return'#'+[16,8,0].map(s=>{const v=n>>s&255;return Math.max(0,Math.min(255,Math.round(a>0?v+(255-v)*a:v*(1+a)))).toString(16).padStart(2,'0')}).join('')};
const mix=(a,b,k)=>{const x=parseInt(a.slice(1,7),16),y=parseInt(b.slice(1,7),16);return'#'+[16,8,0].map(s=>Math.round((x>>s&255)*(1-k)+(y>>s&255)*k).toString(16).padStart(2,'0')).join('')};
const rng=s=>()=>(s=(s*9301+49297)%233280)/233280;
const hash=s=>{let h=7;for(const c of String(s))h=(h*31+c.charCodeAt(0))%233280;return h};
const p2c={};const p2=d=>p2c[d]||(p2c[d]=new Path2D(d));
function A(d,f,s=INK,w=2){const p=p2(d);if(f){cx.fillStyle=f;cx.fill(p)}if(s){cx.strokeStyle=s;cx.lineWidth=w;cx.lineJoin=cx.lineCap='round';cx.stroke(p)}}
function E(x,y,a,b,f,s=INK,w=2,r=0){cx.beginPath();cx.ellipse(x,y,Math.max(.1,a),Math.max(.1,b),r,0,7);if(f){cx.fillStyle=f;cx.fill()}if(s){cx.strokeStyle=s;cx.lineWidth=w;cx.stroke()}}
function BX(x,y,w,h,r,f,s=INK,lw=2){rr(x,y,w,h,r);if(f){cx.fillStyle=f;cx.fill()}if(s){cx.strokeStyle=s;cx.lineWidth=lw;cx.lineJoin='round';cx.stroke()}}
const LG=(y0,y1,...c)=>{const g=cx.createLinearGradient(0,y0,0,y1);c.forEach((k,i)=>g.addColorStop(i/(c.length-1),k));return g};
const RG=(x,y,r,a,b)=>{const g=cx.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,a);g.addColorStop(1,b);return g};
function cvs(w,h,k,fn){const c=document.createElement('canvas');c.width=Math.ceil(w*k);c.height=Math.ceil(h*k);const x=c.getContext('2d');x.scale(k,k);swapCtx(x,fn);c.lw=w;c.lh=h;return c}
/* 丸いかたまりを1つの雲・葉っぱに見せる：ふち→影→本体→つや */
function puffs(L,col,ink,w=2.4){
 cx.fillStyle=ink;for(const [x,y,r] of L){cx.beginPath();cx.arc(x,y,r+w,0,7);cx.fill()}
 cx.fillStyle=tint(col,-.2);for(const [x,y,r] of L){cx.beginPath();cx.arc(x,y,r,0,7);cx.fill()}
 cx.fillStyle=col;for(const [x,y,r] of L){cx.beginPath();cx.arc(x-r*.1,y-r*.16,r*.85,0,7);cx.fill()}
 cx.fillStyle=tint(col,.28);for(const [x,y,r] of L){cx.beginPath();cx.ellipse(x-r*.28,y-r*.42,r*.4,r*.26,-.5,0,7);cx.fill()}}
/* ----- 景色のひとつひとつ（x,yは足もとの中央） ----- */
const S0={
 cloud(x,y,s,c='#ffffff'){cx.save();cx.translate(x,y);cx.scale(s,s);cx.fillStyle=mix(c,'#8ab0e0',.28);for(const [a,b,r] of [[-46,2,20],[-18,-6,30],[18,-10,34],[50,0,22],[0,6,30]]){cx.beginPath();cx.arc(a,b+5,r,0,7);cx.fill()}cx.fillStyle=c;for(const [a,b,r] of [[-46,0,19],[-18,-9,29],[18,-13,33],[50,-2,21],[0,2,28]]){cx.beginPath();cx.arc(a,b,r,0,7);cx.fill()}cx.restore()},
 tree(x,y,s,c,ink=INK){cx.save();cx.translate(x,y);cx.scale(s,s);A('M-9 2Q-6 -22 -8 -44H8Q6 -22 11 2Z','#a0703f',ink,3);A('M-3 -8L-3 -28M3 -16V-34',null,'#7a5230',2);puffs([[-26,-62,20],[26,-62,20],[0,-54,20],[-14,-86,22],[16,-84,22],[0,-104,17]],c,ink,2.6);cx.restore()},
 pine(x,y,s,c,ink=INK,snow){cx.save();cx.translate(x,y);cx.scale(s,s);BX(-6,-20,12,22,2,'#8a5c38',ink,3);for(const [b,w,h] of [[-14,36,42],[-40,29,38],[-64,21,36]]){const d=`M0 ${b-h}Q${w*.4} ${b-h*.4} ${w} ${b}Q${w*.55} ${b-5} ${w*.33} ${b+4}Q${w*.1} ${b-4} 0 ${b+5}Q${-w*.1} ${b-4} ${-w*.33} ${b+4}Q${-w*.55} ${b-5} ${-w} ${b}Q${-w*.4} ${b-h*.4} 0 ${b-h}Z`;A(d,c,ink,3);A(`M-3 ${b-h+8}Q${-w*.35} ${b-h*.45} ${-w*.66} ${b-7}Q${-w*.3} ${b-12} -3 ${b-h+8}Z`,snow||tint(c,.28),null)}cx.restore()},
 dead(x,y,s,c,ink=INK){cx.save();cx.translate(x,y);cx.scale(s,s);A('M-9 2Q-2 -28 -7 -48Q-22 -56 -30 -76Q-14 -66 -5 -62Q-4 -84 4 -104Q6 -80 6 -64Q18 -70 28 -88Q26 -62 9 -48Q6 -24 13 2Z',c,ink,3);A('M-2 -8Q1 -30 -1 -46',null,tint(c,.3),2);cx.restore()},
 bush(x,y,s,c,ink=INK){cx.save();cx.translate(x,y);cx.scale(s,s);cx.beginPath();cx.rect(-60,-60,120,61);cx.clip();puffs([[-24,-6,13],[24,-6,13],[-9,-13,15],[11,-12,14]],c,ink);cx.restore()},
 berry(x,y,s,c){S0.bush(x,y,s,c);for(const [a,b] of [[-18,-10],[-4,-19],[8,-8],[20,-12],[-9,-4]])E(x+a*s,y+b*s,2.8*s,2.8*s,'#ff5a6a',INK,1)},
 flower(x,y,s,c){cx.save();cx.translate(x,y);cx.scale(s,s);A('M0 1Q-2 -9 0 -16M0 -4Q-8 -10 -9 -4Q-5 0 0 -4M0 -6Q7 -12 9 -6Q5 -2 0 -6',null,'#3f8a3a',2.4);for(let i=0;i<5;i++){const a=i*1.257-1.57;E(Math.cos(a)*5,-20+Math.sin(a)*5,4,4,c,INK,1.2)}E(0,-20,3,3,'#ffe060',INK,1);cx.restore()},
 tulip(x,y,s,c){cx.save();cx.translate(x,y);cx.scale(s,s);A('M0 1V-14M0 0Q-9 -6 -8 -13Q-2 -9 0 0M0 0Q9 -6 8 -13Q2 -9 0 0','#58b04a','#2f7a34',1.6);A('M-6 -24L-3 -19L0 -26L3 -19L6 -24Q8 -12 0 -12Q-8 -12 -6 -24Z',c,INK,1.5);cx.restore()},
 grass(x,y,s,c){cx.save();cx.translate(x,y);cx.scale(s,s);A('M-11 1Q-13 -8 -17 -11Q-8 -10 -6 -3Q-6 -12 -9 -18Q-1 -12 0 -4Q2 -14 7 -19Q5 -9 6 -3Q9 -9 16 -11Q11 -6 11 1Z',c,tint(c,-.5),1.6);cx.restore()},
 shroom(x,y,s,c){cx.save();cx.translate(x,y);cx.scale(s,s);A('M-6 1Q-5 -8 -6 -14H6Q5 -8 7 1Z','#fff2dc',INK,2);A('M-19 -13Q-17 -33 0 -33Q17 -33 19 -13Q0 -8 -19 -13Z',c,INK,2.2);for(const [a,b,r] of [[-8,-22,4],[5,-26,3.4],[11,-17,2.6]])E(a,b,r,r*.8,'#fff',null);cx.restore()},
 rock(x,y,s,c,ink=INK){cx.save();cx.translate(x,y);cx.scale(s,s);A('M-26 1Q-28 -12 -17 -17Q-12 -30 2 -28Q17 -28 20 -15Q29 -10 26 1Z',c,ink,2.4);A('M-17 -17Q-12 -28 2 -26Q8 -24 6 -19Q-4 -16 -8 -11Q-14 -11 -17 -17Z',tint(c,.32),null);A('M8 -9L15 -12M-10 -4L-2 -6',null,tint(c,-.32),2);cx.restore()},
 spire(x,y,s,c,ink=INK){cx.save();cx.translate(x,y);cx.scale(s,s);A('M-30 2L-24 -52L-14 -64L-8 -108L6 -118L14 -76L24 -58L30 2Z',c,ink,3);A('M-22 -48L-13 -60L-7 -104L2 -112L-3 -60L-12 -40L-16 0H-26Z',tint(c,.25),null);A('M6 -92L10 -62M16 -48L18 -20M-4 -34L2 -14',null,tint(c,-.3),2.4);cx.restore()},
 mesa(x,y,s,c){cx.save();cx.translate(x,y);cx.scale(s,s);A('M-92 2Q-74 -46 -70 -88Q-66 -98 -40 -98L46 -100Q66 -98 70 -82Q74 -40 96 2Z',c,tint(c,-.4),2.5);for(const [b,k] of [[-78,-.12],[-56,.14],[-34,-.14]])A(`M-74 ${b}Q0 ${b+10} 74 ${b}L78 ${b+13}Q0 ${b+23} -78 ${b+13}Z`,tint(c,k),null);cx.restore()},
 cactus(x,y,s){cx.save();cx.translate(x,y);cx.scale(s,s);const g='#5cae5a';A('M-9 1V-46Q-8 -57 0 -57Q9 -57 9 -46V-26H15V-38Q16 -45 22 -44Q27 -43 26 -36V-23Q25 -14 14 -14H9V1ZM-9 -16H-14Q-26 -16 -26 -27V-34Q-25 -41 -19 -40Q-15 -39 -15 -33V-28H-9Z',g,INK,2.4);A('M-3 -48V-4M4 -48V-4',null,tint(g,-.25),1.6);S0.flower(1,-46,.55,'#ff8ab0');cx.restore()},
 crystal(x,y,s,c){cx.save();cx.translate(x,y);cx.scale(s,s);E(0,-20,40,34,RG(0,-20,40,c+'88',c+'00'),null);A('M-22 1L-28 -22L-20 -32L-10 -20L-8 1Z',tint(c,-.2),INK,2);A('M8 1L12 -26L21 -36L28 -22L24 1Z',tint(c,-.1),INK,2);A('M-12 1L-13 -40L0 -58L13 -40L12 1Z',c,INK,2.2);A('M0 -56L-11 -39L-4 -34L-3 -4L-9 -4Z',tint(c,.55),null);cx.restore()},
 lamp(x,y,s,c='#ffe08a'){cx.save();cx.translate(x,y);cx.scale(s,s);E(0,-88,44,44,RG(0,-88,44,c+'99',c+'00'),null);BX(-3,-78,6,78,2,'#5a5468',INK,2);BX(-9,-6,18,7,2,'#5a5468',INK,2);A('M-11 -100H11L8 -78H-8Z',c,INK,2);A('M-14 -100L0 -113L14 -100Z','#5a5468',INK,2);A('M-5 -96L-4 -82',null,'#fff',2.4);cx.restore()},
 torch(x,y,s){cx.save();cx.translate(x,y);cx.scale(s,s);E(0,-60,46,46,RG(0,-60,46,'#ffb04a99','#ffb04a00'),null);A('M-5 1L-4 -44H4L5 1Z','#7a5638',INK,2);BX(-10,-50,20,9,3,'#8a8496',INK,2);A('M-9 -50Q-14 -64 -3 -74Q-3 -68 1 -66Q5 -74 2 -84Q15 -72 10 -50Z','#ff8a2a',INK,2);A('M-4 -51Q-6 -60 1 -65Q7 -58 5 -51Z','#ffe670',null);cx.restore()},
 fence(x,y,s,c='#c08a54'){cx.save();cx.translate(x,y);cx.scale(s,s);BX(-46,-23,92,6,2,c,INK,1.8);BX(-46,-11,92,6,2,c,INK,1.8);for(const a of [-38,-13,13,38])A(`M${a-6} 1V-28L${a} -35L${a+6} -28V1Z`,tint(c,.14),INK,2);cx.restore()},
 sign(x,y,s){cx.save();cx.translate(x,y);cx.scale(s,s);BX(-4,-34,8,35,2,'#8a5c38',INK,2);A('M-28 -56H20L32 -43L20 -30H-28Z','#d8a468',INK,2.2);A('M-20 -48H12M-20 -39H8',null,'#8a5c38',2.4);cx.restore()},
 barrel(x,y,s){cx.save();cx.translate(x,y);cx.scale(s,s);A('M-16 1Q-22 -19 -16 -39H16Q22 -19 16 1Z','#b87a44',INK,2.2);A('M-19 -29H19M-19 -9H19',null,'#6a7080',4.4);A('M-6 -37Q-9 -19 -6 -1M6 -37Q9 -19 6 -1',null,'#8a5a30',1.6);cx.restore()},
 crate(x,y,s){cx.save();cx.translate(x,y);cx.scale(s,s);BX(-20,-38,40,39,2,'#d09a5a',INK,2.2);A('M-13 -31L13 -6M13 -31L-13 -6',null,'#a06c38',5);BX(-20,-38,40,7,1,'#e4b478',INK,2);BX(-20,-6,40,7,1,'#e4b478',INK,2);cx.restore()},
 pillar(x,y,s,c){cx.save();cx.translate(x,y);cx.scale(s,s);BX(-24,-12,48,13,2,tint(c,-.1),INK,2.4);A('M-16 -12V-84L-9 -92L-3 -84L5 -98L10 -88L16 -93V-12Z',c,INK,2.4);A('M-9 -80V-14M1 -84V-14M10 -82V-14',null,tint(c,-.25),2.4);A('M-13 -80V-14',null,tint(c,.4),2.4);S0.grass(-15,1,.7,'#7ab05a');cx.restore()},
 banner(x,y,s,c){cx.save();cx.translate(x,y);cx.scale(s,s);BX(-3,-104,6,105,2,'#8a5c38',INK,2);A('M3 -98H40V-46L21 -58L3 -46Z',c,INK,2.2);A('M21 -91L24 -78L36 -75L24 -72L21 -58L18 -72L6 -75L18 -78Z','#ffe08a',INK,1.2);E(0,-106,5,5,'#ffd24a',INK,2);cx.restore()},
 mill(x,y,s,c){cx.save();cx.translate(x,y);cx.scale(s,s);A('M-30 2L-20 -104H20L30 2Z','#fff2dc',tint(c,-.5),2.6);A('M-26 -102Q0 -142 26 -102Z',c,tint(c,-.5),2.6);BX(-8,-26,16,28,8,'#a0703f',tint(c,-.5),2);for(let i=0;i<4;i++){cx.save();cx.translate(0,-100);cx.rotate(i*1.571+.4);A('M-3 0L-3 -64H15V-14L3 0Z','#ffffffdd',tint(c,-.5),2);cx.restore()}E(0,-100,6,6,'#ffd24a',tint(c,-.5),2);cx.restore()},
 tower(x,y,s,c){cx.save();cx.translate(x,y);cx.scale(s,s);BX(-22,-120,44,122,3,c,tint(c,-.4),2.5);A('M-32 -118L0 -176L32 -118Z',mix(c,'#5a5ad0',.5),tint(c,-.4),2.5);for(const b of [-98,-66,-34])BX(-6,b,12,17,6,'#ffe9a0',tint(c,-.4),2);BX(-27,-120,54,8,2,tint(c,.2),tint(c,-.4),2);cx.restore()},
 castle(x,y,s,c){cx.save();cx.translate(x,y);cx.scale(s,s);const i=tint(c,-.35);A('M-90 2V-70H-78V-60H-66V-70H-54V-60H-40V-110H-28V-98H-14V-110H0V-98H14V-110H28V-60H54V-70H66V-60H78V-70H90V2Z',c,i,2.6);for(const a of [-66,-8,66])BX(a-5,-50,10,16,5,'#ffe9a0',i,2);cx.restore()},
 city(x,y,s,c,r){cx.save();cx.translate(x,y);cx.scale(s,s);const i=tint(c,-.35),h=90+r()*110,w=54+r()*30;BX(-w/2,-h,w,h+4,2,c,i,2.4);if(r()<.6)A(`M${-w/2-8} ${-h}L0 ${-h-44}L${w/2+8} ${-h}Z`,tint(c,-.2),i,2.4);else BX(-w/2-5,-h-7,w+10,9,2,tint(c,.15),i,2);for(let b=-h+14;b<-22;b+=28)for(let a=-w/2+9;a<w/2-13;a+=19)BX(a,b,10,14,2,r()<.6?'#ffe08acc':tint(c,-.25),null);cx.restore()},
 isle(x,y,s,c){cx.save();cx.translate(x,y);cx.scale(s,s);A('M-74 0Q-52 34 -26 40Q-10 68 2 78Q14 58 30 42Q58 30 74 0Z','#b89a80','#6a5468',2.4);A('M-40 16L-26 34M4 24L2 62M34 14L26 32',null,'#8a705c',2.4);A('M-80 0Q-78 -13 0 -13Q78 -13 80 0Q70 12 58 4Q48 15 36 5Q22 16 8 5Q-8 16 -22 5Q-36 15 -48 4Q-68 12 -80 0Z',c,tint(c,-.5),2.4);S0.tree(-30,-10,.55,c,tint(c,-.5));S0.tree(24,-10,.75,tint(c,.1),tint(c,-.5));cx.restore()},
 bones(x,y,s){cx.save();cx.translate(x,y);cx.scale(s,s);for(const a of [-24,-8,8,24])A(`M${a} 1Q${a-14} -20 ${a+3} -36`,null,INK,7.5),A(`M${a} 1Q${a-14} -20 ${a+3} -36`,null,'#f0e6d0',4.4);cx.restore()},
 swords(x,y,s){cx.save();cx.translate(x,y);cx.scale(s,s);for(const [a,r] of [[-10,-.2],[12,.24]]){cx.save();cx.translate(a,2);cx.rotate(r);A('M-3 0V-32H3V0Z','#c0c8d4',INK,2);BX(-9,-36,18,5,2,'#a87a44',INK,2);BX(-2.5,-48,5,13,2,'#7a4a3a',INK,2);cx.restore()}cx.restore()},
 pipe(x,y,s){cx.save();cx.translate(x,y);cx.scale(s,s);BX(-20,-44,40,46,3,'#7a9a8a',INK,2.4);BX(-25,-54,50,14,4,'#94b4a2',INK,2.4);A('M-12 -36V-4',null,'#b8d4c4',4);cx.restore()},
 pool(x,y,s,c){cx.save();cx.translate(x,y);cx.scale(s,s);E(0,2,46,8,c,tint(c,-.5),2);E(-12,0,18,2.6,tint(c,.55),null);E(10,-13,4,4,tint(c,.3),tint(c,-.4),1.5);E(20,-24,2.6,2.6,tint(c,.3),tint(c,-.4),1.2);cx.restore()},
 gold(x,y,s){cx.save();cx.translate(x,y);cx.scale(s,s);A('M-42 1Q-26 -14 -14 -24Q2 -40 16 -22Q32 -14 42 1Z','#ffc83a',INK,2.4);for(const [a,b] of [[-20,-10],[-2,-24],[12,-10],[26,-6],[-6,-8]])E(a,b,7,5,'#ffe27a','#b0781a',1.6);S0.crystal(20,-10,.28,'#ff5a7a');cx.restore()},
 mirror(x,y,s,c){cx.save();cx.translate(x,y);cx.scale(s,s);A('M-6 1V-16H6V1ZM-20 1H20','#e0b84a',INK,2.4);E(0,-58,28,44,'#ffd96a',INK,2.4);E(0,-58,21,36,LG(-94,-22,'#ffffff',c),INK,2);A('M-10 -76L4 -90M-10 -60L12 -82',null,'#fff',3.4);cx.restore()},
 rose(x,y,s,c='#ffffff'){S0.bush(x,y,s,'#4a8a5c');for(const [a,b,r] of [[-22,-9,6],[-7,-21,6.6],[9,-9,6],[21,-13,6],[-12,-5,4.6]]){E(x+a*s,y+b*s,r*s,r*s,c,INK,1.6);cx.strokeStyle=mix(c,'#8a7ab0',.45);cx.lineWidth=1.3;cx.beginPath();cx.arc(x+a*s,y+b*s,r*s*.5,.4,4.6);cx.stroke()}},
 lav(x,y,s,c='#a886f0'){cx.save();cx.translate(x,y);cx.scale(s,s);for(const [a,h,r] of [[-12,24,-.16],[-4,33,-.04],[5,29,.06],[13,22,.2]]){cx.save();cx.translate(a,1);cx.rotate(r);A(`M0 0V${-h*.5}`,null,'#4a8a5c',2.2);for(let i=0;i<5;i++)E(i%2?1.8:-1.8,-h*.45-i*h*.13,3.4-i*.35,3,i%2?tint(c,.25):c,INK,1);cx.restore()}cx.restore()},
 fountain(x,y,s){cx.save();cx.translate(x,y);cx.scale(s,s);const m='#c4bcd8';E(0,-40,70,50,RG(0,-40,70,'#8ac8ff88','#8ac8ff00'),null);BX(-52,-18,104,20,5,m,INK,2.6);E(0,-18,50,8,'#7ac4ff',INK,2.4);A('M-6 -18L-5 -44H5L6 -18Z',m,INK,2.4);A('M-28 -50Q0 -34 28 -50L25 -54H-25Z',m,INK,2.4);E(0,-52,25,4,'#9ad8ff',INK,1.8);A('M0 -54V-72',null,'#dff2ff',4);A('M-22 -50Q-34 -44 -36 -20M22 -50Q34 -44 36 -20M0 -72Q-14 -72 -15 -54M0 -72Q14 -72 15 -54',null,'#dff2ffcc',3);cx.restore()},
 cathedral(x,y,s,c='#f0c060'){cx.save();cx.translate(x,y);cx.scale(s*.78,s*1.06);const i='#6a4a4a',w=LG(-300,0,'#fff0b0',c,'#b07a58');E(0,-150,230,230,RG(0,-150,230,'rgba(255,214,120,.55)','rgba(255,200,110,0)'),null);
  for(const [a,h,k] of [[-96,86,13],[96,86,13],[-66,126,15],[66,126,15],[-38,178,16],[38,178,16]]){A(`M${a-k} 0V${-h}H${a+k}V0Z`,w,i,2.2);A(`M${a-k-3} ${-h}L${a} ${-h-52}L${a+k+3} ${-h}Z`,'#4a5aa0',i,2.2);BX(a-3.5,-h+12,7,16,3.5,'#fffbe0',i,1.5)}
  A('M-26 0V-214H26V0Z',w,i,2.4);A('M-30 -212L-12 -244L-9 -268L0 -330L9 -268L12 -244L30 -212Z','#4a5aa0',i,2.4);A('M0 -330V-346M-5 -340H5',null,'#ffe08a',2.6);for(const b of [-196,-158,-120])BX(-8,b,16,24,8,'#fffbe0',i,1.8);A('M-15 0V-46Q-15 -66 0 -72Q15 -66 15 -46V0Z','#fff2b4',i,2.2);E(0,-92,11,11,'#fff8d0',i,2);A('M-11 -92H11M0 -103V-81',null,i,1.3);cx.restore()},
 arches(x,y,s,c){cx.save();cx.translate(x,y);cx.scale(s,s);const i=tint(c,-.35);BX(-150,-74,300,12,2,tint(c,.15),i,2.2);for(let k=-3;k<=3;k++)A(`M${k*42-21} 4V-62H${k*42+21}V4H${k*42+14}V-32Q${k*42} -56 ${k*42-14} -32V4Z`,c,i,2);cx.restore()},
 egg(x,y,s,c){cx.save();cx.translate(x,y);cx.scale(s,s);A('M-20 -14Q-20 -46 0 -48Q20 -46 20 -14Z',c,INK,2.4);A('M-9 -34L-4 -28L2 -34L8 -28',null,'#fff',3);A('M-34 -16L-24 -22L-10 -15L4 -21L18 -15L30 -22L36 -12L26 1H-26Z','#b08a5a',INK,2.4);A('M-28 -8L0 -12L28 -6',null,'#7a5a38',2.2);cx.restore()}
};
/* ----- 地域ごとの雰囲気 ----- */
const G1='#5cc04e',G2='#8ad05a';
const TH={
 meadow:{far:['mount','#6a94d8'],mid:['trees','#5a9ca0'],near:['bushes','#5aa458'],deco:['tree','bush','daisy','lav','grass','grass','daisy','rose','berry','fence','rock'],tile:'grass'},
 town:{far:['lumina','#3e4c8c'],mid:['townfar','#4c5490'],near:['trees','#3e6a80'],deco:['rose','lamp','lav','rose','lamp','barrel','banner','tree','fountain','crate','rose'],tile:'brick',ember:'#ffe6a0'},
 fort:{far:['mount','#d4b0a8'],mid:['castles','#c89c90'],near:['bushes','#c0a058'],deco:['banner','barrel','lamp','swords','torch','bush','rose','crate'],tile:'brick',ember:'#ffd08a'},
 magic:{far:['lumina','#4e4a9a'],mid:['towers','#7c78cc'],near:['pines','#4e7a9c'],deco:['crystal','lamp','lav','rose','lav','crystal','lamp'],tile:'crystal',ember:'#d8c8ff'},
 wind:{far:['hills','#a0d4e4'],mid:['mills','#8fcf86'],near:['trees','#74c462'],deco:['fence','daisy','lav','tree','grass','rose','barrel','sign'],tile:'grass'},
 night:{far:['citys','#585c80'],mid:['citys','#484c6c'],near:['lamps','#3c4060'],deco:['lamp','barrel','crate','lamp','rock','crate','sign'],tile:'brick'},
 desert:{far:['mesas','#e8b890'],mid:['mesas','#d89a6c'],near:['rocks','#c08050'],deco:['cactus','rock','bones','cactus','rock','grass','dead'],tile:'rock'},
 lava:{far:['mount','#8c4a50'],mid:['spires','#74383c'],near:['spires','#54282e'],deco:['rock','lpool','torch','rock','dead','lpool','bones'],tile:'lava',ember:'#ffa04a'},
 lake:{far:['mount','#7c98d8'],mid:['lake','#6cb0e4'],near:['pines','#4a8a98'],deco:['lav','crystal','rose','lav','daisy','grass','pine'],tile:'grass',ember:'#fff6a8'},
 cliff:{far:['mount','#b4cce4'],mid:['spires','#9cb0c4'],near:['pines','#6cb088'],deco:['rock','pine','grass','flower','rock','bush','sign'],tile:'grass'},
 cave:{far:['cavern','#3e5458'],mid:['spires','#34484c'],near:['spires','#283a3e'],deco:['pipe','rock','gpool','shroom','torch','barrel','rock'],tile:'rock'},
 battle:{far:['mount','#b89890'],mid:['castles','#a08078'],near:['deads','#80605c'],deco:['swords','banner','bones','dead','rock','torch','crate'],tile:'rock'},
 sky:{far:['isles','#b0dcd0'],mid:['cloudy','#ffffff'],near:['cloudy','#f4faff'],deco:['rose','lav','bush','pillar','daisy','tree','crystal'],tile:'sky'},
 star:{far:['starry','#5c58b0'],mid:['isles','#6c68bc'],near:['spires','#403c80'],deco:['crystal','pillar','crystal','lamp','rock'],tile:'crystal',ember:'#c8d8ff'},
 snow:{far:['mount','#c8dcf0'],mid:['pines','#98c0d8'],near:['cloudy','#ffffff'],deco:['spine','rock','spine','crystal','bush'],tile:'snow',ember:'#ffffff'},
 ruin:{far:['cavern','#545440'],mid:['pillars','#5a5848'],near:['pillars','#403e32'],deco:['pillar','rock','shroom','torch','pillar','bones'],tile:'brick'},
 abyss:{far:['cavern','#402e5c'],mid:['spires','#4c3470'],near:['spires','#32204c'],deco:['crystal','shroom','lamp','crate','crystal','barrel'],tile:'crystal',ember:'#c88aff'},
 forest:{far:['trees','#7cbca4'],mid:['bigtrees','#3a7c5c'],near:['bigtrees','#245440'],deco:['shroom','bush','rose','shroom','lav','grass','berry','rock'],tile:'grass',ember:'#e4ffa0'},
 vault:{far:['cavern','#6a5430'],mid:['pillars','#7a6238'],near:['pillars','#5a4626'],deco:['gold','crate','torch','gold','pillar'],tile:'brick'},
 mirror:{far:['starry','#5a60b8'],mid:['pillars','#8c94dc'],near:['crystals','#6c74c8'],deco:['mirror','crystal','lamp','mirror'],tile:'crystal',ember:'#ffffff'},
 nest:{far:['mount','#8ca0b8'],mid:['cloudy','#b4c4d8'],near:['spires','#6c7c90'],deco:['egg','rock','bones','egg','dead'],tile:'rock'}
};
const MTH={town:'town',warrior_town:'fort',mage_town:'magic',archer_town:'wind',thief_town:'night',canyon:'desert',quarry:'lava',lakeside:'lake',cliff:'cliff',alley:'night',sewer:'cave',ironfort:'battle',volcano:'lava',skygarden:'sky',astraltower:'star',highland:'wind',skypeak:'snow',undercity:'ruin',abyss:'abyss',field1:'meadow',field2:'meadow',colosseum:'fort',mirrorhall:'mirror',stormnest:'nest',vault:'vault',golem:'ruin',forest:'forest'};
const thOf=id=>TH[MTH[id]]||TH.meadow;
/* 明るくはっきりした色に直す（sky=[下,上]） */
const PALN={town:[['#b48cc8','#141f5c'],'#9c94c4','#6c6494'],warrior_town:[['#ffb884','#4a4a8c'],'#c0986c','#8c6464'],mage_town:[['#a88cdc','#1c2068'],'#7c98e0','#4c4c88'],archer_town:[['#d8f0ff','#2c80e8'],'#90c840','#9c7850'],thief_town:[['#b498b8','#343a68'],'#8088a8','#54587c'],
 canyon:[['#ffe8b8','#80b8e4'],'#ecc070','#b8784c'],quarry:[['#ffb880','#944a54'],'#d87c50','#7c4440'],lakeside:[['#a8b4f0','#1c2c80'],'#4ca498','#4c5c8c'],cliff:[['#dceeff','#2c7ce4'],'#88bc50','#948474'],alley:[['#a894b0','#303458'],'#7c84a0','#50547a'],
 sewer:[['#5c8484','#20343c'],'#70a878','#506068'],ironfort:[['#f4d0ac','#8c7c98'],'#b8a068','#8c6854'],volcano:[['#ff9450','#5c2434'],'#c85438','#5a2c30'],skygarden:[['#f8fcff','#64b4f8'],'#7cdc90','#e4e4f4'],astraltower:[['#8478dc','#181848'],'#8c94f0','#4c4890'],
 highland:[['#dcf0ff','#2478e8'],'#9cd048','#a08058'],skypeak:[['#ffffff','#58acf4'],'#f4faff','#94acc8'],undercity:[['#84806c','#302e2c'],'#949870','#68604c'],abyss:[['#6c4c90','#180e2c'],'#9464cc','#483064'],field1:[['#d4ecff','#1c6ce4'],'#8cc83c','#a47c50'],field2:[['#ffc498','#3c54b0'],'#6ca848','#8c6848'],
 colosseum:[['#ffd49c','#7c5868'],'#d4b070','#a07454'],mirrorhall:[['#ccd4ff','#444498'],'#a4b0f4','#5c60a8'],stormnest:[['#dce8f4','#546c98'],'#b4c4cc','#788ca0'],vault:[['#8c7040','#342810'],'#d8b04c','#7c6034'],golem:[['#8c7ca0','#2c2c48'],'#989c84','#646058'],forest:[['#e4faf0','#4ca0b8'],'#4a9c50','#6c5444']};
for(const k in PALN)if(MAPS[k]){const q=PALN[k];Object.assign(MAPS[k],{sky:q[0],grass:q[1],dirt:q[2]});if(MAPS[k].dark)MAPS[k].dark*=.35}
for(const k in MAPS)MAPS[k].h+=26;// 足もとが下の枠にかくれないように
/* ----- 奥行きの層（横1600でくり返す） ----- */
const LW=1600,LH=760;
const HB=560;// 層の地平線
const RS=()=>Math.max(1,Math.min(1.6,S||1));
function layerCv(kind,col,seed,lvl,fog){return cvs(LW,LH,RS(),()=>{
 const r=rng(seed*97+lvl*1311+5),ink=tint(col,-.3),lt=tint(col,.2);
 const each=(n,fn)=>{for(let i=0;i<n;i++){const x=(i+.15+r()*.7)*LW/n,a=r(),b=r();for(const d of [-LW,0,LW]){const q=rng(Math.floor(a*9999)+i*31+3);if(x+d>-420&&x+d<LW+420)fn(x+d,a,b,q)}}};
 const ridge=(y,amp,f,c)=>{const k=2*Math.PI/LW;cx.beginPath();cx.moveTo(-4,LH);for(let x=-4;x<=LW+8;x+=8)cx.lineTo(x,y-Math.sin(x*k*f+seed)*amp-Math.sin(x*k*(f*2+1)+lvl)*amp*.4);cx.lineTo(LW+8,LH);cx.closePath();cx.fillStyle=c;cx.fill();cx.strokeStyle=tint(col,-.18);cx.lineWidth=2.5;cx.stroke()};
 const base=()=>ridge(HB,14,3,LG(HB-30,LH,lt,col));
 const y0=HB+8;
 if(kind==='hills'){ridge(HB-110,34,2,LG(HB-160,LH,tint(col,.42),tint(col,.2)));ridge(HB-40,30,3,LG(HB-90,LH,tint(col,.22),col));each(16,(x,a,b)=>S0.bush(x,HB-22-a*24,.5+b*.5,tint(col,-.04),tint(col,-.2)))}
 else if(kind==='mount'){each(7,(x,a)=>{const h=170+a*170,w=170+a*80;A(`M${x-w} ${LH}L${x-w*.4} ${HB-h*.5}L${x-w*.14} ${HB-h*.86}L${x} ${HB-h}L${x+w*.2} ${HB-h*.76}L${x+w*.45} ${HB-h*.4}L${x+w} ${LH}Z`,LG(HB-h,HB+60,tint(col,.12),tint(col,.4)),ink,2.5);A(`M${x-w*.21} ${HB-h*.76}L${x-w*.14} ${HB-h*.86}L${x} ${HB-h}L${x+w*.2} ${HB-h*.76}L${x+w*.1} ${HB-h*.7}L${x+w*.03} ${HB-h*.78}L${x-w*.07} ${HB-h*.69}Z`,tint(col,.68),null)});base()}
 else if(kind==='trees'){base();each(15,(x,a,b)=>S0.tree(x,y0+b*14,.85+a*.7,b<.5?col:tint(col,.1),ink));}
 else if(kind==='bushes'){base();each(12,(x,a)=>S0.tree(x,y0,.6+a*.5,tint(col,.08),ink));each(22,(x,a,b)=>S0.bush(x,y0+12,1.1+a*.8,b<.5?col:tint(col,.12),ink))}
 else if(kind==='bigtrees'){each(8,(x,a,b)=>{BX(x-20-a*12,-20,40+a*24,HB+60,4,tint(col,-.24),tint(col,-.45),3);puffs([[x-70,60+b*60,64],[x+66,50+b*70,66],[x,20+b*50,80],[x-20,120+b*60,48]],col,tint(col,-.35),3)});base();each(18,(x,a)=>S0.bush(x,y0+10,1.2+a*.9,tint(col,.08),ink))}
 else if(kind==='pines'){base();each(20,(x,a,b)=>S0.pine(x,y0+b*12,1+a*.9,b<.5?col:tint(col,.1),ink,seed%2?tint(col,.6):0))}
 else if(kind==='townfar'){base();each(12,(x,a,b,q)=>{const w=80+a*50,h=70+b*50,c=['#a89cc4','#9c94c0','#b4a4c4'][i3(q)],ro=['#3c4c90','#4a4488','#34548c'][i3(q)];BX(x-w/2,y0-h,w,h+10,3,c,'#4a4070',2.4);A(`M${x-w/2-12} ${y0-h+3}Q${x-w*.2} ${y0-h-44} ${x} ${y0-h-54}Q${x+w*.2} ${y0-h-44} ${x+w/2+12} ${y0-h+3}Z`,ro,'#4a4070',2.4);BX(x-w*.3,y0-h+20,16,18,3,'#ffdc80','#4a4070',2);BX(x+w*.12,y0-h+20,16,18,3,'#ffdc80','#4a4070',2)});each(12,(x,a)=>S0.tree(x,y0+10,.6+a*.4,'#4a7488','#34506c'))}
 else if(kind==='lumina'){ridge(HB-70,30,2,LG(HB-120,LH,tint(col,.18),col));each(3,(x,a)=>S0.arches(x+260,HB-46,1.1,tint(col,.34)));each(1,x=>{A(`M${x-330} ${LH}Q${x-190} ${HB-70} ${x-130} ${HB-96}H${x+130}Q${x+190} ${HB-70} ${x+330} ${LH}Z`,LG(HB-100,HB+60,tint(col,.2),col),ink,2.5);S0.cathedral(x,HB-92,1.12)});each(16,(x,a)=>S0.pine(x,HB+6,.6+a*.5,tint(col,-.12),ink))}
 else if(kind==='castles'){base();each(4,(x,a)=>S0.castle(x,y0,1.3+a*.5,tint(col,.12)));each(14,(x,a)=>S0.bush(x,y0+12,.9+a*.6,tint(col,-.08),ink))}
 else if(kind==='towers'){base();each(6,(x,a)=>S0.tower(x,y0,1+a*.8,tint(col,.12)));each(14,(x,a)=>S0.pine(x,y0+8,.6+a*.5,tint(col,-.14),ink))}
 else if(kind==='mills'){base();each(3,(x,a)=>S0.mill(x,y0,1.2+a*.5,'#e8806c'));each(12,(x,a)=>S0.tree(x,y0+8,.6+a*.5,col,ink))}
 else if(kind==='citys'){each(17,(x,a,b,q)=>S0.city(x,HB+40,(lvl?1.1:1.5)+a*.3,tint(col,a*.12),q));base()}
 else if(kind==='lamps'){base();each(7,x=>S0.lamp(x,y0+6,1.5,'#ffd880'));each(10,(x,a)=>S0.bush(x,y0+12,1+a*.6,tint(col,.05),ink))}
 else if(kind==='mesas'){each(6,(x,a)=>S0.mesa(x,HB+40,1.2+a*1.1,tint(col,a*.12)));base()}
 else if(kind==='rocks'){base();each(18,(x,a,b)=>S0.rock(x,y0+14,1.1+a*1.3,b<.5?col:tint(col,.12),ink))}
 else if(kind==='spires'){each(14,(x,a)=>S0.spire(x,HB+30,1.1+a*1.3,tint(col,a*.12),ink));base()}
 else if(kind==='lake'){each(12,(x,a)=>S0.pine(x,HB-70,.6+a*.5,mix(col,'#4a9a80',.6),ink));cx.fillStyle=LG(HB-80,LH,tint(col,.45),col);cx.fillRect(0,HB-76,LW,LH);each(40,(x,a,b)=>A(`M${x} ${HB-62+b*150}h${20+a*60}`,null,'rgba(255,255,255,.55)',2.4))}
 else if(kind==='cavern'){cx.fillStyle=LG(0,LH,tint(col,-.25),tint(col,.12));cx.fillRect(0,0,LW,LH);each(16,(x,a,b)=>{const w=40+a*50,h=90+b*190;A(`M${x-w} -4L${x-w*.3} ${h*.5}L${x} ${h}L${x+w*.35} ${h*.45}L${x+w} -4Z`,tint(col,-.3),tint(col,-.45),2.5)});each(26,(x,a,b)=>E(x,160+b*380,16+a*34,10+a*18,tint(col,.08),null));base()}
 else if(kind==='deads'){base();each(12,(x,a)=>S0.dead(x,y0+6,1+a*.8,tint(col,-.1),ink));each(10,(x,a)=>S0.rock(x,y0+12,.9+a,col,ink))}
 else if(kind==='isles'){each(6,(x,a,b)=>S0.isle(x,170+b*260,.8+a*.8,col))}
 else if(kind==='cloudy'){each(12,(x,a,b)=>S0.cloud(x,HB+20+b*50,1.3+a*1,col));cx.fillStyle=LG(HB+20,LH,col,mix(col,'#8ab0e0',.2));cx.fillRect(0,HB+50,LW,LH)}
 else if(kind==='starry'){each(130,(x,a,b)=>{cx.fillStyle=`rgba(255,255,255,${.35+a*.6})`;cx.beginPath();cx.arc(x,b*540,.8+a*1.6,0,7);cx.fill()});each(3,(x,a,b)=>{E(x,120+b*170,40+a*36,40+a*36,LG(80,330,tint(col,.45),tint(col,-.1)),ink,2.5);E(x,120+b*170,74+a*50,13,null,tint(col,.6),5,-.25)})}
 else if(kind==='pillars'){each(9,(x,a)=>{BX(x-26,30+a*150,52,LH,3,LG(0,LH,tint(col,.12),col),ink,3);BX(x-38,16+a*150,76,20,4,tint(col,.22),ink,3);for(const d of [-13,0,13])A(`M${x+d} ${46+a*150}V${LH}`,null,tint(col,-.12),3)});base()}
 else if(kind==='crystals'){base();each(14,(x,a)=>S0.crystal(x,y0+8,1.4+a*1.3,tint(col,.2)))}
 if(fog){cx.globalCompositeOperation='source-atop';cx.fillStyle=LG(90,LH-60,M.sky[0]+'00',M.sky[0]+fog);cx.fillRect(0,0,LW,LH);cx.globalCompositeOperation='source-over'}
})}
const i3=q=>Math.floor(q()*2.999);
let LAY={id:null};
function layers(){const vk=mapId+Math.ceil(VW)+'|'+RS();if(LAY.vk===vk)return LAY;const t=thOf(mapId),s=hash(mapId),n=MTH[mapId],indoor=/cave|ruin|abyss|vault/.test(n),nightly=/town|magic|night|lake|star|mirror/.test(n),dim=indoor||nightly;
 const L=LAY.id===mapId+RS()?LAY.L:['far','mid','near'].map((k,i)=>layerCv(t[k][0],t[k][1],s,i,['90','58',0][i]&&(dim?['48','2c'][i]:['90','58'][i])));
 const sky=cvs(Math.ceil(VW)+2,VH,RS(),()=>{cx.fillStyle=LG(0,VH,M.sky[1],mix(M.sky[1],M.sky[0],.55),M.sky[0]);cx.fillRect(0,0,VW+4,VH);
  if(nightly&&n!=='mirror'){const x=VW*.78,y=96;E(x,y,96,96,RG(x,y,96,'rgba(255,248,214,.5)','rgba(255,248,214,0)'),null);E(x,y,40,40,LG(y-40,y+40,'#ffffff','#e4e0f8'),null);for(const [u,v,r] of [[-12,-8,8],[10,6,11],[-6,16,5],[16,-16,5],[-22,8,4]])E(x+u,y+v,r,r*.9,'rgba(170,170,215,.4)',null)}
  else if(!dim&&n!=='lava'){E(VW*.8,86,150,150,RG(VW*.8,86,150,'rgba(255,252,224,.95)','rgba(255,252,224,0)'),null);E(VW*.8,86,34,34,'#fffbe2',null)}});
 return LAY={vk,id:mapId+RS(),L,t,sky,n,indoor,nightly}}
function drawBG(){
 const {L,t,sky,n,indoor,nightly}=layers(),tt=performance.now()/1000;cx.drawImage(sky,0,0,sky.lw,VH);
 if(nightly){cx.fillStyle='#fff';for(let i=0;i<60;i++){const x=(i*137.5-cam.x*.03)%VW,y=(i*71)%330;cx.globalAlpha=.35+.6*Math.abs(Math.sin(tt*.9+i));cx.fillRect((x+VW)%VW,y,i%6?2:3,i%6?2:3)}cx.globalAlpha=1}
 if(!indoor){const c=n==='lava'?'#7a4048':nightly?mix(M.sky[0],'#ffffff',.25):'#ffffff',k=cloudCv(c),sp=VW+420;if(nightly||n==='lava')cx.globalAlpha=.55;for(let i=0;i<6;i++){const s=.6+(i*37%10)/14,x=((i*397-cam.x*.08+tt*(5+i%3*3))%sp+sp)%sp-210,y=54+(i*83)%190;if(x<VW+100)cx.drawImage(k,x-90*s,y-60*s,190*s,110*s)}cx.globalAlpha=1}
 const top=Math.max(0,M.h-VH);
 L.forEach((im,i)=>{const k=[.1,.26,.5][i],up=[.06,.14,.26][i],y=Math.round((VH-LH+[70,95,130][i]+(top-cam.y)*up)*S)/S,ox=((-cam.x*k)%LW+LW)%LW;for(let x=ox-LW;x<VW;x+=LW)if(x+LW>0)cx.drawImage(im,Math.round(x*S)/S,y,LW,LH)});
 if(t.ember){cx.fillStyle=t.ember;for(let i=0;i<34;i++){const sp=9+i%5*6,dn=n==='snow'?-1:1,y=((i*97-dn*tt*sp)%VH+VH)%VH,x=((i*173+Math.sin(tt*.7+i)*26-cam.x*.35)%VW+VW)%VW;cx.globalAlpha=.35+.5*Math.abs(Math.sin(tt*1.4+i));cx.beginPath();cx.arc(x,y,1.4+i%3,0,7);cx.fill()}cx.globalAlpha=1}
}
const cloudC={};const cloudCv=c=>cloudC[c]||(cloudC[c]=cvs(190,110,1.5,()=>S0.cloud(92,62,1.15,c)));
/* ----- 地面と足場 ----- */
function dirtTex(w,h,r,t,flat){const d=M.dirt,k=tint(d,-.42);
 cx.fillStyle=LG(0,h,tint(d,.12),tint(d,-.16));cx.fillRect(0,0,w,h);
 if(t==='brick'){for(let y=12,j=0;y<h;y+=24,j++)for(let x=-(j%2)*24;x<w;x+=48){BX(x+1.5,y+1.5,45,21,4,tint(d,((x*7+y*13)%5-2)*.05+.06),k,1.8);A(`M${x+7} ${y+6}h30`,null,tint(d,.36),2)}}
 else{const n=Math.floor(w*h/1500);for(let i=0;i<n;i++){const x=16+r()*(w-32),y=26+r()*Math.max(4,h-34),a=6+r()*9;
  if(t==='crystal'&&i%3===0)A(`M${x} ${y-a}L${x+a*.6} ${y}L${x} ${y+a*.8}L${x-a*.6} ${y}Z`,tint(M.grass,.3),k,1.6);
  else if(t==='sky')E(x,y,a*1.3,a*.7,tint(d,.5),null);
  else{E(x,y,a,a*.7,tint(d,i%2?-.14:.2),tint(d,-.3),1.6);E(x-a*.25,y-a*.25,a*.4,a*.2,tint(d,.42),null)}}
  if(t==='lava')for(let i=0;i<w/90;i++){const x=20+r()*(w-60),y=34+r()*(h-50);A(`M${x} ${y}l12 7l10 -6l14 9`,null,'#ff9a3a',4);A(`M${x} ${y}l12 7l10 -6l14 9`,null,'#ffe680',1.6)}}}
/* 上の草・雪・石のふち。xをまたいで切れ目なくつながる */
function lip(x0,x1,y,t,wrap){const g=M.grass,k=tint(g,-.5),st=22,n=Math.round((x1-x0)/st),w=(x1-x0)/n,ex=wrap?2:0,jag=t==='brick'||t==='rock'||t==='lava';
 let d=`M${x0-ex*w} ${y-7}H${x1+ex*w}V${y+7}`;
 for(let i=n+ex;i>-ex;i--){const a=x0+i*w,m=((i%n)+n)%n;if(jag){const dp=[5,10,4,8][m%4];d+=`L${a-w*.3} ${y+7+dp}L${a-w} ${y+7}`}else{const dp=[9,15,7,12][m%4];d+=`Q${a-w*.08} ${y+7+dp} ${a-w*.5} ${y+7+dp*.9}Q${a-w*.94} ${y+7+dp*.8} ${a-w} ${y+7}`}}
 const p=new Path2D(d+'Z');cx.save();cx.translate(0,6);cx.fillStyle='rgba(40,20,30,.2)';cx.fill(p);cx.restore();
 cx.fillStyle=LG(y-8,y+20,tint(g,.18),tint(g,-.12));cx.fill(p);cx.strokeStyle=k;cx.lineWidth=2.4;cx.lineJoin='round';cx.stroke(p);
 cx.fillStyle=tint(g,.5);for(let i=0;i<n;i++){const a=x0+i*w+4;cx.beginPath();cx.roundRect(a,y-4,w*(i%3?.62:.3),3.4,2);cx.fill()}}
let TER={id:null};
function terrain(){if(TER.id===mapId)return TER;const t=thOf(mapId).tile,s=hash(mapId),gw=528,gh=M.h-M.ground+30;
 const ground=cvs(gw,gh+12,RS(),()=>{cx.translate(0,12);dirtTex(gw,gh,rng(s+3),t);lip(0,gw,0,t,1)});
 const plats=M.plats.map((p,i)=>cvs(p.w+32,72,RS(),()=>{cx.translate(16,14);const w=p.w,h=40;const d=`M0 0H${w}Q${w+3} 24 ${w-12} 34Q${w*.75} ${h+6} ${w*.5} ${h}Q${w*.25} ${h+8} 12 34Q-3 24 0 0Z`,P=new Path2D(d);cx.save();cx.clip(P);dirtTex(w,48,rng(s+i*77+11),t);cx.fillStyle=LG(18,46,'rgba(40,20,40,0)','rgba(40,20,40,.3)');cx.fillRect(0,0,w,48);cx.restore();cx.strokeStyle=tint(M.dirt,-.5);cx.lineWidth=2.6;cx.stroke(P);lip(-8,w+8,0,t)}));
 return TER={id:mapId,ground,plats,deco:decoList(s)}}
function decoList(s){const r=rng(s+41),D=thOf(mapId).deco,out=[],small=/daisy|rose|lav|flower|tulip|grass|shroom|rock|bush|berry|crystal/,busy=[...M.portals.map(p=>p.x),...(M.npcs||[]).map(n=>n[1]),...(M.houses||[]).map(h=>h.x+h.w/2)];
 const add=(x,y,on)=>{let k=D[Math.floor(r()*D.length)];if(on&&!small.test(k))k='grass';const sc=(on?.8:1)*(.85+r()*.4);out.push({k,x,y,s:sc,c:Math.floor(r()*5)})};
 for(let x=130;x<M.w-90;x+=70+r()*110)if(!busy.some(b=>Math.abs(b-x)<64)&&!(M.houses||[]).some(h=>x>h.x-20&&x<h.x+h.w+20))add(x,M.ground,0);
 for(const p of M.plats)for(let x=p.x+26;x<p.x+p.w-20;x+=80+r()*130)if(!M.ropes.some(q=>Math.abs(q.x-x)<24))add(x,p.y,1);
 return out}
const FLC=['#ffffff','#b48aff','#8ab4ff','#ffffff','#ff8aa4'];
const decoC={};
function decoCv(o){const key=mapId+o.k+o.c;if(decoC[key])return decoC[key];const g=M.grass,n=MTH[mapId],leaf=n==='fort'||n==='battle'?'#d0a048':n==='snow'?'#c8e4f0':mix(g,'#3fae5a',.35);
 return decoC[key]=cvs(200,190,1.5,()=>{cx.translate(100,150);const f=FLC[o.c];switch(o.k){
  case'tree':S0.tree(0,0,1.05,o.c===4&&n!=='forest'?'#ffb4cc':leaf);break;case'bush':S0.bush(0,0,1,leaf);break;case'berry':S0.berry(0,0,1,leaf);break;case'flower':for(const [a,b] of [[-13,.9],[0,1.1],[13,.8]])S0.flower(a,0,b,f);break;case'tulip':for(const [a,b] of [[-12,.9],[0,1.1],[12,.9]])S0.tulip(a,0,b,f==='#ffffff'?'#ffd24a':f);break;
  case'daisy':for(const [a,b] of [[-15,.85],[0,1.05],[14,.8]])S0.flower(a,0,b,f);S0.grass(5,1,.7,tint(g,-.1));break;case'rose':S0.rose(0,0,1,o.c===4?'#e04a60':'#ffffff');break;case'lav':S0.lav(0,0,1);S0.grass(-3,1,.6,tint(g,-.15));break;case'fountain':S0.fountain(0,0,1.1);break;case'grass':S0.grass(0,0,1,tint(g,.06));break;case'shroom':S0.shroom(-6,0,1,['#ff6a5a','#ffb03a','#6ab0ff','#c47aff','#ff8ab8'][o.c]);S0.shroom(16,0,.55,['#ff6a5a','#ffb03a','#6ab0ff','#c47aff','#ff8ab8'][o.c]);break;
  case'rock':S0.rock(0,0,1,mix(M.dirt,'#a8a4b0',.5));break;case'pine':S0.pine(0,0,1.05,'#4a9a7a');break;case'spine':S0.pine(0,0,1.05,'#6aaab0',INK,'#ffffff');break;case'dead':S0.dead(0,0,.95,'#94705c');break;
  case'crystal':S0.crystal(0,0,.8,n==='abyss'?'#b86aff':n==='snow'?'#9ae0ff':['#7ae0ff','#c48aff','#8affd0','#ff9ad8','#8ab0ff'][o.c]);break;case'lpool':S0.pool(0,0,1,'#ff7a2a');break;case'gpool':S0.pool(0,0,1,'#7acc5a');break;case'banner':S0.banner(0,0,1,['#a02c40','#34488c','#a02c40','#34488c','#6a3c94'][o.c]);break;
  case'egg':S0.egg(0,0,1,['#ffe680','#a8e0ff','#ffe680','#d8c4ff','#ffc8a8'][o.c]);break;case'pillar':S0.pillar(0,0,1,n==='vault'?'#d8b864':n==='sky'?'#f4f4fa':n==='star'?'#8c88d4':'#a8a48c');break;case'mirror':S0.mirror(0,0,1,'#a4b8ff');break;default:S0[o.k](0,0,1)}})}
/* ----- 家 ----- */
const houseC={};
function houseCv(h,i){const key=mapId+i;if(houseC[key])return houseC[key];const pad=70,W=h.w+pad*2,H=h.h+190;return houseC[key]=cvs(W,H,1.6,()=>{cx.translate(pad,H-6);const w=h.w,b=h.h,n=MTH[mapId],r=rng(hash(key)),dark=n==='night',lum=n==='town'||n==='magic',ro=lum?mix(h.c,'#34509c',.72):mix(h.c,dark?'#5a54a0':'#c86a5a',.4),wall=n==='fort'?'#d0bcb4':lum?'#d4c8e0':dark?'#a4a0bc':'#fff2d8',beam=dark||lum?'#5c4868':'#94603c';
  if(n!=='magic'){BX(w*.72,-b-88,26,60,3,'#c47e64',INK,2.6);BX(w*.72-5,-b-94,36,11,3,'#dc9a7c',INK,2.6)}
  BX(0,-b,w,b+2,6,LG(-b,0,tint(wall,.2),tint(wall,-.1)),INK,3);
  if(n==='fort'||dark){for(let k=0;k<12;k++)BX(8+r()*(w-46),-b+18+r()*(b-40),26,11,3,tint(wall,-.1),null)}
  BX(0,-18,w,20,3,mix(wall,'#8a8090',.45),INK,2.6);for(let x=12;x<w-10;x+=30)A(`M${x} -17V0`,null,'#6a6070',1.8);
  BX(-4,-b,12,b,3,beam,INK,2.6);BX(w-8,-b,12,b,3,beam,INK,2.6);BX(-4,-b*.98,w+8,11,3,beam,INK,2.6);
  const roof=n==='magic'?`M-26 ${-b+10}Q${w*.32} ${-b-30} ${w/2} ${-b-128}Q${w*.68} ${-b-30} ${w+26} ${-b+10}Q${w/2} ${-b+26} -26 ${-b+10}Z`:`M-28 ${-b+8}Q-4 ${-b-22} ${w*.16} ${-b-66}Q${w*.22} ${-b-78} ${w*.34} ${-b-78}H${w*.66}Q${w*.78} ${-b-78} ${w*.84} ${-b-66}Q${w+4} ${-b-22} ${w+28} ${-b+8}Q${w/2} ${-b+22} -28 ${-b+8}Z`,RP=new Path2D(roof);
  cx.fillStyle=LG(-b-90,-b+16,tint(ro,.2),tint(ro,-.14));cx.fill(RP);cx.save();cx.clip(RP);for(let j=0,y=-b-122;y<-b+24;y+=17,j++)for(let x=-36+(j%2)*12;x<w+36;x+=24){cx.beginPath();cx.arc(x,y,13,0,Math.PI);cx.strokeStyle=tint(ro,-.34);cx.lineWidth=2;cx.stroke();cx.beginPath();cx.arc(x,y,10,.5,1.5);cx.strokeStyle=tint(ro,.42);cx.lineWidth=2;cx.stroke()}cx.restore();cx.strokeStyle=INK;cx.lineWidth=3.2;cx.stroke(RP);
  if(n==='magic'){E(w/2,-b-132,9,9,'#ffd24a',INK,2.6);E(w/2,-b-46,15,15,'#ffe9a0',INK,2.8);A(`M${w/2-15} ${-b-46}h30M${w/2} ${-b-61}v30`,null,INK,2)}else{E(w/2,-b-40,14,14,'#ffe9a0',INK,2.8);A(`M${w/2-14} ${-b-40}h28M${w/2} ${-b-54}v28`,null,INK,2)}
  const dx=w/2-21;A(`M${dx} 0V-52Q${dx} -78 ${dx+21} -78Q${dx+42} -78 ${dx+42} -52V0Z`,mix(beam,'#7a3a2a',.35),INK,3);A(`M${dx+14} -2V-73M${dx+28} -2V-73`,null,tint(beam,-.35),2);E(dx+34,-34,3.4,3.4,'#ffd24a',INK,1.6);BX(dx-9,-7,60,9,3,'#b8aeb8',INK,2.4);
  for(const x of [w*.09,w*.91-40]){const y=-b*.72;E(x+20,y+21,50,50,RG(x+20,y+21,50,'rgba(255,214,120,.6)','rgba(255,200,100,0)'),null);BX(x,y,40,42,5,LG(y,y+42,'#fffbe0','#ffcc60'),INK,3);A(`M${x+20} ${y+1}V${y+41}M${x+1} ${y+20}H${x+39}`,null,INK,2.2);A(`M${x+6} ${y+14}L${x+14} ${y+5}`,null,'#fff',3);BX(x-5,y+40,50,11,3,beam,INK,2.4);for(const k of [2,14,26,38])E(x+k,y+38,5.4,5.4,FLC[(k/12+i)%5|0],INK,1.4)}
  A(`M${w/2-34} -86Q${w/2} -98 ${w/2+34} -86L${w/2+40} -72Q${w/2} -84 ${w/2-40} -72Z`,'#fff',INK,2.4);for(const k of [-26,-8,10])A(`M${w/2+k} -90L${w/2+k-2} -78L${w/2+k+9} -79L${w/2+k+9} -91Z`,ro,null)})}
function drawWorld(){
 const T=terrain(),x0=cam.x-120,x1=cam.x+VW+120;
 if(M.houses)M.houses.forEach((h,i)=>{if(h.x+h.w+70<x0||h.x-70>x1)return;const c=houseCv(h,i);cx.drawImage(c,h.x-70,M.ground-c.lh+6,c.lw,c.lh)});
 for(const o of T.deco)if(o.x>x0&&o.x<x1){const c=decoCv(o);cx.drawImage(c,o.x-100*o.s,o.y-6-150*o.s,200*o.s,190*o.s)}
 for(const r of M.ropes)if(r.x>x0&&r.x<x1){A(`M${r.x} ${r.t-10}V${r.b-4}`,null,'#5a3c22',8);A(`M${r.x} ${r.t-10}V${r.b-4}`,null,'#e4bc74',4.6);cx.strokeStyle='#a87838';cx.lineWidth=2;cx.beginPath();for(let y=r.t-6;y<r.b-10;y+=9){cx.moveTo(r.x-2.4,y);cx.lineTo(r.x+2.4,y+5)}cx.stroke();E(r.x,r.t-10,7,5,'#c89850','#5a3c22',2);E(r.x,r.b-6,5,6,'#c89850','#5a3c22',2)}
 M.plats.forEach((p,i)=>{if(p.x+p.w>x0&&p.x<x1){const c=T.plats[i];cx.drawImage(c,p.x-16,p.y-14,c.lw,c.lh)}});
 const g=T.ground;for(let x=Math.floor((cam.x-40)/g.lw)*g.lw;x<cam.x+VW+40;x+=g.lw)cx.drawImage(g,x,M.ground-12,g.lw+.5,g.lh);
 const tt=performance.now()/1000;
 for(const pt of M.portals)if(pt.x>x0-60&&pt.x<x1+60){const y=M.ground-8;cx.save();cx.translate(pt.x,y);
  E(0,2,44,10,RG(0,2,44,'rgba(150,230,255,.95)','rgba(90,170,255,0)'),null);
  cx.globalCompositeOperation='lighter';cx.fillStyle=LG(-124,0,'rgba(90,190,255,0)','rgba(110,200,255,.6)');cx.beginPath();cx.moveTo(-34,0);cx.quadraticCurveTo(-26,-70,-30,-124);cx.lineTo(30,-124);cx.quadraticCurveTo(26,-70,34,0);cx.fill();cx.globalCompositeOperation='source-over';
  for(let i=0;i<4;i++){const u=(tt*.45+i/4)%1;cx.globalAlpha=Math.sin(u*3.14)*.9;E(0,-8-u*98,30-u*8,8-u*2,null,i%2?'#ffffff':'#8ae0ff',3)}
  for(let i=0;i<9;i++){const u=(tt*.6+i*.37)%1,a=i*2.4+tt*1.6;cx.globalAlpha=1-u;cx.fillStyle=i%3?'#fff':'#fff0a0';cx.beginPath();cx.arc(Math.cos(a)*24,-6-u*112,2.6*(1-u)+.8,0,7);cx.fill()}
  cx.restore();label(pt.label,pt.x,y-122,'#fff');if(Math.abs(P.x-pt.x)<72)label('↑で移動',pt.x,y-141,'#ffe08a')}
}
