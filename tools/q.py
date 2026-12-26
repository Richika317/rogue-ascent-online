import sys;sys.path.insert(0,'/tmp')
from spd import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);print(pg.evaluate("c=>__e(c)",sys.argv[1]));print(pg.errs)
