# いまの見た目：町と狩場の等倍写真と、キャラの拡大
import sys,io;sys.path.insert(0,'/tmp')
from spd import *
from PIL import Image
with sync_playwright() as pw:
  b,pg=start(pw,1280,720);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.wait_for_timeout(300)
  E("__prep('tenkyuushin',480,'eclipsekeep');enterMap('town',1000);0");pg.wait_for_timeout(1500);pg.screenshot(path='/tmp/l1.png')
  E("enterMap('field1',900);0");pg.wait_for_timeout(1500);pg.screenshot(path='/tmp/l2.png')
  a=Image.open('/tmp/l1.png');c=a.crop((440,330,840,560)).resize((1200,690),Image.NEAREST);c.save('/tmp/l3.png')
  print(E("[cv.width,cv.height,DPR,OPT.hq,devicePixelRatio].join()"))
