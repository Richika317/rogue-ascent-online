/* ===== v217 職業ごとの個性 =====
   r＝範囲 h＝高さ cd＝技の間かく（大きいほどゆっくり。そのぶん1発が重い） mv＝足の速さ dr＝受けるダメージ（＋でへる） hu＝雑魚 bo＝ボス
   st＝[範囲,速さ,狩り,ボス,移動,守り]（5段階） */
const TRAIT={
paladin:{r:1.16,cd:1.12,mv:.92,dr:.12,hu:1.1,bo:1.12,st:[3,2,3,3,2,5],g:'かたい守りと、落ちて広くたたく技',b:'攻撃も足もゆっくり',s:['聖なる盾','いつも受けるダメージがへる。']},
valkyrie:{cd:.94,mv:1.05,hu:.95,bo:0.9,st:[3,4,3,4,4,3],g:'とぎれない連続攻撃',b:'最初の一発は軽い',s:['たたみかけ','同じ敵に当てつづけるほど、威力が上がる（最大15%）。']},
kensei:{n:3,r:1.08,cd:.8,mv:1.04,hu:1.1,bo:1.05,st:[2,5,3,4,4,3],g:'すばやい斬り。会心の一発が大きい',b:'範囲がせまい',s:['見切り','会心の時、威力がさらに15%上がる。']},
ryu2:{h:1.4,dr:.03,hu:.93,bo:1,st:[4,3,4,3,4,3],g:'高く跳んで落ちる。上下の範囲が広い',b:'弱った敵へのとどめは苦手',s:['竜の一番槍','HPが8割より多い敵に、威力が25%上がる。']},
ank2:{r:1.2,cd:1.24,mv:.9,dr:-.03,hu:1.1,bo:1.13,st:[4,1,3,4,2,3],g:'大剣の重い一撃と、広いリーチ',b:'足がおそく、すきが大きい',s:['血のちぎり','自分のHPがへるほど、威力が上がる（最大25%）。当てるとHPが回復する。']},
mas2:{r:1.22,h:1.1,cd:1.36,mv:.93,hu:.95,bo:0.83,st:[5,1,3,3,3,4],g:'変身して、いちばん長いリーチで重くなぎはらう',b:'次の攻撃までが長い',s:['魔装','変身しているあいだ、威力が10%上がり、受けるダメージが10%へる。']},
majokko:{r:1.06,cd:.82,mv:1.06,dr:-.04,hu:1.06,bo:0.86,st:[3,5,4,3,4,2],g:'軽くてはやい魔法を、次々に出す',b:'打たれ弱い',s:['ときめき','MPが7割より多い時、威力が12%上がる。']},
shoukan:{r:0.92,dr:.02,hu:0.92,bo:0.75,st:[4,3,5,3,3,3],g:'獣たちにまかせて狩る',b:'自分の技だけだと弱い',s:['獣のきずな','呼んでいる獣1体につき、威力が3%上がる（最大15%）。']},
sage:{r:1.22,h:1.2,cd:1.16,mv:.93,dr:-.08,hu:1.1,bo:.93,st:[5,1,5,2,3,1],g:'とても広い大魔法で、まとめてふきとばす',b:'唱えるのがおそく、打たれ弱い',s:['大魔法','雑魚への威力が10%上がる。']},
hoshiyomi:{h:1.25,mv:.98,hu:.97,bo:1.04,st:[4,3,4,4,2,3],g:'敵を引きよせて集める',b:'自分が速く動く技がない',s:['星のしるし','引きよせたり止めたりした敵に、威力が20%上がる。']},
bishop:{r:1.1,cd:1.1,mv:.97,dr:.07,hu:1.06,bo:0.95,st:[4,2,3,2,3,5],g:'たおれにくい。なかまを助ける',b:'ボスへの攻撃は弱め',s:['祈り','攻撃が当たると、自分のHPが少しずつ回復する。']},
sniper:{r:1.16,h:.92,cd:1.12,mv:.95,dr:-.06,hu:.84,bo:1.04,st:[5,2,2,5,3,2],g:'とても遠くから、1体をねらいうつ',b:'まとめて倒すのは苦手',s:['遠当て','遠い敵ほど、威力が上がる（最大22%）。']},
spiritarcher:{h:1.1,mv:1.14,hu:1.03,bo:0.93,st:[4,3,4,2,5,3],g:'足がはやく、空も飛べる',b:'ボスに少し時間がかかる',s:['風の足','足がはやい。攻撃が当たると、MPが少しずつもどる。']},
karakuri:{cd:.8,r:.9,mv:.9,dr:.03,hu:0.95,bo:.95,st:[3,5,5,3,2,3],g:'砲台を置いて、連射する',b:'足がおそい',s:['仕掛け師','砲台や機兵が出ているあいだ、威力が12%上がる。']},
makyu:{cd:.86,mv:1.02,dr:-.08,hu:1,bo:1.1,st:[3,4,3,5,3,1],g:'1体の強い敵',b:'打たれ弱く、狩りは少しおそい',s:['月の矢','雑魚より、ボスへの威力が10%高い。']},
uta2:{r:1.08,h:1.1,mv:1.05,hu:.92,bo:0.79,st:[5,3,4,3,4,3],g:'五線の波で、前も広くまとめて攻撃',b:'拍子に合わない時は弱め',s:['拍子','2秒ごとの拍子に当てた攻撃は、威力が1.6倍になる。']},
assassin:{n:4,r:1.12,cd:.88,mv:1.08,dr:-.08,hu:1.08,bo:1.25,st:[1,4,2,5,4,1],g:'うしろへ回りこんで、1体をしとめる',b:'範囲がせまく、打たれ弱い',s:['背後の一突き','敵のうしろから当てると、威力が20%上がる。']},
entertainer:{r:1.26,hu:1,bo:0.92,st:[4,3,3,3,4,3],g:'大当たりが出ると強い',b:'強さにむらがある',s:['くじ引き','6%の確率で、威力が3倍になる。']},
kaitou:{r:1.08,cd:.9,mv:1.12,dr:-.05,hu:1.1,bo:1.07,st:[3,4,3,3,5,2],g:'足がはやく、お金がよくたまる',b:'打たれ弱い',s:['いただきます','敵が落とすお金が20%ふえる。']},
hei2:{r:1.3,h:1.4,cd:.9,mv:1.12,dr:-.05,hu:.86,bo:1.06,st:[5,4,3,3,5,2],g:'空を飛びまわって斬る。上下にも強い',b:'勢いがつくので、動かすのが少しむずかしい。地面では弱め',s:['立体の刃','空中にいるあいだ、威力が15%上がる。']},
nui2:{mv:.92,hu:1,bo:0.93,st:[4,2,5,3,2,3],g:'人形を6体まで置いて、その場をまもる',b:'足がおそく、動きまわる戦いは苦手',s:['人形たち','置いてある人形1体につき、自分の技の威力が3%上がる。']},
nin2:{n:4,r:1.42,cd:.9,mv:1,dr:-.08,hu:1.25,bo:1.13,st:[1,5,3,4,5,1],g:'いちばん足がはやい。敵の目の前へ一瞬で移って斬る',b:'範囲がせまく、打たれ弱い',s:['しとめ','残りHPが3割より少なくなった雑魚を、その場で倒す。']}};
TRAIT.nin2.fast=1;
const trLn=j=>{const l=lineage(j||P.job);return l[2]||''},trOf=j=>TRAIT[trLn(j)];
let trB=0,trR=0;
/* ダメージにかける倍率 */
function trMul(m,sk,cr){const T=trOf();if(!T)return 1;const p=P,k=trLn(),n=performance.now();let v=m.d.boss?T.bo:T.hu;
 switch(k){
 case'valkyrie':{const c=n-(m._cT||0)<1600&&n>=(m._cT||0)?Math.min(50,(m._cN||0)+1):0;m._cT=n;m._cN=c;v*=1+c*.003;break}
 case'kensei':if(cr)v*=1.15;break;
 case'ryu2':if(m.hp>(m.mhp||m.d.hp)*.8)v*=1.25;break;
 case'ank2':v*=1+.25*Math.max(0,1-p.hp/p.mhp);break;
 case'mas2':if(tfOn())v*=1.1;break;
 case'majokko':if(p.mp>p.mmp*.7)v*=1.12;break;
 case'shoukan':v*=1+Math.min(5,SUMS.filter(s=>!s.o).length)*.03;break;
 case'hoshiyomi':if(m.frz>0||m.pl||n-(m._pT||-9e9)<3000&&n>=m._pT)v*=1.2;break;
 case'bishop':if(n-trR>500||n<trR){trR=n;if(p.hp>0&&p.hp<p.mhp)p.hp=Math.min(p.mhp,p.hp+Math.ceil(p.mhp*.008))}break;
 case'sniper':v*=1+.22*Math.min(1,Math.abs(m.x-p.x)/480);break;
 case'spiritarcher':if(n-trR>300||n<trR){trR=n;p.mp=Math.min(p.mmp,p.mp+p.mmp*.004)}break;
 case'karakuri':if(SUMS.some(s=>!s.o))v*=1.12;break;
 case'uta2':{const b=Math.floor(n/2000);if(n%2000<520){v*=1.6;if(b!==trB){trB=b;const C=stage(p.x,p.y,p.dir);C.cir(p.x,p.y,58,'#ffe08a',5,.45).p({k:'star',c:['#ffe08a','#ffffff'],n:7,x:p.x,y:p.y-50,v:[60,190],l:.5,s:.6})}}break}
 case'assassin':if(m.dir&&(p.x-m.x)*m.dir<0||!m.dir&&Math.random()<.5)v*=1.2;break;
 case'entertainer':if(Math.random()<.06)v*=3;break;
 case'hei2':if(!p.ground)v*=1.15;break;
 case'nui2':if(sk.id!=='summ')v*=1+SUMS.filter(s=>!s.o).length*.03;break}
 return v}
const trDr=()=>{const T=trOf();return T?(T.dr||0)+(trLn()==='mas2'&&tfOn()?.1:0):0};
/* 移動技：系統ごとに、動き方そのものを変える */
const mvAs=(id,src,o)=>{const a=SK[id],b=JSON.parse(JSON.stringify(SK[src]));for(const q of['id','name','ic','tip','max','mp','gr','gd','_ft','like','uk','mag','fx'])delete b[q];const keep={};for(const q of['id','name','ic','tip','max','mp','gr','gd','_ft'])if(a[q]!==undefined)keep[q]=a[q];for(const q in a)delete a[q];Object.assign(a,b,keep,o)};
{const Z='↑で上、↓で下へ。';
/* 竜騎士：高く遠くへ跳んで、落ちた所をつらぬく */
mvAs('ryu2f','tatetobi',{dist:330,r:110,cd:.62,tip:'竜のように高く遠くへ跳び、落ちた場所をつらぬく。'});mvAs('ryu3g','seiikiotoshi',{dist:350,r:130,cd:.58,tip:'天高く跳び上がり、槍とともに落ちる。'});mvAs('ryu4d','skyfall',{dist:370,r:150,cd:.54,tip:'青い翼で空へ跳び、遠くの敵の上に落ちる。'});mvAs('ryu5d','meteorshield',{dist:395,r:165,cd:.5,tip:'王の翼で空高く跳び、流れ星のように落ちる。'});
/* 暗黒騎士：闇にしずんで、はなれた場所や上下の足場に出る */
mvAs('ank2f','leafwarp',{dist:225,cd:.6,tip:'影にしずんで、押している方向から出てくる。前と後の場所で闇がはじける。上や下の足場へも行ける。'});mvAs('ank3g','jigenwatari',{dist:265,r:120,h:130,cd:.55,tip:'蝙蝠の群れになって消え、押している方向にあらわれる。上や下の足場へも行ける。'});mvAs('ank4d','moonroad',{dist:285,r:130,h:140,cd:.5,tip:'深淵を通って、押している方向へ抜け出す。上や下の足場へも行ける。'});mvAs('ank5d','moonwarp',{dist:300,r:140,h:150,cd:.48,tip:'紅い月の光をたどって、押している方向へ移る。上や下の足場へも行ける。'});
/* 魔装士：長い噴射の突進。4次からは翼で飛ぶ */
mvAs('mas2f','beastride',{dist:330,cd:.75,h:90,tip:'背中から光をふき出し、いちばん長い距離をまっすぐ突っこむ。空中でも使える。'});mvAs('mas3g','beastride',{dist:390,cd:.7,h:100,n:12,hits:6,tip:'炎を2回ふき出し、敵をはね飛ばしながらまっすぐ突っこむ。空中でも使える。'});mvAs('mas4d','flygear',{dur:2.2,cd:2,tip:'炎の翼を開いて、しばらくの間空を飛ぶ。'+Z});mvAs('mas5d','jetwing',{dur:2.8,cd:1.9,tip:'いなずまの翼で、しばらくの間空を自由に飛ぶ。'+Z});
/* 吟遊詩人：音階の段を上り下りする */
mvAs('uta2f','leafwarp',{dist:260,cd:.42,tip:'音符にのってはね、押している方向へ移る。上や下の足場へも行ける。前と後の場所で音がはじける。'});mvAs('uta4d','moonroad',{dist:320,cd:.34,tip:'ドレミの段をかけあがり、押している方向へ移る。上や下の足場へも行ける。'});mvAs('uta5d','leafroad',{dur:2.9,cd:1.9,tip:'空にかかった鍵盤をすべって、しばらくの間空を飛ぶ。'+Z});
/* 人形使い：糸で敵を引きよせて、人形の前に集める */
mvAs('nui2f','hoshihiki',{r:360,h:150,cd:.9,mp:4,name:'糸よせ',tip:'糸を飛ばして前の敵をからめ、目の前まで引きよせる。人形の前に集めると強い。ボスは引きよせられない。'});mvAs('nui3g','shuccho',{r:440,cd:.9,tip:'糸をのばして、前方のいちばん遠い敵の所まで一気に渡る。まわりの敵もまとめて打つ。'});mvAs('nui4d','stardraw',{r:430,h:190,cd:.85,mp:7,name:'千の糸よせ',tip:'たくさんの糸で、前の敵をまとめて目の前まで引きよせる。ボスは引きよせられない。'});mvAs('nui5d','beastwind',{dur:2.6,cd:2,tip:'千本の糸に自分をつるして、しばらくの間空をわたる。'+Z});
/* 忍者：すぐまた使える瞬身だけでつなぐ */
mvAs('nin4d','takagake',{r:500,h:260,cd:.2,n:1,tip:'木の葉にまぎれて、押している方向の敵の目の前へ一瞬で移る。すぐまた使える。'});mvAs('nin5d','eaglegod',{r:540,h:280,cd:.17,n:1,tip:'いなずまになって、押している方向の敵の目の前へ一瞬で移る。すぐまた使える。'});
/* 兵団：ワイヤーで空中を何度も */
for(const[k,c]of[['hei2f',5],['hei4d',14]]){const s=SK[k];s.ch=c;s.dist=Math.round(s.dist*1.12);s.tip=s.tip.replace(/空中では\d+回まで/,'空中では'+c+'回まで')}
/* 剣聖：短く、とてもはやい */
for(const k of['tsubame','hiten','kamiayumi','setsuna'])if(SK[k]){SK[k].cd=+(SK[k].cd*.72).toFixed(3);SK[k].dist=Math.round(SK[k].dist*.85)}}
/* 範囲・速さ */
{const done=new Set();for(const e in JOBS)if(JOBS[e].tier===10){const T=TRAIT[lineage(e)[2]];if(!T)continue;for(const j of lineage(e).slice(2)){const J=JOBS[j];
 for(const k of J.skills){const s=SK[k];if(done.has(k)||!s.m||s.ult||s.uk||!/^(melee|zone|proj|dash)$/.test(s.t))continue;done.add(k);const c=T.cd||1;if(c!==1){s.cd=+(s.cd*c).toFixed(3);s.m=+(s.m*c).toFixed(6)}
  if(T.r)for(const q of['r','bk'])if(s[q]>0)s[q]=Math.round(s[q]*T.r);if(T.r&&s.dist&&s.t==='dash')s.dist=Math.round(s.dist*T.r);if(T.r&&s.fz)s.fz=+(s.fz*T.r).toFixed(2);if(T.h&&s.h>0)s.h=Math.round(s.h*T.h);if(T.n&&!s.bs&&s.n>2)s.n+=T.n}
 const b=J.basic;if(b&&!done.has(b)){done.add(b);const c=T.cd||1;b.cd=+(b.cd*Math.sqrt(c)).toFixed(3);b.m=+(b.m*Math.sqrt(c)).toFixed(5);if(T.r)b.r=Math.round(b.r*T.r)}}}}
/* 職業の説明に出す */
const TRN=['範囲','速さ','狩り','ボス','移動','守り'],trHtml=j=>{const T=TRAIT[lineage(j)[2]];if(!T)return'';return`<div class="trx"><div class="trxb">${T.st.map((v,i)=>`<span><i>${TRN[i]}</i><b>${[1,2,3,4,5].map(n=>`<u class="${n<=v?'on':''}"></u>`).join('')}</b></span>`).join('')}</div><p><em class="g">得意</em>${T.g}</p><p><em class="w">苦手</em>${T.b}</p><p><em class="s">${T.s[0]}</em>${T.s[1]}</p></div>`};
{const s=document.createElement('style');s.textContent=`.trx{background:rgba(4,16,20,.45);border-radius:8px;padding:7px 11px;margin:6px 0;font-size:12.5px;line-height:1.55}.trx p{margin:2px 0}.trx em{font-style:normal;font-weight:800;border-radius:5px;padding:1px 7px;margin-right:7px;font-size:11.5px;color:#10202a}.trx em.g{background:#8ae08a}.trx em.w{background:#ffae9a}.trx em.s{background:#ffe08a}.trxb{display:grid;grid-template-columns:repeat(3,1fr);gap:3px 14px;margin-bottom:5px}.trxb span{display:flex;align-items:center;gap:7px}.trxb i{font-style:normal;width:28px;color:#cfe8e4}.trxb b{display:flex;gap:2px}.trxb u{width:11px;height:9px;border-radius:2px;background:rgba(255,255,255,.14)}.trxb u.on{background:#ffd24a}`;document.head.append(s)}
/* v218 引きよせるだけだった職業にも、自分が動く技を：左右を押しながら使うと移動、押さなければ引きよせ */
for(const[k,src,o,t]of[['hoshihiki','leafwarp',{dist:270},'前の敵を目の前まで引きよせる。左右（または下）を押しながら使うと、星の光に乗って、その方向へ一瞬で移る。ボスは引きよせられない。'],['stardraw','moonroad',{dist:315},'前の敵を目の前まで一気に引きよせる。左右（または下）を押しながら使うと、流れ星になって、その方向へ一瞬で移る。ボスは引きよせられない。'],['gravitywell','moonwarp',{dist:335},'前の敵を重力で一気に引きよせる。左右（または下）を押しながら使うと、空間をまげて、その方向へ一瞬で移る。ボスは引きよせられない。'],['nui2f','leafwarp',{dist:250},'前の敵に糸をからめて、目の前まで引きよせる。左右（または下）を押しながら使うと、糸をたぐって、その方向へ一瞬で移る。ボスは引きよせられない。'],['nui4d','moonroad',{dist:300},'たくさんの糸で、前の敵をまとめて引きよせる。左右（または下）を押しながら使うと、糸をたぐって、その方向へ一瞬で移る。ボスは引きよせられない。']]){const s=SK[k],q=SK[src];s.alt={mv:'warp',dist:o.dist,r:q.r,h:q.h,n:q.n,hits:q.hits,m:q.m,cd:.45};s.tip=t}
TRAIT.hoshiyomi.b='足は少しおそめ';TRAIT.hoshiyomi.st[4]=3;
