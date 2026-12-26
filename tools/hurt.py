import sys,json;sys.path.insert(0,'/tmp')
from spd import *
G=json.load(open('/tmp/g1.json.g'));G.update(json.load(open('/tmp/g2.json.g')))
LV=[15,30,45,60,80,100,130,160,200,250,300,350,400,450,500,600,700,800,900,995];out=[]
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E)
  J=E("Object.keys(JOBS).filter(j=>JOBS[j].tier===10)")
  for lv in LV:
   for j in J:
    q=E("(()=>{const lin=lineage('%s');let q=lin[1];for(const j of lin)if(JOBS[j].tier&&JOBS[j].req<=%d)q=j;return q})()"%(j,lv))
    pg.evaluate("g=>{window.__g=g}",G[str(lv)+j])
    out.append([lv,j]+json.loads(E(r"""(()=>{__su('%s',%d,{e:10,l:3,cls:1},3);const b=[P.def,P.mhp];P.eq=__g;derive();
     for(const k in PB)delete PB[k];for(const k of lineage(P.job).flatMap(j=>JOBS[j].skills))if(SK[k].t==='pbuff'&&P.sk[k]>0)PB[SK[k].buf]={v:bufVal(k,P.sk[k])[0],until:1e15};derive();
     const m=Object.values(MOBS).filter(d=>!d.boss&&d.exp>0).sort((a,b)=>Math.abs(a.lv-%d)-Math.abs(b.lv-%d))[0],a=m.atk0||m.atk;
     const f=(D,H)=>a*a/(a+D*1.1)*.85/H;const dr=1-Math.min(.45,(P.pas?.dr||0)+pbv('dr'));
     const mp=mobPct(m);const rd=P.def,rh=P.mhp;P.def=b[0];P.mhp=b[1];const mb=mobPct(m);P.def=rd;P.mhp=rh;return JSON.stringify([f(P.def,P.mhp),f(b[0],b[1]),dr,mobPct(m),P.pas?.mg||0,P.eva,m.lv,mb])})()"""%(q,lv,lv,lv))))
json.dump(out,open('/tmp/hurt.json','w'))
