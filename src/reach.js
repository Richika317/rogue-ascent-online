/* ===== v070 転職するほど広くなる：2次・3次の技の射程・高さ・当たる数 =====
   sk.fz は近接技のエフェクトを大きくする倍率 */
const REACH={2:{melee:[1.3,1.25,2],dash:[1.3,1.25,2],zone:[1.2,1.2,3],proj:[1.15,1,2],mv:[1.25,1.2,2]},3:{melee:[1.7,1.5,4],dash:[1.7,1.5,4],zone:[1.5,1.5,6],proj:[1.3,1,4],mv:[1.45,1.45,4]}};
for(const j in JOBS){const J=JOBS[j],T=REACH[J.tier];if(!T)continue;
 for(const k of J.skills){const s=SK[k],q=T[s.t];if(!q||!s.m)continue;const near=s.t==='mv'&&/blink|far|pull|multi/.test(s.mv);
  if(s.r&&!near&&s.mv!=='back'){const r0=s.r;s.r=Math.min(s.t==='zone'?(J.tier===2?560:640):s.t==='proj'?760:999,Math.round(s.r*q[0]/10)*10);if(s.t==='melee'||s.t==='dash')s.fz=+(s.r/r0).toFixed(2)}
  if(s.h)s.h=Math.round(s.h*q[1]);if(s.t!=='proj'||s.pierce){if(!(s.t==='mv'&&s.mv==='blink'))s.n=(s.n||1)+(s.n===1||!s.n?J.tier-1:q[2])}}}
/* 通常攻撃：段階ごとに広く、当たる数も増える */
for(const tier of[2,3])for(const j in JOBS){const J=JOBS[j];if(J.tier!==tier)continue;const from=JOBS[J.from].basic,own=J.basic,b=J.basic={...(own||from)};b.fxid=own?'b_'+j:from.fxid||'b_'+J.from;const pr=b.t==='proj';
 if(pr){b.r=Math.max(b.r,Math.round(from.r*1.12))}else{b.r=Math.max(b.r,Math.round(from.r*1.3));b.h=Math.max(b.h||66,Math.round((from.h||66)*1.2));b.n=Math.max(b.n||1,(from.n||1)+1);}}
