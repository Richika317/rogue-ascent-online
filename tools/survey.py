# 全職業の技を1行ずつ並べる： survey.py 出力 職業10,… 
import sys,io;sys.path.insert(0,'/tmp');sys.path.insert(0,'/home/claude/audit')
from spd import *
from PIL import Image,ImageDraw
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.set_viewport_size({'width':1280,'height':720});pg.wait_for_timeout(400)
  pg.evaluate(CLK);pg.wait_for_timeout(200);E("OPT.dmg=0;0")
  J=sys.argv[2].split(',');out=Image.new('RGB',(2100,300*len(J)));D=ImageDraw.Draw(out)
  for r,j in enumerate(J):
   L=E("lineage('%s').slice(2).map(k=>[k,JOBS[k].req||50,JOBS[k].skills.filter(s=>!/^up/.test(s)&&SK[s].m&&!['mv','tele','buff'].includes(SK[s].t))])"%j)
   for c,(i,n) in enumerate(((0,0),(1,0),(2,1),(3,0),(5,1),(8,0),(8,1))):
    k,q,S=L[i];
    if not S:continue
    s=S[min(n,len(S)-1)]
    E("__prep('%s',%d,'%s')"%(k,q+30,'dawnhill' if q>800 else 'eclipsekeep' if q>300 else 'skygarden'))
    E("P.god=0;P.inv=0;P.x=900;P.dir=1;mcR=null;SUMS=[];{let i=0;for(const m of mobs){if(m.d.boss){m.dead=1;m.resp=999;continue}if(i<4){m.x=P.x+90+i*70;m.y=P.y;m.hp=1e15;m.mhp=1e15;m.dead=m.dying=0}else{m.dead=1;m.resp=99}i++}}for(let i=0;i<12;i++)__tick(33);P.dir=1;P.cd={};texts=[];fx=[];useSkill('%s');for(let i=0;i<9;i++)__tick(33);0"%s)
    im=Image.open(io.BytesIO(pg.screenshot(type='jpeg',quality=90)));out.paste(im.crop((400,150,1000,750-0)).resize((300,300)),(c*300,r*300));D.text((c*300+4,r*300+4),k+' '+s,fill='white')
  out.save(sys.argv[1],quality=88);print(pg.errs[:4])
