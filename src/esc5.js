/* v086 Esc：開いているものを手前から1つずつ閉じる。何もなければメニュー。始まる前の画面では1つ戻る */
function escAct(){
 const shown=e=>e&&e.style.display==='block';
 if(!playing){if(shown($('dlg'))){$('dlg').style.display='none';return}const b=document.querySelector('#ttl .scr.on [data-back]');if(b)b.click();return}
 if(chatOpen){cin.value='';toggleChat();return}
 if(shown($('dlg'))){$('dlg').style.display='none';return}
 if(shown($('ctx'))){$('ctx').style.display='none';return}
 if(menuOpen()){menuClose();return}
 if(typing())document.activeElement.blur();
 const r=document.querySelector('.wmr');if(isOpen('wmapw')&&shown(r)){r.style.display='none';return}
 const top=Object.keys(WIN).filter(isOpen).sort((a,b)=>(+WIN[b].el.style.zIndex||0)-(+WIN[a].el.style.zIndex||0))[0];
 if(top){hideTip();WIN[top].el.querySelector('[data-close]').click();return}
 sfx('btn',.5);menuShow(menuCat);
}
window.__esc=escAct;
