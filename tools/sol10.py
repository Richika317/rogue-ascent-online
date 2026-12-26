import sys,json;sys.path.insert(0,'/tmp')
from base import *
s=open('/home/claude/audit/hunt.py').read()
k=open('/tmp/kpm.py').read();exec(k[k.index("ms=open"):k.index("LV=[")])
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 E("window.__su=(()=>{let sd=1;const R0=Math.random;"+st+"return setup})();0")

 import statistics as ST
 M=lambda:json.loads(E(r"""(()=>{const o=[];const EN=Object.keys(JOBS).filter(j=>JOBS[j].tier===10);
 for(const lv of[895,905,950,995])for(const e of EN){const lin=lineage(e);let q=lin[1];for(const j of lin)if(JOBS[j].tier&&JOBS[j].req<=lv)q=j;
  __su(q,lv,{e:lv>=100?10:lv>=45?5:0,l:lv>=200?3:0,cls:1},3);for(const k in PB)delete PB[k];const L=lineage(q).flatMap(j=>JOBS[j].skills);for(const k of L)if(SK[k].t==='pbuff'&&P.sk[k]>0)PB[SK[k].buf]={v:bufVal(k,P.sk[k])[0],until:1e15};derive();
  const near=(f)=>Object.keys(MOBS).filter(f).sort((a,b)=>Math.abs(MOBS[a].lv-lv)-Math.abs(MOBS[b].lv-lv))[0];
  const mb=MOBS[near(k=>!MOBS[k].boss&&MOBS[k].exp>1)],fb=MOBS[near(k=>MOBS[k].boss&&!MOBS[k].room&&MOBS[k].lv<=lv+15)]||MOBS.horn,rb=MOBS[near(k=>MOBS[k].room&&MOBS[k].lv<=lv+15)]||MOBS.golem;
  const cri=Math.min(1,P.cri+pbv('cri'));const D=(k,T)=>{const s=skUp(k)||SK[k],l=P.sk[k]||1,m=s.m*(1+(s.gr||.06)*(l-1)),w=power(s);const c=Math.min(1,cri+(s.crit||0));const d=Math.max(1,w*m-T.lv*.6*Math.min(1,m))*(1+.6*c)*(s.hits||1)*(s.mh||1)*(s.gamble?2:1);return[d,s.t==='summon'?(s.per||1):Math.max(.1,s.cd)]};
  const sum=(kind,T)=>{let v=0,o=0;for(const k of macPick(kind)){if(!SK[k].m)continue;const[d,c]=D(k,T);v+=d/c;o+=SK[k].t==='summon'?0:d}return[v,o]};
  const B=sum('b',rb),F=sum('b',fb),H=sum('h',mb);const at=T=>Math.max(1,T.atk*(T.atk/(T.atk+P.def*1))); 
  o.push({lv,e,n:JOBS[e].name,mhp:P.mhp,def:P.def,eva:P.eva,rb:rb.hp/B[0],fb:fb.hp/F[0],mob:mb.hp/H[1],mobT:mb.hp/H[0],ma:mb.atk,ba:rb.atk,dr:(P.pas.dr||0)+pbv('dr'),kills:lvKills(lv),nr:rb.name,nf:fb.name,mpc:macPick('h').reduce((a,k)=>a+(SK[k].mp||0)*(1+.01*(P.sk[k]-1))/Math.max(.3,SK[k].cd||1),0),mmp:P.mmp})}
 return JSON.stringify(o)})()"""))
 lim=json.loads(E(r"""(()=>{const T=s=>s.m*(s.hits||1)*(s.mh||1)*(1+(s.gr||.06)*((s.max||20)-1)),o={};for(const j in JOBS)if(JOBS[j].tier===10){const g=x=>JOBS[x].skills.map(k=>SK[k]).filter(s=>s.m&&!s.ult&&s.t!=='mv'&&s.t!=='summon'),a=g(JOBS[j].from),b=g(j),m=(L,q,f)=>Math.max(...L.filter(s=>!!s.bs===q).map(f));o[j]=[m(a,true,T)/m(b,true,s=>s.m*(s.hits||1)*(s.mh||1))*1.004,m(a,false,T)/m(b,false,T)*1.02]}return JSON.stringify(o)})()"""))
 R0=M();EN=list(lim);md=lambda R,lv,q:ST.median(r[q] for r in R if r['lv']==lv);rt=lambda R,e,lv,q:md(R,lv,q)/next(r[q] for r in R if r['lv']==lv and r['e']==e)
 REF={(lv,q):md(R0,lv,q) for lv in(905,950,995) for q in('rb','mobT')}
 gb={e:max(.86,min(1.12,1+(rt(R0,e,895,'rb')-1)*.8)) for e in EN};gh={e:max(.82,min(1.22,1+(rt(R0,e,895,'mobT')-1)*.8)) for e in EN}
 F={e:[1.,1.] for e in EN};cur={e:[1.,1.] for e in EN};nm={r['e']:r['n'] for r in R0}
 for it in range(9):
  R=M() if it else R0;v=lambda e,q:ST.mean(REF[lv,q]/next(r[q] for r in R if r['lv']==lv and r['e']==e) for lv in(950,995))
  if it==8:
   for e in EN:print(nm[e],'ボス %.2f(目標%.2f) 雑魚 %.2f(目標%.2f) 倍率'%(v(e,'rb'),gb[e],v(e,'mobT'),gh[e]),[round(x,3) for x in F[e]],'905:',round(REF[905,'rb']/next(r['rb'] for r in R if r['lv']==905 and r['e']==e),2))
   break
  for e in EN:
   F[e][0]=max(lim[e][0],min(2,F[e][0]*(gb[e]/v(e,'rb'))**1.3));F[e][1]=max(lim[e][1],min(2,F[e][1]*(gh[e]/v(e,'mobT'))**1.3))
   a,b=F[e][0]/cur[e][0],F[e][1]/cur[e][1];cur[e]=list(F[e]);E("(()=>{for(const k of JOBS['%s'].skills){const s=SK[k];if(!s.m||s.ult||s.t==='mv')continue;s.m*=s.bs?%f:%f}})();0"%(e,a,b))
 json.dump({e:[round(x,4) for x in f] for e,f in F.items()},open('/home/claude/audit/bal10v.json','w'))
 for lv in(895,905,950,995):print(lv,'雑魚の1回分 %.2f'%md(R,lv,'mob'),'狩場',next(r['nf'] for r in R if r['lv']==lv),'%.1f'%md(R,lv,'fb'),'部屋',next(r['nr'] for r in R if r['lv']==lv),'%.0f'%md(R,lv,'rb'))
 print(pg.errs)
