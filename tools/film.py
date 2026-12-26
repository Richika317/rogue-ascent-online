import sys,json,os,subprocess;sys.path.insert(0,'/tmp')
from base import *
MODE=sys.argv[1];A,B=int(sys.argv[2]),int(sys.argv[3]);O='/home/claude/audit/film';os.makedirs(O,exist_ok=True);FPS=30;DUR=6.0
SETUP=r"""(()=>{const E=Object.keys(JOBS).filter(j=>JOBS[j].tier===9);const R=Object.entries(BROOMS).map(([r,b])=>[r,b.boss||b]).filter(a=>MOBS[a[1]]).sort((a,b)=>MOBS[b[1]].lv-MOBS[a[1]].lv);return JSON.stringify([E.map(j=>[j,JOBS[j].name,...['b','h','u'].map(q=>[j+q,SK[j+q].name])]),R.map(r=>[...r,MOBS[r[1]].name,BSET[r[1]]])])})()"""
CSS="#chat,#online,#map,#slog,#toast,#pthud,#updbar{display:none!important}#cap9{position:fixed;left:0;right:0;top:74px;z-index:99999;text-align:left;padding-left:28px;font:900 34px 'M PLUS Rounded 1c',sans-serif;color:#fff;-webkit-text-stroke:7px #14202e;paint-order:stroke fill;pointer-events:none}#cap9 small{display:block;font-size:23px;color:#ffe08a;margin-top:4px}"
with sync_playwright() as pw:
 b,pg=start(pw,1280,720);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c);J,R=json.loads(E(SETUP))
 if A==0:print(len(J),[(r[0],r[2]) for r in R],flush=True)
 pg.add_style_tag(content=CSS);pg.evaluate("document.body.insertAdjacentHTML('beforeend','<div id=cap9></div>')")
 pg.clock.install();pg.clock.pause_at(pg.evaluate('Date.now()')+300);ff=lambda n:[pg.clock.fast_forward(33) for _ in range(n)]
 E("PET.s.active=null;PET.on=null;0")
 E("window.__LK=LKS;0".replace('LKS',json.dumps([dict(hair=h,hs=a,fc=f) for h,a,f in [('#ff9ac8',1,0),('#8a6ae0',2,1),('#e8a04a',3,2),('#e8e8f4',4,4),('#e8c86a',0,3),('#c83a4a',5,0),('#2a2a3a',0,4),('#5a7ae0',7,3),('#3a4a9a',2,1),('#fff0c0',6,0),('#6a9a4a',4,2),('#7ad0a0',1,1),('#3a2a4a',3,4),('#d85a3a',5,2),('#c8d8ff',6,0)]])))
 for n in range(A,B):
  j,nm,b9,h9,u9=J[n];rm,bt,bn,S=R[n%10]
  E("(()=>{const j='%s';P.job=j;P.lv=899;P.sk={bash:1,airstep:1};for(const c of lineage(j))for(const k of JOBS[c].skills)P.sk[k]=SK[k].max;P.bhp=60000;P.bmp=900000;P.eq={};{const R0=Math.random;let sd=4711+%d*97;Math.random=()=>(sd=(sd*16807)%%2147483647)/2147483647;const cl=lineage(j).find(x=>JOBS[x].tier===2);const mg=useMag(j),un=mg?'atk':'mag',mn=mg?'mag':'atk';for(const s in SLOTS){const it=makeCls(makeItem(890,{slot:s,lv:890,rar:3}),cl);if(it[un]&&s!=='wpn'){it[mn]=Math.max(it[mn]||0,it[un]);delete it[un]}it.enh=10;it.lim=10;if(s==='ring'||s==='neck'){for(let q=1;q<=(s==='ring'?4:2);q++){const w=makeItem(890,{slot:s,lv:890,rar:3});if(w[un]){w[mn]=Math.max(w[mn]||0,w[un]);delete w[un]}w.enh=10;w.lim=10;P.eq[s+q]=w}}else P.eq[s]=it}Math.random=R0}derive();P.name='りちか';P.look.col=SK7[j+'b'].c;Object.assign(P.look,window.__LK[%d]||{});P.hp=P.mhp;P.mp=P.mmp;SUMS=[];DOMES=[];for(const k in PB)delete PB[k];enterBoss(0,'%s')})();0"%(j,n,n,rm))
  ff(130)
  pg.evaluate("([a,b])=>{cap9.innerHTML='';cap9.append(a);const s=document.createElement('small');s.textContent=b;cap9.append(s)}",[nm,'VS '+bn])
  E("window.__m=mobs.find(m=>m.type==='%s');__m.y=M.ground;__m.x=Math.min(__m.x1,Math.max(__m.x0,900));P.x=__m.x-250;P.y=M.ground;P.dir=1;P.ground=true;__m.bT=99;0"%bt)
  ff(12)
  if n==A and MODE!='film':pass
  pbs=json.loads(E("JSON.stringify(lineage(P.job).flatMap(j=>JOBS[j].skills).filter(k=>SK[k].t==='summon').slice(-1))"))
  ev=sorted([(4,pbs[0] if pbs else None),(10,b9[0]),(22,b9[0]),(34,b9[0]),(48,h9[0]),(64,b9[0]),(76,b9[0]),(92,u9[0])],key=lambda x:x[0]);at={8:S[0],100:S[-1] if len(S)<2 else S[1]}
  names={b9[0]:b9[1],h9[0]:h9[1],u9[0]:u9[1]};N=int(DUR*FPS);want={18,40,82,118} if MODE!='film' else None
  if MODE=='film':
   tmp=f'{O}/_{n:02d}.mp4';p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf',f'fade=t=in:d=0.2,fade=t=out:st={DUR-.2}:d=0.2,scale=out_range=tv,format=yuv420p','-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p',tmp],stdin=subprocess.PIPE)
  for f in range(N):
   for t,k in ev:
    if t==f and k:
     E("P.cd={};P.actT=0;P.mp=P.mmp;P.dir=__m.x>P.x?1:-1;useSkill('%s');0"%k)
     if k in names:pg.evaluate("t=>{cap9.querySelector('small').textContent=t}",names[k])
   if f in at:E("__m.cast=runAtk(__m,'%s',P.uid,P.x,P.y,%d,0,1);__m.bT=99;0"%(at[f],777+n))
   E("P.god=1;P.hp=P.mhp;P.knock=0;if(__m.dead||__m.dying||__m.hp<__m.d.hp*.2){__m.dead=__m.dying=0;__m.hp=__m.d.hp*.2};0")
   pg.clock.fast_forward(33)
   if MODE=='film':p.stdin.write(pg.screenshot(type='jpeg',quality=92))
   elif f in want:pg.screenshot(path=f'{O}/t{n:02d}_{f:03d}.jpg',type='jpeg',quality=80)
  if MODE=='film':
   p.stdin.close()
   if p.wait()==0:os.rename(tmp,f'{O}/s{n:02d}.mp4')
  print(n,nm,bn,pg.errs[:2],flush=True)
