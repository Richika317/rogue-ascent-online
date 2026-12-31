/* ===== v072 暁の大地（Lv.200〜400） ===== */
const PETS_NEW={},BR4={};
{const at=lv=>1-(lv-200)/200*.36,F4=[['moonshore','月虹の海辺',3300,211,[['tideslime','潮騒スライム',200,58,48,'slime',44],['moonrabbit','月ウサギ',207,66,60,'beast',96],['pearlcrab','真珠ガニ',214,76,58,'bug',60],['tidesinger','潮の歌い手',222,60,86,'humanoid',62]]],
 ['clockcity','時忘れの機械都市',3400,223,[['gearbug','歯車ムシ',225,66,50,'bug',72],['clockowl','時計フクロウ',232,66,62,'bug',90],['brassguard','真鍮の衛兵',239,84,96,'golem',46],['timethief','時盗人',247,60,86,'humanoid',92]]],
 ['icepalace','氷冠の宮殿',3400,229,[['icefox','氷晶ギツネ',250,82,62,'beast',104],['yeti','雪男',257,92,98,'golem',50],['frostbat','氷刃コウモリ',264,64,48,'bug',98],['iceknight','氷冠の騎士',272,64,94,'humanoid',68]]],
 ['starabyss','星炎の深淵',3500,241,[['starhound','炎犬',275,86,64,'beast',108],['flamecaster','炎術師',282,60,92,'humanoid',60],['magmadrake','マグマ竜',289,100,80,'beast',72],['stardoll','星炎人形',297,60,86,'humanoid',70]]],
 ['mirrorwood','鏡映しの樹海',3500,251,[['mirrorslime','鏡スライム',300,62,52,'slime',50],['glassdeer','硝子ジカ',307,86,86,'beast',98],['twinshade','双子影',314,72,84,'humanoid',88],['oldbloom','古樹花',322,72,88,'plant',30]]],
 ['thunderfield','雷鳴の空域',3500,263,[['thunderplume','雷羽鳥',325,72,60,'bug',110],['cloudram','雲角ヒツジ',332,90,78,'beast',84],['stormserpent','嵐蛇',339,92,76,'beast',86],['thunderguard','雷鳴の衛士',347,66,96,'humanoid',74]]],
 ['voidgarden','虚無の花園',3600,271,[['voidbloom','虚無花',350,68,84,'plant',34],['hollowhound','虚ろ犬',357,88,66,'beast',114],['gravelamp','墓灯',364,56,80,'plant',44],['lostknight','忘却の騎士',372,66,98,'humanoid',76]]],
 ['genesis','始まりの星域',3600,283,[['starling','星の子',375,60,66,'slime',80],['cosmoserpent','宙蛇',382,96,80,'beast',88],['seraphling','熾天の使い',389,72,98,'humanoid',80],['primogiant','始原の巨人',397,104,120,'golem',52]]]];
for(const [,,,,ms] of F4)for(const [id,n,lv,w,h,sh,spd] of ms)MOBS[id]=mk(n,lv,{w,h,col:'#8a8ac8',sh,spd,atm:at(lv)});
const B=(id,n,lv,w,h,sh,spd,wipe,o)=>MOBS[id]=mk(n,lv,{hpm:29,exm:20,gm:24,atm:1.28*at(lv),w,h,col:'#6a5ab8',sh,spd,boss:1,resp:150,wipe,...o});
B('chronoa','時の魔女クロノア',245,150,206,'humanoid',62,'時の終わり');B('valgas','星炎の王ヴァルガス',295,220,230,'golem',58,'星炎の裁き');B('zephard','天雷竜ゼファード',345,250,190,'beast',92,'万雷の咆哮');B('ende','終焉の星神エンデ',395,170,220,'humanoid',72,'終焉の光');
const R={resp:1e9,room:1,hpm:33};B('melvia','海竜メルヴィア',240,240,190,'beast',80,'大海嘯',R);B('fiore','氷冠の女王フィオレ',300,150,206,'humanoid',62,'絶対零度の宣告',R);B('vaisu','虚無の王ヴァイス',380,180,220,'humanoid',78,'虚無に還れ',R);
const L=['aurora',...F4.map(f=>f[0])],W0={aurora:2000},nm={aurora:'暁の都アウロラ'},min={};F4.forEach(f=>{W0[f[0]]=f[2];nm[f[0]]=f[1];min[f[0]]=f[4][0][2]});
F4.forEach(([id,n,w,seed,ms],i)=>{const pv=L[i],nx=L[i+2];MAPS[id]=field(n,w,seed,{hill:'#6a6aa0'},ms.map(m=>m[0]),[{x:70,to:pv,tx:W0[pv]-160,label:'← '+nm[pv]+'へ'},nx?{x:w-70,to:nx,tx:160,label:`${nm[nx]}（Lv.${min[nx]}〜） →`}:{x:w-70,to:'aurora',tx:1000,label:'暁の都アウロラへ →'}])});
for(const [m,b] of [['clockcity','chronoa'],['starabyss','valgas'],['thunderfield','zephard'],['genesis','ende']])MAPS[m].spawns.push([b,-3,1]);
MAPS.aurora=townMap('暁の都アウロラ',{hill:'#c89ab0'},[['shop',420],['petshop',620],['noa',850],['orvo',1060],['gatev',1250],['gatef',1420],['gatex',1590],['salon',250]],[{x:70,to:'town',tx:1700,label:'← ルミナの町へ'},{x:1930,to:'moonshore',tx:160,label:'月虹の海辺（Lv.200〜） →'},{x:1690,to:'starabyss',tx:160,label:'↑ 星炎の深淵（Lv.275〜）'}],[{x:260,w:240,h:210,c:'#c86a8a'},{x:760,w:280,h:250,c:'#e0a050'},{x:1300,w:240,h:220,c:'#6a7ac8'}]);
for(const [m,x,l] of [['volcano',160,1],['astraltower',3240,0],['skypeak',3240,0],['abyss',3240,0]])MAPS[m].portals.push({x:l?70:3330,to:'aurora',tx:1000,label:l?'← 暁の都アウロラ（Lv.200〜）':'暁の都アウロラ（Lv.200〜） →'});
MAPS.town.portals.push({x:2720,to:'aurora',tx:1000,label:'↑ 暁の都アウロラ（Lv.200〜）'});
const room=(id,name,b,x)=>MAPS[id]={name,w:1700,h:900,ground:820,sky:['#446','#113'],hill:'#4a4a8a',grass:'#8a9ad8',dirt:'#2a2a4a',bossRoom:1,plats:[{x:180,y:660,w:300},{x:1220,y:660,w:300}],ropes:[{x:330,t:660,b:820},{x:1370,t:660,b:820}],portals:[{x:70,to:'aurora',tx:x,label:'出口'}],spawns:[[b,-4,1]]};
room('seahall','蒼海の神殿','melvia',1250);room('queenhall','女王の間','fiore',1420);room('voidthrone','虚無の玉座','vaisu',1590);
Object.assign(NPCL,{
 asutera:{name:'アステラ',role:'魔法少女の師',hair:'#ff8ab8',hs:4,fc:7,col:'#2e2436',cape:'#1e1826',hat:null,glove:'#ffffff',leg:'#fff4f8',shoe:'#e0609a',wpn:'staff',wl:7,bow:1,hi:'あ、あのっ、アステラです！ 剣士になりたかったんですけど……魔法なら、ちょっとだけ教えられます！',low:'ええと、転職のレベルになったら、また来てくださいね。わたしも、がんばって待ってます！',ok:'やったぁ！ いっしょにがんばりましょうね。お姉ちゃんにも、負けないんだから！'},
 summoner:{name:'モルヴェン',role:'召喚士の師',hair:'#5ac8b8',hs:2,fc:4,col:'#2e6a70',cape:'#1e3a4a',wpn:'staff',wl:5,hi:'わ、私、モルヴェンです……。あの、この子たちの声、き、聞こえますか？ ……よかった。それなら、きっと契約できます。',low:'ご、ごめんなさい……。もう少しだけ、強くなってからでも、いいですか？ この子たち、強い人が好きで……。',ok:'け、契約、成立です……！ あの、その……大事に、してあげてくださいね。'},
 neji:{name:'カナメ',role:'からくり弓士の師',hair:'#c8784a',hs:5,fc:6,col:'#6a5a3a',cape:'#3a3428',wpn:'bow',wl:4,hi:'おっ、いい目をしてるな。弓ってのはな、仕掛けひとつで化けるんだ。',low:'まだ工具を持つには早いな。レベルを上げたら、また来な。',ok:'よし、今日から弟子だ！ 爆発しても泣くなよ？'},
 misty:{name:'ミスティ',role:'怪盗の師',hair:'#e8e0ff',hs:1,fc:5,col:'#2a2a5a',cape:'#c83a5a',wpn:'dagger',wl:6,hi:'こんばんは。今夜盗むのは……そうね、あなたの心かしら。なんてね。',low:'予告状を出すには、まだ早いわ。もう少し腕をみがいてらっしゃい。',ok:'合格よ。さあ、いっしょに夜をにぎわせましょう。'},
 liefe:{name:'リーフェ',role:'エルフの魔弓士の師',hair:'#d8f0c0',hs:2,fc:4,col:'#5a9a8a',cape:'#e8f4ff',ear:1,wpn:'bow',wl:7,hi:'森の古い弓は、力では引けません。月と話すように、引くのです。',low:'急がないで。わたしたちにとって、百年なんてほんのひと眠りですから。',ok:'月が、あなたを認めました。その弓を、どうか優しい人のために。'},
 noa:{name:'ノア',role:'暁の巫女',hair:'#ffd8a0',hs:2,fc:0,col:'#fff0e0',cape:'#e88a6a',wpn:'rod',wl:7,hi:'暁の都へようこそ。この先は、世界のはじまりへ続く道です。'},
 orvo:{name:'オルヴォ',role:'星図の学者',hair:'#a8a8b8',hs:0,fc:3,col:'#3a4a7a',cape:'#5a3a2a',wpn:'staff',wl:5,hi:'星の並びが、おかしいのじゃ。何かが目を覚まそうとしておる。'},
 gatev:{name:'マレ',role:'神殿の番人',hair:'#5a9ae0',hs:1,fc:0,col:'#3a7a9a',cape:'#2a4a7a',wpn:'spear',wl:6,hi:'海の神殿に、海竜が眠っていました。……もう、起きてしまいましたが。'},
 gatef:{name:'シオン',role:'女王の侍女',hair:'#e0f0ff',hs:7,fc:3,col:'#8aa8d8',cape:'#4a5a9a',wpn:'staff',wl:6,hi:'女王さまは、ずっとお一人で凍えていらっしゃいます。どうか、目を覚まさせてください。'},
 gatex:{name:'ウィド',role:'玉座の見張り',hair:'#3a3448',hs:3,fc:2,col:'#4a3a6a',cape:'#1a1028',wpn:'sword',wl:7,hi:'虚無の王は、ひと声で部屋のすべてを消す。守れる仲間を連れていけ。'}});
MAPS.mage_town.npcs.push(['asutera',420],['summoner',1130]);MAPS.archer_town.npcs.push(['neji',560],['liefe',980]);MAPS.thief_town.npcs.push(['misty',820]);
const wt='「全体攻撃」は避けられない。無敵になる技か、戦士の「護りの陣」で防ごう。';
Object.assign(BR4,{seahall:{gate:'gatev',boss:'melvia',min:200,exit:['aurora',1250],tip:wt},queenhall:{gate:'gatef',boss:'fiore',min:250,exit:['aurora',1420],tip:wt},voidthrone:{gate:'gatex',boss:'vaisu',min:330,exit:['aurora',1590],tip:wt}});
Object.assign(PETS_NEW,{akebono:{name:'あけぼの竜',price:900000,range:420,at:'aurora',body:'#ffb08a',ear:'#fff0c0',eye:'#2a2028',sh:'dragon',tip:'夜明けの空の色をした子竜。拾う範囲はとても広い。'},hoshimaru:{name:'ほしまる',price:700000,range:400,at:'aurora',body:'#ffe98a',ear:'#fff8d8',eye:'#2a2028',sh:'blob',tip:'空から落ちてきた、まんまるの星の子。拾う範囲はとても広い。'}});
}
