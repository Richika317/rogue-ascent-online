import sys,json;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
 b,pg=start(pw,1280,760);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
 # 全職業・全次数でおまかせ
 print(E(r"""(()=>{const bad=[],n={};for(const j in JOBS){if(!JOBS[j].tier)continue;P.job=j;P.sk={bash:1,airstep:1};for(const c of lineage(j))for(const k of JOBS[c].skills)P.sk[k]=SK[k].max;for(const q of'hb'){const L=macPick(q),f=L.filter(k=>SK[k].m&&SK[k].t!=='summon');if(f.length<2||new Set(L).size!==L.length||L.length>20)bad.push(j+q+L.length+'/'+f.length)}}
 P.job='rei9';P.sk={};for(const c of lineage('rei9'))for(const k of JOBS[c].skills)P.sk[k]=SK[k].max;const nm=q=>macPick(q).map(k=>SK[k].name+JOBS[Object.keys(JOBS).find(j=>JOBS[j].skills.includes(k))].tier);P.bmp=9e5;P.bhp=9e5;P.lv=890;derive();P.hp=P.mhp;P.mp=P.mmp;return JSON.stringify([bad,nm('h'),nm('b')])})()"""))
 E("openWin('macw');0");pg.wait_for_timeout(300);pg.click('#machunt');pg.wait_for_timeout(300);pg.click('#macboss');pg.wait_for_timeout(300);print(E("P.mac.map(m=>m.filter(Boolean).length)"));pg.screenshot(path='/home/claude/audit/mac.png')
 E("P.keys.KeyD='mc:0';closeAll();P.god=1e9;enterMap('stardesert',900);window.__c={};{const f=useSkill;useSkill=k=>{const c=P.cd[k]||0;f(k);if(!c&&P.cd[k])__c[SK[k].name]=(__c[SK[k].name]||0)+1}}0");pg.wait_for_timeout(500)
 pg.keyboard.down('d');pg.wait_for_timeout(6000);pg.keyboard.up('d');pg.wait_for_timeout(400);a=E("JSON.stringify(__c)");pg.wait_for_timeout(1500);print('押し続け6秒',a,'離したら止まる',a==E("JSON.stringify(__c)"),'召喚',E("SUMS.length"));print(pg.errs)
