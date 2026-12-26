/* ===== v146 街：ローグ・アセントの街に合わせた、半木造の家・屋台・街灯・噴水・石だたみ（絵は dot/town_draw.py） ===== */
const TWP={"hC":[0,0,173,320],"hC_l":[174,0,173,320],"hA":[348,0,220,280],"hA_l":[0,321,220,280],"hB":[221,321,267,240],"hB_l":[489,321,267,240],"fountain":[0,602,219,164],"lamp":[220,602,113,157],"lamp_l":[334,602,113,157],"stall":[448,602,153,127],"stall_l":[602,602,153,127],"barrel":[0,767,38,48],"flw":[39,767,56,43],"flw_l":[96,767,56,43]},TWI=new Image(),TWG=new Image();
/* [空気の色（昼＝白・夜＝青むらさき）, 屋根と日よけの色, 灯りの強さ] */
const TWM={town:['#9ea2e4','#4a62ac',1],warrior_town:['#fff0dc','#a0503c',.3],mage_town:['#9c94e8','#6a52b4',1],archer_town:['#ffffff','#4f8a58',.18],thief_town:['#8a92b8','#4c5878',1],aurora:['#ffe8ea','#b8687e',.35],eljion:['#fff6e2','#c08c44',.18],rootia:['#e6f4d8','#5f8a48',.4],noctia:['#9486e0','#6c58b0',1],asterio:['#f6f4ff','#4f7cbc',.22],omeria:['#b088e0','#96509e',1]};
const twOk=()=>TWI.complete&&TWI.naturalWidth&&TWG.complete&&TWG.naturalWidth,twOn=()=>!!(M.safe&&TWM[mapId]&&twOk());
for(const i of[TWI,TWG])i.onload=()=>{if(twOk())TER={id:null}};TWI.src='images/dot/town.webp';TWG.src='images/dot/cobble.webp';
const twC={};
function twSp(k){const id=mapId+k;if(twC[id])return twC[id];const[x,y,w,h]=TWP[k],[air,rf]=TWM[mapId],c=document.createElement('canvas');c.width=w;c.height=h;const X=c.getContext('2d',{willReadFrequently:true});X.drawImage(TWI,x,y,w,h,0,0,w,h);
 const n=s=>[1,3,5].map(i=>parseInt(s.slice(i,i+2),16)),A=n(air),R=n(rf),art=k==='fountain'||k==='barrel',nt=art&&TWM[mapId][2]<.5;
 try{const I=X.getImageData(0,0,w,h),d=I.data;for(let i=0;i<d.length;i+=4){if(!d[i+3])continue;let r=d[i],g=d[i+1],b=d[i+2];
  if(!art){if(b>r+16&&b>=g){const l=(r*.3+g*.55+b*.15)/92;r=R[0]*l;g=R[1]*l;b=R[2]*l}r=r*A[0]/255;g=g*A[1]/255;b=b*A[2]/255}
  else if(nt){/* 夜の絵を昼の明るさに */const wt=b>150&&b>r*1.25;r=Math.min(255,r*(wt?1.25:1.9)+14);g=Math.min(255,g*(wt?1.25:1.75)+12);b=Math.min(255,b*(wt?1.05:1.25)+4)}
  d[i]=r;d[i+1]=g;d[i+2]=b}X.putImageData(I,0,0)}catch(e){}
 return twC[id]=c}
function twDraw(k,x,y,s=1){const c=twSp(k),w=c.width*1.5*s,h=c.height*1.5*s,L=TWP[k+'_l'],X=Math.round(x-w/2),Y=Math.round(y-h);cx.drawImage(c,X,Y,w,h);
 if(L){const q=TWM[mapId][2],a=cx.globalAlpha,o=cx.globalCompositeOperation;cx.globalAlpha=a*q*(.9+.05*Math.sin(performance.now()/420+x));cx.globalCompositeOperation='lighter';cx.drawImage(TWI,L[0],L[1],L[2],L[3],X,Y,w,h);cx.globalAlpha=a;cx.globalCompositeOperation=o}
 if(k==='fountain'){const t=performance.now()/1000;cx.save();cx.globalCompositeOperation='lighter';for(let i=0;i<16;i++){const u=(t*.8+i*.37)%1,v=((i*53)%100)/100-.5;cx.globalAlpha=(1-u)*.7;cx.fillStyle=i%3?'#bfe4ff':'#ffffff';cx.fillRect(Math.round(x+v*w*.42),Math.round(y-h*(.62-.36*u)),2,3)}cx.restore()}}
/* 家のならび：もともとの家の場所を使い、広い街には足す */
const TWH={town:[[330,'hA'],[640,'hB'],[1290,'hA'],[1560,'hC'],[2110,'hB'],[2530,'hA'],[3010,'hC']]};
const twHouses=()=>TWH[mapId]||(M.houses||[]).map((h,i)=>[h.x+h.w/2,(M.houses.length>2?['hA','hB','hC']:['hC','hA'])[i%3]]);
function twDeco(){const H=twHouses(),po=M.portals.map(p=>p.x),free=(x,d)=>x>90&&x<M.w-90&&!po.some(p=>Math.abs(p-x)<d),o=[],use=[],put=(k,x,r,s)=>{if(!free(x,r+52)||use.some(u=>Math.abs(u[0]-x)<u[1]+r))return 0;use.push([x,r]);o.push({k,x,y:M.ground+3,s:s||1});return 1};
 const cov=(x,r)=>M.plats.some(p=>x+r>p.x&&x-r<p.x+p.w),mid=mapId==='town'?1200:M.w*.55;fo:for(const lim of[150,95,-60])for(let d=0;d<900;d+=20)for(const g of[1,-1]){const x=mid+d*g;if(cov(x,lim)||!free(x,120)||(M.npcs||[]).filter(n=>Math.abs(n[1]-x)<100).length>1)continue;if(put('fountain',x,120,.78))break fo}
 const sh=(M.npcs||[]).find(n=>n[0]==='shop');if(sh)for(const d of[-125,125,-150,150])if(put('stall',sh[1]+d,96))break;
 for(let x=150;x<M.w-100;x+=390)for(const d of[0,40,-40,80,-80,120,-120,160])if(!cov(x+d,22)&&put('lamp',x+d,22))break;
 const r=rng(hash(mapId)+9);for(const[x,k]of H){const w=TWP[k][2]*.75;put('flw',x-w*.72,34);put('barrel',x+w*.7,22);if(r()<.6)put('barrel',x+w*.7+44,20,.86)}
 return o}
function twGround(gw,gh){return dcvs(gw,gh+12,1,()=>{cx.imageSmoothingEnabled=false;cx.fillStyle='#2c2838';cx.fillRect(0,5,gw,gh+8);cx.drawImage(TWG,0,5,528,130);cx.globalCompositeOperation='multiply';cx.fillStyle=TWM[mapId][0];cx.fillRect(0,5,gw,gh+8);cx.fillStyle=LG(40,gh+10,'#ffffff','#8c86a4');cx.fillRect(0,34,gw,gh);cx.globalCompositeOperation='source-over';const q=TWM[mapId][2];if(q>.5)for(const x of[120,380]){cx.globalAlpha=.32;E(x,18,58,11,RG(x,18,58,'rgba(255,196,110,.9)','rgba(255,180,90,0)'),null);cx.globalAlpha=1}cx.fillStyle='#16121f';cx.fillRect(0,4,gw,1.6)})}
/* ===== v149 ボタンにマウスを置いた時の音「ポッ」（その場で作る。マウスだけ） ===== */
{let last=0;document.addEventListener('pointerover',e=>{if(e.pointerType!=='mouse')return;const b=e.target&&e.target.closest?e.target.closest('button'):null;if(!b||b.disabled||e.relatedTarget&&b.contains(e.relatedTarget)||!AC||AC.state!=='running'||!OPT.se)return;const n=performance.now();if(n-last<50)return;last=n;
 const t=AC.currentTime,s=AC.createOscillator(),g=AC.createGain();s.type='sine';s.frequency.setValueAtTime(420,t);s.frequency.exponentialRampToValueAtTime(760,t+.09);g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(OPT.se*.36,t+.004);g.gain.exponentialRampToValueAtTime(.0005,t+.09);s.connect(g);g.connect(SEOUT||AC.destination);s.start(t);s.stop(t+.12);window.__hv=(window.__hv||0)+1})}
