/* ===== v148 戦乙女の翼：空中でジャンプを長押しすると飛べる。次数が上がるほど長く、9次は無制限 ===== */
const WG8={2:1.2,3:2.5,4:5,5:9,6:15,7:25,8:45,9:1e9},wgMax=j=>lineage(j).includes('valkyrie')?WG8[JOBS[j].tier]||0:0;
for(const j in JOBS){const m=wgMax(j);if(m)JOBS[j].desc+=`空中でジャンプを長押しすると、翼で${m>1e6?'いつまでも':m+'秒'}飛べる。`}
function wing8(dt){const p=P,mx=wgMax(p.job);if(!mx)return;if(p.wfJ!==p.job){p.wfJ=p.job;p.wf=mx}
 if(p.wfOn){p.wf=mx>1e6?mx:Math.max(0,p.flyT);if(pressed.jump&&p.wfT>.25){p.flyT=0;pressed.jump=0;p.dj=1;p.jh=-1}p.wfT+=dt;if(!(p.flyT>0)||p.hp<=0||p.rope){p.wfOn=0;p.flyT=0}else if(mx>1e6)p.flyT=p.flyM=mx;return}
 if(p.ground){p.wf=mx;p.jh=0;return}
 if(!keys.jump){p.jh=0;return}if(p.jh<0)return;p.jh=(p.jh||0)+dt;
 if(p.jh>.32&&p.wf>.15&&!(p.flyT>0)&&!p.rope&&!p.pull&&p.hp>0){p.wfOn=1;p.wfT=0;p.flyT=p.flyM=p.wf;p.flyC='#fff4e0';p.vy=-160;p.jh=0;const C=stage(p.x,p.y,p.dir);C.cir(p.x,p.y-30,60,'#ffe0c0',6,.6).p({k:'feather',c:['#ffffff','#ffe8d0'],n:16,v:[60,220],l:1,sway:10}).s('wind',.7,1.3).s('buffS',.4,1.3);pushEv('!up')}}
/* 翼と、のこり時間の棒 */
function wingDraw(o,me){if(o.pose!=='jump'||!wgMax(o.job))return;const t=JOBS[o.job].tier,s=.42+t*.06,f=Math.sin(performance.now()/(me&&P.wfOn?90:160));cx.save();cx.globalAlpha*=.95;DR.wing(o.x-o.dir*3,o.y-34,s,.46+f*.07,['#ffffff','#ffffff','#ffffff','#fff0f4','#ffe8d8','#ffe0e8','#fff0d0','#ffd8c0','#f0f4ff','#fff0b0'][t]);cx.restore()}
function wingBar(){const mx=wgMax(P.job);if(!mx||mx>1e6||!P.wfOn)return;const w=54,x=P.x-w/2,y=P.y-100;cx.fillStyle='rgba(8,14,24,.7)';rr(x-1,y-1,w+2,7,3);cx.fill();cx.fillStyle='#ffe0a0';rr(x,y,Math.max(2,w*P.wf/mx),5,2.5);cx.fill()}
