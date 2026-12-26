import sys,json;sys.path.insert(0,'/tmp')
from spd import *
G=json.load(open('/tmp/gx.json.g'))
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);E("OPT.fxMe=0;OPT.dmg=0;0");pg.evaluate(CLK)
  for q,lv in(('hou2',60),('hou5',495),('hou10',995)):
    E("__prep('%s',%d,'dawnhill')"%(q,lv));pg.evaluate("g=>{window.__g=g}",G['%dhou10'%lv]);E("derive();0")
    print(q,E("""(()=>{const m=mobs.find(m=>!m.d.boss);for(const q of mobs)if(q!==m){q.dead=1;q.resp=1e9}m.d={...m.d,boss:1,atk:0,spd:0};m.hp=m.mhp=1e18;m.dead=m.dying=0;P.x=m.x-90;P.y=m.y;for(const k in keys)keys[k]=0;let n=0,s=0;const U=damage;damage=(a,k,x,i)=>{if(k===HOSK){n++;s+=x}U(a,k,x,i)};for(let i=0;i<450;i++){fx=[];texts=[];P.god=9;P.hp=P.mhp;m.hp=1e18;__tick(33)}damage=U;return JSON.stringify(['1秒の発数',+(n/14.85).toFixed(1),'1発の倍率',+(s/n).toFixed(4),'合計/秒',+(s/14.85).toFixed(3)])})()"""))
  print(pg.errs)
