import sys;sys.path.insert(0,'/tmp')
from playwright.sync_api import sync_playwright
MK="""window.__N=[0,0,0,0,0,0,0];(()=>{let f;const peers=()=>{const o=[{peer:'me',sameTab:true,kind:'viewer',presence:{}}];__N.forEach((n,c)=>{for(let i=0;i<n;i++)o.push({peer:'p'+c+'_'+i,sameTab:false,kind:'viewer',presence:{ra:{ch:c,m:'field2',x:1,y:1,name:'x',lv:1,job:'beginner',u:'u'+c+i}}})});return o};window.__fire=()=>f&&f({peers:peers()});window.claude={use:async k=>k==='room'?{presence:async()=>{},peers,onPeers:g=>{f=g;g({peers:peers()})}}:null}})()"""
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/google-chrome');c=b.new_context(viewport={'width':1280,'height':720});c.add_init_script(MK);er=[]
 for t,N in(('だれもいない',[0]*7),('1が19人',[0,19,0,0,0,0,0]),('1が満員',[0,20,3,0,0,0,0]),('1と2が満員',[0,20,25,1,0,0,0]),('全部満員',[0,30,25,22,28,21,40])):
  p=c.new_page();p.on('pageerror',lambda e:er.append(str(e)));p.goto('http://localhost:8765/dbg.html');p.wait_for_timeout(900);p.evaluate("n=>{__N=n;__fire()}",N);p.click('#lgs');p.wait_for_timeout(250);print(t,p.evaluate("document.querySelector('.scr.on').id"),p.inner_text('#chlab'));p.close()
 p=c.new_page();p.on('pageerror',lambda e:er.append(str(e)));p.goto('http://localhost:8765/dbg.html');p.wait_for_timeout(900);p.click('#lgs');p.wait_for_timeout(200);a=p.inner_text('#chlab');p.evaluate("()=>{__N=[0,20,0,0,0,0,0];__fire()}");p.wait_for_timeout(100);print('選択中に1が満員',a,'→',p.inner_text('#chlab'))
 p.click('#stch');p.wait_for_timeout(200);p.click('[data-ch="1"]');p.wait_for_timeout(200);print('自分で1を選ぶ',p.inner_text('#chlab'));p.click('#snew');p.fill('#nm','てすと');p.click('#go');p.wait_for_timeout(300);p.click('#sgo');p.wait_for_timeout(900);print('入った',p.evaluate("__e('myCh+\" \"+playing')"))
 p.reload();p.wait_for_timeout(900);p.click('#lgs');p.wait_for_timeout(200);p.click('#sbk');p.wait_for_timeout(200);print('もどる',p.evaluate("document.querySelector('.scr.on').id"),er)
