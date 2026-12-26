/* ===== v188 ダメージの数字のスキン：ふつう＋30種類（数字もかざりも、ここで描いているオリジナル） =====
   n＝ふつう／c＝会心の色 [上,中,下]、o＝ふち、i＝内側の細い線、f＝字の形、d＝かざり、k＝会心のマーク、v＝1文字ごとに色や高さを変える数 */
const FR='"M PLUS Rounded 1c",sans-serif',FM='"Shippori Mincho B1",serif',FA='"Arial Black",Impact,"M PLUS Rounded 1c",sans-serif',FG='Georgia,"Times New Roman",serif';
const RB=[['#ffb0b0','#ff5a5a','#e02a3a'],['#ffd8a0','#ff9a2a','#f06a10'],['#fff6a0','#ffe02a','#f0b000'],['#d0ffb0','#6ae04a','#2ab02a'],['#b8f4ff','#3ac8f8','#1a8ae0'],['#c8c0ff','#7a6aff','#4a3ad8'],['#ffc0f8','#f060e0','#c02ab8']];
const SKN={
 def:{t:'ふつう',n:['#fffbd0','#ffc23a','#ff7a1a'],c:['#ffeaff','#ff7ad8','#c832b8'],o:['#5a1e08','#4a0c4e'],k:'star'},
 sakura:{t:'さくら',n:['#ffffff','#ffd0e2','#ff96be'],c:['#fff0f6','#ff6aa4','#d82a70'],o:['#a83a68','#6a1040'],d:'petal',k:'flower'},
 sunset:{t:'夕やけ',n:['#fff09a','#ff8a4a','#c83a8a'],c:['#ffd0e8','#d84ac8','#5a2ab8'],o:['#4a1450','#2a0c50'],i:'#fff0d0',d:'horizon',k:'sun'},
 soda:{t:'ソーダ',n:['#f4ffff','#8ae8ff','#2aa8f0'],c:['#ffffd8','#9af0a0','#1ab088'],o:['#0c5a9a','#0a5a50'],d:'bubble',k:'drop'},
 melon:{t:'メロン',n:['#f4ffd0','#a8e85a','#4ab03a'],c:['#fff0d8','#ffa86a','#f06a3a'],o:['#1e5a20','#7a2c10'],d:'net',k:'leaf'},
 grape:{t:'ぶどう',n:['#f0d8ff','#a86af0','#6a2ac0'],c:['#ffe0f4','#e85ac0','#a01a80'],o:['#2e0c5a','#4a0838'],d:'dots',k:'leaf'},
 milk:{t:'いちごミルク',n:['#ffffff','#ffe4ea','#ffb8c8'],c:['#ffd0d8','#ff5a72','#d81a3a'],o:['#c84a68','#7a0c20'],d:'stripe',dc:'rgba(255,120,150,.45)',k:'heart'},
 choco:{t:'チョコ',n:['#fff4dc','#ffd49a','#e8a85c'],c:['#fff0f4','#ffb0c8','#e8709a'],o:['#3e1c0a','#4a1420'],d:'drip',dc:'#5a2a12',k:'heart'},
 candy:{t:'わたあめ',n:['#ffe0f4','#e8c8ff','#a8dcff'],c:['#fff8c8','#ffc8dc','#c8a8ff'],o:['#7a5ab0','#a83a8a'],i:'#ffffff',d:'fluff',k:'star'},
 rainbow:{t:'にじ',v:7,vc:RB,n:RB[0],c:['#ffffff','#fff8e0','#ffe8f8'],o:['#2a2a4a','#7a1a8a'],i:'#ffffff',d:'gloss',k:'star',cr:1},
 flame:{t:'ほのお',n:['#fff8a0','#ff9a1a','#e02a0a'],c:['#ffffff','#8ae0ff','#2a5af0'],o:['#5a0c04','#0c1a6a'],d:'flame',k:'flame'},
 ice:{t:'こおり',n:['#ffffff','#c0f0ff','#5ab8f0'],c:['#ffffff','#c8c8ff','#6a6af0'],o:['#1a4a8a','#2a1a7a'],i:'#ffffff',d:'facet',k:'snow'},
 snow:{t:'ゆきぼうし',n:['#d0e8ff','#7ab0f0','#3a6ac8'],c:['#ffd8d8','#f06a6a','#c02a3a'],o:['#142c6a','#5a0c18'],d:'cap',k:'snow'},
 thunder:{t:'かみなり',n:['#ffffd0','#ffe82a','#f0a800'],c:['#ffffff','#c8a0ff','#7a2af0'],o:['#1a1a2a','#1a0a3a'],f:FA,s:-.22,d:'crack',k:'bolt'},
 poison:{t:'どく',n:['#f0ffb0','#b8f03a','#6ac01a'],c:['#f0c8ff','#b04ae0','#6a0ca0'],o:['#1a3a0a','#2a0440'],d:'drip',dc:'#2f7a12',k:'skull'},
 gold:{t:'おうごん',n:['#fffbe0','#f8d04a','#a86a0a'],c:['#fff0f0','#ff8a6a','#a01a1a'],o:['#4a2a04','#4a0808'],f:FM,i:'#fff6c0',d:'metal',k:'crown'},
 silver:{t:'しろがね',n:['#ffffff','#c8d4e4','#6a7a94'],c:['#e8ffff','#7ad8e8','#1a7a9a'],o:['#1e2838','#08303e'],f:FM,i:'#ffffff',d:'metal',k:'crown'},
 ruby:{t:'ルビー',n:['#ffd0d8','#f83a5a','#8a0a2a'],c:['#fff8d0','#ffc83a','#c86a0a'],o:['#3a0410','#4a2404'],i:'#ffb8c8',d:'gem',k:'gem'},
 sapphire:{t:'サファイア',n:['#d0e4ff','#3a7af8','#0a2a9a'],c:['#f0d8ff','#b06aff','#4a0aa8'],o:['#040c3a','#1c0440'],i:'#b8d4ff',d:'gem',k:'gem'},
 emerald:{t:'エメラルド',n:['#d8ffe8','#2ad88a','#0a6a4a'],c:['#ffffe0','#f0e03a','#a08a0a'],o:['#042a1c','#3a3004'],i:'#b8ffd8',d:'gem',k:'gem'},
 neonp:{t:'ネオン ピンク',n:['#ffffff','#ffd8f0','#ffb8e4'],c:['#ffffff','#fff8c8','#ffee9a'],o:['#ff2aa8','#ffa81a'],g:['#ff2aa8','#ff9a1a'],hol:1,k:'heart'},
 neonb:{t:'ネオン ブルー',n:['#ffffff','#d0f8ff','#a8f0ff'],c:['#ffffff','#e8ffd0','#ccffa0'],o:['#1a9aff','#3ad82a'],g:['#1a9aff','#3ad82a'],hol:1,k:'star'},
 digital:{t:'デジタル',n:['#c8ffd8','#4aff8a','#1ad85a'],c:['#ffd8d0','#ff6a4a','#f02a1a'],o:['#04180c','#200604'],f:'seg',k:'bolt'},
 dot:{t:'ドット',n:['#fff8c0','#ffd83a','#ff9a2a'],c:['#ffe0f8','#ff6ac8','#c02a9a'],o:['#3a1a30','#3a0a40'],f:'pix',k:'heart'},
 retro:{t:'レトロ',n:['#e4f0b0','#c0d878','#94b048'],c:['#ffffff','#f0f8d0','#dcecA0'],o:['#24401c','#4c7030'],f:'pix',k:'star'},
 ink:{t:'すみ',n:['#4a4650','#1e1a24','#0a080c'],c:['#ff7a5a','#d82a1a','#8a0a08'],o:['#fffaf0','#fffaf0'],f:FM,d:'brush',k:'seal'},
 chalk:{t:'こくばん',n:['#ffffff','#f4f4e8','#e0e4d8'],c:['#fff8b0','#ffe86a','#f8d84a'],o:['#1e4a3a','#1e4a3a'],d:'chalk',k:'star'},
 galaxy:{t:'ぎんが',n:['#8a6af0','#3a2aa0','#140c4a'],c:['#ff8ad8','#a02aa8','#2c0a5a'],o:['#d8d0ff','#ffd8f8'],d:'stars',k:'moon'},
 pumpkin:{t:'かぼちゃ',n:['#ffd89a','#ff8a1a','#c84a0a'],c:['#e8c8ff','#9a4ae0','#4a1a90'],o:['#2a1008','#180830'],d:'rib',k:'pumpkin'},
 xmas:{t:'クリスマス',n:['#ffffff','#fff4f0','#ffe4dc'],c:['#f0ffe8','#4ac86a','#0a7a34'],o:['#b01a28','#8a1018'],d:'stripe',dc:'#e8303f',dn:1,k:'tree'},
 cat:{t:'ねこ',n:['#fffaf0','#ffd8a0','#f0a85a'],c:['#ffe8f0','#ffa0b8','#e86a90'],o:['#5a3418','#6a1c38'],d:'ears',k:'paw'}};
/* フォント：おまかせ（スキンの字）＋30種類。使う時だけ読みこむ */
const DFM={};for(const[id,t,z,y,sx,w,b]of DFN)DFM[id]={t,z,y,sx,w,b,fam:'RADigit_'+id,ok:0};if(OPT.dfont&&!DFM[OPT.dfont])OPT.dfont='';
function dfLoad(id){const m=DFM[id];if(!m)return Promise.resolve();return m.p||(m.p=(async()=>{const s=atob(DFN.find(q=>q[0]===id)[7]),a=new Uint8Array(s.length);for(let i=0;i<a.length;i++)a[i]=s.charCodeAt(i);const f=new FontFace(m.fam,a.buffer);await f.load();document.fonts.add(f);m.ok=1;DST.g={}})().catch(()=>{m.p=null}))}
if(OPT.dfont)dfLoad(OPT.dfont);
const SK_K=Object.keys(SKN);
/* ドット数字（5×7）とデジタル数字 */
const PIXD=['01110100011001110101110011000101110','00100011000010000100001000010001110','01110100010000100110010001000011111','11110000010000101110000010000111110','00010001100101010010111110001000010','11111100001111000001000011000101110','01110100001000011110100011000101110','11111000010001000100010000100001000','01110100011000101110100011000101110','01110100011000101111000010000101110'],SEGD=['abcdef','bc','abged','abgcd','fgbc','afgcd','afgedc','abc','abcdefg','abcdfg'];
/* 字の形を今の塗りで描く。st＝ふちの太さ（0なら中身） */
function sknCh(x,ch,f,st){
 if(f==='pix'&&/\d/.test(ch)){const b=PIXD[+ch],p=2.75,X=20-2.5*p,Y=11;x.beginPath();for(let i=0;i<35;i++)if(b[i]==='1')x.rect(X+i%5*p-st/2,Y+Math.floor(i/5)*p-st/2,p+st+.1,p+st+.1);x.fill();return}
 if(f==='seg'&&/\d/.test(ch)){const l=14.6,r=25.4,t=12,b=29.4,m=20.7,h=1.7+st/2,H=(y)=>{x.moveTo(l+.4-st*.2,y);x.lineTo(l+2,y-h);x.lineTo(r-2,y-h);x.lineTo(r-.4+st*.2,y);x.lineTo(r-2,y+h);x.lineTo(l+2,y+h);x.closePath()},V=(X,a,c)=>{x.moveTo(X,a+.5-st*.2);x.lineTo(X+h,a+2);x.lineTo(X+h,c-2);x.lineTo(X,c-.5+st*.2);x.lineTo(X-h,c-2);x.lineTo(X-h,a+2);x.closePath()};x.save();x.transform(1,0,-.12,1,2.5,0);x.beginPath();for(const s of SEGD[+ch])({a:()=>H(t),g:()=>H(m),d:()=>H(b),f:()=>V(l,t,m),b:()=>V(r,t,m),e:()=>V(l,m,b),c:()=>V(r,m,b)})[s]();x.fill();x.restore();return}
 const o=x.FO;if(o){x.save();x.translate(20,0);x.scale(o.sx,1);if(st){x.lineWidth=st+o.b+(st>3?.8:0);x.strokeText(ch,0,o.y)}else{x.fillText(ch,0,o.y);if(o.b){x.strokeStyle=x.fillStyle;x.lineWidth=o.b;x.strokeText(ch,0,o.y)}}x.restore();return}
 if(st){x.lineWidth=st;x.strokeText(ch,20,30)}else x.fillText(ch,20,30)}
/* 会心のマーク（20×20、まん中が0） */
const SKI={
 star:x=>{for(let i=0;i<10;i++){const r=i%2?3.4:8,a=i*Math.PI/5-Math.PI/2;x[i?'lineTo':'moveTo'](Math.cos(a)*r,Math.sin(a)*r)}},
 heart:x=>{x.moveTo(0,7);x.bezierCurveTo(-13,-2,-6,-10,0,-3.5);x.bezierCurveTo(6,-10,13,-2,0,7)},
 flower:x=>{for(let i=0;i<5;i++){const a=i*1.2566-1.571;x.moveTo(0,0);x.ellipse(Math.cos(a)*4.6,Math.sin(a)*4.6,4.2,3,a,0,7)}},
 sun:x=>{for(let i=0;i<16;i++){const r=i%2?5:8.4,a=i*Math.PI/8;x[i?'lineTo':'moveTo'](Math.cos(a)*r,Math.sin(a)*r)}},
 drop:x=>{x.moveTo(0,-8);x.bezierCurveTo(3,-3,6.4,0,6.4,3);x.arc(0,2.6,6.4,0,Math.PI);x.bezierCurveTo(-6.4,0,-3,-3,0,-8)},
 leaf:x=>{x.moveTo(-7,7);x.bezierCurveTo(-9,-5,0,-9,8,-8);x.bezierCurveTo(9,1,4,8,-7,7)},
 flame:x=>{x.moveTo(0,-9);x.bezierCurveTo(2,-4,7,-2,6,3);x.bezierCurveTo(5,8,-5,8,-6,3);x.bezierCurveTo(-7,0,-4,-1,-3,-4);x.bezierCurveTo(-1,-2,1,-4,0,-9)},
 snow:x=>{for(let i=0;i<6;i++){const a=i*1.0472,c=Math.cos(a),s=Math.sin(a);x.moveTo(-s*1.3,c*1.3);x.lineTo(c*8-s*1.3,s*8+c*1.3);x.lineTo(c*8+s*1.3,s*8-c*1.3);x.lineTo(s*1.3,-c*1.3);x.moveTo(c*5.8+1.7,s*5.8);x.arc(c*5.8,s*5.8,1.7,0,7)}},
 bolt:x=>{x.moveTo(2,-9);x.lineTo(-6,1.4);x.lineTo(-1,1.4);x.lineTo(-3,9);x.lineTo(6,-2.4);x.lineTo(1,-2.4);x.closePath()},
 skull:x=>{x.arc(0,-1.5,6.6,2.5,.64+6.283);x.lineTo(4,7);x.lineTo(-4,7);x.closePath()},
 crown:x=>{x.moveTo(-8,6);x.lineTo(-8,-5);x.lineTo(-3.6,-.6);x.lineTo(0,-8);x.lineTo(3.6,-.6);x.lineTo(8,-5);x.lineTo(8,6);x.closePath()},
 gem:x=>{x.moveTo(-4.5,-6);x.lineTo(4.5,-6);x.lineTo(8,-1.5);x.lineTo(0,8);x.lineTo(-8,-1.5);x.closePath()},
 seal:x=>{x.roundRect(-7,-7,14,14,2.5)},
 moon:x=>{x.arc(0,0,7.6,.5,5.2);x.bezierCurveTo(-3,-5,-3,3,6.6,3.8)},
 pumpkin:x=>{x.ellipse(-3.4,1,4.6,6,0,0,7);x.moveTo(8,1);x.ellipse(3.4,1,4.6,6,0,0,7);x.moveTo(3.6,1);x.ellipse(0,1,3.6,6.6,0,0,7);x.rect(-1.2,-9,2.6,4)},
 tree:x=>{x.moveTo(0,-9);x.lineTo(5,-2.6);x.lineTo(3,-2.6);x.lineTo(7.4,4.6);x.lineTo(1.6,4.6);x.lineTo(1.6,8);x.lineTo(-1.6,8);x.lineTo(-1.6,4.6);x.lineTo(-7.4,4.6);x.lineTo(-3,-2.6);x.lineTo(-5,-2.6);x.closePath()},
 paw:x=>{x.ellipse(0,3.4,5.4,4.3,0,0,7);for(const[a,b]of[[-6,-1.6],[-2.3,-5.4],[2.3,-5.4],[6,-1.6]]){x.moveTo(a+2.1,b);x.ellipse(a,b,2.1,2.6,0,0,7)}}};
function sknDetail(x,k,c){x.fillStyle=c;const D=(...a)=>{for(const[X,Y,r]of a){x.beginPath();x.arc(X,Y,r,0,7);x.fill()}};
 if(k==='skull')D([-2.7,-1.5,1.9],[2.7,-1.5,1.9]);else if(k==='flower')D([0,0,1.9]);else if(k==='crown')D([-4,3.4,1.1],[0,3.4,1.1],[4,3.4,1.1]);else if(k==='pumpkin'){x.beginPath();x.moveTo(-4.6,0);x.lineTo(-1.6,0);x.lineTo(-3,-2.6);x.moveTo(4.6,0);x.lineTo(1.6,0);x.lineTo(3,-2.6);x.moveTo(-4.6,2.4);x.lineTo(4.6,2.4);x.lineTo(0,5);x.fill()}
 else if(k==='tree')D([-1.6,-2.4,1],[2,.6,1],[-2.6,2.6,1]);else if(k==='seal'){x.font='800 11px '+FM;x.textAlign='center';x.fillText('会',0,4)}else if(k==='gem'){x.globalAlpha*=.6;x.beginPath();x.moveTo(-8,-1.5);x.lineTo(8,-1.5);x.moveTo(-3,-1.5);x.lineTo(0,8);x.lineTo(3,-1.5);x.lineWidth=.9;x.strokeStyle=c;x.stroke()}}
/* 中身のもよう（字の形の中だけ） */
const SKD={
 stripe:(x,s)=>{x.strokeStyle=s.dc;x.lineWidth=3;x.beginPath();for(let i=-2;i<7;i++){x.moveTo(4+i*7,34);x.lineTo(16+i*7,8)}x.stroke()},
 dots:x=>{x.fillStyle='rgba(255,255,255,.4)';for(let i=0;i<14;i++){x.beginPath();x.arc(10+i%5*5+(i/5|0)%2*2.5,13+(i/5|0)*6,1.5,0,7);x.fill()}},
 bubble:x=>{x.strokeStyle='#fff';x.lineWidth=1;x.fillStyle='rgba(255,255,255,.55)';for(const[a,b,r]of[[15,26,1.9],[24,22,1.5],[17,17,1.2],[22,28,1.2],[25,15,1.5],[14,20,1]]){x.beginPath();x.arc(a,b,r,0,7);x.fill()}},
 net:x=>{x.strokeStyle='rgba(255,255,230,.6)';x.lineWidth=.9;x.beginPath();for(let i=-3;i<9;i++){x.moveTo(i*5,8);x.lineTo(i*5+14,34);x.moveTo(i*5+14,8);x.lineTo(i*5,34)}x.stroke()},
 gloss:x=>{x.fillStyle='rgba(255,255,255,.5)';x.beginPath();x.ellipse(20,14,13,5,0,0,7);x.fill()},
 petal:x=>{x.fillStyle='rgba(255,90,150,.55)';for(const[a,b,r]of[[15,27,.4],[24,24,-.6],[19,18,1.1],[26,14,.2]]){x.beginPath();x.ellipse(a,b,2.4,1.3,r,0,7);x.fill()}},
 horizon:x=>{x.fillStyle='rgba(255,250,190,.75)';for(let i=0;i<4;i++)x.fillRect(4,21+i*2.7,32,1.3-i*.2)},
 drip:(x,s)=>{x.fillStyle=s.dc;x.beginPath();x.moveTo(6,6);x.lineTo(34,6);x.lineTo(34,12.5);for(const[a,b]of[[31,17],[27,12.5],[23,18],[19,12.5],[15,17],[11,12.5],[6,15]])x.quadraticCurveTo(a+2.4,b+3,a,b);x.closePath();x.fill();x.fillStyle='rgba(255,255,255,.5)';x.fillRect(12,12,14,1.3)},
 fluff:x=>{for(const[a,b,r,c]of[[13,15,5,'#ffb8e0'],[25,18,5,'#b8e8ff'],[16,27,5,'#d0b8ff'],[25,28,4,'#ffd8ec']]){const g=x.createRadialGradient(a,b,0,a,b,r+3);g.addColorStop(0,c);g.addColorStop(1,c+'00');x.fillStyle=g;x.fillRect(0,0,40,40)}},
 facet:x=>{x.fillStyle='rgba(255,255,255,.6)';x.beginPath();x.moveTo(6,8);x.lineTo(18,8);x.lineTo(8,34);x.moveTo(24,8);x.lineTo(28,8);x.lineTo(18,34);x.lineTo(14,34);x.fill();x.fillStyle='rgba(20,90,190,.25)';x.beginPath();x.moveTo(34,16);x.lineTo(34,34);x.lineTo(20,34);x.fill()},
 crack:x=>{x.fillStyle='rgba(255,255,255,.85)';x.beginPath();x.moveTo(4,19);x.lineTo(20,17);x.lineTo(18,21);x.lineTo(36,18);x.lineTo(20,25);x.lineTo(22,21);x.closePath();x.fill()},
 metal:x=>{x.fillStyle='rgba(255,255,255,.75)';x.fillRect(4,18.4,32,1.8);const g=x.createLinearGradient(0,20,0,31);g.addColorStop(0,'rgba(40,20,0,.42)');g.addColorStop(.6,'rgba(255,255,255,.25)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(4,20.2,32,12)},
 gem:x=>{x.fillStyle='rgba(255,255,255,.5)';x.beginPath();x.moveTo(8,8);x.lineTo(20,14);x.lineTo(10,22);x.moveTo(21,15);x.lineTo(30,10);x.lineTo(27,20);x.fill();x.fillStyle='rgba(0,0,0,.2)';x.beginPath();x.moveTo(10,23);x.lineTo(20,20);x.lineTo(14,34);x.moveTo(22,24);x.lineTo(33,20);x.lineTo(28,34);x.fill()},
 brush:x=>{x.strokeStyle='rgba(255,255,255,.3)';x.lineWidth=.6;x.beginPath();for(let i=0;i<7;i++){x.moveTo(8,13+i*2.9);x.lineTo(33,10+i*2.9)}x.stroke()},
 chalk:x=>{x.fillStyle='rgba(30,74,58,.5)';for(let i=0;i<46;i++)x.fillRect(9+i*7.31%22,10+i*4.77%22,1.1,1.1)},
 stars:x=>{x.fillStyle='#fff';for(let i=0;i<20;i++){const r=i%5?0.9:1.7;x.fillRect(10+i*6.13%20,11+i*8.37%20,r,r)}const g=x.createRadialGradient(24,16,0,24,16,8);g.addColorStop(0,'rgba(120,220,255,.6)');g.addColorStop(1,'rgba(120,220,255,0)');x.fillStyle=g;x.fillRect(0,0,40,40)},
 rib:x=>{x.strokeStyle='rgba(110,30,0,.4)';x.lineWidth=1.3;x.beginPath();for(const a of[14.5,19.5,24.5]){x.moveTo(a,9);x.quadraticCurveTo(a+(a-19.5)*.6,20,a,33)}x.stroke()},
 flame:x=>{x.fillStyle='rgba(255,255,190,.85)';x.beginPath();x.moveTo(8,34);for(const[a,b]of[[11,25],[14,29],[18,23],[21,28],[25,24],[28,29],[32,26]])x.lineTo(a,b);x.lineTo(34,34);x.fill()}};
/* 外側のかざり（ふちの後ろか、上） */
function sknOut(x,s,o,top){
 if(top&&s.d==='ears'){x.fillStyle=o;for(const a of[-1,1]){x.beginPath();x.moveTo(20+a*1.5,12);x.lineTo(20+a*7.4,3.6);x.lineTo(20+a*8.6,13.5);x.fill()}x.fillStyle='#ff9ab0';for(const a of[-1,1]){x.beginPath();x.moveTo(20+a*3.8,10.4);x.lineTo(20+a*6.8,6);x.lineTo(20+a*7.4,11);x.fill()}}
 if(!top&&s.d==='flame'){x.fillStyle=o;x.beginPath();x.moveTo(9,18);for(const[a,b]of[[9,7],[13,11],[17,3.4],[21,10],[26,5],[27,11],[31,9],[31,18]])x.lineTo(a,b);x.fill()}
 if(top&&s.d==='cap'){x.fillStyle='#ffffff';x.strokeStyle='#b8d4f4';x.lineWidth=.8;x.beginPath();x.moveTo(12,13.4);x.bezierCurveTo(12,8,28,8,28,13.4);x.quadraticCurveTo(26.4,16.4,24.4,13.8);x.quadraticCurveTo(21.6,17.6,19,13.8);x.quadraticCurveTo(15.6,16.8,12,13.4);x.fill();x.stroke()}}
/* 1文字（または会心のマーク）を絵にして、ふち e と中身 f に分けて返す */
function sknG(id,ch,k,i=0,fn=OPT.dfont,fr=0){
 const S1=Math.min(3,Math.max(1,S));if(DST.s!==S1){DST.s=S1;DST.g={}}
 let s=SKN[id]||SKN.def;const fo=id!=='_o'&&id!=='_p'&&/\d/.test(ch)&&DFM[fn]&&DFM[fn].ok?DFM[fn]:null;if(fo&&!s.dg)s={...s,f:null,s:0};const cr=k==='c'?1:0,v=s.v&&(!cr||s.cr)?i%s.v:0,q=id+k+ch+v+(fo?fn:'')+(s.pl?'p'+i%6:'')+(fr?'~'+fr:''),h=DST.g[q];if(h)return h;
 const mk=f=>{const c=document.createElement('canvas');c.width=c.height=Math.ceil(40*S1);const x=c.getContext('2d');x.scale(S1,S1);x.textAlign='center';x.textBaseline='alphabetic';x.lineJoin='round';f(x);return c};
 const ph=s.an?fr/s.an:0,C=s.anc?s.anc(ph,cr):cr?(s.cr&&s.vc?s.vc[(v+3)%s.v]:s.c):s.vc?s.vc[v]:s.n,o=s.o[cr],fam=s.f&&!/^(pix|seg)$/.test(s.f)&&!/[万億兆]/.test(ch)?s.f:FR,ico=ch==='★'&&SKI[s.k],un=/[万億兆]/.test(ch),fz=un?17:s.f===FM?26:s.f===FA?22:25,F=x=>{if(fo){x.font=`${fo.z}px ${fo.fam}`;x.FO=fo;return}x.font=`900 ${fz}px ${fam}`;if(s.s){x.translate(20,20);x.transform(1,0,s.s,1,0,0);x.translate(-20,-20)}},pad=s.ow!=null?s.ow:s.f==='pix'?3.2:s.f==='seg'?4:6.5;let w=14.6,pc=null;
 const gr=x=>{if(un)return s.d==='brush'||id==='galaxy'?C[1]:C[0];const g=ico?x.createLinearGradient(0,-8,0,8):x.createLinearGradient(0,11,0,30);g.addColorStop(0,C[0]);g.addColorStop(.5,C[1]);g.addColorStop(1,C[2]);return g};
 if(s.dg&&/[\d万億兆,]/.test(ch)){const em=s.em&&id!=='emokey',M=(s.um||{'万':'✨','億':'🔥','兆':'👑'})[ch];if(/\d/.test(ch)||em&&M){const f=mk(x=>{if(/\d/.test(ch))s.dg(x,+ch,cr,fr);else{x.font='14px "Apple Color Emoji","Segoe UI Emoji","Noto Color Emoji",sans-serif';x.textBaseline='middle';x.fillText(M,20,23)}});return DST.g[q]={e:document.createElement('canvas'),f,w:/\d/.test(ch)?s.adv:14,no:1}}}
 const e=mk(x=>{if(s.sd&&!ico){x.shadowColor='rgba(0,0,0,.45)';x.shadowBlur=2*S1;x.shadowOffsetY=1.6*S1}else if(s.ow===0&&!s.pl){x.shadowColor='rgba(0,0,0,.95)';x.shadowBlur=2.6*S1;x.shadowOffsetX=.8*S1;x.shadowOffsetY=1.2*S1}
  F(x);x.strokeStyle=x.fillStyle=o;if(s.g){x.shadowColor=s.g[cr];x.shadowBlur=7*S1}
  if(ico){x.translate(23,22);x.beginPath();SKI[s.k](x);x.lineWidth=s.k==='snow'?3.2:4.4;x.stroke();x.fill();return}sknOut(x,s,o,0);sknOut2(x,s,o,0,ph,cr);x.fillStyle=x.strokeStyle=o;w=x.measureText(ch).width;if(s.pl&&/\d/.test(ch)){pc=sknPl(x,s,i%6,cr);return}if(s.pl){x.strokeStyle='#ffffff';sknCh(x,ch,s.f,5);return}
  if(!pad){x.fillStyle='#000';sknCh(x,ch,s.f,0);sknCh(x,ch,s.f,0);return}sknCh(x,ch,s.f,pad);if(s.g)sknCh(x,ch,s.f,pad);
  if(s.line){x.shadowBlur=0;x.globalCompositeOperation='destination-out';x.fillStyle='#000';sknCh(x,ch,s.f,0)}});
 const f=mk(x=>{F(x);if(ico){x.translate(23,22);x.beginPath();SKI[s.k](x);x.fillStyle=gr(x);x.fill();sknDetail(x,s.k,s.k==='seal'?'#fff4e8':s.k==='flower'?'#ffe86a':o);return}
  if(s.hol){x.fillStyle=C[1];x.strokeStyle=C[0];sknCh(x,ch,s.f,0);x.globalCompositeOperation='destination-out';x.save();x.translate(20,20);x.scale(.93,.95);x.translate(-20,-20);x.restore();x.globalCompositeOperation='source-over';return}
  if(s.line){x.strokeStyle=x.fillStyle=C[1];sknCh(x,ch,s.f,1.9);return}
  if(s.o2==='ghost'){for(const[a,c]of[[-1.3,'#2af0ff'],[1.3,'#ff3ad8']]){x.save();x.globalAlpha=.75;x.translate(a*(1+.35*Math.sin(ph*TAU)),0);x.fillStyle=c;sknCh(x,ch,s.f,0);x.restore()}}
  x.fillStyle=pc||gr(x);if(s.pl)F(x);sknCh(x,ch,s.f,0);
  const D=SKD[s.d];if(D&&!(s.dn&&cr)){x.globalCompositeOperation='source-atop';x.save();D(x,s,ph,cr,v);x.restore();x.globalCompositeOperation='source-over'}
  if(s.d2&&SKD[s.d2]){x.globalCompositeOperation='source-atop';x.save();SKD[s.d2](x,s,ph,cr);x.restore();x.globalCompositeOperation='source-over'}
  if(s.i2&&/\d/.test(ch)){x.save();x.strokeStyle=s.i2;x.setLineDash([2.2,1.7]);x.globalCompositeOperation='source-atop';sknCh(x,ch,s.f,1.5);x.restore()}
  if(s.i&&!s.f?.includes?.('pix')){const y=mk(z=>{F(z);z.strokeStyle=s.i;sknCh(z,ch,null,1.5);z.globalCompositeOperation='destination-in';z.fillStyle='#000';sknCh(z,ch,null,0)});x.save();x.setTransform(1,0,0,1,0,0);x.globalAlpha=.75;x.drawImage(y,0,0);x.restore()}
  sknOut(x,s,o,1);sknOut2(x,s,o,1,ph,cr)});
 return DST.g[q]={e,f,w:s.adv&&/\d/.test(ch)?s.adv:fo?fo.w:/\d/.test(ch)?14.6:ico?14:un?16.5:ch===','||ch==='.'?6.5:Math.max(6,w-.5)}}
/* 文字のならびを描く。h＝字の大きさ（ふつう25） */
function sknDraw(x,id,s,cx0,y0,k,h=25,fn=OPT.dfont){
 const D0=SKN[id]||SKN.def,T=RMO.matches?0:performance.now()/1000,an=D0.an>1?D0.an:0,f0=an?Math.floor(T*D0.fps):0,hs=i=>Math.abs(Math.sin(i*78.23+s.length*3.1+(+s.replace(/\D/g,'')%9973)*12.9898)*43758.5453)%1,nd=i=>s.slice(0,i).replace(/\D/g,'').length,fr=i=>D0.pick?/\d/.test(s[i])?D0.pick(nd(i),hs(i)):0:D0.pool?1+Math.floor(hs(i)*(D0.pool-1)):an?((f0-i*D0.st)%an+an)%an:0;
 const SZ=1,z=h/25,A=[...s].map((q,i)=>sknG(id,q,k,i,fn,fr(i))),w=A.reduce((a,g)=>a+g.w,0)*z,X=cx0-w/2,Y=y0-30*z,D=40*z,hk=D0.bf||D0.af,b=hk&&{x:cx0,y:y0-9.5*z,w,z,t:T,cr:k==='c'?1:0,s:((s.charCodeAt(0)*7+s.charCodeAt(s.length-1)*13+s.length*5+Math.abs(Math.round(y0))*3)%97)/97};
 if(D0.bf&&DST.ps!==2)D0.bf(x,b);if(DST.ps===1)return;
 if(k==='c'){const g=sknG(id,'★','c',0,fn,0);x.drawImage(g.e,X-32*z,Y-2*z,D,D);x.drawImage(g.f,X-32*z,Y-2*z,D,D)}
 for(const l of['e','f']){let q=X,i=0;for(const g of A){if(g.no&&l==='e'){q+=g.w*z;i++;continue}const by=D0.bob?Math.sin(T*7-i*.75)*D0.bob*z:0;x.drawImage(g[l],q+(g.w*z-D)/2,Y+by,D,D);q+=g.w*z;i++}}
 if(D0.af)D0.af(x,b)}
const dskin=k=>k==='o'?'_o':OPT.dskin;SKN._p={t:'',n:['#f0f8ff','#9accff','#4a90e8'],c:['#fff','#eee','#ccc'],o:['#0c2450','#0c2450'],k:'star'};SKN._o={t:'',n:['#ffffff','#d0d8e8','#96a2b8'],c:['#fff','#eee','#ccc'],o:['#2a3244','#2a3244'],k:'star'};
/* 設定の中の、スキンとフォントをえらぶ所。見本は、今えらんでいる組み合わせで描く */
const sknBtn=(a,id,on,n)=>`<button data-${a}="${id}" class="${on?'on':''}" aria-pressed="${on}"><canvas width="236" height="120"></canvas><small>${n}</small></button>`;
let skCat='';const sknList=()=>`<div class="tabs skct">${[['','すべて'],...Object.entries(SKCAT)].map(([k,n])=>`<button data-skc="${k}" class="${skCat===k?'on':''}">${n}</button>`).join('')}</div><div class="skn">${SK_K.map(id=>sknBtn('skn',id,OPT.dskin===id,SKN[id].t).replace('<button ',`<button data-g2="${SKN[id].g2}" ${skCat&&SKN[id].g2!==skCat?'hidden ':''}`)).join('')}</div>`,dfList=()=>`<div class="skn">${sknBtn('dfn','',!OPT.dfont,'おまかせ')}${DFN.map(q=>sknBtn('dfn',q[0],OPT.dfont===q[0],q[1])).join('')}</div>`;
function sknPaint(w){
 const go=mv=>w.querySelectorAll('[data-skn],[data-dfn]').forEach(b=>{if(b.hidden)return;if(mv===1){const q=SKN[b.dataset.skn||OPT.dskin];if(!(q.an>1||q.mv))return;const r=b.getBoundingClientRect(),g=b.parentNode.getBoundingClientRect();if(r.bottom<g.top||r.top>g.bottom||r.top>innerHeight)return}const x=b.querySelector('canvas').getContext('2d'),id=b.dataset.skn||OPT.dskin,fn=b.dataset.dfn??OPT.dfont;x.setTransform(2,0,0,2,0,0);x.clearRect(0,0,118,60);DST.q=.6;DST.age=(performance.now()/1000+id.length*.13)%1.6;const bg=SKN[id].dg?21:22;sknDraw(x,id,'12345',56,25,'n',bg,fn);sknDraw(x,id,'67890',63,51,'c',bg,fn);DST.age=1});go();
 Promise.all(DFN.map(q=>dfLoad(q[0]))).then(()=>{if(w.querySelector('[data-dfn]'))go()});

 dmoStart(w);dmoName(w);
 /* マウスをのせている間は、その組み合わせをためして見せる */
 for(const[a,k]of[['skn','dskin'],['dfn','dfont']])w.querySelectorAll(`[data-${a}]`).forEach(b=>{b.addEventListener('pointerenter',e=>{if(e.pointerType!=='mouse')return;DMO.try={[k]:b.dataset[a]};dmoReset();dmoName(w)});b.addEventListener('pointerleave',()=>{if(DMO.try){DMO.try=null;dmoReset();dmoName(w)}})});
 clearInterval(sknPaint.iv);sknPaint.iv=setInterval(()=>{if(!w.querySelector('[data-skn]')||!isOpen('optw')){if(!w.isConnected)clearInterval(sknPaint.iv);return}go(1)},90);
 w.querySelectorAll('[data-skc]').forEach(b=>b.addEventListener('click',()=>{skCat=b.dataset.skc;w.querySelectorAll('[data-skc]').forEach(q=>q.classList.toggle('on',q===b));w.querySelectorAll('[data-skn]').forEach(q=>q.hidden=!!skCat&&q.dataset.g2!==skCat);b.parentNode.nextElementSibling.scrollTop=0;go()}));
 for(const[a,k]of[['skn','dskin'],['dfn','dfont']])w.querySelectorAll(`[data-${a}]`).forEach(b=>b.addEventListener('click',()=>{OPT[k]=b.dataset[a];DST.g={};saveOpt();DMO.try=null;dmoReset();dmoName(w);w.querySelectorAll(`[data-${a}]`).forEach(q=>{const on=q===b;q.classList.toggle('on',on);q.setAttribute('aria-pressed',on)});go()}))}
