import sys,json;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c);W=pg.wait_for_timeout
 def job(j,lv=None):E("P.job='%s';P.lv=%s;P.sk={bash:1,airstep:1};for(const c of lineage(P.job))for(const k of JOBS[c].skills)P.sk[k]=SK[k].max;P.bhp=9e5;P.bmp=9e5;P.eq=trialSave(P.job).eq;fixSp();derive();P.hp=P.mhp;P.mp=P.mmp;P.cd={};SUMS=[];P.keys['KeyF']='mc:0';0"%(j,lv or "JOBS['%s'].req+20"%j))
 # 1 高い所の入口：召喚獣・ペットがついて来るか
 job('rei9',890);E("enterMap('town',500);callBeasts(P.x,P.y,P.dir);enterMap('ironfort',500);0");W(300);E("(()=>{const p=MAPS.ironfort.portals.find(p=>p.to==='volcano');enterMap(p.to,p.tx)})();0");W(300);a=E("[Math.round(M.ground-P.y),SUMS.length,SUMS.map(s=>Math.round(P.y-s.y)).join(),Math.round(P.y-PET.y)]");W(4000);print('1 高い入口',a,'4秒後',E("[SUMS.map(s=>Math.round(P.y-s.y)).join(),Math.round(P.y-PET.y),Math.round(M.ground-P.y)]"))
 # 2 飛んだまま：マップ移動・死亡・転職・ボス部屋
 job('sei9');E("enterMap('town',500);0");W(300);E("P.wfJ='';0")
 def fly():
  pg.keyboard.down('KeyC');W(700);pg.keyboard.up('KeyC')
 fly();print('2 飛行',E("P.wfOn"));E("enterMap('field1',900);0");W(900);print('  マップ移動後',E("[P.wfOn,Math.round(M.ground-P.y)]"));W(1500);print('  着地',E("[P.wfOn,Math.round(M.ground-P.y),P.ground]"))
 fly();E("P.hp=0;0");W(1200);print('  飛んで死亡',E("[P.wfOn,P.flyT]"));E("doRevive();0");W(1500);print('  復活',E("[P.hp>0,P.ground,P.wfOn]"))
 E("enterBoss(0,'endthrone');0");W(4500);fly();pg.keyboard.down('ArrowUp');W(3500);pg.keyboard.up('ArrowUp');print('  ボス部屋で上へ',E("[Math.round(P.y),P.wfOn,mapId]"));fly();
 E("P.job='muk9';derive();0");W(400);print('  飛べない職へ',E("[P.wfOn||0,P.flyT||0]"));W(1500);print('   落ちる',E("[P.ground,P.wfOn||0]"))
 # 3 戦乙女の重さ
 E("enterMap('stardesert',2000);0");job('sei9',890);E("P.god=1e9;P.mac=macClean([macPick('h')]);window.__tx=0;0");pg.keyboard.down('KeyF');r=[]
 for i in range(5):
  r.append(round(pg.evaluate("()=>new Promise(r=>{let n=0,a=performance.now();const f=()=>{if(++n>30)r((performance.now()-a)/30);else requestAnimationFrame(f)};f()})"),1));r.append(E("texts.length"))
 pg.keyboard.up('KeyF');print('3 1コマms/文字数',r)
 job('muk9',890);E("P.mac=macClean([macPick('h')]);0");pg.keyboard.down('KeyF');r=[]
 for i in range(3):r.append(round(pg.evaluate("()=>new Promise(r=>{let n=0,a=performance.now();const f=()=>{if(++n>30)r((performance.now()-a)/30);else requestAnimationFrame(f)};f()})"),1));r.append(E("texts.length"))
 pg.keyboard.up('KeyF');print('  くらべ 剣そのもの',r)
 # 4 古いセーブ：まとめたバフのキー・消えた入口
 print('4',E("(()=>{P.job='muk9';P.keys.KeyG='sk:kamuiki';P.mp=P.mmp;P.cd={};P.actT=0;for(const k in PB)delete PB[k];useSkill('kamuiki');return Object.keys(PB).join()})()"))
 # 5 電球と窓
 E("enterMap('town',500);P.job='warrior';P.lv=60;0");W(700);pg.evaluate("document.getElementById('jbulb').click()");W(200);pg.click('#jbq');W(400);print('5 分岐',[t for t in pg.locator('#dlg .bs button').all_inner_texts()]);E("closeAll();0")
 # 6 ロードしたとき高い所
 E("P.job='muk9';P.lv=890;enterMap('sky' in MAPS?'sky':'astraltower',300);persist();0")
 print('6 ',pg.errs)
 # 7 全マップを出入り
 print('7',E("(()=>{const bad=[];for(const m in MAPS){if(m==='trial')continue;try{enterMap(m,MAPS[m].bossRoom?200:300);updateMobs(.03);updatePlayer(.03);terrain();if(!isFinite(P.y)||P.y>M.ground+1)bad.push(m);for(const q of mobs)if(!isFinite(q.x)||q.x<0||q.x>M.w||q.y>M.ground+1||q.x1<q.x0)bad.push(m+':'+q.type)}catch(e){bad.push(m+' '+e.message)}}return[Object.keys(MAPS).length,[...new Set(bad)]]})()"),pg.errs)
