import sys,json;sys.path.insert(0,'/tmp')
from base import *
k=open('/tmp/kpm.py').read();exec(k[k.index("ms=open"):k.index("LV=[")])
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 E("window.__su=(()=>{let sd=1;const R0=Math.random;"+st+"return setup})();0")
 M=lambda:json.loads(E(r"""(()=>{const LV={2:95,3:195,4:395,5:495,6:595,7:695,8:795,9:895},EN=Object.keys(JOBS).filter(j=>JOBS[j].tier===9);
 const dps=(e,t)=>{const lin=lineage(e),q=lin.find(j=>JOBS[j].tier===t),lv=LV[t];__su(q,lv,{e:10,l:lv>=200?3:0,cls:1},3);for(const k in PB)delete PB[k];for(const k of lineage(q).flatMap(j=>JOBS[j].skills))if(SK[k].t==='pbuff'&&P.sk[k]>0)PB[SK[k].buf]={v:bufVal(k,P.sk[k])[0],until:1e15};derive();const cri=Math.min(1,P.cri+pbv('cri'));let v={};for(const k of macPick('b')){if(!SK[k].m)continue;const s=skUp(k)||SK[k],l=P.sk[k]||1,m=s.m*(1+(s.gr||.06)*(l-1)),c=Math.min(1,cri+(s.crit||0));const o=JOBS[lin.find(j=>JOBS[j].skills.includes(k))]?.tier||1;v[o]=(v[o]||0)+Math.max(1,power(s)*m-lv*.6*Math.min(1,m))*(1+.6*c)*(s.hits||1)*(s.mh||1)*(s.gamble?2:1)/(s.t==='summon'?(s.per||1):Math.max(.1,s.cd))}return v};
 const med=a=>{a=[...a].sort((x,y)=>x-y);return(a[8]+a[9])/2};return JSON.stringify(Object.fromEntries(EN.map(e=>[e,Object.fromEntries(Object.keys(LV).map(t=>[t,dps(e,+t)]))])))})()"""))
 import numpy as np
 from scipy.optimize import minimize
 T=list(range(2,10));info=json.loads(E("JSON.stringify(Object.fromEntries(Object.keys(JOBS).filter(j=>JOBS[j].tier===9).map(j=>[j,[JOBS[j].name,lineage(j).filter(q=>JOBS[q].tier>1).map(q=>[JOBS[q].tier,q])]])))"))
 RM=json.loads(E(r"""(()=>{const T=s=>s.m*(s.hits||1)*(s.mh||1)*(1+(s.gr||.06)*((s.max||20)-1)),mx=(L,g)=>L.length?Math.max(...L.map(g)):0,o={};
 for(const j in JOBS)if(JOBS[j].tier===9){const row=lineage(j).filter(x=>JOBS[x].tier).map(x=>{const S=JOBS[x].skills.map(k=>SK[k]),f=S.filter(s=>s.m&&!s.ult&&/^(melee|proj|zone|dash)$/.test(s.t)),u=S.find(s=>s.ult),ar=f.filter(s=>!s.bs&&(s.n||1)>1),bs=f.filter(s=>JOBS[x].tier<5?1:s.bs);return{ap:mx(ar,T),bp:mx(bs,T),bd:mx(bs,s=>T(s)/Math.max(.26,s.cd)),up:u?T(u):0,b1:mx(f.filter(s=>s.bs),s=>s.m*(s.hits||1)*(s.mh||1))}});
 o[j]=[];for(let i=1;i<row.length;i++){const a=row[i-1],b=row[i];let r=.7;for(const k of['ap','bp','bd','up'])if(a[k]&&b[k])r=Math.max(r,Math.min(k==='bd'?1:9,a[k]/b[k]*1.004));if(b.b1&&a.bp)r=Math.max(r,a.bp/b.b1*1.004);o[j].push(r)}}return JSON.stringify(o)})()"""))
 tot=lambda C,e:np.array([sum(C[e][str(t)].values()) for t in T])
 C=M();REF=np.median([tot(C,e) for e in C],axis=0);x0={e:tot(C,e)/REF for e in C}
 role={'seijo9':.9,'ten9':.92};cum={e:np.ones(8) for e in C};W=np.array([.5,.7,1,1.2,1.2,1.2,1.2,1.2])
 best={}
 for it in range(9):
  for e in C:
   A=np.array([[C[e][str(t)].get(str(q),0) for q in T] for t in T]);base=np.array([C[e][str(t)].get('1',0) for t in T])
   g=np.array([role[e]]*8) if e in role else np.clip(1+(x0[e]-1)*.35,.97,1.12)
   sc=float((W*np.log(tot(C,e)/REF/g)**2).sum())
   ok=it>0 and np.all(np.diff(np.log(cum[e]))>=np.log(np.array(RM[e][1:]))-.002) and cum[e][0]>=RM[e][0]-.002;ok=ok or it==0
   if e not in best or (ok and sc<best[e][0]):best[e]=(sc,cum[e].copy(),tot(C,e)/REF)
   L=lambda y:(W*np.log((A@np.exp(y)/np.exp(np.log(cum[e]))+base)/REF/g)**2).sum()+.02*(np.diff(y)**2).sum()
   o=minimize(L,np.log(cum[e]),method='SLSQP',bounds=[(max(np.log(.55),np.log(RM[e][0])),np.log(2.2))]+[(np.log(.5),np.log(2.2))]*7,constraints=[{'type':'ineq','fun':lambda y:np.diff(y)-np.log(np.array(RM[e][1:]))}])
   n=np.exp(np.log(cum[e])*.3+o.x*.7);r=n/cum[e];cum[e]=n
   E("(()=>{const r=%s;for(const j in r)for(const k of JOBS[j].skills)if(SK[k].m)SK[k].m*=r[j]})();0"%json.dumps({q:float(r[t-2]) for t,q in info[e][1]}))
  C=M()
 F={}
 for e in best:
  for t,q in info[e][1]:F[q]=round(float(best[e][1][t-2]),4)
  print(info[e][0],'前',x0[e].round(2).tolist(),'後',best[e][2].round(2).tolist(),'倍率',best[e][1].round(2).tolist())
 json.dump(F,open('/home/claude/audit/balm.json','w'));print(pg.errs)
