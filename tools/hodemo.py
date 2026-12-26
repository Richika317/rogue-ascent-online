import sys,json,subprocess,os;sys.path.insert(0,'/tmp')
from spd import *
job,out=sys.argv[1],sys.argv[2];pre=job[:-2];G=json.load(open('/tmp/gx.json.g'))
with sync_playwright() as pw:
  b,pg=start(pw,f='dbgf.html');enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c)
  pg.set_viewport_size({'width':1280,'height':720});init(E);pg.wait_for_timeout(300);E("OPT.se=.8;ac();0");pg.wait_for_timeout(9000);print('音',E("Object.keys(sfOk).length+'/'+SEF.length+' '+AC.state"),flush=True);pg.evaluate(CLK);pg.wait_for_timeout(200)
  E("""(()=>{window.__fr=0;window.__fs=-1e9;window.__ev=[];let lg=null;const g0=AC.createGain.bind(AC),b0=AC.createBufferSource.bind(AC);AC.createGain=()=>lg=g0();AC.createBufferSource=()=>{const s=b0(),g=lg,f=s.start.bind(s);s.start=(t,o)=>{const k=Object.keys(BUF).find(k=>BUF[k]===s.buffer);if(k&&performance.now()-__fs<=60)__ev.push([__fr/30+(performance.now()-__fs)/1000,k,s._d||(seMeas(k).off?g.__v||0:g.gain.value),s.playbackRate.value,o||0,s._d?1:0]);};return s};
   const sq=AC.createGain;AC.createGain=()=>{const g=sq(),l=g.gain.linearRampToValueAtTime.bind(g.gain);g.gain.linearRampToValueAtTime=(v,t)=>{g.__v=v;return l(v,t)};return g}})()""")
  K=json.loads(E("JSON.stringify(lineage('%s').filter(j=>JOBS[j].tier>1).flatMap(j=>JOBS[j].skills.filter(k=>SK[k].t!=='pas').map(k=>[j,JOBS[j].tier,JOBS[j].name,k,SK[k].name,!!SK[k].ult,!!SK[k].u5,SK[k].t,!!SK[k].bs])))"%job))
  print(len(K),flush=True);ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-vf','crop=960:540:290:180','-crf','27','-preset','veryfast','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
  pg.add_style_tag(content='#chat,#chatw,.chatw{display:none!important}');pg.evaluate("()=>{const d=document.createElement('div');d.id='cap9';d.style.cssText='position:fixed;left:50%;top:18px;transform:translateX(-50%);z-index:9999;padding:8px 22px;border-radius:10px;background:rgba(20,12,40,.82);color:#fff;font:700 24px sans-serif;white-space:nowrap;border:2px solid #ffe08a;display:flex;align-items:center;gap:12px';document.body.append(d)}")
  n0=0;E('__ev.length=0;OPT.dmg=0;0')
  # 全身が入るくらいまで寄る
  def shot(nf,ms,cap):
    global n0
    pg.evaluate("t=>{document.getElementById('cap9').textContent=t}",cap)
    for i in range(nf):
      E("window.__fr=%d;window.__fs=performance.now();P.god=9;P.hp=P.mhp;__tick(%s);0"%(n0,ms));n0+=1;ff.stdin.write(pg.screenshot(type='jpeg',quality=85))
  def setup(q,lv,mp,n,gap,boss=0):
    E("__prep('%s',%d,'%s');for(let i=0;i<45;i++)__tick(33);0"%(q,lv,mp))
    E("""(()=>{P.x=Math.min(M.w-900,900);P.y=M.ground;P.vy=0;P.ground=true;P.dir=1;P.rope=null;P.knock=0;fx=[];texts=[];coins=[];drops=[];let i=0;const N=%d;for(const m of mobs){if(m.d.boss||i>=N){m.dead=1;m.resp=999;i+=m.d.boss?0:1;continue}m.x=P.x+230+i*%d;m.y=P.y;m.x0=m.x-3;m.x1=m.x+3;m.hp=m.mhp=1e15;m.dead=m.dying=0;m.aggro=0;i++}for(let i=0;i<8;i++)__tick(33);P.dir=1})()"""%(n,gap))
  pg.evaluate("()=>{const s=document.createElement('style');s.textContent='#hud,#mini,#minimap,.minimap{opacity:0!important}';document.head.append(s)}")
  setup('hou4',300,'skygarden',0,0);shot(60,33.34,'待っている時：体のまわりを ふよふよ')
  setup('hou4',300,'skygarden',1,0);shot(90,33.34,'4次 8機：動いて、止まって、うつ')
  shot(110,11,'スロー（3分の1の速さ）')
  setup('hou6',550,'skygarden',4,120);shot(100,33.34,'6次 12機：貫通して何体にも当たる')
  setup('hou10',1000,'dawnhill',5,130);shot(110,33.34,'10次 24機')
  ff.stdin.close();ff.wait()
  w=pg.evaluate("c=>__e(c)","""(async()=>{const T=%f,c=new OfflineAudioContext(2,Math.ceil(T*44100),44100),B=seBus(c);for(const[t0,k,v,r,o,d]of __ev){const g=c.createGain(),s=c.createBufferSource();const t=Math.max(0,t0);if(d){g.gain.setValueAtTime(v,t);g.gain.setValueAtTime(v,t+.03);g.gain.exponentialRampToValueAtTime(v*.02,t+.11)}else g.gain.value=v;g.connect(B||c.destination);s.buffer=BUF[k];s.playbackRate.value=r;s.connect(g);s.start(t,o)}const b=await c.startRendering(),n=b.length,A=[b.getChannelData(0),b.getChannelData(1)],q=new Int16Array(n*2);let m=0,R=0;for(let i=0;i<n;i++)for(let j=0;j<2;j++){m=Math.max(m,Math.abs(A[j][i]));R+=A[j][i]**2};const G=.92/Math.max(m,.2);for(let i=0;i<n;i++)for(let j=0;j<2;j++)q[i*2+j]=Math.max(-1,Math.min(1,A[j][i]*G))*32767;const u=new Uint8Array(q.buffer);let S='';for(let i=0;i<u.length;i+=32768)S+=String.fromCharCode(...u.subarray(i,i+32768));return JSON.stringify([m.toFixed(3)+' RMS'+(10*Math.log10(R/n/2)).toFixed(1)+'dB '+__ev.filter(e=>e[5]).length+'回の続きヒット',__ev.length,[...new Set(__ev.map(e=>e[1]))].join(),btoa(S)])})()"""%(n0/30+.5))
  import base64;m,ne,ks,d=json.loads(w);open(out+'.pcm','wb').write(base64.b64decode(d));print('最大',m,'音の数',ne,ks)
  subprocess.run(['ffmpeg','-y','-loglevel','error','-i',out,'-f','s16le','-ar','44100','-ac','2','-i',out+'.pcm','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out[:-4]+'_s.mp4'],check=True)
  print(pg.errs[:3])
