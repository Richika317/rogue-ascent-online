from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch();pg=b.new_page();pg.on('pageerror',lambda e:print('E',str(e)[:300],(e.stack or '')[:400]));pg.goto('http://localhost:8765/dbg.html');pg.wait_for_timeout(3000)
