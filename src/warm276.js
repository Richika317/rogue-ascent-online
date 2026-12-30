/* ===== v276 機械に乗る職業：絵を先に少しずつ作っておく（はじめて技を出した時のカクつきを減らす） ===== */
{let W=null,WK='';const dc=document.createElement('canvas');dc.width=dc.height=8;const dx=dc.getContext('2d');
 setInterval(()=>{try{if(!playing||!P||!mcIs(P)||P.actT>0||document.hidden)return;const t=JOBS[P.job].tier;
  if(WK!==P.job){WK=P.job;W=[];const z=mcZ(t),T=k=>(k+.5)/8*6.2832/2.2;for(let k=0;k<8;k++)W.push([z,{T:T(k)}]);for(let k=0;k<10;k++)W.push([z,{at:(k+.5)/10}]);for(let k=0;k<8;k++)W.push([z,{wk:1,T:T(k)}]);for(let k=0;k<7;k++)W.push([1.6,{at:(k+.5)/7}]);for(let k=0;k<8;k++)W.push([1.6,{T:T(k)}]);if(!matchMedia('(pointer:coarse)').matches)for(let u=t-1;u>1;u--){W.push([1.6,{fl:1,T:T(0)},u]);for(let k=0;k<7;k++)W.push([1.6,{at:(k+.5)/7},u])}}
  const w=W.shift();if(w)swapCtx(dx,()=>mcBody(w[2]||t,0,0,w[0],1,w[1]))}catch(e){W=[]}},200)}
