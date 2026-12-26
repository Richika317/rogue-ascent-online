import json,statistics as st
R=json.load(open('/tmp/r0.json'))+json.load(open('/tmp/r1.json'));N=[r for r in R if not r[5][8] and r[6][0] is not None]
def row(r):
  b,m=r[5],r[6];return f"{r[3]}次 {r[2]} {r[4]} 範囲[{b[0]},{b[1]}] 絵[{m[0]:.0f},{m[1]:.0f}] 前{m[1]-b[1]:+.0f} 後{m[0]-b[0]:+.0f} 上{b[2]:.0f} 絵上{m[2]-r[7]:.0f}"
for t in range(1,11):
  for u in(0,1):
    q=[r for r in R if r[3]==t and r[5][8]==u and r[6][0] is not None]
    if q:print(t,'次','奥義' if u else '','前',st.median(r[6][1]-r[5][1] for r in q),'後',st.median(r[6][0]-r[5][0] for r in q),'上',st.median(r[6][2]-r[7]-r[5][2] for r in q))
over=[r for r in N if r[6][1]-r[5][1]>70 or r[5][0]-r[6][0]>90];short=[r for r in N if r[5][1]-r[6][1]>70];print('はみ出し',len(over),'足りない',len(short))
for r in sorted(over,key=lambda r:-(r[6][1]-r[5][1]))[:8]:print('+',row(r))
for r in sorted(short,key=lambda r:r[6][1]-r[5][1])[:24]:print('-',row(r))
