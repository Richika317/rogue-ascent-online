import sys;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw);pg.wait_for_timeout(1500);pg.screenshot(path='/tmp/se1.png');enter(pg);pg.mouse.click(600,300);pg.wait_for_timeout(5000)
 E=lambda c:pg.evaluate("c=>__e(c)",c)
 print(E("[AC&&AC.state,sfP,SEF.length,Object.keys(sfOk).length,Object.keys(SEP.D).filter(k=>!BUF[k]).join(),SEF.filter(k=>!sfOk[k]).join(),SEF.filter(k=>!SEP.D[k]).join()].join('|')"),pg.errs)
 E("for(const k of SEF)sfx(k);0");pg.route('**/audio/se/*',lambda r:r.abort());pg.set_viewport_size({'width':390,'height':780});pg.reload();pg.wait_for_timeout(2500);pg.screenshot(path='/tmp/se2.png')
 pg.mouse.click(200,300);pg.wait_for_timeout(5000);print('読めない時',E("[sfP,Object.keys(sfOk).length,Object.keys(BUF).length].join()"),pg.errs)
