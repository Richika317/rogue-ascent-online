/* ===== v141 ログイン画面：Googleでログインしていない人にはログインのボタン、している人には「はじめる」のボタン ===== */
const SLOT_N=24,SLOT_P=12;let slPg=0,slLast=-1; /* 1ページ12人・2ページ */
const lgOk=()=>!window.CLOUD||!!(CL.rd&&CL.u);
function lgDraw(){const g=$('lgg');if(!g)return;const on=!!window.CLOUD,u=CL.u,rd=!on||CL.rd,sh=(k,v)=>$(k).style.display=v?'':'none';
 $('lgw').textContent=!on?'冒険をはじめよう':!rd?'ログインを確認しています…':u?`${u.name} さん、おかえりなさい`:'ログインすると、どこでも続きから遊べます';
 sh('lgg',on&&rd&&!u);sh('lgs',!on||rd&&u);sh('lgn',on&&rd&&!u);sh('lgo',on&&rd&&u);sh('lgc',on&&rd&&u);
 $('lgm').textContent=on&&rd&&!u&&CL.lg?CL.msg:'';}
/* 空いている枠：光る人の形 */
let ghostC=null;
function ghost(){if(ghostC)return ghostC;const a=document.createElement('canvas'),b=document.createElement('canvas');a.width=b.width=200;a.height=b.height=220;const x=a.getContext('2d'),y=b.getContext('2d');
 swapCtx(x,()=>{x.save();x.translate(100,200);x.scale(2,2);drawChibi(0,0,1,'stand',0,{...lookOf('beginner',{hs:0,fc:0},{}),wpn:''},1,'');x.restore()});
 x.globalCompositeOperation='source-in';x.fillStyle='#8a5c2a';x.fillRect(0,0,200,220);
 for(let i=0;i<16;i++)y.drawImage(a,Math.cos(i*.3927)*4,Math.sin(i*.3927)*4);y.globalCompositeOperation='destination-out';y.drawImage(a,0,0);y.globalCompositeOperation='source-over';y.globalAlpha=.42;y.drawImage(a,0,0);y.globalAlpha=1;
 const g=y.createRadialGradient(100,200,2,100,200,60);g.addColorStop(0,'rgba(255,246,170,.9)');g.addColorStop(1,'rgba(255,240,140,0)');y.save();y.translate(0,150);y.scale(1,.25);y.fillStyle=g;y.fillRect(0,0,200,420);y.restore();return ghostC=b}
/* 棚：木の板。両はしは金、まん中に青い宝石 */
function shelf(c){const w=c.clientWidth,h=c.clientHeight,d=Math.min(2,devicePixelRatio||1);if(!w||!h)return;c.width=w*d;c.height=h*d;const x=c.getContext('2d');
 swapCtx(x,()=>{x.save();x.scale(d,d);const O='#2e1808',y=h*.12,t=h*.56;x.fillStyle='rgba(70,40,10,.28)';x.beginPath();x.ellipse(w/2,h*.8,w*.47,h*.2,0,0,7);x.fill();
  BX(8,y,w-16,t,3,LG(y,y+t,'#b07a42','#6a3e1c'),O,2);x.fillStyle='rgba(255,226,170,.55)';x.fillRect(12,y+2,w-24,2);x.strokeStyle='rgba(60,30,10,.4)';x.lineWidth=1.2;for(let i=0;i<w/46;i++){const X=20+i*46;x.beginPath();x.moveTo(X,y+t*.45+i%3);x.quadraticCurveTo(X+16,y+t*.3+i%2*4,X+34,y+t*.6);x.stroke()}
  for(const s of[0,1]){const X=s?w-24:4;BX(X,y-2,20,t+4,4,LG(y,y+t,'#f4d890','#a8742c'),O,2)}
  const m=w/2,Y=y+t/2,z=t*.62;x.beginPath();x.moveTo(m-z*3,Y);x.lineTo(m,Y-z);x.lineTo(m+z*3,Y);x.lineTo(m,Y+z);x.closePath();x.fillStyle=LG(Y-z,Y+z,'#f4d890','#a8742c');x.fill();x.lineWidth=2;x.strokeStyle=O;x.stroke();x.beginPath();x.moveTo(m-z*.7,Y);x.lineTo(m,Y-z*.7);x.lineTo(m+z*.7,Y);x.lineTo(m,Y+z*.7);x.closePath();x.fillStyle='#4aa8ff';x.fill();x.stroke();x.restore()})}
function shelves(){document.querySelectorAll('.shf>canvas').forEach(shelf)}
addEventListener('resize',()=>{if(!playing&&$('scrS').classList.contains('on'))shelves()});
function renderSlots(){
 $('chlab').textContent='チャンネル '+myCh;
 if(selSlot>=CH.list.length)selSlot=Math.max(0,CH.list.length-1);
 if(slLast!==selSlot){slLast=selSlot;slPg=Math.floor(selSlot/SLOT_P)}
 $('spg').innerHTML=Array.from({length:SLOT_N/SLOT_P},(_,p)=>`<button role="tab" data-pg="${p}" aria-selected="${p===slPg}" class="${p===slPg?'on':''}">${p+1}ページ<small>${Math.max(0,Math.min(SLOT_P,CH.list.length-p*SLOT_P))}/${SLOT_P}</small></button>`).join('');
 $('spg').querySelectorAll('[data-pg]').forEach(b=>b.addEventListener('click',()=>{slPg=+b.dataset.pg;renderSlots()}));
 const box=$('cslots');box.innerHTML=[0,1].map(r=>`<div class="shf"><canvas aria-hidden="true"></canvas>${Array.from({length:SLOT_P/2},(_,q)=>{const i=slPg*SLOT_P+r*SLOT_P/2+q,c=CH.list[i];return`<button class="csl${c?'':' em'}${c&&i===selSlot?' on':''}" data-s="${i}" aria-label="${c?esc(c.name):'空いている枠。キャラクターを作る'}"><canvas width="200" height="220"></canvas>${c?`<span class="nt"><b>${esc(c.name)}</b><small>Lv.${c.lv} ${esc(JOBS[c.job]?.name||'')}</small></span>`:''}</button>`}).join('')}</div>`).join('');
 box.querySelectorAll('[data-s]').forEach(b=>{const i=+b.dataset.s,c=CH.list[i],x=b.querySelector('canvas').getContext('2d');
  if(c)swapCtx(x,()=>{x.save();x.translate(100,200);x.scale(2,2);drawChibi(0,0,1,'stand',0,lookOf(c.job,c.look,eqVis(c.eq)),1,'ch_'+c.job);x.restore()});else x.drawImage(ghost(),0,0);
  b.addEventListener('click',()=>{if(!c){scr('M');return}if(selSlot===i&&b.dataset.t&&performance.now()-b.dataset.t<400){enterGame();return}selSlot=i;delArm=0;renderSlots();const n=box.querySelector(`[data-s="${i}"]`);n.dataset.t=performance.now();n.focus({preventScroll:true})})});
 const c=CH.list[selSlot];
 $('sinfo').textContent=c?`${c.name}　Lv.${c.lv}　${JOBS[c.job]?.name||''}　${MAPS[c.map]?.name||''}にいます`:'光っている枠か「キャラクター作成」を押すと、キャラクターを作れます。';
 $('stn').textContent=CH.list.length+'/'+SLOT_N;$('stjl').innerHTML=CH.list.length?CH.list.slice().sort((a,b)=>b.lv-a.lv).map(q=>`<div><span>${esc(JOBS[q.job]?.name||'')}</span><b>Lv.${q.lv}</b></div>`).join(''):'<div>まだいません</div>';
 $('sgo').style.display=c?'':'none';$('sgo').disabled=!c;$('sdel').disabled=!c;$('sren').disabled=!c;$('snew').disabled=CH.list.length>=SLOT_N;$('snew').classList.toggle('sub',!!c);
 $('sdel').textContent=delArm?'本当に消す？（もう一度押す）':'キャラクター削除';shelves();
}
$('stj').addEventListener('click',()=>{const l=$('stjl');l.hidden=!l.hidden;$('stj').setAttribute('aria-expanded',!l.hidden)});
$('lgp').addEventListener('click',e=>e.stopPropagation());
$('lgs').addEventListener('click',()=>startTitle(1));$('lgn').addEventListener('click',()=>startTitle(1));
$('lgg').addEventListener('click',()=>{ac();CL.lg=1;clSay('ログイン画面を開いています…');window.CLOUD.login().then(()=>location.reload(),e=>clSay(clErr(e)))});
$('lgc').addEventListener('click',()=>{scr('K');clDraw()});$('lgx').addEventListener('click',()=>$('smove').click());$('lgo').addEventListener('click',()=>$('kout').click());
