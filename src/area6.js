/* ===== v125 始まりの大地（Lv.500〜600） ===== */
{const at=lv=>.54-(lv-500)/100*.08,A6=[
 ['deepgreen','常緑の樹海',3600,401,[['honeyguard','蜜の番兵',500,76,72,'bug',116],['lampmoth','灯りガ',506,88,72,'bug',104],['mossdeer','苔角の鹿',512,100,108,'beast',118],['walkoak','歩く老樹',518,104,112,'golem',48]]],
 ['crystalhollow','水晶の大空洞',3600,409,[['gemmole','水晶モグラ',525,92,72,'beast',96],['gemtoad','紫晶ガエル',531,90,78,'slime',70],['orewyrm','岩喰いワーム',537,100,96,'golem',56],['gemspider','水晶グモ',543,98,70,'beast',108]]],
 ['sunkencity','沈んだ都',3600,419,[['skymanta','海空のマンタ',550,108,72,'bug',110],['jawclam','大口の貝',556,98,80,'golem',40],['sahagin','都守りの魚人',562,86,98,'humanoid',90],['inkkraken','墨の大ダコ',568,92,96,'slime',62]]],
 ['dragongrave','竜の墓所',3600,421,[['bonewyvern','骨翼の飛竜',575,120,92,'beast',120],['drakeguard','竜人の墓守',581,88,86,'beast',94],['graveserpent','冥府の大蛇',587,100,100,'beast',86],['dragonlich','竜骨の術師',594,84,108,'humanoid',74]]]];
for(const [,,,,ms] of A6)for(const [id,n,lv,w,h,sh,spd] of ms)MOBS[id]=mk(n,lv,{w,h,col:'#a8c8a0',sh,spd,atm:at(lv)});
const B=(id,n,lv,w,h,sh,spd,o)=>MOBS[id]=mk(n,lv,{hpm:29,exm:20,gm:24,atm:1.28*at(lv),w,h,col:'#5a8a5a',sh,spd,boss:1,resp:150,...o});
B('gaiard','樹海の古王ガイアード',521,230,230,'golem',56);B('orzea','深海の覇王オルゼア',571,210,240,'humanoid',72);B('nigredo','冥竜ニグレド',598,290,220,'beast',84);
const R={resp:1e9,room:1,hpm:33};B('silfiria','翠の女王シルフィリア',540,240,240,'humanoid',70,{...R,wipe:'千年のいばら'});B('ignid','始炎竜イグニード',590,320,220,'beast',80,{...R,wipe:'始まりの炎'});
const nm={rootia:'根の都ルーティア'},min={},L=['rootia',...A6.map(a=>a[0])],W0={rootia:2000};A6.forEach(a=>{nm[a[0]]=a[1];min[a[0]]=a[4][0][2];W0[a[0]]=a[2]});
A6.forEach(([id,n,w,seed,ms],i)=>{const pv=L[i],nx=L[i+2];MAPS[id]=field(n,w,seed,{hill:'#6a9a70'},ms.map(m=>m[0]),[{x:70,to:pv,tx:W0[pv]-160,label:'← '+nm[pv]+'へ'},nx?{x:w-70,to:nx,tx:160,label:`${nm[nx]}（Lv.${min[nx]}〜） →`}:{x:w-70,to:'rootia',tx:1000,label:'根の都ルーティアへ →'}])});
for(const [m,b] of [['deepgreen','gaiard'],['sunkencity','orzea'],['dragongrave','nigredo']])MAPS[m].spawns.push([b,-3,1]);
MAPS.rootia=townMap('根の都ルーティア',{hill:'#b8d8a0'},[['shop',420],['petshop',640],['mossa',860],['kinoe',1070],['gates',1270],['gatei',1450],['salon',250],['ware',1640]],[{x:70,to:'eljion',tx:1000,label:'← 天門の都へ'},{x:1930,to:'deepgreen',tx:160,label:'常緑の樹海 →'},{x:1790,to:'sunkencity',tx:160,label:'↑ 沈んだ都'}],[{x:260,w:240,h:220,c:'#7ab84a'},{x:760,w:280,h:260,c:'#c8904a'},{x:1300,w:240,h:230,c:'#4aa88a'}]);
MAPS.eclipsekeep.portals.push({x:3270,to:'rootia',tx:1000,label:'根の都ルーティア（Lv.500〜） →'});
const room=(id,name,b,x)=>MAPS[id]={name,w:1700,h:900,ground:820,sky:['#364','#121'],hill:'#4a6a4a',grass:'#8ac87a',dirt:'#3a3a2a',bossRoom:1,plats:[],ropes:[],portals:[{x:70,to:'rootia',tx:x,label:'出口'}],spawns:[[b,-4,1]]};
room('emeraldhall','翠玉の花庭','silfiria',1270);room('embernest','始炎の巣','ignid',1450);
Object.assign(NPCL,{
 mossa:{name:'モッサ',role:'根の都の案内人',hair:'#8ac86a',hs:5,fc:1,col:'#6a4a34',cape:'#5aa84a',wpn:'staff',wl:12,hi:'よくきたなぁ。ここは世界でいちばん古い根っこの上だ。足もと、あったかいだろう？'},
 kinoe:{name:'キノエ',role:'地層の学者',hair:'#c87a4a',hs:4,fc:3,col:'#e8dcc0',cape:'#a86a3a',wpn:'staff',wl:10,hi:'地面を1メートル掘ると、千年前に会えるんです。……昨日、うっかり三万年前に落ちました。'},
 gates:{name:'リンネ',role:'花庭の庭師',hair:'#ffd0e0',hs:2,fc:0,col:'#4a8a5a',cape:'#ffb0c8',wpn:'dagger',wl:10,hi:'女王さまは、つぼみを一列に植えるのがお好き。すき間に立って、咲き終わるのを待つのよ。風が吹いたら、いばらと反対へ走って。'},
 gatei:{name:'ガロン',role:'竜の見張り',hair:'#7a3a2a',hs:3,fc:4,col:'#5a4038',cape:'#d8682a',wpn:'spear',wl:12,hi:'あの竜の巣は、溶岩がせり上がる。低い台は沈むぞ。線が見えたら、とにかく上だ。空を飛んだら、炎のすき間を探せ。'}});
const wt=BR4.judgehall.tip;
Object.assign(BR4,{emeraldhall:{gate:'gates',boss:'silfiria',min:500,exit:['rootia',1270],tip:wt},embernest:{gate:'gatei',boss:'ignid',min:550,exit:['rootia',1450],tip:wt}});
Object.assign(PETS_NEW,{mogurin:{name:'もぐりん',price:2500000,range:520,at:'rootia',body:'#8a6a5a',ear:'#c8a0ff',eye:'#2a1a18',sh:'blob',tip:'水晶の大空洞で育ったモグラの子。遠くに落ちた物のにおいもわかる。'}});
}
