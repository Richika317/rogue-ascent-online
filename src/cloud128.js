/* ===== v128 クラウド保存（GitHub版だけ。Googleでログインした人のキャラ全部と倉庫を、自動でネットに保存する） ===== */
const CL={u:null,ok:0,busy:0,conf:0,msg:'',wait:null},clStr=()=>JSON.stringify({list:CH.list,wh:whGet()}),clHs=s=>{let a=0xdeadbeef,b=0x41c6ce57;for(let i=0;i<s.length;i++){const c=s.charCodeAt(i);a=Math.imul(a^c,2654435761);b=Math.imul(b^c,1597334677)}return(a>>>0).toString(36)+(b>>>0).toString(36)};
const clMeta=()=>{try{return JSON.parse(localStorage.getItem('ra_cloud')||'null')||{}}catch(e){return{}}},clSet=(at,h)=>{try{localStorage.setItem('ra_cloud',JSON.stringify({uid:CL.u.uid,at,h}))}catch(e){}},clT=t=>{const d=new Date(t);return`${d.getMonth()+1}/${d.getDate()} ${d.getHours()}:${String(d.getMinutes()).padStart(2,'0')}`},clEmpty=()=>!CH.list.length&&whEmpty(whGet());
const clErr=e=>{const c=String(e&&(e.code||e.message)||e);return/operation-not-allowed|configuration-not-found|admin-restricted/.test(c)?'Googleログインがまだ使えません（Firebaseの設定が必要です）。':/unauthorized-domain/.test(c)?'このサイトがFirebaseに登録されていません（承認済みドメインの設定が必要です）。':/popup-blocked/.test(c)?'ログイン画面が開けませんでした。ポップアップを許可してください。':/popup-closed|cancelled-popup/.test(c)?'ログインをやめました。':/disallowed_useragent|web-storage/.test(c)?'アプリの中のブラウザではログインできません。ChromeやSafariで開いてください。':/permission.denied/i.test(c)?'クラウドに保存できませんでした（Firebaseのルールの設定が必要です）。':/network|offline|timeout/i.test(c)?'ネットにつながっていません。':'うまくいきませんでした（'+c.slice(0,60)+'）'};
const clInfo=()=>JSON.stringify(CH.list.map(c=>[c.name,c.lv]));
function clSay(t){CL.msg=t;clDraw()}
async function clPut(force){
 if(!CL.u||CL.busy)return false;const s=clStr(),h=clHs(s),m=clMeta();CL.busy=1;
 try{const at=Date.now(),v={at,data:await packSave(),info:clInfo().slice(0,390)};if(force)v.force=true;else if(m.uid===CL.u.uid&&m.at)v.prev=m.at;
  await window.CLOUD.save(CL.u.uid,v);clSet(at,h);CL.ok=1;CL.conf=0;clSay('保存しました：'+clT(at));return true}
 catch(e){if(/permission.denied/i.test(String(e.code||e.message))&&CL.ok&&!force){CL.conf=1;clSay('ほかの端末で新しく保存されています。最初の画面を開き直すと、どちらを使うか選べます。');toast('クラウド保存が止まりました。最初の画面で確かめてください')}else clSay(clErr(e));return false}
 finally{CL.busy=0;clDraw()}}
function clBak(o){try{localStorage.setItem('ra_bak',JSON.stringify({t:Date.now(),...o}))}catch(e){}}
/* 文字列から読み込む。1人でも読めなければ、消えないように何も変えない */
async function clRead(data){const d=await unpackSave(data);if(!d||!Array.isArray(d.list))throw Error('こわれたデータ');const L=d.list.slice(0,6).map(c=>{if(!okChar(c))throw Error('このゲームより新しい版のデータです。ページを開き直してください');return migrate(c)});return{L,wh:d.wh?whClean(d.wh):null}}
async function clUse(data,at){const r=await clRead(data);if(!clEmpty())clBak({data:await packSave()});CH.list=r.L;CH.cur=0;saveChars();if(r.wh)whSet(r.wh);selSlot=0;if(at)clSet(at,clHs(clStr()));renderSlots()}
async function clSync(){
 if(playing||!CL.u||CL.syn)return;CL.syn=1;clSay('クラウドを確認しています…');
 try{const r=await window.CLOUD.load(CL.u.uid),m=clMeta(),mine=m.uid===CL.u.uid,dirty=!mine||clHs(clStr())!==m.h;if(playing)return;
  if(!r){CL.ok=1;if(!clEmpty())await clPut(1);else clSay('まだ何も保存されていません。キャラを作ると自動で保存します。');return}
  if(mine&&r.at===m.at){CL.ok=1;if(dirty)await clPut();else clSay('保存ずみ：'+clT(r.at));return}
  if(clEmpty()||mine&&!dirty){await clUse(r.data,r.at);CL.ok=1;clSay('クラウドから読み込みました：'+clT(r.at));toast('クラウドのデータを読み込みました');return}
  if(clHs(clStr())===clHs(JSON.stringify(await clRead(r.data).then(q=>({list:q.L,wh:q.wh}))))){clSet(r.at,clHs(clStr()));CL.ok=1;clSay('保存ずみ：'+clT(r.at));return}
  clSay('どちらのデータを使うか選んでください。');clAsk(r)}
 catch(e){clSay(clErr(e))}finally{CL.syn=0;clDraw()}}
function clAsk(r){if(!['scrS','scrK','scrX','scrM'].some(k=>$(k).classList.contains('on'))){CL.ask=r;return}CL.ask=null;
 const d=$('dlg'),bs=d.querySelector('.bs');bs.innerHTML='';d.classList.add('ontop');d.querySelector('h3').textContent='どちらで続けますか？';d.querySelector('canvas').getContext('2d').clearRect(0,0,300,300);let I=[];try{I=JSON.parse(r.info||'[]');if(!Array.isArray(I))I=[]}catch(e){}
 const li=a=>a.length?a.map(x=>`${esc(String(x[0]))}（Lv.${+x[1]||1}）`).join('、'):'キャラなし';
 d.querySelector('p').innerHTML=`クラウドと、この端末のデータがちがいます。<br><br><b>クラウド</b>（${clT(r.at)} に保存）<br>${li(I)}<br><br><b>この端末</b><br>${li(CH.list.map(c=>[c.name,c.lv]))}<br><br><small>選ばなかったほうは、この端末に1つだけ控えを残します。</small>`;
 const shut=()=>{d.style.display='none';d.classList.remove('ontop')},b=(t,c,f)=>{const x=document.createElement('button');x.textContent=t;x.className=c;x.addEventListener('click',async()=>{shut();try{await f()}catch(e){clSay(clErr(e))}});bs.append(x)};
 b('クラウドを使う','pri',async()=>{await clUse(r.data,r.at);CL.ok=1;clSay('クラウドから読み込みました：'+clT(r.at))});
 b('この端末を使う','',async()=>{clBak({data:r.data});await clPut(1)});b('あとで','',async()=>{CL.ok=0;clSay('まだ選んでいません。選ぶまで、クラウドには保存しません。')});d.style.display='block'}
function clDraw(){
 const b=$('scl');if(!b)return;const on=!!window.CLOUD;b.style.display=on?'':'none';if(!on)return;b.textContent=CL.u?'☁ クラウド保存：'+(CL.conf||!CL.ok?'確認が必要':'オン'):'☁ クラウド保存';
 const k=$('kmsg2');if(!k)return;$('kwho').textContent=CL.u?`${CL.u.name} でログイン中`:'まだログインしていません';k.textContent=CL.msg;$('kin').style.display=CL.u?'none':'';$('kout').style.display=$('know').style.display=CL.u?'':'none';let bk=null;try{bk=JSON.parse(localStorage.getItem('ra_bak')||'null')}catch(e){}$('kbak').style.display=bk&&bk.data?'':'none';if(bk)$('kbak').textContent=`控えに戻す（${clT(bk.t)}）`}
$('scl').addEventListener('click',()=>{scr('K');clDraw()});
$('kin').addEventListener('click',()=>{clSay('ログイン画面を開いています…');window.CLOUD.login().then(()=>location.reload(),e=>clSay(clErr(e)))});
$('know').addEventListener('click',()=>{if(CL.conf||!CL.ok)clSync();else clPut()});
$('kout').addEventListener('click',async()=>{if(CL.ok&&!CL.conf)await clPut();try{await window.CLOUD.logout()}catch(e){}location.reload()});
$('kbak').addEventListener('click',()=>{let b=null;try{b=JSON.parse(localStorage.getItem('ra_bak')||'null')}catch(e){}if(!b)return;ptAsk('この端末に残してある控えに戻しますか？\n今のデータは、かわりに控えになります。',async()=>{try{await clUse(b.data,0);clSay('控えに戻しました。');if(CL.u&&CL.ok)clPut()}catch(e){clSay(clErr(e))}clDraw()},'控えに戻す')});
/* 自動保存：1分ごと（変わった時だけ）と、画面を閉じる・隠す時 */
const clAuto=()=>{if(CL.u&&CL.ok&&!CL.conf&&!TRIAL&&clHs(clStr())!==clMeta().h)clPut()};
setInterval(clAuto,60000);document.addEventListener('visibilitychange',()=>{if(document.hidden){if(playing&&P)persist();clAuto()}});
CL.wait=(async()=>{clDraw();if(!window.CLOUD)return;try{CL.u=await window.CLOUD.user()}catch(e){}clDraw();if(CL.u)await clSync()})();
