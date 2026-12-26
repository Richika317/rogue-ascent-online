from spd import *
import sys,json
OUT=sys.argv[1];part=int(sys.argv[2]);NP=int(sys.argv[3]);only=sys.argv[4].split(',') if len(sys.argv)>4 else None
with sync_playwright() as pw:
  b,pg=start(pw,2400,1000,'dbg.html');enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
  E("PET.on=null;PET.s.active=null;OPT.dmg=0;OPT.post=0;OPT.shake=0;popText=()=>{};toast=()=>{};enterMap('field1',1500);0");pg.wait_for_timeout(1000);pg.evaluate(CLK);pg.wait_for_timeout(300)
  E(r"""{let X,Y,n=0;window.__pr=()=>{X=new Float64Array(6000);Y=new Float64Array(3000);n=0;PXF.probe=(ax,W,H)=>{const d=ax.getImageData(0,0,W,H).data;n++;for(let y=0;y<H;y+=4)for(let x=0;x<W;x+=4){const a=d[(y*W+x)*4+3];if(a>70){const wx=Math.round((x-PXF.ix)*PXD)+500,wy=Math.round((y-PXF.iy)*PXD)+1500;if(wx>=0&&wx<6000)X[wx]+=a/255;if(wy>=0&&wy<3000)Y[wy]+=a/255}}}};
   const q=(A,o,p)=>{let s=0,t=0;for(const v of A)s+=v;if(!s)return null;for(let i=0;i<A.length;i++){t+=A[i];if(t>=s*p)return i-o}return null};
   window.__lf=()=>{for(const p of LFX){if(p.dl>0||p.t/p.L>.85)continue;const w=(({ray:60,rose:40,cut:60,smk:14,crd:12,psm:30,halo:20,wng:60,wir:30,swd:16})[p.k]||9)*(p.s||1),W=({cut:80*p.s,wir:110*p.s,rose:24*p.s})[p.k]||5;for(let j=-1;j<2;j++){const x=Math.round(p.x+W*j*.7)+500,y=Math.round(p.y)+1500;if(x>=0&&x<6000)X[x]+=w/3;if(y>=0&&y<3000)Y[y]+=w/3}}};
   window.__rd=()=>{PXF.probe=null;return[q(X,500,.04),q(X,500,.96),q(Y,1500,.04),q(Y,1500,.96),q(X,500,.12),q(X,500,.88)]}}0""")
  L=json.loads(E("JSON.stringify(Object.keys(JOBS).flatMap(j=>JOBS[j].skills.filter(k=>SK[k].m&&/^(melee|zone|dash)$/.test(SK[k].t)&&SFXD[k]).map(k=>[j,k,SK[k].name,JOBS[j].tier,SK[k].t])))"))
  if only:L=[l for l in L if l[2] in only]
  R=[]
  for j,k,n,t,ty in L[part::NP]:
    E("P.job='%s';P.lv=1000;P.sk={};for(const x of lineage(P.job))for(const q of JOBS[x].skills)P.sk[q]=SK[q].max;derive();fx=[];LFX.length=0;texts=[];projs=[];SUMS=[];SEQ.length=0;BLM.fl.length=0;PTC.clear&&PTC.clear();P.cd={};P.actT=0;P.mp=P.mmp=1e6;P.god=99;P.hp=P.mhp;P.x=1700;P.y=M.ground;P.dir=1;P.ground=true;P.vx=0;P.knock=0;shake=0;while(mobs.length<6)mobs.push(spawnMob(mobs[0].type,0));mobs=mobs.slice(0,6);0"%j)
    bx=json.loads(E("JSON.stringify((()=>{const s=skillDef('%s');const b=hitBox(s,s.t==='dash'?P.x:undefined);window.__b=b;return[b.l-P.x,b.r-P.x,b.t-P.y,b.b-P.y,s.r,s.h,s.bk||0,s.n,s.ult?1:0,s.fz||1]})())"%k))
    E("mobs.forEach((m,i)=>{m.d={...m.d,hp:1e18};m.hp=1e18;m.dead=m.dying=0;m.x=__b.l+(__b.r-__b.l)*(.05+.9*i/(mobs.length-1));m.y=M.ground;m.frz=99;m.x0=0;m.x1=M.w});killFx=()=>{};window.__hf=window.__hf||hitFx;hitFx=()=>{};for(let i=0;i<3;i++)__tick(33);__pr();P.actT=0;{const s=skillDef('%s');skFx('%s',P.x,P.y,1,s,0)}for(let i=0;i<34;i++){mobs.forEach(m=>m.frz=99);__tick(40);__lf()}0"%(k,k))
    r=json.loads(E("JSON.stringify(__rd())"));R.append([j,k,n,t,ty,bx,[None if v is None else v-(1700 if i in(0,1,4,5) else 0) for i,v in enumerate(r)],E("M.ground")])
  json.dump(R,open(OUT,'w'));print(len(R),pg.errs[:3])
