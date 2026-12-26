/* ===== v223 系譜ごとの飾り：戦乙女＝バラと羽 / 暗殺者＝黒い刃・黒い煙・赤い光 / パラディン＝天からの光・光の輪・金の羽 =====
   見た目だけ。当たる場所や威力には関係しない。小さなドット絵を先に作っておき、形ごとに使いまわす */
const LFX=[],LFK={},lfLn=id=>LFK[id]||0;
{const M={valkyrie:'v',assassin:'s',paladin:'p',hei2:'h',tsu2:'t',kaitou:'k'};for(const j in JOBS)if(JOBS[j].tier>1){const k=M[lineage(j)[2]];if(k)for(const s of JOBS[j].skills)if(!SK[s].uk)LFK[s]=k+JOBS[j].tier}}
const LFS={};function lfSpr(key,rows,pal,u=2){if(LFS[key])return LFS[key];const w=Math.max(...rows.map(r=>r.length)),c=document.createElement('canvas');c.width=w;c.height=rows.length;const x=c.getContext('2d');rows.forEach((r,j)=>[...r].forEach((q,i)=>{if(pal[q]){x.fillStyle=pal[q];x.fillRect(i,j,1,1)}}));c._u=u;return LFS[key]=c}
const LFP=[['#8a1238','#e23a68','#ff8aa8','#ffd0dc'],['#a83058','#ff7a9c','#ffb4c8','#fff0f4'],['#6a0a26','#b81c44','#e8486c','#ffa0b4'],['#b87a88','#ffe0e8','#ffffff','#ffffff']];
/* 花びら（向き3つ）・バラ・羽・黒い羽・金の羽 */
const PETR=[['..dd...','.dbbd..','dbccbd.','dbcwcbd','.dbccbd','..dbbd.','...dd..'],['.ddd...','dbbbdd.','dcwccbd','.dbbbd.','..ddd..'],['..d..','.dbd.','.dcd.','dbcd.','dcwd.','dbcd.','.dbd.','..d..']];
const FEAR=['.........dd','.......ddcd','.....ddcwcd','....dcwwcbd','...dcwwcbd.','..dcwwcbd..','..dcwcbbd..','.dcwcbbd...','.dcbbdd....','.dbdd......','d..........'];
const lfPal=p=>({d:p[0],b:p[1],c:p[2],w:p[3]});
const lfPet=(i,k)=>lfSpr('p'+i+k,PETR[k],lfPal(LFP[i])),lfRose=i=>{const K='r'+i;if(LFS[K])return LFS[K];const n=34,c=document.createElement('canvas');c.width=c.height=n;const x=c.getContext('2d',{willReadFrequently:true}),[d,b,l,w]=LFP[i];x.translate(17,17);const leaf=a=>{x.save();x.rotate(a);x.fillStyle='#1c5a34';x.beginPath();x.ellipse(0,-13,3.6,4.6,0,0,7);x.fill();x.fillStyle='#4aa85a';x.beginPath();x.ellipse(-.6,-13.4,2.2,3.4,0,0,7);x.fill();x.restore()};leaf(.6);leaf(2.7);leaf(4.6);const pt=(a,R,s,f)=>{x.save();x.rotate(a);x.fillStyle=d;x.beginPath();x.moveTo(0,1);x.bezierCurveTo(-s*1.5,-R*.35,-s*1.25,-R-1.2,-s*.2,-R*.93);x.bezierCurveTo(s*1.1,-R-1.6,s*1.6,-R*.4,0,1);x.fill();x.fillStyle=f;x.beginPath();x.moveTo(0,0);x.bezierCurveTo(-s*1.2,-R*.35,-s,-R*.98,-s*.2,-R*.82);x.bezierCurveTo(s*.8,-R*1.02,s*1.2,-R*.4,0,0);x.fill();x.restore()};for(let j=0;j<5;j++)pt(j*1.257,13.4,6.6,b);for(let j=0;j<5;j++)pt(j*1.257+.63,9.6,5,l);for(let j=0;j<3;j++)pt(j*2.094+.2,6,3.6,b);x.strokeStyle=d;x.lineWidth=1.2;x.beginPath();for(let a=0;a<8;a+=.3)x.lineTo(Math.cos(a)*a*.42,Math.sin(a)*a*.42);x.stroke();x.fillStyle=w;for(const[X,Y]of[[-8,-7],[-6,-9],[5,-9],[-3,-4]])x.fillRect(X,Y,2,1);const im=x.getImageData(0,0,n,n),q=im.data;for(let j=0;j<q.length;j+=4){if(q[j+3]<120)q[j+3]=0;else{q[j+3]=255;for(let z=0;z<3;z++)q[j+z]=Math.min(255,Math.round(q[j+z]/28)*28)}}x.setTransform(1,0,0,1,0,0);x.putImageData(im,0,0);return LFS[K]=c},FEP={w:['#a8a0c0','#dcd8f0','#f8f6ff','#ffffff'],k:['#0a0612','#1c1230','#3a2450','#7a3a5a'],g:['#c08a20','#f4c850','#fff0a8','#ffffff']},lfFea=q=>lfSpr('f'+q,FEAR,lfPal(FEP[q]));
/* 粒を1つ足す。s＝大きさ sw＝ゆれ g＝落ちる速さ */
function lfAdd(o){if(LFX.length>260)LFX.shift();LFX.push({t:0,L:1.4,s:1,r:Math.random()*6.283,vr:(Math.random()-.5)*5,sw:0,ph:Math.random()*6.283,g:0,dr:1.6,vx:0,vy:0,dl:0,...o})}
const rnd=(a,b)=>a+Math.random()*(b-a);
function lineFx(id,x,y,d,sk,rem){const K=lfLn(id);if(!K||(rem?OPT.fxOther:OPT.fxMe)<=0)return;const ty=K[0],t=+K.slice(1),buff=/buff|guard/.test(sk.t),mv=sk.t==='mv',big=sk.ult?2.2:1,q=OPT.ptc===0?.5:1;
 const r=mv||buff?90:sk.t==='proj'?420:(sk.t==='dash'?(sk.dist||0)+r0(sk)*.5:r0(sk)),x0=buff?x-80:x-d*(sk.bk||0),x1=buff?x+80:x+d*r,l=Math.min(x0,x1),w=Math.abs(x1-x0),h=Math.min(720,sk.h||120);
 const T=buff||mv?[]:(rem?mobs:tg()).filter(m=>!m.dying&&!m.dead&&m.x>l-30&&m.x<l+w+30&&m.y>y-h&&m.y-m.d.h<y+20).slice(0,sk.n===1?1:8);
 const n=Math.round((mv?8:buff?16:12+t*1.6)*big*q*(mv||buff?1:Math.max(.7,Math.min(2,w*h/150000)))),o=rem?1:0;
 if(ty==='v'){const X=x,Y=y-46;
  for(let i=0;i<n;i++){/* うずを巻いて舞い上がり、ゆれながら落ちる花びら */const a=i/n*6.283,v=rnd(120,330);lfAdd({k:'pet',i:i%7===6?3:(i+t)%3,p:i%3,x:i%2?rnd(l,l+w):X+Math.cos(a)*24,y:i%2?rnd(y-h*.8,y-8):Y+Math.sin(a)*24,vx:Math.cos(a)*v+d*70,vy:Math.sin(a)*v*.7-90,g:120,sw:34,L:rnd(1.1,2),s:rnd(.8,1.25),dl:i%2?rnd(0,.18):0,o})}
  for(let i=0;i<n*.5;i++)lfAdd({k:'fea',c:'w',x:rnd(l,l+w),y:rnd(y-h*.95,y-h*.3),vx:rnd(-50,50),vy:rnd(-120,-20),g:75,sw:46,vr:rnd(-1.2,1.2),L:rnd(1.3,2.3),s:rnd(.75,1.25),dl:rnd(0,.22),o});
  T.forEach((m,i)=>{const my=m.y-m.d.h*.5;lfAdd({k:'rose',i:i%3,x:m.x+rnd(-14,14),y:my+rnd(-12,12),L:.62,s:(sk.n===1||sk.bs?1.7:1)+t*.03,vr:1.4,dl:.08+i*.03,o,burst:sk.bs?14:5})});
  if(sk.ult)for(let i=0;i<7;i++)lfAdd({k:'rose',i:i%3,x:l+w*(i+.5)/7,y:y-60-(i%3)*56,L:1,s:2.1,vr:.8,dl:.1+i*.09,o,burst:9})}
 else if(ty==='k'){/* 怪盗：トランプが範囲いっぱいに舞い、宝石と金の光が散る。むらさきの煙から出てくる */
  const N=Math.ceil(n*1.1);for(let i=0;i<N;i++){const u=(i+.5)/N,a=rnd(-2.6,-.5);lfAdd({k:'crd',c:i%4,x:l+w*u+rnd(-14,14),y:y-8-h*((i*.618)%1)*.92,vx:Math.cos(a)*rnd(30,130),vy:Math.sin(a)*rnd(30,130),g:130,sw:26,vr:rnd(-5,5),L:rnd(.8,1.5),s:rnd(.85,1.25),dl:rnd(0,.2),o})}
  for(let i=0;i<n*.7;i++)lfAdd({k:'gem',c:i%5,x:l+w*((i*.618+.3)%1),y:y-10-h*rnd(0,.95),vx:rnd(-70,70),vy:rnd(-160,-20),g:300,L:rnd(.6,1.2),s:rnd(.8,1.4),vr:0,r:0,dl:rnd(0,.26),o});
  if(!mv)for(const q of[0,1])lfAdd({k:'psm',x:q?l+w-20:l+20,y:y-20,vx:q?-30:30,vy:-20,L:.55,s:1.1,vr:0,dl:q*.05,o});
  T.forEach((m,i)=>{for(let j=0;j<(sk.bs?6:2);j++){const a=j*1.05+i;lfAdd({k:'crd',c:(i+j)%4,x:m.x+Math.cos(a)*50,y:m.y-m.d.h*.5+Math.sin(a)*42,vx:-Math.cos(a)*330,vy:-Math.sin(a)*280,dr:4,r:a+1.571,vr:0,L:.36,s:1.2,dl:j*.035,o})}});
  if(sk.ult)for(let i=0;i<9;i++)lfAdd({k:'crd',c:i%4,x:l+w*(i+.5)/9,y:y-120-(i%3)*60,vx:0,vy:-30,g:60,L:1.3,s:3,vr:rnd(-1.4,1.4),dl:.1+i*.07,o})}
 else if(ty==='h'){if(HEIB.test(id)||buff||mv)return;/* 兵団：折れた刃のかけらと、ワイヤーの細い線、白いガスだけ */
  for(let i=0;i<n*.8;i++){const a=rnd(-2.7,-.4);lfAdd({k:'bld',x:rnd(l,l+w),y:y-rnd(4,h*.97),vx:Math.cos(a)*rnd(160,420),vy:Math.sin(a)*rnd(160,420),g:420,vr:rnd(-14,14),L:rnd(.5,1),s:rnd(.6,1.1),dl:rnd(0,.16),o})}
  for(let i=0;i<4+t*.5;i++)lfAdd({k:'wir',x:l+w*Math.random(),y:y-rnd(20,h*.96),r:rnd(-.5,.5),vr:0,L:.26,s:rnd(.8,1.3)*(1+t*.05),dl:rnd(0,.2),o})}
 else if(ty==='t'){if(mv||buff)return;/* 飛剣士：剣から散る、細かい光のかけら */for(let i=0;i<n*.8;i++)lfAdd({k:'gls',c:i%3,x:rnd(l,l+w),y:y-rnd(4,h*.97),vx:rnd(-120,120)+d*70,vy:rnd(-230,-40),g:260,L:rnd(.5,1.1),s:rnd(.7,1.5),vr:rnd(-9,9),dl:rnd(0,.2),o})}
 else if(ty==='s'){/* 黒い刃の三日月、地面をはう黒い煙、カラスの羽、赤い光 */
  for(let i=0;i<n*.55;i++)lfAdd({k:'smk',x:rnd(l,l+w),y:y-rnd(0,h*.9),vx:rnd(-40,40)+d*30,vy:rnd(-90,-20),L:rnd(.6,1.15),s:rnd(.8,1.6),dl:rnd(0,.16),o});
  for(let i=0;i<n*.4;i++)lfAdd({k:'fea',c:'k',x:rnd(l,l+w),y:rnd(y-h*.9,y-20),vx:rnd(-90,90)+d*60,vy:rnd(-150,-30),g:110,sw:38,L:rnd(.9,1.7),s:rnd(.8,1.2),dl:rnd(0,.15),o});
  for(let i=0;i<n*.5;i++)lfAdd({k:'emb',x:rnd(l,l+w),y:y-rnd(0,h*.97),vx:rnd(-60,60),vy:rnd(-160,-40),L:rnd(.5,1.1),s:rnd(.7,1.4),dl:rnd(0,.2),o});
  T.forEach((m,i)=>{const my=m.y-m.d.h*.5;for(let j=0;j<(sk.n===1||sk.bs?5:2);j++)lfAdd({k:'cut',x:m.x+rnd(-10,10),y:my+rnd(-14,14),r:(j%2?-.7:.7)+rnd(-.35,.35)+j*.5,vr:0,L:.34,s:(sk.n===1||sk.bs?1.5:1)+t*.045,dl:.03+i*.03+j*.06,o})});
  if(sk.ult)for(let i=0;i<9;i++)lfAdd({k:'cut',x:l+w*(i+.5)/9,y:y-90-(i%3)*40,r:i%2?.55:-.55,vr:0,L:.5,s:3,dl:.15+i*.08,o})}
 else{/* 天からの光の柱、頭の上の光の輪、立ちのぼる金の羽と光のつぶ */
  const S=T.length?T.map(m=>[m.x,m.y,m.d.w]):buff||mv?[[x,y,60]]:[[l+w*.5,y,80]];S.slice(0,sk.ult?8:5).forEach((m,i)=>lfAdd({k:'ray',x:m[0],y:m[1],r:0,vr:0,L:sk.ult?1.3:.7,s:(.75+t*.05)*(sk.bs?1.5:1),dl:.04+i*.05,o}));
  lfAdd({k:'halo',x,y:y-104,r:0,vr:0,L:sk.ult?1.8:.8,s:.8+t*.05,f:o?0:1,o});if(!mv&&!o)lfAdd({k:'wng',x,y:y-46,r:0,vr:0,L:sk.ult?1.8:.75,s:.8+t*.055,f:1,o});
  for(let i=0;i<n*.55;i++)lfAdd({k:'fea',c:i%3?'g':'w',x:rnd(l,l+w),y:rnd(y-h,y-h*.4),vx:rnd(-30,30),vy:rnd(-50,10),g:60,sw:40,vr:rnd(-1,1),L:rnd(1.2,2.1),s:rnd(.75,1.15),dl:rnd(0,.25),o});
  for(let i=0;i<n;i++)lfAdd({k:'str',x:rnd(l,l+w),y:y-rnd(0,h*.97),vx:0,vy:rnd(-150,-50),dr:.4,L:rnd(.7,1.5),s:rnd(.6,1.5),r:0,vr:0,dl:rnd(0,.35),o})}}
const r0=s=>s.r||110;
/* ドットの丸・十字 */
const lfDot=(x,y,s,c)=>{cx.fillStyle=c;cx.fillRect(Math.round(x-s/2),Math.round(y-s/2),s,s)};
const lfDisc=(r,cs)=>{const k='d'+r+cs.join();if(LFS[k])return LFS[k];const n=r*2+1,c=document.createElement('canvas');c.width=c.height=n;const x=c.getContext('2d');for(let j=0;j<n;j++)for(let i=0;i<n;i++){const q=Math.hypot(i-r,j-r)/(r+.3)+((i+j)&1)*.1;if(q<=1){x.fillStyle=cs[Math.min(cs.length-1,Math.floor(q*cs.length))];x.fillRect(i,j,1,1)}}return LFS[k]=c};
const lfImg=(g,u,al)=>{cx.globalAlpha=al;cx.imageSmoothingEnabled=false;cx.drawImage(g,-g.width*u/2,-g.height*u/2,g.width*u,g.height*u)};
const lfSmk=f=>{const K='smk'+f;if(LFS[K])return LFS[K];const n=30,c=document.createElement('canvas');c.width=c.height=n;const x=c.getContext('2d'),B=[[13,16,8],[19,12,6.5],[9,10,5],[20,20,5],[13,7,4]],C=['#0a0512','#150a22','#241236','#3c1a46'];for(let j=0;j<n;j++)for(let i=0;i<n;i++){let q=9;for(const[X,Y,R]of B)q=Math.min(q,Math.hypot(i-X,j-Y)/(R*(1-f*.06)));const e=(((i*7+j*13)%5)/5+((i+j)&1)*.5)*(.22+f*.2);if(q+e<1){x.fillStyle=C[Math.min(3,Math.floor((q+e*.6)*4))];x.fillRect(i,j,1,1)}}return LFS[K]=c};
/* トランプ（スペード・ハート・クラブ・ダイヤ・うら）と宝石 */
const PIPS=[['...x...','..xxx..','.xxxxx.','xxxxxxx','xxxxxxx','.xxxxx.','...x...','..xxx..'],['.xx.xx.','xxxxxxx','xxxxxxx','.xxxxx.','..xxx..','...x...'],['..xxx..','..xxx..','xxxxxxx','xxxxxxx','.x.x.x.','...x...','..xxx..'],['...x...','..xxx..','.xxxxx.','xxxxxxx','.xxxxx.','..xxx..','...x...']];
const lfCard=i=>{const K='card'+i;if(LFS[K])return LFS[K];const c=document.createElement('canvas');c.width=13;c.height=18;const x=c.getContext('2d'),F=(q,a,b,w,h)=>{x.fillStyle=q;x.fillRect(a,b,w,h)};F('#2a1a44',1,0,11,18);F('#2a1a44',0,1,13,16);if(i<4){F('#fffdf4',1,1,11,16);const q=i%2?'#e02a4a':'#2a2440';PIPS[i].forEach((r,j)=>[...r].forEach((v,k)=>{if(v==='x')F(q,3+k,5+j,1,1)}));F(q,2,2,2,2);F(q,9,14,2,2)}else{F('#7a3ac8',1,1,11,16);F('#ffd86a',2,2,9,1);F('#ffd86a',2,15,9,1);F('#ffd86a',2,2,1,14);F('#ffd86a',10,2,1,14);for(let j=0;j<5;j++)F('#c89aff',4+(j%2)*3,4+j*2,2,2)}return LFS[K]=c};
const GMC=[['#8a1238','#ff4a78','#ffc0d0'],['#12408a','#4a9aff','#c8e4ff'],['#0e6a4a','#3ad89a','#c8ffe4'],['#8a5a10','#ffc83a','#fff4c0'],['#4a1a8a','#a86aff','#e8d0ff']],lfGem=i=>lfSpr('gem'+i,['.dddddd.','dbwwbbbd','dwbbbbbd','dddddddd','.dbwbbd.','..dbbd..','...dd...'],{d:GMC[i][0],b:GMC[i][1],w:GMC[i][2]});
/* v228 職業ごとの小さな絵。当たる範囲のすみからすみまで、上も後ろも同じように飛ばす */
const PAT={
majokko:{g:-40,sw:30,p:[['.xx.xx.','xwxxxxx','xxxxxxx','.xxxxx.','..xxx..','...x...'],['...x...','..xxx..','xxxwxxx','.xxxxx.','.xx.xx.','xx...xx']],c:['#ff7ab8','#ffd86a','#8ae0ff']},
shoukan:{g:-20,vr:.6,p:[['.x..x..','xx.xx.x','xx.xx.xx','......xx','..xxx...','.xxxxx..','.xxxxx..','..x.x...']],c:['#a8e87a','#ffd08a','#8ad8f0']},
sage:{g:-60,vr:2,p:[['...x...','..xwx..','..xwx..','.xwxxx.','.xwxxx.','..xxx..','..xxx..','...x...'],['...x...','..xx...','..xxx..','.xxwx..','.xwwxx.','.xwwxx.','..xxx..']],c:['#8ad8ff','#ff9a5a','#c8a0ff']},
hoshiyomi:{g:0,vr:0,p:[['...x...','...x...','..xwx..','xxwwwxx','..xwx..','...x...','...x...'],['.x.','xwx','.x.']],c:['#ffe98a','#b8c8ff','#ffffff']},
bishop:{g:-50,vr:0,sw:16,p:[['..xxx..','.xwwwx.','xwwwwwx','xwwwwwx','xwwwwwx','.xwwwx.','..xxx..'],['...x...','..xwx..','..xwx..','.xwwwx.','.xwwwx.','xxxxxxx','...x...']],c:['#ffe8a0','#c8f0ff','#ffffff']},
sniper:{g:120,vr:3,p:[['.......x','.....xxx','...xxwx.','..xwwx..','.xwwx...','xxxx....','x.x.....'],['xx...','.wxx.','..wwx','.wxx.','xx...']],c:['#ffb05a','#e8d8b8','#ff7a5a']},
spiritarcher:{g:50,sw:40,p:[['....xx.','..xxwx.','.xxwxx.','xxwxxx.','xwxxx..','xxxx...','x......'],['.x.','xwx','.x.']],c:['#7ae08a','#c8ff9a','#ffe98a']},
karakuri:{g:260,vr:5,p:[['..x.x..','.xxxxx.','xxx.xxx','.x...x.','xxx.xxx','.xxxxx.','..x.x..'],['xxxxx','xwwwx','.xwx.','.xwx.','.xxx.']],c:['#e0a04a','#b8c4d4','#ffd86a']},
makyu:{g:0,vr:1.5,p:[['..xxx..','.xxw...','xxw....','xxw....','xxw....','.xxw...','..xxx..'],['...x...','..xx...','..xxx..','.xxwx..','.xxwxx.','xxxwxxx']],c:['#b8a0ff','#8ae0c0','#ffe0f0']},
entertainer:{g:180,vr:8,sw:24,p:[['xxxx','xwwx','xxxx'],['.xxx.','xwxxx','xxxxx','xxxxx','.xxx.','..x..'],['...x...','..xxx..','xxxwxxx','.xxxxx.','.xx.xx.']],c:['#ff6a8a','#5ad0ff','#ffd84a','#8ae86a']},
kensei:{g:60,sw:44,p:[['..x.x..','.xx.xx.','xxxwxxx','xxwwwxx','.xxxxx.','..xxx..'],['.xx.','xxwx','xwxx','.xx.']],c:['#ffb0cc','#ffd0e0','#ffffff']},
ryu2:{g:160,vr:3,p:[['...x...','..xwx..','.xwwxx.','xwwxxxx','xwxxxxx','.xxxxx.','..xxx..','...x...']],c:['#5ab8ff','#8ae0ff','#ffd08a']},
ank2:{g:240,vr:0,p:[['...x...','...x...','..xxx..','.xxwxx.','.xwxxx.','.xxxxx.','..xxx..'],['...x...','.x.x.x.','xxxwxxx','.xwwwx.','xxxwxxx','.x.x.x.','...x...']],c:['#c81e3c','#7a1a3a','#ff5a6a']},
mas2:{g:300,vr:6,p:[['xxxxxxx','xwwwwxx','xwxxxxx','.xxxxx.','..xxx..'],['.xxx.','xwxxx','xx.xx','xxxxx','.xxx.']],c:['#a8b8d4','#ffb04a','#8ae0ff']},
uta2:{g:-50,vr:.6,sw:30,p:[['...xx..','...xxx.','...x.xx','...x..x','...x...','.xxx...','xxwx...','xxxx...','.xx....'],['..xxxxxx','..x....x','..x....x','..x....x','.xx...xx','xxx..xxx','xx...xx.']],c:['#8ad8ff','#ffd86a','#ff9ac8']},
nui2:{g:200,vr:4,p:[['..xxx..','.xwwxx.','xw.x.xx','xwxxxxx','xx.x.xx','.xxxxx.','..xxx..'],['xx...xx','xxx.xxx','xxxwxxx','xxx.xxx','xx...xx']],c:['#ff9ab8','#8ad0ff','#ffe08a','#b8e88a']},
nin2:{g:90,vr:7,sw:20,p:[['...x...','...xx..','x..wx..','xxw.wxx','..xw..x','..xx...','...x...'],['...x...','..xwx..','..xwx..','..xwx..','...x...','..xxx..','...x...','...x...']],c:['#a8b8d8','#8ae08a','#c8d8ff']}};
const LFG={};for(const j in JOBS)if(JOBS[j].tier>1){const L=lineage(j)[2];if(PAT[L])for(const s of JOBS[j].skills)if(!SK[s].uk)LFG[s]=[L,JOBS[j].tier]}
const lfEdge=(K,g)=>{if(LFS[K])return LFS[K];const c=document.createElement('canvas');c.width=g.width+2;c.height=g.height+2;const x=c.getContext('2d');for(const[a,b]of[[0,1],[2,1],[1,0],[1,2]])x.drawImage(g,a,b);x.globalCompositeOperation='source-in';x.fillStyle='#241c38';x.fillRect(0,0,c.width,c.height);x.globalCompositeOperation='source-over';x.drawImage(g,1,1);return LFS[K]=c};
const lfPat=(L,i)=>{const Q=PAT[L],n=Q.c.length,c=Q.c[i%n];const K='pt'+L+i;return LFS[K+'e']||lfEdge(K+'e',lfSpr(K,Q.p[Math.floor(i/n)%Q.p.length],{x:c,w:tint(c,.6)}))};
/* ふちどり：どの背景でも見えるように、うしろに暗い色 */
function rangeFx(id,x,y,d,sk,rem){const g=LFG[id];if(!g||!/^(melee|zone|dash)$/.test(sk.t)||(sk.n===1&&!sk.ult)||(rem?OPT.fxOther:OPT.fxMe)<=0)return;const[L,t]=g,Q=PAT[L],R=sk.t==='dash'?(sk.dist||0)+r0(sk)*.5:r0(sk),a=x-d*(sk.bk||0),b=x+d*R,l=Math.min(a,b)+8,w=Math.abs(b-a)-16,h=Math.min(720,(sk.h||120)),o=rem?1:0,n=Math.round(Math.max(9,Math.min(46,(7+w*h/9000)*(sk.ult?1.5:1)))*(rem?.6:1)),m=Q.p.length*Q.c.length;
 for(let i=0;i<n;i++){const u=(i+.5)/n,v=(i*.6180+.13)%1;lfAdd({k:'pat',c:L,i:(i*7+(Math.random()*3|0))%m,x:l+w*u,y:y-10-(h-20)*v,vx:rnd(-45,45)+d*20,vy:rnd(-70,10),g:Q.g,sw:Q.sw||0,vr:Q.vr===undefined?rnd(-3,3):rnd(-1,1)*Q.vr,r:Q.vr===0?0:rnd(-.6,.6),L:rnd(.6,1.05),s:rnd(.85,1.2)*(1+t*.035),dl:.02+Math.abs(l+w*u-x)/Math.max(200,w)*.16+rnd(0,.05),o})}}
/* 三日月の刃：外は赤むらさき、中は黒 */
function lfCut(k,s){const u=eo(Math.min(1,k*2.2)),L=92*s,W=17*s*(k>.45?1-(k-.45)/.55:1);for(const[z,w,c]of[[1.06,W+7,'#c81e4a'],[1.02,W+3,'#5a1a86'],[1,W,'#08040e']]){cx.fillStyle=c;cx.beginPath();cx.moveTo(-L*z,0);cx.quadraticCurveTo(L*(u*1.2-1),-w*1.5,L*(2*u-1)*z,0);cx.quadraticCurveTo(L*(u*1.2-1),w*.1,-L*z,0);cx.fill()}cx.fillStyle='#ff8aa0';cx.fillRect(L*(2*u-1)-4,-2,8,4)}
function lfDraw(dt){if(!LFX.length)return;const N=performance.now()/1000;cx.save();for(let i=LFX.length;i--;){const p=LFX[i];if((p.dl-=dt)>0)continue;p.t+=dt;if(p.t>=p.L){LFX.splice(i,1);continue}
  const f=Math.exp(-p.dr*dt);p.vx*=f;p.vy=p.vy*f+p.g*dt*p.dr*.75;p.x+=p.vx*dt+(p.sw?Math.cos(N*3.2+p.ph)*p.sw*dt:0);p.y+=p.vy*dt;p.r+=p.vr*dt;
  if(p.burst&&p.t>p.L*.55){const n=p.burst;p.burst=0;for(let j=0;j<n;j++){const a=j/n*6.283;lfAdd({k:'pet',i:p.i,p:j%3,x:p.x,y:p.y,vx:Math.cos(a)*rnd(90,240),vy:Math.sin(a)*rnd(70,190)-50,g:120,sw:32,L:rnd(.8,1.5),s:rnd(.8,1.15),o:p.o})}}
  if(p.x<cam.x-300||p.x>cam.x+VW+300)continue;const k=p.t/p.L,A=(p.o?OPT.fxOther:OPT.fxMe),al=Math.min(1,A)*Math.min(1,p.t*14)*(k>.7?(1-k)/.3:1);cx.save();if(p.f){p.x+=(P.x-p.x)*1;p.y+=(P.y-(p.k==='halo'?104:46)-p.y)*1}cx.translate(Math.round(p.x),Math.round(p.y));
  switch(p.k){
  case'pet':{const g=lfPet(p.i,(p.p+Math.floor(p.t*6+p.ph))%3);cx.rotate(Math.round(p.r*4)/4);lfImg(g,2*p.s,al);break}
  case'fea':cx.rotate(Math.round((p.r*.3+Math.sin(N*2.4+p.ph)*.55)*8)/8);lfImg(lfFea(p.c),2*p.s,al);break;
  case'rose':{const u=k<.35?eo(k/.35):1+(k-.35)*.25;cx.rotate(p.r*.12);lfImg(lfRose(p.i),Math.max(1,1.7*p.s*u),al);break}
  case'smk':cx.rotate(Math.round(p.ph*2)*.785);lfImg(lfSmk(Math.min(3,Math.floor(k*4))),2.4*p.s*(.8+k*.7),al*.66);break;
  case'emb':{const z=Math.max(2,Math.round(4*p.s*(1-k*.5)));cx.globalAlpha=al;lfDot(0,0,z+4,'#6a0a2a');lfDot(0,0,z,Math.sin(N*20+p.ph)>0?'#ff3a5a':'#ff9aa8');break}
  case'swd':tsPut(p.c,0,0,p.r,p.s,al);break;
  case'pat':{cx.rotate(Math.round(p.r*4)/4);lfImg(lfPat(p.c,p.i),(PAT[p.c].u||2)*p.s,al);break}
  case'crd':{const g=lfCard(p.c),f=Math.cos(p.t*9+p.ph);cx.rotate(Math.round(p.r*6)/6);cx.scale(Math.abs(f)<.18?.18:Math.abs(f),1);lfImg(f>-.35?g:lfCard(4),2*p.s,al);break}
  case'gem':lfImg(lfGem(p.c),2*p.s,al*(Math.sin(N*14+p.ph)>-.5?1:.6));break;
  case'psm':lfImg(lfDisc(9,['#e8d0ff','#b888f0','#7a4ac8']),3.2*p.s*(.6+k*.9),al*.5);break;
  case'gls':{cx.rotate(p.r);const z=Math.round(5*p.s);cx.globalAlpha=al*(Math.sin(N*16+p.ph)>-.4?1:.45);cx.fillStyle=['#8ac8ff','#c8a8ff','#ffe08a'][p.c];cx.fillRect(-2,-z-1,4,z*2+2);cx.fillStyle='#ffffff';cx.fillRect(-1,-z,2,z*2);break}
  case'bld':cx.rotate(p.r);cx.scale(p.s,p.s);cx.globalAlpha=al;cx.fillStyle='#22303c';cx.fillRect(-13,-6,26,12);cx.fillStyle='#e4eef6';cx.fillRect(-11,-4,22,4);cx.fillStyle='#8aa8c0';cx.fillRect(-11,0,22,4);cx.fillStyle='#22303c';cx.fillRect(-1,-4,2,8);break;
  case'wir':{cx.rotate(p.r);const L=130*p.s,u=eo(Math.min(1,k*2.4)),v=Math.max(0,k*1.7-.7);cx.globalAlpha=al;for(const[w,c]of[[5,'#5ac0f0'],[2,'#ffffff']]){cx.fillStyle=c;cx.fillRect(-L+2*L*v,-w/2,2*L*(u-v),w)}break}
  case'cut':cx.rotate(p.r);cx.globalAlpha=al;lfCut(k,p.s);break;
  case'ray':{const w=36*p.s*(k<.2?k/.2:k>.6?(1-k)/.4:1),H=430;cx.globalCompositeOperation='lighter';for(const[z,c,a]of[[1.7,'#ffb83a',.16],[1.1,'#ffdc7a',.26],[.5,'#fff6d0',.42],[.16,'#ffffff',.62]]){cx.globalAlpha=al*a;cx.fillStyle=c;const q=Math.max(1,Math.round(w*z/2)*2);cx.beginPath();cx.moveTo(-q*.32,-H);cx.lineTo(q*.32,-H);cx.lineTo(q*.5,0);cx.lineTo(-q*.5,0);cx.fill()}cx.globalAlpha=al*.6;for(let j=0;j<5;j++){const y=-((p.t*260+j*83)%H);lfDot(Math.sin(j*2.4)*w*.4,y,4,'#ffffff')}break}
  case'halo':{const w=34*p.s,h=9*p.s,q=16;cx.translate(0,-k*6);for(const[z,c]of[[8,'#c88a1a'],[5,'#ffd860'],[2,'#ffffff']]){cx.globalAlpha=al;for(let j=0;j<q*2;j++){const a=j/q*3.1416;lfDot(Math.cos(a)*w,Math.sin(a)*h,z,c)}}for(let j=0;j<8;j++){const a=j*.785+p.t*1.4;cx.globalAlpha=al*.8;lfDot(Math.cos(a)*w*1.45,Math.sin(a)*h*1.7,3,'#fff0a8')}break}
  case'wng':{cx.globalCompositeOperation='lighter';const u=eo(Math.min(1,k*3)),z=p.s;for(const s of[-1,1])for(let j=0;j<7;j++){const a=-1.25+j*.3,L=(92-j*7)*z*u;cx.save();cx.scale(s,1);cx.translate(9*z,0);cx.rotate(a);for(const[w,c,b]of[[13,'#ffb030',.3],[8,'#ffe08a',.5],[3,'#ffffff',.85]]){cx.globalAlpha=al*b*.75;cx.fillStyle=c;cx.beginPath();cx.moveTo(6,-w*z*.3);cx.quadraticCurveTo(L*.6,-w*z*.75,L,0);cx.quadraticCurveTo(L*.6,w*z*.5,6,w*z*.3);cx.fill()}cx.restore()}break}
  case'str':{const z=Math.round((3+2*Math.sin(N*9+p.ph))*p.s);cx.globalAlpha=al;cx.fillStyle='#ffd860';cx.fillRect(-z*2-1,-2,z*4+2,4);cx.fillRect(-2,-z*2-1,4,z*4+2);cx.fillStyle='#ffffff';cx.fillRect(-z,-1,z*2,2);cx.fillRect(-1,-z,2,z*2);break}}
  cx.restore()}cx.restore()}
/* 暗殺者の技の色：もっと暗く、深い赤むらさきに（色だけ） */
{const D=['#6a1434','#4a1a6a','#7a1438','#3a1a5a','#8a1a3a'];let i=0;for(const k in LFK)if(LFK[k][0]==='s'&&SK[k].t!=='pas'){SK[k].ic=D[i%5];if(SK7[k])SK7[k].c=D[i%5];i++}}

/* 兵団のボス用の技：光の柱や波紋は出さず、細い斬り跡だけ */
for(let t=5;t<11;t++)SFXD['hei'+t+'a']=C=>{const m=C.T[0]||aimM(C)||{x:C.x+C.d*140,y:C.y,h:90},Y=m.y-m.h*.5,g=1+(t-5)*.07,n=3+(t>7?1:0);for(let i=0;i<n;i++){const a=(i%2?-1:1)*(.22+i*.16),L=86*g,x=Math.cos(a)*L,y=Math.sin(a)*L*.8;C.ln(m.x-x*C.d,Y-y,m.x+x*C.d,Y+y,'#8ad8ff',7,.05+i*.05,.2).ln(m.x-x*C.d,Y-y,m.x+x*C.d,Y+y,'#ffffff',3,.05+i*.05,.18)}C.p({k:'spark',c:['#ffffff','#bfe8ff'],n:7,x:m.x,y:Y,v:[120,320],l:.35,dl:.08}).s('blade',.75,1.2).s('blade',.6,1.4,.08).s('slash2',.5,1.15,.15)};
