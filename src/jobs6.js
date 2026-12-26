/* ===== v125 6次職15種（Lv.500）。新しい技は2個だけ。残りは「前の技を強くするコア」（SK.up＝強くなる技） ===== */
{const BASE=k=>{const{name,max,ic,tip,mp,cd,gr,m,p,sp,like,_ft,...r}=SK[k];return r};
const L6=(id,like,name,ic,tip,x={})=>[id,name,SK[like].t,{...BASE(like),...x,like},ic,tip],LIN=j=>{const o=[];for(;j&&JOBS[j]&&JOBS[j].tier;j=JOBS[j].from)o.push(j);return o},chain=k=>{const o=[];for(;k&&SK[k];k=SK[k].like)o.push(k);return o};
/* コア5つ：前の次数の主な技3つ（その元になった技もいっしょに）・奥義・それ以外の攻撃技 */
const cores=(from,t)=>{const lin=LIN(from),all=lin.flatMap(j=>JOBS[j].skills),hit=k=>/^(melee|proj|zone|dash|summon)$/.test(SK[k].t)&&!SK[k].ult,main=[];for(const k of all)if(hit(k)&&main.length<3&&!main.some(q=>chain(q).includes(k)))main.push(k);
 const used=new Set(main.flatMap(chain)),mk=(q,name,L,ic,tip)=>['up'+t+q+'_'+from,name,'pas',{p:{},up:L,max:30,ui:L[0]},ic,tip+'1レベルごとに威力 +1%。Lv.15で範囲技の当たる数 +2、Lv.30で再使用 -10%。'];
 const ul=all.filter(k=>SK[k].ult),rest=all.filter(k=>hit(k)&&!used.has(k));
 return[...main.map((k,i)=>{const L=chain(k);return mk('abc'[i],'強化：'+SK[k].name,L,SK[k].ic,`「${L.map(q=>SK[q].name).join('」「')}」が進化する。`)}),mk('u',`強化：奥義すべて`,ul,SK[ul[0]].ic,'これまでに覚えた奥義が、すべて進化する。'),mk('r',`強化：ほかの技すべて`,rest,SK[rest[0]].ic,'これまでの、ほかの攻撃技すべてが進化する。')]};
const JN=(t,req,id,from,name,cape,desc,sk)=>{const f=JOBS[from];job(id,{name,tier:t,from,req,tc:f.tc,hpL:Math.round(f.hpL*1.2),mpL:Math.round(f.mpL*1.15),wpn:f.wpn,cape,auto:{...f.auto},...(f.cri?{cri:+(f.cri+.01).toFixed(2)}:{}),...(f.eva?{eva:+(f.eva+.01).toFixed(2)}:{}),...(f.magbow?{magbow:1}:{}),...(f.ear?{ear:1}:{}),desc},[...sk,...cores(from,t)]);
 for(const k of JOBS[id].skills){const s=SK[k];for(const q in s)if(s[q]===undefined)delete s[q];if(s.t!=='pas'&&s.t!=='pbuff')s.gr=.025}};
globalThis.JOBN=JN;globalThis.LIKEN=L6;globalThis.ULTN=U;
const J=(...a)=>JN(6,500,...a);
J('yumehime','kiseki','星夢のセイントプリンセス','#ffe0fa','もう泣かない。泣いている子のところへ、いちばんに飛んでいく。',[
 L6('firststar','miraclesword','願いの一等星','#ffe08a','みんなの願いを集めた一等星を、敵1体に落とす。',{hits:16}),L6('starcarnival','wonderland','スターライトカーニバル','#ffb8f0','星の大観覧車が回り、光の風船が次々にはじける。',{hits:15}),U('dreamfinale','ドリームフィナーレ','#ffd0f0','みんなの夢がひとつの大きな星になり、空から降りてくる。',{mag:1})]);
J('reiou','shinju','霊獣界の盟主','#f0e8ff','獣たちは、もう呼ばれるのを待っていない。先に走り出している。',[
 L6('beastking','thunderroar','獣王の牙','#c8b8ff','獣の王がまっすぐ駆け抜け、1体の敵に食らいつく。'),L6('ninefox','hundredbeasts','九尾の狐火','#a8c8ff','九つの狐火が輪になって踊り、敵を追いつめて燃え上がる。',{hits:15}),U('beastwar','霊獣大戦','#d8c8ff','霊獣界の門が開き、巨大な獣の影が大地を踏みならす。',{mag:1})]);
J('kikaishin','soushin','機界の創造主','#d8e8f0','最初の歯車を回したのは、この手だった。',[
 L6('dronearmy','orbital','機兵軍団','#a8c8e0','小さな機兵の部隊が降下し、あたり一面を撃ちまくる。',{hits:14}),L6('gigadrill','plasma','ギガドリルランス','#8ae8ff','回転する巨大ドリルを撃ち出し、1体の敵をえぐる。',{hits:1}),U('kikaikyojin','機界巨神','#b8d8f0','空の裂け目から鋼の巨神の腕がのび、大地をなぐりつける。')]);
J('mugenou','genyou','夢幻の大怪盗','#e0d0ff','盗めなかったものは、ひとつだけ。それが何かは、だれにも言わない。',[
 L6('lastcard','fullhouse','最後の切り札','#ffd86a','金の切り札を6枚、1体の敵に投げつける。',{hits:6}),L6('mirrorshow','royaljoker','鏡の国の大脱走','#d8c0ff','割れた鏡のすべてから分身が飛び出し、敵を16回斬る。',{hits:16}),U('stealmoon','月を盗んだ夜','#ffe8a0','空から月をまるごと盗み、敵の頭の上に落とす。')]);
J('seijou','tenjou','聖城の大守護者','#fff4d0','守ると決めた日から、一歩も下がっていない。',[
 L6('kingsmash','godhammer','聖王の一撃','#ffe08a','光の大槌を、敵1体の真上から打ちおろす。',{hits:10}),L6('thousandshield','heavencastle','千盾陣','#ffe49a','光の盾が千枚重なって壁になり、敵を押しつぶす。',{hits:13}),U('aegis','神盾イージス','#fff0b0','空をおおうほどの神の盾が降り、その重さで大地がしずむ。')]);
J('seisen','gyousei','星戦の女王','#ffe8ec','彼女が槍をかかげると、夜空の星がいっせいに向きを変える。',[
 L6('starpiercer','lightspear','星穿つ神槍','#ffe0c0','星の輪をくぐって加速する槍が、1体の敵をつらぬく。'),L6('cometlance','stardance','彗星乱舞','#ffc0a8','彗星の尾を引く槍で、16回つらぬく。',{hits:16}),U('valhalla','ヴァルハラの門','#ffd8a0','英雄の眠る門が開き、数えきれない光の槍が放たれる。')]);
J('mukyoku','kamui','無極の剣聖','#f4f8ff','斬るべきものは、もう剣を抜く前に斬れている。',[
 L6('noblade','tensworld','無刃領域','#d8e8ff','足をふみ入れた敵すべてが、見えない剣に斬られる領域。',{hits:15}),L6('zeroblade','kamuiran','零の太刀','#e0f0ff','音が消え、景色がずれる。気づいた時には、1体の敵が22回斬られている。',{hits:22}),U('mukyokuissen','無極・一閃','#ffffff','世界から色が消える、ただ一度の横なぎ。')]);
J('kongen','kotowari','根源の魔導神','#d8b8ff','魔法に名前がつく前のことを、覚えている。',[
 L6('firstspell','blacksun','はじまりの一節','#d8b0ff','世界で最初に唱えられた呪文を、1体の敵にぶつける。'),L6('sevencircle','elementsix','七重魔法陣','#c8a8ff','七つの魔法陣が縦に重なり、七色の光がまっすぐ落ちる。',{hits:14}),U('origindoor','根源の扉','#e8c8ff','すべての魔法が生まれた扉を開け、あふれた力をそのまま放つ。',{mag:1})]);
J('ginga','seikai','銀河の星詠み','#3a4ac0','明日の空を、今日のうちに並べておく人。',[
 L6('pulsar','zodiacbow','脈打つ星の矢','#a8d8ff','光を放ちながら回る星の矢を5本、1体の敵に放つ。',{hits:5}),L6('planetdrop','supernebula','惑星落とし','#ffa87a','輪をもつ惑星をひとつ引きずり下ろし、大地にぶつける。',{hits:13}),U('galaxycrash','銀河衝突','#b8c0ff','ふたつの銀河がぶつかり合い、星の渦がすべてをのみこむ。',{mag:1})]);
J('tenjin','shinkou','天界の聖主','#fffdf4','その祈りは、もう願いごとではなく、約束になった。',[
 L6('angelsword','angelring','大天使の剣','#fff4b0','雲の間から大天使の剣が降り、1体の敵をつらぬく。',{hits:14}),L6('sevenwing','godray','七翼の光','#fff8c8','背に七枚の光の翼が開き、羽の一枚一枚が光線になる。',{hits:15}),U('heavenstair','天国の階段','#fff8d8','雲の上から白い階段が降り、天使の行進が敵を清める。',{mag:1})]);
J('gouten','tenkyuushin','轟天の射聖','#ffe8b8','弓を引く音が、雷より先に届く。',[
 L6('godeye','lightvolley','神眼一点','#ffe89a','同じ一点に、7本の矢を重ねて射る。',{hits:7}),L6('dragonarrow','skyfallbow','天竜の矢','#ffb06a','放った矢が光の竜に変わり、並んだ敵をまとめて食い破る。'),U('thousandmeteor','千の流星','#ffd08a','空に放った一矢が千に分かれ、流星になって帰ってくる。')]);
J('seireikai','sekaiju','精霊界の王','#b8ffc8','森が王を選んだ。王は、森を選んだ。',[
 L6('kingthorn','yggarrow','精霊王の槍枝','#8af0a0','世界樹の枝を削った槍を8本、1体の敵に放つ。',{hits:8}),L6('flowerdragon','worldroot','花竜の森','#a8f0a0','地面から花の竜がのび上がり、とぐろを巻いて敵をしめつける。',{hits:13}),U('flowerstorm','千年桜','#ffc0dc','千年に一度の桜が咲き、散る花びらがすべてを斬る。')]);
J('shinigami','meiya','常闇の死神','#1a0830','名前を呼ばれた者から、静かにいなくなる。',[
 L6('ghostparade','abyssbind','百鬼夜行','#a88aff','常闇から亡霊の行列があふれ出し、敵をのみこんで進む。',{hits:13}),L6('reaper','shadowclaw','死神の大鎌','#b07aff','身の丈の三倍もある鎌で、1体の敵を命の糸ごと15回刈り取る。',{hits:15}),U('soulhunt','魂狩りの夜','#9a6ae0','巨大な死神の影が月を背に立ち上がり、鎌をひと振りする。')]);
J('uchukaichou','kaichou','銀河グループ会長','#ffe060','ついに月にも支店を出した。次は太陽に出すらしい。',[
 L6('bargain','nightparade','会長の大バーゲン','#ff9a6a','値札と買い物カートが、売り場いっぱいになだれこむ。',{hits:15}),L6('kaichoucannon','bonusfist','会長キャノン','#ffd84a','札束を詰めた金の大砲を、1体の敵に至近距離でぶっ放す。',{hits:17}),U('spacefes','宇宙一の大感謝祭','#ffe87a','UFOの大船団がやって来て、景品と花火をまき散らす。')]);
J('gekkan','getten','月冠のハイエルフ','#e8f4ff','月が欠けるのは、この人が少し借りているから。',[
 L6('fullmoonarrow','lunarrain','満月の矢','#e8f0ff','満ちた月をつがえた矢を8本、1体の敵に放つ。',{hits:8}),L6('thousandcrescent','moonforest','千の三日月','#d0e8ff','三日月の刃が輪になって広がり、森ごと敵を切りひらく。',{hits:15}),U('moondrop','月のしずく','#e0f0ff','満月から大きなしずくがひとつ落ち、白い波になって広がる。',{mag:1})]);
/* 5次からの攻撃技は「ボス用（bs＝1体に大ダメージ）」と「狩り用（範囲）」に分ける。威力は grow124.js の後ろで決める */
for(const k of 'miraclesword thunderroar plasma fullhouse godhammer lightspear kamuiran blacksun zodiacbow angelring lightvolley yggarrow shadowclaw bonusfist lunarrain firststar beastking gigadrill lastcard kingsmash starpiercer zeroblade firstspell pulsar angelsword godeye kingthorn reaper kaichoucannon fullmoonarrow'.split(' '))SK[k].bs=1;
/* 6次の範囲技は、近くを斬る形の技も前方いっぱいに広げる */
for(const k of['mirrorshow','cometlance'])Object.assign(SK[k],{t:'zone',bk:0});Object.assign(SK.dragonarrow,{wide:1});
}
