from spd import *
import sys
from PIL import Image
import io
S=sys.argv[1].split(',')
with sync_playwright() as pw:
  b,pg=start(pw,2400,1000,'dbg.html');enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
  E("PET.on=null;PET.s.active=null;OPT.dmg=0;OPT.shake=0;popText=()=>{};toast=()=>{};enterMap('field1',1500);0");pg.wait_for_timeout(1000);pg.evaluate(CLK);pg.wait_for_timeout(300)
  R=[]
  for a in S:
    j,k=a.split('/')
    E("P.job='%s';P.lv=1000;P.sk={};for(const x of lineage(P.job))for(const q of JOBS[x].skills)P.sk[q]=SK[q].max;derive();fx=[];LFX.length=0;projs=[];SEQ.length=0;P.cd={};P.actT=0;P.mp=P.mmp=1e6;P.god=99;P.x=1000;P.y=M.ground;P.dir=1;P.vx=0;0"%j)
    E("(()=>{const s=skillDef('%s');window.__b=hitBox(s,s.t==='dash'?P.x:undefined)})();mobs.forEach((m,i)=>{m.d={...m.d,hp:1e18};m.hp=1e18;m.dead=m.dying=0;m.x=__b.l+(__b.r-__b.l)*(.05+.9*i/(mobs.length-1));m.y=M.ground;m.frz=99});killFx=()=>{};for(let i=0;i<3;i++)__tick(33);0"%k)
    E("useSkill('%s');0"%k)
    n=0
    for w in (9,9):
      E("for(let i=0;i<%d;i++){P.x=1000;P.god=99;__tick(33)}0"%w)
      c=E("JSON.stringify([(__b.l-cam.x),(__b.r-cam.x),(__b.t-(cam.y||0)),(__b.b-(cam.y||0)),innerWidth,cv.width,typeof VW!=='undefined'?VW:0])")
      im=Image.open(io.BytesIO(pg.screenshot())).convert('RGB');R.append(im);print(a,c)
  W=R[0].width//2;H=R[0].height//2;o=Image.new('RGB',(W*2,H*((len(R)+1)//2)))
  for i,im in enumerate(R):o.paste(im.resize((W,H)),(i%2*W,i//2*H))
  o.save('/tmp/s288.png');print(pg.errs[:3])
