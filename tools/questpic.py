import sys;sys.path.insert(0,'/tmp');sys.path.insert(0,'/home/claude/audit')
from spd import *
with sync_playwright() as pw:
  b,pg=start(pw);enter(pg);pg.set_default_timeout(0);E=lambda c:pg.evaluate("c=>__e(c)",c);pg.wait_for_timeout(600)
  n=[0]
  def shot():
    n[0]+=1;pg.screenshot(path='/tmp/k%d.png'%n[0])
  print(E("mapId+' '+P.lv+' '+JSON.stringify(P.qs)"))
  E("P.x=npcs.find(n=>n.id==='shop').x-130;0");pg.wait_for_timeout(600);shot()
  E("talk(npcs.find(n=>n.id==='shop'));0");pg.wait_for_timeout(300);shot()
  for i in range(2):pg.click('#dlg .bs .pri');pg.wait_for_timeout(150)
  shot();pg.click('#dlg .bs .pri');pg.wait_for_timeout(150);pg.click('#dlg .bs .pri');pg.wait_for_timeout(200);pg.click('#dlg .bs .pri');pg.wait_for_timeout(500)
  print(E("JSON.stringify(P.qs._s)+$('dlg').style.display"));shot()
  E("enterMap('field1',300);0");pg.wait_for_timeout(700);E("{const p=qwPts().find(p=>p[2]==='s');P.x=p[0]-150;P.y=p[1]}0");pg.wait_for_timeout(500);shot()
  E("P.lv=700;P.job='maj8';derive();P.hp=P.mhp;P.mp=P.mmp;enterMap('crystalpalace',900);openWin('questw');0");pg.wait_for_timeout(500);shot()
  for t in 'dvh':pg.click('#wquest [data-tab=%s]'%t) if pg.query_selector('#wquest [data-tab=%s]'%t) else E("WIN.questw.body.dataset.tab='%s';qwWin();0"%t);pg.wait_for_timeout(300);shot()
  E("closeWin('questw');{const v=qvG(mapId);for(const t of qKinds(mapId))v.k[t]=60;qET=0}0");pg.wait_for_timeout(4200);E("{const m=mobs.find(m=>m.d.qe);if(m){P.x=m.x-160;P.y=m.y}}0");pg.wait_for_timeout(400);shot()
  E("qBan('依頼ランク アップ！','「うわさの人」になりました','リミットストーン ×15。依頼のお礼が、いつも 24% 多くなります。');0");pg.wait_for_timeout(900);shot()
  print(pg.errs)
