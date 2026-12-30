# こわれたセーブ・古いセーブ・保存できないブラウザでも開けるか
import sys,json,copy;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/google-chrome')
 cx=b.new_context(viewport={'width':1280,'height':720});pg=cx.new_page();er=[];pg.on('pageerror',lambda e:er.append((str(e)+' '+(e.stack or ''))[:260]));pg.errs=er
 pg.goto('http://localhost:8765/dbg.html');pg.wait_for_timeout(1000);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 base=json.loads(E("(()=>{P.lv=300;P.job='kensei';derive();persist();return JSON.stringify(save)})()"))
 def T(nm,raw):
  er.clear();pg.goto('http://localhost:8765/version.json');pg.evaluate("s=>localStorage.setItem('ra_chars',s)",raw);pg.goto('http://localhost:8765/dbg.html');pg.wait_for_timeout(700)
  try:
   n=E("CH.list.length")
   if n:E("startTitle(1);selSlot=0;enterGame();0");pg.wait_for_timeout(500);E("for(const w of ['stat','skw','eqw','invw','petw','questw','macw','infow','keyw']){openWin(w)};closeAll();0")
   print(nm,'人数',n,'遊べる',E("playing"),E("playing?P.lv+' '+P.job+' '+mapId+' '+P.hp:''"),er[:2])
  except Exception as e:print(nm,'EX',str(e)[:200],er[:2])
 def C(f):
  c=copy.deepcopy(base);f(c);return json.dumps({'list':[c],'cur':0})
 T('ふつう',C(lambda c:0));T('文字がこわれた','{"list":[{');T('空','null');T('配列でない','{"list":5}')
 for k in ['pet','qs','mac','chair','uid','party','pouch','eq','keys','look','st','sk','bhp','ap','sp','iid','kv','exp','gold','x','map']:T('ない:'+k,C(lambda c:c.pop(k,None)))
 T('変な地図',C(lambda c:c.update(map='xxx')));T('変な技',C(lambda c:c['sk'].update(zzz=5)));T('変な品',C(lambda c:c['pouch']['use'].__setitem__(5,{'cat':'use','id':'nai','n':3})));T('変な素材',C(lambda c:c['pouch']['etc'].__setitem__(5,{'cat':'etc','id':'nai','n':3})));T('変な椅子',C(lambda c:c['pouch']['chair'].__setitem__(5,{'cat':'chair','id':'nai','n':1})));T('変な装備',C(lambda c:c['pouch']['eq'].__setitem__(5,{'cat':'eq','id':999,'slot':'nai','lv':1,'r':0,'name':'?'})))
 T('変なキー',C(lambda c:c['keys'].update(KeyF='sk:nai',KeyG='it:nai',KeyH='mc:99')));T('お金NaN',C(lambda c:c.update(gold=None,exp=None)));T('変なペット',C(lambda c:c.update(pet={'owned':['nai'],'active':'nai'})))
 pg.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw new Error('SecurityError')}})");er.clear();pg.goto('http://localhost:8765/dbg.html');pg.wait_for_timeout(1500);print('保存できない',pg.evaluate("typeof __e"),er[:3])
