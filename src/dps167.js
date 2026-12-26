/* ===== v167 DPSカウンター（キー設定で置ける）と、ボス戦の結果 =====
   敵1体あたり：0.5秒ごとに「与えたダメージ÷当てた敵の数」。ボスに当てている時は、ボスの分だけ */
const DP={b:[],t0:0,last:0,sum:0,now:0,avg:0,hp:1,die:0,rev:0,rv:0,clr:0,res:0,ui:0,q:0};
function dpReset(){DP.b=[];DP.t0=DP.last=DP.sum=DP.now=DP.avg=0}
function dpFight(){dpReset();DP.die=DP.rev=DP.clr=DP.res=0;DP.rv=rvSeq;DP.hp=1;$('brs').style.display='none'}
function dpHit(m,d){
 const n=performance.now();if(!DP.t0||n-DP.last>5000&&!(M.bossRoom&&!bossClear)){dpReset();DP.t0=n}DP.last=n;
 const k=Math.floor(n/500);let b=DP.b[DP.b.length-1];if(!b||b.k!==k){if(b)DP.sum+=dpVal(b);b={k,a:0,s:new Set(),ba:0,bs:new Set()};DP.b.push(b);while(DP.b[0].k<k-12)DP.b.shift()}
 b.a+=d;b.s.add(m);if(m.d.boss){b.ba+=d;b.bs.add(m)}
}
const dpVal=b=>b.bs.size?b.ba/b.bs.size:b.a/Math.max(1,b.s.size);
function dpTick(){
 const n=performance.now(),p=P;
 if(DP.hp>0&&p.hp<=0)DP.die++;DP.hp=p.hp;if(rvSeq!==DP.rv){if(rvSeq>DP.rv)DP.rev+=rvSeq-DP.rv;DP.rv=rvSeq}
 if(bossClear&&!DP.clr&&M.bossRoom){DP.clr=n;DP.ct=1200-bossT;DP.ca=myBD/Math.max(1,(DP.last-DP.t0)/1000)}
 if(DP.clr&&!DP.res&&M.bossRoom&&n-DP.clr>1300)dpRes(0);
 if(n-DP.q<250&&n>=DP.q)return;DP.q=n;
 if(DP.t0&&n-DP.last<3000){const k=Math.floor(n/500),L=DP.b.filter(b=>b.k>k-10),el=(n-DP.t0)/1000,c=DP.b[DP.b.length-1];DP.now=L.reduce((a,b)=>a+dpVal(b),0)/Math.max(1,Math.min(4.5+(n%500)/1000,el));DP.avg=(DP.sum+(c?dpVal(c):0))/Math.max(1,(DP.last-DP.t0)/1000)}
 else DP.now=0;
 if(OPT.dps){dpDraw();if(OPT.dpx==null)dpPlace()}
}
const dpOut=()=>[Math.round(DP.now),Math.round(DP.avg),DP.die,DP.rev,M&&M.bossRoom&&DP.clr?Math.round(DP.ca):0];
const dpIn=v=>Array.isArray(v)?[0,1,2,3,4].map(i=>Math.max(0,+v[i]||0)):[0,0,0,0,0];
const dpF=v=>v>=1e8?fmtD(v):v>=1e6?Math.floor(v/1e4).toLocaleString()+'万':Math.round(v).toLocaleString();
function dpMates(){return myParty?[...others.values()].filter(o=>o.m===mapId&&o.pty===myParty):[]}
function dpDraw(){
 const el=$('dps'),mt=dpMates(),R=[{n:P.name,v:DP.now,a:DP.avg,me:1},...mt.map(o=>({n:o.name,v:(o.dq||[0])[0],a:(o.dq||[0,0])[1]}))],mx=Math.max(1,...R.map(r=>r.v)),tot=R.reduce((a,r)=>a+r.v,0);
 el.querySelector('.db').innerHTML=(mt.length?R.sort((a,b)=>b.v-a.v).map(r=>`<div class="dr${r.me?' me':''}"><i style="width:${Math.round(r.v/mx*100)}%"></i><span>${esc(r.n)}</span><b>${dpF(r.v)}</b></div>`).join('')+`<div class="dt"><span>パーティー</span><b>${dpF(tot)}</b></div>`:`<div class="d1">${dpF(DP.now)}</div>`)+`<div class="da"><span>自分の平均</span><b>${dpF(DP.avg)}</b></div>`;
}
function dpToggle(){OPT.dps=OPT.dps?0:1;saveOpt();dpShow()}
function dpShow(){const e=$('dps');e.style.display=OPT.dps?'block':'none';if(!OPT.dps)return;dpDraw();dpPlace()}
function dpPlace(){const m=$('map');OPT.dpx==null?dpPos(10,(m.offsetHeight?m.offsetTop+m.offsetHeight:0)+10):dpPos(OPT.dpx,OPT.dpy)}
function dpPos(x,y){const e=$('dps');x=Math.max(0,Math.min(innerWidth-e.offsetWidth,x));y=Math.max(0,Math.min(innerHeight-e.offsetHeight,y));e.style.left=x+'px';e.style.top=y+'px';return[x,y]}
/* ボス戦の結果。over＝時間切れ（その時は、ボスの最大HPに対する割合） */
function dpRes(over){
 DP.res=1;const g=mobs.find(m=>m.d.room),d=g?g.d:MOBS[(BROOMS[mapId]||{}).boss];if(!d)return;
 const t=over?1200:DP.ct,sec=Math.max(0,Math.round(t)),R=[{n:P.name,j:P.job,d:myBD,die:DP.die,rev:DP.rev,a:over?DP.avg:DP.ca,me:1},...roomMates().map(o=>{const q=o.dq||dpIn();return{n:o.name,j:o.job,d:+o.bd||0,die:q[2],rev:q[3],a:over?q[1]:q[4]||q[1]}})].sort((a,b)=>b.d-a.d);
 const tot=Math.max(1,over&&g?g.mhp||d.hp:R.reduce((a,r)=>a+r.d,0)),pc=r=>Math.min(100,r.d/tot*100),v=R[0],jn=j=>JOBS[j]?JOBS[j].name:'';
 $('brs').innerHTML=`<button class="x" aria-label="閉じる">×</button><h3>${esc(d.name)}　${over?'時間切れ':'撃破！'}</h3><div class="tm">${over?'20分':`${Math.floor(sec/60)}分${String(sec%60).padStart(2,'0')}秒`}</div>`
 +(v.d>0?`<div class="mv"><em>MVP</em><b>${esc(v.n)}</b><small>${esc(jn(v.j))}</small></div>`:'')
 +`<table><tr><th></th><th>ダメージ</th><th>平均DPS</th><th>死亡</th><th>蘇生</th></tr>${R.map((r,i)=>`<tr class="${r.me?'me':''}"><td>${i+1}. ${esc(r.n)}</td><td class="p"><i style="width:${pc(r).toFixed(1)}%"></i><b>${pc(r).toFixed(1)}%</b></td><td>${dpF(r.a)}</td><td>${r.die}回</td><td>${r.rev}回</td></tr>`).join('')}</table>`;
 $('brs').style.display='block';clearTimeout(DP.tm);DP.tm=setTimeout(()=>$('brs').style.display='none',30000);$('brs').querySelector('.x').onclick=()=>$('brs').style.display='none';
 addLog('',`${d.name}：${over?'時間切れ':'撃破 '+Math.floor(sec/60)+'分'+sec%60+'秒'}　`+R.map(r=>`${r.n} ${pc(r).toFixed(1)}%`).join('・')+(v.d>0?`　MVP ${v.n}`:''),1);
}
document.head.insertAdjacentHTML('beforeend',`<style>
#dps{position:fixed;z-index:6;display:none;width:164px;background:rgba(14,34,46,.86);border:2px solid #c8a04a;border-radius:9px;color:#fff;font:700 12px 'M PLUS Rounded 1c',sans-serif;box-shadow:0 2px 8px #0007;pointer-events:auto;touch-action:none;user-select:none;cursor:move}
#dps .dh{display:flex;justify-content:space-between;align-items:center;padding:2px 4px 2px 8px;color:#ffe08a;font-size:11px;border-bottom:1px solid #c8a04a66}#dps .dh button{background:none;border:0;color:#fff;font:800 14px sans-serif;padding:2px 7px;cursor:pointer}
#dps .db{padding:4px 7px 5px}#dps .d1{font-size:20px;font-weight:800;text-align:right;line-height:1.25;font-variant-numeric:tabular-nums}
#dps .dr{position:relative;display:flex;justify-content:space-between;gap:6px;padding:1px 5px;margin-bottom:2px;border-radius:4px;overflow:hidden;background:#ffffff14}#dps .dr i{position:absolute;left:0;top:0;bottom:0;background:#3f8fd0aa}#dps .dr.me i{background:#3fa860bb}#dps .dr span,#dps .dr b{position:relative;white-space:nowrap}#dps .dr span{overflow:hidden;text-overflow:ellipsis}
#dps .dt,#dps .da{display:flex;justify-content:space-between;padding:1px 5px;font-size:11px;color:#cfe0ea}#dps .dt{color:#ffe08a;font-size:12px}
#brs{position:fixed;z-index:12;display:none;left:50%;top:96px;transform:translateX(-50%);width:min(520px,94vw);box-sizing:border-box;max-height:70vh;overflow:auto;background:rgba(14,34,46,.94);border:3px solid #d8b05a;border-radius:14px;color:#fff;padding:12px 16px 14px;font:700 14px 'M PLUS Rounded 1c',sans-serif;text-align:center;box-shadow:0 8px 26px #000a;pointer-events:auto}
#brs .x{position:absolute;right:8px;top:6px;background:none;border:0;color:#fff;font:800 22px sans-serif;padding:4px 10px;cursor:pointer}#brs h3{margin:0 34px;font-size:20px;color:#ffe08a}#brs .tm{color:#cfe0ea;margin:2px 0 6px}
#brs .mv{display:flex;justify-content:center;align-items:baseline;gap:8px;margin:0 0 8px}#brs .mv em{font-style:normal;background:linear-gradient(#ffe48a,#e8a02a);color:#4a2a08;border-radius:7px;padding:1px 10px;font-weight:900}#brs .mv b{font-size:20px}#brs .mv small{color:#cfe0ea}
#brs table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}#brs th{font-size:12px;color:#a8c0cc;font-weight:700;padding:2px 4px}#brs td{padding:5px 4px;border-top:1px solid #ffffff22;white-space:nowrap}#brs td:first-child{text-align:left;max-width:130px;overflow:hidden;text-overflow:ellipsis}#brs tr.me td:first-child{color:#8af0a0}
#brs .p{position:relative;width:110px}#brs .p i{position:absolute;left:4px;top:5px;bottom:5px;max-width:calc(100% - 8px);background:#d0703faa;border-radius:4px}#brs .p b{position:relative}
</style>`);
document.body.insertAdjacentHTML('beforeend','<div id="dps"><div class="dh"><span>DPS（敵1体あたり）</span><button aria-label="閉じる">×</button></div><div class="db"></div></div><div id="brs"></div>');
{const e=$('dps');let g=null;e.addEventListener('pointerdown',v=>{if(v.target.tagName==='BUTTON')return;g=[v.clientX-e.offsetLeft,v.clientY-e.offsetTop];e.setPointerCapture(v.pointerId)});e.addEventListener('pointermove',v=>{if(g)[OPT.dpx,OPT.dpy]=dpPos(v.clientX-g[0],v.clientY-g[1])});const up=()=>{if(g){g=null;saveOpt()}};e.addEventListener('pointerup',up);e.addEventListener('pointercancel',up);e.querySelector('button').onclick=()=>dpToggle()}
/* ===== v167 ボスのゲージは画面の上だけ。バインド中の残り・次にバインドできるまで・すきの残りも、ここに出す ===== */
const bdLeft=m=>Math.max(0,((m.bdN||0)-Date.now())/1000),bdTxt=m=>m.bind>0?`バインド中 ${m.bind.toFixed(1)}秒`:bdLeft(m)>0?`次のバインドまで ${Math.ceil(bdLeft(m))}秒`:'';
function bossTop(){
 const g=M.bossRoom?mobs.find(m=>m.d.room):mobs.filter(m=>m.d.boss&&!m.dead&&!m.dying&&(m.aggro>0||Math.abs(m.x-P.x)<900)).sort((a,b)=>Math.abs(a.x-P.x)-Math.abs(b.x-P.x))[0];if(!g&&!M.bossRoom)return;
 cx.save();const bw=Math.min(560,VW*.6,Math.max(240,VW-590)),bx=(VW-bw)/2,al=g&&!g.dead&&!g.dying,nf=al&&BFORM[g.type]||0,tx=al?bdTxt(g):'',op=al&&!(g.bind>0)&&g.opn>0;
 cx.fillStyle='rgba(0,0,0,.65)';rr(bx-6,8,bw+12,tx||op?60:40,8);cx.fill();cx.fillStyle='#3a1010';rr(bx,28,bw,12,6);cx.fill();
 if(al){cx.fillStyle='#e8402a';const w=bw*formBar(g);if(w>0){rr(bx,28,w,12,Math.min(6,w/2));cx.fill()}}
 cx.font='800 14px "Shippori Mincho B1"';cx.textAlign='left';cx.fillStyle='#ffe9b0';const nm=g?g.d.name+formName(g)+'  Lv.'+g.d.lv:'';cx.fillText(nm,bx,23);
 const rt=M.bossRoom?bossClear?'撃破！':`残り ${Math.floor(bossT/60)}:${String(Math.floor(bossT%60)).padStart(2,'0')}`:'';cx.textAlign='right';cx.fillStyle='#fff';cx.fillText(rt,bx+bw,23);
 if(nf){const r0=bx+bw-(rt?cx.measureText(rt).width+14:0);for(let i=0;i<nf;i++){cx.fillStyle=i<(g.fi||0)?'#4a4450':'#ffd86a';cx.beginPath();cx.arc(r0-5-i*13,18,4.4,0,7);cx.fill()}}
 if(tx||op){const k=g.bind>0?g.bind/10:op?g.opn/(g.opT||1):1-bdLeft(g)/60,c=g.bind>0?'#ffc84a':op?'#6aff9a':'#a890d8';cx.fillStyle='#ffffff22';rr(bx,44,bw,5,2.5);cx.fill();cx.fillStyle=c;const w=bw*Math.max(0,Math.min(1,k));if(w>1){rr(bx,44,w,5,Math.min(2.5,w/2));cx.fill()}
  cx.font='800 12px "M PLUS Rounded 1c"';cx.fillStyle=g.bind>0?'#ffe98a':'#d8c8f8';cx.textAlign='left';cx.fillText(tx,bx,63);if(op){cx.fillStyle='#9fffb0';cx.textAlign='right';cx.fillText(`チャンス！ あと${g.opn.toFixed(1)}秒`,bx+bw,63)}}
 cx.restore()
}
/* 雑魚：HPゲージのすぐ上に、バインドの秒数 */
function bindMobTx(m){const b=m.bind>0,l=bdLeft(m);if(!b&&!l)return;cx.save();cx.textAlign='center';cx.font='800 12px "M PLUS Rounded 1c"';cx.lineWidth=3.5;cx.lineJoin='round';cx.strokeStyle='#1c1428';cx.fillStyle=b?'#ffe98a':'#d8c8f8';const s=b?`バインド ${m.bind.toFixed(1)}`:`次まで ${Math.ceil(l)}秒`,y=m.y-m.d.h-25;cx.strokeText(s,m.x,y);cx.fillText(s,m.x,y);cx.restore()}
/* ===== v168 ボスの頭の上のアイコン：バインド中／まだバインドできない。頭の高さは、絵ごとに実際の形からはかる（体の向きで左右が入れかわる） ===== */
const HDX={},HDC={};
function headOf(m){const k=formKey(m);if(HDC[k])return HDC[k];const q=MOBD[k],I=q&&mimOf(q);if(!q||!I.complete||!I.naturalWidth)return[0,m.d.h];
 const[sx,sy,w,h]=q,hx=HDX[k]||0;let r=[hx,h];try{const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(I,sx,sy,w,h,0,0,w,h);const p=x.getImageData(0,0,w,h).data,a=Math.max(0,Math.round(w/2+hx-20)),b=Math.min(w,a+40);o:for(let y=0;y<h;y++){let n=0;for(let i=a;i<b;i++)if(p[(y*w+i)*4+3]>90&&++n>=4){r=[hx,h-y];break o}}}catch(e){}
 return HDC[k]=r}
/* アイコンの中心。画面の上に出てしまう時は、上のゲージのすぐ下で止める */
function headPos(m){const[x,h]=headOf(m);return[m.x+(m.dir>0?-x:x),Math.max(m.y-h-28,cam.y+98)]}
function bindIcon(m){
 const b=m.bind>0;if(!b&&!(bdLeft(m)>0))return;const[X,Y]=headPos(m),T=performance.now()/1000;cx.save();cx.globalAlpha*=(m.hid??1)*(b&&m.bind<1.5&&Math.sin(T*24)>0?.45:1);cx.translate(X,Y);if(b){const z=1+Math.sin(T*5)*.05;cx.scale(z,z)}
 cx.beginPath();cx.arc(0,0,21,0,7);cx.fillStyle='#fff';cx.fill();cx.beginPath();cx.arc(0,0,19,0,7);cx.fillStyle=b?'#6a3fb0':'#3a3e4c';cx.fill();
 cx.save();cx.rotate(-.7);cx.lineCap='round';for(const[w,c]of[[8.5,'#1c1428'],[4.6,b?'#ffd45a':'#c4c8d4']]){cx.lineWidth=w;cx.strokeStyle=c;for(const s of[-1,1]){rr(s*6.5-7.5,-5,15,10,5);cx.stroke()}}cx.restore();
 if(!b){cx.lineCap='round';for(const[w,c]of[[7.5,'#fff'],[4.5,'#f0384a']]){cx.lineWidth=w;cx.strokeStyle=c;cx.beginPath();cx.moveTo(-12.5,-12.5);cx.lineTo(12.5,12.5);cx.stroke()}cx.lineWidth=4;cx.beginPath();cx.arc(0,0,18,0,7);cx.stroke()}
 cx.restore()
}
