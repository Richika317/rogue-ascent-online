import sys,json;sys.path.insert(0,'/tmp')
from base import *
k=open('/tmp/kpm.py').read();exec(k[k.index("ms=open"):k.index("LV=[")])
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 E("window.__su=(()=>{let sd=1;const R0=Math.random;"+st+"return setup})();0")
 r=json.loads(E(r"""(()=>{const LV={2:95,3:195,4:395,5:495,6:595,7:695,8:795,9:895},EN=Object.keys(JOBS).filter(j=>JOBS[j].tier===9);
 const dps=(e,t)=>{const lin=lineage(e),q=lin.find(j=>JOBS[j].tier===t),lv=LV[t];__su(q,lv,{e:10,l:lv>=200?3:0,cls:1},3);for(const k in PB)delete PB[k];for(const k of lineage(q).flatMap(j=>JOBS[j].skills))if(SK[k].t==='pbuff'&&P.sk[k]>0)PB[SK[k].buf]={v:bufVal(k,P.sk[k])[0],until:1e15};derive();const cri=Math.min(1,P.cri+pbv('cri'));let v=0;for(const k of macPick('b')){if(!SK[k].m)continue;const s=skUp(k)||SK[k],l=P.sk[k]||1,m=s.m*(1+(s.gr||.06)*(l-1)),c=Math.min(1,cri+(s.crit||0));v+=Math.max(1,power(s)*m-lv*.6*Math.min(1,m))*(1+.6*c)*(s.hits||1)*(s.mh||1)*(s.gamble?2:1)/(s.t==='summon'?(s.per||1):Math.max(.1,s.cd))}return v};
 const med=a=>{a=[...a].sort((x,y)=>x-y);return(a[8]+a[9])/2};const REF={},X={};for(const t in LV){const a=EN.map(e=>dps(e,+t));REF[t]=med(a);EN.forEach((e,i)=>(X[e]=X[e]||{})[t]=a[i]/REF[t])}
 const role={seijo9:.9,ten9:.92};const F={},Y={};
 for(const e of EN){let pf=0;Y[e]={};for(let t=2;t<=9;t++){const j=lineage(e).find(q=>JOBS[q].tier===t),x=X[e][t],g=role[e]||Math.max(.97,Math.min(1.12,1+(x-1)*.35));let f=1;for(let n=0;n<14;n++){const v=dps(e,t)/REF[t],d=Math.pow(g/v,1.25);let nf=f*d;if(pf)nf=Math.max(pf*.955,Math.min(pf*1.3,nf));nf=Math.max(.55,Math.min(1.9,nf));for(const k of JOBS[j].skills)if(SK[k].m)SK[k].m*=nf/f;f=nf}F[j]=+f.toFixed(3);pf=f;Y[e][t]=+(dps(e,t)/REF[t]).toFixed(2)}}
 return JSON.stringify([F,X,Y,Object.fromEntries(EN.map(e=>[e,JOBS[e].name]))])})()"""))
 json.dump(r[0],open('/home/claude/audit/balm.json','w'));F,X,Y,N=r
 for e in N:print(N[e],'前',[round(v,2) for v in X[e].values()],'後',list(Y[e].values()))
 print(F);print(pg.errs)
