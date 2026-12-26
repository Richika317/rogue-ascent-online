/* ===== v072 召喚・護りの陣・全体攻撃 ===== */
/* 召喚：自分のものは敵を攻撃する。ほかの人のものは見た目だけ */
let SUMS=[],DOMES=[],WIPE=null;
const sumPow=s=>({...s.sk,m:s.sk.m*s.pw,id:'summ'});
function addSummon(id,sk,lv,x,y,dir,o){
 const key=(o?o.peer:'me')+':'+id;SUMS=SUMS.filter(s=>s.key!==key);if(sk.fix){const same=SUMS.filter(s=>s.o===o&&s.sk.fix);if(same.length>2)SUMS.splice(SUMS.indexOf(same[0]),1)}
 SUMS.push({key,id,sk,o,x:x+dir*(sk.fix?44:-40),y,dir,t:0,at:.4,pw:o?0:1+(sk.gr||.06)*(lv-1),n:SUMS.filter(s=>s.o===o&&!s.sk.fix).length,lunge:0})}
function updateSums(dt){
 for(const s of SUMS){s.t+=dt;const w=s.o||P;if(s.t>s.sk.life||(s.o?(!others.has(s.o.peer)||s.o.m!==mapId):P.hp<=0)){s.done=1;continue}
  const fly=/bird|dragon/.test(s.sk.beast);
  if(!s.sk.fix){const tx=w.x-w.dir*(56+s.n*46),ty=w.y-(fly?62+Math.sin(s.t*2.4)*8:0);if(Math.abs(tx-s.x)>900){s.x=tx;s.y=ty}s.x+=(tx-s.x)*Math.min(1,dt*4.5);s.y+=(ty-s.y)*Math.min(1,dt*6);if(!s.lunge)s.dir=Math.abs(tx-s.x)>6?(tx>s.x?1:-1):w.dir}
  s.lunge=Math.max(0,s.lunge-dt*3.4);s.at-=dt;if(s.at>0)continue;s.at=s.sk.per;
  const ts=mobs.filter(m=>alive(m)&&Math.abs(m.x-s.x)<s.sk.r&&Math.abs(m.y-m.d.h*.5-(s.y-30))<340).sort((a,b)=>Math.abs(a.x-s.x)-Math.abs(b.x-s.x)).slice(0,s.sk.n);if(!ts.length){s.at=.25;continue}
  s.dir=ts[0].x>s.x?1:-1;s.lunge=1;const al=s.o?OPT.fxOther:1,C=stage(s.x,s.y,s.dir,{rem:s.o?1:0}),b=s.sk.beast,Y=s.y-34;
  if(al>0)ts.forEach((m,i)=>{const my=m.y-m.d.h*.5;
   if(b==='sm_wolf')C.ln(s.x,Y,m.x,my,'#c8d4ff',18,i*.03,.24).a(.08+i*.03,.26,k=>DR.swoosh(m.x,my,46,.4,s.dir,k,'#a8b8ff',1.2));
   else if(b==='sm_bird')C.fall({x:m.x,y:m.y},(X,Yy,a)=>met(X,Yy,a,.8,'#ff8a3a'),{dl:i*.03,h:220,dx:-90,hit:v=>C.b(m.x,my,40,'#ffb04a',v,9)});
   else if(b==='sm_dragon')C.ln(s.x+s.dir*50,Y-10,m.x,my,'#8ab0ff',30,i*.02,.4).b(m.x,my,54,'#b8ccff',.1+i*.02,10);
   else C.ln(s.x+s.dir*30,Y,m.x,my,b==='sm_cannon'?'#8ae8ff':'#ffe08a',b==='sm_cannon'?34:12,i*.02,.26).b(m.x,my,b==='sm_cannon'?56:28,b==='sm_cannon'?'#a8f0ff':'#ffd870',.08+i*.02,9)});
  C.s({sm_wolf:'slash2',sm_bird:'fireball',sm_dragon:'boom',sm_turret:'ping',sm_cannon:'zap'}[b],.4,b==='sm_turret'?1.2:1);
  if(!s.o){const q=sumPow(s),n=q.hits||1;ts.forEach(m=>{for(let i=0;i<n;i++)setTimeout(()=>damage(m,q,q.m,i),110+i*hitGap(n)*1000)})}
 }
 SUMS=SUMS.filter(s=>!s.done);
 for(const d of DOMES)d.t+=dt;DOMES=DOMES.filter(d=>d.t<d.life);
}
function drawSums(){for(const s of SUMS){if(s.o&&!OPT.others)continue;const d=MOBS[s.sk.beast],im=MOBART.sprite(s.sk.beast,d,Math.floor(s.t*(s.lunge?9:4))%2),a=Math.min(1,s.t*4,(s.sk.life-s.t)*1.5);cx.save();cx.globalAlpha=Math.max(0,a)*(s.o?.75:1);if(!/bird|dragon/.test(s.sk.beast))E(s.x,s.y,d.w*.34,6,'rgba(30,20,40,.25)',null);cx.translate(s.x+s.dir*s.lunge*(s.sk.fix?-5:16),s.y);cx.scale(-s.dir,1);cx.drawImage(im,-im.lw/2,-im.lh+d.h*.12,im.lw,im.lh);cx.restore()}}
/* 護りの陣：中にいる人は受けるダメージが減り、全体攻撃を完全に防ぐ */
function addDome(x,y,lv,o){DOMES.push({x,y,r:200,t:0,life:4+lv*.15,o})}
const inDome=(x,y)=>DOMES.some(d=>Math.abs(x-d.x)<d.r&&y>d.y-190&&y<d.y+60);
function drawDomes(){for(const d of DOMES){const k=Math.min(1,d.t*5,(d.life-d.t)*2.5),t=performance.now()/1000;cx.save();cx.globalAlpha=k;cx.beginPath();cx.ellipse(d.x,d.y,d.r*k,176*k,0,Math.PI,0);cx.closePath();cx.fillStyle=RG(d.x,d.y-20,d.r,'rgba(140,200,255,.08)','rgba(120,190,255,.42)');cx.fill();cx.strokeStyle='#d8f0ff';cx.lineWidth=4;cx.stroke();cx.strokeStyle='rgba(110,180,255,.8)';cx.lineWidth=2;for(let i=-2;i<=2;i++){cx.beginPath();cx.ellipse(d.x,d.y,Math.abs(d.r*k*i/2.6)+.1,176*k,0,Math.PI,0);cx.stroke()}cx.globalAlpha=k*.9;cx.translate(d.x,d.y);cx.scale(1,.24);cx.rotate(t*.6);cx.drawImage(crS('#8ac8ff',8),-d.r,-d.r,d.r*2,d.r*2);cx.restore()}}
/* 全体攻撃：時計で決まった時刻に始まるので、同じ場所の全員で同時に起きる */
const WCYC=32,WWARN=5;
function wipeTick(m){if(!m.d.wipe||m.dying||m.dead||P.hp<=0||TRIAL)return;const on=m.d.room||m.aggro>0;if(!on){m.wS=null;return}if(m.wS==null)m.w0=Date.now();
 const now=Date.now()/1000+(hash(m.type)%WCYC),slot=Math.floor(now/WCYC),ph=now%WCYC;if(m.wS==null){m.wS=slot;return}
 if(slot!==m.wS){if(ph>1.5){m.wS=slot;return}m.wS=slot;if(Date.now()-m.w0<9000)return;m.tel={k:'wipe',t:ph,dur:WWARN,x0:m.x,x1:m.x,y0:m.y,y1:m.y,mul:0};sfx('warn',1,.8);sfx('gravity',.8,.7);popText(m.x,m.y-m.d.h-50,m.d.wipe,'#ff8ad0',30,2,1);toast('全体攻撃がくる！ 無敵の技か「護りの陣」で防ごう')}}
function wipeHit(m){const p=P,C=stage(m.x,m.y-m.d.h*.5,1);C.fl('#ffffff',.9,0,.6).fl('#ff5a9a',.5,.1,.7).sh(m.x,m.y,1100,'#ffc0e8',0,.7,40).sh(m.x,m.y,800,'#ffffff',.1,.6,24).b(m.x,m.y-m.d.h*.5,420,'#ff9ad0',0,16,.6).quake(.9).s('boom',1,.5).s('bolt',1,.6).s('dark',1,.6);
 if(p.hp<=0)return;if(p.god>0){popText(p.x,p.y-110,'無敵でしのいだ！','#ffe98a',22,1.4,1);sfx('dodge');return}
 if(inDome(p.x,p.y)){popText(p.x,p.y-110,'護りの陣が防いだ！','#9fe0ff',22,1.4,1);sfx('clang',.9);return}
 const d=Math.round(p.mhp*(m.d.room?1.5:.9));p.hp=Math.max(0,p.hp-d);p.inv=1.5;p.knock=(p.x<m.x?-1:1)*620;popDmg(p.x,p.y-96,d,'t');sfx('hurt');if(p.hp<=0){sfx('dead',.9);p.pose='hit';grave={x:p.x,y:p.y-420,vy:0,land:p.y,done:0};setTimeout(()=>{if(P.hp<=0)$('dead').style.display='flex'},900)}}
function drawWipe(m){const t=m.tel,k=Math.min(1,t.t/t.dur),y=m.y-m.d.h*.55,T=performance.now()/1000;cx.save();const g0=cx.globalAlpha;glow(m.x,y,m.d.h*(1+k*1.2),'#ff5ab0',.5+k*.5);for(let i=0;i<3;i++){const q=(T*.9+i/3)%1;cx.globalAlpha=g0*q*.9;cx.strokeStyle=i%2?'#ffd0ec':'#ff5ab0';cx.lineWidth=5;cx.beginPath();cx.arc(m.x,y,(1-q)*520+30,0,7);cx.stroke()}for(let i=0;i<14;i++){const q=(T*1.2+i*.137)%1,a=i*2.4;cx.globalAlpha=g0*Math.sin(q*3.14);cx.drawImage(ptS('spark','#ff8ad0'),m.x+Math.cos(a)*(1-q)*420-12,y+Math.sin(a)*(1-q)*260-12,24,24)}cx.restore()}
/* 画面の上に出す警告と残り秒数 */
function drawWipeHud(){const m=mobs.find(m=>m.tel&&m.tel.k==='wipe'&&!m.dead&&!m.dying);if(!m||P.hp<=0)return;const l=Math.max(0,m.tel.dur-m.tel.t),k=l/m.tel.dur,x=cam.x+VW/2,y=cam.y+Math.max(96,VH*.2),w=Math.min(420,VW-40),safe=P.god>=l&&P.god>0||inDome(P.x,P.y);
 cx.save();cx.fillStyle=`rgba(200,20,90,${.10+.08*Math.sin(performance.now()/90)})`;cx.fillRect(cam.x-20,cam.y-20,VW+40,VH+40);cx.textAlign='center';cx.font='800 24px "M PLUS Rounded 1c"';cx.lineWidth=6;cx.lineJoin='round';cx.strokeStyle='#3a0420';cx.fillStyle='#ffd8ec';const s=`${m.d.name}「${m.d.wipe}」 あと${l.toFixed(1)}秒`;cx.strokeText(s,x,y);cx.fillText(s,x,y);
 cx.fillStyle='rgba(20,4,14,.8)';rr(x-w/2,y+12,w,14,7);cx.fill();cx.fillStyle='#ff4a9a';rr(x-w/2+2,y+14,Math.max(8,(w-4)*(1-k)),10,5);cx.fill();cx.font='800 15px "M PLUS Rounded 1c"';cx.lineWidth=4;const q=safe?'守られている！':'全体攻撃：無敵の技か「護りの陣」の中へ';cx.fillStyle=safe?'#9fe8ff':'#fff';cx.strokeText(q,x,y+46);cx.fillText(q,x,y+46);cx.restore()}
for(const [id,w,h,sh] of [['sm_wolf',86,64,'beast'],['sm_bird',64,56,'bug'],['sm_dragon',150,112,'beast'],['sm_turret',56,58,'plant'],['sm_cannon',96,84,'plant'],['sm_giant',300,320,'golem']])MOBS[id]={name:'',lv:1,w,h,col:'#aaa',sh,spd:0,hp:1,atk:0,exp:0,g:[0,0],still:1,sm:1};
