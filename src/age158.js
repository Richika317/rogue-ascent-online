/* ===== v158 装備の型落ち：次の段の装備が着られるレベルをこえた分、1レベルごとに能力が0.2%下がる（下がるのは半分まで） ===== */
const AGE_X=.002,AGE_MIN=.5;
const ageNext=lv=>{for(const x of TIER)if(x[0]>lv)return x[0];return 0};
function eqAge(it){if(!P||!it||!it.lv)return 1;const n=ageNext(it.lv);return n&&P.lv>n?Math.max(AGE_MIN,1-(P.lv-n)*AGE_X):1}
const agePct=it=>Math.round((1-eqAge(it))*1000)/10;
const ageTxt=it=>{const a=agePct(it);return a?`<span style="color:#ffb066">レベル差で能力 −${a}%</span><br>`:''};
