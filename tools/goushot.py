# 狙撃手の技のコマ写真： goushot.py 出力 技id,…
import sys,json,io;sys.path.insert(0,'/tmp')
from spd import *
from PIL import Image,ImageDraw
TR={'snipe':'sniper','ricochet':'sniper','yawatari':'sniper','markprey':'sniper','onehundred':'takame','eagledive':'takame','barrage':'takame','huntsign':'takame'}
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.set_viewport_size({'width':1280,'height':720});pg.wait_for_timeout(400)
  pg.evaluate(CLK);pg.wait_for_timeout(200);E("OPT.dmg=0;0");rows=[]
  for k in sys.argv[2].split(','):
   j,t,ult,u5,mv=json.loads(E("(()=>{const j=Object.keys(JOBS).find(j=>JOBS[j].skills.includes('%s')),s=SK['%s'];return JSON.stringify([j,JOBS[j].tier,!!s.ult,!!s.u5,s.t==='mv'])})()"%(k,k)))
   E("__prep('%s',%d,'%s')"%(j,[0,0,60,130,300,450,550,650,750,850,1000][t],'dawnhill' if t>8 else 'eclipsekeep' if t>4 else 'skygarden'))
   E("P.god=9;P.inv=0;P.x=%s;P.dir=1;mcR=null;SUMS=[];{let i=0;for(const m of mobs){if(m.d.boss){m.dead=1;m.resp=999;continue}if(i<4){m.x=P.x+%s;m.y=P.y;m.x0=m.x-5;m.x1=m.x+5;m.hp=1e15;m.mhp=1e15;m.dead=m.dying=0}else{m.dead=1;m.resp=99}i++}}for(let i=0;i<14;i++)__tick(33);P.dir=1;P.cd={};texts=[];fx=[];useSkill('%s');0"%(1500 if ult else 900,'[-330,-120,150,360][i]' if ult else '180+i*110',k))
   ims=[]
   for s in((15,30,40,46) if u5 else (9,14,10,12) if ult else (3,3,4,4)):
    E("for(let i=0;i<%d;i++)__tick(33);0"%s);im=Image.open(io.BytesIO(pg.screenshot(type='jpeg',quality=90)));ims.append(im.resize((640,360)) if ult else im.crop((330,170,1130,620)).resize((640,360)))
   w=Image.new('RGB',(2560,360));[w.paste(m,(i*640,0)) for i,m in enumerate(ims)];ImageDraw.Draw(w).text((5,5),k,fill='red');rows.append(w)
  o=Image.new('RGB',(2560,360*len(rows)));[o.paste(w,(0,i*360)) for i,w in enumerate(rows)];o.resize((1920,270*len(rows))).save(sys.argv[1],quality=88);print(pg.errs[:3])
