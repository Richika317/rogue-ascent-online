import sys;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg)
 for l in pg.evaluate("c=>__e(c)","""(()=>{const o=[];for(const r of[2,3,4,5]){const N=40000,L=rollOpts(890,r).length,mx={},S=[];for(let i=0;i<4000;i++)for(const q of rollOpts(890,r))mx[q.k]=Math.max(mx[q.k]||0,q.v);const good=new Set(['str','atk','cri']);let a=0,c=0,d=0,ln=0;for(let i=0;i<N;i++){const q=rollOpts(890,r),n=q.filter(x=>good.has(x.k)).length;ln+=q.length;if(n===q.length)a++;if(n>=Math.min(2,q.length))c++;if(n===q.length&&q.every(x=>x.v>=mx[x.k]*.85))d++}o.push('レア度'+RAR[r].n+' 平均'+(ln/N).toFixed(1)+'行 | 欲しい能力2行以上 '+(N/c).toFixed(1)+'回 | 全部欲しい能力 '+(N/Math.max(a,.5)).toFixed(0)+'回 | さらに数値もほぼ最高 '+(d?(N/d).toFixed(0):'4万超')+'回')}return o})()"""):print(l)
