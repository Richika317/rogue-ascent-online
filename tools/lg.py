import sys;sys.path.insert(0,'/tmp')
from playwright.sync_api import sync_playwright
from PIL import Image
STUB="window.CLOUD={user:async()=>{const u=localStorage.getItem('__g');return u?{uid:u,name:'りちか'}:null},login:async()=>{if(window.__fail)throw{code:'auth/popup-closed-by-user'};localStorage.setItem('__g','U1')},logout:async()=>{localStorage.removeItem('__g')},load:async u=>null,save:async()=>{}};"
D='/home/claude/audit/lg';import os;os.makedirs(D,exist_ok=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/google-chrome')
 def new(w,h,stub=1,**k):
  c=b.new_context(viewport={'width':w,'height':h},**k)
  if stub:c.add_init_script(STUB)
  p=c.new_page();p.errs=[];p.on('pageerror',lambda e:p.errs.append(str(e)+str(e.stack)[:300]));p.goto('http://localhost:8765/dbg.html');p.wait_for_timeout(1300);return p
 on=lambda p:p.evaluate("document.querySelector('.scr.on').id");E=lambda p,s:p.evaluate("c=>__e(c)",s)
 p=new(1280,720);p.screenshot(path=D+'/1.png');p.click('#pnb');p.wait_for_timeout(300);p.screenshot(path=D+'/p.png');p.click('#scrP [data-back]');p.wait_for_timeout(200);p.mouse.click(200,500);p.keyboard.press('a');p.wait_for_timeout(300);print('未ログインで外を押す',on(p))
 E(p,"window.__fail=1");p.click('#lgg');p.wait_for_timeout(300);print('失敗の表示',p.inner_text('#lgm'));E(p,"window.__fail=0");p.click('#lgg');p.wait_for_timeout(1200);p.screenshot(path=D+'/2.png');print('ログイン直後',on(p),p.inner_text('#lgw'));p.wait_for_timeout(1700);print('自動で',on(p))
 p.click('#lgs');p.wait_for_timeout(200);p.click('#scrC [data-back="T"]');p.wait_for_timeout(1800);print('もどるとタイトルのまま',on(p));p.click('#lgs');p.wait_for_timeout(200);print(on(p));p.click('[data-ch="2"]');p.wait_for_timeout(500);p.screenshot(path=D+'/3.png')
 p.click('.csl.em >> nth=0');p.wait_for_timeout(200);print('枠から作成',on(p));p.fill('#nm','くるみ');p.click('#go');p.wait_for_timeout(300)
 E(p,"(()=>{const J=['万夢の女神','剣そのもの','死そのもの','月そのもの','暁の始祖神','世界を護る者','宇宙の詠み手'];const id=n=>Object.keys(JOBS).find(j=>JOBS[j].name===n);J.forEach((n,i)=>{const c=newSave('ともだち'+(i+1),{hair:HAIRS[(i*3+4)%12],col:CLOTHS[i%7],hs:i%8,fc:i%5,skin:SKINS[0]});c.job=id(n);c.lv=900-i*110;CH.list.push(c)});selSlot=2;saveChars();renderSlots()})();0");p.click('#stj');p.wait_for_timeout(300);p.screenshot(path=D+'/4.png');print(p.inner_text('#stsl'),p.errs)
 st=p.evaluate("localStorage.getItem('ra_chars')")
 p.reload();p.wait_for_timeout(1500);p.click('#lgs');p.wait_for_timeout(300);p.click('[data-ch="1"]');p.wait_for_timeout(300);print('保存',p.inner_text('#stsl'));p.click('#sgo');p.wait_for_timeout(1200);print('開始',E(p,"playing+P.name"),p.errs)
 q=new(1280,720);q.click('#lgn');q.wait_for_timeout(200);print('ログインしないで',on(q))
 q=new(1280,720,0);print('CLOUDなし',q.inner_text('#lgp'));q.mouse.click(500,650);q.wait_for_timeout(200);print(on(q))
 for i,(w,h) in enumerate(((844,390),(390,844),(740,360))):
  q=new(w,h,1,device_scale_factor=2,has_touch=True,is_mobile=True);q.screenshot(path=f'{D}/m{i}a.png');q.evaluate("s=>localStorage.setItem('ra_chars',s)",st);q.reload();q.wait_for_timeout(1300);q.click('#pnb');q.wait_for_timeout(200);q.screenshot(path=f'{D}/m{i}p.png');q.click('#scrP [data-back]');q.wait_for_timeout(200);q.click('#lgn');q.wait_for_timeout(200);q.click('[data-ch="1"]');q.wait_for_timeout(400);q.screenshot(path=f'{D}/m{i}b.png')
  print(w,h,q.evaluate("[document.getElementById('ttl').scrollHeight,innerHeight,document.getElementById('ttl').scrollWidth,innerWidth]"),q.errs)
