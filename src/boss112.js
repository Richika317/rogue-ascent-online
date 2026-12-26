/* ===== v112 ボスの攻撃の型 =====
   BZ＝危ない場所（四角）。t が dur に届いた瞬間に当たる。k：''＝離れる・low＝ジャンプ・high＝しゃがむ。型を足す時は BATK に関数を1つ足して、BSET のボスに名前を書く */
let BZ=[],BO=[];
const BSET={horn:['charge','sweep','wave','out','blink'],elder:['charge','sweep','high','rain','out','blink'],volga:['rain','sweep','out','beam','wave','high'],lilith:['blink','orbs','safe','beam','ring','high'],roc:['high','beam','blink','rain','charge'],shadowking:['blink','combo','orbs','ring','high'],
 chronoa:['combo','ring','safe','blink','beam'],valgas:['rain','out','sweep','wave','safe','combo'],zephard:['beam','blink','high','rain','orbs','sweep'],ende:['blink','combo','rain','beam','ring','out','safe','orbs','pull','wave'],
 golem:['sweep','out','wave','rain','slam'],champion:['combo','charge','blink','high','wave'],sylvia:['blink','beam','ring','orbs','high'],volt:['beam','rain','blink','charge','combo'],goldguard:['sweep','wave','out','pull','combo'],
 melvia:['pull','wave','safe','high','rain'],fiore:['ring','beam','safe','sweep','orbs'],vaisu:['blink','combo','pull','safe','beam','out','ring','rain','orbs']};
/* みんなで同じ攻撃にする：狙う人の場所（BT）と乱数の種を、代表が決めて送る */
let BT={u:'',x:0,y:0,rage:false},bSeed=1;const br=()=>(bSeed=(bSeed*16807)%2147483647)/2147483647;
const surfY=(x,y)=>{let b=M.ground;for(const q of M.plats)if(x>=q.x&&x<=q.x+q.w&&q.y>=y-4&&q.y<b)b=q.y;return b};
const tgO=u=>!u||u===P.uid?P:infWho(u)||P,tgY=o=>o===P?footY():surfY(o.x,o.y);
function runAtk(m,k,u,x,y,seed,rage,q){BT={u,x,y,rage:!!rage};bSeed=Math.max(1,seed%2147483646);m.dir=x>=m.x?1:-1;return BATK[k](m,q)}
const bHp=m=>m.hp/(m.mhp||m.d.hp),footY=()=>{const p=P;if(p.ground||p.rope)return p.y;let b=M.ground;for(const q of M.plats)if(p.x>=q.x&&p.x<=q.x+q.w&&q.y>=p.y-4&&q.y<b)b=q.y;return b};
const bCall=(s,c='#ffe08a')=>{popText(P.x,P.y-128,s,c,28,1.15,1);sfx('warn',.7)};
function bz(m,x0,x1,y0,y1,dur,mul,k='',o={}){BZ.push({m,map:mapId,x0:Math.min(x0,x1),x1:Math.max(x0,x1),y0,y1,t:-(o.delay||0),dur,mul,k,...o})}
const BATK={
 /* 足ばらい：ジャンプ */
 sweep(m,q){const y=BT.y;bz(m,m.x-900,m.x+900,y-32,y+6,1.15*q,1.3,'low');if(Math.abs(y-m.y)>40)bz(m,m.x-900,m.x+900,m.y-32,m.y+6,1.15*q,1.3,'low');bCall('ジャンプ！','#8ae8ff');return 1.3*q},
 /* 高いなぎ払い：しゃがむ */
 high(m,q){const y=BT.y;bz(m,m.x-900,m.x+900,y-170,y-38,1.15*q,1.3,'high');bCall('しゃがめ！','#ffe04a');return 1.3*q},
 /* 上下の3連（怒ると4連） */
 combo(m,q){const y=BT.y,n=BT.rage?4:3;let s='';for(let i=0;i<n;i++){const lo=br()<.5,d=(1.35+i*.85)*q;s+=lo?'↑':'↓';bz(m,m.x-900,m.x+900,lo?y-32:y-170,lo?y+6:y-38,.85*q,1.2,lo?'low':'high',{delay:d-.85*q})}popText(P.x,P.y-140,s,'#fff2c0',34,1.6,1);sfx('warn',.8);return(1.35+(n-1)*.85+.2)*q},
 /* 瞬間移動して殴る（怒ると3回） */
 blink(m,q){m.bk={tu:BT.u,n:BT.rage?3:1,q,t:0,s:0,hy:m.hy??m.y};m.hy=m.bk.hy;bCall('うしろだ！','#d8a8ff');return 60},
 /* 空から落ちる。台の上にも届く */
 rain(m,q){const n=BT.rage?10:7;for(let i=0;i<n;i++){const x=i%2?BT.x+(br()-.5)*760:BT.x+(i?(br()-.5)*120:0);bz(m,x-44,x+44,-600,M.ground+6,.95*q,1,'',{delay:i*.2*q,rain:1})}bCall('上から来る！','#ffb08a');return(.95+n*.2)*q},
 /* 追いかける光の柱 */
 beam(m,q){const n=BT.rage?3:2;for(let i=0;i<n;i++)bz(m,BT.x-46,BT.x+46,-600,M.ground+6,1.25*q,1.2,'',{delay:i*1.05*q,track:.42*q,beam:1,tu:BT.u});bCall('止まるな！','#8ab8ff');return(1.25+(n-1)*1.05+.2)*q},
 /* ボスのそばだけ安全 */
 ring(m,q){const d=(1.25+Math.min(1.5,Math.max(0,Math.abs(BT.x-m.x)-150)/300))*q;bz(m,m.x-1400,m.x-165,-600,M.ground+6,d,1.7);bz(m,m.x+165,m.x+1400,-600,M.ground+6,d,1.7);bz(m,m.x-165,m.x+165,-600,M.ground+6,d,0,'safe');bCall('ボスのそばへ！','#9af0a0');return d+.2},
 /* 大爆発：離れる */
 out(m,q){bz(m,m.x-330,m.x+330,m.y-330,m.y+6,1.75*q,1.8);bCall('離れろ！','#ff8a6a');return 1.9*q},
 /* 光っている所だけ安全 */
 safe(m,q){const s=br()<.5?-1:1,x=Math.max(110,Math.min(M.w-110,BT.x+s*(170+br()*200))),d=(1.3+Math.abs(BT.x-x)/300)*q;bz(m,x-1500,x-85,-600,M.ground+6,d,1.8);bz(m,x+85,x+1500,-600,M.ground+6,d,1.8);bz(m,x-85,x+85,-600,M.ground+6,d,0,'safe');bCall('光の中へ！','#9af0a0');return d+.2},
 /* 引き寄せてからたたきつけ：ジャンプか、走って逃げる */
 pull(m,q){m.pu=1.2*q;const d=1.55*q;bz(m,m.x-380,m.x+380,m.y-36,m.y+6,d,1.6,'low');if(Math.abs(BT.y-m.y)>40)bz(m,m.x-380,m.x+380,BT.y-36,BT.y+6,d,1.6,'low');bCall('引き寄せ！','#c08aff');return d+.2},
 /* 左右に走る衝撃波：ジャンプ */
 wave(m,q){const n=BT.rage?3:2;for(let i=0;i<n;i++)setTimeout(()=>{if(m.dying||m.dead||!mobs.includes(m))return;sfx('slam',.7);shake=.2;for(const d of[-1,1])waves.push({x:m.x,dir:d,t:0,hit:0,m})},(700+i*650)*q);bCall('衝撃波！ ジャンプ','#ffd08a');return(.7+(n-1)*.65+.4)*q},
 /* 追ってくる玉 */
 orbs(m,q){const n=BT.rage?6:4;for(let i=0;i<n;i++){const a=-Math.PI*(i+.5)/n;BO.push({m,tu:BT.u,map:mapId,x:m.x+Math.cos(a)*70,y:m.y-m.d.h*.6+Math.sin(a)*70,vx:Math.cos(a)*120,vy:Math.sin(a)*120,t:-.25*i,life:5.5})}bCall('追ってくる！','#ff9ae0');return 1.6*q},
 slam(m){startTel(m,'slam');return 0},charge(m){startTel(m,'charge');return 0}};
/* 代表だけが考える。届かない所（台の上・遠く）にいる人は、必ず届く攻撃で狙う */
function bossAI(m,dt){
 if(m.bk){blinkTick(m,dt);return true}
 bPull(m,dt);
 const A=[P,...bossPart()].filter(o=>o.hp>0&&(m.d.room||Math.abs(o.x-m.x)<1300)),uid=o=>o===P?P.uid:o.u;if(!A.length)return true;m.fr=m.fr||{};
 for(const o of A){const u=uid(o),f=Math.abs(tgY(o)-m.y)>70||Math.abs(o.x-m.x)>520;m.fr[u]=f?(m.fr[u]||0)+dt:Math.max(0,(m.fr[u]||0)-dt*2)}
 if(m.cast>0){m.cast-=dt;return true}
 m.bT-=dt;if(m.bT>0){const n=A.reduce((a,o)=>Math.abs(o.x-m.x)<Math.abs(a.x-m.x)?o:a);m.nx=n.x;return false}
 const S=BSET[m.type]||['slam','charge'],rage=bHp(m)<.5,q=(m.d.lv<100?1.2:1)*(rage?.88:1);
 const camp=A.filter(o=>m.fr[uid(o)]>3)[0],T=camp||A[Math.floor(Math.random()*A.length)],ty=tgY(T);
 let L=S.filter(k=>k!==m.lastA);if(Math.abs(T.x-m.x)>900)L=L.filter(k=>!/^(out|pull|wave|slam)$/.test(k));
 if(camp){L=['blink','rain','beam'].filter(k=>k!==m.lastA);m.fr[uid(T)]=0}
 if(Math.abs(ty-m.y)>70)L=L.filter(k=>!/^(out|charge|slam)$/.test(k));if(!L.length)L=['blink'];
 const k=L[Math.floor(Math.random()*L.length)],seed=1+Math.floor(Math.random()*2e9);m.lastA=k;
 bEv.push([++bEvN,k,uid(T),Math.round(T.x),Math.round(ty),seed,rage?1:0,+q.toFixed(2)]);if(bEv.length>3)bEv.shift();
 m.cast=runAtk(m,k,uid(T),T.x,ty,seed,rage,q);m.bT=(rage?.7:1.2)+Math.random()*.8;return true}
function bPull(m,dt){if(!(m.pu>0))return;m.pu-=dt;const dx=m.x-P.x;if(P.hp>0&&Math.abs(dx)>30&&Math.abs(dx)<900&&P.god<=0&&!P.rope)P.x=Math.max(10,Math.min(M.w-10,P.x+Math.sign(dx)*170*dt))}
/* ===== ボスの場所合わせ：同じ戦いの人の中で代表を1人決める。代表が止まったら、1.5秒で次の人に替わる ===== */
let bEv=[],bEvN=0,bzS=0,bzO=null,bzH=false,bzIn=0,bzTm=0;
const bossPart=()=>{const R=BROOMS[mapId];return[...others.values()].filter(o=>o.m===mapId&&o.u&&(!R||myBoss&&o.bi===myBoss))};
function bossHost(){const n=performance.now(),L=bossPart();let a=null;for(const o of L)if(o.bzT&&n-o.bzT<1500&&(!a||o.u<a.u))a=o;
 if(bzH){if(a&&a.u<P.uid){bzH=false;return a}return null}if(a)return a;if(L.length&&n-bzIn<1800&&L.some(o=>o.u<P.uid))return'wait';bzH=true;return null}
function bossOut(m){if(!bossPart().length){bzO=null;return}bzS++;bzO=[bzS,mapId,Math.round(m.x),Math.round(m.y),m.dir,Math.round((m.hid??1)*10),Math.max(0,Math.round(bHp(m)*1e4)),m.dead||m.dying?1:0,bEv];const n=performance.now();if(n-bzTm>110){bzTm=n;sendPresence()}}
function bzRecv(o,r){const z=r.bz;if(!Array.isArray(z)||z[1]!==mapId){o.bz=null;return}if(o.bz&&o.bz[0]===z[0])return;o.bz=z;o.bzT=performance.now()}
/* 代表の言うとおりに動かす */
function bossFollow(m,o,dt){
 const z=o.bz;if(!z)return;const ev=(Array.isArray(z[8])?z[8]:[]).filter(Array.isArray),mx=ev.reduce((a,e)=>Math.max(a,+e[0]||0),0);
 if(m.evU!==o.u){m.evU=o.u;m.evN=mx}
 if(!m.d.room){if(z[7]&&!m.dying&&!m.dead){m.dz=(m.dz||0)+dt;if(m.dz>.9){m.dz=0;if(myParty&&o.pty===myParty)m.ptHit=1;kill(m,1);return}}else m.dz=0;if(!z[7]&&m.dead){m.resp=0;return}if(!m.dying&&!m.dead){const h=m.hp/m.d.hp,t=z[6]/1e4;if(t<h-.02)m.hp=Math.max(1,t*m.d.hp);else if(t>h+.06){m.hd=(m.hd||0)+dt;if(m.hd>3){m.hp=t*m.d.hp;m.hd=0}}else m.hd=0}}
 if(m.dying||m.dead)return;bPull(m,dt);
 if(m.bk)blinkTick(m,dt);else if(!m.tel){const tx=+z[2]||m.x,ty=+z[3]||m.y;if(Math.abs(tx-m.x)>260||Math.abs(ty-m.y)>40){m.x=tx;m.y=ty}else m.x+=(tx-m.x)*Math.min(1,dt*9);m.dir=z[4]<0?-1:1;m.hid=1}
 for(const e of ev)if(+e[0]>m.evN){m.evN=+e[0];if(BATK[e[1]]&&!m.tel&&P)runAtk(m,e[1],String(e[2]),+e[3]||0,+e[4]||M.ground,+e[5]||1,e[6],Math.max(.6,Math.min(1.5,+e[7]||1)))}}
/* 瞬間移動：消える→しるしが追う→止まる→現れて殴る→少しすきができる→もとの高さへ帰る */
function blinkTick(m,dt){
 const b=m.bk;b.t+=dt;
 if(b.s===0){m.hid=Math.max(0,1-b.t/.3);if(b.t>=.3){b.s=1;b.t=0;fx.push({k:'tele',x:m.x,y:m.y,t:0,life:.35});sfx('tele',.8);const o=tgO(b.tu),y=tgY(o);bz(m,o.x-90,o.x+90,y-130,y+6,1.1*b.q,1.4,'',{track:.6*b.q,foot:1,tu:b.tu});b.z=BZ[BZ.length-1]}}
 else if(b.s===1){m.hid=0;if(b.t>=1.1*b.q-.08){const z=b.z;m.x=Math.max(30,Math.min(M.w-30,(z.x0+z.x1)/2));m.y=z.y1-6;m.hid=1;b.s=2;b.t=0;fx.push({k:'tele',x:m.x,y:m.y,t:0,life:.35});shake=.3;sfx('slam',.8)}}
 else if(b.s===2){if(b.t>=(b.n>1?.35:1.5)){b.n--;if(b.n>0){b.s=0;b.t=0}else if(Math.abs(m.y-b.hy)>4){b.s=3;b.t=0}else end()}}
 else if(b.s===3){m.hid=Math.max(0,1-b.t/.25);if(b.t>=.25){m.y=b.hy;m.x=Math.max(m.x0,Math.min(m.x1,m.x));m.hid=1;fx.push({k:'tele',x:m.x,y:m.y,t:0,life:.35});end()}}
 function end(){m.bk=null;m.hy=null;m.hid=1;m.cast=.3}}
const pBox=()=>({l:P.x-10,r:P.x+10,t:P.y-(P.crouch?32:P.sit?40:60),b:P.y-2});
function updateBZ(dt){
 if(!BZ.length&&!BO.length)return;
 for(const z of BZ){if(z.map!==mapId||z.m.dying||z.m.dead||!mobs.includes(z.m)){z.done=1;continue}
  z.t+=dt;if(z.t<0)continue;if(z.track&&z.t<z.dur-z.track){const w=(z.x1-z.x0)/2,cxx=(z.x0+z.x1)/2,to=tgO(z.tu),n=cxx+(to.x-cxx)*Math.min(1,dt*(z.foot?14:7));z.x0=n-w;z.x1=n+w;if(z.foot){const y=tgY(to),h=z.y1-z.y0;z.y1=y+6;z.y0=z.y1-h}}
  if(z.t>=z.dur&&!z.hit){z.hit=1;z.ht=0;if(z.mul){const c=(z.x0+z.x1)/2,y=Math.min(z.y1,M.ground);if(z.rain){stage(c,y,1).b(c,y-20,70,'#ffb04a',0,9);sfx('boom',.35)}else if(z.beam){sfx('zap',.6)}else if(!z.k){shake=.25;sfx('boom',.6)}else sfx('slash',.7);
   const b=pBox();if(P.hp>0&&b.r>z.x0&&b.l<z.x1&&b.b>z.y0&&b.t<z.y1&&!(z.k==='low'&&!P.ground&&!P.rope&&P.y<z.y0+14))hurt({x:z.m.x,d:{...z.m.d,atk:z.m.d.atk*z.mul,atk0:z.m.d.atk,mul:z.mul}},z.m.x)}}
  if(z.hit){z.ht+=dt;if(z.ht>.28)z.done=1}}
 BZ=BZ.filter(z=>!z.done);
 for(const o of BO){if(o.map!==mapId||o.m.dying||o.m.dead||!mobs.includes(o.m)){o.done=1;continue}o.t+=dt;if(o.t<0)continue;if(o.t>o.life){o.done=1;continue}
  const to=tgO(o.tu),dx=to.x-o.x,dy=to.y-32-o.y,h=Math.hypot(dx,dy)||1,v=o.t<.5?120:185,k=Math.min(1,dt*2.4);o.vx+=(dx/h*v-o.vx)*k;o.vy+=(dy/h*v-o.vy)*k;o.x+=o.vx*dt;o.y+=o.vy*dt;
  if(Math.hypot(P.x-o.x,P.y-32-o.y)<26&&P.inv<=0&&P.god<=0){o.done=1;hurt({x:o.x,d:{...o.m.d,atk:o.m.d.atk*.8,atk0:o.m.d.atk,mul:.8}},o.x)}}
 BO=BO.filter(o=>!o.done)}
function drawBZ(){
 for(const z of BZ){if(z.t<0&&z.t<-.9)continue;const x0=Math.max(z.x0,cam.x-20),x1=Math.min(z.x1,cam.x+VW+20),y0=Math.max(z.y0,cam.y-20),y1=z.y1;if(x1<=x0)continue;const w=x1-x0,h=y1-y0,k=Math.max(0,Math.min(1,z.t/z.dur)),pre=z.t<0;
  const C=z.k==='safe'?'90,240,150':z.k==='low'?'90,210,255':z.k==='high'?'255,214,60':'255,60,50';cx.save();
  if(z.hit){const a=1-z.ht/.28;cx.globalAlpha=a*(z.mul?.75:.3);cx.fillStyle=z.mul?'#fff':`rgb(${C})`;cx.fillRect(x0,y0,w,h);cx.globalAlpha=a;cx.fillStyle=`rgba(${C},.6)`;cx.fillRect(x0,y0,w,h);cx.restore();continue}
  cx.globalAlpha=pre?.45:1;cx.fillStyle=`rgba(${C},${z.k==='safe'?.2:.15+k*.12})`;cx.fillRect(x0,y0,w,h);cx.strokeStyle=`rgba(${C},.95)`;cx.lineWidth=2.5;cx.setLineDash(pre?[8,6]:[]);cx.strokeRect(x0,y0,w,h);cx.setLineDash([]);
  if(z.k==='low'||z.k==='high'){cx.fillStyle=`rgba(${C},.35)`;if(z.k==='low')cx.fillRect(x0,y1-h*k,w,h*k);else cx.fillRect(x0,y0,w,h*k);cx.fillStyle='#fff';cx.strokeStyle='rgba(10,16,30,.8)';cx.lineWidth=4;cx.font='900 22px sans-serif';cx.textAlign='center';const s=z.k==='low'?'↑':'↓',off=(performance.now()/9)%120;for(let x=Math.ceil(x0/120)*120;x<x1;x+=120){const Y=z.k==='low'?y1-10-Math.abs(Math.sin(performance.now()/160))*5:y1-10+Math.abs(Math.sin(performance.now()/160))*5;cx.strokeText(s,x,Y);cx.fillText(s,x,Y)}}
  else if(z.k==='safe'){cx.fillStyle='#eafff0';cx.strokeStyle='rgba(6,40,20,.85)';cx.lineWidth=4;cx.font='900 18px "M PLUS Rounded 1c"';cx.textAlign='center';const c=(z.x0+z.x1)/2,Y=footY()-104;cx.strokeText('ここ！',c,Y);cx.fillText('ここ！',c,Y)}
  else{cx.fillStyle=`rgba(${C},.3)`;const c=w*k/2;cx.fillRect((x0+x1)/2-c,y0,c*2,h);if(z.rain&&!pre){const Y=y0+(Math.min(y1,M.ground)-y0)*Math.pow(k,2.2),X=(z.x0+z.x1)/2;cx.fillStyle='#ffb04a';cx.beginPath();cx.arc(X,Y-14,17,0,7);cx.fill();cx.fillStyle='#fff2c0';cx.beginPath();cx.arc(X,Y-14,9,0,7);cx.fill()}}
  cx.restore()}
 for(const o of BO){if(o.t<0)continue;glow(o.x,o.y,34,'#ff5ac0',.8);cx.fillStyle='#ffd0f0';cx.beginPath();cx.arc(o.x,o.y,10,0,7);cx.fill();cx.fillStyle='#c02a8a';cx.beginPath();cx.arc(o.x,o.y,5,0,7);cx.fill()}}
