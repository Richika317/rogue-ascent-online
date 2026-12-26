s=open('se.py').read();exec(s[:s.index("m=M(130)")])
def tw(m,t,note,g,d,rate=15):  # ゆらゆら光るのび
  n=len(m.x)-int(t*48);T=np.arange(n)/SR;f=hz(note);y=sum(a*np.sin(2*np.pi*f*r*T+i)*np.exp(-T/(d*q)) for i,(r,a,q) in enumerate([(1,1,1),(2.003,.34,.6),(3.01,.13,.35),(1.004,.5,.9)]))
  return m.add(t,y*(1-.24*(.5+.5*np.cos(2*np.pi*rate*T)))*np.minimum(1,T/.003),g)
m=M(560);m.bell(0,'E6',.3,.35).bell(34,'B6',.34,.35);tw(m,70,'E7',.62,.2);m.bell(72,'G#6',.2,.7).spark(120,260,5,.05,seed=3).out('kira1',.3,.2)
m=M(560);m.bell(0,'F#6',.3,.35).bell(34,'C#7',.32,.35);tw(m,70,'F#7',.5,.19);m.bell(72,'A#6',.24,.7).spark(120,260,5,.05,seed=5).out('kira2',.3,.2)
m=M(1150);[m.bell(i*42,q,.3,.45) for i,q in enumerate(['B5','E6','G#6','B6'])];tw(m,172,'E7',.6,.42,11);m.bell(174,'B6',.34,1.3).bell(174,'G#6',.3,1.3).low(170,300,150,.04,.25).spark(230,620,12,.07,seed=8).out('kiraR',.38,.26)
