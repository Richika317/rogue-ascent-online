/* ===== v137 召喚士：転職するたびに契約獣が1体ふえる（2次で2体 … 9次で9体、10次で10体） ===== */
/* ひとつの「契約獣」の技で、覚えた契約獣が全部出る。6〜9次の獣は、前からある枠（up6r_〜）をそのまま使うので、振ったポイントは消えない */
const KBST={smfawn:2,smwolf:2,smbird:3,smdragon:4,smraijuu:5};
{JOBS.shoukan.skills.splice(1,0,'smfawn');
 SK.smfawn={...SK.smwolf,id:'smfawn',name:'契約獣・子鹿',beast:'sm_fawn',ic:'#e0a878',max:1,free:1,mp:0,m:+(SK.smwolf.m*.8).toFixed(4),tip:'はじめての契約獣。転職すると自動で覚える。強さは「契約獣・月狼」のレベルに合わせて上がる。'};
 const N={6:['天馬','sm_pegasus','#c8e0ff','空をかける白い天馬。光の羽を降らせる。'],7:['青龍','sm_seiryudragon','#5ad0c8','四神の一柱、水をあやつる龍。敵の足元から水柱を上げる。'],8:['グリフォン','sm_griffonbird','#e0c8ff','天獣界の空の王。風の爪で、まとめて切り裂く。'],9:['始まりの獅子','sm_leo','#ffd86a','いちばん最初に生まれた獣。ひとほえで光が落ちる。']};
 for(const j of lineage('rei9')){const t=JOBS[j].tier;if(t<6)continue;const L=JOBS[j].skills,k=L.find(q=>/^up\dr_/.test(q)),b=SK[L.find(q=>SK[q].bs)],[n,be,ic,tip]=N[t];
  const V=b.m*(b.hits||1)*(b.mh||1)*(1+(b.gr||.06)*(b.max-1))/b.cd,life=120,per=1.1,hits=4,gr=.02,B=V*{6:.4,7:.5,8:.6,9:.64}[t]/(1+.7*(t-1));
  SK[k]={id:k,name:'契約獣・'+n,max:30,t:'summon',mp:Math.round(b.mp*4)||400,cd:3,ic,tip,beast:be,life,per,r:520+(t-6)*30,n:10+(t-6),hits,mag:1,sp:[3,.3],gr,m:+(B*per/hits/(1+gr*29)).toFixed(4),...(t===7?{gd:1}:{})};
  L.splice(L.indexOf(k),1);L.splice(3,0,k);KBST[k]=t}
 for(const k in KBST){SK[k].kb=1;SK[k].tip+='この技を使うと、覚えた契約獣が全部いっしょに出る。弱い獣も、いちばん強い獣の7割の強さまで上がる。'}}
const kbDps=(k,lv)=>{const s=SK[k];return s.m*(s.hits||1)*(1+(s.gr||.06)*(lv-1))/s.per};
/* いっしょに出す獣：o=ほかの人なら、その職業で覚えられる獣を全部 */
function callBeasts(x,y,dir,o){const J=o?o.job:P.job,L=lineage(J).flatMap(j=>JOBS[j].skills).filter(k=>KBST[k]&&(o||P.sk[k]>0)),lvOf=k=>k==='smfawn'?Math.max(1,P.sk.smwolf||1):P.sk[k]||1,mx=o?0:Math.max(...L.map(k=>kbDps(k,lvOf(k)))),life=Math.max(...L.map(k=>SK[k].life));
 SUMS=SUMS.filter(s=>s.o!==o||!KBST[s.id]);L.forEach((k,i)=>{const base=o?SK[k]:skUp(k)||SK[k];addSummon(k,{...base,life},lvOf(k),x,y,dir,o);const s=SUMS[SUMS.length-1];s.o=o;if(!o)s.pw*=Math.max(1,.7*mx/kbDps(k,lvOf(k)));s.at=.3+i*.09;s.t=-i*.05})}
/* 並び方：地面の獣は後ろに一列、飛ぶ獣は上に。[後ろへ, 上へ] */
const KPOS={sm_fawn:[48,0],sm_wolf:[104,0],sm_pegasus:[176,0],sm_raijuu:[262,0],sm_leo:[356,0],sm_bird:[62,96],sm_seiryudragon:[150,130],sm_dragon:[250,112],sm_griffonbird:[356,140]};
