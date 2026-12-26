/* ===== v108 PVP：ONどうしだけ当たる。ダメージは相手の最大HPの割合で決める =====
   お互い全力で PV_TTK 秒くらいで決着。職業や次数の倍率の差は、その人が全力で出せる火力で割って消す。戦闘力の差は少しだけ効く
   pv=[戦闘力,最大HP,守り] / px=当てた分[番号,相手uid,割合×10000,会心,向き] / pd=負けた記録[番号,勝った人のuid] */
const PV_TTK=1.7;let pvp=0,pvHotT=0,pvSafe=0,pvSeq=0,pvPend=[],pvOutL=[],pvTm=0,pvPd=null,pvWin=0,foes=[];const foeM=new Map();
const pvOn=()=>!!(pvp&&P&&!TRIAL&&!BROOMS[mapId]),pvHot=()=>performance.now()<pvHotT,tg=()=>foes.length?[...mobs,...foes]:mobs;
const pvDr=()=>Math.min(.3,((P.pas?.dr||0)+pbv('dr'))*.5);
const pvOut=()=>pvOn()?[cpower(),P.mhp,+pvDr().toFixed(2)]:0;
function pxOut(){const n=performance.now();pvOutL=pvOutL.filter(h=>n-h[5]<1500).slice(-40);return pvOutL.length?pvOutL.map(h=>h.slice(0,5)):0}
function pvToggle(){if(TRIAL)return;if(pvp&&pvHot()){toast('戦っている間はOFFにできません');return}pvp=pvp?0:1;pvSafe=performance.now()+2000;sfx('btn');toast(pvp?'PVPをONにしました':'PVPをOFFにしました');addLog('',pvp?'PVPをONにしました。ONにしている人どうしだけ、攻撃が当たります。':'PVPをOFFにしました。',1);sendPresence(true);if(isOpen('ptw'))renderParty()}
/* 全力で攻撃し続けた時の、1秒あたりの倍率の合計（奥義は別） */
let pvRefK='',pvRefV=1;
function pvRef(){
 const k=P.job+'|'+Object.entries(P.sk).join();if(k===pvRefK)return pvRefV;pvRefK=k;
 const L=[];const add=(s,l)=>{if(!s||!s.m||s.ult||s.t==='summon'||s.t==='mv')return;const c=s.m*(1+(s.gr||.06)*(l-1))*(s.hits||1)*(s.mh||1)*(s.gamble?2:1)*(s.chain?1.5:1);L.push([c,Math.max(.26,s.cd||.3)])};
 add(basicOf(P.job),1);for(const j of lineage(P.job))for(const id of JOBS[j].skills)if(P.sk[id]>0)add(SK[id],P.sk[id]);
 L.sort((a,b)=>b[0]-a[0]);let t=1,v=0;for(const [c,cd] of L){const n=Math.min(1/cd,t/.26);if(n<=0)break;v+=c*n;t-=n*.26}return pvRefV=Math.max(.5,v)}
function pvHit(f,sk,mult,idx){
 if(!pvOn()||!f.o.pv||mult===0)return;let c=P.cri+(sk.crit||0)+pbv('cri');const cr=Math.random()<c;
 const R=Math.max(.65,Math.min(1.5,Math.pow(cpower()/Math.max(1,f.o.pv[0]),.25)));
 let q=sk.ult?.9/((sk.hits||1)*(sk.mh||1)):mult/pvRef()/(PV_TTK*[.5,.5,.7,.85,1][Math.min(4,JOBS[P.job].tier||0)])*(sk.id==='summ'?.4:1);q=Math.min(.5,q*R*(cr?1.3:1)*(.92+Math.random()*.16));
 const d=Math.max(1,Math.round(f.o.pv[1]*q*(1-f.o.pv[2])));pvPend.push([f.o.u,q,cr?1:0,f.x>=P.x?1:-1]);if(!pvTm)pvTm=setTimeout(pvFlush,50);pvHotT=performance.now()+8000;f.hitT=.18;
 popDmg(f.x+Math.floor(idx/8)*34,f.y-f.d.h-26-idx%8*24,d,cr?'c':'n');sfx(cr?'crit':'hit',cr?.55:.4);if(OPT.fxMe>0&&(!idx||fx.length<150))hitFx(f,cr,sk)}
function pvFlush(){pvTm=0;const m=new Map();for(const [u,q,c,d] of pvPend){const e=m.get(u)||[0,0,d];e[0]+=q;e[1]|=c;m.set(u,e)}pvPend=[];for(const [u,e] of m)pvOutL.push([++pvSeq,u,Math.max(1,Math.round(e[0]*1e4)),e[1],e[2],performance.now()]);sendPresence()}
/* 相手から届いた分 */
function pvSeen(o,r){
 const v=r.pv;o.pv=Array.isArray(v)?[Math.max(1,+v[0]||1),Math.max(1,Math.min(1e9,+v[1]||1)),Math.max(0,Math.min(.3,+v[2]||0))]:null;
 const L=Array.isArray(r.px)?r.px.slice(-40):[],mx=L.reduce((a,h)=>Math.max(a,Array.isArray(h)?+h[0]||0:0),0);
 if(o.pxm!==r.m||o.pxL==null){o.pxm=r.m;o.pxL=mx}else{if(r.m===mapId&&playing&&o.pv&&pvOn())for(const h of L)if(Array.isArray(h)&&+h[0]>o.pxL&&h[1]===P.uid)pvTake(o,Math.max(0,Math.min(.8,(+h[2]||0)/1e4)),h[3]?1:0,h[4]<0?-1:1);o.pxL=Math.max(o.pxL,mx)}
 if(Array.isArray(r.pd)){const s=+r.pd[0]||0;if(o.pdL!=null&&s>o.pdL&&r.m===mapId){const w=r.pd[1]===P.uid?P:[...others.values()].find(x=>x.u===r.pd[1]);if(w===P){pvWin++;toast(`${o.name} に勝った！`);sfx('lvup',.5);fx.push({k:'ring',x:P.x,y:P.y-30,t:0,life:.8,c:'#ffd24a'})}addLog('',`⚔ ${w?w.name:'だれか'} が ${o.name} に勝った！${w===P?`（今日 ${pvWin}勝）`:''}`,1)}o.pdL=Math.max(o.pdL||0,s)}else if(o.pdL==null)o.pdL=0}
function pvTake(o,q,cr,dir){
 const p=P,n=performance.now();if(p.hp<=0||p.god>0||n<pvSafe||Math.abs(o.x-p.x)>1300)return;pvHotT=n+8000;
 o.pvW=(o.pvW||[]).filter(w=>n-w[0]<1000);const sum=o.pvW.reduce((a,w)=>a+w[1],0);q=Math.min(q,1.5-sum);if(q<=0)return;o.pvW.push([n,q]);
 if(Math.random()<Math.min(.25,p.eva*.4)){popText(p.x,p.y-90,'MISS','#cfe',18);sfx('dodge',.6);return}
 let d=p.mhp*q*(1-pvDr())*(inDome(p.x,p.y)?.8:1);d=Math.max(1,Math.round(d));p.hp=Math.max(0,p.hp-d);p.sit=false;popDmg(p.x,p.y-96,d,'t');sfx('hurt',.6);
 if(!(p.pvK>n)){p.pvK=n+700;if(Math.random()>=Math.min(.95,p.pas?.kbr||0))p.knock=dir*170}
 if(p.hp<=0)pvLose(o)}
function pvLose(o){
 const p=P;sfx('dead',.8);p.pose='hit';p.rope=p.pull=p.slam=null;p.flyT=0;p.knock=0;grave=null;reviving=null;pvPd=[(pvPd?pvPd[0]:0)+1,o.u];toast(`${o.name} に負けた… 3秒後に復活します`);addLog('',`⚔ ${o.name} に負けました。経験値は減りません。`,1);sendPresence(true);
 setTimeout(()=>{if(P!==p||p.hp>0)return;p.hp=p.mhp;p.mp=p.mmp;p.inv=1;pvSafe=performance.now()+3000;pvHotT=0;$('dead').style.display='none';fx.push({k:'ring',x:p.x,y:p.y-30,t:0,life:.8,c:'#fff2a0'});sfx('heal',.6);sendPresence(true)},3000)}
/* 当てられる相手を、敵と同じ形にして並べる */
function pvFoes(){
 if(!pvOn()){if(foes.length)foes=[];return}const L=[];
 for(const [k,o] of others){if(o.m!==mapId||!o.pv||!(o.hp>0))continue;let f=foeM.get(k);if(!f||f.o!==o){f={pvp:k,o,uid:null,d:{w:34,h:66,lv:0,boss:0,name:o.name},hp:1,kb:0,aggro:0,hitT:0,get x(){return this.o.x},set x(v){},get y(){return this.o.y},set y(v){},get dead(){return!(this.o.hp>0&&this.o.pv&&this.o.m===mapId)},dying:0};foeM.set(k,f)}L.push(f)}foes=L}
function pvTag(o,me){const x=me?P.x:o.x,y=me?P.y:o.y;label('⚔ PVP',x,y-(me?88:104),'#ff8a7a');
 if(!me&&pvOn()&&!(myParty&&o.pty===myParty)){const w=60,h=Math.max(0,Math.min(1,o.hp/100)),X=x-w/2,Y=y-100;cx.fillStyle='#fff';rr(X-2,Y-2,w+4,11,4);cx.fill();cx.fillStyle='#2a2030';rr(X-1,Y-1,w+2,9,3);cx.fill();if(h>0){cx.fillStyle='#ff3040';cx.fillRect(X,Y,w*h,7)}}}
