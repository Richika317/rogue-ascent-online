import os,subprocess
from spd import *
CSS="body *:not(canvas):not(:has(canvas)){visibility:hidden!important}canvas{visibility:visible}#map,#map *{visibility:hidden!important}"
ON=int(sys.argv[1]);O='/home/claude/audit/pxv';os.makedirs(O,exist_ok=True)
src=open('/tmp/pxt.py').read();CAST=src[src.index('  E("window.__cast=')+4:];CAST=CAST[:CAST.index(';0")')+3]
SC=[('muk10',2,0,55),('muk10',4,0,55),('sei10',5,0,60),('kon10',3,0,60),('kikai10',6,0,60),('gou10',7,0,60),('muk10',7,1,65),('gek10',9,1,65)]
with sync_playwright() as pw:
  b,pg=start(pw,1280,720,'px.html');enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c);pg.add_style_tag(content=CSS)
  init(E);E("OPT.dmg=0;enterMap('field1',1500);0");pg.wait_for_timeout(1200);pg.evaluate(CLK);pg.wait_for_timeout(300);E(eval(CAST))
  p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p',f'{O}/{ON}.mp4'],stdin=subprocess.PIPE);N=[];fr=0
  def shot():
    p.stdin.write(pg.screenshot(type='jpeg',quality=93,clip={'x':0,'y':200,'width':1280,'height':520}))
  for j,t,i,n in SC:
    E("Math.random=(()=>{let s=77;return()=>(s=(s*16807)%2147483647)/2147483647})();0");nm=E("__cast('%s',%d,%d,%d)"%(j,t,i,ON));N.append([nm,fr])
    for f in range(n):shot();E("P.god=9;mobs.forEach(m=>{m.hp=1e18;m.tel=null;m.frz=9});__tick(33);0");fr+=1
  N.append(['狩り（マクロ長押し）',fr]);E("Math.random=(()=>{let s=5;return()=>(s=(s*16807)%%2147483647)/2147483647})();PXF.on=%d;__prep('muk10',1000,'dawnhill');0"%ON);pg.wait_for_timeout(1500);E("for(let i=0;i<70;i++){__step();__tick(33)}0")
  for f in range(180):shot();E("__step();__tick(33);0");fr+=1
  N.append(['',fr]);p.stdin.close();p.wait();json.dump(N,open(f'{O}/n.json','w'),ensure_ascii=False);print(ON,fr,N,pg.errs[:2])
