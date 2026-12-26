import sys
from playwright.sync_api import sync_playwright
def start(pw,w=1280,h=760,f='dbg.html'):
 b=pw.chromium.launch(executable_path='/usr/bin/google-chrome');pg=b.new_page(viewport={'width':w,'height':h});pg.errs=[]
 pg.on('pageerror',lambda e:pg.errs.append(str(e)));pg.goto('http://localhost:8765/'+f);pg.wait_for_timeout(1200)
 return b,pg
def enter(pg):
 pg.wait_for_timeout(900);pg.evaluate("__e('startTitle(1);0')");pg.wait_for_timeout(700);0;pg.click('#snew');pg.fill('#nm','テスト');pg.click('#go');pg.wait_for_timeout(500)
 try: pg.click('#sgo',timeout=2000)
 except: pass
 pg.wait_for_timeout(1200)
