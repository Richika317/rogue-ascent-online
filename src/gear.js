/* ===== 職業専用の装備 ===== it.cls＝職業。その職業と、そこから転職した職業だけが使える */
const CPART={warrior:{head:'兜',body:'鎧',bottom:'腿当て',shoes:'鉄靴',glove:'籠手',sub:'盾',cape:'戦マント',shoulder:'肩当て',belt:'剣帯'},mage:{head:'とんがり帽',body:'ローブ',bottom:'法衣',shoes:'魔法靴',glove:'手飾り',sub:'魔導書',cape:'魔法マント',shoulder:'肩かけ',belt:'飾り帯'},
 archer:{head:'羽根帽子',body:'狩衣',bottom:'狩りズボン',shoes:'ロングブーツ',glove:'弓がけ',sub:'矢筒',cape:'旅マント',shoulder:'革肩当て',belt:'矢帯'},thief:{head:'頭巾',body:'忍び装束',bottom:'忍び袴',shoes:'足袋',glove:'手甲',sub:'投げ刃',cape:'影マフラー',shoulder:'影の肩布',belt:'暗器帯'}};
const CPRE={warrior:['剣士見習いの','鉄壁の','鋼獅子の','森守の','白銀騎士の','蒼き戦星の','黄金獅子の','天聖騎士の','覇星の'],mage:['術師見習いの','灯火の','月読みの','翠霊の','銀月の','蒼星術師の','黄昏の','天聖術師の','星界の'],archer:['狩人見習いの','若鷹の','疾風の','森弓の','銀羽の','蒼鷹の','黄金弦の','天翼の','星射ちの'],thief:['忍び見習いの','影足の','夜猫の','木霊の','銀狼の','蒼影の','黄金蛇の','天夜の','星隠れの'],
 paladin:'聖盾',valkyrie:'戦翼',kensei:'剣聖',sage:'深淵',hoshiyomi:'星詠',bishop:'祈り',sniper:'鷹目',spiritarcher:'精霊',assassin:'宵闇',entertainer:'夢遊園'};
const CMAIN={warrior:'str',mage:'int',archer:'dex',thief:'dex'};
const lineOf=c=>lineage(c)[1];
const canWear=it=>!it.cls||lineage(P.job).includes(it.cls);
/* ふつうの装備を職業専用に作り変える */
function makeCls(it,cls){
 const L=lineOf(cls),ti=tierOf(it.lv),sec=JOBS[cls].tier===2,up=sec?1.25:1.15,s=it.slot;if(s!=='wpn'&&!CPART[L][s])return it;
 it.cls=cls;const part=s==='wpn'?WNAME[JOBS[cls].wpn]:CPART[L][s];it.name=sec?`${CPRE[cls]}・${TIER[ti][1]}${part}`:CPRE[L][ti]+part;
 if(s==='wpn'){it.w=JOBS[cls].wpn;const v=Math.max(it.atk||0,it.mag||0),mg=L==='mage';it.atk=mg?Math.max(1,Math.round(v*.2)):v;if(mg)it.mag=v;else delete it.mag}
 for(const k of['atk','mag','def','hp','mp'])if(it[k])it[k]=Math.round(it[k]*up);
 const b=(a,g)=>Math.max(1,Math.round((a+it.lv*g)*(sec?1.3:1)));it.cb=[{k:CMAIN[L],v:b(2,.16)}];
 it.cb.push(L==='warrior'?{k:'hp',v:b(12,2.4)}:L==='mage'?{k:'mp',v:b(10,2)}:L==='archer'?{k:'cri',v:Math.round(b(10,.06))/10}:{k:'eva',v:Math.round(b(8,.05))/10});
 if(it.r)it.name+=(it.r===3?'★':'')+'（'+RAR[it.r].n+'）';it.price=Math.round(it.price*1.5);return it}
/* 落とす職業：7割は自分の系統、3割はほかの系統 */
function rollCls(lv,own){const ls=['warrior','mage','archer','thief'],mine=lineage(P.job)[1]||ls[Math.floor(Math.random()*4)],L=own||Math.random()<.7?mine:ls[Math.floor(Math.random()*4)];
 if(lv>=45&&Math.random()<.5){const m2=lineage(P.job)[2];if(L===mine&&m2&&Math.random()<.7)return m2;const c=Object.keys(JOBS).filter(j=>JOBS[j].tier===2&&JOBS[j].from===L);return c[Math.floor(Math.random()*c.length)]}return L}
const clsTxt=it=>it.cls?`<br>専用：<b style="color:${canWear(it)?'#9fe0b0':'#ff8a7a'}">${JOBS[it.cls].name}${JOBS[it.cls].tier===1?'系':''}</b>`:'';
const cbTxt=it=>it.cb&&it.cb.length?`<br><span style="color:#ffd87a">職業ボーナス：${it.cb.map(o=>`${OPT_N[o.k]} +${fmtV(o.v,eqMul(it))}${o.k==='cri'||o.k==='eva'?'%':''}`).join('　')}</span>`:'';
/* 今の装備と比べる：付けかえたつもりで能力を計算し、差を出す */
const eqBox=(it,hd)=>`<div class="cmpb">${hd?`<div class="cmph">${hd}</div>`:''}<b style="color:${RAR[it.r].c}">${esc(it.name)}${eqTag(it)}</b><br>${it.enh||it.lim?`<span class="tk">強化 ${it.enh||0}/10　上限解放 ${it.lim||0}/10　能力 ×${eqMul(it).toFixed(2)}</span><br>`:''}${SLOTS[it.slot]}　レア度：${RAR[it.r].n}<br>必要レベル：<span style="color:${P.lv>=it.lv?'#9fe0b0':'#ff8a7a'}">${it.lv}</span>${clsTxt(it)}<br>${itTxt(it)}${cbTxt(it)}${it.opt&&it.opt.length?`<br><span style="color:#7ae08a">${optTxt(it)}</span>`:''}<br><small>売値 ${sellPrice(it).toLocaleString()} G</small></div>`;
function eqDiff(it,key){const S=()=>({cp:cpower(),atk:P.atk,mag:P.mag,def:P.def,hp:P.mhp,mp:P.mmp,cri:P.cri*100,eva:P.eva*100}),hp=P.hp,mp=P.mp,old=P.eq[key];derive();const a=S();P.eq[key]=it;derive();const b=S();if(old)P.eq[key]=old;else delete P.eq[key];derive();P.hp=hp;P.mp=mp;
 const N={cp:'戦闘力',...ST_N,cri:'クリティカル率',eva:'回避率'};return Object.keys(N).map(k=>{const pc=k==='cri'||k==='eva',d=pc?Math.round((b[k]-a[k])*10)/10:Math.round(b[k]-a[k]);return d?`<div class="${k==='cp'?'cp':''}"><span>${N[k]}</span><b class="${d>0?'up':'dn'}">${d>0?'▲ +':'▼ '}${d.toLocaleString()}${pc?'%':''}</b></div>`:''}).join('')}
function eqCompare(it){let key=freeKey(it.slot);if(P.eq[key]&&(it.slot==='ring'||it.slot==='neck'))key=(it.slot==='ring'?['ring1','ring2','ring3','ring4']:['neck1','neck2'])[0];const cur=P.eq[key],ok=canWear(it)&&P.lv>=it.lv,df=eqDiff(it,key);
 return`<div class="cmp">${eqBox(it,'この装備')}${cur?eqBox(cur,'いま付けている装備'):`<div class="cmpb"><div class="cmph">いま付けている装備</div><span style="opacity:.75">なし（${keyName(key)}）</span></div>`}</div><div class="cmpd"><div class="cmph">付けかえると${ok?'':canWear(it)?`（Lv.${it.lv}から）`:'（この職業では使えない）'}</div>${df||'<div>変わらない</div>'}</div>`}
const dropGear=lv=>{const it=makeItem(lv);return Math.random()<.5?makeCls(it,rollCls(it.lv)):it};
