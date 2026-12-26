import sys;sys.path.insert(0,'/tmp')
from spd import *
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c);init(E)
  E("__prep('sen10',1000,'dawnhill');P.god=0;0");pg.wait_for_timeout(1500)
  # 走っている最中（本当の時間の1コマの中）でたおす
  print('走り中',E("P.cd={};P.actT=0;P.mp=P.mmp;useSkill('sen10b');const _k=!!P.kr;P.hp=0;_k"));pg.wait_for_timeout(600)
  print('たおれた後',E("[!!P.kr,P.pose]"));E("doRevive();0");pg.wait_for_timeout(1500)
  print('復活',E("[!!P.kr,P.hp>0,P.ground]"));print('また走る',E("P.cd={};P.actT=0;P.mp=P.mmp;useSkill('sen10b');!!P.kr"));pg.wait_for_timeout(900);print('終わった',E("!P.kr"))
  E("P.job='hou10';P.lv=1000;P.sk={};for(const j of lineage('hou10'))for(const k of JOBS[j].skills)P.sk[k]=SK[k].max;derive();P.hp=P.mhp;P.mp=P.mmp;P.cd={};P.actT=0;useSkill('hou10a');P.hp=0;0");pg.wait_for_timeout(500);print('ガトリング中にたおれた後',E("P.gat"),pg.errs)
