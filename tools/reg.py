# 登録もれさがし：職業・技・敵・地図・品の名前を鍵にした表で、一部だけ入っていないものを出す
import sys,re,json;sys.path.insert(0,'/tmp')
from base import *
src=open('/home/claude/ra-online/dbg.html',encoding='utf8').read()
names=sorted(set(re.findall(r'(?:^|[;\n}])\s*(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=',src))|set(re.findall(r',([A-Z_][A-Z0-9_]{1,})=(?:new |\{|\[)',src)))
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 ok=[]
 for i in range(0,len(names),60):
  r=E("(()=>{const __o=[];%s;return __o})()"%''.join("try{const v=%s;if(v&&(typeof v==='object'))__o.push('%s')}catch(e){}"%(n,n) for n in names[i:i+60]));ok+=r
 print(len(names),len(ok))
 pg.evaluate("1")
 r=E("""(()=>{const G={%s};const out=[];
 const K={職業:Object.keys(JOBS),技:Object.keys(SK).filter(k=>Object.values(JOBS).some(j=>j.skills.includes(k))),敵:Object.keys(MOBS),地図:Object.keys(MAPS),品:Object.keys(USE),ペット:Object.keys(PETS),人:Object.keys(NPCL),椅子:Object.keys(CHAIRS)};
 for(const n in G){let v=G[n],h;try{h=v instanceof Map||v instanceof Set?new Set([...v.keys()]):new Set(Object.keys(v))}catch(e){continue}if(Array.isArray(v))h=new Set(v.filter(x=>typeof x==='string'));if(h.size<4)continue;
  for(const t in K){const L=K[t],m=L.filter(x=>!h.has(x));const c=L.length-m.length;if(c>=Math.max(4,h.size*.6)&&m.length)out.push(n+' '+t+' '+c+'/'+L.length+' ない: '+m.slice(0,14).join(' ')+(m.length>14?' …':''))}}
 return out})()"""%','.join(ok))
 print('\n'.join(r))
