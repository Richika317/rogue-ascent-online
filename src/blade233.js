/* ===== v233 閃駆士：本当に走って、敵を切り抜ける =====
   p.kr＝いまの走り。道（seg）を1本ずつ進み、通りすぎた敵を少しおくれて斬る。走っている間、体は線になる */
let KRN=0,KRL=0;const KRK={ksugu:1,ktuna:1,kmida:1,kouf:1,kori:1},krAn=id=>{const q=SK7[id];return q&&KRK[q.an]?q.an:0},krSt=()=>performance.now()-KRL<2600?KRN:0,krIs=o=>lineage(o.job)[2]==='sen2';
const krAdd=n=>{KRN=Math.min(20,krSt()+n);KRL=performance.now()};
function krGo(id,s){const p=P,t=+/\d+/.exec(id)[0],an=krAn(id),d=p.dir,x0=p.x,y0=p.y,cl=v=>Math.max(24,Math.min(M.w-24,v)),L=[],out=(m,x)=>cl(m.x+(m.x>=x?1:-1)*(m.d.w*.5+38));if(p.rope){p.rope=null}
 const ok=m=>alive(m),near=(x,y,used,first)=>{let b=null,v=1e9;for(const m of tg()){if(!ok(m)||used.has(m))continue;const dx=m.x-x,dy=m.y-y;if(Math.abs(dx)>s.r+m.d.w*.5||dy>s.h*.8||dy<-s.h)continue;const c=Math.abs(dx)+Math.abs(dy)*1.7+(first&&dx*d<-m.d.w*.5?260:0)-(m.d.boss?2000:0);if(c<v){v=c;b=m}}return b};
 if(an==='ksugu'||an==='kouf'){const x1=cl(x0+d*s.r);L.push({x:x1,y:y0,ln:1});if(an==='kouf')L.push({x:x0,y:y0,ln:1})}
 else if(an==='kori'){const m=near(x0,y0,new Set(),0);if(!m)L.push({x:cl(x0+d*s.r*.6),y:y0});else{const n=4+Math.min(10,t)-(t%2),R=m.d.w*.5+Math.min(120,70+t*6);let e=x0<=m.x?1:-1;for(let i=0;i<n;i++){L.push({x:cl(m.x+e*R),y:i===n-1?y0:Math.min(y0,m.y)-(i%3)*Math.min(70,m.d.h*.34),m,bs:n});e=-e}if((x0-m.x)*(L[L.length-1].x-m.x)<0||Math.abs(x0-m.x)<R*2)L[L.length-1].x=x0}}
 else{const used=new Set();let x=x0,y=y0;for(let i=0;i<s.n;i++){const m=near(x,y,used,!i);if(!m)break;used.add(m);const q={x:out(m,x),y:m.y,m};L.push(q);x=q.x;y=q.y}if(!L.length)L.push({x:cl(x0+d*Math.min(260,s.r*.8)),y:y0,ln:1})}
 p.kr={id,s,t,an,L,i:0,u:0,x:x0,y:y0,C:stage(x0,y0,d),mp:mapId,g:SK7[id].t?1+(SK7[id].t-6)*.05:1,h:0,T:0};p.actT=Math.max(p.actT,.12);p.vx=0;p.vy=0;sfx('dash',.5,1.3+Math.random()*.2);sfx('slash2',.4,1.5)}
function krHit(k,m,i,D){const s=k.s;if(k.an==='kori'){const q=k.L[i].bs,n=Math.max(1,Math.round(s.hits/q)),mu=s.m*s.hits/(q*n);for(let j=0;j<n;j++)setTimeout(()=>damage(m,s,mu,(i*n+j)%16),D+j*14)}else{const n=s.hits,f=k.an==='kouf'?2:1;for(let j=0;j<n;j++)setTimeout(()=>damage(m,s,s.m/f,j),D+j*Math.min(26,240/n))}}
function krTick(dt){const p=P,k=p&&p.kr;if(!k)return false;if(k.mp!==mapId||p.hp<=0||p.pull){p.kr=null;return false}
 const V=(5600+k.t*620)*(1+krSt()*.025);let B=dt*V;k.T+=dt;p.vx=p.vy=0;p.knock=0;p.actT=Math.max(p.actT,.05);p.pose='attack';
 while(B>0&&k.i<k.L.length){const g=k.L[k.i],D=Math.max(60,Math.hypot(g.x-k.x,g.y-k.y)),r=D*(1-k.u);if(B>=r){B-=r;const i=k.i,sg=OPT.fxMe>0,wy=k.an==='kori'?-44:-38,dl=Math.max(0,.02);
   if(sg){const o=k.an==='kouf'?i*-26:0;krTrail(k.C,k.t,k.x,k.y+wy+(i?o-26*(k.an==='kouf'?0:0):0),g.x,g.y+wy+o,dl,k.g)}
   const ts=g.ln?boxMobs(Math.min(k.x,g.x)-20,Math.max(k.x,g.x)+20,g.y-k.s.h*.55,g.y+10,k.s.n):g.m&&alive(g.m)?[g.m]:[];
   for(const m of ts){krHit(k,m,i,70);k.h++;if(sg&&(k.an!=='kori'||i%2===0))krCut(k.C,k.t,m.x,m.y-m.d.h*.5,.09,k.an==='kori'?1.1:1,k.an==='kmida'?4:2)}if(ts.length)krAdd(k.an==='kori'?(i%2):1);
   if(i&&i%3===0)sfx('slash2',.28,1.5+i*.04);p.dir=g.x>=k.x?1:-1;k.x=g.x;k.y=g.y;k.i++;k.u=0}else{k.u+=B/D;B=0}}
 const g=k.L[k.i];if(g){p.x=k.x+(g.x-k.x)*k.u;p.y=k.y+(g.y-k.y)*k.u;p.ground=false;return true}
 p.x=k.x;p.y=Math.min(M.ground,k.y);const fd=k.an==='kori'&&k.L[0].m?(k.L[0].m.x>=p.x?1:-1):0;p.kr=null;settle(p);p.mvL=.05;if(!p.ground)p.vy=-60;if(fd)p.dir=fd;if(k.h)sfx('blade',.35,1.6);return false}
/* 走っている時の光の玉と、のっている時（連続で斬った時）の、体からのびる線 */
function krDraw(o){if(!krIs(o)||o.hp<=0)return;const t=JOBS[o.job].tier,c=KC[t],T=performance.now()/1000;if(o.kr){cx.save();const g=o.kr.L[o.kr.i]||o.kr,a=Math.atan2(g.y-o.kr.y,g.x-o.kr.x);cx.translate(o.x,o.y-40);cx.rotate(a);for(const[l,w,q]of[[90,26,c[2]],[74,17,c[0]],[52,8,'#ffffff']]){cx.fillStyle=q;cx.beginPath();cx.moveTo(26,0);cx.lineTo(-l*.3,-w/2);cx.lineTo(-l,0);cx.lineTo(-l*.3,w/2);cx.fill()}cx.restore();return}
 const n=o===P?krSt():0;if(n<5||OPT.fxMe<=0)return;cx.save();for(let i=0;i<n/2.5;i++){const u=(T*3.4+i*.37)%1,y=Math.round((o.y-8-((i*23)%72))/2)*2,l=20+n*2.4,x=o.x-o.dir*(10+u*46);cx.globalAlpha=(1-u)*.9;cx.fillStyle=i%2?'#ffffff':c[0];cx.fillRect(Math.round(o.dir>0?x-l:x),y,l,i%3?2:3)}cx.restore()}
/* 移動技 */
const KRM={sen2f:1,sen3g:1,sen4d:1,sen5d:1};
function krMv(s,x0,y0,x1,y1,d,rem){const t=+/\d+/.exec(s.id)[0],C=stage(x0,y0,d,{rem});krTrail(C,t,x0,y0-38,x1,y1-38,0,1,.32);krTrail(C,t,x0,y0-64,x1,y1-62,.02,.45,.24);krTrail(C,t,x0,y0-14,x1,y1-16,.02,.45,.24);C.s('dash',.5,1.5).s('wind',.3,1.9)}
