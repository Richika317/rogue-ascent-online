/* ===== v109 情報窓：ほかの人の装備とステータス。頼まれた時だけ送る（iq＝見せて、ie＝見せる） ===== */
let infU='',infQ=null,infAns=0;const infC=new Map();
const INF_K=['lv','cp','mhp','mmp','atk','mag','def','cri','eva','str','dex','int','vit'];
function infMine(){const b=P.eqb||{},e={};for(const k in P.eq)if(P.eq[k]){const s=slim(P.eq[k]);delete s.price;delete s.c;e[k]=s}
 return{s:[P.lv,cpower(),P.mhp,P.mmp,P.atk,P.mag,P.def,P.cri*100,P.eva*100,P.st.str+(b.str||0),P.st.dex+(b.dex||0),P.st.int+(b.int||0),P.st.vit+(b.vit||0)].map(x=>+(+x).toFixed(1)),e}}
const infQOut=()=>infQ&&Date.now()-infQ[1]<8000?infQ:null,infEOut=()=>performance.now()<infAns&&!TRIAL?infMine():null;
function infSeen(o,r){
 if(Array.isArray(r.iq)&&r.iq[0]===P.uid&&r.iq[1]!==o.iqL){o.iqL=r.iq[1];infAns=performance.now()+7000;sendPresence(true);setTimeout(()=>sendPresence(true),7200)}
 if(r.ie&&typeof r.ie==='object'&&infU&&o.u===infU&&!(infC.has(infU)&&infC.get(infU).raw===JSON.stringify(r.ie))){const s={},E=r.ie.e&&typeof r.ie.e==='object'?r.ie.e:{},eq={};INF_K.forEach((k,i)=>s[k]=Math.max(0,Math.min(1e12,+(Array.isArray(r.ie.s)?r.ie.s[i]:0)||0)));
  for(const k of INF_SL)if(E[k]&&typeof E[k]==='object'){const it=peekItem({...E[k],c:'eq'});if(it&&it.slot===slotType(k))eq[k]=it}infC.set(infU,{s,eq,raw:JSON.stringify(r.ie)});if(isOpen('infow'))renderInfo()}}
const INF_SL=['ring1','ring2','ring3','ring4','head','face','eye','ear','neck1','neck2','cape','shoulder','body','bottom','glove','shoes','wpn','sub','belt'];
const infWho=u=>[...others.values()].find(o=>o.u===u);
function infOpen(u){infU=u;if(u!==P.uid){infC.delete(u);infQ=[u,Date.now()];sendPresence(true);setTimeout(()=>{if(infU===u&&isOpen('infow')&&!infC.has(u))renderInfo(1)},7000)}if(isOpen('infow')){renderInfo();front(WIN.infow.el)}else openWin('infow')}
function renderInfo(late){
 const w=WIN.infow.body,me=infU===P.uid,o=me?null:infWho(infU),D=me?{s:Object.fromEntries(infMine().s.map((v,i)=>[INF_K[i],v])),eq:P.eq}:infC.get(infU);
 if(!me&&!o){w.innerHTML='<p style="margin:0">この人は、もう近くのチャンネルにいません。</p>';return}
 const nm=me?P.name:o.name,job=me?P.job:o.job,s=D&&D.s,pet=me?PET.on:o.pet,mp=me?mapId:o.m,n=v=>Math.round(v).toLocaleString();
 const cell=k=>{const it=D&&D.eq[k];return`<div class="eqs" ${it?`data-tip="inf:${k}"`:''}>${it?icon(it):`<small>${D?keyName(k):'…'}</small>`}<span>${keyName(k)}</span></div>`},col=a=>`<div style="display:grid;gap:18px">${a.map(cell).join('')}</div>`,st=(t,v)=>`<div><span>${t}</span><b>${v}</b></div>`;
 w.innerHTML=`<div class="ci" style="width:min(430px,92vw)"><p style="margin:0 0 8px"><b style="font-size:16px;color:#ffe08a">${esc(nm)}</b>　Lv.${me?P.lv:o.lv}　${JOBS[job].name}<br><small>いる場所：${esc(MAPS[mp]?.name||'べつの場所')}${pet&&PETS[pet]?'　ペット：'+PETS[pet].name:''}</small></p>
 <div style="display:flex;gap:8px;align-items:flex-start;justify-content:center">${col(INF_SL.slice(0,4))}${col(INF_SL.slice(4,8))}<canvas id="infcv" width="200" height="300" style="width:110px;height:165px;align-self:center"></canvas>${col(INF_SL.slice(8,12))}${col(INF_SL.slice(12,16))}</div>
 <div style="display:flex;gap:10px;justify-content:center;margin:20px 0 24px">${INF_SL.slice(16).map(cell).join('')}</div>
 ${s?`<div class="big"><span>戦闘力</span><b>${n(s.cp)}</b></div><div class="sec">${st('HP',n(s.mhp))}${st('MP',n(s.mmp))}${st('物理攻撃',n(s.atk))}${st('魔法攻撃',n(s.mag))}${st('防御',n(s.def))}${st('クリティカル率',Math.min(100,s.cri).toFixed(1)+'%')}${st('回避率',s.eva.toFixed(1)+'%')}${st('力',n(s.str))}${st('技',n(s.dex))}${st('魔力',n(s.int))}${st('体力',n(s.vit))}</div>`:`<p style="margin:0;text-align:center"><small>${late?'装備を受け取れませんでした。相手のゲームが古い版かもしれません。':'装備とステータスを読み込んでいます…'}</small></p>`}</div>`;
 const x=$('infcv').getContext('2d');swapCtx(x,()=>{x.save();x.translate(96,262);x.scale(2.4,2.4);drawChibi(0,0,1,'stand',0,me?myLook():lookOf(o.job,o.look,o.ev),1,'ch_'+job);x.restore()})}
/* ===== v109 範囲選択でまとめて売る：お店を開いて、持ち物の空いた所からドラッグ。アイテムの上からは長押ししてドラッグ ===== */
let selIt=new Set(),mq=null,mqT=0;
const mqOk=it=>it&&!it.lk&&!isStone(it),mqGrid=()=>document.querySelector('#winv .grid');
const selVal=()=>[...selIt].reduce((a,it)=>a+sellPrice(it)*(it.cat==='eq'?1:it.n),0);
function selClear(){if(selIt.size){selIt.clear();if(isOpen('invw'))renderInv()}}
function mqStart(e,x,y,add){clearTimeout(mqT);const g=mqGrid();if(!g)return;if(typeof drag!=='undefined'&&drag){if(drag.ghost)drag.ghost.remove();drag=null}hideTip();if(!add)selIt.clear();
 const r=g.getBoundingClientRect(),b=document.createElement('div');b.style.cssText='position:fixed;z-index:2147482990;pointer-events:none;border:1.5px solid #ffe08a;background:rgba(255,210,90,.22);border-radius:3px';document.body.append(b);mq={p:e.pointerId,x0:x,y0:y-r.top+g.scrollTop,x,y,b,base:new Set(selIt)};mqDraw()}
function mqDraw(){const g=mqGrid();if(!mq||!g)return;const r=g.getBoundingClientRect(),ya=mq.y0+r.top-g.scrollTop,l=Math.min(mq.x0,mq.x),R=Math.max(mq.x0,mq.x),t=Math.min(ya,mq.y),B=Math.max(ya,mq.y),a=P.pouch[g.dataset.g];
 const T=Math.max(t,r.top),B2=Math.min(B,r.bottom);Object.assign(mq.b.style,{left:l+'px',top:T+'px',width:R-l+'px',height:Math.max(0,B2-T)+'px'});selIt=new Set(mq.base);
 for(const c of g.children){const q=c.getBoundingClientRect(),it=a[+c.dataset.i];if(mqOk(it)&&q.left<R&&q.right>l&&q.top<B&&q.bottom>t)selIt.add(it);c.classList.toggle('slx',selIt.has(it))}}
document.addEventListener('pointerdown',e=>{
 if(mq||e.button!==0||!playing||lockMode||!isOpen('shop')||!isOpen('invw'))return;const g=e.target.closest&&e.target.closest('#winv .grid');if(!g)return;const r=g.getBoundingClientRect();if(e.clientX>r.left+g.clientWidth)return;
 const add=e.ctrlKey||e.shiftKey||e.metaKey,on=e.target.closest('[data-dg]'),x=e.clientX,y=e.clientY;
 if(!on&&e.pointerType!=='touch'||add&&on){e.preventDefault();e.stopPropagation();mqStart(e,x,y,add);return}
 mqT=setTimeout(()=>{mqStart(e,x,y,add)},300);const mv=q=>{if(Math.hypot(q.clientX-x,q.clientY-y)>6)end()},end=()=>{clearTimeout(mqT);removeEventListener('pointermove',mv,true);removeEventListener('pointerup',end,true)};addEventListener('pointermove',mv,true);addEventListener('pointerup',end,true)},true);
addEventListener('pointermove',e=>{if(!mq||e.pointerId!==mq.p)return;e.stopPropagation();mq.x=e.clientX;mq.y=e.clientY;mqDraw()},true);
const mqEnd=e=>{if(!mq||e.pointerId!==mq.p)return;e.stopPropagation();const m=mq;mq=null;m.b.remove();sfx('btn',.5);renderInv()};addEventListener('pointerup',mqEnd,true);addEventListener('pointercancel',mqEnd,true);
document.addEventListener('contextmenu',e=>{if(mq){e.preventDefault();e.stopPropagation()}},true);
setInterval(()=>{if(!mq)return;const g=mqGrid();if(!g)return;const r=g.getBoundingClientRect(),d=mq.y>r.bottom-14?12:mq.y<r.top+14?-12:0;if(d){g.scrollTop+=d;mqDraw()}},30);
function selSell(){
 const L=[...selIt].filter(mqOk);if(!L.length)return;const v=selVal(),rare=L.filter(it=>it.cat==='eq'&&(it.r>=2||it.enh||it.lim)).length;
 const go=()=>{let g=0,n=0;for(const t of['eq','use','etc'])P.pouch[t].forEach((it,i)=>{if(it&&L.includes(it)&&mqOk(it)){g+=sellPrice(it)*(it.cat==='eq'?1:it.n);P.pouch[t][i]=null;n++}});if(!isFinite(g))g=0;P.gold+=g;selIt.clear();sfx('buy');toast(`${n}枠ぶんを ${g.toLocaleString()} G で売った`);slog(`${n}枠ぶんをまとめて売って ${g.toLocaleString()} G`,'gd');refreshWins();persist()};
 if(rare)ptAsk(`${L.length}枠ぶんを ${v.toLocaleString()} G で売りますか？\nエピック以上か、強化した装備が ${rare}個 入っています。`,go,'まとめて売る');else go()}
/* ===== v109 キャラの名前を変える（最初の画面） ===== */
function renameChar(){
 const c=CH.list[selSlot];if(!c)return;const d=$('dlg'),bs=d.querySelector('.bs');bs.innerHTML='';d.classList.add('ontop');d.querySelector('h3').textContent='名前を変える';d.querySelector('canvas').getContext('2d').clearRect(0,0,300,300);
 d.querySelector('p').innerHTML=`<input id="rnin" maxlength="10" value="${esc(c.name)}" style="width:100%;padding:8px;border-radius:8px;border:1px solid #a8843a;font-size:18px;color:#fff;background:#2a313b"><br><small>10文字まで</small>`;
 const shut=()=>{d.style.display='none';d.classList.remove('ontop')},ok=document.createElement('button'),no=document.createElement('button');ok.className='pri';ok.textContent='この名前にする';no.textContent='やめる';
 ok.addEventListener('click',()=>{const v=$('rnin').value.trim().slice(0,10);if(!v)return;if(CH.list.some(x=>x!==c&&x.name===v)){toast('同じ名前のキャラがいます');return}c.name=v;saveChars();shut();renderSlots()});no.addEventListener('click',shut);bs.append(ok,no);d.style.display='block';const i=$('rnin');i.focus();i.select();for(const k of['keydown','keyup'])i.addEventListener(k,e=>{if(e.key!=='Enter')e.stopPropagation()})}
$('sren').addEventListener('click',renameChar);
