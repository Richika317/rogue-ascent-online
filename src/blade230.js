let KY3=0;
/* 移動：剣とび（跳んで、大剣ごと落ちる）と、大剣のり（剣に立って空をすべる） */
const KYM={kyo2f:1,kyo3g:1,kyo4d:1,kyo5d:1},kyOn=o=>lineage(o.job)[2]==='kyo2';
function kyMv(s,x0,y0,d,rem){const t=+/\d+/.exec(s.id)[0],p=KG[t],C=stage(x0,y0,d,{rem});C.p({k:'spark',c:[p.c,p.l,'#ffffff'],n:18,x:x0,y:y0-12,w:50,a:[-2.6,-.5],v:[100,380],l:.5}).sh(x0,y0,80,p.c);if(s.mv==='leap')C.s('air',.6,1).s('swing',.5,1.1);else C.s('wind',.6,1.2).s('slash2',.4,1.3)}
function kyLand(s){const t=+/\d+/.exec(s.id)[0],C=stage(P.x,P.y,P.dir,{r:s.r*1.15,h:s.h});C.bx={l:P.x-s.r*1.15,r:P.x+s.r*1.15,t:P.y-s.h,b:P.y+8,x:P.x,y:P.y};KYI[t](C,P.x-s.r*1.1,P.x+s.r*1.1,P.x,P.y+2,s.h*.85,0,7,KG[t]);C.s('slash2',.6,.85)}
function kyDraw(o){if(o!==P||!kyOn(o)||o.hp<=0)return;const t=JOBS[o.job].tier,d=o.dir;if(o.flyT>0){const T=performance.now()/1000;cx.save();cx.translate(o.x-d*4,o.y+7+Math.sin(T*8)*1.5);cx.rotate(d*1.571);kyPut(t,1.15);cx.restore();if(OPT.fxMe>0&&Math.random()<.5)lfAdd({k:'pat',c:'kg'+t,i:Math.random()*6|0,x:o.x-d*60,y:o.y+6+rnd(-8,8),vx:-d*rnd(60,200),vy:rnd(-30,30),g:0,L:.5,s:1})}else if(o.slam){cx.save();cx.translate(o.x+d*12,o.y-20);cx.rotate(3.1416);kyPut(t,1.35);cx.restore()}}
