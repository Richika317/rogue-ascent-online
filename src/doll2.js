/* ===== v079 ドット人形（今風）=====
   1ドット=0.75単位。髪は細い束を1本ずつ流して描き、ふちはその場所の色を濃くした色。右向き */
const WEARS=['職業に合わせる','ロングコート','ミリタリージャケット','白銀の軽よろい','オフショルドレス','ケープとリボン','レースの聖衣','フリルドレス','テックウェア','オーバーパーカー','ブレザー','ニットワンピ','和ゴシック'];
const DOT=(()=>{
const SS=4,Q=3,W=150,H=132,OX=72,OY=111,DW=W*SS/Q,DH=H*SS/Q;let big,mid,X;
const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
const BD=['','gori','astral','gra','val','elfin','iya','ast','zev','hood','blaz','knit','wa'],BODY={beginner:'hood',warrior:'astral',paladin:'gra',valkyrie:'val',kensei:'wa',mage:'elfin',sage:'elfin',hoshiyomi:'ast',bishop:'iya',majokko:'ast',shoukan:'elfin',archer:'gori',sniper:'gori',spiritarcher:'elfin',karakuri:'zev',makyu:'iya',thief:'zev',assassin:'zev',entertainer:'blaz',kaitou:'astral'};
const NP={astral:'astral',elfin:'elfin',iya:'iya',zev:'zev',val:'val',gra:'gra',asutera:'ast',shop:'knit'};
const t3=(c,l)=>l<0?mix(c,'#25163c',Math.min(1,-l)):mix(c,'#fffaf6',Math.min(1,l)),T=(a,f)=>{X.save();f();X.restore()},rn=i=>{const v=Math.sin(i*12.9898+4.1)*43758.5453;return v-Math.floor(v)};
/* 服の面：やわらかい3段階の影 */
function S(d,c,o={}){const p=new Path2D(d);X.save();X.fillStyle=t3(c,-(o.k??.26));X.fill(p);X.clip(p);X.translate(-(o.x??1.5),-(o.y??1));X.fillStyle=t3(c,-.1);X.fill(p);X.translate(-.9,-.6);X.fillStyle=c;X.fill(p);if(o.h!==0){X.translate(-(o.hx??2.4),-(o.hy??.9));X.fillStyle=t3(c,o.h??.22);X.globalAlpha=.7;X.fill(p);X.globalAlpha=1}X.restore();if(o.l!==0){X.strokeStyle=o.lc||t3(c,-.62);X.lineWidth=o.l||.75;X.lineJoin=X.lineCap='round';X.stroke(p)}}
const L=(d,c,w=.75)=>{X.strokeStyle=c;X.lineWidth=w;X.lineJoin=X.lineCap='round';X.stroke(new Path2D(d))},F=(d,c)=>{X.fillStyle=c;X.fill(new Path2D(d))},D=.75,px=(x,y,w,h,c)=>{X.fillStyle=c;X.fillRect(x*D,y*D,w*D,h*D)},R=(x,y,w,h,c)=>{X.fillStyle=c;X.fillRect(x,y,w,h)};
/* ---- 髪の束：4点の曲線を細かく区切り、明るさを変えながら引く ---- */
const bz=(a,b,c,d,t)=>{const u=1-t;return u*u*u*a+3*u*u*t*b+3*u*t*t*c+t*t*t*d};
function strand(p,w0,w1,f,n=9,wave){X.lineCap='round';let x=p[0],y=p[1];for(let i=1;i<=n;i++){const t=i/n,a=bz(p[0],p[2],p[4],p[6],t)+(wave?wave(t):0),b=bz(p[1],p[3],p[5],p[7],t);X.strokeStyle=f(t);X.lineWidth=w0+(w1-w0)*Math.pow(t,1.6);X.beginPath();X.moveTo(x,y);X.lineTo(a,b);X.stroke();x=a;y=b}}
/* 左右の端の曲線のあいだを束で埋める（長い髪・おさげ） */
function flow(A,B,c,n,o={}){const wv=o.wv||0;const dk=o.dk||0,tip=o.tip,sd=o.sd||1,ord=[...Array(n).keys()].sort((a,b)=>rn(a+sd*31)-rn(b+sd*31));for(const i of ord){const u=(i+.5)/n,r=rn(i*7+sd),j=(rn(i*3+sd)-.5)*(o.j??4),p=A.map((v,k)=>v+(B[k]-v)*u+(k===7?j:k===6?j*.25:0)),b=Math.sin((u*.9+.12)*3.14)*.2-.16+(r-.5)*.2+(r<.16?-.2:0)-dk;
  strand(p,o.w||2.3,o.we||.8,t=>{let l=b+(t<.16&&!o.nr?-.12:0)+(o.sh!==0?Math.exp(-Math.pow((t-.3-(r-.5)*.1)/.1,2))*.24:0);const q=t3(c,l);return tip&&t>.4?mix(q,tip,(t-.4)*.95):q},wv?16:9,wv?t=>Math.sin(t*(o.wf||11)+(o.wp||0)+u*.8)*wv*Math.min(1,t*2.2)*(1+t*.5):0)}}
/* 頭：つむじから毛先の点へ束を流す。hem=[[x,y,はね]…] */
function cap(c,hem,o={}){const px0=o.px??1,py0=-68.5;F('M-17.500 -50Q-18.500 -68 0 -69Q18 -68 16.500 -50Q10 -55 0 -54Q-10 -55 -17.500 -50Z',t3(c,-.2));
 const N=hem.length,ord=hem.map((h,i)=>i).sort((a,b)=>Math.abs(hem[b][0]-2)-Math.abs(hem[a][0]-2));
 for(const i of ord)for(let k=0;k<(o.m||3);k++){const h=hem[i],g=hem[Math.min(N-1,i+1)],v=k/(o.m||3),r=rn(i*5+k*17+(o.sd||0)),x=h[0]+(g[0]-h[0])*v,y=h[1]+(g[1]-h[1])*v+(r-.5)*(o.j??2.2),fl=(h[2]||0),s=x<0?-1:1,ax=Math.abs(x),side=Math.max(0,Math.min(1,(ax-9)/7)),p0x=px0+(x-px0)*.2,
   p=[p0x,py0+Math.abs(x-px0)*.03,px0+(x-px0)*(.7+side*.35),-68.5+side*3,x*(1+.05*(1-side))+s*side*2.2,-57+side*4,x+fl,y];
  const b=-.05-(x>8?(x-8)*.022:0)-(x<-12?.05:0)+(r-.5)*.18+(r<.14?-.2:0);strand(p,2.5,o.we??.9,t=>{const e=Math.exp(-Math.pow((t-.43-(r-.5)*.12)/.1,2))*(o.flat?.12:x>10?.14:.34);return t3(c,b+e-(t<.12?.1:0)-(t>.86?.04:0))},10)}
 // 分け目
 if(o.part!==0)L(`M${px0} -68.500Q${px0-1} -65 ${px0+.5} -62`,t3(c,-.4),.7)}
const wisp=(c,...a)=>{for(const p of a)strand(p,1,.5,t=>t3(c,-.12+t*.12),8)};
const tuft=(c,p,l=0)=>strand(p,3,.6,t=>t3(c,-.06+l+Math.exp(-Math.pow((t-.35)/.16,2))*.24),8);
const BANG=(f,y=-46,x0=-13,x1=13,n=12)=>[...Array(n+1)].map((_,i)=>{const x=x0+(x1-x0)*i/n;return[x,y+(f?f(i/n,i):0),0]});
const SIDE=(a,b)=>[[-17,a,-.6],[-15.500,a+1,-.3]],SR=a=>[[14.500,a,0],[16.300,a-1,.6]];
/* ---- 前髪・頭 ---- */
const jag=(u,i)=>(i%3===1?1.600:i%3===2?-.8:.3);
const FR={
 0:c=>{cap(c,[...SIDE(-37),...BANG((u,i)=>jag(u,i)+(u-.3)*-1.500),...SR(-39)],{px:3});tuft(c,[2,-67,5,-72,9,-71,11,-68])},
 1:c=>{cap(c,[...BANG((u,i)=>jag(u,i)*.6,-45.500)],{px:0,j:1.4});flow([-15,-60,-20,-52,-17,-38,-21.500,-31],[-9,-58,-11,-48,-10,-36,-12,-31.500],c,8,{j:2.500,sd:3,nr:1});flow([12,-60,15,-50,12.500,-38,13.500,-33],[15,-59,19,-50,16.500,-38,20,-32.500],c,5,{j:2,dk:.08,sd:4,nr:1})},
 2:c=>{cap(c,BANG((u,i)=>jag(u,i),-45.500),{px:0});flow([-15,-60,-20,-50,-17,-36,-17.500,-22],[-10,-58,-12,-48,-11,-36,-13,-24],c,6,{j:5,sd:5,nr:1});flow([12.500,-59,15,-50,13,-38,13,-27],[15,-59,19,-50,17,-38,16.500,-26],c,4,{j:4,dk:.06,sd:6,nr:1})},
 3:c=>{for(const p of [[-8,-62,-16,-69,-21,-66,-24,-61],[-11,-56,-19,-58,-23,-52,-24.500,-48],[-4,-65,-8,-73,-14,-74,-17,-71],[10,-62,16,-69,20,-66,22,-61],[13,-56,19,-56,21,-50,21,-46]])for(let k=0;k<4;k++)tuft(c,p.map((v,i)=>v+(i%2?k*1.200:k*.7*(p[6]<0?1:-1))),-k*.05);
  cap(c,[[-19,-41,-2.500],[-17.500,-44,-2],[-15.500,-37,-1],...BANG((u,i)=>jag(u,i)*1.700-u*1.500,-45.500,-12,13,10),[15,-40,1],[17.500,-43,2]],{px:2,j:3.500,part:0});for(const p of [[1,-66,2,-73,7,-75,10,-72],[-1,-66,-3,-72,-7,-74,-9,-72],[4,-66,9,-71,13,-71,15,-68]])for(let k=0;k<3;k++)tuft(c,p.map((v,i)=>v+(i%2?k*.8:k*.8)),k*.04)},
 4:c=>{cap(c,[[-15.500,-42,0],...BANG((u,i)=>jag(u,i)-Math.sin(u*3.140)*.8,-45.500),[15,-42,0]],{px:1});wisp(c,[-14,-52,-17,-46,-15,-40,-16,-35],[14,-52,17,-46,15.500,-40,16,-35],[-13,-50,-14,-44,-13,-38,-14.500,-33])},
 5:c=>{cap(c,[[-15,-45,0],...BANG((u,i)=>jag(u,i)+(u<.35?-1:0)+(u-.4)*2.200,-46),[15,-42,0]],{px:5});wisp(c,[-13,-54,-16,-46,-14,-39,-16,-33],[-12,-53,-14,-45,-12.500,-39,-14,-32],[14,-54,17,-46,15,-39,16,-33],[13,-54,15.500,-46,14,-39,14,-34])},
 6:c=>{cap(c,[[-18,-42,-2],[-16.500,-39,-1],...BANG((u,i)=>jag(u,i)*1.200,-45.500,-12,12,9),[15,-41,1],[17,-43,2]],{px:3,j:3});for(const [a,b,s] of [[-19,-40,1],[-16,-34,1],[-20,-48,1],[17,-37,-1],[19,-45,-1],[-11,-32,1],[-18,-56,1],[17,-54,-1]]){strand([a+4*s,b-7,a-3*s,b-7,a-5*s,b+1,a,b+2],2.600,1.400,t=>t3(c,-.12+Math.sin(t*3.140)*.26));strand([a,b+2,a+4*s,b+2,a+3*s,b-3,a,b-2],1.400,.8,t=>t3(c,-.24+t*.2))}},
 7:c=>{cap(c,[[-15.500,-43,0],...BANG((u,i)=>jag(u,i)*.7,-45.500),[15,-43,0]],{px:0});wisp(c,[-14,-52,-18,-44,-14.500,-36,-17,-30],[-13,-52,-15.500,-44,-13,-37,-14,-31],[14,-52,18,-44,14.500,-37,16.500,-31])},
 8:c=>{cap(c,BANG((u,i)=>jag(u,i)-Math.abs(u-.45)*1.500,-45.500),{px:-1});const tp=mix(c,'#ffd0e4',.55);flow([-15,-60,-21,-50,-15,-38,-21,-24],[-10,-58,-13,-48,-9.500,-37,-14,-25],c,7,{j:4,sd:8,nr:1,tip:tp,wv:1.3});flow([12.500,-59,17,-50,11.500,-39,15.500,-27],[15,-59,20.500,-50,15,-38,19.500,-26],c,5,{j:4,dk:.05,sd:9,nr:1,tip:tp,wv:1.3,wp:3})},
 9:c=>{cap(c,[[-15.500,-44,0],...BANG((u,i)=>jag(u,i)*.8+(u-.5)*-1.500,-45.500),[15,-43,0]],{px:2});flow([-15,-56,-18,-48,-15.500,-38,-17,-28],[-12.500,-56,-14,-48,-12.500,-38,-14,-29],c,4,{j:4,sd:12,nr:1});wisp(c,[14,-54,18,-46,14.500,-38,17,-30],[13,-53,16,-45,13.500,-38,15,-31])},
 10:c=>{cap(c,[[-19,-38,-2.500],[-17,-35,-2],[-14.500,-37,-1],...BANG((u,i)=>jag(u,i)*1.500,-45,-12,13,10),[15,-39,1.500],[17,-41,2.500]],{px:3,j:3});tuft(c,[0,-67,3,-73,8,-73,11,-70]);tuft(c,[-2,-67,-5,-72,-10,-72,-12,-69])},
 11:c=>{cap(c,[[-18,-36,-1.200],[-17,-35,-1],[-15.500,-36,-.6],[-14,-39,0],[-13,-43,0],[-11.500,-47.500,-.5],[-8.500,-49.500,-1],[-5,-52,-1.500],[-1.500,-55,-1],[2,-56,1],[5,-53.500,1.500],[8.500,-50,1],[11.500,-47,.6],[13.500,-42,.3],[15,-38,.4],[16.500,-38,1]],{px:0,j:1.600});wisp(c,[2,-64,4,-60,2,-55,5,-50])}};
/* ---- 後ろ髪 ---- */
let noN=0;const nape=(c,y,x=0)=>noN||flow([-14,-52,-17,-44,-15,-38,-14-x,y],[12,-50,14,-44,12,-38,11+x,y],c,14,{dk:.24,j:3,sh:0,sd:2});
const BK={
 0:c=>nape(c,-32),1:c=>nape(c,-30,4),
 2:(c,w)=>flow([-14,-58,-23,-44,-19-w*.4,-28,-20-w,-9],[13,-56,20,-44,14-w*.3,-28,12-w,-10],c,22,{dk:.13,j:6,sd:7}),
 3:c=>nape(c,-32,1),
 4:(c,w)=>{for(const [x,s,k] of [[-14,-1,0],[13.500,1,.08]])flow([x,-60,x+s*17,-60,x+s*5-w*.5,-34,x+s*13-w,-13],[x,-54,x+s*6,-50,x-s*4-w*.5,-32,x+s*3-w,-12],c,11,{dk:k,j:6,sd:13+s,w:2.500,wv:1.9,wp:s*2})},
 5:(c,w)=>{flow([-9,-68,-31,-76,-24-w*.5,-44,-29-w,-20],[-10,-60,-18,-58,-12-w*.5,-40,-17-w,-19],c,14,{j:7,sd:21,w:2.500,wv:1.5});nape(c,-34)},
 6:c=>flow([-15,-56,-24,-44,-17,-36,-20,-28],[13,-54,21,-44,14,-36,15,-28],c,18,{dk:.2,j:4,sh:0,sd:15}),
 7:c=>{nape(c,-34);for(const [a,b] of [[-14.500,-62],[14,-62]]){X.fillStyle=t3(c,-.3);X.beginPath();X.arc(a,b,6.800,0,7);X.fill();for(let i=0;i<9;i++){const q=i*.7;strand([a+Math.cos(q)*6,b+Math.sin(q)*6,a+Math.cos(q+.9)*7,b+Math.sin(q+.9)*7,a+Math.cos(q+1.900)*4.500,b+Math.sin(q+1.900)*4.500,a+Math.cos(q+2.600)*1.500,b+Math.sin(q+2.600)*1.500],1.900,.8,t=>t3(c,-.16+(i%3===0?.26:i%3===1?.08:-.05)-t*.14))}wisp(c,[a,b+5,a+(a<0?-6:6),b+8,a+(a<0?-3:3),b+12,a+(a<0?-6:6),b+15])}},
 8:(c,w)=>{const tp=mix(c,'#ffd0e4',.6);flow([-14,-58,-31,-42,-10-w*.4,-30,-27-w,-6],[0,-56,-6,-42,2-w*.3,-28,-6-w,-7],c,16,{dk:.1,j:6,sd:17,tip:tp,wf:13,wv:2.6,w:2.500});flow([0,-56,6,-42,-2,-28,3-w,-8],[13,-56,29,-42,8-w*.3,-30,22-w,-8],c,14,{dk:.16,j:6,sd:18,tip:tp,wf:13,wv:2.6,wp:3,w:2.500})},
 9:(c,w)=>{flow([-14,-58,-25,-44,-16-w*.4,-28,-22-w,-10],[13,-56,22,-44,12-w*.3,-28,15-w,-11],c,21,{dk:.13,j:7,sd:19,wv:1.2,wf:8});},
 10:(c,w)=>flow([-14,-52,-20,-42,-14-w*.3,-32,-20-w,-23],[12,-50,18,-42,10,-32,14-w*.5,-25],c,16,{dk:.14,j:6,sd:20}),
 11:c=>nape(c,-31,1)};
/* ---- 顔：0.75単位のドットで置く ---- */
const IRC=['#6a6470','#7a5a48','#a03a4a','#7a6c8c','#4a74c0','#c08a2a','#3a8a9a','#b0589c'];
function eye(x,y,s,fc,ir,o){const K='#1c1218',q=(a,b,w,h,c)=>px(s>0?x+a:x+7-a-w,y+b,w,h,c),I2=mix(ir,'#ffffff',.5),I0=mix(ir,'#140c1c',.62);/* aは内側から外側へ */
 if(o.hit){for(const [a,b] of [[5,1],[4,2],[3,3],[4,4],[5,5]])q(a-1,b,2,1,K);return}
 if(o.bl||fc===3&&o.bl){q(0,4,6,1,K);q(6,3,1,1,K);return}
 if(fc===1){q(0,4,1,1,K);q(1,3,1,1,K);q(2,2,3,1,K);q(5,3,1,1,K);q(6,4,1,1,K);return}
 q(0,-2,6,2,'rgba(226,120,74,.34)');q(0,-1,3,1,'rgba(214,92,56,.34)');
 const lo=fc===3?2:0,t=fc===4||fc===7?1:0;
 q(1,lo-1+(lo?1:0),5,1,K);q(0,lo,7,1,K);if(!lo)q(5,1,2,1,K);q(7,lo+(fc===6?1:fc===5||fc===2?-1:0),1,1,K);if(fc===2)q(1,1,3,1,K);
 q(0,lo+1,1,4-lo,'#fdf8f8');q(5,lo+1+(lo?0:1),1,3-lo,'#efe6ec');
 q(1,lo+1,4,1,I0);q(1,lo+2,4,1,I0);q(1,Math.max(3,lo+1),4,1,mix(ir,'#140c1c',.25));q(1,4,4,1,ir);q(2,5,2+t,1,I2);q(2,3,2,1,K);
 q(1,lo+1,1,t?2:1,'#fff');if(t)q(2,lo+1,1,1,'#fff');q(4,4,1,1,I2);if(fc===7)q(3,4,1,1,'#fff');if(fc===5){q(2,2,1,3,K);q(3,2,1,3,K)}q(1,6,4,1,'rgba(180,110,90,.28)')}
function head(sk,c,lk,o){const hs=lk.hs|0,lc=t3(sk,-.6),d='M-12.500 -53Q-15 -43 -11.500 -37.500Q-6 -31.500 1.500 -31Q9 -31.500 12.500 -37.500Q15 -44 12.500 -54Q0 -62 -12.500 -53Z',p=new Path2D(d),hi=mix(sk,'#ffffff',.55),sd=mix(sk,'#f0935a',.42);
 if(!lk.ear&&hs!==1&&hs!==2&&hs!==8&&hs!==6){S('M-11 -43Q-16 -46 -16 -41Q-15 -37 -10.500 -37.500Z',sk,{h:0,k:.12,lc});L('M-14 -42.500Q-12.500 -42.500 -12.500 -39.500',mix(sk,'#d8643c',.6),.8)}
 X.save();X.fillStyle=hi;X.fill(p);X.clip(p);X.strokeStyle=mix(hi,sd,.55);X.lineWidth=5;X.stroke(p);X.strokeStyle=sd;X.lineWidth=2.400;X.stroke(p);if(hs!==11){X.fillStyle=mix(sk,'#e8925c',.38);X.fillRect(-14,-54,30,7.500);X.fillStyle=mix(sk,'#f0a878',.3);X.fillRect(-14,-46.500,30,1.200)}X.restore();
 L('M-13.500 -48Q-14.500 -42 -11.500 -37.500Q-6 -31.500 1.500 -31Q9 -31.500 12.500 -37.500Q14.500 -42 13.500 -48',lc,.9);
 const fc=lk.fc|0,ir=lk.iris||IRC[fc]||IRC[0],y=-56,bc=t3(c,-.3);eye(-9,y,-1,fc,ir,o);eye(8,y,1,fc,ir,o);
 if(!o.hit){const b=fc===2?1:0;px(-8,y-4+b,4,1,bc);px(-9,y-3,1,1,bc);px(8+b,y-4+b,4,1,bc);px(12,y-3-b,1,1,bc)}
 px(-9,y+8,4,1,'rgba(255,128,118,.34)');px(-8,y+9,2,1,'rgba(255,128,118,.26)');px(13,y+8,3,1,'rgba(255,128,118,.34)');
 const m='#b04a44';if(o.atk){px(2,y+9,3,1,'#7a2430');px(2,y+10,3,1,'#c4606a')}else if(o.hit)px(2,y+10,3,1,'#7a2430');else if(fc===1||fc===7){px(1,y+9,1,1,m);px(2,y+10,3,1,m);px(5,y+9,1,1,m)}else if(fc===5){px(2,y+10,3,1,m);px(5,y+9,1,1,m)}else{px(2,y+10,2,1,m);px(4,y+10,1,1,'rgba(176,74,68,.4)')}}
/* ---- 服 ---- */
const GO='#e6bc62',WH='#f6f1ee',rbn=(x,y,s,c)=>{S(`M${x} ${y}L${x-4*s} ${y-2.600*s}Q${x-5*s} ${y} ${x-4*s} ${y+2.200*s}ZM${x} ${y}L${x+4*s} ${y-2.600*s}Q${x+5*s} ${y} ${x+4*s} ${y+2.200*s}Z`,c,{h:0,x:.6,y:.6});S(`M${x-.4} ${y}L${x-2.400*s} ${y+5*s}L${x-.6*s} ${y+4*s}ZM${x+.4} ${y}L${x+2.400*s} ${y+5*s}L${x+.6*s} ${y+4*s}Z`,c,{h:0,l:.5});R(x-.8,y-.9,1.600,1.800,t3(c,.3))};
const pleat=(y0,y1,w0,w1,c,n=6)=>{S(`M${-w0} ${y0}L${-w1} ${y1}L${w1} ${y1}L${w0} ${y0}Z`,c);for(let i=1;i<n;i++){const u=i/n*2-1;L(`M${u*w0} ${y0+1}L${u*w1} ${y1-.4}`,t3(c,-.34),.6);L(`M${u*w0+.7} ${y0+1}L${u*w1+.9} ${y1-.6}`,t3(c,.2),.5)}};
const frill=(y,w,c,n=7,h=2.400)=>{let d=`M${-w} ${y-1}`;for(let i=0;i<n;i++){const a=-w+2*w*(i+.5)/n,b=-w+2*w*(i+1)/n;d+=`Q${a} ${y+h*1.300} ${b} ${y}`}S(d+`L${w} ${y-1.500}Z`,c,{h:0,k:.16,x:.8,y:.7,l:.6})};
const LEGT={val:['bare','boot2'],ast:['sock','loaf'],elfin:['tight','boot'],astral:['sock','boot'],hood:['bare','snk'],blaz:['sock','loaf'],knit:['tight','boot'],wa:['pants','boot'],zev:['tight','snk'],iya:['bare','loaf'],gori:['pants','boot'],gra:['pants','boot2']};
function legs(b,lk,a1,a2,cr,sk){const [ty,sh]=LEGT[b]||LEGT.gori,pc=lk.leg||'#3a3a4c',sc=lk.shoe||'#4a342c',lc=ty==='bare'||ty==='sock'?mix(sk,'#ffffff',.25):ty==='tight'?mix(pc,'#1c1824',.55):pc;
 const one=(x,a,dk)=>T(0,()=>{X.translate(x,-14);if(cr){X.translate(0,8);X.scale(1,.45)}X.rotate(a);const c=dk?t3(lc,-.14):lc,s=dk?t3(sc,-.14):sc;S('M-2.900 -2H2.900L2.500 11.500H-2.300Z',c,{lc:ty==='bare'?t3(sk,-.55):undefined});
  if(ty==='sock'){S('M-2.900 4.200H2.900L2.600 12H-2.400Z',dk?t3('#2c2838',-.1):'#34303f',{h:.14});R(-2.800,4.200,5.600,.8,WH)}if(ty==='pants')L('M-.4 3l1.800 1M-1.400 7l2 .6',t3(c,.3),.5);
  if(sh==='boot'||sh==='boot2'){const y=sh==='boot2'?1.500:6;S(`M-3.100 ${y}H3.100L3.200 10.500Q6 10.800 6.200 13H-3Z`,s);R(-3,y,6,1,t3(s,.3));L(`M.6 ${y+2}V11`,t3(s,-.4),.5)}else if(sh==='snk'){S('M-2.900 9Q1.500 8 3.200 10Q6.400 10.600 6.400 13H-3Z',s);L('M1 9.800l1.600 1',WH,.7)}else{S('M-2.900 9.800Q0 11.500 2.600 9.800Q6 10.400 6.200 13H-3Z',s);R(-.5,10.600,2.200,.8,t3(s,.4))}
  R(-3.100,13,sh==='snk'?9.400:9.100,1,sh==='snk'?WH:t3(s,-.5))});
 one(3,a2,1);one(-3,a1,0)}
function wear(b,lk,sw){const m=lk.col||'#5a6a90',a=lk.cape||'#9e2336',dk=t3(m,-.4),body='M-6 -31.500Q-7.500 -23 -6.200 -14H6.200Q7.500 -23 6 -31.500Q0 -29.500 -6 -31.500Z';
 if(b==='gori'){S(body,WH,{k:.16});S('M-3.500 -32.500Q0 -30.500 3.500 -32.500V-29.500Q0 -28 -3.500 -29.500Z',WH,{h:0});R(-6,-16.500,12,1.600,'#4a342c');R(-.8,-16.700,1.800,2,GO);const c=m;S(`M-6.500 -31.500Q-10 -20 ${-11-sw*.5} -5L-4 -4Q-2.500 -16 -3.200 -31Z`,c);S(`M6.500 -31.500Q9.500 -20 ${10-sw*.3} -5L4 -4Q2.500 -16 3.200 -31Z`,t3(c,-.08));S('M-6.800 -32.500L-2 -31L-3 -23L-5.500 -26L-4.600 -27.500L-7.500 -28.500Z',t3(c,.1),{h:0});S('M6.800 -32.500L2 -31L3 -23L5.500 -26L4.600 -27.500L7.500 -28.500Z',c,{h:0});R(-8.500,-13,3.200,.8,dk);R(5.500,-13,3.200,.8,dk);R(-4.300,-20,.9,.9,GO);R(-4.500,-16,.9,.9,GO)}
 else if(b==='astral'){pleat(-17.500,-8.500,6,9.500,t3(m,-.24));L('M-9 -9.600L9 -9.600',GO,.7);S(body.replace(/-14/g,'-17.5'),m);S('M-6.200 -32.500Q0 -30 6.200 -32.500V-28.800Q0 -27 -6.200 -28.800Z',t3(m,-.3),{h:0});L('M-6 -29Q0 -27.200 6 -29M0 -27.500V-18',GO,.7);for(const y of [-25.500,-22.500,-19.500]){R(-2.900,y,1,1,GO);R(2.100,y,1,1,GO);L(`M-1.800 ${y+.5}H1.800`,GO,.5)}S('M-7 -19H7V-16.500H-7Z','#3c2a30',{h:0});R(-1.200,-19.200,2.600,2.800,GO);S('M-7.500 -31.500L-9.500 -29L-4.500 -28.500Z',GO,{h:0});rbn(0,-30,.62,a)}
 else if(b==='gra'){const s=mix(m,'#eef2fa',.72);S(`M-6 -17L${-10-sw*.6} -4.500L-5.500 -5.500L-3 -16Z`,a);S('M6 -17L9.500 -4.500L5.500 -5.500L3 -16Z',t3(a,-.1));S('M-2.800 -17H2.800L3.600 -5L0 -3L-3.600 -5Z',WH,{k:.18});L('M-2.600 -6.500L0 -4.800L2.600 -6.500',GO,.7);S('M-6.200 -17Q-9 -14 -7.500 -9.500L-3.500 -12L-3 -17Z',s);S('M6.200 -17Q9 -14 7.500 -9.500L3.500 -12L3 -17Z',t3(s,-.06));S(body.replace(/-14/g,'-17'),dk);S('M-6.800 -31Q-7.500 -25 -4 -22L0 -20.500L4 -22Q7.500 -25 6.800 -31Q0 -28 -6.800 -31Z',s);L('M0 -29V-21M-5.500 -26Q0 -22.500 5.500 -26',t3(s,-.4),.6);S('M-1.300 -28.500L0 -30.200L1.300 -28.500L0 -26Z',mix(a,'#ffffff',.2),{h:0});R(-6.300,-17.800,12.600,1.600,GO)}
 else if(b==='val'){S(`M-5.500 -18Q-9 -13 ${-13-sw} -4L-8 -6L-4 -3.500L-1 -8L3 -11L8 -10L5.500 -18Z`,m);S('M-5 -18Q-7 -14 -9 -8L-3 -9.500L1 -13L6.500 -12L5.500 -18Z',t3(m,.22),{h:.2});S('M-5.500 -27.500Q-6 -22 -5 -16.500H5Q6 -22 5.500 -27.500Q0 -25 -5.500 -27.500Z',m);L('M-2 -26L-1.500 -17M2 -26L1.500 -17',t3(m,-.4),.6);F('M-5.200 -31.500Q0 -30 5.200 -31.500V-27.500Q0 -25 -5.200 -27.500Z',mix(lk.skin||'#ffe4d0','#ffffff',.3));frill(-27.500,6.600,WH,6,2);S('M-2.200 -32.500H2.200V-30.600H-2.200Z','#2c2430',{h:0});R(-.6,-31,1.200,1.600,GO);rbn(-4,-17,.9,a)}
 else if(b==='elfin'){S(`M-5.500 -20Q-9 -13 ${-9.500-sw*.4} -7H9.500Q9 -13 5.500 -20Z`,m);frill(-7,9.300,WH,8);L('M-8.800 -9.200Q0 -7.600 8.800 -9.200',GO,.7);S('M-5.500 -24H5.500V-17H-5.500Z',dk,{h:.1});L('M-2.500 -23L2.500 -18.500M2.500 -23L-2.500 -18.500',WH,.6);S('M-4.500 -32.500Q-11 -27 -10.500 -20.500Q-5 -19 0 -20Q5 -19 10 -20.500Q10.500 -27 4.500 -32.500Z',m);L('M-10 -21.800Q-5 -20.300 0 -21.200Q5 -20.300 9.700 -21.800',GO,.8);S('M-4.800 -33Q0 -30.500 4.800 -33L5.500 -30Q0 -27.800 -5.500 -30Z',WH,{h:0,k:.14});rbn(0,-28.500,1,a);R(-.7,-29.200,1.400,1.400,'#8ae0ff')}
 else if(b==='iya'){const w=mix(m,'#fffaf6',.86);S(`M-5.500 -20Q-9 -10 ${-10.500-sw*.5} -2.500H10Q8.500 -10 5.500 -20Z`,w,{k:.2});frill(-2.500,10,WH,9,1.800);L('M-3 -17Q-5 -9 -6 -4M3 -17Q4.500 -9 5 -4',t3(w,-.2),.6);S(body.replace(/-14/g,'-18'),w,{k:.18});S('M-6.500 -31.500Q-9 -24 -7.500 -6L-4.200 -5.500Q-5 -20 -2.500 -30Z',a);S('M6.500 -31.500Q9 -24 7.500 -6L4.200 -5.500Q5 -20 2.500 -30Z',t3(a,-.08));for(const x of [-7,4.800]){R(x,-10.500,2.200,.8,GO);R(x+.7,-12,.8,4,GO)}R(-5.600,-19,11.200,1.400,GO);S('M-5 -33Q0 -30 5 -33L4 -29.500Q0 -27.500 -4 -29.500Z',WH,{h:0});R(-.5,-28,1,4.500,GO);R(-1.600,-26.800,3.200,1,GO)}
 else if(b==='ast'){S('M-5.500 -20Q-14 -13 -12.500 -6.500H12.500Q13.500 -13 5.500 -20Z',WH,{k:.2});frill(-6.500,12.300,WH,9,2.200);S('M-5.500 -20Q-13 -14 -11.800 -9H11.800Q12.500 -14 5.500 -20Z',m);frill(-10.500,11.500,t3(m,.14),8,2.400);L('M-8 -15Q0 -12.500 8 -15',WH,.8);for(const x of [-7,0,7])rbn(x,-13,.45,a);S(body.replace(/-14/g,'-19'),m);S('M-2.500 -30H2.500L2 -19H-2Z',WH,{h:0,k:.14,l:.5});for(const y of [-27,-24.500,-22])R(-.5,y,1,1,dk);frill(-29.500,5.800,WH,6,2);rbn(0,-30,.95,a);S('M-6 -20H6V-18H-6Z',a,{h:0})}
 else if(b==='hood'){S('M-6.500 -31Q-9.500 -22 -8.500 -10Q0 -8 8.500 -10Q9.500 -22 6.500 -31Z',m);S('M-8.500 -11.500Q0 -9.500 8.500 -11.500V-9Q0 -7 -8.500 -9Z',t3(m,-.16),{h:0});S('M-5 -18.500H5L6.500 -12.500H-6.500Z',t3(m,-.07),{h:0,l:.6});S('M-7.500 -33.500Q0 -28 7.500 -33.500L8 -28.500Q0 -24 -8 -28.500Z',t3(m,.08));L('M-2.200 -27.500V-22M2.200 -27.500V-22.500',WH,.8);R(-2.700,-22,1,1.500,a);R(1.700,-22.500,1,1.500,a);R(-6,-23.500,3,.9,a);R(4,-20.500,2.600,1.800,a)}
 else if(b==='blaz'){pleat(-17,-8,6,9,mix(a,'#2c2838',.45),7);L('M-7.800 -11.500H7.800M-8.600 -9.500H8.600',t3(a,.35),.5);S(body.replace(/-14/g,'-15'),m);S('M-2.800 -32L0 -20L2.800 -32Z',WH,{h:0,k:.1,l:.5});S('M-1 -30H1L1.600 -22L0 -20.500L-1.600 -22Z',a,{h:0,l:.5});S('M-5.500 -32L-2.600 -32L0 -20L-3.500 -24.500L-5 -25L-4.500 -27Z',t3(m,.12),{h:0});S('M5.500 -32L2.600 -32L0 -20L3.500 -24.500L5 -25L4.500 -27Z',m,{h:0});R(-.5,-18.500,1,1,GO);R(3.400,-23.500,1.800,2,GO);L('M-6 -15.500H6',GO,.5)}
 else if(b==='knit'){S('M-6 -31Q-9 -22 -8 -8.500Q0 -6.500 8 -8.500Q9 -22 6 -31Z',m);for(const x of [-5.500,-2.800,0,2.800,5.500])L(`M${x*.85} -28L${x*1.150} -10.500`,t3(m,-.18),.6);for(let y=-26;y<-11;y+=3)L(`M-1.200 ${y}L0 ${y+1.500}L1.200 ${y}`,t3(m,.35),.6);S('M-8.300 -10.500Q0 -8.500 8.300 -10.500V-7.500Q0 -5.500 -8.300 -7.500Z',t3(m,-.12),{h:0});S('M-5 -33.500Q0 -31 5 -33.500L5.500 -28.500Q0 -26.500 -5.500 -28.500Z',t3(m,.12));L('M-6.500 -29L5 -14',a,1);S('M4 -15.500H8.500V-10.500H4Z',a)}
 else if(b==='wa'){pleat(-17,-4.500,6,9.500,t3(mix(m,'#20182c',.45),0),6);S(body.replace(/-14/g,'-17'),m);S('M-5.500 -32L1.500 -19L-1 -18L-6.500 -28Z',WH,{h:0,l:.5});S('M5.500 -32L-2.500 -19L.5 -18L6.500 -28Z',t3(m,.1),{h:0});L('M4.500 -31.500L-2 -20.500',a,.9);S('M-7 -20.500H7V-15.500H-7Z',a);L('M-7 -18H7',GO,.8);rbn(-6.500,-17,.8,t3(a,.15));R(-1,-19,2,2,GO)}
 else{S('M-5.500 -18Q-7 -14 -6.500 -9.500H-.5L0 -13L.5 -9.500H6.500Q7 -14 5.500 -18Z',t3(mix(m,'#1c1a28',.6),0));S(body.replace(/-14/g,'-18'),'#2a2636',{h:.14});S('M-6.500 -31.500Q-10 -24 -8.500 -18L-2.800 -19.500L-2.200 -30Z',m);S('M6.500 -31.500Q10 -24 8.500 -18L2.800 -19.500L2.200 -30Z',t3(m,-.08));L('M-3.300 -29.500L-3.800 -20M3.300 -29.500L3.800 -20',mix(a,'#ffffff',.25),.8);S('M-7 -34Q0 -28.500 7 -34L7.500 -28.500Q0 -25 -7.500 -28.500Z',t3(m,-.14));L('M-5.500 -24L5.500 -21M-5 -16.500L-6 -11',a,1);R(-1,-23.700,2,2,'#c8ccd8');S('M-6.500 -18.500H6.500V-16.300H-6.500Z','#1e1a26',{h:0});S('M3 -16.500H7V-11.500H3Z',t3(m,.05));R(4,-15,2,.8,a);L('M-6 -17Q-9 -13 -5.500 -11',a,.7)}}
function cape(b,lk,sw){const a=lk.cape;if(b==='zev'){const c=a||'#9e2336';for(const [y,k] of [[-30,0],[-27,.14]])S(`M-5 ${y}Q-14 ${y-3+sw} ${-24-sw*1.500} ${y+6-sw}L${-21-sw} ${y+8-sw}Q-13 ${y+3} -4 ${y+3}Z`,t3(c,-k));return}
 if(b==='ast'){rbn(-8,-18,1.700,a||'#9e2336');return}
 if(!a||/iya|hood|blaz|knit|wa|elfin/.test(b))return;S(`M-6 -31Q-13 -20 ${-16-sw*1.300} -4L${-12-sw} -6.500L${-8-sw*.8} -2.800L-3 -6L3 -3.500L8 -7Q9 -22 6 -31Z`,t3(a,-.08),{x:3})}
function arm(b,lk,sk,far){const m0=lk.col||'#5a6a90',m=far?t3(m0,-.12):m0,g=lk.glove||mix(sk,'#ffffff',.3),glc=lk.glove?undefined:t3(sk,-.58);
 const hand=(y=0)=>{S(`M-2.700 ${9.500+y}Q-2.900 ${7+y} 0 ${7+y}Q3 ${7+y} 3 ${10+y}Q2.900 ${12.800+y} 0 ${12.800+y}Q-2.700 ${12.600+y} -2.700 ${9.500+y}Z`,g,{hx:1.200,hy:.8,lc:glc})};
 if(b==='val'){S('M-2.200 -2Q0 -4 2.300 -2L2.400 8H-2.200Z',mix(sk,'#ffffff',.3),{h:0,k:.12,lc:t3(sk,-.58)});S('M-2.700 3.500H2.800L2.600 9H-2.500Z','#34303f',{h:.14});R(-2.600,3.300,5.300,.8,WH);hand();return}
 if(b==='elfin'||b==='iya'||b==='wa'){const c=b==='iya'?mix(m,'#fffaf6',.84):m;hand(.4);S('M-2.600 -1.500Q0 -4 2.800 -1.500L6 8.500Q1 11 -5 8.500Z',c);L('M-4.600 7.400Q1 9.700 5.600 7.400',b==='wa'?WH:GO,.8);return}
 if(b==='hood'||b==='knit'||b==='gori'){hand(.3);S('M-3.200 -1.500Q0 -4.500 3.400 -1.500L4 8.500H-3.600Z',m);S('M-3.300 6.800H3.700V9.300H-3.300Z',t3(m,-.16),{h:0});return}
 S('M-2.600 -1.500Q0 -4.200 2.800 -1.500L2.900 8H-2.500Z',b==='gra'?t3(m,-.4):b==='zev'?m:m);if(b==='astral')S('M-2.900 5.600H3.200V8H-2.900Z',GO,{h:0});if(b==='blaz'){R(-2.500,7,5.300,1.200,WH)}if(b==='zev')L('M-2.600 2.500H2.800',lk.cape||'#9e2336',1);if(b==='ast'){S('M-4 -1Q0 -6 4.300 -1L3.600 3.500Q0 5.500 -3.600 3.500Z',m);X.save();X.translate(0,8.300);frill(0,3,WH,3,1.600);X.restore()}
 hand();if(b==='gra'){const s=mix(m,'#eef2fa',.72);S('M-4.500 -.5Q-4 -5.500 .8 -5.300Q5 -4.500 4.500 .8Q0 2.500 -4.500 -.5Z',s);S('M-2.700 4H3V8H-2.700Z',s,{h:0})}}
/* 1枚を組み立てる */
function build(lk,ps,f,bl){
 if(!big){big=mk(W*SS,H*SS);mid=mk(DW,DH)}
 X=big.getContext('2d');X.setTransform(1,0,0,1,0,0);X.clearRect(0,0,big.width,big.height);X.setTransform(SS,0,0,SS,OX*SS,OY*SS);const gnd=ps[0]==='c'&&!0||ps==='sit';X.save();if(gnd){X.beginPath();X.rect(-OX,-OY,W,OY+.3);X.clip()}
 const b=(lk.cs|0)&&BD[lk.cs]||lk.bdn||BODY[lk.bd]||BODY[lk.ol]||'gori',hs=lk.hs|0,sk=lk.skin||'#ffe4d0',c=lk.hair||'#6a4a34';
 const wk=ps==='walk',ph=f/6*6.283,s=wk?Math.sin(ph):0,atk=ps==='attack'||ps==='crouchatk',cr=ps==='crouch'||ps==='crouchatk',jump=ps==='jump',sit=ps==='sit',cl=ps==='climb',hit=ps==='hit';
 const br=ps==='stand'||sit?[0,0,.75,.75][f&3]:0,bob=wk?(f%3?-.75:0):0,sw=wk?2.500+Math.abs(s)*2:jump?4:[0,.7,1.300,.7][f&3],dy=cr?8.25:sit?5.25:0;
 if(sit){S('M-16 -34H-11V0H-16Z','#a8703a');S('M-15 -13H12V-8H-15Z','#c88a4a');S('M8 -9H12V0H8Z','#8a5a2e')}
 const hx=atk?[-1.5,0,1.5,.75][f]:hit?-1.5:0,hy=dy+bob+br,tx=atk?(lk.wpn==='bow'?[0,-.75,-1.5,-.75]:[-1.5,-.75,1.5,.75])[f]:hit?-1.5:0;
 if(!cl)T(0,()=>{X.translate(hx,hy);BK[hs](c,sw)});
 if(!cl)T(0,()=>{X.translate(tx,dy+bob);cape(b,lk,sw)});
 const ribbon=()=>{const r=lk.cape||'#c84a68';if(hs===4){rbn(-15,-58,1.05,r);rbn(14.5,-58,.95,r)}else if(hs===5)rbn(-10,-64,1.05,r);else if(hs===9)rbn(-15,-59,1.35,r)};
 const thr=/spear|fist|dagger/.test(lk.wpn),bow=lk.wpn==='bow';
 let a1=.32,a2=-.3,wr=0;if(atk)a1=bow?[-1.250,-.75,.55,.5][f]:thr?[.2,.5,.7,.6][f]:[-.5,.1,.6,.55][f];/* 手前の腕・奥の腕。0が真下、-で前へ */
 if(wk){a1=.1+s*.5;a2=-.1-s*.5}if(jump){a1=.9;a2=-1.400}
 let hand=0;if(!cl){hand=-.34;if(wk)hand=-.34-s*.3;if(jump)hand=-1.300;if(hit)hand=-.2;if(atk)hand=bow?[-1.150,-1.420,-1.500,-1.350][f]:thr?[-.6,-1.200,-1.570,-1.500][f]:[-2.550,-2.150,-1.250,-.62][f]}
 wr=atk?(bow?-.08:thr?.03:[-1.950,-1.300,.05,.55][f]):/staff|spear|hammer|rod/.test(lk.wpn)?-1.050:bow?-.35:-.55;if(wk)wr+=s*.06;
 const px=atk&&thr?[-2,2,5,3][f]:atk&&bow?[4,6,4.5,5.25][f]:0,hx0=5+Math.sin(-hand)*11+px,hy0=-28+Math.cos(hand)*11;
 // 奥の腕

 if(!sit)legs(b,lk,wk?-s*.55:jump?.55:atk?.22:.02,wk?s*.55:jump?-.5:atk?-.3:-.04,cr,sk);
 T(0,()=>{X.translate(tx,dy+bob);if(cr){X.translate(0,-0);X.beginPath();X.rect(-40,-70,80,62);X.clip()}if(cl){const c=lk.col||'#5a6a90',lo=/gori|elfin|iya|hood|knit|wa/.test(b),w=b==='iya'?mix(c,'#fffaf6',.86):c;S(lo?'M-6.5 -31Q-9.5 -20 -9.5 -6Q0 -3.5 9.5 -6Q9.5 -20 6.5 -31Z':'M-6.2 -31Q-7.8 -23 -6.4 -17L-8.8 -9.5Q0 -7.5 8.8 -9.5L6.4 -17Q7.8 -23 6.2 -31Z',w);L('M0 -30V-19',t3(w,-.3),.7);S('M-6.8 -19H6.8V-16.5H-6.8Z',lk.cape||'#4a342c',{h:0});if(lk.cape&&!/iya|hood|blaz|knit|wa|elfin/.test(b))S('M-6 -31Q-12 -18 -12.5 -5L-7 -7L-2.5 -4L2.5 -6.5L7.5 -4L12 -7Q11 -20 6 -31Z',t3(lk.cape,-.05),{x:2.5})}else wear(b,lk,sw)});if(sit)T(0,()=>{X.translate(3,-8);legs(b,lk,-1.15,-1.3,0,sk)});
 const wpn=()=>{if(cl||sit)return;T(0,()=>{X.translate(Math.round(hx0+tx),Math.round(hy0+dy+bob));X.rotate(wr);X.scale(lk.wpn==='bow'?.62:.7,lk.wpn==='bow'?.62:.7);const o=cx;cx=X;try{drawWpn(lk.wpn,atk,lk.wl)}finally{cx=o}})},near=()=>T(0,()=>{X.translate(5+tx+px,-28+dy+bob);X.rotate(hand);arm(b,lk,sk,0)}),rear=()=>T(0,()=>{X.translate(-6.500+tx,-29+dy+bob);X.rotate(a1);arm(b,lk,sk,0)});
 if(cl){}else{rear();if(!atk){wpn();near()}}
 T(0,()=>{X.translate(hx,hy);
  if(cl){cap(c,[...Array(13)].map((_,i)=>[-17+i*2.8,-31-Math.abs(i-6)*.7,0]),{px:0,part:0,flat:1});flow([-3,-68.5,-23,-68,-20,-44,-15,-30],[4,-68.5,23,-68,20,-44,15,-30],c,26,{j:3,sd:33,sh:0,nr:1});noN=1;if(/^(4|5|7)$/.test(hs))BK[hs](c,sw);else if(/^(2|8|9|10)$/.test(hs))T(0,()=>{X.beginPath();X.rect(-60,-44,120,60);X.clip();BK[hs](c,sw)});noN=0;ribbon()}
  else{head(sk,c,lk,{bl,atk,hit});FR[hs](c);if(lk.ear)S('M-12 -43L-22 -48.5Q-22 -40.5 -12.5 -37.5Z',mix(sk,'#ffffff',.3),{h:0,k:.14,lc:t3(sk,-.58)});
   ribbon()}
  if(lk.hat){const q=lk.hl|0,hj=lk.hj,im=ICO.himgT(q,hj);if(im&&im.complete&&im.naturalWidth){const g=hj==='mage'?[48,-5,.84,80]:hj==='archer'?[45,-7,.83,80]:hj==='thief'?[40,-5,.86,51.500]:hj==='warrior'?(q>5?[56,-10,.62,80]:[40,-4,.8,51.500]):q<1?[45,-6,.82,80]:q===3||q===5?[48,-5,.84,80]:q>5?[56,-10,.62,80]:[40,-4,.8,51.500];T(0,()=>{X.translate(0,-42+g[1]);X.scale(g[2]*1.040,g[2]*1.040);X.drawImage(im,0,0,im.naturalWidth,im.naturalHeight*g[3]/80,-38,-g[0]-10,76,g[3])})}}});
 if(cl)for(const g of [-1,1])T(0,()=>{X.translate(g*7,-28-((g>0)===!!f?3:-1));X.rotate(Math.PI+g*.42);arm(b,lk,sk,0)});
 if(atk){wpn();near()}
 X.restore();return pix(big)}
/* 縮めて、ふちは「となりの色を濃くした色」にする */
function pix(src){const m=mid.getContext('2d',{willReadFrequently:true}),w4=W*SS,S0=src.getContext('2d',{willReadFrequently:true}).getImageData(0,0,w4,H*SS).data,o=m.createImageData(DW,DH),t=o.data,N=DW*DH,al=new Uint8Array(N),QQ=Q*Q*255*.44;
 for(let y=0,i=0;y<DH;y++)for(let x=0;x<DW;x++,i++){let r=0,g=0,b=0,a=0;for(let v=0;v<Q;v++){let k=((y*Q+v)*w4+x*Q)*4;for(let u=0;u<Q;u++,k+=4){const q=S0[k+3];if(q){r+=S0[k]*q;g+=S0[k+1]*q;b+=S0[k+2]*q;a+=q}}}
  if(a>QQ){al[i]=1;r/=a;g/=a;b/=a;const L0=r*.3+g*.59+b*.11,q=Math.round(L0/9)*9-L0,k=i*4;t[k]=Math.max(0,Math.min(255,r+q));t[k+1]=Math.max(0,Math.min(255,g+q));t[k+2]=Math.max(0,Math.min(255,b+q));t[k+3]=255}}
 for(let i=DW;i<N-DW;i++)if(!al[i]){let n=0,r=0,g=0,b=0;for(const j of [i-1,i+1,i-DW,i+DW])if(al[j]){n++;r+=t[j*4];g+=t[j*4+1];b+=t[j*4+2]}if(n){const k=i*4;t[k]=r/n*.3+14;t[k+1]=g/n*.25+8;t[k+2]=b/n*.32+20;t[k+3]=255}}
 const c=mk(DW,DH);c.getContext('2d').putImageData(o,0,0);return c}
const cache=new Map(),loaded=lk=>{const a=ICO.wimgT(lk.wpn,lk.wl|0),b=lk.hat?ICO.himgT(lk.hl|0,lk.hj):1;return(!a||a.complete)&&(b===1||!b||b.complete)};
function draw(x,y,dir,pose,walkT,lk,alpha,key){
 const t=performance.now()/1000,nk=key&&key.slice(0,4)==='npc_'?NP[key.slice(4)]:null;if(nk)lk={...lk,bdn:nk};
 cx.save();{const z=cx.canvas===cv?S:1;cx.translate(Math.round(x*z)/z,Math.round(y*z)/z)}cx.globalAlpha=alpha*cx.globalAlpha;E(0,0,14,3.500,'rgba(30,20,40,.28)',null);cx.scale(dir,1);cx.imageSmoothingEnabled=false;
 let f=0;if(pose==='walk')f=Math.floor(walkT*11/6.283*6)%6;else if(pose==='attack'||pose==='crouchatk')f=lk.at!=null?Math.max(0,Math.min(3,Math.floor((1-lk.at/.24)*4))):Math.floor(t*14)%4;else if(pose==='stand'||pose==='sit')f=Math.floor(t*3.200)&3;else if(pose==='climb')f=Math.floor(y/16)&1;if(!(f>=0))f=0;
 const bl=pose!=='attack'&&(t*1.050+(lk.hs|0)*.4)%3.700<.12?1:0;
 const K=[lk.cs|0,lk.bdn||lk.bd||lk.ol,lk.hs,lk.fc,lk.hair,lk.skin,lk.col,lk.cape,lk.leg,lk.shoe,lk.glove,lk.wpn,lk.wl,lk.hat?lk.hl+(lk.hj||''):'-',lk.ear?1:0,lk.iris||'',pose,f,pose==='stand'||pose==='walk'?bl:0].join('|');
 let s=cache.get(K);if(s){cache.delete(K);cache.set(K,s)}else{s=build(lk,pose,f,bl);if(loaded(lk)){cache.set(K,s);if(cache.size>500)cache.delete(cache.keys().next().value)}}
 cx.drawImage(s,-OX,-OY,W,H);
 const n=Math.max(lk.wl|0,lk.hl|0);if(n>8&&pose!=='climb'){cx.fillStyle=n>10?'#ffe98a':'#d8b8ff';for(let i=0;i<4;i++){const u=(t*.5+i*.27)%1,a=Math.round(Math.cos(i*1.900+t*.3)*20),b=Math.round(-12-u*60);cx.globalAlpha=alpha*Math.sin(u*3.140);cx.fillRect(a-1,b,3,1);cx.fillRect(a,b-1,1,3)}}
 cx.restore();return true}
return{draw,cache,build}})();
function drawChibi(x,y,dir,pose,walkT,lk,alpha,imgKey){if(playing&&cx.canvas===cv&&(x<cam.x-110||x>cam.x+VW+110))return;DOT.draw(x,y,dir,pose,walkT,lk,alpha,imgKey)}
{const c=document.querySelector('#dlg canvas');c.width=300;c.height=200;const s=document.createElement('style');s.textContent='#dlg canvas{left:-4px!important;top:auto!important;bottom:calc(100% + 14px)!important;width:300px!important;height:200px!important;pointer-events:none;filter:drop-shadow(0 3px 4px #0008)}#dlg{padding-left:40px!important}@media(max-height:520px),(max-width:560px){#dlg canvas{width:180px!important;height:120px!important}}';document.body.append(s)}
