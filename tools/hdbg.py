import sys,json;sys.path.insert(0,'/tmp')
from spd import *
G=json.load(open('/tmp/gx.json.g'))
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);E("OPT.fxMe=0;OPT.dmg=0;0");pg.evaluate(CLK)
  for lv in(890,995):
    q='hou10' if lv>900 else 'hou9'
    E("__prep('%s',%d,'dawnhill')"%(q,lv));pg.evaluate("g=>{window.__g=g}",G['%dhou10'%lv]);E("derive();P.mac=macClean([macPick('b')]);0")
    print(lv,E("JSON.stringify([P.mac[0],P.gat,HTB.length])")[:900])
    print(E("""(()=>{const m=mobs.find(m=>!m.d.boss);for(const q of mobs)if(q!==m){q.dead=1;q.resp=1e9}m.d={...m.d,boss:1,atk:0,spd:0};m.hp=m.mhp=1e18;m.dead=m.dying=0;const c={},U=damage;damage=(a,s,x,i)=>{const h=a.hp;U(a,s,x,i);const k=s.name||s.id;(c[k]=c[k]||[0,0]);c[k][0]++;c[k][1]+=h-a.hp};for(let i=0;i<600;i++){fx=[];texts=[];P.god=9;P.hp=P.mhp;P.mp=P.mmp;P.x=m.x-90;P.y=m.y;P.vy=0;P.ground=true;P.dir=1;P.rope=P.pull=null;keys['mc:0']=1;if(!mcR)macGo(0);m.stun=0;m.hp=1e18;__tick(33)}damage=U;return JSON.stringify(c)})()"""))
  print(pg.errs)
