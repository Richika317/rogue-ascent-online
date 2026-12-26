from spd import *
from PIL import Image,ImageDraw,ImageFont
import io
names=sys.argv[1].split(',');FRS=[4,9]
f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',15)
with sync_playwright() as pw:
  b,pg=start(pw,1280,620,'dbg.html');enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
  pg.add_style_tag(content="body *:not(canvas):not(:has(canvas)){visibility:hidden!important}canvas{visibility:visible}#map,#map *{visibility:hidden!important}")
  E("PET.on=null;PET.s.active=null;OPT.dmg=0;OPT.post=0;popText=()=>{};toast=()=>{};enterMap('field1',1500);0");pg.wait_for_timeout(1000);pg.evaluate(CLK)
  E("{const o=drawFx;drawFx=dt=>{o(dt);if(window.__b){cx.strokeStyle='#ff2020';cx.lineWidth=2;cx.strokeRect(__b.l,__b.t,__b.r-__b.l,__b.b-__b.t)}}}0")
  ims=[]
  for n in names:
    k=E("Object.keys(SK).find(k=>SK[k].name==='%s'&&Object.values(JOBS).some(j=>j.skills.includes(k)))"%n)
    E("P.job=Object.keys(JOBS).find(j=>JOBS[j].skills.includes('%s'));P.lv=1000;P.sk={};for(const x of lineage(P.job))for(const q of JOBS[x].skills)P.sk[q]=SK[q].max;derive();fx=[];projs=[];SUMS=[];P.cd={};P.actT=0;P.mp=P.mmp=1e6;P.god=99;P.hp=P.mhp;P.x=1700;P.y=M.ground;P.dir=1;P.ground=true;P.vx=0;P.knock=0;shake=0;window.__b=hitBox(skillDef('%s'));while(mobs.length<6)mobs.push(spawnMob(mobs[0].type,0));mobs=mobs.slice(0,6);mobs.forEach((m,i)=>{m.d={...m.d,hp:1e18};m.hp=1e18;m.dead=m.dying=0;m.x=__b.l+(__b.r-__b.l)*(.05+.18*i);m.y=M.ground;m.frz=99;m.x0=0;m.x1=M.w});for(let i=0;i<3;i++)__tick(33);P.actT=0;useSkill('%s');0"%(k,k,k))
    p=0
    for F in FRS:
      E("for(let i=0;i<%d;i++){mobs.forEach(m=>m.frz=99);__tick(33)}0"%(F-p));p=F
      im=Image.open(io.BytesIO(pg.screenshot(type='jpeg',quality=88))).crop((140,60,1240,560)).resize((620,282));ImageDraw.Draw(im).text((4,2),n+f' {F}',font=f,fill='white',stroke_width=3,stroke_fill='black');ims.append(im)
  C=4;o=Image.new('RGB',(620*C,282*((len(ims)+C-1)//C)))
  for i,m in enumerate(ims):o.paste(m,(i%C*620,i//C*282))
  o.save('/tmp/rv.jpg',quality=85);print(pg.errs[:3])
