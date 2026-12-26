/* ===== v096 新しい版のお知らせ ===== 
   ①置き場の version.json を1分ごとに調べる ②同じ部屋に新しい版の人がいたら気づく */
let updV='',updHide=0;const verN=v=>/^v\d{3,4}$/.test(v)?+v.slice(1):0;
function updShow(v){if(verN(v)<=verN(VER))return;if(verN(v)>verN(updV))updV=v;if(Date.now()<updHide)return;const b=$('updbar');if(b.style.display==='flex')return;b.style.display='flex'}
async function updCheck(){try{const r=await fetch('version.json?t='+Date.now(),{cache:'no-store'});if(r.ok){const j=await r.json();updShow(String(j&&j.v||''))}}catch(e){}if(updV)updShow(updV)}
let updPeerT=0;function updPeer(v){if(!(verN(v)>verN(VER)))return;if(/\.github\.io$/.test(location.hostname)){if(Date.now()-updPeerT>15000){updPeerT=Date.now();updCheck()}}else updShow(v)}
function updGo(){
 $('updgo').disabled=true;$('updgo').textContent='読み込み中…';
 try{if(playing&&P&&!TRIAL){if(TR.st)tradeEnd('');for(const d of DRP.splice(0)){if(d.gold)P.gold+=d.gold;else addItem(d.it)}sendPresence(true);persist()}}catch(e){}
 setTimeout(()=>{if(/\.github\.io$/.test(location.hostname))location.replace(location.pathname+'?v='+encodeURIComponent(updV||Date.now()));else location.reload()},400)}
$('updgo').addEventListener('click',updGo);$('updx').addEventListener('click',()=>{updHide=Date.now()+300000;$('updbar').style.display='none'});
setTimeout(updCheck,5000);setInterval(updCheck,60000);document.addEventListener('visibilitychange',()=>{if(!document.hidden)updCheck()});
