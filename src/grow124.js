/* ===== v124 5〜10次の技の目安。4次の真ん中の値から始めて、1次ごとに少しずつ伸ばす =====
   pow＝1回の威力の合計（最大レベル・全段）、cd＝クールタイム、n＝当たる数。範囲と移動は RANGE_G。
   レベル・装備でも強くなるので、技そのものは1次ごとに約8%だけ強くする（10次で4次の約1.6倍。クールタイムと合わせて1秒あたり約2倍） */
const GROW=t=>Math.pow(1.08,t-4),SKILL_G={
 melee:{pow:t=>10.8*GROW(t),cd:t=>.55-(t-4)*.015,n:t=>12+(t-4)},
 dash:{pow:t=>7.9*GROW(t),cd:t=>.7-(t-4)*.02,n:t=>14+(t-4)},
 proj:{pow:t=>7.3*GROW(t),cd:t=>.45-(t-4)*.012,n:t=>10+(t-4)},
 zone:{pow:t=>14.6*GROW(t),cd:t=>1.2-(t-4)*.05,n:t=>18+(t-4)},
 mv:{pow:t=>1.3*GROW(t),cd:t=>.36-(t-4)*.015,n:t=>10+(t-4)},
 summon:{pow:t=>9.3*GROW(t),cd:t=>3-(t-4)*.1,n:t=>9+(t-4)},
 ult:{pow:t=>313*GROW(t),cd:()=>30,n:()=>30}};
/* 5次からの技を目安に収める：範囲は目安の1.1倍まで、威力は目安の±20%（単体向きの技は最大1.8倍）、クールタイムは目安より短くしない */
function fitTier(s,t){
 const k=s.ult?'ult':s.t,g=SKILL_G[k],R=RANGE_G,top=(v,m)=>v?Math.round(Math.min(v,m)):v;if(t<5)return s;
 if(k==='melee'||k==='dash'){s.r=top(s.r,R.melee(t)*1.1);s.h=top(s.h,R.meleeH(t)*1.1);s.dist=top(s.dist,R.move(t)*1.1)}
 else if(k==='zone'){s.r=top(s.r,R.zone(t)*1.1);s.h=top(s.h,R.zoneH(t)*1.1)}
 else if(k==='ult'){s.r=Math.round(R.ult(t));s.h=Math.round(R.ultH(t))}
 else if(k==='proj')s.r=top(s.r,R.proj(t)*1.1);
 else if(k==='mv'){s.dist=top(s.dist,R.move(t)*1.25);s.r=top(s.r,R.moveR(t)*1.1);s.h=top(s.h,300)}
 else if(k==='summon')s.r=top(s.r,R.zone(t)*1.15);
 else if(k==='heal')s.r=top(s.r,460);
 if(!g)return s;const n0=Math.round(g.n(t));if(s.n)s.n=Math.min(s.n,n0);s.cd=+Math.max(s.cd||0,g.cd(t)).toFixed(3);
 if(s.m){const c=(s.hits||1)*(s.mh||1)*(1+(s.gr||.06)*((s.max||1)-1)),one=(s.n||1)<=3&&k!=='summon'&&k!=='mv',w=s.m*c,lo=g.pow(t)*(k==='mv'?0:.8),hi=g.pow(t)*(one?1.8:1.2)*(k==='mv'?3:1)*Math.max(1,Math.min(1.6,s.cd/g.cd(t)));s.m=+(Math.max(lo,Math.min(hi,w))/c).toFixed(4)}
 return s}
/* 5次の技：土台（4次の技）の最終的な強さから決める。1回の威力の合計は PF5 倍、MPは1.25倍。通常攻撃も4次のものを少し伸ばす */
const PF5=1.12;
for(const j in JOBS){const J=JOBS[j];if(J.tier!==5)continue;{const f=JOBS[J.from].basic;J.basic={...f,m:+(f.m*1.12).toFixed(4),r:Math.round(f.r*1.05),h:f.h&&Math.round(f.h*1.05)}}
 for(const id of J.skills){const s=SK[id],o=SK[s.like];if(s.ult){const u=JOBS[J.from].skills.map(k=>SK[k]).find(k=>k.ult);s.m=+(u.m*(1+u.gr*(u.max-1))/(1+s.gr*(s.max-1))*1.25).toFixed(4);s.cd=u.cd;s.mp=Math.round(u.mp*1.25);continue}
  if(!o)continue;s.cd=o.cd;s.mp=Math.round((o.mp||0)*1.25);const tot=k=>(k.hits||1)*(k.mh||1)*(1+(k.gr||.06)*((k.max||1)-1));
  if(o.m)s.m=+(o.m*tot(o)/tot(s)*PF5).toFixed(4);else delete s.m;
  for(const [q,f] of [['r',1.07],['h',1.07],['dist',1.06],['bk',1.07]])if(o[q]&&!(s.t==='heal'))s[q]=Math.round(o[q]*f);if(o.r&&s.fz!==undefined)s.fz=+((o.fz||1)*1.07).toFixed(3);if(o.n>1&&!/heal|mv/.test(s.t))s.n=o.n+1}}
for(const j in JOBS)if(JOBS[j].tier>4)for(const id of JOBS[j].skills){const s=SK[id];if(!s||s._ft||s.t==='pas'||s.t==='pbuff')continue;s._ft=1;const m=s.m,cd=s.cd;fitTier(s,JOBS[j].tier);if(s.like||s.ult){if(m)s.m=m;s.cd=s.ult?cd:+(cd*.97).toFixed(3)}}
