import re,os
s=open('/home/claude/audit/fight173.py').read()
i=s.index(" J=json.loads(");j=s.index(" pg.evaluate(CLK);tmp");k=s.index(" for j,t,n in pick:");l=s.index(" p.stdin.close()")
s=s[:i]+s[j:k]+r'''
 E("window.__f=-1;P.job='warrior';P.lv=30;enterMap('field1',900);mobs=[];spawnMob=()=>({type:'x',d:MOBS[Object.keys(MOBS)[0]],dead:1,resp:1e9,x:0,y:0});PET.on=null;0");pg.wait_for_timeout(900)
 E("mobs=[];drops=[];coins=[];P.x=700;P.y=M.ground;P.ground=true;window.__a0=addItem;addItem=()=>true;0")
 n=E("""(()=>{const K=Object.keys(ITEMS||{}).filter(k=>1).slice(0,40);return JSON.stringify([typeof ITEMS,K.slice(0,8)])})()""") if E("typeof ITEMS")!='undefined' else ''
 E("""{const eq=Object.values(P.eq||{}).find(x=>x)||null;window.__mk=(x,r)=>{const it=r!=null?{...(window.__eq||{cat:'eq',slot:'weapon',name:'テストの剣',lv:10,st:{}}),r}:{cat:'etc',id:window.__et,n:1};drops.push({x,y:M.ground,vy:0,vx:0,it,t:1,ground:true})};window.__et=(P.pouch.etc.find(x=>x)||{id:'estone'}).id;for(let i=0;i<7;i++)__mk(790+i*56);coins.push({x:1240,y:M.ground,vy:0,vx:0,v:120,t:1,ground:true},{x:1300,y:M.ground,vy:0,vx:0,v:340,t:1,ground:true})}0""")
 for i in range(210):
  if i==150:E("{const it=Object.values(P.eq||{}).find(x=>x&&x.cat==='eq');if(it)drops.push({x:P.x+60,y:M.ground,vy:0,vx:0,it:{...it,r:4},t:1,ground:true})}0")
  E("window.__f=%d;mobs=[];P.dir=1;P.hp=P.mhp;if(%d<196)P.x+=5;P.pose='walk';pickUp();__tick(33);0"%(f,i));p.stdin.write(pg.screenshot(type='jpeg',quality=90));f+=1
'''+s[l:]
exec(s)
