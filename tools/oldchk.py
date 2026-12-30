import sys,json;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 for f in ['old248.html','index.html']:
  b=pw.chromium.launch(executable_path='/usr/bin/google-chrome');pg=b.new_page(viewport={'width':1280,'height':720});pg.goto('http://localhost:8765/'+f);pg.wait_for_timeout(2500)
  c=dict(v=3,name='テスト',look={'hair':'#e8c860','col':'#a02030'},job='nin10',lv=1000,exp=0,gold=1,ap=0,sp=0,st=dict(str=4,dex=4,int=4,vit=4),sk=dict(bash=1),bhp=50,bmp=20,map='town',x=1700,keys={},kv=4,eq={},pouch=dict(eq=[None]*24,use=[None]*24,etc=[None]*24,chair=[None]*24),iid=1)
  pg.evaluate("s=>localStorage.setItem('ra_chars',s)",json.dumps({'list':[c],'cur':0}));pg.reload();pg.wait_for_timeout(2500)
  
  for t in ('はじめる','ゲームをはじめる','スタート','START'):
   l=pg.locator('#ttl .scr.on button',has_text=t)
   if l.count():l.first.click();break
  pg.wait_for_timeout(1200);pg.screenshot(path=f'/tmp/{f}.png');print(f,pg.evaluate("document.querySelector('#ttl')?document.querySelector('#ttl .scr.on').innerText.replace(/\\s+/g,' '):0"))
  b.close()
