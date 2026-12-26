import sys,json;sys.path.insert(0,'/tmp')
from base import *
LV=[95,195,295,395,495,695,895];J=sys.argv[1:]
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 pg.set_viewport_size({'width':420,'height':300});pg.clock.install();pg.clock.pause_at(pg.evaluate('Date.now()')+300);E("PET.s.active=null;PET.on=null;OPT.fxMe=0;OPT.dmg=0;0")
 for j in J:
  for L in LV:
   r=[]
   for mode in('one','mac'):
    E("""(()=>{const e='%s',L=%d,lin=lineage(e);let j=lin[1];for(const q of lin)if(JOBS[q].req<=L||!JOBS[q].tier)j=q;const s=trialSave(j);P.job=j;P.lv=L;Object.assign(P,{bhp:6e5,bmp:9e6});P.st={...s.st};const J=JOBS[j],a=J.auto;for(let l=TRLV[J.tier]+1;l<=L;l++)for(const k in a)P.st[k]+=a[k];for(let l=L+1;l<=TRLV[J.tier];l++)for(const k in a)P.st[k]-=a[k];
     P.iid=1;P.eq={};for(const k of['wpn','head','body','bottom','shoes','glove','cape','sub','shoulder','belt']){const it=makeCls(makeItem(L,{slot:k,lv:L,opt:false,rar:2}),lin[2]);it.enh=7;P.eq[k]=it}
     P.sk={bash:1,airstep:1};for(const c of lineage(j))for(const k of JOBS[c].skills)P.sk[k]=SK[k].max;derive();P.hp=P.mhp;P.mp=P.mmp;SUMS=[];P.cd={};mcR=null;enterBoss(0,'endthrone')})();0"""%(j,L))
    for _ in range(100):pg.clock.fast_forward(40)
    E("window.__m=mobs.find(m=>m.d.room);__m.d={...__m.d,hp:1e15,lv:%d,atk:0};__m.hp=__m.mhp=1e15;myBD=0;P.mac=macClean([macPick('b')]);window.__v=k=>{const s=skUp(k);return s.m*(s.hits||1)*(s.mh||1)*(1+(s.gr||.06)*(s.max-1))/Math.max(.24,s.cd)};window.__F=lineage(P.job).flatMap(j=>JOBS[j].skills).filter(k=>SK[k].m&&!SK[k].ult&&/melee|zone|proj|dash/.test(SK[k].t)).sort((a,b)=>__v(b)-__v(a)).slice(0,1);0"%L)
    for i in range(400):
     E("P.god=1;P.hp=P.mhp;P.mp=P.mmp;__m.bT=1e9;__m.tel=null;__m.bk=null;BZ=[];GZ=[];P.x=__m.x-120;P.y=M.ground;P.dir=1;P.knock=0;"+("keys['mc:0']=1;if(!mcR)macGo(0);" if mode=='mac' else "for(const k of __F)if(!(P.cd[k]>0))useSkill(k);")+"0");pg.clock.fast_forward(25)
    E("keys['mc:0']=0;mcR=null;0");r.append(E("myBD")/10)
   q=json.loads(E("""JSON.stringify((()=>{const L=%d,B=Object.keys(MOBS).filter(k=>MOBS[k].boss),n=(f)=>B.filter(k=>!!MOBS[k].room===f&&MOBS[k].lv<=L+15).sort((a,b)=>MOBS[b].lv-MOBS[a].lv)[0],mb=Object.keys(MOBS).filter(k=>!MOBS[k].boss&&MOBS[k].exp>0).sort((a,b)=>Math.abs(MOBS[a].lv-L)-Math.abs(MOBS[b].lv-L))[0];return[n(false),n(true)].map(k=>k?[MOBS[k].name,MOBS[k].lv,MOBS[k].hp]:null)})())"""%L))
   print(j,L,'マクロ/1技 %.2f倍'%(r[1]/max(1,r[0])),'マクロの技数',E("P.mac[0].filter(Boolean).length"),' '.join('%s(Lv%d) %.0f秒'%(x[0][:7],x[1],x[2]/r[1]) for x in q if x),flush=True)
