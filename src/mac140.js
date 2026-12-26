/* マクロに入れられない技：パッシブとバフ */
const macNg=id=>!SK[id]||/^(pas|pbuff|buff)$/.test(SK[id].t);
/* ===== v140 マクロの「おまかせ」：狩り用・ボス用の技を、いまの職業から自動でならべる ===== */
/* 召喚が先、次に強い順。バフと奥義（画面全体の攻撃）は入れない。1周の時間（動き0.24秒ずつと、再使用の時間の長いほう）あたりの合計がいちばん大きくなる数だけ入れる */
function macPick(kind){
 const p=P,own=lineage(p.job).flatMap(j=>JOBS[j].skills).filter(k=>SK[k]&&p.sk[k]>0),tot=k=>{const s=skUp(k)||SK[k];return s.m*(s.hits||1)*(s.mh||1)*(1+(s.gr||.06)*(p.sk[k]-1))};
 const sum=own.filter(k=>SK[k].t==='summon'),kb=sum.filter(k=>SK[k].kb).pop(),S=[...(kb?[kb]:[]),...sum.filter(k=>!SK[k].kb).slice(-2)];
 const fight=own.filter(k=>SK[k].m&&!SK[k].ult&&/^(melee|proj|zone|dash)$/.test(SK[k].t)),hunt=fight.filter(k=>(SK[k].n||1)>=3),val=kind==='h'?k=>tot(k)*Math.min(12,SK[k].n||1):tot;
 let L=(kind==='h'&&hunt.length?hunt:fight).sort((a,b)=>val(b)-val(a));const top=L.length?val(L[0]):0;L=L.filter((k,i)=>i<2||val(k)>=top*.08).slice(0,6);
 return[...S,...L].slice(0,MAC_K)}
function macAuto(kind){
 const L=macPick(kind);if(!L.length||!L.some(k=>SK[k].m&&SK[k].t!=='summon')){toast('まだ、ならべられる攻撃の技がありません');return}
 let n=macLen(macTab)?P.mac.findIndex((_,i)=>!macLen(i)):macTab;if(n<0){toast('空いているマクロがありません。どれかを空にしてね');return}
 P.mac[n]=Array.from({length:MAC_K},(_,k)=>L[k]||null);macTab=n;sfx('buy',.6);refreshWins();persist();
 toast(`マクロ${n+1} を${kind==='h'?'狩り':'ボス'}用にしました`+(Object.values(P.keys).includes('mc:'+n)?'':'。下の M'+(n+1)+' をキーに置いてね'))}
/* まだ続いている召喚・強化は、マクロでは出し直さない */
const macOn=s=>s.t==='pbuff'?(()=>{const b=PB[s.buf];return!!b&&b.until-performance.now()>8000})():s.t==='summon'?SUMS.some(q=>!q.o&&(s.kb?KBST[q.id]:q.id===s.id)&&q.t<(q.sk.life||30)-4&&(!s.fix||Math.abs(q.x-P.x)<420)):false;
