/* ===== 持ち物：ページ分け（24枠ずつ）／全部表示（その種類の枠を全部） ===== */
const INV_PG=24;let invPg={eq:0,use:0,etc:0};
function invCols(n){const mh=Math.max(4,Math.floor((innerHeight-270)/47)),mw=Math.max(6,Math.min(18,Math.floor((innerWidth-70)/47)));let c=6;while(c<mw&&Math.ceil(n/c)>mh)c++;return[c,Math.min(mh,Math.ceil(n/c)),Math.ceil(n/c)>mh]}
function renderInv(){
 const p=P,w=WIN.invw.body,shopOn=isOpen('shop');if(!w.dataset.tab)w.dataset.tab='eq';const full=!!OPT.invFull,tab=w.dataset.tab,arr=p.pouch[tab],og=w.querySelector('.grid'),st=og&&og.dataset.g===tab?og.scrollTop:0;
 const pages=Math.ceil(arr.length/INV_PG),pg=invPg[tab]=Math.min(invPg[tab]||0,pages-1),from=full?0:pg*INV_PG,list=full?arr:arr.slice(from,from+INV_PG),[cols,rows,scr]=full?invCols(arr.length):[6,4,false];
 const cell=(it,i)=>`<div class="cell ${it&&it.cat==='eq'?'r'+it.r+(p.lv<it.lv?' lo':'')+(canWear(it)?'':' nojob'):''}" data-drop="inv" data-tab="${tab}" data-i="${i}" ${it?`data-dg="inv" data-tip="inv:${tab}:${i}"`:''}>${icon(it,(it&&it.n>1?`<em>${it.n}</em>`:'')+(it&&shopOn?`<b class="pr">${sellPrice(it).toLocaleString()}</b>`:''))}</div>`;
 w.innerHTML=`<div class="ivw ${full?'full':''}" ${full?`style="width:${Math.max(366,cols*47-5+(scr?12:0))}px"`:''}><div class="ivm"><div class="tabs">${Object.keys(TABN).map(t=>`<button data-tab="${t}" class="${t===tab?'on':''}">${TABN[t]}</button>`).join('')}</div><button class="chip" id="invmode" style="padding:2px 10px;font-size:12px">${full?'ページ分けにする':'全部表示にする'}</button></div>
 <div class="grid" data-g="${tab}" style="grid-template-columns:repeat(${cols},${full?'42px':'minmax(0,1fr)'});height:${rows*(full?47:57)-5}px;overflow-y:${scr?'scroll':'hidden'}">${list.map((it,i)=>cell(it,from+i)).join('')}</div>
 ${full?'':`<div class="ivp">${Array.from({length:pages},(_,k)=>`<button data-pg="${k}" data-drop="invpg" class="${k===pg?'on':''}">${k+1}</button>`).join('')}</div>`}
 <div class="slotadd"><button class="chip" id="invsort" style="padding:2px 12px;font-size:12px">整理</button><small>枠 ${arr.filter(Boolean).length} / ${arr.length}（最大${SLOT_MAX}）</small>${arr.length<SLOT_MAX?`<button class="chip" id="slotplus" style="padding:2px 8px;font-size:12px">＋6枠　${slotCost(tab).toLocaleString()} G</button>`:'<small style="color:#9af0a0">枠はMAX</small>'}</div>
 <div class="ivg"><b style="color:#ffe08a">${p.gold.toLocaleString()} G</b><button class="chip" id="gdrop" style="padding:2px 8px;font-size:12px">落とす</button></div>
 <small class="ivh">${shopOn?'右クリック・ダブルクリックで売る（数字は1個の売値）':'ダブルクリックで使う・装備。消費アイテムは「キー設定」のキーに置けます。窓の外へドラッグすると地面に置きます。'}</small></div>`;
 if(st)w.querySelector('.grid').scrollTop=st;
 w.querySelectorAll('.tabs [data-tab]').forEach(b=>b.addEventListener('click',()=>{w.dataset.tab=b.dataset.tab;renderInv();invFit()}));
 w.querySelectorAll('[data-pg]').forEach(b=>b.addEventListener('click',()=>{invPg[tab]=+b.dataset.pg;hideTip();renderInv()}));
 $('invsort').addEventListener('click',()=>{sortInv(tab);sfx('btn')});
 $('gdrop').addEventListener('click',()=>askNum('落とすお金',P.gold,n=>dropGold(n)));
 const sp=$('slotplus');if(sp)sp.addEventListener('click',()=>slotAsk(tab));
 $('invmode').addEventListener('click',()=>{OPT.invFull=full?0:1;try{localStorage.setItem('ra_opt',JSON.stringify(OPT))}catch(x){}sfx('btn');hideTip();renderInv();invFit()});
}
/* 窓が画面からはみ出さないように寄せる */
function invFit(){const e=WIN.invw.el,r=e.getBoundingClientRect();e.style.left=Math.max(4,Math.min(innerWidth-r.width-4,r.left))+'px';e.style.top=Math.max(4,Math.min(innerHeight-r.height-4,r.top))+'px'}
/* ページの番号に落としたら、そのページの空いている枠へ移す */
function invToPage(tab,i,k){const a=P.pouch[tab],s=k*INV_PG;for(let j=s;j<Math.min(a.length,s+INV_PG);j++)if(!a[j]){a[j]=a[i];a[i]=null;return}toast((k+1)+'ページは空きがありません')}
