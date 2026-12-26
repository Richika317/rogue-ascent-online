/* v127 ボス用（bs）は1体だけ。威力は、その職の同じ次数でいちばん強い範囲技の 2倍（再使用0.53秒あたり）。範囲技は今までどおり */
for(const j in JOBS){const J=JOBS[j];if(J.tier<5)continue;const S=J.skills.map(k=>SK[k]).filter(s=>s&&s.m&&!s.ult&&/^(melee|proj|zone|dash)$/.test(s.t)),tot=s=>s.m*(s.hits||1)*(s.mh||1)*(1+s.gr*(s.max-1)),Z=J._Z=Math.max(...S.filter(s=>!s.bs).map(tot),(JOBS[J.from]._Z||0)*PFN[J.tier]);
 J.skills.sort((a,b)=>{const r=k=>SK[k].bs?0:/^(melee|proj|zone|dash|summon)$/.test(SK[k].t)&&!SK[k].ult?1:2;return r(a)-r(b)});
 for(const s of S)if(s.bs){s.n=1;delete s.pierce;delete s.aoe;s.m=+(s.m*2*Z*s.cd/.533/tot(s)).toFixed(4);if(s.t==='melee')s.r=Math.round(s.r*1.12)}else s.ar=1}
