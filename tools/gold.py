import sys,json;sys.path.insert(0,'/tmp')
from base import *
JS=r"""(()=>{const o={rows:[],q:{},sink:{}};
const R0=Math.random;P.job='warrior';
for(const lv of[10,30,60,100,150,200,300,395,450,500,600,700,800,890]){const m=Object.values(MOBS).filter(m=>!m.boss&&m.exp>1).sort((a,b)=>Math.abs(a.lv-lv)-Math.abs(b.lv-lv))[0],k=expNeed(lv)/m.exp,id=Object.keys(MOBS).find(x=>MOBS[x]===m);
 let es=0,N=1500;for(let i=0;i<N;i++)es+=sellPrice(dropGear(m.lv));es/=N;const coin=(m.g[0]+m.g[1])/2,mat=sellPrice({cat:'etc',id}),bag=(USE['gbag_'+id]||{}).price||0;
 const it=makeItem(lv,{slot:'body',lv,rar:1});let ec=0,es2=0,lc=0,ls=0;for(let e=0;e<10;e++){it.enh=e;const c=enhCost(it);ec+=c.g;es2+=c.st}it.enh=10;for(let l=0;l<10;l++){it.lim=l;const c=limCost(it),r=limRate(it);lc+=c.g/r;ls+=c.st/r}
 const b=Object.values(MOBS).filter(x=>x.boss&&x.exp>1).sort((a,b)=>Math.abs(a.lv-lv)-Math.abs(b.lv-lv)),fb=b.find(x=>!x.room),rb=b.find(x=>x.room),bg=d=>Math.round((d.g[0]+d.g[1])/2*((d.room?20:12)+d.lv/8));
 o.rows.push({lv,k,coin,eq:es*.1,mat:mat*.45,ec,es2,lc,ls,fb:bg(fb),fn:fb.name,rb:bg(rb),rn:rb.name,lst:Math.ceil((1+Math.floor(rb.lv/50))*1.5)})}
for(const q of QUESTS)o.q[q.lv]=(o.q[q.lv]||0)+(q.rw.gold||0);
o.sink={pets:Object.values(PETS).map(p=>[p.name,p.price]),chairs:Object.values(CHAIRS).map(c=>c.price).sort((a,b)=>a-b),wh:[96,144,192,240,288].map(n=>[n,whCost(n)]),salon:SALON_G,inv:typeof invCost==='function'?[24,48,96,144,174].map(invCost):0,use:SHOP.map(s=>[USE[s.id].name,USE[s.id].price])};
return o})()"""
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);r=pg.evaluate('c=>__e(c)',JS)
tot=0
Q=sorted((int(k),v) for k,v in r['q'].items())
for x in r['rows']:
 per=x['coin']+x['eq']+x['mat'];lvg=per*x['k'];full=x['ec']*19;lf=x['lc']*19
 print(f"Lv{x['lv']}: 1匹 コイン{x['coin']:.0f}+装備{x['eq']:.0f}+素材{x['mat']:.0f}={per:.0f}G 1Lv{x['k']:.0f}匹→{lvg:,.0f}G | +10まで1個{x['ec']:,}G/石{x['es2']} 19個{full:,}G={full/lvg:.0f}Lv分 | 上限10 1個{x['lc']:,.0f}G/石{x['ls']:.0f} 19個{lf:,.0f}G={lf/lvg:.0f}Lv分 | {x['fn']}{x['fb']:,}G {x['rn']}{x['rb']:,}G 石{x['lst']}")
print('クエスト',Q);print(json.dumps(r['sink'],ensure_ascii=False));print(pg.errs)
