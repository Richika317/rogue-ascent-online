import sys;sys.path.insert(0,'/tmp')
from base import *
pre,out=sys.argv[1:3]
with sync_playwright() as pw:
 b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c);pg.set_viewport_size({'width':1240,'height':900})
 h=E("lineage('%s10').filter(j=>JOBS[j].tier>1).map(j=>`<div class=r><b>${JOBS[j].tier}次<br>${JOBS[j].name}</b>`+JOBS[j].skills.filter(k=>!SK[k].uk).map(k=>`<span>${skIcon(k,'')}<i>${SK[k].name}</i></span>`).join('')+'</div>').join('')"%pre)
 pg.evaluate("h=>{const d=document.createElement('div');d.id='ig';d.innerHTML='<style>#ig{position:fixed;inset:0;z-index:99999;background:#241a40;padding:10px;color:#fff;overflow:hidden}#ig .r{display:flex;align-items:center;gap:8px;height:96px}#ig .r>b{width:150px;font:700 15px sans-serif;color:#ffe08a}#ig .r>span{width:122px;display:flex;flex-direction:column;align-items:center;font:12px sans-serif;text-align:center}#ig .r>span>i{font-style:normal;margin-top:3px;font-size:11px;line-height:1.15}#ig .r>span>:first-child{width:60px!important;height:60px!important}#ig svg{width:60px;height:60px}</style>'+h;document.body.append(d)}",h)
 pg.wait_for_timeout(500);pg.screenshot(path=out);print(pg.errs)
