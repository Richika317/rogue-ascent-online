import sys,base64;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 open(sys.argv[1],'wb').write(base64.b64decode(E("""(()=>{const F=%s,Z=%s,PS=[['stand',0],['walk',0],['walk',2],['walk',4],['walk',6],['attack',0],['attack',1],['attack',2],['attack',3],['jump',0],['jump',1],['climb',0],['sit',0],['hit',0]];const c=document.createElement('canvas'),cw=130;c.width=cw*Z*7;c.height=F.length*2*130*Z;const x=c.getContext('2d');x.fillStyle='#8aa0b8';x.fillRect(0,0,c.width,c.height);x.imageSmoothingEnabled=false;F.forEach((f,r)=>PS.forEach((p,i)=>{const s=DOT.KN.build(f,...p);x.drawImage(s,(i%%7)*cw*Z-(92-60)*Z,(r*2+(i/7|0))*130*Z-(140-122)*Z,216*Z,168*Z)}));return c.toDataURL('image/png').split(',')[1]})()"""%(sys.argv[2],sys.argv[3]))));print(pg.errs)
