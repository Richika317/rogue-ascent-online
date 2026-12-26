import os,subprocess
from spd import *
I=int(sys.argv[1]);O='/home/claude/audit/hunt';os.makedirs(O,exist_ok=True)
CSS="body *:not(canvas):not(:has(canvas)):not(#cap9):not(#cap9 *){visibility:hidden!important}canvas{visibility:visible}#map,#map *{visibility:hidden!important}#cap9{position:fixed;left:30px;top:20px;z-index:99999;font:900 40px 'M PLUS Rounded 1c','Noto Sans CJK JP',sans-serif;color:#fff;-webkit-text-stroke:8px #14202e;paint-order:stroke fill;pointer-events:none}#cap9 small{display:block;font-size:26px;color:#ffe08a;margin-top:2px}"
SP=json.load(open('/home/claude/audit/spd.json'));MP=['paperfield','colorsea','wordforest','dawnhill'];F=210
with sync_playwright() as pw:
 b,pg=start(pw,1280,720);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 init(E);E("OPT.dmg=0;OPT.fxMe=1;P.name='りちか';window.__L=[];window.__f=-1;{const l={};sfx=(k,v=1,r=1)=>{if(__f<0)return;const n=performance.now();if(n-(l[k]||0)<60)return;l[k]=n;__L.push([__f,k,v,r])}}0")
 pg.add_style_tag(content=CSS);pg.evaluate("document.body.insertAdjacentHTML('beforeend','<div id=cap9></div>')");pg.evaluate(CLK);pg.wait_for_timeout(300)
 J=E("Object.keys(JOBS).filter(j=>JOBS[j].tier===10)")
 for n,j in list(enumerate(J))[I::2]:
  if len(sys.argv)>2 and n not in map(int,sys.argv[2].split(',')):continue
  E("window.__f=-1;__L=[];__prep('%s',1000,'%s');0"%(j,MP[n%4]));pg.wait_for_timeout(1500)
  E("for(let i=0;i<110;i++){__step();__tick(33)}0");k0=E("window.__f=0;__k");nm=E("JOBS['%s'].name"%j);tmp=f"{O}/_{n:02d}.mp4"
  p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf',f'fade=t=in:d=0.2,fade=t=out:st={F/30-.2}:d=0.2,scale=out_range=tv,format=yuv420p','-c:v','libx264','-crf','21','-preset','veryfast','-pix_fmt','yuv420p',tmp],stdin=subprocess.PIPE)
  for f in range(F):
   k=E("window.__f=%d;__step();__tick(33);__k"%f)-k0
   if f%6==0:pg.evaluate("([a,b])=>{cap9.innerHTML='<span></span><small></small>';cap9.children[0].textContent=a;cap9.children[1].textContent=b}",[nm,f'1分に約{SP[j]}体　／　この場面 {k}体'])
   x=pg.screenshot(type='jpeg',quality=92);p.stdin.write(x)
   if f in(60,150):open(f"{O}/t{n:02d}_{f}.jpg",'wb').write(x)
  p.stdin.close();p.wait()==0 and os.rename(tmp,f"{O}/{n:02d}.mp4");json.dump([F,E("__L")],open(f"{O}/{n:02d}.json",'w'));print(n,nm,k,pg.errs[:1],flush=True)
