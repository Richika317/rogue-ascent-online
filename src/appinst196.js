/* ===== v196 アプリ版（ホーム画面に入れる）の案内。タイトルの右下。アプリで開いている時だけ出さない ===== */
{const b=$('appb'),ua=navigator.userAgent,isApp=matchMedia('(display-mode: standalone)').matches||navigator.standalone===true||/[?&]app=1\b/.test(location.search);
 const ios=/iPhone|iPad|iPod/.test(ua)||/Macintosh/.test(ua)&&navigator.maxTouchPoints>1,mac=!ios&&/Macintosh/.test(ua)&&/Version\/(1[7-9]|[2-9]\d).*Safari/.test(ua)&&!/Chrome|Chromium|Edg|Firefox/.test(ua);
 /* v202 Chromeの「入れられる」の知らせは、1回さわって30秒ほどたたないと来ない。だから待たずに最初から出し、知らせが来ていない時は入れ方を説明する */
 let ev=window.__bip||null;const show=v=>{b.style.display=v?'flex':'none'},shut=()=>{ev=null;$('appd').style.display='none'};
 const ask=async()=>{const e=ev;ev=null;try{e.prompt();if((await e.userChoice).outcome==='accepted')shut()}catch(q){$('appd').style.display='flex'}};
 addEventListener('beforeinstallprompt',e=>{e.preventDefault();if(isApp)return;ev=e;$('appgo').style.display='inline-block'});
 addEventListener('appinstalled',()=>{shut();toast('アプリを入れました！ 次からはアイコンから開けます。')});
 /* v205 開くたびに、アプリで開いているかだけを見る。アプリなら出さない、ブラウザなら出す（消したことは覚えない） */
 show(!isApp);
 /* v203 押したらすぐ「インストールしますか？」を出す。知らせがまだでも、新しいChrome・Edgeは直接たのめる。どちらもできない時だけ入れ方を出す */
 const how=()=>{$('appgo').style.display='none';$('appd').style.display='flex'};let busy=0;
 const go=async()=>{if(busy)return;if(ev)return ask();if(typeof navigator.install!=='function')return how();busy=1;try{await navigator.install();shut()}catch(e){if(!e||e.name!=='AbortError')ev?($('appgo').style.display='inline-block',$('appd').style.display='flex'):how()}busy=0};
 /* 後ろのタイトル（どこを押しても始まる）へ、クリックとキーを伝えない */
 for(const el of[b,$('appd')])for(const k of['click','pointerdown','mousedown','touchstart'])el.addEventListener(k,e=>e.stopPropagation());
 addEventListener('keydown',e=>{if($('appd').style.display==='flex'){e.stopImmediatePropagation();if(e.key==='Escape')$('appd').style.display='none'}else if(document.activeElement===b)e.stopImmediatePropagation()},true);
 {const h=window.__esc;window.__esc=e=>{if($('appd').style.display==='flex'){$('appd').style.display='none';return}return h&&h(e)}}
 b.addEventListener('click',go);$('appgo').addEventListener('click',go);
 const close=()=>{$('appd').style.display='none'};$('appx').addEventListener('click',close);$('appd').addEventListener('click',e=>{if(e.target===$('appd'))close()});
 const and=/Android/.test(ua),ff=/Firefox/.test(ua),edge=/Edg\//.test(ua);
 $('appt').innerHTML=mac?'<li>メニューの<b>「ファイル」</b>を押す</li><li><b>「Dockに追加」</b>をえらぶ</li>'
  :ios?'<li>画面の<b>共有ボタン</b>（四角から上矢印が出ているマーク）を押す</li><li><b>「ホーム画面に追加」</b>をえらぶ</li><li>右上の<b>「追加」</b>を押す</li>'
  :and?'<li>ブラウザのメニュー（<b>︙</b>など）を押す</li><li><b>「ホーム画面に追加」</b>か<b>「アプリをインストール」</b>をえらぶ</li>'
  :ff?'<li>Firefoxのパソコン版では入れられないことがあります。<b>Chrome</b>か<b>Edge</b>でこのページを開いてください</li><li>タイトルの右下の、このボタンをもう一度押す</li>'
  :edge?'<li>右上のメニュー（<b>…</b>）を押す</li><li><b>「アプリ」</b>から<b>「このサイトをアプリとしてインストール」</b>をえらぶ</li>'
  :'<li>アドレスバーの右はしの<b>インストールのマーク</b>（画面に下矢印）を押す</li><li>マークがない時は、右上の<b>︙</b>から<b>「キャスト、保存、共有」</b>→<b>「ページをアプリとしてインストール」</b>をえらぶ</li>';
}
