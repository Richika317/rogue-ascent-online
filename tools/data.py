import sys,json;sys.path.insert(0,'/tmp')
from base import *
JS=r"""(()=>{const o=[];const B=(...a)=>o.push(a.join(' '));
const spawnAt={};for(const m in MAPS)for(const s of MAPS[m].spawns||[])(spawnAt[s[0]]=spawnAt[s[0]]||[]).push(m);
for(const k in MOBS){const d=MOBS[k];if(d.exp>1&&!spawnAt[k])B('出ない敵',k,d.name,d.lv);for(const q of['hp','atk','exp','w','h'])if(!(d[q]>0)&&d.exp>1)B('敵の値',k,q,d[q]);if(d.exp>1&&!ETCN[k])B('素材名なし',k);if(d.exp>1&&!MOBD[k])B('絵のデータなし',k,d.name)}
for(const m in MAPS){for(const p of MAPS[m].portals||[]){if(!MAPS[p.to])B('行き先なし',m,p.to);else if(p.tx<0||p.tx>MAPS[p.to].w)B('到着点が外',m,p.to,p.tx,MAPS[p.to].w)}for(const s of MAPS[m].spawns||[])if(!MOBS[s[0]])B('敵なし',m,s[0]);for(const n of MAPS[m].npcs||[]){const id=n[0]||n.id;if(!(typeof NPCS!=='undefined'&&NPCS[id])&&!NPCL[id]&&!/ware|shop|salon/.test(id))B('NPCなし',m,id)}}
// 行けるマップ
const seen=new Set(['town']),Q=['town'];while(Q.length){for(const p of MAPS[Q.shift()].portals||[])if(!seen.has(p.to)){seen.add(p.to);Q.push(p.to)}}for(const m in MAPS)if(!seen.has(m)&&!MAPS[m].bossRoom)B('歩いて行けない',m,MAPS[m].name);
const ids={};for(const q of QUESTS){if(ids[q.id])B('クエストID重なり',q.id);ids[q.id]=1;for(const k in q.kill||{})if(!MOBS[k]||!spawnAt[k]&&!Object.keys(BROOMS).length)B('クエスト敵なし',q.id,k);for(const k in{...q.kill,...q.get})if(MOBS[k]&&MOBS[k].lv>q.lv+45)B('クエスト敵が強すぎ',q.id,q.name,q.lv,k,MOBS[k].lv);for(const k in q.get||{})if(!ETCN[k])B('クエスト品なし',q.id,k);let at=0;for(const m in MAPS)if((MAPS[m].npcs||[]).some(n=>(n[0]||n.id)===q.npc))at=1;if(!at)B('依頼人なし',q.id,q.npc);if(q.pre&&!QUESTS.some(x=>x.id===q.pre))B('前提なし',q.id,q.pre);for(const a of (q.rw&&q.rw.it)||[])if(!USE[a[0]]&&!ETCN[a[0]]&&!ETC[a[0]])B('報酬なし',q.id,a[0])}
for(const j in JOBS){const J=JOBS[j];if(J.from&&!JOBS[J.from])B('前職なし',j);for(const k of J.skills){const s=SK[k];if(!s){B('技なし',j,k);continue}if(s.pre&&!SK[s.pre])B('前提技なし',k);if(s.t!=='pas'&&!(s.mp>=0))B('MPなし',k,s.name,s.mp);if(!s.tip)B('説明なし',k);if(s.like&&!SK[s.like])B('like',k)}}
B('最大LvのSP',JSON.stringify(Object.keys(JOBS).filter(j=>JOBS[j].tier===9).map(j=>{P.job=j;P.lv=900;P.sk={bash:1,airstep:1};P.sps={};fixSp();return lineage(j).filter(x=>JOBS[x].tier).map(x=>{const t=JOBS[x].tier,n=JOBS[x].skills.reduce((a,k)=>a+SK[k].max-(SK[k].free?1:0),0);return P.sps[t]-n})}).map(a=>a.join())));
// MPの目安
const mp=[];for(const j in JOBS)for(const k of JOBS[j].skills){const s=SK[k];if(!isFinite(s.m??0)||!isFinite(s.cd??0)||!isFinite(s.r??0))B('数値',k)}
return [o,Object.keys(P),QUESTS[0],Object.entries(MAPS).slice(0,1)]})()"""
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);r=pg.evaluate('c=>__e(c)',JS);print('\n'.join(r[0])[:9000]);print(json.dumps(r[1:],ensure_ascii=False)[:2500]);print(pg.errs)
