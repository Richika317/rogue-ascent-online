import json,statistics as S
R=json.load(open('/home/claude/audit/whole.json'))
for lv in sorted({r['lv'] for r in R}):
    L=[r for r in R if r['lv']==lv]; m=S.median(r['rb'] for r in L)
    q=sorted(L,key=lambda r:r['rb'])
    print(lv,'部屋%.0f秒(%s) 狩場ボス%.0f秒(%s) 雑魚 一斉%.2f回分 HP%d'%(m,q[0]['nr'],S.median(r['fb'] for r in L),q[0]['nf'],S.median(r['mob'] for r in L),S.median(r['mhp'] for r in L)),[(r['n'],round(m/r['rb'],2)) for r in q[:3]],'遅い',[(r['n'],round(m/r['rb'],2)) for r in q[-3:]])
