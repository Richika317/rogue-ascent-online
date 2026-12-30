# セーブして開きなおしても、職業・技・装備が変わらないか（全職業）： reload.py
import sys,json;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 print(E("""(()=>{persist();const base=JSON.stringify(save);const o=[];for(const j of Object.keys(JOBS)){const s=JSON.parse(base);s.job=j;s.lv=Math.max(JOBS[j].req||1,1);for(const l of lineage(j))for(const k of JOBS[l].skills)s.sk[k]=1;s.keys={'KeyA':'sk:'+JOBS[j].skills[0]};o.push(s)}window.__all=o;return o.length})()"""))
 N=E("window.__all.length");bad=[]
 pg.goto('http://localhost:8765/version.json')
 pg.evaluate("1")
 pg.goto('http://localhost:8765/dbg.html');pg.wait_for_timeout(800)
 src=E("""(()=>{const o=[];const base=JSON.parse(localStorage.getItem('ra_chars')).list[0];for(const j of Object.keys(JOBS)){const s=JSON.parse(JSON.stringify(base));s.job=j;s.lv=Math.max(JOBS[j].req||1,1);for(const l of lineage(j))for(const k of JOBS[l].skills)s.sk[k]=1;s.keys={KeyA:'sk:'+JOBS[j].skills[0]};o.push(s)}return JSON.stringify(o)})()""")
 L=json.loads(src)
 for i in range(0,len(L),20):
  part=L[i:i+20]
  pg.evaluate("s=>{window.onbeforeunload=null;localStorage.setItem('ra_chars',s)}",json.dumps({'list':part,'cur':0}))
  pg.goto('http://localhost:8765/version.json');pg.evaluate("s=>localStorage.setItem('ra_chars',s)",json.dumps({'list':part,'cur':0}))
  pg.goto('http://localhost:8765/dbg.html');pg.wait_for_timeout(700)
  r=json.loads(E("JSON.stringify(CH.list.map(c=>[c.job,c.lv,Object.keys(c.sk).length,c.keys]))"))
  for a,c in zip(part,r):
   d=[]
   if a['job']!=c[0]:d.append('職業 '+a['job']+'→'+c[0])
   if a['lv']!=c[1]:d.append('Lv')
   if len(a['sk'])>c[2]:d.append('技が消えた %d→%d'%(len(a['sk']),c[2]))
   if a['keys'].get('KeyA')!=c[3].get('KeyA'):d.append('キー %s'%c[3].get('KeyA'))
   if d:bad.append((a['job'],d))
 print(len(L),'職業  わるい所',len(bad));[print(x) for x in bad];print(pg.errs)
