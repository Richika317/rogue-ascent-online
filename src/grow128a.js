/* ===== v127 次数が上がったら、範囲も威力も必ず前の次より上にする ===== */
const _TOT=s=>s.m*(s.hits||1)*(s.mh||1)*(1+(s.gr||.06)*((s.max||20)-1)),_FGT=J=>J.skills.map(k=>SK[k]).filter(s=>s&&s.m&&!s.ult&&/^(melee|proj|zone|dash)$/.test(s.t)),_AR=J=>_FGT(J).filter(s=>!s.bs&&(s.n||1)>1),_BX=s=>/^(zone|melee)$/.test(s.t);
/* 前の次数で、いちばん強い・広い値（範囲技がない次は、さらに前を見る） */
const _PREV=(J,f)=>{for(let j=J.from;j&&JOBS[j]&&JOBS[j].tier;j=JOBS[j].from){const v=f(JOBS[j]);if(v>0)return v}return 0},_MX=(L,g)=>L.length?Math.max(...L.map(g)):0;
function stepUp(lo,hi,G){for(let t=lo;t<=hi;t++)for(const j in JOBS){const J=JOBS[j];if(J.tier!==t)continue;const g=G(t),A=_AR(J),X=A.filter(_BX);
 const pr=_PREV(J,q=>_MX(_AR(q).filter(_BX),s=>s.r)),ph=_PREV(J,q=>_MX(_AR(q).filter(_BX),s=>s.h||0)),pn=_PREV(J,q=>_MX(_AR(q),s=>s.n)),pw=_PREV(J,q=>_MX(_AR(q),_TOT)),p1=_PREV(J,q=>_MX(_FGT(q).filter(s=>q.tier<5||s.bs),_TOT));
 if(X.length&&pr){const b=X.reduce((a,s)=>s.r*(s.h||80)>a.r*(a.h||80)?s:a);if(b.r<pr*g.r){const f=pr*g.r/b.r;b.r=Math.ceil(pr*g.r);if(b.bk)b.bk=Math.round(b.bk*f)}if((b.h||0)<ph*g.r)b.h=Math.ceil(ph*g.r)}
 if(A.length&&pn){const b=A.reduce((a,s)=>s.n>a.n?s:a);if(b.n<pn+g.n)b.n=pn+g.n}
 if(A.length&&pw){const b=A.reduce((a,s)=>_TOT(s)>_TOT(a)?s:a),v=_TOT(b);if(v<pw*g.p)b.m=+(b.m*pw*g.p/v).toFixed(4)}
 const O=_FGT(J).filter(s=>t<5||s.bs);if(O.length&&p1){const b=O.reduce((a,s)=>((s.n||1)<=1?1e6:0)+_TOT(s)>((a.n||1)<=1?1e6:0)+_TOT(a)?s:a),v=_MX(O,_TOT);if(v<p1*g.p)b.m=+(b.m*p1*g.p/_TOT(b)).toFixed(4)}}}

