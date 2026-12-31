# 敵の細かいドット絵を作る道具：部品（なめらかな形）ごとに、ふくらみの影・毛並み・段階の色をつけ、1ドットに直してふちをつける
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter as gf,map_coordinates
S=6
def H(c):c=c.lstrip('#');return tuple(int(c[i:i+2],16) for i in(0,2,4))
def spline(P,n=14):
 """点のならび（x,y[,1=かど]）を、なめらかに閉じた形に"""
 P=[tuple(p)+(0,)*(3-len(p)) for p in P];N=len(P);o=[]
 for i in range(N):
  p0,p1,p2,p3=[np.array(P[(i+k)%N][:2],float) for k in(-1,0,1,2)]
  t1=(p2-p0)*.5*(0 if P[i][2] else 1);t2=(p3-p1)*.5*(0 if P[(i+1)%N][2] else 1)
  L=np.linalg.norm(p2-p1);t1*=min(1,L/(np.linalg.norm(t1)+1e-6));t2*=min(1,L/(np.linalg.norm(t2)+1e-6))
  for k in range(n):
   t=k/n;o.append((2*t**3-3*t*t+1)*p1+(t**3-2*t*t+t)*t1+(-2*t**3+3*t*t)*p2+(t**3-t*t)*t2)
 return np.array(o)
def line(P,w,n=14):
 """中心線と太さから帯（しっぽ・足）を作る。wは太さのならび"""
 P=np.array(P,float);N=len(P);c=[];ws=[]
 for i in range(N-1):
  p0=P[max(0,i-1)];p1=P[i];p2=P[i+1];p3=P[min(N-1,i+2)]
  for k in range(n):
   t=k/n;c.append(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3));ws.append(np.interp(i+t,np.linspace(0,N-1,len(w)),w))
 c.append(P[-1]);ws.append(w[-1]);c=np.array(c);ws=np.array(ws)/2;d=np.gradient(c,axis=0);d/=np.linalg.norm(d,axis=1)[:,None]+1e-6;nn=np.stack([-d[:,1],d[:,0]],1)
 return np.concatenate([c+nn*ws[:,None],(c-nn*ws[:,None])[::-1]])
def tuft(O,ranges,per=6,ln=3,sweep=.8,seed=1):
 """ふちの一部を毛羽立たせる。ranges=[(はじめ,おわり)] 0..1"""
 rng=np.random.RandomState(seed);O=np.array(O);d=np.roll(O,-1,0)-O;s=np.concatenate([[0],np.cumsum(np.linalg.norm(d,axis=1))]);T=s[-1];m=int(T*3);u=np.linspace(0,T,m,endpoint=False);C=np.vstack([O,O[:1]]);x=np.interp(u,s,C[:,0]);y=np.interp(u,s,C[:,1]);tx=np.roll(x,-2)-np.roll(x,2);ty=np.roll(y,-2)-np.roll(y,2);L=np.hypot(tx,ty)+1e-6;tx/=L;ty/=L
 A=.5*np.sum(x*np.roll(y,-1)-y*np.roll(x,-1));sg=1 if A>0 else -1;nx,ny=ty*sg,-tx*sg;off=np.zeros(m);sw=np.zeros(m);pos=0;edges=[]
 while pos<T:
  w=per*(.7+.7*rng.rand());edges.append((pos,pos+w,ln*(.6+.7*rng.rand())));pos+=w
 for a,b,h in edges:
  k=(u>=a)&(u<b);f=(u[k]-a)/(b-a);z=np.where(f<.72,(f/.72)**1.6,((1-f)/.28));off[k]=h*z;sw[k]=h*z*sweep
 mk=np.zeros(m)
 for a,b in ranges:
  t=u/T;q=((t>=a)&(t<=b)) if a<=b else ((t>=a)|(t<=b));mk=np.maximum(mk,q)
 return np.stack([x+(nx*off+tx*sw)*mk,y+(ny*off+ty*sw)*mk],1)
class Art:
 def __init__(s,w,h,seed=3,ox=0):
  s.ox=ox
  s.w,s.h=w,h;s.I=np.zeros((h*S,w*S),int);s.pal=[(0,0,0)];s.rng=np.random.RandomState(seed);s.px=[]
 def col(s,c):
  c=H(c) if isinstance(c,str) else tuple(c)
  if c not in s.pal:s.pal.append(c)
  return s.pal.index(c)
 def mask(s,O):
  im=Image.new('L',(s.w*S,s.h*S));ImageDraw.Draw(im).polygon([tuple(p) for p in (np.array(O)[:,:2]+[s.ox,0])*S],fill=1);return np.array(im)>0
 def noise(s,ang,l=5,w=.7):
  n=s.rng.rand(s.h*S,s.w*S);n=gf(n,w*S/2);out=np.zeros_like(n);yy,xx=np.mgrid[0:s.h*S,0:s.w*S];c,q=np.cos(ang),np.sin(ang)
  for t in np.linspace(-l*S/2,l*S/2,9):out+=map_coordinates(n,[yy+q*t,xx+c*t],order=1,mode='reflect')
  out-=out.mean();return out/(out.std()+1e-6)
 def part(s,O,ramp,r=9,fur=0,ang=.5,fl=5,seam=1,sw=.75,light=(-.45,-.8,.55),bias=0,clip=None,flat=None,under=None,sc=None):
  """形を塗る。ramp=暗い→明るい。r=ふくらみ、fur=毛並みの強さ、seam=下の部品との間に線"""
  m=s.mask(O) if not isinstance(O,np.ndarray) or O.dtype!=bool else O
  if clip is not None:m&=clip
  if under is not None:m&=~under
  if not m.any():return m
  if seam:
   d=edt(~m);b=(d>0)&(d<=sw*S)&(s.I>0)
   if clip is not None:b&=clip
   s.I[b]=s.col(sc or ramp[0])
  R=[s.col(c) for c in ramp];n=len(R)
  if flat is not None:s.I[m]=R[flat];return m
  d=edt(m)/S;h=np.where(d<r,np.sqrt(np.maximum(0,r*r-(r-d)**2)),r)*1.0;h=gf(h,.9*S)
  gy,gx=np.gradient(h,1/S);nz=1/np.sqrt(gx*gx+gy*gy+1);L=np.array(light)/np.linalg.norm(light);v=(-gx*L[0]*-1*-1-gy*L[1]*-1*-1+L[2])*nz
  if fur:v=v+s.noise(ang,fl)*fur*.12
  t=np.clip((v+bias+.25)/1.22,0,.999);k=np.clip((t*(n-1)).astype(int)+1,1,n-1);s.I[m]=np.array(R)[k][m];return m
 def dot(s,x,y,rows,cm):s.px.append((x+s.ox,y,rows,cm))
 def out(s,ol='#1d1426',inner=1):
  I=s.I.reshape(s.h,S,s.w,S).transpose(0,2,1,3).reshape(s.h,s.w,-1);O=np.zeros((s.h,s.w),int)
  for y in range(s.h):
   for x in range(s.w):
    b=np.bincount(I[y,x],minlength=2)
    if b[0]<S*S*.55:b[0]=0;O[y,x]=b.argmax()
  a=O>0;im=np.zeros((s.h,s.w,4),np.uint8);P=np.array(s.pal);im[a,:3]=P[O[a]];im[a,3]=255
  for x,y,rows,cm in s.px:
   for j,r in enumerate(rows):
    for i,c in enumerate(r):
     if c in cm:
      if 0<=y+j<s.h and 0<=x+i<s.w:im[y+j,x+i]=(*H(cm[c]),255) if cm[c] else (0,0,0,0)
  a=im[...,3]>0;q=np.zeros((s.h+2,s.w+2),bool);q[1:-1,1:-1]=a;e=(q[:-2,1:-1]|q[2:,1:-1]|q[1:-1,:-2]|q[1:-1,2:])&~a
  im[e]=(*H(ol),255);return Image.fromarray(im)
