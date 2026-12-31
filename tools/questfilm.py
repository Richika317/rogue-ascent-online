import sys,json,subprocess,os;sys.path.insert(0,'/tmp')
from spd import *
out=sys.argv[1];n0=0;G=json.load(open('/tmp/gx.json.g'))
with sync_playwright() as pw:
  b,pg=start(pw,f='dbgf.html');enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c)
  pg.set_viewport_size({'width':1280,'height':720});init(E);pg.wait_for_timeout(300);E("OPT.se=.8;ac();0");pg.wait_for_timeout(9000);print('音',E("Object.keys(sfOk).length+'/'+SEF.length+' '+AC.state"),flush=True);pg.evaluate(CLK);pg.wait_for_timeout(200)
  E("""(()=>{window.__fr=0;window.__fs=-1e9;window.__ev=[];let lg=null;const g0=AC.createGain.bind(AC),b0=AC.createBufferSource.bind(AC);AC.createGain=()=>lg=g0();AC.createBufferSource=()=>{const s=b0(),g=lg,f=s.start.bind(s);s.start=(t,o)=>{const k=Object.keys(BUF).find(k=>BUF[k]===s.buffer);if(k&&performance.now()-__fs<=60)__ev.push([__fr/20+(performance.now()-__fs)/1000,k,s._d||(seMeas(k).off?g.__v||0:g.gain.value),s.playbackRate.value,o||0,s._d?1:0]);};return s};
   const sq=AC.createGain;AC.createGain=()=>{const g=sq(),l=g.gain.linearRampToValueAtTime.bind(g.gain);g.gain.linearRampToValueAtTime=(v,t)=>{g.__v=v;return l(v,t)};return g}})()""")
  ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','20','-c:v','mjpeg','-i','-','-c:v','libx264','-vf','scale=960:-2','-crf','27','-preset','veryfast','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
  pg.add_style_tag(content='#chat,#chatw,.chatw{display:none!important}');pg.evaluate("()=>{const d=document.createElement('div');d.id='cap9';d.style.cssText='position:fixed;left:50%;top:18px;transform:translateX(-50%);z-index:9999;padding:8px 22px;border-radius:10px;background:rgba(20,12,40,.82);color:#fff;font:700 24px sans-serif;white-space:nowrap;border:2px solid #ffe08a;display:flex;align-items:center;gap:12px';document.body.append(d)}")
  n0=0;E('__ev.length=0;0')
  cap=lambda a,b='':pg.evaluate("([a,b])=>{document.getElementById('cap9').innerHTML=a+' <b style=\"color:#ffe08a\">'+b+'</b>'}",[a,b])
  def fr(n,step=''):
    global n0
    for i in range(n):
      E('window.__fr=%d;window.__fs=performance.now();%s;P.god=9;P.hp=P.mhp;__tick(50);0'%(n0,step));n0+=1;ff.stdin.write(pg.screenshot(type='jpeg',quality=80))
  E("gainExp=__gx;0") if E("typeof __gx")=='function' else None
  E("OPT.fxMe=1;P.qs={};P.lv=1;P.job='warrior';derive();P.hp=P.mhp;enterMap('town',1000);P.x=npcs.find(n=>n.id==='shop').x-330;for(let i=0;i<30;i++)__tick(33);0")
  cap('物語','白い手帳');E("keys.right=1;0");fr(24,"if(P.x>npcs.find(n=>n.id==='shop').x-46)keys.right=0");E("keys.right=0;talk(npcs.find(n=>n.id==='shop'));0");fr(30)
  for q in(38,42,40):
    E("{const B=$('dlg').querySelector('.bs .pri');B&&B.click()}0");fr(q)
  E("while(qSc){const B=$('dlg').querySelector('.bs .pri');B.click()}0")
  cap('道しるべ','行き先を矢印で案内');E("P.x=MAPS.town.portals.find(p=>p.to==='field1').x-520;keys.right=1;0");fr(34);E("keys.right=0;enterMap('field1',300);{const p=qwPts().find(p=>p[2]==='s');P.x=p[0]-300;P.y=p[1]-4;P.vy=0}for(let i=0;i<8;i++)__tick(33);0")
  cap('さがし物','うかびあがる文字');E("keys.right=1;0");fr(40,"{const p=qwPts().find(p=>p[2]==='s');if(!p||(qsS().f||[]).length)keys.right=0;else if(P.y>p[1]+20&&P.ground){P.x=p[0]-120;P.y=p[1]-4}}");E("keys.right=0;0")
  E("__prep('omo8',760,'sanctum');0");pg.evaluate("g=>{window.__g=g}",G['790omo10']);E("P.eq=__g;derive();P.hp=P.mhp;P.qs={_s:{c:9,b:4,k:{},f:[],e:0},_r:33};qDly();qDly().L.forEach((q,i)=>{if(i<3){q.d=1;q.c=q.n}});for(let i=0;i<30;i++)__tick(33);0")
  for t,nm in(('s','物語　12章'),('d','今日の依頼　毎日5つ'),('v','地図の調べもの　49か所')):
    cap('クエストの窓',nm);E("WIN.questw.body.dataset.tab='%s';if(isOpen('questw'))qwWin();else openWin('questw');0"%t);fr(46)
  E("closeWin('questw');{const v=qvG(mapId);for(const t of qKinds(mapId))v.k[t]=qvN(mapId);v.f=[0,1];qET=0;mapIn=-1e9}0")
  cap('調べもの','はぐれた強い敵');S="{const m=mobs.find(m=>m.d.qe&&!m.dead);if(m&&!m.dying){for(const q of mobs)if(q!==m&&Math.abs(q.x-m.x)<900){q.dead=1;q.resp=99}if(Math.abs(P.x-(m.x-190))>240){P.x=m.x-190;P.y=m.y}P.dir=1;if(__n===0)m.hp=m.mhp=m.hp*.16;if(__n++>26&&!(P.actT>0)){for(const k of['omo8b','omo8a','omo7a'])if(!(P.cd[k]>0)){useSkill(k);break}}}}"
  E("window.__n=0;P.mac=macClean([macPick('b')]);0");fr(16)
  for i in range(16):
    fr(14,S)
    if E("(P.qs._v.sanctum||{}).e")==1:break
  E("keys['mc:0']=0;0");fr(22);cap('調べもの','手帳に記録がふえる');E("P.cd={};qvG('sanctum').f=[0,1,2];qvChk('sanctum');0");fr(74)
  cap('今日の依頼','5つできたら宝箱');E("qDly().L.forEach(q=>{q.d=1});WIN.questw.body.dataset.tab='d';openWin('questw');{const b=WIN.questw.body.querySelector('.qwb');b.scrollTop=9e3}0");fr(26);E("qdBox();closeWin('questw');0");fr(70)
  cap('物語','話すと、返事をえらべる');E("P.lv=975;P.qs._s={c:11,b:6,k:{},f:[],e:0};enterMap('blanche',900);P.x=npcs.find(n=>n.id==='hajime').x-60;for(let i=0;i<20;i++)__tick(33);talk(npcs.find(n=>n.id==='hajime'));0");fr(30)
  for q in(36,44,44,36):
    E("{const B=$('dlg').querySelector('.bs .pri');B&&B.click()}0");fr(q)
  E("{const B=$('dlg').querySelector('.bs .pri');B&&B.click()}0");fr(50)
  ff.stdin.close();ff.wait()
  w=pg.evaluate("c=>__e(c)","""(async()=>{const T=%f,c=new OfflineAudioContext(2,Math.ceil(T*44100),44100),B=seBus(c);for(const[t0,k,v,r,o,d]of __ev){const g=c.createGain(),s=c.createBufferSource();const t=Math.max(0,t0);if(d){g.gain.setValueAtTime(v,t);g.gain.setValueAtTime(v,t+.03);g.gain.exponentialRampToValueAtTime(v*.02,t+.11)}else g.gain.value=v;g.connect(B||c.destination);s.buffer=BUF[k];s.playbackRate.value=r;s.connect(g);s.start(t,o)}const b=await c.startRendering(),n=b.length,A=[b.getChannelData(0),b.getChannelData(1)],q=new Int16Array(n*2);let m=0,R=0;for(let i=0;i<n;i++)for(let j=0;j<2;j++){m=Math.max(m,Math.abs(A[j][i]));R+=A[j][i]**2};const G=.92/Math.max(m,.2);for(let i=0;i<n;i++)for(let j=0;j<2;j++)q[i*2+j]=Math.max(-1,Math.min(1,A[j][i]*G))*32767;const u=new Uint8Array(q.buffer);let S='';for(let i=0;i<u.length;i+=32768)S+=String.fromCharCode(...u.subarray(i,i+32768));return JSON.stringify([m.toFixed(3)+' RMS'+(10*Math.log10(R/n/2)).toFixed(1)+'dB '+__ev.filter(e=>e[5]).length+'回の続きヒット',__ev.length,[...new Set(__ev.map(e=>e[1]))].join(),btoa(S)])})()"""%(n0/20+.5))
  import base64;m,ne,ks,d=json.loads(w);open(out+'.pcm','wb').write(base64.b64decode(d));print('最大',m,'音の数',ne,ks)
  subprocess.run(['ffmpeg','-y','-loglevel','error','-i',out,'-f','s16le','-ar','44100','-ac','2','-i',out+'.pcm','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out[:-4]+'_s.mp4'],check=True)
  print(pg.errs[:3])
