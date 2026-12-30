# キャラを作る・名前を変える・消す・引っ越し（スマホとPC）
import sys;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/google-chrome')
 for nm,w,h in [('yoko',844,390),('tate',390,844),('pc',1280,720)]:
  cx=b.new_context(viewport={'width':w,'height':h},has_touch=nm!='pc',is_mobile=nm!='pc');pg=cx.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)));dl=[];pg.on('dialog',lambda d:(dl.append(d.message),d.accept()))
  pg.goto('http://localhost:8765/dbg.html');pg.wait_for_timeout(1500);E=lambda c:pg.evaluate("c=>__e(c)",c);S=lambda n:pg.screenshot(path=f'/tmp/sl_{nm}_{n}.png')
  E('startTitle(1);0');pg.wait_for_timeout(600)
  for i in range(3):
   pg.click('#snew');pg.wait_for_timeout(300)
   if i==0:S('new')
   pg.fill('#nm',f'ためし{i}');pg.click('#go');pg.wait_for_timeout(700)
   if E("playing"):pg.goto('http://localhost:8765/dbg.html');pg.wait_for_timeout(1200);E('startTitle(1);0');pg.wait_for_timeout(600)
  S('list');n0=E("CH.list.length")
  try:
   pg.click('text=名前を変える',timeout=3000);pg.wait_for_timeout(300);S('ren');
  except Exception as e:print('ren',str(e)[:100])
  pg.keyboard.press('Escape');pg.wait_for_timeout(200)
  try:
   E("document.getElementById('dlg').style.display='none';0");pg.click('#sdel',timeout=3000);pg.wait_for_timeout(200);S('del');pg.click('#sdel',timeout=3000);pg.wait_for_timeout(300)
  except Exception as e:print('del',str(e)[:200])
  n1=E("CH.list.length")
  E("$('smove').click();0");pg.wait_for_timeout(300);pg.click('#xout');pg.wait_for_timeout(600);S('move');t=pg.input_value('#xtx')
  E("CH.list=[];saveChars();0");pg.fill('#xtx',t);pg.click('#xin');pg.wait_for_timeout(600);print(nm,'人数',n0,'→消した後',n1,'→読み込み後',E("CH.list.length"),pg.inner_text('#xmsg'),er,dl);S('moved');cx.close()
