import sys,json,subprocess,os,base64;sys.path.insert(0,'/tmp')
from spd import *
TEST=len(sys.argv)>1 and sys.argv[1]=='test';O='/tmp/promo';os.makedirs(O,exist_ok=True)
G=json.load(open('/tmp/gm.json.g'));BT=60/140;fr=lambda b:round(b*BT*30)
s=open('hunt.py').read();a=s.index('E("OPT.se=.8');b0=s.index("  ff=subprocess");HOOK='\n'.join(l[2:] if l.startswith('  ') else l for l in s[a:b0].split('\n'))
URL='richika317.github.io/rogue-ascent-online'
CSS="""#ov{position:fixed;inset:0;z-index:99999;pointer-events:none;overflow:hidden;font-family:'Noto Serif CJK JP','Noto Serif JP',serif}
#ov .bg{position:absolute;inset:0;background-size:cover;background-position:center}
#ov .cp{position:absolute;left:0;right:0;bottom:44px;text-align:center;font-weight:900;font-size:56px;line-height:1.15;color:#fff;-webkit-text-stroke:10px #1a1034;paint-order:stroke fill;letter-spacing:2px}
#ov .cp small{display:block;font-size:27px;color:#ffe08a;-webkit-text-stroke:7px #1a1034;margin-top:6px;letter-spacing:1px}
#ov .fl{position:absolute;inset:0;background:#fff}
#ov .bar{position:absolute;left:0;right:0;height:46px;background:#0e0820}
#ov .tl{position:absolute;left:0;right:0;top:206px;text-align:center;font-weight:900;font-size:104px;color:#f4f0ff;-webkit-text-stroke:14px #243a8a;paint-order:stroke fill;letter-spacing:4px}
#ov .tl small{display:block;font-size:34px;letter-spacing:16px;-webkit-text-stroke:8px #243a8a;color:#fff}
#ov .ur{position:absolute;left:50%;top:470px;transform:translateX(-50%);padding:14px 34px;border-radius:16px;background:rgba(34,18,72,.92);border:3px solid #ffe08a;color:#fff;font:800 30px 'Noto Sans CJK JP',sans-serif;white-space:nowrap;text-align:center}
#ov .ur b{color:#ffe08a}#ov .cr{position:absolute;right:16px;bottom:10px;font:600 15px 'Noto Sans CJK JP',sans-serif;color:#fff;text-shadow:0 0 5px #000,0 0 3px #000}
#ov canvas{position:absolute;image-rendering:auto}#ov .nm{position:absolute;text-align:center;font:800 17px 'Noto Sans CJK JP',sans-serif;color:#fff;-webkit-text-stroke:5px #1a1034;paint-order:stroke fill;white-space:nowrap}"""
with sync_playwright() as pw:
  b=pw.chromium.launch(args=['--no-sandbox']) if False else None
  b,pg=start(pw,1280,720)
  pg.add_style_tag(content="#lgp,#tvr,#scrT h1,#tver{visibility:hidden!important}");pg.wait_for_timeout(800);TB='data:image/png;base64,'+base64.b64encode(pg.screenshot()).decode()
  pg.add_style_tag(content="#lgp,#tvr,#tver{visibility:visible!important}")
  enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);pg.set_viewport_size({'width':1280,'height':720});init(E);pg.wait_for_timeout(300)
  exec(HOOK)
  pg.add_style_tag(content=CSS);pg.evaluate("""tb=>{const d=document.createElement('div');d.id='ov';document.body.append(d);window.__tb=tb;const c=[...document.querySelectorAll('canvas')].sort((a,b)=>b.width*b.height-a.width*a.height)[0];window.__keep=new Set([d]);let e=c;while(e){__keep.add(e);e=e.parentElement}
   const h=n=>{for(const x of n.children){if(x===d||x===c||/^(SCRIPT|STYLE)$/.test(x.tagName))continue;if(__keep.has(x)){if(x!==document.body)h(x)}else if(x.tagName!=='CANVAS')x.style.setProperty('visibility','hidden','important')}};h(document.body)}""",TB)
  E("popText=()=>{};toast=()=>{};slog=()=>{};PET.on=null;PET.s.active=null;OPT.shake=1;{const f=popDmg;let n=0;popDmg=(...a)=>{if(a[4]&&a[4].d&&(n++%6))return;return f(...a)}}0")
  LK=[('#ff9ac8',1,0),('#8a6ae0',2,1),('#e8a04a',3,2),('#e8e8f4',4,4),('#e8c86a',0,3),('#c83a4a',5,0),('#2a2a3a',0,4),('#5a7ae0',7,3),('#fff0c0',6,0),('#6a9a4a',4,2),('#7ad0a0',1,1)]
  st_={'n':0};ff=None if TEST else subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p',O+'/v.mp4'],stdin=subprocess.PIPE)
  def ov(h):pg.evaluate("h=>{document.getElementById('ov').innerHTML=h}",h)
  def shot(i,n,tag):
    if TEST:
      if i in(n//4,n*3//4):pg.screenshot(path=f'{O}/{tag}_{i:03d}.jpg',type='jpeg',quality=80)
    else:ff.stdin.write(pg.screenshot(type='jpeg',quality=93))
  def clip(tag,B0,B1,step,html):
    n=fr(B1)-fr(B0)
    for i in range(n):
      E("window.__fr=%d;window.__fs=performance.now();0"%st_['n']);step(i,n);ov(html(i/n,i));shot(i,n,tag);st_['n']+=1
    print(tag,st_['n'],pg.errs[:1],flush=True)
  tick=lambda *_:E("P.god=9;P.hp=P.mhp;P.mp=P.mmp;__tick(33);0")
  pop=lambda i:1+max(0,.45*(1-i/5))if i<5 else 1
  cap=lambda t,s,i:f'<div class="cp" style="transform:scale({pop(i):.3f});opacity:{min(1,(i+1)/3):.2f}">{t}<small>{s}</small></div>'
  flash=lambda i,o=.75:f'<div class="fl" style="opacity:{max(0,o*(1-i/5)):.2f}"></div>' if i<5 else ''
  BG=f'<div class="bg" style="background-image:url({TB})'
  def look(j,k=0):
    h,hs,fc=LK[k%len(LK)];E("P.look={...P.look,hair:'%s',hs:%d,fc:%d};0"%(h,hs,fc))
  def gear(j,mp,k,lv=995):
    look(j,k);E("__prep('%s',1000,'%s');bossT=1200;bossClear=0;0"%(j,mp));pg.evaluate("g=>{window.__g=g}",G['995'+j]);E("P.eq=__g;derive();P.hp=P.mhp;P.mp=P.mmp;keys.left=keys.right=keys.up=keys.down=0;keys['mc:0']=0;0")
  # 1 タイトル
  pg.evaluate("tb=>{const s=document.createElement('style');s.textContent='#ov .bg{background-image:url('+tb+')}';document.head.append(s)}",TB);BG='<div class="bg" style="'
  def t1(k,i):
    o=min(1,i/14);z=1.18-.12*k;w=max(0,1-i/20)
    return BG+f'transform:scale({z:.4f})"></div><div class="tl" style="opacity:{min(1,max(0,(i-8)/10)):.2f};transform:scale({1+.25*max(0,1-(i-8)/14)**2 if i>8 else 1.25:.3f})">ローグ・アセント<small>ONLINE</small></div>'+f'<div class="fl" style="background:#0e0820;opacity:{1-o:.2f}"></div>'+(f'<div class="cp" style="opacity:{min(1,(i-58)/6):.2f};font-size:38px">ブラウザですぐ遊べる、横スクロールオンラインRPG</div>' if i>58 else '')
  clip('1title',0,8,lambda i,n:None,t1)
  # 2 世界
  W=[('aurora','nin10',330,1),('cloudgarden','sei10',1500,1),('bloodrose','gek10',2100,1),('crystalpalace','gin10',1200,1)]
  for q,(m,j,x,d) in enumerate(W):
    gear(j,m,q);E("P.x=%d;P.y=M.ground;P.ground=true;for(let i=0;i<50;i++)__tick(33);0"%x)
    def go(i,n):
      E("keys.right=1;if(%d===6||%d===15){pressed.jump=1}"%(i,i));tick()
    nm=E("M.name");clip('2w%d'%q,8+q*2,10+q*2,go,lambda k,i,q=q,nm=nm:flash(i,.5)+cap('広がる世界を、冒険しよう',nm,i if q==0 else 9));E("keys.right=0;0")
  # 3 狩り
  H=[('ryu10','dawnhill','爽快に、なぎはらえ'),('yume10','sanctum','爽快に、なぎはらえ'),('nin10','paperfield','マクロで、一気に'),('kikai10','shadowchapel','マクロで、一気に')]
  for q,(j,m,t) in enumerate(H):
    gear(j,m,q+4);S=lambda *_:E("__step();P.god=9;P.hp=P.mhp;__tick(33)")
    for i in range(50):S()
    n1=E("JOBS[lineage(P.job)[2]].name");clip('3h%d'%q,16+q*4,20+q*4,S,lambda k,i,q=q,t=t,n1=n1:flash(i,.6)+cap(t,n1,i if q in(0,2) else 9));E("keys['mc:0']=0;keys.left=keys.right=keys.up=keys.down=0;0")
  # 4 職業
  J=json.loads(E("JSON.stringify(Object.keys(JOBS).filter(j=>JOBS[j].tier===10).map(e=>[e,JOBS[lineage(e)[2]].name]))"))
  pg.evaluate("L=>{window.__jc=[]}",J)
  for q,(e,nm) in enumerate(J):
    h,hs,fc=LK[q%len(LK)]
    E("(()=>{const c=document.createElement('canvas');c.width=300;c.height=330;const x=c.getContext('2d');const lk=lookOf('%s',{...P.look,hair:'%s',hs:%d,fc:%d},jbEv('%s'));swapCtx(x,()=>{x.translate(140,308);x.scale(2.9,2.9);drawChibi(0,0,1,'stand',0,lk,1,'pj%d')});__jc.push(c.toDataURL())})()"%(e,h,hs,fc,e,q))
  U=pg.evaluate("()=>window.__jc")
  pg.evaluate("U=>{const s=document.createElement('style');s.textContent=U.map((u,i)=>'#ov .j'+i+'{background:url('+u+') center/contain no-repeat}').join('');document.head.append(s)}",U)
  def jb(k,i):
    h=BG+f'filter:brightness(.62) saturate(1.2);transform:scale({1.1+.05*k:.3f})"></div>'
    for q,(e,nm) in enumerate(J):
      r=q//10;c=q%10;cnt=10 if r==0 else 9;x=640+(c-(cnt-1)/2)*122;y=52+r*238;t=i-q*2.1
      if t<0:continue
      y+=-40*max(0,1-t/5)**2;bob=__import__('math').sin((i+q*3)*.26)*3
      h+=f'<div class="j{q}" style="position:absolute;left:{x-76:.0f}px;top:{y+bob:.0f}px;width:152px;height:167px;opacity:{min(1,t/3):.2f}"></div><div class="nm" style="left:{x-90:.0f}px;width:180px;top:{y+172:.0f}px;opacity:{min(1,t/3):.2f};font-size:{13 if len(nm)>7 else 17}px">{nm}</div>'
    return h+flash(i,.6)+cap(f'{len(J)}の職業。10次転職まで','なりたい自分を、えらぼう',i)
  clip('4jobs',32,40,lambda i,n:None,jb)
  # 5 ボス
  R=[('queenhall','fiore','kikai10','h'),('embernest','ignid','muk10','b'),('lightcourt','seraphiel','gek10','b'),('endthrone','ordia','ank10','b'),('firstpage','arche','nin10','u')]
  for q,(rm,bt,j,ky) in enumerate(R):
    gear(j,rm,q+2);E("for(let i=0;i<150;i++){P.god=9;P.hp=P.mhp;__tick(33)}0")
    E("window.__m=mobs.find(m=>m.type==='%s');__m.hp=__m.mhp=1e15;__m.y=M.ground;__m.x=Math.max(500,Math.min(M.w-500,M.w/2));P.x=__m.x-300;P.y=M.ground;P.dir=1;P.ground=true;__m.bT=99;P.cd={};fx=[];texts=[];for(let i=0;i<6;i++)__tick(33);0"%bt)
    bs=json.loads(E("JSON.stringify(BSET['%s']||[])"%bt));ul=E("JOBS[P.job].skills.find(k=>SK[k].ult)")
    def bo(i,n,q=q,bs=bs,ul=ul):
      if i==0 and bs:E("try{__m.cast=runAtk(__m,'%s',P.uid,P.x,P.y,%d,0,1)}catch(e){}__m.bT=99;0"%([x for x in bs if x not in('out','safe','blink')]or bs)[q%2 if len(bs)>2 else 0:][:1][0]+'') if False else E("try{__m.cast=runAtk(__m,'%s',P.uid,P.x,P.y,%d,0,1)}catch(e){}__m.bT=99;0"%(([x for x in bs if x not in('out','safe','blink')]or bs)[0],70+q))
      if q==4:
        if i==14:E("P.actT=0;P.cd={};useSkill('%s');0"%ul)
      elif i in(20,30,40):
        k=[x for x in json.loads(E("JSON.stringify(macPick('b'))"))][(i-20)//10];E("P.actT=0;P.cd={};P.mp=P.mmp;useSkill('%s');0"%k)
      E("P.knock=0;P.dir=__m.x>P.x?1:-1;0");tick()
    nm=E("__m.d.name");clip('5b%d'%q,40+q*4,44+q*4,bo,lambda k,i,q=q,nm=nm:flash(i,.7)+cap('待ちうける、巨大なボス' if q<4 else '奥義で、世界を変えろ',nm,i if q in(0,4) else 9));E("keys['mc:0']=0;SUMS=[];0")
  # 6 おわり
  def en(k,i):
    return BG+f'transform:scale({1.06+.05*k:.4f})"></div><div class="tl" style="transform:scale({pop(i):.3f})">ローグ・アセント<small>ONLINE</small></div>'+(f'<div class="ur" style="opacity:{min(1,(i-12)/6):.2f}">ブラウザで<b>今すぐ</b>遊べる　アプリ版もあります<br><span style="font-size:25px">{URL}</span></div>' if i>12 else '')+'<div class="cr">効果音：elevenlabs.io</div>'+flash(i,1)+(f'<div class="fl" style="background:#0e0820;opacity:{(i-128)/12:.2f}"></div>' if i>128 else '')
  clip('6end',60,71,lambda i,n:None,en)
  if TEST:sys.exit()
  ff.stdin.close();ff.wait();n0=st_['n'];out=O+'/v.mp4'
  c=s.index("  w=pg.evaluate");d=s.index("  subprocess.run",c);exec('\n'.join(l[2:] for l in s[c:d].split('\n')))
  T=n0/30;ST=.3947+336*BT
  subprocess.run(['ffmpeg','-y','-loglevel','error','-i',out,'-f','s16le','-ar','44100','-ac','2','-i',out+'.pcm','-ss',f'{ST:.4f}','-i','/home/claude/rogue-ascent-online/audio/boss.mp3','-filter_complex',f'[1:a]volume=.5[s];[2:a]atrim=0:{T},asetpts=N/SR/TB,volume=1.0,afade=t=in:d=.05,afade=t=out:st={T-.9:.2f}:d=.9[m];[s][m]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-15:TP=-1.2:LRA=9[a]','-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','44100','-t',f'{T}','-movflags','+faststart',O+'/promo.mp4'],check=True)
