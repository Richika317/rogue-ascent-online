import sys,json;sys.path.insert(0,'/tmp')
from base import *
s=open('/home/claude/audit/hunt.py').read()
k=open('/tmp/kpm.py').read();exec(k[k.index("ms=open"):k.index("LV=[")])
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 E("window.__su=(()=>{let sd=1;const R0=Math.random;"+st+"return setup})();0")
 R=json.loads(E(r"""(()=>{const o=[];const EN=Object.keys(JOBS).filter(j=>JOBS[j].tier===9);
 for(const lv of[30,60,95,120,150,195,220,260,300,350,395,420,450,495,520,560,595,650,695,750,795,850,895])for(const e of EN){const lin=lineage(e);let q=lin[1];for(const j of lin)if(JOBS[j].tier&&JOBS[j].req<=lv)q=j;
  __su(q,lv,{e:lv>=100?10:lv>=45?5:0,l:lv>=200?3:0,cls:1},3);for(const k in PB)delete PB[k];const L=lineage(q).flatMap(j=>JOBS[j].skills);for(const k of L)if(SK[k].t==='pbuff'&&P.sk[k]>0)PB[SK[k].buf]={v:bufVal(k,P.sk[k])[0],until:1e15};derive();
  const near=(f)=>Object.keys(MOBS).filter(f).sort((a,b)=>Math.abs(MOBS[a].lv-lv)-Math.abs(MOBS[b].lv-lv))[0];
  const mb=MOBS[near(k=>!MOBS[k].boss&&MOBS[k].exp>1)],fb=MOBS[near(k=>MOBS[k].boss&&!MOBS[k].room&&MOBS[k].lv<=lv+15)]||MOBS.horn,rb=MOBS[near(k=>MOBS[k].room&&MOBS[k].lv<=lv+15)]||MOBS.golem;
  const cri=Math.min(1,P.cri+pbv('cri'));const D=(k,T)=>{const s=skUp(k)||SK[k],l=P.sk[k]||1,m=s.m*(1+(s.gr||.06)*(l-1)),w=power(s);const c=Math.min(1,cri+(s.crit||0));const d=Math.max(1,w*m-T.lv*.6*Math.min(1,m))*(1+.6*c)*(s.hits||1)*(s.mh||1)*(s.gamble?2:1);return[d,s.t==='summon'?(s.per||1):Math.max(.1,s.cd)]};
  const sum=(kind,T)=>{let v=0,o=0;for(const k of macPick(kind)){if(!SK[k].m)continue;const[d,c]=D(k,T);v+=d/c;o+=SK[k].t==='summon'?0:d}return[v,o]};
  const B=sum('b',rb),F=sum('b',fb),H=sum('h',mb);const at=T=>Math.max(1,T.atk*(T.atk/(T.atk+P.def*1))); 
  o.push({lv,e,n:JOBS[e].name,mhp:P.mhp,def:P.def,eva:P.eva,rb:rb.hp/B[0],fb:fb.hp/F[0],mob:mb.hp/H[1],mobT:mb.hp/H[0],ma:mb.atk,ba:rb.atk,dr:(P.pas.dr||0)+pbv('dr'),kills:lvKills(lv),nr:rb.name,nf:fb.name,mpc:macPick('h').reduce((a,k)=>a+(SK[k].mp||0)*(1+.01*(P.sk[k]-1))/Math.max(.3,SK[k].cd||1),0),mmp:P.mmp})}
 return JSON.stringify(o)})()"""))
 json.dump(R,open('/home/claude/audit/whole.json','w'),ensure_ascii=False);print(len(R),pg.errs)
