import sys,json,subprocess,os;sys.path.insert(0,'/tmp')
from spd import *
job,out=sys.argv[1],sys.argv[2];pre=job[:-2];G=json.load(open('/tmp/gx.json.g'))
with sync_playwright() as pw:
  b,pg=start(pw,f='dbgf.html');enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c)
  pg.set_viewport_size({'width':1280,'height':720});init(E);pg.wait_for_timeout(300);E("OPT.se=.8;ac();0");pg.wait_for_timeout(9000);print('音',E("Object.keys(sfOk).length+'/'+SEF.length+' '+AC.state"),flush=True);pg.evaluate(CLK);pg.wait_for_timeout(200)
  E("""(()=>{window.__fr=0;window.__fs=-1e9;window.__ev=[];let lg=null;const g0=AC.createGain.bind(AC),b0=AC.createBufferSource.bind(AC);AC.createGain=()=>lg=g0();AC.createBufferSource=()=>{const s=b0(),g=lg,f=s.start.bind(s);s.start=(t,o)=>{const k=Object.keys(BUF).find(k=>BUF[k]===s.buffer);if(k&&performance.now()-__fs<=60)__ev.push([__fr/30+(performance.now()-__fs)/1000,k,s._d||(seMeas(k).off?g.__v||0:g.gain.value),s.playbackRate.value,o||0,s._d?1:0]);};return s};
   const sq=AC.createGain;AC.createGain=()=>{const g=sq(),l=g.gain.linearRampToValueAtTime.bind(g.gain);g.gain.linearRampToValueAtTime=(v,t)=>{g.__v=v;return l(v,t)};return g}})()""")
  K=json.loads(E("JSON.stringify(lineage('%s').filter(j=>JOBS[j].tier>1).flatMap(j=>JOBS[j].skills.filter(k=>SK[k].t!=='pas').map(k=>[j,JOBS[j].tier,JOBS[j].name,k,SK[k].name,!!SK[k].ult,!!SK[k].u5,SK[k].t,!!SK[k].bs])))"%job))
  print(len(K),flush=True);ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-vf','scale=960:-2','-crf','27','-preset','veryfast','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
  pg.add_style_tag(content='#chat,#chatw,.chatw{display:none!important}');pg.evaluate("()=>{const d=document.createElement('div');d.id='cap9';d.style.cssText='position:fixed;left:50%;top:18px;transform:translateX(-50%);z-index:9999;padding:8px 22px;border-radius:10px;background:rgba(20,12,40,.82);color:#fff;font:700 24px sans-serif;white-space:nowrap;border:2px solid #ffe08a;display:flex;align-items:center;gap:12px';document.body.append(d)}")
  lin4=E("lineage('%s')[4]"%job);n0=0;E('__ev.length=0;0');cur=None;MP={2:'canyon',3:'skygarden',4:'clockcity',5:'eclipsekeep',6:'dragongrave',7:'shadowchapel',8:'sanctum',9:'lastgate',10:'dawnhill'}
  E("__prep('%s',300,'clockcity');for(let i=0;i<30;i++)__tick(33);0"%lin4)
  pg.evaluate("h=>{const d=document.createElement('div');d.id='int9';d.innerHTML=h;d.style.cssText='position:fixed;left:50%;top:46%;transform:translate(-50%,-50%);z-index:9998;width:620px;background:rgba(20,12,40,.9);border:2px solid #ffe08a;border-radius:14px;padding:18px 24px;color:#fff;font:600 18px sans-serif';document.body.append(d);d.querySelectorAll('.trx').forEach(e=>{e.style.fontSize='18px';e.style.background='none';e.querySelectorAll('i').forEach(i=>i.style.width='42px')})}",E("'<div style=\"font-size:34px;font-weight:800;color:#ffe08a;margin-bottom:8px\">'+JOBS[lineage('%s')[2]].name+'</div>'+trHtml('%s')"%(job,job)))
  pg.evaluate("()=>document.getElementById('int9').remove()")
  def scene(job,lv,mp,x,cap,plan,n):
    global n0
    E("__prep('%s',%d,'%s');for(let i=0;i<70;i++)__tick(33);{const B=window.__b&&mobs.find(m=>m.d.boss);for(const m of mobs)if(m===B){m.dead=m.dying=0;m.resp=0;m.hp=m.mhp=1e15;m.x=1750;m.y=M.ground;m.x0=1700;m.x1=1800}else if(m.d.boss||B){m.dead=1;m.resp=999}}{let i=0;for(const m of mobs){if(m.d.boss)continue;if(i<5){m.x=1030+i*85;m.y=M.ground;m.x0=m.x-9;m.x1=m.x+9;m.hp=m.mhp=1e15;m.dead=m.dying=0}else{m.dead=1;m.resp=999}i++}}P.x=%d;P.y=M.ground;P.vx=P.vy=0;P.ground=true;P.dir=1;P.rope=null;P.cd={};P.actT=0;for(let i=0;i<10;i++)__tick(33);0"%(job,lv,mp,x))
    pg.evaluate("a=>{document.getElementById('cap9').innerHTML=a}",cap)
    for i in range(n):
      ks,sk=plan(i)
      E("for(const k of['left','right','up','down'])keys[k]='%s'.includes(k)?1:0;window.__fr=%d;window.__fs=performance.now();P.god=9;P.mp=P.mmp;for(const s of '%s'.split(','))if(s)useSkill(s);__tick(33.334);0"%(ks,n0,sk));n0+=1;ff.stdin.write(pg.screenshot(type='jpeg',quality=82))
    E("keys.left=keys.right=keys.up=keys.down=0;0")
  W='<b style="color:#ffe08a">%s</b>'
  KK=lambda j,ty:E("JOBS['%s'].skills.find(k=>SK[k].t==='%s'&&!SK[k].ult&&!SK[k].bs)"%(j,ty))
  k=KK('kaitou','zone');nm=E("SK['%s'].name"%k);scene('kaitou',60,'skygarden',1155,'怪盗 2次　'+W%nm,lambda i:('',k if i in(6,34) else ''),64)
  k=KK('daikaitou','melee');nm=E("SK['%s'].name"%k);scene('daikaitou',130,'skygarden',1155,'怪盗 3次　'+W%nm,lambda i:('',k if i in(6,34) else ''),64)
  k=KK('daikaitou','zone');nm=E("SK['%s'].name"%k);scene('daikaitou',130,'skygarden',1155,'怪盗 3次　'+W%nm,lambda i:('',k if i in(6,34) else ''),64)
  k=KK('kaitouou','zone');nm=E("SK['%s'].name"%k);scene('kaitouou',300,'skygarden',1155,'怪盗 4次　'+W%nm,lambda i:('',k if i in(6,34) else ''),64)
  k=KK('mugen7','zone');nm=E("SK['%s'].name"%k);scene('mugen7',650,'skygarden',1155,'怪盗 7次　'+W%nm,lambda i:('',k if i in(6,34) else ''),64)
  k=KK('mugen10','zone');nm=E("SK['%s'].name"%k);scene('mugen10',1000,'skygarden',1155,'怪盗 10次　'+W%nm,lambda i:('',k if i in(6,34) else ''),64)
  k=KK('kengo','zone');nm=E("SK['%s'].name"%k);scene('kengo',130,'skygarden',1155,'剣聖　'+W%nm,lambda i:('',k if i in(6,34) else ''),64)
  k=KK('uta4','zone');nm=E("SK['%s'].name"%k);scene('uta4',300,'skygarden',1155,'吟遊詩人　'+W%nm,lambda i:('',k if i in(6,34) else ''),64)
  k=KK('nui8','zone');nm=E("SK['%s'].name"%k);scene('nui8',800,'skygarden',1155,'人形使い　'+W%nm,lambda i:('',k if i in(6,34) else ''),64)
  k=KK('kikai7','zone');nm=E("SK['%s'].name"%k);scene('kikai7',650,'skygarden',1155,'からくり弓士　'+W%nm,lambda i:('',k if i in(6,34) else ''),64)
  E("P.god=0;SUMS=[];0")
  ff.stdin.close();ff.wait()
  w=pg.evaluate("c=>__e(c)","""(async()=>{const T=%f,c=new OfflineAudioContext(2,Math.ceil(T*44100),44100),B=seBus(c);for(const[t0,k,v,r,o,d]of __ev){const g=c.createGain(),s=c.createBufferSource();const t=Math.max(0,t0);if(d){g.gain.setValueAtTime(v,t);g.gain.setValueAtTime(v,t+.03);g.gain.exponentialRampToValueAtTime(v*.02,t+.11)}else g.gain.value=v;g.connect(B||c.destination);s.buffer=BUF[k];s.playbackRate.value=r;s.connect(g);s.start(t,o)}const b=await c.startRendering(),n=b.length,A=[b.getChannelData(0),b.getChannelData(1)],q=new Int16Array(n*2);let m=0,R=0;for(let i=0;i<n;i++)for(let j=0;j<2;j++){m=Math.max(m,Math.abs(A[j][i]));R+=A[j][i]**2};const G=.92/Math.max(m,.2);for(let i=0;i<n;i++)for(let j=0;j<2;j++)q[i*2+j]=Math.max(-1,Math.min(1,A[j][i]*G))*32767;const u=new Uint8Array(q.buffer);let S='';for(let i=0;i<u.length;i+=32768)S+=String.fromCharCode(...u.subarray(i,i+32768));return JSON.stringify([m.toFixed(3)+' RMS'+(10*Math.log10(R/n/2)).toFixed(1)+'dB '+__ev.filter(e=>e[5]).length+'回の続きヒット',__ev.length,[...new Set(__ev.map(e=>e[1]))].join(),btoa(S)])})()"""%(n0/30+.5))
  import base64;m,ne,ks,d=json.loads(w);open(out+'.pcm','wb').write(base64.b64decode(d));print('最大',m,'音の数',ne,ks)
  subprocess.run(['ffmpeg','-y','-loglevel','error','-i',out,'-f','s16le','-ar','44100','-ac','2','-i',out+'.pcm','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out[:-4]+'_s.mp4'],check=True)
  print(pg.errs[:3])
