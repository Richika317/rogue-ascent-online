# 遊びの流れ2：転職を本物の会話で全系統・お店・倉庫・強化・サイコロ・死亡と復活・セーブして開きなおし
import sys,json;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 def T(n,c):
  try:r=E("(()=>{%s})()"%c)
  except Exception as e:r='EX '+str(e)[:500].replace('\n',' ')
  print('■',n,'→',(r if isinstance(r,str) else json.dumps(r,ensure_ascii=False))[:1500],flush=True);return r
 T('NPCの居場所',"""const on={};for(const k in MAPS)for(const n of MAPS[k].npcs||[])(on[n[0]]=on[n[0]]||[]).push(k);return [Object.keys(NPCL).filter(k=>!on[k]),Object.keys(on).filter(k=>!NPCL[k]),QUESTS.filter(q=>!on[q.npc]).map(q=>q.id)]""")
 L=E("(()=>Object.keys(JOBS).filter(j=>!Object.values(JOBS).some(k=>k.from===j)))()")
 bad=[];n=0
 for leaf in L:
  r=E("""(()=>{const b=[],C=lineage('%s').filter(x=>x!=='beginner').sort((a,c)=>JOBS[a].tier-JOBS[c].tier);P.job='beginner';P.lv=1;P.exp=0;P.sk={bash:1,airstep:1,tsukikusari:1};P.sps={};P.sp=0;P.bhp=50;P.bmp=20;P.st={str:4,dex:4,int:4,vit:4};
   for(const j of C){const J=JOBS[j];while(P.lv<J.req)gainExp(expNeed(P.lv));const base=NPCL[J.tc];if(!base){b.push(j+' 師匠なし');P.job=j;continue}
    const nn={id:J.tc,...base,x:P.x,y:P.y};talk(nn);const d=$('dlg'),bt=[...d.querySelectorAll('button')].find(x=>x.textContent===J.name+'になる');if(/undefined|NaN/.test(d.innerText))b.push(j+' 字');
    if(!bt){let ok=0;b.push(j+' 会話から転職できない: '+[...d.querySelectorAll('button')].map(x=>x.textContent).join('/'));P.job=j;fixSp();derive();continue}
    bt.click();if(P.job!==j)b.push(j+' ならない');if(/undefined|NaN/.test(d.innerText))b.push(j+' 字2 '+d.innerText.slice(-80));const r=d.getBoundingClientRect();if(r.bottom>innerHeight||r.top<0)b.push(j+' はみ出し '+Math.round(r.top)+','+Math.round(r.bottom));
    d.style.display='none';
    openWin('skw');const need=J.skills.reduce((a,s)=>a+(SK[s].max||20),0);let have=P.sps[J.tier];if(J.tier===10&&have<=0)b.push(j+' SPなし');renderSkill();closeWin('skw')}
   while(P.lv<MAX_LV)gainExp(expNeed(P.lv));const left={};for(const j of lineage('%s')){const J=JOBS[j];const need=J.skills.reduce((a,s)=>a+(SK[s].max||20)-(P.sk[s]||0),0);if(J.tier&&P.sps[J.tier]<need)left[J.tier]=need-P.sps[J.tier]}
   if(Object.keys(left).length)b.push('最大Lvで足りないSP '+JSON.stringify(left));return b})()"""%(leaf,leaf))
  n+=1
  if r:bad.append((leaf,r))
 print('■ 転職の会話',n,'系統 わるい所',len(bad));[print('  ',x) for x in bad[:12]]
 T('お店',"""const b=[];P.gold=1e13;P.pouch.use.fill(null);P.pouch.eq.fill(null);const c={};for(const m in MAPS)for(const x of MAPS[m].npcs||[])c[x[0]]=m;let n=0;
 for(const k of['item','chair']){SHOPK=k;for(const g of shopGoods()){const a=P.gold;if(g.chair){chairAsk(g);$('dlg').querySelector('.pri').click();if(P.gold!==a-g.price)b.push('椅子 '+g.chair)}else{buy(g,1);if(P.gold!==a-g.price)b.push((g.id||g.name)+' '+(a-P.gold)+'/'+g.price)}n++}}
 for(const m of new Set(Object.values(PETS).map(p=>p.at).filter(Boolean))){enterMap(m,400);SHOPK='pet';for(const g of shopGoods()){const a=P.gold;if(!g.own){buy(g,1);if(P.gold!==a-g.price)b.push(g.pet)}n++}}
 let s=0;for(const t in P.pouch)for(let i=0;i<P.pouch[t].length;i++)if(P.pouch[t][i]){const a=P.gold,x=P.pouch[t][i];sell(t,i);if(P.gold<=a&&P.pouch[t][i])b.push('売れない '+JSON.stringify(x).slice(0,90));s++}
 return [n,s,b,PET.s.owned.length,Object.keys(PETS).length]""")
 T('倉庫',"""localStorage.removeItem('ra_wh');enterMap('town',1500);talk({id:'ware',...NPCL.ware});for(const t in P.pouch)P.pouch[t].fill(null);for(let i=0;i<12;i++)addItem(makeItem(20+i*60));addItem({cat:'use',id:'pot',n:77});const S=()=>JSON.stringify(P.pouch.eq.filter(Boolean).map(({id,...x})=>x));const a=S(),b=[];for(let i=0;i<12;i++)whIn('eq',i);whIn('use',0);const q=$('dlg');return [P.pouch.eq.filter(Boolean).length,whGet().eq.filter(Boolean).length,a.length,(window.__a=a,1),document.body.innerText.includes('いくつ預けますか')]""")
 T('倉庫から出す',"""for(let i=0;i<12;i++)whOut('eq',i);const S=JSON.stringify(P.pouch.eq.filter(Boolean).map(({id,...x})=>x));closeAll();return [S===window.__a,whGet().eq.filter(Boolean).length]""")
 T('強化',"""P.gold=1e14;P.pouch.etc.fill(null);const st=Object.keys(ETCN).filter(k=>isStone({cat:'etc',id:k}));return [st,st.map(k=>ETCN[k])]""")
 T('死亡と復活',"""enterMap(Object.keys(MAPS).find(m=>MAPS[m].spawns&&MAPS[m].spawns.length&&!MAPS[m].bossRoom),500);P.hp=0;const e=P.exp;for(let i=0;i<30;i++)update(.05);const t=document.body.innerText.match(/.{0,30}(復活|町に戻|力つき).{0,40}/);return [t&&t[0],P.exp,e]""")
 pg.wait_for_timeout(500);pg.screenshot(path='/tmp/dead.png')
 T('復活',"""const m0=mapId;doRevive();return [m0,mapId,P.hp,P.mhp]""")
 a=E("(()=>{persist();return JSON.stringify(save)})()");pg.reload();pg.wait_for_timeout(1500);E('startTitle(1);0');pg.wait_for_timeout(900);pg.screenshot(path='/tmp/sel.png')
 pg.click('#sgo');pg.wait_for_timeout(1500);c=E("(()=>{persist();return JSON.stringify(save)})()");A=json.loads(a);C=json.loads(c);print('■ 開きなおし ちがい',[(k,str(A[k])[:120],str(C.get(k))[:120]) for k in A if A[k]!=C.get(k)])
 print(pg.errs)
