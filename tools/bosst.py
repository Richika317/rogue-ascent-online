import sys,json;sys.path.insert(0,'/tmp')
from spd import *
G=json.load(open('/tmp/gx.json.g'))
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E);E("OPT.fxMe=0;OPT.dmg=0;0");pg.set_viewport_size({'width':420,'height':300});pg.evaluate(CLK);pg.wait_for_timeout(300)
  R={}
  for lv in map(int,sys.argv[1].split(',')):
   J=sorted({k[len(str(lv)):] for k in G if k.startswith(str(lv)) and (len(sys.argv)<3 or k[len(str(lv)):] in sys.argv[2].split(','))})
   for j in J:
    q=E("(()=>{const lin=lineage('%s');let q=lin[1];for(const j of lin)if(JOBS[j].tier&&JOBS[j].req<=%d)q=j;return q})()"%(j,lv))
    E("__prep('%s',%d,'dawnhill')"%(q,lv));pg.evaluate("g=>{window.__g=g}",G[str(lv)+j])
    d=E("""(()=>{P.eq=__g;derive();P.tfU=performance.now()+1e7;for(const k of lineage(P.job).flatMap(j=>JOBS[j].skills))if(SK[k].t==='pbuff'&&P.sk[k]>0)PB[SK[k].buf]={v:bufVal(k,P.sk[k])[0],until:1e15};P.mac=macClean([macPick('b')]);const m=mobs.find(m=>!m.d.boss);for(const q of mobs)if(q!==m){q.dead=1;q.resp=1e9}m.d={...m.d,boss:1,atk:0,lv:%d,spd:0};m.hp=m.mhp=1e18;m.dead=m.dying=0;const go=n=>{for(let i=0;i<n;i++){fx=[];texts=[];P.god=9;P.hp=P.mhp;P.mp=P.mmp;P.x=m.x-90;P.y=m.y;P.vy=0;P.ground=true;P.dir=1;P.rope=P.pull=null;keys.left=keys.right=keys.up=keys.down=0;keys['mc:0']=1;if(!mcR)macGo(0);m.stun=0;m.hp=Math.min(m.hp,1e18);__tick(33)}};go(150);const h=m.hp;const h0=1e18;m.hp=1e18;let s=0;for(let k=0;k<30;k++){m.hp=1e15;go(30);s+=1e15-m.hp}return s/29.7})()"""%lv)
    R.setdefault(lv,{})[j]=d
   a=sum(R[lv].values())/len(R[lv]);print(lv,{k:round(v/a,2) for k,v in sorted(R[lv].items(),key=lambda x:-x[1])},pg.errs[:1],flush=True)
