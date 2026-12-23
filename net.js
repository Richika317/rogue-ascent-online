/* ローグ・アセント オンライン：みんなで遊ぶための通信（Firebase Realtime Database）
   ゲーム本体は window.claude.use('room') という形で通信を呼ぶので、同じ形のものをFirebaseで用意する。
   roster/<自分> … 名前・職業・見た目・会話など、変わった時だけ送るもの（全員に届く）
   live/<ch>_<マップ>/<自分> … 位置・攻撃など、よく変わるもの（同じマップの人にだけ届く） */
(()=>{
const cfg=window.FB_CONFIG;
if(!cfg||!cfg.databaseURL||!window.firebase)return;
const LIVE=['x','y','d','p','hx','cs','bd','bp','hp','px','bz'],SEND=120,BEAT=60000,OLD=170000;
const APP=()=>firebase.apps.length?firebase.app():firebase.initializeApp(cfg);
/* 前に使ったログインが残っていれば、それを使う */
const first=window.FB_USER?Promise.resolve(window.FB_USER):new Promise(r=>{try{const un=APP().auth().onAuthStateChanged(u=>{un();r(u)},()=>r(null))}catch(e){r(null)}});
const safe=s=>String(s).replace(/[.#$\[\]\/\s]/g,'_').slice(0,80);
async function open(){
 const app=APP();
 const db=app.database();if(window.FB_EMU)db.useEmulator(...window.FB_EMU);
 const user=await first||(await app.auth().signInAnonymously()).user;
 const id=user.uid+'_'+Math.random().toString(36).slice(2,8),me={peer:id,sameTab:true,kind:'viewer',presence:{}};
 const roster=new Map(),live=new Map(),cbs=[];let cur=null,room='',liveRef=null,sentR={},sentL={},tm=0,last=0,on=false,skew=0,hpAt=0,fireT=0;
 const parse=v=>{const o={};for(const k in v||{}){const x=v[k];if(k==='at'){o.at=x;continue}try{o[k]=JSON.parse(x)}catch(e){}}return o};
 const peers=()=>{const now=Date.now()+skew,out=[me];for(const [k,r] of roster){if(k===id||now-(r.at||0)>OLD)continue;out.push({peer:k,sameTab:false,kind:'viewer',presence:{ra:{...r,...(live.get(k)||{})}}})}return out};
 const fire=()=>{if(fireT)return;fireT=setTimeout(()=>{fireT=0;const p={peers:peers()};for(const f of cbs)try{f(p)}catch(e){console.error(e)}},25)};
 const watch=(ref,map)=>{const put=s=>{if(s.key!==id){map.set(s.key,parse(s.val()));fire()}},del=s=>{map.delete(s.key);fire()},er=()=>{};ref.on('child_added',put,er);ref.on('child_changed',put,er);ref.on('child_removed',del,er)};
 const rRef=db.ref('roster');watch(rRef,roster);
 db.ref('.info/serverTimeOffset').on('value',s=>{skew=s.val()||0});
 db.ref('.info/connected').on('value',async s=>{on=!!s.val();if(!on)return;try{await db.ref('roster/'+id).onDisconnect().remove();if(room)await db.ref('live/'+room+'/'+id).onDisconnect().remove()}catch(e){}sentR={};sentL={};flush()});
 function flush(){
  tm=0;if(!cur||!on)return;last=performance.now();const up={},r=safe((cur.ch||1)+'_'+cur.m);
  if(r!==room){if(room){up['live/'+room+'/'+id]=null;db.ref('live/'+room+'/'+id).onDisconnect().cancel();liveRef.off()}live.clear();room=r;sentL={};liveRef=db.ref('live/'+room);watch(liveRef,live);db.ref('live/'+room+'/'+id).onDisconnect().remove()}
  for(const k in cur){const isL=LIVE.includes(k),v=JSON.stringify(cur[k]??null);
   if(isL){if(sentL[k]!==v){sentL[k]=v;up['live/'+room+'/'+id+'/'+k]=v}}
   if(!isL&&sentR[k]!==v||k==='hp'&&sentR[k]!==v&&last-hpAt>3000){if(k==='hp')hpAt=last;sentR[k]=v;up['roster/'+id+'/'+k]=v}}
  if(!sentR.at||Date.now()-sentR.at>BEAT){sentR.at=Date.now();up['roster/'+id+'/at']=firebase.database.ServerValue.TIMESTAMP}
  if(Object.keys(up).length)db.ref().update(up).catch(e=>console.warn('送信できませんでした',e.code||e.message))}
 addEventListener('pagehide',()=>{try{db.ref('roster/'+id).remove();if(room)db.ref('live/'+room+'/'+id).remove()}catch(e){}});
 addEventListener('pageshow',e=>{if(e.persisted){sentR={};sentL={};flush()}});
 setInterval(()=>{if(cur)flush();fire()},20000);
 return{presence:async p=>{cur=JSON.parse(JSON.stringify(p.ra||{}));me.presence={ra:cur};if(!tm)tm=setTimeout(flush,Math.max(0,SEND-(performance.now()-last)))},
  peers,onPeers:f=>{cbs.push(f);f({peers:peers()});return()=>{const i=cbs.indexOf(f);if(i>=0)cbs.splice(i,1)}}};
}
/* クラウド保存：Googleでログインした人だけ。saves/<自分> は本人しか読み書きできない（database.rules.json） */
const lim=(p,ms=15000)=>Promise.race([p,new Promise((_,n)=>setTimeout(()=>n(Error('timeout')),ms))]);
window.CLOUD={
 user:async()=>{const u=await first;return u&&!u.isAnonymous?{uid:u.uid,name:u.displayName||u.email||'Google'}:null},
 login:()=>{const p=new firebase.auth.GoogleAuthProvider();p.setCustomParameters({prompt:'select_account'});return APP().auth().signInWithPopup(p)},
 logout:()=>APP().auth().signOut(),
 load:async uid=>(await lim(APP().database().ref('saves/'+uid).once('value'))).val(),
 save:(uid,v)=>lim(APP().database().ref('saves/'+uid).set(v))};
let P0=null;
window.claude={use:async k=>k==='room'?(P0=P0||open().catch(e=>{console.warn('オンラインにつながりませんでした',e.code||e.message);return null})):null};
})();
