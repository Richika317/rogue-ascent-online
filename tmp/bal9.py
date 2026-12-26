import sys,json;sys.path.insert(0,'/tmp')
from base import *
src=open('/tmp/mb6.py').read();JS=src[src.index('r"""')+4:src.index('"""',src.index('r"""')+4)]
a=JS.index("const jj=l<=10?");b=JS.index(",J=JOBS[jj]",a);JS=JS[:a]+"const jj=jobAtLv(lin,l)"+JS[b:]
JS=JS.replace('makeItem(lv,{slot:s,lv})','makeItem(lv,{slot:s,lv,rar:gear.rar||0})');JS=JS[:JS.index('const LV={1:')]+r"""OLD=0;const TT=lv=>lv>=800?9:lv>=700?8:lv>=600?7:lv>=500?6:lv>=400?5:lv>=200?4:lv>=100?3:2;
const G0={e:0,l:0,cls:0},G1={e:10,l:3,cls:1},G2={e:10,l:7,cls:1};
const G3={e:10,l:10,cls:1,rar:3};const mode=MODE;const R=[];
if(mode==='cri'){for(const lv of [60,150,300,490,690,890])for(const j of js.filter(j=>JOBS[j].tier===TT(lv))){let q=[];for(const g of[G0,{e:10,l:10,cls:1}]){let c=0,v=0,ec=0,ev=0,mx=0;for(let s=1;s<=10;s++){setup(j,lv,g,s);c+=P.cri;v+=P.eva;ec+=P.eqb.cri;ev+=P.eqb.eva;mx=Math.max(mx,P.cri)}q.push(`cri${(c*10).toFixed(0)}(${(mx*100).toFixed(0)}) 装${(ec/10).toFixed(1)} eva${(v*10).toFixed(0)} 装${(ev/10).toFixed(1)}`)}R.push(lv+' '+JOBS[j].name+' | '+q.join(' | '))}return R}
const hit=(j,lv,g,s)=>{const lin=setup(j,lv,g,s);return Math.max(...lin.flatMap(x=>JOBS[x].skills).filter(i=>SK[i].m&&!SK[i].bs&&!SK[i].ult&&!/pas|summon|mv/.test(SK[i].t)&&(SK[i].n||1)>1&&SK[i].cd<3).map(i=>dmg(skUp(i),P.sk[i],lv)))};
if(mode==='mob'){for(const lv of [390,402,430,460,495,500,550,595,600,650,695,700,750,795,800,850,895]){const J=js.filter(j=>JOBS[j].tier===TT(lv)),m=Object.values(MOBS).filter(m=>!m.boss&&m.exp>0).sort((a,b)=>Math.abs(a.lv-lv)-Math.abs(b.lv-lv))[0];const a=[],b=[];let hp=0,df=0;for(const j of J)for(let s=1;s<=3;s++){a.push(hit(j,lv,G0,s));b.push(hit(j,lv,G1,s));hp+=P.mhp;df+=P.def}const gm=L=>Math.exp(L.reduce((x,y)=>x+Math.log(y),0)/L.length);const n=J.length*3,A=m.atk;R.push([lv,m.hp,gm(a),gm(b),Math.min(...b),Math.max(...b),A*A/(A+df/n*1.1)*.85/(hp/n),expNeed(lv)/m.exp])}return R}
if(mode==='strong'){for(const lv of [300,390,402,450,495,500,550,595,600,650,695,700,750,795,800,850,895]){const J=js.filter(j=>JOBS[j].tier===TT(lv)),m=Object.values(MOBS).filter(m=>!m.boss&&m.exp>0).sort((a,b)=>Math.abs(a.lv-lv)-Math.abs(b.lv-lv))[0];const r=[lv,m.hp];for(const g of[G0,G1,G3]){const a=[];for(const j of J)for(let s=1;s<=3;s++)a.push(hit(j,lv,g,s));r.push(m.hp/Math.exp(a.reduce((x,y)=>x+Math.log(y),0)/a.length))}R.push(r)}return R}
if(mode==='line'){for(const lv of[300,490,590,690,790,890]){const J=js.filter(j=>JOBS[j].tier===TT(lv)),D=J.map(j=>{let a=0;for(let s=1;s<=3;s++)a+=rot(j,setup(j,lv,G2,s),lv).d;return[JOBS[j].name,a/3]}),g=D.reduce((x,y)=>x+y[1],0)/D.length;R.push(lv+' 平均'+(g/1e6).toFixed(2)+'M '+D.map(d=>d[0].slice(0,6)+(d[1]/g).toFixed(2)).join(' '))}
 return R}
if(mode==='boss'){for(const k in MOBS){const m=MOBS[k];if(!m.boss||m.lv<400)continue;const lv=m.room?Math.min(900,m.lv+5):m.lv+2,J=js.filter(j=>JOBS[j].tier===TT(m.lv));let a=0;for(const j of J)for(let s=1;s<=2;s++)a+=rot(j,setup(j,Math.min(lv,899),G2,s),lv).d;R.push([k,m.lv,m.room?1:0,m.hp,a/J.length/2])}return R}
})()"""
mode=sys.argv[1]
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);pg.set_default_timeout(0);r=pg.evaluate('c=>__e(c)',JS.replace('MODE',"'%s'"%mode))
json.dump(r,open('/tmp/bal9_%s.json'%mode,'w'))
for q in r:print(q if isinstance(q,str) else ' '.join(str(round(x,2)) if isinstance(x,(int,float)) else x for x in q))
