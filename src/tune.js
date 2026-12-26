/* ===== v061 移動スキル（t:'mv'）と、連続ヒット・短いクールタイムへの調整 ===== */
Object.assign(SK,{
 tsukikusari:{name:'月の鎖',max:1,free:1,t:'mv',mv:'chain',mp:2,cd:0.8,ic:'#ffe08a',tip:'光の鎖を真上へ伸ばし、上の足場へ一気に登る。空中やロープの途中でも使える。'},
 moushin:{name:'猛進',max:10,t:'mv',mv:'rush',dist:270,h:80,m:.5,hits:4,n:8,mp:4,cd:0.9,kb:160,ic:'#ff9a5a',tip:'押している方向へ突っ走り、ぶつかった敵を連続で斬る。空中でも使える。'},
 kazetobi:{name:'風跳び',max:10,t:'mv',mv:'back',dist:230,m:.6,hits:3,mh:2,spd:900,r:520,mp:4,cd:1,fx:'#bff0c8',ic:'#8adcb0',tip:'後ろへひらりと跳びながら、前へ矢を3本放つ。'},
 shunei:{name:'瞬影撃',max:10,t:'mv',mv:'flash',dist:220,ch:2,norf:1,h:74,m:.42,hits:3,n:4,mp:3,cd:0.5,ic:'#b08aff',tip:'押している方向（上・下・ななめも）へ瞬時に斬り抜ける。空中では2回まで。'},
 tsubame:{name:'燕走り',max:15,t:'mv',mv:'flash',dist:290,ch:2,h:84,m:.62,hits:4,n:7,mp:4,cd:0.55,ic:'#a8dcff',tip:'燕のように、押している方向へ斬り抜ける。空中では2回まで。敵に当てると回数が戻る。'},
 tatetobi:{name:'盾の跳躍',max:15,t:'mv',mv:'leap',dist:250,r:150,h:110,m:.62,hits:5,n:8,mp:6,cd:1.6,kb:240,ic:'#ffd86a',tip:'盾をかまえて前へ跳び、落ちた場所のまわりをまとめて叩く。'},
 tenba:{name:'天馬駆け',max:15,t:'mv',mv:'flash',dist:270,ch:3,h:84,m:.5,hits:4,n:6,mp:4,cd:0.5,ic:'#ffb0c8',tip:'天馬のように、押している方向へ宙を駆けて突く。空中では3回まで。敵に当てると回数が戻る。'},
 honoato:{name:'炎の足跡',max:15,t:'mv',mv:'warp',dist:330,r:110,h:120,m:.8,hits:4,n:8,mag:1,mp:7,cd:0.9,ic:'#ff8a4a',tip:'押している方向へ瞬間移動し、元の場所と着いた場所の両方で炎が弾ける。'},
 hoshihiki:{name:'星の引き寄せ',max:15,t:'mv',mv:'pull',r:460,h:150,m:.6,hits:4,n:10,mag:1,mp:8,cd:1.6,ic:'#9a8aff',tip:'前方の敵を、目の前まで引き寄せて集める。ボスは引き寄せられない。'},
 hikaritsubasa:{name:'光の翼',max:10,t:'mv',mv:'fly',dur:1.6,mp:8,cd:2,ic:'#ffe9a8',tip:'しばらくの間、光の翼で空を飛ぶ。↑で上、↓で下へ。レベルで長く飛べる。'},
 yawatari:{name:'矢渡り',max:15,t:'mv',mv:'blink',r:560,h:200,m:.8,hits:4,n:1,crit:.15,mp:5,cd:0.9,ic:'#f0c878',tip:'矢を撃ち込んだ敵のもとへ一瞬で飛び、すり抜けざまに攻撃する。'},
 kazenori:{name:'風乗り',max:10,t:'mv',mv:'fly',dur:1.6,mp:8,cd:2,ic:'#9fe8c8',tip:'しばらくの間、精霊の風に乗って飛ぶ。↑で上、↓で下へ。レベルで長く飛べる。'},
 kagewatari:{name:'影渡り',max:15,t:'mv',mv:'blink',r:460,h:220,m:.85,hits:5,n:1,crit:.25,mp:5,cd:0.8,ic:'#8a7ad8',tip:'押している方向のいちばん近い敵の背後へ回り込み、急所を連続で突く。続けて使うと、敵から敵へ渡れる。'},
 roller:{name:'ローラーダッシュ',max:15,t:'mv',mv:'rush',dist:380,h:80,m:.5,hits:5,n:10,mp:4,cd:0.9,kb:120,ic:'#ffb04a',tip:'ローラーで滑り抜け、通り道の敵を次々にはね飛ばす。空中でも使える。'},
 hiten:{name:'飛天八歩',max:20,t:'mv',mv:'flash',dist:340,ch:8,h:100,m:.8,hits:5,n:8,mp:5,cd:0.4,ic:'#d8ecff',tip:'空を八歩で駆け、押している方向へ斬り抜ける。空中では8回まで。敵に当てると回数が戻る。'},
 amagake:{name:'天翔け',max:20,t:'mv',mv:'flash',dist:320,ch:6,h:100,m:.7,hits:5,n:8,mp:5,cd:0.4,ic:'#fff0c8',tip:'白い翼で押している方向へ翔け、敵を貫く。空中では6回まで。敵に当てると回数が戻る。'},
 mugenkage:{name:'無間影走',max:20,t:'mv',mv:'multi',r:620,h:320,m:1.1,hits:4,n:10,crit:.2,mp:12,cd:3,ic:'#6a5ab8',tip:'影になって、まわりの敵から敵へ次々に飛び移りながら斬る。その間は攻撃を受けない。'},
 shuccho:{name:'日帰り出張',max:20,t:'mv',mv:'far',r:760,h:260,m:1.1,hits:6,n:6,mp:8,cd:1.4,ic:'#ffd24a',tip:'前方のいちばん遠い敵のところまで一瞬で出張し、まわりごとまとめて攻撃する。'},
 seiikiotoshi:{name:'聖域落とし',max:20,t:'mv',mv:'leap',dist:300,r:230,h:150,m:.9,hits:7,n:10,mp:9,cd:1.5,kb:260,ic:'#ffe9a8',tip:'高く跳び上がり、聖なる光とともに落ちて広い範囲を叩く。'},
 jigenwatari:{name:'次元渡り',max:20,t:'mv',mv:'warp',dist:430,r:160,h:160,m:1.1,hits:5,n:10,mag:1,mp:9,cd:0.8,ic:'#b8a0ff',tip:'次元を裂いて押している方向へ渡り、元の場所と着いた場所の両方を爆発させる。'}
});
for(const [j,k] of Object.entries({beginner:'tsukikusari',warrior:'moushin',archer:'kazetobi',thief:'shunei',kensei:'tsubame',paladin:'tatetobi',valkyrie:'tenba',sage:'honoato',hoshiyomi:'hoshihiki',bishop:'hikaritsubasa',sniper:'yawatari',spiritarcher:'kazenori',assassin:'kagewatari',entertainer:'roller',kengo:'hiten',tensohime:'amagake',kageboshi:'mugenkage',manager:'shuccho',bastion:'seiikiotoshi',daikenja:'jigenwatari'}))JOBS[j].skills.push(k);
/* 合計ダメージは約1.15倍、それを細かいヒットに分ける。[1回に放つ数, 1つが当たる回数] */
const HITS={bash:[2],triple:[5],impact:[4],powerslash:[4],flare:[1,3],lightning:[4],doubleshot:[2,2],arrowrain:[5],piercing:[1,3],fast:[4],venom:[4],throwknife:[1,3],pbrush:[5],gbash:[5],vrose:[8],skylance:[5],issen:[6],oukaranbu:[9],frost:[5],meteor:[6],gravity:[6],starrain:[6],sacred:[6],judgment:[6],snipe:[1,6],ricochet:[2,3],galearrow:[3,2],spiritrain:[6],assassinate:[7],shadowclone:[8],gamble:[5],bigsmile:[5],
 aegisrush:[8],judgehammer:[8],sanctuary:[10],celestialspin:[12],meteorlance:[9],valkyriedive:[8],mugen:[10],hyakka:[15],tenchi:[10],absolutezero:[9],starfall:[10],arcanebolt:[3,3],galaxy:[12],supernova:[12],starlance:[1,6],heavengate:[12],divinestorm:[12],onehundred:[1,8],eagledive:[4,2],barrage:[14],worldtree:[1,7],stormspirits:[12],flowerarrow:[5,2],kageuchi:[9],phantomstep:[8],nightstorm:[14],overtime:[16],bigevent:[10],jackpot:[7]};
for(const k in HITS){const s=SK[k],[a,b=1]=HITS[k],o=s.hits||1;s.m=+(s.m*o*1.15/(a*b)).toFixed(3);s.hits=a;if(b>1)s.mh=b}
for(const k in SK){const s=SK[k];if(!/^(melee|proj|zone|dash|heal)$/.test(s.t))continue;if(s.t!=='dash')s.cd=+Math.max(.28,s.cd*(s.t==='heal'?.7:s.cd>1?.52:.6)).toFixed(2);s.mp=Math.max(2,Math.round(s.mp*.6))}
SK.teleport.mp=3;
for(const j in JOBS){const b=JOBS[j].basic;if(!b)continue;const n=JOBS[j].tier>=3?3:2;b.m=+(b.m*1.15/n).toFixed(3);if(b.t==='proj')b.mh=n;else b.hits=n;b.cd=+(b.cd*.75).toFixed(2)}
Object.assign(SK.triple,{tip:'すばやく5回斬る。'});SK.vrose.tip='薔薇のように舞う8連撃。';SK.oukaranbu.tip='花びらが舞うような9連撃。';SK.starrain.tip='流れ星を次々に降らせる。';SK.shadowclone.tip='影ごと縫いとめるように8回斬る。';SK.celestialspin.tip='槍を輪のように回す12連撃。';SK.hyakka.tip='百の花が咲くような15連撃。';SK.supernova.tip='星が弾けて、爆発が続く。';SK.divinestorm.tip='光の嵐が何度も吹き荒れる。';SK.phantomstep.tip='幻のように駆け抜けて8回斬る。';SK.overtime.tip='終わらない16連続パンチ。';SK.gamble.tip='5回それぞれの威力が運しだい。大当たりは6倍。';
/* v065 投げる技の射程と説明 */
SK.teleport.cd=.25;SK.throwknife.r=540;SK.throwknife.tip='影の短剣を投げる。前の敵を追いかけ、下の段の敵まで届く。';
