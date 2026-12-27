/* ===== v241 幻獣化身：けものの姿で戦う。技を10回出すと「野生」になる ===== */
const BTS={a:'',t:9,L:.4,s:0,wk:0},JW={n:0,t:0,on:0},btIs=o=>lineage(o.job)[2]==='juu2',btOn=o=>btIs(o)&&o.hp!==0&&!(o===P&&P.hp<=0)&&!M.safe&&!o.rope&&o.pose!=='climb'&&o.pose!=='sit',btZ=t=>.76+t*.012;
const JWN=10,JWT=6;
function btAct(id){if(!btIs(P))return;const q=SK7[id],a=q?q.an:id==='basic'||/^b_/.test(id)?'btsu':'',s=SK[id];if(!a||s&&/^(mv|pas|pbuff|buff)$/.test(s.t))return;BTS.a=a;BTS.t=0;BTS.s^=1;BTS.L=a==='bten'?.9:a==='boul'?.9:a==='bhoe'?.5:.34;
 if(q&&a!=='boul'&&JW.t<=0&&++JW.n>=JWN){JW.n=0;JW.t=JWT;const t=JOBS[P.job].tier;stage(P.x,P.y,P.dir).s('wind',.45,.8).s('slash2',.35,.8,.05).quake(.2,.03);btRoar(stage(P.x,P.y,P.dir),t,P.x,P.y-70,190,130,.02,.45,{w:20})}}
/* 野生の間は、つぎの技までが短い */
const btCd=id=>JW.t>0&&btIs(P)&&SK[id]&&SK[id].t!=='mv'?.76:1;
function btTick(dt){BTS.t+=dt;if(JW.t>0)JW.t-=dt;if(!btIs(P)){JW.t=JW.n=0;return}BTS.wk+=Math.abs(P.vx||0)*dt*.046;const on=btOn(P);if(on&&!JW.on&&P.hp>0){const t=JOBS[P.job].tier;btHit(stage(P.x,P.y,P.dir),t,P.x,P.y-60,86,0,.4)}JW.on=on}
let btSv=0;
function btDraw(o){btSv=0;if(!btOn(o))return;const t=JOBS[o.job].tier,me=o===P,z=btZ(t),d=o.dir||1,ps={},mv=me?Math.abs(o.vx)>8&&o.ground:o.pose==='walk';if(o.flyT>0)ps.fl=1;else if(me?!o.ground:o.pose==='jump')ps.up=1;else if(o.pose==='crouch'||o.pose==='crouchatk')ps.cr=1;else if(mv)ps.wk=me?BTS.wk:performance.now()*.013;if(me&&JW.t>0)ps.wi=1;
 if(me&&BTS.t<BTS.L){const k=BTS.t/BTS.L;delete ps.wk;ps.a2=BTS.s;if(BTS.a==='bhoe'){if(!ps.fl)ps.ro=k}else if(BTS.a==='btob'){if(!ps.fl){ps.oy=k<.42?-64*z*Math.sin(k/.42*3.14):0;if(k<.3)ps.up=1;else{delete ps.up;ps.at=.3+(k-.3)*1;ps.x2=1}}}else if(BTS.a==='bkak'){if(!ps.fl){if(k<.5)ps.cr=1;else ps.at=k}}else if(BTS.a==='bten'){ps.at=(k*5)%1;ps.a2=Math.floor(k*5)%2}else ps.at=k;if(ps.fl)delete ps.at}else if(!me&&(o.pose==='attack'||o.pose==='crouchatk')){ps.at=(performance.now()/340)%1;ps.a2=Math.floor(performance.now()/340)%2}
 if(me&&P.inv>0&&!(P.god>0))cx.globalAlpha=Math.floor(P.inv*14)%2?.55:1;btBody(t,o.x,o.y+3,z,d,ps);cx.globalAlpha=1;btSv=1}
/* 移動 */
const BTV={juu2f:1,juu3g:1,juu4d:1,juu5d:1};
function btMv(s,x0,y0,x1,y1,d,rem){const t=+/\d+/.exec(s.id)[0],g=BTC[t].g,C=stage(x0,y0,d,{rem});C.p({k:'smoke',c:['#d8d0c8',g[2]],n:12,x:x0,y:y0-8,w:60,v:[50,200],l:.5,s:1,grow:1}).s('dash',.35,.85).s('swing',.25,1.1);btScr(C,t,x0,y0,90,0,.45);if(s.mv==='fly'){btRoar(C,t,x0,y0-50,110,70,0,.4,{w:14});return}
 C.a(0,.4,k=>{const x=rem?x0+(x1-x0)*eo(k*1.6):P.x,y=rem?y0:P.y,f=Math.min(1,(1-k)*3);for(let j=0;j<3;j++){const yy=y-26-j*30,l=(210-j*30)*f;for(const[w,q]of[[11,g[0]],[6.500,g[1]],[2.500,'#ffffff']]){cx.fillStyle=q;cx.beginPath();cx.moveTo(x-d*30,yy-w);cx.lineTo(x-d*(30+l),yy);cx.lineTo(x-d*30,yy+w);cx.fill()}}});if(rem)btClaw(C,t,x1,y0-60,90,d>0?.6:2.54,.16);else C.quake(.1,.05)}
