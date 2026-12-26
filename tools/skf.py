import sys,json,os,subprocess;sys.path.insert(0,'/tmp')
from base import *
MODE,end=sys.argv[1],sys.argv[2];O='/home/claude/audit/skf';os.makedirs(O,exist_ok=True);FPS=30
LK={'ryu9':dict(hair='#5a7ae0',hs=7,fc=3),'ank9':dict(hair='#2a2a3a',hs=2,fc=4),'hei9':dict(hair='#e8a04a',hs=3,fc=2)}[end]
MP={2:'field1',3:'lakeside',4:'highland',5:'skygarden',6:'moonshore',7:'bloodrose',8:'cloudgarden',9:'stardesert'}
CSS="body *:not(canvas):not(:has(canvas)):not(#cap9):not(#cap9 *){visibility:hidden!important}canvas{visibility:visible}#map,#map *{visibility:hidden!important}#cap9{position:fixed;left:30px;top:22px;z-index:99999;font:900 40px 'M PLUS Rounded 1c','Noto Sans CJK JP',sans-serif;color:#fff;-webkit-text-stroke:8px #14202e;paint-order:stroke fill;pointer-events:none}#cap9 small{display:block;font-size:24px;color:#ffe08a;margin-bottom:2px}#cap9 i{font-style:normal;font-size:24px;color:#9fe8ff;margin-left:16px}"
with sync_playwright() as pw:
 b,pg=start(pw,1280,720);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 if MODE=='snd':
  r=pg.evaluate("c=>__e(c)","(async()=>{const o={};for(const k of Object.keys(SEP.D)){try{const b=await SEP.render(k);const x=b.getChannelData(0),i=new Int16Array(x.length);let s='';for(let n=0;n<x.length;n++)i[n]=Math.max(-1,Math.min(1,x[n]))*32767;const u=new Uint8Array(i.buffer);for(let n=0;n<u.length;n+=8000)s+=String.fromCharCode(...u.subarray(n,n+8000));o[k]=[b.sampleRate,btoa(s)]}catch(e){}}return o})()")
  json.dump(r,open(O+'/snd.json','w'));print(len(r));sys.exit()
 L=json.loads(E("JSON.stringify(lineage('%s').filter(j=>JOBS[j].tier>1).map(j=>({j,n:JOBS[j].name,t:JOBS[j].tier,s:JOBS[j].skills.filter(k=>SK[k].t!=='pas').map(k=>({k,n:SK[k].name,t:SK[k].t,u:!!SK[k].ult,bs:!!SK[k].bs,m:SK[k].m||0,c:SK[k].n||1}))})))"%end))
 pg.add_style_tag(content=CSS);pg.evaluate("document.body.insertAdjacentHTML('beforeend','<div id=cap9></div>')")
 pg.clock.install();pg.clock.pause_at(pg.evaluate('Date.now()')+300);ff=lambda n:[pg.clock.fast_forward(33) for _ in range(n)]
 E("PET.s.active=null;PET.on=null;window.__L=[];window.__f=-1;{const l={};sfx=(k,v=1,r=1)=>{if(__f<0)return;const n=performance.now();if(n-(l[k]||0)<45)return;l[k]=n;__L.push([__f,k,v,r])}}0")
 G=0;LOG=[]
 for J in L:
  E("window.__f=-1;(()=>{P.job='%s';P.lv=Math.min(899,JOBS[P.job].req+20);P.sk={bash:1,airstep:1};for(const c of lineage(P.job))for(const k of JOBS[c].skills)P.sk[k]=SK[k].max;P.eq=trialSave(P.job).eq;P.bhp=5e5;P.bmp=5e5;P.name='りちか';Object.assign(P.look,%s);derive();P.hp=P.mhp;P.mp=P.mmp;enterMap('%s',1500);{const s=mobs.filter(m=>!m.d.boss),t=s.filter(m=>m.d.h<120);mobs=(t.length>5?t:s).slice(0,7)}OPT.dmg=0})();0"%(J['j'],json.dumps(LK),MP[J['t']]))
  ff(100)
  sc=[]
  for s in J['s']:sc.append((s,105 if s['u'] else 45 if not s['m'] else 60))
  N=sum(x[1] for x in sc);tmp=f"{O}/_{J['j']}.mp4"
  if MODE=='film':p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf',f'fade=t=in:d=0.2,fade=t=out:st={N/30-.2}:d=0.2,scale=out_range=tv,format=yuv420p','-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p',tmp],stdin=subprocess.PIPE)
  for s,n in sc:
   mv=s['t']=='mv';kd='奥義' if s['u'] else 'ボス用' if s['bs'] else '移動' if mv else '強化' if not s['m'] else '範囲' if s['c']>1 else '1体'
   pg.evaluate("([a,b,c])=>{cap9.innerHTML='<small></small><span></span><i></i>';cap9.children[0].textContent=a;cap9.children[1].textContent=b;cap9.children[2].textContent=c}",[f"{J['t']}次　{J['n']}",s['n'].replace('奥義・',''),kd])
   E("window.__f=-1;keys.right=0;P.rope=null;P.x=%d;P.y=M.ground;P.vx=P.vy=0;P.ground=true;P.knock=0;P.flyT=0;P.wfOn=0;fx.length=0;texts=[];projs=[];P.dir=1;mobs.forEach((m,i)=>{m.x0=0;m.x1=M.w;m.x=P.x+[130,205,280,355,-120,430,%d][i];m.y=M.ground;m.d={...m.d,hp:1e15};m.hp=1e15;m.dead=m.dying=0;m.kb=0;m.tel=null});0"%(1300 if mv else 1500,560))
   ff(8);E("projs=[];texts=[];0")
   at={8} if s['u'] or not s['m'] else ({6,17,28,39} if mv else {6,32})
   for f in range(n):
    if f in at:E("P.cd={};P.actT=0;P.mp=P.mmp;%suseSkill('%s');0"%("keys.right=1;" if mv else "",s['k']))
    if mv and f==46:E("keys.right=0;0")
    E("P.god=9;P.hp=P.mhp;P.mp=P.mmp;window.__f=%d;mobs.forEach(m=>{m.frz=9;m.hp=1e15;m.dead=m.dying=0});0"%(G+f));pg.clock.fast_forward(33)
    if MODE=='film':p.stdin.write(pg.screenshot(type='jpeg',quality=92))
    elif s['k'][3:] in('2a','3b','4e','5a','6b','7c','8b','9c','4d') and f==(46 if s['u'] else 16):pg.screenshot(path=f"{O}/t_{s['k']}.jpg",type='jpeg',quality=80)
   G+=n
  if MODE=='film':
   p.stdin.close()
   if p.wait()==0:os.rename(tmp,f"{O}/{J['j']}.mp4")
  print(J['j'],G,pg.errs[:2],flush=True)
 json.dump([G,E("__L")],open(f'{O}/{end}.json','w'))
