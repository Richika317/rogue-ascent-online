/* ===== v072 新しい4系統（魔法少女・召喚士・からくり弓士・怪盗）と、4次職14種 =====
   sp:[クールタイム, 目標の威力] は威力の表を作るときに使う */
{const mx=[0,20,30,50,80],mm=[0,10,15,20,40];
const job=(id,o,sk)=>{const T=o.tier;JOBS[id]={...o,skills:sk.map(a=>{const [k,name,t,p,ic,tip]=a;SK[k]={name,max:t==='mv'?mm[T]:mx[T],t,mp:t==='pas'?undefined:10,cd:t==='pas'?undefined:4,ic,tip,...p};if(T===4&&t!=='pas'&&t!=='pbuff')SK[k].gr=.02;if(t==='pas')delete SK[k].mp,delete SK[k].cd;if(p.sp)SK[k].cd=p.sp[0];return k})}};
const B=(id,name,buf,ic,T)=>[id,name,'pbuff',{buf,v:{2:{atk:.008,mag:.008,cri:.005,dr:.007,spd:.008},3:{atk:.006,mag:.006,cri:.004,dr:.005,spd:.006},4:{atk:.005,mag:.005,cri:.003,dr:.004,spd:.005}}[T][buf],mp:20,cd:4},ic,'自分と近くのパーティーの'+{atk:'物理攻撃が上がる',mag:'魔法攻撃が上がる',cri:'クリティカル率が上がる',dr:'受けるダメージが減る',spd:'移動速度が上がる'}[buf]+'。'];
const pn={atkP:'物理攻撃',magP:'魔法攻撃',defP:'防御',hpP:'最大HP',mpP:'最大MP',cri:'クリティカル率',eva:'回避率',mpr:'MPの回復',healP:'回復量'};
const A=(id,name,p,ic)=>{const u=Object.keys(p).filter(k=>pn[k]).map(k=>pn[k]);return[id,name,'pas',{p},ic,(u.length?u.join('と')+'が上がる。':'')+(p.dr?'受けるダメージが減る。':'')+(p.mg?'受けるダメージの一部を、HPの代わりにMPで受ける。':'')]};
const U=(id,name,ic,tip,x={})=>[id,'奥義・'+name,'zone',{ult:1,r:760,bk:760,h:620,n:30,hits:18,sp:[30,.3],shake:1,...x},ic,tip+'まわり全部の敵に当たり、出している間は攻撃を受けない。'];
/* ---- 魔法少女 ---- */
job('majokko',{name:'魔法少女',tier:2,from:'mage',req:50,tc:'asutera',hpL:6,mpL:25,wpn:'staff',cape:'#ff9ac0',auto:{int:4,dex:1},desc:'HPは少ないが、受けるダメージの一部をMPで受ける。きらきらの魔法で戦う。'},[
 ['kirashot','きらめきショット','proj',{spd:820,r:480,hits:3,mag:1,fx:'#ff9ad0',sp:[.3,.46]},'#ff9ad0','きらめく星を3つ飛ばす。'],
 ['heartrain','ハートレイン','zone',{r:440,h:250,n:8,hits:6,mag:1,sp:[.85,.34]},'#ff7ab0','ハートの雨を降らせる。'],
 ['houkiboshi','ほうき星ダッシュ','mv',{mv:'flash',dist:270,ch:3,h:84,hits:3,n:6,mag:1,sp:[.3,.104]},'#ffc8e4','ほうき星になって、押している方向へ飛び抜ける。空中では3回まで。敵に当てると回数が戻る。'],
 A('manaveil','魔力のヴェール',{mg:.02},'#c8a0ff'),A('kirakokoro','きらきらの心',{mpP:.01,magP:.005},'#ffe08a'),B('ouenuta','がんばれの歌','mag','#ffb0d0',2)]);
job('kirameki',{name:'煌めきの魔法少女',tier:3,from:'majokko',req:100,tc:'asutera',hpL:7,mpL:30,wpn:'staff',cape:'#ffb8d8',auto:{int:4,dex:1},desc:'あこがれの剣と魔法をひとつにした、煌めくヒロイン。'},[
 ['starsword','スターライトソード','melee',{r:170,h:110,n:6,hits:9,mag:1,sp:[.6,.46]},'#ffc0e0','あこがれの剣士をまねた、星の光の剣で9回斬る。'],
 ['onstage','オンステージ','zone',{r:460,h:280,n:10,hits:10,mag:1,sp:[1.2,.34]},'#ffd86a','ステージの光をあびて、まわりの敵に歌とダンスをおみまいする。'],
 ['shining','マジカルシャイニング','proj',{spd:1100,r:620,pierce:1,n:5,mh:7,mag:1,fx:'#ffb0e8',sp:[.5,.42]},'#ff8ac8','まっすぐのびる光の魔法。並んだ敵を貫く。'],
 ['ribbonfly','ふわふわリボン','mv',{mv:'fly',dur:1.8,sp:[2,0]},'#ffd0e8','リボンにのって、しばらくの間ふわふわ飛ぶ。↑で上、↓で下へ。'],
 A('namida','泣かない約束',{mg:.006,hpP:.004},'#8ac0ff'),A('akogare','あこがれの背中',{magP:.008,cri:.002},'#ffe08a'),B('encore','アンコール','mag','#ff9ac8',3)]);
job('seiten',{name:'星天のマジカルプリンセス',tier:4,from:'kirameki',req:200,tc:'asutera',hpL:9,mpL:36,wpn:'staff',cape:'#ffe0f4',auto:{int:4,dex:1},desc:'星空いっぱいの魔力をまとう、魔法少女の頂点。'},[
 ['hoshiken','星剣アステリズム','melee',{r:300,h:190,n:12,hits:12,mag:1,sp:[.55,.46]},'#ffb0e0','星座をなぞるように、光の剣で12回斬る。'],
 ['parade','スターパレード','zone',{r:680,h:480,n:18,hits:12,mag:1,sp:[1.3,.34]},'#ffe06a','星たちの行進が、画面の敵をにぎやかに吹き飛ばす。'],
 ['heartbeam','ミラクルハートビーム','proj',{spd:1300,r:800,pierce:1,n:10,mh:9,mag:1,fx:'#ff8ad0',sp:[.45,.44]},'#ff6ab8','特大のハートの光で、並んだ敵をまとめて貫く。'],
 ['waltz','ほうき星ワルツ','mv',{mv:'flash',dist:340,ch:6,h:110,hits:4,n:10,mag:1,sp:[.22,.112]},'#ffd0f0','踊るように、押している方向へ飛び抜ける。空中では6回まで。敵に当てると回数が戻る。'],
 U('grandstage','キラキラグランドステージ','#ff9ae0','空いっぱいのステージで、最高の魔法を見せる。',{mag:1}),
 A('hoshinegai','星に願いを',{magP:.005},'#fff0a0'),A('princess','プリンセスの涙',{mg:.0025,mpP:.004},'#a8d0ff'),B('minnade','みんなで歌おう','mag','#ff8ac0',4)]);
/* ---- 召喚士 ---- */
job('shoukan',{name:'召喚士',tier:2,from:'mage',req:50,tc:'summoner',hpL:11,mpL:19,wpn:'staff',cape:'#3a7a78',auto:{int:4,vit:1},desc:'契約した獣を呼び出す。獣は一緒について来て、自動で敵を攻撃する。'},[
 ['smwolf','契約獣・月狼','summon',{beast:'sm_wolf',life:60,per:.8,r:420,n:3,hits:3,mag:1,cd:3,sp:[3,.34]},'#a8b8ff','月の狼を呼び出す。一緒に走り、近くの敵にかみつく。'],
 ['spiritfang','霊獣の牙','proj',{spd:860,r:480,hits:2,mh:2,mag:1,fx:'#8ae0d0',sp:[.3,.42]},'#7ad8c8','霊獣の牙を2つ飛ばす。'],
 ['beastride','獣乗り','mv',{mv:'rush',dist:300,h:84,hits:4,n:8,mag:1,kb:140,sp:[.55,.112]},'#c8b890','獣の背にのって突っ走り、ぶつかった敵をはね飛ばす。空中でも使える。'],
 A('keiyaku','契約の絆',{magP:.008},'#e8c878'),A('reiryoku','霊力の泉',{mpP:.008,mpr:.002},'#6ac8e0'),B('beastroar','獣の遠吠え','mag','#b0a0ff',2)]);
job('keiyakusha',{name:'霊獣の契約者',tier:3,from:'shoukan',req:100,tc:'summoner',hpL:13,mpL:23,wpn:'staff',cape:'#2a6a88',auto:{int:4,vit:1},desc:'炎の鳥とも契約した召喚士。獣たちと並んで戦う。'},[
 ['smbird','契約獣・炎鳥','summon',{beast:'sm_bird',life:60,per:1,r:560,n:6,hits:4,mag:1,cd:3,sp:[3,.28]},'#ff9a4a','炎の鳥を呼び出す。空から炎を落とす。月狼と一緒に呼べる。'],
 ['beasthorde','霊獣の群れ','zone',{r:460,h:260,n:10,hits:8,mag:1,sp:[1,.34]},'#8ae0c0','霊獣の群れが駆け抜ける。'],
 ['claw','召喚陣・大爪','melee',{r:170,h:120,n:6,hits:6,mag:1,sp:[.6,.42]},'#b8a8ff','足元の陣から巨大な爪を呼び、敵を引き裂く。'],
 ['sumwarp','召喚転移','mv',{mv:'warp',dist:340,r:120,h:130,hits:4,n:8,mag:1,sp:[.5,.12]},'#9a8aff','自分を呼び出すように、押している方向へ移る。前と後の場所で力が弾ける。'],
 A('soulbond','魂の結びつき',{magP:.008,hpP:.004},'#ffd87a'),A('beastguard','獣の守り',{dr:.004,hpP:.004},'#a8c8a0'),B('packhunt','群れの狩り','cri','#ff9a7a',3)]);
job('banrei',{name:'万霊の召喚王',tier:4,from:'keiyakusha',req:200,tc:'summoner',hpL:17,mpL:28,wpn:'staff',cape:'#4a3a9a',auto:{int:4,vit:1},desc:'星の竜をも従える、すべての霊獣の王。'},[
 ['smdragon','契約獣・星竜','summon',{beast:'sm_dragon',life:90,per:1.1,r:680,n:10,hits:6,mag:1,cd:3,sp:[3,.3]},'#8a9aff','星の竜を呼び出す。広い範囲に星の息を吐く。ほかの獣と一緒に呼べる。'],
 ['beastmarch','万獣の行進','zone',{r:680,h:480,n:18,hits:12,mag:1,sp:[1.2,.32]},'#8ae8c8','数えきれない霊獣が、地響きを立てて駆け抜ける。'],
 ['dragonbreath','竜の息吹','proj',{spd:1200,r:780,pierce:1,n:10,mh:8,mag:1,fx:'#8ab0ff',sp:[.45,.42]},'#6a9aff','竜の口から、すべてを貫く息を放つ。'],
 ['dragonride','竜翔','mv',{mv:'fly',dur:2.4,sp:[2,0]},'#a8b8ff','竜の背にのって、しばらくの間空を飛ぶ。↑で上、↓で下へ。'],
 U('banreishou','万霊招来','#9a8aff','契約したすべての霊獣を一度に呼び出す。',{mag:1}),
 A('kingbond','王の契約',{magP:.005},'#ffd24a'),A('spiritking','霊王の加護',{hpP:.004,dr:.002},'#8ae0d0'),B('kingroar','王の咆哮','mag','#c8a0ff',4)]);
/* ---- からくり弓士 ---- */
job('karakuri',{name:'からくり弓士',tier:2,from:'archer',req:50,tc:'neji',hpL:14,mpL:8,wpn:'bow',cape:'#8a6a3a',auto:{dex:3,str:2},cri:.03,desc:'自分で組んだ仕掛けで戦う。砲台を置いて、敵を撃たせる。'},[
 ['gearshot','歯車の矢','proj',{spd:900,r:560,hits:3,fx:'#e8c06a',sp:[.3,.46]},'#e8b84a','歯車で回転する矢を3本撃つ。'],
 ['turret','からくり砲台','summon',{beast:'sm_turret',fix:1,life:40,per:.5,r:560,n:1,hits:2,cd:2,sp:[2,.3]},'#c89a5a','その場に砲台を置く。敵を見つけて自動で撃ち続ける。'],
 ['springjump','バネ跳び','mv',{mv:'back',dist:260,hits:3,mh:2,spd:900,r:540,fx:'#ffd87a',sp:[.6,.12]},'#a8c86a','足のバネで後ろへ跳びながら、前へ3本撃つ。'],
 A('tuneup','日々の調整',{atkP:.008},'#a8b0c0'),A('gogglesight','精密ゴーグル',{cri:.004},'#6ac0e0'),B('teamup','みんなの整備','cri','#ffc86a',2)]);
job('kikou',{name:'機巧の射手',tier:3,from:'karakuri',req:100,tc:'neji',hpL:16,mpL:10,wpn:'bow',cape:'#6a5a4a',auto:{dex:3,str:2},cri:.05,desc:'爆弾と連射機構をあやつる、からくりの達人。'},[
 ['autofire','連射機構','proj',{spd:980,r:620,hits:5,mh:2,fx:'#ffd08a',sp:[.4,.46]},'#ffb84a','仕掛け弓が、目にもとまらない速さで5本撃つ。'],
 ['timebomb','時限爆弾','zone',{r:440,h:240,n:10,hits:6,sp:[1,.34]},'#ff7a4a','爆弾をばらまいて、まとめて爆発させる。'],
 ['steelrain','鋼の矢雨','zone',{r:480,h:300,n:10,hits:10,sp:[1.3,.3]},'#a8b8d0','空へ打ち上げた筒から、鋼の矢が降りそそぐ。'],
 ['rocketjump','ロケット跳び','mv',{mv:'leap',dist:290,r:170,h:120,hits:5,n:10,kb:240,sp:[.9,.136]},'#ff9a5a','ロケットで前へ高く跳び、落ちた場所を爆発させる。'],
 A('masterwork','会心の作',{atkP:.008,cri:.002},'#ffd24a'),A('armorplate','組み込み装甲',{defP:.006,hpP:.004},'#8a98a8'),B('fullthrottle','全力運転','atk','#ff8a4a',3)]);
job('tenki',{name:'天機の大技師',tier:4,from:'kikou',req:200,tc:'neji',hpL:20,mpL:12,wpn:'bow',cape:'#3a5a7a',auto:{dex:3,str:2},cri:.07,desc:'空をも動かす大からくりを作り上げた、伝説の技師。'},[
 ['skycannon','天機砲','summon',{beast:'sm_cannon',fix:1,life:60,per:.9,r:760,n:8,hits:5,cd:2,sp:[2,.3]},'#8ac0ff','大きな砲台を置く。広い範囲の敵をまとめて撃つ。からくり砲台と一緒に置ける。'],
 ['railarrow','徹甲の大矢','proj',{spd:1500,r:820,pierce:1,n:10,mh:8,fx:'#8ae0ff',sp:[.45,.46]},'#6ad0ff','電気の力で撃ち出す大矢。並んだ敵をまとめて貫く。'],
 ['missilerain','千の飛び筒','zone',{r:680,h:480,n:18,hits:12,sp:[1.2,.32]},'#ff8a5a','数えきれない飛び筒が、敵を追いかけて爆発する。'],
 ['flygear','飛行装置','mv',{mv:'fly',dur:2.4,sp:[2,0]},'#a8d8ff','背中の装置で、しばらくの間空を飛ぶ。↑で上、↓で下へ。'],
 U('kishin','機神起動','#ffb84a','山のように大きなからくりを動かし、地上を打ちすえる。'),
 A('genius','天才の証',{atkP:.005},'#ffe08a'),A('overclock','限界突破機構',{cri:.0015,eva:.001},'#ff6a6a'),B('greatfactory','大工房の誇り','atk','#ffb06a',4)]);
/* ---- 怪盗 ---- */
job('kaitou',{name:'怪盗',tier:2,from:'thief',req:50,tc:'misty',hpL:13,mpL:9,wpn:'dagger',cape:'#2a2a6a',auto:{dex:3,str:2},eva:.12,cri:.06,desc:'カードを投げ、煙に消える。はなやかで素早い盗みの名人。'},[
 ['cardthrow','カード投げ','proj',{spd:940,r:500,hits:3,fx:'#ffffff',sp:[.3,.46]},'#ff6a7a','切れ味のいいカードを3枚投げる。'],
 ['smokebomb','煙玉','zone',{r:400,h:220,n:8,hits:5,freeze:1.5,sp:[.9,.32]},'#b8b8d0','煙玉で敵の目をくらませ、その間に斬る。敵は少しの間動けない。'],
 ['switchact','すり替わり','mv',{mv:'blink',r:480,h:220,hits:5,n:1,crit:.2,sp:[.35,.16]},'#c8a8ff','押している方向のいちばん近い敵と入れ替わるように回り込み、斬る。'],
 A('lightfoot','軽やかな足取り',{eva:.004},'#8ad0e0'),A('sharpeye','目利き',{cri:.004},'#ffd24a'),B('showoff','はなやかな幕開け','cri','#ff8ab0',2)]);
job('daikaitou',{name:'大怪盗',tier:3,from:'kaitou',req:100,tc:'misty',hpL:15,mpL:11,wpn:'dagger',cape:'#3a1a5a',auto:{dex:3,str:2},eva:.14,cri:.09,desc:'ねらったものは必ず手に入れる、夜の人気者。'},[
 ['elegant','華麗なる一幕','melee',{r:170,h:110,n:6,hits:10,sp:[.6,.46]},'#ffb0d0','踊るように10回斬りつける。'],
 ['royalflush','ロイヤルカード','zone',{r:460,h:280,n:10,hits:9,sp:[1.1,.34]},'#ffd86a','巨大なカードが次々に舞い降りる。'],
 ['mirage','ミラージュステップ','dash',{dist:300,r:120,h:100,n:8,hits:7,sp:[.8,.27]},'#a8a0ff','いくつもの分身と一緒に駆け抜ける。'],
 ['capeglide','マント滑空','mv',{mv:'fly',dur:1.8,sp:[2,0]},'#8a7ad8','マントを広げて、しばらくの間空をすべる。↑で上、↓で下へ。'],
 A('trickster','奇術の心得',{atkP:.008,cri:.002},'#ff7a9a'),A('vanishact','消失の技',{eva:.003,dr:.002},'#9a9ac0'),B('nightshow','夜のショータイム','atk','#c88aff',3)]);
job('kaitouou',{name:'月夜の怪盗王',tier:4,from:'daikaitou',req:200,tc:'misty',hpL:19,mpL:13,wpn:'dagger',cape:'#e8e0ff',auto:{dex:3,str:2},eva:.16,cri:.12,desc:'月さえ盗むとうわさされる、怪盗の王。'},[
 ['joker','ジョーカー','melee',{r:290,h:180,n:12,hits:13,sp:[.55,.46]},'#ff5a8a','切り札とともに舞い、13回斬りつける。'],
 ['jewelrain','宝石の雨','zone',{r:680,h:480,n:18,hits:12,sp:[1.2,.33]},'#6ae0ff','盗み出した宝石を、惜しげもなく降らせる。'],
 ['fourcard','フォーカード','proj',{spd:1100,r:760,hits:4,mh:3,fx:'#ffe08a',sp:[.35,.46]},'#ffd24a','敵を追いかける4枚のカードを投げる。'],
 ['phantomwalk','幻の足取り','mv',{mv:'flash',dist:340,ch:7,h:110,hits:4,n:10,sp:[.22,.112]},'#c8b8ff','幻のように、押している方向へ駆け抜ける。空中では7回まで。敵に当てると回数が戻る。'],
 U('yokoku','大いなる予告状','#ffd86a','予告状どおりに月が落ち、すべてを盗み去る。'),
 A('masterthief','盗みの極み',{atkP:.004,cri:.001},'#ffc84a'),A('moonveil','月のヴェール',{eva:.002,hpP:.003},'#b8c0ff'),B('finaleshow','真夜中の大舞台','atk','#ff8ac0',4)]);
/* ---- これまでの10職業の4次 ---- */
job('tenjun',{name:'天盾の守護王',tier:4,from:'bastion',req:200,tc:'gra',hpL:36,mpL:8,wpn:'hammer',cape:'#ffe8a8',auto:{str:3,vit:2},desc:'空を支えるほどの盾で、すべての仲間を守る王。'},[
 ['starhammer','星砕きの大槌','melee',{r:310,h:220,n:12,hits:8,kb:380,shake:1,sp:[.7,.44]},'#ffd24a','星をも砕く大槌を振り下ろす。'],
 ['lightfort','光輪城塞','zone',{r:680,h:440,n:18,hits:10,sp:[1.3,.32]},'#fff0a0','光の城壁が地面からせり上がり、敵を打ち上げる。'],
 ['kingmarch','王盾の進軍','dash',{dist:420,r:170,h:150,n:14,hits:9,kb:320,sp:[.7,.27]},'#e8d8a0','光の大盾をかまえて突き進む。'],
 ['skyfall','天盾降臨','mv',{mv:'leap',dist:340,r:270,h:180,hits:7,n:14,kb:260,sp:[.8,.15]},'#ffe9a8','空高く跳び、大きな盾とともに落ちる。'],
 U('senjou','千年城壁','#ffe08a','千年くずれない城を呼び出し、敵を押しつぶす。'),
 A('kingguard','守護王の誇り',{atkP:.004,hpP:.004},'#c9b37a'),A('unbreak','くずれぬ誓い',{dr:.002,defP:.005,kbr:.004},'#cfd2ec'),B('kingoath','王の誓約','dr','#ffe9a8',4)]);
job('sekijo',{name:'暁翼の戦神姫',tier:4,from:'tensohime',req:200,tc:'val',hpL:28,mpL:13,wpn:'spear',cape:'#ffd8c0',auto:{str:3,int:1,vit:1},desc:'夜明けの翼で空を翔ける、戦の女神。'},[
 ['dawndance','暁天の槍舞','melee',{r:310,h:190,n:12,hits:13,sp:[.55,.46]},'#ffb08a','朝焼けのように燃える槍で、13回舞い斬る。'],
 ['dawnrain','黎明の槍雨','zone',{r:680,h:480,n:18,hits:10,sp:[1.2,.33]},'#ffd0a0','夜明けの空から、光の槍が降りそそぐ。'],
 ['whitelance','神速の白槍','proj',{spd:1500,r:780,pierce:1,n:10,mh:7,fx:'#fff0e0',sp:[.45,.42]},'#fff4e8','目にもとまらない速さで白い槍を投げ、敵を貫く。'],
 ['dawnwing','暁翼飛翔','mv',{mv:'flash',dist:350,ch:8,h:110,hits:5,n:10,sp:[.22,.112]},'#ffc8a0','暁の翼で、押している方向へ翔ける。空中では8回まで。敵に当てると回数が戻る。'],
 U('reimei','黎明天翔','#ffb86a','夜明けの光そのものになって、戦場を貫く。'),
 A('wargod','戦神の魂',{atkP:.005,magP:.002},'#e85a4a'),A('dawnbless','暁の祝福',{hpP:.004,eva:.0015},'#fff0d8'),B('dawnhymn','夜明けの聖歌','atk','#ffa07a',4)]);
job('musou',{name:'無双の剣神',tier:4,from:'kengo',req:200,tc:'astral',hpL:27,mpL:9,wpn:'sword',cape:'#dfe8ff',auto:{str:3,dex:2},cri:.08,desc:'ただ一振りで天も地も分かつ、剣の神。'},[
 ['senjin','千刃万華','melee',{r:310,h:190,n:12,hits:18,sp:[.55,.47]},'#ffa8c8','千の刃が花のように咲く18連撃。'],
 ['dankai','断界の一閃','dash',{dist:460,r:160,h:150,n:14,hits:8,sp:[.7,.28]},'#d8ecff','世界ごと断ち切るように駆け抜ける。'],
 ['kenran','剣嵐','zone',{r:660,h:460,n:18,hits:12,sp:[1.2,.32]},'#a8c8ff','無数の剣が嵐になって吹き荒れる。'],
 ['kamiayumi','神歩','mv',{mv:'flash',dist:360,ch:10,h:110,hits:5,n:10,sp:[.2,.112]},'#e8f4ff','神の足で、押している方向へ斬り抜ける。空中では10回まで。敵に当てると回数が戻る。'],
 U('musoutenchi','無双天地','#cfe8ff','ただ一太刀。遅れて、すべてが斬れる。'),
 A('kenshin','剣神の境地',{atkP:.005},'#a8b8c8'),A('mushin','無心',{cri:.0015,eva:.001},'#e8f0ff'),B('kenki','剣気解放','atk','#ff8a6a',4)]);
job('bansho',{name:'万象の大魔導',tier:4,from:'daikenja',req:200,tc:'elfin',hpL:14,mpL:30,wpn:'staff',cape:'#6a3ac8',auto:{int:4,dex:1},desc:'火も水も風も光も、すべてを言葉ひとつで動かす。'},[
 ['fourworlds','四界の裁き','zone',{r:680,h:480,n:18,hits:12,mag:1,sp:[1.3,.36]},'#c89aff','炎・氷・雷・風が、いちどに敵を襲う。'],
 ['primalfire','原初の炎','proj',{spd:900,r:720,aoe:190,mh:8,mag:1,fx:'#ff8a3a',sp:[.5,.46]},'#ff7a2a','世界で最初の炎を放つ。当たると大きく爆発する。'],
 ['icecage','氷界の檻','zone',{r:660,h:460,n:18,hits:8,freeze:4,mag:1,sp:[1.6,.28]},'#9ae8ff','広い範囲を氷の檻に閉じ込める。'],
 ['banshowarp','万象渡り','mv',{mv:'warp',dist:460,r:190,h:190,hits:5,n:12,mag:1,sp:[.35,.136]},'#b89aff','万象を渡って、押している方向へ移る。前と後の場所で大爆発が起きる。'],
 U('houkai','万象崩壊','#a06aff','この世の理をほどき、すべてを光にかえす。',{mag:1}),
 A('allwisdom','万象の理解',{magP:.005},'#8a7aff'),A('manaocean','魔力の大海',{mpP:.005,mpr:.001},'#4a8ad0'),B('truth','真理の光','mag','#d8c8ff',4)]);
job('tenkyu',{name:'天球の導き手',tier:4,from:'seishuku',req:200,tc:'elfin',hpL:14,mpL:29,wpn:'staff',cape:'#1a2a7a',auto:{int:4,dex:1},desc:'星々の道すじを決める、天球の主。'},[
 ['starriver','流星の大河','zone',{r:680,h:500,n:18,hits:12,mag:1,sp:[1.2,.34]},'#8ab0ff','流れ星が川のように降りそそぐ。'],
 ['cometarrow','彗星の矢','proj',{spd:1200,r:780,hits:3,mh:4,mag:1,fx:'#a8d0ff',sp:[.4,.46]},'#a8c8ff','敵を追いかける3つの彗星を放つ。'],
 ['orrery','天球儀の輪','melee',{r:280,h:200,n:12,hits:10,mag:1,sp:[.7,.38]},'#ffd87a','巨大な天球儀を回し、まわりの敵を巻き込む。'],
 ['stardraw','星の大引力','mv',{mv:'pull',r:680,h:260,hits:5,n:16,mag:1,sp:[.9,.102]},'#9a8aff','前方の敵を、目の前まで一気に引き寄せる。ボスは引き寄せられない。'],
 U('sousei','銀河創生','#7a8aff','新しい銀河を生み出し、その光で焼き尽くす。',{mag:1}),
 A('celestial','天球の理',{magP:.004,cri:.001},'#4a6ad0'),A('stararmor','星の衣',{dr:.0015,mpP:.004},'#c8b070'),B('guidingstar','導きの星','dr','#a8a0ff',4)]);
job('gyoukou',{name:'暁光の聖導師',tier:4,from:'archbishop',req:200,tc:'iya',hpL:19,mpL:23,wpn:'rod',cape:'#fff8d8',auto:{int:3,vit:2},desc:'闇の世にも朝をもたらす、癒やしと光の導き手。'},[
 ['dawnray','暁の光条','zone',{r:680,h:480,n:18,hits:12,mag:1,sp:[1.2,.4]},'#fff0a0','朝の光が、いくつもの柱になって降りる。'],
 ['holywaltz','聖なる輪舞','melee',{r:290,h:190,n:12,hits:10,mag:1,sp:[.6,.44]},'#ffe8b8','光の輪とともに舞い、まわりの敵を清める。'],
 ['goddess','女神の息吹','heal',{amt:.35,r:600,cd:3,mp:40},'#a8f0c0','自分と近くの仲間を、大きく回復する。'],
 ['lightstep','光翼転移','mv',{mv:'warp',dist:420,r:170,h:170,hits:5,n:12,mag:1,sp:[.4,.136]},'#fff2c0','光になって、押している方向へ移る。前と後の場所で光が弾ける。'],
 U('tenkou','天光降臨','#fff0b0','天から降りた光が、すべての闇をはらう。',{mag:1}),
 A('saintking','聖導の祈り',{magP:.004,healP:.005},'#f2e6b0'),A('eternal','とこしえの光輪',{hpP:.004,dr:.0015},'#fff8c8'),B('sacredveil','天のとばり','dr','#ffe08a',4)]);
job('hasha',{name:'天弓の覇者',tier:4,from:'takame',req:200,tc:'sera',hpL:19,mpL:11,wpn:'bow',cape:'#c8a050',auto:{dex:3,str:2},cri:.1,desc:'地平線の向こうの的さえ射抜く、弓の覇者。'},[
 ['godspeed','神速連矢','proj',{spd:1200,r:800,hits:5,mh:3,fx:'#ffe08a',sp:[.4,.47]},'#ffd86a','5本の矢を、ひと息に放つ。'],
 ['skyarrow','天墜の大矢','proj',{spd:1500,r:860,pierce:1,n:10,mh:8,fx:'#ff9a5a',sp:[.55,.44]},'#ff8a4a','空を引き裂く大矢。並んだ敵をまとめて貫く。'],
 ['kingstorm','覇王の矢嵐','zone',{r:700,h:480,n:18,hits:14,sp:[1.2,.32]},'#e8c878','空を埋めつくす矢が降りそそぐ。'],
 ['takagake','鷹翔け','mv',{mv:'blink',r:760,h:320,hits:5,n:1,crit:.15,sp:[.35,.16]},'#f0d8a0','鷹のように、押している方向の敵のもとへ一瞬で飛ぶ。'],
 U('tensen','天穿','#ffd24a','天に向けて放った一矢が、空ごと落ちてくる。'),
 A('kingbow','弓王の極み',{atkP:.005},'#8a6a3a'),A('horizon','地平の目',{cri:.0018},'#ffe8a8'),B('kingsign','覇者の号令','atk','#ffa06a',4)]);
job('seireiou',{name:'精霊王の射手',tier:4,from:'shinra',req:200,tc:'sera',hpL:19,mpL:15,wpn:'bow',cape:'#5ac88a',auto:{dex:3,int:1,str:1},cri:.05,desc:'すべての精霊に愛された、森の王。'},[
 ['kingarrow','精霊王の矢','proj',{spd:1000,r:760,hits:6,mh:2,fx:'#a0ffb8',sp:[.4,.46]},'#8af0a8','精霊の宿る6本の矢が、敵を追いかける。'],
 ['ancienttree','千年樹の怒り','zone',{r:680,h:460,n:18,hits:10,sp:[1.2,.33]},'#7ac86a','千年樹の根が、地面を突き破って襲いかかる。'],
 ['windflower','風花の舞','melee',{r:290,h:190,n:12,hits:12,sp:[.6,.42]},'#ffc0dc','花と風をまとって舞う12連撃。'],
 ['spiritroad','精霊の風道','mv',{mv:'fly',dur:2.4,sp:[2,0]},'#a8f0d0','精霊が作る風の道を飛ぶ。↑で上、↓で下へ。'],
 U('bansho4','森羅万象','#8aff9a','森・風・花・水、すべての精霊が力を貸す。'),
 A('kingheart','精霊王の心',{atkP:.004,magP:.002},'#4a8a5a'),A('evergreen','常緑の命',{hpP:.004,eva:.0015},'#8ad08a'),B('greathymn','大いなる森の歌','atk','#9fe0b0',4)]);
job('tokoyami',{name:'常闇の支配者',tier:4,from:'kageboshi',req:200,tc:'zev',hpL:20,mpL:10,wpn:'dagger',cape:'#1a0a2a',auto:{dex:3,str:2},eva:.17,cri:.15,desc:'夜そのものを従える、影の王。'},[
 ['darkfang','常闇の牙','melee',{r:280,h:180,n:10,hits:12,crit:.1,sp:[.55,.47]},'#8a5ad8','闇の牙が急所をえぐる12連撃。'],
 ['shadowbind','影縛り','zone',{r:660,h:440,n:18,hits:9,freeze:2.5,sp:[1.3,.3]},'#5a4a9a','足元の影が敵をつかみ、動きを止めて切り裂く。'],
 ['thousandblade','千影連刃','dash',{dist:440,r:150,h:140,n:14,hits:10,sp:[.65,.28]},'#a08ae8','千の影とともに駆け抜ける。'],
 ['darkwalk','闇渡り','mv',{mv:'multi',r:760,h:420,hits:5,n:14,crit:.2,sp:[1.4,.128]},'#6a5ab8','闇にとけて、まわりの敵から敵へ次々に飛び移りながら斬る。その間は攻撃を受けない。'],
 U('owari','終の夜','#7a5ad0','明けない夜がおとずれ、すべての影が牙をむく。'),
 A('nightking','夜王の極み',{atkP:.004,cri:.001},'#3a3448'),A('formless','形なき影',{eva:.0025},'#8a8a9a'),B('nightoath','常闇の契約','cri','#a86ad8',4)]);
job('soushihai',{name:'夢の総支配人',tier:4,from:'manager',req:200,tc:'gori',hpL:21,mpL:12,wpn:'fist',cape:'#e8b83a',auto:{str:2,dex:2,vit:1},eva:.1,cri:.04,desc:'夢の国をまるごと動かす、いちばん偉い人。'},[
 ['bigservice','大盤振る舞い','melee',{r:280,h:180,n:12,hits:14,sp:[.55,.47]},'#ffb04a','おしげもない14連続サービスパンチ。'],
 ['fireworks','花火大会','zone',{r:690,h:500,n:18,hits:12,sp:[1.2,.33]},'#ff8ad0','夜空いっぱいの花火を打ち上げる。敵も一緒に打ち上がる。'],
 ['coaster','ジェットコースター','dash',{dist:480,r:160,h:150,n:14,hits:9,kb:260,sp:[.7,.27]},'#ff6a5a','特製コースターで敵の列に突っ込む。'],
 ['express','特急出張','mv',{mv:'far',r:900,h:360,hits:6,n:10,sp:[.7,.144]},'#ffd24a','前方のいちばん遠い敵のところまで、特急で出張する。'],
 U('finale','グランドフィナーレ','#ffd84a','閉園前のいちばん派手なショーを、敵の頭の上で開く。'),
 A('bossease','総支配人の貫禄',{atkP:.004,hpP:.003},'#c8902a'),A('yearbonus','特別ボーナス',{cri:.001,eva:.001},'#ffe08a'),B('dreamteam','夢のチームワーク','atk','#ffa04a',4)]);
/* ---- エルフの魔弓士（魔法で計算する弓） ---- */
job('makyu',{name:'エルフの魔弓士',tier:2,from:'archer',req:50,tc:'liefe',hpL:10,mpL:20,wpn:'bow',cape:'#4a8a9a',magbow:1,ear:1,auto:{int:4,dex:1},cri:.02,desc:'古い森に伝わる魔法の弓を使う。弓の攻撃力が、そのまま魔法攻撃になる。'},[
 ['moonarrow','月光の矢','proj',{spd:880,r:560,hits:3,mag:1,fx:'#b8e8ff',sp:[.3,.46]},'#a8e0ff','月の光でできた矢を3本放つ。魔法攻撃で計算する。'],
 ['starthorn','星いばら','zone',{r:440,h:240,n:8,hits:6,freeze:1,mag:1,sp:[.9,.33]},'#8ae0b0','光るいばらが地面から伸びて、敵をからめ取る。'],
 ['leafwarp','木の葉渡り','mv',{mv:'warp',dist:320,r:110,h:120,hits:4,n:8,mag:1,sp:[.5,.12]},'#b0f0a0','木の葉になって、押している方向へ移る。前と後の場所で葉が舞い散る。'],
 A('oldlore','古き森の知恵',{magP:.008},'#c8b0ff'),A('longlife','長き命',{mpP:.008,mpr:.002},'#8ad0e0'),B('moonprayer','月への祈り','mag','#c8d8ff',2)]);
job('gekkou',{name:'月光の魔弓士',tier:3,from:'makyu',req:100,tc:'liefe',hpL:12,mpL:24,wpn:'bow',cape:'#5a6ac8',magbow:1,ear:1,auto:{int:4,dex:1},cri:.04,desc:'月と語り、七色の魔法の矢を操るエルフ。'},[
 ['prismshot','七色の矢','proj',{spd:960,r:620,hits:7,mag:1,fx:'#e0c0ff',sp:[.4,.46]},'#e0a8ff','七つの色の矢が、弧を描いて敵を追いかける。'],
 ['moonpillar','月光の柱','zone',{r:460,h:300,n:10,hits:9,mag:1,sp:[1.1,.34]},'#d8e8ff','月の光が柱になって降りそそぐ。'],
 ['spiritbow','魔弓・貫光','proj',{spd:1250,r:700,pierce:1,n:7,mh:7,mag:1,fx:'#8af0e0',sp:[.5,.42]},'#7ae8d8','魔力を込めた一矢が、並んだ敵を貫く。'],
 ['moonleap','月影の舞','mv',{mv:'flash',dist:300,ch:4,h:96,hits:4,n:7,mag:1,sp:[.26,.108]},'#c8d0ff','月の影をふんで、押している方向へ舞う。空中では4回まで。敵に当てると回数が戻る。'],
 A('elfeye','エルフの瞳',{magP:.006,cri:.003},'#8af0c0'),A('moonveil2','月衣の守り',{eva:.003,mpP:.004},'#b8c0f0'),B('moonsong','月夜の歌','cri','#d0c0ff',3)]);
job('yukyu',{name:'悠久の魔弓聖',tier:4,from:'gekkou',req:200,tc:'liefe',hpL:16,mpL:30,wpn:'bow',cape:'#e8f4ff',magbow:1,ear:1,auto:{int:4,dex:1},cri:.06,desc:'千の時を生き、月と森のすべての魔法を弓にのせる聖者。'},[
 ['thousandmoon','千の月矢','proj',{spd:1080,r:780,hits:6,mh:2,mag:1,fx:'#c8e0ff',sp:[.38,.46]},'#a8d0ff','月の数だけ放つ6本の矢が、敵を追いかける。'],
 ['eternalgrove','永遠の森','zone',{r:680,h:480,n:18,hits:12,mag:1,sp:[1.2,.33]},'#7ae8a0','はるか昔の森がよみがえり、敵を飲み込む。'],
 ['starpierce','星穿ちの魔弓','proj',{spd:1500,r:840,pierce:1,n:11,mh:9,mag:1,fx:'#ffe0ff',sp:[.5,.44]},'#f0b8ff','星まで届く光の矢。並んだ敵をまとめて貫く。'],
 ['moonroad','月の道','mv',{mv:'warp',dist:450,r:180,h:180,hits:5,n:12,mag:1,sp:[.36,.136]},'#d8e0ff','月の光をたどって、押している方向へ移る。前と後の場所で月光が弾ける。'],
 U('fullmoon','悠久の満月','#c8d8ff','大きな満月がのぼり、すべての敵を光で射抜く。',{mag:1}),
 A('ancient','悠久の叡智',{magP:.005},'#c0a8ff'),A('elderblood','古きエルフの血',{cri:.001,mpP:.004},'#8ae0c0'),B('starprayer','星々への祈り','mag','#e0d8ff',4)]);
/* 戦士の「仲間を守る」技 */
SK.mamorijin={name:'護りの陣',max:10,t:'guard',mp:10,cd:7,r:200,ic:'#8ac8ff',tip:'足元に光の陣を張り、中にいる全員を守る。受けるダメージが減り、ボスの「全体攻撃」も完全に防ぐ。パーティーでなくても守れる。'};JOBS.warrior.skills.push('mamorijin');
for(const j in JOBS)if(JOBS[j].tier===4||JOBS[j].tier===3&&/kirameki|daikaitou/.test(j))for(const k of JOBS[j].skills)if(SK[k].t==='melee')SK[k].bk=Math.round(SK[k].r*.18);
/* 通常攻撃：新しい職業は、元の職業のものを広くして引き継ぐ */
const NEW=['majokko','shoukan','karakuri','kaitou','makyu','kirameki','keiyakusha','kikou','daikaitou','gekkou'];const all=[...NEW,...Object.keys(JOBS).filter(j=>JOBS[j].tier===4)];
for(const j of all){const J=JOBS[j];let a=J.from;while(!JOBS[a].basic)a=JOBS[a].from;const f=JOBS[a].basic,b=J.basic={...f},pr=b.t==='proj',T=J.tier;b.fxid=f.fxid||'b_'+a;
 if(pr){b.r=Math.min(700,Math.round(f.r*1.12));b.mh=T}else{b.r=Math.round(f.r*(T===4?1.35:1.3));b.h=Math.round((f.h||66)*(T===4?1.3:1.2));b.n=(b.n||1)+(T===4?3:1);b.hits=T;if(T===4||T===3)b.fz=+((f.fz||1)*1.3).toFixed(2)}
 if(j==='makyu')Object.assign(b,{mag:1,fx:'#b8e8ff',fxid:'b_makyu'})}
}
