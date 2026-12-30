# 文字の点検：技・道具・NPC・クエスト・図鑑の説明に、あやしい文字がないか
import sys,json,re;sys.path.insert(0,'/tmp')
from base import *
BAD=re.compile(r'undefined|NaN|\[object|null|Infinity|\$\{|�|  +|。。|、、|（）|「」|\(\)')
with sync_playwright() as pw:
 b,pg=start(pw,1100,640);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c);out=[];T={}
 def add(k,t):
  T[k]=t;m=BAD.search(t)
  if m:out.append((k,m.group(),t[max(0,m.start()-24):m.end()+24]))
 J=json.loads(E("JSON.stringify(Object.keys(JOBS).map(j=>[j,JOBS[j].name,JOBS[j].desc||'',JOBS[j].skills]))"))
 for j,nm,de,S in J:
  add('職業 '+nm,nm+' '+de);E("P.job='%s';P.lv=1000;P.sk={bash:1,airstep:1};for(const x of lineage(P.job))for(const q of JOBS[x].skills)P.sk[q]=SK[q].max;derive();0"%j)
  for k in S:
   try:
    t=E("showTip('skill:%s',400,200);$('tip').innerText"%k);add('技 %s %s'%(nm,k),t);r=json.loads(E("(()=>{const r=$('tip').getBoundingClientRect();return JSON.stringify([r.left,r.top,r.right,r.bottom,innerWidth,innerHeight].map(Math.round))})()"))
    if r[0]<0 or r[1]<0 or r[2]>r[4] or r[3]>r[5]:out.append(('技 '+nm+' '+k,'画面の外',str(r)))
   except Exception as e:out.append((nm,k,str(e)[:160]))
 for u in E("Object.keys(USE)"):
  try:add('道具 '+u,E("showTip('use:%s',400,200);($('tip').innerText||'')+' '+USE['%s'].name+' '+(USE['%s'].desc||'')"%(u,u,u)))
  except Exception as e:out.append(('道具',u,str(e)[:120]))
 E("hideTip();0")
 for q in json.loads(E("JSON.stringify(QUESTS.map(q=>JSON.stringify(q)))")):add('クエスト',q.replace('null','').replace('  ',' '))
 n=0
 for m in E("Object.keys(MAPS)"):
  for i in range(E("(MAPS['%s'].npcs||[]).length"%m)):
   for job,lv in(('novice',5),('warrior',60),('muk9',1000)):
    try:
     t=E("closeAll();enterMap('%s',500);P.job=JOBS['%s']?'%s':Object.keys(JOBS)[0];P.lv=%d;derive();talk(npcs[%d]);[$('dlg').style.display==='block'?$('dlg').innerText:'',npcs[%d].name].join(' ')"%(m,job,job,lv,i,i));n+=1;add('NPC %s %s'%(m,i),t.replace('\n',' '))
     r=json.loads(E("(()=>{const e=$('dlg');if(e.style.display!=='block')return'[9,9,9,9,99,99]';const r=e.getBoundingClientRect();return JSON.stringify([r.left,r.top,r.right,r.bottom,innerWidth,innerHeight].map(Math.round))})()"))
     if r[0]<0 or r[1]<0 or r[2]>r[4] or r[3]>r[5]:out.append(('会話 %s %d %s'%(m,i,job),'画面の外',str(r)))
    except Exception as e:out.append(('NPC',m,str(e)[:160]))
 for m in json.loads(E("JSON.stringify(Object.entries(MAPS).map(([k,m])=>[k,m.name]))")):add('マップ '+m[0],str(m[1]))
 for m in json.loads(E("JSON.stringify(Object.entries(typeof MOBS!=='undefined'?MOBS:{}).map(([k,m])=>[k,m.name]))")):add('敵 '+m[0],str(m[1]))
 print('読んだ数',len(T),'会話',n,'エラー',pg.errs[:4]);seen=set()
 for o in out:
  k=(o[1],o[2][:40]);
  if k in seen:continue
  seen.add(k);print(o)
 json.dump(T,open('/tmp/texts.json','w'),ensure_ascii=False)
