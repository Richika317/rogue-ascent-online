import sys,json;sys.path.insert(0,'/tmp')
from base import *
src=open('/tmp/mb6.py').read();JS=src[src.index('r"""')+4:src.index('"""',src.index('r"""')+4)]
a=JS.index("const jj=l<=10?");b=JS.index(",J=JOBS[jj]",a);JS=JS[:a]+"const jj=jobAtLv(lin,l)"+JS[b:]
JS=JS.replace("for(const i of SU){const q=dmg(skUp(i),P.sk[i],lv)/SK[i].per*60;tot+=q;by[i]=q}",
"""const KB=SU.filter(i=>KBST[i]),mx=KB.length?Math.max(...KB.map(k=>kbDps(k,P.sk[k]))):0;for(const i of SU){let q=dmg(skUp(i),P.sk[i],lv)/SK[i].per*60;if(KBST[i])q*=Math.max(1,.7*mx/kbDps(i,P.sk[i]));tot+=q;by[i]=q}""")
JS=JS[:JS.index('const LV={1:')]+r"""OLD=0;const TT=lv=>{let t=1;while(t<9&&lv>=JOB_REQ[t+1])t++;return t};const N0={e:0,l:0,cls:0},N1={e:10,l:3,cls:1},N2={e:10,l:7,cls:1};const R=[];
const gm=L=>Math.exp(L.reduce((x,y)=>x+Math.log(Math.max(1e-9,y)),0)/L.length);
for(const lv of [15,20,30,45,55,75,95,110,150,195,210,250,300,350,395,402,450,495,505,550,595,605,650,695,705,750,795,805,850,895]){const J=js.filter(j=>JOBS[j].tier===TT(lv)),m=Object.values(MOBS).filter(m=>!m.boss&&m.exp>1).sort((a,b)=>Math.abs(a.lv-lv)-Math.abs(b.lv-lv))[0];
 const row=[];for(const j of J){const h0=[],h1=[],dp=[],pct=[],ev=[],cr=[],dry=[];let by;for(let s=1;s<=3;s++){for(const[g,o]of[[N0,h0],[N1,h1]]){const lin=setup(j,lv,g,s);const S=lin.flatMap(x=>JOBS[x].skills).filter(i=>SK[i].m&&!SK[i].bs&&!SK[i].ult&&!/pas|summon|mv/.test(SK[i].t)&&SK[i].cd<3);o.push(m.hp/Math.max(...S.map(i=>dmg(skUp(i),P.sk[i],lv))))}
   const lin=setup(j,lv,N2,s),r=rot(j,lin,lv);dp.push(r.d);dry.push(r.dry||0);by=r.by;setup(j,lv,N0,s);const A=m.atk;pct.push(A*A/(A+P.def*1.1)*.85/P.mhp);ev.push(P.eva);cr.push(P.cri)}
  row.push({j,n:JOBS[j].name,h0:gm(h0),h1:gm(h1),d:gm(dp),pct:gm(pct),ev:ev[0],cr:cr[0],dry:Math.min(...dry),top:Object.entries(by).sort((a,b)=>b[1]-a[1]).slice(0,3).map(q=>SK[q[0]].name+Math.round(q[1]/Object.values(by).reduce((x,y)=>x+y)*100)+'%')})}
 R.push({lv,m:m.name,ml:m.lv,hp:m.hp,kills:expNeed(lv)/m.exp,gold:(m.g[0]+m.g[1])/2,row})}
const B=[];for(const k in MOBS){const m=MOBS[k];if(!m.boss)continue;const lv=Math.min(899,m.lv+3),J=js.filter(j=>JOBS[j].tier===TT(lv));const L=J.map(j=>gm([1,2].map(s=>rot(j,setup(j,lv,N2,s),lv).d)));B.push([k,m.name,m.lv,m.room?1:0,m.hp,m.hp/gm(L),m.exp/expNeed(m.lv)])}
return {R,B,use:Object.fromEntries(Object.entries(USE).map(([k,u])=>[k,{n:u.name,p:u.price,hp:u.hp,mp:u.mp,hpP:u.hpP}]))}})()"""
with sync_playwright() as pw:
 b,pg=start(pw,f=sys.argv[1] if len(sys.argv)>1 else 'dbg.html');enter(pg);pg.set_default_timeout(0);r=pg.evaluate('c=>__e(c)',JS)
json.dump(r,open('/home/claude/audit/bal10.json','w'),ensure_ascii=False)
import math
for q in r['R']:
 J=q['row'];g=math.exp(sum(math.log(x['d']) for x in J)/len(J));f=lambda k:math.exp(sum(math.log(max(1e-9,x[k])) for x in J)/len(J))
 print(f"Lv{q['lv']} {q['m']}(Lv{q['ml']}) HP{q['hp']} 素{f('h0'):.2f}発 強化{f('h1'):.2f}発 被弾{f('pct')*100:.1f}% 次Lv{q['kills']:.0f}匹 G{q['gold']:.0f} DPS{g:.3g}")
 print('   ',' '.join(f"{x['n'][:7]}{x['d']/g:.2f}"+(f"[MP切れ{x['dry']:.0f}s]" if x['dry'] else '') for x in J))
for x in sorted(r['B'],key=lambda x:x[2]):print(x[1],'Lv',x[2],'部屋' if x[3] else '狩場',f"HP{x[4]:.3g} 1人で{x[5]:.0f}秒 経験値{x[6]:.2f}Lv分")
print(r['use']);print(pg.errs if 0 else '')
