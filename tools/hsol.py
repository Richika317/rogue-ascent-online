import sys,json;sys.path.insert(0,'/tmp')
from base import *
s=open('/home/claude/audit/hunt.py').read()
k=open('/tmp/kpm.py').read();exec(k[k.index("ms=open"):k.index("LV=[")])
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 E("window.__su=(()=>{let sd=1;const R0=Math.random;"+st+"return setup})();0")

 import statistics as ST
 M=lambda:json.loads(E(r"""(()=>{const o=[];const EN=Object.keys(JOBS).filter(j=>JOBS[j].tier===9);
 for(const lv of[420,450,495,595,695,795,895])for(const e of EN){const lin=lineage(e);let q=lin[1];for(const j of lin)if(JOBS[j].tier&&JOBS[j].req<=lv)q=j;
  __su(q,lv,{e:lv>=100?10:lv>=45?5:0,l:lv>=200?3:0,cls:1},3);for(const k in PB)delete PB[k];const L=lineage(q).flatMap(j=>JOBS[j].skills);for(const k of L)if(SK[k].t==='pbuff'&&P.sk[k]>0)PB[SK[k].buf]={v:bufVal(k,P.sk[k])[0],until:1e15};derive();
  const near=(f)=>Object.keys(MOBS).filter(f).sort((a,b)=>Math.abs(MOBS[a].lv-lv)-Math.abs(MOBS[b].lv-lv))[0];
  const mb=MOBS[near(k=>!MOBS[k].boss&&MOBS[k].exp>1)],fb=MOBS[near(k=>MOBS[k].boss&&!MOBS[k].room&&MOBS[k].lv<=lv+15)]||MOBS.horn,rb=MOBS[near(k=>MOBS[k].room&&MOBS[k].lv<=lv+15)]||MOBS.golem;
  const cri=Math.min(1,P.cri+pbv('cri'));const D=(k,T)=>{const s=skUp(k)||SK[k],l=P.sk[k]||1,m=s.m*(1+(s.gr||.06)*(l-1)),w=power(s);const c=Math.min(1,cri+(s.crit||0));const d=Math.max(1,w*m-T.lv*.6*Math.min(1,m))*(1+.6*c)*(s.hits||1)*(s.mh||1)*(s.gamble?2:1);return[d,s.t==='summon'?(s.per||1):Math.max(.1,s.cd)]};
  const sum=(kind,T)=>{let v=0,o=0;for(const k of macPick(kind)){if(!SK[k].m)continue;const[d,c]=D(k,T);v+=d/c;o+=SK[k].t==='summon'?0:d}return[v,o]};
  const B=sum('b',rb),F=sum('b',fb),H=sum('h',mb);const at=T=>Math.max(1,T.atk*(T.atk/(T.atk+P.def*1))); 
  o.push({lv,e,n:JOBS[e].name,mhp:P.mhp,def:P.def,eva:P.eva,rb:rb.hp/B[0],fb:fb.hp/F[0],mob:mb.hp/H[1],mobT:mb.hp/H[0],ma:mb.atk,ba:rb.atk,dr:(P.pas.dr||0)+pbv('dr'),kills:lvKills(lv),nr:rb.name,nf:fb.name,mpc:macPick('h').reduce((a,k)=>a+(SK[k].mp||0)*(1+.01*(P.sk[k]-1))/Math.max(.3,SK[k].cd||1),0),mmp:P.mmp})}
 return JSON.stringify(o)})()"""))
 def sm(R):
  D={}
  for lv in sorted({r['lv'] for r in R}):
   L=[r for r in R if r['lv']==lv]
   for q in('rb','mobT'):
    m=REF.setdefault((lv,q),ST.median(r[q] for r in L))
    for r in L:
     if r['e'] in('ryu9','sei9'):D.setdefault((r['e'],q),[]).append(round(m/r[q],3))
  return D
 REF={};B=sm(M())
 for k,v in B.items():print('前',k,v)
 cur={e:{t:[1,1] for t in range(5,10)} for e in('ryu9','sei9')}
 def setf(e,t,a,b):
  o=cur[e][t];E("(()=>{const j=lineage('%s').find(j=>JOBS[j].tier===%d);for(const k of JOBS[j].skills){const s=SK[k];if(!s.m||s.ult||s.t==='mv')continue;if(s.bs)s.m*=%f;else s.m*=%f}})();0"%(e,t,b/o[1],a/o[0]));cur[e][t]=[a,b]
 F={e:.8 for e in cur};G={e:1.05 for e in cur}
 lim=float(sys.argv[1])
 for it in range(6):
  for e in cur:
   for t in range(5,10):setf(e,t,max(lim,F[e]) if t==5 else F[e],G[e])
  D=sm(M())
  for e in cur:
   h=ST.mean(D[e,'mobT'][2:]);b=ST.mean(D[e,'rb'][2:])/ST.mean(B[e,'rb'][2:]);print(it,e,'雑魚',round(h,3),'ボス',round(b,3),F[e],G[e]);
   if it<5:F[e]=max(.6,min(1,F[e]*(1.25/h)));G[e]=G[e]/b**1.5
 for k,v in D.items():print('後',k,v)
 print(json.dumps({e:{t:[round(x,4) for x in v] for t,v in c.items()} for e,c in cur.items()}),pg.errs)
