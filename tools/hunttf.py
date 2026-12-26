import sys,json,subprocess,os;sys.path.insert(0,'/tmp')
from spd import *
job,out=sys.argv[1],sys.argv[2];G=json.load(open(sys.argv[3]));SEC=int(sys.argv[4])
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c)
  pg.set_viewport_size({'width':1280,'height':720});init(E);pg.wait_for_timeout(300)
  E("OPT.se=.8;ac();0");pg.wait_for_timeout(9000);print('音',E("Object.keys(sfOk).length+'/'+SEF.length+' '+AC.state"),flush=True);pg.evaluate(CLK);pg.wait_for_timeout(200)
  E("""(()=>{window.__fr=0;window.__fs=-1e9;window.__ev=[];let lg=null;const g0=AC.createGain.bind(AC),b0=AC.createBufferSource.bind(AC);AC.createGain=()=>lg=g0();AC.createBufferSource=()=>{const s=b0(),g=lg,f=s.start.bind(s);s.start=(t,o)=>{const k=Object.keys(BUF).find(k=>BUF[k]===s.buffer);if(k&&performance.now()-__fs<=40)__ev.push([__fr/30+(performance.now()-__fs)/1000,k,s._d||(seMeas(k).off?g.__v||0:g.gain.value),s.playbackRate.value,o||0,s._d?1:0]);};return s};
   const sq=AC.createGain;AC.createGain=()=>{const g=sq(),l=g.gain.linearRampToValueAtTime.bind(g.gain);g.gain.linearRampToValueAtTime=(v,t)=>{g.__v=v;return l(v,t)};return g}})()""")

  ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','23','-preset','veryfast','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
  pg.add_style_tag(content='#chat,#chatw,.chatw{display:none!important}');pg.evaluate("()=>{const d=document.createElement('div');d.id='cap9';d.style.cssText='position:fixed;left:50%;top:18px;transform:translateX(-50%);z-index:9999;padding:8px 22px;border-radius:10px;background:rgba(20,12,40,.82);color:#fff;font:700 22px sans-serif;white-space:nowrap;border:2px solid #ffe08a';document.body.append(d)}")
  n0=0;E('__ev.length=0;0')
  for lv,mp in((130,'skygarden'),(495,'eclipsekeep'),(995,'dawnhill')):
    q=E("(()=>{const lin=lineage('%s');let q=lin[1];for(const j of lin)if(JOBS[j].tier&&JOBS[j].req<=%d)q=j;return q})()"%(job,lv))
    E("__prep('%s',%d,'%s')"%(q,lv,mp));pg.evaluate("g=>{window.__g=g}",G[str(lv)+job]);E("P.eq=__g;derive();P.hp=P.mhp;P.tfU=performance.now()+9e6;window.__h=P.mhp;0")
    n=E("JOBS[P.job].name+'・'+M.name");S="(()=>{const h=window.__h;__step();P.god=0;P.hp=h;__tick(33);if(P.hp<h-1)(window.__hit=window.__hit||[]).push(Math.round((h-P.hp)/P.mhp*100));if(P.hp<P.mhp*.36)P.hp=P.mhp;P.tfU=performance.now()+9e6;window.__h=P.hp})()"
    for i in range(45):E(S)
    k0=E("__hit=[];__k")
    for i in range(SEC*30):
      E('window.__fr=%d;window.__fs=performance.now();0'%n0);E(S)
      if i%6==0:pg.evaluate("t=>{document.getElementById('cap9').textContent=t}",f"Lv{lv} {n}　たおした数 {E('__k')-k0}")
      n0+=1;ff.stdin.write(pg.screenshot(type='jpeg',quality=88))
    print(lv,n,'撃破',E("__k")-k0,'被弾',E("JSON.stringify(__hit)"),flush=True)
    E("keys['mc:0']=0;keys.left=keys.right=0;0")
  ff.stdin.close();ff.wait()
  w=pg.evaluate("c=>__e(c)","""(async()=>{const T=%f,c=new OfflineAudioContext(2,Math.ceil(T*44100),44100),B=seBus(c);for(const[t0,k,v,r,o,d]of __ev){const g=c.createGain(),s=c.createBufferSource();const t=Math.max(0,t0);if(d){g.gain.setValueAtTime(v,t);g.gain.setValueAtTime(v,t+.03);g.gain.exponentialRampToValueAtTime(v*.02,t+.11)}else g.gain.value=v;g.connect(B||c.destination);s.buffer=BUF[k];s.playbackRate.value=r;s.connect(g);s.start(t,o)}const b=await c.startRendering(),n=b.length,A=[b.getChannelData(0),b.getChannelData(1)],q=new Int16Array(n*2);let m=0,R=0;for(let i=0;i<n;i++)for(let j=0;j<2;j++){m=Math.max(m,Math.abs(A[j][i]));R+=A[j][i]**2};const G=.92/Math.max(m,.2);for(let i=0;i<n;i++)for(let j=0;j<2;j++)q[i*2+j]=Math.max(-1,Math.min(1,A[j][i]*G))*32767;const u=new Uint8Array(q.buffer);let S='';for(let i=0;i<u.length;i+=32768)S+=String.fromCharCode(...u.subarray(i,i+32768));return JSON.stringify([m.toFixed(3)+' RMS'+(10*Math.log10(R/n/2)).toFixed(1)+'dB '+__ev.filter(e=>e[5]).length+'回の続きヒット',__ev.length,[...new Set(__ev.map(e=>e[1]))].join(),btoa(S)])})()"""%(n0/30+.5))
  import base64;m,ne,ks,d=json.loads(w);open(out+'.pcm','wb').write(base64.b64decode(d));print('最大',m,'音の数',ne,ks)
  subprocess.run(['ffmpeg','-y','-loglevel','error','-i',out,'-f','s16le','-ar','44100','-ac','2','-i',out+'.pcm','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out[:-4]+'_s.mp4'],check=True)
  print(pg.errs[:3])
