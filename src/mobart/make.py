from a1 import *;from a2 import *;from a3 import *
import json
L={'scorpion':scorpion,'mooncat':mooncat,'rat':rat,'cutthroat':cutthroat,'blackcat':blackcat,'moonrabbit':moonrabbit,'clockowl':clockowl}
x=0;D={};I={}
for k,f in L.items():
 im=f();im=im.crop(im.getbbox());I[k]=im;D[k]=[x,0,im.width,im.height,12];x+=im.width+1
Z=Image.new('RGBA',(x,max(i.height for i in I.values())))
for k,i in I.items():Z.paste(i,(D[k][0],0))
Z.save('mobs12.webp',lossless=True,exact=False);json.dump(D,open('mobs12.json','w'));print(D,Z.size)
W=Image.new('RGB',(Z.width*3,Z.height*3),'#6a7a80');b=Z.resize(W.size,0);W.paste(b,(0,0),b);W.save('/tmp/all7.png')
