import sys;sys.path.insert(0,'/tmp')
from spd import *
with sync_playwright() as pw:
  b,pg=start(pw,1920,1080,'dbgN.html');enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.wait_for_timeout(1200)
  pg.add_style_tag(content='#chat,#chatw,.chatw{display:none!important}')
  E("__prep('takame',130,'skygarden');enterMap('town',1560);P.dir=1;0");pg.wait_for_timeout(2500);pg.screenshot(path='/tmp/n1.png');print(pg.errs[:2])
