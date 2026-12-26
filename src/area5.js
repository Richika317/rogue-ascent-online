/* ===== v124 天の果て（Lv.400〜500） ===== */
{const at=lv=>.64-(lv-400)/100*.1,A5=[
 ['cloudsea','雲海の浮島',3600,307,[['cloudling','雲の子',400,62,58,'slime',60],['prismbird','虹色鳥',406,84,66,'bug',112],['skypegasus','天馬',412,110,92,'beast',118],['driftisle','さまよう島',418,116,112,'golem',44]]],
 ['starsea','星海の底',3600,311,[['starpuffer','星フグ',425,76,64,'slime',58],['seahorselancer','星海の槍兵',431,62,94,'humanoid',84],['abyssangler','深星の灯魚',437,100,82,'beast',88],['shelltroll','巻き貝の巨人',443,108,112,'golem',52]]],
 ['sunshrine','黄金の太陽殿',3600,313,[['sunshaman','太陽の祈祷師',450,72,92,'humanoid',70],['sunsphinx','太陽の守り獅子',456,96,102,'beast',80],['goldleo','翼ある黄金獅子',462,118,96,'beast',116],['skyorgan','天上の奏で手',468,96,106,'golem',46]]],
 ['eclipsekeep','蝕の古城',3600,317,[['grimoire','禁じられた書',475,74,84,'slime',72],['violetdeer','紫角の聖獣',481,104,112,'beast',112],['scarletmaiden','深紅の巫女',487,78,102,'humanoid',84],['blackflame','黒炎の騎士',494,98,116,'humanoid',88]]]];
for(const [,,,,ms] of A5)for(const [id,n,lv,w,h,sh,spd] of ms)MOBS[id]=mk(n,lv,{w,h,col:'#a8a8d8',sh,spd,atm:at(lv)});
const B=(id,n,lv,w,h,sh,spd,o)=>MOBS[id]=mk(n,lv,{hpm:29,exm:20,gm:24,atm:1.28*at(lv),w,h,col:'#6a5ab8',sh,spd,boss:1,resp:150,...o});
B('orcanos','星海の主オルカノス',446,270,220,'golem',60);B('regurd','太陽の獅子王レグルド',471,230,236,'beast',86);B('eclisia','蝕の女帝エクリシア',498,210,230,'humanoid',74);
const R={resp:1e9,room:1,hpm:33};B('yustia','天の裁定者ユースティア',440,220,240,'humanoid',74,{...R,wipe:'天の裁き'});B('lucied','堕天の王ルシエド',490,300,210,'humanoid',86,{...R,wipe:'堕天の咆哮'});
const nm={eljion:'天門の都エルジオン'},min={},L=['eljion',...A5.map(a=>a[0])],W0={eljion:2000};A5.forEach(a=>{nm[a[0]]=a[1];min[a[0]]=a[4][0][2];W0[a[0]]=a[2]});
A5.forEach(([id,n,w,seed,ms],i)=>{const pv=L[i],nx=L[i+2];MAPS[id]=field(n,w,seed,{hill:'#8a90c8'},ms.map(m=>m[0]),[{x:70,to:pv,tx:W0[pv]-160,label:'← '+nm[pv]+'へ'},nx?{x:w-70,to:nx,tx:160,label:`${nm[nx]}（Lv.${min[nx]}〜） →`}:{x:w-70,to:'eljion',tx:1000,label:'天門の都エルジオンへ →'}])});
for(const [m,b] of [['starsea','orcanos'],['sunshrine','regurd'],['eclipsekeep','eclisia']])MAPS[m].spawns.push([b,-3,1]);
MAPS.eljion=townMap('天門の都エルジオン',{hill:'#e8d8a8'},[['shop',420],['petshop',640],['seriel',860],['alma',1070],['gatey',1270],['gatel',1450],['salon',250],['ware',1640]],[{x:70,to:'town',tx:1700,label:'← ルミナの町へ'},{x:1930,to:'cloudsea',tx:160,label:'雲海の浮島 →'},{x:1790,to:'sunshrine',tx:160,label:'↑ 太陽殿'}],[{x:260,w:240,h:220,c:'#e0b84a'},{x:760,w:280,h:260,c:'#7a9ae0'},{x:1300,w:240,h:230,c:'#d87aa0'}]);
MAPS.genesis.portals.push({x:3270,to:'eljion',tx:1000,label:'天門の都エルジオン（Lv.400〜） →'});MAPS.aurora.portals.push({x:1130,to:'eljion',tx:1000,label:'↑ 天門の都エルジオン（Lv.400〜）'});
const room=(id,name,b,x)=>MAPS[id]={name,w:1700,h:900,ground:820,sky:['#446','#113'],hill:'#4a4a8a',grass:'#8a9ad8',dirt:'#2a2a4a',bossRoom:1,plats:[],ropes:[],portals:[{x:70,to:'eljion',tx:x,label:'出口'}],spawns:[[b,-4,1]]};
room('judgehall','天の裁きの間','yustia',1270);room('fallenthrone','堕天の玉座','lucied',1450);
Object.assign(NPCL,{
 seriel:{name:'セリエル',role:'天門の案内人',hair:'#fff0c8',hs:2,fc:0,col:'#fffaf0',cape:'#e8c860',wpn:'staff',wl:12,hi:'天門の都へようこそ。終わりの星を越えてきた人は、あなたが初めてです。'},
 alma:{name:'アルマ',role:'星の書記',hair:'#8a7ac8',hs:7,fc:3,col:'#4a4a8a',cape:'#c8b0ff',wpn:'staff',wl:10,hi:'この都の本には、まだ起きていないことまで書いてあるの。……あなたの名前も、ほら。'},
 gatey:{name:'ジェム',role:'裁きの門番',hair:'#d8d8e8',hs:0,fc:2,col:'#e8e0c8',cape:'#c89a3a',wpn:'spear',wl:12,hi:'裁きの間では、光が床も空もなぎ払う。足場をよく見て、台と地面を行き来するんだ。'},
 gatel:{name:'ロア',role:'封印の見張り',hair:'#3a2030',hs:3,fc:4,col:'#5a2a3a',cape:'#2a1018',wpn:'dagger',wl:12,hi:'堕天の王は、立っている場所をひとつずつ奪う。光った台へ、迷わず跳びうつれ。'}});
const wt='光っている場所を探そう。床・台の上・岩のかげと、安全な場所が次々に変わる。「全体攻撃」は、無敵になる技か「護りの陣」で防ごう。';
Object.assign(BR4,{judgehall:{gate:'gatey',boss:'yustia',min:400,exit:['eljion',1270],tip:wt},fallenthrone:{gate:'gatel',boss:'lucied',min:450,exit:['eljion',1450],tip:wt}});
Object.assign(PETS_NEW,{hikarun:{name:'ひかるん',price:1500000,range:480,at:'eljion',body:'#fff4c8',ear:'#ffd86a',eye:'#3a2a18',sh:'blob',tip:'天門から落ちてきた光のかけら。拾う範囲はいちばん広い。'}});
}
