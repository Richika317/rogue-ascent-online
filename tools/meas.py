import sys,numpy as np;sys.path.insert(0,'/home/claude/audit/hit173')
from an import dec
for f in sys.argv[1:]:
  x=dec(f);W=2048;H=480;F=(len(x)-W)//H;S=np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(x,W)[::H][:F]*np.hanning(W),axis=1));P=S**2;fr=np.fft.rfftfreq(W,1/48000);E=[0,150,500,2000,5000,16000];b=[P[:,(fr>=a)&(fr<c)].sum() for a,c in zip(E,E[1:])]
  d=np.log1p(S[2:,3:500]*8)-np.log1p(S[:-2,3:500]*8);R=np.maximum(0,d).mean(1);q=np.sort(R);md,hi=q[len(q)//2],q[int(len(q)*.95)];th=md+(hi-md)*.7;c=0;la=-9
  for i in range(1,len(R)-1):
    if R[i]>th and R[i]>=R[i-1] and R[i]>=R[i+1] and i-la>=7:c+=1;la=i
  print(f,'帯域',[round(100*v/sum(b)) for v in b],'1秒の音',round(c/(len(x)/48000),1))
