# 系統の技の一覧： lsk.py 2次職のid
import sys,subprocess
q="(()=>{const L=Object.keys(JOBS).filter(j=>JOBS[j].tier>1&&lineage(j)[2]==='%s').sort((a,b)=>JOBS[a].tier-JOBS[b].tier);return L.map(j=>j+' '+JOBS[j].tier+' '+JOBS[j].name+'\\n'+JOBS[j].skills.filter(k=>SK[k].t!=='pas').map(k=>{const s=SK[k];return '  '+k+' '+s.name+' t='+s.t+(s.ult?' ULT':'')+(s.u5?' u5':'')+' r='+(s.r||'')+' h='+(s.h||'')+' n='+(s.n||'')+' hits='+(s.hits||'')+(s.pierce?' pierce':'')+(s.bs?' bs':'')+(s.beast?' beast='+s.beast:'')+(s.aoe?' aoe='+s.aoe:'')+(s.bk?' bk='+s.bk:'')+(s.mv?' mv='+s.mv:'')+(s.dist?' dist='+s.dist:'')+' sfxd='+(SFXD[k]?1:0)+' | '+(s.tip||'').slice(0,70)}).join('\\n')).join('\\n')})()"%sys.argv[1]
o=subprocess.run(['python3','q.py',q],capture_output=True,text=True).stdout
print('\n'.join(l for l in o.split('\n') if l[:1] in ' abcdefghijklmnopqrstuvwxyz' and 'accounts' not in l and l.strip()))
