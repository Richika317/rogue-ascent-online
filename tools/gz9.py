import sys;sys.path.insert(0,'/tmp')
from base import *
with sync_playwright() as pw:
    b,pg=start(pw);enter(pg);E=lambda c:pg.evaluate("c=>__e(c)",c)
    E("P.lv=890;P.job='kamui';P.bhp=1e6;derive();P.hp=P.mhp;0")
    r=E(r"""(()=>{const out=[];const K=['pendulum','redlight','moonlit','shadowself','keepmove','icewave','gaze','pinwheel','timestop','rewind','collapse','rollstar','floorlaser','highlaser','hop','floorfire','crush','tiles','curtain','cover','scorch','tentacle','halves','verdict','swords','cross','feathers','gale','flyby'];
    const rooms=Object.entries(BROOMS).map(([r,b])=>[b.boss||b,r]).filter(a=>MOBS[a[0]].lv>600);
    for(const [bt,mp] of rooms){enterMap(mp,mp==='starsea'?1700:700);if(!mobs.some(m=>m.type===bt)){const s=spawnMob(bt,-4);mobs.push(s)}const m=mobs.find(m=>m.type===bt);m.x=mp==='starsea'?1700:850;m.y=M.ground;const row=[];
     for(const k of K.filter(k=>BSET[bt].includes(k)))for(const rage of [0,1]){
      const run=(smart,SD)=>{GZ=[];BZ=[];P.x=m.x-220;P.y=M.ground;P.ground=true;P.vx=P.vy=0;P.inv=0;P.god=0;let hits=0;const len=runAtk(m,k,P.uid,P.x,P.y,SD+rage*31,rage,1);let g=0;const st={};const spd=smart?420/60:0;let onP=-1;
       const plat=()=>M.plats.map((p,i)=>({...p,i,c:p.x+p.w/2}));
       for(let f=0;f<900&&GZ.length;f++){P.inv=Math.max(0,P.inv-1/60);P.eva=0;
        if(smart){ // うまい人のまね：次に危なくなる仕掛けを見て、安全な所へ動く
         const L=GZ.filter(z=>z.t>=-.1&&!/bud|wind|lava|fly/.test(z.ty)&&z.ty!=='curtain').sort((a,b)=>(a.warn-a.t)-(b.warn-b.t));let tx=null,ty=null;
         const need=L.filter(z=>z.t<z.warn+(z.hold||0)+.05);
         const safe=need.find(z=>z.ty==='safe'),band=need.find(z=>z.ty==='band'),cur=GZ.filter(z=>z.ty==='curtain').map(z=>({hi:z.hi,e:(z.d>0?(P.x-z.x0):(z.x1-P.x))/z.v+z.warn-z.t+.08})).filter(z=>z.e>0).sort((a,b)=>a.e-b.e)[0],cov=GZ.find(z=>z.ty==='cover'),sh=need.find(z=>z.ty==='shade'),half=need.find(z=>z.ty==='half'),ver=need.find(z=>z.ty==='verdict'),floor=need.find(z=>z.ty==='floor');
         const near=(f)=>plat().filter(f||(()=>1)).sort((a,b)=>Math.abs(a.c-P.x)-Math.abs(b.c-P.x))[0];let up=null;
         if(safe){const p=plat()[safe.i];tx=p.c;up=p}else if(band)up=/台/.test(band.s)?near():0;else if(cov){const x=cov.L.slice().sort((a,b)=>Math.abs(a-P.x)-Math.abs(b-P.x))[0];tx=x+(x>=m.x?1:-1)*88;if(cov.t<-.02){const B=GZ.filter(z=>z.ty==='block'&&z.t<z.warn);const s=x>=m.x?1:-1;tx=x+s*88}up=0}
         else if(cur){up=cur.hi?near():0}
         else if(sh){const p=near(p=>M.ground-p.y<300);tx=p.c;up=0}else if(half)tx=(half.s0+half.s1)/2;else if(ver){const a=ver.x0+ver.w*ver.k+(ver.k?18:40),b=ver.x0+ver.w*(ver.k+1)-(ver.k<2?18:40);tx=Math.max(a,Math.min(b,P.x))}else if(GZ.some(z=>z.fol)){st.d=st.d||1;if(P.x>M.w-120)st.d=-1;if(P.x<120)st.d=1;tx=P.x+st.d*60}
         if(floor&&!safe)up=near();const lav=GZ.find(z=>z.ty==='lava'&&z.t<z.warn+z.hold),wd=GZ.find(z=>z.ty==='wind'&&z.t>0&&z.t<z.warn+z.hold);if(lav){const p=near(p=>p.y<M.ground-190);if(p){up=p;if(P.x<p.x+16||P.x>p.x+p.w-16)tx=p.c}}
         let jy=0;const Z=t=>GZ.find(z=>z.ty===t&&z.t<z.warn+z.hold+.05);if(Z('pend')||Z('red')||Z('roll')){up=near(p=>M.ground-p.y<=175);tx=Math.max(up.x+20,Math.min(up.x+up.w-20,P.x))}if(Z('moonl'))tx=lampX(Z('moonl'));if(Z('keep')){const z=Z('keep');tx=(z.x0+z.x1)/2}
         if(Z('still')||Z('shad')){st.d=st.d||1;if(P.x>M.w-160)st.d=-1;if(P.x<160)st.d=1;tx=P.x+st.d*60;const z=Z('shad');if(z&&z.tr.length&&Math.abs(z.tr[0][1]-P.x)<110&&z.t>z.warn*.9)jy=80}
         {const z=GZ.filter(z=>z.ty==='icew'&&z.t>z.warn);for(const w of z){const p=(w.t-w.warn)*w.v;if([w.x0+p,w.x1-p].some(x=>Math.abs(x-P.x)<70))jy=80}if(z.length||Z('icew'))tx=P.x}
         if(Z('gaze'))P.dir=P.x<m.x?-1:1;
         {const z=Z('pin');if(z){const ok=x=>{const o=P.x,t0=z.t;P.x=x;let q=0;for(const e of[0,.12,.25,.4]){z.t=t0+e;if(z.t>z.warn-.05&&pinHit(z))q++}z.t=t0;P.x=o;return q};let best=P.x,bs=ok(P.x);for(let d=10;d<500&&bs;d+=10)for(const s of[-1,1]){const x=P.x+d*s;if(x<60||x>M.w-60)continue;const v=ok(x);if(v<bs){bs=v;best=x}}tx=best}}
         if(tx===null){const bad=x=>{let s=0;for(const z of GZ){if(z.t<-.1||z.t>z.warn+(z.hold||.05))continue;const u=Math.max(0,z.warn-z.t);const w=u<1.0?1:0;if(z.ty==='block'&&Math.abs(x-z.x)<z.w/2+24)s+=w+.2;if(z.ty==='arm'&&Math.abs(x-z.x)<z.w/2+20)s+=1.2;if(z.ty==='bud'&&Math.abs(x-z.x)<z.r+8)s+=w+.2;if(z.ty==='wind'&&(z.d>0?x>z.x1-190:x<z.x0+190))s+=3;if(z.ty==='tile'){const i=Math.floor((x-z.x0)/z.w),e=(x-z.x0)%z.w;if((i%2+2)%2===z.p||(e<14||e>z.w-14))s+=w+.2}if(z.ty==='line'){const y=P.y-32;for(const yy of[y]){const xl=z.x+(z.y-yy)*z.s;if(Math.abs(x-xl)/Math.hypot(1,z.s)<z.w/2+26)s+=w+.2}}if(z.ty==='dart'&&Math.abs(x-(z.x+z.d*340))<44)s+=w*.6+.1}return s};const pp=up?[up.x+16,up.x+up.w-16]:[60,M.w-60];let best=P.x,bs=bad(P.x)+0;for(let d=10;d<520;d+=10)for(const s of[-1,1]){const x=P.x+d*s;if(x<pp[0]||x>pp[1])continue;const v=bad(x)+d/2000;if(v<bs-.05){bs=v;best=x}}if(bs>.01||1)tx=best;if(up&&(P.x<pp[0]||P.x>pp[1]))tx=Math.max(pp[0],Math.min(pp[1],P.x))}
         if(tx!==null){const d=tx-P.x;P.x+=Math.sign(d)*Math.min(Math.abs(d),spd)}
         if(up){const inx=P.x>up.x&&P.x<up.x+up.w;if(inx)P.y+=Math.sign(up.y-P.y)*Math.min(Math.abs(up.y-P.y),10);P.ground=P.y===up.y}else{P.y=Math.min(M.ground,P.y+12);if(jy)P.y=M.ground-jy;P.ground=P.y>=M.ground}}
        const h0=P.hp;updateGZ(1/60);updateBZ(1/60);if(P.hp<h0){hits++;P.hp=P.mhp}P.vy=0;P.knock=0;if(!smart)P.y=M.ground}
       return hits};
      row.push(k+(rage?'怒':'')+' 棒立ち'+[1,2,3,4,5,6].map(i=>run(0,i*777)).join('')+' よける'+[1,2,3,4,5,6].map(i=>run(1,i*777)).join(''))}
     out.push(MOBS[bt].name+' :: '+row.join(' / '))}
    return out.join('\n')})()""")
    print(r);print(set(pg.errs))
