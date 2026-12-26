import sys,json;sys.path.insert(0,'/tmp')
from spd import *
G=json.load(open('/tmp/gx.json.g'));0
F=json.load(open('/tmp/F.json'));V={v[0]:v[2] for v in json.load(open('/tmp/v1.json'))+json.load(open('/tmp/v2.json'))}
with sync_playwright() as pw:
  b,pg=start(pw,f='dbg219.html');enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);E("OPT.fxMe=0;OPT.dmg=0;0");pg.set_viewport_size({'width':420,'height':300});pg.evaluate(CLK);pg.wait_for_timeout(300)
  E("window.__O={};for(const k in MOBS)__O[k]=MOBS[k].hp;0")
  for lv in map(int,sys.argv[1].split(',')):
   for x in map(float,sys.argv[2].split(',')):
    row=[]
    for j in sys.argv[3].split(','):
     E("for(const k in MOBS)if(!MOBS[k].boss)MOBS[k].hp=__O[k]*%f;0"%(F[str(lv)]*x if x else 1))
     q=E("(()=>{const lin=lineage('%s');let q=lin[1];for(const j of lin)if(JOBS[j].tier&&JOBS[j].req<=%d)q=j;return q})()"%(j,lv))
     E("__prep('%s',%d,'%s')"%(q,lv,V[lv]));pg.evaluate("g=>{window.__g=g}",G[str(lv)+j]);E("derive();P.tfU=performance.now()+9e9;0")
     S="const H=()=>{for(const m of mobs){if(m.d.boss)continue;if(m.dead||m.dying){if(m._f){__t.push(performance.now()-m._f);m._f=0}}else if(m.hp<(m.mhp||m.d.hp)-1){if(!m._f)m._f=performance.now()-33}else m._f=0;if((m.dead||m.dying)&&!m._z){m._z=1;if(!m._h&&!m._f)0}if(!m.dead&&!m.dying)m._z=0}};"
     # 倒れた数とくらべ、傷ついたまま見えた時間から求める（同じコマで倒れた分は0秒）
     run=lambda n:E(S+"for(let i=0;i<%d;i++){fx=[];texts=[];coins=[];drops=[];__step();__tick(33);H()}0"%n)
     E("window.__t=[];0");run(90);k0=E("window.__t=[];__k");run(300);run(300)
     n=E("__k")-k0;t=json.loads(E("JSON.stringify(__t)"));sl=len([a for a in t if a>510]);row.append((round(n*60/19.8),round(100*(1-sl/max(1,n)))))
    print(lv,'x%.3f'%x,'撃破/分・0.5秒以内%',row,pg.errs[:1],flush=True)
