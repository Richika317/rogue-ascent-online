/* ===== v282 魔銃士：六連弾倉。技を出すたびに弾倉が1つ回り、六発目は「魔弾」 ===== */
const MJQ={n:0,u:0,p:0,a:0,b:0},MJA={mjs:1,mjb:1,mjc:1,mjw:1,mjt:1},mjIs=o=>lineage(o.job)[2]==='maj2';
function mjAct(id){if(!mjIs(P))return;const q=SK7[id];if(!q||!MJA[q.an])return;const w=performance.now();if(w>MJQ.u+9000)MJQ.n=0;MJQ.n++;MJQ.a=w;MJQ.u=w;MJQ.p=0;if(MJQ.n>=6){MJQ.n=0;MJQ.p=w+1700;P.actT=Math.max(P.actT||0,.42);MJQ.b=w;sfx('kira2',.3,1.5);sfx('bell',.25,2);mjPow()}}
const mjP=()=>performance.now()<MJQ.p?1.75:1;
/* 魔弾：足もとと銃口に魔法陣が開く */
function mjPow(){const t=JOBS[P.job].tier,C=stage(P.x,P.y,P.dir),g=GN.PAL[t].g;C.a(0,.8,k=>{const e=DT.eo(k*3),f=Math.min(1,(1-k)*2.4);DT.al(f,()=>{GN.ring(C.x,C.y-2,(62+t*4)*e,k*2.4,t,1,.24);GN.ring(C.x+C.d*62,C.y-44,(30+t*2)*e,-k*3,t,.34,1);for(let i=0;i<16;i++){const a=i*.3927+k,r=(20+DT.hh(i)*60)*(1-k*.6);DT.ln([[C.x+C.d*62+Math.cos(a)*r*.4,C.y-44+Math.sin(a)*r],[C.x+C.d*62+Math.cos(a)*r*.2,C.y-44+Math.sin(a)*r*.6]],i%2?'#ffffff':g[1],1.2)}})})}
/* 弾倉：体のうしろに、小さく。のこりの弾が光る */
function mjDraw(){if(!mjIs(P)||P.hp<=0||OPT.fxMe<=0)return;const w=performance.now(),q=w-MJQ.u;if(!MJQ.u||q>5000)return;const t=JOBS[P.job].tier,f=Math.min(1,(5000-q)/600),u=Math.min(1,(w-MJQ.a)/170),s=MJQ.n===0?Math.min(1,(w-MJQ.b)/420):0,R=11.5,n=MJQ.n===0?Math.round(s*6):6-MJQ.n;cx.save();cx.globalAlpha*=f;GN.cyl(P.x-P.dir*31,P.y-60+Math.sin(w/420)*1.4,R*(1+(1-u)*.16),(MJQ.n-1+u)*-1.0472+s*12.566,t,n);cx.restore()}
