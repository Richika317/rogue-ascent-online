# スマホ・タブレットの見た目：電球・チャット・題名・選ぶ・作る・会話・店
import sys;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/google-chrome')
 for nm,w,h in [('yoko',844,390),('tate',390,844),('tab',768,1024),('se',667,375)]:
  cx=b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=True,device_scale_factor=1.5);pg=cx.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)))
  pg.goto('http://localhost:8765/dbg.html');pg.wait_for_timeout(1200);S=lambda n:pg.screenshot(path=f'/tmp/ph_{nm}_{n}.png');E=lambda c:pg.evaluate("c=>__e(c)",c)
  S('title');enter(pg)
  E("(()=>{P.lv=60;P.job='thief';fixSp();derive();P.hp=P.mhp;})()");pg.touchscreen.tap(w/2,h/2);pg.wait_for_timeout(900);pg.evaluate("document.getElementById('jbulb').style.display='block'");
  pg.click('#jbulb',force=True);pg.wait_for_timeout(300);S('bulb')
  E("jbTalk()");pg.wait_for_timeout(300);S('talk');E("closeAll();jbOpen=0;0");pg.wait_for_timeout(500)
  pg.click('#chmin');pg.wait_for_timeout(300);S('chat');pg.click('#chmin')
  E("(()=>{SHOPK='item';openWin('shop');openWin('invw')})()");pg.wait_for_timeout(400);S('shop');E("closeAll()")
  E("(()=>{P.job='beginner';P.lv=10;openWin('jobw')})()");pg.wait_for_timeout(500);S('job');E("closeAll();P.hp=0");pg.wait_for_timeout(1500);S('dead')
  print(nm,er,pg.evaluate("""()=>['map','stbox','menu','online','qs','chat','jbulb'].map(i=>{const r=document.getElementById(i).getBoundingClientRect();return i+':'+[r.left,r.top,r.right,r.bottom].map(Math.round)}).join(' ')"""))
  cx.close()
