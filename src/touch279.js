/* ===== v279 スマホ：持ち物・倉庫に品がいっぱいの時も、指でなぞって上下に動かせるようにする ===== */
{const s=document.createElement('style');s.textContent=`.grid.pany,.grid.pany .cell,.grid.pany .cell *{touch-action:pan-y!important}`;document.body.append(s);
 const f=w=>{const g=WIN[w].body.querySelector('.grid');if(g)g.classList.toggle('pany',document.body.classList.contains('tch')&&g.scrollHeight>g.clientHeight+4)};
 const A=renderInv;renderInv=function(){A();f('invw')};const B=renderWh;renderWh=function(){B();f('whw')};
 const OA=openWin;openWin=function(a){OA(a);if(a==='invw'||a==='whw')f(a)};
 /* なぞって動いた時は、つかんでいた品を元にもどす */
 addEventListener('pointercancel',()=>{if(drag){if(drag.ghost)drag.ghost.remove();drag=null;document.querySelectorAll('.drophl').forEach(x=>x.classList.remove('drophl'))}winMove=null})}
