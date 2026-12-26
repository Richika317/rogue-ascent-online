import os,subprocess
from spd import *
I=int(sys.argv[1]);O='/home/claude/audit/allfx';os.makedirs(O,exist_ok=True)
CSS="body *:not(canvas):not(:has(canvas)):not(#cap9):not(#cap9 *){visibility:hidden!important}canvas{visibility:visible}#map,#map *{visibility:hidden!important}#cap9{position:fixed;left:26px;top:16px;z-index:99999;font:900 36px 'Noto Sans CJK JP',sans-serif;color:#fff;-webkit-text-stroke:7px #14202e;paint-order:stroke fill;pointer-events:none}#cap9 small{display:block;font-size:26px;color:#ffe08a;margin-top:2px}"
with sync_playwright() as pw:
 b,pg=start(pw,1280,720);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 E("PET.on=null;PET.s.active=null;OPT.dmg=0;popText=()=>{};toast=()=>{};window.__L=[];window.__f=0;{const l={};sfx=(k,v=1,r=1)=>{const n=performance.now();if(n-(l[k]||0)<45)return;l[k]=n;__L.push([__f,k,v,r])}}0")
 pg.add_style_tag(content=CSS);pg.evaluate("document.body.insertAdjacentHTML('beforeend','<div id=cap9><span></span><small></small></div>')");pg.wait_for_timeout(300)
 E("enterMap('field1',1500);0");pg.wait_for_timeout(1200);pg.evaluate(CLK)
 J=json.loads(E("JSON.stringify(Object.keys(JOBS).filter(j=>JOBS[j].tier===10).map(j=>[j,JOBS[j].name,lineage(j).flatMap(x=>{const t=JOBS[x].tier,L=JOBS[x].skills.filter(k=>SK[k].m&&SFXD[k]&&(SK[k].t==='melee'||SK[k].t==='aoe'||SK[k].t==='proj'||SK[k].name[0]==='奥')&&SK[k].t!=='move'&&SK[k].t!=='summon');const u=L.filter(k=>SK[k].name.startsWith('奥義')),n=L.filter(k=>!SK[k].name.startsWith('奥義'));return t===2?n.slice(0,1):t===4||t===6||t===8?[...n.slice(0,1),...u.slice(0,1)]:t===10?[...n.slice(0,2),...u.slice(0,1)]:t===1?[]:[]}).map(k=>[k,SK[k].name,Object.values(JOBS).find(z=>z.skills.includes(k)).tier])]))"))
 for n,(j,nm,S) in list(enumerate(J))[I::2]:
  if os.path.exists(f"{O}/{n:02d}.mp4"):continue
  S=[s for s in S if s[1]!='全力スマイル']
  if j.startswith('kai'):
   S=[['bigsmile','全力スマイル',2]]+S[1:]
  E("window.__f=0;__L=[];P.job='%s';P.lv=1000;P.sk={};for(const x of lineage(P.job))for(const q of JOBS[x].skills)P.sk[q]=SK[q].max;derive();P.god=99;0"%j)
  tmp=f"{O}/_{n:02d}.mp4";p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','scale=out_range=tv,format=yuv420p','-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p',tmp],stdin=subprocess.PIPE);f=0
  for k,sn,t in S:
   E("fx=[];projs=[];SUMS=[];SEQ.length=0;GZ=[];BLM.fl.length=0;P.cd={};P.actT=0;P.mp=P.mmp=1e6;P.hp=P.mhp;P.x=1420;P.y=M.ground;P.dir=1;P.ground=true;P.vx=P.vy=0;P.knock=0;P.flyT=0;P.rope=P.pull=null;shake=0;mobs=mobs.slice(0,5);mobs.forEach((m,i)=>{m.d={...m.d,hp:1e18};m.hp=1e18;m.dead=m.dying=0;m.x=[1530,1610,1690,1770,1350][i];m.y=M.ground;m.frz=0;m.bind=0;m.x0=0;m.x1=M.w});for(let i=0;i<4;i++)__tick(33);0")
   pg.evaluate("([a,b])=>{cap9.children[0].textContent=a;cap9.children[1].textContent=b}",[nm.replace('（','(').split('(')[0],f'{t}次　{sn}'])
   N=66 if sn.startswith('奥義') else 40
   for i in range(N):
    E("window.__f=%d;%s__tick(33);0"%(f,"P.actT=0;useSkill('%s');"%k if i==3 else ''))
    p.stdin.write(pg.screenshot(type='jpeg',quality=92));f+=1
  p.stdin.close();p.wait()==0 and os.rename(tmp,f"{O}/{n:02d}.mp4");json.dump([f,E("__L")],open(f"{O}/{n:02d}.json",'w'));print(n,nm,len(S),f,pg.errs[:1],flush=True)
