/* ===== v079 光の粒と画面効果 =====
   PTC：1ドットの光る粒（最大2400）。BLM：技の絵だけを別の紙に描き、小さくぼかして重ねる＝光のにじみ。
   POST：大技の瞬間だけ画面全体をWebGLに通す（衝撃のゆがみ・集中ブラー・色ずれ） */
if(OPT.post===undefined)OPT.post=matchMedia('(prefers-reduced-motion: reduce)').matches?0:1;if(OPT.ptc===undefined)OPT.ptc=1;
const PTC=(()=>{const N=2400,F=12,A=new Float32Array(N*F),C=new Array(N).fill('#fff');let hd=0,live=0;
 const cap=()=>(OPT.hq?1:.4)*OPT.ptc;
 function one(x,y,vx,vy,l,s,g,dr,c,dl,ty,o){const i=hd;hd=(hd+1)%N;const k=i*F;A[k]=x;A[k+1]=y;A[k+2]=vx;A[k+3]=vy;A[k+4]=-dl;A[k+5]=l;A[k+6]=s;A[k+7]=g;A[k+8]=dr;A[k+9]=ty;A[k+10]=o?1:0;A[k+11]=Math.random()*6.28;C[i]=c;live=Math.max(live,1)}
 const lite=c=>{const q=n6(c).slice(0,7);return/^#[0-9a-f]{6}$/i.test(q)?q:'#ffe0a0'};
 function emit(o){if(!OPT.ptc||(o.rem?OPT.fxOther:OPT.fxMe)<=0)return;const n=Math.ceil(o.n*cap()*(o.rem?.45:1)*(live>900?.25:live>450?.5:1)),c=lite(o.c||'#ffe0a0'),cs=[c,c,tint(c,.45),'#ffffff'],a0=o.a?o.a[0]:0,a1=o.a?o.a[1]:6.283,v0=o.v?o.v[0]:80,v1=o.v?o.v[1]:260;
  for(let i=0;i<n;i++){const a=a0+(a1-a0)*Math.random(),v=v0+(v1-v0)*Math.pow(Math.random(),1.4);one(o.x+(Math.random()-.5)*(o.w||0),o.y+(Math.random()-.5)*(o.h||0),Math.cos(a)*v,Math.sin(a)*v,(o.l||.55)*(.55+Math.random()*.8),(o.s||2)*(.7+Math.random()*.7),o.g??240,o.dr??2.6,cs[i&3],(o.dl||0)+Math.random()*(o.st||0),o.ty||0,o.rem)}}
 function draw(dt){live=0;const g0=cx.globalAlpha;
  for(let i=0;i<N;i++){const k=i*F;if(A[k+5]<=0)continue;const t=A[k+4]+=dt;if(t<0){live++;continue}const l=A[k+5];if(t>=l){A[k+5]=0;continue}live++;
   const e=Math.exp(-A[k+8]*dt);A[k+2]*=e;A[k+3]=A[k+3]*e+A[k+7]*dt;const ty=A[k+9];if(ty===1){A[k+2]+=Math.sin(t*9+A[k+11])*160*dt}A[k]+=A[k+2]*dt;A[k+1]+=A[k+3]*dt;const x=A[k],y=A[k+1];if(x<cam.x-20||x>cam.x+VW+20)continue;
   const q=t/l,s=Math.max(1,Math.round(A[k+6]*(q>.55?1-(q-.55)*1.6:1)));cx.globalAlpha=(A[k+10]?OPT.fxOther:OPT.fxMe)*(q>.7?(1-q)/.3:1);cx.fillStyle=q<.12?'#ffffff':C[i];const X=Math.round(x),Y=Math.round(y);cx.fillRect(X,Y,s,s);
   if(ty===0){const vx=A[k+2],vy=A[k+3],v=Math.hypot(vx,vy);if(v>70){const m=Math.min(5,v/70)|0;for(let j=1;j<=m;j++){cx.globalAlpha*=.72;cx.fillRect(Math.round(x-vx/v*j*s*1.1),Math.round(y-vy/v*j*s*1.1),s,s)}}}
   else if(ty===2&&s>1){cx.fillRect(X-s,Y+(s>>1),s*3,1);cx.fillRect(X+(s>>1),Y-s,1,s*3)}}
  cx.globalCompositeOperation='source-over';cx.globalAlpha=g0}
 return{emit,draw,get n(){return live}}})();
/* 技の絵だけの紙と、にじみ */
const BLM=(()=>{const mk=()=>document.createElement('canvas');let a=mk(),b=mk(),c=mk(),d=mk(),ax,bx,cc,dx,on=0,fl=[];
 const sz=(q,w,h)=>{if(q.width!==w||q.height!==h){q.width=w;q.height=h}};
 return{fl,begin(){sz(a,cv.width,cv.height);ax=ax||a.getContext('2d');ax.setTransform(1,0,0,1,0,0);ax.clearRect(0,0,a.width,a.height);ax.setTransform(cx.getTransform());ax.imageSmoothingEnabled=true;return ax},
 end(){cx.save();cx.setTransform(1,0,0,1,0,0);cx.globalAlpha=1;cx.globalCompositeOperation='source-over';cx.drawImage(a,0,0);
  if(OPT.post>0&&OPT.hq){const w=a.width,h=a.height,w1=w>>2,h1=h>>2,w2=w>>3,h2=h>>3,w3=w>>4,h3=h>>4;sz(b,w1,h1);sz(c,w2,h2);sz(d,w3,h3);bx=bx||b.getContext('2d');cc=cc||c.getContext('2d');dx=dx||d.getContext('2d');
   for(const [x,s,W,H] of [[bx,a,w1,h1],[cc,b,w2,h2],[dx,c,w3,h3]]){x.globalCompositeOperation='copy';x.imageSmoothingEnabled=true;x.imageSmoothingQuality='medium';x.drawImage(s,0,0,W,H)}
   cx.globalCompositeOperation='lighter';cx.imageSmoothingEnabled=true;cx.imageSmoothingQuality='high';const k=OPT.post===2?1.5:1;cx.globalAlpha=Math.min(1,.12*k);cx.drawImage(b,0,0,w,h);cx.globalAlpha=Math.min(1,.17*k);cx.drawImage(c,0,0,w,h);cx.globalAlpha=Math.min(1,.22*k);cx.drawImage(d,0,0,w,h)}
  cx.restore();for(const f of fl)f();fl.length=0}}})();
const POST=(()=>{let c=null,g=null,pr,U={},tex,bad=0,W=[],zoom=0,zx=0,zy=0,ch=0,shown=0,slow=0;
 const VS='attribute vec2 p;varying vec2 u;void main(){u=p*.5+.5;gl_Position=vec4(p,0.,1.);}',FS=`precision mediump float;varying vec2 u;uniform sampler2D s;uniform vec4 w[4];uniform vec3 z;uniform float ch,as;
void main(){vec2 q=u,o=vec2(0.);float hi=0.;for(int i=0;i<4;i++){vec2 d=q-w[i].xy;d.x*=as;float r=length(d),e=(r-w[i].z)/.055;float k=exp(-e*e)*w[i].w;vec2 n=d/max(r,.001);n.x/=as;o-=n*k*.05;hi+=max(k,0.)*.16;}
q+=o;vec2 v=q-z.xy;float l=length(vec2(v.x*as,v.y));vec3 col=vec3(0.);float amt=z.z*smoothstep(.06,.75,l);
if(amt>.001){for(int i=0;i<9;i++){float t=1.-amt*float(i)/9.;vec2 p=z.xy+v*t;vec2 k=v*ch;col.r+=texture2D(s,p+k).r;col.g+=texture2D(s,p).g;col.b+=texture2D(s,p-k).b;}col/=9.;}
else{vec2 k=v*ch;col=vec3(texture2D(s,q+k).r,texture2D(s,q).g,texture2D(s,q-k).b);}
gl_FragColor=vec4(col+hi*col+hi*.12,1.);}`;
 function init(){c=document.createElement('canvas');c.style.cssText='position:absolute;inset:0;width:100%;height:100%;display:none;pointer-events:none';cv.after(c);g=c.getContext('webgl',{alpha:false,antialias:false,depth:false});if(!g){bad=1;return}
  c.addEventListener('webglcontextlost',e=>{e.preventDefault();bad=1;c.style.display='none'});
  const sh=(t,q)=>{const x=g.createShader(t);g.shaderSource(x,q);g.compileShader(x);if(!g.getShaderParameter(x,g.COMPILE_STATUS))bad=1;return x};pr=g.createProgram();g.attachShader(pr,sh(g.VERTEX_SHADER,VS));g.attachShader(pr,sh(g.FRAGMENT_SHADER,FS));g.linkProgram(pr);if(bad||!g.getProgramParameter(pr,g.LINK_STATUS)){bad=1;return}
  g.useProgram(pr);g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);const l=g.getAttribLocation(pr,'p');g.enableVertexAttribArray(l);g.vertexAttribPointer(l,2,g.FLOAT,false,0,0);for(const k of ['w','z','ch','as'])U[k]=g.getUniformLocation(pr,k);
  tex=g.createTexture();g.bindTexture(g.TEXTURE_2D,tex);for(const [a,b] of [[g.TEXTURE_MIN_FILTER,g.LINEAR],[g.TEXTURE_MAG_FILTER,g.LINEAR],[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE]])g.texParameteri(g.TEXTURE_2D,a,b);g.pixelStorei(g.UNPACK_FLIP_Y_WEBGL,1)}
 const lv=()=>OPT.post*(OPT.fxMe>0?1:0);
 return{wave(x,y,a=1,dl=0,l=.55){if(!lv())return;a*=OPT.fxMe;W.push({x,y,a:a*(lv()===2?1.35:.8),t:-dl,l});if(W.length>4)W.shift()},
 zoom(x,y,a){if(!lv())return;a*=OPT.fxMe;zoom=Math.max(zoom,a*(lv()===2?1.3:.8));zx=x;zy=y},chroma(a){if(!lv())return;a*=OPT.fxMe;ch=Math.max(ch,a*(lv()===2?1.3:.8))},
 get on(){return shown},
 run(dt){for(const w of W)w.t+=dt;W=W.filter(w=>w.t<w.l);zoom=zoom>.004?zoom*Math.exp(-dt*5.5):0;ch=ch>.0006?ch*Math.exp(-dt*8):0;
  if(bad||!playing||!lv()||!zoom&&!ch&&!W.some(w=>w.t>=0)){if(shown){shown=0;c.style.display='none'}return}
  if(!g){init();if(bad)return}
  slow=Math.max(0,slow+(dt>.042?1:-.5));if(slow>40){bad=1;shown=0;c.style.display='none';return}/* 重い機種では画面のゆがみだけ自動で止める */
  if(c.width!==cv.width||c.height!==cv.height){c.width=cv.width;c.height=cv.height}g.viewport(0,0,c.width,c.height);
  g.texImage2D(g.TEXTURE_2D,0,g.RGB,g.RGB,g.UNSIGNED_BYTE,cv);const d=new Float32Array(16);W.slice(0,4).forEach((w,i)=>{if(w.t<0)return;const k=w.t/w.l;d[i*4]=(w.x-cam.x)/VW;d[i*4+1]=1-(w.y-cam.y)/VH;d[i*4+2]=eo(k)*.62;d[i*4+3]=w.a*(1-k)});
  g.uniform4fv(U.w,d);g.uniform3f(U.z,(zx-cam.x)/VW,1-(zy-cam.y)/VH,zoom);g.uniform1f(U.ch,ch);g.uniform1f(U.as,VW/VH);g.drawArrays(g.TRIANGLES,0,3);if(!shown){shown=1;c.style.display='block'}}}})();
