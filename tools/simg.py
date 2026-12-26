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
 const mb=MOBS[near(k=>!MOBS[k].boss&&MOBS[k].exp>1,lv)],fb=MOBS[near(k=>MOBS[k].boss&&!MOBS[k].room&&MOBS[k].lv<=lv+90,lv)],rb=MOBS[near(k=>MOBS[k].room&&MOBS[k].lv<=lv+90,lv)];
 for(const e of EN){const lin=lineage(e);let q=lin[1];for(const j of lin)if(JOBS[j].tier&&JOBS[j].req<=lv)q=j;const mg=useMag(q),mn=mg?'mag':'atk',ms=mainSt(q);
  const measure=(g,ex)=>{for(const k in PB)delete PB[k];for(const k of lineage(q).flatMap(j=>JOBS[j].skills))if(SK[k].t==='pbuff'&&P.sk[k]>0)PB[SK[k].buf]={v:bufVal(k,P.sk[k])[0],until:1e15};derive();
   const cri=Math.min(1,P.cri+pbv('cri'));const D=(k,T)=>{const s=skUp(k)||SK[k],l=P.sk[k]||1,m=s.m*(1+(s.gr||.06)*(l-1)),w=power(s);const c=Math.min(1,cri+(s.crit||0));return[Math.max(1,w*m-T.lv*.6*Math.min(1,m))*(1+.6*c)*(s.hits||1)*(s.mh||1)*(s.gamble?2:1),s.t==='summon'?(s.per||1):Math.max(.1,s.cd)]};
   const sum=(kind,T)=>{let v=0,x=0;for(const k of macPick(kind)){if(!SK[k].m)continue;const[d,c]=D(k,T);v+=d/c;if(SK[k].t!=='summon')x+=d}return[v,x]};
   const B=sum('b',rb),F=sum('b',fb),H=sum('h',mb);const HS=macPick('h').filter(k=>SK[k].m&&SK[k].t!=='summon').map(k=>D(k,mb)[0]/(1+.6*Math.min(1,cri+(SK[k].crit||0)))*(1+.6*Math.min(1,cri+(SK[k].crit||0)))).sort((a,b)=>b-a);o.push({hs:HS.map(x=>mb.hp/x),mhp:mb.hp,mlv:mb.lv,mn:mb.name,g,lv,e,n:JOBS[e].name,mg,pow:mg?P.mag:P.atk,cri,dps:B[0],hd:H[1],rb:rb.hp*.8/B[0],fb:fb.hp/F[0],mob:mb.hp/H[1],nr:rb.name,nf:fb.name,...ex})};
  __su(q,lv,{e:10,l:3,cls:1},3);measure('base',{});

  const w=(k,v)=>k===mn?v:k===ms?v*2:(ms==='dex'&&k==='str')?v*1.2:(ms==='str'&&k==='dex')?v*.5:0;
  for(const[g,lag]of[['sim',0]]){__su(q,lv,{e:10,l:3,cls:1},3);const pw0=mg?P.mag:P.atk,RL=P.lv;
   const keys={ring:['ring1','ring2','ring3','ring4'],neck:['neck1','neck2']};
   const os=(op,it)=>{let s=0;for(const x of op||[])s+=x.k==='cri'?optV(x,it)*.0042*pw0/eqMul(it):w(x.k,x.v);return s};
   const EO=it=>(1+it.lv*.25)*(1+it.r*.25)*({0:1,1:1.2,2:1.6,3:2.2,4:3.2}[it.r]);
   const M10=Math.pow(1.05,10);let dice=0,es=0,ls=0,sw=0;const cur={};
   const base=it=>(it[mn]||0)+os(it.cb,it);
   const now=it=>(base(it)+os(it.opt,it))*eqMul(it);
   const ST=TIER.map(x=>x[0]),cap=lag?ST[Math.max(0,ST.filter(x=>x<=lv).length-1-lag)+1]-1:lv;
   const best={};
   const take=(it,l)=>{if(!it||it.r>4||!canWear(it)||it.lv>l)return;const ks=keys[it.slot]||[it.slot];const f=(base(it)+EO(it))*M10*1.33*eqAge(it);let kq=ks[0],lo=1e99;for(const k of ks){const v=cur[k]?now(cur[k]):-1;if(v<lo){lo=v;kq=k}}if(f>lo*1.15&&(!best[kq]||f>best[kq][0]))best[kq]=[f,it]};
   for(let l=Math.max(12,Math.min(cap,lv)-170);l<=lv;l+=5){P.lv=l;const dl=Math.max(1,Math.min(l,cap)),K=5*lvKills(l)*.6;for(let i=0;i<K*.1;i++)take(dropGear(dl),l);take(bossGear(dl),l);if(l%%3===0){take(bossGear(dl,1),l);take(bossGear(dl,1),l);ls+=Math.ceil((1+Math.floor(l/50))*1.5)+Math.floor(3*(.3+l/200));dice+=l/10}
    dice+=K*.05+l/10;es+=K*.45*(.4+Math.min(400,l)*.08);
    for(const k in best){const it=best[k][1];cur[k]=it;it.enh=0;it.lim=0;if(l>lv-170)sw++;delete best[k]}
    for(let e=0;e<10;e++)for(const k in cur){const it=cur[k];if(it.enh===e){const c=enhCost(it).st;if(es>=c){es-=c;it.enh++}}}
    for(let e=0;e<10;e++)for(const k in cur){const it=cur[k];while((it.lim||0)===e&&ls>=limCost(it).st*2){ls-=limCost(it).st;if(Math.random()<limRate(it))it.lim=e+1}}
    const Q=Object.values(cur).sort((a,b)=>(a._d||0)-(b._d||0));let n=Math.min(6,Q.length);for(let i=0;i<n;i++){const it=Q[i],B=Math.min(150,Math.floor(dice/(n-i)));dice-=B;it._d=(it._d||0)+B;let bs=os(it.opt,it),bo=it.opt;for(let z=0;z<B/2;z++){const p=dcOpts(it),v=os(p,it);if(v>bs){bs=v;bo=p}}it.opt=bo}}
   P.lv=RL;const eq=Object.values(cur);let use=0,tot=0;const rar=[0,0,0,0,0,0];for(const it of eq){rar[it.r]++;for(const x of it.opt){tot++;if(x.k===mn||x.k===ms)use++}}
   const av=f=>eq.reduce((a,it)=>a+f(it),0)/eq.length;P.eq={...cur};(window.__G=window.__G||{})[lv+e]=JSON.parse(JSON.stringify(cur));measure(g,{rar,use,tot,nk:eq.length,il:av(it=>it.lv),en:av(it=>it.enh||0),li:av(it=>it.lim||0),lagT:av(it=>ST.filter(x=>x<=lv).length-ST.filter(x=>x<=it.lv).length),sw})}}
 return JSON.stringify(o)})(%d,%d)"""%(lv,SEED)))
  print(lv,len(R),pg.errs[:1],flush=True)
 json.dump(json.loads(E('JSON.stringify(__G)')),open(OUT+'.g','w'))
 json.dump(R,open(OUT,'w'),ensure_ascii=False)
