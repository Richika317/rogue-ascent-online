# 長く遊んだ時の点検：技を出しつづけて、メモリ・絵の数・重さが増えつづけないか： soak.py 職業 秒
import sys,json,time;sys.path.insert(0,'/tmp')
from base import *
job,sec=sys.argv[1],int(sys.argv[2])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--js-flags=--expose-gc','--enable-precise-memory-info']);pg=b.new_page(viewport={'width':1280,'height':720});pg.errs=[];pg.on('pageerror',lambda e:pg.errs.append(str(e)[:200]))
 pg.goto('http://localhost:8765/dbg.html');pg.wait_for_timeout(1200);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 E("(()=>{P.job='%s';P.lv=1000;P.bmp=1e5;P.bhp=1e5;P.sk={bash:1,airstep:1};for(const x of lineage(P.job))for(const q of JOBS[x].skills)P.sk[q]=SK[q].max;derive();P.god=1e9;enterMap('field2',900)})()"%job)
 ks=json.loads(E("JSON.stringify(lineage(P.job).flatMap(j=>JOBS[j].skills).filter(k=>SK[k].t!=='pas'&&!SK[k].mv&&SK[k].t!=='tele').slice(-14))"))
 t0=time.time();i=0;nx=0
 while time.time()-t0<sec:
  k=ks[i%len(ks)];i+=1
  try:E("(()=>{P.god=1e9;P.hp=P.mhp;P.mp=P.mmp;P.cd={};P.x=Math.max(200,Math.min(M.w-200,P.x+(Math.random()-.5)*300));try{P.cds&&(P.cds={});useSkill('%s')}catch(e){window.__ce=String(e)}})()"%k)
  except Exception as e:print(str(e)[:200]);break
  pg.wait_for_timeout(180)
  if time.time()-t0>nx:
   nx+=sec/6;r=E("""(()=>{gc&&gc();return [Math.round(performance.memory.usedJSHeapSize/1e6),fx.length,projs.length,texts.length,drops.length,mobs.length,document.querySelectorAll('*').length,window.__ce||'']})()""");fps=pg.evaluate("()=>new Promise(r=>{let n=0,t=performance.now();const f=()=>{n++;if(performance.now()-t>1500)r(Math.round(n/1.5));else requestAnimationFrame(f)};f()})");print(job,round(time.time()-t0),'秒 メモリMB,fx,弾,字,落とし物,敵,DOM',r,'fps',fps,flush=True)
 print(pg.errs[:4])
