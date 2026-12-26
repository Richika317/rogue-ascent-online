/* ===== v095 落とした物をみんなに見せる =====
   置いた人が持ち主：dr＝置いてある物、gr＝「これを拾いたい」、gv＝「渡した」。持ち主が1回だけ渡すので増えない */
let DRP=[],drpN=0,myReq=null,myReqs=[],myGv=[],drpT=0;const DRP_MAX=10,DRP_LIFE=180;
function landSpot(c){const q={...c,ground:false};for(let i=0;i<240&&!q.ground;i++)fall(q,1/60);return[Math.round(q.x),Math.round(q.y)]}
function placeDrop(c,it,gold){
 if(DRP.length>=DRP_MAX){const o=DRP.shift();for(const k of [...drops,...coins])if(k.own===o.i)k.own=null}const [x,y]=landSpot(c),d={i:Date.now().toString(36)+(++drpN),ch:myCh,m:mapId,x,y,it,gold,t:Date.now()};DRP.push(d);c.own=d.i;sendPresence(true)}
const dropFull=()=>{if(DRP.length<DRP_MAX)return false;toast(`一度に置けるのは${DRP_MAX}個までです`);return true};
const dropsOut=()=>DRP.filter(d=>d.ch===myCh).map(d=>[d.i,d.m,d.x,d.y,d.gold?{g:d.gold}:slim(d.it)]);
const reqOut=()=>myReq&&Date.now()-myReq.t<5000?[myReq.p,myReq.i,myReq.t]:null;
const gvOut=()=>{myGv=myGv.filter(g=>Date.now()-g[3]<20000);return myGv.length?myGv.map(g=>g.slice(0,3)):null};
function ownDone(c){if(!c.own)return;DRP=DRP.filter(d=>d.i!==c.own);sendPresence(true)}
const peekItem=x=>{const n=P.iid,it=unslim(x);P.iid=n;return it};
function reqPick(c){if(myReq&&Date.now()-myReq.t<5000)return;const it=c.it;if(it&&!freeFor([it])&&!(it.cat!=='eq'&&P.pouch[it.cat].some(x=>x&&x.id===it.id))){popText(P.x,P.y-80,TABN[it.cat]+'欄がいっぱい','#ff9a8a',14);return}
 myReq={p:c.rem.p,i:c.rem.i,t:Date.now(),raw:c.rem.raw};myReqs=myReqs.filter(q=>Date.now()-q.t<30000);myReqs.push(myReq);sendPresence(true)}
function dropSeen(peer,o,r){
 o.dr=Array.isArray(r.dr)?r.dr.slice(0,DRP_MAX):[];const me=myPeer();if(!me)return;
 const q=r.gr;if(Array.isArray(q)&&q[0]===me){const k=DRP.findIndex(d=>d.i===q[1]);if(k>=0&&DRP[k].m===o.m){const d=DRP.splice(k,1)[0];myGv.push([peer,d.i,q[2],Date.now()]);for(const c of [...drops,...coins])if(c.own===d.i)c.done=1;sendPresence(true);slog(`${o.name} が ${d.gold?d.gold.toLocaleString()+' G':itName(d.it)+(d.it.n>1?' ×'+d.it.n:'')} を拾いました`,'it')}}
 if(Array.isArray(r.gv))for(const rq of myReqs.filter(q=>q.p===peer&&r.gv.some(g=>Array.isArray(g)&&g[0]===me&&g[1]===q.i&&g[2]===q.t))){const w=rq.raw;myReqs=myReqs.filter(q=>q!==rq);if(myReq===rq)myReq=null;
  if(w.g){const g=Math.max(0,Math.min(1e12,Math.floor(+w.g||0)));P.gold+=g;sfx('coin',.6);popText(P.x,P.y-80,g.toLocaleString()+' G','#ffe08a',14)}
  else{const it=unslim(w);if(it){const nm=itName(it)+(it.n>1?' ×'+it.n:'');if(addItem(it)){sfx('item',.6);popText(P.x,P.y-80,nm,it.cat==='eq'?RAR[it.r].c:'#fff',14,1.1);slog(`アイテムを手に入れました：${nm}`,'it')}else{const c={x:P.x,y:P.y-30,vy:-300,vx:0,it,t:0,ground:false};drops.push(c);placeDrop(c,it)}}}
  uiDirty();persist();sendPresence(true)}
}
function syncDrops(dt){
 drpT-=dt;if(drpT>0)return;drpT=.2;const n0=DRP.length;DRP=DRP.filter(d=>Date.now()-d.t<DRP_LIFE*1000);if(DRP.length!==n0)sendPresence(true);
 if(myReq&&Date.now()-myReq.t>5000)myReq=null;
 const have=new Set(),want=new Map();for(const d of DRP)if(d.m===mapId&&d.ch===myCh)want.set('me:'+d.i,{own:d.i,x:d.x,y:d.y,raw:null,d});
 for(const [p,o] of others)for(const e of o.dr||[])if(Array.isArray(e)&&e[1]===mapId&&e[4]&&typeof e[4]==='object')want.set(p+':'+e[0],{rem:{p,i:e[0],raw:e[4]},x:+e[2]||0,y:+e[3]||0,raw:e[4]});
 const kOf=c=>c.own?'me:'+c.own:c.rem?c.rem.p+':'+c.rem.i:'';
 for(const c of [...drops,...coins]){const k=kOf(c);if(!k||c.fly)continue;if(!want.has(k))c.done=1;else have.add(k)}
 for(const [k,w] of want)if(!have.has(k)){const b={x:Math.max(10,Math.min(M.w-10,w.x)),y:Math.min(M.ground,w.y),vx:0,vy:0,t:1,ground:true};if(w.own)b.own=w.own;else b.rem=w.rem;
  const g=w.d?w.d.gold:w.raw.g;if(g)coins.push({...b,v:Math.max(1,Math.floor(+g||0))});else{const it=w.d?w.d.it:peekItem(w.raw);if(it)drops.push({...b,it})}}
}
/* まわりの人にも見える演出：レベルアップ・転職・強化・上限解放・エアステップ */
function enhFx(lm,x,y,rem){const c=lm?'#ff6a8a':'#6ab4ff';stage(x,y,1,{rem}).cir(x,y,90,c,lm?8:6,1).pil(x,y,80,220,c,.1,.7).p({k:'star',c:[c,'#fff'],n:18,x,y:y-30,a:[-2.5,-.6],v:[120,330],g:240,l:1.1,dl:.3})}
const failFx=(x,y,rem)=>stage(x,y,1,{rem}).p({k:'smoke',c:'#8a8a98',n:9,x,y:y-30,v:[30,110],l:.8,s:1,grow:1,g:-50});
const EVF={'!lv':(o,x,y)=>{lvFx(0,x,y,1);texts.push({x,y:y-130,s:'LEVEL UP!',dm:'n',size:32,t:0,life:1.8});sfx('lvup',.4)},'!job':(o,x,y)=>{lvFx(1,x,y,1);popText(x,y-130,'転職！','#c8e8ff',22,1.8);sfx('lvup',.4)},
 '!enh':(o,x,y)=>{enhFx(0,x,y,1);popText(x,y-110,'強化！','#a8d8ff',16,1.2);sfx('enh',.35)},'!lim':(o,x,y)=>{enhFx(1,x,y,1);popText(x,y-110,'上限解放！','#ffb0c4',18,1.4);sfx('limit',.4)},'!limx':(o,x,y)=>{failFx(x,y,1)},
 '!air':(o,x,y,d)=>fx.push({k:'after',x,y,dir:d,t:0,life:.35,o:1}),'!up':(o,x,y)=>fx.push({k:'upafter',x,y,t:0,life:.4,o:1})};
let evT={};const pushEv=id=>{const n=performance.now();if(!P||TRIAL||n-(evT[id]||-9e9)<(id==='!lv'?900:120))return;evT[id]=n;pushCast(id)};
