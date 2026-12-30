import json,sys
for j,k,n,t,ty,b,r,g in json.load(open(sys.argv[1])):
  print(f"{n}: 当たり横 {b[0]:.0f}〜{b[1]:.0f} 縦 {b[2]:.0f}〜{b[3]:.0f} | 絵 横 {r[0]}〜{r[1]} 縦 {None if r[2] is None else r[2]-g:.0f}〜{None if r[3] is None else r[3]-g:.0f}")
