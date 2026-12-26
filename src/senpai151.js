/* ===== v151 サブキャラ育成ボーナス：自分のほかの、いちばんレベルの高いキャラを超すまで、経験値が「そのレベル×0.1%」ふえる ===== */
const SEN_X=.1,senTop=i=>CH.list.reduce((a,c,k)=>k!==i&&c&&c.lv>a?c.lv:a,0),senPct=(i,lv)=>{const t=senTop(i);return t>=lv&&lv<MAX_LV?t*SEN_X:0};
const senTxt=v=>'+'+(Math.round(v*100)/100)+'%';let senF=0;
/* 1より小さい分は、ためておいて次に足す */
function senAdd(e){const v=TRIAL||!(e>0)?0:senPct(CH.cur,P.lv);if(!v)return 0;senF+=e*v/100;const n=Math.floor(senF+1e-9);senF-=n;return n}
