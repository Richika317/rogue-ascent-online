/* ===== v145 チャンネルは自動で決める：1から順に見て、いっぱい（CH_FULL人）でない所へ。全部いっぱいなら、いちばん空いている所へ。自分で選んだら、それを使う ===== */
const CH_FULL=20;let chMan=false;
function chCount(){const c=Array(CHN+1).fill(0);if(room)try{for(const pe of room.peers()){const r=pe.presence?.ra;if(r&&!pe.sameTab)c[Math.max(1,Math.min(CHN,+r.ch||1))]++}}catch(e){}return c}
function chAuto(){if(chMan)return myCh;const c=chCount();let b=0;for(let n=1;n<=CHN&&!b;n++)if(c[n]<CH_FULL)b=n;if(!b){b=1;for(let n=2;n<=CHN;n++)if(c[n]<c[b])b=n}return myCh=b}
