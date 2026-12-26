/* ===== v153 ボタンを押した音：本物のマウスのクリック音（押す「カ」・はなす「チ」） ===== */
let ckT=-1e9;
function ckSnd(up,C=AC,out){if(!C||!OPT.se)return;const t=C.currentTime+.001,o=C.createGain();o.gain.value=OPT.se*(up?.34:.58);o.connect(out||SEOUT||C.destination);
 const nz=(f,q,d,v)=>{const n=C.createBuffer(1,Math.ceil(C.sampleRate*.03),C.sampleRate),x=n.getChannelData(0);for(let i=0;i<x.length;i++)x[i]=(Math.random()*2-1)*Math.exp(-i/(C.sampleRate*d));const s=C.createBufferSource(),b=C.createBiquadFilter(),g=C.createGain();s.buffer=n;b.type='bandpass';b.frequency.value=f;b.Q.value=q;g.gain.value=v;s.connect(b);b.connect(g);g.connect(o);s.start(t)};
 nz(up?4600:3300,1.1,.0022,2.2);nz(up?7200:5600,.9,.0011,1.3);nz(up?2100:1350,3,.0045,1.1)}
{let on=0;const ok=e=>{const b=e.target&&e.target.closest?e.target.closest('button'):null;return b&&!b.disabled};
 document.addEventListener('pointerdown',e=>{if(e.button>0||!ok(e))return;on=1;ckT=performance.now();ckSnd(0)});
 addEventListener('pointerup',()=>{if(!on)return;on=0;const w=Math.max(0,55-(performance.now()-ckT));ckT=performance.now();setTimeout(()=>ckSnd(1),w)});addEventListener('pointercancel',()=>{on=0})}
