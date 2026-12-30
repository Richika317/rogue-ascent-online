# スマホで、窓の中を指でなぞって動かせるか
import sys,json;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/google-chrome');cx=b.new_context(viewport={'width':int(sys.argv[1]),'height':int(sys.argv[2])},has_touch=True,is_mobile=True);pg=cx.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)))
 pg.goto('http://localhost:8765/dbg.html');pg.wait_for_timeout(1200);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c);c=cx.new_cdp_session(pg)
 E("P.job='uta10';P.lv=1000;for(const x of lineage(P.job))for(const q of JOBS[x].skills)P.sk[q]=1;fixSp();derive();for(let i=0;i<20;i++)addItem(makeItem(100+i*20));PET.s.owned=Object.keys(PETS).slice(0,9);0")
 for w in ['skw','invw','eqw','shop','whw','petw','questw','optw','trw','stat','keyw','macw','infow','wmapw','jobw']:
  E("closeAll();%sopenWin('%s');0"%("P.job='beginner';" if w=='jobw' else '',w));pg.wait_for_timeout(250)
  L=pg.evaluate("""id=>{const W=document.getElementById(id),o=[];for(const e of [W.querySelector('.wb'),...W.querySelectorAll('.wb *')]){const s=getComputedStyle(e);if(/auto|scroll/.test(s.overflowY)&&e.scrollHeight>e.clientHeight+6&&e.clientHeight>40){const r=e.getBoundingClientRect();o.push([(e.className||e.id||e.tagName)+'',r.left,r.top,r.right,Math.min(r.bottom,innerHeight)])}}return o}""",E("WIN['%s'].id"%w))
  for i,(n,x0,y0,x1,y1) in enumerate(L):
   res=[]
   for fx in (.25,.5,.8):
    g=lambda:pg.evaluate("([id,i])=>{const W=document.getElementById(id),o=[];for(const e of [W.querySelector('.wb'),...W.querySelectorAll('.wb *')]){const s=getComputedStyle(e);if(/auto|scroll/.test(s.overflowY)&&e.scrollHeight>e.clientHeight+6&&e.clientHeight>40)o.push(e)}return o[i]?o[i].scrollTop:-1}",[E("WIN['%s'].id"%w),i])
    a=g();X=x0+(x1-x0)*fx;Y=y0+(y1-y0)*.75;H=(y1-y0)*.5
    c.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':X,'y':Y}]})
    for k in range(1,9):c.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':X,'y':Y-H*k/8}]});pg.wait_for_timeout(16)
    c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});pg.wait_for_timeout(350);res.append(round(g()-a))
    pg.evaluate("([id,i])=>{const W=document.getElementById(id);for(const e of [W.querySelector('.wb'),...W.querySelectorAll('.wb *')])if(e.scrollTop)e.scrollTop=0}",[E("WIN['%s'].id"%w),i])
   print(w,n[:20],'動いた量',res,'' if min(res)>0 else '  ←動かない所あり')
 print(er)
