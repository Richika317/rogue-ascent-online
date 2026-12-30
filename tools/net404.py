# 見つからないファイル(404)と、名前のない効果音さがし
import sys,json,re;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw,1280,720);miss=set();pg.on('response',lambda r:r.status>=400 and 'localhost' in r.url and miss.add(r.url));pg.reload();pg.wait_for_timeout(2500);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 for m in json.loads(E("JSON.stringify(Object.keys(MAPS))")):
  E("P.god=999;enterMap('%s',600);0"%m);pg.wait_for_timeout(250)
 for w in json.loads(E("JSON.stringify(Object.keys(WIN))")):
  E("openWin('%s');0"%w);pg.wait_for_timeout(60);E("closeAll();0")
 print('404',len(miss),list(miss)[:20])
 src=open('/home/claude/ra-online/dbg.html',encoding='utf8').read();n=set(re.findall(r"sfx\('([a-zA-Z0-9_]+)'",src))|set(re.findall(r"\.s\('([a-zA-Z0-9_]+)'",src))
 E("window.__sn=%s;0"%json.dumps(sorted(n)));print(len(n),'音の名前',E("sfx.toString().slice(0,900)"))
