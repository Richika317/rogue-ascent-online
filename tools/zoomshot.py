# 技の1コマを大きく見る： zoomshot.py 出力 技id:コマ数,…  （ちぢめずに切り出して2列にならべる）
import sys,json,io;sys.path.insert(0,'/tmp')
from spd import *
from PIL import Image,ImageDraw
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.set_viewport_size({'width':1280,'height':720});pg.wait_for_timeout(400)
  pg.evaluate(CLK);pg.wait_for_timeout(200);E("OPT.dmg=0;0");ims=[]
  for a in sys.argv[2].split(','):
   k,n=a.split(':');n=int(n)
   j,t,ult,u5,mv=json.loads(E("(()=>{const j=Object.keys(JOBS).find(j=>JOBS[j].skills.includes('%s')),s=SK['%s'];return JSON.stringify([j,JOBS[j].tier,!!s.ult,!!s.u5,s.t==='mv'])})()"%(k,k)))
   E("__prep('%s',%d,'%s')"%(j,[0,0,60,130,300,450,550,650,750,850,1000][t],'dawnhill' if t>8 else 'eclipsekeep' if t>4 else 'skygarden'))
   E("P.god=9;P.inv=0;P.x=%s;P.dir=1;mcR=null;SUMS=[];{let i=0;for(const m of mobs){if(m.d.boss){m.dead=1;m.resp=999;continue}if(i<4){m.x=P.x+%s;m.y=P.y;m.x0=m.x-5;m.x1=m.x+5;m.hp=1e15;m.mhp=1e15;m.dead=m.dying=0}else{m.dead=1;m.resp=99}i++}}for(let i=0;i<14;i++)__tick(33);P.dir=1;P.cd={};texts=[];fx=[];useSkill('%s');for(let i=0;i<%d;i++)__tick(33);0"%(1500 if ult else 900,'[-330,-120,150,360][i]' if ult else '%s'%(__import__('os').environ.get('NEAR','180+i*110'))+'',k,n))
   im=Image.open(io.BytesIO(pg.screenshot(type='png')));im=im.crop((160,60,1120,600)) if ult else im.crop((330,230,1130,680));im=im.resize((800,450));ImageDraw.Draw(im).text((5,5),a,fill='red');ims.append(im)
  o=Image.new('RGB',(1600,450*((len(ims)+1)//2)));[o.paste(m,((i%2)*800,(i//2)*450)) for i,m in enumerate(ims)];o.save(sys.argv[1],quality=92);print(pg.errs[:3])
