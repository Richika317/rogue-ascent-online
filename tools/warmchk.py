import sys,json;sys.path.insert(0,'/tmp')
from base import *
src=open('fps.py').read();js=src[src.index('E("(()=>{P.job=')+3:src.index('"%j)')]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/google-chrome');pg=b.new_page(viewport={'width':1280,'height':720});er=[];pg.on('pageerror',lambda e:er.append(str(e)))
 def rt(r):
  t=open('/home/claude/ra-online/dbg.html',encoding='utf8').read().replace("MCH.set(K,g);let n=0;","MCH.set(K,g);(window.__mk=window.__mk||[]).push([K,g.width*g.height,MCH.size]);let n=0;",1);r.fulfill(body=t,content_type='text/html')
 pg.route('**/dbg.html',rt);pg.goto('http://localhost:8765/dbg.html');pg.wait_for_timeout(1500);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 E("P.job='mec10';P.lv=1000;derive();0");pg.wait_for_timeout(32000)
 print('待っている間',E("JSON.stringify([__mk.length,__mk.reduce((a,x)=>a+x[1],0)/1e6,__mk.map(x=>x[0]).join(' ')])"))
 E("window.__n0=__mk.length;0");E(js%'mec10');pg.wait_for_timeout(32000);print('技を出した後',E("__mk.length-__n0+' '+__mk.slice(__n0).map(x=>x[0]).join(' ')"),er)
