/* v092 範囲と移動を次数ごとの目安に合わせる。10次で画面いっぱい（前に約600）になるように逆算した線の上に乗せる。
   新しい次数の技を作る時は RANGE_G の線を目安にする（奥義だけは1段広い） */
const RANGE_G={ // 次数tの目安（t=1〜10）
 melee:t=>110+t*20,meleeH:t=>86+t*11,zone:t=>300+t*30,zoneH:t=>165+t*24,proj:t=>420+t*24,ult:t=>400+t*24,ultH:t=>300+t*28,move:t=>190+t*16,moveR:t=>330+t*28,cd:t=>.42-t*.015};
const RANGE_F={ // 今の技に掛ける倍率（1〜4次）
 melee:[1,1,.86,.72,.66],meleeH:[1,1,.92,.66,.7],dash:[1,1,.86,.8,.56],zone:[1,.76,.72,.61,.6],zoneH:[1,.84,.74,.56,.52],proj:[1,.83,.84,.68,.67],mv:[1,.9,.78,.75,.74],mvR:[1,.8,.8,.64,.62],mvH:[1,1,.85,.68,.66],summon:[1,1,.85,.78,.66],heal:[1,1,1,.8,.66]};
{const done=new Set(),cl=(v,m)=>Math.round(Math.min(v,m));
for(const j in JOBS){const J=JOBS[j],t=J.tier;if(!t||t>4)continue;const G=k=>RANGE_G[k](t),F=k=>RANGE_F[k][t];
 if(J.basic&&!done.has(J.basic)){done.add(J.basic);const b=J.basic;b.r=b.t==='proj'?cl(b.r,430+t*15):cl(b.r,92+t*14)}
 for(const id of J.skills){const s=SK[id];if(done.has(s))continue;done.add(s);const r0=s.r;
  if(s.t==='melee'||s.t==='dash'){if(s.r)s.r=cl(s.r*F('melee'),G('melee')*1.35);if(s.h)s.h=cl(s.h*F('meleeH'),G('meleeH')*1.3);if(s.dist)s.dist=cl(s.dist*F('dash'),G('move')*1.1)}
  else if(s.t==='zone'){if(s.ult){s.r=G('ult')|0;s.h=G('ultH')|0}else{s.r=cl(s.r*F('zone'),G('zone')*1.1);if(s.h)s.h=cl(s.h*F('zoneH'),G('zoneH')*1.2)}}
  else if(s.t==='proj'){if(s.r)s.r=cl(s.r*F('proj'),G('proj')*1.12)}
  else if(s.t==='mv'){if(s.dist)s.dist=cl(s.dist*F('mv'),G('move')*1.25);if(s.r)s.r=cl(s.r*(s.mv==='back'?F('proj'):F('mvR')),s.mv==='far'?G('moveR')*1.25:G('moveR')*1.1);if(s.h)s.h=cl(s.h*F('mvH'),300);if(s.cd&&s.mv!=='fly')s.cd=Math.max(s.cd,+G('cd').toFixed(2))}
  else if(s.t==='summon'){if(s.r)s.r=cl(s.r*F('summon'),G('zone')*1.15)}
  else if(s.t==='heal'){if(s.r)s.r=cl(s.r*F('heal'),420)}
  if(r0&&s.r&&s.r!==r0){const f=s.r/r0;if(s.bk)s.bk=Math.round(s.bk*f);if(/melee|dash|zone/.test(s.t))s.fz=+((s.fz||1)*f).toFixed(3)}}}}
