/* ===== v187 ダメージの数字：敵ごとに1本の列を作り、同じ大きさで下から上へ積む =====
   となりの列とかぶる時は、横か上の段へよける。いっぱいになったら下の段から新しい数字に入れかわるので、列の中では重ならない */
const DOF=[0];for(let i=1;i<=9;i++)DOF.push(i*20,-i*20);
const DST={rh:23,col:new Map(),all:[],g:{},s:0,f:0};
if(document.fonts&&document.fonts.ready)document.fonts.ready.then(()=>{DST.g={}});
/* who＝ほかの人が出した数字：{id,n:名前,p:仲間なら1}。名前つきの小さい列を、自分の列とは別に作る */
function dstPush(x,y,v,k,tg,who,tot){
 const now=performance.now(),key=who?'o'+who.id:tot?'t':'m',SQ=SKN[OPT.dskin]||SKN.def,s1=(SQ.sz||25)/25,rh=who?17:Math.round((SQ.rh||DST.rh)*(tot?1.3:1));let M=DST.col.get(tg);if(!M)DST.col.set(tg,M={});let c=M[key];
 if(!c||now-c.t>(who?1300:tot?760:480)||c.map!==mapId||!(tg.d&&tg.d.boss)&&c.i%c.n===0&&Math.abs(tg.x+c.o-c.x)>80){
  if(c)for(const t of texts)if(t.col===c)t.life=Math.min(t.life,t.t+.12);
  const n=who?4:tot?(tg.d&&tg.d.boss?6:2):Math.round((tg.d&&tg.d.boss||tg.pvp?14:8)*(SQ.rh?.82:1)),s=fmtD(v),w=who?Math.max(64,s.length*10+12,who.n.length*11+8):(tot?(s.length+1)*18+30:Math.max(60,s.length*(SQ.adv||14.6)+26))*s1;let by=Math.max(y,cam.y+66+n*rh);
  /* となりの列と重なりにくい所を選ぶ */
  DST.all=DST.all.filter(q=>now-q.t<900);let bo=0,bv=0,bs=1e9;const H=n*rh+(who?22:8),L=DST.all.filter(q=>q.tg!==tg||q.key!==key),bx=tg.d&&tg.d.boss;
  for(let v=0;v<(bx?1:3);v++){const Y=by-v*H;if(v&&Y-H<cam.y+40)break;for(const o of DOF){let e=Math.abs(o)*.0035+v*.42+(who&&Math.abs(o)<60?.3:0);for(const q of L){const dx=Math.abs(q.x-x-o),lo=Math.min(Y,q.y),hi=Math.max(Y-H,q.y-q.H);if(dx<(w+q.w)/2&&lo>hi)e+=(.55+3*(1-dx/((w+q.w)/2)))*(q.who&&!who?.05:1)}if(e<bs){bs=e;bo=o;bv=v}}}
  by-=bv*H;
  c=M[key]={x:x+bo,o:bo,y:by,n,i:0,t:now,tg,key,w,H,rh,who,sz:(tot?32:25)*s1,map:mapId,id:++DST.f};DST.all.push(c);
  if(DST.col.size>160)for(const[q,z]of DST.col)if(Object.values(z).every(a=>now-a.t>3000))DST.col.delete(q)}
 c.t=now;const r=c.i++%c.n;for(let i=texts.length-1;i>=0;i--)if(texts[i].col===c&&texts[i].r===r){texts.splice(i,1);break}
 if(texts.length>=300)texts.splice(0,texts.length-299);const q={col:c,r,sq:c.i,s:fmtD(v),dk:k,t:0,life:who?1.5:1};texts.push(q);return q}
/* 合計で表示：同じ敵に続けて当たった分（すきま0.17秒以内・長くて0.65秒）を、1つの数字に足していく */
const TOT=new Map();
function totPush(x,y,v,k,tg){
 const now=performance.now(),g=TOT.get(tg);
 if(g&&now-g.l<=170&&now-g.t0<650&&g.map===mapId&&g.st===OPT.dmgSt&&texts.includes(g.q)){g.l=now;g.v+=v;g.q.s=fmtD(g.v);g.q.t=Math.min(g.q.t,.075);if(k==='c')g.c+=v;const z=g.c*2>=g.v?'c':'n';if(g.q.dk)g.q.dk=z;else g.q.dm=z;return}
 let q;if(OPT.dmgSt)q=dstPush(tg.x,tg.y-tg.d.h-(tg.pvp?26:12),v,k,tg,null,1);else{q={x:tg.x,y,s:fmtD(v),dm:k,size:38,t:0,life:1.05};texts.push(q)}
 TOT.set(tg,{q,v,c:k==='c'?v:0,t0:now,l:now,map:mapId,st:OPT.dmgSt});if(TOT.size>160)for(const[a,z]of TOT)if(now-z.l>2000)TOT.delete(a)}
function dstDraw(dt){
 const L=[];for(const t of texts)if(t.col){t.t+=dt;L.push(t)}if(!L.length)return;const mv=new Set();
 L.sort((a,b)=>(a.col.who?0:1)-(b.col.who?0:1)||a.col.id-b.col.id||a.r-b.r);/* 自分の数字がいつも手前 */const nm=new Map();DST.q=L.length>80?.4:L.length>36?.65:1;cx.save();const a0=cx.globalAlpha,sm=cx.imageSmoothingEnabled;cx.imageSmoothingEnabled=true;
 let nd=0;const names=()=>{nd=1;for(const[c,o]of nm){cx.globalAlpha=a0*o;cx.font='800 11.5px "M PLUS Rounded 1c",sans-serif';cx.textAlign='center';cx.textBaseline='alphabetic';cx.lineJoin='round';cx.lineWidth=3.5;cx.strokeStyle=c.who.p?'#0c2450':'#262e3e';cx.strokeText(c.who.n,c.x,c.y);cx.fillStyle=c.who.p?'#a8d0ff':'#dfe6f2';cx.fillText(c.who.n,c.x,c.y)}};
 const FL=(SKN[OPT.dskin]||{}).bf?[1,2]:[0];for(const ps of FL)for(const t of L){const c=t.col;if(c.who&&ps===2||ps===1&&!c.who&&L.length>60&&t.r%(L.length>90?3:2))continue;if(!c.who&&!nd)names();DST.ps=ps;if(!mv.has(c)){mv.add(c);const g=c.tg;if(g&&g.d&&g.d.boss&&!g.dead&&!g.dying&&isFinite(g.x))c.x+=(g.x+c.o-c.x)*Math.min(1,dt*8)}
  const k=t.t/t.life;if(k>=1||c.x<cam.x-140||c.x>cam.x+VW+140)continue;
  if(c.who){const o=Math.min(1,(1-k)*3.2);nm.set(c,Math.max(nm.get(c)||0,o));cx.globalAlpha=a0*o;sknDraw(cx,c.who.p?'_p':'_o',t.s,c.x,Math.round(c.y-14-(c.i-t.sq)*c.rh),'n',17,'');continue}
  const y=Math.round(c.y-t.r*c.rh),fl=(SKN[OPT.dskin]||{}).g2==='a',p=fl?(t.t<.16?2.1-t.t/.16*1.18:t.t<.26?.92+(t.t-.16)*.8:1)*(t.dk==='c'?1.1:1):t.t<.07?1.28-t.t*4:1;
  cx.globalAlpha=a0*(k<.72?1:Math.max(0,1-(k-.72)/.28));if(p!==1){cx.save();cx.translate(c.x,y-8);cx.scale(p,p);cx.translate(-c.x,8-y)}
  DST.age=t.t;sknDraw(cx,dskin(t.dk),t.s,c.x,y,t.dk,c.sz);DST.age=1;
  if(p!==1)cx.restore()}
 DST.ps=0;if(!nd)names();cx.imageSmoothingEnabled=sm;cx.restore()}
/* ===== v187 レア物を拾った時の帯：画面の上のまん中。ユニーク以上の装備と、リミットストーン ===== */
const RBN={q:[],on:0,tm:0};
const rbnOr=()=>`<svg viewBox="0 0 64 56" width="64" height="56" aria-hidden="true"><g fill="none" stroke-linecap="round"><path d="M62 28C46 28 40 14 22 12M62 28C46 28 40 42 22 44" stroke="#7a5418" stroke-width="5"/><path d="M62 28C46 28 40 14 22 12M62 28C46 28 40 42 22 44" stroke="#ffe39a" stroke-width="2.4"/></g><g fill="#e8b04a" stroke="#5a3a10" stroke-width="1.4"><path d="M30 13C20 2 10 4 3 8c8 0 12 5 17 9 4 2 8 0 10-4z"/><path d="M30 43C20 54 10 52 3 48c8 0 12-5 17-9 4-2 8 0 10 4z"/><path d="M40 22C28 14 18 17 10 22c9-1 14 3 20 5 4 1 8-1 10-5z"/><path d="M40 34C28 42 18 39 10 34c9 1 14-3 20-5 4-1 8 1 10 5z"/></g><path d="M20 28l7-7 7 7-7 7z" fill="var(--rc)" stroke="#fff6d8" stroke-width="1.6"/></svg>`;
function rareBn(it){if(!it||!(it.cat==='eq'&&it.r>=3||it.id==='lstone'))return;
 const e={it:{...it},c:it.cat==='eq'?RAR[it.r].c:'#ff9ab0',k:it.cat==='eq'?RAR[it.r].n:'貴重な石',n:it.n||1,m:0},l=RBN.q[RBN.q.length-1];
 if(RBN.q.length>=3)l.m+=1+e.m;else RBN.q.push(e);if(!RBN.on)rbnNext()}
function rbnNext(){const b=$('rbn');clearTimeout(RBN.tm);const e=RBN.q.shift();if(!e){RBN.on=0;b.className='';return}RBN.on=1;
 b.style.setProperty('--rc',e.c);b.innerHTML=`${rbnOr()}<div class="rbp"><i class="rbs"></i>${icon(e.it)}<div><small>${e.k}</small><p><b>${esc(itName(e.it))}${e.n>1?' ×'+e.n.toLocaleString():''}</b>${e.m?` ほか${e.m}個`:''} を獲得しました</p></div></div><div class="rbr">${rbnOr()}</div>`;
 {const r=$('brs'),q=r&&r.getBoundingClientRect(),h=b.offsetParent?b.offsetParent.getBoundingClientRect().top:0;b.style.top=q&&q.height>0&&getComputedStyle(r).display!=='none'?Math.round(q.bottom-h+10)+'px':''}
 b.className='';void b.offsetWidth;b.className='on';const T=RBN.q.length?1500:2800;RBN.tm=setTimeout(()=>{b.className='out';RBN.tm=setTimeout(rbnNext,260)},T)}
