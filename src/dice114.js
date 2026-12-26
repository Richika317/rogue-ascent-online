/* ===== v114 運命のサイコロ：装備の追加能力（緑の文字）を、行数はそのままで種類も数値も引き直す ===== */
let dcSel=null,dcRoll=0,dcOld=null;
const dcItem=()=>dcSel==null?null:Object.values(P.eq).find(x=>x&&x.id===dcSel)||P.pouch.eq.find(x=>x&&x.id===dcSel)||null;
const dcLine=(o,mu)=>`${OPT_N[o.k]} +${fmtV(o.v,mu)}${o.k==='cri'||o.k==='eva'?'%':''}`;
function dcOpts(it){const n=it.opt.length,o=[];while(o.length<n)o.push(...rollOpts(it.lv,it.r));return o.slice(0,n)}
function dicePut(it){if(!it||dcRoll)return;if(it.cat!=='eq'){toast('サイコロを使えるのは装備だけです');return}if(!it.opt||!it.opt.length){toast('この装備には、緑の追加能力がついていません');return}
 const all=[...Object.values(P.eq),...P.pouch.eq].filter(Boolean);if(it.id==null||all.some(x=>x!==it&&x.id===it.id))it.id=P.iid++;dcSel=it.id;dcOld=null;sfx('item',.6);hideTip();renderDice()}
const DICE_SVG=(n,s=64)=>{const P9={1:[[32,32]],2:[[20,20],[44,44]],3:[[19,19],[32,32],[45,45]],4:[[20,20],[44,20],[20,44],[44,44]],5:[[19,19],[45,19],[32,32],[19,45],[45,45]],6:[[20,17],[44,17],[20,32],[44,32],[20,47],[44,47]]}[n];return`<svg viewBox="0 0 64 64" width="${s}" height="${s}"><rect x="5" y="5" width="54" height="54" rx="12" fill="#fff6d8" stroke="#5a2a7a" stroke-width="4"/><path d="M12 46V18Q12 12 18 12H46" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/>${P9.map(([x,y])=>`<circle cx="${x}" cy="${y}" r="${n===1?9:5.5}" fill="${n===1?'#e8385a':'#7a3ab8'}"/>`).join('')}</svg>`};
function renderDice(){
 const w=WIN.dicew.body,it=dcItem(),has=countEtc('fdice'),mu=it?eqMul(it):1,worn=it&&Object.values(P.eq).includes(it);
 const col=(L,c)=>L.map(o=>`<div style="color:${c}">${dcLine(o,mu)}</div>`).join('');
 w.innerHTML=`<div class="enhw"><div class="ent"><div class="ens"><small>装備</small><div class="enq" data-drop="dice" ${it?'data-tip="dice:now"':''}>${it?icon(it):'<span>ここに<br>装備を<br>置く</span>'}</div></div><div id="dcbox" class="${dcRoll?'on':''}">${DICE_SVG(dcRoll?1+Math.floor(Math.random()*6):6)}</div></div>
 <div class="enn">${it?`<b style="color:${RAR[it.r].c}">${esc(it.name)}${eqTag(it)}</b><small>${worn?'装備中　':''}Lv.${it.lv} ${SLOTS[it.slot]}</small>`:'<b>装備を置いてください</b><small>持ち物や装備の窓から、つかんで上の枠へ</small>'}</div>
 ${it?`<div class="dcr">${dcOld?`<div><small>前</small>${col(dcOld,'#8fa3a8')}</div><i>▶</i>`:''}<div><small>${dcOld?'今':'今の追加能力'}</small><div id="dcnow">${col(it.opt,'#7ae08a')}</div></div></div>`:''}
 <div class="end"><div>運命のサイコロ <b class="${has?'ok':'ng'}">${has.toLocaleString()} / 1</b></div></div>
 <div class="eng">${it?`<button class="chip" id="dcgo" ${has&&!dcRoll?'':'disabled'}>サイコロを振る</button><button class="chip" id="dcoff" ${dcRoll?'disabled':''}>はずす</button>`:''}</div>
 <p class="enp"><small>緑の追加能力の種類と数値が、すべてランダムに変わります。行の数・レア度・強化はそのままです。前の能力には戻せません。</small></p></div>`;
 const g=$('dcgo');if(g)g.addEventListener('click',diceGo);const f=$('dcoff');if(f)f.addEventListener('click',()=>{dcSel=null;dcOld=null;hideTip();renderDice()})}
function diceGo(){
 const it=dcItem();if(!it||dcRoll||!it.opt||!it.opt.length||P.hp<=0)return;if(countEtc('fdice')<1){toast('運命のサイコロがありません');return}
 takeEtc('fdice',1);dcOld=it.opt.map(o=>({...o}));it.opt=dcOpts(it);derive();P.hp=Math.min(P.hp,P.mhp);P.mp=Math.min(P.mmp,P.mp);persist();dcRoll=1;hideTip();sfx('btn',.8);renderDice();
 const mu=eqMul(it),t0=performance.now(),id=it.id,tm=setInterval(()=>{const b=$('dcbox'),n=$('dcnow'),end=performance.now()-t0>650;
  if(!end){if(b)b.innerHTML=DICE_SVG(1+Math.floor(Math.random()*6));if(n)n.innerHTML=dcOpts(it).map(o=>`<div style="color:#ffe08a">${dcLine(o,mu)}</div>`).join('');return}
  clearInterval(tm);dcRoll=0;sfx('enh',.8);enhFx(0,P.x,P.y);pushEv('!enh');slog(`${it.name} の追加能力が変わった：${it.opt.map(o=>dcLine(o,mu)).join('、')}`,'it');if(isOpen('dicew'))renderDice();uiDirty()},70)}
