/* ===== v147 いろいろな地形の狩場 =====
   もとの狩場の名前・色・敵はそのまま、足場・広さ・ポータルの高さだけを作り直す。L＝左の出入口、R＝右（先へ進む）の出入口 */
const TERRAIN={canyon:'valley',quarry:'pit',lakeside:'wide',cliff:'climb',alley:'floors',sewer:'floors',ironfort:'wide',volcano:'valley',skygarden:'isles',astraltower:'tower',highland:'hills',skypeak:'climb',undercity:'descend',abyss:'descend',forest:'tree',
 moonshore:'wide',clockcity:'tower',icepalace:'floors',starabyss:'descend',mirrorwood:'tree',thunderfield:'isles',voidgarden:'hills',genesis:'peak',cloudsea:'isles',starsea:'descend',sunshrine:'floors',eclipsekeep:'tower',deepgreen:'tree',crystalhollow:'valley',sunkencity:'floors',dragongrave:'wide',
 ghostroad:'wide2',bonecrypt:'descend',bloodrose:'hills',shadowchapel:'tower',cloudgarden:'isles',thunderhall:'floors',crystalpalace:'climb',sanctum:'peak',stardesert:'wide2',timerift:'isles',voidsea:'wide',lastgate:'tower',paperfield:'hills',colorsea:'wide',wordforest:'tree',dawnhill:'climb'};
const TERN={valley:'谷',pit:'採掘場',wide:'広い平地',wide2:'とても広い平地',climb:'上へ登る山',floors:'何階もある建物',isles:'浮島',tower:'高い塔',hills:'丘',descend:'下へ降りる穴',tree:'大きな木',peak:'まん中が高い山'};
/* 高さ u は地面から上へ。段の間は150まで（上ジャンプ1回）、坂道は100（ふつうのジャンプ） */
function terrGen(ty,seed){let r=seed;const R=()=>(r=(r*9301+49297)%233280)/233280,p=[],add=(x,u,w,f)=>{p.push({x:Math.round(x),u:Math.round(u),w:Math.round(w),...(f?{f:1}:{})});return p.length-1};let w=3600,H=0,L=null,E=null,trunk=null;
 if(ty==='wide'||ty==='wide2'){w=ty==='wide'?5600:7600;let k=0;for(let x=260;x<w-700;k++){const q=k%4;
   if(q===0){add(x,150,460+R()*160);x+=800}
   else if(q===1){add(x,150,860);add(x+140,300,580);add(x+290,450,280);x+=1060}
   else if(q===2){add(x,150,340);add(x+300,290,360);add(x+620,150,340);x+=1140}
   else{add(x,150,1040+R()*200);add(x+80+R()*300,300,420);x+=1420}}}
 else if(ty==='tower'||ty==='descend'){w=1900;const N=15;for(let i=1;i<=N;i++){const y=i*145;if(i===N){L=add(420,y,1060)}else if(i%5===0){add(110,y,560);add(1230,y,560);add(720,y,460)}else if(i%2)add(700+R()*80,y,1000);else add(160+R()*80,y,1020)}
   if(ty==='tower'){E=L;L=null}}
 else if(ty==='climb'){w=4700;let x=520,y=0;for(let i=0;i<12;i++){y+=100;const big=i%3===2,q=big?560:260;add(x,y,q,1);x+=q-60;if(big){add(x-420,y+150,300)}}E=add(x,y+100,Math.max(420,w-x-60),1);for(let q=1500;q<w-700;q+=760){add(q,150,480);if(q>2100)add(q+90,300,400)}}
 else if(ty==='peak'){w=4400;const c=w/2;for(let i=1;i<=9;i++){const q=300,o=c-2020+i*190;if(i<9){add(o,i*100,i%3===0?380:q,1);add(w-o-(i%3===0?380:q),i*100,i%3===0?380:q,1)}else add(c-380,i*100,760,1)}for(const u of[150,300,450])add(c-520+u*.5,u,1040-u);add(c-230,1045,460)}
 else if(ty==='valley'||ty==='pit'){w=4000;const n=ty==='valley'?8:5;for(let i=0;i<=n;i++){const y=(n+1-i)*100,x=i?320+i*150:40,q=i?i%3===0?400:230:460;const a=add(x,y,q,1),b=add(w-x-q,y,q,1);if(!i){L=a;E=b}}
   const m=w/2;if(n>6){add(m-420,150,840);add(m-250,300,500);add(m-620,450,420);add(m+200,450,420);add(m-260,590,520)}else{add(m-620,150,1240);add(m-760,300,480);add(m+280,300,480);add(m-350,450,700)}}
 else if(ty==='floors'){w=2900;for(let i=1;i<=6;i++){const y=i*150;if(i%2){add(100,y,1240);add(1520,y,1280)}else{add(330,y,760);add(1210,y,560);add(1900,y,680)}}}
 else if(ty==='isles'){w=4000;for(let c=0;c<9;c++)for(let l=0;l<5;l++){if(l===4&&R()<.4)continue;add(170+c*410+(R()-.5)*40,(c%2?145:75)+l*140,300+R()*70)}}
 else if(ty==='hills'){w=5300;const S=[1,2,3,2,1,0,1,2,3,4,3,2,1,0,1,2,1];let x=300;S.forEach((s,i)=>{const q=s===3||s===4?380:240;if(s)add(x,s*100,q+20,1);if(s>=3&&i%2===0)add(x+30,s*100+150,320);if(!s){add(x-60,150,360);add(x-30,300,300)}x+=q})}
 else if(ty==='tree'){w=3400;const c=w/2;trunk=c;for(let i=1;i<=10;i++){const y=i*145,q=960-i*46;i%2?add(c-q,y,q+110):add(c-110,y,q+110);if(i%3===1&&i>1&&i<10)(i%2?add(c+260,y,320):add(c-580,y,320))}add(c-330,11*145,660)}
 for(const q of p)H=Math.max(H,q.u);return{w,H,p,L,E,trunk}}
function terrMake(id,ty){const m=MAPS[id],W=m.w,G=terrGen(ty,hash(id)%2000+7),g=Math.max(920,G.H+330),w=G.w,ms=[...new Set(m.spawns.map(s=>s[0]).filter(t=>!MOBS[t].boss))],bs=m.spawns.filter(s=>MOBS[s[0]].boss);
 m.plats=G.p.map(q=>({x:q.x,y:g-q.u,w:q.w,...(q.f?{f:1}:{})}));m.ropes=[];m.ground=g;m.h=g+106;m.w=w;m.ter=ty;m.trunk=G.trunk;m.g3=Math.min(w-260,Math.max(w*.45,1400));
 const at=(i,sd)=>i==null?null:{x:sd<0?m.plats[i].x+70:m.plats[i].x+m.plats[i].w-70,y:m.plats[i].y};const eL=at(G.L,ty==='descend'?-1:-1),eR=at(G.E,1),pL=eL||{x:70},pR=eR||{x:w-70};
 let nR=0;const inn=(e,d)=>e.x+d*90;
 for(const p of[...m.portals].sort((a,b)=>b.x-a.x)){if(p.x<400){p.x=Math.round(pL.x);if(pL.y)p.y=pL.y}else{p.x=Math.round(pR.x-(nR++)*260);if(pR.y)p.y=pR.y}}
 for(const k in MAPS)for(const p of MAPS[k].portals)if(p.to===id){if(p.tx<400)p.tx=Math.round(inn(pL,1));else if(p.tx>W-500)p.tx=Math.round(inn(pR,-1))}
 if(m.npcs)m.npcs=m.npcs.map(([n,x])=>[n,x>W/2?w-(W-x):x]);
 /* 敵：足場の長さに合わせて置く。地面は区切って全体に */
 m.gs=[];const sp=[];let k=0;const cut=Math.max(1,Math.round((w-500)/900)),sw=(w-520)/cut;for(let i=0;i<cut;i++){const hd=ty==='wide2'?Math.max(0,(sw-460)/2):0;m.gs.push([260+i*sw+hd,260+(i+1)*sw-hd]);sp.push([ms[k++%ms.length],-10-i,/^(tower|descend|floors)$/.test(ty)?2:ty==='wide2'?7:/wide/.test(ty)?4:3])}
 m.plats.forEach((p,i)=>{if(i===G.L||i===G.E||p.w<240)return;sp.push([ms[k++%ms.length],i,(p.w>=700?3:p.w>=400?2:1)+(ty==='wide2'?1:0)])});
 let sum=sp.reduce((a,s)=>a+s[2],0);for(let i=sp.length-1;sum>(ty==='wide2'?93:62)&&i>=0;i--)if(sp[i][2]>1){sp[i][2]--;sum--}
 m.spawns=[...sp,...bs]}
for(const k in TERRAIN)if(MAPS[k])terrMake(k,TERRAIN[k]);
/* 高い所のポータルから出てきた時の、立つ高さ */
function ptY(from,x){let b=null;for(const p of M.portals)if(p.y&&Math.abs(p.x-x)<=130&&(p.to===from||!b))b=p;return b?b.y:M.ground}
/* 坂や山の足場の下を、暗い土の壁でうめる（通りぬけられる背景） */
let bkC={};function terrBack(x0,x1){if(M.trunk){const x=M.trunk,t=Math.min(...M.plats.map(p=>p.y))+10,g=M.ground+4;if(x+130>x0&&x-130<x1){const c=mix(M.dirt,'#6a4426',.55),G=cx.createLinearGradient(x-80,0,x+80,0);G.addColorStop(0,tint(c,-.35));G.addColorStop(.4,tint(c,.05));G.addColorStop(1,tint(c,-.5));cx.fillStyle=G;cx.beginPath();cx.moveTo(x-38,t);cx.quadraticCurveTo(x-52,g-260,x-70,g-80);cx.quadraticCurveTo(x-90,g-14,x-150,g);cx.lineTo(x+150,g);cx.quadraticCurveTo(x+90,g-14,x+70,g-80);cx.quadraticCurveTo(x+52,g-260,x+38,t);cx.fill();cx.strokeStyle=tint(c,-.6);cx.lineWidth=2.4;cx.stroke();cx.lineWidth=2;for(let y=t+40,i=0;y<g-60;y+=74,i++){cx.beginPath();cx.moveTo(x-22+i*17%36,y);cx.quadraticCurveTo(x-28+i*17%36,y+22,x-20+i*17%36,y+46);cx.stroke()}}}
 const F=M.plats.filter(p=>p.f&&p.x+p.w>x0&&p.x<x1);if(!F.length)return;
 let c=bkC[mapId];if(!c){bkC={};c=bkC[mapId]=dcvs(528,300,1,()=>{dirtTex(528,300,rng(hash(mapId)+9),thOf(mapId).tile);cx.fillStyle='rgba(16,10,26,.5)';cx.fillRect(0,0,528,300)})}
 cx.save();cx.beginPath();for(const p of F)cx.rect(p.x+7,p.y+8,p.w-14,M.ground-p.y);cx.clip();const a=Math.max(x0,Math.min(...F.map(p=>p.x))),b=Math.min(x1,Math.max(...F.map(p=>p.x+p.w))),y0=Math.max(cam.y-10,Math.min(...F.map(p=>p.y)));for(let x=Math.floor(a/528)*528;x<b;x+=528)for(let y=Math.floor(y0/300)*300;y<Math.min(M.ground+10,cam.y+VH);y+=300)cx.drawImage(c,x,y,528.5,300.5);cx.restore()}
