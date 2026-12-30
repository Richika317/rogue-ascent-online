/* ===== v276 iPhone・iPad：長押しで、右クリックと同じメニューを出す（Safari は長押しで contextmenu を出さないため） ===== */
{let h=null;const off=()=>{if(h){clearTimeout(h.t);h=null}};
 document.addEventListener('pointerdown',e=>{off();if(e.pointerType==='mouse'||!playing)return;const el=e.target.closest&&e.target.closest('#winv [data-dg="inv"],[data-dg="wh"],[data-dg="eq"],#wparty,#pthud');if(!el||e.target.closest('button,input'))return;
  const x=e.clientX,y=e.clientY,tg=e.target;h={x,y,t:setTimeout(()=>{h=null;if(mq||drag&&drag.moved||!tg.isConnected)return;hideTip();drag=null;window.__held=performance.now();tg.dispatchEvent(new MouseEvent('contextmenu',{bubbles:true,cancelable:true,clientX:x,clientY:y,button:2}))},640)}},true);
 addEventListener('pointermove',e=>{if(h&&Math.hypot(e.clientX-h.x,e.clientY-h.y)>8)off()},true);for(const k of['pointerup','pointercancel','contextmenu'])addEventListener(k,off,true);
 const s=document.createElement('style');s.textContent=`#winv .cell,#wware .cell,.eqs,#wparty,#pthud{-webkit-touch-callout:none;-webkit-user-select:none;user-select:none}
@media (max-width:560px){.mk .sw2 span,.mk [class] b{white-space:nowrap}}#xmsg{color:#5a2c10!important;text-shadow:none!important;font-weight:800}`;document.body.append(s)}
/* スマホでは「右クリック」「ダブルクリック」を、「長押し」「2回タップ」と書く */
{const fx=n=>{const w=document.createTreeWalker(n,4);let t;const L=[];while(t=w.nextNode())if(t.data.includes('クリック'))L.push(t);for(const t of L)t.data=t.data.replace(/右クリック（スマホは長押し）/g,'長押し').replace(/ダブルクリックや右クリック/g,'2回タップか長押し').replace(/右クリック/g,'長押し').replace(/ダブルクリック/g,'2回タップ')};
 const ob=new MutationObserver(M=>{if(!document.body.classList.contains('tch'))return;for(const m of M)for(const n of m.addedNodes)if(n.nodeType===1)n.textContent.includes('クリック')&&fx(n);else if(n.nodeType===3&&n.data.includes('クリック')&&n.parentNode)fx(n.parentNode)});
 for(const i of['wins','tip','dlg','toast','ctx'])if($(i))ob.observe($(i),{childList:true,subtree:true})}
