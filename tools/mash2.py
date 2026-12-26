import sys,json;sys.path.insert(0,'/tmp')
from base import *
src=open('/tmp/mb6.py').read();JS=src[src.index('r"""')+4:src.index('"""',src.index('r"""')+4)]
a=JS.index("const jj=l<=10?");b=JS.index(",J=JOBS[jj]",a);JS=JS[:a]+"const jj=jobAtLv(lin,l)"+JS[b:]
JS=JS.replace("for(const i of SU){const q=dmg(skUp(i),P.sk[i],lv)/SK[i].per*60;tot+=q;by[i]=q}",
"""const KB=SU.filter(i=>KBST[i]),mx=KB.length?Math.max(...KB.map(k=>kbDps(k,P.sk[k]))):0;for(const i of SU){let q=dmg(skUp(i),P.sk[i],lv)/SK[i].per*60;if(KBST[i])q*=Math.max(1,.7*mx/kbDps(i,P.sk[i]));tot+=q;by[i]=q}""")
JS=JS[:JS.index('const LV={1:')]+r"""OLD=0;const N2={e:10,l:7,cls:1};
const sim=(j,lin,lv,mode)=>{const all=lin.flatMap(x=>JOBS[x].skills).filter(i=>SK[i].m&&!/pas|summon/.test(SK[i].t)),D={},cd={};for(const i of all){D[i]=dmg(skUp(i),P.sk[i],lv);cd[i]=0}
 const rate=i=>D[i]/Math.max(.24,skUp(i).cd),fight=all.filter(i=>!SK[i].ult&&SK[i].t!=='mv').sort((a,b)=>rate(b)-rate(a));let S=mode==='1'?fight.slice(0,1):mode==='2'?fight.slice(0,2):mode==='3'?fight.slice(0,3):all.filter(i=>SK[i].t!=='mv');let t=0,act=0,tot=0,n=0,sd=7;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;
 while(t<60){for(let q=0;q<3;q++){let c=S.filter(i=>cd[i]<=0&&(SK[i].t==='mv'||act<=0));if(!c.length)break;c=mode==='r'?c[Math.floor(rnd()*c.length)]:c.sort((a,b)=>D[b]-D[a])[0];tot+=D[c];n++;cd[c]=skUp(c).cd;act=SK[c].t==='mv'?Math.min(act,.16):Math.min(.24,SK[c].cd*.8)}for(const i of S)cd[i]-=1/60;act-=1/60;t+=1/60}return[tot/60,n/60]};
const R=[];for(const lv of [150,300,450,650,895]){const T=lv>=800?9:lv>=600?7:lv>=400?5:lv>=200?4:3;for(const j of js.filter(j=>JOBS[j].tier===T)){const lin=setup(j,lv,N2,2),q=['1','2','3','r','n'].map(m=>sim(j,lin,lv,m));R.push([lv,JOBS[j].name,...q.map(x=>x[0]),q[3][1]])}}return R})()"""
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);pg.set_default_timeout(0);R=pg.evaluate('c=>__e(c)',JS)
import math
for lv in(150,300,450,650,895):
 L=[r for r in R if r[0]==lv];g=lambda i:math.exp(sum(math.log(r[i]/r[2]) for r in L)/len(L));m1=math.exp(sum(math.log(r[2]) for r in L)/len(L))
 print(f"Lv{lv} 1つだけ=1.00 2つ交互{g(3):.2f} 3つ{g(4):.2f} でたらめ全部{g(5):.2f} うまく全部{g(6):.2f} / 毎秒{sum(r[7] for r in L)/len(L):.1f}回")
 print('   全部/1つ:',' '.join(f"{r[1][:6]}{r[6]/r[2]:.1f}(1つの強さ{r[2]/m1:.2f})" for r in sorted(L,key=lambda r:r[6]/r[2])))
