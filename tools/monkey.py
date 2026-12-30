# でたらめ操作テスト： monkey.py 秒 種 pc|yoko|tate  画面のボタン・枠・キーをでたらめに触って、エラーと数字のこわれを探す
import sys,random,time;sys.path.insert(0,'/tmp')
from base import *
sec=int(sys.argv[1]);random.seed(int(sys.argv[2]));m=sys.argv[3] if len(sys.argv)>3 else 'pc'
W={'pc':(1280,720),'yoko':(844,390),'tate':(390,844)}[m]
KEYS=['i','e','k','q','m','p','o','l','g','b','n','j','u','t','y','v','c','x','z','a','s','d','f','h','1','2','3','4','5','6','Escape','Enter','ArrowLeft','ArrowRight','ArrowUp','ArrowDown',' ','Alt','Control','Shift','Insert','Home','PageUp','Delete','End','PageDown','F1','Tab']
CHK="""(()=>{const b=[];const f=(n,v)=>{if(typeof v!=='number'||!isFinite(v))b.push(n+'='+v)};
f('gold',P.gold);f('hp',P.hp);f('mp',P.mp);f('mhp',P.mhp);f('mmp',P.mmp);f('exp',P.exp);f('lv',P.lv);f('x',P.x);f('y',P.y);
if(P.gold<0)b.push('gold<0');if(P.y>(M.h||1e9)+400)b.push('fell '+P.y);if(P.x<-60||P.x>M.w+60)b.push('outside '+P.x);
const ids={};for(const it of [...Object.values(P.eq),...P.pouch.eq].filter(Boolean)){if(ids[it.id])b.push('dup id '+it.id+' '+it.name);ids[it.id]=1}
for(const t in P.pouch)for(const it of P.pouch[t])if(it){if(it.cat!==t)b.push('cat '+t+' '+JSON.stringify(it).slice(0,60));if(t!=='eq'&&!(it.n>0||t==='chair'))b.push('n '+t+' '+JSON.stringify(it).slice(0,60))}
const tx=document.body.innerText;const k=tx.match(/.{0,20}(undefined|NaN|\\[object|Infinity).{0,20}/);if(k)b.push('TEXT '+k[0]);
return b})()"""
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/google-chrome')
 cx=b.new_context(viewport={'width':W[0],'height':W[1]},has_touch=m!='pc',is_mobile=m!='pc');pg=cx.new_page();pg.errs=[]
 pg.on('pageerror',lambda e:pg.errs.append((str(e)+' '+(e.stack or '')[:300]).replace('\n',' ')));pg.on('dialog',lambda d:d.dismiss())
 pg.goto('http://localhost:8765/dbg.html');pg.wait_for_timeout(1200);enter(pg)
 E=lambda c:pg.evaluate("c=>__e(c)",c)
 E("(()=>{P.lv=260;P.gold=5e9;for(const s of ['wpn','head','body','shoes','glove','ring','neck','cape','belt','ear'])for(let i=0;i<3;i++){try{addItem(makeItem(100+i*70,{slot:s,lv:100+i*70}))}catch(e){}}for(const k of Object.keys(USE).slice(0,18))try{addItem({cat:'use',id:k,n:30})}catch(e){};for(const k of Object.keys(MOBS).slice(0,14))addItem({cat:'etc',id:k,n:60});addItem({cat:'etc',id:'fdice',n:50});derive()})()")
 t0=time.time();seen=set();n=0;log=[]
 while time.time()-t0<sec:
  n+=1;r=random.random();a=''
  try:
   if r<.3:
    k=random.choice(KEYS);a='key '+k;pg.keyboard.down(k);pg.wait_for_timeout(random.choice([20,60,200]));pg.keyboard.up(k)
   elif r<.36:
    a='jump map';mp=E("(()=>{const L=Object.keys(MAPS);const k=L[Math.floor(Math.random()*L.length)];return k})()");a+=' '+mp
    E("(()=>{try{enterMap('%s',400)}catch(e){throw e}})()"%mp)
   elif r<.40:
    a='job';j=E("(()=>{const L=Object.keys(JOBS);const k=L[Math.floor(Math.random()*L.length)];P.job=k;P.lv=890;for(const s of JOBS[k].skills)P.sk&&(P.sk[s]=P.sk[s]||10);derive();return k})()");a+=' '+str(j)
   else:
    L=pg.evaluate("""()=>{const o=[];for(const e of document.querySelectorAll('button,.slot,.q,.sl,[data-i],[data-k],[data-tip],.tab,.chip,input,.wh,canvas')){const r=e.getBoundingClientRect();if(r.width<4||r.height<4||r.left<0||r.top<0||r.right>innerWidth||r.bottom>innerHeight)continue;const x=r.left+r.width/2,y=r.top+r.height/2,h=document.elementFromPoint(x,y);if(h&&(h===e||e.contains(h)))o.push([x,y,(e.id||e.className||e.tagName)+':'+(e.innerText||'').slice(0,14).replace(/\\n/g,' ')])}return o}""")
    L=[q for q in L if not any(s in q[2] for s in ['ログアウト','キャラ選択','タイトル'])] or [[W[0]/2,W[1]/2,'mid']]
    q=random.choice(L);a='on '+q[2]
    if r<.72:pg.mouse.click(q[0],q[1])
    elif r<.80:pg.mouse.dblclick(q[0],q[1])
    elif r<.88:pg.mouse.click(q[0],q[1],button='right')
    else:
     z=random.choice(L);a+=' drag to '+z[2];pg.mouse.move(q[0],q[1]);pg.mouse.down();pg.mouse.move((q[0]+z[0])/2,(q[1]+z[1])/2,steps=3);pg.mouse.move(z[0],z[1],steps=3);pg.mouse.up()
   pg.wait_for_timeout(30)
   if not E("playing"):
    log.append(a+' → 画面を出た');pg.goto('http://localhost:8765/dbg.html');pg.wait_for_timeout(1000);E('startTitle(1);0');pg.wait_for_timeout(700)
    try:pg.click('#sgo',timeout=1500)
    except Exception:enter(pg)
    pg.wait_for_timeout(1000)
   if n%4==0:
    for x in E(CHK):
     k=x[:40]
     if k not in seen:seen.add(k);print('NG',x[:200],'<-',' | '.join(log[-4:]),'|',a,flush=True)
  except Exception as e:
   k=str(e)[:90]
   if k not in seen:seen.add(k);print('EX',k.replace('\n',' '),'<-',a,flush=True)
  log.append(a)
  while pg.errs:
   x=pg.errs.pop(0);k=x[:70]
   if k not in seen:seen.add(k);print('ERR',x[:420],'<-',' | '.join(log[-4:]),flush=True)
 pg.screenshot(path=f'/tmp/monkey_{m}.png');print('終わり',m,n,'回')
