import sys,json;sys.path.insert(0,'/tmp')
from base import *
JS=r"""(()=>{let OLD=1;const o={rot:{},prog:[]},R0=Math.random;let sd=1;const js=Object.keys(JOBS).filter(j=>JOBS[j].tier>0);
const setup=(j,lv,gear,seed)=>{const T=JOBS[j].tier;P.job=j;P.lv=lv;const lin=lineage(j);P.bhp=50;P.bmp=20;P.st={str:4,dex:4,int:4,vit:4};P.sk={bash:1,airstep:1};for(const k in PB)delete PB[k];
 for(let l=2;l<=lv;l++){const jj=l<=10?'beginner':l<=50?(lin[1]||j):l<=100?(lin[2]||j):l<=200?(lin[3]||j):l<=400?(lin[4]||j):l<=500?(lin[5]||j):lin[6]||j,J=JOBS[jj];P.bhp+=J.hpL;P.bmp+=J.mpL;const a=J.auto||JOBS.beginner.auto;for(const k in a)P.st[k]+=a[k]}
 for(const x of lin)for(const s of JOBS[x].skills)P.sk[s]=JOBS[x].tier<T?SK[s].max:Math.round(SK[s].max*.6);
 P.eq={};const L=lineOf(j),mg=L==='mage'||JOBS[j].magbow,un=mg?'atk':'mag',mn=mg?'mag':'atk';sd=seed*7919+lv;Math.random=()=>(sd=(sd*16807)%2147483647)/2147483647;
 const c=lin.slice().reverse().find(x=>JOBS[x].tier===(lv>=50?2:1));
 for(const s in SLOTS){let it=makeItem(lv,{slot:s,lv});if(gear.cls)it=makeCls(it,c);if(['ring','face','eye','ear'].includes(s)&&it[un]){it[mn]=it[un];delete it[un]}it.enh=gear.e;it.lim=gear.l;P.eq[s]=it}Math.random=R0;derive();if(OLD)P.cri+=(P.st.dex+P.eqb.dex)*.002;return lin};
const dmg=(s,v,lv)=>{const mm=s.m*(1+(s.gr||.06)*(v-1)),n=(s.hits||1)*(s.mh||1);return Math.max(1,power(s)*mm-lv*.6*Math.min(1,mm))*n*(1+.6*Math.min(1,P.cri+(s.crit||0)))*(s.gamble?1.917:1)};
const rot=(j,lin,lv)=>{const S=lin.flatMap(x=>JOBS[x].skills).filter(i=>SK[i].m&&SK[i].t!=='pas'&&SK[i].t!=='summon'),SU=lin.flatMap(x=>JOBS[x].skills).filter(i=>SK[i].t==='summon');const D={},cd={},by={};S.forEach(i=>{D[i]=dmg(skUp(i),P.sk[i],lv);cd[i]=0});let t=0,act=0,tot=0,mp=P.mmp,dry=0;
 while(t<60){const c=S.filter(i=>cd[i]<=0&&(SK[i].t==='mv'||act<=0)).sort((a,b)=>D[b]-D[a])[0];if(c){const m=Math.round(SK[c].mp*(1+.01*(P.sk[c]-1)));if(mp>=m){mp-=m;tot+=D[c];by[c]=(by[c]||0)+D[c];cd[c]=skUp(c).cd;if(SK[c].t!=='mv')act=Math.min(.24,SK[c].cd*.8)}else dry=dry||t}mp=Math.min(P.mmp,mp+P.mmp*.01*.05);for(const i of S)cd[i]-=.05;act-=.05;t+=.05}
 for(const i of SU){const q=dmg(skUp(i),P.sk[i],lv)/SK[i].per*60;tot+=q;by[i]=q}return{d:tot/60,by,dry}};
const LV={1:[20,45],2:[60,90],3:[110,140,170,195],4:[240,300,350,395]};
const W={paladin:.96,bastion:.96,tenjun:.96,bishop:.94,archbishop:.94,gyoukou:.95,kensei:1.04,kengo:1.04,musou:1.04,valkyrie:1.04,tensohime:1.04,sekijo:1.04,assassin:1.03,kageboshi:1.03,tokoyami:1.03,warrior:1.03,thief:1.02,mage:.97,archer:.98};
const mean=(j,lv)=>{let a=0;for(let q=1;q<=8;q++){const lin=setup(j,lv,{e:10,l:7,cls:1},q);a+=rot(j,lin,lv).d}return a/8};o.f={};const own=j=>JOBS[j].skills.filter(i=>SK[i].m&&SK[i].t!=='pas');
OLD=0;const R=[];const HD=m=>{const inc=(window.__x=0,0);return 0};
for(const lv of [390,440,498,500,525,550,575,600]){const T=lv>=500?6:lv>=400?5:4,J=js.filter(j=>JOBS[j].tier===T);const ms=Object.values(MOBS).filter(m=>!m.boss&&m.exp>0&&Math.abs(m.lv-lv)<=9);if(!ms.length)continue;const m=ms[0];let h=0,c=0,hp=0,df=0;for(const j of J)for(let q=1;q<=3;q++){const lin=setup(j,lv,{e:0,l:0,cls:0},q);const S=lin.flatMap(x=>JOBS[x].skills).filter(i=>SK[i].m&&SK[i].t!=='pas'&&SK[i].t!=='summon'&&SK[i].t!=='mv'&&SK[i].cd<3);const D=S.map(i=>dmg(skUp(i),P.sk[i],lv)).sort((a,b)=>b-a);h+=m.hp/D[0];hp+=P.mhp;df+=P.def;c++}
 R.push(['Lv'+lv,m.name,m.lv,'HP',Math.round(m.hp),'最強の普通技で',(h/c).toFixed(2)+'発','敵攻撃',Math.round(m.atk),'自分HP',Math.round(hp/c),'防御',Math.round(df/c),'経験値',Math.round(m.exp),'次Lvまで',Math.round((typeof need==='function'?need(lv):typeof expNeed==='function'?expNeed(lv):0)/m.exp)+'匹'].join(' '))}
return R;return o})()"""
with sync_playwright() as pw:
 b,pg=start(pw,f=sys.argv[1] if len(sys.argv)>1 else 'dbg.html');enter(pg);pg.set_default_timeout(0);r=pg.evaluate('c=>__e(c)',JS);print('\n'.join(r))
