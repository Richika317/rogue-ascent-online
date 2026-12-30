# 画像をならべる： mont.py 出力 列 幅 画像…
import sys
from PIL import Image,ImageDraw
o,c,w,*f=sys.argv[1:];c=int(c);w=int(w);I=[Image.open(x).convert('RGB') for x in f];I=[i.resize((w,round(i.height*w/i.width))) for i in I];h=max(i.height for i in I)
S=Image.new('RGB',(c*w,-(-len(I)//c)*(h+16)),'#222');d=ImageDraw.Draw(S)
for n,i in enumerate(I):x,y=n%c*w,n//c*(h+16);S.paste(i,(x,y+16));d.text((x+4,y+2),f[n].split('/')[-1][:-4],fill='#ff0')
S.save(o,quality=88)
