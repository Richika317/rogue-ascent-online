/* ===== v148 フィールドのボス：倒すと5分出ない。チャンネル・ボスごとに終わりの時刻を覚え、同じチャンネルの全員に伝える ===== */
const FB_T=300;let FB={};try{const o=JSON.parse(localStorage.getItem('ra_fb')||'{}');for(const k in o)if(+o[k]>Date.now()&&+o[k]<Date.now()+FB_T*1100)FB[k]=+o[k]}catch(e){}
for(const k in MOBS)if(MOBS[k].boss&&!MOBS[k].room){const d=MOBS[k];d.resp=FB_T;if(d.lv>=100&&d.lv<400)d.hp=Math.round(d.hp*1.8)}/* v157 Lv400までの狩場ボスを、その先と同じくらいの長さに */
const fbK=t=>myCh+'|'+t,fbLeft=t=>Math.max(0,((FB[fbK(t)]||0)-Date.now())/1000),fbSave=()=>{try{localStorage.setItem('ra_fb',JSON.stringify(FB))}catch(e){}};
function fbSet(t){if(TRIAL||fbLeft(t)>0)return;FB[fbK(t)]=Date.now()+FB_T*1000;fbSave();sendPresence(true)}
/* 送るのは今のチャンネルの分だけ：{ボス:終わりの時刻（秒）} */
function fbOut(){const o={},n=Date.now();let c=0;for(const k in FB){if(FB[k]<=n){delete FB[k];continue}const[ch,t]=k.split('|');if(+ch===myCh&&c++<40)o[t]=Math.round(FB[k]/1000)}return c?o:0}
function fbRecv(o){if(!o||typeof o!=='object')return;const n=Date.now();let c=0;for(const t in o){if(!Object.hasOwn(MOBS,t)||!MOBS[t].boss||MOBS[t].room)continue;const e=Math.min(+o[t]*1000,n+FB_T*1000);if(!(e>n+1500))continue;const k=fbK(t);if(!(FB[k]>n)||e<FB[k]-1500){FB[k]=e;c=1}}if(c)fbSave()}
/* マップに入った時：まだ出ない時間なら、いない状態から始める */
function fbEnter(){for(const m of mobs)if(m.d.boss&&!m.d.room){const l=fbLeft(m.type);if(l>0){m.dead=1;m.resp=l}}}
/* 毎フレーム：trueなら、この敵の処理は終わり */
function fbTick(m,dt){const l=fbLeft(m.type);if(l<=0){m.fbT=0;return false}if(m.dead){m.resp=l;return true}if(m.dying)return false;m.fbT=(m.fbT||0)+dt;if(m.fbT>(m.mine?3:performance.now()-mapIn<4000?0:1.5)){m.dead=1;m.dT=0;m.tel=null;m.bk=null;m.resp=l;m.fbT=0;return true}return false}
