import sys,json,os,subprocess;sys.path.insert(0,'/tmp')
from base import *
MODE,A,N=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);TEST=len(sys.argv)>4;O='/home/claude/audit/bf';os.makedirs(O,exist_ok=True);FPS=24;MS=1000/FPS
W,H=1024,576
NM=dict(beam='光線',blink='瞬間移動でうしろへ',bloom='つぼみの爆発',charge='突進',collapse='世界の崩壊',combo='上下の連撃',cover='柱のかげへ',cross='十字の光',crush='押しつぶし',curtain='光の幕',feathers='羽根の雨',floorfire='燃える床',floorlaser='床のレーザー',flyby='飛びぬけ',gale='突風',gaze='まなざし',halves='左右の裁き',high='しゃがみでよける薙ぎ',highlaser='台の上のレーザー',hop='安全な台へ',icewave='氷の波',keepmove='立ち止まると凍る',lavarise='せり上がる溶岩',moonlit='月明かりの中へ',orbs='追いかける弾',out='まわりの爆発',pendulum='大鎌の振り子',pinwheel='回る光の腕',pull='引き寄せ',rain='上からの雨',redlight='赤い照明',rewind='巻き戻し',ring='輪の爆発',rollstar='転がる星',safe='安全地帯',scorch='光の柱',shadowself='追ってくる影',slam='たたきつけ',sweep='足ばらい',swords='剣の雨',tentacle='触手',tiles='床の点めつ',timestop='時間停止',verdict='順番の裁き',wave='衝撃波',wipe='全体攻撃',open='すき（なぐる時間）')
E9=['yume','rei','kikai','mugen','seijo','sei','muk','kon','gin','ten','gou','serei','shi','kai','gek','ryu','ank','hei']
CSS="#chat,#slog,#map,#bufs,#online,#menu,#hud,#stbox,#qs,#qbar,#exb,#pad,#updbar,#mnb{display:none!important}body *:not(canvas):not(:has(canvas)):not(#cap9):not(#cap9 *):not(#toast){visibility:hidden!important}#toast{visibility:visible!important}canvas{visibility:visible}#map,#map *{visibility:hidden!important}#cap9{position:fixed;left:24px;bottom:18px;z-index:99999;font:900 30px 'M PLUS Rounded 1c','Noto Sans CJK JP',sans-serif;color:#fff;-webkit-text-stroke:7px #14202e;paint-order:stroke fill;pointer-events:none}#cap9 small{display:block;font-size:20px;color:#ffe08a;margin-bottom:2px}"
B=json.load(open('/home/claude/audit/bosses.json'));F3={'ende','lucied','noxlia','azrei','xenovia','ordia','arche'};F2={'shadowking','fiore','vaisu','zephard','grimdo','velgr','ragnos','glaciera','selenea','retake','alva'}
TH={2:[.6],3:[.73,.405]}
if MODE=='forms':B=[b for b in B if b[0] in F2|F3]
B=[(i,b) for i,b in enumerate(B)][A::N]
with sync_playwright() as pw:
 br,pg=start(pw,W,H);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 pg.add_style_tag(content=CSS);pg.evaluate("document.body.insertAdjacentHTML('beforeend','<div id=cap9><small></small><span></span></div>')")
 cap=lambda a,b:pg.evaluate("([a,b])=>{cap9.children[0].textContent=a;cap9.children[1].textContent=b}",[a,b])
 pg.clock.install();pg.clock.pause_at(pg.evaluate('Date.now()')+300);ff=lambda n:[pg.clock.fast_forward(33) for _ in range(n)]
 E("PET.s.active=null;PET.on=null;window.__L=[];window.__f=-1;{const l={};sfx=(k,v=1,r=1)=>{if(__f<0)return;const n=performance.now();if(n-(l[k]||0)<45)return;l[k]=n;__L.push([__f,k,v,r])};wipeTick=()=>{}}0")
 for bi,(k,nm,lv,room,S) in B:
  fn=f'{O}/{MODE}_{bi:02d}'
  if os.path.exists(fn+'.mp4') and not TEST:continue
  e=E9[bi*5%18];mp=E("(%d?Object.keys(BROOMS).find(r=>(BROOMS[r].boss||BROOMS[r])==='%s'):null)||Object.keys(MAPS).find(m=>MAPS[m].spawns.some(s=>s[0]==='%s'))"%(room,k,k))
  E("(()=>{const e='%s'+(['ryu','ank','hei'].includes('%s')?'10':'10');const lin=lineage(e),lv=Math.min(1000,%d);let j=lin[1];for(const q of lin)if(JOBS[q].tier&&JOBS[q].req<=lv)j=q;P.job=j;P.lv=lv;P.sk={bash:1,airstep:1};for(const c of lin)if(JOBS[c].tier<=JOBS[j].tier)for(const k of JOBS[c].skills)P.sk[k]=SK[k].max;P.eq=trialSave(j).eq;P.bhp=9e6;P.bmp=9e6;P.name='りちか';derive();P.hp=P.mhp;P.mp=P.mmp;SUMS=[];DOMES=[];for(const k in PB)delete PB[k];if(%d)enterBoss(0,'%s');else{FB={};enterMap('%s',900)};window.__S=macPick('b').filter(k=>SK[k].m&&SK[k].t!=='mv'&&SK[k].t!=='summon').slice(0,5);OPT.dmg=%d;OPT.fxMe=%s})();0"%(e,e,lv+15,room,mp,mp,1 if MODE=='forms' else 0,'.42' if MODE=='forms' else '.24'))
  ff(110)
  E("window.__b=mobs.find(m=>m.type==='%s');mobs=[__b];mobs.forEach((m,i)=>m.uid=i);__b.dead=0;__b.dying=0;__b.y=surf(__b.pi).y;if(!%d){__b.x0=300;__b.x1=M.w-300}__b.x=Math.max(__b.x0,Math.min(__b.x1,%s));__b.HP=__b.mhp||__b.d.hp;__b.d={...__b.d};P.x=__b.x-230;P.y=M.ground;P.vy=0;P.ground=true;0"%(k,room,'900' if room else 'M.w*.5'))
  seg=[];L0=0
  if MODE=='forms':
   n=3 if k in F3 else 2;t=TH[n];seg=[(0,int(4.5*FPS))]+[(1+i,int(5.5*FPS)) for i in range(n-1)]+[(9,int(2.5*FPS))]
  else:seg=[(m,None) for m in S]+[('open',int(2.6*FPS))]+([('wipe',int(5.6*FPS))] if room else [])
  if TEST:seg=seg[:3]
  p=None if TEST else subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-vf','scale=out_range=tv,format=yuv420p','-c:v','libx264','-crf','23','-preset','veryfast','-pix_fmt','yuv420p',fn+'_.mp4'],stdin=subprocess.PIPE)
  G=0;E("__L.length=0;0");st=0;sk=0;hp=1
  for s,n in seg:
   if MODE=='forms':
    if s==0:cap(f'Lv.{lv}　{nm}','第一形態')
    if 1<=s<9:hp=TH[3 if k in F3 else 2][s-1]-.004
    if s==0 or 1<=s<9:E("window.__h=%f;0"%hp)
    if s==9:E("0")
   else:
    cap(f'Lv.{lv}　{nm}',NM.get(s,s));E("GZ=[];BZ=[];BO=[];waves=[];__b.tel=null;__b.opn=0;__b.bk=null;__b.hy=null;__b.hid=1;if(!%d)__b.x=M.w*.5;P.x=Math.max(60,Math.min(M.w-60,__b.x-240));P.y=M.ground;P.vy=0;0"%room)
    r=E("(()=>{const m=__b;window.__h=1;if('%s'==='wipe'){BATK.wipe(m);return 5}const r=runAtk(m,'%s',P.uid,P.x,P.y,%d,0,1);m.cast=r>20?2.6:r;return m.cast})()"%(s,s,1234+bi*7));n=n or int(max(1.8,min(8,(r or 2)+.5))*FPS)
   for f in range(n):
    if MODE=='forms' and s>=1 and f==int(.7*FPS) and s<9:cap(f'Lv.{lv}　{nm}',['','第二形態','最終形態'][s])
    if (G+f)%(10 if MODE=='forms' else 15)==0 and not(MODE=='forms' and (1<=s<9 and f<2.9*FPS or s<9 and f>n-.7*FPS)):E("P.cd={};P.actT=0;P.mp=P.mmp;P.dir=__b.x>P.x?1:-1;{const k=__S[%d%%__S.length];if(k&&!(P.y<M.ground-200))useSkill(k)}0"%sk);sk+=1
    if (G+f)%31==12:E("if(P.ground){P.vy=-JUMP;P.ground=false}0")
    E("window.__f=%d;P.god=9;P.hp=P.mhp;P.knock=0;__b.aggro=20;__b.dead=__b.dying=0;__b.pls=99;if(__b.d.room){myBD=__b.HP*(1-__h)}else __b.hp=__b.HP*__h;if(%d){__b.bT=99}else if(__b.cyT>7)__b.cyT=0;{const d=__b.x-P.x;if(Math.abs(d)>330)P.x+=Math.sign(d)*9;else if(Math.abs(d)<120)P.x-=Math.sign(d||1)*7;P.x=Math.max(40,Math.min(M.w-40,P.x))}0"%(G+f,MODE!='forms'));pg.clock.fast_forward(int((G+f+1)*MS)-int((G+f)*MS))
    if p:p.stdin.write(pg.screenshot(type='jpeg',quality=88))
    elif f in(int(n*.45),n-6):pg.screenshot(path=f"{O}/t_{MODE}_{bi:02d}_{seg.index((s,n)) if (s,n) in seg else NM.get(s,s)}_{f}.jpg",type='jpeg',quality=75)
   G+=n
  if p:
   p.stdin.close()
   if p.wait()==0:
    json.dump([G,FPS,E("__L")],open(fn+'.json','w'));os.rename(fn+'_.mp4',fn+'.mp4')
  print(bi,nm,mp,'%.0f秒'%(G/FPS),pg.errs[:2],flush=True);pg.errs.clear()
