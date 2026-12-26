# 本物のゲームの音のしくみ（sfx）を、映像と同じ時計で録音しながら戦いを撮る
import os,subprocess
from spd import *
O='/home/claude/audit/f173';os.makedirs(O,exist_ok=True)
CSS="body *:not(canvas):not(:has(canvas)):not(#cap9):not(#cap9 *){visibility:hidden!important}canvas{visibility:visible}#map,#map *{visibility:hidden!important}#cap9{position:fixed;left:26px;top:16px;z-index:99999;font:900 34px 'Noto Sans CJK JP',sans-serif;color:#fff;-webkit-text-stroke:7px #14202e;paint-order:stroke fill}#cap9 small{display:block;font-size:24px;color:#ffe08a}"
SC=[('剣ひとりで通常攻撃','h',1),('雑魚をまとめて狩る','h',0)]
with sync_playwright() as pw:
 b,pg=start(pw,1280,720,'dbg.html');enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E)
 pg.mouse.click(5,5);pg.wait_for_timeout(9000);print('音',E("Object.keys(sfOk).length"))
 E("OPT.fxMe=1;P.name='りちか';window.__R=[];window.__f=0;0")
 pg.add_style_tag(content=CSS);pg.evaluate("document.body.insertAdjacentHTML('beforeend','<div id=cap9><span></span><small></small></div>')")
 J=json.loads(E("JSON.stringify(Object.keys(JOBS).filter(j=>[1,4,7,10].includes(JOBS[j].tier)).map(j=>[j,JOBS[j].tier,JOBS[j].name]))"))
 pick=[next(j for j in J if j[0]=='warrior')]+[next(j for j in J if j[1]==t and k in E("lineage('%s').join()"%j[0])) and next(j for j in J if j[1]==t and k in E("lineage('%s').join()"%j[0])) for t,k in((4,'kengo'),(7,'mage'),(10,'archer'),(10,'thief'))]
 LV={1:20,4:180,7:640,10:1000};MP={1:'field1',4:'cloudgarden',7:'colorsea',10:'paperfield'}
 pg.evaluate(CLK);tmp=O+'/_v.mp4'
 # sfxの中のBufferSourceの開始を書きとめる
 E(r"""{const a=AC,o=a.createBufferSource.bind(a);a.createBufferSource=()=>{const s=o();const r={k:null,rate:1,off:0,f:__f};const st=s.start.bind(s),cn=s.connect.bind(s);s.connect=g=>{r.g=g;return cn(g)};s.start=(t,off)=>{r.k=Object.keys(BUF).find(k=>BUF[k]===s.buffer);r.rate=s.playbackRate.value;r.off=off||0;const q=r.k&&seMeas(r.k);r.v=window.__V;r.f=__f;if(r.k)__R.push([r.f,r.k,r.rate,r.off,r.v]);try{st(t,off)}catch(e){}};return s};
  const cg=a.createGain.bind(a);a.createGain=()=>{const g=cg(),p=g.gain;const d=Object.getOwnPropertyDescriptor(AudioParam.prototype,'value');Object.defineProperty(p,'value',{get(){return d.get.call(p)},set(v){window.__V=v;d.set.call(p,v)}});const l=p.linearRampToValueAtTime.bind(p);p.linearRampToValueAtTime=(v,t)=>{window.__V=v;return l(v,t)};return g}}0""")
 p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','scale=out_range=tv,format=yuv420p','-c:v','libx264','-crf','23','-preset','veryfast',tmp],stdin=subprocess.PIPE);f=0
 for j,t,n in pick:
  E("window.__f=-1;__prep('%s',%d,'%s');0"%(j,LV[t],MP[t]));pg.wait_for_timeout(1200);E("for(let i=0;i<60;i++){__step();__tick(33)}window.__R=__R.filter(r=>r[0]>=0);0")
  pg.evaluate("([a,b])=>{cap9.children[0].textContent=a;cap9.children[1].textContent=b}",[n,f'{t}次'])
  for i in range(180):
   E("window.__f=%d;__step();__tick(33);0"%f);p.stdin.write(pg.screenshot(type='jpeg',quality=90));f+=1
  print(n,flush=True)
 p.stdin.close();p.wait();json.dump([f,E("__R.filter(r=>r[0]>=0)")],open(O+'/s.json','w'));print(f,pg.errs[:3])
