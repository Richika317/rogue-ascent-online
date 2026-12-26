import sys;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg)
 for l in pg.evaluate("c=>__e(c)","""(()=>{const o=[];P.job='warrior';for(const lv of[100,200,300,395,500,600,700,800,890]){const id=Object.keys(MOBS).filter(k=>!MOBS[k].boss&&MOBS[k].exp>1).sort((a,b)=>Math.abs(MOBS[a].lv-lv)-Math.abs(MOBS[b].lv-lv))[0],m=MOBS[id],y=disYield(id,1000).e/1000,k=expNeed(lv)/m.exp;const it=makeItem(lv,{slot:'body',lv});let st=0;for(let e=0;e<10;e++){it.enh=e;st+=enhCost(it).st}const need=st*19,got=50*k*.45*y,bs=Object.keys(MOBS).filter(q=>MOBS[q].boss&&MOBS[q].exp>1).sort((a,b)=>Math.abs(MOBS[a].lv-lv)-Math.abs(MOBS[b].lv-lv))[0];
 const y2=y,n2=need;o.push(`Lv${lv}: 素材1個→石${y.toFixed(1)} 100個→${disYield(id,100).e} | 19個を+10 石${need} | 50Lv上げる間 ${Math.round(50*k)}匹→石${Math.round(got)} = ${(got/need).toFixed(1)}倍 | 案 ${(50*k*.45*y2/n2).toFixed(1)}倍 | ボス1回${disYield(bs,3).e} サイコロ${bossDice(MOBS[bs])}`)}return o})()"""):print(l)
