import json,subprocess,numpy as np,collections
from scipy.ndimage import maximum_filter1d,uniform_filter1d
O='/home/claude/audit/f173';SR=48000
def dec(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','quiet','-i',f,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
F,L=json.load(open(O+'/s.json'));N=F*SR//30;a=np.zeros(N+SR*3);S={};rng=np.random.default_rng(1)
for f,k,r,off,v in L:
  if k not in S:S[k]=dec(f'/home/claude/ra-online/audio/se/{k}.mp3')
  x=S[k][int(off*SR):];m=int(len(x)/r);y=np.interp(np.arange(m)*r,np.arange(len(x)),x)*(v or 0);p=int((f+rng.random()*.9)/30*SR);a[p:p+len(y)]+=y[:len(a)-p]
a=a[:N];env=uniform_filter1d(maximum_filter1d(np.abs(a),480),960);a=a/np.maximum(1,env/.28)**.89*.4*2.0
b=np.resize(dec('/home/claude/ra-online/audio/field1.mp3'),N)*.6*.6*.92;x=np.tanh((a+b*.45)*1.3)
print(collections.Counter(k for _,k,*_ in L).most_common(12))
X=np.abs(np.fft.rfft(a))**2;f=np.fft.rfftfreq(N,1/SR);print('5kHzより上 %.0f%%'%(100*X[f>5000].sum()/X.sum()))
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',O+'/_v.mp4','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart','/home/claude/audit/アイテムを拾う音.mp4'],input=x.astype(np.float32).tobytes(),check=True)
