/* ===== v272 画面の点検：スマホの並び、切れる文字、窓のわく ===== */
{const s=document.createElement('style');s.textContent=`
/* 窓：わくの中だけが動く（題と閉じるボタンはいつも見える） */
.win{overflow:hidden!important}
.win>.wb{max-height:calc(90vh - 74px);overflow:auto;scrollbar-width:thin;scrollbar-color:#cfa35a transparent}
#mpop .tabs button{white-space:nowrap;letter-spacing:-.04em}
.trr small{width:auto!important;min-width:2em;white-space:nowrap}
.trc span{white-space:normal!important;line-height:1.2}
.enp{height:auto!important;max-height:none!important;overflow:visible!important}
.skc .nm{white-space:normal;line-height:1.3}
.ky.lg{line-height:1.05;letter-spacing:-.05em}
#wsal .sw.wd>span{width:100%}
#hud #menu #mchat{font-size:9.5px!important;line-height:1.05;letter-spacing:-.06em}
/* 横がせまい画面：HPの枠と右下のボタンが重ならないように */
@media (min-width:1000px) and (max-width:1190px) and (min-height:521px){#stbox{left:calc(30vw + 16px)!important;transform:none!important;width:calc(70vw - 506px)!important}}
@media (min-width:561px) and (max-width:999px) and (min-height:521px){#stbox{bottom:98px!important}}
.tch #chat.min:has(#cin[style*=block]){width:220px!important}
#jbulb{z-index:11!important}
/* さわって遊ぶ時（スマホ・タブレット） */
.tch #chat{bottom:auto!important;top:176px!important}
.tch #mpop{max-height:calc(100vh - 100px);overflow:auto}
.tch #qs .q{touch-action:none}
.tch #pad b{background:rgba(12,34,42,.55);border:2px solid rgba(232,196,120,.8);color:#fff2cf;text-shadow:0 1px 3px #000}
.tch #pad b.on{background:rgba(240,180,58,.7)}
@media (max-height:520px){
 .tch #map{transform:scale(.62);transform-origin:0 0;left:4px;top:4px}
 .tch #stbox{bottom:auto;top:5px;width:clamp(200px,28vw,270px)!important;margin-left:-14px}
 .tch #hud #menu{position:fixed;right:6px;top:5px;grid-template-columns:repeat(6,30px)}
 .tch #online{position:fixed;right:6px;top:40px;padding:1px 9px;font-size:11px}
 .tch #bufs{right:6px!important;top:66px!important}
 .tch #qs{position:fixed;left:50%;bottom:17px;transform:translateX(-50%) scale(var(--qz,1));transform-origin:50% 100%}
 .tch #chat.min{width:118px!important}.tch #chat.min #ctabs{display:none}
 .tch #pad .dp,.tch #pad .bt{bottom:22px}
 .tch #chat{top:100px!important;width:220px!important}
 .tch #chat #log{height:58px!important}
 .tch #mpop{bottom:auto;top:40px;max-height:calc(100vh - 60px)}
 .tch #qal{top:64px;right:6px;width:200px}
 .tch #slog{bottom:96px;right:auto;left:50%;transform:translateX(-50%);width:230px;align-items:center}.tch #slog div{font-size:10.5px;padding:0 7px}.tch #slog div:nth-last-child(n+5){display:none}
 .win{max-height:96vh}.win>.wb{max-height:calc(96vh - 70px);padding-top:6px}
}
@media (max-width:560px){
 .tch #map{transform:scale(.72);transform-origin:0 0;left:4px;top:4px}
 .tch #online{position:fixed;right:5px;top:5px;padding:2px 8px;font-size:11px}
 .tch #hud #menu{position:fixed;right:6px;top:34px;grid-template-columns:repeat(3,34px)}
 .tch #hud #menu button{width:34px;height:34px}
 .tch #bufs{right:6px!important;top:110px!important}
 .tch #qs{position:fixed;left:50%;bottom:17px;transform:translateX(-50%) scale(var(--qz,1));transform-origin:50% 100%}
 .tch #chat.min{width:118px!important}.tch #chat.min #ctabs{display:none}
 .tch #stbox{bottom:96px;width:250px}
 .tch #pad .dp,.tch #pad .bt{bottom:166px}
 .tch #pad .dp{transform:scale(.94);transform-origin:0 100%}
 .tch #pad .bt{transform:scale(.86);transform-origin:100% 100%}
 .tch #chat{top:124px!important;width:215px!important}
 .tch #mpop{bottom:auto;top:110px;right:6px}
 .tch #qal{top:114px;right:6px;width:190px}
 .tch #slog{bottom:380px;right:6px;width:230px}.tch #slog div:nth-last-child(n+6){display:none}
 .win{width:calc(100vw - 8px)!important;max-width:none!important;left:4px!important;padding:9px 9px 12px!important}
 .win>.wb{padding:8px 6px}.win>.wb>*,#winv .ivw,.trw{max-width:100%!important;width:auto}
 #winv .slotadd,#winv .ivg,#winv .ivm{flex-wrap:wrap;height:auto;white-space:normal}
 .skc .nm{white-space:normal;line-height:1.25;font-size:11px}
 .ci .pill{padding-left:5px!important;padding-right:5px!important}.ci .pill span,.ci .pill b,.ci .pill{font-size:10.5px!important}
 #wpet [data-pr]{letter-spacing:-.09em;font-size:11.5px!important;padding-left:5px!important;padding-right:3px!important}
 #cimg{width:92px!important;height:92px!important}
 .kbw{--u:31px!important;overflow-x:auto;flex-wrap:nowrap!important;padding-bottom:6px}.kbw .kbb{flex:none}
 .mk{padding:12px 10px;gap:10px;max-width:calc(100vw - 16px);box-sizing:border-box}.mk .sw{flex-wrap:wrap}.mk .sw span,.mk .sw2 span{width:100%}
}`;document.body.append(s);
if($('mchat'))$('mchat').innerHTML='チャ<br>ット';
/* チャット窓：つかんで動かすと、横にも動く（前は左下にくっついて、たてにのびていた） */
const OC=placeChat;placeChat=function(){OC();const c=$('chat');if(OPT.chatX!=null){const l=c.style.left,t=c.style.top;c.style.setProperty('left',l,'important');c.style.setProperty('top',t,'important');c.style.setProperty('bottom','auto','important')}else for(const k of['left','top','bottom'])c.style.removeProperty(k)};
const OP=applyOpt;applyOpt=function(){OP();lay()};
const lay=()=>{const t=playing&&$('pad').style.display==='block';document.body.classList.toggle('tch',t);
 /* スロットの大きさ：左右のボタンのあいだに入れる */
 if(t){const w=innerWidth,q=$('qs').offsetWidth||360,room=innerHeight<=520?w-164-196:w-12;document.body.style.setProperty('--qz',Math.max(.5,Math.min(1,room/q)).toFixed(3))}
 if(t&&(innerHeight<=520||innerWidth<=560)&&OPT.chatT!==1)$('chat').classList.add('min')};
addEventListener('resize',()=>setTimeout(lay,0));
$('chmin').addEventListener('click',()=>{if(document.body.classList.contains('tch')&&OPT.chatT!==1){OPT.chatT=1;OPT.chatMin=0;try{localStorage.setItem('ra_opt',JSON.stringify(OPT))}catch(x){}placeChat()}});
/* スロットをさわると、その技が出る（つかんで動かした時は出ない） */
{let h=null;const off=()=>{if(h){keys[h.a]=0;h.e.style.filter='';h=null}};
document.addEventListener('pointerdown',e=>{if(e.pointerType==='mouse'||!playing)return;const q=e.target.closest&&e.target.closest('#qs .q[data-code]');if(!q||isOpen('keyw'))return;const a=P.keys[q.dataset.code];if(!a)return;off();if(a in WIN){h={a:'',e:q,x:e.clientX,y:e.clientY,w:a};return}h={a,e:q,x:e.clientX,y:e.clientY};pressed[a]=1;keys[a]=1;q.style.filter='brightness(1.25)'});
addEventListener('pointermove',e=>{if(h&&Math.hypot(e.clientX-h.x,e.clientY-h.y)>14)off()});addEventListener('pointerup',()=>{const w=h&&h.w;off();if(w){hideTip();toggleWin(w)}});addEventListener('pointercancel',off)}
/* スマホ：窓の中の技や装備をさわると、説明が出る（もう一度ほかをさわると消える） */
{let q=null;document.addEventListener('pointerdown',e=>{q=null;if(e.pointerType==='mouse'||!playing)return;if($('tip').style.display==='block'&&!e.target.closest('#tip'))hideTip();const t=e.target.closest&&e.target.closest('.win [data-tip]');if(t)q={t,x:e.clientX,y:e.clientY}});
document.addEventListener('pointerup',e=>{if(!q)return;const o=q;q=null;if(Math.hypot(e.clientX-o.x,e.clientY-o.y)>10||!o.t.isConnected)return;setTimeout(()=>{if(!(performance.now()-(window.__held||-9e9)<4000&&$('ctx').style.display==='block')&&o.t.isConnected&&o.t.offsetParent)showTip(o.t.dataset.tip,o.x,o.y-90)},30)})}
/* 中身がのびて画面の下にはみ出した窓を、もどす */
new MutationObserver(L=>{const S=new Set();for(const m of L){const w=m.target.closest&&m.target.closest('.win');w&&S.add(w)}for(const w of S){if(w.style.display!=='block')continue;const r=w.getBoundingClientRect();if(r.bottom>innerHeight-3&&r.top>4)w.style.top=Math.max(4,innerHeight-r.height-4)+'px'}}).observe($('wins'),{childList:true,subtree:true})}
