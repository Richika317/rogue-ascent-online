import sys,json,math;sys.path.insert(0,'/tmp')
from base import *
k=open('/tmp/kpm.py').read();exec(k[k.index("ms=open"):k.index("LV=[")])
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 E("window.__su=(()=>{let sd=1;const R0=Math.random;"+st+"return setup})();0")
 R=json.loads(E(r"""(()=>{const o=[];const EN=Object.keys(JOBS).filter(j=>JOBS[j].tier===10);
 const G={base:{l:3,r:0},l10:{l:10,r:0},n:{l:10,r:0,g:2},uni:{l:10,r:3,g:5},infR:{l:10,r:5,rnd:1},inf:{l:10,r:5,g:10}};
 for(const lv of[200,395,495,595,695,795,895,905,950,995,1000])for(const e of EN){const lin=lineage(e);let q=lin[1];for(const j of lin)if(JOBS[j].tier&&JOBS[j].req<=lv)q=j;
  for(const g in G){const C=G[g];__su(q,lv,{e:10,l:C.l,cls:1},3);const mg=useMag(q);
   for(const s in P.eq){const it=P.eq[s];if(C.r){for(const k of['atk','mag','def','hp','mp'])if(it[k])it[k]=Math.round(it[k]*(1+C.r*.25));it.r=C.r}
    if(C.g){const v=Math.round((1+lv*.25)*(1+C.r*.25));it.opt=Array.from({length:C.g},()=>({k:mg?'mag':'atk',v}))}else if(C.rnd)it.opt=rollOpts(lv,5)}
   for(const k in PB)delete PB[k];for(const k of lineage(q).flatMap(j=>JOBS[j].skills))if(SK[k].t==='pbuff'&&P.sk[k]>0)PB[SK[k].buf]={v:bufVal(k,P.sk[k])[0],until:1e15};derive();
   const near=f=>Object.keys(MOBS).filter(f).sort((a,b)=>Math.abs(MOBS[a].lv-lv)-Math.abs(MOBS[b].lv-lv))[0];
   const mb=MOBS[near(k=>!MOBS[k].boss&&MOBS[k].exp>1)],fb=MOBS[near(k=>MOBS[k].boss&&!MOBS[k].room&&MOBS[k].lv<=lv+15)],rb=MOBS[near(k=>MOBS[k].room&&MOBS[k].lv<=lv+15)];
   const cri=Math.min(1,P.cri+pbv('cri'));const D=(k,T)=>{const s=skUp(k)||SK[k],l=P.sk[k]||1,m=s.m*(1+(s.gr||.06)*(l-1)),w=power(s);const c=Math.min(1,cri+(s.crit||0));const d=Math.max(1,w*m-T.lv*.6*Math.min(1,m))*(1+.6*c)*(s.hits||1)*(s.mh||1)*(s.gamble?2:1);return[d,s.t==='summon'?(s.per||1):Math.max(.1,s.cd)]};
   const sum=(kind,T)=>{let v=0,o=0,mn=1e99;for(const k of macPick(kind)){if(!SK[k].m)continue;const[d,c]=D(k,T);v+=d/c;if(SK[k].t!=='summon'){o+=d;mn=Math.min(mn,d)}}return[v,o,mn]};
   const B=sum('b',rb),F=sum('b',fb),H=sum('h',mb);const bh=bossPct(rb)*(1-Math.min(.45,P.pas.dr||0));
   o.push({g,lv,e,n:JOBS[e].name,mg,pow:mg?P.mag:P.atk,cp:cpower(),dps:B[0],rb:rb.hp/B[0],fb:fb.hp/F[0],mob:mb.hp/H[1],m1:mb.hp/H[2],nr:rb.name,nf:fb.name,hit:bh,nm:mb.name})}}
 return JSON.stringify(o)})()"""))
 json.dump(R,open('/home/claude/audit/maxgear.json','w'),ensure_ascii=False);print(len(R),pg.errs)
gm=lambda L:math.exp(sum(math.log(max(1e-9,x)) for x in L)/len(L))
N={'base':'+10/上限3 ランダム緑','l10':'+10/上限10 ランダム緑','n':'上限10 ふつう 全攻','uni':'上限10 ユニーク 全攻','infR':'上限10 インフィ ランダム緑','inf':'上限10 インフィ 全攻'}
for lv in sorted({r['lv'] for r in R}):
 b0={r['e']:r for r in R if r['lv']==lv and r['g']=='base'}
 print('== Lv',lv,next(iter(b0.values()))['nr'],'/',next(iter(b0.values()))['nf'],'/',next(iter(b0.values()))['nm'])
 for g in N:
  J=[r for r in R if r['lv']==lv and r['g']==g];t=[r['rb'] for r in J]
  P=gm([r['dps'] for r in J if not r['mg']]);M=gm([r['dps'] for r in J if r['mg']])
  print(f"  {N[g]:22} 倍率{gm([r['dps']/b0[r['e']]['dps'] for r in J]):.2f} 部屋{gm(t):.0f}秒({min(t):.0f}-{max(t):.0f}) 狩場{gm([r['fb'] for r in J]):.1f}秒 雑魚まとめ{gm([r['mob'] for r in J]):.2f} 1技{gm([r['m1'] for r in J]):.2f} 差{max(r['dps'] for r in J)/min(r['dps'] for r in J):.2f} 物/魔{P/M:.2f}")
for g in('base','uni','inf'):
 for lv in(995,):
  J=sorted([r for r in R if r['lv']==lv and r['g']==g],key=lambda r:r['rb']);a=gm([r['dps'] for r in J]);print(g,' '.join(f"{r['n']}{'魔' if r['mg'] else '物'}{r['dps']/a:.2f}({r['rb']:.0f}s 力{r['pow']:.3g} CP{r['cp']:.3g})" for r in J))
