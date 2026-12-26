/* ===== v077 敵・背景・地面のドット化 ===== */
const MIM=new Image();MIM.src='images/dot/mobs.webp';
/* どんな絵でも1単位=1ドット（kで粗さ）にして、色の段階をそろえる */
function dotify(c,k=1,ol=0,st=15){const w=Math.ceil(c.lw*k),h=Math.ceil(c.lh*k),a=document.createElement('canvas');a.width=w;a.height=h;const x=a.getContext('2d',{willReadFrequently:true});x.imageSmoothingEnabled=true;x.imageSmoothingQuality='high';x.drawImage(c,0,0,c.width,c.height,0,0,c.lw*k,c.lh*k);
 const d=x.getImageData(0,0,w,h),p=d.data;for(let i=0;i<p.length;i+=4){if(p[i+3]<(ol?110:70)){p[i+3]=0;continue}p[i+3]=ol||p[i+3]>200?255:Math.round(p[i+3]/40)*40;const L=p[i]*.3+p[i+1]*.59+p[i+2]*.11,q=Math.round(L/st)*st-L;for(let j=0;j<3;j++)p[i+j]=Math.max(0,Math.min(255,Math.round((p[i+j]+q)/8)*8))}
 x.putImageData(d,0,0);a.lw=w/k;a.lh=h/k;return a}
const dcvs=(w,h,k,fn)=>dotify(cvs(w,h,2,fn),k);
const mSil={};function mobSil(type){if(mSil[type])return mSil[type];const q=MOBD[type],c=document.createElement('canvas');c.width=q[2];c.height=q[3];const x=c.getContext('2d');x.drawImage(MIM,q[0],q[1],q[2],q[3],0,0,q[2],q[3]);x.globalCompositeOperation='source-in';x.fillStyle='#fff';x.fillRect(0,0,q[2],q[3]);return mSil[type]=c}
const FLY=/bat|bird|hawk|fairy|pixie|wisp|orb|shard|jelly|gale|nebula|harpy|sprite|plume|lamp|giant|mage$|serpent|bloom$/;
function mobShape(d,bob,m,white){const q=MOBD[m.type],ph=m.frz?0:m.bob*6,sl=d.sh==='slime',o=cx.imageSmoothingEnabled;cx.imageSmoothingEnabled=false;
 if(q&&MIM.complete&&MIM.naturalWidth){const [sx,sy,w,h]=q,im=white?mobSil(m.type):MIM,ox=white?0:sx,oy=white?0:sy,mv=m.frz?0:Math.sin(ph),fy=FLY.test(m.type)&&!d.boss?Math.round(4+Math.sin(ph*.5)*3):0,x=-(w>>1);
  if(sl){const k=Math.round(mv*2);cx.drawImage(im,ox,oy,w,h,x-k,-h+k,w+k*2,h-k)}
  else{const u=Math.round(h*.6),b=mv>0?1:0,s=d.boss?0:Math.round(Math.sin(ph*.5));cx.drawImage(im,ox,oy+u,w,h-u,x,-(h-u)-fy,w,h-u);cx.drawImage(im,ox,oy,w,u,x+s*(mv>.7?1:0),-h+b-fy,w,u)}}
 else{const f=m.frz?0:Math.floor(m.bob*(d.sh==='bug'?7:3.4))%2,s=MOBART.sprite(m.type,d,f?1:0,white);cx.drawImage(s,-Math.round(s.lw/2),-s.lh+d.h*.12+(bob>0?1:0),s.lw,s.lh)}
 cx.imageSmoothingEnabled=o}
/* 背景：メニー・フェイツの風景画をドットにしたもの。1枚ずつ左右を返してつなぐ */
const BGI={};function bgImg(id){if(BGI[id])return BGI[id];const i=new Image();i.src='images/bgd/'+id+'.webp';i.onerror=()=>{i.bad=1};return BGI[id]=i}
function drawBG(){const im=bgImg(mapId),t=thOf(mapId),n=MTH[mapId],tt=performance.now()/1000;
 if(im.bad||!im.complete||!im.naturalWidth){if(im.bad)return drawBGV();cx.fillStyle=LG(0,VH,M.sky[1],M.sky[0]);cx.fillRect(0,0,VW+2,VH);return}
 const D=1.5,w=im.naturalWidth*D,h=im.naturalHeight*D,top=Math.max(1,M.h-VH),y=Math.round(-(h-VH)*Math.min(1,cam.y/top)*.999),cxm=cam.x*.22;cx.imageSmoothingEnabled=false;
 for(let i=Math.floor(cxm/w);i*w-cxm<VW;i++){const x=Math.round((i*w-cxm)*S)/S;cx.save();cx.translate(x,Math.round(y*S)/S);if(i&1){cx.translate(w,0);cx.scale(-1,1)}cx.drawImage(im,0,0,w+.6,h);cx.restore()}
 cx.fillStyle=LG(VH*.55,VH,M.sky[0]+'00',M.sky[0]+'50');cx.fillRect(0,VH*.5,VW+2,VH*.5);
 if(t.ember){cx.fillStyle=t.ember;for(let i=0;i<34;i++){const sp=9+i%5*6,dn=n==='snow'||n==='icep'?-1:1,b=((i*97-dn*tt*sp)%VH+VH)%VH,x=((i*173+Math.sin(tt*.7+i)*26-cam.x*.35)%VW+VW)%VW,z=2+i%2;cx.globalAlpha=.35+.5*Math.abs(Math.sin(tt*1.4+i));cx.fillRect(Math.round(x),Math.round(b),z,z)}cx.globalAlpha=1}}
function drawTitleBG(t){const im=bgImg('_title'),W=VW,H=VH;if(im.bad||!im.complete||!im.naturalWidth){if(im.bad)drawTitleBGV(t);else{cx.fillStyle='#0c1024';cx.fillRect(0,0,W+2,H)}return}
 const k=Math.max(W/im.naturalWidth,H/im.naturalHeight),w=im.naturalWidth*k,h=im.naturalHeight*k;cx.imageSmoothingEnabled=false;cx.drawImage(im,-(w-W)*(W<H?.2:.5),-(h-H)*.6,w,h);
 for(let i=0;i<30;i++){const x=(i*151+Math.sin(t*.5+i)*34)%W,y=H*.5+(i*47)%(H*.46)+Math.sin(t*.9+i*2)*12;cx.globalAlpha=.3+.7*Math.abs(Math.sin(t*1.1+i));cx.fillStyle='#fff0a0';cx.fillRect(Math.round(x),Math.round(y),2,2)}cx.globalAlpha=1}
const petD={};function petDraw(id,t,mv){const f=Math.floor(t*(mv?14:5))%10,k=id+(mv?1:0)+f,c=petD[k]||(petD[k]=dcvs(80,64,1,()=>{cx.translate(40,58);petBody(id,mv?f/14*1.25:f/5*3.14,mv)}));cx.imageSmoothingEnabled=false;cx.drawImage(c,-40,-58,80,64)}
