/* ===== 装備強化：枠に装備を置いて強化する ===== */
let enhLast=null;
function enhPut(it){if(!it)return;if(it.cat!=='eq'){toast('強化できるのは装備だけです');return}
 const all=[...Object.values(P.eq),...P.pouch.eq].filter(Boolean);if(it.id==null||all.some(x=>x!==it&&x.id===it.id)){it.id=P.iid++}
 if(!enhSel||enhSel.id!==it.id)enhLast=null;enhSel={id:it.id};sfx('item',.6);renderEnh();hideTip()}
function enhItem(){if(!enhSel)return null;return Object.values(P.eq).find(x=>x&&x.id===enhSel.id)||P.pouch.eq.find(x=>x&&x.id===enhSel.id)||null}
const enhNext=it=>{const n={...it};if((it.enh||0)<10)n.enh=(it.enh||0)+1;else if((it.lim||0)<10)n.lim=(it.lim||0)+1;else return null;return n};
const enhVals=it=>{const mu=eqMul(it),o=[];for(const k in ST_N)if(it[k])o.push([ST_N[k],Math.round(it[k]*mu),'']);for(const [a,h] of[[it.cb,'職業ボーナス '],[it.opt,'追加 ']])for(const x of a||[])o.push([h+OPT_N[x.k],fmtV(x.v,mu),x.k==='cri'||x.k==='eva'?'%':'']);return o};
function renderEnh(){
 const w=WIN.enhw.body,it=enhItem(),nx=it&&enhNext(it),e=it?it.enh||0:0,l=it?it.lim||0:0,worn=it&&Object.values(P.eq).includes(it);
 const slot=(x,tip,cap,drop)=>`<div class="ens"><small>${cap}</small><div class="enq" ${drop?'data-drop="enh"':''} ${x?`data-tip="enh:${tip}"`:''}>${x?icon(x):`<span>${drop?'ここに<br>装備を<br>置く':'？'}</span>`}</div></div>`;
 const bar=(n,c,t)=>`<div class="enb"><small>${t}</small>${Array.from({length:10},(_,k)=>`<i style="background:${k<n?c:'#2a313b'}"></i>`).join('')}<b>${n}/10</b></div>`;
 let rows='',need='',btn='',cost=null;
 if(it){const a=enhVals(it),b=nx?enhVals(nx):null,pv=enhLast&&enhLast.id===it.id?enhLast.v:null;
  rows=a.map((r,i)=>`<div><span>${r[0]}</span><b>${pv&&pv[i]&&pv[i][1]!==r[1]?`<s>${pv[i][1]}${r[2]}</s>`:''}${r[1]}${r[2]}</b><em>${b?`→ ${b[i][1]}${r[2]}`:'MAX'}</em></div>`).join('');
  const has=countEtc('estone'),hl=countEtc('lstone');
  if(e<10){const c=enhCost(it);cost=c;need=`<div>強化石 <b class="${has>=c.st?'ok':'ng'}">${has.toLocaleString()} / ${c.st}</b></div><div>お金 <b class="${P.gold>=c.g?'ok':'ng'}">${c.g.toLocaleString()} G</b></div><div>成功率 <b class="ok">100%</b></div>`;btn=`<button class="chip" id="doenh" ${has>=c.st&&P.gold>=c.g?'':'disabled'}>強化する</button>`}
  else if(l<10){const c=limCost(it),r=limRate(it);cost=c;need=`<div>リミットストーン <b class="${hl>=c.st?'ok':'ng'}">${hl.toLocaleString()} / ${c.st}</b></div><div>お金 <b class="${P.gold>=c.g?'ok':'ng'}">${c.g.toLocaleString()} G</b></div><div>成功率 <b class="${r>=.5?'ok':'ng'}">${Math.round(r*100)}%</b></div>`;btn=`<button class="chip" id="dolim" ${hl>=c.st&&P.gold>=c.g?'':'disabled'}>上限解放する</button>`}
  else btn='<b style="color:#d8a8ff">強化も上限解放もMAXです</b>'}
 w.innerHTML=`<div class="enhw"><div class="ent">${slot(it,'now','いまの装備',1)}<div class="ena">▶</div>${slot(nx,'next',e<10||!it?'強化した後':'上限解放した後',0)}</div>
  <div class="enn">${it?`<b style="color:${RAR[it.r].c}">${esc(it.name)}${eqTag(it)}</b><small>${worn?'装備中　':''}Lv.${it.lv} ${SLOTS[it.slot]}</small>`:'<b>装備を置いてください</b><small>持ち物や装備の窓から、つかんで上の枠へ</small>'}</div>
  <div class="enr">${rows}</div>${bar(e,'#3a9aff','強化')}${bar(l,l>=10?'#c06aff':'#ff4a4a','上限解放')}
  <div class="end">${need}</div><div class="eng">${btn}${it?'<button class="chip" id="enhoff">はずす</button>':''}</div>
  <p class="enp"><small>${it&&e>=10&&l<10?'失敗しても上限は下がりませんが、使ったリミットストーンとお金はなくなります。':'強化石は、敵の素材を右クリック→「分解する」で手に入ります。リミットストーンはボスが落とします。'}</small></p></div>`;
 const off=$('enhoff');if(off)off.addEventListener('click',()=>{enhSel=null;enhLast=null;hideTip();renderEnh()});
 const keep=()=>{enhLast={id:it.id,v:enhVals(it)}};
 const de=$('doenh');if(de)de.addEventListener('click',()=>{if(countEtc('estone')<cost.st||P.gold<cost.g)return;keep();takeEtc('estone',cost.st);P.gold-=cost.g;it.enh=(it.enh||0)+1;afterEnh(it,`${it.name} を +${it.enh} に強化した！`)});
 const dl=$('dolim');if(dl)dl.addEventListener('click',()=>{if(countEtc('lstone')<cost.st||P.gold<cost.g)return;keep();takeEtc('lstone',cost.st);P.gold-=cost.g;if(Math.random()<limRate(it)){it.lim=(it.lim||0)+1;afterEnh(it,`${it.name} の上限を +${it.lim} 解放した！`)}else{enhLast=null;sfx('fail',.8);stage(P.x,P.y,1).p({k:'smoke',c:'#8a8a98',n:9,x:P.x,y:P.y-30,v:[30,110],l:.8,s:1,grow:1,g:-50});const m=`上限解放に失敗した…（リミットストーンとお金はなくなりました）`;toast(m);slog(m,'');renderEnh();uiDirty();persist()}});
}
