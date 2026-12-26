/* ===== v147 人のふちどり（自分＝緑・NPC＝白・ほかの人＝青。設定で変えられる） ===== */
const OLD={olMe:'#4ae05a',olNpc:'#ffffff',olOt:'#3f9bff'},olM=new WeakMap();let OLW='';
const olSet=k=>OLW=k&&OPT.ol?OPT[k]:'';
/* 人の絵と同じ形を、色で少し太らせたもの。絵1枚につき1回だけ作る */
function olCv(s,c){let m=olM.get(s);if(!m)olM.set(s,m={});if(m[c])return m[c];const o=document.createElement('canvas'),w=o.width=s.width,h=o.height=s.height,x=o.getContext('2d');for(let i=0;i<16;i++)x.drawImage(s,Math.round(Math.cos(i*.3927)*2),Math.round(Math.sin(i*.3927)*2));x.globalCompositeOperation='source-in';x.fillStyle=c;x.fillRect(0,0,w,h);return m[c]=o}
