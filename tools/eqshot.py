import sys,json,re;sys.path.insert(0,'/tmp')
from base import *
src=open('/home/claude/audit/film.py').read()
SETUP=eval(src[src.index('SETUP=')+6:src.index('\nCSS=')])
LK=eval(re.search(r"json\.dumps\((\[dict.*?\]\])?(\[dict.*)\)\)\)$",[l for l in src.split('\n') if '__LK=' in l][0]+'') .group(2)) if 0 else None
with sync_playwright() as pw:
 b,pg=start(pw,1280,720);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c);J,R=json.loads(E(SETUP));l=[x for x in src.split('\n') if '__LK=' in x][0].strip();exec(l)
 E("PET.s.active=null;PET.on=null;0")
 line=[x for x in src.split('\n') if "P.job=j;P.lv=899" in x][0].strip()
 out=[]
 for n in range(15):
  j,nm,*_=J[n];rm='endthrone';exec(line)
  E("(()=>{const lin=lineage(P.job);P.bhp=50;P.bmp=20;P.st={str:4,dex:4,int:4,vit:4};for(let l=2;l<=899;l++){const J=JOBS[jobAtLv(lin,l)];P.bhp+=J.hpL;P.bmp+=J.mpL;const a=J.auto||JOBS.beginner.auto;for(const k in a)P.st[k]+=a[k]}derive();P.hp=P.mhp;P.mp=P.mmp})();0")
  E("closeAll();openWin('eqw');0");pg.wait_for_timeout(450)
  h=pg.evaluate_handle("__e(`WIN.eqw.body.closest('.win')||WIN.eqw.body.parentElement`)").as_element();h.screenshot(path=f'/home/claude/audit/eqcard/w{n:02d}.png')
  out.append(json.loads(E(r"""JSON.stringify({n:JOBS[P.job].name,look:0,s:[['攻撃',useMag(P.job)?P.mag:P.atk],['防御',P.def],['HP',P.mhp],['MP',P.mmp]].map(a=>[a[0],Math.round(a[1]).toLocaleString()]).concat([['クリティカル',(P.cri*100).toFixed(1)+'%'],['回避',(P.eva*100).toFixed(1)+'%'],['戦闘力',fmtD(cpower(P))]]),mg:useMag(P.job)?1:0,
   it:['wpn','sub','head','body','bottom','shoulder','cape','glove','belt','shoes','face','eye','ear','ring1','ring2','ring3','ring4','neck1','neck2'].filter(s=>P.eq[s]).map(s=>{const i=P.eq[s],mu=eqMul(i),o=x=>OPT_N[x.k]+' +'+optV(x,i).toLocaleString()+(PCK(x.k)?'%':'');return{s:({wpn:'武器',sub:'サブ武器'})[s]||SLOTS[s]||SLOTS[s.replace(/\d/,'')]+s.slice(-1),n:itName(i),b:[['atk','物理攻撃'],['mag','魔法攻撃'],['def','防御'],['hp','HP'],['mp','MP']].filter(q=>i[q[0]]).map(q=>q[1]+' +'+Math.round(i[q[0]]*mu).toLocaleString()),o:(i.opt||[]).map(o),c:(i.cb||[]).map(o)}})})""")))
 json.dump(out,open('/home/claude/audit/eq.json','w'),ensure_ascii=False);print(json.dumps(out[0],ensure_ascii=False)[:2500],pg.errs)
