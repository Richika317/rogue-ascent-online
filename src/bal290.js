/* ===== v290 お金・強化石・狩場ボスのバランス ===== */
/* 低い装備の強化は、その帯で入るお金・石にくらべて高すぎた（お金6〜18倍）ので下げる。Lv260より上のお金・Lv210より上の石はそのまま */
{const gk=l=>Math.max(.1,Math.min(1,(l/260)**2)),sk=l=>Math.max(.25,Math.min(1,l/210)),e0=enhCost,l0=limCost;
enhCost=it=>{const c=e0(it);return{st:Math.max(1,Math.ceil(c.st*sk(it.lv))),g:Math.max(10,Math.round(c.g*gk(it.lv)/10)*10)}};
limCost=it=>{const c=l0(it);return{st:c.st,g:Math.max(10,Math.round(c.g*gk(it.lv)/10)*10)}};
/* 狩場ボス：Lv195までは数秒で倒れていたので、その先（約20秒）になめらかにつなげる */
for(const k in MOBS){const d=MOBS[k];if(!d.boss||d.room||!(d.exp>1)||d.lv>200)continue;d.hp=Math.round(d.hp*(d.lv<100?5:d.lv<150?2.2:1.5))}}
