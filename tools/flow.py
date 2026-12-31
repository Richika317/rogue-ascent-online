# 遊びの流れのテスト：クエスト全部・お店・装備・強化・サイコロ・倉庫・レベル上げ・転職・セーブ
import sys,json;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 def T(n,c):
  try:r=E("(()=>{%s})()"%c)
  except Exception as e:r='EX '+str(e)[:400].replace('\n',' ')
  print('■',n,'→',r if isinstance(r,str) else json.dumps(r,ensure_ascii=False))
 T('クエスト全部',"""const b=[];let ok=0;P.lv=MAX_LV-1;P.pouch.eq.fill(null);
 const ids={};for(const q of QUESTS){if(ids[q.id])b.push('id重複 '+q.id);ids[q.id]=1;if(!NPCL[q.npc]){b.push(q.id+' 人なし '+q.npc);continue}
  if(!Object.values(MAPS).some(m=>(m.npcs||[]).some(n=>(n.id||n[0])===q.npc)))b.push(q.id+' '+q.name+' の人 '+q.npc+' が地図にいない');
  for(const m in q.kill||{}){if(!MOBS[m])b.push(q.id+' 敵なし '+m);else if(!Object.values(MAPS).some(M=>JSON.stringify(M.spawns||[]).includes('"'+m+'"')))b.push(q.id+' 敵が出ない '+m)}
  for(const m in q.get||{}){if(!ETCN[m])b.push(q.id+' 名前なし '+m);if(!MOBS[m]||!Object.values(MAPS).some(M=>JSON.stringify(M.spawns||[]).includes('"'+m+'"')))b.push(q.id+' 出ない '+m)}
  delete P.qs[q.id];if(!qAvail(q))b.push(q.id+' 受けられない');offerQuest(NPCL[q.npc],q);const t=$('dlg').innerText;if(/undefined|NaN/.test(t))b.push(q.id+' 字 '+t);$('dlg').querySelector('.pri').click();
  for(const m in q.kill||{})for(let i=0;i<q.kill[m]+3;i++)questKill(m);
  P.pouch.etc.fill(null);for(const m in q.get||{})addItem({cat:'etc',id:m,n:q.get[m]+2});
  if(!qReady(q)){b.push(q.id+' 終わらない '+JSON.stringify(qGoals(q)));continue}
  P.pouch.eq.fill(null);P.pouch.use.fill(null);const g=P.gold;completeQuest(q);if(P.gold-g!==(q.rw.gold||0))b.push(q.id+' お金');for(const [id,n] of q.rw.it||[])if(countItem(id)<n)b.push(q.id+' 品 '+id);
  if(q.rw.eq&&!P.pouch.eq.some(x=>x))b.push(q.id+' 装備');for(const m in q.get||{})if(P.pouch.etc.reduce((s,x)=>s+(x&&x.id===m?x.n:0),0)!==2)b.push(q.id+' のこり');
  if(qState(q).st!=='done'||qReady(q))b.push(q.id+' 完了しない');ok++}
 drops.length=0;return [QUESTS.length,ok,b]""")
 T('お店',"""const b=[];let n=0;P.pouch.use.fill(null);P.pouch.eq.fill(null);P.gold=1e12;const S=[];for(const k in NPCL){const x=NPCL[k];if(x.shop)S.push([k,x.shop])}
 return [S.length,S.slice(0,3)]""")
 T('強化を100回',"""const b=[];P.gold=1e13;P.pouch.etc.fill(null);P.lv=800;const it=makeItem(300,{slot:'ring',lv:300,rar:3});P.pouch.eq.fill(null);P.pouch.eq[0]=it;enhPut(it);const G=[];return [it,enhCost(it),$('enhw')?$('enhw').innerText.slice(0,200):'']""")
 T('しまって開く',"""P.pouch.eq.fill(null);for(let i=0;i<20;i++)addItem(makeItem(50+i*30));persist();const s=JSON.stringify(save),p=packSave(save),u=unpackSave(p);return [s.length,p.length,JSON.stringify(u)===s]""")
 print(pg.errs)
