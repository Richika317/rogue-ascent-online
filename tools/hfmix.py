import json,base64,subprocess,numpy as np
O='/home/claude/audit/hunt';SR=48000;F=210
S={k:(r,np.frombuffer(base64.b64decode(b),np.int16)/32768) for k,(r,b) in json.load(open('/home/claude/audit/skf/snd.json')).items()}
N=F*18*SR//30;a=np.zeros(N+SR*4)
for n in range(18):
    for f,k,v,r in json.load(open(f'{O}/{n:02d}.json'))[1]:
        if k in S:
            sr,x=S[k];m=int(len(x)*SR/sr/r);y=np.interp(np.arange(m)*sr*r/SR,np.arange(len(x)),x)*v*.35;p=int((n*F+f)/30*SR);y=y[:len(a)-p];a[p:p+len(y)]+=y
raw=subprocess.run(['ffmpeg','-loglevel','error','-stream_loop','-1','-i','/home/claude/ra-online/audio/field1.mp3','-t',str(N/SR),'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
b=np.frombuffer(raw,np.float32)[:N];b=b/np.sqrt((b**2).mean())*.07
c=np.concatenate([[0],np.cumsum(np.abs(a))]);w=2400;env=(c[w:w+N]-c[:N])/w;a=a[:N]/(1+env*3);a[:len(b)]+=b;a=np.tanh(a*1.1)*.9;print(np.abs(a).max(),np.sqrt((a**2).mean()))
open(O+'/l.txt','w').write(''.join(f"file '{n:02d}.mp4'\n" for n in range(18)))
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',O+'/l.txt','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','160k','-movflags','+faststart',O+'/全18職の狩り.mp4'],input=a.astype(np.float32).tobytes(),check=True)
