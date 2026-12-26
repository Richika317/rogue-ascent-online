import sys,json;sys.path.insert(0,'/tmp')
from base import *
src=open('/home/claude/audit/bal10.py').read()
exec(src[src.index("src=open"):src.index("JS=JS[:JS.index('const LV={1:')]")])
JS=JS[:JS.index('const LV={1:')]+r"""OLD=0;const N2={e:10,l:7,cls:1},gm=L=>Math.exp(L.reduce((x,y)=>x+Math.log(y),0)/L.length);
const LVS={2:[55,75,95],3:[110,150,190],4:[230,300,390],5:[420,460,495],6:[520,560,595],7:[620,660,695],8:[720,760,795],9:[820,860,895]},F={},log=[];
for(let T=2;T<=9;T++){const J=js.filter(j=>JOBS[j].tier===T);const M=()=>J.map(j=>gm(LVS[T].flatMap(lv=>[1,2,3,4].map(s=>rot(j,setup(j,lv,N2,s),lv).d))));
 let D=M(),g=gm(D);const r0=D.map(d=>d/g),[lo,hi]=T<5?[.93,1.07]:[.94,1.06],tg=r0.map((r,i)=>{const tank=lineage(J[i]).includes('paladin');return Math.max(tank?.92:lo,Math.min(hi,r))}),f=J.map(()=>1);
 for(let q=0;q<7;q++){D=M();J.forEach((j,i)=>{const k=Math.pow(tg[i]*g/D[i],1.25);if(Math.abs(k-1)<.004)return;f[i]*=k;for(const s of JOBS[j].skills)if(SK[s].m)SK[s].m*=k})}
 D=M();J.forEach((j,i)=>{if(Math.abs(f[i]-1)>.01){F[j]=+f[i].toFixed(3);log.push(`${T}次 ${JOBS[j].name} ${r0[i].toFixed(2)}→${(D[i]/g).toFixed(2)} 技x${f[i].toFixed(3)}`)}})}
return{F,log}})()"""
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);pg.set_default_timeout(0);r=pg.evaluate('c=>__e(c)',JS)
json.dump(r['F'],open('/home/claude/audit/balj.json','w'));print('\n'.join(r['log']));print(json.dumps(r['F']))
