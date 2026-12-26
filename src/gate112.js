/* ===== v112 ボスへの出撃：受付と同じマップにいる仲間が、同時に入る。途中からは入れない =====
   myBoss＝この回だけの番号。番号が違う人とは、ダメージも姿も別になる。presence の bs=[番号,部屋,行く人のuid] */
let myBoss='',bsOut=null,bsGo=null;const bsSeen=new Set();
const bsMates=rid=>partyOf().filter(o=>o.m===mapId&&o.hp>0&&o.lv>=BROOMS[rid].min);
function bsStart(rid){
 if(bsGo)return;const L=bsMates(rid),low=partyOf().filter(o=>o.m===mapId&&!L.includes(o));if(low.length)addLog('',`${low.map(o=>o.name).join('・')} は、レベルが足りないか倒れているので行けません。`,1);
 const id='b'+Date.now().toString(36)+Math.random().toString(36).slice(2,6);bsOut=[id,rid,L.map(o=>o.u)];bsSeen.add(id);sendPresence(true);bsCount(id,rid,null,L.length+1)}
function bsCount(id,rid,from,n){
 const T=performance.now()+5000,mp=mapId,d=$('dlg'),bs=d.querySelector('.bs');bs.innerHTML='';d.querySelector('canvas').getContext('2d').clearRect(0,0,300,300);d.querySelector('h3').textContent='ボスへ出撃';
 const stop=t=>{clearInterval(bsGo.iv);bsGo=null;d.style.display='none';if(!from){bsOut=null;sendPresence(true)}if(t){toast(t);addLog('',t,1)}};
 const c=document.createElement('button');c.textContent=from?'今回は行かない':'出撃をやめる';c.addEventListener('click',()=>stop(from?'出撃を見送りました':'出撃をやめました'));bs.append(c);d.style.display='block';let last=9;
 const tick=()=>{const l=Math.ceil((T-performance.now())/1000);if(mapId!==mp||P.hp<=0){stop('この場所にいないので、出撃しません');return}
  if(from){const o=infWho(from);if(!o||!o.bs||o.bs[0]!==id){if(o&&(!BROOMS[o.mr]||o.bi!==id)){stop('出撃が取りやめになりました');return}}}
  d.querySelector('p').textContent=`${MAPS[rid].name}（${MOBS[BROOMS[rid].boss].name}）\nあと ${Math.max(0,l)} 秒で、${n}人いっしょに出撃します。途中からは入れません。`;d.querySelector('p').style.whiteSpace='pre-line';d.style.display='block';if(l!==last&&l>0&&l<4)sfx('btn',.8);last=l;
  if(l<=0){clearInterval(bsGo.iv);bsGo=null;d.style.display='none';enterBoss(id,rid);if(!from)setTimeout(()=>{bsOut=null;sendPresence(true)},4000)}};
 bsGo={id,iv:setInterval(tick,100)};tick()}
function bsRecv(o,r){
 o.mr=r.m;o.bi=typeof r.bi==='string'?r.bi.slice(0,30):'';o.bs=Array.isArray(r.bs)&&typeof r.bs[0]==='string'&&BROOMS[r.bs[1]]&&Array.isArray(r.bs[2])?r.bs:null;
 if(BROOMS[r.m]&&r.m===mapId&&(!myBoss||o.bi!==myBoss))o.m=r.m+'#';
 if(!o.bs||bsSeen.has(o.bs[0]))return;if(!myParty||o.pty!==myParty||!o.bs[2].includes(P.uid)||o.m!==mapId||TRIAL||P.hp<=0)return;bsSeen.add(o.bs[0]);if(bsGo||P.lv<BROOMS[o.bs[1]].min)return;if(TR.st)tradeEnd('ボスへ出撃するので、交換をやめました。');sfx('warn',.6);bsCount(o.bs[0],o.bs[1],o.u,o.bs[2].length+1)}
/* ボスが落とす専用装備：自分の職業が付けられる物だけ。Lv.45からは2次職の専用 */
function bossGear(lv,plain){const L=lineage(P.job),c=(lv>=45&&L[2])||L[1]||['warrior','mage','archer','thief'][Math.floor(Math.random()*4)],T=JOBS[c].tier===2?c:c;let it;for(let i=0;i<60;i++){it=makeItem(lv,plain?{slot:['wpn',...Object.keys(CPART[lineOf(T)])][Math.floor(Math.random()*(1+Object.keys(CPART[lineOf(T)]).length))],lv}:undefined);if(it.slot==='wpn'||CPART[lineOf(T)][it.slot])break}return makeCls(it,T)}
