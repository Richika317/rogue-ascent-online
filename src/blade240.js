/* ===== v240 操機士：大きなロボに乗る ===== */
const MCS={a:'',t:9,L:.42,v:0,tt:0},mcIs=o=>lineage(o.job)[2]==='mec2',mcOn=o=>mcIs(o)&&o.hp!==0&&!(o===P&&P.hp<=0)&&!M.safe&&!o.rope&&o.pose!=='climb'&&o.pose!=='sit',mcZ=t=>.93+t*.013;
/* 技を出した時：機体の動きを始める */
function mcAct(id){if(!mcIs(P))return;const q=SK7[id],a=q?q.an:id==='basic'||/^b_/.test(id)?'mnag':'';if(!a||SK[id]&&/^(mv|pas|pbuff|buff)$/.test(SK[id].t))return;MCS.a=a;MCS.t=0;MCS.L=a==='mten'?.95:a==='moul'?.9:.38}
function mcTick(dt){MCS.t+=dt}
/* 大きい体は、攻撃をもらいやすい */
const mcHB=()=>mcOn(P)?1:0;
let mcSv=0;
function mcDraw(o){mcSv=0;if(!mcOn(o))return;const t=JOBS[o.job].tier,me=o===P,z=mcZ(t),d=o.dir||1,ps={};if(o.flyT>0)ps.fl=1;else if(me?!o.ground:o.pose==='jump')ps.up=1;else if(o.pose==='crouch'||o.pose==='crouchatk')ps.cr=1;else if(o.pose==='walk'||me&&Math.abs(o.vx)>8&&o.ground)ps.wk=1;
 if(me&&MCS.t<MCS.L){const k=MCS.t/MCS.L;delete ps.wk;if(MCS.a==='mfum'){ps.up=k<.4?1:undefined;ps.oy=k<.4?-64*z*Math.sin(k/.4*3.14):0;if(k>=.4){delete ps.up}}else if(MCS.a==='mhou'){ps.sh=1;ps.lean=-.12*Math.sin(k*3.14)}else if(MCS.a==='mten')ps.at=(k*4)%1;else{ps.at=k;if(/^m(nag|maw)$/.test(MCS.a)&&k<.86)ps.nw=1}if(ps.fl&&ps.at!==undefined)delete ps.at}else if(!me&&(o.pose==='attack'||o.pose==='crouchatk'))ps.at=(performance.now()/420)%1;
 if(me&&P.inv>0&&!(P.god>0))cx.globalAlpha=Math.floor(P.inv*14)%2?.55:1;mcBody(t,o.x,o.y+3,z,d,ps);cx.globalAlpha=1;mcSv=1}
/* 移動 */
const MCV={mec2c:1,mec3d:1,mec4d:1,mec5d:1};
function mcMv(s,x0,y0,x1,y1,d,rem){const t=+/\d+/.exec(s.id)[0],g=MKC[t].g,C=stage(x0,y0,d,{rem});C.p({k:'smoke',c:['#d8d0c8',g[2]],n:16,x:x0,y:y0-8,w:70,v:[60,240],l:.55,s:1,grow:1}).s('firework',.22,.9).s('swing',.3,.7);if(s.mv==='fly'){C.sh(x0,y0,110,g[1]);return}if(s.mv==='leap'){C.sh(x0,y0,90,g[1]);if(rem)mcLand(s,x1,y1,d,rem,.4);return}
 C.a(0,.42,k=>{const x=rem?x0+(x1-x0)*eo(k*1.6):P.x,f=Math.min(1,(1-k)*3);for(let j=0;j<3;j++){const y=y0-60-j*42,l=(230-j*26)*f;for(const[w,q]of[[15,g[0]],[9,g[1]],[3.5,'#ffffff']]){cx.fillStyle=q;cx.beginPath();cx.moveTo(x-d*46,y-w);cx.lineTo(x-d*(46+l),y);cx.lineTo(x-d*46,y+w);cx.fill()}}for(const[z,q]of[[1,g[0]],[.76,g[1]],[.4,'#ffffff']]){cx.fillStyle=q;cx.beginPath();cx.moveTo(x+d*(62+44*z),y0-88);cx.quadraticCurveTo(x+d*(54+30*z),y0-88-104*z,x-d*10,y0-88-118*z);cx.quadraticCurveTo(x+d*(38+14*z),y0-88-60*z,x+d*44,y0-88);cx.quadraticCurveTo(x+d*(38+14*z),y0-88+52*z,x-d*10,y0-4);cx.quadraticCurveTo(x+d*(54+30*z),y0-88+70*z,x+d*(62+44*z),y0-88);cx.fill()}}).quake(.13,.05).s('dash',.35,.7)}
function mcLand(s,x,y,d,rem,T=0){const t=+/\d+/.exec(s.id)[0],C=stage(x,y,d,{rem}),R=s.r*1.25;mcSlab(C,t,x-R,x+R,x,y,210,T);mcCrk(C,t,x,y,R*1.1,T);mcHit(C,t,x,y-20,110,T);C.p({k:'smoke',c:['#d8d0c8',MKC[t].g[2]],n:16,x,y:y-8,w:R*1.6,v:[60,220],l:.5,s:1,grow:1,dl:T}).quake(.26,T).s('slam',.5,.85,T).s('boom',.35,1.1,T)}
