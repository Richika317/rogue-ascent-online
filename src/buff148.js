/* ===== v148 同じ効果のバフは1つにまとめる：あとの次のバフは「前のバフの強化（パッシブ）」になる =====
   ぜんぶ最大にした時の強さは、今までのいちばん強いバフと同じ。途中でも、今までより弱くならない */
const BUPS={};
for(const j of Object.keys(JOBS).sort((a,b)=>JOBS[a].tier-JOBS[b].tier)){const pre=lineage(j).slice(0,-1).flatMap(q=>JOBS[q].skills);for(const k of JOBS[j].skills){const s=SK[k];if(s.t!=='pbuff')continue;const b=pre.find(q=>SK[q].t==='pbuff'&&SK[q].buf===s.buf);if(!b)continue;const top=Math.max(...pre.filter(q=>q===b||SK[q].bup===b).map(q=>(SK[q].v0||SK[q].v)*SK[q].max));
 Object.assign(s,{t:'pas',p:{},bup:b,v0:s.v,bv:Math.max(.0002,(s.v*s.max-top)/s.max),tip:`「${SK[b].name}」が強くなる。覚えるだけで効く。`});delete s.mp;delete s.cd;delete s.v;(BUPS[b]=BUPS[b]||[]).push(k)}}
/* 今の強さと長さ [効果, 秒] */
function bufVal(id,lv){const s=SK[id];let v=s.v*lv,d=60+lv*3,m=v;const L=P?lineage(P.job).flatMap(j=>JOBS[j].skills):[];for(const k of BUPS[id]||[]){const l=L.includes(k)?P.sk[k]||0:0;if(!l)continue;v+=SK[k].bv*l;m=Math.max(m,SK[k].v0*l);d=Math.max(d,60+l*3)}return[Math.max(v,m),d]}
/* 強化だけ覚えて、もとのバフを覚えていない人には、もとのバフをLv1で渡す */
function bufFix(){if(!P||!P.sk)return;for(const j of lineage(P.job))for(const k of JOBS[j].skills)if(P.sk[k]>0&&SK[k].bup&&!(P.sk[SK[k].bup]>0))P.sk[SK[k].bup]=1}
