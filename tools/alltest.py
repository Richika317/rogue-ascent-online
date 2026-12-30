# 全職業・全部の技を出して、エラーと こわれた数字(NaN)を さがす： alltest.py 番号 台数
import sys
from spd import *
I,N=int(sys.argv[1]),int(sys.argv[2]);ED=len(sys.argv)>3  # 3つ目に何か入れると、地図の左はし・右はし・こまかい位置で
with sync_playwright() as pw:
 b,pg=start(pw,560,330);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 pg.evaluate("""()=>{window.__bad=0;const p=CanvasRenderingContext2D.prototype;for(const k of['moveTo','lineTo','translate','rotate','scale','ellipse','arc','bezierCurveTo','quadraticCurveTo','drawImage','fillRect']){const f=p[k];p[k]=function(...a){for(const v of a)if(typeof v==='number'&&!Number.isFinite(v)){window.__bad++;window.__bk=k+' '+(new Error().stack||'').split('\\n').slice(2,5).join('|').replace(/https?:[^)]*:(\\d+):(\\d+)/g,'$1');break}return f.apply(this,a)}}}""")
 E("PET.on=null;PET.s.active=null;toast=()=>{};sfx=()=>{};enterMap('field1',1500);0");pg.wait_for_timeout(900);pg.evaluate(CLK)
 J=json.loads(E("JSON.stringify(Object.keys(JOBS).map(j=>[j,JOBS[j].name,JOBS[j].skills]))"));n=0;er=[]
 import os
 if os.environ.get('JOBS'):J=[x for x in J if x[0] in os.environ['JOBS'].split(',')]
 import time;t0=time.time()
 for j,nm,S in J[I::N]:
  print('.',j,len(S),round(time.time()-t0),len(er),(er[-1] if er else ''),flush=True)
  try:E("P.job='%s';P.lv=1000;P.sk={bash:1,airstep:1};for(const x of lineage(P.job))for(const q of JOBS[x].skills)P.sk[q]=SK[q].max;if(P.job!=='beginner')P.eq=trialSave(P.job).eq;derive();P.god=99;0"%j)
  except Exception as e:er.append((j,nm,'準備',str(e)[:200]));continue
  for k in S:
   for d,mb in((1,1),(-1,1),(1,0)):
    n+=1;px=('41.37' if d<0 else '(M.w-41.63)' if mb else '37.7') if ED else '1420';mx=('Math.max(3.3,Math.min(M.w-3.3,P.x+P.dir*(20.7+i*9.3)))' if ED else 'P.x+P.dir*(70+i*80)')+('' if mb else '+60000')
    try:
     big=E("__bad=0;fx=[];projs=[];SUMS=[];P.cd={};P.actT=0;P.mp=P.mmp=1e6;P.hp=P.mhp;P.x=%s;P.y=M.ground;P.dir=%d;P.ground=true;P.vx=P.vy=0;P.knock=0;P.flyT=0;P.rope=P.pull=null;mobs=mobs.slice(0,5);mobs.forEach((m,i)=>{m.d={...m.d,hp:1e18};m.hp=1e18;m.dead=m.dying=0;m.x=%s;m.y=M.ground;m.cast=9});useSkill('%s');SK['%s'].name[0]==='奥'?SK['%s'].uk?2:1:0"%(px,d,mx,k,k,k))
     for i in range([7,16,34][big] if d>0 and mb else 4):E("__tick(150);0")
     q=E("__bad?__bad+' '+__bk:''")or E("window.__fxe&&__fxe.length?'FX '+__fxe.splice(0).join('|').slice(0,600):''")
     if q:er.append((j,nm,k,d,mb,'NaN',q[:260]))
     if d>0 and mb:
      E("fx=[];skFx('%s',P.x+200,P.y,1,SK['%s'],1);0"%(k,k))
      for i in range(3):E("__tick(220);0")
    except Exception as e:er.append((j,nm,k,d,mb,str(e)[:400].replace('\n',' ')))
 print('ためした数',n,'エラー',len(er),pg.errs[:3])
 seen=set()
 for x in er:
  s=str(x[2:3])+str(x[-1])[:120]
  if s in seen:continue
  seen.add(s);print(x)
