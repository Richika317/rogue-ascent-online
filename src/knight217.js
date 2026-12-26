/* ===== v217 魔装の姿：頭の小さい、背の高いよろい。骨組みで動かして、1ドット0.75でドット絵にする ===== */
const KN=(()=>{const KW=216,KH=168,KX=92,KY=140,KS=4,KQ=3,W1=KW*KS/KQ,H1=KH*KS/KQ;let hi,md;
/* [よろい, ふち, 光, 内がわ, マント] */
const CK=[['#7c8aa6','#d4dcea','#7ae8ff','#252b40','#39445e'],['#3c4258','#e07a42','#ff9a4a','#191b2a','#7a2c24'],['#b8323a','#ffc956','#ffb84a','#2a1420','#5e1424'],['#3468c8','#dcebff','#7af4ff','#141c3c','#1c3a86'],['#eef2fc','#f4be48','#fff0a0','#474f70','#c8a04a'],['#46307a','#ffb4f0','#ff8af6','#170f2c','#a0408e']];
const cache=new Map();
const PL=(d,c,o)=>S(d,c,{x:1.5,y:1,hx:1.6,hy:.8,l:.75,h:.42,k:.46,...o}),GL=(d,c,w=1)=>{L(d,t3(c,-.3),w+.9);L(d,mix(c,'#ffffff',.35),w)};
/* 足：a＝前へ出す角度、k＝ひざの曲げ */
function leg(x,y,a,k,C,f,far){const q=c=>far?t3(c,-.24):c;T(0,()=>{X.translate(x,y);X.rotate(-a);PL('M-3.600 -2Q-4.600 8 -2.900 22H2.500Q4.400 8 3.800 -2Z',q(C[3]));PL('M-1.200 0L4.600 1L4.400 14L1.600 19.500L-1.400 12Z',q(C[0]));if(f>1)PL('M2 2L6.400 4L4.200 10Z',q(C[1]));
  X.translate(0,22.500);X.rotate(k);PL('M-3 -2H2.900L2.500 22H-2.300Z',q(C[3]));PL('M-3.400 2Q-4.800 9 -2.800 17L-2.900 21H2.700L4.200 12L4 1L1 -1Z',q(C[0]));GL('M1.200 5L.9 15',far?t3(C[2],-.3):C[2],.8);PL('M-2.600 -3L2.200 -4.600L5.600 -.6L3.400 4.200L-1.400 3Z',q(C[1]));if(f>2)PL('M-3.400 6L-7.400 2.500L-4 12Z',q(C[1]));if(f>3)PL('M4 -2L8.400 -5.600L5 2.500Z',q(C[1]));
  X.translate(0,21);X.rotate(a-k+(k>.7?.55:0));PL('M-3.400 -1.500L2.400 -2L6 .6L9.400 3.700H-4Z',q(C[0]));PL('M5.200 .8L10.600 3.900H4.600Z',q(C[1]))})}
/* うで：a＝前へ上げる角度、e＝ひじ */
function arm2(x,y,a,e,C,f,far,sw){const q=c=>far?t3(c,-.24):c;T(0,()=>{X.translate(x,y);X.rotate(-a);PL('M-2.300 0H2.300L2 14H-1.900Z',q(C[3]));PL('M-2.800 5H2.900L2.200 12.500H-2.200Z',q(C[0]));X.translate(0,14.500);X.rotate(-e);PL('M-2 -1.500H2.100L1.900 13H-1.700Z',q(C[3]));PL('M-3 1L2.800 0L3.300 11.500H-2.800Z',q(C[0]));PL('M-3 1L-6.600 -3.400L-3 7Z',q(C[1]));GL('M.3 3V9',far?t3(C[2],-.3):C[2],.8);if(sw!==undefined)T(0,()=>{X.translate(.4,14);X.rotate(sw);blade2(C,f)});PL('M-2.100 11.500H2.300L2.700 15.800L.2 17.200L-2.200 15.500Z',q(C[1]))})}
/* 剣：持ち手が原点、刃は下（+y）へのびる */
function blade2(C,f){const n=[50,54,58,62,64,70][f],w=[2.300,2.700,3.300,2.700,3,3.400][f],c=C[2];G('M-1 -9H1V3H-1Z',C[3],{h:0});G('M-1.700 -11L0 -13L1.700 -11L0 -8.500Z',C[1]);
 if(f===2)G(`M-${w} 5L-${w+2} 13L-${w} 17L-${w+1.500} 27L-${w-.4} 31V${n-10}L0 ${n}L${w} ${n-14}V5Z`,mix(c,'#ffffff',.55));else if(f===1)G(`M-${w} 5V${n-12}L${w} ${n}V5Z`,'#c8ccdc');else G(`M-${w} 5L-${w*.8} ${n-12}L0 ${n}L${w*.8} ${n-12}L${w} 5Z`,f===5?mix(c,'#ffffff',.6):'#eaf0fb');
 L(`M0 7V${n-7}`,c,1.500);L(`M0 7V${n-9}`,'#ffffff',.6);L(`M${w} 7L${w*.7} ${n-12}`,mix(c,'#ffffff',.3),.9);
 G('M-7 1.500L-3 3.600H3L7 1.500L5.500 6.500L0 8L-5.500 6.500Z',C[1]);if(f>2)for(const s of[-1,1])G(`M${s*4} 6L${s*8.500} 11L${s*3} 10Z`,C[1]);GEM(0,5,1.500,c)}
/* 頭：小さく、とがったかぶと。前（右）を向く */
function helm(C,f){const[m,k,g]=C;if(f===5||f===4)ring(-24,8.500,2.300,g,.9);
 if(f===0)PL('M-3 -9L-15 -15L-5 -4Z',k);if(f===1){PL('M-2 -10Q-8 -15 -6 -23Q1 -17 2 -9Z',k);PL('M-4 -6L-13 -9L-5 -2Z',m)}if(f===2){PL('M-2 -10Q-14 -12 -17 -24Q-5 -20 1 -11Z',k);PL('M2.500 -11Q4 -17 9.500 -20Q9 -13 5 -8Z',k)}if(f===3){PL('M-2 -9L-9 -14L-7.500 -15.500L-17 -23L-4 -17L-5 -15.500L2 -10Z',k);PL('M-4 -5L-14 -8L-5 -1Z',k)}if(f===4){PL('M-1 -9Q-9 -14 -19 -12Q-13 -8 -16 -5Q-10 -5 -5 -2Z',k);PL('M1 -11L3 -20L5.500 -9.500Z',k)}if(f===5){PL('M-2 -10Q-13 -12 -13 -26Q-3 -21 1 -11Z',k);PL('M2.500 -11Q10 -15 9 -25Q15 -15 6 -7Z',k)}
 PL('M-6 -3Q-7 -12 .5 -12.500Q6.500 -12 7.300 -6.500L8.800 -2.600L5.200 1.800L-1.500 2L-5 0Z',m,{x:1.8});PL('M.4 -12.700L3 -12.300L5.600 -7.500L8.400 -6L2.500 -6.600L-1 -9Z',k);G('M-.5 -5.600L8 -5L8.300 -2.900L.8 -3Z','#0d0f1c',{h:0,l:.4});GL('M1.500 -4.400L7.600 -3.900',g,1.500);PL('M2.500 -1.800L8 -1.700L5.300 2L1.500 1.800Z',k,{h:.1});L('M-4.500 -1L.5 -.8',t3(m,-.5),.7)}
/* 背中：マントと、段階で増える翼 */
function back(C,f,w,v){const[m,k,g,d,cp]=C;const wg=(s,o)=>{const p=(x,y)=>`${(-x*s).toFixed(1)} ${(y*s+o).toFixed(1)}`;PL(`M${p(0,0)}L${p(22,-24-w*3)}L${p(18,-11)}L${p(32,-12-w*2)}L${p(24,-2)}L${p(33,4+w)}L${p(20,6)}L${p(24,15+w)}L${p(2,10)}Z`,f===4?'#ffffff':mix(g,d,.25),{k:.22});for(const[x,y]of[[21,-22-w*3],[30,-11-w*2],[31,4+w]])L(`M${p(3,2)}L${p(x,y)}`,mix(g,'#ffffff',.45),.9)};
 if(f>2){T(0,()=>{X.translate(-4,-68);if(f>3){X.rotate(-.1);wg(1.180,-3)}else wg(.95,0)})}
 const q=v*10,r=w*3.500;PL(`M2 -79Q-10 -80 ${-14-q*.5} ${-62+r}Q${-20-q} ${-42+r} ${-17-q*1.700} ${-20+r*1.500}L${-13-q*1.500} ${-25+r}L${-12.500-q*1.500} ${-11+r}L${-8-q} ${-21+r}L${-5-q*.8} ${-12-r*.5}L${-2-q*.4} ${-24}Q-1 -52 4 -74Z`,cp,{x:2.2,k:.4});L(`M-5 -72Q${-12-q*.6} -48 ${-10-q*1.300} ${-24+r}`,t3(cp,-.4),.8);
 PL(`M3 -80Q-8 -84 ${-18-q} ${-84-r}L${-14-q*.8} ${-80-r*.5}L${-25-q*1.400} ${-77-r}Q-9 -73 3 -76Z`,mix(cp,k,.2))}
/* 体 */
function torso(C,f){const[m,k,g,d]=C;PL('M-4.800 -54L-3.600 -64H4.200L4.800 -54L3 -47H-3Z',d);L('M-3.800 -60H4M-4 -56.500H4.200',t3(d,.25),.7);
 PL('M-6.800 -78Q-9 -70 -5 -63.500L.5 -60.500L5.500 -64Q9 -70 7.600 -78L3 -80.500L-2.500 -80.500Z',m,{x:1.8});PL('M-1.500 -79.500L1.800 -70L.8 -61.500L5.200 -65Q8.400 -70 7.400 -77.500L3.600 -80Z',mix(m,'#ffffff',.12));L('M-5.600 -73L.5 -69.500L7 -73',t3(m,-.5),.7);PL('M1.800 -73.500L4.300 -70.500L1.800 -66.800L-.7 -70.500Z',g,{h:.6,k:.15});R(1.200,-71.500,1.200,1.200,'#ffffff');
 PL('M-3 -80.500Q.5 -78 4 -80.500L3 -84.500H-1.500Z',d);PL('M-5.600 -54.500L5.600 -54.500L6.600 -48.500L3 -50.500L.6 -43L-1.800 -50.500L-6 -48Z',k);GEM(.4,-52.300,1.200,g);PL('M-6 -53L-1.500 -51.500L-3.500 -39L-9.500 -41.500Z',m);if(f>1)PL('M-7 -46L-12.500 -44L-8.500 -40Z',k)}
const paul=(x,y,C,f,far)=>{const q=c=>far?t3(c,-.24):c;T(0,()=>{X.translate(x,y);if(f>0)PL(f===1?'M-3 -4L-8 -13L3 -6Z':f===2?'M-4 -3Q-12 -8 -11 -17Q-3 -12 2 -6Z':f===3?'M-4 -2L-14 -11L-1 -7L-5 -17L3 -6Z':f===4?'M-4 -2Q-15 -6 -14 -16Q-6 -12 2 -7Z':'M-4 -2L-13 -8L-6 -8.500L-9 -19L0 -10L3 -17L4 -5Z',q(C[1]));PL('M-6 1Q-6.500 -6.500 .5 -7Q6.500 -6 6 1.500L3 6L-3.500 6.500Z',q(C[0]),{x:1.8});PL('M-6 1Q0 4 6 1.500L5.400 3.700Q0 6.500 -5.600 3.700Z',q(C[1]));if(!far)GL('M-2.500 -3.500Q.5 -5 3.500 -3',C[2],.8)})};
/* 姿勢：[腰x,腰y,前かたむき, 奥足a,k, 前足a,k, 奥うでa,e, 前うでa,e, 剣の向き, マントの流れ, 頭] */
const lerp=(a,b,u)=>a.map((v,i)=>v+(b[i]-v)*u),ST=[0,1.500,.08,-.34,.18,.36,.3,-.45,.55,.16,.5,-.18,.22,-.04],
 AT=[[ -2,1,-.12,-.42,.3,.5,.35,.7,.7,2.75,.7,.55,.15,0],[4,2,.2,-.62,.3,.72,.5,-.6,.6,1.9,.35,.5,.75,-.05],[8,4,.34,-.82,.28,.95,.78,-.9,.5,1.32,.08,.1,1.1,-.2],[7,4,.3,-.8,.3,.9,.72,-.8,.6,.55,.2,-.25,.9,-.15]];
function pose(ps,f){if(ps==='attack'||ps==='crouchatk'){const p=[...AT[f]];if(ps[0]==='c'){p[1]+=12;p[4]+=.6;p[6]+=.6;p[5]+=.35;p[3]+=.1}return p}
 if(ps==='walk'){const a=f/8*6.2832,s=Math.sin(a),c=Math.cos(a),q=u=>[Math.sin(u)*.78+.08,.22+Math.max(0,-Math.cos(u-.5))*1.25];const[A,K]=q(a),[B,J]=q(a+3.1416);return[2,1.5-Math.abs(c)*2.4+1.2,.24,B,J,A,K,s*.7-.1,.9,-s*.55+.15,.75,-1.5+s*.12,.95+Math.sin(a*2)*.12,-.12]}
 if(ps==='jump')return f?[0,-3,.02,.15,.45,.5,.75,-.7,.5,.9,.5,-.8,-.35,.05]:[1,-3,.14,-.4,.9,1,1.25,-.9,.5,.5,.8,-1.4,.7,-.1];
 if(ps==='climb'){const s=f?1:-1;return[2,0,.05,.35+s*.3,.9,.35-s*.3,.9,2.5+s*.25,.25,2.5-s*.25,.25,undefined,.05,.1]}
 if(ps==='sit')return[-4,36,-.06,1.5,.5,1.35,.12,-.3,.3,.45,.5,-1.9,.1,0];if(ps==='crouch')return[0,16,.22,-.15,1.5,1.1,1.45,-.2,.7,.4,.7,-1.5,.3,0];
 if(ps==='hit')return[-5,1,-.28,.35,.3,.1,.3,.9,.4,-.5,.5,-.7,-.3,.25];
 const b=Math.sin(f/6*6.2832);return ST.map((v,i)=>v+[0,b*.7,0,0,0,0,0,b*.04,0,b*.04,0,0,b*.12,0][i])}
function build(fm,ps,f){if(!hi){hi=mk(KW*KS,KH*KS);md=mk(W1,H1)}const o=X,C=CK[fm],p=pose(ps,f),w=ps==='walk'?Math.sin(f/8*6.2832*2):ps==='stand'?Math.sin(f/6*6.2832):ps==='jump'?(f?-1:1):0;
 X=hi.getContext('2d');X.setTransform(1,0,0,1,0,0);X.clearRect(0,0,hi.width,hi.height);X.setTransform(KS,0,0,KS,KX*KS,KY*KS);X.lineJoin='round';
 const hy=-48+p[1],sh=(x,y)=>{const c=Math.cos(p[2]),s=Math.sin(p[2]),Y=y+48;return[p[0]+x*c-Y*s,hy+x*s+Y*c]},up=fn=>T(0,()=>{X.translate(p[0],hy);X.rotate(p[2]);X.translate(0,48);fn()});
 up(()=>back(C,fm,w,p[12]));{const[x,y]=sh(-3,-76);arm2(x,y,p[7],p[8],C,fm,1);paul(x,y-1,C,fm,1)}
 leg(p[0]-1.500,hy,p[3],p[4],C,fm,1);leg(p[0]+1.500,hy,p[5],p[6],C,fm,0);up(()=>{torso(C,fm);T(0,()=>{X.translate(1,-84.500);X.rotate(p[13]-p[2]*.7);helm(C,fm)})});{const[x,y]=sh(4,-76);arm2(x,y,p[9],p[10],C,fm,0,p[11]);paul(x,y-1,C,fm,0)}
 const S0=X.getImageData(0,0,hi.width,hi.height).data;X=o;const m=md.getContext('2d'),im=m.createImageData(W1,H1),t=im.data,N=W1*H1,al=new Uint8Array(N),w4=hi.width;
 for(let y=0,i=0;y<H1;y++)for(let x=0;x<W1;x++,i++){let r=0,g=0,b=0,a=0;for(let v=0;v<KQ;v++){let k=((y*KQ+v)*w4+x*KQ)*4;for(let u=0;u<KQ;u++,k+=4){const q=S0[k+3];if(q){r+=S0[k]*q;g+=S0[k+1]*q;b+=S0[k+2]*q;a+=q}}}if(a>KQ*KQ*255*.42){al[i]=1;r/=a;g/=a;b/=a;const l0=r*.3+g*.59+b*.11,q=Math.round(l0/10)*10-l0,k=i*4;t[k]=Math.max(0,Math.min(255,r+q));t[k+1]=Math.max(0,Math.min(255,g+q));t[k+2]=Math.max(0,Math.min(255,b+q));t[k+3]=255}}
 for(let i=W1;i<N-W1;i++)if(!al[i]){let n=0,r=0,g=0,b=0;for(const j of[i-1,i+1,i-W1,i+W1])if(al[j]){n++;r+=t[j*4];g+=t[j*4+1];b+=t[j*4+2]}if(n){const k=i*4;t[k]=r/n*.24+10;t[k+1]=g/n*.2+8;t[k+2]=b/n*.28+20;t[k+3]=255}}
 const c=mk(W1,H1);c.getContext('2d').putImageData(im,0,0);return c}
function draw(x,y,dir,ps,walkT,at,fm,alpha,ol){const t=performance.now()/1000;let f=0;if(ps==='walk')f=Math.floor(walkT*11/6.283*8)%8;else if(ps==='attack'||ps==='crouchatk')f=at!=null?Math.max(0,Math.min(3,Math.floor((1-at/.24)*4))):Math.floor(t*14)%4;else if(ps==='stand')f=Math.floor(t*4.500)%6;else if(ps==='climb')f=Math.floor(y/16)&1;else if(ps==='jump')f=typeof P==='object'&&P&&P.vy>60?1:0;if(!(f>=0))f=0;
 const K=fm+ps+f;let s=cache.get(K);if(!s){s=build(fm,ps,f);cache.set(K,s)}cx.save();{const z=cx.canvas===cv?cv.height/VH:1;cx.translate(Math.round(x*z)/z,Math.round(y*z)/z)}cx.globalAlpha*=alpha;E(0,0,17,4,'rgba(30,20,40,.3)',null);cx.scale(dir,1);cx.imageSmoothingEnabled=false;if(ol)cx.drawImage(olCv(s,ol),-KX,-KY,KW,KH);cx.drawImage(s,-KX,-KY,KW,KH);cx.restore();return true}
return{draw,build,CK}})();
