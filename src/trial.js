/* ===== 職業体験 =====
   元のキャラを写しで取っておき、専用の部屋で別の職業を動かす。体験中は保存しない・経験値やお金やアイテムは増えない */
let TRIAL=null,trSel=null;
const TRLV={1:30,2:75,3:150};
MAPS.trial={...field('夢見の修練場',2200,77,{sky:['#c8b0e8','#2a2a6a'],hill:'#6a5a9a',grass:'#8a7ac8',dirt:'#4a3a6a'},['leafslime'],[]),spawns:[]};
MAPS.trial.h+=26;MTH.trial='magic';PALN.trial=PALN.mage_town;
MOBS.dummy={name:'修練の的',lv:1,w:60,h:92,col:'#d8b070',sh:'humanoid',spd:0,hp:1e9,atk:0,exp:0,g:[0,0],still:1};
/* その職業のレベルに合わせたキャラを作る */
function trialSave(job){
 const T=JOBS[job].tier,lv=TRLV[T],lin=lineage(job),s=newSave(P.name,{...P.look});s.job=job;s.lv=lv;
 for(let l=2;l<=lv;l++){const jj=l<=10?'beginner':l<=50?lin[1]:l<=100?(lin[2]||lin[1]):(lin[3]||lin[2]||lin[1]),J=JOBS[jj],a=J.auto||JOBS.beginner.auto;s.bhp+=J.hpL;s.bmp+=J.mpL;for(const k in a)s.st[k]+=a[k]}
 const own=P;P={...P,job,lv,iid:1};s.eq={};
 for(const k of['wpn','head','body','bottom','shoes','glove','cape','sub','shoulder','belt']){const it=makeCls(makeItem(lv,{slot:k,lv,opt:false}),lin[2]||lin[1]);s.eq[k]=it}s.iid=P.iid;P=own;
 s.pouch.use[0]={cat:'use',id:'pot',n:99};s.pouch.use[1]={cat:'use',id:'mpot',n:99};s.gold=0;return s}
const trActs=job=>lineage(job).reverse().flatMap(j=>JOBS[j].skills).filter(k=>SK[k].t!=='pas'&&SK[k].t!=='move'&&k!=='bash');
const TRKEYS=['Digit1','Digit2','Digit3','Digit4','Digit5','Digit6','KeyD','KeyF','KeyG','KeyH','ShiftLeft','ControlLeft','Insert','Home','PageUp','Delete','End','PageDown'];
function trialStart(job){
 if(!playing)return;if(P.hp<=0||BROOMS[mapId]&&!TRIAL){toast('ここでは体験できません');return}if(TR.st){toast('交換中は体験できません');return}
 if(!TRIAL){persist();TRIAL={snap:JSON.stringify(save),hp:P.hp,mp:P.mp,x:P.x,y:P.y,map:mapId,wins:Object.keys(WIN).filter(isOpen)}}
 TRIAL.job=job;closeAll();for(const k in PB)delete PB[k];
 makePlayer(trialSave(job));for(const j of lineage(job))for(const k of JOBS[j].skills)P.sk[k]=SK[k].max;P.sp=0;
 for(const c of Object.keys(P.keys))if(String(P.keys[c]).startsWith('sk:'))delete P.keys[c];
 trActs(job).slice(0,TRKEYS.length).forEach((k,i)=>P.keys[TRKEYS[i]]='sk:'+k);P.keys.KeyN='it:pot';P.keys.KeyB='it:mpot';
 derive();P.hp=P.mhp;P.mp=P.mmp;PET.on=null;
 const near=Object.keys(MOBS).filter(k=>!MOBS[k].boss&&!MOBS[k].still).sort((a,b)=>Math.abs(MOBS[a].lv-P.lv)-Math.abs(MOBS[b].lv-P.lv)).slice(0,3),n=MAPS.trial.plats.length;
 MAPS.trial.spawns=[['dummy',-4,1],[near[0],-1,6],[near[1],-1,3]];for(let i=0;i<n;i++)MAPS.trial.spawns.push([near[i%3],i,3]);
 enterMap('trial',700);const d=mobs.find(m=>m.d.still);if(d){d.x=960;d.x0=d.x1=960}
 buildTouchSkills();badges();drawFace();trialBar();hudReset();sfx('buffS',.7);addLog('',`${JOBS[job].name}（Lv.${P.lv}）を体験中です。上のアイコンを押すか、書いてあるキーで技を試せます。`,1)}
function trialEnd(){
 if(!TRIAL)return;const t=TRIAL,s=JSON.parse(t.snap);TRIAL=null;for(const k in PB)delete PB[k];closeAll();$('dead').style.display='none';grave=null;
 save=s;CH.list[CH.cur]=s;makePlayer(s);petLoad();enterMap(t.map,t.x);P.y=t.y;P.ground=!!onSurf(P.x,P.y);P.hp=Math.min(P.mhp,t.hp);P.mp=Math.min(P.mmp,t.mp);PET.x=P.x-40;PET.y=P.y;P.inv=2;
 buildTouchSkills();badges();drawFace();trialBar();hudReset();toast('体験を終わりました')}
function hudReset(){$('qs').dataset.sig='';hideTip()}
/* 画面の上に出る、体験中の帯 */
function trialBar(){const b=$('trbar');if(!TRIAL){b.style.display='none';b.innerHTML='';return}
 const key=k=>Object.keys(P.keys).find(c=>P.keys[c]==='sk:'+k);
 b.innerHTML=`<div class="trh"><b>${JOBS[TRIAL.job].name} を体験中</b><span><button class="chip" id="trch">職業を選びなおす</button><button class="chip" id="trend">体験を終わる</button></span></div><div class="trs">${trActs(TRIAL.job).map(k=>`<div class="trk" data-trk="${k}" data-tip="skill:${k}">${skIcon(k)}<i class="cd" data-trcd="${k}"></i><small>${key(k)?esc(KLAB(key(k))):''}</small></div>`).join('')}</div>`;
 b.style.display='block';$('trch').addEventListener('click',()=>openWin('trw'));$('trend').addEventListener('click',trialEnd);
 b.querySelectorAll('[data-trk]').forEach(e=>e.addEventListener('pointerdown',ev=>{ev.preventDefault();pressed['sk:'+e.dataset.trk]=1;useSkill(e.dataset.trk)}))}
setInterval(()=>{if(TRIAL&&P)document.querySelectorAll('[data-trcd]').forEach(e=>{const k=e.dataset.trcd,c=P.cd[k]||0;e.style.height=(c>0?Math.min(100,c/SK[k].cd*100):0)+'%'})},60);
/* 職業を選ぶ窓 */
function renderTrial(){
 const w=WIN.trw.body,lines=['warrior','mage','archer','thief'];if(!trSel)trSel=JOBS[P.job].tier?((Object.keys(JOBS).find(j=>JOBS[j].from===P.job))||P.job):'warrior';const J=JOBS[trSel],line=lineOf(trSel);
 const btn=j=>`<button class="trj ${j===trSel?'on':''}" data-trj="${j}">${JOBS[j].name}</button>`,kids=j=>Object.keys(JOBS).filter(k=>JOBS[k].from===j);
 const sk=j=>JOBS[j].skills.map(k=>`<div class="trc" data-tip="skill:${k}">${skIcon(k)}<span>${SK[k].name}</span></div>`).join('');
 w.innerHTML=`<div class="trw"><div class="tabs">${lines.map(l=>`<button data-trl="${l}" class="${l===line?'on':''}">${JOBS[l].name}</button>`).join('')}</div>
 <div class="trt"><div class="trr"><small>1次</small>${btn(line)}</div>${kids(line).map(j=>`<div class="trr"><small>2次</small>${btn(j)}<span>▶</span><small>3次</small>${kids(j).map(btn).join('')}</div>`).join('')}</div>
 <div class="trd"><div class="trf"><canvas id="trcv" width="200" height="220"></canvas></div><div class="tri"><b>${J.name}</b><small>${J.tier}次職　体験レベル ${TRLV[J.tier]}</small><p>${J.desc||''}</p></div></div>
 <div class="trl">${sk(trSel)}</div>
 <button class="chip trgo" id="trgo">この職業を体験する</button><p class="trn"><small>体験中の経験値・お金・アイテムは増えません。元のキャラはそのまま残り、終わると元の場所に戻ります。</small></p></div>`;
 w.querySelectorAll('[data-trl]').forEach(b=>b.addEventListener('click',()=>{trSel=b.dataset.trl;renderTrial()}));
 w.querySelectorAll('[data-trj]').forEach(b=>b.addEventListener('click',()=>{trSel=b.dataset.trj;renderTrial()}));
 $('trgo').addEventListener('click',()=>trialStart(trSel));trialFace()}
function trialFace(){const c=$('trcv');if(!c)return;const n=tierOf(TRLV[JOBS[trSel].tier]),T=ICO.T[n],x=c.getContext('2d');x.clearRect(0,0,200,220);
 const ev={head:T.m,body:T.m,bottom:tint(T.t,-.15),shoes:T.h,glove:T.t,cape:T.g,w:JOBS[trSel].wpn,wl:n,hl:n,hj:lineOf(trSel)};swapCtx(x,()=>{x.save();x.translate(96,200);x.scale(2,2);drawChibi(0,0,1,'stand',0,lookOf(trSel,P.look,ev),1,'ch_'+trSel);x.restore()})}
setInterval(()=>{if(playing&&isOpen('trw'))trialFace()},400);
