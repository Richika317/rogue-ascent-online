import json,subprocess,numpy as np
from scipy.signal import lfilter
from scipy.ndimage import maximum_filter1d,uniform_filter1d
O='/home/claude/audit/f173';D='/home/claude/audit/hit173/';SE='/home/claude/ra-online/audio/se/';SR=48000
def dec(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','quiet','-i',f,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
def K(x):
  y=lfilter([1.53512486,-2.69169619,1.19839281],[1,-1.69065929,.73248077],np.pad(x,(0,9600)));y=lfilter([1,-2,1],[1,-1.99004745,.99007225],y);c=np.concatenate([[0],np.cumsum(y*y)]);return np.sqrt((c[9600:]-c[:-9600]).max())
F,L=json.load(open(O+'/s.json'));HK=['hit','hit2','hit3','hit4','crit','crit2','kill'];SEG=[(0,120),(180,300),(720,870)]
base={k:dec(SE+k+'.mp3') for k in {r[1] for r in L}};bg=dec('/home/claude/ra-online/audio/field1.mp3')
parts=[];vf=[]
for vi,(lab,d) in enumerate([('今の音',None),('重い音','heavy'),('軽い音','light')]):
  S=dict(base)
  if d:
    for k in HK:x=dec(D+d+'/'+k+'.mp3');S[k]=x*K(base[k])/K(x)*(1.12 if d=='heavy' else 1)
  rng=np.random.default_rng(1);n=sum(b-a for a,b in SEG)*SR//30;a=np.zeros(n+SR*2);o=0
  for s,e in SEG:
    for f,k,r,off,v in L:
      if s<=f<e:x=S[k][(0 if d and k in HK else int(off*SR)):];m=int(len(x)/r);y=np.interp(np.arange(m)*r,np.arange(len(x)),x)*(v or 0);p=int((o+f-s+rng.random()*.9)/30*SR);a[p:p+len(y)]+=y[:len(a)-p]
    o+=e-s
  a=a[:n];env=uniform_filter1d(maximum_filter1d(np.abs(a),480),960);a=a/np.maximum(1,env/.28)**.89*.8;x=np.tanh((a+np.resize(bg,n)*.33)*1.25);x[-7200:]*=np.linspace(1,0,7200);parts.append(x)
  print(lab,'大きさ',round(20*np.log10(np.sqrt((x**2).mean())),1))
  for j,(s,e) in enumerate(SEG):vf.append(f"[0:v]trim=start_frame={s}:end_frame={e},setpts=PTS-STARTPTS,drawtext=fontfile=/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc:text='{lab}':fontsize=72:fontcolor={['white','0xffb070','0x90e8ff'][vi]}:borderw=8:bordercolor=0x14202e:x=(w-tw)/2:y=26[v{vi}{j}]")
g=';'.join(vf)+';'+''.join(f'[v{i}{j}]' for i in range(3) for j in range(3))+'concat=n=9:v=1[v]'
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',O+'/_v.mp4','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-filter_complex',g,'-map','[v]','-map','1:a','-c:v','libx264','-crf','26','-maxrate','6M','-bufsize','12M','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','/home/claude/audit/攻撃音の聞きくらべ.mp4'],input=np.concatenate(parts).astype(np.float32).tobytes(),check=True)
