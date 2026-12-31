import sys,json;sys.path.insert(0,'/tmp')
from base import *
JS=r"""(()=>{const o=[];P.job='warrior';
const KPM=[[1,60],[10,150],[30,300],[60,495],[130,592],[300,554],[495,571],[690,986],[995,1391],[1001,1391]],kp=l=>{for(let i=1;i<KPM.length;i++)if(l<=KPM[i][0]){const[a,b]=[KPM[i-1],KPM[i]];return .6*(a[1]+(b[1]-a[1])*(l-a[0])/(b[0]-a[0]))}};
const T=TIER.map(x=>x[0]),mobAt=l=>Object.entries(MOBS).filter(([k,m])=>!m.boss&&m.exp>1).sort((a,b)=>Math.abs(a[1].lv-l)-Math.abs(b[1].lv-l))[0];
for(let i=0;i<T.length;i++){const a=T[i],b=T[i+1]||1000;let mn=0,g=0,st=0,kk=0;for(let l=a;l<b;l++){const[id,m]=mobAt(l),k=expNeed(l)/m.exp;kk+=k;mn+=k/kp(l);let es=0;for(let j=0;j<60;j++)es+=sellPrice(dropGear(m.lv));es/=60;const bag=.001*145*(m.g[0]+m.g[1])/2;g+=k*((m.g[0]+m.g[1])/2+es*.1+bag);st+=k*.45*disYield(id,1000).e/1000}
 const it=makeItem(a,{slot:'body',lv:a,rar:1});let ec=0,es=0,lc=0,ls=0,l3=0,s3=0;for(let e=0;e<10;e++){it.enh=e;const c=enhCost(it);ec+=c.g;es+=c.st}it.enh=10;for(let l=0;l<10;l++){it.lim=l;const c=limCost(it),r=limRate(it);lc+=c.g/r;ls+=c.st/r;if(l<3){l3+=c.g/r;s3+=c.st/r}}
 const B=Object.values(MOBS).filter(m=>m.room&&m.lv<=b),rb=B.sort((x,y)=>y.lv-x.lv)[0];
 o.push({a,b,kk,mn,g,st,ec:ec*19,es:es*19,lc:lc*19,ls:ls*19,l3:l3*19,s3:s3*19,lst:rb?Math.ceil((1+Math.floor(rb.lv/50))*1.5)+3*(.3+rb.lv/200):0,rg:rb?(rb.g[0]+rb.g[1])/2*(20+rb.lv/8)*.25:0,story:QST.reduce((s,c,i)=>s,0)})}
return JSON.stringify(o)})()"""
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);R=json.loads(pg.evaluate('c=>__e(c)',JS))
 t=0
 for r in R:
  t+=r['mn'];print(f"Lv{r['a']}-{r['b']}: {r['kk']:.0f}匹 {r['mn']:.0f}分(計{t/60:.1f}時間) 入る{r['g']:,.0f}G 石{r['st']:,.0f} | +10全部 {r['ec']:,.0f}G({r['ec']/max(1,r['g']):.1f}倍) 石{r['es']:,}({r['es']/max(1,r['st']):.1f}倍) | 解放3 {r['l3']:,.0f}G({r['l3']/max(1,r['g']):.1f}倍) L石{r['s3']:.0f}=ボス{r['s3']/max(1,r['lst']):.0f}回 | 解放10 {r['lc']:,.0f}G({r['lc']/r['g']:.0f}倍) L石{r['ls']:.0f}=ボス{r['ls']/max(1,r['lst']):.0f}回 | ボス1回{r['rg']:,.0f}G=狩り{r['rg']/(r['g']/r['mn']):.1f}分")
 print(pg.evaluate("c=>__e(c)","JSON.stringify(QST.map(c=>[c.n||c.t,c.lv||c.b?.map(x=>x.lv)]))")[:1500]);print(pg.evaluate("c=>__e(c)","JSON.stringify([1,50,100,200,300,400,500,600,700,800,900,990].map(l=>[l,qGold(l),qSt(l)]))"));print(pg.errs)
