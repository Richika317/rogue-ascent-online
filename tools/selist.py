import subprocess,numpy as np
SR=48000;SE='/home/claude/ra-online/audio/se/'
from scipy.signal import lfilter
def dec(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','quiet','-i',f,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
def K(x):
  y=lfilter([1.53512486,-2.69169619,1.19839281],[1,-1.69065929,.73248077],np.pad(x,(0,9600)));y=lfilter([1,-2,1],[1,-1.99004745,.99007225],y);c=np.concatenate([[0],np.cumsum(y*y)]);return np.sqrt((c[9600:]-c[:-9600]).max()/9600)
L=[('当たった音　斬る',['hs1','hs2','hs1']),('当たった音　突く・矢',['hl1','hl2','hl1']),('当たった音　魔法',['hc1','hc2','hc1']),('当たった音　炎',['hf1','hf2','hf1']),('当たった音　星',['ht1','ht2','ht1']),('会心',['crit','crit2']),('たおした',['kill','kill']),('ジャンプ',['jump','jump']),('空中ジャンプ',['air','air']),('コイン',['coin','coin']),('アイテム',['item']),('買い物',['buy']),('回復',['heal']),('バフ',['buffA','buffD','buffM']),('ポータル',['door']),('ワープ',['tele']),('強化',['enh']),('失敗',['fail']),('大当たり',['jackpot']),('レベルアップ',['lvup']),('たおれた',['dead'])]
a=[];cards=[];f='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc';t=0;dt=[]
for n,ks in L:
  seg=np.zeros(int(.12*SR))
  for k in ks:
    x=dec(SE+k+'.mp3');x=x*min(5,.12/K(x));gap=.34 if k[0]=='h' and k[1] in 'slcft' and len(k)==3 else .5
    p=np.zeros(max(int(gap*SR),len(x)+int(.08*SR)));p[:len(x)]=x;seg=np.concatenate([seg,p])
  seg=np.concatenate([seg,np.zeros(int(.35*SR))]);d=len(seg)/SR;a.append(seg);dt.append(f"drawtext=fontfile={f}:text='{n}':fontsize=84:fontcolor=white:borderw=8:bordercolor=0x14202e:x=(w-tw)/2:y=(h-th)/2:enable='between(t,{t:.3f},{t+d-.02:.3f})'");t+=d
a=np.tanh(np.concatenate(a)*1.2)
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','lavfi','-i',f'color=c=0x2c4a78:s=1280x720:r=30:d={t:.3f}','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-vf',','.join(dt),'-c:v','libx264','-g','15','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','新しい効果音リスト.mp4'],input=a.astype(np.float32).tobytes(),check=True);print(round(t,1))
