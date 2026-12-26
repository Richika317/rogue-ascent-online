/* v085 ワールドマップ：絵の地図。地域を押すと拡大、右クリックで戻る */
const WMN=__N__;
const WORLD=[
 {id:'center',name:'はじまりの地',c:'#ffd870',at:[492,322],maps:['town','field1']},
 {id:'warrior',name:'戦士の地',c:'#ff9a80',at:[150,344],maps:['warrior_town','canyon','quarry','ironfort','volcano','colosseum']},
 {id:'mage',name:'魔法使いの地',c:'#9ab4ff',at:[606,354],maps:['mage_town','lakeside','forest','skygarden','astraltower','mirrorhall']},
 {id:'archer',name:'弓使いの地',c:'#a8e878',at:[512,60],maps:['archer_town','field2','cliff','highland','skypeak','golem','stormnest']},
 {id:'thief',name:'盗賊の地',c:'#c8a8f0',at:[552,446],maps:['thief_town','alley','sewer','undercity','abyss','vault']},
 {id:'dawn',name:'暁の地',c:'#ffb890',at:[160,206],maps:['aurora','moonshore','clockcity','icepalace','seahall','queenhall']},
 {id:'dusk',name:'果ての地',c:'#d8b0ff',at:[668,104],maps:['starabyss','mirrorwood','thunderfield','voidgarden','genesis','voidthrone']},
];
const WMR={};for(const r of WORLD)for(const m of r.maps)WMR[m]=r;
const wmTypes=id=>[...new Set((MAPS[id]?MAPS[id].spawns:[]).map(s=>s[0]))].filter(t=>MOBS[t]).sort((a,b)=>MOBS[a].lv-MOBS[b].lv);
function wmLv(id){const l=wmTypes(id).map(t=>MOBS[t].lv);return l.length?[Math.min(...l),Math.max(...l)]:null}
function lvRange(id){const l=wmLv(id);return l?(l[0]===l[1]?'Lv.'+l[0]:'Lv.'+l[0]+'〜'+l[1]):MAPS[id]&&MAPS[id].safe?'町':''}
function wmFit(){let a=[],near=null,nd=1e9;for(const m in WMN){if(!MAPS[m]||MAPS[m].bossRoom)continue;const l=wmLv(m);if(!l)continue;const d=P.lv<l[0]?l[0]-P.lv:P.lv>l[1]?(P.lv-l[1]):0;if(d<=2&&P.lv>=l[0]-2)a.push(m);if(d<nd){nd=d;near=m}}return a.length?a:[near]}
function wmQuest(){const q={};for(const x of QUESTS){const st=qState(x);if(st&&st.st==='on'&&!qReady(x)){const gs=[...Object.keys(x.kill||{}),...Object.keys(x.get||{})];for(const m in WMN)if(MAPS[m]&&wmTypes(m).some(t=>gs.includes(t)))(q[m]=q[m]||[]).push(x.name)}}return q}
const WMS={r:null,sel:null,fresh:1,q:'',cx:400,cy:250,z:1,w:0,h:0};
function wmView(r,anim=1){WMS.r=r;
 if(!r){WMS.cx=400;WMS.cy=250;WMS.z=1}
 else{const R=WORLD.find(x=>x.id===r),X=R.maps.map(m=>WMN[m][0]),Y=R.maps.map(m=>WMN[m][1]),x0=Math.min(...X)-52,x1=Math.max(...X)+52,y0=Math.min(...Y)-52,y1=Math.max(...Y)+28;WMS.z=Math.min(3.4,800/(x1-x0),500/(y1-y0));WMS.cx=(x0+x1)/2;WMS.cy=(y0+y1)/2}
 wmPlace(anim)}
function wmPlace(anim){
 const w=WIN.wmapw.body,v=w.querySelector('.wmv');if(!v)return;const s=WMS,k=s.w/800*s.z,hw=400/s.z,hh=250/s.z;
 s.cx=Math.max(hw,Math.min(800-hw,s.cx));s.cy=Math.max(hh,Math.min(500-hh,s.cy));const ox=s.w/2-s.cx*k,oy=s.h/2-s.cy*k;
 v.classList.toggle('an',!!anim);v.classList.toggle('zm',s.z>1.3);
 v.querySelector('.wmp').style.transform=`translate(${ox}px,${oy}px) scale(${s.z})`;
 v.querySelectorAll('[data-px]').forEach(e=>{e.style.transform=`translate(${ox+e.dataset.px*k}px,${oy+e.dataset.py*k}px)`});
 w.querySelectorAll('[data-wr]').forEach(b=>b.classList.toggle('on',(b.dataset.wr||null)===s.r));
 v.querySelectorAll('.wmd').forEach(e=>e.classList.toggle('dim',!!s.r&&!WORLD.find(x=>x.id===s.r).maps.includes(e.dataset.wm)));
}
function wmMobCv(t){const c=document.createElement('canvas');c.width=c.height=72;const x=c.getContext('2d');x.imageSmoothingEnabled=false;const q=MOBD[t];
 try{if(q&&MIM.complete&&MIM.naturalWidth){const k=Math.min(68/q[2],68/q[3],1);x.imageSmoothingEnabled=k<1;const w=q[2]*k,h=q[3]*k;x.drawImage(MIM,q[0],q[1],q[2],q[3],(72-w)/2,70-h,w,h)}
 else{const s=MOBART.sprite(t,MOBS[t],0),k=Math.min(80/s.width,80/s.height);x.drawImage(s,36-s.width*k/2,72-s.height*k,s.width*k,s.height*k)}}catch(e){}return c}
function wmInfo(){
 const w=WIN.wmapw.body,el=w.querySelector('.wmi');if(!el)return;const id=WMS.sel,M=MAPS[id];if(!M){el.innerHTML='<p><small>地図の点を選ぶと、ここにくわしく出ます。</small></p>';el.dataset.k='';return}
 const n=countItem('tstone'),qs=(wmQuest()[id]||[]),who=[...others.values()].filter(o=>myParty&&o.pty===myParty&&o.m===id).map(o=>o.name),key=[id,n,mapId,P.lv,qs.join(),who.join(),MIM.complete].join('|');if(el.dataset.k===key)return;el.dataset.k=key;
 const ts=wmTypes(id),l=wmLv(id),hard=l&&P.lv<l[0]-5,easy=l&&P.lv>l[1]+20;
 const no=id===mapId?'今いる場所です':M.bossRoom?'ボス部屋へは飛べません':!n?'転移の石がありません':'';
 el.innerHTML=`<div class="wmth" style="background-image:url(images/bgd/${id}.webp)"><b>${esc(M.name)}</b><span>${WMR[id]?WMR[id].name:''}</span></div>
 <div class="wmlv">${M.safe?'<em>町</em>':''}${M.bossRoom?'<em class="b">ボス部屋</em>':''}${l?`<b class="${hard?'hd':easy?'es':'ok'}">${lvRange(id)}</b><small>${hard?'まだ早い':easy?'かなり格下':'ちょうどいい'}</small>`:''}</div>
 ${qs.length?`<p class="wmq">！クエストの目的地：${qs.map(esc).join('・')}</p>`:''}${who.length?`<p class="wmw">◆ ${who.map(esc).join('・')}</p>`:''}
 ${ts.length?`<div class="wmm">${ts.map(t=>`<div><i data-mc="${t}"></i><span>${esc(MOBS[t].name)}${MOBS[t].boss?'<em class="b">ボス</em>':''}<small>Lv.${MOBS[t].lv}</small></span></div>`).join('')}</div>`:''}
 ${(M.npcs||[]).length?`<p class="wmn"><small>人</small> ${[...new Set((M.npcs||[]).map(x=>NPCL[x[0]]&&NPCL[x[0]].name).filter(Boolean))].map(esc).join('・')}</p>`:''}
 <button class="chip wmgo" ${no?'disabled':''}>${no||`ここへ飛ぶ（転移の石 ${n}個）`}</button>`;
 el.querySelectorAll('[data-mc]').forEach(i=>i.append(wmMobCv(i.dataset.mc)));
 el.querySelector('.wmgo').addEventListener('click',()=>warpTo(id));
}
function wmPick(m,zoom){WMS.sel=m;if(zoom&&WMR[m]&&WMS.r!==WMR[m].id)wmView(WMR[m].id);WIN.wmapw.body.querySelectorAll('.wmd').forEach(e=>e.classList.toggle('sel',e.dataset.wm===m));wmInfo()}
function wmFind(q){WMS.q=q;q=q.trim();const b=WIN.wmapw.body.querySelector('.wmr');if(!q){b.innerHTML='';b.style.display='none';return}
 const a=[];for(const m in WMN){if(!MAPS[m])continue;if(MAPS[m].name.includes(q))a.push([m,MAPS[m].name,lvRange(m)]);for(const t of wmTypes(m))if(MOBS[t].name.includes(q))a.push([m,MOBS[t].name,MAPS[m].name]);for(const n of MAPS[m].npcs||[])if(NPCL[n[0]]&&NPCL[n[0]].name.includes(q))a.push([m,NPCL[n[0]].name,MAPS[m].name])}
 b.innerHTML=a.slice(0,8).map(x=>`<button data-go="${x[0]}"><b>${esc(x[1])}</b><small>${esc(x[2])}</small></button>`).join('')||'<p><small>見つかりませんでした</small></p>';b.style.display='block';
 b.querySelectorAll('[data-go]').forEach(e=>e.addEventListener('click',()=>{b.style.display='none';wmPick(e.dataset.go,1)}))}
function wmBuild(){
 const w=WIN.wmapw.body,two=innerWidth>640;let mw=Math.min(innerWidth*.96-34-(two?238:0),720,(innerHeight-(two?158:360))*1.6);mw=Math.max(two?300:Math.min(300,innerWidth*.9-20),Math.round(mw));WMS.w=mw;WMS.h=Math.round(mw*.625);WMS.iw=innerWidth+'x'+innerHeight;
 w.innerHTML=`<div class="wmx${two?'':' one'}" style="--mw:${mw}px"><div class="wml">
 <div class="wmb"><button data-wr="">全体</button>${WORLD.map(r=>`<button data-wr="${r.id}" style="--c:${r.c}">${r.name}</button>`).join('')}</div>
 <div class="wmv" style="width:${mw}px;height:${WMS.h}px"><img class="wmp" src="images/ui/worldmap.webp" alt="" draggable="false">
  ${WORLD.map(r=>{const l=r.maps.map(wmLv).filter(Boolean).flat();return`<div class="wmt" data-px="${r.at[0]}" data-py="${r.at[1]}"><button data-wz="${r.id}" style="--c:${r.c}">${r.name}<small>Lv.${Math.min(...l)}〜${Math.max(...l)}</small></button></div>`}).join('')}
  ${Object.keys(WMN).filter(m=>MAPS[m]).map(m=>`<div class="wmd ${MAPS[m].safe?'tw':MAPS[m].bossRoom?'bs':'fd'}" data-wm="${m}" data-px="${WMN[m][0]}" data-py="${WMN[m][1]}"><i></i><u></u><span>${esc(MAPS[m].name)}<small>${lvRange(m)}</small></span></div>`).join('')}
  <div class="wmh" data-px="0" data-py="0"><canvas width="104" height="104"></canvas><b>ココ</b></div>
  <button class="wmz" aria-label="全体に戻す">↩ 全体</button></div>
 <div class="wmf"><div class="wms"><input placeholder="マップ・敵・人をさがす" aria-label="マップ・敵・人をさがす" maxlength="16"><div class="wmr"></div></div><small class="wmk"></small></div>
 </div><div class="wmi"></div></div>`;
 const v=w.querySelector('.wmv'),q=(s,f)=>w.querySelectorAll(s).forEach(f);
 q('[data-wr]',b=>b.addEventListener('click',()=>wmView(b.dataset.wr||null)));
 w.querySelector('.wmz').addEventListener('click',()=>wmView(null));
 let dn=null,mv=0;
 v.addEventListener('pointerdown',e=>{if(e.button)return;dn=[e.clientX,e.clientY,WMS.cx,WMS.cy];mv=0});
 v.addEventListener('pointermove',e=>{if(!dn){const d=e.pointerType==='mouse'&&e.target.closest('.wmd');if(d&&WMS.sel!==d.dataset.wm)wmPick(d.dataset.wm);return}const x=e.clientX-dn[0],y=e.clientY-dn[1];if(!mv&&Math.hypot(x,y)<6)return;if(WMS.z<=1)return;mv=1;const k=WMS.w/800*WMS.z;WMS.cx=dn[2]-x/k;WMS.cy=dn[3]-y/k;wmPlace(0)});
 const up=()=>{dn=null};v.addEventListener('pointerleave',up);v.addEventListener('pointercancel',up);
 v.addEventListener('pointerup',e=>{const was=dn;dn=null;if(!was||mv||e.target.closest('.wmz'))return;const z=e.target.closest('[data-wz]');if(z){wmView(z.dataset.wz);return}
  const d=e.target.closest('.wmd');if(d){wmPick(d.dataset.wm);return}
  if(!WMS.r){const r=v.getBoundingClientRect(),k=WMS.w/800,px=(e.clientX-r.left)/k,py=(e.clientY-r.top)/k;let b=null,bd=60;for(const m in WMN){const D=Math.hypot(WMN[m][0]-px,WMN[m][1]-py);if(D<bd){bd=D;b=m}}if(b)wmView(WMR[b].id)}});
 v.addEventListener('contextmenu',e=>{e.preventDefault();wmView(null)});
 v.addEventListener('wheel',e=>{e.preventDefault();if(e.deltaY>0){if(WMS.r)wmView(null)}else if(!WMS.r){const d=e.target.closest('.wmd'),r=v.getBoundingClientRect(),k=WMS.w/800,px=(e.clientX-r.left)/k,py=(e.clientY-r.top)/k;const m=d?d.dataset.wm:Object.keys(WMN).sort((a,b)=>Math.hypot(WMN[a][0]-px,WMN[a][1]-py)-Math.hypot(WMN[b][0]-px,WMN[b][1]-py))[0];wmView(WMR[m].id)}},{passive:false});
 const inp=w.querySelector('.wms input');inp.addEventListener('input',()=>wmFind(inp.value));inp.addEventListener('keydown',e=>{e.stopPropagation();if(e.key==='Enter'&&!e.isComposing){const b=w.querySelector('.wmr [data-go]');if(b)b.click()}if(e.key==='Escape')inp.blur()});
 const x=w.querySelector('.wmh canvas').getContext('2d');swapCtx(x,()=>{x.save();x.translate(50,100);x.scale(1.15,1.15);drawChibi(0,0,1,'stand',0,lookOf(P.job,P.look,eqVis(P.eq)),1,'');x.restore()});
}
function renderWorld(){
 const w=WIN.wmapw.body,s=WMS,fresh=s.fresh;
 if(fresh||s.iw!==innerWidth+'x'+innerHeight||!w.querySelector('.wmv')){s.fresh=0;wmBuild();if(fresh){s.sel=WMN[mapId]?mapId:'town';s.r=s.full||!WMR[mapId]?null:WMR[mapId].id;s.full=0;s.at=mapId}wmView(s.r,0)}
 const h=w.querySelector('.wmh'),here=WMN[mapId];h.style.display=here?'':'none';if(here&&(+h.dataset.px!==here[0]||+h.dataset.py!==here[1])){h.dataset.px=here[0];h.dataset.py=here[1];wmPlace(0)}
 if(s.at!==mapId){s.at=mapId;if(here)wmPick(mapId,1)}
 const pm={};for(const o of others.values())if(myParty&&o.pty===myParty)pm[o.m]=(pm[o.m]||0)+1;const fit=wmFit(),qs=wmQuest();
 w.querySelectorAll('.wmd').forEach(e=>{const m=e.dataset.wm,rd=(MAPS[m].npcs||[]).some(n=>npcQuestMark(n[0])==='?');e.classList.toggle('fit',fit.includes(m));e.classList.toggle('sel',m===s.sel);const t=(rd?'<b class="q">？</b>':qs[m]?'<b class="q">！</b>':'')+(pm[m]?`<b class="p">◆${pm[m]}</b>`:''),u=e.querySelector('u');if(u.innerHTML!==t)u.innerHTML=t});
 w.querySelector('.wmk').innerHTML=`<i class="tw"></i>町 <i class="fd"></i>狩場 <i class="bs"></i>ボス部屋 <i class="fd fit"></i>今のレベル向け <b class="q">！</b>クエスト <b class="p">◆</b>仲間${here?'':'<br>今は地図にない場所にいます'}`;
 wmInfo();
}
