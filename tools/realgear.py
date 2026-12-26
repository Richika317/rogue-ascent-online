import sys,json,math;sys.path.insert(0,'/tmp')
from base import *
k=open('/tmp/kpm.py').read();exec(k[k.index("ms=open"):k.index("LV=[")])
LV=[int(x) for x in sys.argv[1].split(',')];OUT=sys.argv[2];SEED=int(sys.argv[3]) if len(sys.argv)>3 else 2
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c)
 E("window.__su=(()=>{let sd=1;const R0=Math.random;"+st+"return setup})();0")
 R=[]
 for lv in LV:
  R+=json.loads(E(r"""((lv,SEED)=>{const o=[];const EN=Object.keys(JOBS).filter(j=>JOBS[j].tier===10);
 const near=(f,L)=>Object.keys(MOBS).filter(f).sort((a,b)=>Math.abs(MOBS[a].lv-L)-Math.abs(MOBS[b].lv-L))[0];
 const mb=MOBS[near(k=>!MOBS[k].boss&&MOBS[k].exp>1,lv)],fb=MOBS[near(k=>MOBS[k].boss&&!MOBS[k].room&&MOBS[k].lv<=lv+15,lv)],rb=MOBS[near(k=>MOBS[k].room&&MOBS[k].lv<=lv+15,lv)];
 for(const e of EN){const lin=lineage(e);let q=lin[1];for(const j of lin)if(JOBS[j].tier&&JOBS[j].req<=lv)q=j;const mg=useMag(q),mn=mg?'mag':'atk',ms=mainSt(q);
  const measure=(g,ex)=>{for(const k in PB)delete PB[k];for(const k of lineage(q).flatMap(j=>JOBS[j].skills))if(SK[k].t==='pbuff'&&P.sk[k]>0)PB[SK[k].buf]={v:bufVal(k,P.sk[k])[0],until:1e15};derive();
   const cri=Math.min(1,P.cri+pbv('cri'));const D=(k,T)=>{const s=skUp(k)||SK[k],l=P.sk[k]||1,m=s.m*(1+(s.gr||.06)*(l-1)),w=power(s);const c=Math.min(1,cri+(s.crit||0));return[Math.max(1,w*m-T.lv*.6*Math.min(1,m))*(1+.6*c)*(s.hits||1)*(s.mh||1)*(s.gamble?2:1),s.t==='summon'?(s.per||1):Math.max(.1,s.cd)]};
   const sum=(kind,T)=>{let v=0,x=0;for(const k of macPick(kind)){if(!SK[k].m)continue;const[d,c]=D(k,T);v+=d/c;if(SK[k].t!=='summon')x+=d}return[v,x]};
   const B=sum('b',rb),F=sum('b',fb),H=sum('h',mb);o.push({g,lv,e,n:JOBS[e].name,mg,pow:mg?P.mag:P.atk,cri,dps:B[0],hd:H[1],rb:rb.hp*.8/B[0],fb:fb.hp/F[0],mob:mb.hp/H[1],nr:rb.name,nf:fb.name,...ex})};
  __su(q,lv,{e:10,l:3,cls:1},3);measure('base',{});
  let kk=0;for(let l=Math.max(11,lv-45);l<lv;l++)kk+=lvKills(l);
  const w=(k,v)=>k===mn?v:k===ms?v*2:(ms==='dex'&&k==='str')?v*1.2:(ms==='str'&&k==='dex')?v*.5:0;
  for(const[g,K,nb,lim,cap]of[['mid',kk*.6,12,3,10],['lvl',kk*.6,12,3,900],['long',3e5,60,10,900]]){__su(q,lv,{e:10,l:3,cls:1},3);const pw0=mg?P.mag:P.atk;
   const sc=it=>{let s=0;const mu=eqMul(it);s+=(it[mn]||0)*mu;for(const x of[...(it.opt||[]),...(it.cb||[])])s+=x.k==='cri'?optV(x,it)*.0042*pw0*(g==='long'?2.2:1):w(x.k,x.v)*mu;return s};
   const best={},keys={ring:['ring1','ring2','ring3','ring4'],neck:['neck1','neck2']};
   const EO=it=>(1+it.lv*.25)*(1+it.r*.25)*({0:1,1:1.2,2:1.6,3:2.2,4:2.9,5:3.8}[it.r]);
   const take=it=>{if(!it||!canWear(it)||it.lv>lv)return;it.enh=10;it.lim=lim;const s=(it[mn]||0)+EO(it)+((it.cb||[]).reduce((a,x)=>a+w(x.k,x.v),0));it._s=s;const ks=keys[it.slot]||[it.slot];let kq=ks[0],lo=1e99;for(const k of ks){const v=best[k]?best[k]._s:-1;if(v<lo){lo=v;kq=k}}if(s>lo)best[kq]=it};
   const ML=Math.min(lv,mb.lv<=lv?mb.lv:lv);for(let i=0;i<K*.1;i++)take(dropGear(ML));for(let i=0;i<nb;i++)take(bossGear(Math.min(lv,fb.lv)));for(let i=0;i<nb/2;i++)take(bossGear(Math.min(lv,rb.lv),1));
   const eq=Object.keys(best),dice=K*.05+nb*lv/10*1.5,N=Math.floor(dice/eq.length/2);
   let use=0,tot=0,rar=[0,0,0,0,0,0];for(const k of eq){const it=best[k];rar[it.r]++;let bs=sc(it),bo=it.opt;for(let i=0;i<Math.min(N,cap);i++){it.opt=dcOpts(it);const s=sc(it);if(s>bs){bs=s;bo=it.opt}}it.opt=bo;for(const x of bo){tot++;if(x.k===mn||x.k===ms)use++}}
   P.eq={};for(const k of eq)P.eq[k]=best[k];measure(g,{rar,use,tot,N,nk:eq.length,K:Math.round(K)})}}
 return JSON.stringify(o)})(%d,%d)"""%(lv,SEED)))
  print(lv,len(R),pg.errs[:1],flush=True)
 json.dump(R,open(OUT,'w'),ensure_ascii=False)
