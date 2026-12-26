import json,base64,subprocess,sys,numpy as np
O='/home/claude/audit/skf';Q='/home/claude/audit/bf';SR=48000
S={k:(r,np.frombuffer(base64.b64decode(b),np.int16)/32768) for k,(r,b) in json.load(open(O+'/snd.json')).items()}

import os
def join(ids,mode,out,bg='boss'):
    A=[];n=0
    for i in ids:
        G,F,L=json.load(open(f'{Q}/{mode}_{i:02d}.json'));N=int(G/F*SR);a=np.zeros(N+SR*3)
        for f,k,v,r in L:
            if k not in S:continue
            sr,x=S[k];m=int(len(x)*SR/sr/r);y=np.interp(np.arange(m)*sr*r/SR,np.arange(len(x)),x)*v*.5;p=int(f/F*SR);y=y[:len(a)-p];a[p:p+len(y)]+=y
        A.append(a[:N])
    a=np.concatenate(A);N=len(a);w=2400;env=np.convolve(np.abs(a),np.ones(w)/w,'same');a=a/(1+env*2.4)
    raw=subprocess.run(['ffmpeg','-loglevel','error','-stream_loop','-1','-i',f'/home/claude/ra-online/audio/{bg}.mp3','-t',str(N/SR),'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    b=np.frombuffer(raw,np.float32);b=b/max(.01,np.sqrt((b**2).mean()))*.055;a[:len(b)]+=b[:N];a=np.tanh(a*1.1)*.9;fd=int(.8*SR);a[-fd:]*=np.linspace(1,0,fd)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','aac','-b:a','128k',Q+'/a.m4a'],input=a.astype(np.float32).tobytes(),check=True)
    open(Q+'/l.txt','w').write(''.join(f"file '{mode}_{i:02d}.mp4'\n" for i in ids))
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',Q+'/l.txt','-i',Q+'/a.m4a','-c','copy','-map','0:v','-map','1:a','-movflags','+faststart',out],check=True)
    print(out,'%.0f秒'%(N/SR),'%.1fMB'%(os.path.getsize(out)/1e6))
if __name__=='__main__':
    if sys.argv[1]=='forms':join(range(18),'forms',Q+'/ボスの形態変化.mp4')
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]);join(range(a,b),'mot',Q+'/'+sys.argv[4])
