s=open('se.py').read();exec(s[:s.index("m=M(130)")])
# 1) キラーン：すばやく駆け上がって、澄んだ音が重なってのびる（音の並びはオリジナル）
def kira(k,notes,gap,ln,g=(.42,.4,.46,.62),dur=470,low=None):
  m=M(dur)
  for i,q in enumerate(notes):
    n=len(m.x)-int(i*gap*48);T=np.arange(n)/SR;f=hz(q);y=(np.sin(2*np.pi*f*T)+.07*np.sin(2*np.pi*2*f*T)*np.exp(-T/.05)+.05*np.sin(2*np.pi*3*f*T)*np.exp(-T/.02))*np.exp(-T/ln)*np.minimum(1,T/.004);m.add(i*gap,y,g[min(i,len(g)-1)])
  if low:m.low(0,300,150,.03,low)
  m.out(k,.22,.14)
kira('kira1',['E6','G#6','B6','D#7'],19,.17)
kira('kira2',['F#6','A#6','C#7','E#7'.replace('E#','F')],19,.165)
kira('kiraR',['E5','B5','E6','G#6','B6','D#7','G#7'],34,.36,(.3,.32,.4,.42,.5,.55,.4),1050,.2)
# 2) 技のうねり：1発ずつではなく、広い音がひとつながりで3回ふくらむ
def wash(k,ms,cent,low,tone,seed,sw=(0,.3,.62)):
  n=int(ms*48);T=np.arange(n)/SR;L=ms/1000;R=np.random.default_rng(seed);z=R.standard_normal(n)
  e=sum(a*np.exp(-np.maximum(0,T-p*L)/(.17*L))*np.clip((T-p*L)/(.022),0,1) for p,a in zip(sw,(1,.8,.62)))
  y=np.zeros(n)
  for f,g in((110,low),(240,.8*low),(480,.8),(950,.75),(1900,.6),(3600,.42),(6200,.2)):
    w=np.exp(-(np.log2(f/cent)/2.6)**2);y+=u(bp(z,f*.66,f*1.45))*g*w*(1+.25*np.sin(2*np.pi*(2+f/1500)*T+f))
  y=u(y)*e
  for p,a in zip(sw,(1,.75,.6)):
    i=int(p*L*SR);b=body(210 if low>.8 else 280,62 if low>.8 else 96,.11,min(n-i,int(.6*SR)),2.2);y[i:i+len(b)]+=b*a*.62*low
  for f,g in tone:y+=np.sin(2*np.pi*f*T+3*np.sin(2*np.pi*5*T)*.05)*e*g
  y*=np.minimum(1,(n-np.arange(n))/(n*.3));y=lp(hp(y,45),8200);y=u(y)*.86;rep(k,y)
  subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-b:a','96k',OUT+k+'.mp3'],input=y.astype(np.float32).tobytes(),check=True)
wash('ws',900,1300,.9,[],1,(0,.24,.5))
wash('wl',800,900,1.1,[],2,(0,.3,.55))
wash('wc',1050,1700,.7,[(1318,.05),(1976,.04)],3)
wash('wf',1150,520,1.3,[],4)
wash('wt',950,1900,.65,[(1568,.05),(2093,.035)],5,(0,.27,.52))
