import re
s=open('v057.html',encoding='utf8').read()
lib=open('icons.js',encoding='utf8').read().replace("return{get,image,M,W,A,U};","""const extra={};const xi=(k,s)=>{if(!extra[k]){const i=new Image();i.src='data:image/svg+xml,'+encodeURIComponent(`<svg viewBox="-6 -10 76 80" width="152" height="160" xmlns="http://www.w3.org/2000/svg" stroke="${O}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round">${s}</svg>`);extra[k]=i}return extra[k]};
const wimg=(w,n)=>W[w]?xi(w+n,W[w](T[n]||T[0],n)):null,himg=(n,L)=>xi('h'+n+(L||''),(L&&J[L]?J[L].head:A.head)(T[n]||T[0],n,1));
for(const w in W)for(let n=0;n<9;n++)wimg(w,n);for(let n=0;n<9;n++)himg(n);
"""+open('icons_sk.js',encoding='utf8').read()+"return{get,image,wimg,himg,T,M,W,A,U,skill:SKI};")
i,j=s.index('/*ICO0*/'),s.index('/*ICO1*/');s=s[:i]+'/*ICO0*/\n'+lib+s[j:]
def cut(name):
    global s
    m=re.search(r'^function '+name+r'\(',s,re.M);assert m,name
    a=m.start();first=s[a:s.index('\n',a)]
    if first.count('{')==first.count('}'): b=a+len(first)+1
    else: b=s.index('\n}\n',a)+3
    s=s[:a]+s[b:]
for f in ['drawBG','drawWorld','drawChibi','drawWpn','eqCol','eqVis','mobShape','drawTitleBG','drawPet']:cut(f)
def R(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
art=''.join(open(f,encoding='utf8').read()+'\n' for f in ['art1.js','art2.js','art3.js','art_pet.js','art_fx.js','move.js'])
R("function label(s,x,y,c){","/*ART0*/\n"+art+"/*ART1*/\nfunction label(s,x,y,c){")
R("const body=()=>{if(im){","const body=wh=>{if(im){"); R("else mobShape(d,m.frz?0:bob)};","else mobShape(d,m.frz?0:bob,m,wh)};")
R("cx.save();cx.filter='brightness(0) invert(1)';cx.globalAlpha=al*Math.min(.9,m.hitT/.18*.9);body();","cx.save();if(im)cx.filter='brightness(0) invert(1)';cx.globalAlpha=al*Math.min(.9,m.hitT/.18*.9);body(1);")
R("glove:ev.glove||null,hat:ev.head||null,ht:ev.ht|0}}","glove:ev.glove||null,hat:ev.head||null,wl:ev.wl|0,hl:ev.hl|0}}")
R("ev.ht=Math.max(0,Math.min(3,E.ht|0));","ev.wl=Math.max(0,Math.min(8,E.wl|0));ev.hl=Math.max(0,Math.min(8,E.hl|0));")
R("leg:ev.bottom||'#3a2a22',shoe:ev.shoes||'#2a1e18'","leg:ev.bottom||'#6a5048',shoe:ev.shoes||'#7a5236'")
R("cx.fillText('ゴーレム  Lv.70',bx,23)","cx.fillText(g?g.d.name+'  Lv.'+g.d.lv:'',bx,23)")
R('<p style="margin:24px 0 0;font-size:12px;line-height:1.7">装備で上がっている分','<p style="margin:24px 0 0;font-size:12px;line-height:1.7;max-width:400px">装備で上がっている分')
R("`${OPT_N[k]} +${b[k]}${k==='cri'||k==='eva'?'%':''}`","`${OPT_N[k]} +${k==='cri'||k==='eva'?Math.round(b[k]*10)/10+'%':Math.round(b[k]).toLocaleString()}`")
R('<small>持ち物から装備をつかんで、同じ部位の枠に置くと装備します。ダブルクリックでも装備・解除できます。</small>','<small style="display:block;max-width:400px">持ち物から装備をつかんで、同じ部位の枠に置くと装備します。ダブルクリックや右クリックでも装備・解除できます。</small>')
s=re.sub(r"const EQPAL=.*\n","",s,1)
def RA(a,b):
    global s; assert a in s,a[:90]; s=s.replace(a,b)
RA('<i class="ic" style="--c:${d.ic}">${d.name.slice(0,1)}</i>','${skIcon(a.slice(3))}')
RA('<i class="ic" style="--c:${s.ic}" data-dg="skill" data-id="${id}" data-tip="skill:${id}">${s.name.slice(0,1)}</i>','${skIcon(id,`data-dg="skill" data-id="${id}" data-tip="skill:${id}"`)}')
RA('''<i class="ic" style="--c:${lv?s.ic:'#5a6472'}" data-tip="skill:${id}">${s.name.slice(0,1)}</i>''','${skIcon(id,`data-tip="skill:${id}"`,!lv)}')
RA('<i class="ic" style="--c:${SK[a.slice(3)].ic}">${SK[a.slice(3)].name.slice(0,1)}</i>','${skIcon(a.slice(3))}')
RA('<i class="ic" style="--c:${PETS[g.pet].body}">ペ</i>','${petIcon(g.pet)}');RA('<i class="ic" style="--c:${PETS[id].body}">ペ</i>','${petIcon(id)}')
R('function icon(it,extra){','''function skIcon(k,at='',off){const s=SK[k];return`<i class="ic pic sk${off?' off':''}${s.t==='pas'?' ps':''}" ${at} style="--c:${s.ic}">${ICO.skill(k)||s.name.slice(0,1)}</i>`}
function icon(it,extra){''')

# ---- 音
a0=s.index("const SND={");a1=s.index("const BGM={");s=s[:a0]+open('se.js',encoding='utf8').read()+s[a1:]
a0=s.index("function ac(){if(!AC)");a1=s.index("function bgm(k){")
s=s[:a0]+"""let SEOUT=null,seReady=0;
function ac(){if(!AC){try{AC=new (window.AudioContext||window.webkitAudioContext)();const c=AC.createDynamicsCompressor();c.threshold.value=-14;c.ratio.value=5;c.connect(AC.destination);SEOUT=c;loadSE()}catch(e){AC=null}}if(AC&&AC.state==='suspended')AC.resume().catch(()=>{});return AC}
async function loadSE(){const first=['btn','hit','swing','slash','jump','coin','item','hurt'];for(const k of [...first,...Object.keys(SEP.D).filter(k=>!first.includes(k))])try{BUF[k]=await SEP.render(k)}catch(e){}seReady=1}
function sfx(k,vol=1,rate=1){
 const a=AC;if(!a||!OPT.se||!BUF[k])return;const now=performance.now();if(now-(lastPlay[k]||0)<45)return;lastPlay[k]=now;
 const g=a.createGain();g.gain.value=OPT.se*vol*.8;g.connect(SEOUT||a.destination);const s=a.createBufferSource(),v=SE_VAR[k]||.02;s.buffer=BUF[k];s.playbackRate.value=rate*(1+(Math.random()-.5)*2*v);s.connect(g);s.start();
}
"""+s[a1:]
a0=s.index("const FXS={slash");a1=s.index("/* ===== 設定 ===== */",a0);s=s[:a0]+s[a1:]
# ---- 技
R("pushCast(id);\n if(s.t==='melee')","pushCast(id);skFx(sk.id,p.x,p.y,p.dir,s,0);\n if(s.t==='melee')")
R("else if(s.t==='proj'){sfx('zap',.8);","else if(s.t==='proj'){")
R("setTimeout(()=>doMelee(s),110);fx.push({k:'dash',x:p.x,y:p.y,dir:p.dir,t:0,life:.3})}","setTimeout(()=>doMelee(s),110)}")
R("castParty({h:amt});sfx('heal');spr('heal',p.x,p.y-30,150,75,.6);fx.push({k:'ring',x:p.x,y:p.y-30,t:0,life:.6,c:'#8ff0a8'})}","castParty({h:amt})}")
R("castParty({b:sk.buf,v,d:dur});spr('cast',p.x,p.y-6,150,61,.6,{add:1})}","castParty({b:sk.buf,v,d:dur})}")
RA(";fx.push({k:'ring',x:P.x,y:P.y-30,t:0,life:.6,c:'#ffe58a'});sfx('buff',.7)}",";if(from){fx.push({k:'ring',x:P.x,y:P.y-30,t:0,life:.6,c:'#ffe58a'});sfx('buffA',.7)}}")
RA("{p.buffs[s.buf]=s.dur;sfx('buff');","{p.buffs[s.buf]=s.dur;")
a0=s.index(" if(IMG.fx_slash)spr('slash',p.x+p.dir*sk.r*.45");a1=s.index(" if(sk.shake)shake=.25;",a0);s=s[:a0]+s[a1:]
a0=s.index(" sfx(sk.freeze?'ice':sk.fx==='#ffe36a'");a1=s.index("}\nfunction damage(m,sk",a0)
s=s[:a0]+""" const w0=FALLS.test(sk.id)?230:60,n=sk.hits||1;
 ts.forEach(m=>{for(let i=0;i<n;i++)setTimeout(()=>{damage(m,sk,sk.m,i);if(!i&&sk.freeze&&!m.d.boss)m.frz=sk.freeze},w0+i*130)});
"""+s[a1:]
R("popDmg(m.x,m.y-m.d.h-12-idx*30,d,cr?'c':'n');sfx(cr?'crit':'hit',.6);","popDmg(m.x,m.y-m.d.h-12-idx*30,d,cr?'c':'n');sfx(cr?'crit':'hit',cr?.55:.4);if(OPT.fxMe>0)hitFx(m,cr,sk);")
V="if(IMG.fx_vanish)spr('vanish',m.x,m.y-m.d.h/2,m.d.w*1.6,m.d.w*1.6,.6,{add:1});"
assert s.count(V)==2;s=s.replace(V,"killFx(m);")
R("pr.done=1;\n    if(pr.sk.aoe){","pr.done=1;projHit(pr,pr.x,pr.y);\n    if(pr.sk.aoe){")
a0=s.index("sfx('fire',.8);if(IMG.fx_fire)");a1=s.index("shake=.12;mobs.filter",a0);s=s[:a0]+s[a1:]
R("if(pr.o)continue;\n  for(const m of mobs){","if(pr.o){for(const m of mobs)if(!m.dying&&!m.dead&&!pr.sk.pierce&&Math.abs(pr.x-m.x)<m.d.w/2+8&&pr.y>m.y-m.d.h-10&&pr.y<m.y+4){pr.done=1;projHit(pr,pr.x,pr.y);break}continue}\n  for(const m of mobs){")
# ほかの人の技
a0=s.index(" if(sk.t==='melee'||sk.t==='dash'){if(sk.t==='dash')fx.push");a1=s.index("for(let i=n0;i<fx.length;i++)fx[i].o=1",a0)
s=s[:a0]+""" if(sk.t==='tele')fx.push({k:'tele',x,y,t:0,life:.35});else skFx(sk.id,x,y,dir,sk,1);
 if(sk.t==='proj'){const n=sk.hits||1;for(let k=0;k<n;k++)projs.push({x:x+dir*26-dir*k*30,y:y-38-(k%2)*6,vx:dir*(sk.spd||700),dist:0,sk,dir,hit:new Set(),o:1})}
 """+s[a1:]
# 描画
a0=s.index("function drawFx(dt){");a1=s.index(" fx=fx.filter(f=>f.t<f.life);",a0);s=s[:a0]+"""function drawFx(dt){
 if(fx.length>420)fx.splice(0,fx.length-420);
 for(const f of fx){f.t+=dt;if(f.t<0||f.t>=f.life||(f.o?OPT.fxOther:OPT.fxMe)<=0)continue;drawFxItem(f)}
"""+s[a1:]
a0=s.index("cx.save();cx.fillStyle=pr.sk.fx;cx.globalAlpha=.35*pa;");a1=s.index("cx.restore()}",a0)+len("cx.restore()}");s=s[:a0]+"cx.save();cx.globalAlpha=pa;drawProj(pr);cx.restore()}"+s[a1:]
# 場面ごとの音と光
R("fx.push({k:'lvup',t:0,life:1.6});","lvFx(0);")
RA("fx.push({k:'job',","lvFx(1);fx.push({k:'job',")
R("shake=.35;sfx('fire',.8,.6);","shake=.35;sfx('slam');")
R("popText(m.x,m.y-d.h-40,'注意！','#ff6a5a',26,1.1,1)","popText(m.x,m.y-d.h-40,'注意！','#ff6a5a',26,1.1,1);sfx('warn',.7)")
R("sfx('heal',.7);if(d.hp){","sfx('drink',.8);if(d.hp){")
R("function afterEnh(it,msg){sfx('lvup',.6);fx.push({k:'ring',x:P.x,y:P.y-40,t:0,life:.7,c:(it.lim||0)?'#ff6a8a':'#6ab4ff'});","function afterEnh(it,msg){const lm=it.lim||0;sfx(lm?'limit':'enh',.9);{const c=lm?'#ff6a8a':'#6ab4ff';stage(P.x,P.y,1).cir(P.x,P.y,90,c,lm?8:6,1).pil(P.x,P.y,80,220,c,.1,.7).p({k:'star',c:[c,'#fff'],n:18,x:P.x,y:P.y-30,a:[-2.5,-.6],v:[120,330],g:240,l:1.1,dl:.3})}")
RA("else{sfx('hurt',.5);fx.push({k:'ring',x:P.x,y:P.y-40,t:0,life:.5,c:'#888'});","else{sfx('fail',.8);stage(P.x,P.y,1).p({k:'smoke',c:'#8a8a98',n:9,x:P.x,y:P.y-30,v:[30,110],l:.8,s:1,grow:1,g:-50});")
R("sfx('lvup',.7);toast('クエスト「'","sfx('quest',.9);toast('クエスト「'")
R("if(p.hp<=0){p.pose='hit';grave=","if(p.hp<=0){sfx('dead',.9);p.pose='hit';grave=")
R("$('scrT').addEventListener('click',startTitle);","$('ttl').addEventListener('click',startTitle);")
# 説明どおりに動いていなかった技
R("t:'heal',amt:520,r:400,","t:'heal',amt:.25,r:400,");R("spd:860,r:640,m:3.4,n:4,","spd:860,r:640,m:3.4,pierce:1,n:4,")

# ==== v061
a0=s.index("const basicOf=");s=s[:a0]+open('tune.js',encoding='utf8').read()+open('reach.js',encoding='utf8').read()+open('t4a.js',encoding='utf8').read()+(open('fit.js',encoding='utf8').read() if __import__('os').path.exists('fit.js') else '')+open('balance.js',encoding='utf8').read()+(open('balance4.js',encoding='utf8').read() if __import__('os').path.exists('balance4.js') else '')+s[a0:]
R("if(!P.sk.airstep)P.sk.airstep=1;","if(!P.sk.airstep)P.sk.airstep=1;P.sk.tsukikusari=1;")
R("sk:{bash:1,airstep:1}","sk:{bash:1,airstep:1,tsukikusari:1}")
R("if(!sk||p.rope||p.hp<=0)return;","if(!sk||(p.rope&&sk.t!=='mv')||p.pull||p.hp<=0)return;")
R("if(p.actT>0&&sk.t!=='tele')return;","if(p.actT>0&&sk.t!=='tele'&&sk.t!=='mv')return;")
R("p.actT=Math.min(.34,sk.cd*.8);","p.actT=Math.min(.26,sk.cd*.8);")
R("if(sk.name)popText(p.x,p.y-104,sk.name,","if(sk.name&&sk.t!=='mv')popText(p.x,p.y-104,sk.name,")
R("pushCast(id);skFx(sk.id,p.x,p.y,p.dir,s,0);\n if(s.t==='melee')","if(s.t==='mv'){const q=[p.x,p.y];if(doMove(id,s,lv))pushCast(id,q);return}\n pushCast(id);skFx(sk.id,p.x,p.y,p.dir,s,0);\n if(s.t==='melee')")
R("function pushCast(id){","function pushCast(id,q){"); R("id,Math.round(P.x),Math.round(P.y),P.dir,","id,Math.round(q?q[0]:P.x),Math.round(q?q[1]:P.y),P.dir,")
R("projs.push({x:P.x+P.dir*26,y:P.y-38-(k%2)*6,vx:P.dir*s.spd,dist:0,sk:s,dir:P.dir,hit:new Set()}),k*90)","projs.push({x:P.x+P.dir*26,y:P.y-38-(k%3-1)*9,vx:P.dir*s.spd,dist:0,sk:s,dir:P.dir,hit:new Set()}),k*55)")
R("if(sk.gamble){const k=[0,.5,1,2,3,6][Math.floor(Math.random()*6)];damage(m,sk,sk.m*k,0);if(k>=3)popText(m.x,m.y-m.d.h-34,'大当たり！','#ffd24a',16);return}","if(sk.gamble){for(let i=0;i<sk.hits;i++)setTimeout(()=>{const k=[0,.5,1,2,3,6][Math.floor(Math.random()*6)];damage(m,sk,sk.m*k,i);if(k>=6)popText(m.x,m.y-m.d.h-34,'大当たり！','#ffd24a',18)},i*90);return}")
R("setTimeout(()=>damage(m,sk,sk.m,i),i*110);\n","setTimeout(()=>damage(m,sk,sk.m,i),i*hitGap(n)*1000);\n")
R("w0+i*130)});","w0+i*hitGap(n)*1000)});")
R("d=Math.max(1,d-m.d.lv*.6)*","d=Math.max(1,d-m.d.lv*.6*Math.min(1,mult))*")
R("popDmg(m.x,m.y-m.d.h-12-idx*30,d,cr?'c':'n')","popDmg(m.x+Math.floor(idx/8)*34,m.y-m.d.h-12-idx%8*24,d,cr?'c':'n')")
R("if(OPT.fxMe>0)hitFx(m,cr,sk);","if(OPT.fxMe>0&&(!idx||fx.length<150))hitFx(m,cr,sk);")
R("pr.hit.add(m);damage(m,pr.sk,pr.sk.m,0);","pr.hit.add(m);if(pr.hit.size>1)projHit(pr,pr.x,pr.y);multiHit(m,pr.sk);")
R(".forEach(o=>damage(o,pr.sk,pr.sk.m,0))}",".forEach(o=>multiHit(o,pr.sk))}")
R("    else damage(m,pr.sk,pr.sk.m,0);\n","    else multiHit(m,pr.sk);\n")
R("if(sk.t==='tele')fx.push({k:'tele',x,y,t:0,life:.35});else skFx(","if(sk.t==='tele')fx.push({k:'tele',x,y,t:0,life:.35});else if(sk.t==='mv'){const b=sk.mv==='back',up=sk.mv==='chain';mvFx(sk,x,y,up?x:x+dir*(b?-1:1)*(sk.dist||220),up?y-260:y,dir,1);if(b)for(let k=0;k<3;k++)projs.push({x:x+dir*(16-k*30),y:y-26-k*14,vx:dir*sk.spd,dist:0,sk,dir,hit:new Set(),o:1})}else skFx(")
R(" const L=keys.left,R=keys.right;\n if(p.rope){"," if(mvTick(dt))return;\n const L=keys.left,R=keys.right;\n if(p.rope){")
R(" if(keys.up){const r=ropeNear(p.x,p.y,true)"," if(keys.up&&!(p.mvL>0)){const r=ropeNear(p.x,p.y,true)")
R("if(keys.up&&!p.portT&&p.ground)for(","if(keys.up&&!p.portT&&p.ground&&!(p.mvL>0))for(")
R("function shareHit(m,d){if(!room||m.uid==null)return;myHits.push([++hitSeq,m.uid,Math.round(d),performance.now()]);if(myHits.length>40)myHits.shift();sendPresence()}","let hitPend={},hitTm=0;\nfunction shareHit(m,d){if(!room||m.uid==null)return;hitPend[m.uid]=(hitPend[m.uid]||0)+d;if(!hitTm)hitTm=setTimeout(flushHits,m.hp<=0?60:300)}\nfunction flushHits(){hitTm=0;const n=performance.now();for(const u in hitPend)myHits.push([++hitSeq,+u,Math.round(hitPend[u]),n]);hitPend={};while(myHits.length>48)myHits.shift();sendPresence()}")
R("now-h[3]<2500","now-h[3]<1500"); R("r.hx.slice(0,120)","r.hx.slice(0,160)")
R("mobs.push(mm)}});myHits=[];","mobs.push(mm)}});myHits=[];hitPend={};if(P){P.pull=P.slam=null;P.flyT=0}")
R("if(MOBS[k].boss)MOBS[k].hp=Math.round(MOBS[k].hp*1.5)","if(MOBS[k].boss)MOBS[k].hp=Math.round(MOBS[k].hp*2.1)")
R("tele:'瞬間移動',move:'移動',","tele:'瞬間移動',move:'移動',mv:'移動スキル（ほかの技の途中でも使える）',")
R("%${sk.hits>1?` × ${sk.hits}回`:''}`","%${(sk.hits||1)*(sk.mh||1)>1?` × ${(sk.hits||1)*(sk.mh||1)}回`:''}`")
R(" if(sk.m)out.push(`ダメージ："," if(sk.mv==='fly')out.push(`飛べる時間 ${f1(sk.dur+lv*.12)}秒`);if(sk.dist)out.push(`距離 ${Math.round(sk.dist+(sk.mv==='rush'?lv*6:sk.mv==='flash'?lv*3:sk.mv==='warp'?lv*4:0))}`);\n if(sk.m)out.push(`ダメージ：")
R("s.t==='move'?'移動':'';","s.t==='move'||s.t==='mv'||s.t==='tele'?'移動':'';")
R("const DMGK=","setInterval(()=>{if(texts.length>130)texts.splice(0,texts.length-130)},200);\nconst DMGK=")

# ==== v062 整理
R("""<div class="slotadd"><small>${TABN[tab]}の枠：${arr.length} / ${SLOT_MAX}</small>""","""<div class="slotadd"><button class="chip" id="invsort" style="padding:2px 12px;font-size:12px">整理</button><small>${TABN[tab]}の枠：${arr.length} / ${SLOT_MAX}</small>""")
R(" const sp=$('slotplus');if(sp)sp.addEventListener('click',()=>slotAsk(tab));"," const sp=$('slotplus');if(sp)sp.addEventListener('click',()=>slotAsk(tab));\n $('invsort').addEventListener('click',()=>{sortInv(tab);sfx('btn')});")
R("const SLOT_BASE=24,","""/* 整理：同じ物をまとめ、空きを詰めて、種類→レベルの順に並べる */
function sortInv(tab){
 const a=P.pouch[tab],L=a.filter(Boolean),out=[];$('dlg').style.display='none';$('ctx').style.display='none';
 for(const x of L){if(tab!=='eq'){const mx=stackMax(tab,x.id);for(const y of out){if(y.id!==x.id||y.n>=mx)continue;const m=Math.min(x.n,mx-y.n);y.n+=m;x.n-=m;if(!x.n)break}if(!x.n)continue}out.push(x)}
 const so=Object.keys(SLOTS),uo=Object.keys(USE),eo2=['estone','lstone'];
 const key=x=>tab==='eq'?[so.indexOf(x.slot),-(x.lv||1),-(x.r||0),-(x.lim||0),-(x.enh||0)]:tab==='use'?[uo.indexOf(x.id)<0?999:uo.indexOf(x.id)]:[eo2.includes(x.id)?eo2.indexOf(x.id):9,mobLvOf(x.id)];
 const K=new Map(out.map(x=>[x,key(x)]));out.sort((x,y)=>{const p=K.get(x),q=K.get(y);for(let i=0;i<p.length;i++)if(p[i]!==q[i])return p[i]-q[i];return String(x.id||x.name).localeCompare(String(y.id||y.name))||(y.n||0)-(x.n||0)});
 const s=enhSel&&enhSel.tab===tab?a[enhSel.i]:null;for(let i=0;i<a.length;i++)a[i]=out[i]||null;if(s)enhSel.i=a.indexOf(s);
 renderInv();uiDirty();persist()}
const SLOT_BASE=24,""")

# ==== v063 転職とスキルポイント
R("P.job=id;J.skills.forEach(s=>{if(!P.sk[s])P.sk[s]=1});\n if(J.tier===1)P.sp+=3;","P.job=id;fixSp();")
R("SK[id].max);spent" if 0 else "const earned=(P.lv>10?3*(P.lv-10):0)+(JOBS[P.job].tier>=1?3:0);if(spent>earned){for(const id in P.sk)if(!SK[id].free)P.sk[id]=0;spent=0}P.sp=earned-spent;","fixSp();")
R("d.max);spent+=P.sk[id]}","d.max)}")
R("const valid=new Set(lineage(P.job).flatMap(j=>JOBS[j].skills));let spent=0;","const valid=new Set(lineage(P.job).flatMap(j=>JOBS[j].skills));")
R("function newSave(name,look){","""/* 使えるポイント＝Lv11から3ずつ＋転職ごとに3。使いすぎのときは全部は消さず、多い分だけ新しい職業の側から戻す */
function fixSp(){
 const earned=(P.lv>10?3*(P.lv-10):0)+3*JOBS[P.job].tier,ids=lineage(P.job).flatMap(j=>JOBS[j].skills).filter(id=>!SK[id].free&&id!=='bash'&&P.sk[id]>0).reverse();
 if(!(P.sk.bash>0))P.sk.bash=1;
 let over=ids.reduce((a,id)=>a+P.sk[id],P.sk.bash-1)-earned;
 for(const id of ids)if(over>0&&P.sk[id]===1){P.sk[id]=0;over--}
 for(const id of [...ids,'bash'])if(over>0){const c=Math.min(over,P.sk[id]-(id==='bash'?1:0));P.sk[id]-=c;over-=c}
 P.sp=Math.max(0,-over)}
function newSave(name,look){""")
R("にはスキル窓" if 0 else "新しいスキルはスキル窓（K）からキーやクイックスロットに置けます。","スキルポイントを3もらいました。スキル窓（K）で覚えたい技を選んで、キーやクイックスロットに置いてください。")

# ==== v064 不具合直し
R("playing=true;enterMap(MAPS[s.map]?s.map:'town',s.x||1100);buildTouchSkills();badges();drawFace();applyOpt();petLoad();","petLoad();playing=true;{let mp=MAPS[s.map]?s.map:'town',sx=s.x||1100;if(MAPS[mp].bossRoom){const ex=(BROOMS[mp]||BROOMS.golem).exit;mp=ex[0];sx=ex[1]}enterMap(mp,sx)}PET.x=P.x-40;PET.y=P.y;buildTouchSkills();badges();drawFace();applyOpt();")
R("  derive();p.hp=p.mhp;p.mp=p.mmp;\n","  derive();if(p.hp>0){p.hp=p.mhp;p.mp=p.mmp}\n")
R("function heal(a,quiet,over){const p=P,","function heal(a,quiet,over){if(P.hp<=0)return;const p=P,")
R("setTimeout(()=>$('dead').style.display='flex',900)","setTimeout(()=>{if(P.hp<=0)$('dead').style.display='flex'},900)")
R("function doRevive(){const p=P;if(p.hp>0)return;","function doRevive(){const p=P;if(p.hp>0){$('dead').style.display='none';return}p.pull=p.slam=null;p.flyT=0;p.knock=0;")
R(" if(m.dying||m.dead)return;\n const p=P;if(mult===0)"," if(m.dying||m.dead||!mobs.includes(m))return;\n const p=P;if(mult===0)")
R("const s=surf(pi);return" if 0 else "function doMelee(","const isLine=j=>lineage(P.job).includes(j);\nfunction doMelee(")
RA("p.job==='cleric'||p.job==='bishop'","isLine('bishop')")
R("(p.job==='thief'||p.job==='assassin')","isLine('thief')")
R("if(P.job==='entertainer')heal(5,1)","if(isLine('entertainer'))heal(5,1)")
R("if(doMove(id,s,lv))pushCast(id,q);return}","if(doMove(id,{...s,mp,dur:sk.dur},lv))pushCast(id,q);return}")
R("(frameN++%30===0)","(frameN%30===0)")
R("function frame(now){\n","function frame(now){\n requestAnimationFrame(frame);frameN++;\n")
i0=s.index("function frame(now){");j0=s.index("\n requestAnimationFrame(frame);\n",i0+60);s=s[:j0]+s[j0+len("\n requestAnimationFrame(frame);"):]
R("let last=performance.now(),saveT=0","addEventListener('pagehide',()=>{if(playing&&P)persist()});document.addEventListener('visibilitychange',()=>{if(document.hidden&&playing&&P)persist()});\nlet last=performance.now(),saveT=0")

# 戦闘バランス
R("mp=sk.mp?sk.mp+Math.floor((lv-1)/3):0;\n if(mp&&p.mp","mp=sk.mp?Math.round(sk.mp*(1+.01*(lv-1))):0;\n if(mp&&p.mp")
R("sk.mp+Math.floor((Math.max(1,lv)-1)/3)","Math.round(sk.mp*(1+.01*(Math.max(1,lv)-1)))")
R("Math.round((m.d.atk-p.def)*(.9+Math.random()*.2))","Math.round(m.d.atk*m.d.atk/(m.d.atk+p.def*1.1)*(.9+Math.random()*.2))")
R("settle(p);if(!b&&!p.ground)p.vy=-110;p.inv=Math.max(p.inv,.3);","settle(p);if(!b&&!p.ground)p.vy=-110;p.inv=Math.max(p.inv,.08);")
R("ts.length?Math.max(0,u-1):u+1","ts.length&&!s.norf?Math.max(0,u-1):u+1")
R("p.inv=Math.max(p.inv,.9);p.mvL=.4;","p.inv=Math.max(p.inv,.45);p.mvL=.4;")
R('p.actT=Math.min(.26,sk.cd*.8);','p.actT=Math.min(.24,sk.cd*.8);')
R('MOBS[k].hp*2.1)','MOBS[k].hp*3.2)')
# 薬
R("p.potT>0)return;\n if(!countItem(id))","p.potT>0)return;\n const pot=d.hp||d.mp,bossF=pot&&(M.bossRoom&&!bossClear||bossNear());if(pot&&p.potCd>0){if(pressed['it:'+id])popText(p.x,p.y-90,`薬はあと${Math.ceil(p.potCd)}秒`,'#ffd8a8',13);return}\n if(!countItem(id))")
R(" p.potT=.3;takeItem(id,1);"," p.potT=.3;if(bossF)p.potCd=10;takeItem(id,1);")
R("p.potT=Math.max(0,p.potT-dt);","p.potT=Math.max(0,p.potT-dt);p.potCd=Math.max(0,(p.potCd||0)-dt);if(p.potCd>0&&(M.bossRoom?bossClear:!bossNear()))p.potCd=0;")
R("&&p.hp>0&&p.potT<=0){","&&p.hp>0&&p.potT<=0&&!(p.potCd>0)){")
R("inner=icon({cat:'use',id:a.slice(3)},`<em>${countItem(a.slice(3))}</em>`);\n","inner=icon({cat:'use',id:a.slice(3)},`<em>${countItem(a.slice(3))}</em>`)+(USE[a.slice(3)].hp||USE[a.slice(3)].mp?'<i class=\"cd\" data-pcd=\"1\"></i>':'');\n")
R(" q.querySelectorAll('[data-cd]')"," q.querySelectorAll('[data-pcd]').forEach(d=>d.style.height=(p.potCd||0)*10+'%');\n q.querySelectorAll('[data-cd]')")
# 右クリックメニュー
R("""<button data-c="info">情報を見る</button><button data-c="close">閉じる</button>""","""<button data-c="info">情報を見る</button>""")
R(""" h+=`<button data-c="close">閉じる</button>`;m.innerHTML=h;"""," m.innerHTML=h;")
R("function closeAll(){","addEventListener('pointerdown',e=>{const m=$('ctx');if(m.style.display==='block'&&!m.contains(e.target))m.style.display='none'},{capture:true});\nfunction closeAll(){")

# ==== v065
R("const ST_N={atk:",open('gear.js',encoding='utf8').read()+"const ST_N={atk:")
R("(m.d.boss?1:.1))dropAt(m.x,m.y,makeItem(m.d.lv))","(m.d.boss?1:.1))dropAt(m.x,m.y,m.d.boss?makeCls(makeItem(m.d.lv),rollCls(m.d.lv,1)):dropGear(m.d.lv))")
R("const it=makeItem(m.d.lv,{slot:['wpn','body','head','ring','neck','shoes','cape','glove'][Math.floor(Math.random()*8)],lv:m.d.lv});","const it=makeCls(makeItem(m.d.lv,{slot:['wpn','body','head','ring','neck','shoes','cape','glove'][Math.floor(Math.random()*8)],lv:m.d.lv}),rollCls(m.d.lv,1));")
R("for(const o of it.opt||[])if(e[o.k]!=null)","for(const o of[...(it.opt||[]),...(it.cb||[])])if(e[o.k]!=null)")
R(" key=key||freeKey(it.slot);const old="," if(!canWear(it)){toast(JOBS[it.cls].name+(JOBS[it.cls].tier===1?'系':'')+'専用の装備です');return}\n key=key||freeKey(it.slot);const old=")
R("(p.lv<it.lv?' lo':'')","(p.lv<it.lv?' lo':'')+(canWear(it)?'':' nojob')")
R("'price','enh','lim'])if(it[k]!=null)o[k]=it[k];","'price','enh','lim','cls'])if(it[k]!=null)o[k]=it[k];if(it.cb)o.cb=it.cb.slice(0,3);")
R("if(Array.isArray(o.opt))it.opt=","if(JOBS[o.cls]&&JOBS[o.cls].tier>0&&JOBS[o.cls].tier<3){it.cls=o.cls;if(Array.isArray(o.cb))it.cb=o.cb.slice(0,3).filter(x=>x&&OPT_N[x.k]).map(x=>({k:x.k,v:Math.max(.1,Math.min(9999,+x.v||1))}))}if(Array.isArray(o.opt))it.opt=")
i0=s.index("  if(it.cat==='eq')return`<b style=\"color:${RAR[it.r].c}\">");j0=s.index("\n",i0);s=s[:i0]+"  if(it.cat==='eq')return k==='inv'?eqCompare(it):eqBox(it);"+s[j0:]
R("t.innerHTML=h;t.style.display='block';const r=t.getBoundingClientRect();","t.innerHTML=h;t.className=h.startsWith('<div class=\"cmp\"')?'wide':'';t.style.display='block';const r=t.getBoundingClientRect();")
R("Math.min(innerWidth-r.width-6,x+14)+'px';t.style.top=Math.min(innerHeight-r.height-6,y+14)+'px'}","Math.max(4,Math.min(innerWidth-r.width-6,x+14))+'px';t.style.top=Math.max(4,Math.min(innerHeight-r.height-6,y+14))+'px'}")
R("if(eq.head)v.hl=tierOf(eq.head.lv);return v}","if(eq.head){v.hl=tierOf(eq.head.lv);if(eq.head.cls)v.hj=lineOf(eq.head.cls)}return v}")
R("hl:ev.hl|0}}","hl:ev.hl|0,hj:ev.hj||''}}")
R("ev.hl=Math.max(0,Math.min(8,E.hl|0));","ev.hl=Math.max(0,Math.min(8,E.hl|0));if(['warrior','mage','archer','thief'].includes(E.hj))ev.hj=E.hj;")
#R("im=ICO.himg(n);if(im&&im.complete&&im.naturalWidth){const g=n<1?","hj=lk.hj,im=ICO.himg(n,hj);if(im&&im.complete&&im.naturalWidth){const g=hj==='mage'?[48,-4,.96,80]:hj==='archer'?[45,-6,.94,80]:hj==='thief'?[40,-4,.98,51.5]:hj==='warrior'?(n>5?[56,-10,.7,80]:[40,-4,.92,51.5]):n<1?")
# 飛び道具の追尾
R("function updateProjs(dt){\n for(const pr of projs){\n  pr.x+=pr.vx*dt;pr.dist+=Math.abs(pr.vx*dt);","""/* 前方の敵へ曲がる。上は少し、下は深くまで（投げる技はさらに深い） */
function homeProj(pr,dt){
 const v=pr.v0||(pr.v0=Math.abs(pr.vx)||700),deep=pr.sk.id==='throwknife'?460:340,up=150;let t=pr.tg;
 if(!t||t.dying||t.dead||pr.hit.has(t)||!mobs.includes(t)||(t.x-pr.x)*pr.dir<-20){t=null;let bs=1e9;for(const m of mobs){if(m.dying||m.dead||pr.hit.has(m))continue;const dx=(m.x-pr.x)*pr.dir,dy=m.y-m.d.h*.5-pr.y;if(dx<8||dx>pr.sk.r-pr.dist+40||dy>deep||dy<-up||Math.abs(dy)>dx*2.6+50)continue;const q=Math.hypot(dx,dy*1.35);if(q<bs){bs=q;t=m}}pr.tg=t}
 let vx=pr.dir*v,vy=0;if(t){const dx=Math.max(6,(t.x-pr.x)*pr.dir),dy=t.y-t.d.h*.5-pr.y,h=Math.hypot(dx,dy)||1;vx=pr.dir*v*Math.max(.3,dx/h);vy=v*dy/h}
 const k=Math.min(1,dt*22);pr.vx+=(vx-pr.vx)*k;pr.vy=(pr.vy||0)+(vy-(pr.vy||0))*k}
function updateProjs(dt){
 for(const pr of projs){
  homeProj(pr,dt);pr.x+=pr.vx*dt;pr.y+=pr.vy*dt;pr.dist+=Math.hypot(pr.vx,pr.vy)*dt;""")
RA("if(pr.dist>pr.sk.r){pr.done=1;continue}","if(pr.dist>pr.sk.r*1.25){pr.done=1;continue}")
R("drawProj(pr);cx.restore()}","if(pr.vy){cx.translate(pr.x,pr.y);cx.rotate(Math.atan2(pr.vy,Math.abs(pr.vx))*pr.dir);cx.translate(-pr.x,-pr.y)}drawProj(pr);cx.restore()}")
R("$('keys0').style.display=k==='T'?'block':'none';",'')
i0=s.index(' <div id="keys0">');j0=s.index("\n",i0);s=s[:i0]+s[j0+1:]

# 強化の窓
i0=s.index("function enhItem(){");j0=s.index("function afterEnh(it,msg)");s=s[:i0]+open('enh.js',encoding='utf8').read()+s[j0:]
R("  else if(dz==='trade')tradeAdd(tab,i);","  else if(dz==='trade')tradeAdd(tab,i);\n  else if(dz==='enh')enhPut(it);")
R("else if(src.dg==='eq'){if(dz==='inv'&&t.tab==='eq')","else if(src.dg==='eq'){if(dz==='enh')enhPut(P.eq[src.slot]);else if(dz==='inv'&&t.tab==='eq')")
R("let it=null;\n if(k==='inv')it=","let it=null;\n if(k==='enh'){const c=enhItem(),n=c&&(a==='next'?enhNext(c):c);return n?eqBox(n,a==='next'?((c.enh||0)<10?'強化した後':'上限解放した後'):'いまの装備'):''}\n if(k==='inv')it=")
R("it.lim>0?" if 0 else "const s=enhSel&&enhSel.tab===tab?a[enhSel.i]:null;","")
R("if(s)enhSel.i=a.indexOf(s);","")
# 持ち物の大きさを固定
R(""" <div class="grid">${arr.map((it,i)=>`<div class="cell ${it&&""",""" <div class="grid" style="height:${Math.min(6,Math.ceil(arr.length/6))*57-5}px">${arr.map((it,i)=>`<div class="cell ${it&&""")
R("""w.innerHTML=`<div class="tabs">${Object.keys(TABN)""","""const gsc=w.querySelector('.grid')&&w.dataset.last===tab?w.querySelector('.grid').scrollTop:0;w.dataset.last=tab;w.innerHTML=`<div class="ivw"><div class="tabs">${Object.keys(TABN)""")
R("""<small>${TABN[tab]}の枠：${arr.length} / ${SLOT_MAX}</small>""","""<small>枠 ${arr.length} / ${SLOT_MAX}</small>""")
R("""枠を6つ増やす（${slotCost(tab).toLocaleString()} G）</button>""","""＋6枠　${slotCost(tab).toLocaleString()} G</button>""")
i0=s.index(""" <p style="margin:8px 0 0;display:flex;justify-content:space-between;gap:8px"><span style="display:flex;gap:6px""");j0=s.index("</small>`;",i0)
s=s[:i0]+""" <div class="ivg"><b style="color:#ffe08a">${p.gold.toLocaleString()} G</b><button class="chip" id="gdrop" style="padding:2px 8px;font-size:12px">落とす</button></div>
 <small class="ivh">${isOpen('shop')?'右クリック・ダブルクリックで売る（数字は1個の売値）':'ダブルクリックで使う・装備。消費アイテムは「キー設定」のキーに置けます。窓の外へドラッグすると地面に置きます。'}</small></div>`;if(gsc)w.querySelector('.grid').scrollTop=gsc;"""+s[j0+len("</small>`;"):]

# ==== v066 持ち物の表示の切りかえ
i0=s.index("function renderInv(){");j0=s.index("/* 整理：同じ物をまとめ",i0);s=s[:i0]+open('inv.js',encoding='utf8').read()+s[j0:]
R("  else if(dz==='trade')tradeAdd(tab,i);\n","  else if(dz==='trade')tradeAdd(tab,i);\n  else if(dz==='invpg')invToPage(tab,i,+t.pg);\n")
R("Math.min(p.mmp,p.mp+Math.max(1,Math.round(p.mmp*(.04","Math.min(p.mmp,p.mp+Math.max(6,Math.round(p.mmp*(.04")

# ==== v068 必要経験値：Lv10で100体、そこから1レベルごとに+5体（同じLvの敵の数）。Lv9までは10体ずつ増える
R("function expNeed(lv){return Math.floor(8*Math.pow(lv,1.45)+10)}","const lvKills=lv=>5+lv*5;\nfunction expNeed(lv){return Math.round(lvKills(lv)*(4*Math.pow(lv,1.3)+2))}")
R("if(MOBS[k].boss)MOBS[k].hp=Math.round(MOBS[k].hp*3.2)","if(MOBS[k].boss){MOBS[k].hp=Math.round(MOBS[k].hp*3.2);MOBS[k].exp*=5}")
R("p.exp-expNeed(p.lv)*.08","p.exp-expNeed(p.lv)*.03")
R("function rwText(r){","/* 1回だけのクエストは、だいたい1レベル分の経験値にする */\nfor(const q of QUESTS)if(q.rw.exp)q.rw.exp=Math.max(q.rw.exp,Math.round(expNeed(q.lv)/10)*10);\nfunction rwText(r){")
R("経験値 '+r.exp","経験値 '+r.exp.toLocaleString()")

# ==== v070 転職するほど広く
R("if(JOBS[j].basic)JOBS[j].basic.id='b_'+j;","if(JOBS[j].basic)JOBS[j].basic.id=JOBS[j].basic.fxid||'b_'+j;")
R("const C=stage(x,y,d,{r,h,T,rem}),f=SFXD[id];","const C=stage(x,y,d,{r:r/(sk.fz||1),h,T,rem,z:sk.fz}),f=SFXD[id];")
R(" a(delay,life,fn){fx.push("," a(delay,life,fn){if(o.z&&o.z!==1){const f0=fn,z=o.z;fn=(k,t)=>{if(o.fs){f0(k,t);return}cx.save();cx.translate(x,y);cx.scale(z,z);cx.translate(-x,-y);f0(k,t);cx.restore()}}fx.push(")

R("function hitBox(sk){const p=P,x1=p.x+p.dir*sk.r;return{l:Math.min(p.x,x1)-10,r:Math.max(p.x,x1)+10,","""/* 当たる範囲。sk.bk＝背中側に出ているエフェクトの分。突進技は出た場所から着く場所まで全部 */
function hitBox(sk,x0){const p=P,X=x0??p.x,x1=X+p.dir*(x0!=null?sk.dist+sk.r*.5:sk.r),xb=X-p.dir*(sk.bk||0);return{l:Math.min(xb,x1)-10,r:Math.max(xb,x1)+10,""")
R("function doMelee(sk){\n const p=P,ts=mobsIn(hitBox(sk)).slice(0,sk.n);","function doMelee(sk,x0){\n const p=P,ts=mobsIn(hitBox(sk,x0)).slice(0,sk.n);")
R("p.knock=p.dir*s.dist*4.2;setTimeout(()=>doMelee(s),110)}","const x0=p.x,mp0=mapId;p.knock=p.dir*s.dist*4.2;setTimeout(()=>{if(mapId===mp0)doMelee(s,x0)},110)}")
RA("each(fn,n=8){","each(fn,n0){const n=12;")
R("comboHit(boxMobs(p.x-s.r,p.x+s.r,p.y-s.h,p.y+8,s.n),s,0);const C=stage","comboHit(boxMobs(p.x-s.r*1.15,p.x+s.r*1.15,p.y-s.h,p.y+8,s.n),s,0);const C=stage")
R("DR.vortex(X,Y-44,s.r*.62,q,'#9a7aff',.9,4)).b(X,Y-44,s.r*.6,","DR.vortex(X,Y-44,s.r*.9,q,'#9a7aff',.9,4)).b(X,Y-44,s.r*.8,")
RA("pr.y>m.y-m.d.h-10&&pr.y<m.y+4","pr.y>m.y-m.d.h-10-(pr.sk.pw||0)&&pr.y<m.y+4+(pr.sk.pw||0)")
RA("Math.abs(pr.x-m.x)<m.d.w/2+8","Math.abs(pr.x-m.x)<m.d.w/2+8+(pr.sk.pw||0)")

# ==== v071 職業体験
R("/* ===== クエスト ===== */",open('trial.js',encoding='utf8').read()+"/* ===== クエスト ===== */")
R("function persist(){\n if(!P)return;","function persist(){\n if(!P||TRIAL)return;")
R("function kill(m,remote){\n","function kill(m,remote){\n if(TRIAL){m.dying=1;m.dT=0;killFx(m);return}\n")
R("function gainExp(e){\n","function gainExp(e){\n if(TRIAL)return;\n")
R("function reviveSpot(){\n","function reviveSpot(){\n if(TRIAL)return['trial',700,'修練場'];\n")
R("function shareHit(m,d){if(!room||m.uid==null)return;","function shareHit(m,d){if(!room||TRIAL||m.uid==null)return;")
R("lv:P.lv,pt:PET.on||'',m" if 0 else "m:mapId,x:Math.round(P.x)","m:TRIAL?'trial_'+myPeer():mapId,x:Math.round(P.x)")
R("function tradeInvite(peer,o){","function tradeInvite(peer,o){if(TRIAL){toast('体験中は交換できません');return}")
R("function dropToGround(tab,i){","function dropToGround(tab,i){if(TRIAL)return;")
R(" enhw:{id:'wenh',"," trw:{id:'wtrial',t:'職業体験',x:.3,y:.05,r:()=>renderTrial()},\n enhw:{id:'wenh',")
R("""<button id="menh" data-a="enhw"><span>装備強化</span><kbd></kbd></button>""","""<button id="menh" data-a="enhw"><span>装備強化</span><kbd></kbd></button><button id="mtrial" data-a="trw"><span>職業体験</span><kbd></kbd></button>""")
R("$('menh').addEventListener('click',()=>toggleWin('enhw'));","$('menh').addEventListener('click',()=>toggleWin('enhw'));$('mtrial').addEventListener('click',()=>toggleWin('trw'));")
R("const ACTS={enhw:'装備強化',","const ACTS={enhw:'装備強化',trw:'職業体験',")
R(" questButtons(n,bs);\n"," questButtons(n,bs);\n if(offersOf(n).length){const tb=document.createElement('button');tb.textContent='技を体験する';tb.addEventListener('click',()=>{d.style.display='none';const o=offersOf(n);trSel=(o.find(([id,j])=>j.from===P.job)||o[0])[0];openWin('trw');renderTrial()});bs.append(tb)}\n")
R('<div id="dead">','<div id="trbar"></div>\n<div id="dead">')

R("function openTrade(peer){","function openTrade(peer){if(TRIAL){toast('体験中は交換できません');return}")
R("P.hp>0&&!m.d.boss&&m.atkT<=0","P.hp>0&&!m.d.boss&&!m.d.still&&m.atkT<=0")

# ==== v072 4次職・新系統・暁の大地
rd=lambda f:open(f,encoding='utf8').read()
RA("[0,2,10,18][JOBS[j].tier]","[0,2,10,18,26][JOBS[j].tier]")
R("const D={\n airstep:","const D={\n"+rd('icons4.js')+" airstep:")
R(" dummy:c=>{li(",rd('mobs4.js')+" dummy:c=>{li(")
R("const hitGap=",rd('fx4.js')+"const hitGap=")
R("for(const k in MOBS)if(MOBS[k].boss){MOBS[k].hp",rd('world4.js')+"for(const k in MOBS)if(MOBS[k].boss){MOBS[k].hp")
R("function dropAt(x,y,it){",rd('sys4.js')+"function dropAt(x,y,it){")
R("MAX_LV=200","MAX_LV=400")
R("const pw=1+.06*(lv-1),s={...sk","const pw=1+(sk.gr||.06)*(lv-1),s={...sk")
R(" const out=[],pw=1+.06*(lv-1);"," const out=[],pw=1+(sk.gr||.06)*(lv-1);")
R(" if(sk.t==='tele'){out.push("," if(sk.t==='guard'){out.push(`広さ ${sk.r*2}`,`時間 ${f1(4+lv*.15)}秒`,'中では受けるダメージ -40%','全体攻撃を完全に防ぐ');return out}\n if(sk.t==='summon'){out.push(`いる時間 ${sk.life}秒`,`${sk.per}秒ごとに攻撃`)}if(sk.ult)out.push('出している間は無敵 2.6秒');\n if(sk.t==='tele'){out.push(")
R("const STYPE={","const STYPE={summon:'召喚（自動で攻撃する）',guard:'仲間を守る技',")
R("const PNAME={","const PNAME={mg:['MPで受けるダメージ','%'],")
R("mpr:0,healP:0,kbr:0}","mpr:0,healP:0,kbr:0,mg:0}")
R(" pushCast(id);skFx("," if(sk.ult){p.god=2.6;p.inv=Math.max(p.inv,2.6)}\n pushCast(id);skFx(")
R(" else if(s.t==='move'){}"," else if(s.t==='move'){}\n else if(s.t==='summon')addSummon(id,sk,lv,p.x,p.y,p.dir);\n else if(s.t==='guard')addDome(p.x,p.y,lv);")
R("n=sk.hits||1;\n ts.forEach(m=>{for(let i=0;i<n;i++)setTimeout(()=>{damage(m,sk,sk.m,i);if(!i&&sk.freeze&&!m.d.boss)m.frz=sk.freeze},w0+i*hitGap(n)*1000)});","n=sk.hits||1,gp=sk.ult?84:hitGap(n)*1000,mp0=mapId;\n ts.forEach(m=>{for(let i=0;i<n;i++)setTimeout(()=>{if(mapId!==mp0)return;damage(m,sk,sk.m,i);if(!i&&sk.freeze&&!m.d.boss)m.frz=sk.freeze},(sk.ult?160:w0)+i*gp)});if(sk.ult)shake=.3;")
R("const l=Math.min(x,x+d*r)-10,q=Math.max(x,x+d*r)+10;","const xb=x-d*(sk.bk||0),l=Math.min(xb,x+d*r)-10,q=Math.max(xb,x+d*r)+10;")
R("if(!T.length)T=[.32,.6,.88].map(k=>({x:x+d*r*k,y,h:46}))","if(!T.length)T=(sk.ult?[-.8,-.5,-.22,.22,.5,.8]:[.32,.6,.88]).map(k=>({x:x+d*r*k,y,h:46}))")
R(" const p=P;if(p.inv>0||p.hp<=0)return;\n"," const p=P;if(p.inv>0||p.god>0||p.hp<=0)return;\n")
R(" const kbr=Math.min(.95,"," if(inDome(p.x,p.y))d=Math.max(1,Math.round(d*.6));{const mg=Math.min(.9,p.pas?.mg||0),q=Math.min(Math.floor(p.mp),Math.round(d*mg));if(q>0){p.mp-=q;d-=q;popText(p.x+34,p.y-70,'MP -'+q,'#8ac0ff',14)}}\n const kbr=Math.min(.95,")
R("p.inv=Math.max(0,p.inv-dt);","p.inv=Math.max(0,p.inv-dt);p.god=Math.max(0,(p.god||0)-dt);")
R(" m.aggro=Math.max(0,m.aggro-dt);\n"," m.aggro=Math.max(0,m.aggro-dt);wipeTick(m);\n") if s.count(" m.aggro=Math.max(0,m.aggro-dt);\n")==1 else R("  m.aggro=Math.max(0,m.aggro-dt);\n","  m.aggro=Math.max(0,m.aggro-dt);wipeTick(m);\n")
R(" const t=m.tel,l=Math.min(t.x0,t.x1),r=Math.max(t.x0,t.x1),p=P;"," if(m.tel.k==='wipe'){wipeHit(m);return}\n const t=m.tel,l=Math.min(t.x0,t.x1),r=Math.max(t.x0,t.x1),p=P;")
R(" const t=m.tel;if(!t)return;"," const t=m.tel;if(!t)return;if(t.k==='wipe'){drawWipe(m);return}")
R("function updateProjs(dt){\n","function updateProjs(dt){\n updateSums(dt);\n")
R("  if(PET.on)drawPet(","  drawDomes();drawSums();\n  if(PET.on)drawPet(")
R("  drawFx(dt);drawTexts(dt);cx.restore();","  drawFx(dt);drawTexts(dt);drawWipeHud();cx.restore();")
R("mapId=id;M=MAPS[id];bgm(id);mobs=[];","mapId=id;M=MAPS[id];SUMS=SUMS.filter(s=>!s.o&&!s.sk.fix);SUMS.forEach(s=>{s.x=x;s.y=M.ground});DOMES=[];bgm(id);mobs=[];")
R("if(r.m===mapId&&playing&&OPT.others&&OPT.fxOther>0)for(const c of cs){const seq=+c[0]||0;if(seq<=o.lastCast)continue;","if(r.m===mapId&&playing)for(const c of cs){const seq=+c[0]||0;if(seq<=o.lastCast)continue;if(SK[c[1]]&&SK[c[1]].t==='guard')addDome(+c[2]||0,+c[3]||0,10,o);if(!(OPT.others&&OPT.fxOther>0))continue;")
R(" if(sk.name)popText(x,y-104,sk.name,'#d8e0f0',13,.8);"," if(sk.name)popText(x,y-104,sk.name,'#d8e0f0',13,.8);if(sk.t==='summon')addSummon(id,sk,1,x,y,dir,o);")
R("const PET={s:null","Object.assign(PETS,PETS_NEW);\nconst PET={s:null")
R("p.mag=3+st.int*1.3+st.dex*.2+p.lv*.6+e.mag;","p.mag=3+st.int*1.3+st.dex*.2+p.lv*.6+e.mag;if(lineage(p.job).some(j=>JOBS[j].magbow)){const w=p.eq&&p.eq.wpn;if(w&&!w.mag)p.mag+=Math.round((w.atk||0)*eqMul(w))}")
R("it.cb=[{k:CMAIN[L],","it.cb=[{k:JOBS[cls].magbow?'int':CMAIN[L],")
R("  if(p.lv>=MAX_LV){p.exp=0;addLog(","  if(p.lv===200&&J.tier===3)addLog('','これまでの師匠に話しかけると、4次転職できます。暁の都アウロラへの道も開けました。',1);\n  if(p.lv>=MAX_LV){p.exp=0;addLog(")
R("(t>=3?'（準備中）':'')","(t>=5?'（準備中）':'')")
R("J.tier>=3?`今日からあなたは${J.name}。ここからが本当の旅よ。`:n.ok","J.tier===4?`今日からあなたは「${J.name}」。この世界で、いちばん高いところに立ったのです。`:J.tier===3?`今日からあなたは「${J.name}」。ここからが本当の旅です。`:n.ok")
R("town=reg?reg.maps[0]:'town'","town=reg?(reg.id==='dusk'?'aurora':reg.maps[0]):'town'")
R("const WORLD=[\n","const WORLD=[\n {id:'dawn',name:'暁の地',c:'#ff9a7a',x:4,y:2,maps:['aurora','moonshore','clockcity','icepalace','seahall','queenhall']},\n {id:'dusk',name:'果ての地',c:'#b08aff',x:70,y:2,maps:['starabyss','mirrorwood','thunderfield','voidgarden','genesis','voidthrone']},\n")
R("[185,'星王の']]","[185,'星王の'],[210,'月虹の'],[260,'暁星の'],[320,'天冥の'],[380,'創星の']]")
RA("[10,25,45,70,100,130,160,185]","[10,25,45,70,100,130,160,185,210,260,320,380]")
R("{m:'#8450d8',t:'#ffd85a',g:'#ff6af0',h:'#33206a'}]","{m:'#8450d8',t:'#ffd85a',g:'#ff6af0',h:'#33206a'},{m:'#8ae0e8',t:'#ff9ad0',g:'#fff0a0',h:'#3a5a8a'},{m:'#ff8a5a',t:'#ffe8a0',g:'#6ae0ff',h:'#7a2a4a'},{m:'#3a3a68',t:'#8af0d8',g:'#ff5a9a',h:'#1a1434'},{m:'#fffaf0',t:'#a88aff',g:'#ffd24a',h:'#4a3a9a'}]")
R("for(let n=0;n<9;n++)wimg(w,n);for(let n=0;n<9;n++)himg(n);","for(let n=0;n<13;n++)wimg(w,n);for(let n=0;n<13;n++)himg(n);")
R("const roomOfGate=","Object.assign(BROOMS,BR4);\nconst roomOfGate=")
RA("Math.max(0,Math.min(8,","Math.max(0,Math.min(12,")
for a,b in [("'覇星の']","'覇星の','月虹騎士の','暁の戦神の','天冥将の','創世の英雄の']"),("'星界の']","'星界の','月虹術師の','暁星の賢者の','天冥の魔導の','創世の叡智の']"),("'星射ちの']","'星射ちの','月虹弓の','暁鳥の','天冥の狩人の','創世の射手の']"),("'星隠れの']","'星隠れの','月虹影の','暁闇の','天冥の忍びの','創世の影の']")]:R(a,b)
R("entertainer:'夢遊園'}","entertainer:'夢遊園',majokko:'煌星',shoukan:'霊獣',karakuri:'機巧',kaitou:'月夜',makyu:'月森'}")
R("const QB=Object.fromEntries",rd('quest4.js')+"const QB=Object.fromEntries")
R("const TRLV={1:30,2:75,3:150};","const TRLV={1:30,2:75,3:150,4:300};")
R("l<=100?(lin[2]||lin[1]):(lin[3]||lin[2]||lin[1])","l<=100?(lin[2]||lin[1]):l<=200?(lin[3]||lin[2]||lin[1]):(lin[4]||lin[3])")
R("<span>▶</span><small>3次</small>${kids(j).map(btn).join('')}</div>","<span>▶</span><small>3次</small>${kids(j).map(btn).join('')}<span>▶</span><small>4次</small>${kids(j).flatMap(kids).map(btn).join('')}</div>")
R("TRIAL.job=job;closeAll();","TRIAL.job=job;SUMS=[];DOMES=[];closeAll();")
R("s=JSON.parse(t.snap);TRIAL=null;","s=JSON.parse(t.snap);TRIAL=null;SUMS=[];DOMES=[];")
R("const f=id==='jigenwatari',cc=f?'#b08aff':'#ff8a3a';","const f=id!=='honoato',cc=f?c:'#ff8a3a';")
R("DR.vortex(X,Y-44,s.r*.9,q,'#9a7aff',.9,4)).b(X,Y-44,s.r*.8,'#d0b8ff',w+.05,11).p({k:'shard',c:['#c8a8ff','#fff']","DR.vortex(X,Y-44,s.r*.9,q,c,.9,4)).b(X,Y-44,s.r*.8,tint(c,.35),w+.05,11).p({k:/leaf/.test(id)?'leaf':/moon/.test(id)?'moon':/light/.test(id)?'feather':'shard',c:[c,'#fff']")
R("mugenkage:'smoke'}[id]","mugenkage:'smoke',darkwalk:'smoke',dawnwing:'feather',houkiboshi:'star',waltz:'star',moonleap:'moon',phantomwalk:'heart',kamiayumi:'petal'}[id]")
RA("if(id==='amagake')C.a(","if(id==='amagake'||id==='dawnwing')C.a(")
R("if(id==='mugenkage'&&!i)","if(/mugenkage|darkwalk/.test(id)&&!i)")
R("if(k==='multi'){","if(k==='multi'){p.god=1.3;")
R("const M={estone:'crystal',","const M={"+rd('etc4.js')+"estone:'crystal',")
R("const ETCN={","const ETCN={"+rd('etcn4.js'))
R("const ETCC={","const ETCC={"+rd('etcc4.js'))
R("const PALN={",rd('theme4.js')+"const PALN={")
R("for(const k in PALN)if(MAPS[k]){","Object.assign(PALN,PAL4);Object.assign(MTH,MTH4);\nfor(const k in PALN)if(MAPS[k]){")

# v073 人の絵
R("cape:ev.cape||J.cape,wpn:","ol:lineage(job)[1]||'',ear:J.ear||0,gem:J.cape,cape:ev.cape||J.cape,wpn:")
R("function myLook(){return lookOf(P.job,P.look,eqVis(P.eq))}","function myLook(){const l=lookOf(P.job,P.look,eqVis(P.eq));l.at=P.actT;return l}")
R("npcs=(M.npcs||[]).map(","for(const k in NPCL)if(!NPCL[k].ol)NPCL[k].ol={sword:'warrior',hammer:'warrior',spear:'warrior',staff:'mage',rod:'mage',bow:'archer',dagger:'thief'}[NPCL[k].wpn]||'';\n npcs=(M.npcs||[]).map(")
# v073 奥義30秒・全体攻撃80秒・ボス8分
R("MOBS[k].exp*=5};","MOBS[k].exp*=5}\n"+open('bosshp.js',encoding='utf8').read())
R("制限時間：10分","制限時間：20分")
R("WCYC=32","WCYC=80")
R("myBD=0;bossT=600;","myBD=0;bossT=1200;")
# v074 薬のクールタイム5秒（HPとMPは別）・ペットの自動回復
R("const xi=(k,s)=>{if(!extra[k]){","const xi=(k,s,sw=3)=>{if(!extra[k]){")
R('stroke="${O}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round">${s}</svg>`);extra[k]=i}','stroke="${O}" stroke-width="${sw}" stroke-linejoin="round" stroke-linecap="round">${s}</svg>`);extra[k]=i}')
R("return{get,image,wimg,himg,","const thin=s=>s.replace(new RegExp(`stroke=\"${O}\" stroke-width=\"([\\\\d.]+)\"`,'g'),(m,w)=>`stroke=\"${O}\" stroke-width=\"${(w-2.4).toFixed(1)}\"`),wimgT=(w,n)=>W[w]?xi('t'+w+n,thin(W[w](T[n]||T[0],n)),1.8):null,himgT=(n,L)=>xi('th'+n+(L||''),thin((L&&J[L]?J[L].head:A.head)(T[n]||T[0],n,1)),1.8);\nreturn{get,image,wimg,himg,wimgT,himgT,")
R("p.potCd=Math.max(0,(p.potCd||0)-dt);if(p.potCd>0&&(M.bossRoom?bossClear:!bossNear()))p.potCd=0;","p.potCd=Math.max(0,(p.potCd||0)-dt);p.potCdM=Math.max(0,(p.potCdM||0)-dt);if((p.potCd>0||p.potCdM>0)&&(M.bossRoom?bossClear:!bossNear()))p.potCd=p.potCdM=0;")
R("if(PET.s.heal&&p.hp>0&&p.potT<=0&&!(p.potCd>0)){\n  if(PET.s.hp&&p.hp<p.mhp*PET.s.hpTh/100){if(countItem(PET.s.hp))useItemId(PET.s.hp);else petWarn('HP')}\n  else if(PET.s.mp&&p.mp<p.mmp*PET.s.mpTh/100){","if(PET.s.heal&&p.hp>0&&p.potT<=0){\n  if(PET.s.hp&&p.hp<p.mhp*PET.s.hpTh/100&&!(potWait(PET.s.hp)>0)){if(countItem(PET.s.hp))useItemId(PET.s.hp);else petWarn('HP')}\n  else if(PET.s.mp&&p.mp<p.mmp*PET.s.mpTh/100&&!(potWait(PET.s.mp)>0)){")
R("function petWarn(k){","/* ボス戦の薬：HPの薬とMPの薬は、それぞれ別に5秒待つ */\nconst POTCD=5,potWait=id=>{const d=USE[id]||{};return Math.max(d.hp?P.potCd||0:0,d.mp?P.potCdM||0:0)};\nfunction petWarn(k){")
R("if(pot&&p.potCd>0){if(pressed","if(pot&&potWait(id)>0){if(pressed")
R("`薬はあと${Math.ceil(p.potCd)}秒`","`薬はあと${Math.ceil(potWait(id))}秒`")
R("if(bossF)p.potCd=10;","if(bossF){if(d.hp)p.potCd=POTCD;if(d.mp)p.potCdM=POTCD}")
R('data-pcd="1"','data-pcd="${a.slice(3)}"')
R("d.style.height=(p.potCd||0)*10+'%'","d.style.height=potWait(d.dataset.pcd)/POTCD*100+'%'")
R(" セットした薬を使う</label>"," セットした薬を使う</label><p style=\"margin:-4px 0 10px;font-size:12px;opacity:.8\">下の%を下回ったら自動で飲みます。ボス戦では5秒待ってから次を飲みます（HPとMPは別々）。</p>")
# v075 ドット絵
R("function drawChibi(x,y,dir,pose,walkT,lk,alpha,imgKey){",open('doll4.js',encoding='utf8').read()+"function drawChibiV(x,y,dir,pose,walkT,lk,alpha,imgKey){") if s.count("function drawChibi(x,y,dir,pose,walkT,lk,alpha,imgKey){")==1 else None
R("ol:lineage(job)[1]||'',","ol:lineage(job)[1]||'',bd:lineage(job)[2]||lineage(job)[1]||'beginner',")
import re as _re
def _pt(a,b,n=None):
    global s;c=s.count(a);assert c and (n is None or c==n),(a,c);s=s.replace(a,b)
_pt("x.clearRect(0,0,200,200);swapCtx(x,()=>{x.save();x.translate(100,190);x.scale(2.2,2.2);","x.clearRect(0,0,300,200);swapCtx(x,()=>{x.save();x.translate(150,194);x.scale(2,2);")
_pt("x.translate(100,186);x.scale(2.1,2.1)","x.translate(96,190);x.scale(2,2)",1)
_pt("x.translate(100,262);x.scale(2.6,2.6)","x.translate(96,262);x.scale(2.4,2.4)",1)
_pt("x.translate(46,148);x.scale(1.9,1.9)","x.translate(47,171);x.scale(2,2)",1)
_pt("x.translate(100,205);x.scale(2.2,2.2)","x.translate(94,196);x.scale(2,2)",1)
_pt("x.translate(110,204);x.scale(2.3,2.3)","x.translate(104,206);x.scale(2,2)",1)
# v077 敵・背景・地面・服
R("function drawBG(){","function drawBGV(){")
R("function drawTitleBG(t){","function drawTitleBGV(t){")
R("else petBody(id,t,m);cx.restore()","else petDraw(id,t,m);cx.restore()")
_a=s.index("function mobShape(d,bob,m,white){");_b=s.index("\n",_a);s=s[:_a]+open('mobdata.js',encoding='utf8').read()+open('world5.js',encoding='utf8').read()+s[_b+1:]
R("return cache[key]=cvs(pw,ph,k,()=>{X=w/100;","return cache[key]=dcvs(pw,ph,1,()=>{X=w/100;")
R("x.globalCompositeOperation='source-in';x.fillStyle='#fff';x.fillRect(0,0,c.width,c.height);c.lw=s.lw","x.globalCompositeOperation='source-in';x.fillStyle='#fff';x.fillRect(0,0,c.width,c.height);c.lw=s.lw")
R("const ground=cvs(gw,gh+12,RS(),","const ground=dcvs(gw,gh+12,1,")
R("cvs(p.w+32,72,RS(),","dcvs(p.w+32,72,1,")
R("return decoC[key]=cvs(200,190,1.5,","return decoC[key]=dcvs(200,190,1,")
R("return houseC[key]=cvs(W,H,1.6,","return houseC[key]=dcvs(W,H,1,")
R("const T=terrain(),x0=cam.x-120,x1=cam.x+VW+120;","const T=terrain(),x0=cam.x-120,x1=cam.x+VW+120;cx.imageSmoothingEnabled=false;")
R("cs_dummy","cs_dummy") if "cs_dummy" in s else None
R("hs:look.hs|0,fc:look.fc|0,leg:","hs:look.hs|0,fc:look.fc|0,cs:look.cs|0,leg:")
R("salLook={...P.look,hs:P.look.hs|0,","salLook={...P.look,cs:P.look.cs|0,hs:P.look.hs|0,")
R("['hair','hs','fc','skin'].some(","['hair','hs','fc','skin','cs'].some(")
R("${row('hs','髪型',HSTYLES)}","${row('cs','服の形',WEARS)}${row('hs','髪型',HSTYLES)}")
RA("n=k==='hs'?HSTYLES.length:FACES.length;","n=k==='hs'?HSTYLES.length:k==='cs'?WEARS.length:FACES.length;")
R("hs:L.hs,fc:L.fc,skin:L.skin}","hs:L.hs,fc:L.fc,cs:L.cs,skin:L.skin}")
R("lk:{s:P.look.hs|0,","lk:{w:P.look.cs|0,s:P.look.hs|0,")
R("fc:Math.max(0,Math.min(FACES.length-1,L.f|0)),skin:SKINS[L.k|0]","fc:Math.max(0,Math.min(FACES.length-1,L.f|0)),cs:Math.max(0,Math.min(WEARS.length-1,L.w|0)),skin:SKINS[L.k|0]")
R("'#d0503a','#4a7ad0'];","'#d0503a','#4a7ad0','#e8a0b8','#a88a78','#8ac8b8','#8a86a8','#b8c4e0'];")
R("HSTYLES=['ショート','ボブ','ロング','ツンツン','ツインテール','ポニーテール','ふわパーマ','おだんご']","HSTYLES=['マッシュショート','外ハネボブ','ストレートロング','無造作ヘア','ゆるツイン','ポニーテール','ふわふわパーマ','ルーズおだんご','ウェーブロング','ハーフアップ','ウルフカット','センター分け']")
# v079 粒と画面効果
R("function drawFxItem(f){",open('post.js',encoding='utf8').read()+"function drawFxItem(f){")
R("function drawFx(dt){","function drawFx(dt){const _m=cx,_u=fx.length||projs.length||PTC.n;if(_u)cx=BLM.begin();try{drawFxL(dt)}finally{cx=_m}if(_u)BLM.end();drawLoot()}\nfunction drawFxL(dt){")
R("drawProj(pr);cx.restore()}\n for(const c of drops)","drawProj(pr);cx.restore();if(OPT.ptc&&Math.random()<dt*70)PTC.emit({x:pr.x-pr.dir*8,y:pr.y,n:1.6,c:pr.sk.ic||'#ffe0a0',v:[10,50],l:.45,g:20,ty:pr.sk.poison?1:0,rem:pr.o})}\n PTC.draw(dt)}\nfunction drawLoot(){\n for(const c of drops)")
R("fl(c,a=.28,dl=0,l=.3){if(rem)return C;return C.a(dl,l,k=>DR.flash(k,c,a))},","fl(c,a=.28,dl=0,l=.3){if(rem)return C;return C.a(dl,l,k=>{const g=cx.globalAlpha;BLM.fl.push(()=>{cx.save();cx.globalAlpha=g;DR.flash(k,c,a*(OPT.post>0?.7:1));cx.restore()})})},")
R("quake(v=.2,dl=0){if(!rem)setTimeout(()=>shake=Math.max(shake,v),dl*1000);return C}","quake(v=.2,dl=0){if(!rem)setTimeout(()=>{shake=Math.max(shake,v);if(v>=.18){POST.wave(x+d*(C.r>300?0:C.r*.5),y-40,Math.min(1.4,.35+v*1.5));POST.chroma(v*.012)}if(v>=.4)POST.zoom(x,y-50,Math.min(.22,v*.24))},dl*1000);return C}")
R("b(bx,by,r,c,dl=0,n=9,l=.3){const q=Math.random()*6;","b(bx,by,r,c,dl=0,n=9,l=.3){const q=Math.random()*6;PTC.emit({x:bx,y:by,n:6+r*.22,c,v:[r*1.6,r*6],l:.5,g:260,dl,rem});")
R("sh(bx,by,r,c,dl=0,l=.45,w=8){","sh(bx,by,r,c,dl=0,l=.45,w=8){PTC.emit({x:bx,y:by-4,n:4+r*.05,w:r*.7,c,a:[-2.7,-.45],v:[60,190],l:.5,g:320,dl,s:1.6,rem});")
R("pil(bx,by,w,h,c,dl=0,l=.55){","pil(bx,by,w,h,c,dl=0,l=.55){PTC.emit({x:bx,y:by-h*.25,w:w*.8,h:h*.5,n:10+w*.12,c,a:[-1.75,-1.4],v:[80,h*1.3],l:l+.35,g:-60,dr:1.2,dl,st:l*.5,ty:1,rem});")
R("bol(bx,by,h,c,dl=0,l=.38){","bol(bx,by,h,c,dl=0,l=.38){PTC.emit({x:bx,y:by-8,n:16,c,a:[-2.9,-.25],v:[120,420],l:.45,g:700,dl,rem});")
R("ln(a,b,e,f,c,w,dl=0,l=.3){","ln(a,b,e,f,c,w,dl=0,l=.3){for(let i=0;i<8;i++){const u=i/7;PTC.emit({x:a+(e-a)*u,y:b+(f-b)*u,h:w*.6,n:2,c,v:[10,70],l:.5,g:30,dl:dl+u*.05,s:1.6,rem})}")
R("sw(c,rots=[0],o2={}){rots.forEach((q,i)=>","sw(c,rots=[0],o2={}){rots.forEach((q,i)=>{const cc=Array.isArray(c)?c[i%c.length]:c,R=(o2.r||C.r*.57),fx1=x+d*(o2.dx??C.r*.44),fy=y-(o2.dy??36),dd=o2.alt&&i%2?-d:d;for(let j=0;j<7;j++){const an=-1.9+j*.5,X=Math.cos(an)*R,Y=Math.sin(an)*R*(o2.sq||.72),ca=Math.cos(q),sa=Math.sin(q),ta=Math.atan2(Math.cos(an)*.72,-Math.sin(an));PTC.emit({x:fx1+(X*ca-Y*sa)*dd,y:fy+X*sa+Y*ca,n:2.2,c:cc,a:dd>0?[ta+q-.35,ta+q+.35]:[Math.PI-ta-q-.35,Math.PI-ta-q+.35],v:[60,230],l:.42,g:120,s:1.8,dl:(o2.gap||.09)*i+j*.014,rem})}")
R("Array.isArray(c)?c[i%c.length]:c,o2.w||1,o2.sq||.72)));return C}","cc,o2.w||1,o2.sq||.72))});return C}")
R("const ult=(C,sky,c,fn)=>{C.fl(","const ult=(C,sky,c,fn)=>{if(!C.rem){POST.zoom(C.x,C.y-50,.1);POST.wave(C.x,C.y-50,1.1,0,.8);POST.wave(C.x,C.y-50,1.5,1.45,.9)}for(let i=0;i<5;i++)PTC.emit({x:C.x,y:C.y-60,w:900,h:420,n:22,c,a:[-1.8,-1.35],v:[30,150],l:1.1,g:-50,dr:.8,ty:i%2?2:1,dl:i*.3,st:.3,rem:C.rem});C.fl(")
R("c=cr?'#ff8ae0':(sk&&sk.ic)||'#ffe0a0';C.b(","c=cr?'#ff8ae0':(sk&&sk.ic)||'#ffe0a0',hd=P&&m.x<P.x?Math.PI:0;PTC.emit({x,y,n:cr?22:9,c,a:[hd-.75,hd+.75],v:[90,cr?460:300],l:cr?.6:.42,g:380,s:cr?2.4:1.8});if(cr){PTC.emit({x,y,n:4,c:'#ffd0f4',v:[20,110],l:.6,g:0,ty:2})}C.b(")
R("$('onc').textContent=cnt;","POST.run(dt);$('onc').textContent=cnt;")
R(" <div><b>エフェクトの濃さ</b>"," <div><b>光の粒</b>${seg('ptc',[[1.6,'多い'],[1,'ふつう'],[.4,'少ない'],[0,'なし']])}</div>\n  <div><b>画面効果</b><small>　光のにじみ・衝撃のゆがみ・集中ブラー</small>${seg('post',[[2,'強い'],[1,'ふつう'],[0,'なし']])}</div>\n  <div><b>エフェクトの濃さ</b>")
R("OPT[k]=k==='hq'?+b.dataset.v:b.dataset.v;","OPT[k]=/^(hq|ptc|post)$/.test(k)?+b.dataset.v:b.dataset.v;")
# 動きのちらつき
R("cx.translate(-Math.round(cam.x)+sh,-Math.round(cam.y)+sh*.5);","cx.translate(-Math.round(cam.x*S)/S+sh,-Math.round(cam.y*S)/S+sh*.5);")
R("cx.save();cx.translate(m.x+ox,m.y);cx.globalAlpha=al;","cx.save();cx.translate(Math.round((m.x+ox)*S)/S,Math.round(m.y*S)/S);cx.globalAlpha=al;")
R("`<div class=\"sw\"><span>${lab}</span>${arr.map(c=>`<button data-s=","`<div class=\"sw\" style=\"flex-wrap:wrap;max-width:330px\"><span>${lab}</span>${arr.map(c=>`<button data-s=")
# v080 武器と帽子
R(" if(it.cat==='eq')s=it.cls&&"," if(it.cat==='eq'&&(it.slot==='head'||it.slot==='wpn'&&W[it.w]))s=it.slot==='wpn'?DOT.icon('w',it.w,tierOf(it.lv||1)):DOT.icon('h',it.cls&&JOBS[it.cls]?lineOf(it.cls):'',tierOf(it.lv||1));\n else if(it.cat==='eq')s=it.cls&&")
R("return{get,image,wimg,himg,wimgT,himgT,T,M,W,A,U,skill:SKI};","return{get,image,wimg:(w,n)=>W[w]?DOT.wcv(w,n):null,himg,wimgT,himgT,T,M,W,A,U,skill:SKI};")
R("for(const w in W)for(let n=0;n<13;n++)wimg(w,n);for(let n=0;n<13;n++)himg(n);","")
# v081 BGMのない地図は近い雰囲気の曲
R("const el=new Audio('audio/'+BGM[k]+'.mp3');","const el=new Audio('audio/'+(BGM[k]||bgmLike(k))+'.mp3');")
R("function bgm(k){","function bgmLike(k){const m=MAPS[k];if(/town/.test(k)||m&&m.npcs&&m.npcs.length>2)return'town';if(/forest|wood|garden|highland|lakeside|shore|field2/.test(k))return'forest';if(/hall|throne|genesis|colosseum|golem|abyss|volcano|fort|palace|nest|tower/.test(k))return'field2';return'field1'}\nfunction bgm(k){")
# v082 残りの装備アイコン
R("\n else if(it.cat==='eq')s=it.cls&&","\n else if(it.cat==='eq'&&it.slot!=='wpn')s=DOT.icon('e',it.slot,tierOf(it.lv||1),it.cls||'');\n else if(it.cat==='eq')s=it.cls&&")
# 雑魚のHPを半分
_a=s.index("const BOSSHP={");_b=s.index("\n",_a)
s=s[:_b+1]+"for(const k in MOBS){const d=MOBS[k];if(!d.boss&&!/^(sm_|dummy)/.test(k)&&d.hp<1e8)d.hp=Math.max(1,Math.round(d.hp*.5))}/* v082 雑魚のHPを半分に */\n"+s[_b+1:]
# v083 必要な経験値を3分の1
R("function expNeed(lv){return Math.round(lvKills(lv)*(4*Math.pow(lv,1.3)+2))}","function expNeed(lv){return Math.max(1,Math.round(lvKills(lv)*(4*Math.pow(lv,1.3)+2)/3))}")
R("p.exp+=e;slog(`経験値を獲得しました","p.exp+=e;if(e)slog(`経験値を獲得しました")
R("buildTouchSkills();badges();drawFace();applyOpt();","buildTouchSkills();badges();drawFace();applyOpt();if(P.lv<MAX_LV&&P.exp>=expNeed(P.lv))setTimeout(()=>gainExp(0),600);")
R("g:Math.round((200+it.lv*60)*(1+e*.5)/10)*10}}","g:Math.max(1,Math.round((200+it.lv*60)*(1+e*.5)/20))}}")
R("const lvKills=lv=>5+lv*5;","const lvKills=lv=>5+lv*2;")
R("g:Math.round((1000+it.lv*120)*(1+l*.25)/100)*100}}","g:Math.max(1,Math.round((1000+it.lv*120)*(1+l*.25)/100)*10)}}")
# v085 ワールドマップ
_js=open('wmap5.js',encoding='utf8').read().replace('__N__',open('wmN.json').read())
_a=s.index("/* ワールドマップ：真ん中にルミナの町");_b=s.index("function warpTo(m){",_a);s=s[:_a]+_js+s[_b:]
R("function closeWin(a){","function closeWin(a){if(a==='wmapw')WMS.fresh=1;")
R("openWin('wmapw');toast('行きたい場所をダブルクリック')","closeWin('wmapw');WMS.full=1;openWin('wmapw');toast('行きたい場所を選んで「ここへ飛ぶ」（ダブルクリックでも飛べます）')")
_i=s.index('<script>\n');s=s[:_i]+'<style>\n'+open('wmap5.css',encoding='utf8').read()+'</style>\n'+s[_i:]
# v086 Esc
R('<meta charset="utf-8">\n','<meta charset="utf-8">\n<script data-esc>(()=>{let t=0;const h=e=>{if(e.key!=="Escape"&&e.code!=="Escape")return;if(e.isComposing||e.keyCode===229)return;e.preventDefault();e.stopImmediatePropagation();if(e.type!=="keydown")return;t=performance.now();if(!e.repeat&&window.__esc)window.__esc()};for(const k of["keydown","keypress","keyup"])window.addEventListener(k,h,true);window.addEventListener("blur",()=>{if(performance.now()-t<400)setTimeout(()=>window.focus(),0)});document.addEventListener("fullscreenchange",()=>{const k=navigator.keyboard;try{if(document.fullscreenElement){if(k&&k.lock)k.lock(["Escape"]).catch(()=>{})}else if(k&&k.unlock)k.unlock()}catch(_){}})})()</script>\n')
_a=s.index(" if(e.code==='Escape'){if(menuOpen())");_b=s.index("\n",_a);s=s[:_a]+s[_b+1:]
R("let menuCat='char';","let menuCat='char';\n"+open('esc5.js',encoding='utf8').read())
R("Escape:'閉じる'","Escape:'閉じる・戻る'")
# v086 投げる技・飛び道具の上下の範囲をおさえる
R("deep=pr.sk.id==='throwknife'?460:340,up=150;","deep=200,up=90;")
R("Math.abs(dy)>dx*2.6+50)continue;","Math.abs(dy)>dx*1.1+40)continue;")
R("上は少し、下は深くまで（投げる技はさらに深い）","上は少し、下は1段ぶんまで。急な角度では曲がらない")
R("前の敵を追いかけ、下の段の敵まで届く。","前の敵を追いかけ、1つ下の段の敵まで届く。")
R("b.addEventListener('click',()=>scr(b.dataset.back))","b.addEventListener('click',e=>{e.stopPropagation();scr(b.dataset.back)})")
# v087 職業の火力
R('let drops=[],P=null',open('jobf.js',encoding='utf8').read()+'let drops=[],P=null')
# v088 リミットストーンの必要数
R('return{st:1+l,g:Math.max(1','return{st:1+Math.floor(l/4),g:Math.max(1')
R("pot:{name:'ポーション',hp:30,price:300,","pot:{name:'ポーション',hp:30,price:100,")
R("mpot:{name:'マナポーション',mp:30,price:300,","mpot:{name:'マナポーション',mp:30,price:100,")
# v089 リミットストーンのドロップ1.5倍
R("id:'lstone',n:1+Math.floor(m.d.lv/50)}","id:'lstone',n:Math.ceil((1+Math.floor(m.d.lv/50))*1.5)}")
# v089 石の説明・売れないように
R("function sellPrice(it){","""/* 強化に使う石：説明と、店で売れないようにする印 */
const STONES={
 estone:{tag:'装備強化に使う石',use:'メニューの「装備強化」で装備を強くするのに使う。1回ごとに能力が5%ずつ上がり、+10まで必ず成功する。',get:'敵の素材を右クリック →「分解する」'},
 lstone:{tag:'上限解放に使う石（貴重）',use:'強化が+10になった装備の上限を解放するのに使う。1回ごとに能力が10%ずつ上がり、+10まで。上がるほど失敗しやすくなり、失敗しても使った石は戻らない。',get:'ボスを倒す、またはボスの素材を分解する'}};
const isStone=it=>!!(it&&it.cat==='etc'&&STONES[it.id]);
function stoneTip(it){const s=STONES[it.id];return`<b style="color:${ETCC[it.id]}">${esc(itName(it))}</b><br><span class="tk">${s.tag}</span><br><b>使い道：</b>${s.use}<br><b>手に入れ方：</b>${s.get}<br><span style="color:#ffd86a">売り物ではありません（店では売れません）</span><br><small>${it.n.toLocaleString()}個持っている</small>`}
function sellPrice(it){""")
R("function sell(tab,i,qty){\n const it=P.pouch[tab][i];if(!it)return;","function sell(tab,i,qty){\n const it=P.pouch[tab][i];if(!it)return;if(isStone(it)){toast('装備強化に使う石なので売れません');return}")
R("function sellAsk(tab,i){\n const it=P.pouch[tab][i];if(!it)return;","function sellAsk(tab,i){\n const it=P.pouch[tab][i];if(!it)return;if(isStone(it)){sell(tab,i,1);return}")
R("""`<b class="pr">${sellPrice(it).toLocaleString()}</b>`""","""`<b class="pr">${isStone(it)?'強化用':sellPrice(it).toLocaleString()}</b>`""")
R("  {const src=Object.keys(MOBS).find(k=>it.id===k||itName(it)===ETCN[k]);return`","  if(isStone(it))return stoneTip(it);\n  {const src=Object.keys(MOBS).find(k=>it.id===k||itName(it)===ETCN[k]);return`")
R("集めてクエストに使ったり、道具屋で売ったりできる。","${src?`右クリック →「分解する」で、装備を強くする<b>強化石</b>${MOBS[src].boss?'と<b>リミットストーン</b>':''}になる。<br>`:''}クエストに使ったり、道具屋で売ったりもできる。")
R("""h+=`<button data-c="dis">分解する</button>`;""","""h+=`<button data-c="dis">分解する</button>`;if(isStone(it))h+=`<button data-c="oenh">装備強化を開く</button>`;""")
R("if(c==='dis')disAsk(tab,i);else ","if(c==='dis')disAsk(tab,i);else if(c==='oenh')openWin('enhw');else ")
s=s.replace("<b>使い道：</b>","<b style=\"font-size:inherit;color:#9fe0b0\">使い道：</b>").replace("<b>手に入れ方：</b>","<b style=\"font-size:inherit;color:#9fe0b0\">手に入れ方：</b>").replace("装備を強くする<b>強化石</b>","装備を強くする<b style=\"font-size:inherit\">強化石</b>").replace("'と<b>リミットストーン</b>'","'と<b style=\"font-size:inherit\">リミットストーン</b>'")
R("m.innerHTML=h;m.style.display='block';m.style.left=Math.min(innerWidth-190,e.clientX)","hideTip();m.innerHTML=h;m.style.display='block';m.style.left=Math.min(innerWidth-190,e.clientX)")
# v090 雑魚の数2倍
R("M.spawns.forEach(([t,pi,n])=>{for(let i=0;i<n;i++)","M.spawns.forEach(([t,pi,n])=>{if(!MOBS[t].boss&&t!=='dummy'&&M!==MAPS.trial)n*=MOB_X;for(let i=0;i<n;i++)")
R('function spawnMob(type,pi){','const MOB_X=2; // 雑魚の湧く数（倍）\nfunction spawnMob(type,pi){')
# v091 スキルポイントを次数ごとに分ける
_a=s.index("/* 使えるポイント＝Lv11から3ずつ");_b=s.index("function newSave(name,look){",_a)
s=s[:_a]+"""/* スキルポイントは次数ごとに別。そのレベル帯で上がった分は、その次数の技にだけ使える。
   Lv11〜50→1次、51〜100→2次、101〜200→3次、201〜→4次（1レベルに3）。転職した時に SP_JOB の分をもらう */
const SP_BAND=[null,[10,50],[50,100],[100,200],[200,1e9]],SP_JOB=[0,20,15,20,3];
const spEarn=(t,lv,jt)=>{const b=SP_BAND[t];return b?3*Math.max(0,Math.min(lv,b[1])-b[0])+(jt>=t?SP_JOB[t]:0):0};
/* 残りを次数ごとに計算し直す。使いすぎの分は後ろの技から戻す */
function fixSp(){
 if(!(P.sk.bash>0))P.sk.bash=1;P.sps={};P.sp=0;const jt=JOBS[P.job].tier;
 for(const j of lineage(P.job)){const t=JOBS[j].tier;if(!t)continue;const ids=JOBS[j].skills.filter(id=>!SK[id].free),used=()=>ids.reduce((a,id)=>a+(P.sk[id]||0),0),all=spEarn(t,P.lv,jt);
  let over=used()-all;for(const id of ids.slice().reverse())if(over>0&&P.sk[id]>0){const c=Math.min(over,P.sk[id]);P.sk[id]-=c;over-=c}
  const room=ids.reduce((a,id)=>a+(SK[id].max||20)-(P.sk[id]||0),0);P.sps[t]=Math.max(0,Math.min(all-used(),room));P.sp+=P.sps[t]}}
"""+s[_b:]
R("if(p.lv>10)p.sp+=3;","if(p.lv>10)fixSp();")
R("P.sk[k]=SK[k].max;P.sp=0;","P.sk[k]=SK[k].max;P.sp=0;P.sps={};")
R("const ROMAN=['0','I','II','III','IV','V','VI','VII','VIII'];","const ROMAN=['0次','1次','2次','3次','4次','5次'];")
R("${r}${j?'':'🔒'}</button>`","${r}${j?(p.sps[t]?`<em class=\"spn\">${p.sps[t]}</em>`:''):'🔒'}</button>`")
R("const tab=w.dataset.tab,J=JOBS[tab];\n const tabs=ROMAN","const tab=w.dataset.tab,J=JOBS[tab],pt=p.sps[J.tier]||0;\n const tabs=ROMAN")
R("${p.sp&&lv<mx?'':'disabled'} aria-label","${pt&&lv<mx&&!s.free?'':'disabled'} aria-label")
R("<span class=\"spv\">SKILL POINT <b>${p.sp}</b></span>","${J.tier?`<span class=\"spv\">${J.tier}次スキルポイント <b>${pt}</b></span>`:''}")
R("パッシブは覚えるだけで常に効きます。マウスを乗せると説明が出ます。","パッシブは覚えるだけで常に効きます。スキルポイントは次数ごとに別で、ほかの次数の技には使えません。")
R("const id=b.dataset.sk;if(P.sp>0&&(P.sk[id]||0)<(SK[id].max||20)){P.sp--;P.sk[id]=(P.sk[id]||0)+1;","const id=b.dataset.sk;if((P.sps[JOBS[tab].tier]||0)>0&&JOBS[tab].skills.includes(id)&&!SK[id].free&&(P.sk[id]||0)<(SK[id].max||20)){P.sk[id]=(P.sk[id]||0)+1;fixSp();")
R("になった！ スキルポイントを3もらいました。","になった！ ${J.tier}次スキルポイントを${P.sps[J.tier]}もらいました。")
_i=s.index('<script>\n');s=s[:_i]+'<style>.spn{font-style:normal;font-size:10px;font-weight:800;line-height:15px;min-width:15px;padding:0 4px;box-sizing:border-box;border-radius:8px;background:#e8473a;color:#fff;margin-left:4px;display:inline-block}</style>\n'+s[_i:]
# v092 範囲と移動のインフレをおさえる
R('let drops=[],P=null',open('range92.js',encoding='utf8').read()+'let drops=[],P=null')
R("const D=s.dist+lv*6;","const D=s.dist+lv*3;")
R("D=s.dist+lv*3;let x=Math.max(20","D=s.dist+lv*1.5;let x=Math.max(20")
R("const D=s.dist+lv*4;","const D=s.dist+lv*2;")
R("sk.mv==='rush'?lv*6:sk.mv==='flash'?lv*3:sk.mv==='warp'?lv*4:0","sk.mv==='rush'?lv*3:sk.mv==='flash'?lv*1.5:sk.mv==='warp'?lv*2:0")
R("dist=150+lv*22,from","dist=150+lv*5,from")
R("${150+lv*22}","${150+lv*5}")
# v093 セーブの引っ越し
R('<button class="sub" id="sdel">キャラを消す</button>','<button class="sub" id="sdel">キャラを消す</button><button class="sub" id="smove">セーブの引っ越し</button>')
R(' <div class="scr" id="scrM">',""" <div class="scr" id="scrX">
  <h2>セーブの引っ越し</h2>
  <div class="mvb"><b>1. 今のブラウザから書き出す</b><small>作っているキャラ全部が入った文字を作ります。引っ越し先で下の枠に貼ってください。</small><button id="xout">書き出してコピー</button></div>
  <div class="mvb"><b>2. 別の場所で読み込む</b><small>書き出した文字を貼って「読み込む」を押します。今いるキャラは消えません（キャラは全部で6人まで）。</small><textarea id="xtx" rows="4" spellcheck="false" aria-label="書き出した文字"></textarea><button id="xin">読み込む</button></div>
  <p id="xmsg" role="status"></p>
  <div class="tb"><button class="sub" data-back="S">もどる</button></div>
 </div>
 <div class="scr" id="scrM">""")
R("$('snew').addEventListener('click',()=>scr('M'));","$('snew').addEventListener('click',()=>scr('M'));\n"+open('move93.js',encoding='utf8').read())
_i=s.index('<script>\n');s=s[:_i]+'<style>.mvb{display:grid;gap:8px;width:min(520px,90vw);margin:0 auto 12px;padding:12px 14px;background:rgba(8,18,30,.78);border:1px solid #4f7f88;border-radius:10px;text-align:left;color:#e8f0f0;box-sizing:border-box}.mvb b{color:#ffe08a}.mvb small{color:#c8d8d8;line-height:1.6}.mvb textarea{width:100%;box-sizing:border-box;background:#0c1a26;color:#fff;border:1px solid #4a6a8a;border-radius:7px;padding:8px;font:12px/1.4 monospace;resize:vertical;user-select:text;-webkit-user-select:text}.mvb button{justify-self:start;font-weight:800;padding:8px 18px;border-radius:8px;border:1px solid #fff0c0;background:linear-gradient(#ffdc8a,#e0a038);color:#2c1a08}#xmsg{min-height:1.6em;color:#ffe08a;font-weight:800;text-align:center;margin:0 0 8px;text-shadow:0 1px 3px #000}</style>\n'+s[_i:]
# v094 エアステップの慣性：着地まで勢いを保つ
R("const want=((R?1:0)-(L?1:0))*SPD;if(want)p.vx+=(want-p.vx)*Math.min(1,dt*5)}}","const want=((R?1:0)-(L?1:0))*SPD;if(Math.abs(p.vx)>SPD&&want*p.vx>=0)p.vx*=Math.max(0,1-dt*.1);else if(want)p.vx+=(want-p.vx)*Math.min(1,dt*5)}}")
R("p.vx=d*(520+lv*40);p.vy=Math.min(p.vy,-190);p.dj=1;p.airT=.4;","p.vx=d*(460+lv*40);p.vy=Math.min(p.vy,-270);p.dj=2;p.airT=.12;")
R("p.vy=Math.min(p.vy+GRAV*dt,1100);p.y+=p.vy*dt;if(p.vy>0){const ly","p.vy=Math.min(p.vy+GRAV*(p.dj===2&&Math.abs(p.vx)>SPD?.68:1)*dt,1100);p.y+=p.vy*dt;if(p.vy>0){const ly")
# v094 範囲技はジャンプ中、足元の地面まで届く
R("function hitBox(sk,x0){","/* 範囲技だけ：空中にいる時、下の足場まで（最大170）当たりをのばす。地上では変わらない */\nfunction zDn(sk,x,y){if(sk.t!=='zone')return 0;let b=1e9;for(const v of [M.ground,...M.plats.filter(q=>x>=q.x-30&&x<=q.x+q.w+30).map(q=>q.y)])if(v>=y-2&&v<b)b=v;const d=b-y;return d<=2?0:Math.min(170,d)}\nfunction hitBox(sk,x0){")
R("t:p.y-sk.h,b:p.y+6}}","t:p.y-sk.h,b:p.y+6+zDn(sk,p.x,p.y)}}")
R("m.y>y-h&&m.y-m.d.h<y+6).sort","m.y>y-h&&m.y-m.d.h<y+6+dn).sort")
R("let T=[];\n if(sk.t==='zone'){const xb=","let T=[];const dn=zDn(sk,x,y);\n if(sk.t==='zone'){const xb=")
# 枠の値段とペットの値段 1/4
R("return Math.round(20000*Math.pow(1.45,k)/1000)*1000}","/* 500Gから。前の方はゆるやか、後ろほど急に上がる */const c=500*Math.exp(.18*k+.01134*k*k),u=c<1e4?100:c<1e5?500:c<1e6?5000:50000;return Math.round(c/u)*u}")
R("Object.assign(PETS,PETS_NEW);","Object.assign(PETS,PETS_NEW);for(const k in PETS)PETS[k].price=Math.round(PETS[k].price/400)*100;")
# v094 薬を3つに整理
R("pot:{name:'ポーション',hp:30,price:100,c:'#e8504a',tip:'HPを最大HPの30%回復する。'}","pot:{name:'ポーション',hp:100,price:10,c:'#e8504a',tip:'HPを全回復する。'}") if s.count("pot:{name:'ポーション',hp:30,price:100,c:'#e8504a',tip:'HPを最大HPの30%回復する。'}")==1 else 1/0
R("mpot:{name:'マナポーション',mp:30,price:100,c:'#4a8de0',tip:'MPを最大MPの30%回復する。'}","mpot:{name:'マナポーション',mp:100,price:10,c:'#4a8de0',tip:'MPを全回復する。'}")
R("hp:100,mp:100,price:12000,","hp:100,mp:100,price:100,")
import re as _re
for _k in('expot','infpot','mexpot','minfpot','xpot'):
    s,_n=_re.subn(r"\n "+_k+r":\{name:'[^\n]*\},(?=\n)","",s,count=1);assert _n==1,_k
R("const POT_OLD={hp1:'pot',hp2:'pot',hp3:'expot',mp1:'mpot',mp2:'mexpot'};","/* なくなった薬は、近い薬に替える */\nconst POT_OLD={hp1:'pot',hp2:'pot',hp3:'pot',mp1:'mpot',mp2:'mpot',expot:'pot',infpot:'pot',mexpot:'mpot',minfpot:'mpot',xpot:'opot'};")
R("id:m.d.lv>=120?'infpot':m.d.lv>=60?'expot':'pot'","id:'pot'")
R("id:m.d.lv>=120?'minfpot':m.d.lv>=60?'mexpot':'mpot'","id:'mpot'")
R("id:m.d.lv>=150?'opot':'xpot'","id:'opot'")
R("[['expot',5]]","[['pot',5]]");RA("[['xpot',10]]","[['opot',10]]")
R("{id:'pot'},{id:'expot'},{id:'infpot'},{id:'mpot'},{id:'mexpot'},{id:'minfpot'},{id:'xpot'},{id:'opot'}","{id:'pot'},{id:'mpot'},{id:'opot'}")
R(" if(o.c==='use'&&USE[o.id])"," if(o.c==='use'&&POT_OLD[o.id])o={...o,id:POT_OLD[o.id]};if(o.c==='use'&&USE[o.id])")
# v094 最初からいるペット：足元をうろちょろして拾う
R("Object.assign(PETS,PETS_NEW);","Object.assign(PETS,PETS_NEW,{koromaru:{name:'ころまる',price:0,range:55,roam:1,body:'#f6e2c0',ear:'#c98a5a',eye:'#2a2028',sh:'bear',tip:'冒険のはじめからいっしょの相棒。足元をうろちょろして、近くの落とし物を拾ってくれる。'}});")
R("PETS[k].price=Math.round(PETS[k].price/400)*100;","PETS[k].price=Math.round(PETS[k].price/400)*100;\n/* 足元をうろちょろする：近くに落とし物があれば取りに行き、なければ気ままに歩く */\nfunction petRoam(dt){const p=P,q=PET,s=p.ground?onSurf(p.x,p.y):null;if(p.ground||q.gy==null||Math.abs(p.y-q.gy)>170)q.gy=p.y;\n if(Math.abs(p.x-q.x)>420||Math.abs(q.gy-q.y)>420){q.x=p.x-p.dir*40;q.y=q.gy}\n let it=null,bd=1e9;if(q.s.pick)for(const c of [...coins,...drops]){if(c.fly||c.t<.5||c.full||Math.abs(c.x-p.x)>150||Math.abs(c.y-q.gy)>60)continue;const d=Math.abs(c.x-q.x);if(d<bd){bd=d;it=c}}\n q.rt=(q.rt||0)-dt;if(q.rt<=0){q.rt=.7+Math.random()*1.6;q.rx=Math.random()<.3?null:(Math.random()*2-1)*85}\n let tx=it?it.x:q.rx==null?q.x:p.x+q.rx;if(Math.abs(tx-p.x)>150)tx=p.x-p.dir*30;if(s&&typeof s==='object')tx=Math.max(s.x+8,Math.min(s.x+s.w-8,tx));\n const far=Math.abs(p.x-q.x),v=it?300:far>110?Math.max(260,far*3):95,dx=tx-q.x;if(Math.abs(dx)>4){q.x+=Math.sign(dx)*Math.min(Math.abs(dx),v*dt);q.dir=dx>0?1:-1}\n q.y+=(q.gy-q.y)*Math.min(1,dt*9)}")
R("const p=P;PET.t+=dt;\n const tx=p.x-p.dir*42;PET.x+=","const p=P;PET.t+=dt;const rm=PETS[PET.on]&&PETS[PET.on].roam;if(rm)petRoam(dt);else{\n const tx=p.x-p.dir*42;PET.x+=")
R("PET.dir=tx>PET.x?1:-1;else PET.dir=p.dir;","PET.dir=tx>PET.x?1:-1;else PET.dir=p.dir}")
R("PET.on=PET.s.active;PET.x=P.x-40;PET.y=P.y}\n","/* 最初の1体：まだもらっていない人に1回だけ */if(!PET.s.gift){PET.s.gift=1;if(!PET.s.owned.includes('koromaru'))PET.s.owned.unshift('koromaru');if(!PET.s.active)PET.s.active='koromaru'}PET.on=PET.s.active;PET.gy=null;PET.x=P.x-40;PET.y=P.y}\n")
# v094 敵の経験値2倍
R("const MOB_X=2;","const EXP_X=1.3; // 敵からもらう経験値（倍）\nfor(const k in MOBS)if(MOBS[k].exp>1)MOBS[k].exp=Math.round(MOBS[k].exp*EXP_X);\nconst MOB_X=2;")
# v095 落とした物・交換窓・まわりに見える演出
R("function pickUp(){",open('share95.js',encoding='utf8').read()+"function pickUp(){")
RA("c.fly||c.t<.5||c.full","c.fly||c.t<.5||c.full||c.own||c.rem")
R("if(c.t>60)c.done=1}","if(c.t>60&&!c.own&&!c.rem)c.done=1}");R("if(c.t>90)c.done=1}","if(c.t>90&&!c.own&&!c.rem)c.done=1}")
R("function updateCoins(dt){\n","function updateCoins(dt){\n syncDrops(dt);\n")
R("if(c.fly||c.t<.35)continue;","if(c.fly||c.done||c.t<.35||(c.own&&!DRP.some(d=>d.i===c.own)))continue;")
R("if(!best)return;p.pickT=.12;","if(!best)return;p.pickT=.12;if(best.rem){reqPick(best);return}")
R("popText(p.x,p.y-80,best.v+' G','#ffe08a',14);best.fly=1;best.ft=.15;return}","popText(p.x,p.y-80,best.v+' G','#ffe08a',14);best.fly=1;best.ft=.15;ownDone(best);return}")
R("p.pickT=.5;return}\n best.fly=1;best.ft=.15;","p.pickT=.5;return}\n best.fly=1;best.ft=.15;ownDone(best);")
R("function dropGold(n){n=Math.floor(n);if(!(n>0))return;","function dropGold(n){n=Math.floor(n);if(!(n>0)||TRIAL||dropFull())return;")
R("function dropToGround(tab,i){if(TRIAL)return;","function dropToGround(tab,i){if(TRIAL||dropFull())return;")
R("coins.push({x:P.x+P.dir*20,y:P.y-30,vy:-320,vx:P.dir*70,v:n,t:0,ground:false});sfx","{const c={x:P.x+P.dir*20,y:P.y-30,vy:-320,vx:P.dir*70,v:n,t:0,ground:false};coins.push(c);placeDrop(c,null,n)}sfx")
R("drops.push({x:P.x+P.dir*20,y:P.y-30,vy:-300,vx:P.dir*80,it,t:0,ground:false});toast(itName(it)+' を置いた')","{const c={x:P.x+P.dir*20,y:P.y-30,vy:-300,vx:P.dir*80,it,t:0,ground:false};drops.push(c);placeDrop(c,it)}toast(itName(it)+' を置いた')")
R("hx:hitsOut(),cs:castsOut(),","hx:hitsOut(),cs:castsOut(),dr:TRIAL?[]:dropsOut(),gr:reqOut(),gv:gvOut(),")
R("tradeSeen(pe.peer,o);","tradeSeen(pe.peer,o);dropSeen(pe.peer,o,r);")
R("  cx.restore()}\n for(const c of coins){","  cx.restore();if(c.own||c.rem){cx.save();cx.font='800 11px sans-serif';cx.textAlign='center';cx.lineWidth=3;cx.strokeStyle='rgba(8,14,24,.85)';cx.fillStyle=it.cat==='eq'?RAR[it.r].c:'#fff';const nm=itName(it)+(it.n>1?' ×'+it.n:'');cx.strokeText(nm,c.x,c.y-40);cx.fillText(nm,c.x,c.y-40);cx.restore()}}\n for(const c of coins){")
# 演出
R("function lvFx(job){const x=P.x,y=P.y,C=stage(x,y,1);","function lvFx(job,x=P.x,y=P.y,rem=0){const C=stage(x,y,1,{rem});")
R("  lvFx(0);texts.push","  lvFx(0);pushEv('!lv');texts.push");R(" lvFx(1);fx.push"," lvFx(1);pushEv('!job');fx.push")
_a=s.index("{const c=lm?'#ff6a8a':'#6ab4ff';stage(P.x,P.y,1)",s.index("function afterEnh("));_b=s.index("dl:.3})}",_a)+len("dl:.3})}");s=s[:_a]+"enhFx(lm,P.x,P.y);pushEv(lm?'!lim':'!enh');"+s[_b:]
R("stage(P.x,P.y,1).p({k:'smoke',c:'#8a8a98',n:9,x:P.x,y:P.y-30,v:[30,110],l:.8,s:1,grow:1,g:-50});","failFx(P.x,P.y);pushEv('!limx');")
R("fx.push({k:'upafter',x:p.x,y:p.y,t:0,life:.4});","fx.push({k:'upafter',x:p.x,y:p.y,t:0,life:.4});pushEv('!up');")
R("fx.push({k:'after',x:p.x,y:p.y,dir:d,t:0,life:.35});","fx.push({k:'after',x:p.x,y:p.y,dir:d,t:0,life:.35});pushEv('!air');")
R("function playRemoteSkill(o,id,x,y,dir){\n","function playRemoteSkill(o,id,x,y,dir){\n if(EVF[id]){EVF[id](o,x,y,dir);return}\n")
# 交換窓
R("const theirs=(r&&Array.isArray(r.items)?r.items:[]).slice(0,6).map(x=>{const n=(v)=>Math.max(0,Math.floor(+v||0));return x&&(x.c==='eq'?{cat:'eq',slot:SLOTS[x.slot]?x.slot:'wpn',r:Math.min(3,n(x.r)),name:String(x.name||'').slice(0,30)}:x.c==='use'&&USE[x.id]?{cat:'use',id:x.id,n:n(x.n)}:x.c==='etc'&&ETCN[x.id]?{cat:'etc',id:x.id,n:n(x.n)}:null)}).filter(Boolean);","const theirs=TRT=(r&&Array.isArray(r.items)?r.items:[]).slice(0,6).map(peekItem).filter(Boolean);trKey=trSig(r);")
R("function renderTrade(){\n","let TRT=[],trKey='';const trSig=r=>JSON.stringify([r&&[r.items,r.gold,r.v,r.ok,r.done],TR.items.length,TR.gold,TR.v,TR.ok,TR.done]);\nfunction renderTrade(){\n")
R("tryApply();if(isOpen('trade'))renderTrade();","tryApply();if(isOpen('trade')&&trKey!==trSig(r))renderTrade();")
R("pad(theirs).map(it=>`<div class=\"cell ${it&&it.cat==='eq'?'r'+it.r:''}\" ${it?`title=\"${esc(it.cat==='eq'?it.name:itName(it))}\"`:''}>","pad(theirs).map((it,i)=>`<div class=\"cell ${it&&it.cat==='eq'?'r'+it.r:''}\" ${it?`data-tip=\"trt:${i}\"`:''}>")
R("${it?`data-ti=\"${i}\"`:''}`:''}>","${it?`data-ti=\"${i}\" data-tip=\"trm:${i}\"`:''}`:''}>")
R("if(k==='inv')it=P.pouch[a][+b];else if(k==='eq')it=P.eq[a];\n if(it){\n","if(k==='inv')it=P.pouch[a][+b];else if(k==='eq')it=P.eq[a];else if(k==='trm'||k==='trt'){it=(k==='trm'?TR.items:TRT)[+a];if(!it)return'';if(it.cat==='eq')return eqCompare(it);const n=`<small>交換に出ている数：${it.n.toLocaleString()}個</small>`;return it.cat==='use'?useTip(it.id,n):isStone(it)?stoneTip(it).replace(/<small>[^<]*個持っている<\\/small>/,n):`<b>${esc(itName(it))}</b><br><span class=\"tk\">素材</span><br>分解すると、装備を強くする石になる。<br>${n}`}\n if(it){\n")
R("出したアイテムを押すと戻せます。","数があるものは、いくつ出すか選べます。カーソルを合わせると詳しく見られます。出したアイテムを押すと戻せます。")
R(" if(!TR.st)return;if(TR.items.length>=6){toast('交換に出せるのは6つまで');return}\n const it=P.pouch[tab][i];if(!it)return;P.pouch[tab][i]=null;TR.items.push(it);bump();uiDirty();",""" if(!TR.st)return;const it=P.pouch[tab][i];if(!it)return;const same=it.cat!=='eq'&&!(USE[it.id]&&USE[it.id].uniq)?TR.items.find(x=>x.cat===it.cat&&x.id===it.id):null;
 if(!same&&TR.items.length>=6){toast('交換に出せるのは6つまで');return}
 const put=n=>{if(!TR.st||P.pouch[tab][i]!==it)return;const sm=same&&TR.items.includes(same)?same:null;if(!sm&&TR.items.length>=6)return;if(sm)n=Math.min(n,stackMax(it.cat,it.id)-sm.n);if(!(n>0))return;
  if(it.cat==='eq'||n>=it.n)P.pouch[tab][i]=null;else it.n-=n;if(sm)sm.n+=n;else TR.items.push(it.cat==='eq'||P.pouch[tab][i]===null?it:{...it,n});bump();uiDirty()};
 if(it.cat!=='eq'&&it.n>1)askNum(`${itName(it)} をいくつ出しますか？`,it.n,put,it.n);else put(1);""")
# v095 テンキー・仲間のHP
R("const typing=()=>","const NPK={106:'Multiply',107:'Add',109:'Subtract',110:'Decimal',111:'Divide'},codeOf=e=>e.code||(e.keyCode>=96&&e.keyCode<=105?'Numpad'+(e.keyCode-96):NPK[e.keyCode]?'Numpad'+NPK[e.keyCode]:'');\nconst typing=()=>")
R(" const a=actOf(e.code);\n if(ALLKEYS.has(e.code)||a)e.preventDefault();"," const a=actOf(codeOf(e));\n if(ALLKEYS.has(codeOf(e))||a)e.preventDefault();")
R("addEventListener('keyup',e=>{const a=actOf(e.code);","addEventListener('keyup',e=>{const a=actOf(codeOf(e));")
R("function qsCell(c){","const NPS=()=>KB.num.flat().map(k=>k[0]).filter(c=>c&&P.keys[c]);\nfunction qsCell(c){")
R("${inner?`data-dg=\"key\" data-tip=\"key:${c}\"`:''}><b>${esc(KLAB(c))}</b>${inner}</div>`}\nfunction refreshWins","${inner?`data-dg=\"key\" data-tip=\"key:${c}\"`:''}><b>${esc((c.startsWith('Num')?'N':'')+KLAB(c))}</b>${inner}</div>`}\nfunction refreshWins") if "${inner}</div>`}\nfunction refreshWins" in s else R("<b>${esc(KLAB(c))}</b>${inner}</div>`}","<b>${esc((c.startsWith('Num')?'N':'')+KLAB(c))}</b>${inner}</div>`}")
R("const sig=QS.flat().map(","const np=NPS(),sig=[...np,...QS.flat()].map(")
R("q.innerHTML=QS.flat().map(qsCell).join('')}","q.innerHTML=np.map(qsCell).join('')+(np.length%10?`<i style=\"grid-column:span ${10-np.length%10}\"></i>`:'')+QS.flat().map(qsCell).join('')}")
R("矢印キー・Enter・Escは固定です。","矢印キー・Enter・Escは固定です。テンキーにも置けます。置いたテンキーは、画面右下の一番上の列に N7 のように出ます。")
R("<div id=\"bufs\"></div>","<div id=\"bufs\"></div><div id=\"pthud\"></div>")
R(" renderQal();\n}"," renderQal();renderPt();\n}")
R("function minimap(){","""let ptT=0;
function renderPt(){
 const n=performance.now(),e=$('pthud');if(n-ptT<120)return;ptT=n;
 const mem=playing?partyOf():[];if(!mem.length){if(e.style.display!=='none')e.style.display='none';return}
 const mb=$('map').getBoundingClientRect(),pr=e.parentNode.getBoundingClientRect(),k=e.offsetWidth?e.getBoundingClientRect().width/e.offsetWidth:1;
 const low=innerHeight<520&&mb.height>0;e.style.display='block';e.style.top=(low?(mb.top-pr.top)/(k||1):mb.height?(mb.bottom-pr.top)/(k||1)+6:44)+'px';e.style.left=(low?(mb.right-pr.left)/(k||1)+6:10)+'px';
 const row=(nm,lv,job,m,hp,me)=>{const h=Math.max(0,Math.min(100,+hp||0)),far=m!==mapId;return`<div class="pm${far?' far':''}${h<=0?' ko':''}"><div class="pn"><b class="${me?'me':''}">${esc(nm)}</b><small>Lv.${lv} ${JOBS[job].name}</small></div><div class="pb"><i style="width:${h}%;background:${h<=25?'linear-gradient(#ff9a5a,#d8502a)':'linear-gradient(#ff8a80,#d83a44)'}"></i><span>${h<=0?'たおれている':far?esc(MAPS[m]?.name||'べつの場所')+'　'+Math.ceil(h)+'%':'HP '+Math.ceil(h)+'%'}</span></div></div>`};
 const s=row(P.name,P.lv,P.job,mapId,P.hp/P.mhp*100,1)+mem.slice(0,7).map(o=>row(o.name,o.lv,o.job,o.m,o.hp,0)).join('');if(e._s!==s){e._s=s;e.innerHTML=s}
}
function minimap(){""")
R("cx.fillStyle='rgba(0,0,0,.6)';rr(o.x-24,o.y-96,48,6,3);cx.fill();cx.fillStyle='#ff6a5a';rr(o.x-24,o.y-96,48*Math.min(1,o.hp/100),6,3);cx.fill();label('PT',o.x-34,o.y-89,'#9fd4ff')","{const w=60,h=Math.max(0,Math.min(1,o.hp/100)),x=o.x-w/2,y=o.y-100;cx.fillStyle='#fff';rr(x-2,y-2,w+4,11,4);cx.fill();cx.fillStyle='#2a2030';rr(x-1,y-1,w+2,9,3);cx.fill();if(h>0){cx.fillStyle=h<=.25?'#ff8a3a':'#ff5060';cx.fillRect(x,y,w*h,7);cx.fillStyle='rgba(255,255,255,.35)';cx.fillRect(x,y,w*h,2)}}")
R("</style>\n<div id=\"hud\">" if "</style>\n<div id=\"hud\">" in s else "#online,#map{background:rgba(10,28,34,.82)!important;","""#pthud{position:absolute;left:10px;top:180px;width:172px;display:none;z-index:3;pointer-events:none;background:rgba(10,28,34,.72);border:1px solid #c9a25a;border-radius:8px;padding:5px 7px;font-size:11px;color:#eef4f6}#pthud .pm+.pm{margin-top:5px}#pthud .pn{display:flex;justify-content:space-between;gap:6px;white-space:nowrap}#pthud .pn b{color:#bfe0ff;overflow:hidden;text-overflow:ellipsis}#pthud .pn b.me{color:#ffe08a}#pthud .pn small{color:#c8d4d8;font-size:10px}#pthud .pb{position:relative;height:13px;margin-top:2px;background:#1a1620;border:1px solid #e8dcc0;border-radius:4px;overflow:hidden}#pthud .pb i{position:absolute;left:0;top:0;bottom:0;transition:width .15s}#pthud .pb span{position:absolute;inset:0;text-align:center;font-size:9.5px;line-height:12px;font-weight:800;color:#fff;text-shadow:0 1px 2px #000,0 0 2px #000;white-space:nowrap}#pthud .far{opacity:.6}#pthud .ko .pb span{color:#ff9a8a}
#online,#map{background:rgba(10,28,34,.82)!important;""")
# v095 窓を動かす・8人まで
R("const OPTDEF={chatX:null,","const PT_MAX=8,OPTDEF={mapX:null,mapY:null,ptX:null,ptY:null,chatX:null,")
R("placeChat();$('map').style.display=","placeChat();placeFree('map');$('map').style.display=")
R("/* チャット窓を動かす */","""/* 地図とパーティーのHPを動かす（位置は画面の割合で覚える） */
function placeFree(id){const e=$(id),st=$('stage'),k=id==='map'?'map':'pt',X=OPT[k+'X'],Y=OPT[k+'Y'];if(X==null){if(id==='map'){e.style.left='';e.style.top=''}return false}
 const W=st.clientWidth,H=st.clientHeight;e.style.left=Math.max(0,Math.min(W-e.offsetWidth,X*W))+'px';e.style.top=Math.max(0,Math.min(H-Math.min(e.offsetHeight,H),Y*H))+'px';return true}
{let mv=null;
 document.addEventListener('pointerdown',e=>{const h=e.target.closest('#map,#pthud');if(!h||e.button>0)return;const r=h.getBoundingClientRect(),st=$('stage'),sr=st.getBoundingClientRect(),z=sr.width/(st.clientWidth||1)||1;mv={id:h.id,k:h.id==='map'?'map':'pt',dx:e.clientX-r.left,dy:e.clientY-r.top,sx:e.clientX,sy:e.clientY,w:r.width,h:r.height,sr,p:e.pointerId,on:0};e.preventDefault()});
 addEventListener('pointermove',e=>{if(!mv||e.pointerId!==mv.p)return;if(!mv.on&&Math.hypot(e.clientX-mv.sx,e.clientY-mv.sy)<4)return;mv.on=1;const W=mv.sr.width,H=mv.sr.height;OPT[mv.k+'X']=Math.max(0,Math.min(W-mv.w,e.clientX-mv.sr.left-mv.dx))/W;OPT[mv.k+'Y']=Math.max(0,Math.min(Math.max(0,H-mv.h),e.clientY-mv.sr.top-mv.dy))/H;placeFree(mv.id)});
 const end=e=>{if(!mv||e.pointerId!==mv.p)return;const on=mv.on;mv=null;if(on)try{localStorage.setItem('ra_opt',JSON.stringify(OPT))}catch(x){}};addEventListener('pointerup',end);addEventListener('pointercancel',end)}
/* チャット窓を動かす */""")
R("const low=innerHeight<520","if(OPT.ptX!=null){e.style.display='block';placeFree('pthud')}else{const low=innerHeight<520")
R("(mb.right-pr.left)/(k||1)+6:10)+'px';","(mb.right-pr.left)/(k||1)+6:10)+'px'}")
R("z-index:3;pointer-events:none;background:rgba(10,28,34,.72)","z-index:3;pointer-events:auto;cursor:move;touch-action:none;user-select:none;background:rgba(10,28,34,.72)")
R("#pthud .pm+.pm","#map{cursor:move;touch-action:none;user-select:none;pointer-events:auto}#pthud .pm+.pm")
R("  <div><b>エフェクトの濃さ</b>","  <div><b>画面の部品の位置</b><div style=\"margin-top:4px\"><small>地図・パーティーのHP・チャットは、つかんで好きな場所に動かせます。</small><br><button class=\"chip\" id=\"vpos\">最初の位置に戻す</button></div></div>\n  <div><b>エフェクトの濃さ</b>")
R(" $('vfxot').addEventListener("," $('vpos').addEventListener('click',()=>{for(const k of['mapX','mapY','ptX','ptY','chatX','chatY'])OPT[k]=null;saveOpt();toast('最初の位置に戻しました')});\n $('vfxot').addEventListener(")
R(" const me=myPeer();if(!myParty)myParty=me;"," if(partyOf().length+1>=PT_MAX){toast(`パーティーは${PT_MAX}人までです`);return}\n const me=myPeer();if(!myParty)myParty=me;")
R("()=>{myParty=party;myInv=null;","()=>{const full=()=>[...others.values()].filter(q=>q.pty===party).length>=PT_MAX;if(full()){d.style.display='none';toast(`パーティーがいっぱいです（${PT_MAX}人まで）`);return}setTimeout(()=>{if(myParty===party&&full()){leaveParty();toast(`パーティーがいっぱいでした（${PT_MAX}人まで）`)}},2000);myParty=party;myInv=null;")
R("${mem.length?row(P.name","${mem.length?`<p style=\"margin:0 0 6px\"><b>${mem.length+1} / ${PT_MAX}人</b></p>`+row(P.name")
# v096 更新のお知らせ
R("<div id=\"bufs\"></div>","<div id=\"updbar\"><span>新しい版があります。更新してください</span><button id=\"updgo\">更新する</button><button id=\"updx\" aria-label=\"あとで\">×</button></div><div id=\"bufs\"></div>")
R("#pthud{position:absolute;","#updbar{position:fixed;left:50%;top:calc(6px + env(safe-area-inset-top));transform:translateX(-50%);z-index:9999;display:none;align-items:center;gap:8px;width:max-content;max-width:96vw;box-sizing:border-box;padding:7px 10px 7px 16px;border:2px solid #ffe9a8;border-radius:12px;background:linear-gradient(#e8a83a,#b8701c);color:#fff;font-weight:800;font-size:14px;text-shadow:0 1px 2px #5a3000;box-shadow:0 4px 16px #000a;pointer-events:auto}#updbar button{flex:none;min-height:32px;border:0;border-radius:8px;padding:0 14px;background:#fff6dc;color:#6a3a00;font-weight:800;font-size:14px;cursor:pointer;white-space:nowrap}#updbar #updx{background:none;color:#fff;padding:0 6px;font-size:18px}#pthud{position:absolute;")
R("function minimap(){",open('upd96.js',encoding='utf8').read()+"function minimap(){")
R("hx:hitsOut(),cs:castsOut(),","v:VER,hx:hitsOut(),cs:castsOut(),")
R("  if((+r.ch||1)!==myCh)continue;","  if(r.v)updPeer(String(r.v));\n  if((+r.ch||1)!==myCh)continue;")
# v096 バナーを一番手前に
R("$('updgo').addEventListener('click',updGo);","document.body.append($('updbar'));for(const k of['pointerdown','click','mousedown','touchstart'])$('updbar').addEventListener(k,e=>e.stopPropagation());$('updgo').addEventListener('click',updGo);")
# エアステップ：飛び方はv093、最後に滑る
R("if(Math.abs(p.vx)>SPD&&want*p.vx>=0)p.vx*=Math.max(0,1-dt*.1);","if(p.dj===2&&Math.abs(p.vx)>SPD&&want*p.vx>=0)p.vx*=Math.max(0,1-dt*2);")
R("GRAV*(p.dj===2&&Math.abs(p.vx)>SPD?.68:1)*dt","GRAV*dt")
R("p.y=ly;p.vy=0;p.ground=true;p.dj=0;p.airT=0}}}","p.y=ly;p.vy=0;p.ground=true;if(p.dj===2)p.slide=p.vx;p.dj=0;p.airT=0}}}")
R("p.vx=d*(460+lv*40);p.vy=Math.min(p.vy,-270);p.dj=2;p.airT=.12;","p.vx=d*(520+lv*40);p.vy=Math.min(p.vy,-190);p.dj=2;p.airT=.4;")
R("  p.vx=((R?1:0)-(L?1:0))*SPD*(1+pbv('spd'))*(acting||p.crouch?0:1);","  p.vx=((R?1:0)-(L?1:0))*SPD*(1+pbv('spd'))*(acting||p.crouch?0:1);\n  if(p.slide){const v=p.slide,w=p.vx;if(p.rope||w*v<0||Math.abs(v)<Math.max(25,w*v>0?Math.abs(w):0))p.slide=0;else{p.vx=v;p.slide=v*Math.max(0,1-dt*10);if(Math.random()<dt*30)PTC.emit({x:p.x-Math.sign(v)*6,y:p.y-2,n:1,c:'#e8dcc8',v:[10,40],l:.35,g:-20,ty:0})}}")
R("p.vy=-JUMP;p.ground=false;p.vx=((R?1:0)-(L?1:0))*SPD;","p.vy=-JUMP;p.ground=false;p.slide=0;p.vx=((R?1:0)-(L?1:0))*SPD;")
# 倉庫
R("function renderShop(){",open('wh96.js',encoding='utf8').read()+"function renderShop(){")
R(" gatew:{name:'バルド'"," ware:{name:'ネム',role:'倉庫番',hair:'#8ab4d8',col:'#6a5a8a',cape:'#3a3a5a',wpn:'fist',hi:'大事な物、あずかるよ。'},\n gatew:{name:'バルド'")
R("['petshop',2050]],spawns:[]}","['petshop',2050],['ware',1540]],spawns:[]}")
for a in("[['astral',500],","[['elfin',600],","[['sera',800],","[['zev',600],"):R(a,"[['ware',330],"+a[1:])
R("['gatex',1590],['salon',250]]","['gatex',1590],['salon',250],['ware',1810]]")
R(" if(n.id==='petshop'){"," if(n.id==='ware'){if(TRIAL){toast('体験中は使えません');return}if(isOpen('shop'))closeWin('shop');whTab=WIN.invw.body.dataset.tab||'eq';openWin('whw');openWin('invw');toast('倉庫番ネム');return}\n if(n.id==='petshop'){")
R(" petw:{id:'wpet',"," whw:{id:'wware',t:'倉庫',x:.03,y:.08,r:()=>renderWh()},\n petw:{id:'wpet',")
R("  if(isOpen('shop')){sellAsk(src.tab,+src.i);return}\n","  if(isOpen('shop')){sellAsk(src.tab,+src.i);return}\n  if(isOpen('whw')){whIn(src.tab,+src.i);return}\n")
R(" }else if(src.dg==='eq')unequip(src.slot);\n refreshWins();persist();\n}\nfunction dropOn(src,t,overWin){\n const dz=t&&t.drop;"," }else if(src.dg==='wh'){whOut(src.tab,+src.i);return}else if(src.dg==='eq')unequip(src.slot);\n refreshWins();persist();\n}\nfunction dropOn(src,t,overWin){\n const dz=t&&t.drop;\n if(src.dg==='wh'){if(dz==='inv'||dz==='invpg')whOut(src.tab,+src.i);return}")
R("  else if(dz==='shop'){sellAsk(tab,i);return}","  else if(dz==='shop'){sellAsk(tab,i);return}\n  else if(dz==='wh'){whIn(tab,i);return}")
R("if(c&&playing&&isOpen('shop')){sellAsk(c.dataset.tab,+c.dataset.i);return}","if(c&&playing&&isOpen('shop')){sellAsk(c.dataset.tab,+c.dataset.i);return}if(c&&playing&&isOpen('whw')){whIn(c.dataset.tab,+c.dataset.i);return}{const g=e.target.closest&&e.target.closest('[data-dg=\"wh\"]');if(g&&playing){whOut(g.dataset.tab,+g.dataset.i);return}}")
R("if(k==='inv')it=P.pouch[a][+b];else if(k==='eq')","if(k==='inv')it=P.pouch[a][+b];else if(k==='wh'){it=whGet()[a][+b];if(it&&it.cat==='eq')return eqCompare(it)}else if(k==='eq')")
R("if(!sn||Math.abs(sn.x-P.x)>320)closeWin('shop')}","if(!sn||Math.abs(sn.x-P.x)>320)closeWin('shop')}\n  if(isOpen('whw')){const sn=npcs.find(n=>n.id==='ware');if(!sn||Math.abs(sn.x-P.x)>320)closeWin('whw')}")
R("JSON.stringify({list:CH.list})","JSON.stringify({list:CH.list,wh:whGet()})")
R("$('xout').disabled=!CH.list.length;","$('xout').disabled=!CH.list.length&&whEmpty(whGet());")
R(" const all=Array.isArray(d&&d.list)"," let whm='';if(d&&d.wh&&typeof d.wh==='object'){const c=o=>{try{return whClean(o)}catch(e){return null}},n=c(d.wh);if(n&&!whEmpty(n)){if(whEmpty(whGet())){if(whSet(n))whm='倉庫の中身も入りました。'}else whm='倉庫は、こちらに中身があるので読み込みませんでした。'}}\n const all=Array.isArray(d&&d.list)")
R("m.textContent='同じキャラがもう入っています。';","m.textContent='同じキャラがもう入っています。'+whm;");R("m.textContent='キャラがいっぱいです（6人まで）。';","m.textContent='キャラがいっぱいです（6人まで）。'+whm;")
R("m.textContent='読み込めるキャラが入っていませんでした。';","m.textContent='読み込めるキャラが入っていませんでした。'+whm;")
R("m.textContent=`${add.length}人を読み込みました。`+","m.textContent=`${add.length}人を読み込みました。`+whm+")
R("function whSet(w){","function whClean(w){const n=P;if(!P)P={iid:1};try{const o={gold:Math.max(0,Math.min(1e15,Math.floor(+w.gold||0)))};for(const t of['eq','use','etc'])o[t]=Array.from({length:WH_N},(_,i)=>{const x=Array.isArray(w[t])?w[t][i]:null;return x&&x.cat===t?unslim(slim(x)):null});return o}finally{P=n}}\nfunction whSet(w){")
# v098 転移の石の値段・パーティーの維持とリーダー
R("warp:1,price:30000","warp:1,price:5000")
R("pet:PET.s,qs:P.qs};","pet:PET.s,qs:P.qs,uid:P.uid,party:P.party||null};")
R("qs:JSON.parse(JSON.stringify(s.qs||{})),","qs:JSON.parse(JSON.stringify(s.qs||{})),uid:uidOk(s.uid)?s.uid:newUid(),party:ptClean(s.party),")
R("function begin(s){\n makePlayer(s);","function begin(s){\n makePlayer(s);ptRestore();")
R("function leaveParty(){myParty='';myInv=null;sendPresence(true);addLog('','パーティーから抜けました。',1);","function leaveParty(q){myParty='';if(P&&!TRIAL)P.party=null;uiDirty();myInv=null;sendPresence(true);if(!q)addLog('','パーティーから抜けました。',1);")
R("if(!myParty)myParty=me;","if(!myParty){myParty='p'+newUid();ptNew(myParty,Date.now(),1)}")
R("  if((+r.ch||1)!==myCh)continue;","  if(myParty&&r.pty===myParty&&uidOk(r.u))ptCh.set(r.u,{ch:+r.ch||1,t:Date.now()});\n  if((+r.ch||1)!==myCh)continue;")
R("dropSeen(pe.peer,o,r);","dropSeen(pe.peer,o,r);ptSeen(o,r);")
R("v:VER,hx:hitsOut()","v:VER,u:P.uid,pl:myParty&&P.party?P.party.ld:null,pk:myParty&&P.party&&P.party.k.length?P.party.k:null,hx:hitsOut()")
_a=s.index("let ptT=0;\nfunction renderPt(){");_b=s.index("/* ===== v096 新しい版",_a);assert s[_a:_b].count("\nfunction ")==1;s=s[:_a]+open('pty98.js',encoding='utf8').read()+s[_b:]
_a=s.index("function renderParty(){\n const w=WIN.ptw.body,mem=partyOf();");_b=s.index("let myMsgP=0;",_a);s=s[:_a]+s[_b:]
R("gotInvite(pe.peer,o,typeof r.inv.party==='string'?r.inv.party.slice(0,40):pe.peer)","gotInvite(pe.peer,o,typeof r.inv.party==='string'?r.inv.party.slice(0,40):pe.peer,ptT0(r.inv.t))")
R("function gotInvite(peer,o,party){","function gotInvite(peer,o,party,it){")
R("2000);myParty=party;myInv=null;","2000);myParty=party;ptNew(party,it||Date.now(),0);myInv=null;")
R("からパーティーに誘われました。`;","からパーティーに誘われました。`+(ptAway().length?'参加すると、今のパーティーからは抜けます。':'');")
R("+`<button data-c=\"trade\">交換に誘う</button>`","+(inParty&&isLead()?`<button data-c=\"lead\">リーダーにする</button><button data-c=\"kick\">パーティーから退出させる</button>`:'')+`<button data-c=\"trade\">交換に誘う</button>`")
R("  if(b.dataset.c==='trade')tradeInvite(peer,o);","  if(b.dataset.c==='trade')tradeInvite(peer,o);if(b.dataset.c==='lead'||b.dataset.c==='kick')ptDo(b.dataset.c,o.u);")
R("const h=e.target.closest('#map,#pthud');if(!h||e.button>0)return;","const h=e.target.closest('#map,#pthud');if(!h||e.button>0||e.target.closest('button'))return;")
R("#pthud .pm+.pm","#wins #winv .ivw.full .cell{height:var(--cz)}#wins #winv .ivw.full .cell .ic,#wins #winv .ivw.full .cell .ic.pic{width:calc(var(--cz) - 4px);height:calc(var(--cz) - 4px)}#pthud .pm+.pm")
R("#pthud .pm+.pm","#pthud .ph{display:flex;justify-content:space-between;align-items:center;margin-bottom:4px;color:#ffe9b0}#pthud .ph button{border:1px solid #c9a25a;border-radius:6px;background:#1d4a52;color:#ffe9b0;font-size:11px;font-weight:800;padding:2px 10px;min-height:22px;cursor:pointer}#pthud .pm+.pm")
# v098 全部表示は縦12段で横に伸ばす。入らない時は枠を小さくし、それでも足りなければスクロール
_a=s.index("function invCols(n){");_b=s.index("\n",_a)
s=s[:_a]+"function invCols(n){const h=innerHeight-290,z=Math.max(28,Math.min(42,Math.floor(h/12)-5)),mh=Math.max(4,Math.min(12,Math.floor(h/(z+5)))),mw=Math.max(6,Math.floor((innerWidth*.94-60)/(z+5))),c=Math.min(mw,Math.max(6,Math.ceil(n/12))),r=Math.ceil(n/c);return[c,Math.min(mh,r),r>mh,z]}"+s[_b:]
R("[cols,rows,scr]=full?invCols(arr.length):[6,4,false];","[cols,rows,scr,cz]=full?invCols(arr.length):[6,4,false,52];")
R("cols*47-5+(scr?12:0)","cols*(cz+5)-5+(scr?12:0)")
R("${full?'42px':'minmax(0,1fr)'});height:${rows*(full?47:57)-5}px;","${full?cz+'px':'minmax(0,1fr)'});--cz:${cz}px;height:${rows*(cz+5)-5}px;")
# v099 つかまっている時：手は頭と髪の向こう側、ペットは背中の上
_l=" if(cl)for(const g of [-1,1])T(0,()=>{X.translate(g*7,-28-((g>0)===!!f?3:-1));X.rotate(Math.PI+g*.42);arm(b,lk,sk,0)});"
R(_l,"")
_l=" if(cl)for(const g of [-1,1])T(0,()=>{X.translate(g*3.5,-60-((g>0)===!!f?6:0));X.rotate(Math.PI-g*.06);arm(b,lk,sk,0)});"
R(" if(!cl)T(0,()=>{X.translate(hx,hy);BK[hs](c,sw)});",_l+"\n if(!cl)T(0,()=>{X.translate(hx,hy);BK[hs](c,sw)});")
R("function drawPet(id,x,y,dir){","function drawPet(id,x,y,dir,bk){")
R("cx.save();cx.translate(x,y);E(0,0,14-hop*.3,4,'rgba(30,20,40,.24)',null);cx.translate(0,-hop);cx.scale(dir,1);","cx.save();cx.translate(x,y);if(bk)cx.scale(.78*dir,.78);else{E(0,0,14-hop*.3,4,'rgba(30,20,40,.24)',null);cx.translate(0,-hop);cx.scale(dir,1)}")
R("const p=P;PET.t+=dt;const rm=PETS[PET.on]&&PETS[PET.on].roam;if(rm)petRoam(dt);else{","const p=P;PET.t+=dt;const rm=PETS[PET.on]&&PETS[PET.on].roam;if(p.pose==='climb'){const k=Math.min(1,dt*16);PET.x+=(p.x-PET.x)*k;PET.y+=(p.y-13-PET.y)*k;if(Math.hypot(p.x-PET.x,p.y-13-PET.y)<9){PET.x=p.x;PET.y=p.y-13}PET.dir=p.dir;PET.gy=null;PET.rt=0}else if(rm)petRoam(dt);else{")
R("  if(PET.on)drawPet(PET.on,PET.x,PET.y,PET.dir);\n","  const pbk=P.pose==='climb';if(PET.on&&!pbk)drawPet(PET.on,PET.x,PET.y,PET.dir);\n")
R("blink?.45:1,'ch_'+P.job);nameTag(P.name","blink?.45:1,'ch_'+P.job);if(PET.on&&pbk)drawPet(PET.on,PET.x,PET.y,PET.dir,1);nameTag(P.name")
R("drawPet(o.pet,o.px??o.x-30,o.y,o.dir);drawChibi(o.x,o.y,o.dir,o.pose,o.walkT,lookOf(o.job,o.look,o.ev),1,'ch_'+o.job);","const obk=o.pose==='climb';if(!obk)drawPet(o.pet,o.px??o.x-30,o.y,o.dir);drawChibi(o.x,o.y,o.dir,o.pose,o.walkT,lookOf(o.job,o.look,o.ev),1,'ch_'+o.job);if(obk){drawPet(o.pet,o.x,o.y-13,o.dir,1);o.px=o.x}")
# v099 ほかの人の位置
R(" for(const o of others.values())if(o.m===mapId){const pt=myParty&&o.pty===myParty;x.fillStyle=pt?'#6ab4ff':'#f0f0f0';x.strokeStyle='#111';x.lineWidth=1;x.beginPath();x.arc(o.x*sx,o.y*sy-3,3,0,7);x.fill();x.stroke()}",""" {const L=[...others.values()].filter(o=>o.m===mapId),nm=L.length<=8;for(const o of L){const pt=myParty&&o.pty===myParty,X=o.x*sx,Y=o.y*sy-4;x.fillStyle=pt?'#6ab4ff':'#ff7ac0';x.strokeStyle='#fff';x.lineWidth=1.2;x.beginPath();x.arc(X,Y,3.8,0,7);x.fill();x.stroke();
  if(nm){x.font='800 9px sans-serif';x.textAlign='center';const w=x.measureText(o.name).width/2+1,tx=Math.max(w,Math.min(c.width-w,X)),ty=Math.max(8,Y-7);x.lineWidth=2.5;x.strokeStyle='rgba(6,12,20,.9)';x.strokeText(o.name,tx,ty);x.fillStyle=pt?'#bfe0ff':'#ffc8e6';x.fillText(o.name,tx,ty)}}}""")
R("<i style=\"background:#6ab4ff\"></i>仲間<i style=\"background:#7ae07a\">","<i style=\"background:#6ab4ff\"></i>仲間<i style=\"background:#ff7ac0\"></i>ほかの人<i style=\"background:#7ae07a\">")
R("const pm={};for(const o of others.values())if(myParty&&o.pty===myParty)pm[o.m]=(pm[o.m]||0)+1;","const pm={},om={};for(const o of others.values()){const k=myParty&&o.pty===myParty?pm:om;k[o.m]=(k[o.m]||0)+1}")
R("`<b class=\"p\">◆${pm[m]}</b>`:''),u=","`<b class=\"p\">◆${pm[m]}</b>`:'')+(om[m]?`<b class=\"o\">●${om[m]}</b>`:''),u=")
R("<b class=\"p\">◆</b>仲間${here","<b class=\"p\">◆</b>仲間 <b class=\"o\">●</b>ほかの人${here")
R(",key=[id,n,mapId,P.lv,qs.join(),who.join(),",",oth=[...others.values()].filter(o=>!(myParty&&o.pty===myParty)&&o.m===id).map(o=>o.name),key=[id,n,mapId,P.lv,qs.join(),who.join(),oth.join(),")
R("`<p class=\"wmw\">◆ ${who.map(esc).join('・')}</p>`:''}","`<p class=\"wmw\">◆ ${who.map(esc).join('・')}</p>`:''}${oth.length?`<p class=\"wmw\" style=\"color:#ffb0da\">● ${oth.slice(0,12).map(esc).join('・')}${oth.length>12?` ほか${oth.length-12}人`:''}</p>`:''}")
R(".wmd b.p,.wmk b.p{",".wmd b.o,.wmk b.o{background:#c83a8a;color:#fff;border-radius:4px;font-size:10px;padding:0 3px;line-height:14px;border:1px solid #5a1040}.wmd b.p,.wmk b.p{")
R("if(isOpen('ptw')&&(frameN%30===0))renderParty();","")
# v100 ペットが味方バフをかけ直す
R(" PET.warn=Math.max(0,PET.warn-dt);"," petBuff(dt);\n PET.warn=Math.max(0,PET.warn-dt);")
R("function petWarn(k){","""/* 覚えている味方バフが切れたら、かけ直す。同じ効果の技がいくつもある時は、いちばん強い1つだけ */
function petBuff(dt){
 const p=P;PET.bt=(PET.bt||0)-dt;if(PET.bt>0)return;PET.bt=.3;
 if(PET.s.buff===0||TRIAL||M.safe||p.hp<=0||p.rope||p.pull||p.sit||p.actT>0)return;
 const best={};for(const id in p.sk){const s=SK[id],l=p.sk[id];if(!(l>0)||!s||s.t!=='pbuff')continue;const v=s.v*l;if(!best[s.buf]||v>best[s.buf].v)best[s.buf]={id,v,mp:Math.round(s.mp*(1+.01*(l-1)))}}
 for(const k in best){const b=best[k],n=PB[k],left=n?n.until-performance.now():0;if(left>600&&n.v>=b.v-1e-9)continue;if((p.cd[b.id]||0)>0||p.mp<b.mp)continue;useSkill(b.id);PET.bt=.7;return}}
function petWarn(k){""")
R(" $('pheal').addEventListener("," $('pbuff').addEventListener('change',e=>{PET.s.buff=e.target.checked?1:0;persist()});\n $('pheal').addEventListener(")
R(" <h3 style=\"margin:14px 0 6px;font:800 15px 'Shippori Mincho B1',serif;color:var(--gold)\">自動で回復</h3>"," <h3 style=\"margin:14px 0 6px;font:800 15px 'Shippori Mincho B1',serif;color:var(--gold)\">自動でバフ</h3>\n <label style=\"display:flex;gap:8px;align-items:center\"><input type=\"checkbox\" id=\"pbuff\" ${s.buff===0?'':'checked'} style=\"width:20px;height:20px\"> 味方にかけるバフが切れたら、かけ直す</label><p style=\"margin:4px 0 0;font-size:12px;opacity:.8\">覚えているバフを、町の外で使います。MPは普通に減ります。</p>\n <h3 style=\"margin:14px 0 6px;font:800 15px 'Shippori Mincho B1',serif;color:var(--gold)\">自動で回復</h3>")
# v102 倒れている間は経験値なし
R("function gainExp(e){\n if(TRIAL)return;\n const p=P;","function gainExp(e){\n if(TRIAL)return;\n const p=P;if(e>0&&p.hp<=0)return;")
# v102 左右のShiftを同じキーに
R("codeOf=e=>e.code||","codeOf=e=>e.code==='ShiftRight'?'ShiftLeft':e.code||")
R("function keyCell(c,wu){\n","function keyCell(c,wu){\n if(c==='ShiftRight')c='ShiftLeft';\n")
R("makePlayer(s);ptRestore();","makePlayer(s);if(P.keys.ShiftRight){const a=P.keys.ShiftRight;delete P.keys.ShiftRight;if(!P.keys.ShiftLeft)P.keys.ShiftLeft=a}ptRestore();")
# v103 スキルをまとめて振る
R("function ptAsk(msg,fn){","function ptAsk(msg,fn,ttl){");R("d.querySelector('h3').textContent='パーティー';d.querySelector('p').textContent=msg;","d.querySelector('h3').textContent=ttl||'パーティー';d.querySelector('p').textContent=msg;")
R("<button class=\"up\" data-sk=\"${id}\" ${pt&&lv<mx&&!s.free?'':'disabled'} aria-label=\"上げる\">▲</button></div>`}","<div class=\"ups\"><button class=\"up\" data-sk=\"${id}\" ${pt&&lv<mx&&!s.free?'':'disabled'} aria-label=\"1つ上げる\" title=\"1つ上げる\">▲</button><button class=\"up mx\" data-skm=\"${id}\" ${pt&&lv<mx&&!s.free?'':'disabled'} title=\"振れるだけ全部振る\">一括</button></div></div>`}")
R("renderSkill();refreshWins();buildTouchSkills();persist()}}));\n}\nfunction renderEquip(){","""renderSkill();refreshWins();buildTouchSkills();persist()}}));
 w.querySelectorAll('[data-skm]').forEach(b=>b.addEventListener('click',()=>skAll(tab,b.dataset.skm)));
}
/* 1つの技に、振れるだけ全部振る。ほかの技の分が残らない時だけ確かめる（戻せないので） */
function skAll(tab,id){
 const t=JOBS[tab].tier,mx=x=>SK[x].max||20,left=x=>SK[x].free?0:Math.max(0,mx(x)-(P.sk[x]||0)),n=()=>JOBS[tab].skills.includes(id)?Math.min(P.sps[t]||0,left(id)):0,k=n();if(!(k>0))return;
 const go=()=>{const k=n();if(!(k>0))return;P.sk[id]=(P.sk[id]||0)+k;fixSp();derive();badges();sfx('btn');slog(`${SK[id].name} に ${k} ポイント振りました（Lv.${P.sk[id]}）`,'it');renderSkill();refreshWins();buildTouchSkills();persist()};
 const all=JOBS[tab].skills.reduce((a,x)=>a+left(x),0);if((P.sps[t]||0)>=all||k<3)go();else ptAsk(`「${SK[id].name}」に ${k} ポイント振りますか？\\n（Lv.${P.sk[id]||0} → Lv.${(P.sk[id]||0)+k}）　振った後は戻せません。`,go,'スキル')}
function renderEquip(){""")
R("#pthud .pm+.pm",".skc .ups{display:flex;flex-direction:column;gap:3px}.skc .ups .up{width:34px;height:19px;font-size:10px;line-height:1}#pthud .pm+.pm")
# v104 攻撃していなくても、同じマップの仲間が倒せば経験値10%
R("continue;m.hp-=d;m.hitT=.12;","continue;if(myParty&&o.pty===myParty)m.ptHit=1;m.hp-=d;m.hitT=.12;")
R("m.mine=0;m.born=.5","m.mine=0;m.ptHit=0;m.born=.5")
R("gainExp(Math.max(1,Math.round(m.d.exp*k*.7)));questKill(m.type)}return}","gainExp(Math.max(1,Math.round(m.d.exp*k*.7)));questKill(m.type)}else if(m.ptHit){const diff=P.lv-m.d.lv,k=diff>10?Math.max(.1,1-(diff-10)*.1):1;gainExp(Math.max(1,Math.round(m.d.exp*k*.1)))}return}")
R("もらえる経験値が10%増えます。","もらえる経験値が10%増えます。自分が攻撃していない敵も、同じマップの仲間が倒せば、経験値が10%入ります。")
# v105 11個目からは古い物が消える
R("if(k.own===o.i)k.own=null}","if(k.own===o.i)k.done=1}")
R("if(!(n>0)||TRIAL||dropFull())return;","if(!(n>0)||TRIAL)return;")
R("function dropToGround(tab,i){if(TRIAL||dropFull())return;","function dropToGround(tab,i){if(TRIAL)return;")
R("const dropFull=()=>{if(DRP.length<DRP_MAX)return false;toast(`一度に置けるのは${DRP_MAX}個までです`);return true};\n","")
# v106 ゴールド袋：高い倍率ほど出にくい（x倍以上が出る確率 = 1 - ln x / ln 1001）
R("mul=1+Math.floor(Math.random()*1000),g=base*mul","mul=bagMul(),g=base*mul")
R("function useItemId(id){","const bagMul=()=>Math.max(1,Math.min(1000,Math.floor(Math.pow(1001,Math.random()))));\nfunction useItemId(id){")
R("1倍〜1000倍が、ランダムで入っている袋。","1倍〜1000倍が、ランダムで入っている袋。高い倍率ほど出にくい。")
# v107 司教の線：被ダメージ軽減を 24% / 30% / 36% に
R("/* v087 職業ごとの火力の偏りを直す","/* v107 同じ効果の味方バフは、次数が上がるほど強くする（いちばん強い1つだけが効くため） */\nSK.blessing.v=.24/SK.blessing.max;SK.divineshield.v=.3/SK.divineshield.max;SK.sacredveil.v=.36/SK.sacredveil.max;SK.blessing.tip='自分と近くのパーティーの受けるダメージが減る。';SK.divineshield.tip='自分と近くのパーティーの受けるダメージが大きく減る。';SK.sacredveil.tip='自分と近くのパーティーの受けるダメージがとても大きく減る。';\n/* v087 職業ごとの火力の偏りを直す")
# v108 PVP
R("SK.blessing.v=.24/SK.blessing.max;","SK.formless.p.eva=.25/SK.formless.max;SK.goddess.amt=1.2/(1+(SK.goddess.gr||.06)*(SK.goddess.max-1));SK.blessing.v=.24/SK.blessing.max;")
R("function multiHit(m,sk){",open('pvp108.js',encoding='utf8').read()+"function multiHit(m,sk){")
R("function mobsIn(b){return mobs.filter","function mobsIn(b){return tg().filter")
R(" if(m.dying||m.dead||!mobs.includes(m))return;\n const p=P;"," if(m.dying||m.dead||!tg().includes(m))return;if(m.pvp){pvHit(m,sk,mult,idx);return}\n const p=P;")
R("!mobs.includes(t)||(t.x-pr.x)*pr.dir<-20){t=null;let bs=1e9;for(const m of mobs){","!tg().includes(t)||(t.x-pr.x)*pr.dir<-20){t=null;let bs=1e9;for(const m of pr.o?mobs:tg()){")
R("  for(const m of mobs){\n   if(m.dying||m.dead)continue;\n   if(Math.abs(pr.x","  for(const m of tg()){\n   if(m.dying||m.dead)continue;\n   if(Math.abs(pr.x")
R("shake=.12;mobs.filter(o=>","shake=.12;tg().filter(o=>")
R("const ts=mobs.filter(m=>alive(m)&&Math.abs(m.x-s.x)<s.sk.r","const ts=(s.o?mobs:tg()).filter(m=>alive(m)&&Math.abs(m.x-s.x)<s.sk.r")
R("T=mobs.filter(m=>!m.dying&&!m.dead&&m.x+m.d.w/2>l","T=(rem?mobs:tg()).filter(m=>!m.dying&&!m.dead&&m.x+m.d.w/2>l")
R("const boxMobs=(x0,x1,y0,y1,n)=>mobs.filter","const boxMobs=(x0,x1,y0,y1,n)=>tg().filter")
R("if(k==='blink'||k==='far'){const c=mobs.filter","if(k==='blink'||k==='far'){const c=tg().filter")
R("if(k==='multi'){p.god=1.3;const c=mobs.filter","if(k==='multi'){p.god=1.3;const c=tg().filter")
R("function updateProjs(dt){\n","function updateProjs(dt){\n pvFoes();\n")
R("v:VER,u:P.uid,","v:VER,pv:pvOut(),px:pxOut(),pd:pvPd,u:P.uid,")
R("ptSeen(o,r);","ptSeen(o,r);pvSeen(o,r);")
R("function heal(a,quiet,over){if(P.hp<=0)return;","function heal(a,quiet,over){if(P.hp<=0)return;if(pvHot())a*=.3;")
R("const pot=d.hp||d.mp,","const pot=d.hp||d.mp;if(pot&&pvOn()&&pvHot()){if(pressed['it:'+id])popText(p.x,p.y-90,'PVP中は薬を使えない','#ffd8a8',13);return}const ")
R("bossF=pot&&","bossF=pot&&") 
R("if(o.msgT>0)bubble(o.msg,o.x,o.y-90)}\n","if(o.pv)pvTag(o);if(o.msgT>0)bubble(o.msg,o.x,o.y-90)}\n")
R("nameTag(P.name,P.x,P.y,true);","nameTag(P.name,P.x,P.y,true);if(pvOn())pvTag(P,1);")
R("function begin(s){\n makePlayer(s);","function begin(s){\n pvp=0;pvHotT=0;foes=[];makePlayer(s);")
# v108 範囲は次数が上がるほど必ず広く
R("let drops=[],P=null,mapId='town'","""/* v108 転職して範囲が狭くならないようにする。同じ種類の技どうしで比べて、前の次数までの一番広い技より必ず少し広くする（新しい次数の技にも自動で効く） */
{const J=Object.keys(JOBS).filter(j=>JOBS[j].tier>0).sort((a,b)=>JOBS[a].tier-JOBS[b].tier),up=j=>{const a=[];for(let k=JOBS[j].from;k&&JOBS[k];k=JOBS[k].from)a.push(k);return a};
 for(const j of J){const anc=up(j);if(!anc.length)continue;
  const old=anc.flatMap(k=>JOBS[k].skills).map(id=>SK[id]).filter(s=>s&&!s.ult),mx=(l,f)=>Math.max(0,...l.map(f).filter(Number.isFinite));
  const b=JOBS[j].basic,ob=anc.map(k=>JOBS[k].basic).filter(x=>x&&b&&x.t===b.t);if(b)for(const k of['r','h'])if(b[k])b[k]=Math.max(b[k],Math.round(mx(ob,x=>x[k])*(k==='r'?1.03:1)));
  for(const id of JOBS[j].skills){const s=SK[id];if(!s||s.ult||!['melee','dash','zone','proj','mv'].includes(s.t))continue;const o=old.filter(x=>x.t===s.t);if(!o.length)continue;const r0=s.r;
   if(s.t==='dash'){const q=mx(o,x=>x.dist+x.r*.5)*1.02,w=s.dist+s.r*.5;if(w<q){s.r=Math.round(s.r*q/w);s.dist=Math.round(s.dist*q/w)}}
   else if(s.r)s.r=Math.max(s.r,Math.round(mx(s.t==='mv'?o.filter(x=>x.mv===s.mv):o,x=>x.r)*1.02));
   if(s.t==='mv'&&s.dist)s.dist=Math.max(s.dist,Math.round(mx(o.filter(x=>x.dist),x=>x.dist)*1.02));
   if(s.h)s.h=Math.max(s.h,mx(s.t==='mv'?o.filter(x=>x.mv===s.mv):o,x=>x.h));
   if(r0&&s.r&&s.r!==r0){const f=s.r/r0;if(s.bk)s.bk=Math.round(s.bk*f);if(/melee|dash|zone/.test(s.t))s.fz=+((s.fz||1)*f).toFixed(3)}}}}
let drops=[],P=null,mapId='town'""")
# v108 クエスト：達成したら自動で完了・経験値30倍
R("Math.round(expNeed(q.lv)/10)*10);","Math.round(expNeed(q.lv)/10)*10)*QEXP;");R("for(const q of QUESTS)if(q.rw.exp)q.rw.exp=","const QEXP=30;\nfor(const q of QUESTS)if(q.rw.exp)q.rw.exp=")
R("function questButtons(n,bs){","let qAT=0;\n/* 達成したクエストは、報告しなくても自動で完了 */\nfunction questAuto(){const n=performance.now();if(n-qAT<500)return;qAT=n;if(!playing||TRIAL||P.hp<=0)return;const q=QUESTS.find(qReady);if(!q)return;completeQuest(q);addLog(NPCL[q.npc].name,q.done,1);persist()}\nfunction questButtons(n,bs){")
R("if(qReady(q)){toast('クエスト「'+q.name+'」の目標を達成！');addLog('',`「${q.name}」を達成しました。${NPCL[q.npc].name}に報告しよう。`,1)}","")
R(" renderQal();renderPt();\n"," questAuto();renderQal();renderPt();\n")
s=s.replace("報告できます","達成！")
R("hp:Math.round(P.hp/P.mhp*100),","hp:P.hp>0?Math.max(1,Math.round(P.hp/P.mhp*100)):0,")
# v108 会心率はレベルで上がらない（装備・職業・パッシブ・バフだけ）
R("p.cri=.05+st.dex*.002+","p.cri=.05+")
# v108 アイテムのロック
R("function sortInv(tab){\n const a=P.pouch[tab],L=a.filter(Boolean),out=[];","""/* ロック：捨てる・売る・交換・分解・整理・クエストの納品の対象から外す。つかんで動かす、使う、装備する、倉庫に入れるのはできる */
let lockMode=0;const lkNo=it=>{if(!it||!it.lk)return false;toast(`${itName(it)} はロックしています`);return true};
function lkSet(tab,i){const it=P.pouch[tab][i];if(!it)return;if(it.lk)delete it.lk;else it.lk=1;sfx('btn',.6);hideTip();renderInv();persist()}
function sortInv(tab){
 const a=P.pouch[tab],L=a.filter(x=>x&&!x.lk),out=[];""")
R(" for(let i=0;i<a.length;i++)a[i]=out[i]||null;\n"," {let k=0;for(let i=0;i<a.length;i++)if(!(a[i]&&a[i].lk))a[i]=out[k++]||null}\n")
R("+(it&&shopOn?`<b class=\"pr\">","+(it&&it.lk?'<i class=\"lkm\"></i>':'')+(it&&shopOn?`<b class=\"pr\">")
R("<button class=\"chip\" id=\"invsort\" style=\"padding:2px 12px;font-size:12px\">整理</button>","<span style=\"display:flex;gap:6px\"><button class=\"chip\" id=\"invsort\" style=\"padding:2px 12px;font-size:12px\">整理</button><button class=\"chip\" id=\"invlock\" style=\"padding:2px 12px;font-size:12px;${lockMode?'background:#c8602a!important;color:#fff!important':''}\">${lockMode?'ロック終了':'ロック'}</button></span>")
R("<small class=\"ivh\">${shopOn?","<small class=\"ivh\" ${lockMode?'style=\"color:#ffc890\"':''}>${lockMode?'アイテムを押すと、ロックする・外す。ロックした物は、捨てる・売る・交換・分解・整理ができません。':shopOn?")
R(" $('invsort').addEventListener("," $('invlock').addEventListener('click',()=>{lockMode=lockMode?0:1;sfx('btn');hideTip();renderInv()});\n $('invsort').addEventListener(")
R("function tapOn(src){\n","function tapOn(src){\n if(lockMode&&src.dg==='inv'&&isOpen('invw')){lkSet(src.tab,+src.i);return}\n")
R("if(a==='keyw')selItem=null}","if(a==='keyw')selItem=null;if(a==='invw')lockMode=0}")
R("function itemMenu(e,tab,i){\n const it=tab==='@eq'?P.eq[i]:P.pouch[tab][i];if(!it)return;","function itemMenu(e,tab,i){\n const it=tab==='@eq'?P.eq[i]:P.pouch[tab][i];if(!it)return;const lk=it.lk;")
R("if(it.cat==='etc'&&MOBS[it.id])h+=`<button data-c=\"dis\">分解する</button>`;","if(it.cat==='etc'&&MOBS[it.id]&&!lk)h+=`<button data-c=\"dis\">分解する</button>`;if(tab!=='@eq')h+=`<button data-c=\"lk\">${lk?'ロックを外す':'ロックする'}</button>`;")
R("if(tab!=='@eq')h+=`<button data-c=\"drop\">","if(tab!=='@eq'&&!lk)h+=`<button data-c=\"drop\">")
R("  if(c==='dis')disAsk(tab,i);","  if(c==='lk'){lkSet(tab,i);return}if(P.pouch[tab]&&P.pouch[tab][i]!==it)return;if(c==='dis')disAsk(tab,i);")
R("function dropToGround(tab,i){if(TRIAL)return;const it=P.pouch[tab][i];if(!it)return;","function dropToGround(tab,i){if(TRIAL)return;const it=P.pouch[tab][i];if(!it||lkNo(it))return;")
R("function sellAsk(tab,i){\n","function sellAsk(tab,i){\n if(lkNo(P.pouch[tab][i]))return;\n")
R("function sell(tab,i,qty){\n const it=P.pouch[tab][i];if(!it)return;","function sell(tab,i,qty){\n const it=P.pouch[tab][i];if(!it||lkNo(it))return;")
R("function disAsk(tab,i){\n const it=P.pouch[tab][i];if(!it||it.cat!=='etc')return;","function disAsk(tab,i){\n const it=P.pouch[tab][i];if(!it||it.cat!=='etc'||lkNo(it))return;")
R(" if(!TR.st)return;const it=P.pouch[tab][i];if(!it)return;const same"," if(!TR.st)return;const it=P.pouch[tab][i];if(!it||lkNo(it))return;const same")
R("a[j].n+=m;it.n-=m;","a[j].n+=m;it.n-=m;if(it.lk)a[j].lk=1;")
R("P.pouch.etc.reduce((s,x)=>s+(x&&x.id===m?x.n:0),0)),n}","P.pouch.etc.reduce((s,x)=>s+(x&&x.id===m&&!x.lk?x.n:0),0)),n}")
R("const x=t[i];if(x&&x.id===m){const a=Math.min(left,x.n)","const x=t[i];if(x&&x.id===m&&!x.lk){const a=Math.min(left,x.n)")
R(".skc .ups{",".cell .lkm{position:absolute;left:1px;top:1px;width:15px;height:15px;z-index:3;pointer-events:none;background:url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Cpath d='M5 8V5.500a3 3 0 0 1 6 0V8' fill='none' stroke='%23241a10' stroke-width='3.600'/%3E%3Cpath d='M5 8V5.500a3 3 0 0 1 6 0V8' fill='none' stroke='%23ffe9a8' stroke-width='1.800'/%3E%3Crect x='3' y='7' width='10' height='7.500' rx='1.500' fill='%23ffc23a' stroke='%23241a10' stroke-width='1.200'/%3E%3Ccircle cx='8' cy='10.700' r='1.300' fill='%23241a10'/%3E%3C/svg%3E\") center/contain no-repeat}.skc .ups{")
R("for(const j in JOBF)for(const k of JOBS[j].skills)if(SK[k].m)","/* v108 会心率を下げた分のつり合い（bal4.py） */\nconst JOBF2={'mage': 1.06, 'archer': 1.3, 'thief': 1.48, 'kensei': 1.18, 'hoshiyomi': 1.24, 'sniper': 0.86, 'paladin': 1.21, 'valkyrie': 1.06, 'bishop': 1.21, 'entertainer': 1.42, 'majokko': 1.24, 'shoukan': 1.24, 'karakuri': 0.86, 'kaitou': 1.27, 'bastion': 1.12, 'tensohime': 1.27, 'kengo': 1.18, 'daikenja': 1.6, 'seishuku': 1.18, 'archbishop': 1.18, 'kageboshi': 1.12, 'manager': 1.18, 'kirameki': 1.33, 'keiyakusha': 1.12, 'sekijo': 1.09, 'bansho': 1.09};for(const j in JOBF2)JOBF[j]=(JOBF[j]||1)*JOBF2[j];\nfor(const j in JOBF)for(const k of JOBS[j].skills)if(SK[k].m)")
R("dex:['技','攻撃とクリティカル・回避が少し上がる']","dex:['技','攻撃と回避が少し上がる']")
# v108 Lv.400からの狩場は、100レベルごとに10体ずつ増える（400台＋10、500台＋20…）
R("P.x=x;P.y=M.ground;P.vx=P.vy=0;P.rope=null;P.ground=true;\n M.spawns.forEach(([t,pi,n])=>{if(!MOBS[t].boss&&t!=='dummy'&&M!==MAPS.trial)n*=MOB_X;","P.x=x;P.y=M.ground;P.vx=P.vy=0;P.rope=null;P.ground=true;\n const xs=spawnPlus(M);let xi=0;\n M.spawns.forEach(([t,pi,n])=>{if(!MOBS[t].boss&&t!=='dummy'&&M!==MAPS.trial){n*=MOB_X;if(xs.k)n+=Math.floor(xs.n/xs.k)+(xi++<xs.n%xs.k?1:0)}")
R("function enterMap(id,x){","function spawnPlus(m){const L=m.bossRoom||m.safe||m===MAPS.trial?[]:(m.spawns||[]).filter(s=>MOBS[s[0]]&&!MOBS[s[0]].boss&&s[0]!=='dummy'),lv=Math.max(0,...L.map(s=>MOBS[s[0]].lv));return{k:L.length,n:lv>=400?(Math.floor(lv/100)-3)*10:0}}\nfunction enterMap(id,x){")
# 全部表示を最初の設定に
R("const full=!!OPT.invFull,","const full=OPT.invFull!==0,")
R("<b>${(p.cri*100).toFixed(1)}%</b>","<b>${Math.min(100,p.cri*100).toFixed(1)}%</b>")
# v109
R("<button class=\"sub\" id=\"sdel\">","<button class=\"sub\" id=\"sren\">名前を変える</button><button class=\"sub\" id=\"sdel\">")
R("$('sdel').disabled=!c;","$('sdel').disabled=!c;$('sren').disabled=!c;")
R("let delArm=0;\n$('sgo')","let delArm=0;\n"+open('inf109.js',encoding='utf8').read()+"$('sgo')")
R(" ptw:{id:'wparty',"," infow:{id:'winfo',t:'キャラクター情報',x:.28,y:.05,r:()=>renderInfo()},\n ptw:{id:'wparty',")
R("v:VER,pv:pvOut(),","v:VER,iq:infQOut(),ie:infEOut(),pv:pvOut(),")
R("pvSeen(o,r);","pvSeen(o,r);infSeen(o,r);")
R("else if(k==='wh'){it=whGet()[a][+b];","else if(k==='inf'){it=(infU===P.uid?P.eq:(infC.get(infU)||{eq:{}}).eq)[a];if(!it)return'';return infU===P.uid?eqBox(it):eqCompare(it)}else if(k==='wh'){it=whGet()[a][+b];")
R("if(b.dataset.c==='info')addLog('',`${o.name}　Lv.${o.lv}　${JOBS[o.job].name}　${MAPS[o.m]?.name||''}`,1);","if(b.dataset.c==='info')infOpen(o.u);")
R("x.dataset.pc==='info'?ptInfo(me?P.uid:u)","x.dataset.pc==='info'?(me||o?infOpen(me?P.uid:u):ptInfo(u))")
R("data-drop=\"inv\" data-tab=\"${tab}\" data-i=\"${i}\" ${it?`data-dg=\"inv\"","data-drop=\"inv\" data-tab=\"${tab}\" data-i=\"${i}\" ${it&&shopOn&&selIt.has(it)?'data-sx=\"1\"':''} ${it?`data-dg=\"inv\"")
R("<small class=\"ivh\" ${lockMode?","${shopOn&&selIt.size?`<div class=\"slb\"><span><b>${selIt.size}枠</b>　合計 <b style=\"color:#ffe08a\">${selVal().toLocaleString()} G</b></span><span><button class=\"chip\" id=\"selgo\" style=\"background:#c8602a!important;color:#fff!important;font-weight:800\">まとめて売る</button> <button class=\"chip\" id=\"selno\">やめる</button></span></div>`:''}<small class=\"ivh\" ${shopOn&&selIt.size?'hidden':''} ${lockMode?")
R("右クリック・ダブルクリックで売る（数字は1個の売値）","右クリック・ダブルクリックで売る（数字は売値）。空き枠からドラッグ、またはアイテムを長押し→ドラッグで、まとめて選べます。")
R(" $('invlock').addEventListener("," {const g=$('selgo');if(g){g.addEventListener('click',selSell);$('selno').addEventListener('click',selClear)}}\n $('invlock').addEventListener(")
R("w.querySelectorAll('.tabs [data-tab]').forEach(b=>b.addEventListener('click',()=>{w.dataset.tab=b.dataset.tab;renderInv();invFit()}));","w.querySelectorAll('.tabs [data-tab]').forEach(b=>b.addEventListener('click',()=>{selIt.clear();w.dataset.tab=b.dataset.tab;renderInv();invFit()}));")
R("if(a==='invw')lockMode=0}","if(a==='invw')lockMode=0;if(a==='shop'||a==='invw')selClear()}")
R("function tapOn(src){\n","function tapOn(src){\n if(selIt.size&&src.dg==='inv'&&isOpen('shop')){const it=P.pouch[src.tab][+src.i];if(selIt.has(it))selIt.delete(it);else if(mqOk(it))selIt.add(it);renderInv();return}\n")
R("function refreshWins(){for(const a in WIN)if(isOpen(a))WIN[a].r()}","function refreshWins(){for(const a in WIN)if(isOpen(a)&&!(a==='invw'&&mq))WIN[a].r()}")
R(".skc .ups{","#dlg.ontop{z-index:40!important}.cell.slx,.cell[data-sx]{outline:3px solid #ffb02a;outline-offset:-2px;filter:brightness(1.12)}#winv .slb{display:flex;justify-content:space-between;align-items:center;gap:8px;min-height:34px;margin:4px 0 0;font-size:13px}#winv .slb+.ivh[hidden]{display:none}.skc .ups{")
# v110 狩場のボスは1分くらいで倒せるHPに
R("/* v082 雑魚のHPを半分に */","/* v082 雑魚のHPを半分に */\n/* v110 狩場を歩いているボス：そのレベルの装備を全部+10にした人が、1人で約60秒（bs.py で計算）。ボス部屋のボスは5分のまま */\nconst FBHP={horn:231000,elder:3090000,volga:5140000,lilith:5790000,roc:5190000,shadowking:5190000,chronoa:20700000,valgas:23800000,zephard:27800000,ende:34900000};for(const k in FBHP)MOBS[k].hp=FBHP[k];")
# v111 どの街にも道具屋
for a,x in(("['astral',500]",700),("['elfin',600]",790),("['sera',800]",680),("['zev',600]",465)):R("[['ware',330],"+a,"[['ware',330],['shop',%d],"%x+a)
# v111 ボスの攻撃は最大HPの割合
R("let d=Math.max(1,Math.round(m.d.atk*m.d.atk/(m.d.atk+p.def*1.1)*(.9+Math.random()*.2)));\n d=Math.max(1,Math.round(d*(1-Math.min(.6,(p.pas?.dr||0)+pbv('dr')))));","const bp=m.d.boss?bossPct(m.d):0;let d=Math.max(1,Math.round((bp?p.mhp*bp:m.d.atk*m.d.atk/(m.d.atk+p.def*1.1))*(.9+Math.random()*.2)));\n d=Math.max(1,Math.round(d*(1-Math.min(bp?.45:.6,(p.pas?.dr||0)+pbv('dr')))));")
R("function hurt(m,sx){","/* ボスの攻撃は最大HPの割合。ふつうの攻撃：狩場のボス12%・部屋のボス18%。突進は×1.4、たたきつけと衝撃波は×1.6。防御が高いと最大3割減、低いと最大2割5分増 */\nfunction bossPct(d){const a=d.atk0||d.atk,r=a/(a+P.def*1.1);return(d.room?.18:.12)*(d.mul||1)*Math.max(.7,Math.min(1.25,r/.45))}\nfunction hurt(m,sx){")
R("hurt({d:{...m.d,atk:m.d.atk*t.mul}},m.x);","hurt({d:{...m.d,atk:m.d.atk*t.mul,atk0:m.d.atk,mul:t.mul}},m.x);")
R("hurt({d:{...g.d,atk:g.d.atk*1.6}},w.x)","hurt({d:{...g.d,atk:g.d.atk*1.6,atk0:g.d.atk,mul:1.6}},w.x)")
# v111 ペットは通った所をまとめて拾う
R("const d=Math.hypot(c.x-(pd.magnet?p.x:PET.x),(c.y-PET.y)*(pd.magnet?.6:1.5));if(d<R)list.push([d,c])}","const pa=Math.min(PET.lx??PET.x,PET.x),pb=Math.max(PET.lx??PET.x,PET.x),nx=Math.max(pa,Math.min(pb,c.x)),d=Math.hypot(c.x-(pd.magnet?p.x:nx),(c.y-PET.y)*(pd.magnet?.6:1.5));if(d<R)list.push([d,c])}PET.lx=PET.x;")
R("list.sort((a,b)=>a[0]-b[0]).slice(0,pd.magnet?4:1).forEach(([,c])=>{if(collect(c,pd.magnet&&list.length>1)&&pd.magnet){c.ft=.35}});}","{let gd=0,k=0;pkMute=0;list.sort((a,b)=>a[0]-b[0]).slice(0,60).forEach(([,c])=>{const v=coins.includes(c)?c.v:0;if(collect(c,list.length>1)){gd+=v;k++;pkMute=1;if(pd.magnet)c.ft=.35}});pkMute=0;if(gd&&list.length>1)slog(`${gd.toLocaleString()} G を手に入れました`,'gd')}}")
R("function collect(c,quiet){","let pkMute=0;\nfunction collect(c,quiet){")
R("if(coins.includes(c)){sfx('coin',.6);p.gold+=c.v;if(!quiet)","if(coins.includes(c)){if(!pkMute)sfx('coin',.6);p.gold+=c.v;if(!quiet)")
R(" sfx('item',.6);c.fly=1;c.ft=.15;slog("," if(!pkMute)sfx('item',.6);c.fly=1;c.ft=.15;slog(")
# v112 ボスの攻撃の型
_a=s.index("function bossAI(m,dt){");_b=s.index("/* 敵の攻撃：赤い範囲を出し",_a);assert _b-_a<400
s=s[:_a]+open('boss112.js',encoding='utf8').read()+s[_b:]
R("function updateWaves(dt){\n","function updateWaves(dt){\n updateBZ(dt);\n")
R("mobs.forEach(m=>{if(!m.dead&&!m.dying)drawTel(m)});mobs.forEach(drawMob);","mobs.forEach(m=>{if(!m.dead&&!m.dying)drawTel(m)});drawBZ();mobs.forEach(drawMob);")
R("if(m.born>0){m.born-=1/60;","if(m.hid!=null&&!m.dying)al*=m.hid;if(m.born>0){m.born-=1/60;")
R("SUMS.forEach(s=>{s.x=x;s.y=M.ground});DOMES=[];","SUMS.forEach(s=>{s.x=x;s.y=M.ground});DOMES=[];BZ=[];BO=[];")
R("Object.assign(m,spawnMob(m.type,m.pi));m.mine=0;","Object.assign(m,spawnMob(m.type,m.pi));m.bk=null;m.hid=1;m.hy=null;m.cast=0;m.pu=0;m.mine=0;")
R("  if(m.tel){m.tel.t+=dt;","  if(m.bk&&(m.tel||P.hp<=0||!(m.d.room||m.aggro>0))){if(m.tel){m.y=m.bk.hy;m.x=Math.max(m.x0,Math.min(m.x1,m.x));m.bk=null;m.hy=null;m.hid=1}else{blinkTick(m,dt);continue}}\n  if(m.tel){m.tel.t+=dt;")
# v112 回避率は最大50%
R("p.eva=Math.min(.6,","p.eva=Math.min(.5,")
# v112 同時出撃・確定ドロップ
_a=s.index("let myBoss='',bossAsk=new Set();");_b=s.index("function updateMobs(dt){",_a);assert _b-_a<1800
s=s[:_a]+open('gate112.js',encoding='utf8').read()+s[_b:]
R("myBoss=party?(myParty||''):'';enterMap(rid,200);","myBoss=typeof party==='string'?party:'';enterMap(rid,200);")
R("party?`パーティーで${nm}に入りました。仲間に知らせました。`","party?`みんなで${nm}に出撃しました。`")
R("const go=(party)=>{if(P.lv<B.min){toast('Lv.'+B.min+'から入れます');return}d.style.display='none';enterBoss(party,rid)};","const near=inP?bsMates(rid):[],go=(party)=>{if(P.lv<B.min){toast('Lv.'+B.min+'から入れます');return}d.style.display='none';party?bsStart(rid):enterBoss(0,rid)};")
R("b.textContent='パーティーで入る';b.disabled=!inP;","b.textContent=near.length?`みんなで出撃（${near.length+1}人）`:'みんなで出撃';b.disabled=!near.length;")
R("(inP?'':'\\n（パーティーで入るには、先にパーティーを組もう）')","(near.length?`\\n同じ場所にいる仲間：${near.map(o=>o.name).join('・')}\\n出撃すると全員が同時に入ります。途中からは入れません。`:inP?'\\n（みんなで入るには、仲間もこの街に集まろう）':'\\n（みんなで入るには、先にパーティーを組もう）')")
R(" d.querySelector('p').textContent=n.hi+`\\n\\nボス："," const near=inP?bsMates(rid):[];d.querySelector('p').textContent=n.hi+`\\n\\nボス：");R("const near=inP?bsMates(rid):[],go=","const go=")
R("infSeen(o,r);","infSeen(o,r);bsRecv(o,r);")
R("iq:infQOut(),","bs:bsOut,bi:BROOMS[mapId]?myBoss:'',iq:infQOut(),")
R("filter(o=>o.m===mapId&&o.pty===myParty)}\nfunction syncRoomBoss","filter(o=>o.m===mapId&&o.pty===myParty&&o.bi===myBoss)}\nfunction syncRoomBoss")
R("m.d.boss?makeCls(makeItem(m.d.lv),rollCls(m.d.lv,1)):dropGear(m.d.lv)","m.d.boss?bossGear(m.d.lv):dropGear(m.d.lv)")
import re as _re
_n=len(_re.findall(r"bossInvites\(",s));s=_re.sub(r"bossInvites\([^)]*\);?","",s);print('bossInvites',_n)
R("const it=makeCls(makeItem(m.d.lv,{slot:['wpn','body','head','ring','neck','shoes','cape','glove'][Math.floor(Math.random()*8)],lv:m.d.lv}),rollCls(m.d.lv,1));it.r=2;","const it=bossGear(m.d.lv,1);it.r=2;")
# v112 ボスの同期・わく速さ3倍
R("function startTel(m,k){\n const d=m.d,dir=P.x>=m.x?1:-1;","function startTel(m,k){\n const d=m.d,dir=(d.boss?BT.x:P.x)>=m.x?1:-1;")
R("for(const m of mobs){\n  if(m.dead){m.resp-=dt;","for(const m of mobs){\n  let hst=null;if(m.d.boss&&!TRIAL){hst=bossHost();if(!hst)bossOut(m);else if(hst!=='wait')bossFollow(m,hst,dt)}\n  if(m.dead){m.resp-=dt;")
R("  if(m.bk&&(m.tel||P.hp<=0||!(m.d.room||m.aggro>0))){","  if(hst){wipeTick(m);if(m.tel){if(m.bk){m.y=m.bk.hy;m.bk=null;m.hy=null;m.hid=1}m.tel.t+=dt;if(m.tel.t>=m.tel.dur){resolveTel(m);m.tel=null}}continue}\n  if(m.bk&&(m.tel||!(P.hp>0||bossPart().some(o=>o.hp>0))||!(m.d.room||m.aggro>0))){")
R("if(m.d.boss&&!m.frz&&P.hp>0&&(m.d.room||m.aggro>0)){","if(m.d.boss&&!m.frz&&(P.hp>0||bossPart().some(o=>o.hp>0))&&(m.d.room||m.aggro>0)){")
R("else{m.dir=P.x>m.x?1:-1;m.x+=m.dir*m.d.spd*dt}}","else{const nx=m.nx??P.x;if(Math.abs(nx-m.x)>20){m.dir=nx>m.x?1:-1;m.x+=m.dir*m.d.spd*dt}}}")
R("m.resp=m.d.resp||7}continue}","m.resp=m.d.resp||7/3}continue}")
R("DOMES=[];BZ=[];BO=[];","DOMES=[];BZ=[];BO=[];bEv=[];bzH=false;bzO=null;bzIn=performance.now();")
R("infSeen(o,r);bsRecv(o,r);","infSeen(o,r);bsRecv(o,r);bzRecv(o,r);")
R("bs:bsOut,bi:","bz:bzO&&bzO[1]===mapId&&bzH?bzO:0,bs:bsOut,bi:")
R("m.aggro=Math.max(0,m.aggro-dt);wipeTick(m);","m.aggro=Math.max(0,m.aggro-dt);if(!hst)wipeTick(m);")
R("  if(hst){wipeTick(m);if(m.tel){","  if(hst){if(m.tel){")
_a=s.index("m.tel={k:'wipe',t:ph,");_b=s.index("で防ごう')}}",_a)+len("で防ごう')")
_w=s[_a:_b];s=s[:_a]+"if(m.bk){m.y=m.bk.hy;m.bk=null;m.hy=null;m.hid=1}bEv.push([++bEvN,'wipe','',0,0,1,0,1]);if(bEv.length>3)bEv.shift();wipeGo(m,ph)"+s[_b:]
R("function wipeTick(m){","function wipeGo(m,ph){"+_w+"}\nBATK.wipe=m=>{if(m.bk){m.y=m.bk.hy;m.bk=null;m.hy=null;m.hid=1}wipeGo(m,0);return 0};\nfunction wipeTick(m){")
# v112 ボスの報酬は、いっしょに戦った人全員に必ず
R("bi:BROOMS[mapId]?myBoss:'',","bi:BROOMS[mapId]?myBoss:'',bc:bcOut&&performance.now()<bcT?bcOut:'',")
R("if(m.d.room){bossClear=1;","if(m.d.room){bossClear=1;if(myBoss){bcOut=myBoss;bcT=performance.now()+120000;sendPresence(true)}")
R("let bEv=[],bEvN=0,","let bcOut='',bcT=0,bEv=[],bEvN=0,")
R("bsRecv(o,r);bzRecv(o,r);","bsRecv(o,r);bzRecv(o,r);if(r.bc&&myBoss&&r.bc===myBoss&&!bossClear&&playing&&BROOMS[mapId]){const g=mobs.find(m=>m.d.room&&!m.dead&&!m.dying);if(g){g.hp=0;kill(g)}}")
R("gainExp(Math.max(1,Math.round(m.d.exp*k*.1)))}return}","gainExp(Math.max(1,Math.round(m.d.exp*k*.1)));if(m.d.boss){dropAt(m.x,m.y,bossGear(m.d.lv));questKill(m.type)}}return}")
R("function dropAt(x,y,it){drops.push({","function dropAt(x,y,it){drops.push({kp:it.cat==='eq'&&mobs.some(m=>m.d.boss&&m.dying)?1:0,")
R("if(c.t>90&&!c.own&&!c.rem)c.done=1}","if(c.t>(c.kp?600:90)&&!c.own&&!c.rem)c.done=1}")
# v114 経験値さらに1.5倍・ロープなし・召喚の絵・マクロ
R("const EXP_X=1.3;","const EXP_X=1.95;")
R(" mapId=id;M=MAPS[id];"," mapId=id;M=MAPS[id];M.ropes=[];")
R("function renderKeys(){\n",open('mac113.js',encoding='utf8').read()+"function renderKeys(){\n")
R("else if(a.startsWith('it:'))useItemId(a.slice(3))}","else if(a.startsWith('it:'))useItemId(a.slice(3));else if(a.startsWith('mc:')&&pressed[a])macGo(+a.slice(3))}macTick();")
R("uid:P.uid,party:","mac:P.mac,uid:P.uid,party:")
R("uid:uidOk(s.uid)?s.uid:newUid(),","mac:macClean(s.mac),uid:uidOk(s.uid)?s.uid:newUid(),")
R("function bindName(a){if(!a)return'';","function bindName(a){if(!a)return'';if(a.startsWith('mc:'))return'マクロ'+(+a.slice(3)+1);")
R(" else if(a&&ACTS[a]){cls='a';inner=ACTS[a]}\n const lab"," else if(a&&a.startsWith('mc:')){cls='s';inner=macIc(+a.slice(3))}\n else if(a&&ACTS[a]){cls='a';inner=ACTS[a]}\n const lab")
R(" else if(ACTS[a]){cls='a';inner=ACTS[a]}\n return`<div class=\"q "," else if(a.startsWith('mc:'))inner=macIc(+a.slice(3));\n else if(ACTS[a]){cls='a';inner=ACTS[a]}\n return`<div class=\"q ")
R("data-a=\"${a}\">${ACTS[a]}</div>`),\n];","data-a=\"${a}\">${ACTS[a]}</div>`),...[0,1,2,3,4].filter(n=>!used.has('mc:'+n)).map(n=>`<div class=\"ky s\" data-dg=\"macro\" data-n=\"${n}\">${macIc(n)}</div>`)];")
R(" else if(src.dg==='skill'||src.dg==='act'||src.dg==='useid'){\n"," else if(src.dg==='skill'&&dz==='mac'){macSet(+t.n,+t.k,src.id);return}\n else if(src.dg==='mac'){const L=P.mac[+src.n],k=+src.k;if(dz==='mac'){const T=P.mac[+t.n],j=+t.k;[L[k],T[j]]=[T[j],L[k]]}else L[k]=null;refreshWins();persist();return}\n else if(src.dg==='skill'||src.dg==='act'||src.dg==='useid'||src.dg==='macro'){\n")
R("  const a=src.dg==='skill'?'sk:'+src.id:src.dg==='useid'?","  const a=src.dg==='macro'?'mc:'+src.n:src.dg==='skill'?'sk:'+src.id:src.dg==='useid'?")
R("function tapOn(src){\n","function tapOn(src){\n if(isOpen('macw')&&src.dg==='mac'){P.mac[+src.n][+src.k]=null;hideTip();refreshWins();persist();return}\n if(isOpen('macw')&&src.dg==='skill'){const k=P.mac[macTab].indexOf(null);if(k<0)toast('マクロがいっぱいです');else macSet(macTab,k,src.id);return}\n")
R("const it=src.dg==='act'?src.a:src.dg==='skill'?","const it=src.dg==='act'?src.a:src.dg==='macro'?'mc:'+src.n:src.dg==='skill'?")
R(" infow:{id:'winfo',"," macw:{id:'wmac',t:'マクロ',x:.46,y:.1,r:()=>renderMac()},\n infow:{id:'winfo',")
R("<div class=\"skhd\"><span>${J.name}</span>","<div class=\"skhd\"><span>${J.name}</span><button class=\"chip\" id=\"skmac\" style=\"padding:2px 14px;font-weight:800\">マクロ</button>")
R(" w.querySelectorAll('[data-skm]').forEach("," $('skmac').addEventListener('click',()=>openWin('macw'));\n w.querySelectorAll('[data-skm]').forEach(")
R(".skc .ups{",".mcg{display:grid;grid-template-columns:repeat(10,minmax(0,1fr));gap:5px;margin-top:10px}.mcg .cell{width:auto;height:46px;min-width:0}.mcg .cell .ic{width:40px;height:40px}.mcn{position:absolute;left:2px;top:0;font-size:9px;z-index:3;color:#8a5c20;pointer-events:none}.ic.mcic{display:flex!important;align-items:center;justify-content:center;font-style:normal;font-weight:900;color:#fff2c0!important;background:linear-gradient(#c8502a,#7a1f3a)!important;border:1px solid #ffe08a;border-radius:7px;text-shadow:0 1px 2px #3a0a10;box-shadow:none!important}#qs .q .mcic{width:28px;height:22px;font-size:12px;top:62%}.ky .mcic{width:28px;height:24px;font-size:12px}.cell .mcic{width:40px;height:40px;font-size:17px}.skc .ups{")
R("空中やロープの途中でも","空中でも")
# 召喚の絵（メニー・フェイツの絵をドットにしたもの）
R("const beast=(t,X,Y,s,d)=>{","const beast=(t,X,Y,s,d)=>{if(sumOk(t)){cx.save();cx.translate(X,Y);cx.scale(-d,1);sumDraw(t,s*.9,1);cx.restore();return}")
R("cx.scale(-s.dir,1);cx.drawImage(im,-im.lw/2,-im.lh+d.h*.12,im.lw,im.lh);cx.restore()}}","cx.scale(-s.dir,1);if(sumOk(s.sk.beast)){const w=s.o||P;sumDraw(s.sk.beast,1,s.lunge>0||Math.abs((s.lx??s.x)-s.x)>.6);s.lx=s.x}else cx.drawImage(im,-im.lw/2,-im.lh+d.h*.12,im.lw,im.lh);cx.restore()}}")
R("tx=w.x-w.dir*(56+s.n*46),","tx=w.x-w.dir*((s.sk.beast==='sm_dragon'?104:66)+s.n*58),")
# 椅子
R("function toggleSit(){const p=P;if(!p||p.hp<=0)return;if(p.sit){p.sit=false;return}if(!countItem('chair')){toast('椅子を持っていないので座れません（道具屋で買えます）');return}if(!p.ground||p.rope)return;p.sit=true;p.sitT=0;slog('椅子に座りました。HPとMPの回復が早くなります','it')}\n",open('chair113.js',encoding='utf8').read())
R("eq:'装備',use:'消費',etc:'その他'}","eq:'装備',use:'消費',etc:'その他',chair:'椅子'}")
R("const MAXS={use:9999,etc:9999};","const MAXS={use:9999,etc:9999,chair:1};")
R("function emptyPouch(){return{eq:Array(24).fill(null),","function emptyPouch(){return{chair:Array(24).fill(null),eq:Array(24).fill(null),")
R("  pouch:{eq:[...pc.eq],use:[...pc.use],etc:[...pc.etc]},iid","  chair:CHAIRS[s.chair]?s.chair:'',pouch:{eq:[...pc.eq],use:[...pc.use],etc:[...pc.etc],chair:(Array.isArray(pc.chair)?pc.chair:Array(24).fill(null)).map(x=>x&&CHAIRS[x.id]?x:null)},iid")
R("mac:P.mac,uid:P.uid,party:","mac:P.mac,chair:P.chair,uid:P.uid,party:")
R(" {const a=P.pouch.use||[];for(let i=0;"," {const a=P.pouch.use||[];for(let i=0;i<a.length;i++)if(a[i]&&a[i].id==='chair'){const j=P.pouch.chair.indexOf(null);if(j>=0){P.pouch.chair[j]={cat:'chair',id:'wood',n:1};a[i]=null}}}\n {const a=P.pouch.use||[];for(let i=0;")
R("if(d.chair){toggleSit();return}","if(d.chair){const i=p.pouch.use.findIndex(x=>x&&x.id==='chair'),j=p.pouch.chair.indexOf(null);if(i>=0&&j>=0){p.pouch.use[i]=null;p.pouch.chair[j]=chairIt('wood');uiDirty()}toggleSit('wood');return}")
s=s.replace(",{id:'chair'}];","];",1)
RA("of['eq','use','etc']","of['eq','use','etc','chair']")
R("&&['eq','use','etc'].every","&&['eq','use','etc','chair'].every")
R("let invPg={eq:0,use:0,etc:0};","let invPg={eq:0,use:0,etc:0,chair:0};")
R("const need={eq:0,use:0,etc:0};","const need={eq:0,use:0,etc:0,chair:0};")
R("function itName(it){return it.cat==='eq'?","function itName(it){return it.cat==='chair'?CHAIRS[it.id].name:it.cat==='eq'?")
R("function itColor(it){return it.cat==='eq'?","function itColor(it){return it.cat==='chair'?'#ffd86a':it.cat==='eq'?")
R("function sellPrice(it){return it.cat==='eq'?","function sellPrice(it){return it.cat==='chair'?Math.round(CHAIRS[it.id].price*.5):it.cat==='eq'?")
R("if(!it)return'';const gl=eqGlow(it);","if(!it)return'';if(it.cat==='chair')return`<i class=\"ic pic chair\"><img src=\"${CHR.pic(it.id,48)}\" draggable=\"false\"></i>`+(extra||'');const gl=eqGlow(it);")
R("const im=ICO.image(it);if(im&&im.complete&&im.naturalWidth)cx.drawImage(im,-16,-21,32,32);","const im=it.cat==='chair'?chairImg(it.id):ICO.image(it);if(im&&im.complete&&im.naturalWidth){const z=it.cat==='chair'?46:32;cx.drawImage(im,-z/2,11-z,z,z)}")
R(" if(o.c==='etc'&&ETCN[o.id])"," if(o.c==='chair'&&CHAIRS[o.id])return{cat:'chair',id:o.id,n:1};\n if(o.c==='etc'&&ETCN[o.id])")
R("const same=it.cat!=='eq'&&!(USE","const same=it.cat!=='eq'&&it.cat!=='chair'&&!(USE")
R("  else if(it.cat==='use')useItemId(it.id);\n }else if(src.dg==='wh')","  else if(it.cat==='use')useItemId(it.id);\n  else if(it.cat==='chair')toggleSit(it.id);\n }else if(src.dg==='wh')")
R("  if(it.cat==='use')return useTip(it.id,`<small>${it.n}個","  if(it.cat==='chair')return chairTip(it.id)+(k==='inv'?'<small>ダブルクリックで座る・立つ</small>':'');\n  if(it.cat==='use')return useTip(it.id,`<small>${it.n}個")
R("if(it.cat==='eq')return eqCompare(it);const n=`<small>交換に","if(it.cat==='eq')return eqCompare(it);if(it.cat==='chair')return chairTip(it.id);const n=`<small>交換に")
R(" if(k==='use')return USE[a]?"," if(k==='chair')return chairTip(a);\n if(k==='use')return USE[a]?")
R(":[eo2.includes(x.id)?",":tab==='chair'?[CHAIRS[x.id].price]:[eo2.includes(x.id)?")
R("PET.s.owned.includes(id)}));return[...SHOP","PET.s.owned.includes(id)}));if(SHOPK==='chair')return Object.values(CHAIRS).map(d=>({chair:d.id,price:d.price}));return[...SHOP")
R("w.innerHTML=`<div class=\"shop\">${gs.map((g,i)=>g.pet?","const own=chairOwned(),st=w.scrollTop;w.innerHTML=`${SHOPK==='pet'?'':`<div class=\"tabs shtb\"><button data-shk=\"item\" class=\"${SHOPK==='item'?'on':''}\">道具・武器</button><button data-shk=\"chair\" class=\"${SHOPK==='chair'?'on':''}\">椅子</button></div>`}<div class=\"shop\">${gs.map((g,i)=>g.chair?`<div class=\"gd chg\" data-tip=\"chair:${g.chair}\"><img src=\"${CHR.pic(g.chair,48)}\"><div class=\"tx\"><b>${CHAIRS[g.chair].name}</b><small>${CHAIRS[g.chair].tip}　<span style=\"color:#ffe08a\">${g.price.toLocaleString()} G</span>${own.includes(g.chair)?'　<b style=\"color:#9af0a0\">持っている</b>':''}</small></div><button data-b=\"${i}\" data-q=\"1\" ${P.gold<g.price?'disabled':''}>買う</button></div>`:g.pet?")
R(" w.querySelectorAll('[data-b]').forEach(b=>b.addEventListener('click',()=>{const g=gs[+b.dataset.b];"," w.scrollTop=st;w.querySelectorAll('[data-shk]').forEach(b=>b.addEventListener('click',()=>{SHOPK=b.dataset.shk;hideTip();w.scrollTop=0;renderShop();if(isOpen('invw')){WIN.invw.body.dataset.tab=SHOPK==='chair'?'chair':'eq';selIt.clear();renderInv()}}));\n w.querySelectorAll('[data-b]').forEach(b=>b.addEventListener('click',()=>{const g=gs[+b.dataset.b];if(g.chair)return chairAsk(g);")
R("if(!g||g.own)return;","if(!g||g.own)return;if(g.chair)return chairAsk(g);")
R("function renderShop(){\n","function chairAsk(g){const d=CHAIRS[g.chair],b=$('dlg'),bs=b.querySelector('.bs');if(P.gold<d.price){toast('お金が足りない');return}hideTip();bs.innerHTML='';b.querySelector('h3').textContent='椅子を買う';b.querySelector('p').innerHTML=`<b>${d.name}</b> を <b style=\"color:#b07a10\">${d.price.toLocaleString()} G</b> で買いますか？<br><small>のこり ${(P.gold-d.price).toLocaleString()} G${chairOwned().includes(d.id)?'　（同じ椅子をもう持っています）':''}</small>`;b.querySelector('canvas').getContext('2d').clearRect(0,0,300,300);const ok=document.createElement('button');ok.className='pri';ok.textContent='買う';ok.addEventListener('click',()=>{b.style.display='none';if(P.gold<d.price)return;if(!addItem(chairIt(d.id))){toast('椅子欄がいっぱい');return}P.gold-=d.price;P.chair=d.id;sfx('buy');toast(d.name+' を買った（座るキーか、ダブルクリックで座る）');refreshWins();persist()});const no=document.createElement('button');no.textContent='やめる';no.addEventListener('click',()=>b.style.display='none');bs.append(ok,no);b.style.display='block'}\nfunction renderShop(){\n")
R("u:P.uid,pl:","cr:P.sit?P.chair:'',u:P.uid,pl:")
R("o.name=String(r.n||'冒険者')","o.cr=typeof r.cr==='string'&&Object.hasOwn(CHAIRS,r.cr)?r.cr:'';o.name=String(r.n||'冒険者')")
R("drawChibi(o.x,o.y,o.dir,o.pose,o.walkT,lookOf(o.job,o.look,o.ev),1,'ch_'+o.job);","if(o.pose==='sit'&&o.cr){if(o.x>cam.x-260&&o.x<cam.x+VW+260)CHR.draw(o.cr,o.x,o.y,o.dir,(a,b,d)=>DOT.draw(a,b,d,'sit',0,lookOf(o.job,o.look,o.ev),1,'ch_'+o.job))}else drawChibi(o.x,o.y,o.dir,o.pose,o.walkT,lookOf(o.job,o.look,o.ev),1,'ch_'+o.job);")
R("drawChibi(P.x,P.y,P.dir,P.pose,P.walkT,myLook(),blink?.45:1,'ch_'+P.job);","if(P.pose==='sit'&&P.chair)CHR.draw(P.chair,P.x,P.y,P.dir,(a,b,d)=>DOT.draw(a,b,d,'sit',0,myLook(),blink?.45:1,'ch_'+P.job));else drawChibi(P.x,P.y,P.dir,P.pose,P.walkT,myLook(),blink?.45:1,'ch_'+P.job);")
R("bubble(o.msg,o.x,o.y-90)","bubble(o.msg,o.x,o.y-90-(o.pose==='sit'&&o.cr?CHR.up(o.cr):0))")
R("bubble(P.msg,P.x,P.y-90)","bubble(P.msg,P.x,P.y-90-(P.pose==='sit'&&P.chair?CHR.up(P.chair):0))")
R("E(0,0,14,3.500,'rgba(30,20,40,.28)',null);cx.scale(dir,1);","if(!CHR.on)E(0,0,14,3.500,'rgba(30,20,40,.28)',null);cx.scale(dir,1);")
R(".skc .ups{",".shtb{margin-bottom:8px}.chg img{width:56px;height:56px;flex:none;background:linear-gradient(#a8d4f0,#d8ecd0);border-radius:8px}.ic.pic.chair{background:none!important}.ic.pic.chair img{width:100%;height:100%;display:block}.skc .ups{")
# そこら辺のボスは全体攻撃なし
R("function wipeTick(m){if(!m.d.wipe||","function wipeTick(m){if(!m.d.wipe||!m.d.room||")
R(" const S=BSET[m.type]||['slam','charge'],rage"," const S0=BSET[m.type]||['slam','charge'],S=m.d.room?S0:[...new Set([...S0.filter(k=>k!=='safe'),'blink'])],rage")
R("if(camp){L=['blink','rain','beam'].filter(k=>k!==m.lastA);","if(camp){L=m.d.room?['blink','rain','beam'].filter(k=>k!==m.lastA):['blink'];")
R("function drawSums(){","const SUMI=new Image();SUMI.src='images/dot/summ.webp';const SUMQ={sm_wolf:[0,0,97,86],sm_bird:[98,0,113,114],sm_dragon:[212,0,231,152]},sumOk=t=>SUMQ[t]&&SUMI.complete&&SUMI.naturalWidth;\n/* 足もと中央を原点に描く。鳥と竜は羽ばたくように横幅を、狼は走るように傾きを変える */\nfunction sumDraw(t,s=1,run=0){const q=SUMQ[t],T=performance.now()/1000,o=cx.imageSmoothingEnabled;cx.imageSmoothingEnabled=false;cx.scale(s,s);if(t==='sm_wolf'){if(run){cx.rotate(Math.sin(T*16)*.07);cx.translate(0,-Math.abs(Math.sin(T*16))*5)}else cx.scale(1,1+Math.sin(T*3)*.012)}else cx.scale(1-Math.max(0,Math.sin(T*(t==='sm_bird'?9:5)))*.16,1+Math.sin(T*(t==='sm_bird'?9:5))*.03);cx.drawImage(SUMI,q[0],q[1],q[2],q[3],-(q[2]>>1),-q[3],q[2],q[3]);cx.imageSmoothingEnabled=o}\nfunction drawSums(){")
# 椅子は別に描くので、体の絵から木の椅子を外す
R("if(sit){S('M-16 -34H-11V0H-16Z','#a8703a')","if(0){S('M-16 -34H-11V0H-16Z','#a8703a')")
R("if(sit){BX(-17,-15,32,7,3,'#c88a4a','#4a2c18',1.4)","if(0){BX(-17,-15,32,7,3,'#c88a4a','#4a2c18',1.4)")
# 倉庫の枠をお金で増やす
R("const WH_N=96;let whTab='eq';","const WH_N=96,WH_MAX=300,WH_ADD=12;let whTab='eq';\nconst whN=w=>{const o={};for(const t of['eq','use','etc','chair']){const v=Math.floor(+(w&&w.n&&w.n[t])||0);o[t]=Math.max(WH_N,Math.min(WH_MAX,WH_N+Math.floor((v-WH_N)/WH_ADD)*WH_ADD))}return o},whCost=n=>Math.round(20000*Math.pow(1.4,(n-WH_N)/WH_ADD)/1000)*1000;\nfunction whAsk(){const t=whTab,n=whGet().n[t];if(n>=WH_MAX)return;const c=whCost(n),d=$('dlg'),bs=d.querySelector('.bs');bs.innerHTML='';hideTip();d.querySelector('h3').textContent=`倉庫（${TABN[t]}）の枠を増やす`;d.querySelector('p').innerHTML=`${TABN[t]}の枠を <b>${n} → ${n+WH_ADD}</b> に増やします。<br>必要なお金：<b style=\"color:${P.gold>=c?'#b07a10':'#d83a3a'}\">${c.toLocaleString()} G</b>（持っている ${Math.floor(P.gold).toLocaleString()} G）<br><small>増えた枠は、ほかのキャラでも使えます。最大 ${WH_MAX} 枠まで。</small>`;d.querySelector('canvas').getContext('2d').clearRect(0,0,300,300);const ok=document.createElement('button');ok.className='pri';ok.textContent='増やす';ok.disabled=P.gold<c;ok.addEventListener('click',()=>{d.style.display='none';const w=whGet();if(P.gold<c||w.n[t]!==n||!isOpen('whw'))return;w.n[t]=n+WH_ADD;if(!whSet(w))return;P.gold-=c;sfx('buy');toast(`倉庫の${TABN[t]}の枠が ${n+WH_ADD} になった！`);whDone()});const no=document.createElement('button');no.textContent='やめる';no.addEventListener('click',()=>d.style.display='none');bs.append(ok,no);d.style.display='block'}")
R("const o={gold:Math.max(0,Math.floor(+w.gold||0))};","const o={gold:Math.max(0,Math.floor(+w.gold||0)),n:whN(w)};")
R("const o={gold:Math.max(0,Math.min(1e15,Math.floor(+w.gold||0)))};","const o={gold:Math.max(0,Math.min(1e15,Math.floor(+w.gold||0))),n:whN(w)};")
RA("Array.from({length:WH_N},(_,i)","Array.from({length:o.n[t]},(_,i)")
R("b=Array(WH_N).fill(null);if(t==='eq')","b=Array(w.n[t]).fill(null);if(t==='eq')")
R("${a.filter(Boolean).length} / ${WH_N}</small></div>","${a.filter(Boolean).length} / ${a.length}（最大${WH_MAX}）</small>${a.length<WH_MAX?`<button class=\"chip\" id=\"whplus\" style=\"padding:2px 8px;font-size:12px\">＋${WH_ADD}枠　${whCost(a.length).toLocaleString()} G</button>`:'<small style=\"color:#9af0a0\">枠はMAX</small>'}</div>")
R(" $('whsort').addEventListener("," {const x=$('whplus');if(x)x.addEventListener('click',whAsk)}\n $('whsort').addEventListener(")
R("const whEmpty=w=>!w.gold&&","const whEmpty=w=>!w.gold&&!Object.values(w.n||{}).some(v=>v>WH_N)&&")
R("for(const k in MOBS)if(MOBS[k].exp>1)MOBS[k].exp=Math.round(MOBS[k].exp*EXP_X);","for(const k in MOBS)if(MOBS[k].exp>1)MOBS[k].exp=Math.round(MOBS[k].exp*EXP_X*(MOBS[k].room?3:1)); // みんなで戦うボスは3倍")
# v114 運命のサイコロ
R("function enhPut(it){",open('dice114.js',encoding='utf8').read()+"function enhPut(it){")
R("const ACTS={enhw:'装備強化',","const ACTS={enhw:'装備強化',dicew:'運命のサイコロ',")
R(" enhw:{id:'wenh',"," dicew:{id:'wdice',t:'運命のサイコロ',x:.3,y:.1,r:()=>renderDice()},\n enhw:{id:'wenh',")
R('<button id="menh" data-a="enhw"><span>装備強化</span><kbd></kbd></button>','<button id="menh" data-a="enhw"><span>装備強化</span><kbd></kbd></button><button id="mdice" data-a="dicew"><span>運命のサイコロ</span><kbd></kbd></button>')
R("$('menh').addEventListener('click',()=>toggleWin('enhw'));","$('menh').addEventListener('click',()=>toggleWin('enhw'));$('mdice').addEventListener('click',()=>toggleWin('dicew'));")
R("estone:'強化石',","fdice:'運命のサイコロ',estone:'強化石',")
R("estone:'#6ab4ff',","fdice:'#c88aff',estone:'#6ab4ff',")
R("const STONES={\n","const STONES={\n fdice:{tag:'装備の追加能力を変えるサイコロ',use:'メニューの「運命のサイコロ」に装備を置いて1個使うと、緑の追加能力が、種類も数値もランダムに変わる。',get:'敵が落とす（5%）。ボスは「ボスのレベルの4分の1」個落とす'},\n")
R("eo2=['estone','lstone'];","eo2=['estone','lstone','fdice'];")
R(" else{const m=M[it.id];if(m)"," else if(it.id==='fdice')s=p('M32 6L56 18V44L32 58L8 44V18Z','#c88aff')+p('M32 6L56 18L32 31L8 18Z','#f0d8ff')+p('M32 31L56 18V44L32 58Z','#9a5ae0')+[[32,18,4],[17,33,3.4],[23,45,3.4],[41,42,3.2],[48,32,3.2],[44.5,37,3.2]].map(q=>`<circle cx=\"${q[0]}\" cy=\"${q[1]}\" r=\"${q[2]}\" fill=\"${q[1]<20?'#e8385a':'#fff6d8'}\" stroke-width=\"1.4\"/>`).join('');\n else{const m=M[it.id];if(m)")
R("if(isStone(it))h+=`<button data-c=\"oenh\">装備強化を開く</button>`;","if(it.id==='fdice'&&it.cat==='etc')h+=`<button data-c=\"odice\">サイコロの窓を開く</button>`;else if(isStone(it))h+=`<button data-c=\"oenh\">装備強化を開く</button>`;if(it.cat==='eq'&&it.opt&&it.opt.length)h+=`<button data-c=\"dice\">運命のサイコロを使う</button>`;")
R("else if(c==='oenh')openWin('enhw');","else if(c==='oenh')openWin('enhw');else if(c==='odice')openWin('dicew');else if(c==='dice'){openWin('dicew');dicePut(it)}")
R("  else if(it.cat==='chair')toggleSit(it.id);","  else if(it.cat==='chair')toggleSit(it.id);\n  else if(it.id==='fdice')openWin('dicew');")
R("  else if(dz==='enh')enhPut(it);","  else if(dz==='enh')enhPut(it);\n  else if(dz==='dice')dicePut(it);")
R("else if(src.dg==='eq'){if(dz==='enh')enhPut(P.eq[src.slot]);","else if(src.dg==='eq'){if(dz==='enh')enhPut(P.eq[src.slot]);else if(dz==='dice')dicePut(P.eq[src.slot]);")
R(" if(k==='enh'){const c=enhItem(),"," if(k==='dice'){const c=dcItem();return c?eqBox(c):''}\n if(k==='enh'){const c=enhItem(),")
R(" if(Math.random()<.001)dropAt(m.x-20,m.y,{cat:'use',id:'gbag_'"," if(m.d.boss||Math.random()<.05)dropAt(m.x+18,m.y,{cat:'etc',id:'fdice',n:bossDice(m.d)});\n if(Math.random()<.001)dropAt(m.x-20,m.y,{cat:'use',id:'gbag_'")
R("if(m.d.boss){dropAt(m.x,m.y,bossGear(m.d.lv));","if(m.d.boss){dropAt(m.x,m.y,bossGear(m.d.lv));dropAt(m.x+18,m.y,{cat:'etc',id:'fdice',n:bossDice(m.d)});")
R("function kill(m,remote){\n","/* サイコロの数：雑魚1・ボスはレベルの4分の1 */\nconst bossDice=d=>!d.boss?1:Math.max(1,Math.round(d.lv/4));\nfunction kill(m,remote){\n")
R(".skc .ups{",".dcr{display:flex;justify-content:center;align-items:center;gap:18px;margin:10px 0;padding:8px 10px;border-radius:10px;background:rgba(0,0,0,.28);font-size:14px;font-weight:700;line-height:1.7}.dcr small{display:block;color:#ffe08a;font-size:11px}.dcr i{color:#ffe08a;font-style:normal}#dcbox{width:64px;height:64px;margin-top:16px}#dcbox.on{animation:dcs .28s linear infinite}@keyframes dcs{0%{transform:rotate(0) translateY(0)}50%{transform:rotate(180deg) translateY(-8px)}100%{transform:rotate(360deg) translateY(0)}}.skc .ups{")
# v118 レア度以下の装備をまとめて売る（ロック・強化した装備は残す）
R("function selSell(){\n","""const rarList=r=>P.pouch.eq.filter(it=>mqOk(it)&&(it.r||0)<=r&&!it.enh&&!it.lim);
function rarSell(r){
 const L=rarList(r);if(!L.length){toast('売れる装備がありません');return}hideTip();
 const by=RAR.map((x,k)=>[x.n,L.filter(it=>(it.r||0)===k).length]).filter(x=>x[1]).map(x=>x[0]+' '+x[1]+'個').join('、'),v=L.reduce((a,it)=>a+sellPrice(it),0);
 ptAsk(`${RAR[r].n}${r?'以下':''}の装備 ${L.length}個を ${v.toLocaleString()} G で売りますか？\\n（${by}）\\nロックした装備・強化した装備・着ている装備は売りません。`,()=>{if(!isOpen('shop')){toast('お店を開いてから売ってください');return}
  let g=0,n=0;P.pouch.eq.forEach((it,k)=>{if(it&&L.includes(it)&&mqOk(it)&&!it.enh&&!it.lim){g+=sellPrice(it);P.pouch.eq[k]=null;n++}});if(!n||!isFinite(g))return;P.gold+=g;selIt.clear();sfx('buy');toast(`装備 ${n}個を ${g.toLocaleString()} G で売った`);slog(`装備 ${n}個をまとめて売って ${g.toLocaleString()} G`,'gd');refreshWins();persist()},'まとめて売る')}
function selSell(){
""")
R(' <div class="ivg">',""" ${shopOn&&tab==='eq'?`<div class="rsl"><small>まとめて売る</small>${RAR.map((x,k)=>`<button class="chip" data-rs="${k}" ${rarList(k).length?'':'disabled'} style="color:${x.c}!important">${x.n}${k?'以下':''}<em>${rarList(k).length}</em></button>`).join('')}</div>`:''}
 <div class="ivg">""")
R(" $('invlock').addEventListener("," w.querySelectorAll('[data-rs]').forEach(b=>b.addEventListener('click',()=>rarSell(+b.dataset.rs)));\n $('invlock').addEventListener(")
R(".skc .ups{",".rsl{display:flex;flex-wrap:wrap;align-items:center;gap:5px;margin:7px 0}.rsl small{color:#ffe08a;font-weight:800;width:100%}.rsl .chip{padding:2px 9px;font-size:12px}.rsl em{font-style:normal;margin-left:5px;opacity:.8}.rsl .chip:disabled{opacity:.4}.skc .ups{")
# v119 強化・上限解放のお金を10倍（石の数はそのまま）
R("(200+it.lv*60)*(1+e*.5)/20))","(200+it.lv*60)*(1+e*.5)/20)*10)")
R("(1000+it.lv*120)*(1+l*.25)/100)*10)","(1000+it.lv*120)*(1+l*.25)/100)*100)")
# v120 ボス部屋のHP：全部位+10の装備で約10分（実際のHPはこの0.8倍×人数）
R("for(const k in MOBS)if(MOBS[k].exp>1)","const RBHP={golem:11.65e6,champion:40.9e6,goldguard:50.5e6,volt:51.1e6,sylvia:51.2e6,melvia:249.7e6,fiore:302e6,vaisu:442e6};for(const k in RBHP)MOBS[k].hp=RBHP[k];\nfor(const k in MOBS)if(MOBS[k].exp>1)")
# v121 レジェンド（0.5%・7行）とインフィニティ（0.01%・10行）
R("{n:'ユニーク',c:'#ffd24a'}];","{n:'ユニーク',c:'#ffd24a'},{n:'レジェンド',c:'#ff7a5a'},{n:'インフィニティ',c:'#6affea'}];\nconst rollRar=()=>{const u=Math.random();return u<.0001?5:u<.0051?4:Math.random()<.03?3:Math.random()<.1?2:Math.random()<.3?1:0},rarName=r=>['','','','★','★★','∞'][r]+'（'+RAR[r].n+'）';")
R("r=fixed?0:Math.random()<.03?3:Math.random()<.1?2:Math.random()<.3?1:0,","r=fixed?0:rollRar(),")
R(" if(r)it.name+=(r===3?'★':'')+'（'+RAR[r].n+'）';"," if(r)it.name+=rarName(r);")
R("if(it.r)it.name+=(it.r===3?'★':'')+'（'+RAR[it.r].n+'）';","if(it.r)it.name+=rarName(it.r);")
R("const n=Math.min(5,[1,2,3,4][r]+(Math.random()<.5?1:0)),keys","const n=r===5?10:r===4?7:Math.min(5,[1,2,3,4][r]+(Math.random()<.5?1:0)),keys")
R("if(it.opt)o.opt=it.opt.slice(0,5)}","if(it.opt)o.opt=it.opt.slice(0,10)}")
R("it.opt=o.opt.slice(0,5).filter","it.opt=o.opt.slice(0,[5,5,5,5,7,10][it.r]).filter")
R("r:n(o.r,3),name:","r:n(o.r,5),name:")
R("${RAR.map((x,k)=>`<button class=\"chip\" data-rs","${RAR.slice(0,4).map((x,k)=>`<button class=\"chip\" data-rs")
R("cx.fillStyle=col;if(it.cat==='eq'&&it.r){","cx.fillStyle=col;if(it.cat==='eq'&&it.r>=4){const T=performance.now()/1000,cs=it.r===5?`hsl(${T*140%360} 95% 72%)`:col,g=cx.createLinearGradient(0,-210,0,12);g.addColorStop(0,'rgba(255,255,255,0)');g.addColorStop(1,cs);cx.globalAlpha=.5+Math.sin(T*5)*.12;cx.fillStyle=g;cx.fillRect(it.r===5?-15:-10,-210,it.r===5?30:20,222);cx.globalAlpha=.8;cx.fillStyle='#fff';cx.fillRect(-2,-190,4,196);cx.globalAlpha=1;cx.fillStyle=cs}if(it.cat==='eq'&&it.r){")
R(".skc .ups{","#winv .cell.r4,#wwh .cell.r4,.cell.r4{border-color:#ff5a3a!important;box-shadow:0 0 10px #ff6a4add!important}.cell.r5{animation:infb 2.4s linear infinite}@keyframes infb{0%,100%{border-color:#ff6a8a;box-shadow:0 0 12px #ff6a8a}25%{border-color:#ffe06a;box-shadow:0 0 12px #ffe06a}50%{border-color:#6affc8;box-shadow:0 0 12px #6affc8}75%{border-color:#8a9aff;box-shadow:0 0 12px #8a9aff}}.skc .ups{")
R("function dropAt(x,y,it){","function dropAt(x,y,it){if(it.cat==='eq'&&it.r>=4&&!TRIAL){const t=`${RAR[it.r].n}の装備が落ちた！　${it.name}`;toast(t);slog(t,'it');sfx('lvup',.8);shake=Math.max(shake,.25)}")
# v122 ボスはレア度の高い装備が5倍出る（増えた分は「ふつう」から引く。上から順に5倍にして、残りがレア）
R("const rollRar=()=>{const u=Math.random();return ","let rarB=0;const rollRar=()=>{const u=Math.random();if(rarB)return u<.0005?5:u<.0255?4:u<.1755?3:u<.6555?2:1;return ")
R("r=fixed?0:rollRar(),","r=fixed?fixed.rar||0:rollRar(),")
R("let it;for(let i=0;i<60;i++){it=makeItem(lv,plain?{slot:","let it;rarB=1;try{for(let i=0;i<60;i++){it=makeItem(lv,plain?{rar:Math.max(2,rollRar()),slot:")
R("if(it.slot==='wpn'||CPART[lineOf(T)][it.slot])break}return makeCls(it,T)}","if(it.slot==='wpn'||CPART[lineOf(T)][it.slot])break}}finally{rarB=0}return makeCls(it,T)}")
R("const it=bossGear(m.d.lv,1);it.r=2;it.name+='（エピック）';for(const k of['atk','mag','def','hp','mp'])if(it[k])it[k]=Math.round(it[k]*1.5);dropAt(m.x,m.y,it)}","dropAt(m.x,m.y,bossGear(m.d.lv,1))}")
# ペットが拾わない装備のレア度（PET.s.skipR＝このレア度以下は拾わない。なし＝-1）
R("const PET={s:null,","const petSkip=c=>!!(c.it&&c.it.cat==='eq'&&(c.it.r||0)<=(PET.s.skipR??-1));\nconst PET={s:null,")
R("[...coins,...drops]){if(c.fly||c.t<.5||c.full||c.own||c.rem)continue;","[...coins,...drops]){if(c.fly||c.t<.5||c.full||c.own||c.rem||petSkip(c))continue;")
R("if(c.fly||c.t<.5||c.full||c.own||c.rem||Math.abs(c.x-p.x)>150","if(c.fly||c.t<.5||c.full||c.own||c.rem||petSkip(c)||Math.abs(c.x-p.x)>150")
R(" 近くのお金とアイテムを拾う</label>\n"," 近くのお金とアイテムを拾う</label>\n <label style=\"display:flex;gap:8px;align-items:center;margin-top:8px\">装備は<select id=\"pskip\" class=\"psk\">${[['-1','全部拾う'],...RAR.slice(0,5).map((x,k)=>[k,x.n+(k?'以下':'')+'は拾わない'])].map(([v,t])=>`<option value=\"${v}\" ${+v===(s.skipR??-1)?'selected':''}>${t}</option>`).join('')}</select></label><p style=\"margin:4px 0 0;font-size:12px;opacity:.8\">拾わない装備も、自分で「拾う」キーを押せば拾えます。</p>\n")
R(" $('ppick').addEventListener("," $('pskip').addEventListener('change',e=>{PET.s.skipR=Math.max(-1,Math.min(4,+e.target.value|0));e.target.blur();sfx('btn');persist()});\n $('ppick').addEventListener(")
R(".skc .ups{",".psk{flex:1;padding:7px 10px;border-radius:8px;border:1px solid #a8843a;background:#16262f;color:#f4ead2;font-size:14px;font-weight:700}.skc .ups{")
# v123 ペットが拾う装備のレア度を1つずつ選ぶ（PET.s.noR＝拾わないレア度の一覧。前の skipR は引きつぐ）
R("const petSkip=c=>!!(c.it&&c.it.cat==='eq'&&(c.it.r||0)<=(PET.s.skipR??-1));","const petNo=()=>{const s=PET.s;if(!Array.isArray(s.noR))s.noR=RAR.map((_,k)=>k).filter(k=>k<=(s.skipR??-1));return s.noR},petSkip=c=>!!(c.it&&c.it.cat==='eq'&&petNo().includes(c.it.r||0));")
a=s.index(' <label style="display:flex;gap:8px;align-items:center;margin-top:8px">装備は<select');b=s.index('</p>\n',a)+5
s=s[:a]+""" <div class="prs"><small>拾う装備のレア度（押して切りかえ）</small>${RAR.map((x,k)=>{const on=!petNo().includes(k);return`<button data-pr="${k}" class="${on?'on':''}" style="--c:${x.c}" aria-pressed="${on}"><i>${on?'✓':''}</i>${x.n}</button>`}).join('')}</div><p style="margin:4px 0 0;font-size:12px;opacity:.8">消したレア度の装備は、ペットが拾いません。自分で「拾う」キーを押せば拾えます。</p>
"""+s[b:]
R(" $('pskip').addEventListener('change',e=>{PET.s.skipR=Math.max(-1,Math.min(4,+e.target.value|0));e.target.blur();sfx('btn');persist()});\n"," w.querySelectorAll('[data-pr]').forEach(b=>b.addEventListener('click',()=>{const k=+b.dataset.pr,L=petNo(),i=L.indexOf(k);if(i<0)L.push(k);else L.splice(i,1);sfx('btn');persist();const st=w.scrollTop;renderPet();w.scrollTop=st}));\n")
R(".skc .ups{",".prs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px;margin-top:10px}.prs small{grid-column:1/-1;color:#ffe08a;font-weight:800}.prs button{display:flex;align-items:center;gap:6px;padding:7px 8px;border-radius:8px;border:1.5px solid #44566f;background:#101c24!important;color:#8798a0!important;font-size:13px;font-weight:800;white-space:nowrap}.prs button.on{border-color:var(--c);color:var(--c)!important;background:#1c313b!important}.prs i{width:16px;height:16px;flex:none;border-radius:4px;border:1.5px solid currentColor;font-style:normal;font-size:12px;line-height:13px;text-align:center}.skc .ups{")
R("/* v108 転職して範囲が狭くならないようにする。",open('grow124.js',encoding='utf8').read()+"/* v108 転職して範囲が狭くならないようにする。")
# ===== v124 5次職と天の果て =====
F=lambda n:open(n,encoding='utf8').read()
R("{const mx=[0,20,30,50,80],mm=[0,10,15,20,40];","{const mx=[0,20,30,50,80,40],mm=[0,10,15,20,40,20];")
R("4:{atk:.005,mag:.005,cri:.003,dr:.004,spd:.005}}[T][buf]","4:{atk:.005,mag:.005,cri:.003,dr:.004,spd:.005},5:{atk:.0115,mag:.0115,cri:.007,dr:.0095,spd:.0115}}[T][buf]")
R("for(const j in JOBS)if(JOBS[j].tier===4||JOBS[j].tier===3&&/kirameki","for(const j in JOBS)if(JOBS[j].tier===4||JOBS[j].tier===3&&/kirameki")
R("/* 見えているエフェクトの大きさに合わせた当たり判定",F('jobs5_tail.js')+"/* 見えているエフェクトの大きさに合わせた当たり判定") if False else None
R("s.pw=[0,2,10,18,26][JOBS[j].tier]","s.pw=[0,2,10,18,26,34][JOBS[j].tier]")
a=s.index("for(const j in JOBS)if(JOBS[j].tier===4||JOBS[j].tier===3&&/kirameki");s=s[:a]+F('jobs5.js')+s[a:]
# 町・狩場・敵
R("for(const k in MOBS)if(MOBS[k].boss){MOBS[k].hp=Math.round(MOBS[k].hp*3.2);",F('area5.js')+"for(const k in MOBS)if(MOBS[k].boss){MOBS[k].hp=Math.round(MOBS[k].hp*3.2);")
R("fiore:378000000,vaisu:514000000};for(const k in BOSSHP)","fiore:378000000,vaisu:514000000,orcanos:1,regurd:1,eclisia:1,yustia:1,lucied:1};for(const k in BOSSHP)")
R("zephard:27800000,ende:34900000};for(const k in FBHP)","zephard:27800000,ende:34900000,orcanos:69e6,regurd:74e6,eclisia:79e6};for(const k in FBHP)")
R("fiore:302e6,vaisu:442e6};","fiore:302e6,vaisu:442e6,yustia:864e6,lucied:1010e6};")
R("const ETCN={","const ETCN={cloudling:'雲のわた',prismbird:'虹色の羽',skypegasus:'天馬のたてがみ',driftisle:'浮き石',starpuffer:'星の針',seahorselancer:'槍兵のうろこ',abyssangler:'深星の灯',shelltroll:'大きな巻き貝',sunshaman:'祈祷師の首かざり',sunsphinx:'守り獅子の頭巾',goldleo:'黄金の牙',skyorgan:'天の音の鈴',grimoire:'禁じられたページ',violetdeer:'紫金の角',scarletmaiden:'深紅の布',blackflame:'黒炎のかけら',orcanos:'星海の宝玉',regurd:'獅子王の冠',eclisia:'蝕の黒玉',yustia:'裁きの天秤',lucied:'堕天の羽',")
R("const ETCC={","const ETCC={cloudling:'#f0f6ff',prismbird:'#ff9ad0',skypegasus:'#d8e8ff',driftisle:'#a8c08a',starpuffer:'#6a7ae0',seahorselancer:'#5a8ae8',abyssangler:'#ffe88a',shelltroll:'#e8c8a8',sunshaman:'#e89a4a',sunsphinx:'#4a7ae0',goldleo:'#ffd24a',skyorgan:'#ffe08a',grimoire:'#a07ae0',violetdeer:'#c89aff',scarletmaiden:'#e04a5a',blackflame:'#c83a4a',orcanos:'#4ab8ff',regurd:'#ffc83a',eclisia:'#5a3a8a',yustia:'#ffe8a0',lucied:'#d83a5a',")
R("const M={tideslime:'drop',","const M={cloudling:'fluff',prismbird:'feather',skypegasus:'fur',driftisle:'rock',starpuffer:'fang',seahorselancer:'scale',abyssangler:'lantern',shelltroll:'seashell',sunshaman:'collar',sunsphinx:'helm',goldleo:'fang',skyorgan:'bell',grimoire:'book',violetdeer:'antler',scarletmaiden:'cloth',blackflame:'flamecry',orcanos:'orb',regurd:'crown',eclisia:'orb',yustia:'emblem',lucied:'feather',tideslime:'drop',")
R("const QB=Object.fromEntries(",F('quests5.js')+"const QB=Object.fromEntries(")
# レベル・転職・ポイント
R("const MAX_LV=400;       // いま遊べる上限（2次職まで）。3次職を入れたら上げる","const MAX_LV=500;       // いま遊べる上限（5次職まで）。6次職を入れたら600に上げる")
R("[200,1e9]],SP_JOB=[0,20,15,20,3];","[200,400],[400,1e9]],SP_JOB=[0,20,15,20,3,3];")
R("  if(p.lv===200&&J.tier===3)","  if(p.lv===400&&J.tier===4)addLog('','これまでの師匠に話しかけると、5次転職できます。天門の都エルジオンへの道も開けました。',1);\n  if(p.lv===200&&J.tier===3)")
R("J.tier===4?`今日からあなたは「${J.name}」。この世界で、いちばん高いところに立ったのです。`","J.tier===5?`今日からあなたは「${J.name}」。空の向こうへ、いっしょに行きましょう。`:J.tier===4?`今日からあなたは「${J.name}」。この世界で、いちばん高いところに立ったのです。`")
R("const TRLV={1:30,2:75,3:150,4:300};","const TRLV={1:30,2:75,3:150,4:300,5:450};")
R("<small>4次</small>${kids(j).flatMap(kids).map(btn).join('')}</div>`","<small>4次</small>${kids(j).flatMap(kids).map(btn).join('')}<span>▶</span><small>5次</small>${kids(j).flatMap(kids).flatMap(kids).map(btn).join('')}</div>`")
R("(PV_TTK*[.5,.5,.7,.85,1][Math.min(4,","(PV_TTK*[.5,.5,.7,.85,1,1.1][Math.min(5,")
# 装備の段
R(",[380,'創星の']];",",[380,'創星の'],[430,'天門の'],[480,'無窮の']];")
RA("[10,25,45,70,100,130,160,185,210,260,320,380]","[10,25,45,70,100,130,160,185,210,260,320,380,430,480]")
for x,y in (("'創世の英雄の']","'創世の英雄の','天門の騎士の','無窮の覇王の']"),("'創世の叡智の']","'創世の叡智の','天門の賢者の','無窮の理の']"),("'創世の射手の']","'創世の射手の','天門の狩人の','無窮の弓神の']"),("'創世の影の']","'創世の影の','天門の忍びの','無窮の夜の']")):R(x,y)
a=s.index("\nconst T=[\n {m:'#b98a58'");b=s.index("\n];",a) if s.find("\n];",a)>0 and s.find("\n];",a)<s.find("];",a)+3 else s.index("];",a)
s=s[:b]+",{m:'#fff8e0',t:'#e8b83a',g:'#6af0ff',h:'#5a4a8a'},{m:'#3a3a7a',t:'#ff8ad8',g:'#8affea',h:'#1a1430'}"+s[b:]
R("ev.wl=Math.max(0,Math.min(12,E.wl|0));ev.hl=Math.max(0,Math.min(12,E.hl|0))","ev.wl=Math.max(0,Math.min(14,E.wl|0));ev.hl=Math.max(0,Math.min(14,E.hl|0))")
# 絵・背景・世界地図
R("MIM.src='images/dot/mobs.webp'","MIM.src='images/dot/mobs5.webp'")
a=s.index("const MOBD={");b=s.index("};\n",a)+3;s=s[:a]+F('mobdata5.js')+s[b:]
R("SUMI.src='images/dot/summ.webp'","SUMI.src='images/dot/summ5.webp'")
R("sm_dragon:[212,0,231,152]}","sm_dragon:[212,0,231,152],sm_raijuu:[445,0,158,124],sm_titan:[604,0,127,148]}")
R("else cx.scale(1,1+Math.sin(T*3)*.012)}else cx.scale(1-","else cx.scale(1,1+Math.sin(T*3)*.012)}else if(t==='sm_raijuu'||t==='sm_titan'){if(run)cx.translate(0,-Math.abs(Math.sin(T*(t==='sm_titan'?7:13)))*(t==='sm_titan'?4:8));cx.scale(1+(run?0:Math.sin(T*2.6)*.012),1-(run?0:Math.sin(T*2.6)*.014))}else cx.scale(1-")
R("(s.sk.beast==='sm_dragon'?104:66)","({sm_dragon:104,sm_raijuu:88,sm_titan:84}[s.sk.beast]||66)")
R("   else if(b==='sm_dragon')C.ln(","   else if(b==='sm_raijuu')C.bol(m.x,m.y,260,'#e8d8ff',i*.02).b(m.x,my,58,'#d8c0ff',.04+i*.02,10);\n   else if(b==='sm_titan')C.ln(s.x+s.dir*40,Y-20,m.x,my,'#8affff',34,i*.02,.32).b(m.x,my,60,'#ffd08a',.1+i*.02,10).sh(m.x,m.y,70,'#ffe0a0',.1+i*.02,.4,8);\n   else if(b==='sm_dragon')C.ln(")
R("sm_turret:'ping',sm_cannon:'zap'}[b]","sm_turret:'ping',sm_cannon:'zap',sm_raijuu:'bolt',sm_titan:'hammer'}[b]")
R("images/ui/worldmap.webp","images/ui/worldmap5.webp")
R('const WMN={"town"','const WMN={"eljion": [572, 368], "cloudsea": [644, 396], "starsea": [722, 376], "sunshrine": [752, 436], "eclipsekeep": [682, 454], "judgehall": [542, 430], "fallenthrone": [612, 466],"town"')
R("maps:['starabyss','mirrorwood','thunderfield','voidgarden','genesis','voidthrone']},","maps:['starabyss','mirrorwood','thunderfield','voidgarden','genesis','voidthrone']},\n {id:'heaven',name:'天の果て',c:'#ffe9a0',at:[650,420],maps:['eljion','cloudsea','starsea','sunshrine','eclipsekeep','judgehall','fallenthrone']},")
R("const MTH4={","const MTH4={eljion:'heav',cloudsea:'clouds',starsea:'starse',sunshrine:'sunsh',eclipsekeep:'eclk',judgehall:'heav',fallenthrone:'eclk',")
R("const PAL4={","const PAL4={eljion:[['#fff4d8','#6ab0f0'],'#f4e0a0','#b8986a'],cloudsea:[['#ffffff','#4a90e8'],'#a8e088','#8a9ac0'],starsea:[['#8a8af0','#0c1450'],'#5ab0c8','#34508a'],sunshrine:[['#fff0b8','#5aa0e8'],'#f0d070','#b88a4a'],eclipsekeep:[['#c04a78','#1a0820'],'#8a3a5a','#3a1a30'],judgehall:[['#fff0d0','#6a4a9a'],'#ffe8a0','#9a7ab0'],fallenthrone:[['#8a4a78','#100616'],'#a83a5a','#34142a'],")
R("Object.assign(TH,{dawnt:","Object.assign(TH,{heav:v4('sky','#ffe8b0','#fff4d8','#f0d8a0',{deco:['pillar','rose','lamp','bush','pillar','daisy'],ember:'#fff4c0'}),clouds:v4('sky','#b8d8ff','#ffffff','#e8f4ff',{ember:'#ffffff'}),starse:v4('lake','#4a58c8','#3a78c0','#24408a',{deco:['crystal','shroom','crystal','rock','lamp'],ember:'#a8e8ff'}),sunsh:v4('sky','#ffe0a0','#ffecc0','#e8c078',{deco:['pillar','gold','torch','pillar','bush'],ember:'#ffe08a'}),eclk:v4('abyss','#6a2a4a','#8a3458','#3a1428',{deco:['bones','torch','spine','rose','lamp'],ember:'#ff8aa0'}),dawnt:")
R("function bgmLike(k){","function bgmLike(k){if(/cloudsea|sunshrine/.test(k))return'forest';if(/starsea|eclipsekeep|judgehall|fallenthrone/.test(k))return'field2';")
# スキルの絵・エフェクト
R("return k=>{if(k in memo)return memo[k];const s=typeof SK",F('icons5.js')+"return k=>{if(k in memo)return memo[k];const s=typeof SK")
R("FALLS.test=(f=>x=>f.call(FALLS,x)||/^(heartrain|",F('fx5.js')+"FALLS.test=(f=>x=>f.call(FALLS,x)||/^(wonderland|treasurerain|valkyries|tensworld|heavenarrows|orbital|heartrain|")
# ボスの仕掛け
R("/* 代表だけが考える。届かない所",F('boss124.js')+"/* 代表だけが考える。届かない所")
R("SUMS.forEach(s=>{s.x=x;s.y=M.ground});DOMES=[];BZ=[];","SUMS.forEach(s=>{s.x=x;s.y=M.ground});DOMES=[];GZ=[];BZ=[];")
R(" updateBZ(dt);\n"," updateBZ(dt);updateGZ(dt);\n")
R("drawBZ();mobs.forEach(drawMob);","drawBZ();drawGZ(false);mobs.forEach(drawMob);")
R("  for(const w of waves){cx.save();cx.globalAlpha=Math.max(0,1-w.t/1.8);","  drawGZ(true);\n  for(const w of waves){cx.save();cx.globalAlpha=Math.max(0,1-w.t/1.8);")
R("['sm_cannon',96,84,'plant'],","['sm_cannon',96,84,'plant'],['sm_raijuu',150,110,'beast'],['sm_titan',110,140,'humanoid'],")
R("const JOB_REQ=[0,10,50,100,200,400,600,800,1000];","const JOB_REQ=[0,10,50,100,200,400,500,600,700,800,900];")
R("/* 転職レベル：1次10・2次50・3次100・4次200・5次400・6次600・7次800・8次1000（上限1000） */","/* 転職レベル：1次10・2次50・3次100・4次200・5次400・6次500・7次600・8次700・9次800・10次900。Lv1000からは条件でスキルを開放する予定 */")
R(":(lin[4]||lin[3]),J=JOBS[jj],a=J.auto",":l<=400?(lin[4]||lin[3]):(lin[5]||lin[4]||lin[3]),J=JOBS[jj],a=J.auto")
R(".skc .ups{",".wbox .trw,div.trw{width:min(720px,90vw)}\n.skc .ups{")
# ===== v125 6次職と始まりの大地 =====
def SUB(a,b):
    global s; assert s.count(a)>=1,a[:80]; s=s.replace(a,b)
f5=F('fx5.js').rstrip();f6=f5[:-1]+F('fx6.js')+'}\n';R(F('fx5.js'),f6)
i5=F('icons5.js').rstrip();R(F('icons5.js'),i5[:-1]+F('icons6.js')+'}\n')
R("{const mx=[0,20,30,50,80,40],mm=[0,10,15,20,40,20];","{const mx=[0,20,30,50,80,40,50],mm=[0,10,15,20,40,20,20];")
R("s.pw=[0,2,10,18,26,34][JOBS[j].tier]","s.pw=[0,2,10,18,26,34,42][JOBS[j].tier]")
R(F('jobs5.js'),F('jobs5.js')+F('jobs6.js'))
R("const PF5=1.12;","const PF5=1.12,PFN={5:PF5,6:1.45};")
R("if(J.tier!==5)continue;{const f","if(J.tier<5)continue;{const f")
R("tot(s)*PF5)","tot(s)*PFN[J.tier])")
R("function skillDef(id){if(id==='basic')return basicOf(P.job);return SK[id]}","function skillDef(id){if(id==='basic')return basicOf(P.job);return skUp(id)}")
R("/* ===== 戦闘 ===== */",F('up125.js')+"/* ===== 戦闘 ===== */")
R("function skNums(sk,lv){\n const out=[],pw=1+(sk.gr||.06)*(lv-1);","function skNums(sk,lv){\n const out=[],pw=1+(sk.gr||.06)*(lv-1);if(sk.up)return[`威力 +${f1(lv*UPV*100)}%`,...(lv>=20?['当たる数 +2・範囲 +3%']:[]),...(lv>=sk.max?['再使用 -10%（奥義は除く）']:[])];")
R(" const sk=SK[id];if(!sk)return'';const lv=P.sk[id]||0,mx="," const sk=skUp(id);if(!sk)return'';const lv=P.sk[id]||0,uq=upOf(id),mx=")
R("<br>${sk.tip}`;","<br>${sk.tip}${uq?`<br><span style=\"color:#ffd86a\">コアで強化中：威力 +${Math.round((uq.m-1)*100)}%</span>`:''}`;")
# レベル・ポイント・転職
R("const MAX_LV=500;       // いま遊べる上限（5次職まで）。6次職を入れたら600に上げる","const MAX_LV=600;       // いま遊べる上限（6次職まで）。7次職を入れたら700に上げる")
R("[200,400],[400,1e9]],SP_JOB=[0,20,15,20,3,3];","[200,400],[400,500],[500,1e9]],SP_JOB=[0,20,15,20,3,3,3];")
R("  if(p.lv===400&&J.tier===4)","  if(p.lv===500&&J.tier===5)addLog('','これまでの師匠に話しかけると、6次転職できます。根の都ルーティアへの道も開けました。',1);\n  if(p.lv===400&&J.tier===4)")
R("J.tier===5?`今日からあなたは「","J.tier===6?`今日からあなたは「${J.name}」。……もう、教えられることはありません。これからは、いっしょに学びましょう。`:J.tier===5?`今日からあなたは「")
R("const TRLV={1:30,2:75,3:150,4:300,5:450};","const TRLV={1:30,2:75,3:150,4:300,5:450,6:550};")
R("(lin[5]||lin[4]||lin[3]),J=JOBS[jj],a=J.auto","l<=500?(lin[5]||lin[4]||lin[3]):(lin[6]||lin[5]||lin[4]||lin[3]),J=JOBS[jj],a=J.auto")
R("<small>5次</small>${kids(j).flatMap(kids).flatMap(kids).map(btn).join('')}</div>`","<small>5次</small>${kids(j).flatMap(kids).flatMap(kids).map(btn).join('')}<span>▶</span><small>6次</small>${kids(j).flatMap(kids).flatMap(kids).flatMap(kids).map(btn).join('')}</div>`")
R("div.trw{width:min(720px,90vw)}","div.trw{width:min(900px,92vw)}.trr{flex-wrap:wrap}")
R("[.5,.5,.7,.85,1,1.1][Math.min(5,","[.5,.5,.7,.85,1,1.1,1.2][Math.min(6,")
R("const ROMAN=['0次','1次','2次','3次','4次','5次'];","const ROMAN=['0次','1次','2次','3次','4次','5次','6次'];")
R("kind=s.t==='pas'?'パッシブ'","kind=s.up?'コア':s.t==='pas'?'パッシブ'")
R("|treasurerain|valkyries|","|treasurerain|planetdrop|valkyries|") if s.count("|treasurerain|valkyries|")==1 else None
# 町・狩場・敵・ボス
R(F('area5.js'),F('area5.js')+F('area6.js'))
R(F('quests5.js'),F('quests5.js')+F('quests6.js'))
R("orcanos:1,regurd:1,eclisia:1,yustia:1,lucied:1}","orcanos:1,regurd:1,eclisia:1,yustia:1,lucied:1,gaiard:1,orzea:1,nigredo:1,silfiria:1,ignid:1}")
R("eclisia:79e6};for(const k in FBHP)","eclisia:79e6,gaiard:123e6,orzea:144e6,nigredo:154e6};for(const k in FBHP)")
R("yustia:864e6,lucied:1010e6};","yustia:864e6,lucied:1010e6,silfiria:1770e6,ignid:1810e6};")
R("const ETCN={","const ETCN={honeyguard:'黄金の蜜玉',lampmoth:'灯りの鱗粉',mossdeer:'苔むした角',walkoak:'老樹の芯',gemmole:'水晶のツメ',gemtoad:'紫晶のかけら',orewyrm:'岩喰いの牙',gemspider:'水晶の糸',skymanta:'マンタの羽衣',jawclam:'大口の真珠',sahagin:'魚人の三つ叉',inkkraken:'墨ぶくろ',bonewyvern:'骨の翼',drakeguard:'墓守のうろこ',graveserpent:'冥府の脱け殻',dragonlich:'竜骨の札',gaiard:'古王の若葉',orzea:'深海の王冠',nigredo:'冥竜の瞳',silfiria:'女王の花冠',ignid:'始まりの火種',")
R("const ETCC={","const ETCC={honeyguard:'#ffc83a',lampmoth:'#d8e06a',mossdeer:'#7ac86a',walkoak:'#a8803a',gemmole:'#b88aff',gemtoad:'#c89aff',orewyrm:'#d8b060',gemspider:'#c8f0a0',skymanta:'#8ab0ff',jawclam:'#ffe0f0',sahagin:'#5ab0c8',inkkraken:'#6a5ab0',bonewyvern:'#d8e0d8',drakeguard:'#5a8ac8',graveserpent:'#8ac87a',dragonlich:'#ff8ad0',gaiard:'#8ae05a',orzea:'#4aa0ff',nigredo:'#a06aff',silfiria:'#ffb0d0',ignid:'#ff7a2a',")
R("const M={cloudling:'fluff',","const M={honeyguard:'drop',lampmoth:'feather',mossdeer:'antler',walkoak:'rock',gemmole:'fang',gemtoad:'rock',orewyrm:'fang',gemspider:'cloth',skymanta:'cloth',jawclam:'orb',sahagin:'emblem',inkkraken:'drop',bonewyvern:'feather',drakeguard:'scale',graveserpent:'scale',dragonlich:'emblem',gaiard:'feather',orzea:'crown',nigredo:'orb',silfiria:'crown',ignid:'flamecry',cloudling:'fluff',")
R(F('boss124.js'),F('boss125_base.js')+F('boss125.js'))
R("['mirrorhall','queenhall','fallenthrone']","['mirrorhall','queenhall','fallenthrone','emeraldhall']");R("['stormnest','seahall']","['stormnest','seahall','embernest']")
# 装備の段
R(",[430,'天門の'],[480,'無窮の']];",",[430,'天門の'],[480,'無窮の'],[530,'翠玉の'],[580,'始炎の']];")
SUB("320,380,430,480]","320,380,430,480,530,580]")
for x,y in (("'無窮の覇王の']","'無窮の覇王の','翠玉騎士の','始炎の竜王の']"),("'無窮の理の']","'無窮の理の','翠玉賢者の','始炎の竜語の']"),("'無窮の弓神の']","'無窮の弓神の','翠玉狩人の','始炎の竜眼の']"),("'無窮の夜の']","'無窮の夜の','翠玉の忍びの','始炎の竜影の']")):R(x,y)
R(",{m:'#3a3a7a',t:'#ff8ad8',g:'#8affea',h:'#1a1430'}",",{m:'#3a3a7a',t:'#ff8ad8',g:'#8affea',h:'#1a1430'},{m:'#e0ffe8',t:'#2aa86a',g:'#a8ff6a',h:'#1a5a3a'},{m:'#3a1418',t:'#ff8a2a',g:'#ffe04a',h:'#c83a1a'}")
SUB("Math.min(14,E.wl|0)","Math.min(16,E.wl|0)");SUB("Math.min(14,E.hl|0)","Math.min(16,E.hl|0)")
# 絵：次の段からは別の1枚に分ける
R("const MIM=new Image();MIM.src='images/dot/mobs5.webp';","const MIM=new Image();MIM.src='images/dot/mobs5.webp';\nconst MIMX={6:'images/dot/mobs6.webp'};for(const k in MIMX){const i=new Image();i.src=MIMX[k];MIMX[k]=i}const mimOf=q=>q&&q[4]?MIMX[q[4]]:MIM;")
R(F('mobdata5.js'),F('mobdata5.js')+F('mobdata6.js'))
R("x.drawImage(MIM,q[0],q[1],q[2],q[3],0,0,q[2],q[3])","x.drawImage(mimOf(q),q[0],q[1],q[2],q[3],0,0,q[2],q[3])")
R("if(q&&MIM.complete&&MIM.naturalWidth){const [sx,sy,w,h]=q,im=white?mobSil(m.type):MIM","const IM=mimOf(q);if(q&&IM.complete&&IM.naturalWidth){const [sx,sy,w,h]=q,im=white?mobSil(m.type):IM")
R("try{if(q&&MIM.complete&&MIM.naturalWidth){const k","try{const IM=mimOf(q);if(q&&IM.complete&&IM.naturalWidth){const k")
R("x.drawImage(MIM,q[0],q[1],q[2],q[3],(72-w)/2","x.drawImage(IM,q[0],q[1],q[2],q[3],(72-w)/2")
R("images/ui/worldmap5.webp","images/ui/worldmap6.webp")
R('const WMN={"eljion"','const WMN={"rootia":[212,372],"deepgreen":[146,362],"crystalhollow":[104,398],"sunkencity":[146,446],"dragongrave":[212,462],"emeraldhall":[254,398],"embernest":[262,440],"eljion"')
R("'eclipsekeep','judgehall','fallenthrone']},","'eclipsekeep','judgehall','fallenthrone']},\n {id:'primal',name:'始まりの大地',c:'#a8f08a',at:[180,412],maps:['rootia','deepgreen','crystalhollow','sunkencity','dragongrave','emeraldhall','embernest']},")
R("const MTH4={","const MTH4={rootia:'rootl',deepgreen:'greend',crystalhollow:'gemca',sunkencity:'sunkn',dragongrave:'dgrav',emeraldhall:'rootl',embernest:'emberk',")
R("const PAL4={","const PAL4={rootia:[['#f0ffd0','#5ab0d8'],'#a8d870','#8a6a48'],deepgreen:[['#c8ffb0','#1a5a3a'],'#6ac85a','#5a4a34'],crystalhollow:[['#c8a0ff','#24104a'],'#9a7ae0','#4a3878'],sunkencity:[['#8ad8f0','#0c2c4a'],'#5ab0b8','#3a5a78'],dragongrave:[['#a898b0','#1a1420'],'#8a8098','#3e3444'],emeraldhall:[['#d0ffe0','#1a6a58'],'#8af0b0','#3a7a68'],embernest:[['#ffb06a','#3a0c08'],'#d85a2a','#4a2018'],")
R("Object.assign(TH,{heav:","Object.assign(TH,{rootl:v4('sky','#a8d890','#c8e8a0','#8ab868',{deco:['bush','rose','shroom','daisy','lamp','bush'],ember:'#e8ffb0'}),greend:v4('sky','#3a8a58','#4aa060','#2a6a3a',{deco:['bush','shroom','bush','rose'],ember:'#d8ff9a'}),gemca:v4('lake','#6a4ab0','#7a5ac8','#3a2470',{deco:['crystal','rock','crystal','shroom','lamp'],ember:'#d8b0ff'}),sunkn:v4('lake','#2a6a90','#3a88a8','#1a4468',{deco:['pillar','crystal','rock','pillar','lamp'],ember:'#a8f0ff'}),dgrav:v4('abyss','#4a4054','#5a4e64','#28202e',{deco:['bones','spine','rock','torch','bones'],ember:'#c8b0e0'}),emberk:v4('abyss','#a83a1a','#c8502a','#4a1408',{deco:['rock','torch','spine','torch'],ember:'#ffb04a'}),heav:")
R("function bgmLike(k){","function bgmLike(k){if(k==='rootia')return'town';if(/deepgreen/.test(k))return'forest';if(/crystalhollow|sunkencity|dragongrave|emeraldhall|embernest/.test(k))return'field2';")
R(".skc .ups{","div.wmb{flex-wrap:wrap;overflow:visible}\n.skc .ups{")
# ===== v126 始炎竜は本体ごと飛ぶ =====
R(" const b=m.bk;b.t+=dt;\n"," const b=m.bk;if(b.fly)return flyTick(m,dt);b.t+=dt;\n") if s.count(" const b=m.bk;b.t+=dt;\n")==1 else R(" const b=m.bk;b.t+=dt;"," const b=m.bk;if(b.fly)return flyTick(m,dt);b.t+=dt;")
R("cx.ellipse(0,0,d.w*.45,6,0,0,7);cx.fill();\n cx.scale(sc,sc);\n cx.scale(m.dir>0?-1:1,1);","cx.ellipse(0,m.bk&&m.bk.fly?m.bk.hy-m.y:0,d.w*.45,6,0,0,7);cx.fill();\n cx.scale(sc,sc);\n cx.scale(m.dir>0?-1:1,1);if(m.bk&&m.bk.fly&&m.y<m.bk.hy-30){cx.translate(0,-d.h/2);cx.rotate(-.1);cx.scale(1,1+Math.sin(performance.now()/85)*.05);cx.translate(0,d.h/2)}")
# ===== v127 雑魚の湧きを速く：倒れる .9→.6秒、次が出るまで 2.33→.6秒 =====
R("m.resp=m.d.resp||7/3}","m.resp=m.d.resp||.6}")
R("if(m.dT>(m.d.boss?2.4:.9))","if(m.dT>(m.d.boss?2.4:.6))")
R("const k=m.dT/(d.boss?2.4:.9)","const k=Math.min(1,m.dT/(d.boss?2.4:.6))")
# ===== v127 ボス用（1体）と狩り用（範囲）を分ける =====
R("/* ===== v124 5〜10次の技の目安。",F('grow128a.js')+"/* ===== v124 5〜10次の技の目安。")
i8=s.index("/* v108 転職して範囲が狭くならないようにする。");e8=s.index("let drops=[],P=null",i8);s=s[:e8]+F('grow128b.js')+F('grow127.js')+"for(const j in JOBS)if(JOBS[j].tier>4)for(const k of JOBS[j].skills)if(SK[k].wide)SK[k].pw=96;\n"+s[e8:]
R("const isLine=j=>lineage(P.job).includes(j);","const isLine=j=>lineage(P.job).includes(j);\n/* ボス用の技は、近くにボスがいればボスを先にねらう */\nconst bsSort=(L,sk)=>sk.bs?L.sort((a,b)=>(b.d&&b.d.boss?1:0)-(a.d&&a.d.boss?1:0)):L;")
R("ts=mobsIn(hitBox(sk,x0)).slice(0,sk.n)","ts=bsSort(mobsIn(hitBox(sk,x0)),sk).slice(0,sk.n)")
R("ts=mobsIn(hitBox(sk)).slice(0,sk.n)","ts=bsSort(mobsIn(hitBox(sk)),sk).slice(0,sk.n)")
R("const dx=(m.x-pr.x)*pr.dir,dy=m.y-m.d.h*.5-pr.y;if(dx<8","if(pr.bo&&!m.d.boss)continue;const dx=(m.x-pr.x)*pr.dir,dy=m.y-m.d.h*.5-pr.y;if(dx<8")
R("  homeProj(pr,dt);pr.x+=","  if(pr.bo===undefined)pr.bo=pr.sk.bs&&mobs.some(m=>m.d.boss&&!m.dying&&!m.dead&&(m.x-pr.x)*pr.dir>-20&&(m.x-pr.x)*pr.dir<pr.sk.r+m.d.w/2&&Math.abs(m.y-pr.y)<260)?1:0;\n  homeProj(pr,dt);pr.x+=")
R("  for(const m of tg()){\n   if(m.dying||m.dead)continue;\n   if(Math.abs(pr.x-m.x)","  for(const m of tg()){\n   if(m.dying||m.dead||pr.bo&&!m.d.boss)continue;\n   if(Math.abs(pr.x-m.x)")
R("kind=s.up?'コア'","kind=s.bs?'ボス用・1体':s.ar||s.ult?'狩り用・範囲':s.up?'コア'")
R("<br>${sk.tip}${uq?","<br>${sk.bs?'<b style=\"color:#ff9a7a;font-size:inherit\">【ボス用】1体に大ダメージ。ボスがいればボスを先にねらう</b><br>':sk.ar?'<b style=\"color:#8ae0a0;font-size:inherit\">【狩り用】まとめてたくさんの敵に当たる</b><br>':''}${sk.tip}${uq?")
SUB("kind?`<span class=\"kd\">","kind?`<span class=\"kd${s.bs?' kb':s.ar||s.ult?' ka':''}\">")
R("lv>=20?['当たる数 +2・範囲 +3%']","lv>=15?['当たる数 +2・範囲 +3%']")
R(".skc .ups{",".skc .kd.kb{color:#c2401c!important;opacity:1;font-weight:900}.skc .kd.ka{color:#1f7a45!important;opacity:1;font-weight:900}\n.skc .ups{")
import re as _r
for k,v in {'orcanos': 88, 'regurd': 94, 'eclisia': 99, 'yustia': 1102, 'lucied': 1284, 'gaiard': 184, 'orzea': 216, 'nigredo': 231, 'silfiria': 2629, 'ignid': 2683}.items():
    n=len(_r.findall(k+r':\d+e6',s));assert n==1,(k,n);s=_r.sub(k+r':\d+e6',k+':%de6'%v,s)
# ===== v128 クラウド保存・大きな数字は億で =====
R('<button class="sub" id="smove">セーブの引っ越し</button>','<button class="sub" id="scl" style="display:none">☁ クラウド保存</button><button class="sub" id="smove">セーブの引っ越し</button>')
R(' <div class="scr" id="scrX">',""" <div class="scr" id="scrK">
  <h2>クラウド保存</h2>
  <div class="mvb"><b id="kwho">まだログインしていません</b><small>Googleでログインすると、キャラ全部と倉庫がネットにも自動で保存されます（1分ごとと、画面を閉じる時）。ブラウザのデータを消しても、別のスマホやパソコンでも、同じGoogleでログインすれば続きから遊べます。</small><button id="kin">Googleでログイン</button><button id="know">今すぐ保存・確認</button><button id="kout">ログアウト</button><button id="kbak" style="display:none">控えに戻す</button></div>
  <p id="kmsg2" role="status"></p>
  <div class="tb"><button class="sub" data-back="S">もどる</button></div>
 </div>
 <div class="scr" id="scrX">""")
R("function enterGame(){const c=CH.list[selSlot];if(!c)return;","function enterGame(){const c=CH.list[selSlot];if(!c)return;if(CL.syn){toast('クラウドを確認しています。少し待ってください');return}")
R("window.claude?.hot?.snapshot?.(()=>({v:VER}));",F('cloud128.js')+"window.claude?.hot?.snapshot?.(()=>({v:VER}));")
R("if(k==='C')renderCh();if(k==='S')renderSlots();","if(k==='C')renderCh();if(k==='S'){renderSlots();if(CL.ask)setTimeout(()=>CL.ask&&clAsk(CL.ask),60)}")
R("popText(m.x,m.y-m.d.h-6,String(d),","popText(m.x,m.y-m.d.h-6,fmtD(d),")
R("function popDmg(x,y,v,k){","/* 1億からは「1.23億」、1兆からは「1.23兆」 */\nconst fmtD=v=>{if(typeof v!=='number'||v<1e8)return String(v);const[u,n]=v>=1e12?[1e12,'兆']:[1e8,'億'],q=v/u;return(q<10?Math.floor(q*100)/100:q<100?Math.floor(q*10)/10:Math.floor(q)).toLocaleString()+n};\nfunction popDmg(x,y,v,k){")
R("y,s:String(v),dm:k||'n'","y,s:fmtD(v),dm:k||'n'")
R(".skc .ups{","#scrK .mvb button{margin:4px 6px 0 0}\n.skc .ups{")
i=s.index('<script>\n');s=s[:i]+'<style>\n'+open('art.css',encoding='utf8').read()+'</style>\n'+s[i:]
s=re.sub(r'(<div id="keys0">).*?(</div>)',r'\1←→ 移動・X 攻撃・C ジャンプ・Z 拾う・V 話す・A 座る・I 持ち物・E 装備・K スキル・S 能力・J ペット・Q クエスト・W 地図・P キー設定・Enter チャット／右クリックでほかの人を誘う\2',s)
s=s.replace('v057','v128')
open('index.html','w',encoding='utf8').write(s)
i=s.index('let drops=[],P=null');j=s.index('\n',i)
open('dbg.html','w').write(s[:j+1]+'window.__e=c=>eval(c);\n'+s[j+1:])
