/* ===== v166 ボスの形態変化（原作と同じ：HPの配分は 1:1.5／1:1.2:1.5。合計のHPは変えない） ===== */
const BFORM={shadowking:2,ende:3,fiore:2,vaisu:2,lucied:3,zephard:2,grimdo:2,velgr:2,ragnos:2,glaciera:2,selenea:2,noxlia:3,azrei:3,xenovia:3,ordia:3,arche:3,retake:2,alva:2},BFTH={2:[.6],3:[.73,.405]},BFN=['','第二形態','最終形態'];
const formOf=m=>{const n=BFORM[m.type];if(!n)return 0;const h=bHp(m);return BFTH[n].filter(v=>h<=v).length};
const formName=m=>m.fi>0?`（${BFN[m.fi]}）`:'';
/* いまの形態のHPだけを出す棒の割合 */
const formBar=m=>{const n=BFORM[m.type],h=Math.max(0,bHp(m));if(!n)return h;const L=[1,...BFTH[n],0],i=m.fi||0;return Math.max(0,Math.min(1,(h-L[i+1])/(L[i]-L[i+1])))};
const formKey=m=>{if(!BFORM[m.type])return m.type;const k=m.type+'@'+(m.fi||0),q=MOBD[k],I=q&&mimOf(q);return I&&I.complete&&I.naturalWidth?k:m.type};
function formTick(m,dt){if(!BFORM[m.type]||m.dying||m.dead)return;const f=formOf(m);if(m.fi==null){m.fi=f;return}if(f===0&&m.fi>0&&bHp(m)>.97){m.fi=0;return}if(m.ftr>0){m.ftr-=dt;return}
 if(f>m.fi){m.fi++;m.ftr=2.2;m.opn=0;m.cyT=0;m.cast=Math.max(m.cast>20?0:m.cast||0,2.4);const c=(typeof GT!=='undefined'&&GT[m.type]||['#d8b0ff'])[0],y=m.y-m.d.h*.5,C=stage(m.x,m.y,1);
  C.fl('#ffffff',.85,.55,.6).cir(m.x,y,260,c,10,1.5).cir(m.x,y,180,'#ffffff',8,1.3,.1);for(let i=0;i<5;i++)C.sh(m.x,m.y,360+i*150,i%2?'#ffffff':c,.5+i*.13,.6,26-i*3).b(m.x,y,170+i*36,i%2?'#ffffff':c,.5+i*.1,16,.42);
  for(let i=0;i<10;i++)C.pil(m.x+(i-4.5)*90,m.y,56,640,i%2?c:'#ffffff',.35+i*.05,.7);C.p({k:'star',c:[c,'#ffffff'],n:60,x:m.x,y,v:[200,820],l:1.3,dl:.55}).quake(.5,.2).quake(.8,.6).s('gravity',1,.7).s('boom',1,.6,.55).s('holy',.9,.8,.6);
  const t=`${m.d.name}は${BFN[m.fi]}へ変貌した！`;toast(t);slog(t,'g')}}
/* ===== v166 よける時間 → なぐる時間（全ボス共通）。攻撃が何回か続いたあと、ボスは必ずすきを見せる ===== */
const OPN=m=>m.d.room?(m.d.lv>=600?7:6.5):4.5,OPK=m=>m.d.room?(m.d.lv>=600?15:11):8; /* よける時間が、この秒数たまったら、すき */
BATK.open=m=>{const T=OPN(m);m.opn=m.opT=T;m.tel=null;bCall('すきだ！ 今のうちに攻撃！','#9fffb0');sfx('quest',.5,1.2);return T};
function openDraw(m){const k=m.opn/(m.opT||1),y=m.y-m.d.h-52,T=performance.now()/1000;cx.save();cx.textAlign='center';cx.font='800 20px "M PLUS Rounded 1c"';cx.lineJoin='round';cx.lineWidth=6;cx.strokeStyle='#0a3020';cx.fillStyle='#9fffb0';cx.strokeText('チャンス！',m.x,y);cx.fillText('チャンス！',m.x,y);cx.fillStyle='rgba(6,30,20,.75)';rr(m.x-62,y+7,124,9,4);cx.fill();cx.fillStyle='#6aff9a';rr(m.x-60,y+9,Math.max(3,120*k),5,2.5);cx.fill();for(let i=0;i<4;i++){const a=T*4+i*1.571;cx.drawImage(ptS('star','#ffe06a'),m.x+Math.cos(a)*m.d.w*.28-10,m.y-m.d.h*.92+Math.sin(a)*12-10,20,20)}cx.restore()}
/* ===== v166 バインド：10秒しばる。一度しばった敵は60秒しばれない ===== */
function bindMob(m,o){if(!m||m.pvp||m.dead||m.dying||m.type==='dummy')return;const n=Date.now();if(n<(m.bdN||0)){if(!o&&m.d.boss)popText(m.x,m.y-m.d.h-70,`バインドはあと${Math.ceil((m.bdN-n)/1000)}秒きかない`,'#d8d0e8',18,1.4,1);return}
 m.bdN=n+60000;m.bind=10;m.opn=0;if(m.tel&&m.tel.k!=='wipe')m.tel=null;if(m.bk){m.y=m.bk.hy;m.bk=null;m.hy=null;m.hid=1}if(m.cast>0)m.cast=.4;if(m.d.boss){BZ=BZ.filter(z=>z.m!==m);GZ=GZ.filter(z=>z.m!==m);waves=[];popText(m.x,m.y-m.d.h-70,'バインド！','#ffe98a',30,1.8,1);sfx('chain',1,.8)}}
const bindAll=(x,y,o)=>mobs.filter(m=>!m.dead&&!m.dying&&Math.abs(m.x-x)<1060&&m.y>y-820&&m.y<y+520).forEach(m=>bindMob(m,o));
function bindDraw(m){const w=m.d.w*.62+16,h=m.d.h,T=performance.now()/1000,f=m.bind<1.5&&Math.sin(T*24)>0?.35:1;cx.save();cx.translate(m.x,m.y-h*.5);cx.globalAlpha*=f;const n=m.d.boss?4:2;for(let i=0;i<n;i++){const y=(i-(n-1)/2)*h*.24,r=(i%2?-.16:.16);cx.save();cx.translate(0,y);cx.rotate(r);const st=m.d.boss?17:11;for(let x=-w,j=0;x<=w;x+=st,j++){cx.strokeStyle='#2a1c34';cx.lineWidth=m.d.boss?7:5;cx.beginPath();cx.ellipse(x,Math.sin(x*.05+T*2)*2,st*.62,j%2?st*.2:st*.42,0,0,7);cx.stroke();cx.strokeStyle=j%2?'#ffe9a0':'#ffc84a';cx.lineWidth=m.d.boss?3.4:2.4;cx.stroke()}cx.restore()}cx.restore();if(m.d.boss){cx.save();cx.textAlign='center';cx.font='800 18px "M PLUS Rounded 1c"';cx.lineWidth=5;cx.lineJoin='round';cx.strokeStyle='#3a2408';cx.fillStyle='#ffe98a';const s=`バインド ${m.bind.toFixed(1)}秒`;cx.strokeText(s,m.x,m.y-h-34);cx.fillText(s,m.x,m.y-h-34);cx.restore()}}
/* ===== v166 10次の奥義：5秒間、まわり全部をなぐり続ける ===== */
function doUlt10(sk){const mp0=mapId,N=sk.hits,A=()=>tg().filter(m=>!m.dying&&!m.dead&&Math.abs(m.x-P.x)<sk.r+m.d.w/2&&m.y>P.y-sk.h&&m.y-m.d.h<P.y+460).sort((a,b)=>(b.d.boss?1:0)-(a.d.boss?1:0)||Math.abs(a.x-P.x)-Math.abs(b.x-P.x)).slice(0,sk.n);
 bindAll(P.x,P.y);pushEv('!bind');for(let i=0;i<N;i++)setTimeout(()=>{if(mapId!==mp0||P.hp<=0)return;for(const m of A())damage(m,sk,sk.m,i%16);if(i%6===0)shake=Math.max(shake,.22)},220+i*4700/N)}
/* ===== v166 9次・10次のボス：10秒ごとに、予告なしで最大HPの1割の全体攻撃（動きは短い）。無敵なら受けない ===== */
const PLS=10;
function pulseTick(m,dt){if(m.d.lv<800||!m.d.boss||m.dying||m.dead||m.bind>0||m.ftr>0||TRIAL||!(m.d.room||m.aggro>0||m.mine)||!m.d.room&&Math.abs(P.x-m.x)>1100)return;m.pls=(m.pls??PLS)-dt;if(m.pls>0)return;m.pls=PLS;
 const p=P,c=(GT[m.type]||['#ff8ad0'])[0],C=stage(m.x,m.y,1);C.sh(m.x,m.y,1050,c,0,.34,26).fl(c,.16,0,.2).b(m.x,m.y-m.d.h*.5,130,c,0,12,.24).s('boom',.45,1.25);
 if(p.hp<=0||p.god>0)return;const d=Math.max(1,Math.round(p.mhp*.1*(inDome(p.x,p.y)?.6:1)));p.hp=Math.max(0,p.hp-d);popDmg(p.x,p.y-96,d,'t');if(p.hp<=0){sfx('dead',.9);p.pose='hit';grave={x:p.x,y:p.y-420,vy:0,land:p.y,done:0};setTimeout(()=>{if(P.hp<=0)$('dead').style.display='flex'},900)}}
