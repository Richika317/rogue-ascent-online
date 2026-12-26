/* ===== v096 倉庫：この端末の全キャラで共有（ra_wh）。1回ごとに読んで書くので、別のタブで開いていてもずれない ===== */
const WH_N=96;let whTab='eq';
function whGet(){let w=null;try{w=JSON.parse(localStorage.getItem('ra_wh')||'null')}catch(e){}w=w&&typeof w==='object'?w:{};const o={gold:Math.max(0,Math.floor(+w.gold||0))};for(const t of['eq','use','etc'])o[t]=Array.from({length:WH_N},(_,i)=>{const it=Array.isArray(w[t])?w[t][i]:null;return it&&it.cat===t?it:null});return o}
function whSet(w){try{localStorage.setItem('ra_wh',JSON.stringify(w));return true}catch(e){toast('倉庫に保存できませんでした');return false}}
const whEmpty=w=>!w.gold&&['eq','use','etc'].every(t=>!w[t].some(Boolean));
/* 入る数だけ入れて、入った数を返す */
function whPut(arr,it,n){if(it.cat==='eq'){const i=arr.indexOf(null);if(i<0)return 0;arr[i]=it;return 1}
 const mx=stackMax(it.cat,it.id);let k=n;for(const s of arr)if(k&&s&&s.id===it.id&&s.n<mx){const a=Math.min(k,mx-s.n);s.n+=a;k-=a}
 while(k>0){const i=arr.indexOf(null);if(i<0)break;const a=Math.min(k,mx);arr[i]={cat:it.cat,id:it.id,n:a};k-=a}return n-k}
function whDone(){sfx('item',.5);hideTip();persist();refreshWins()}
function whIn(tab,i){
 if(TRIAL)return;const it=P.pouch[tab][i];if(!it)return;
 const go=n=>{if(!isOpen('whw')||P.pouch[tab][i]!==it)return;const w=whGet(),k=whPut(w[tab],it,Math.min(n,it.n||1));if(!k){toast('倉庫の'+TABN[tab]+'欄がいっぱいです');return}if(!whSet(w))return;if(it.cat==='eq'||k>=it.n)P.pouch[tab][i]=null;else it.n-=k;whTab=tab;whDone()};
 if(it.cat!=='eq'&&it.n>1)askNum(`${itName(it)} をいくつ預けますか？`,it.n,go,it.n);else go(1)}
function whOut(tab,i){
 if(TRIAL)return;const it=whGet()[tab][i];if(!it)return;const key=JSON.stringify(it);
 const go=n=>{if(!isOpen('whw'))return;const w=whGet(),x=w[tab][i];if(JSON.stringify(x)!==key){toast('倉庫の中身が変わりました');renderWh();return}
  const k=it.cat==='eq'?whPut(P.pouch.eq,{...x,id:P.iid++},1):whPut(P.pouch[tab],x,Math.min(n,x.n));if(!k){toast(TABN[tab]+'欄がいっぱいです');return}
  if(x.cat==='eq'||k>=x.n)w[tab][i]=null;else x.n-=k;whSet(w);WIN.invw.body.dataset.tab=tab;whDone()};
 if(it.cat!=='eq'&&it.n>1)askNum(`${itName(it)} をいくつ取り出しますか？`,it.n,go,it.n);else go(1)}
function whSort(){const w=whGet(),t=whTab,a=w[t].filter(Boolean),b=Array(WH_N).fill(null);if(t==='eq')a.sort((x,y)=>String(x.slot).localeCompare(String(y.slot))||y.lv-x.lv||y.r-x.r);else a.sort((x,y)=>String(x.id).localeCompare(String(y.id)));for(const it of a)whPut(b,it,it.n||1);w[t]=b;whSet(w);renderWh()}
function renderWh(){
 const w=whGet(),b=WIN.whw.body,t=whTab,a=w[t],st=b.querySelector('.whg')?.scrollTop||0;
 b.innerHTML=`<div style="width:min(366px,90vw)"><div class="tabs">${Object.keys(TABN).map(k=>`<button data-wt="${k}" class="${k===t?'on':''}">${TABN[k]}</button>`).join('')}</div>
 <div class="grid whg" data-drop="wh" style="grid-template-columns:repeat(6,minmax(0,1fr));height:280px;overflow-y:scroll">${a.map((it,i)=>`<div class="cell ${it&&it.cat==='eq'?'r'+it.r:''}" data-drop="wh" ${it?`data-dg="wh" data-tab="${t}" data-i="${i}" data-tip="wh:${t}:${i}"`:''}>${icon(it,it&&it.n>1?`<em>${it.n}</em>`:'')}</div>`).join('')}</div>
 <div class="slotadd"><button class="chip" id="whsort" style="padding:2px 12px;font-size:12px">整理</button><small>枠 ${a.filter(Boolean).length} / ${WH_N}</small></div>
 <div style="display:flex;justify-content:space-between;align-items:center;margin:6px 0"><b style="color:#ffe08a">倉庫 ${w.gold.toLocaleString()} G</b><span><button class="chip" id="whgi" style="padding:2px 10px;font-size:12px">お金を預ける</button> <button class="chip" id="whgo" style="padding:2px 10px;font-size:12px">引き出す</button></span></div>
 <small class="ivh">ドラッグかダブルクリックで、預ける・取り出す。ここに入れた物とお金は、この端末のほかのキャラでも取り出せます。</small></div>`;
 b.querySelector('.whg').scrollTop=st;
 b.querySelectorAll('[data-wt]').forEach(x=>x.addEventListener('click',()=>{whTab=x.dataset.wt;WIN.invw.body.dataset.tab=whTab;hideTip();renderWh();if(isOpen('invw'))renderInv()}));
 $('whsort').addEventListener('click',()=>{whSort();sfx('btn')});
 $('whgi').addEventListener('click',()=>{if(P.gold<1){toast('お金がありません');return}askNum('預けるお金',Math.floor(P.gold),n=>{n=Math.min(n,Math.floor(P.gold));if(!(n>0)||!isOpen('whw'))return;const w=whGet();w.gold+=n;if(!whSet(w))return;P.gold-=n;whDone()},Math.floor(P.gold))});
 $('whgo').addEventListener('click',()=>{const g=whGet().gold;if(g<1){toast('倉庫にお金がありません');return}askNum('引き出すお金',g,n=>{const w=whGet();n=Math.min(n,w.gold);if(!(n>0)||!isOpen('whw'))return;w.gold-=n;if(!whSet(w))return;P.gold+=n;whDone()},g)});
}
