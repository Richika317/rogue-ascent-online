import sys,json,io,os;sys.path.insert(0,'/tmp')
from base import *
from PIL import Image,ImageChops,ImageStat
W='/home/claude/audit/sk3';os.makedirs(W,exist_ok=True);end=sys.argv[1]
with sync_playwright() as pw:
 b,pg=start(pw,1280,760);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c);pg.clock.install();pg.clock.pause_at(pg.evaluate('Date.now()')+300)
 E("PET.s.active=null;PET.on=null;$('chat').style.display='none';$('map').style.display='none';0")
 L=json.loads(E("JSON.stringify(lineage('%s').filter(j=>JOBS[j].tier>1).map(j=>({j,n:JOBS[j].name,t:JOBS[j].tier,req:JOBS[j].req,d:JOBS[j].desc,s:JOBS[j].skills.map(k=>{const s=SK[k];return{k,n:s.name,t:s.t,max:s.max,pw:s.m?s.m*(1+(s.gr||.06)*(s.max-1))*100:0,h:(s.hits||1)*(s.mh||1),c:s.n||1,cd:s.cd,mp:s.mp,bs:!!s.bs,u:!!s.ult,d:s.tip}})})))"%end))
 sheet={};json.dump(L,open(W+'/%s.json'%end,'w'),ensure_ascii=False)
 for J in L:
  E("(()=>{P.job='%s';P.lv=Math.min(899,JOBS[P.job].req+20);P.sk={bash:1,airstep:1};for(const c of lineage(P.job))for(const k of JOBS[c].skills)P.sk[k]=SK[k].max;P.eq=trialSave(P.job).eq;P.bhp=5e5;P.bmp=5e5;derive();P.hp=P.mhp*.5;P.mp=P.mmp;enterMap('field1',900);mobs=mobs.filter(m=>!m.d.boss).slice(0,6);OPT.dmg=0})();0"%J['j'])
  for _ in range(70):pg.clock.fast_forward(40)
  for s in J['s']:
   if not s['u']:continue
   E("fx.length=0;PTC.n=0;texts=[];projs=[];P.x=900;P.y=M.ground;P.vx=P.vy=0;P.ground=true;P.dir=1;P.inv=0;P.god=9;P.cd={};P.mp=P.mmp;P.actT=0;keys.right=%d;document.querySelectorAll('#toast').forEach(e=>e.style.display='none');mobs.forEach((m,i)=>{m.x0=0;m.x1=M.w;m.x=[1010,1090,1180,1270,790,1130][i];m.y=M.ground;m.hp=m.mhp=1e15;m.dead=m.dying=0;m.frz=99;m.tel=null});0"%(1 if s['t']=='mv' else 0))
   box=(60,90,1220,640);sh=lambda:Image.open(io.BytesIO(pg.screenshot())).convert('RGB').crop(box).resize((780,370),Image.LANCZOS)
   base=sh();FR=[];E("useSkill('%s');keys.right=0;0"%s['k']);best=(-1,None)
   for i in range(30):
    for _ in range(4):pg.clock.fast_forward(20)
    im=sh();d=ImageChops.difference(im,base).convert('L').resize((195,92));px=list(d.getdata());ar=sum(1 for v in px if v>28)/len(px);br=ImageStat.Stat(im.convert('L')).mean[0];bb=ImageStat.Stat(base.convert('L')).mean[0];sc=ar-(9 if br<bb*.86 else 0)-max(0,br-190)/40
    FR.append(im.resize((195,92)))
    if sc>best[0]:best=(sc,im)
   best[1].save(W+'/%s.jpg'%s['k'],quality=90);sheet[s['k']]=1;print(s['k'],round(best[0],2),flush=True)
   o=Image.new('RGB',(195*12,92*4))
   for i,f in enumerate(FR):o.paste(f,(i%12*195,i//12*92))
   o.save('/tmp/u_%s.png'%s['k'])
   for _ in range(60):pg.clock.fast_forward(50)
 print(pg.errs)
