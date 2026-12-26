import json,base64,subprocess,sys,numpy as np
O='/home/claude/audit/skf';SR=48000
S={k:(r,np.frombuffer(base64.b64decode(b),np.int16)/32768) for k,(r,b) in json.load(open(O+'/snd.json')).items()}
for end,nm,bg in(('ryu9','竜騎士','field1'),('ank9','暗黒騎士','field2'),('hei9','兵団','forest')):
    G,L=json.load(open(f'{O}/{end}.json'));N=int(G/30*SR);a=np.zeros(N+SR*4)
    for f,k,v,r in L:
        if k not in S:continue
        sr,x=S[k];n=int(len(x)*SR/sr/r);y=np.interp(np.arange(n)*sr*r/SR,np.arange(len(x)),x)*v*.55;p=int(f/30*SR);y=y[:len(a)-p];a[p:p+len(y)]+=y
    raw=subprocess.run(['ffmpeg','-loglevel','error','-stream_loop','-1','-i',f'/home/claude/ra-online/audio/{bg}.mp3','-t',str(G/30),'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    b=np.frombuffer(raw,np.float32);b=b/max(.01,np.sqrt((b**2).mean()))*.05
    # 大きい所だけおさえる
    e=np.abs(a[:N]);w=2400;env=np.convolve(e,np.ones(w)/w,'same');a=a[:N]/(1+env*2.2)
    a[:len(b)]+=b[:N];a=np.tanh(a*1.1)*.9
    fd=int(.8*SR);a[-fd:]*=np.linspace(1,0,fd);print(nm,len(L),'peak %.2f rms %.3f'%(np.abs(a).max(),np.sqrt((a**2).mean())))
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-',O+f'/{end}.m4a','-c:a','aac','-b:a','160k'][:9]+['-i','-','-c:a','aac','-b:a','160k',O+f'/{end}.m4a'] if 0 else ['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','aac','-b:a','160k',O+f'/{end}.m4a'],input=a.astype(np.float32).tobytes(),check=True)
    open(O+'/l.txt','w').write(''.join(f"file '{end[:3]}{t}.mp4'\n" for t in range(2,10)))
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',O+'/l.txt','-i',O+f'/{end}.m4a','-c','copy','-map','0:v','-map','1:a','-movflags','+faststart',f'{O}/{nm}の技.mp4'],check=True)
    print(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration,size','-of','csv=p=0',f'{O}/{nm}の技.mp4'],capture_output=True,text=True).stdout.strip(),G/30)
