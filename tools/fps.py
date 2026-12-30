# 10次の全職業：待ち時間を守って技を順番に出した時の1コマの重さ(ms)
import sys,json,time;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw,1280,720);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 L=sys.argv[1:] or json.loads(E("JSON.stringify(Object.keys(JOBS).filter(j=>JOBS[j].tier===10))"));R=[]
 E("window.__ft=[];{let l=performance.now();const f=()=>{const n=performance.now();__ft.push(n-l);l=n;requestAnimationFrame(f)};f()}0")
 for j in L:
  E("P.job='%s';P.lv=1000;derive();0"%j);pg.wait_for_timeout(32000 if j.startswith("mec") else 0)
  E("(()=>{P.job='%s';P.lv=1000;P.bmp=1e5;P.bhp=1e5;P.sk={bash:1,airstep:1};for(const x of lineage(P.job))for(const q of JOBS[x].skills)P.sk[q]=SK[q].max;derive();P.cd={};fx=[];SUMS=[];enterMap('field2',900);mobs.forEach(m=>{m.d={...m.d,hp:1e18};m.hp=1e18});clearInterval(window.__iv);const ks=lineage(P.job).flatMap(j=>JOBS[j].skills).filter(k=>SK[k].t!=='pas'&&!SK[k].mv&&SK[k].t!=='tele'&&SK[k].t!=='pbuff').slice(-10).reverse();window.__iv=setInterval(()=>{P.god=99;P.hp=P.mhp;P.mp=P.mmp;P.rope=null;for(const k of ks)if(!(P.cd[k]>0)){useSkill(k);if(P.actT>0)break}},60)})()"%j)
  pg.wait_for_timeout(1500);E("__ft=[];0");pg.wait_for_timeout(9000)
  r=json.loads(E("(()=>{const a=__ft.slice().sort((x,y)=>x-y);return JSON.stringify([a.reduce((x,y)=>x+y,0)/a.length,a[a.length*.95|0]])})()"));R.append((round(r[0]),round(r[1]),j,E("JOBS[P.job].name")));
 for x in sorted(R,reverse=True):print(x)
 print(pg.errs[:3])
