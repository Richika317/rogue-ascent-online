import sys,json;sys.path.insert(0,'/tmp')
from spd import *
G=json.load(open('/tmp/g1.json.g'));G.update(json.load(open('/tmp/g2.json.g')))
lv,j,mp=int(sys.argv[1]),sys.argv[2],sys.argv[3];N=int(sys.argv[4]);out=sys.argv[5]
import os,subprocess;os.makedirs(out,exist_ok=True)
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);pg.set_viewport_size({'width':1280,'height':720});pg.wait_for_timeout(500);pg.evaluate(CLK);pg.wait_for_timeout(300)
  if mp=='auto':
    mp=E("(()=>{const f=m=>{const L=(MAPS[m].spawns||[]).map(s=>MOBS[s[0]]).filter(d=>d&&!d.boss&&d.exp>0);return L.length?Math.abs(L.reduce((a,d)=>a+d.lv,0)/L.length+4-%d):1e9};return Object.keys(MAPS).sort((a,b)=>f(a)-f(b))[0]})()"%lv);print(mp,E("MAPS['%s'].name+' '+MAPS['%s'].spawns.map(s=>MOBS[s[0]].name+MOBS[s[0]].lv)"%(mp,mp)))
  if N==0:print(E("JSON.stringify(Object.keys(WIN))"))
  q=E("(()=>{const lin=lineage('%s');let q=lin[1];for(const j of lin)if(JOBS[j].tier&&JOBS[j].req<=%d)q=j;return q})()"%(j,lv))
  E("__prep('%s',%d,'%s')"%(q,lv,mp));pg.evaluate("g=>{window.__g=g}",G[str(lv)+j]);E("P.eq=__g;derive();P.hp=P.mhp;for(const x of document.querySelectorAll('.win'))x.style.display='none';window.__h=P.mhp;window.__low=0;window.__hit=[];0")
  print(E("JSON.stringify([JOBS[P.job].name,P.lv,Math.round(P.atk),Math.round(P.mag),P.mhp,Math.round(P.def),Object.entries(P.eq).map(([k,i])=>[k,i.name,i.lv,RAR[i.r].n,i.enh,i.lim,i.opt.length])])"))
  S="(()=>{const h=window.__h;__step();P.god=0;P.hp=h;__tick(33);if(P.hp<h-1)__hit.push(Math.round((h-P.hp)/P.mhp*100));if(P.hp<P.mhp*.36){P.hp=P.mhp;__low++}window.__h=P.hp})()"
  for i in range(60):E(S)
  k0=E("__hit=[];__low=0;__k")
  ff=None
  if N:ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p',out+'/hunt.tmp.mp4'],stdin=subprocess.PIPE)
  for i in range(N or 3):
    E(S);im=pg.screenshot(type='jpeg',quality=90)
    if ff:ff.stdin.write(im)
    if i%60==2:open(f'{out}/f{i}.jpg','wb').write(im)
  if ff:
    ff.stdin.close();ff.wait();os.replace(out+'/hunt.tmp.mp4',out+'/hunt.mp4')
  print('kills',E("__k")-k0,'hits%',E("JSON.stringify(__hit)"),'回復',E("__low"),pg.errs[:2])

  E("keys['mc:0']=0;keys.left=keys.right=0;P.god=9;SUMS=[];fx=[];texts=[];coins=[];drops=[];for(const m of mobs){m.dead=1;m.resp=999}P.hp=P.mhp;for(let i=0;i<20;i++){fx=[];texts=[];coins=[];drops=[];__tick(33)}openWin('eqw');openWin('stat');refreshWins();__tick(33)")
  pg.wait_for_timeout(500);print(E("JSON.stringify(['eqw','stat'].map(k=>{const r=(WIN[k].el||WIN[k].body.parentElement).getBoundingClientRect();return[r.x,r.y,r.width,r.height]}))"),E("WIN.eqw.body.querySelector('[data-tip]')&&[...WIN.eqw.body.querySelectorAll('[data-tip]')].slice(0,30).map(x=>x.dataset.tip).join()"))
  pg.screenshot(path=out+'/gear.png')
  for sl in ('wpn','body','ring1'):
    try:
      pg.locator(f'[data-tip="eq:{sl}"]').first.hover(timeout=1500);E("__tick(33)");pg.wait_for_timeout(200);pg.screenshot(path=out+f'/tip_{sl}.png')
    except Exception as e:print('tip',sl,str(e)[:100])
