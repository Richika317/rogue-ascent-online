# 仮の動く見本：イラストのキャラをゲームの中で動かす
import sys,subprocess;sys.path.insert(0,'/tmp')
from spd import *
out=sys.argv[1]
with sync_playwright() as pw:
  b,pg=start(pw,1280,720,'dbgN.html');enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.wait_for_timeout(1500);pg.evaluate(CLK);pg.wait_for_timeout(200)
  pg.add_style_tag(content='#chat,#chatw,.chatw{display:none!important}')
  ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','20','-c:v','mjpeg','-i','-','-c:v','libx264','-vf','scale=960:-2','-crf','24','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=subprocess.PIPE)
  def run(n,pre=''):
    for i in range(n):
      E(pre+"P.god=9;P.hp=P.mhp;P.mp=P.mmp;__tick(50);0");ff.stdin.write(pg.screenshot(type='jpeg',quality=86))
  E("__prep('takame',130,'skygarden');enterMap('town',1500);P.dir=1;0");E("for(let i=0;i<40;i++)__tick(33);0")
  run(24);run(44,"keys.right=1;keys.left=0;");run(1,"keys.right=1;pressed.jump=1;");run(16,"keys.right=1;");run(8,"keys.right=0;");run(36,"keys.left=1;");run(1,"keys.left=1;pressed.jump=1;");run(14,"keys.left=1;");run(14,"keys.left=0;")
  E("keys.left=keys.right=0;__prep('takame',130,'skygarden');0");E("for(let i=0;i<40;i++)__tick(33);0")
  E("(()=>{P.x=900;P.y=M.ground;P.dir=1;let i=0;for(const m of mobs){if(m.d.boss){m.dead=1;m.resp=999;continue}if(i<4){m.x=P.x+200+i*100;m.y=P.y;m.x0=m.x-10;m.x1=m.x+10;m.hp=m.mhp=1e15;m.dead=m.dying=0}else{m.dead=1;m.resp=999}i++}})();0")
  run(14)
  for k,n in(('onehundred',16),('eagledive',18),('barrage',26),('onehundred',14),('barrage',26)):
    E("P.cd={};P.actT=0;P.dir=1;useSkill('%s');0"%k);run(n)
  E("__prep('takame',130,'skygarden');0");E("for(let i=0;i<30;i++)__tick(33);0")
  for i in range(150):
    E("__step();P.god=9;P.hp=P.mhp;__tick(50);0");ff.stdin.write(pg.screenshot(type='jpeg',quality=86))
  ff.stdin.close();ff.wait();print(pg.errs[:3])
