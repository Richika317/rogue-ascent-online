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
      if s<=f<e:x=S[k][(0 if d and k in HK else int(off*SR)):];m=int(len(x)/r);y=np.interp(np.arange(m)*r,np.arange(len(x)),x)*(v or 0)*(1.5 if k in HK else .22);p=int((o+f-s+rng.random()*.9)/30*SR);a[p:p+len(y)]+=y[:len(a)-p]
    o+=e-s
  a=a[:n];env=uniform_filter1d(maximum_filter1d(np.abs(a),480),960);a=a/np.maximum(1,env/.28)**.89*.8;x=np.tanh((a+np.resize(bg,n)*.1)*1.25);x[-7200:]*=np.linspace(1,0,7200);parts.append(x)
  print(lab,'大きさ',round(20*np.log10(np.sqrt((x**2).mean())),1))
  subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'/home/claude/audit/攻撃音 {lab}.mp4','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart','/home/claude/audit/_t.mp4'],input=x.astype(np.float32).tobytes(),check=True);import os;os.replace('/home/claude/audit/_t.mp4',f'/home/claude/audit/攻撃音 {lab}.mp4')
  X=np.abs(np.fft.rfft(x))**2;fr=np.fft.rfftfreq(len(x),1/SR);print([round(100*X[(fr>=a0)&(fr<b0)].sum()/X.sum()) for a0,b0 in[(0,150),(150,500),(500,2000),(2000,20000)]])
