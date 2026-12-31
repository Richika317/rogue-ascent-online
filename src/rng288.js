/* ===== v288 狩りが遅い4職業（剣聖・パラディン・忍者・暗殺者）の範囲を広げる。威力・ボス用の1体技・移動技・奥義は変えない。RX=横（2次から順）、HX=高さの下限 ===== */
{const RX={kensei:[1.42,1.3,1.27,1.22,1.17,1.14,1.12,1.1,1.09],paladin:[1.42,1.3,1.28,1.2,1.16,1.13,1.12,1.1,1.08],nin2:[1.5,1.35,1.34,1.27,1.22,1.2,1.18,1.17,1.16],assassin:[1.42,1.2,1.18,1.12,1.1,1.08,1.07,1.06,1.05]},HX=[160,175,190,0,0,0,0,0,0],HZ=[0,218,242,268,294,320,348,378,412];
for(const j in JOBS){const L=lineage(j),a=RX[L[2]],t=JOBS[j].tier,f=a&&a[t-2];if(!f)continue;for(const k of JOBS[j].skills){const s=SK[k];if(!s||!s.m||!s.r||s.ult||s.bs||s.uk||s.t==='mv'||s.t==='tele'||!(s.n>1))continue;s.r=Math.round(s.r*f);if(s.bk)s.bk=Math.round(s.bk*f);s.h=Math.max(Math.round(s.h*(1+(f-1)*.7)),(s.t==='zone'?HZ:HX)[t-2]);if(s.fz)s.fz*=f}}
/* 一度に当たる数（2〜3次だけ） */
for(const[k,n]of[['pbrush',12],['gbash',12],['aegisrush',14],['judgehammer',14],['shadowclone',12],['assassinate',6]])SK[k].n=Math.max(SK[k].n,n);SK.gbash.fz*=1.15}
