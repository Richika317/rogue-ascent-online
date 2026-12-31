import sys,json;sys.path.insert(0,'/tmp');sys.path.insert(0,'/home/claude/audit')
from spd import *
G=json.load(open('/tmp/gx.json.g'));J=open('/tmp/all.txt').read().strip().split(',')
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E)
 for lv in(60,130,300,495,995):
  R=[]
  for j in J:
   if str(lv)+j not in G:continue
   q=E("(()=>{const lin=lineage('%s');let q=lin[1];for(const j of lin)if(JOBS[j].tier&&JOBS[j].req<=%d)q=j;return q})()"%(j,lv));E("__prep('%s',%d,'dawnhill')"%(q,lv));pg.evaluate("g=>{window.__g=g}",G[str(lv)+j])
   R.append([j]+json.loads(E("(()=>{P.eq=window.__g;derive();const lv=%d,n=(f)=>Object.values(MOBS).filter(f).sort((a,b)=>Math.abs(a.lv-lv)-Math.abs(b.lv-lv))[0],f=1-Math.min(.45,(P.pas?.dr||0)+trDr()),f2=1-Math.min(.6,(P.pas?.dr||0)+trDr());return JSON.stringify([Math.round(mobPct(n(m=>!m.boss&&m.exp>1))*f*100),Math.round(bossPct(n(m=>m.room))*f*100),Math.round((P.eva||0)*100),Math.round((P.pas?.mg||0)*100)])})()"%lv)))
  a=[r[1] for r in R];b=[r[2] for r in R];print(lv,'雑魚 平均%d%% 最大%d 最小%d | ボス 平均%d 最大%d 最小%d'%(sum(a)/len(a),max(a),min(a),sum(b)/len(b),max(b),min(b)));print('   ',' '.join(f'{r[0]}{r[1]}/{r[2]}(避{r[3]}・MP{r[4]})' for r in sorted(R,key=lambda r:-r[1])))
