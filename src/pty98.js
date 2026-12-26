/* ===== v098 パーティー：キャラごとにセーブして、ログアウトしても続く =====
   P.party={id,jt:入った時刻,ld:[リーダーのuid,時刻],k:[[退出させたuid,時刻]],mem:[{u,n,lv,j,t}]}
   ld と k は全員が送り合い、時刻が新しいほうを採用する */
const ptCh=new Map(),ptOut=new Map();let ptJ=0;
const ptT0=t=>Math.min(Date.now()+3e5,Math.max(0,+t||0)),uidOk=u=>typeof u==='string'&&/^[\w:]{1,40}$/.test(u);
const newUid=()=>'u'+Date.now().toString(36)+Math.random().toString(36).slice(2,8);
function ptClean(p){if(!p||typeof p!=='object'||typeof p.id!=='string'||!p.id||!Array.isArray(p.mem))return null;
 const mem=p.mem.filter(m=>m&&uidOk(m.u)&&typeof m.n==='string'&&JOBS[m.j]&&Date.now()-m.t<14*864e5).slice(0,PT_MAX-1).map(m=>({u:m.u,n:m.n.slice(0,10),lv:Math.max(1,Math.floor(+m.lv||1)),j:m.j,t:+m.t}));
 return mem.length?{id:p.id.slice(0,40),jt:+p.jt||0,ld:Array.isArray(p.ld)&&uidOk(p.ld[0])?[p.ld[0],ptT0(p.ld[1])]:['',0],k:(Array.isArray(p.k)?p.k:[]).filter(x=>Array.isArray(x)&&uidOk(x[0])).slice(-12).map(x=>[x[0],ptT0(x[1])]),mem}:null}
function ptNew(id,jt,lead){P.party={id,jt,ld:lead?[P.uid,Date.now()]:['',0],k:[],mem:[]};ptJ=performance.now();ptOut.clear()}
function ptRestore(){myParty=P.party?P.party.id:'';myInv=null;ptJ=performance.now();ptOut.clear();ptCh.clear();if(!myParty)return;const id=myParty;addLog('','前のパーティーに戻りました。',1);
 setTimeout(()=>{if(myParty===id&&partyOf().length>=PT_MAX){leaveParty();toast('ログアウトしている間に、パーティーがいっぱいになっていました')}},6000)}
const isLead=()=>!!(P&&P.party&&myParty&&P.party.ld[0]===P.uid);
/* 仲間から届いた分を合わせる */
function ptSeen(o,r){o.u=uidOk(r.u)?r.u:'n:'+[...o.name].map(c=>c.codePointAt(0).toString(36)).join('_').slice(0,36);
 if(TRIAL||!P||!P.party||P.party.id!==myParty||!myParty||o.pty!==myParty)return;const p=P.party;
 if(Array.isArray(r.pl)&&uidOk(r.pl[0])){const t=ptT0(r.pl[1]);if(t>p.ld[1]||t===p.ld[1]&&r.pl[0]<p.ld[0]){const was=p.ld[0];p.ld=[r.pl[0],t];if(was!==r.pl[0]){ptSay();uiDirty();sendPresence(true)}}}
 if(Array.isArray(r.pk))for(const x of r.pk.slice(0,12))if(Array.isArray(x)&&uidOk(x[0]))ptKick(x[0],ptT0(x[1]))}
function ptSay(){const m=P.party.mem.find(m=>m.u===P.party.ld[0]);const n=isLead()?P.name:m&&m.n;if(n)addLog('',`パーティーのリーダーは ${n} です。`,1)}
function ptKick(u,t){const p=P.party;if(!p)return;const e=p.k.find(x=>x[0]===u);if(e&&e[1]>=t)return;
 if(u===P.uid){if(t<=p.jt)return;leaveParty(1);toast('パーティーから外されました');addLog('','リーダーがあなたをパーティーから外しました。',1);return}
 if(e)e[1]=t;else p.k.push([u,t]);if(p.k.length>12)p.k.shift();const i=p.mem.findIndex(m=>m.u===u);if(i>=0){addLog('',`${p.mem[i].n} がパーティーから外されました。`,1);p.mem.splice(i,1)}
 uiDirty();sendPresence(true)}
function ptTrack(mem){
 if(TRIAL||!P)return;if(!myParty){P.party=null;return}
 if(!P.party||P.party.id!==myParty)ptNew(myParty,Date.now(),0);
 const p=P.party,L=p.mem,n=Date.now();let ch=0;
 for(const o of mem){if(!o.u||o.u===P.uid)continue;const kx=p.k.find(x=>x[0]===o.u);let m=L.find(x=>x.u===o.u);if(!m){if(kx&&n-kx[1]<4000)continue;m={u:o.u,n:o.name,t:n};L.push(m);ch=1}if(m.lv!==o.lv||m.j!==o.job)ch=1;m.n=o.name;m.lv=o.lv;m.j=o.job;m.t=n}
 for(const m of [...L]){if(mem.some(o=>o.u===m.u)){ptOut.delete(m.u);continue}const o=[...others.values()].find(o=>o.u===m.u&&o.pty!==myParty);if(!o){ptOut.delete(m.u);continue}
  if(!ptOut.has(m.u))ptOut.set(m.u,n);else if(n-ptOut.get(m.u)>3000){L.splice(L.indexOf(m),1);ptOut.delete(m.u);ch=1;addLog('',`${m.n} がパーティーから抜けました。`,1)}}
 while(L.length>PT_MAX-1)L.splice(L.reduce((a,m,i)=>m.t<L[a].t?i:a,0),1);
 // リーダーが抜けていたら、いる人の中の1人が自動で引き継ぐ
 if(performance.now()-ptJ>6000&&p.ld[0]!==P.uid&&!L.some(m=>m.u===p.ld[0])&&!mem.some(o=>o.u<P.uid)){p.ld=[P.uid,n];ptSay();ch=1;sendPresence(true)}
 if(ch)uiDirty()}
const ptAway=()=>!P||!P.party||P.party.id!==myParty||!myParty?[]:P.party.mem.filter(m=>!partyOf().some(o=>o.u===m.u));
const ptWhere=m=>{const c=ptCh.get(m.u);return c&&c.ch!==myCh&&Date.now()-c.t<40000?`チャンネル${c.ch}にいる`:'ログアウト中'};
function ptAsk(msg,fn){const d=$('dlg'),bs=d.querySelector('.bs');bs.innerHTML='';d.querySelector('h3').textContent='パーティー';d.querySelector('p').textContent=msg;d.querySelector('canvas').getContext('2d').clearRect(0,0,300,300);const y=document.createElement('button'),n=document.createElement('button');y.className='pri';y.textContent='はい';n.textContent='やめる';y.addEventListener('click',()=>{d.style.display='none';fn()});n.addEventListener('click',()=>d.style.display='none');bs.append(y,n);d.style.display='block'}
function ptDo(a,u){
 if(a==='pvp'){pvToggle();return}
 const p=P.party;if(!p)return;const m=p.mem.find(m=>m.u===u);
 if(a==='kick'&&isLead()&&m)ptAsk(`${m.n} をパーティーから退出させますか？`,()=>{if(isLead())ptKick(u,Date.now());refreshWins()});
 if(a==='lead'&&isLead()&&m)ptAsk(`${m.n} をリーダーにしますか？`,()=>{if(!isLead())return;p.ld=[u,Date.now()];ptSay();sendPresence(true);uiDirty();refreshWins()});
 if(a==='take'&&!isLead()&&ptAway().some(m=>m.u===p.ld[0]))ptAsk('リーダーがいないので、代わりにリーダーになりますか？',()=>{p.ld=[P.uid,Date.now()];ptSay();sendPresence(true);uiDirty();refreshWins()});
 if(a==='leave')ptAsk('パーティーから抜けますか？',()=>leaveParty())}
/* パーティーの欄を右クリック：情報・脱退（リーダーは譲る・退出も） */
function ptMenu(e,u){
 if(!P||!myParty)return;const me=!u||u===P.uid,o=partyOf().find(o=>o.u===u),m=P.party&&P.party.mem.find(m=>m.u===u),n=me?P.name:o?o.name:m?m.n:'';if(!n)return;
 const c=$('ctx'),b=(a,t)=>`<button data-pc="${a}">${t}</button>`;
 c.innerHTML=`<b>${esc(n)}　<small>${me?'あなた':'パーティーの仲間'}</small></b>`+b('info','情報')+(!me&&isLead()?b('lead','リーダーにする')+b('kick','退出させる'):'')+b('leave','パーティー脱退');
 c.style.display='block';const r=c.getBoundingClientRect();c.style.left=Math.max(4,Math.min(innerWidth-r.width-6,e.clientX))+'px';c.style.top=Math.max(4,Math.min(innerHeight-r.height-6,e.clientY))+'px';
 c.querySelectorAll('[data-pc]').forEach(x=>x.addEventListener('click',()=>{c.style.display='none';x.dataset.pc==='info'?ptInfo(me?P.uid:u):ptDo(x.dataset.pc,u)}))}
function ptInfo(u){
 const me=u===P.uid,o=me?null:partyOf().find(o=>o.u===u),m=me||o?null:P.party&&P.party.mem.find(m=>m.u===u);if(!me&&!o&&!m){toast('この人は、もうパーティーにいません');return}
 const d=$('dlg'),bs=d.querySelector('.bs'),p=d.querySelector('p'),job=me?P.job:o?o.job:m.j,ld=P.party&&P.party.ld[0]===u,pet=me?PET.on:o&&o.pet,L=[`Lv.${me?P.lv:o?o.lv:m.lv}　${JOBS[job].name}${ld?'　♛リーダー':''}`];
 if(m)L.push(ptWhere(m));else{L.push(`HP ${Math.ceil(me?P.hp/P.mhp*100:o.hp)}%`,`いる場所：${MAPS[me?mapId:o.m]?.name||'べつの場所'}（チャンネル${myCh}）`);if(pet&&PETS[pet])L.push(`ペット：${PETS[pet].name}`)}
 d.querySelector('h3').textContent=me?P.name:o?o.name:m.n;p.textContent=L.join('\n');p.style.whiteSpace='pre-line';bs.innerHTML='';
 const x=d.querySelector('canvas').getContext('2d');x.clearRect(0,0,300,300);if(!m)swapCtx(x,()=>{x.save();x.translate(150,194);x.scale(2,2);drawChibi(0,0,1,'stand',0,me?myLook():lookOf(o.job,o.look,o.ev),1,'ch_'+job);x.restore()});
 const c=document.createElement('button');c.className='pri';c.textContent='閉じる';c.addEventListener('click',()=>d.style.display='none');bs.append(c);d.style.display='block'}
document.addEventListener('contextmenu',e=>{const t=e.target.closest&&e.target.closest('#wparty,#pthud');if(!t||!playing)return;const r=e.target.closest('[data-pr]');ptMenu(e,r?r.dataset.pr:'')});
/* パーティー窓と左上のHP表示 */
function renderParty(){
 const w=WIN.ptw.body,mem=partyOf(),away=ptAway(),ld=P.party?P.party.ld[0]:'',L=isLead(),lost=away.some(m=>m.u===ld);
 const bt=(a,u,t,c='')=>`<button class="chip" data-pa="${a}" data-pu="${esc(u)}" style="padding:3px 10px;font-size:12px;${c}">${t}</button>`;
 const row=(u,n,lv,job,sub,hp,me)=>`<div data-pr="${esc(u)}" style="padding:7px 9px;border:1px solid #33435c;border-radius:10px;background:#0f1828;margin-bottom:5px${hp==null?';opacity:.75':''}"><div style="display:flex;gap:10px;align-items:center"><div style="flex:1;min-width:0"><b style="color:${me?'#ffe08a':'#bfe0ff'}">${u===ld?'♛ ':''}${esc(n)}${(me?pvp:(mem.find(o=>o.u===u)||{}).pv)?' <span style="color:#ff8a7a">⚔</span>':''}</b> <small>Lv.${lv} ${JOBS[job].name}${u===ld?'・リーダー':''}</small><br><small data-ps="${esc(u)}">${esc(sub)}</small></div>${hp==null?'':`<div style="width:90px" class="bar" data-ph="${esc(u)}"><i style="width:${Math.min(100,hp)}%;background:linear-gradient(#ff7a6a,#e0504a)"></i><span>${Math.round(hp)}%</span></div>`}</div>${L&&!me?`<div style="display:flex;gap:6px;justify-content:flex-end;margin-top:5px">${bt('lead',u,'リーダーにする')}${bt('kick',u,'退出させる','background:#8a2f3a;color:#fff')}</div>`:''}</div>`;
 w.innerHTML=`<div style="width:min(360px,90vw)"><div style="display:flex;align-items:center;gap:10px;margin:0 0 9px;padding:7px 9px;border:1px solid ${pvp?'#e0604a':'#33435c'};border-radius:10px;background:#0f1828"><button class="chip" data-pa="pvp" data-pu="" style="padding:4px 14px;font-weight:800;${pvp?'background:#b83a2e;color:#fff':''}">⚔ PVP：${pvp?'ON':'OFF'}</button><small>ONの人どうしだけ攻撃が当たります。負けても経験値は減りません。</small></div>${mem.length||away.length?`<p style="margin:0 0 6px"><b>${mem.length+away.length+1} / ${PT_MAX}人</b></p>`+row(P.uid,P.name,P.lv,P.job,MAPS[mapId]?.name||'',P.hp/P.mhp*100,1)+mem.map(o=>row(o.u,o.name,o.lv,o.job,MAPS[o.m]?.name||'',o.hp,0)).join('')+away.map(m=>row(m.u,m.n,m.lv,m.j,ptWhere(m),null,0)).join('')+`<div style="display:flex;gap:6px;margin-top:8px">${bt('leave','','パーティーを抜ける')}${lost&&!L?bt('take','','リーダーを代わる'):''}</div><p style="margin:8px 0 0"><small>同じマップにいるメンバー1人につき、もらえる経験値が10%増えます。ログアウトしても、パーティーは続きます。右クリック（スマホは長押し）でもメニューが出ます。</small></p>`:`<p style="margin:0"><small>${myParty?'招待した人が参加するのを待っています。':'パーティーに入っていません。'}<br>ほかのプレイヤーを右クリック（スマホは長押し）して「パーティーに誘う」を選びます。</small></p>${myParty?bt('leave','','やめる'):''}`}</div>`;
 w.querySelectorAll('[data-pa]').forEach(b=>b.addEventListener('click',()=>ptDo(b.dataset.pa,b.dataset.pu)))}
let ptT=0,ptSig='';
$('pthud').innerHTML='<div class="ph"><b></b><button id="ptman">管理</button></div><div class="ptl"></div>';$('ptman').addEventListener('click',()=>openWin('ptw'));
function renderPt(){
 const n=performance.now(),e=$('pthud');if(n-ptT<120)return;ptT=n;
 const mem=playing?partyOf():[];if(playing)ptTrack(mem);const away=playing?ptAway():[];
 if(playing&&isOpen('ptw')){const sg=[myParty,P.party&&P.party.ld[0],P.lv,pvp,...mem.map(o=>o.u+o.lv+o.job+(o.pv?1:0)),...away.map(m=>m.u+ptWhere(m))].join('|');if(sg!==ptSig){ptSig=sg;renderParty()}
  const up=(u,hp,m)=>{const b=WIN.ptw.body.querySelector(`[data-ph="${u}"]`),s=WIN.ptw.body.querySelector(`[data-ps="${u}"]`);if(b){b.querySelector('i').style.width=Math.min(100,hp)+'%';b.querySelector('span').textContent=Math.round(hp)+'%'}if(s)s.textContent=MAPS[m]?.name||''};up(P.uid,P.hp/P.mhp*100,mapId);for(const o of mem)up(o.u,o.hp,o.m)}
 if(!mem.length&&!away.length){if(e.style.display!=='none')e.style.display='none';return}
 const mb=$('map').getBoundingClientRect(),pr=e.parentNode.getBoundingClientRect(),k=e.offsetWidth?e.getBoundingClientRect().width/e.offsetWidth:1;
 if(OPT.ptX!=null){e.style.display='block';placeFree('pthud')}else{const low=innerHeight<520&&mb.height>0;e.style.display='block';e.style.top=(low?(mb.top-pr.top)/(k||1):mb.height?(mb.bottom-pr.top)/(k||1)+6:44)+'px';e.style.left=(low?(mb.right-pr.left)/(k||1)+6:10)+'px'}
 const ld=P.party?P.party.ld[0]:'',hd=(u,nm,lv,job,me)=>`<div class="pn"><b class="${me?'me':''}">${u===ld?'♛ ':''}${esc(nm)}</b><small>Lv.${lv} ${JOBS[job].name}</small></div>`;
 const row=(u,nm,lv,job,m,hp,me)=>{const h=Math.max(0,Math.min(100,+hp||0)),far=m!==mapId;return`<div data-pr="${esc(u)}" class="pm${far?' far':''}${h<=0?' ko':''}">${hd(u,nm,lv,job,me)}<div class="pb"><i style="width:${h}%;background:${h<=25?'linear-gradient(#ff9a5a,#d8502a)':'linear-gradient(#ff8a80,#d83a44)'}"></i><span>${h<=0?'たおれている':far?esc(MAPS[m]?.name||'べつの場所')+'　'+Math.ceil(h)+'%':'HP '+Math.ceil(h)+'%'}</span></div></div>`};
 const s=row(P.uid,P.name,P.lv,P.job,mapId,P.hp/P.mhp*100,1)+mem.slice(0,7).map(o=>row(o.u,o.name,o.lv,o.job,o.m,o.hp,0)).join('')+away.slice(0,Math.max(0,7-mem.length)).map(m=>`<div data-pr="${esc(m.u)}" class="pm far">${hd(m.u,m.n,m.lv,m.j,0)}<div class="pb"><span>${ptWhere(m)}</span></div></div>`).join('');
 if(e._s!==s){e._s=s;e.querySelector('.ptl').innerHTML=s;e.querySelector('.ph b').textContent=`パーティー ${Math.min(PT_MAX,mem.length+away.length+1)}/${PT_MAX}`}
}
