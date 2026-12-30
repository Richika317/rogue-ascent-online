# 画面の点検： uiscan.py [職業id] → /tmp/ui/<大きさ>_<窓>.png と、はみ出し・切れた文字・あやしい文字の一覧
import sys,json,os;sys.path.insert(0,'/tmp')
from playwright.sync_api import sync_playwright
JOB=sys.argv[1] if len(sys.argv)>1 else 'muk9'
SZ=[('pc',1280,720,0),('big',1920,1080,0),('low',1024,600,0),('yoko',844,390,1),('tate',390,844,1),('mini',667,375,1)]
if len(sys.argv)>2:SZ=[s for s in SZ if s[0] in sys.argv[2].split(',')]
CK=r'''(root)=>{const R=[],W=innerWidth,H=innerHeight,vis=e=>{const s=getComputedStyle(e);if(s.display==='none'||s.visibility==='hidden'||+s.opacity===0)return 0;const r=e.getBoundingClientRect();return r.width>0&&r.height>0};
const rr=root.getBoundingClientRect();if(rr.left<-1||rr.top<-1||rr.right>W+1||rr.bottom>H+1)R.push('窓が画面の外 '+[rr.left,rr.top,rr.right,rr.bottom].map(Math.round));
const nm=e=>(e.id?'#'+e.id:'')+(typeof e.className==='string'&&e.className?'.'+e.className.split(' ')[0]:'')+'<'+e.tagName.toLowerCase()+'>';
for(const e of root.querySelectorAll('*')){if(!vis(e))continue;const own=[...e.childNodes].filter(n=>n.nodeType===3&&n.textContent.trim()).map(n=>n.textContent.trim()).join(' ');
 if(own){if(/undefined|NaN|\[object|null|Infinity/.test(own))R.push('あやしい文字 '+nm(e)+' '+own.slice(0,60));const s=getComputedStyle(e),fs=parseFloat(s.fontSize);if(fs<8.6)R.push('小さすぎる文字 '+fs.toFixed(1)+' '+nm(e));
  if((s.overflowX==='hidden'||s.overflowX==='clip')&&e.scrollWidth>e.clientWidth+1)R.push('横に切れ '+nm(e)+' '+e.scrollWidth+'>'+e.clientWidth+' '+own.slice(0,40));
  if((s.overflowY==='hidden'||s.overflowY==='clip')&&e.scrollHeight>e.clientHeight+3)R.push('縦に切れ '+nm(e)+' '+e.scrollHeight+'>'+e.clientHeight+' '+own.slice(0,40));
  const g=document.createRange();g.selectNodeContents(e);const q=g.getBoundingClientRect();if(q.right>rr.right+2||q.left<rr.left-2){let p=e,sc=0;while(p&&p!==root.parentElement){const o=getComputedStyle(p).overflowX;if(o==='auto'||o==='scroll')sc=1;p=p.parentElement}if(!sc)R.push('窓からはみ出し '+nm(e)+' '+own.slice(0,40))}}
 if(e.tagName==='BUTTON'){const r=e.getBoundingClientRect();if(e.scrollWidth>e.clientWidth+2)R.push('ボタンの字がはみ出し '+nm(e)+' '+e.textContent.trim().slice(0,30))}}
return[...new Set(R)]}'''
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/google-chrome')
 for n,w,h,t in SZ:
  c=b.new_context(viewport={'width':w,'height':h},has_touch=bool(t),is_mobile=bool(t),device_scale_factor=1);pg=c.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)));pg.on('console',lambda m:er.append('C:'+m.text) if m.type=='error' and 'ERR_' not in m.text and 'Failed to load' not in m.text else None)
  pg.goto('http://localhost:8765/dbg.html');pg.wait_for_timeout(1800);W=pg.wait_for_timeout;E=lambda s:pg.evaluate("c=>__e(c)",s)
  out={}
  def chk(name,sel):
   try:
    h_=pg.query_selector(sel);r=h_.evaluate(CK) if h_ else ['なし '+sel]
   except Exception as e:r=['失敗 '+str(e)[:80]]
   pg.screenshot(path='/tmp/ui/%s_%s.png'%(n,name));
   if r:out[name]=r
  chk('title','#ttl');E('startTitle(1);0');W(600);chk('select','#ttl');pg.click('#snew');W(400);chk('new','#ttl');pg.fill('#nm','テスト');pg.click('#go');W(500)
  try:pg.click('#sgo',timeout=2000)
  except Exception:pass
  W(1200);E("P.job='%s';P.lv=890;P.god=1e9;P.sk={bash:1,airstep:1};for(const c of lineage(P.job))for(const k of JOBS[c].skills)P.sk[k]=SK[k].max;P.eq=trialSave(P.job).eq;P.gold=123456789012;P.bhp=9e5;P.bmp=9e5;fixSp();derive();P.hp=P.mhp;P.mp=P.mmp;P.inv=P.inv||[];0"%JOB)
  E("enterMap('town',900);closeAll();0");W(1500);chk('hud','body')
  for cat in ['char','item','last','sys','etc','play','set','world']:
   if pg.query_selector('[data-mt="%s"]'%cat):E("menuShow('%s');0"%cat);W(200);chk('menu_'+cat,'#mpop')
  E("menuClose();0")
  for k in E("Object.keys(WIN)"):
   try:E("closeAll();openWin('%s');0"%k)
   except Exception as e:out['開けない '+k]=[str(e)[:160]];continue
   W(260);ID='#'+E("WIN['%s'].el.id"%k);chk(k,ID)
   tabs=E("[...WIN['%s'].el.querySelectorAll('.tabs button,.tab,[data-tab],[data-t]')].map((e,i)=>{e.dataset.uiq=i;return e.textContent.trim()})"%k)
   if len(tabs)<14:
    for i in range(len(tabs)):
     try:
      q=pg.query_selector('%s [data-uiq="%d"]'%(ID,i))
      if not q:continue
      q.click(timeout=600);W(160);chk('%s_%d'%(k,i),ID);E("[...WIN['%s'].el.querySelectorAll('.tabs button,.tab,[data-tab],[data-t]')].forEach((e,i)=>e.dataset.uiq=i);0"%k)
     except Exception as e:pass
  E("closeAll();0")
  for q in E("NPCS?NPCS.map(n=>n.id):[]") if E("typeof NPCS!=='undefined'") else []:
   try:E("closeAll();talk(NPCS.find(n=>n.id==='%s'));0"%q);W(150);chk('npc_'+q,'#dlg') if E("$('dlg').style.display==='block'") else None
   except Exception as e:out['話せない '+q]=[str(e)[:160]]
  print('=====',n,w,h,'エラー',er[:6]);
  for k,v in out.items():print(' ',k);[print('     ',x) for x in v[:9]]
  c.close()
