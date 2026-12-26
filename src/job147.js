/* ===== v147 転職の電球：転職できるレベルになると、画面の左に電球が出る ===== */
const jbNext=()=>Object.keys(JOBS).filter(j=>JOBS[j].from===P.job),jbCan=()=>playing&&P&&!TRIAL&&P.hp>0&&!M.bossRoom&&!TR.st&&jbNext().some(j=>P.lv>=JOBS[j].req);
const jbTier=()=>JOBS[P.job].tier+1;
/* 電球が出た時の音「ピコン♪」 */
function jbSound(){const a=AC;if(!a||!OPT.se)return;const t=a.currentTime+.02,o=a.createGain();o.gain.value=OPT.se*.5;o.connect(SEOUT||a.destination);
 [[1318.5,0,.5,.5],[1975.5,.11,.9,.6],[2637,.22,1.1,.28],[3951,.3,.7,.12]].forEach(([f,d,l,v])=>{for(const[m,k,ty]of[[1,1,'sine'],[2.01,.22,'sine'],[1,.18,'triangle']]){const s=a.createOscillator(),g=a.createGain();s.type=ty;s.frequency.value=f*m;g.gain.setValueAtTime(0,t+d);g.gain.linearRampToValueAtTime(v*k,t+d+.006);g.gain.exponentialRampToValueAtTime(.0008,t+d+l);s.connect(g);g.connect(o);s.start(t+d);s.stop(t+d+l+.05)}})}
let jbSaid='',jbOpen=0,jbBack=0;
function jbTick(){const on=jbCan(),e=$('jbulb');e.style.display=on?'block':'none';if(!on){jbOpen=0;$('jblist').style.display='none';return}
 const k=CH.cur+':'+P.job;if(jbSaid!==k){if(!AC||AC.state!=='running')return;jbSaid=k;jbSound();e.classList.remove('pop');void e.offsetWidth;e.classList.add('pop');toast('転職できるようになりました！ 左の電球を押してください')}
 {const q=$('pthud'),r=q&&q.offsetWidth?q.getBoundingClientRect():null,t=innerHeight*.42,y=r&&r.left<80&&r.bottom>t-8&&r.top<t+68?Math.min(innerHeight-80,r.bottom+8):t;e.style.top=$('jblist').style.top=y+'px'}
 $('jblist').style.display=jbOpen?'block':'none'}
setInterval(()=>{try{jbTick()}catch(e){}},400);
$('jbulb').addEventListener('click',()=>{jbOpen=jbOpen?0:1;sfx('btn',.5);if(jbOpen){const t=jbTier();$('jblist').innerHTML=`<b>クエスト</b><button id="jbq"><i>！</i><span>${t===1?'転職':t+'次転職'}<small>${t===1?'職業をえらべます':jbNext().map(j=>JOBS[j].name).join('・')}</small></span></button>`;
  $('jbq').addEventListener('click',()=>{jbOpen=0;$('jblist').style.display='none';if(!jbCan())return;jbShow()})}jbTick()});
function jbShow(){if(jbTier()>1){jbTalk();return}openWin('jobw');const e=WIN.jobw.el,r=e.getBoundingClientRect();e.style.left=Math.max(4,(innerWidth-r.width)/2)+'px';e.style.top=Math.max(4,(innerHeight-r.height)/2-10)+'px'}
/* 2次から先：転職の先生に話しかけた時と同じ会話を出す */
function jbTalk(){const j=jbNext().find(j=>P.lv>=JOBS[j].req);if(!j)return;const id=JOBS[j].tc;talk({id,x:0,y:0,dir:1,...NPCL[id],rm:1})}
/* 1次：4つの職業の見た目・試す・この職業になる。その先の2次職も見られる */
const jbEv=j=>{const n=tierOf(TRLV[JOBS[j].tier]),T=ICO.T[n];return{head:T.m,body:T.m,bottom:tint(T.t,-.15),shoes:T.h,glove:T.t,cape:T.g,w:JOBS[j].wpn,wl:n,hl:n,hj:lineOf(j)}};
const JBW={sword:'剣',spear:'槍',hammer:'ハンマー',staff:'杖',rod:'ロッド',bow:'弓',dagger:'短剣',fist:'こぶし'};
function renderJob(){const w=WIN.jobw.body;if(JOBS[P.job].tier){closeWin('jobw');return}
 const kids=j=>Object.keys(JOBS).filter(k=>JOBS[k].from===j);
 w.innerHTML=`<div class="jbw"><h2>どの職業になりますか？</h2><p>「試す」を押すと、専用の部屋でその職業を動かせます。何回でも試せます。</p><div class="jbg">${['warrior','mage','archer','thief'].map(j=>`<section>
  <div class="jbh"><canvas data-jf="${j}" width="200" height="220"></canvas><div><b>${JOBS[j].name}</b><small>武器：${JBW[JOBS[j].wpn]||''}</small></div></div><p>${JOBS[j].desc||''}</p>
  <div class="jbb"><button data-jt="${j}">試す</button><button class="pri" data-jg="${j}">${JOBS[j].name}になる</button></div>
  <h4>この先は、こういう職業もあります<small>2次職・Lv.${JOBS[kids(j)[0]].req}から</small></h4>
  ${kids(j).map(k=>`<div class="jbk"><canvas data-jf="${k}" width="200" height="220"></canvas><span>${JOBS[k].name}</span><button data-jt="${k}">試す</button></div>`).join('')}</section>`).join('')}</div>
  <p><button class="chip" id="jbmore">3次〜9次の職業も見る</button></p></div>`;
 w.querySelectorAll('[data-jt]').forEach(b=>b.addEventListener('click',()=>{jbBack=1;trialStart(b.dataset.jt);if(!TRIAL)jbBack=0}));
 w.querySelectorAll('[data-jg]').forEach(b=>b.addEventListener('click',()=>{const j=b.dataset.jg,J=JOBS[j];if(!jbCan())return;ptAsk(`${J.name}に転職しますか？ あとから変えることはできません。`,()=>{if(!jbCan()||P.job!==J.from||P.lv<J.req)return;closeWin('jobw');const n={id:J.tc,x:0,y:0,dir:1,...NPCL[J.tc],rm:1};talk(n);promote(n,j)},'転職')}));
 $('jbmore').addEventListener('click',()=>{trSel='warrior';openWin('trw');renderTrial()});jbFace()}
function jbFace(){WIN.jobw.body.querySelectorAll('[data-jf]').forEach(c=>{const j=c.dataset.jf,x=c.getContext('2d');x.clearRect(0,0,200,220);swapCtx(x,()=>{x.save();x.translate(96,206);x.scale(2,2);drawChibi(0,0,1,'stand',0,lookOf(j,P.look,jbEv(j)),1,'ch_'+j);x.restore()})})}
setInterval(()=>{if(playing&&WIN.jobw.el&&isOpen('jobw'))jbFace()},400);
