/* ===== v113 マクロ：技を20個まで並べて、1つのキーで順番に出す。P.mac=5本×20マス、キーには 'mc:0'〜'mc:4' ===== */
const MAC_N=5,MAC_K=20;let macTab=0,mcR=null;
const macClean=a=>Array.from({length:MAC_N},(_,i)=>Array.from({length:MAC_K},(_,k)=>{const id=Array.isArray(a)&&Array.isArray(a[i])?a[i][k]:null;return typeof id==='string'&&SK[id]&&SK[id].t!=='pas'?id:null}));
const macIc=n=>`<i class="ic mcic">M${n+1}</i>`,macLen=n=>P.mac&&P.mac[n]?P.mac[n].filter(Boolean).length:0;
function macGo(n){if(!macLen(n)){toast(`マクロ${n+1} に技が入っていません（スキル窓の「マクロ」で入れます）`);return}if(!mcR||mcR.n!==n)mcR={n,i:0}}
/* 使えない技（再使用待ち・MP不足・覚えていない）は飛ばす。押し続けると、最初にもどってくり返す */
function macTick(){
 if(!mcR)return;const p=P,L=(p.mac[mcR.n]||[]);if(p.hp<=0){mcR=null;return}
 for(let c=0;c<=MAC_K;c++){
  while(mcR.i<L.length&&!L[mcR.i])mcR.i++;
  if(mcR.i>=L.length){if(keys['mc:'+mcR.n]&&!mcR.end){mcR.i=0;mcR.end=1;continue}if(!keys['mc:'+mcR.n])mcR=null;else mcR.end=0;return}
  const id=L[mcR.i],s=SK[id],lv=p.sk[id]||0,mv=s.t==='tele'||s.t==='mv';
  if(!(lv>0)&&!s.free||(p.cd[id]||0)>0||p.mp<Math.round((s.mp||0)*(1+.01*(lv-1)))){mcR.i++;continue}
  if(p.pull||p.rope&&!mv)return; /* 鎖で登っている間などは、飛ばさずに待つ */
  /* 攻撃の動きがない技（強化・召喚・回復・守り）は、前の技の動きを待たず、間も空けずに続けて出す */
  if(/^(pbuff|summon|heal|guard|buff)$/.test(s.t)){const w=p.actT;p.actT=0;useSkill(id);p.actT=w;mcR.i++;mcR.end=0;continue}
  if(p.actT<=.009)p.actT=0;if(p.actT>0&&!mv)return;useSkill(id);mcR.i++;mcR.end=0;return}}
function macSet(n,k,id){if(!SK[id]||SK[id].t==='pas'){toast('パッシブは入れられません');return}P.mac[n][k]=id;sfx('btn',.6);refreshWins();persist()}
function renderMac(){
 const w=WIN.macw.body,L=P.mac[macTab],where=Object.keys(P.keys).filter(c=>P.keys[c]==='mc:'+macTab).map(KLAB).join('・');
 w.innerHTML=`<div style="width:min(490px,92vw)"><div class="tabs">${P.mac.map((_,i)=>`<button data-mt5="${i}" class="${i===macTab?'on':''}">マクロ${i+1}${macLen(i)?` <small>${macLen(i)}</small>`:''}</button>`).join('')}</div>
 <div class="mcg">${L.map((id,k)=>`<div class="cell" data-drop="mac" data-n="${macTab}" data-k="${k}" ${id?`data-dg="mac" data-tip="skill:${id}"`:''}><b class="mcn">${k+1}</b>${id?skIcon(id):''}</div>`).join('')}</div>
 <div style="display:flex;align-items:center;gap:12px;margin:12px 0 4px"><div class="cell" data-dg="macro" data-n="${macTab}" style="width:52px;height:52px;cursor:grab">${macIc(macTab)}</div><div style="flex:1"><b>← これをつかんで、キー設定か右下のスロットに置く</b><br><small>${where?`いまのキー：${esc(where)}`:'まだキーに置いていません'}</small></div><span><button class="chip" id="macsk">スキルを開く</button><br><button class="chip" id="mackey" style="margin-top:4px">キー設定を開く</button></span></div>
 <p style="margin:6px 0 0"><small>スキル窓の技を、つかんでマスに置きます（技を1回押すと、空いている次のマスに入ります）。マスの技を押すと外れます。キーを押すと左上から順番に出て、押し続けるとくり返します。再使用待ちやMPが足りない技は飛ばします。</small></p>
 <button class="chip" id="macclr" style="margin-top:6px">このマクロを空にする</button></div>`;
 w.querySelectorAll('[data-mt5]').forEach(b=>b.addEventListener('click',()=>{macTab=+b.dataset.mt5;hideTip();renderMac()}));
 $('macsk').addEventListener('click',()=>openWin('skw'));$('mackey').addEventListener('click',()=>openWin('keyw'));$('macclr').addEventListener('click',()=>{P.mac[macTab]=Array(MAC_K).fill(null);sfx('btn');refreshWins();persist()})}
