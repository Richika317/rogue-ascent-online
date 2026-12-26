import json,sys
R=json.load(open(sys.argv[1]));P=sys.argv[2:]
import collections
D=collections.defaultdict(dict)
for r in R:
  D[(r['lv'],r['g'])][r['e']]=r
for k,v in D.items():
  o=[x for e,x in v.items() if e not in('nui10',)]
  a=lambda f:sum(x[f] for x in o)/len(o)
  print(k,{p:dict(boss=round(v[p]['dps']/a('dps'),2),mac=round(v[p]['hd']/a('hd'),2)) for p in P if p in v},'範囲',round(min(x['dps'] for x in o)/a('dps'),2),round(max(x['dps'] for x in o)/a('dps'),2))
