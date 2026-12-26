import json,collections,sys
R=json.load(open('/tmp/ra.json'))+json.load(open('/tmp/rb.json'))
bad=collections.defaultdict(list);seen=set()
for j,k,n,t,ty,bx,r,g in R:
  if k in seen:continue
  seen.add(k);L,Rr,T,B=bx[:4];W=Rr-L;H=B-T
  if r[0] is None:bad[j.rstrip('0123456789') or j].append((k,n,'絵なし'));continue
  y0=r[2]-g if r[2]>0 and abs(r[2])>10 else r[2]
  f=[]
  if ty=='dash':continue
  a=(r[0]-L)/W;b=(Rr-r[1])/W;top=(y0-T)/H
  if a>.2:f.append('左%d%%足りない'%(a*100))
  if b>.2:f.append('右%d%%足りない'%(b*100))
  if a<-.15:f.append('左はみ出し%d%%'%(-a*100))
  if b<-.15:f.append('右はみ出し%d%%'%(-b*100))
  if top>.42:f.append('上%d%%足りない'%(top*100))
  if top<-.25:f.append('上はみ出し%d%%'%(-top*100))
  if f and not bx[8]:bad[j.rstrip('0123456789')].append((k,n,' '.join(f)))
print(len(seen),'技  ずれ',sum(map(len,bad.values())))
for j,v in sorted(bad.items(),key=lambda x:-len(x[1])):print(j,len(v),v[:6] if len(sys.argv)<2 else v)
