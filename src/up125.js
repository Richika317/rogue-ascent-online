/* ===== v125 前の技を強くするコア：同じ技に付いたコアの効果は足し算 ===== */
const UPM={};for(const k in SK)if(SK[k].up)for(const q of SK[k].up)(UPM[q]=UPM[q]||[]).push(k);
const UPV=.01,upOf=id=>{const L=UPM[id];if(!L||!P)return null;let m=0,n=0,r=0,c=0;for(const k of L){const lv=P.sk[k]||0;if(!lv||!lineage(P.job).some(j=>JOBS[j].skills.includes(k)))continue;m+=lv*UPV;if(lv>=15){n+=2;r+=.03}if(lv>=SK[k].max)c+=.1}return m?{m:1+m,n,r:1+r,c:1-Math.min(.25,c)}:null};
const skUp=id=>{const s=SK[id],u=s&&upOf(id);if(!u)return s;const o={...s,m:s.m&&s.m*u.m,cd:s.ult?s.cd:+(s.cd*u.c).toFixed(3)};if(s.n>1)o.n=s.n+u.n;for(const q of['r','h','bk'])if(s[q]&&!s.ult)o[q]=Math.round(s[q]*u.r);return o};
