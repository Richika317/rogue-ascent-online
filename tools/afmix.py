import json,subprocess,numpy as np,glob
from scipy.signal import lfilter
O='/home/claude/audit/allfx';SR=48000
def dec(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','quiet','-i',f,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
UP={'hit':1.6,'firework':1.6,'bow':1.4,'swing':1.2,'dice':1.2};S={}
for f in glob.glob('/home/claude/ra-online/audio/se/*.mp3'):
  k=f.split('/')[-1][:-4];x=dec(f);y=lfilter([1.53512486,-2.69169619,1.19839281],[1,-1.69065929,.73248077],x);y=lfilter([1,-2,1],[1,-1.99004745,.99007225],y)
  c=np.concatenate([[0],np.cumsum(y*y)]);m=(c[9600:]-c[:-9600]).max() if len(y)>9600 else c[-1];g=min(5,max(.25,10**((-17+.691-10*np.log10(m/9600+1e-9))/20)))*UP.get(k,1)
  e=np.convolve(x*x,np.ones(240),'valid')[::48];on=np.argmax(e>e.max()*.2);off=0 if k in('charge','wind','swing') else max(0,int(on*48-.018*SR));S[k]=x[off:]*g
n=len(glob.glob(O+'/[0-9]*.mp4'));J=[json.load(open(f'{O}/{i:02d}.json')) for i in range(n)];N=sum(j[0] for j in J)*SR//30;a=np.zeros(N+SR*4);b0=0
for F,L in J:
  for f,k,v,r in L:
    if k in S:
      x=S[k];m=int(len(x)/r);y=np.interp(np.arange(m)*r,np.arange(len(x)),x)*.64*v**.6;p=int((b0+f)/30*SR);y=y[:len(a)-p];a[p:p+len(y)]+=y
  b0+=F
a=a[:N];env=np.zeros(N);c=np.concatenate([[0],np.cumsum(np.abs(np.concatenate([a,np.zeros(480)])))]);env=(c[480:480+N]-c[:N])/480
from scipy.ndimage import maximum_filter1d,uniform_filter1d
env=uniform_filter1d(maximum_filter1d(env,960),960);a=a/np.maximum(1,env/.13)**.85*.62
b=dec('/home/claude/ra-online/audio/field1.mp3');b=np.resize(b,N)*.36*.92;a=np.tanh((a+b)*1.35)
open(O+'/l.txt','w').write(''.join(f"file '{i:02d}.mp4'\n" for i in range(n)))
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',O+'/l.txt','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','27','-maxrate','3M','-bufsize','6M','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','/home/claude/audit/全職業のエフェクト.mp4'],input=a.astype(np.float32).tobytes(),check=True);print(n,N/SR,np.abs(a).max())
