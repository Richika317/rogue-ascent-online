# 設定の窓：全部のスイッチ・つまみを動かして、エラーと、開きなおしても残るか
import sys,json;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw,1280,720);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c);print('始まりの場所',E("mapId+' '+P.x+' '+P.y"))
 E("openWin('optw');0");pg.wait_for_timeout(200);pg.screenshot(path='/tmp/opt.png')
 n=pg.evaluate("document.querySelectorAll('#wopt input,#wopt select,#wopt .wb button').length");print('部品',n)
 a0=json.loads(E("JSON.stringify(OPT)"))
 for i in range(n):
  r=pg.evaluate("""i=>{const e=document.querySelectorAll('#wopt input,#wopt select,#wopt .wb button')[i];if(!e)return'なし';const nm=(e.closest('label')||e.parentElement||e).innerText.slice(0,24).replace(/\\n/g,' ');if(e.type==='checkbox'||e.type==='radio'||e.tagName==='BUTTON'){if(/全画面|ログアウト|戻る|最初/.test(e.innerText))return'とばす '+e.innerText;e.click()}else if(e.type==='range'){e.value=(+e.min+ +e.max)/2.7;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))}else if(e.tagName==='SELECT'){e.selectedIndex=(e.selectedIndex+1)%e.options.length;e.dispatchEvent(new Event('change',{bubbles:true}))}return e.tagName+' '+(e.type||'')+' '+nm}""",i);pg.wait_for_timeout(90);print(i,r,pg.errs[-1:] );pg.errs.clear()
 a=json.loads(E("JSON.stringify(OPT)"));print('変わった',{k:(a0.get(k),a[k]) for k in a if a0.get(k)!=a[k]});pg.wait_for_timeout(400);pg.screenshot(path='/tmp/opt2.png')
 pg.reload();pg.wait_for_timeout(1500);c=json.loads(E("JSON.stringify(OPT)"));print('開きなおし ちがい',{k:(a[k],c.get(k)) for k in a if a[k]!=c.get(k)},pg.errs)
