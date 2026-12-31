# ===== v129 7〜9次職・3つの地域・能力の見直し =====
i6=F('icons6.js').rstrip();R(F('icons6.js'),F('icons6.js')+F('icons7.js'))
R(F('fx6.js'),F('fx6.js')+F('motif7.js')+'globalThis.MO=MO;globalThis.mo=mo;\n'+F('fx7.js'))
R(F('jobs6.js'),F('jobs6.js')+F('jobs7.js'))
R("mx=[0,20,30,50,80,40,50],mm=[0,10,15,20,40,20,20];","mx=[0,20,30,50,80,40,50,50,50,50],mm=[0,10,15,20,40,20,20,20,20,20];")
R("[0,2,10,18,26,34,42][JOBS[j].tier]","[0,2,10,18,26,34,42,50,58,66][JOBS[j].tier]")
R("PFN={5:PF5,6:1.45};","PFN={5:PF5,6:1.45,7:1.45,8:1.45,9:1.45};")
R("const MAX_LV=600;       // いま遊べる上限（6次職まで）。7次職を入れたら700に上げる","const MAX_LV=900;       // いま遊べる上限（9次職まで）")
R("[400,500],[500,1e9]],SP_JOB=[0,20,15,20,3,3,3];","[400,500],[500,600],[600,700],[700,800],[800,1e9]],SP_JOB=[0,20,15,20,3,3,3,3,3,3];")
R("  if(p.lv===500&&J.tier===5)","  for(const[a,t,b]of[[600,7,'常夜の国の、月灯りの都ノクティア'],[700,8,'天上界の、星門の都アステリオ'],[800,9,'終極の宇宙の、終端の都オメリア']])if(p.lv===a){if(J.tier===t-1)addLog('',`これまでの師匠に話しかけると、${t}次転職できます。`,1);addLog('',b+'への道が開けました。',1)}\n  if(p.lv===500&&J.tier===5)")
R("J.tier===6?`今日からあなたは「","J.tier===9?`今日からあなたは「${J.name}」。世界の終わりまで来たのに、まだ歩くのですね。……行ってらっしゃい。`:J.tier===8?`今日からあなたは「${J.name}」。空の上から見える景色を、いつか聞かせてください。`:J.tier===7?`今日からあなたは「${J.name}」。夜がどんなに深くても、あなたの灯りは消えません。`:J.tier===6?`今日からあなたは「")
R("t>=5?'（準備中）'","t>=10?'（準備中）'")
R("const TRLV={1:30,2:75,3:150,4:300,5:450,6:550};","const TRLV={1:30,2:75,3:150,4:300,5:450,6:550,7:650,8:750,9:850};\nconst jobAtLv=(lin,l)=>{let t=1;if(l<=10)return'beginner';while(t<9&&l>JOB_REQ[t+1])t++;return lin[Math.min(t,lin.length-1)]};")
R("jj=l<=10?'beginner':l<=50?lin[1]:l<=100?(lin[2]||lin[1]):l<=200?(lin[3]||lin[2]||lin[1]):l<=400?(lin[4]||lin[3]):l<=500?(lin[5]||lin[4]||lin[3]):(lin[6]||lin[5]||lin[4]||lin[3]),J=JOBS[jj]","jj=jobAtLv(lin,l),J=JOBS[jj]")
x6="<span>▶</span><small>6次</small>${kids(j).flatMap(kids).flatMap(kids).flatMap(kids).map(btn).join('')}"
R(x6,x6+''.join("<span>▶</span><small>%d次</small>${kids(j)%s.map(btn).join('')}"%(t,'.flatMap(kids)'*(t-3)) for t in(7,8,9)))
R("'5次','6次'];","'5次','6次','7次','8次','9次'];")
R("[.5,.5,.7,.85,1,1.1,1.2][Math.min(6,","[.5,.5,.7,.85,1,1.1,1.2,1.3,1.4,1.5][Math.min(9,")
R("J.tier-1)*100","J.tier-1)*100") if 0 else None
# --- 地域
R(F('area6.js'),F('area6.js')+F('area789.js'))
R(F('quests6.js'),F('quests6.js')+"for(const G of REG9)QUESTS.push(...G.Q);\n")
f9={'grimdo':1,'selenea':1,'obsidor':1,'ragnos':1,'celesti':1,'solga':1,'drageia':1,'xenovia':1,'azrei':1};r9={'velgr':1,'noxlia':1,'glaciera':1,'seraphiel':1,'eterna':1,'ordia':1}
import json as _j
try:_h=_j.load(open('/tmp/hp9.json'))
except Exception:_h={}
R("silfiria:1,ignid:1}","silfiria:1,ignid:1,"+','.join(k+':1' for k in [*f9,*r9])+"}")
s,n_=re.subn(r'(nigredo:\d+e6)(\};for\(const k in FBHP\))',lambda m:m[1]+','+','.join('%s:%de6'%(k,_h.get(k,400)) for k in f9)+m[2],s);assert n_==1
s,n_=re.subn(r'(ignid:\d+e6)(\};for\(const k in RBHP\))',lambda m:m[1]+','+','.join('%s:%de6'%(k,_h.get(k,4000)) for k in r9)+m[2],s);assert n_==1
E3='''wispling 帰れない灯り #9aa8ff lantern;nightimp 小鬼の足あと #b88aff fang;nightowl 夜鳴きの羽 #8a9ad8 feather;hauntarmor 空っぽの兜 #a8b0c8 emblem;bonehound 猟犬のかけら #f0e8d8 fang;tombimp 墓石のかけら #a8a0b0 rock;gravestatue 墓守の石片 #b8b8c8 rock;headless 首なしの手綱 #8a6ac8 cloth
vamprose 血染めの花びら #ff5a7a feather;thornsnake いばらの脱け殻 #c86a8a scale;redbat 紅い皮膜 #ff7a7a cloth;redharpy 紅爪 #ff9a8a fang;fallenidol 堕ちた光輪 #c8a8ff orb;duskorgan 夜葬の鍵盤 #8a7ab8 emblem;shadowpriest 影の楽譜 #6a5a9a cloth;nightrider 夜駆けの蹄鉄 #7a8ad8 emblem
grimdo 骸王の指輪 #f0e0b0 crown;selenea 食べかけの月 #e8e0ff orb;obsidor 黒曜の心臓 #8a5ad8 orb;velgr 紅骸帝の幕 #ff4a5a crown;noxlia 夜天使の羽 #a88aff feather
goldsheep 金の雲毛 #ffe08a fluff;lightfairy 光の鱗粉 #fff0a8 drop;prismwing 七彩の羽 #ff9ae0 feather;cloudkeeper 雲の鍵 #e0f0ff emblem;sparkram 雷の巻き角 #ffd84a antler;voltfang 雷の牙 #8ae0ff fang;bluebolt 青雷のたてがみ #6ab0ff fur;thundercore 雷核 #ffe86a orb
icestar 氷の星くず #c8f4ff orb;crystalbear 氷晶の毛皮 #d8ecff fur;iceguard 近衛の氷章 #a8d8ff emblem;icecolossus 溶けない氷 #8ae0ff rock;sanctsinger 聖域の譜面 #fff4c8 cloth;sunbeast 日なたのたてがみ #ffd08a fur;platinum 白金の胸章 #f0f0ff emblem;relicguard 聖遺物の欠片 #ffe8a0 rock
ragnos 雷獣王の冠 #ffe04a crown;celesti 天翼の白羽 #ffffff feather;solga 陽炎の火種 #ffa84a flamecry;glaciera 凍星の涙 #b8f0ff drop;seraphiel 裁きの光輪 #ffeaa0 crown
stardustcrab 星屑の甲ら #ffc8a0 scale;starfluff 星の綿毛 #fff0d0 fluff;starflame 星の残り火 #ff9a5a flamecry;starmimic 食べられた星 #ffe06a orb;timebug 刻のしおり #d8b06a cloth;timeguard 番兵の歯車 #c8a05a emblem;timesage 止まった砂 #f0d8a0 drop;cogtitan 止まった時岩 #a8906a rock
voidjelly 虚空のしずく #a8b0ff drop;voidangler 虚空の灯り #8affe8 lantern;voidshade 影の切れはし #5a4a8a cloth;voidturtle 虚空の甲ら #6a7ac8 scale;endmaiden 白紙のページ #ffffff cloth;endbird 終焉の尾羽 #ff8ad8 feather;sixarm 門番の腕輪 #c88aff emblem;endcolossus 終焉の石 #8a7aa8 rock
drageia 竜戦士の逆鱗 #ff7a9a scale;xenovia 虚星の王冠 #8a9aff crown;azrei 双翼の羽 #e0c8ff feather;eterna 最後の一秒 #ffd88a orb;ordia 終極の光 #ffb0f0 orb'''
E3=[q.split(' ') for q in E3.replace('\n',';').split(';')];assert all(len(q)==4 for q in E3) and len(E3)==63
R("const ETCN={","const ETCN={"+''.join("%s:'%s',"%(q[0],q[1]) for q in E3));R("const ETCC={","const ETCC={"+''.join("%s:'%s',"%(q[0],q[2]) for q in E3));R("const M={honeyguard:","const M={"+''.join("%s:'%s',"%(q[0],q[3]) for q in E3)+"honeyguard:")
R("const FLY=/bat|","const FLY=/wispling|nightowl|lightfairy|prismwing|thundercore|icestar|voidjelly|voidangler|endbird|starfluff|bat|")
R(F('boss125.js'),F('boss125.js')+F('boss129.js'))
R("['golem','colosseum']","['golem','colosseum','boneopera','clockvoid']");R("'fallenthrone','emeraldhall']]","'fallenthrone','emeraldhall','moonaltar','lightcourt']]");R("'seahall','embernest']]","'seahall','embernest','frostthrone']]");R("'voidthrone','judgehall']]","'voidthrone','judgehall','endthrone']]")
# --- 装備の段
R("[580,'始炎の']];","[580,'始炎の'],[630,'月夜の'],[680,'黒曜の'],[730,'星門の'],[780,'聖天の'],[830,'刻星の'],[880,'終極の']];")
SUB("480,530,580]","480,530,580,630,680,730,780,830,880]")
for x,y in(('竜王','月夜の戦鬼の,黒曜将軍の,星門の近衛の,聖天騎士王の,刻星の覇者の,終極の英雄の'),('竜語','月夜の魔導の,黒曜の秘術の,星門の賢者の,聖天の祈りの,刻星の智者の,終極の魔導の'),('竜眼','月夜の狩人の,黒曜の弦の,星門の射手の,聖天の弓騎士の,刻星の射抜きの,終極の一矢の'),('竜影','月夜の忍びの,黒曜の刃の,星門の旅人の,聖天の影の,刻星の盗人の,終極の幻影の')):R("始炎の"+x+"の']","始炎の"+x+"の',"+','.join("'%s'"%q for q in y.split(','))+"]")
R("{m:'#3a1418',t:'#ff8a2a',g:'#ffe04a',h:'#c83a1a'}","{m:'#3a1418',t:'#ff8a2a',g:'#ffe04a',h:'#c83a1a'},{m:'#4a4a8a',t:'#d8d0ff',g:'#ffe9a0',h:'#24244a'},{m:'#2a2038',t:'#b07aff',g:'#ff5a7a',h:'#14101e'},{m:'#f0f4ff',t:'#ffd04a',g:'#6ac0ff',h:'#5a7ac8'},{m:'#ffffff',t:'#ffc84a',g:'#ffb0c8',h:'#c89a5a'},{m:'#5a4630',t:'#ffd88a',g:'#6affe0',h:'#2e2216'},{m:'#1c1030',t:'#ff9ae8',g:'#a8f0ff',h:'#6a2a9a'}")
SUB("Math.min(16,E.wl|0)","Math.min(22,E.wl|0)");SUB("Math.min(16,E.hl|0)","Math.min(22,E.hl|0)")
R("const MIMX={6:'images/dot/mobs6.webp'}","const MIMX={6:'images/dot/mobs6.webp',7:'images/dot/mobs7.webp',8:'images/dot/mobs8.webp',9:'images/dot/mobs9.webp'}")
R(F('mobdata6.js'),F('mobdata6.js')+''.join(F('mobdata%d.js'%t).rstrip()+'\n' for t in(7,8,9)))
# --- 背景・音楽
T9={'noctia':("mirrorw","#8a7ad8,#141034,#8a7ac0,#4a3a70"),'ghostroad':("voidg","#7a5ab8,#120c2a,#6a5a98,#342a50"),'bonecrypt':("dgrav","#a898b0,#1a1420,#8a8098,#3e3444"),'bloodrose':("eclk","#d84a68,#200612,#b04a5a,#3a1420"),'shadowchapel':("eclk","#6a5ab8,#0a0820,#5a4a88,#241c40"),'boneopera':("eclk","#e84a78,#28061a,#c04a6a,#3a1228"),'moonaltar':("mirrorw","#8a9ab8,#0e1420,#8a98a8,#3a4452"),
'asterio':("heav","#fff4d8,#7ab8f0,#ffe8b0,#b8a078"),'cloudgarden':("clouds","#ffffff,#5aa8f0,#c8e8a0,#a8a8c8"),'thunderhall':("thunder","#a8a8e8,#24244a,#8a8ad0,#44447a"),'crystalpalace':("icep","#e8f4ff,#5a80d8,#d8f0ff,#7a98d0"),'sanctum':("heav","#fff8e0,#c8b0e8,#fff0c0,#b8a090"),'frostthrone':("icep","#a8c8ff,#182868,#a8d8ff,#4a68b0"),'lightcourt':("sunsh","#fff0c8,#a8a0e8,#ffe8a8,#a890b0"),
'omeria':("starse","#e0a8f0,#2a1040,#c088d8,#5a3470"),'stardesert':("starse","#c8a8e8,#1c1438,#b898c8,#5a4a70"),'timerift':("clock","#f0d890,#4a3a2a,#d8b868,#6a5438"),'voidsea':("voidg","#7a5ac8,#0a0620,#6a5ab0,#2a2050"),'lastgate':("voidg","#e86ab8,#1a0620,#b85a98,#3a1c40"),'clockvoid':("clock","#d8b0a0,#2a1820,#c89a88,#4a3438"),'endthrone':("gene","#a86aff,#0a0424,#b88aff,#34208a")}
R("const MTH4={","const MTH4={"+''.join("%s:'%s',"%(k,v[0]) for k,v in T9.items()))
R("const PAL4={","const PAL4={"+''.join("%s:[['%s','%s'],'%s','%s'],"%(k,*v[1].split(',')) for k,v in T9.items()))
R("function bgmLike(k){","function bgmLike(k){if(/^(noctia|asterio|omeria)$/.test(k))return'town';if(/^(cloudgarden|sanctum|stardesert|bloodrose)$/.test(k))return'forest';if(/^(ghostroad|bonecrypt|shadowchapel|boneopera|moonaltar|thunderhall|crystalpalace|frostthrone|lightcourt|timerift|voidsea|lastgate|clockvoid|endthrone)$/.test(k))return'field2';")
# --- 世界地図の2ページ目（y 500〜1000）
R("images/ui/worldmap6.webp","images/ui/worldmap7.webp")
W9=[('nightland','常夜の国','#b8a0ff',[140,548],[('noctia',146,776),('ghostroad',86,730),('bonecrypt',76,650),('bloodrose',150,610),('shadowchapel',222,660),('boneopera',204,738),('moonaltar',152,692)]),('upperheaven','天上界','#ffe9b8',[400,536],[('asterio',400,772),('cloudgarden',336,728),('thunderhall',330,648),('crystalpalace',402,602),('sanctum',474,650),('frostthrone',464,732),('lightcourt',402,688)]),('finalsky','終極の宇宙','#ffb8e8',[660,548],[('omeria',654,776),('stardesert',594,730),('timerift',586,652),('voidsea',656,610),('lastgate',730,658),('clockvoid',716,736),('endthrone',658,692)])]
R('const WMN={"rootia"','const WMN={'+''.join('"%s":[%d,%d],'%q for r in W9 for q in r[4])+'"rootia"')
R("'emeraldhall','embernest']},","'emeraldhall','embernest']},"+''.join("\n {id:'%s',name:'%s',c:'%s',at:[%d,%d],maps:[%s]},"%(r[0],r[1],r[2],*r[3],','.join("'%s'"%q[0] for q in r[4])) for r in W9))
R("function wmView(r,anim=1){WMS.r=r;\n if(!r){WMS.cx=400;WMS.cy=250;WMS.z=1}","const wmPg=m=>WMN[m]&&WMN[m][1]>500?1:0;\nfunction wmView(r,anim=1){if(r==='#0'||r==='#1'){WMS.pg=+r[1];r=null}WMS.r=r;if(r)WMS.pg=wmPg(WORLD.find(x=>x.id===r).maps[0]);WMS.pg=WMS.pg||0;\n if(!r){WMS.cx=400;WMS.cy=250+WMS.pg*500;WMS.z=1}")
R("s.cy=Math.max(hh,Math.min(500-hh,s.cy))","s.cy=Math.max((s.pg||0)*500+hh,Math.min((s.pg||0)*500+500-hh,s.cy))")
R("(b.dataset.wr||null)===s.r)","(b.dataset.wr||null)===(s.r||'#'+(s.pg||0)))")
R('<button data-wr="">全体</button>','<button data-wr="#0">下の世界</button><button data-wr="#1">上の世界</button>')
R("px=(e.clientX-r.left)/k,py=(e.clientY-r.top)/k;let b=null","px=(e.clientX-r.left)/k,py=(e.clientY-r.top)/k+(WMS.pg||0)*500;let b=null");R("px=(e.clientX-r.left)/k,py=(e.clientY-r.top)/k;const m=d","px=(e.clientX-r.left)/k,py=(e.clientY-r.top)/k+(WMS.pg||0)*500;const m=d")
R("{s.sel=WMN[mapId]?mapId:'town';","{s.sel=WMN[mapId]?mapId:'town';s.pg=wmPg(s.sel);")
R(".wmp{position:absolute;left:0;top:0;width:100%;height:100%;",".wmp{position:absolute;left:0;top:0;width:100%;height:200%;")
# --- クリティカル・回避・戦闘力
R("const jobStat=(id,k)=>lineage(id).reduce((s,j)=>s+(JOBS[j][k]||0),0);","/* 職業のクリティカル・回避は「今の職業の値」。前の職業のぶんは足さない */\nconst jobStat=(id,k)=>lineage(id).reduce((s,j)=>Math.max(s,JOBS[j][k]||0),0);")
R("/* ===== 戦闘 ===== */","""/* v129 スキルのクリティカル・回避：系統ごとに、9次まで全部覚えた時の合計が決めた値を超えないようにする */
for(const[L,c,e]of[['warrior',.25,.12],['mage',.25,.1],['archer',.38,.1],['thief',.3,.18]]){const E=Object.keys(JOBS).filter(j=>lineage(j)[1]===L&&!Object.values(JOBS).some(q=>q.from===j)),ids=new Set(E.flatMap(j=>lineage(j).flatMap(q=>JOBS[q].skills)));
 for(const[k,m]of[['cri',c],['eva',e]]){const mx=Math.max(...E.map(j=>lineage(j).flatMap(q=>JOBS[q].skills).reduce((a,i)=>a+(SK[i].t==='pas'&&SK[i].p[k]||0)*SK[i].max,0)));if(mx>m)for(const i of ids)if(SK[i].t==='pas'&&SK[i].p[k])SK[i].p[k]=+(SK[i].p[k]*m/mx).toFixed(5)}}
/* 装備の「クリティカル率・回避率」は割合なので、ほかの能力のようには増やさない。1つ0.6〜2%くらい、強化で最大1.5倍。装備全部の合計にも上限がある */
const PCK=k=>k==='cri'||k==='eva',EQCAP={cri:35,eva:20},EVA_MAX=.45,CRI_MAX=1;
const optV=(o,it)=>PCK(o.k)?Math.round((.5+1.3*o.v/(o.v+12))*(1+.03*Math.min(10,it.enh||0)+.02*Math.min(10,it.lim||0))*10)/10:fmtV(o.v,eqMul(it));
/* ===== 戦闘 ===== */""")
R("if(e[o.k]!=null)e[o.k]+=o.v*mu}","if(e[o.k]!=null)e[o.k]+=PCK(o.k)?optV(o,it):o.v*mu}e.cri=Math.min(EQCAP.cri,e.cri);e.eva=Math.min(EQCAP.eva,e.eva);")
R("p.cri=.05+jobStat(p.job,'cri')+e.cri/100+ps.cri;p.eva=Math.min(.5,.04+st.dex*.0015+jobStat(p.job,'eva')+e.eva/100+ps.eva)","p.cri=Math.min(CRI_MAX,.05+jobStat(p.job,'cri')+e.cri/100+ps.cri);p.eva=Math.min(EVA_MAX,.03+.12*st.dex/(st.dex+p.lv*2+60)+jobStat(p.job,'eva')+e.eva/100+ps.eva)")
SUB("${fmtV(o.v,eqMul(it))}${o.k==='cri'","${optV(o,it)}${o.k==='cri'")
R("const dcLine=(o,mu)=>`${OPT_N[o.k]} +${fmtV(o.v,mu)}","const dcLine=(o,mu,it)=>`${OPT_N[o.k]} +${it?optV(o,it):fmtV(o.v,mu)}");SUB("dcLine(o,mu)}","dcLine(o,mu,it)}");R("dcLine(o,mu))","dcLine(o,mu,it))")
R("fmtV(x.v,mu),x.k==='cri'","optV(x,it),x.k==='cri'")
R("const hi=Math.max(p.atk,p.mag),lo=Math.min(p.atk,p.mag);return Math.round((hi*4+lo+p.def*2+(p.mhp+p.mmp)/6)","const mg=useMag(p.job);return Math.round(((mg?p.mag:p.atk)*4.4+p.def*2+(p.mhp+(mg?p.mmp:0))/6)")
R("function cpower(p){","/* その職業が使う攻撃だけで数える。戦士・弓・盗賊は物理攻撃、魔法使いと魔弓は魔法攻撃（とMP） */\nconst useMag=j=>isMageLine(j)||lineage(j).some(q=>JOBS[q].magbow);\nfunction cpower(p){")
R("戦闘力は攻撃・防御・HP・MP・クリティカル・回避・レベルから計","戦闘力は${useMag(p.job)?'魔法攻撃・防御・HP・MP':'物理攻撃・防御・HP'}・クリティカル・回避・レベルから計")
R("<b>${(p.eva*100).toFixed(1)}%</b></div><div><span>最大レベル","<b>${(p.eva*100).toFixed(1)}%</b></div><p style=\"grid-column:1/-1;margin:2px 0\"><small>クリティカル率は最大100%、回避率は最大45%。装備でふやせるのは、合計でクリティカル35%・回避20%まで。</small></p><div><span>最大レベル")
# 回避が下がったぶん、受けるダメージを少し下げる
R("return(d.room?.18:.12)*","return(d.room?.155:.105)*");R("m.d.atk*m.d.atk/(m.d.atk+p.def*1.1))","m.d.atk*m.d.atk/(m.d.atk+p.def*1.1)*.85)")
# --- マップに入った直後の事故を止める
R("BO=[];bEv=[];","BO=[];waves=[];bEv=[];");R("P.x=x;P.y=M.ground;P.vx=P.vy=0;P.rope=null;P.ground=true;\n","P.x=x;P.y=M.ground;P.vx=P.vy=0;P.rope=null;P.ground=true;P.knock=0;P.inv=Math.max(P.inv||0,2.5);mapIn=performance.now();\n")
R("function enterMap(id,x){","let mapIn=0;\nfunction enterMap(id,x){")
R("if(z[7]&&!m.dying&&!m.dead){m.dz=","if(z[7]&&!m.dying&&!m.dead&&!m.mine&&performance.now()-mapIn<4000){m.dead=1;m.dying=0;m.dT=0;m.resp=m.d.resp||150;return}if(z[7]&&!m.dying&&!m.dead){m.dz=")
# --- 400以降の敵
R("const EXP_X=1.95;","for(const k in MOBS){const d=MOBS[k];if(d.lv>=400&&d.exp>0){if(!d.boss)d.hp=Math.round(d.hp*HP400(d.lv));d.exp=Math.round(d.exp*.25)}}\nconst EXP_X=1.95;")
R("function spawnMob(type,pi){","const HP400_=[[400,1],[900,1]];function HP400(l){return 1}\nfunction spawnMob(type,pi){") if 0 else None
R("let mapIn=0;","/* 400以降の雑魚のHP：そのレベルの狩り用の技で、ふつうの装備なら6回、強化10の装備なら3回くらい */\nfunction HP400(l){const T=%s;let i=1;while(i<T.length-1&&T[i][0]<l)i++;const[a,x]=T[i-1],[b,y]=T[i],u=Math.max(0,Math.min(1,(l-a)/(b-a)));return x*Math.pow(y/x,u)}\nlet mapIn=0;"%_j.dumps(_h.get('mob',[[400,1],[900,1]])))
# --- パーティー10人
R("const PT_MAX=8,","const PT_MAX=10,");R("mem.slice(0,7).map(","mem.slice(0,PT_MAX-1).map(");R("away.slice(0,Math.max(0,7-mem.length))","away.slice(0,Math.max(0,PT_MAX-1-mem.length))")
R("function invite(peer,o){","const ptFull=()=>!!myParty&&partyOf().length+ptAway().length+1>=PT_MAX;\nfunction invite(peer,o){");R("if(partyOf().length+1>=PT_MAX){toast(`パーティーは${PT_MAX}人までです`)","if(ptFull()){toast(`パーティーがいっぱいです（${PT_MAX}人まで）`)")
R("(inParty?'':`<button data-c=\"inv\">パーティーに誘う</button>`)","(inParty?'':ptFull()?`<button disabled style=\"opacity:.5\">パーティーがいっぱい（${PT_MAX}人）</button>`:`<button data-c=\"inv\">パーティーに誘う</button>`)")
R(".skc .ups{","div.trw .trr{row-gap:3px}\n.skc .ups{")
import re as _r
for k,v in _h.items():
    if k!='mob' and k not in f9 and k not in r9:
        n=len(_r.findall(k+r':\d+e6',s));assert n==1,(k,n);s=_r.sub(k+r':\d+e6',k+':%de6'%v,s)
R("if(!d.boss)d.hp=Math.round(d.hp*HP400(d.lv));","if(!d.boss){d.hp=Math.round(d.hp*HP400(d.lv));d.atk=Math.round(d.atk*1.7)}")
R("const isLine=j=>lineage(P.job).includes(j);","/* v129 7〜9次の職業どうしの強さをそろえる */\nfor(const[l,x]of[['rei',1.24],['mugen',1.1],['yume',1.05],['gin',1.08],['muk',.93],['shi',.88],['ten',.95]])for(const t of[7,8,9])for(const q of'bhu'){const S=SK[l+t+q];S.m=+(S.m*x).toFixed(4)}\nconst isLine=j=>lineage(P.job).includes(j);")
R("if(Math.abs(P.x-n.x)<420)talk(n);else toast('もっと近づこう');return}","if(Math.abs(P.x-n.x)<700)talk(n);else toast('もっと近づこう');return}");R("if(n){if(Math.abs(P.x-n.x)<420)talk(n);return}","if(n){if(Math.abs(P.x-n.x)<700)talk(n);else toast('もっと近づこう');return}")
R("if(!sn||Math.abs(sn.x-P.x)>320)closeWin('shop')","if(!sn||Math.abs(sn.x-P.x)>900)closeWin('shop')");R("if(!sn||Math.abs(sn.x-P.x)>320)closeWin('whw')","if(!sn||Math.abs(sn.x-P.x)>900)closeWin('whw')")
# 代表は「いちばん長くこのマップにいる人」。来たばかりの人は代表にならない。倒れたボスのHPは受け取らない
R("""let a=null;for(const o of L)if(o.bzT&&n-o.bzT<1500&&(!a||o.u<a.u))a=o;
 if(bzH){if(a&&a.u<P.uid){bzH=false;return a}return null}if(a)return a;if(L.length&&n-bzIn<1800&&L.some(o=>o.u<P.uid))return'wait';bzH=true;return null}""","""const age=o=>Array.isArray(o.bz)?(+o.bz[9]||0)+n-o.bzT:0,win=(x,ax,y,ay)=>Math.abs(ax-ay)>1500?ax>ay:x<y;let a=null;for(const o of L)if(o.bzT&&n-o.bzT<1500&&(!a||win(o.u,age(o),a.u,age(a))))a=o;
 if(bzH){if(a&&win(a.u,age(a),P.uid,n-bzIn)){bzH=false;return a}return null}if(a)return a;if(L.length&&n-bzIn<1800)return'wait';bzH=true;return null}""")
R("m.dead||m.dying?1:0,bEv];const n=performance.now();","m.dead||m.dying?1:0,bEv,Math.round(performance.now()-bzIn)];const n=performance.now();")
R("if(!m.dying&&!m.dead){const h=m.hp/m.d.hp,t=z[6]/1e4;","if(!z[7]&&z[6]>0&&!m.dying&&!m.dead){const h=m.hp/m.d.hp,t=z[6]/1e4;")
R("m.dz=(m.dz||0)+dt;if(m.dz>.9)","m.dz=(m.dz||0)+dt;if(m.dz>.35)")
# 無敵は4・7・10次の技だけ
R("if(sk.ult){p.god=2.6;p.inv=Math.max(p.inv,2.6)}","if(sk.ult&&sk.gd){p.god=2.6;p.inv=Math.max(p.inv,2.6)}")
R("if(sk.ult)out.push('出している間は無敵 2.6秒');","if(sk.ult&&sk.gd)out.push('出している間は無敵 2.6秒');")
R("if(k==='multi'){p.god=1.3;","if(k==='multi'){if(s.gd)p.god=1.3;")
_a=s.index("if(k==='chain'){const q=M.plats");_b=s.index("if(k==='leap'){",_a);_b=s.index('\n',_b);_m=s[_a:_b];_m,n_=_r.subn(r'p\.inv=Math\.max\(p\.inv,([^;]+?)\);',r'if(s.gd)p.inv=Math.max(p.inv,\1);',_m);assert n_>=6,n_;s=s[:_a]+_m+s[_b:]
R("p.rope=null;p.knock=0;p.inv=Math.max(p.inv,.25);","p.rope=null;p.knock=0;")
R("/* v129 スキルのクリティカル","/* v129 無敵（奥義・移動技）は4次・7次・10次の技だけ */\nfor(const j in JOBS)for(const k of JOBS[j].skills){const S=SK[k];if([4,7,10].includes(JOBS[j].tier))S.gd=1;else if(S.tip)S.tip=S.tip.replace(/その間は攻撃を受けない。?/,'')}\n/* v129 スキルのクリティカル")
# 薬のクールタイム：ペットが飲んでも同じ。離れただけでは消えない。残り時間が見える
R("if((p.potCd>0||p.potCdM>0)&&(M.bossRoom?bossClear:!bossNear()))p.potCd=p.potCdM=0;","if((p.potCd>0||p.potCdM>0)&&(M.bossRoom?bossClear:M.safe))p.potCd=p.potCdM=0;")
SUB("""'<i class="cd" data-pcd="${a.slice(3)}"></i>'""","""`<i class="cd" data-pcd="${a.slice(3)}"></i>`""")
R("function bossNear(){return mobs.some(m=>m.d.boss&&!m.dead&&!m.dying&&(m.aggro>0||Math.abs(m.x-(P?P.x:0))<500))}","function bossNear(){return mobs.some(m=>m.d.boss&&!m.dead&&!m.dying&&(m.aggro>0||Math.abs(m.x-(P?P.x:0))<900))}")
R("  if(P.pose==='sit'&&P.chair)CHR.draw(","  if(PET.on&&PET.s.heal&&!pbk){const a=PET.s.hp?potWait(PET.s.hp):0,b=PET.s.mp?potWait(PET.s.mp):0;if(a>0||b>0){cx.save();cx.font='800 12px \"M PLUS Rounded 1c\"';cx.textAlign='center';cx.lineWidth=3.5;cx.strokeStyle='#14202e';let y=PET.y-46;for(const[t,v,c]of[['MP薬',b,'#8ac0ff'],['HP薬',a,'#ff9a8a']])if(v>0){const q=t+' '+Math.ceil(v)+'秒';cx.strokeText(q,PET.x,y);cx.fillStyle=c;cx.fillText(q,PET.x,y);y-=14}cx.restore()}}\n  if(P.pose==='sit'&&P.chair)CHR.draw(")
# 全体攻撃：軽減・回避・HPの余り・MPの盾では耐えられない。無敵と護りの陣だけ
R("const d=Math.round(p.mhp*(m.d.room?1.5:.9));p.hp=Math.max(0,p.hp-d);","const d=Math.max(Math.ceil(p.hp),Math.round(p.mhp*1.5));p.hp=0;")
R("「全体攻撃」は避けられない。無敵になる技か、戦士の「護りの陣」で防ごう。","「全体攻撃」は、回避やダメージ軽減では防げない。無敵の奥義（4次・7次・10次）か、戦士の「護りの陣」だけが頼り。")
R("「全体攻撃」は、無敵になる技か「護りの陣」で防ごう。","「全体攻撃」は、回避やダメージ軽減では防げない。無敵の奥義（4次・7次・10次）か「護りの陣」で。")
R("toast('全体攻撃がくる！ 無敵の技か「護りの陣」で防ごう')","toast('全体攻撃がくる！ 防げるのは「無敵の奥義」と「護りの陣」だけ')")
# ボス部屋で負けたら外に出る。一人（または全員が倒れた）なら3秒で、仲間が戦っていれば蘇生を待てる
R("if(BROOMS[mapId])return[mapId,200,'ボス部屋の入口'];","if(BROOMS[mapId]){const e=BROOMS[mapId].exit;return[e[0],e[1],'ボス部屋の外']}")
R("60秒たつと自動で目を覚まします（ボス部屋なら入口、ほかは近くの村）。","60秒たつと自動で近くの村で目を覚まします。<b id=\"deadB\" style=\"color:#ffd0a0\"></b>")
R("const left=Math.max(0,60-deathT);const el=$('deadT');if(el){el.textContent=`あと ${Math.ceil(left)} 秒で目を覚まします`;const [,,nm]=reviveSpot();$('rev').textContent=nm+'で目を覚ます'}","const inB=!!BROOMS[mapId]&&!TRIAL,alone=inB&&!roomMates().some(o=>o.hp>0),left=Math.max(0,(alone?4:60)-deathT);const el=$('deadT');if(el){el.textContent=inB?`あと ${Math.ceil(left)} 秒で外に出ます`:`あと ${Math.ceil(left)} 秒で目を覚まします`;const [,,nm]=reviveSpot();$('rev').textContent=inB?'あきらめて外に出る':nm+'で目を覚ます';$('deadB').textContent=inB?(alone?'ボス戦に負けました。':'仲間が戦っています。ここで蘇生を待てます。全員が倒れると外に出ます。'):''}")
# ボスの攻撃を強く
R("return(d.room?.155:.105)*","return(d.room?.32:.26)*")
R("狩場のボス12%・部屋のボス18%","狩場のボス26%・部屋のボス32%")
# レーザーは、当たっている間ずっと続けてダメージ（0.22秒ごと）
R(" const p=P;if(p.inv>0||p.god>0||p.hp<=0)return;\n if(Math.random()<p.eva)"," const p=P;if(p.inv>0&&(!m.burn||p.inv>1.15)||p.god>0||p.hp<=0)return;\n if(!m.burn&&Math.random()<p.eva)")
R("p.inv=1.1;if(stand){if(reviving)","if(!m.burn)p.inv=1.1;if(stand||m.burn){if(reviving)")
R("const gth=m=>GT[m.type]","const gBurn=(z,dt,m,mul,x)=>{z.lt=(z.lt||0)-dt;if(z.lt>0)return;z.lt=.22;hurt({x:x??m.x,burn:1,d:{...m.d,atk:m.d.atk*mul*.4,atk0:m.d.atk,mul:mul*.4}},x??m.x)};\nconst gth=m=>GT[m.type]")
R("if(b.r>z.x0&&b.l<z.x1&&b.b>z.y0&&b.t<z.y1)gHurt(z.m,z.mul)}","if(b.r>z.x0&&b.l<z.x1&&b.b>z.y0&&b.t<z.y1)gBurn(z,dt,z.m,z.mul)}")
R("else if(z.ty==='line'){if(gLine(z))gHurt(z.m,z.mul,z.x)}","else if(z.ty==='line'){if(gLine(z))gBurn(z,dt,z.m,z.mul,z.x)}")
R("warn:1.2*q,hold:.28,mul:1.4})}bCall('十字の光","warn:1.2*q,hold:.45,mul:1.4})}bCall('十字の光")
R("if(on&&inR(z)&&pinHit(z))gHurt(z.m,z.mul)","if(on&&inR(z)&&pinHit(z))gBurn(z,dt,z.m,z.mul)")
R("const b=pBox();if(P.hp>0&&b.r>z.x0","const b=pBox();if(!z.beam&&P.hp>0&&b.r>z.x0")
R("  if(z.hit){z.ht+=dt;if(z.ht>.28)z.done=1}}","  if(z.hit){if(z.beam&&z.mul&&z.ht<.75&&P.hp>0){const b=pBox();if(b.r>z.x0&&b.l<z.x1&&b.b>z.y0&&b.t<z.y1)gBurn(z,dt,z.m,z.mul)}z.ht+=dt;if(z.ht>(z.beam?.85:.28))z.done=1}}")
R("if(z.hit){const a=1-z.ht/.28;","if(z.hit){const a=z.beam?Math.min(1,(.85-z.ht)*5):1-z.ht/.28;")
# 後半のペットの値段
for k,a,b_ in (('akebono','900000','3000000'),('hikarun','1500000','12000000'),('mogurin','2500000','25000000'),('yamimaru','4000000','50000000'),('pikarin','6000000','90000000'),('owarin','9000000','150000000')):
    s,n_=_r.subn(r"('?%s'?[:,]\{name:'[^']+',price:)%s\b"%(k,a),r"\g<1>"+b_,s);assert n_==1,(k,n_)
# ===== v130 素材のまとめて分解・強化石の重なり =====
R("const stackMax=(cat,id)=>cat==='use'","const stackMax=(cat,id)=>cat==='etc'&&id==='estone'?999999:cat==='use'")
R("(it&&it.n>1?`<em>${it.n}</em>`:'')+(it&&it.lk","(it&&it.n>1?`<em>${it.n>=1e5?Math.floor(it.n/1e3)/10+'万':it.n}</em>`:'')+(it&&it.lk")
R("let lockMode=0;","let lockMode=0,disMode=0;const canDis=it=>!!(it&&it.cat==='etc'&&MOBS[it.id]&&!it.lk),selOn=()=>isOpen('shop')||disMode;")
R("if(a==='invw')lockMode=0;","if(a==='invw')lockMode=disMode=0;")
R("const mqOk=it=>it&&!it.lk&&!isStone(it),","const mqOk=it=>it&&!it.lk&&!isStone(it)&&(!disMode||canDis(it)),")
R("lockMode||!isOpen('shop')||!isOpen('invw'))return;","lockMode||!selOn()||!isOpen('invw'))return;")
R("if(selIt.size&&src.dg==='inv'&&isOpen('shop')){","if((selIt.size&&isOpen('shop')||disMode)&&src.dg==='inv'){")
R("const p=P,w=WIN.invw.body,shopOn=isOpen('shop');","const p=P,w=WIN.invw.body;if(disMode&&w.dataset.tab!=='etc'){disMode=0;selIt.clear()}const shopOn=isOpen('shop')&&!disMode,selM=selOn();")
R("${it&&shopOn&&selIt.has(it)?'data-sx","${it&&selM&&selIt.has(it)?'data-sx")
R("<b class=\"pr\">${isStone(it)?'強化用':sellPrice(it).toLocaleString()}</b>`:''))}</div>`;","<b class=\"pr\">${isStone(it)?'強化用':sellPrice(it).toLocaleString()}</b>`:it&&disMode?`<b class=\"pr\">${canDis(it)?(v=>v>=1e4?Math.floor(v/1e4)+'万':v)(disYield(it.id,it.n).e):'—'}</b>`:''))}</div>`;")
R("${lockMode?'ロック終了':'ロック'}</button></span>","${lockMode?'ロック終了':'ロック'}</button>${tab==='etc'?`<button class=\"chip\" id=\"invdis\" style=\"padding:2px 12px;font-size:12px;${disMode?'background:#3a7ad8!important;color:#fff!important':''}\">${disMode?'分解をやめる':'まとめて分解'}</button>`:''}</span>")
R("${shopOn&&selIt.size?`<div class=\"slb\">","${disMode?`<div class=\"slb\"><span><b>${selIt.size}枠</b>　<b style=\"color:#8ac8ff\">強化石 ×${selDis().e.toLocaleString()}</b>${selDis().l?` <b style=\"color:#ff9ab0\">リミットストーン ×${selDis().l.toLocaleString()}</b>`:''}</span><span><button class=\"chip\" id=\"disall\">全部選ぶ</button> <button class=\"chip\" id=\"disgo\" ${selIt.size?'':'disabled'} style=\"background:#3a7ad8!important;color:#fff!important;font-weight:800\">分解する</button></span></div>`:''}${shopOn&&selIt.size?`<div class=\"slb\">")
R("交換・分解・整理ができません。':shopOn?","交換・分解・整理ができません。':disMode?'押す、または空き枠からドラッグ（アイテムは長押し→ドラッグ）で、まとめて選べます。ロックした物は選ばれません。':shopOn?")
R(" $('invsort').addEventListener("," {const b=$('invdis');if(b)b.addEventListener('click',()=>{disMode=disMode?0:1;lockMode=0;selIt.clear();sfx('btn');hideTip();renderInv();invFit()});if(disMode){$('disall').addEventListener('click',()=>{const L=P.pouch.etc.filter(canDis),all=L.length&&L.every(x=>selIt.has(x));selIt=new Set(all?[]:L);sfx('btn');renderInv()});$('disgo').addEventListener('click',disSel)}}\n $('invsort').addEventListener(")
R("$('invlock').addEventListener('click',()=>{lockMode=lockMode?0:1;","$('invlock').addEventListener('click',()=>{lockMode=lockMode?0:1;if(disMode){disMode=0;selIt.clear()}")
R("function disAsk(tab,i){","""/* 選んだ素材をまとめて分解。同じ素材は数を合わせてから計算する */
function selDis(){const c={};for(const it of selIt)if(canDis(it))c[it.id]=(c[it.id]||0)+it.n;let e=0,l=0,b=0;for(const k in c){const y=disYield(k,c[k]);e+=y.e;l+=y.l;if(MOBS[k].boss)b++}return{e,l,b,k:Object.keys(c).length}}
function disSel(){const L=[...selIt].filter(it=>canDis(it)&&P.pouch.etc.includes(it));if(!L.length)return;const y0=selDis(),need=new Set(QUESTS.filter(q=>q.get&&qState(q)&&qState(q).st==='on').flatMap(q=>Object.keys(q.get))),qn=L.filter(it=>need.has(it.id));
 if(!y0.e&&!y0.l){toast('この数では何も出ません。もう少し多く選んでください');return}
 ptAsk(`${L.length}枠ぶんの素材を分解しますか？\\nもらえるもの：強化石 ×${y0.e.toLocaleString()}${y0.l?` ／ リミットストーン ×${y0.l.toLocaleString()}`:''}${qn.length?`\\n受けているクエストで使う素材が入っています：${[...new Set(qn.map(itName))].join('、')}`:''}`,()=>{
  const ok=L.filter(it=>canDis(it)&&P.pouch.etc.includes(it));if(!ok.length)return;selIt=new Set(ok);const y=selDis();P.pouch.etc.forEach((it,i)=>{if(it&&ok.includes(it))P.pouch.etc[i]=null});selIt.clear();
  if(y.e)addItem({cat:'etc',id:'estone',n:y.e});if(y.l)addItem({cat:'etc',id:'lstone',n:y.l});sfx('item');const t=`まとめて分解：強化石 ×${y.e.toLocaleString()}${y.l?` と リミットストーン ×${y.l.toLocaleString()}`:''}`;toast(t);slog(t,'it');uiDirty();refreshWins();persist()},'分解する')}
function disAsk(tab,i){""")
R("n:n(o.n,MAXS.etc)||1}","n:n(o.n,stackMax('etc',o.id))||1}")
# クリティカルは装備をがんばれば100%に届く
R("EQCAP={cri:35,eva:20}","EQCAP={cri:100,eva:20}")
R("Math.round((.5+1.3*o.v/(o.v+12))*","Math.round((o.k==='cri'?.6+2*o.v/(o.v+12):.5+1.3*o.v/(o.v+12))*")
R("1つ0.6〜2%くらい、強化で最大1.5倍。装備全部の合計にも上限がある","1つ0.6〜3%くらい、強化で最大1.5倍。+10・上限解放10の装備19か所に「クリティカル率」が2つずつ付けば、どの職業でも100%に届く。回避は装備の合計20%まで")
R("装備でふやせるのは、合計でクリティカル35%・回避20%まで。","装備に「クリティカル率」をたくさん付けて鍛えると、どの職業でも100%に届きます。装備の回避率は合計20%まで。")
R(".skc .ups{","#winv .slotadd{flex-wrap:wrap;row-gap:5px;height:auto!important;max-height:none!important;flex:none!important}.slotadd .chip{flex:none;white-space:nowrap}.slb{flex-wrap:wrap;gap:6px}\n.skc .ups{")
# リミットストーンはグループボスだけ（狩場のボスは、落とす物からも素材の分解からも出ない）
R("if(m.d.boss)dropAt(m.x+30,m.y,{cat:'etc',id:'lstone'","if(m.d.room)dropAt(m.x+30,m.y,{cat:'etc',id:'lstone'")
R("l=boss?Math.floor(n*(.3+lv/200)):0;","l=boss&&MOBS[id].room?Math.floor(n*(.3+lv/200)):0;")
R("get:'ボスを倒す、またはボスの素材を分解する'","get:'ボス部屋のグループボスを倒す、またはその素材を分解する（狩場のボスからは出ない）'")
R("リミットストーンはボスが落とします。","リミットストーンは、ボス部屋のグループボスが落とします。")
R("${boss?`　<span style=\"color:#d83a5a\">リミットストーン ×${y.l}</span>`:''}","${y.l?`　<span style=\"color:#d83a5a\">リミットストーン ×${y.l}</span>`:''}")
R("${MOBS[src].boss?'と<b style=\"font-size:inherit\">リミットストーン</b>':''}","${MOBS[src].room?'と<b style=\"font-size:inherit\">リミットストーン</b>':''}")
# ===== v131 ボス部屋の出口は確かめてから =====
R("if(keys.up&&!p.portT&&p.ground","if(!keys.up)p.upH=0;if(keys.up&&!p.portT&&p.ground")
R("if(Math.abs(p.x-pt.x)<72){p.portT=.6;enterMap","if(Math.abs(p.x-pt.x)<72){if(M.bossRoom){if(!p.upH&&!leaveD)leaveAsk(pt);p.upH=1;break}p.portT=.6;enterMap")
R("function reviveSpot(){","""/* ボス部屋から出る前に確かめる。Esc・いいえで取り消し */
let leaveD=0;
function leaveAsk(pt){const mp=mapId;ptAsk(bossClear?'ボス部屋から出ますか？':'ボス部屋から出ますか？ 戦いの途中で出ると、この戦いにはもどれません。',()=>{leaveD=0;if(mapId!==mp||P.hp<=0)return;P.portT=.6;enterMap(pt.to,pt.tx)},'出ますか？');const d=$('dlg'),t=d.querySelector('h3').textContent;leaveD=1;const b=d.querySelectorAll('.bs button');b[b.length-1].textContent='いいえ';
 const iv=setInterval(()=>{if(d.style.display!=='block'||d.querySelector('h3').textContent!==t){leaveD=0;clearInterval(iv)}else if(mapId!==mp||P.hp<=0){d.style.display='none';leaveD=0;clearInterval(iv)}},80)}
function reviveSpot(){""")
# ===== v132 =====
# ボスが止まる不具合：飛んでいる・消えている途中で全体攻撃などに切りかわると、最大60秒なにもしなくなっていた
R(" if(m.cast>0){m.cast-=dt;return true}\n m.bT-=dt;"," if(m.cast>20)m.cast=.4;if(m.cast>0){m.cast-=dt;return true}\n m.bT-=dt;")
# ボスの経験値10倍
# 10倍。ただし弱いボス1回で何十レベルも飛ばないように、1回で15レベルぶんまで（もとの量より減ることはない）
R("(MOBS[k].room?3:1));","(MOBS[k].room?3:1));\nfor(const k in MOBS){const d=MOBS[k];if(d.boss&&d.exp>1)d.exp=Math.max(d.exp,Math.min(d.exp*10,Math.round(expNeed(d.lv)*15)))}")
# 右下に出すキーを自分で選ぶ
R("const QS=[[","const QS0=[[")
R("'KeyG','KeyH']];","'KeyG','KeyH']];\nconst qsk=()=>Array.isArray(OPT.qsk)&&OPT.qsk.length===20?OPT.qsk:QS0.flat();let qsEd=0,qsSel=-1;")
SUB("QS.flat()","qsk()")
R("filter(c=>c&&P.keys[c]);","filter(c=>c&&P.keys[c]&&!qsk().includes(c));")
R("function qsCell(c){","function qsCell(c){if(!c)return'<div class=\"q\"></div>';")
R("function renderKeys(){","""/* 右下に出すキーを選ぶ：枠を押してから、出したいキーを押す（画面のキーボードを押してもいい） */
function qsPut(c){if(qsSel<0)return;if(c&&(NOASSIGN.has(c)||FIXED[c])){toast('このキーは選べません');return}const L=[...qsk()],j=c?L.indexOf(c):-1;if(j>=0&&j!==qsSel)L[j]=L[qsSel];L[qsSel]=c;qsSave(L);qsSel=c&&qsSel<19?qsSel+1:-1;sfx('btn');renderKeys()}
function qsSave(L){OPT.qsk=L;try{localStorage.setItem('ra_opt',JSON.stringify(OPT))}catch(x){}$('qs').dataset.sig=''}
function renderKeys(){renderKeys0();const w=WIN.keyw.body,b=document.createElement('div');b.className='qse';
 b.innerHTML=`<div class="qsh"><button class="chip" id="qsed" ${qsEd?'style="background:#3a7ad8!important;color:#fff!important"':''}>${qsEd?'終わる':'右下に出すキーを変える'}</button>${qsEd?`<button class="chip" id="qsem" ${qsSel<0?'disabled':''}>この枠を空にする</button><button class="chip" id="qsdf">最初にもどす</button>`:''}</div>${qsEd?`<small>${qsSel<0?'変えたい枠を押してください。':'出したいキーを押してください（上のキーボードを押してもOK）。'}</small><div class="qsg">${qsk().map((c,i)=>`<button data-qi="${i}" class="${i===qsSel?'on':''}">${c?esc((c.startsWith('Num')?'N':'')+KLAB(c)):'—'}</button>`).join('')}</div>`:''}`;w.append(b);
 $('qsed').addEventListener('click',()=>{qsEd=qsEd?0:1;qsSel=-1;selItem=null;sfx('btn');renderKeys()});if(!qsEd)return;
 $('qsem').addEventListener('click',()=>qsPut(''));$('qsdf').addEventListener('click',()=>{qsSave(QS0.flat());qsSel=-1;sfx('btn');renderKeys()});
 b.querySelectorAll('[data-qi]').forEach(e=>e.addEventListener('click',()=>{qsSel=qsSel===+e.dataset.qi?-1:+e.dataset.qi;selItem=null;renderKeys()}))}
addEventListener('keydown',e=>{if(!qsEd||qsSel<0||!isOpen('keyw')||typing())return;e.preventDefault();e.stopPropagation();if(e.code==='Escape'){qsSel=-1;renderKeys();return}qsPut(codeOf(e))},{capture:true});
document.addEventListener('pointerdown',e=>{if(!qsEd||qsSel<0||!isOpen('keyw'))return;const k=e.target.closest&&e.target.closest('.ky[data-code]');if(!k||!WIN.keyw.body.contains(k))return;e.preventDefault();e.stopPropagation();qsPut(k.dataset.code)},{capture:true});
function renderKeys0(){""")
R("if(a==='keyw')selItem=null;","if(a==='keyw'){selItem=null;qsEd=0;qsSel=-1}")
R("div.trw .trr{row-gap:3px}",".qse{margin-top:8px}.qsh{display:flex;gap:6px;flex-wrap:wrap}.qsg{display:grid;grid-template-columns:repeat(10,minmax(0,1fr));gap:4px;margin-top:5px;max-width:560px}.qsg button{height:32px;min-width:0;padding:0;border-radius:6px;border:1px solid #6a86a8;background:#22364e;color:#eaf4ff;font-size:11px;font-weight:800;overflow:hidden}.qsg button.on{background:#ffd24a;color:#3a2400;border-color:#fff}\ndiv.trw .trr{row-gap:3px}")
# ===== v133 雑魚の経験値2倍 =====
R("if(d.boss&&d.exp>1)d.exp=Math.max(","if(!d.boss&&d.exp>1)d.exp=Math.round(d.exp*2);if(d.boss&&d.exp>1)d.exp=Math.max(")
# ===== v134 ボス用の技が前の次より弱くならないようにする =====
R("SK[l+t+q];S.m=+(S.m*x).toFixed(4)}\n","""SK[l+t+q];S.m=+(S.m*x).toFixed(4)}
/* v134 ボス用の技：①覚えたLv1から、前の次のボス用（最大）より強い ②最大で前の次の1.45倍以上（1秒あたり） ③レベルで伸びるのは残りの分 */
const BSL={},BSG=.0065;for(const j in JOBS)if(JOBS[j].tier>4){const k=JOBS[j].skills.find(k=>SK[k].bs);if(k)BSL[j]=k}
for(let t=5;t<=10;t++)for(const j in BSL){if(JOBS[j].tier!==t)continue;const s=SK[BSL[j]],T=x=>x.m*(x.hits||1)*(x.mh||1)*(1+(x.gr||.06)*(x.max-1));let v=T(s);const o=SK[BSL[JOBS[j].from]];if(o)v=Math.max(v,T(o)/o.cd*s.cd*1.45);if(t===7)v*={rei:1.3,mugen:1.12,kikai:1.1,seijo:1.1,gek:1.08,gin:1.1,serei:1.08}[j.slice(0,-1)]||1;s.gr=BSG;s.m=+(v/((s.hits||1)*(s.mh||1)*(1+BSG*(s.max-1)))).toFixed(5)}
/* 前の次のボス用の技に付けたコアは、上の次のボス用の技にも効く */
for(let t=6;t<=10;t++)for(const j in BSL)if(JOBS[j].tier===t){const a=BSL[JOBS[j].from],b=BSL[j];if(a&&UPM[a])UPM[b]=[...new Set([...(UPM[b]||[]),...UPM[a]])]}
""")
R("...(lv>=sk.max?['再使用 -10%（奥義は除く）']:[])];","...(lv>=sk.max?['再使用 -10%（奥義は除く）']:[]),...(sk.up.some(k=>SK[k].bs)?['上の次のボス用の技にも効く']:[])];")
# ===== v135 コアを「前の技の強化」とわかるように =====
R("s.up?'コア':s.t==='pas'?'パッシブ'","s.up?'自動で効く':s.t==='pas'?'パッシブ'")
R("  return`<div class=\"skc\">${ic}<div class=\"tx\">","  const hd=s.up&&id===J.skills.find(k=>SK[k].up)?'<div class=\"skup\"><b>前の技の強化</b><small>前の次で覚えた技が強くなります。キーに置かなくても、覚えるだけで効きます。</small></div>':'';\n  return`${hd}<div class=\"skc${s.up?' up':''}\">${ic}<div class=\"tx\">")
R("div.trw .trr{row-gap:3px}",".skup{grid-column:1/-1;margin:5px 0 0;padding:3px 8px;border-left:4px solid #ffd24a;color:#ffe9a8;line-height:1.35}.skup b{margin-right:8px}.skup small{color:#d8e4f0!important}.skc.up .nm{white-space:normal!important;height:auto!important;line-height:1.25!important;font-size:11px!important;background:linear-gradient(#8a7a5a,#5e5038)!important}\ndiv.trw .trr{row-gap:3px}")
# ===== v136 コアは「今使う技」を強くする =====
R("const UPM={};","""/* 6次からのコア：a=ボス用の技すべて b=狩り用の技すべて c=攻撃力 u=奥義すべて r=ほかの技すべて。前の次も、今の次も、これから覚える次の技も強くなる */
for(const j in JOBS){const J=JOBS[j];if(J.tier<6)continue;const line=Object.keys(JOBS).filter(q=>lineage(q).includes(j)||lineage(j).includes(q)),all=[...new Set(line.flatMap(q=>JOBS[q].skills))].filter(k=>SK[k].m),mg=lineage(j).includes('mage')||J.magbow;
 for(const k of J.skills){const S=SK[k];if(!S.up)continue;const q=k[3];S.uk=q;const t='1レベルごとに威力 +1%。Lv.30で再使用 -10%。';
  if(q==='a'){S.name='強化：ボス用の技';S.up=all.filter(x=>SK[x].bs);S.tip='ボス用の技が、すべて強くなる。この次で覚えた新しい技にも、これから覚える技にも効く。'+t}
  else if(q==='b'){S.name='強化：狩り用の技';S.up=all.filter(x=>SK[x].ar);S.tip='狩り用の技が、すべて強くなる。この次で覚えた新しい技にも、これから覚える技にも効く。1レベルごとに威力 +1%。Lv.15で当たる数 +2・範囲 +3%。Lv.30で再使用 -10%。'}
  else if(q==='u'){S.name='強化：奥義';S.up=all.filter(x=>SK[x].ult);S.tip='奥義が、すべて強くなる。この次で覚えた奥義にも、これから覚える奥義にも効く。1レベルごとに威力 +1%。'}
  else if(q==='c'){S.name='強化：攻撃力';delete S.up;S.p={[mg?'magP':'atkP']:.002};S.tip=(mg?'魔法':'物理')+'攻撃が、いつも上がる。どの技にも効く。'}
  else{S.name='強化：移動技・召喚・昔の技';S.up=all.filter(x=>!SK[x].bs&&!SK[x].ar&&!SK[x].ult);S.tip='移動技・召喚・4次までの技が強くなる。'+t}}}
const UPM={};""")
R("if(sk.up)return[`威力 +${f1(lv*UPV*100)}%`,...(lv>=15?['当たる数 +2・範囲 +3%']:[]),...(lv>=sk.max?['再使用 -10%（奥義は除く）']:[]),...(sk.up.some(k=>SK[k].bs)?['上の次のボス用の技にも効く']:[])];","if(sk.up)return[`威力 +${f1(lv*UPV*100)}%`,...(lv>=15&&/[br]/.test(sk.uk)?['当たる数 +2・範囲 +3%']:[]),...(lv>=sk.max&&sk.uk!=='u'?['再使用 -10%']:[])];")
R("const hd=s.up&&id===J.skills.find(k=>SK[k].up)?","const hd=s.uk&&id===J.skills.find(k=>SK[k].uk)?")
R("<b>前の技の強化</b><small>前の次で覚えた技が強くなります。キーに置かなくても、覚えるだけで効きます。</small>","<b>技の強化</b><small>上にある新しい技も、前に覚えた技も強くなります。キーに置かなくても、覚えるだけで効きます。</small>")
R("${s.up?' up':''}\">${ic}","${s.uk?' up':''}\">${ic}");R("s.up?'自動で効く'","s.uk?'自動で効く'")
# 狩り用の技も、覚えたLv1から前の次（最大）より強く
R("const isLine=j=>lineage(P.job).includes(j);","for(const j in JOBS)if(JOBS[j].tier>5)for(const k of JOBS[j].skills){const s=SK[k];if(!s.ar||s.ult)continue;const v=s.m*(1+(s.gr||.06)*(s.max-1));s.gr=BSG;s.m=+(v/(1+BSG*(s.max-1))).toFixed(5)}\nconst isLine=j=>lineage(P.job).includes(j);")
# ===== v137 召喚士の契約獣 =====
import json as _j2
R(F('jobs7.js'),F('jobs7.js')) if 0 else None
R("for(const j in JOBS){const J=JOBS[j];if(J.tier<6)continue;const line=",F('beasts137.js')+"for(const j in JOBS){const J=JOBS[j];if(J.tier<6)continue;const line=")
R("if(q==='a'){S.name='強化：ボス用の技';S.up=all.filter(x=>SK[x].bs);","if(q==='a'){const kb=all.some(x=>SK[x].kb);S.name=kb?'強化：ボス用の技・契約獣':'強化：ボス用の技';S.up=all.filter(x=>SK[x].bs||SK[x].kb);")
R("S.up=all.filter(x=>!SK[x].bs&&!SK[x].ar&&!SK[x].ult);","S.up=all.filter(x=>!SK[x].bs&&!SK[x].ar&&!SK[x].ult&&!SK[x].kb);")
R("else if(s.t==='summon')addSummon(id,sk,lv,p.x,p.y,p.dir);","else if(s.t==='summon'){if(sk.kb)callBeasts(p.x,p.y,p.dir);else addSummon(id,sk,lv,p.x,p.y,p.dir)}")
R("if(sk.t==='summon')addSummon(id,sk,1,x,y,dir,o);","if(sk.t==='summon'){if(sk.kb)callBeasts(x,y,dir,o);else addSummon(id,sk,1,x,y,dir,o)}")
R("SUMI.src='images/dot/summ5.webp'","SUMI.src='images/dot/summ10.webp'")
R("sm_titan:[604,0,127,148]}","sm_titan:[604,0,127,148],"+_j2.dumps(_j2.load(open('/tmp/sq.json')))[1:-1]+"}")
R("if(!s.sk.fix){const tx=w.x-w.dir*(({sm_dragon:104,sm_raijuu:88,sm_titan:84}[s.sk.beast]||66)+s.n*58),ty=w.y-(fly?62+Math.sin(s.t*2.4)*8:0);","if(!s.sk.fix){const kp=KPOS[s.sk.beast],nk=kp?Math.min(1,.55+.05*SUMS.filter(q=>q.o===s.o&&KBST[q.id]).length):1,tx=w.x-w.dir*(kp?kp[0]*nk:({sm_titan:84}[s.sk.beast]||66)+s.n*58),ty=w.y-(fly?(kp?kp[1]:62)+Math.sin(s.t*2.4+(kp?kp[0]:0))*8:0);")
R("   else if(b==='sm_titan')C.ln(","   else if(b==='sm_fawn')C.ln(s.x,Y,m.x,my,'#c8f0a0',14,i*.03,.26).b(m.x,my,36,'#d8ffb0',.08+i*.03,8);\n   else if(b==='sm_pegasus')C.fall({x:m.x,y:m.y},(X,Yy,a)=>{glow(X,Yy,26,'#d8ecff',.9);cx.save();cx.translate(X,Yy);cx.rotate(a);cx.fillStyle='#ffffff';cx.beginPath();cx.ellipse(0,0,20,6,0,0,7);cx.fill();cx.restore()},{dl:i*.03,h:240,dx:-70,hit:v=>C.b(m.x,my,50,'#c8e0ff',v,9)});\n   else if(b==='sm_seiryudragon')C.pil(m.x,m.y,46,240,'#5ad8e0',i*.03,.4).b(m.x,my,54,'#a8fff4',.08+i*.03,10);\n   else if(b==='sm_griffonbird')C.a(i*.03,.28,k=>DR.swoosh(m.x,my,64,.4,s.dir,k,'#d8c0ff',1.3)).b(m.x,my,50,'#ffe8b0',.08+i*.03,10);\n   else if(b==='sm_leo')C.bol(m.x,m.y,300,'#ffe89a',i*.02).b(m.x,my,64,'#ffd86a',.04+i*.02,11);\n   else if(b==='sm_titan')C.ln(")
R("sm_raijuu:'bolt',sm_titan:'hammer'}[b],.4,","sm_raijuu:'bolt',sm_titan:'hammer',sm_fawn:'ping',sm_pegasus:'holy',sm_seiryudragon:'ice',sm_griffonbird:'slash2',sm_leo:'zap'}[b],SUMS.length>5?.22:.4,")
# 獣が多い時は、当たる回数をまとめて軽くする（合計の威力は同じ）
R("if(!s.o){const q=sumPow(s),n=q.hits||1;","if(!s.o){const q=sumPow(s);let n=q.hits||1;if(KBST[s.id]&&SUMS.length>3){const c=Math.max(1,Math.ceil(n/3));q.m*=n/c;q.hits=n=c}")
R("['sm_titan',110,140,'humanoid'],","['sm_titan',110,140,'humanoid'],['sm_fawn',48,60,'beast'],['sm_pegasus',130,110,'beast'],['sm_seiryudragon',130,110,'beast'],['sm_griffonbird',130,104,'bug'],['sm_leo',140,120,'beast'],")
R("t==='sm_raijuu'||t==='sm_titan'){","t==='sm_raijuu'||t==='sm_titan'||t==='sm_fawn'||t==='sm_pegasus'||t==='sm_leo'){")
# 前から召喚士だった人にも、子鹿を配る
R("function fixSp(){","function fixSp(){for(const j of lineage(P.job))for(const k of JOBS[j].skills)if(SK[k].free&&!P.sk[k])P.sk[k]=1;\n") if s.count("function fixSp(){")==1 else R("const fixSp=()=>{","const fixSp=()=>{for(const j of lineage(P.job))for(const k of JOBS[j].skills)if(SK[k].free&&!P.sk[k])P.sk[k]=1;\n")
R("sumDraw(s.sk.beast,1,s.lunge>0","sumDraw(s.sk.beast,KPOS[s.sk.beast]&&SUMS.filter(q=>q.o===s.o).length>5?.78:1,s.lunge>0")
# ===== v138 職業どうしの強さをそろえる =====
# 1人で60秒たたいた時の平均から±7%（5次からは±6%、盾の人は固いので-8%まで）に入るように、職業ごとの技の威力にかける。計算は audit の solve
BALJ={"spiritarcher":1.116,"valkyrie":0.988,"shoukan":0.95,"karakuri":1.046,"makyu":1.12,"shinra":1.016,"keiyakusha":0.985,"seiten":1.013,"tenjun":1.019,"tenkyu":0.965,"gyoukou":1.025,"hasha":0.981,"tokoyami":0.937,"kiseki":1.08,"shinju":1.057,"soushin":0.989,"tenjou":1.03,"gyousei":0.983,"tenkyuushin":0.917,"meiya":0.901,"reiou":1.066,"mugenou":1.071,"mukyoku":0.952,"kongen":0.948,"tenjin":0.963,"shinigami":0.88,"kikai7":1.016,"muk7":0.885,"serei7":1.03,"shi7":0.82,"rei8":0.933,"kikai8":1.044,"seijo8":1.012,"ten8":0.87,"shi8":0.9,"rei9":0.979,"kikai9":1.019,"muk9":0.9,"shi9":0.84,"muk8":0.97,"ten7":0.94,"ten9":0.97}
# 威力を下げると「前の次より必ず強く」にふれる職は、再使用の時間でそろえる
BALC={'shoukan':1.45,'tenkyu':1.16}
R("const isLine=j=>lineage(P.job).includes(j);","/* v138 職業どうしの強さをそろえる（技の威力にかける） */\nconst BALJ="+_j2.dumps(BALJ,separators=(',',':'))+";for(const j in BALJ)for(const k of JOBS[j].skills)if(SK[k].m)SK[k].m=+(SK[k].m*BALJ[j]).toFixed(5);const BALC="+_j2.dumps(BALC,separators=(',',':'))+";for(const j in BALC)for(const k of JOBS[j].skills){const s=SK[k];if(!s.m)continue;if(s.kb)s.m=+(s.m*.6).toFixed(5);else if(!s.ult)s.cd=+(s.cd*BALC[j]).toFixed(3)}\nconst isLine=j=>lineage(P.job).includes(j);")
# ===== v139 Lv400の壁をなだらかに・ボスの白い光をおさえる =====
# 400で急に変わっていた 経験値(1/4)・攻撃(1.7倍)・HP(hp9.json の mob の最初の2点) を、400→500で少しずつ変える
R("d.atk=Math.round(d.atk*1.7)}d.exp=Math.round(d.exp*.25)}}","d.atk=Math.round(d.atk*(1+.7*Math.min(1,(d.lv-400)/100)))}d.exp=Math.round(d.exp*Math.pow(.25,Math.min(1,(d.lv-400)/100)))}}")
R("cx.globalAlpha=al*Math.min(.9,m.hitT/.18*.9);body(1);","cx.globalAlpha=al*(m.d.boss?.16:.9)*Math.min(1,m.hitT/.18);body(1);")
# ===== v140 Lv400からの倒す数を減らす =====
# 雑魚の経験値だけ、500以降の 1/4 を 1/2 にする（ボスはそのまま）
R("d.exp=Math.round(d.exp*Math.pow(.25,Math.min(1,(d.lv-400)/100)))}}","d.exp=Math.round(d.exp*Math.pow(d.boss?.25:.5,Math.min(1,(d.lv-400)/100)))}}")
# --- マクロのおまかせ（mac140.js）
R("function macSet(n,k,id){",F('mac140.js')+"function macSet(n,k,id){")
R("(p.cd[id]||0)>0||p.mp<Math.round((s.mp||0)*(1+.01*(lv-1)))){mcR.i++;continue}\n  if(p.pull","(p.cd[id]||0)>0||macOn(s)||p.mp<Math.round((s.mp||0)*(1+.01*(lv-1)))){mcR.i++;continue}\n  if(p.pull")
R(" <p style=\"margin:6px 0 0\"><small>スキル窓の技を、"," <div style=\"display:flex;gap:8px;flex-wrap:wrap;margin:8px 0 2px\"><button class=\"chip\" id=\"machunt\" style=\"font-weight:800;padding:6px 14px\">狩り用におまかせ</button><button class=\"chip\" id=\"macboss\" style=\"font-weight:800;padding:6px 14px\">ボス用におまかせ</button></div>\n <p style=\"margin:6px 0 0\"><small>「おまかせ」は、覚えている技から強いものを選んで、空いているマクロにならべます。キーを押し続けるだけで、次々に技が出ます。続いている召喚と強化は、切れるころに出し直します。</small></p>\n <p style=\"margin:6px 0 0\"><small>スキル窓の技を、")
R("$('macclr').addEventListener(","$('machunt').addEventListener('click',()=>macAuto('h'));$('macboss').addEventListener('click',()=>macAuto('b'));$('macclr').addEventListener(")
# ===== v141 ログイン画面とキャラクター選択（login141.*・slots141.html） =====
def _cut(a,b,t):
    global s
    i=s.index(a);j=s.index(b,i);assert s.count(a)==1;s=s[:i]+t+s[j:]
_cut('<div class="scr on" id="scrT">','<div class="scr" id="scrC">',F('login141.html').rstrip('\n')+'\n ')
_cut('<div class="scr" id="scrS">','<div class="scr" id="scrK">',F('slots141.html').rstrip('\n')+'\n ')
_i=s.index('<div id="ttl">');s=s[:_i]+'<style>\n'+F('login141.css')+'</style>\n'+s[_i:]
_cut('function renderSlots(){','let delArm=0;',F('login141.js'))
R("function startTitle(){if(!$('scrT').classList.contains('on'))return;ac();","function startTitle(f){if(!$('scrT').classList.contains('on'))return;if(f!==1&&!lgOk())return;ac();")
R("filter(Boolean).slice(0,6);CH.list.forEach","filter(Boolean).slice(0,24);CH.list.forEach")
R("Array.isArray(d&&d.list)?d.list.slice(0,6):[]","Array.isArray(d&&d.list)?d.list.slice(0,SLOT_N):[]")
R("room=6-CH.list.length","room=SLOT_N-CH.list.length");R("キャラがいっぱいです（6人まで）","キャラがいっぱいです（24人まで）");R("キャラは全部で6人まで","キャラは全部で24人まで")
R("if(CH.list.length>=6){toast('キャラは6人までです')","if(CH.list.length>=SLOT_N){toast('キャラは24人までです')")
R("const L=d.list.slice(0,6).map(c=>{if(!okChar(c))","const L=d.list.slice(0,SLOT_N).map(c=>{if(!okChar(c))")
R("function clDraw(){\n","function clDraw(){\n lgDraw();\n")
R("try{CL.u=await window.CLOUD.user()}catch(e){}clDraw();","const lt=setTimeout(()=>{CL.rd=1;clDraw()},7000);try{CL.u=await window.CLOUD.user()}catch(e){}clearTimeout(lt);CL.rd=1;clDraw();")
R("function drawTitleBG(t){const im=bgImg('_title')","function drawTitleBG(t){const im=bgImg($('scrS').classList.contains('on')?'skygarden':'_title')")
# ===== v142 巻物の背景・バージョン・パッチノート（patch142.js・scroll142.css） =====
R(F('login141.css'),F('login141.css')+F('scroll142.css'))
R("let selSlot=0;",F('patch142.js')+"let selSlot=0;")
R("bgImg($('scrS').classList.contains('on')?'skygarden':'_title')","bgImg('_scroll')")
R("cx.imageSmoothingEnabled=false;cx.drawImage(im,-(w-W)*(W<H?.2:.5),-(h-H)*.6,w,h);","cx.imageSmoothingEnabled=true;cx.imageSmoothingQuality='high';cx.drawImage(im,-(w-W)*.5,-(h-H)*.5,w,h);")
# ===== v144 「落とす」→「Gを落とす」 =====
R('id="gdrop" style="padding:2px 8px;font-size:12px">落とす</button>','id="gdrop" style="padding:2px 8px;font-size:12px;white-space:nowrap">Gを落とす</button>')
R("askNum('落とすお金',","askNum('落とすG',")
# ===== v145 チャンネルを自動で決める（autoch145.js） =====
R("function renderCh(){",F('autoch145.js')+"function renderCh(){")
R("if(f!==1&&!lgOk())return;ac();bgm('title');scr('C')}","if(f!==1&&!lgOk())return;ac();bgm('title');chAuto();scr('S')}")
R("{myCh=+b.dataset.ch;scr('S')}","{myCh=+b.dataset.ch;chMan=true;scr('S')}")
R("function enterGame(){const c=CH.list[selSlot];if(!c)return;if(CL.syn){toast('クラウドを確認しています。少し待ってください');return}","function enterGame(){const c=CH.list[selSlot];if(!c)return;if(CL.syn){toast('クラウドを確認しています。少し待ってください');return}chAuto();")
R("if(!playing&&$('scrC').classList.contains('on'))renderCh()}","if(!playing&&$('scrC').classList.contains('on'))renderCh();if(!playing&&$('scrS').classList.contains('on')){chAuto();$('chlab').textContent='チャンネル '+myCh}}")
R('<div id="chs"></div>\n  <div class="tb"><button class="sub" data-back="T">','<div id="chs"></div>\n  <div class="tb"><button class="sub" data-back="S">')
R("width:${Math.min(100,c*10)}%","width:${Math.min(100,c/CH_FULL*100)}%");R("lv=Math.min(100,c*10)","lv=Math.min(100,c/CH_FULL*100)")
# ===== v146 街の見た目・ホバー音・マクロにバフを入れない（town146.js） =====
R("/* ----- 家 ----- */",F('town146.js')+"/* ----- 家 ----- */")
R("const ground=dcvs(gw,gh+12,1,()=>{","const ground=twOn()?twGround(gw,gh):dcvs(gw,gh+12,1,()=>{")
R("return TER={id:mapId,ground,plats,deco:decoList(s)}}","return TER={id:mapId,ground,plats,deco:twOn()?twDeco():decoList(s)}}")
R(" if(M.houses)M.houses.forEach((h,i)=>{"," if(twOn()){for(const[x,k]of twHouses())if(x>x0-220&&x<x1+220)twDraw(k,x,M.ground+3);for(const o of T.deco)if(TWP[o.k]&&o.x>x0-160&&o.x<x1+160)twDraw(o.k,o.x,o.y,o.s)}\n else if(M.houses)M.houses.forEach((h,i)=>{")
R(" for(const o of T.deco)if(o.x>x0&&o.x<x1){const c=decoCv(o)"," for(const o of T.deco)if(!TWP[o.k]&&o.x>x0&&o.x<x1){const c=decoCv(o)")
R("typeof id==='string'&&SK[id]&&SK[id].t!=='pas'?id:null}));","typeof id==='string'&&SK[id]&&!/^(pas|pbuff|buff)$/.test(SK[id].t)?id:null}));")
R("function macSet(n,k,id){if(!SK[id]||SK[id].t==='pas'){toast('パッシブは入れられません');return}","function macSet(n,k,id){if(macNg(id)){toast(SK[id]&&SK[id].t!=='pas'?'バフの技はマクロに入れられません':'パッシブは入れられません');return}")
R("続いている召喚と強化は、切れるころに出し直します。","続いている召喚は、切れるころに出し直します。バフの技は入れられません。")
_i=s.index("/* 使えない技（再使用待ち・MP不足・覚えていない）は飛ばす。押し続けると");_j=s.index("function macPick(kind){",_i);_k=s.rindex("/* マクロに入れられない技",_i,_j);s=s[:_i]+F('mactick146.js')+s[_k:]
R("キーを押すと左上から順番に出て、押し続けるとくり返します。","キーを押すと、入っている技が一斉に出ます。押し続けると、使えるようになった技から次々に出ます。")

# ===== v147 転職の電球・ふちどり・いろいろな地形 =====
R('<div id="trbar"></div>','<div id="trbar"></div>\n'+F('job147.html').rstrip('\n'))
R(" trw:{id:'wtrial',"," jobw:{id:'wjob',t:'転職',x:.5,y:.04,r:()=>renderJob()},\n trw:{id:'wtrial',")
R("let selSlot=0;",F('job147.js')+"let selSlot=0;")
R(" questButtons(n,bs);\n"," if(!n.rm)questButtons(n,bs);\n")
R("hudReset();toast('体験を終わりました')}","hudReset();toast('体験を終わりました');if(jbBack){jbBack=0;if(jbCan())jbShow()}}")
R(" cx.drawImage(s,-OX,-OY,W,H);\n"," if(OLW)cx.drawImage(olCv(s,OLW),-OX,-OY,W,H);\n cx.drawImage(s,-OX,-OY,W,H);\n")
R("fxMe:1,fxOther:.6};","fxMe:1,fxOther:.6,ol:1,olMe:'#4ae05a',olNpc:'#ffffff',olOt:'#3f9bff'};")
R("function drawNpc(n){\n drawChibi(n.x,n.y,n.dir,'stand',0,n,1,'npc_'+n.id);","function drawNpc(n){\n olSet('olNpc');drawChibi(n.x,n.y,n.dir,'stand',0,n,1,'npc_'+n.id);olSet('');")
R("  for(const o of others.values())if(o.m===mapId){cnt++;if(!OPT.others)continue;","  olSet('olOt');for(const o of others.values())if(o.m===mapId){cnt++;if(!OPT.others)continue;")
R("  const blink=P.inv>0&&Math.floor(P.inv*14)%2;\n","  olSet('');const blink=P.inv>0&&Math.floor(P.inv*14)%2;\n")
R("  if(P.pose==='sit'&&P.chair)CHR.draw(P.chair,P.x","  olSet('olMe');if(P.pose==='sit'&&P.chair)CHR.draw(P.chair,P.x")
R("blink?.45:1,'ch_'+P.job);if(PET.on&&pbk)","blink?.45:1,'ch_'+P.job);olSet('');if(PET.on&&pbk)")
R("  <div><b>タッチ操作のボタン</b>","  <div><b>人のふちどり</b>${chk('ol','ふちどりを付ける')}<div style=\"display:flex;gap:14px;flex-wrap:wrap;align-items:center;margin-top:4px\">${[['olMe','自分'],['olNpc','NPC'],['olOt','ほかの人']].map(([k,n])=>`<label style=\"display:flex;gap:6px;align-items:center\">${n}<input type=\"color\" data-olc=\"${k}\" value=\"${o[k]}\" style=\"width:44px;height:30px;padding:2px;border-radius:7px;cursor:pointer\"></label>`).join('')}<button class=\"chip\" id=\"olrs\">最初の色に戻す</button></div></div>\n  <div><b>タッチ操作のボタン</b>")
R(" $('vpos').addEventListener('click',()=>{"," w.querySelectorAll('[data-olc]').forEach(b=>b.addEventListener('input',()=>{OPT[b.dataset.olc]=b.value;saveOpt()}));$('olrs').addEventListener('click',()=>{Object.assign(OPT,OLD);saveOpt();renderOpt()});\n $('vpos').addEventListener('click',()=>{")
R("function drawChibi(x,y,dir,pose,walkT,lk,alpha,imgKey){",F('olin147.js')+"function drawChibi(x,y,dir,pose,walkT,lk,alpha,imgKey){")
R("/* ===== クエスト ===== */\n",F('terr147.js')+"/* ===== クエスト ===== */\n")
R("function surf(pi){\n","function surf(pi){\n if(pi<=-10&&M.gs){const q=M.gs[-10-pi]||M.gs[0];return{x0:q[0],x1:q[1],y:M.ground}}\n")
R("if(pi===-3)return{x0:260,x1:M.w*.45,","if(pi===-3)return{x0:260,x1:M.g3||M.w*.45,")
R("function enterMap(id,x){\n","function enterMap(id,x){\n const fromM=mapId;\n")
R(" P.x=x;P.y=M.ground;P.vx=P.vy=0;P.rope=null;"," x=Math.max(20,Math.min(M.w-20,x));P.x=x;P.y=ptY(fromM,x);P.vx=P.vy=0;P.rope=null;")
R("for(const pt of M.portals)if(Math.abs(p.x-pt.x)<72){if(M.bossRoom)","for(const pt of M.portals)if(Math.abs(p.x-pt.x)<72&&Math.abs(p.y-(pt.y||M.ground))<30){if(M.bossRoom)")
R("if(pt.x>x0-60&&pt.x<x1+60){const y=M.ground-8;","if(pt.x>x0-60&&pt.x<x1+60){const y=(pt.y||M.ground)-8;")
R("if(Math.abs(P.x-pt.x)<72)label('↑で移動'","if(Math.abs(P.x-pt.x)<72&&Math.abs(P.y-y)<40)label('↑で移動'")
R("const px=pt.x*sx,py=M.ground*sy-5;","const px=pt.x*sx,py=(pt.y||M.ground)*sy-5;")
R("Math.min(110,230*M.h/M.w*1.6)","Math.min(M.h>1500?150:110,230*M.h/M.w*1.6)")
R(" for(const o of T.deco)if(!TWP[o.k]&&o.x>x0&&o.x<x1){"," terrBack(x0,x1);\n for(const o of T.deco)if(!TWP[o.k]&&o.x>x0&&o.x<x1){")

# --- v147 続き：転職は全分岐を出す・道具屋・ボスの目印・美容室・ペット
R("function offersOf(n){return","function offersOf(n){if(n.rm)return Object.entries(JOBS).filter(([id,j])=>j.from===P.job);return")
R("trSel=(o.find(([id,j])=>j.from===P.job)||o[0])[0];openWin('trw');renderTrial()});bs.append(tb)}","trSel=(o.find(([id,j])=>j.from===P.job)||o[0])[0];if(n.rm)jbBack=1;openWin('trw');renderTrial()});bs.append(tb)}")
R("{id:'q2',npc:'shop',lv:2,","{id:'q2',npc:'astral',lv:2,")
R("say:'回復薬の材料に「若葉のかけら」がほしいの！ 10個持ってきてくれたら、マナポーションをおまけするよ。',done:'わぁ、ありがとう！ これで薬が作れる！'","say:'道具屋のルルが、薬の材料に「若葉のかけら」をほしがってる。……10個、集めてきて。わたしから渡しておく。',done:'うん、10個ある。……これ、ルルからのお礼。マナポーション。'")
R(" nameTag(n.name,n.x,n.y,false,n.role);\n"," nameTag(n.name,n.x,n.y,false,n.role);bossTag(n);\n")
R("function drawNpc(n){\n","""/* ボス戦の案内人の頭の上の札 */
function bossTag(n){const r=roomOfGate(n.id);if(!r)return;const b=MOBS[BROOMS[r].boss],near=Math.abs(P.x-n.x)<60,q=!near&&(npcQuestMark(n.id)||canPromote(n)),y=n.y-(near?118:q?142:100)+Math.sin(performance.now()/420)*2,t=b.name+' Lv.'+b.lv;
 cx.save();cx.textAlign='center';cx.font='900 14px "M PLUS Rounded 1c"';const w=Math.max(cx.measureText('⚔ ボス戦').width,(cx.font='800 12px "M PLUS Rounded 1c"',cx.measureText(t).width))+22;
 cx.fillStyle='rgba(120,14,30,.94)';cx.strokeStyle='#ffd87a';cx.lineWidth=2;rr(n.x-w/2,y-40,w,38,8);cx.fill();cx.stroke();cx.beginPath();cx.moveTo(n.x-6,y-2);cx.lineTo(n.x,y+6);cx.lineTo(n.x+6,y-2);cx.fillStyle='#ffd87a';cx.fill();
 cx.font='900 14px "M PLUS Rounded 1c"';cx.fillStyle='#ffe9a0';cx.fillText('⚔ ボス戦',n.x,y-24);cx.font='800 12px "M PLUS Rounded 1c"';cx.fillStyle='#fff';cx.fillText(t,n.x,y-9);cx.restore()}
function drawNpc(n){
""")
R("for(const n of npcs){const nx=n.x*sx,ny=n.y*sy-4,","for(const n of npcs){if(roomOfGate(n.id)){const X=n.x*sx,Y=n.y*sy-6;x.save();x.translate(X,Y);x.rotate(.785);x.fillStyle='#ff4a4a';x.strokeStyle='#fff';x.lineWidth=1.4;x.fillRect(-4,-4,8,8);x.strokeRect(-4,-4,8,8);x.restore();continue}const nx=n.x*sx,ny=n.y*sy-4,")
R('background:#5ad0ff;border-radius:2px"></i>ポータル</div>','background:#5ad0ff;border-radius:2px"></i>ポータル<i style="background:#ff4a4a;border-radius:1px;transform:rotate(45deg)"></i>ボス</div>')
R("const wmTypes=id=>","/* その場所で戦えるボス：[名前, Lv, 案内人（いる時だけ）] */\nconst wmBoss=id=>[...new Set((MAPS[id].spawns||[]).map(s=>s[0]))].filter(t=>MOBS[t]&&MOBS[t].boss).map(t=>[MOBS[t].name,MOBS[t].lv,'']).concat((MAPS[id].npcs||[]).map(n=>[n[0],roomOfGate(n[0])]).filter(x=>x[1]).map(([n,r])=>[MOBS[BROOMS[r].boss].name,MOBS[BROOMS[r].boss].lv,NPCL[n].name]));\nconst wmTypes=id=>")
R("const t=(rd?'<b class=\"q\">？</b>'","const t=(wmBoss(m).length?'<b class=\"bo\">⚔</b>':'')+(rd?'<b class=\"q\">？</b>'")
R("ボス部屋 <i class=\"fd fit\">","ボス部屋 <b class=\"bo\">⚔</b>ボスと戦える <i class=\"fd fit\">")
R(".wmd b.q,.wmk b.q{",".wmd b.bo,.wmk b.bo{background:#c81e34;color:#fff;border-radius:4px;font-size:11px;padding:0 3px;line-height:15px;border:1px solid #ffd87a}.wmbo{margin:6px 0;padding:6px 9px;border-radius:8px;background:#7a1424;border:1px solid #ffd87a;color:#fff;font-size:12.5px;line-height:1.5}.wmbo b{color:#ffe9a0}.wmd b.q,.wmk b.q{")
R(" ${ts.length?`<div class=\"wmm\">"," ${wmBoss(id).length?`<div class=\"wmbo\"><b>⚔ ここで戦えるボス</b>${wmBoss(id).map(b=>`<br>${esc(b[0])}（Lv.${b[1]}）${M.bossRoom?'':b[2]?`<small>　${esc(b[2])}に話しかける</small>`:'<small>　マップの中にいる</small>'}`).join('')}</div>`:''}\n ${ts.length?`<div class=\"wmm\">")
# 美容室
R("const CLOTHS=['#9e2336'",F('salon147.js')+"const CLOTHS=['#9e2336'")
R("/* ---- 顔：0.75単位のドットで置く ---- */",F('hair147.js')+"/* ---- 顔：0.75単位のドットで置く ---- */")
R("const IRC=['#6a6470','#7a5a48','#a03a4a','#7a6c8c','#4a74c0','#c08a2a','#3a8a9a','#b0589c'];","const IRC=['#6a6470','#7a5a48','#a03a4a','#7a6c8c','#4a74c0','#c08a2a','#3a8a9a','#b0589c','#e0487a','#e0a020','#3a86d8','#3a9a6a','#7a78a0','#4a9ad0','#8a4ab0','#c0605a'];")
R(" if(o.bl||fc===3&&o.bl){"," const F0=fc;if(fc===10&&s>0){ir='#d8a020'}if(fc===11&&s>0&&!o.bl)fc=1;else if(fc>7)fc=[4,7,0,0,0,7,6,1][fc-8];const I3=mix(ir,'#ffffff',.5);\n if(o.bl||fc===3&&o.bl){")
R("function eye(x,y,s,fc,ir,o){const K='#1c1218',","function eye(x,y,s,fc,ir,o){if(fc===10&&s>0)ir='#d8a020';const K='#1c1218',")
R(" const F0=fc;if(fc===10&&s>0){ir='#d8a020'}if("," const F0=fc;if(")
R("=[4,7,0,0,0,7,6,1][fc-8];const I3=mix(ir,'#ffffff',.5);","=[4,7,0,0,0,7,6,0][fc-8];")
R("q(1,6,4,1,'rgba(180,110,90,.28)')}","q(1,6,4,1,'rgba(180,110,90,.28)');\n if(F0===8){q(1,2,4,3,ir);q(1,2,2,1,'#ffd0e0');q(3,2,1,1,'#fff');q(4,2,1,1,'#ffd0e0');q(1,3,4,1,'#ffb0cc');q(2,4,2,1,'#ffb0cc')}\n else if(F0===9){q(1,2,4,3,ir);q(2,1,2,4,'#fff6b0');q(1,2,4,2,'#fff6b0');q(2,2,2,1,'#fff')}\n else if(F0===12){q(0,-1,7,1,'rgba(200,130,100,.45)');q(0,0,7,2,K);q(0,1,7,1,'rgba(60,34,40,1)')}\n else if(F0===13){q(1,5,4,1,'#c8ecff');q(0,4,1,2,'#e8f8ff');q(6,5,1,2,'#8ad4ff');q(6,6,1,1,'#fff')}\n else if(F0===14&&s>0){q(5,7,1,1,K)}if(F0===14){q(7,-1,1,1,K);q(6,-1,1,1,K)}}")
R(" const m='#b04a44';if(o.atk)"," if(fc===15){px(-10,y+7,6,3,'rgba(255,96,96,.42)');px(12,y+7,5,3,'rgba(255,96,96,.42)');for(const a of[-9,-7,13,15])px(a,y+7,1,2,'rgba(214,60,70,.6)')}\n const m='#b04a44';if(o.atk)")
R("else if(fc===1||fc===7){px(1,y+9,1,1,m);","else if(fc===12){px(2,y+10,4,1,m)}else if(fc===13||fc===15){px(2,y+10,1,1,m);px(3,y+9,2,1,m);px(5,y+10,1,1,m)}else if(fc===11){px(1,y+9,1,1,m);px(2,y+10,4,1,m);px(4,y+11,2,1,'#ff8a9a')}else if(fc===1||fc===7||fc===8||fc===9){px(1,y+9,1,1,m);")
R("sk=lk.skin||'#ffe4d0',c=lk.hair||'#6a4a34';\n","sk=lk.skin||'#ffe4d0',c=(lk.hair||'#6a4a34').slice(0,7);HT=(lk.hair||'').slice(7)||null;\n")
R("function flow(A,B,c,n,o={}){const wv=o.wv||0;const dk=o.dk||0,tip=o.tip,","let HT=null;\nfunction flow(A,B,c,n,o={}){const wv=o.wv||0;const dk=o.dk||0,tip=HT||o.tip,")
R("return tip&&t>.4?mix(q,tip,(t-.4)*.95):q}","return tip&&t>(HT?.25:.4)?mix(q,HT?t3(tip,l*.7):tip,HT?Math.min(1,(t-.25)*1.7):(t-.4)*.95):q}")
R("const e=Math.exp(-Math.pow((t-.43-(r-.5)*.12)/.1,2))*(o.flat?.12:x>10?.14:.34);return t3(c,b+e-(t<.12?.1:0)-(t>.86?.04:0))}","const e=Math.exp(-Math.pow((t-.43-(r-.5)*.12)/.1,2))*(o.flat?.12:x>10?.14:.34),l=b+e-(t<.12?.1:0)-(t>.86?.04:0),q=t3(c,l);return HT&&t>.6?mix(q,t3(HT,l),(t-.6)*1.5):q}")
R("if(!lk.ear&&hs!==1&&hs!==2&&hs!==8&&hs!==6)","if(!lk.ear&&!/^(1|2|6|8|12|16|19|21)$/.test(hs))")
R("X.stroke(p);if(hs!==11){","X.stroke(p);if(hs!==11&&hs!==18){")
R("if(/^(4|5|7)$/.test(hs))BK[hs](c,sw);else if(/^(2|8|9|10)$/.test(hs))","if(/^(4|5|7|13|14|15|20)$/.test(hs))BK[hs](c,sw);else if(/^(2|8|9|10|12|19|21)$/.test(hs))")
R("else if(hs===9)rbn(-15,-59,1.35,r)};","else if(hs===9)rbn(-15,-59,1.35,r);else if(hs===13||hs===20){rbn(-14,-63,1.05,r);rbn(14,-63,.95,r)}else if(hs===14&&!cl)rbn(-16.5,-13.5,.6,r);else if(hs===15)rbn(-12,-64,1.25,r);else if(hs===21)rbn(3,-68,.9,r)};")
R("swatches('swh',HAIRS,'hair')","swatches('swh',HAIRS.slice(0,HAIR0),'hair')")
R("const k=b.dataset.cyc,n=k==='hs'?HSTYLES.length:k==='cs'?WEARS.length:FACES.length;","const k=b.dataset.cyc,n=k==='hs'?HST0:k==='cs'?WEARS.length:FACE0;")
R("<b>${arr[L[k]]}</b><button data-c=\"${k}\" data-d=\"1\">▶</button></div>`;","<b>${arr[L[k]]}${k==='hs'&&L[k]>=HST0||k==='fc'&&L[k]>=FACE0?'<small style=\"display:block;color:#ffd24a;line-height:1.2\">★ 美容室だけ</small>':''}</b><button data-c=\"${k}\" data-d=\"1\">▶</button></div>`;")
R("data-v=\"${c}\" style=\"background:${c}\"","data-v=\"${c}\" style=\"background:${hairBg(c)}\"")
R("${sw('hair','髪の色',HAIRS)}","${sw('hair','髪の色',HAIRS.slice(0,HAIR0))}${sw('hair','★ 美容室だけの色',HAIRS.slice(HAIR0))}")
# ペットの値段
R("${s.owned.map(id=>`<div>${petIcon(id)}<div class=\"tx\"><b>${PETS[id].name}</b><small>${PETS[id].tip}</small></div>","${[...s.owned].sort((a,b)=>PETS[b].price-PETS[a].price).map(id=>`<div>${petIcon(id)}<div class=\"tx\"><b>${PETS[id].name}</b><small><b style=\"color:#ffe08a\">${PETS[id].price?'買値 '+PETS[id].price.toLocaleString()+' G':'はじめからいる'}</b></small><small>拾う範囲 ${PETS[id].range||150}${PETS[id].magnet?'・一度に何個も':''}</small><small>${PETS[id].tip}</small></div>")

# ===== v148 新しい3職（竜騎士・暗黒騎士・兵団）・戦乙女のヒット数・フィールドボス5分・お店の札 =====
R("globalThis.MO=MO;globalThis.mo=mo;",F('motif148.js')+"globalThis.MO=MO;globalThis.mo=mo;")
R("const isLine=j=>lineage(P.job).includes(j);",F('jobs148.js')+"const isLine=j=>lineage(P.job).includes(j);")
R("for(const k in SK7){const q=SK7[k],g=G7(q.t);",F('anim148.js')+"for(const k in SK7){const q=SK7[k],g=G7(q.t);")
R("for(const k in SK7){const q=SK7[k];D[k]=()=>{","for(const k in{...SK7,...SKM8}){const q=SK7[k]||SKM8[k];D[k]=()=>{")
R("/* 移動スキルの絵と音 */",F('wire148.js')+"/* 移動スキルの絵と音 */")
R(" if(k==='flash'||k==='multi'){ghost("," if(WIRE8[id]&&(k!=='multi'||i<8))wire8(C,x0,y0,x1,y1,d,c,i);\n if(k==='flash'||k==='multi'){ghost(")
R(" pushCast(id);skFx(sk.id,p.x,p.y,p.dir,s,0);"," pushCast(id);act8(p,id);skFx(sk.id,p.x,p.y,p.dir,s,0);")
R("if(doMove(id,{...s,mp,dur:sk.dur},lv))pushCast(id,q);return}","if(doMove(id,{...s,mp,dur:sk.dur},lv)){act8(p,id);pushCast(id,q)}return}")
R("if(!sk||!JOBS[o.job])return;","if(!sk||!JOBS[o.job])return;act8(o,id);")
R("else drawChibi(o.x,o.y,o.dir,o.pose,o.walkT,lookOf(o.job,o.look,o.ev),1,'ch_'+o.job);if(obk)","else draw8(o,()=>drawChibi(o.x,o.y,o.dir,o.pose,o.walkT,lookOf(o.job,o.look,o.ev),1,'ch_'+o.job));if(obk)")
R("else drawChibi(P.x,P.y,P.dir,P.pose,P.walkT,myLook(),blink?.45:1,'ch_'+P.job);olSet('');","else draw8(P,()=>drawChibi(P.x,P.y,P.dir,P.pose,P.walkT,myLook(),blink?.45:1,'ch_'+P.job));olSet('');")
R(" m.hp-=d;if(m.d.room)myBD+=d;else shareHit(m,d);m.mine=1;m.hitT=.18;"," m.hp-=d;if(m.d.room)myBD+=d;else shareHit(m,d);m.mine=1;m.hitT=.18;drain8(m);")
# 武器
R("const WPN={\n","""const WPN={
 gsword(g,t){GRIP(-9,5,t.h);ORB(-10,0,2,t.g);const h=[4.6,5.2,5.8,6.2,6.8,7.4][g],n=[40,43,46,49,52,56][g];
  if(g<2)BLD(`M7 0V${-h}H${n-8}L${n} 0Z`,`M7 0V${h}H${n-8}L${n} 0Z`,`M10 ${-h+1.2}H${n-9}`,t.m,{w:.2});
  else if(g<4)BLD(`M7 0V${-h}L16 ${-h+1.4}L20 ${-h-1.6}H${n-10}L${n} 0Z`,`M7 0V${h}L16 ${h-1.4}L20 ${h+1.6}H${n-10}L${n} 0Z`,`M21 ${-h-.2}H${n-11}`,t.m,{w:.24});
  else BLD(`M7 0V${-h+1}L14 ${-h-2.4}L17 ${-h+.6}L30 ${-h-1}L34 ${-h-3.4}L37 ${-h}H${n-9}L${n} 0Z`,`M7 0V${h-1}L14 ${h+2.4}L17 ${h-.6}L30 ${h+1}L34 ${h+3.4}L37 ${h}H${n-9}L${n} 0Z`,`M18 ${-h+1.4}L${n-11} ${-h+1.2}`,t.m,{w:.24});
  L(`M10 0H${n-9}`,t3(t.g,-.35),g>3?3:2.2);L(`M10 0H${n-11}`,mix(t.g,'#ffffff',.35),1);
  G(`M4 ${-h-2.6}Q9 ${-h} 8.4 0Q9 ${h} 4 ${h+2.6}Q5.6 2 4.6 0Q5.6 -2 4 ${-h-2.6}Z`,t.t);GEM(6,0,1.7+g*.16,t.g)},
 blade(g,t){G('M-7 -1.500H4V1.500H-7Z','#3a3a46',{h:.25});G('M-7.500 -1.900H-5.500V1.900H-7.500Z',t.t);L('M1 1.500Q3.500 4.200 -.5 4.200',t3(t.t,-.2),1.1);const n=[32,34,36,38,41,44][g],h=1.9+g*.16;
  BLD(`M6 0V${-h}H${n-4}L${n} ${h*.5}Z`,`M6 0V${h}H${n-1}L${n} ${h*.5}Z`,`M8 ${-h+.8}H${n-5}`,mix(t.m,'#dfe8f2',.45),{w:.4});for(let x=12;x<n-4;x+=5.500)L(`M${x} ${h}L${x+2} ${-h}`,t3(t.m,-.3),.45);
  G('M4 -3H7V3H4Z',t.t);if(g>1)R(8,.5,n-15,.9,t.g);if(g>2){G(`M7 -3L11 ${-3.4-g*.5}L10 -2ZM7 3L11 ${3.4+g*.5}L10 2Z`,t.t,{h:.2})}if(g>3)GEM(5.500,0,1.500,t.g)},
""")
R("hammer:[-10,34],fist:[-5,20]}[w],q=","hammer:[-10,34],fist:[-5,20],gsword:[-12,56],blade:[-8,44]}[w],q=")
R("hammer:[52,.82],fist:[46,.42],bow:[32,.72]};","hammer:[52,.82],fist:[46,.42],bow:[32,.72],gsword:[52,1],blade:[48,.8]};")
R("hammer:'ハンマー',fist:'グローブ'};","hammer:'ハンマー',fist:'グローブ',gsword:'大剣',blade:'硬質剣'};")
R("dagger:'短剣',fist:'こぶし'};","dagger:'短剣',fist:'こぶし',gsword:'大剣',blade:'硬質剣（両手）'};")
R("['sword','staff','dagger','hammer','spear','bow','fist','rod'].includes(E.w)","Object.hasOwn(WNAME,E.w)")
R(" sword(t,n){const b="," gsword(t,n){return p('M20 42V8L32 -4L44 8V42Z',t.m)+p('M29 40V10L32 4L35 10V40Z',t.g)+p('M12 38L20 46H44L52 38L46 40H18Z',t.t)+p('M29 46H35V60H29Z',t.h)+c(32,62,4,t.g)},\n blade(t,n){return p('M28 42V6L36 0V42Z',t.m)+l('M28 34L36 30M28 25L36 21M28 16L36 12',sh(t.m,-.35),2)+p('M24 42H40V47H24Z',t.t)+p('M28 47H36V62H28Z','#3a3a46')+l('M36 50Q42 54 36 58',t.t,2.4)},\n sword(t,n){const b=")
R("hammer:.96,bow:.95}[w]||.9)","hammer:.96,bow:.95,gsword:1.2,blade:1.2}[w]||.9)")
R("const thr=/spear|fist|dagger/.test(lk.wpn),bow=lk.wpn==='bow';","const thr=/spear|fist|dagger/.test(lk.wpn),bow=lk.wpn==='bow',two8=lk.wpn==='blade';")
R(" if(cl){}else{rear();"," if(cl){}else{if(two8&&!sit)T(0,()=>{X.translate(-6.5+tx,-29+dy+bob);X.rotate(a1);X.translate(0,10.5);X.rotate(atk?[3.3,2.3,.5,1][f]:2.45-(wk?s*.2:0));dW('blade',lk.sl??lk.wl|0,atk)});rear();")
R("v.wl=tierOf(eq.wpn.lv)}","v.wl=tierOf(eq.wpn.lv)}if(eq.sub&&eq.sub.cls==='hei2')v.sl=tierOf(eq.sub.lv);")
R("ev.wl=Math.max(0,Math.min(22,E.wl|0));","ev.wl=Math.max(0,Math.min(22,E.wl|0));if(E.sl!=null)ev.sl=Math.max(0,Math.min(22,E.sl|0));")
R("wl:ev.wl|0,hl:ev.hl|0,","wl:ev.wl|0,sl:ev.sl,hl:ev.hl|0,")
R("lk.wpn,lk.wl,lk.hat?","lk.wpn,lk.wl+(lk.wpn==='blade'?'_'+(lk.sl??''):''),lk.hat?")
R("kaitou:'astral'};\nconst NP=","kaitou:'astral',ryu2:'gra',ank2:'astral',hei2:'gori'};\nconst NP=")
R("kaitou:'月夜',makyu:'月森'};","kaitou:'月夜',makyu:'月森',ryu2:'竜鱗',ank2:'黒血',hei2:'翔刃'};const CSUB8={ryu2:'腕輪',ank2:'盾',hei2:'硬質剣'};")
R("const part=s==='wpn'?WNAME[JOBS[cls].wpn]:CPART[L][s];","const part=s==='wpn'?WNAME[JOBS[cls].wpn]:s==='sub'&&CSUB8[cls]||CPART[L][s];")
R("function eqJ(cls,slot,w,lv){const L=lineOf(cls),n=tierOf(lv),t=T[n];let s;if(J[L][slot]){","""const JS8={ryu2:(t,n)=>c(32,34,20,'none',`stroke="${O}" stroke-width="16"`)+c(32,34,20,'none',`stroke="${t.m}" stroke-width="10.5"`)+c(32,34,20,'none',`stroke="${t.t}" stroke-width="3" stroke-dasharray="7 6"`)+p('M22 12L32 -2L42 12L32 22Z',t.g)+hi('M16 28Q19 20 26 17'),ank2:(t,n)=>p('M32 0L44 8L58 6Q60 40 32 64Q4 40 6 6L20 8Z',t.m)+p('M32 12L48 14Q48 38 32 52Q16 38 16 14Z',sh(t.m,-.35))+p('M32 16L38 28L32 46L26 28Z',t.g)+l('M18 26H46',t.t,3.4),hei2:(t,n)=>`<g transform="translate(64 0) scale(-1 1)">${mv(32,32,1.2,`<g transform="rotate(45) translate(-32 -32)">${W.blade(t,n)}</g>`)}</g>`};
function eqJ(cls,slot,w,lv){const L=lineOf(cls),n=tierOf(lv),t=T[n];let s;if(slot==='sub'&&JS8[cls]){s=mv(32,32,.93,`<g transform="translate(-32 -32)">${JS8[cls](t,n)}</g>`);if(n>=7)s+=spark(9,12,7)}else if(J[L][slot]){""")
# NPC
R(" val:{name:'ヴァルキュリア',",""" regna:{name:'レグナ',role:'竜騎士の師',hair:'#5a8ae0',hs:5,fc:2,col:'#c8d8f0',cape:'#2a5a9a',wpn:'spear',wl:7,hi:'見上げてみろ。……今、いちばん高いところに、おれの影があった。',low:'まだ足が地面を好きすぎるな。レベルが上がったら、また来い。',ok:'よし、跳べ！ 落ちる時は、槍が先だ。忘れるなよ。'},
 noir:{name:'ノワール',role:'暗黒騎士の師',hair:'#3a2a3a',hs:2,fc:3,col:'#3a2a44',cape:'#7a1e34',wpn:'gsword',wl:7,hi:'……こわがらなくていい。命を吸うのは、敵からだけ。',low:'その剣は、まだ軽い。重くなったら、またおいで。',ok:'これで、あなたも闇の側。……ふふ、ようこそ。お茶、いる？'},
 karin:{name:'カリン',role:'兵団の教官',hair:'#c86a3a',hs:4,fc:1,col:'#8a6a4a',cape:'#3a7a6a',wpn:'blade',wl:6,hi:'兵団へようこそ！ まずはワイヤーのかけ方からね。……落ちても、泣かない！',low:'うーん、腕の力がもうちょっと。レベルを上げて、また来てね！',ok:'合格！ 今日から仲間だよ。さあ、いちばん高い屋根まで競走！'},
 val:{name:'ヴァルキュリア',""")
R("MAPS.thief_town.npcs.push(['misty',820]);","MAPS.thief_town.npcs.push(['misty',820],['karin',1130]);MAPS.warrior_town.npcs.push(['regna',1090],['noir',1375]);")
# フィールドボス5分
R("let mapIn=0;\n","let mapIn=0;\n"+F('fbcd148.js'))
R("mm.uid=mobs.length;mobs.push(mm)}});","mm.uid=mobs.length;mobs.push(mm)}});fbEnter();")
R("  if(m.dead){m.resp-=dt;","  if(m.d.boss&&!m.d.room&&!TRIAL&&fbTick(m,dt))continue;\n  if(m.dead){m.resp-=dt;")
R("if(!z[7]&&m.dead){m.resp=0;return}","if(!z[7]&&m.dead){const l=fbLeft(m.type);if(l<60){delete FB[fbK(m.type)];m.resp=0}return}")
R(" m.dying=1;m.dT=0;\n if(remote&&"," m.dying=1;m.dT=0;if(m.d.boss&&!m.d.room)fbSet(m.type);\n if(remote&&")
R("bi:BROOMS[mapId]?myBoss:'',bc:","bi:BROOMS[mapId]?myBoss:'',fb:fbOut(),bc:")
R("  if((+r.ch||1)!==myCh)continue;\n","  if((+r.ch||1)!==myCh)continue;\n  if(r.fb)fbRecv(r.fb);\n")
R("`<small>　${esc(b[2])}に話しかける</small>`:'<small>　マップの中にいる</small>'}`","`<small>　${esc(b[2])}に話しかける</small>`:'<small>　マップの中にいる</small>'}`")
R("map(t=>[MOBS[t].name,MOBS[t].lv,''])","map(t=>[MOBS[t].name,MOBS[t].lv,'',t])")
# お店の札
R("function bossTag(n){const r=roomOfGate(n.id);if(!r)return;","""const SIGN8={shop:['🧪 道具屋','#1e6a3a'],ware:['📦 倉庫','#1e4a8a'],petshop:['🐾 ペット屋','#a83a6a'],salon:['✂ 美容室','#6a3a9a']};
function bossTag(n){const g=SIGN8[n.id];if(g){const near=Math.abs(P.x-n.x)<60,q=!near&&npcQuestMark(n.id),y=n.y-(near?118:q?142:100);cx.save();cx.textAlign='center';cx.font='900 15px "M PLUS Rounded 1c"';const w=cx.measureText(g[0]).width+22;cx.fillStyle=g[1];cx.strokeStyle='#ffe9b0';cx.lineWidth=2;cx.globalAlpha=.95;rr(n.x-w/2,y-25,w,24,8);cx.fill();cx.stroke();cx.beginPath();cx.moveTo(n.x-5,y-1);cx.lineTo(n.x,y+5);cx.lineTo(n.x+5,y-1);cx.fillStyle='#ffe9b0';cx.fill();cx.fillStyle='#fff';cx.fillText(g[0],n.x,y-8);cx.restore();return}
 const r=roomOfGate(n.id);if(!r)return;""")

# おまかせ：入るだけ全部入れる（1秒あたりの強さの順。1次・2次の技も、強ければ入る）
R("const top=L.length?val(L[0]):0;L=L.filter((k,i)=>i<2||val(k)>=top*.08).slice(0,6);\n","L=L.slice(0,MAC_K);\n")
R("sort((a,b)=>val(b)-val(a));L=L.slice(0,MAC_K);","sort((a,b)=>val(b)/Math.max(.3,(skUp(b)||SK[b]).cd)-val(a)/Math.max(.3,(skUp(a)||SK[a]).cd));L=L.slice(0,MAC_K);")

# Lv400から先の武器と帽子が、いちばん簡単な形に戻っていたのを直す
R("const GR=n=>[0,0,1,1,2,2,3,3,4,4,5,5,5][n]||0,","const GR=n=>n>12?5:[0,0,1,1,2,2,3,3,4,4,5,5,5][n]||0,")

R(" sub(g,t,c,L0){"," sub(g,t,c,L0){if(c==='ryu2'){for(const[w,f]of[[11,t3(t.m,-.6)],[9,t.m],[5,mix(t.m,'#ffffff',.35)],[1.6,t.t]]){X.lineWidth=w;X.strokeStyle=f;X.beginPath();X.ellipse(0,3,14,12,0,0,7);X.stroke()}for(let i=0;i<8;i++){const a=i*.785;GEM(Math.cos(a)*14,3+Math.sin(a)*12,1.3,i%2?t.t:t.g)}ORB(0,-9,4.2+g*.3,t.g);if(g>1)two(()=>WNG(4,-10,1,.6,t.t));return}if(c==='hei2'){X.rotate(-2.356);X.scale(1.05,1.05);X.translate(-17,0);dW('blade',[1,3,5,7,9,11][Math.min(5,g)]);return}\n ")

R("const isLine=j=>lineage(P.job).includes(j);",F('buff148.js')+"const isLine=j=>lineage(P.job).includes(j);")
R("const v=sk.v*lv,dur=60+lv*3;applyPB(sk.buf,v,dur);","const[v,dur]=bufVal(id,lv);applyPB(sk.buf,v,dur);")
R("if(!(l>0)||!s||s.t!=='pbuff')continue;const v=s.v*l;","if(!(l>0)||!s||s.t!=='pbuff')continue;const v=bufVal(id,l)[0];")
R(" if(sk.t==='pbuff'){out.push(`${PBN[sk.buf]} +${f1(sk.v*lv*100)}%　${60+lv*3}秒`);return out}"," if(sk.t==='pbuff'){const q=bufVal(sk.id,lv);out.push(`${PBN[sk.buf]} +${f1(q[0]*100)}%　${q[1]}秒${q[0]>sk.v*lv+1e-9?'（強化こみ）':''}`);return out}")
R("function useSkill(id){\n","function useSkill(id){\n if(SK[id]&&SK[id].bup)id=SK[id].bup;\n")
R("function fixSp(){","function fixSp(){bufFix();")
R(" if(sk.t==='pas'){for(const k in sk.p){"," if(sk.bup){out.push(`「${SK[sk.bup].name}」の${PBN[sk.buf]} さらに +${f1(sk.bv*lv*100)}%`);return out}\n if(sk.t==='pas'){for(const k in sk.p){")

R("/* 毎フレーム：鎖・飛行・落下攻撃・引き寄せ。",F('wing148.js')+"/* 毎フレーム：鎖・飛行・落下攻撃・引き寄せ。")
R("function mvTick(dt){const p=P;","function mvTick(dt){const p=P;wing8(dt);")
R("else draw8(P,()=>drawChibi(P.x,","else draw8(P,()=>{wingDraw(P,1);drawChibi(P.x,");R("myLook(),blink?.45:1,'ch_'+P.job));olSet('');","myLook(),blink?.45:1,'ch_'+P.job);wingBar()});olSet('');")
R("else draw8(o,()=>drawChibi(o.x,","else draw8(o,()=>{wingDraw(o);drawChibi(o.x,");R("lookOf(o.job,o.look,o.ev),1,'ch_'+o.job));if(obk)","lookOf(o.job,o.look,o.ev),1,'ch_'+o.job)});if(obk)")

# v150 クラウドの控えの名前一覧：24人でも途中で切れないように、入る人数だけ書く（400文字まで）
R("const clInfo=()=>JSON.stringify(CH.list.map(c=>[c.name,c.lv]));","const clInfo=()=>{const a=CH.list.map(c=>[c.name,c.lv]).sort((x,y)=>y[1]-x[1]);while(a.length&&JSON.stringify(a).length>380)a.pop();return JSON.stringify(a)};")

# ===== v151 サブキャラ育成ボーナス =====
R("function gainExp(e){\n",F('senpai151.js')+"function gainExp(e){\n")
R(" p.exp+=e;if(e)slog(`経験値を獲得しました（+${e.toLocaleString()}）`,'ex');"," const sn=senAdd(e),sn0=!!sn;p.exp+=e+sn;if(e)slog(`経験値を獲得しました（+${(e+sn).toLocaleString()}${sn?`　うち育成ボーナス +${sn.toLocaleString()}`:''}）`,'ex');")
R("%]`;\n $('hn')","%]${senPct(CH.cur,p.lv)&&!TRIAL?'　育成ボーナス '+senTxt(senPct(CH.cur,p.lv)):''}`;\n $('hn')")
R("${esc(JOBS[c.job]?.name||'')}</small></span>`:''}</button>`","${esc(JOBS[c.job]?.name||'')}</small></span>${senPct(i,c.lv)?`<i class=\"sn\">育成 ${senTxt(senPct(i,c.lv))}</i>`:''}`:''}</button>`")

R("  if(p.lv>=MAX_LV){p.exp=0;addLog('',`いまの上限","  if(sn0&&p.lv-1===senTop(CH.cur))addLog('','いちばんレベルの高いキャラクターを超えました！ サブキャラ育成ボーナスはここまでです。',1);\n  if(p.lv>=MAX_LV){p.exp=0;addLog('',`いまの上限")

# ===== v153 ボタンを押した音をマウスのクリック音に =====
R("function sfx(k,vol=1,rate=1){\n",F('click153.js')+"function sfx(k,vol=1,rate=1){\n if(k==='btn'){if(performance.now()-ckT>400){ckT=performance.now();ckSnd(0);setTimeout(()=>ckSnd(1),70)}return}\n")

# ===== v154 ボスのお金を4分の1に（ボス部屋・狩場の両方） =====
R("*(m.d.boss?(m.d.room?20:12)+m.d.lv/8:1))","*(m.d.boss?((m.d.room?20:12)+m.d.lv/8)*.25:1))")

# ===== v155 強化石とサイコロの調整 =====
R("Math.floor(n*(.4+lv*.08)*(boss?3:1))","Math.floor(n*(.4+Math.min(400,lv)*.08)*(boss?3:1))")
R("return{st:Math.ceil((2+it.lv/8)*(1+e*.35)),","return{st:Math.ceil((2+it.lv/8)*(1+e*.35)*(it.lv>=430?1.8:1)),")
R("Math.max(1,Math.round(d.lv/4))","Math.max(1,Math.round(d.lv/10))");R("/* サイコロの数：雑魚1・ボスはレベルの4分の1 */","/* サイコロの数：雑魚1・ボスはレベルの10分の1 */")
R('敵が落とす（5%）。ボスは「ボスのレベルの4分の1」個落とす','敵が落とす（5%）。ボスは「ボスのレベルの10分の1」個落とす')

# ===== v156 軽くする：ダメージの数字は、いちどに300個まで。倒れたら飛行を止める =====
R("function popDmg(x,y,v,k){if(!OPT.dmg)return;","function popDmg(x,y,v,k){if(!OPT.dmg)return;if(texts.length>=300)texts.splice(0,texts.length-299);")
R(" if(p.hp<=0)return;\n p.regenT+=dt;"," if(p.hp<=0){p.wfOn=0;p.flyT=0;return}\n p.regenT+=dt;")

# ===== v157 マクロで一斉に撃つ時の強さで、職業をそろえ直す（計算は audit/solve3.py） =====
BALM={"majokko": 1.0538, "kirameki": 0.9741, "seiten": 0.9819, "kiseki": 1.0209, "yumehime": 1.0108, "yume7": 0.9462, "yume8": 0.9812, "yume9": 1.1396, "shoukan": 1.7659, "keiyakusha": 1.7659, "banrei": 1.3915, "shinju": 1.242, "reiou": 1.1344, "rei7": 0.82, "rei8": 0.8393, "rei9": 1.1867, "karakuri": 1.1079, "kikou": 1.1142, "tenki": 1.0758, "soushin": 1.0554, "kikaishin": 1.0251, "kikai7": 1.0057, "kikai8": 1.0042, "kikai9": 0.9611, "kaitou": 0.8615, "daikaitou": 0.9618, "kaitouou": 0.8689, "genyou": 0.8334, "mugenou": 0.7294, "mugen7": 0.6607, "mugen8": 0.6631, "mugen9": 0.6103, "paladin": 0.9615, "bastion": 1.5765, "tenjun": 1.5399, "tenjou": 1.264, "seijou": 1.2556, "seijo7": 1.2418, "seijo8": 1.2341, "seijo9": 1.1535, "valkyrie": 0.8313, "tensohime": 1.0081, "sekijo": 0.9965, "gyousei": 0.9195, "seisen": 0.8639, "sei7": 0.9138, "sei8": 0.9127, "sei9": 0.8546, "kensei": 0.8761, "kengo": 1.1302, "musou": 1.0221, "kamui": 0.928, "mukyoku": 1.0288, "muk7": 1.0885, "muk8": 1.0275, "muk9": 1.0125, "sage": 1.5192, "daikenja": 1.2415, "bansho": 1.0989, "kotowari": 1.0477, "kongen": 1.0203, "kon7": 0.9222, "kon8": 0.9714, "kon9": 1.1487, "hoshiyomi": 1.3464, "seishuku": 1.0489, "tenkyu": 1.0354, "seikai": 0.9913, "ginga": 0.9554, "gin7": 0.8763, "gin8": 0.9003, "gin9": 1.0349, "bishop": 1.6425, "archbishop": 1.3254, "gyoukou": 1.2335, "shinkou": 1.0335, "tenjin": 0.9844, "ten7": 0.9263, "ten8": 0.9148, "ten9": 1.3187, "sniper": 0.9518, "takame": 0.8219, "hasha": 0.902, "tenkyuushin": 0.9235, "gouten": 0.8097, "gou7": 0.8341, "gou8": 0.8365, "gou9": 0.7733, "spiritarcher": 0.992, "shinra": 0.9315, "seireiou": 0.9475, "sekaiju": 0.9378, "seireikai": 0.9654, "serei7": 0.9491, "serei8": 0.9242, "serei9": 0.8538, "assassin": 1.0, "kageboshi": 0.9286, "tokoyami": 1.0072, "meiya": 0.9687, "shinigami": 1.0201, "shi7": 1.0619, "shi8": 1.0005, "shi9": 0.9806, "entertainer": 1.0, "manager": 0.9784, "soushihai": 1.2013, "kaichou": 1.0657, "uchukaichou": 1.051, "kai7": 1.1416, "kai8": 1.0932, "kai9": 1.0062, "makyu": 1.1244, "gekkou": 1.1175, "yukyu": 0.8706, "getten": 0.8775, "gekkan": 0.8619, "gek7": 0.8037, "gek8": 0.8214, "gek9": 0.9821, "ryu2": 0.8146, "ryu3": 0.9921, "ryu4": 0.9852, "ryu5": 0.9055, "ryu6": 0.8509, "ryu7": 0.8984, "ryu8": 0.8999, "ryu9": 0.8477, "ank2": 0.9363, "ank3": 1.2044, "ank4": 1.0767, "ank5": 0.9718, "ank6": 1.0961, "ank7": 1.1881, "ank8": 1.0985, "ank9": 1.0825, "hei2": 1.0, "hei3": 0.9286, "hei4": 1.0072, "hei5": 0.9687, "hei6": 1.0201, "hei7": 1.0619, "hei8": 1.0005, "hei9": 0.9806}
R("const isLine=j=>lineage(P.job).includes(j);","/* v157 マクロで一斉に撃つ時の強さをそろえる */\nconst BALM="+_j2.dumps(BALM,separators=(',',':'))+";for(const j in BALM)for(const k of JOBS[j].skills)if(SK[k].m)SK[k].m=+(SK[k].m*BALM[j]).toFixed(5);\nconst isLine=j=>lineage(P.job).includes(j);")

# ===== v158 装備の型落ち（自分のレベルと離れるほど能力が下がる） =====
R("function eqMul(it){return Math.pow(1.05,it.enh||0)*Math.pow(1.1,it.lim||0)}",F('age158.js')+"function eqMul(it){return Math.pow(1.05,it.enh||0)*Math.pow(1.1,it.lim||0)*eqAge(it)}")
R("*(1+.03*Math.min(10,it.enh||0)+.02*Math.min(10,it.lim||0))*10)/10","*(1+.03*Math.min(10,it.enh||0)+.02*Math.min(10,it.lim||0))*eqAge(it)*10)/10")
R("${SLOTS[it.slot]}　レア度：${RAR[it.r].n}<br>必要レベル","${ageTxt(it)}${SLOTS[it.slot]}　レア度：${RAR[it.r].n}<br>必要レベル")
R("  if(p.lv===10&&J.tier===0)addLog(","  if(p.lv>1&&TIER.some(x=>x[0]===p.lv))addLog('',`Lv.${p.lv}の装備が着られるようになりました。これより前の装備は、レベルが離れるほど能力が下がっていきます。`,1);\n  if(p.lv===10&&J.tier===0)addLog(")

# ===== v159 緑のオプションの力・技・魔力・体力の価値を、攻撃やHPのオプションにそろえる。装備の技で回避は上がらない =====
# 強くするのはオプションの分だけ（職業ボーナスとレベルで上がる分は前のまま：職業の強さがくずれるため）
R("function derive(){\n","const mainSt=j=>{const L=lineage(j);return L.some(x=>JOBS[x].magbow)?'int':CMAIN[L[1]]||'str'};\nfunction derive(){\n")
R("if(it){const mu=eqMul(it);for(const k of['atk','mag','def','hp','mp'])e[k]+=","if(it){const mu=eqMul(it);for(const o of it.opt||[])if(X[o.k]!=null)X[o.k]+=o.v*mu;for(const k of['atk','mag','def','hp','mp'])e[k]+=")
R("const p=P,e={atk:0,mag:0,def:0,hp:0,mp:0,","const p=P,X={str:0,dex:0,int:0,vit:0},e={atk:0,mag:0,def:0,hp:0,mp:0,")
R("p.mhp=Math.round((p.bhp+st.vit*6+e.hp)","const mS=mainSt(p.job);p.mhp=Math.round((p.bhp+st.vit*6+X.vit*6+e.hp)")
R("p.atk=3+st.str*1.2+st.dex*.5+p.lv*.6+e.atk;p.mag=3+st.int*1.3+st.dex*.2+p.lv*.6+e.mag;","p.atk=3+st.str*1.2+st.dex*.5+(mS==='str'?X.str*.8:mS==='dex'?X.dex*1.5:0)+p.lv*.6+e.atk;p.mag=3+st.int*1.3+st.dex*.2+(mS==='int'?X.int*.7:0)+p.lv*.6+e.mag;")
R("p.def=(st.vit*.6+p.lv*.4+e.def)","p.def=(st.vit*.6+X.vit*.6+p.lv*.4+e.def)")
R(".12*st.dex/(st.dex+p.lv*2+60)",".12*p.st.dex/(p.st.dex+p.lv*2+60)")
R("dex:['技','攻撃と回避が少し上がる']","dex:['技','弓使いと盗賊の攻撃が上がる（ほかの職業は少しだけ）']")

# ===== v160 装備の「技」で魔法攻撃は上がらない（レベルで上がる分は前のまま） =====
R("st.int*1.3+st.dex*.2+","st.int*1.3+p.st.dex*.2+")

# ===== v161 雑魚の攻撃力を1.2倍（ボスはそのまま） =====
R("const FB_T=300;","for(const k in MOBS){const d=MOBS[k];if(!d.boss&&d.atk>0)d.atk=Math.round(d.atk*1.2)}/* v161 雑魚の攻撃力1.2倍 */\nconst FB_T=300;")

# ===== v162 Lv400から上の雑魚を痛くする（Lv500から：強化した装備でも1発で最大HPの約3割） =====
R("function hurt(m,sx){\n","""/* v162 Lv400から上の雑魚：最大HPの割合。400→500で少しずつ、500からは強化した装備の人で約30%。固い職は少なく、弱い装備だと多い */
function mobPct(d){const a=d.atk0||d.atk,r=a*a/(a+P.def*1.1)*.85/P.mhp,t=Math.max(0,Math.min(1,(d.lv-400)/100)),u=r/(.055-.022*Math.max(0,Math.min(1,(d.lv-500)/400))),q=.3*Math.max(.4,Math.min(1.6,Math.pow(u,u<1?.2:.27)));return Math.min(.6,(r+(Math.max(q,r)-r)*t)*(d.mul||1))}
function hurt(m,sx){
""")
R("const bp=m.d.boss?bossPct(m.d):0;","const bp=m.d.boss?bossPct(m.d):m.d.lv>400&&!TRIAL?mobPct(m.d):0;")

# ===== v163 ポーションの値段（売値は前のまま：安く買いためた分で得をしないように） =====
R("name:'ポーション',hp:100,price:10,","name:'ポーション',hp:100,price:100,sell:5,")
R("name:'マナポーション',mp:100,price:10,","name:'マナポーション',mp:100,price:100,sell:5,")
R("name:'オーバーポーション',hp:100,mp:100,price:100,","name:'オーバーポーション',hp:100,mp:100,price:1000,sell:50,")
R("it.cat==='use'?Math.round(USE[it.id].price*.5)","it.cat==='use'?USE[it.id].sell||Math.round(USE[it.id].price*.5)")

# ===== v164 1体に当てる近くの技：前にいる敵を先にねらう。うしろにしかいない時は、そちらを向いて出す =====
R("function doMelee(sk,x0){\n","const mlPick=(L,sk)=>sk.t==='melee'&&sk.n===1&&L.length>1?[...L.filter(m=>(m.x-P.x)*P.dir>=-20),...L.filter(m=>(m.x-P.x)*P.dir<-20)]:L;\nfunction doMelee(sk,x0){\n")
R("ts=bsSort(mobsIn(hitBox(sk,x0)),sk).slice(0,sk.n);\n if(sk.shake)shake=.25;","ts=bsSort(mlPick(mobsIn(hitBox(sk,x0)),sk),sk).slice(0,sk.n);\n if(sk.shake)shake=.25;")
R(" pushCast(id);act8(p,id);skFx("," if(s.bs&&s.t==='melee'){const t=bsSort(mlPick(mobsIn(hitBox(s)),s),s)[0];if(t&&(t.x-p.x)*p.dir<-20-t.d.w*.3)p.dir*=-1}\n pushCast(id);act8(p,id);skFx(")

# ===== v165 竜騎士・戦乙女の系譜：5次からの狩り用の技をひかえめに。ボスで弱くならないよう、ボス用の技で補う（audit/hsol.py） =====
R("const isLine=j=>lineage(P.job).includes(j);","/* v165 竜騎士・戦乙女の狩り用の技 [5次, 6〜9次, ボス用] */\nfor(const[e,a,b,c]of[['ryu9',.9,.7157,1.1114],['sei9',.9,.7381,1.1031]])for(const j of lineage(e))if(JOBS[j].tier>4)for(const k of JOBS[j].skills){const s=SK[k];if(s.m&&!s.ult&&s.t!=='mv')s.m=+(s.m*(s.bs?c:JOBS[j].tier===5?a:b)).toFixed(5)}\nconst isLine=j=>lineage(P.job).includes(j);")

# ===== v166 10次職・はじまりの白紙・ボスの形態・よける時間となぐる時間・バインド =====
R("const SK7=globalThis.SK7={};",F('jobs10.js')+"const SK7=globalThis.SK7={};")
R("{for(const t of[7,8,9])for(const p in J789){","{for(const t of[7,8,9,10])for(const p in J789){")
R("for(const p in N8){const D=N8[p],MP={},UPS=[];",F('jobs10b.js')+"for(const p in N8){const D=N8[p],MP={},UPS=[];")
R("8:8,9:9},UN='まわり全部","8:8,9:9,10:10},UN='まわり全部")
R("for(const t in{5:1,6:1,7:1,8:1,9:1})for(const p in N8)","for(const t in{5:1,6:1,7:1,8:1,9:1,10:1})for(const p in N8)")
R("'seisen','sei7','sei8','sei9']){const f=","'seisen','sei7','sei8','sei9','sei10']){const f=")
R("['up'+t+q+'_'+from","['up'+(t>9?'X':t)+q+'_'+from")
R("/^up\\dr_/.test(q)","/^up[\\dX]r_/.test(q)")
R("ひとほえで光が落ちる。']};","ひとほえで光が落ちる。'],10:['白紙の竜','sm_paperdragon','#ffe0a0','まだ何色でもない竜。はばたくと、世界にはじめての色がつく。']};")
R("lineage('rei9')){const t=JOBS[j].tier;if(t<6)continue;","lineage('rei10')){const t=JOBS[j].tier;if(t<6)continue;")
R("8:.6,9:.64}[t]/(1+.7*(t-1))","8:.6,9:.64,10:.68}[t]/(1+.7*(t-1))")
R("sm_griffonbird:[356,140]};","sm_griffonbird:[356,140],sm_paperdragon:[210,196]};")
R("SUMI.src='images/dot/summ10.webp';const SUMQ={","SUMI.src='images/dot/summ11.webp';const SUMQ={sm_paperdragon:"+open('/home/claude/ra-online/sumpd.json').read()+",")
R("['sm_leo',140,120,'beast'],","['sm_leo',140,120,'beast'],['sm_paperdragon',170,130,'bug'],")
R("for(const t of[7,8,9])for(const q of'bhu'){const S=SK[l+t+q]","for(const t of[7,8,9,10])for(const q of'bhu'){const S=SK[l+t+q]")
R("7:1.45,8:1.45,9:1.45};","7:1.45,8:1.45,9:1.45,10:1.45};")
R("const MAX_LV=900;       // いま遊べる上限（9次職まで）","const MAX_LV=1000;      // いま遊べる上限（10次職まで）")
R("[700,800],[800,1e9]],SP_JOB=[0,20,15,20,3,3,3,3,3,3];","[700,800],[800,900],[900,1e9]],SP_JOB=[0,20,15,20,3,3,3,3,3,3,3];")
R("mx=[0,20,30,50,80,40,50,50,50,50],mm=[0,10,15,20,40,20,20,20,20,20];","mx=[0,20,30,50,80,40,50,50,50,50,50],mm=[0,10,15,20,40,20,20,20,20,20,20];")
R("[0,2,10,18,26,34,42,50,58,66][","[0,2,10,18,26,34,42,50,58,66,74][")
R("[800,9,'終極の宇宙の、終端の都オメリア']]","[800,9,'終極の宇宙の、終端の都オメリア'],[900,10,'はじまりの白紙の、白紙の都ブランシェ']]")
R("J.tier===9?`今日からあなたは「","J.tier===10?`今日からあなたは「${J.name}」。……ここが、いちばん最後で、いちばん最初の場所です。つづきは、あなたが書いてください。`:J.tier===9?`今日からあなたは「")
R("t>=10?'（準備中）'","t>=11?'（準備中）'")
R("8:750,9:850};","8:750,9:850,10:950};");R("while(t<9&&l>JOB_REQ[t+1])t++","while(t<10&&l>JOB_REQ[t+1])t++")
_x="<span>▶</span><small>9次</small>${kids(j)%s.map(btn).join('')}"%('.flatMap(kids)'*6)
R(_x,_x+"<span>▶</span><small>10次</small>${kids(j)%s.map(btn).join('')}"%('.flatMap(kids)'*7))
R("'7次','8次','9次'];","'7次','8次','9次','10次'];")
R("1.3,1.4,1.5][Math.min(9,","1.3,1.4,1.5,1.6][Math.min(10,")
R("8:45,9:1e9},wgMax","8:45,9:1e9,10:1e9},wgMax");R("'#f0f4ff','#fff0b0'][t])","'#f0f4ff','#fff0b0','#ffffff'][t])")
# 絵
R("globalThis.MO=MO;globalThis.mo=mo;\n",F('motif10.js')+"globalThis.MO=MO;globalThis.mo=mo;\n")
R("for(const k in SK7){const q=SK7[k],g=G7(q.t);SFXD[k]=AN7[q.an](q,g);",F('fx10.js')+"for(const k in SK7){const q=SK7[k],g=G7(q.t),t0=JOBS[Object.keys(JOBS).find(j=>JOBS[j].skills.includes(k))]?.tier||0,f0=AN7[q.an](q,g);SFXD[k]=q.an==='last'?f0:C=>{f0(C);flair(C,q,t0)};")
# 10次の奥義
R("if(sk.ult&&sk.gd){p.god=2.6;p.inv=Math.max(p.inv,2.6)}","if(sk.ult&&sk.gd){const g=sk.u5?5.3:2.6;p.god=g;p.inv=Math.max(p.inv,g)}")
R(" else if(s.t==='zone')doZone(s);"," else if(s.t==='zone'){if(s.u5)doUlt10(s);else doZone(s)}")
R("out.push('出している間は無敵 2.6秒')","out.push(sk.u5?'5秒間ずっと無敵で攻撃':'出している間は無敵 2.6秒')")
R("'!up':(o,x,y)=>","'!bind':(o,x,y)=>bindAll(x,y,1),'!up':(o,x,y)=>")
# 地域
R("const HPM9={7:1,8:1,9:1};",F('area10.js')+"const HPM9={7:1,8:1,9:1,10:1};");R("8:.39,9:.33}[G.t]","8:.39,9:.33,10:.28}[G.t]")
R("eterna:1,ordia:1};for(const k in BOSSHP)","eterna:1,ordia:1,zengyo:1,authorx:1,alva:1,retake:1,arche:1};for(const k in BOSSHP)")
import json as _jj
_t=_jj.load(open('/home/claude/ra-online/hp10.json'))
R("azrei:4021e6};for(const k in FBHP)","azrei:4021e6,zengyo:%de6,authorx:%de6,alva:%de6};for(const k in FBHP)"%tuple(_t[k] for k in('zengyo','authorx','alva')))
R("ordia:38729e6};for(const k in RBHP)","ordia:38729e6,retake:%de6,arche:%de6};for(const k in RBHP)"%(_t['retake'],_t['arche']))
R("[895, 22.239]];let i=1","[895, 22.239], "+', '.join('[%d, %s]'%tuple(q) for q in _t['mob'])+"];let i=1")
E10='''inkslime こぼれたインク #5a7af0 drop;papercrane 折り目のついた紙 #ffe0e0 feather;doodlewolf らくがきの毛 #ffc86a fur;eraserguard 消しゴムのかす #ffb0cc rock;palettecrab 絵の具のかけら #ff7a6a scale;blurjelly にじんだしずく #5ad8c8 drop;penfish 金のペン先 #5ab8e8 fang;brushghost 筆の穂先 #a07ae8 cloth
bookmoth かじられたページ #f0c878 cloth;letterdeer 文字の角 #6ac88a antler;quillsage 羽根ペン #e86a7a feather;scrolltree 古い巻物 #e8a86a cloth;dawnmaiden 朝の色 #ffa880 orb;morninglion 朝焼けのたてがみ #ffb85a fur;marginknight 余白の紋章 #7a9af0 emblem;basecolossus 世界の土台石 #e8c86a rock
zengyo 墨竜のうろこ #e85a6a scale;authorx 書きかけの原稿 #6a8ae8 cloth;alva 始祖の王冠 #ffb84a crown;retake 女王の赤ペン #ff6a8a feather;arche 最初のひかり #ffd86a orb'''
E10=[q.split(' ') for q in E10.replace('\n',';').split(';')];assert all(len(q)==4 for q in E10) and len(E10)==21
R("const ETCN={","const ETCN={"+''.join("%s:'%s',"%(q[0],q[1]) for q in E10));R("const ETCC={","const ETCC={"+''.join("%s:'%s',"%(q[0],q[2]) for q in E10));R("const M={wispling:","const M={"+''.join("%s:'%s',"%(q[0],q[3]) for q in E10)+"wispling:")
R("const FLY=/wispling|","const FLY=/papercrane|blurjelly|penfish|bookmoth|wispling|")
R("'boneopera','clockvoid']]","'boneopera','clockvoid','draftroom']]");R("'judgehall','endthrone']]","'judgehall','endthrone','firstpage']]")
R("[880,'終極の']];","[880,'終極の'],[930,'白紙の'],[980,'創始の']];")
SUB("830,880]","830,880,930,980]")
for x,y in(('終極の英雄の','始筆の剣聖の,創始の英傑の'),('終極の魔導の','始筆の賢者の,創始の大魔導の'),('終極の一矢の','始筆の射手の,創始の弓神の'),('終極の幻影の','始筆の忍びの,創始の影王の')):R("'%s']"%x,"'%s',"%x+','.join("'%s'"%q for q in y.split(','))+"]")
R("h:'#6a2a9a'}","h:'#6a2a9a'},{m:'#fffaf0',t:'#3a3454',g:'#ff7a9a',h:'#c8bfae'},{m:'#ffffff',t:'#ffb42a',g:'#6ad0ff',h:'#2a2440'}")
SUB("Math.min(22,E.wl|0)","Math.min(24,E.wl|0)");SUB("Math.min(22,E.hl|0)","Math.min(24,E.hl|0)");SUB("Math.min(22,E.sl|0)","Math.min(24,E.sl|0)")
R("9:'images/dot/mobs9.webp'}","9:'images/dot/mobs9.webp',10:'images/dot/mobs10.webp',11:'images/dot/forms.webp'}")
R(F('mobdata9.js').rstrip()+'\n',F('mobdata9.js').rstrip()+'\n'+F('mobdata10.js'))
T10={'blanche':("heav","#fffdf4,#cfe0f4,#ffe8c0,#cfc4ae"),'paperfield':("mills","#fffdf4,#d4ecd8,#c4e4b8,#cfc6b0"),'colorsea':("clouds","#fffdf4,#b8dcf4,#c4e4f0,#c8c4bc"),'wordforest':("mirrorw","#fffaf0,#c4e0cc,#b4d8b0,#c0b498"),'dawnhill':("clouds","#fff6e4,#ffc8b0,#ffd8b0,#d4b8a4"),'draftroom':("heav","#f8ecf4,#d0b8dc,#f0c0d4,#a898b8"),'firstpage':("heav","#ffffff,#ffe4c0,#fff0d0,#d0c4b0")}
R("const MTH4={","const MTH4={"+''.join("%s:'%s',"%(k,v[0]) for k,v in T10.items()))
R("const PAL4={","const PAL4={"+''.join("%s:[['%s','%s'],'%s','%s'],"%(k,*v[1].split(',')) for k,v in T10.items()))
R("function bgmLike(k){","function bgmLike(k){if(k==='blanche')return'town';if(/^(paperfield|wordforest|dawnhill)$/.test(k))return'forest';if(/^(colorsea|draftroom|firstpage)$/.test(k))return'field2';")
W10=('firstpaper','はじまりの白紙','#ffe0a8',[400,1040],[('blanche',400,1410),('paperfield',224,1352),('colorsea',192,1224),('wordforest',336,1116),('dawnhill',564,1168),('draftroom',400,1260),('firstpage',612,1324)])
R('const WMN={','const WMN={'+''.join('"%s":[%d,%d],'%q for q in W10[4]))
R(" {id:'finalsky',name:'終極の宇宙'"," {id:'%s',name:'%s',c:'%s',at:[%d,%d],maps:[%s]},\n {id:'finalsky',name:'終極の宇宙'"%(W10[0],W10[1],W10[2],*W10[3],','.join("'%s'"%q[0] for q in W10[4])))
R("WMN[m][1]>500?1:0;","WMN[m][1]>1000?2:WMN[m][1]>500?1:0;");R("if(r==='#0'||r==='#1'){","if(r==='#0'||r==='#1'||r==='#2'){")
R('<button data-wr="#1">上の世界</button>','<button data-wr="#1">上の世界</button><button data-wr="#2">白紙の世界</button>')
R("images/ui/worldmap7.webp","images/ui/worldmap10.webp");R("width:100%;height:200%;","width:100%;height:300%;")
# ボスのしくみ
R("const PNOTE=[",F('sys10.js')+"""Object.assign(GT,{retake:['#ff6a90','light'],arche:['#ffc84a','light']});
Object.assign(BSET,{zengyo:['charge','beam','sweep','rain','high','wave'],authorx:['blink','orbs','beam','ring','rain','high'],alva:['combo','charge','sweep','wave','beam','high'],
 retake:['rewind','rewind','timestop','timestop','tiles','curtain','feathers','crush','hop','floorlaser','cover','verdict'],arche:['collapse','collapse','gaze','gaze','pinwheel','moonlit','rollstar','verdict','curtain','cross','halves','feathers','highlaser','floorlaser','hop']});
const PNOTE=[""")
R("poison:0,ptk:0,frz:0,","poison:0,ptk:0,frz:0,fi:null,ftr:0,bdN:0,bind:0,opn:0,cyc:0,cyT:0,")
R("if(!hst)wipeTick(m);\n","if(!hst)wipeTick(m);formTick(m,dt);if(m.opn>0)m.opn-=dt;if(m.bind>0){m.bind-=dt;if(!m.d.boss)m.frz=Math.max(m.frz,.06);if(m.bind>0&&!m.tel)continue}\n")
R("const camp=A.filter(o=>m.fr[uid(o)]>3)[0]","const hard=m.d.room&&m.d.lv>=600;m.cyc=(m.cyc||0)+1;if((m.cyT||0)>=OPK(m)){m.cyc=m.cyT=0;bEv.push([++bEvN,'open','',0,0,1,0,1]);if(bEv.length>3)bEv.shift();m.cast=runAtk(m,'open','',P.x,P.y,1,0,1);m.bT=.5;return true}\n const camp=A.filter(o=>m.fr[uid(o)]>3)[0]")
R("if(!L.length)L=['blink'];\n","if(!L.length)L=['blink'];if(hard&&!camp){const sp=new Set(S0.slice(0,4)),G=L.filter(k=>sp.has(k)===(m.cyc%2===1));if(G.length)L=G}\n")
R("m.bT=(rage?.7:1.2)+Math.random()*.8;return true}","m.cyT=(m.cyT||0)+(m.cast>20?1.8:m.cast||0)+.5;m.bT=(hard?.3:rage?.5:.8)+Math.random()*(hard?.3:.5);return true}")
R("q=(m.d.lv<100?1.2:1)*(rage?.88:1);","q=(m.d.lv<100?1.2:1)*(rage?.88:1)*(1-.03*(m.fi||0));")
R("const WCYC=80,WWARN=5;","const WCYC0=80,WWARN=5,wcOf=m=>m.d.lv>=600?40:WCYC0; /* 7次からは無敵の奥義が2個あるので、全体攻撃も2倍 */")
R("const now=Date.now()/1000+(hash(m.type)%WCYC),slot","const WCYC=wcOf(m),now=Date.now()/1000+(hash(m.type)%WCYC),slot")
R("if(ph>1.5){m.wS=slot;return}m.wS=slot;","if(ph>1.5||m.bind>0){m.wS=slot;return}m.wS=slot;")
R("function mobShape(d,bob,m,white){const q=MOBD[m.type],","function mobShape(d,bob,m,white){const fk=formKey(m),q=MOBD[fk],")
R("im=white?mobSil(m.type):IM","im=white?mobSil(fk):IM")
R("const s='Lv.'+d.lv+' '+d.name;","const s='Lv.'+d.lv+' '+d.name+formName(m);")
R("rr(m.x-w/2,m.y-d.h-20,w*Math.max(0,m.hp/(m.mhp||d.hp)),7,3);cx.fill()}","rr(m.x-w/2,m.y-d.h-20,w*(d.boss?formBar(m):Math.max(0,m.hp/(m.mhp||d.hp))),7,3);cx.fill();const nf=BFORM[m.type];if(nf)for(let i=0;i<nf;i++){cx.fillStyle=i<(m.fi||0)?'rgba(0,0,0,.6)':'#ffd86a';cx.beginPath();cx.arc(m.x+w/2-5-i*11,m.y-d.h-27,3.6,0,7);cx.fill()}}\n if(m.bind>0&&!m.dying)bindDraw(m);else if(m.opn>0&&!m.dying)openDraw(m)")
R("const isLine=j=>lineage(P.job).includes(j);","""/* v166 10次：奥義は2分に1回・5秒・60回。1回分の合計は9次の奥義の4.4倍（かかる時間が4倍なので、1秒あたりは約1割増し） */
for(const j in JOBS)if(JOBS[j].tier===10){const T=s=>s.m*(s.hits||1)*(s.mh||1)*(1+(s.gr||.06)*(s.max-1)),u=SK[JOBS[j].skills.find(k=>SK[k].ult)],o=SK[JOBS[JOBS[j].from].skills.find(k=>SK[k].ult)];delete u.mh;Object.assign(u,{u5:1,cd:120,hits:60,n:40,r:1000,bk:1000,h:760,mp:Math.round(o.mp*2.2)});u.m=+(T(o)*4.4/60/(1+(u.gr||.06)*(u.max-1))).toFixed(5)}
const isLine=j=>lineage(P.job).includes(j);""")
# --- 10次の技の強さをそろえる（audit/sol10.py）［ボス用, 狩り用］
import json as _jq
R("/* v166 10次：奥義は2分に1回","const BAL10="+_jq.dumps(_jq.load(open('/home/claude/audit/bal10v.json')),separators=(',',':'))+";for(const j in BAL10)for(const k of JOBS[j].skills){const s=SK[k];if(s.m&&!s.ult&&s.t!=='mv')s.m=+(s.m*BAL10[j][s.bs?0:1]).toFixed(5)}\n/* v166 10次：奥義は2分に1回")
R("if(fx.length>420)fx.splice(0,fx.length-420);","if(fx.length>420){let n=fx.length-420;fx=fx.filter(f=>f.keep||n--<=0)}")
R("wipeTick(m);formTick(m,dt);","wipeTick(m);formTick(m,dt);pulseTick(m,dt);")
# ===== v167 DPSカウンター・ボス戦の結果（dps167.js） =====
R("let selSlot=0;",F('dps167.js')+"let selSlot=0;")
R("qalw:'クエストアラーム',","qalw:'クエストアラーム',dpsw:'DPSカウンター',")
R(" if(a==='qalw'){if(!e.repeat)qalToggle();return}"," if(a==='qalw'){if(!e.repeat)qalToggle();return}\n if(a==='dpsw'){if(!e.repeat)dpToggle();return}")
R('data-a="qalw"><span>クエストアラーム</span><kbd></kbd></button>','data-a="qalw"><span>クエストアラーム</span><kbd></kbd></button><button id="mdps" data-a="dpsw"><span>DPSカウンター</span><kbd></kbd></button>')
R("$('mqal').addEventListener('click',()=>qalToggle());","$('mqal').addEventListener('click',()=>qalToggle());$('mdps').addEventListener('click',()=>dpToggle());")
R(" m.hp-=d;if(m.d.room)myBD+=d;else shareHit(m,d);m.mine=1;m.hitT=.18;"," m.hp-=d;dpHit(m,d);if(m.d.room)myBD+=d;else shareHit(m,d);m.mine=1;m.hitT=.18;")
R("const d=Math.max(1,Math.round(P.atk*.3));m.hp-=d;","const d=Math.max(1,Math.round(P.atk*.3));m.hp-=d;dpHit(m,d);")
R("  if(M.bossRoom&&!bossClear)syncRoomBoss();","  if(M.bossRoom&&!bossClear)syncRoomBoss();dpTick();")
R("if(bossT<=0){toast('時間切れ…');","if(bossT<=0){dpRes(1);toast('時間切れ…');")
R("curRoom=rid;myBD=0;bossT=1200;bossClear=0;","curRoom=rid;myBD=0;bossT=1200;bossClear=0;dpFight();")
R("bd:BROOMS[mapId]?Math.round(myBD):0,","bd:BROOMS[mapId]?Math.round(myBD):0,dq:dpOut(),")
R("o.bd=Math.max(0,+r.bd||0);","o.bd=Math.max(0,+r.bd||0);o.dq=dpIn(r.dq);")
R("applyOpt(){fit();if(!playing)return;","applyOpt(){fit();if(!playing)return;dpShow();")
R(" if(!m.dying&&(m.hp<(m.mhp||d.hp)||d.boss)){const w=d.boss?160:54;"," if(!d.boss&&!m.dying)bindMobTx(m);\n if(!m.dying&&!d.boss&&(m.hp<(m.mhp||d.hp)||m.bind>0)){const w=54;")
_i=s.index("const nf=BFORM[m.type];if(nf)for(let i=0;i<nf;i++){cx.fillStyle=i<(m.fi||0)?");_j=s.index("}}\n",_i);s=s[:_i]+s[_j+1:]
_i=s.index("if(m.d.boss){cx.save();cx.textAlign='center';cx.font='800 18px",s.index("function bindDraw(m)"));_j=s.index("cx.restore()}}",_i);s=s[:_i]+s[_j+13:]
_i=s.index("cx.fillStyle='rgba(6,30,20,.75)';rr(m.x-62,y+7,124,9,4)");_j=s.index("for(let i=0;i<4;i++)",_i);s=s[:_i]+s[_j:]
_i=s.index("  if(M.bossRoom){const g=mobs.find(m=>m.d.room);cx.save();const bw=");_j=s.index("bx+bw,23);cx.restore()}\n",_i);s=s[:_i]+"  bossTop();\n"+s[_j+len("bx+bw,23);cx.restore()}\n"):]
# ===== v168 ボスの頭の上のバインドアイコン =====
R("openDraw(m)\n if(!m.dying&&(m.aggro>0||d.boss))","openDraw(m);if(d.boss&&!m.dying)bindIcon(m);\n if(!m.dying&&(m.aggro>0||d.boss))")
R("function openDraw(m){const k=m.opn/(m.opT||1),y=m.y-m.d.h-52,T=performance.now()/1000;","function openDraw(m){const hp=headPos(m),y=hp[1]-(bdLeft(m)>0?30:-10),T=performance.now()/1000;")
R("cx.strokeText('チャンス！',m.x,y);cx.fillText('チャンス！',m.x,y);","cx.strokeText('チャンス！',hp[0],y);cx.fillText('チャンス！',hp[0],y);")
# 技の暗転をなくす：暗い色で画面全体をぬるのをやめる（明るい光はそのまま）
R("let FXA=1;","let FXA=1;const drkC=c=>{const h=/^#([0-9a-f]{6})/i.exec(c);if(!h)return false;const n=parseInt(h[1],16);return(.3*(n>>16)+.59*(n>>8&255)+.11*(n&255))<120};\n")
R(" fl(c,a=.28,dl=0,l=.3){if(rem)return C;"," fl(c,a=.28,dl=0,l=.3){if(rem||drkC(c))return C;")
R("cx.save();cx.globalAlpha*=.4*a;cx.fillStyle=tint(c,-.82);cx.fillRect(cam.x-60,cam.y-60,VW+120,VH+120);cx.restore();for(let i=0;i<14;i++)","for(let i=0;i<14;i++)")
R(".a(0,.5,k=>{cx.globalAlpha*=1-k;cx.fillStyle='rgba(8,12,24,.72)';cx.fillRect(C.x-900,C.y-700,1800,900)})","")
R("C.a(.1,1.15,k=>{cx.globalAlpha*=Math.min(1,k*8,(1-k)*7);cx.fillStyle='rgba(4,6,12,.9)';cx.fillRect(C.x-1300,C.y-900,2600,1200)}).a(.45,.75,k=>","C.a(.45,.75,k=>")
R("[[120,'rgba(150,200,255,.35)'],[46,'#d8ecff'],[18,'#ffffff']]","[[120,'rgba(110,170,255,.5)'],[46,'#8ac0ff'],[18,'#ffffff']]")
R("10L6L-10 -6Z" if 0 else "P('M-54 -40Q0 -66 54 -40L10 6L-10 -6Z','#2a1440',3.4);P('M-54 40Q0 66 54 40L10 -4L-10 -14Z','#4a1a3a',3.4)","P('M-54 -40Q0 -66 54 -40L10 6L-10 -6Z','#8a5ad8',3.4);P('M-54 40Q0 66 54 40L10 -4L-10 -14Z','#e0507a',3.4)")
# ===== v169 効果音をファイルに（audio/se/）。読めない時は、今までの合成の音のまま =====
import os as _os
_sf=sorted(f[:-4] for f in _os.listdir('/home/claude/ra-online/audio/se') if f.endswith('.mp3'))
R("try{BUF[k]=await SEP.render(k)}catch(e){}seReady=1}","try{if(sfOk[k])continue;const b=await SEP.render(k);if(!sfOk[k])BUF[k]=b}catch(e){}seReady=1}\n/* v169 効果音ファイル（ElevenLabsで作ったもの）。読めたものから入れかえる */\nconst SEF="+repr(' '.join(_sf))+".split(' ');\nconst sfOk={};let sfP=0;async function seFiles(){if(sfP)return;sfP=1;const Q=[...SEF];await Promise.all([1,2,3,4].map(async()=>{while(Q.length){const k=Q.shift();try{const r=await fetch('audio/se/'+k+'.mp3?v='+VER);if(!r.ok)continue;const b=await r.arrayBuffer(),u=await new Promise((o,x)=>AC.decodeAudioData(b,o,x));BUF[k]=u;sfOk[k]=1}catch(e){}}}));sfP=2}")
R("async function loadSE(){const first=","async function loadSE(){seFiles();const first=")
R('id="tvr"><button id="pnb">','id="tvr"><a id="secr" href="https://elevenlabs.io" target="_blank" rel="noopener">効果音：elevenlabs.io</a><button id="pnb">')
# ===== v170 ドット絵エフェクト（px170.js） =====
R("const INK='#3a2a3c';","var PXF={on:0,act:0,cap:null};const INK='#3a2a3c';")
R("function A(d,f,s=INK,w=2){","function A(d,f,s=INK,w=2){if(PXF.cap){const b=pxPath(d);if(f&&s?1:pxIn(b[0],b[1],b[2],b[3])){pxCap(b[0],b[1],b[2],b[3],f||null);return}}")
R("function E(x,y,a,b,f,s=INK,w=2,r=0){","function E(x,y,a,b,f,s=INK,w=2,r=0){if(PXF.cap&&(f&&s&&!r&&a>3?1:pxIn(x-a,y-b,x+a,y+b))){pxCap(x-a,y-b,x+a,y+b,f||null);return}")
R("function BX(x,y,w,h,r,f,s=INK,lw=2){","function BX(x,y,w,h,r,f,s=INK,lw=2){if(PXF.cap&&(f&&s||pxIn(x,y,x+w,y+h))){pxCap(x,y,x+w,y+h,f||null);return}")
R("const x=c.getContext('2d');x.scale(k,k);swapCtx(x,fn);c.lw=w;c.lh=h;return c}","const x=c.getContext('2d'),q0=PXF.cap,q1=PXF.act;PXF.cap=null;PXF.act=0;x.scale(k,k);swapCtx(x,fn);PXF.cap=q0;PXF.act=q1;c.lw=w;c.lh=h;return c}")
R("let selSlot=0;",F('px170.js')+"let selSlot=0;")
R("if(f.t<0||f.t>=f.life||(f.o?OPT.fxOther:OPT.fxMe)<=0)continue;drawFxItem(f)}","if(f.t<0||f.t>=f.life||(f.o?OPT.fxOther:OPT.fxMe)<=0)continue;if(PXF.act){const t0=f.t;f.t=Math.min(f.life*.999,Math.floor(t0*PXF.fps)/PXF.fps);if(f.ty){PXF.ty=f.ty;PXF.col=f.cl;PXF.cap=[];PXF.k=f.t/f.life}drawFxItem(f);if(f.ty){pxFlush(f.t/f.life,f.dr||1);PXF.ty=PXF.col=null}f.t=t0}else drawFxItem(f)}")
R("fx.push({k:'cu',t:-delay,life,fn,o:rem?1:0});return C}","fx.push({k:'cu',t:-delay,life,fn,o:rem?1:0,ty:C.ty,cl:C.cl,dr:d});return C}")
R("const C=stage(x,y,d,{r:r/(sk.fz||1),h,T,rem,z:sk.fz}),f=SFXD[id];","const C=stage(x,y,d,{r:r/(sk.fz||1),h,T,rem,z:sk.fz}),f=SFXD[id];C.ty=PXK[id]||null;C.cl=sk.ic||null;")
R("const g=cx.globalAlpha;BLM.fl.push(()=>{cx.save();cx.globalAlpha=g;DR.flash(k,c,a*(OPT.post>0?.7:1));cx.restore()})","const g=cx.globalAlpha,px=PXF.act,ff=()=>{cx.save();cx.globalAlpha=g;DR.flash(px?Math.floor(k*4)/4:k,c,a*(px?.3:OPT.post>0?.7:1));cx.restore()};ff.fsh=1;BLM.fl.push(ff)")
R("const glow=(x,y,r,c,a=1)=>{const o=cx.globalAlpha;cx.globalAlpha=o*a;cx.globalCompositeOperation='lighter';","const glow=(x,y,r,c,a=1)=>{const o=cx.globalAlpha;if(PXF.act){const q=o*a;if(q<.12)return;const h=pR(c),g=cx.createRadialGradient(x,y,0,x,y,r*.85),z=Math.min(1,q);g.addColorStop(0,h[1]+'c8');g.addColorStop(.3,h[2]+'78');g.addColorStop(1,h[2]+'00');cx.fillStyle=g;cx.globalAlpha=z;cx.fillRect(x-r,y-r,r*2,r*2);cx.globalAlpha=o;return}cx.globalAlpha=o*a;cx.globalCompositeOperation='lighter';")
R("const mB=(n,X,Y,s,r,k,d,cy)=>{const a=cx.globalAlpha,T=cx.getTransform();","const mB=(n,X,Y,s,r,k,d,cy)=>{const a=cx.globalAlpha,T=cx.getTransform();if(PXF.act){if(a<.14||s<.12)return;const ty=PXF.ty,cl=PXF.col,lf=PXF.k;BLM.fl.push(()=>{cx.save();cx.setTransform(T);cx.globalAlpha=a>.5?1:a;if(cy!==undefined){cx.beginPath();cx.rect(X-1500,cy-1800,3000,1800);cx.clip()}PXF.ty=ty;PXF.col=cl;pxMo(n,X,Y,s,r,k,d,lf);PXF.ty=PXF.col=null;cx.restore()});return}")
R("mo(q.mo,X,Y,.95*g,0,t,d)}","PXF.act?pxMo(q.mo,X,Y,.95*g,0,t,d):mo(q.mo,X,Y,.95*g,0,t,d)}")
R("function drawProj(pr){","function drawProj(pr){if(PXF.act&&!pr.pxd){const ty=PXK[pr.sk.id];if(ty){pr.pxd=1;PXF.ty=ty;PXF.col=pr.sk.ic;PXF.cap=[];const T=cx.getTransform();try{drawProj(pr)}finally{pr.pxd=0;pxFlush((performance.now()/400)%1,pr.dir||1);PXF.ty=PXF.col=null}return}}")
R("c=cr?'#ff8ae0':(sk&&sk.ic)||'#ffe0a0'","c=cr&&!PXF.on?'#ff8ae0':(sk&&sk.ic)||'#ffe0a0'")
R("n:4,c:'#ffd0f4',v:[20,110]","n:4,c:PXF.on?'#ffffff':'#ffd0f4',v:[20,110]")
R("C.p({k:'spark',c:'#ffd0f4',n:6,x,y,v:[120,280],l:.4})}","C.p({k:'spark',c:PXF.on?'#ffffff':'#ffd0f4',n:6,x,y,v:[120,280],l:.4})}")
R("const ptS=(k,c0)=>{","const ptM={star:'spark',coin:'dot',paper:'shard',note:'dot',smile:'dot',moon:'spark',plus:'spark',rock:'shard'},ptS=(k,c0)=>{if(PXF.act&&PXF.col){if(ptM[k])k=ptM[k];if(pxGr(c0))c0=pR(PXF.col)[1]}")

R(" img(im,x,y,s,rot,fx=1){if(!im||!im.complete||!im.naturalWidth)return;"," img(im,x,y,s,rot,fx=1){if(!im||!im.complete||!im.naturalWidth)return;if(PXF.cap){if(cx.globalAlpha>.16){const g=pxElem(PXF.ty||'star',PXF.col||'#cfe0ff',Math.min(3.2,s*.72),Math.floor(((performance.now()/420)%1)*4.99),1);pxPut(g,x,y,PXF.ty==='slash'||PXF.ty==='lance'?rot:0)}return}")
R("const stamp=(","const stamp0=(") if 0 else None
# ===== v170 音の大きさとタイミング =====
R("const c=AC.createDynamicsCompressor();c.threshold.value=-14;c.ratio.value=5;c.connect(AC.destination);SEOUT=c;loadSE()","SEOUT=seBus(AC);loadSE()")
R("let SEOUT=null,seReady=0;","""let SEOUT=null,seReady=0;
/* 効果音の出口：いくつ重なっても急に大きくならないようにおさえる */
function seBus(C,to){const c=C.createDynamicsCompressor(),g=C.createGain();c.threshold.value=-11;c.knee.value=4;c.ratio.value=12;c.attack.value=.002;c.release.value=.12;g.gain.value=SEPOST;c.connect(g);g.connect(to||C.destination);return c}
/* 音ごとに「聞こえる大きさ」と「鳴り始め」をはかって、同じ大きさ・すぐ鳴るようにそろえる */
const SEPOST=.4,SEM=new WeakMap(),SEKEEP={charge:1,wind:1,swing:1},SEUP={hs1:1.1,hs2:1.1,hl1:1.1,hl2:1.1,hc1:1.05,hc2:1.05,hf1:1.1,hf2:1.1,ht1:1.05,ht2:1.05,hit:.8,hit2:.8,hit3:.8,hit4:.8,crit:.95,crit2:.95,kill:.8,firework:1.6,bow:1.4,swing:1.2,dice:1.2};
function seMeas(k){const b=BUF[k];let m=SEM.get(b);if(m)return m;const x=b.getChannelData(0),sr=b.sampleRate,W=Math.floor(sr*.2),n=x.length,E=new Float32Array(Math.ceil(n/48)+1);let a1=0,a2=0,b1=0,b2=0,c1=0,c2=0,d1=0,d2=0,S=0,M=0;const Y=new Float32Array(n);
 for(let i=0;i<n;i++){const v=x[i],y=1.53512486*v-2.69169619*a1+1.19839281*a2+1.69065929*b1-.73248077*b2;a2=a1;a1=v;b2=b1;b1=y;const z=y-2*c1+c2+1.99004745*d1-.99007225*d2;c2=c1;c1=y;d2=d1;d1=z;Y[i]=z*z;S+=Y[i];if(i>=W)S-=Y[i-W];if(S>M)M=S}
 let pk=0;const H=Math.floor(sr*.005);for(let i=0,j=0;i+H<n;i+=48,j++){let q=0;for(let t=0;t<H;t+=4){const v=x[i+t];q+=v*v}E[j]=q;if(q>pk)pk=q}let on=0;while(on<E.length&&E[on]<pk*.2)on++;
 const L=-.691+10*Math.log10(M/W+1e-9),g=Math.max(.25,Math.min(5,Math.pow(10,(-17-L)/20)));m={g:g*(SEUP[k]||1),off:SEKEEP[k]?0:Math.max(0,on*48/sr-.018)};SEM.set(b,m);return m}""")
R("g.gain.value=OPT.se*vol*.8;g.connect(SEOUT||a.destination);","const q=seMeas(k),V=OPT.se*Math.pow(Math.max(0,vol),.6)*.8*q.g,t0=a.currentTime;if(q.off){g.gain.setValueAtTime(0,t0);g.gain.linearRampToValueAtTime(V,t0+.006)}else g.gain.value=V;g.connect(SEOUT||a.destination);")
R("s.playbackRate.value=rate*(1+(Math.random()-.5)*2*v);s.connect(g);s.start();","s.playbackRate.value=rate*(1+(Math.random()-.5)*2*v);s.connect(g);s.start(0,q.off);")
SUB("OPT.bgm*.6","OPT.bgm*.6*bgmG()")
R("function bgmVol(){","const BGMG={title:1,town:.93,field1:.92,field2:.91,forest:.91,boss:.83};function bgmG(){const m=bgmEl&&/audio\\/(\\w+)\\.mp3/.exec(bgmEl.src);return m&&BGMG[m[1]]||1}\nfunction bgmVol(){")
# 音を絵の時計で鳴らす＋ぶつかる音は当たる瞬間に合わせる
R("const g=()=>sfx(n,v*(rem?.45:1),rate);delay?setTimeout(g,delay*1000):g();return C},","(C.q=C.q||[]).push([n,v*(rem?.45:1),rate,delay]);if(C.q.length===1)queueMicrotask(()=>{const Q=C.q,I=C.im;C.q=null;for(const q of Q){if(I.length&&SEHIT.has(q[0])){let b=q[3],z=.36;for(const t of I){const e=Math.abs(t-q[3]);if(e<z){z=e;b=t}}q[3]=b}q[3]>.012?SEQ.push([q[3],q]):sfx(q[0],q[1],q[2])}});return C},")
R("/* 1回の技の「舞台」。","const SEQ=[],SEHIT=new Set(['boom','slam','bolt','hammer','taiko','crit','glass','firework','punch','clang','ice','bossdie','hit']);\n/* 1回の技の「舞台」。")
R("T:o.T||[],rem,\n","T:o.T||[],rem,im:[],\n")
for f,sig in (("burst"," b(bx,by,r,c,dl=0,n=9,l=.3){"),("shock"," sh(bx,by,r,c,dl=0,l=.45,w=8){"),("pillar"," pil(bx,by,w,h,c,dl=0,l=.55){"),("bolt"," bol(bx,by,h,c,dl=0,l=.38){")):
  R(sig,sig+"this.im.push(dl);")
R(" for(const f of fx){f.t+=dt;"," if(SEQ.length)for(let i=SEQ.length-1;i>=0;i--){const s=SEQ[i];if((s[0]-=dt)<=0){SEQ.splice(i,1);sfx(s[1][0],s[1][1],s[1][2])}}\n for(const f of fx){f.t+=dt;")
R("Math.floor(t0*PXF.fps)/PXF.fps)","(Math.floor(t0*PXF.fps)+.5)/PXF.fps)")

R("const arw=(X,Yy,an,s,c,h)=>{","const arw=(X,Yy,an,s,c,h)=>{if(PXF.act){cx.save();cx.translate(X,Yy);cx.rotate(an);pSpear(46*s,7*s,pR(c));cx.restore();return}")
# ===== v172 翼と羽 =====
R("let selSlot=0;",F('wing172.js')+"let selSlot=0;")
R("const pxMo=(n,X,Y,s,r,k,d,life)=>s>1.75","const pxMo=(n,X,Y,s,r,k,d,life)=>PXW[n]?pxWing(PXW[n],X,Y,s,r,k,d,life):s>1.75")
R("if(id==='amagake'||id==='dawnwing')C.a(0,.36,q=>DR.wing(x1,y1-42,.75,.2+q*.8));","{const w=!i&&wgKind(id,s.name);if(w)C.a(0,.5,q=>DR.wing(rem?x1:P.x,(rem?y1:P.y)-40,.95,.1+q*.88,w[1]||c,w[0]))}")
R("C.cir(X,Y,s.r*.7,cc,6,.6,w)}C.s('tele'","C.cir(X,Y,s.r*.7,cc,6,.6,w)}{const w=wgKind(id,s.name);if(w)C.a(.08,.75,q=>DR.wing(x1,y1-42,1.15,q,w[1]||c,w[0]))}C.s('tele'")
R("(P&&!rem?P.y:y0)-42,1.15,q,c))","(P&&!rem?P.y:y0)-42,1.15,q,c,(wgKind(id,s.name)||['feather'])[0]))")
R("DR.wing(o.x-o.dir*3,o.y-34,s,.46+f*.07,[","wingPair('feather',o.x-o.dir*3,o.y-38,s*.72,.92+f*.08,f*1.5,[")
R("[t]);cx.restore()}\nfunction wingBar","[t]);cx.restore()}\nfunction wingBar") if 0 else None
s0="translate(-32 -32)\">${p('M8 50Q6 20 34 8Q52 2 60 6Q56 14 48 18Q58 18 58 22Q52 30 42 32Q50 34 48 38Q40 46 28 45Q18 45 8 50Z',c)+l('M14 44Q22 26 46 18M20 44Q30 36 42 32',sh(c,-.28),2.2)}</g>`;"
R(s0,"translate(-32 -32)\">${wngSvg(c)}</g>`;")
R("const wng=(c,x=32,","""const wngSvg=c=>{if(c.length===4)c="#"+c[1]+c[1]+c[2]+c[2]+c[3]+c[3];const D=Math.PI/180,o=[],q=(X,Y,a,L,w,f)=>{const C=Math.cos(a*D),S=Math.sin(a*D),t=(u,v)=>(X+C*u-S*v).toFixed(1)+' '+(Y+S*u+C*v).toFixed(1);return `<path d="M${t(0,-w*.3)}Q${t(L*.5,-w)} ${t(L,w*.3)}Q${t(L*.55,w*1.1)} ${t(0,w*.4)}Z" fill="${f}" stroke="${sh(c,-.62)}" stroke-width="1.3" stroke-linejoin="round"/>`};
 for(let i=0;i<7;i++){const u=i/6;o.push(q(32-u*3,19+u*4,-58+u*112,[29,33,33,30,27,24,20][i],3.6,i%2?sh(c,-.1):c))}for(let i=0;i<5;i++){const u=i/4;o.push(q(29-u*17,23+u*21,58+u*28,22-u*7,3.5,i%2?sh(c,-.1):c))}for(let i=0;i<7;i++){const u=i/6;o.push(q(32-u*20,20+u*24,-30+u*110,14-u*4,3.2,sh(c,i%2?.35:.2)))}
 return o.join('')+`<path d="M10 49Q13 33 23 27Q30 23 34 16" fill="none" stroke="#7a4a10" stroke-width="5.4" stroke-linecap="round"/><path d="M10 49Q13 33 23 27Q30 23 34 16" fill="none" stroke="#ffd060" stroke-width="3" stroke-linecap="round"/><circle cx="32" cy="20" r="3.6" fill="#3a8af0" stroke="#7a4a10" stroke-width="1.2"/><circle cx="31" cy="19" r="1.2" fill="#fff"/>`};
const wng=(c,x=32,""")
# ===== v173 当たる範囲とエフェクトを合わせる =====
R("C.ty=PXK[id]||null;C.cl=sk.ic||null;","C.ty=PXK[id]||null;C.cl=sk.ic||null;if(/^(melee|zone|dash)$/.test(sk.t)){const da=sk.t==='dash',e=x+d*(da?(sk.dist||0)+r*.5:r),k0=x-d*(sk.bk||0);C.bx={l:Math.min(k0,e)-10,r:Math.max(k0,e)+10,t:y-h,b:y+6+dn,x,y};rngWave(C,sk)}const fs=FXS[id];if(fs&&PXF.on)C.r*=fs;")
R("ty:C.ty,cl:C.cl,dr:d});return C}","ty:C.ty,cl:C.cl,bx:C.bx,dr:d});return C}")
R("const SEQ=[],SEHIT","""const FXS=globalThis.FXS={};
/* 足もとを、当たる範囲のはしまで走る光 */
function rngWave(C,sk){if(!PXF.on)return;if(sk.ult){const b=C.bx,c=sk.ic||'#a8d0ff',n=C.rem?2:4;for(const[e,s]of[[b.l,-1],[b.r,1]])for(let i=0;i<n;i++){const f=(i+1)/n,X=C.x+(e-s*16-C.x)*(.3+.7*f),t=.1+f*.3;C.a(t,.62,k=>DR.pillar(X,C.y,34+f*20,Math.min(560,(b.b-b.t)*.98),k,i%2?pR(c)[1]:c)).a(t+.04,.36,k=>DR.burst(X,C.y-26,46+f*22,k,c,11,i))}}const b=C.bx,c=sk.ic||'#a8d0ff',u=sk.ult,H=u?92:Math.min(56,24+(b.r-b.l)*.035),y=C.y;C.a(0,u?.62:.4,k=>{const R=pR(c),q=eo(Math.min(1,k*2.1)),a=k>.5?1-(k-.5)*2:1;if(a<=0)return;cx.save();for(const[e,s]of[[b.l,-1],[b.r,1]]){const X=C.x+(e-C.x)*q,L=Math.abs(X-C.x);if(L<8)continue;const x0=C.x+(X-C.x)*Math.max(0,k*1.5-.35);
  let g=cx.createLinearGradient(x0,0,X,0);g.addColorStop(0,R[2]+'00');g.addColorStop(.7,R[2]+'90');g.addColorStop(1,R[1]);cx.globalAlpha=a*.85;cx.fillStyle=g;cx.beginPath();cx.moveTo(x0,y+3);cx.lineTo(X,y+4);cx.lineTo(X,y-5);cx.lineTo(x0,y);cx.fill();
  const h=H*(k<.24?k/.24:1)*(1-k*.35);for(const[w,z,f]of[[1,1,R[2]+'80'],[.62,.82,R[1]+'d0'],[.3,.6,R[0]]]){cx.globalAlpha=a;cx.fillStyle=f;cx.beginPath();cx.moveTo(X-s*h*.95*w,y+3);cx.quadraticCurveTo(X-s*h*.16*w,y-h*.2*z,X-s*2,y-h*z);cx.quadraticCurveTo(X+s*3,y-h*.3*z,X,y+4);cx.fill()}if(!u&&b.b-b.t>120){const n=Math.max(4,Math.min(9,Math.round((b.r-b.l)/62)));for(let i=0;i<n;i++){const z=pH(i,b.l),v=k*1.5-i/n*.35;if(v<=0||v>=1)continue;const x=b.l+14+(b.r-b.l-28)*(i+.25+z*.5)/n,top=b.b-(b.b-b.t)*(.72+z*.28)*eo(v*1.6),bt=b.b-(b.b-b.t)*Math.max(0,v*1.5-.5)*.9,g=cx.createLinearGradient(0,bt,0,top);if(bt-top<4)continue;g.addColorStop(0,R[2]+'00');g.addColorStop(.7,R[1]+'a0');g.addColorStop(1,'#ffffff');cx.globalAlpha=(1-v)*.8;cx.fillStyle=g;const w=1.4+z*2;cx.beginPath();cx.moveTo(x-w,bt);cx.lineTo(x,top);cx.lineTo(x+w,bt);cx.fill()}}}cx.restore()})}
/* 当たる範囲の外の光を、ふわっと消す */
let RM=null,RT=null;function rngMask(S){const W=cx.canvas.width,H=cx.canvas.height,q=6,w=Math.ceil(W/q),h=Math.ceil(H/q);if(!RM){RM=document.createElement('canvas');RT=document.createElement('canvas')}if(RM.width!==w||RM.height!==h){RM.width=RT.width=w;RM.height=RT.height=h}const m=RM.getContext('2d'),t=RT.getContext('2d'),T=cx.getTransform();m.clearRect(0,0,w,h);const X=v=>(v*T.a+T.e)/q,Y=v=>(v*T.d+T.f)/q,sd=(a,b,ma,mb,f)=>{const L=a-ma-f,R=b+mb+f,g=[[0,0],[f/(R-L),1],[1-f/(R-L),1],[1,0]];return[L,R,g]};
 for(const b of S){const A=sd(b.l,b.r,b.x-b.l<140&&b.x-b.l>=0?50:24,b.r-b.x<140&&b.r-b.x>=0?50:24,64),B=sd(b.t,b.b,8,62,60);t.globalCompositeOperation='source-over';t.clearRect(0,0,w,h);let g=t.createLinearGradient(X(A[0]),0,X(A[1]),0);for(const[o,a]of A[2])g.addColorStop(Math.max(0,Math.min(1,o)),`rgba(0,0,0,${a})`);t.fillStyle=g;t.fillRect(X(A[0]),0,X(A[1])-X(A[0]),h);t.globalCompositeOperation='destination-in';g=t.createLinearGradient(0,Y(B[0]),0,Y(B[1]));for(const[o,a]of B[2])g.addColorStop(Math.max(0,Math.min(1,o)),`rgba(0,0,0,${a})`);t.fillStyle=g;t.fillRect(0,0,w,h);m.drawImage(RT,0,0)}
 cx.save();cx.setTransform(1,0,0,1,0,0);cx.globalAlpha=1;cx.globalCompositeOperation='destination-in';cx.imageSmoothingEnabled=true;cx.drawImage(RM,0,0,w*q,h*q);cx.restore()}
const SEQ=[],SEHIT""")
R('for(const f of fx){f.t+=dt;if(f.t<0||f.t>=f.life||(f.o?OPT.fxOther:OPT.fxMe)<=0)continue;if(PXF.act){const t0=f.t;f.t=Math.min(f.life*.999,(Math.floor(t0*PXF.fps)+.5)/PXF.fps);if(f.ty){PXF.ty=f.ty;PXF.col=f.cl;PXF.cap=[];PXF.k=f.t/f.life}drawFxItem(f);if(f.ty){pxFlush(f.t/f.life,f.dr||1);PXF.ty=PXF.col=null}f.t=t0}else drawFxItem(f)}','for(const f of fx)f.t+=dt;const bxS=new Set();if(PXF.act)for(const f of fx)if(f.bx&&f.t>=0&&f.t<f.life)bxS.add(f.bx);for(const ps of bxS.size?[1,0]:[0]){for(const f of fx){if(bxS.size&&!!f.bx!==!!ps)continue;if(f.t<0||f.t>=f.life||(f.o?OPT.fxOther:OPT.fxMe)<=0)continue;if(PXF.act){const t0=f.t;f.t=Math.min(f.life*.999,(Math.floor(t0*PXF.fps)+.5)/PXF.fps);if(f.ty){PXF.ty=f.ty;PXF.col=f.cl;PXF.cap=[];PXF.k=f.t/f.life}drawFxItem(f);if(f.ty){pxFlush(f.t/f.life,f.dr||1);PXF.ty=PXF.col=null}f.t=t0}else drawFxItem(f)}if(ps){const D=BLM.fl.splice(0),K=[];for(const g of D)if(g.fsh)K.push(g);else{cx.save();g();cx.restore()}BLM.fl.push(...K);rngMask(bxS)}}')

# ===== v173 当たった音：4種類をまわして、鳴らしすぎない =====
R("const SEF='air ","const SEF='hit2 hit3 hit4 crit2 air ")
R("const a=AC;if(!a||!OPT.se||!BUF[k])return;const now=performance.now();if(now-(lastPlay[k]||0)<45)return;lastPlay[k]=now;","""const a=AC;if(!a||!OPT.se||!BUF[k])return;const now=performance.now();if(now-(lastPlay[k]||0)<(SEGAP[k]||45))return;
 if(k==='hit'||k==='crit'){const H=HTS;if(now-H.t>420)H.n=0;/* 会心のすぐあとの普通の音は重ねない */if(k==='hit'&&now-(lastPlay.crit||0)<165)return;lastPlay[k]=now;if(k==='crit')lastPlay.hit=now;H.n++;H.t=now;
  vol*=1/(1+Math.min(14,H.n-1)*.055);rate*=1+Math.min(12,H.n-1)*.012;/* 続けて当てると、少しずつ高く・ひかえめに */const V=k==='hit'?['hit','hit2','hit3','hit4']:['crit','crit2'],L=V.filter(q=>sfOk[q]&&BUF[q]&&q!==H.l);if(L.length)k=H.l=L[Math.floor(Math.random()*L.length)]}else{if(ATK.has(k)){const Q=HTS.q=(HTS.q||[]).filter(t=>now-t<300);if(Q.length>=(vol>=.95?4:3))return;Q.push(now)}lastPlay[k]=now}""")
R("let SEOUT=null,seReady=0;","let SEOUT=null,seReady=0;const HTS={n:0,t:0,l:''},SEGAP={hit:125,crit:185,kill:170,coin:110,item:110,jackpot:500},ATK=new Set('slash slash2 blade thrust zap glass stars boom bolt dash swing magic fireball ice chain punch hammer bow bowH volley throw ping fan firework taiko tele flower fan psn fall wind nature dark holy air gravity bell song clock cheer charge ping flower'.split(' '));for(const k of ATK)SEGAP[k]=125;")

# ===== v174 当たった音：1つの技に1回、系統ごとの音 =====
R("const SEF='hit2 ","const SEF='hs1 hs2 hl1 hl2 hc1 hc2 hf1 hf2 ht1 ht2 hit2 ")
R("d,cr?'c':'n');sfx(cr?'crit':'hit',cr?.55:.4);if(OPT.fxMe>0&&(!idx||fx.length<150))hitFx(m,cr,sk);","d,cr?'c':'n');hitSnd(sk,cr,idx);if(OPT.fxMe>0&&(!idx||fx.length<150))hitFx(m,cr,sk);")
R("d,cr?'c':'n');sfx(cr?'crit':'hit',cr?.55:.4);if(OPT.fxMe>0&&(!idx||fx.length<150))hitFx(f,cr,sk)}","d,cr?'c':'n');hitSnd(sk,cr,idx);if(OPT.fxMe>0&&(!idx||fx.length<150))hitFx(f,cr,sk)}")
R("const HTS={n:0,t:0,l:''}","""/* 何回当たっても、技1つにつき「はじめの1発」をしっかり鳴らす。長い連打は、とちゅうで小さくもう1回だけ */
const HSF={slash:'hs',lance:'hl',crystal:'hc',flame:'hf',star:'ht'},HSK={},HSG={t:0,c:0,i:0};
function hitSnd(sk,cr,idx){const now=performance.now(),id=sk&&sk.id||'basic',h=HSK[id]=HSK[id]||{t:0,n:0};if(now-h.t>420)h.n=0;const gap=h.n?300:0;if(h.n>=2||now-h.t<gap||now-HSG.t<115)return;if(!h.n||now-h.t>=300){const first=!h.n;h.n++;h.t=now;HSG.t=now;
 const f=HSF[typeof PXK!=='undefined'&&PXK[id]]||'hs',k=f+(1+(HSG.i++&1));if(!sfOk[k]){sfx(cr?'crit':'hit',.5);return}const v=.92+Math.random()*.16;sfx(k,(first?.72:.4)*v,.97+Math.random()*.06);if(cr&&first&&now-HSG.c>330){HSG.c=now;sfx('crit',.42,1.02)}}}
const HTS={n:0,t:0,l:''}""")
# ===== v175 アイテムを拾った時のキラーン =====
R("const SEF='hs1 ","const SEF='kira1 kira2 kiraR hs1 ")
R("let pkMute=0;\n","""let pkMute=0,pkIt=0;const PKC={t:0,n:0};
/* 続けて拾うと、少しずつ高くなる。ユニーク以上の装備は長いキラーン */
function pkSnd(it){const n=performance.now();if(it.cat==='eq'&&it.r>=3&&sfOk.kiraR){PKC.t=n;sfx('kiraR',.8);return}if(n-PKC.t>900)PKC.n=0;PKC.t=n;const i=PKC.n++;const k=i&1?'kira2':'kira1';if(!sfOk[k]){sfx('item',.6);return}sfx(k,.62,Math.pow(2,[0,0,2,2,4,4,5,5,7][Math.min(8,i)]/12))}
""")
R("if(!pkMute)sfx('item',.6);c.fly=1;c.ft=.15;slog(`アイテムを","if(!pkMute)pkSnd(it);else if(!pkIt||it.cat==='eq'&&(pkIt.cat!=='eq'||it.r>pkIt.r))pkIt=it;c.fly=1;c.ft=.15;slog(`アイテムを")
R("{let gd=0,k=0;pkMute=0;","{let gd=0,k=0;pkMute=0;pkIt=0;const one=PKC.t;")
R("pkMute=1;if(pd.magnet)c.ft=.35}});pkMute=0;","pkMute=1;if(pd.magnet)c.ft=.35}});pkMute=0;if(pkIt&&(PKC.t===one||pkIt.cat==='eq'&&pkIt.r>=3))pkSnd(pkIt);")
R("if(addItem(it)){sfx('item',.6);popText(P.x,P.y-80,nm","if(addItem(it)){pkSnd(it);popText(P.x,P.y-80,nm")
R("popText(p.x,p.y-80,best.v+' G','#ffe08a',14);best.fly=1;","popText(p.x,p.y-80,best.v+' G','#ffe08a',14);sfx('coin',.6);best.fly=1;")
R("best.fly=1;best.ft=.15;ownDone(best);popText(p.x,p.y-80,itName(it)","pkSnd(it);best.fly=1;best.ft=.15;ownDone(best);popText(p.x,p.y-80,itName(it)")
R("SEGAP={hit:125,","SEGAP={kira1:70,kira2:70,hit:125,")
# ===== v176 狩りの動画6本を測って：音の数をへらし、技は「うねり」で聞かせる =====
R("const SEF='kira1 ","const SEF='ws wl wc wf wt kira1 ")
R("const HSF={slash:'hs'","""const WSF={slash:'ws',lance:'wl',crystal:'wc',flame:'wf',star:'wt'},WSG={t:0,l:''};
/* 自分の攻撃技：ひとつながりの広い音を1回。何個も一斉に出しても、重ねすぎない */
function washSnd(id,sk){if(!sk.m||sk.ult)return;const n=performance.now(),big=(sk.hits||1)>=3||(sk.n||1)>=4;if(!big||n-WSG.t<560)return;const k=WSF[PXK[id]]||'ws';if(!sfOk[k])return;WSG.t=n;sfx(k,sk.n>1?.8:.7,.95+Math.random()*.1)}
const HSF={slash:'hs'""")
R("rngWave(C,sk)}","rngWave(C,sk)}if(!rem&&PXF.on!==undefined&&/^(melee|zone|dash|proj)$/.test(sk.t))washSnd(id,sk);")
R("now-HSG.t<115)return","now-HSG.t<290)return");R("now-HSG.c>330","now-HSG.c>900")
R("sfx(k,(first?.72:.4)*v,","sfx(k,(first?.6:.3)*v,")
R("crit:185,kill:170,","crit:185,kill:380,")
R("if(Q.length>=(vol>=.95?4:3))return;Q.push(now)}","if(Q.length>=(vol>=.95?2:1))return;Q.push(now);if(now-WSG.t<520&&vol<.95)vol*=.42}")
R("for(const k of ATK)SEGAP[k]=125;","for(const k of ATK)SEGAP[k]=260;")
# ===== v177 拾う音は、いつも同じ高さ =====
R("if(n-PKC.t>900)PKC.n=0;PKC.t=n;const i=PKC.n++;const k=i&1?'kira2':'kira1';if(!sfOk[k]){sfx('item',.6);return}sfx(k,.62,Math.pow(2,[0,0,2,2,4,4,5,5,7][Math.min(8,i)]/12))}","PKC.t=n;if(!sfOk.kira1){sfx('item',.6);return}sfx('kira1',.62)}")
R("/* 続けて拾うと、少しずつ高くなる。ユニーク以上","/* いつも同じ音・同じ高さ。ユニーク以上")
R("s.playbackRate.value=rate*(1+(Math.random()-.5)*2*v);","s.playbackRate.value=/^(kira|coin$|item$)/.test(k)?1:rate*(1+(Math.random()-.5)*2*v);")
# ===== v178 拾う音を軽く =====
R("sfx('kira1',.62)","sfx('kira1',.42)");R("sfx('kiraR',.8)","sfx('kiraR',.6)")
# ===== v181 戦いの音はv176の大きさ・鳴り方に戻す（v179・v180の変更は取り消し。タムの部品だけ音の方でぬいた） =====
# ===== v182 ワールドマップのタブ：上に世界、下にその世界の地方だけ =====
R("""<button data-wr="#0">下の世界</button><button data-wr="#1">上の世界</button><button data-wr="#2">白紙の世界</button>${WORLD.map(r=>`<button data-wr="${r.id}" style="--c:${r.c}">${r.name}</button>`).join('')}</div>""",
"""${['下の世界','上の世界','白紙の世界'].map((n,i)=>`<button data-wr="#${i}" data-pg="${i}"><b>${n}</b><small>${wmSpan(WORLD.filter(r=>wmPg(r.maps[0])===i))}</small><em class="hr">ココ</em></button>`).join('')}</div>
 <div class="wma"><button data-wa="1"><b>🗺 全体を見る</b><small>地図をぜんぶ</small></button>${WORLD.slice().sort((a,b)=>wmLo(a)-wmLo(b)).map(r=>`<button data-wr="${r.id}" data-rp="${wmPg(r.maps[0])}" style="--c:${r.c}"><b>${r.name}</b><small>${wmSpan([r])}</small><em class="hr">ココ</em><em class="ft">おすすめ</em></button>`).join('')}</div>""")
R("function wmPlace(anim){","""const wmLvs=R=>R.flatMap(r=>r.maps.map(wmLv).filter(Boolean).flat()),wmLo=r=>Math.min(...wmLvs([r])),wmSpan=R=>{const l=wmLvs(R);return l.length?`Lv.${Math.min(...l)}〜${Math.max(...l)}`:''};
/* タブの印：今いる所（ココ）と、今のレベルに合う所（おすすめ） */
function wmTabs(){const w=WIN.wmapw.body,s=WMS,pg=s.pg||0,hr=WMR[mapId],fr=new Set(wmFit().map(m=>WMR[m]&&WMR[m].id));
 w.querySelectorAll('[data-pg]').forEach(b=>{b.classList.toggle('on',+b.dataset.pg===pg);b.classList.toggle('here',!!hr&&wmPg(hr.maps[0])===+b.dataset.pg)});
 w.querySelectorAll('[data-rp]').forEach(b=>{b.hidden=+b.dataset.rp!==pg;b.classList.toggle('on',b.dataset.wr===s.r);b.classList.toggle('here',!!hr&&hr.id===b.dataset.wr);b.classList.toggle('fit',fr.has(b.dataset.wr))});
 const a=w.querySelector('[data-wa]');if(a)a.classList.toggle('on',!s.r)}
function wmPlace(anim){""")
R("w.querySelectorAll('[data-wr]').forEach(b=>b.classList.toggle('on',(b.dataset.wr||null)===(s.r||'#'+(s.pg||0))));","wmTabs();")
R("q('[data-wr]',b=>b.addEventListener('click',()=>wmView(b.dataset.wr||null)));","q('[data-wr]',b=>b.addEventListener('click',()=>wmView(b.dataset.wr||null)));q('[data-wa]',b=>b.addEventListener('click',()=>wmView(null)));")
R(" wmInfo();\n}\nfunction warpTo("," wmTabs();wmInfo();\n}\nfunction warpTo(")
R("(innerHeight-(two?158:360))*1.6)","(innerHeight-(innerHeight<=460?158:two?236:430))*1.6)")
R("div.wmb{flex-wrap:wrap;overflow:visible}",""".wmx div.wmb{display:grid;grid-template-columns:repeat(3,1fr);gap:5px;margin:0;overflow:visible;padding:7px 6px 0;box-sizing:border-box;border-bottom:3px solid #e8b04a}
.wmx .wmb button{position:relative;padding:6px 4px 5px;border-radius:9px 9px 0 0;border:1px solid #4a6a8a;border-bottom:0;background:#1a2c42;color:#b8c8dc;text-align:center;line-height:1.2}
.wmx .wmb button b{display:block;font-size:14px}.wmx .wmb button small{font-size:10.5px;color:#8fa6c0!important}
.wmx .wmb button.on{background:linear-gradient(#ffe08a,#e8b04a);color:#2a1c08;border-color:#fff0c0}.wmx .wmb button.on small{color:#5a3e10!important}
.wma{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));grid-auto-rows:38px;gap:5px;width:var(--mw);box-sizing:border-box;min-height:93px;margin-bottom:7px;padding:6px;border-radius:0 0 9px 9px;background:rgba(232,176,74,.16);align-content:start}
.wma button{position:relative;padding:3px 4px 3px 9px;border-radius:7px;border:1px solid #3a5674;border-left:5px solid var(--c,#e8eef8);background:#16283c;color:#fff;text-align:left;line-height:1.2;min-width:0}.wma button[hidden]{display:none}
.wma button b{display:block;font-size:12px;white-space:nowrap;overflow:hidden}.wma button small{font-size:10px;color:#a8bcd4!important;white-space:nowrap}
.wma button:hover,.wmx .wmb button:not(.on):hover{background:#2a4664}
.wma button.on{background:var(--c,#e8eef8);border-color:#fff;color:#1a1208;box-shadow:0 0 0 2px #fff}.wma button.on small{color:#3a2c18!important}
.wmb em,.wma em{display:none;position:absolute;top:-6px;right:-2px;z-index:1;font-style:normal;font-size:9.5px;font-weight:900;line-height:13px;padding:0 5px;border-radius:7px;border:1px solid #fff;color:#fff;pointer-events:none}.wmb em.hr,.wma em.hr{background:#ff5a4a}.wma em.ft{background:#1f9a3c}
.wmb .here em.hr,.wma .here em.hr,.wma .fit em.ft{display:block}.wma em{border:0;line-height:14px;right:3px}.wma em.hr{top:3px}.wma em.ft{top:auto;bottom:3px}.wmb em.hr{top:4px;right:5px}
.wmx.one .wma{grid-template-columns:repeat(4,minmax(0,1fr));grid-auto-rows:34px;gap:5px 4px;padding:6px 4px}.wmx.one .wma button{padding:2px 2px 2px 5px;border-left-width:4px}.wmx.one .wma button b{font-size:10.5px;letter-spacing:-.7px}.wmx.one .wma button small{font-size:9px;letter-spacing:-.3px}.wmx.one .wmb button b{font-size:12.5px}.wmx.one .wmb em.hr{top:-8px;right:-2px}.wmx.one .wma em.hr{top:auto;bottom:2px;right:2px;padding:0 3px;font-size:9px;line-height:12px}.wmx.one .wma em.ft{bottom:2px;right:2px;padding:0 3px;font-size:0;line-height:12px}.wmx.one .wma em.ft:after{content:"★";font-size:9px}.wmx.one .wma .here em.ft{display:none}
@media(max-height:460px){.wmx .wmb button{padding:2px}.wmx .wmb button small{display:none}.wmx .wmb button b{font-size:12px}.wmx .wmb em.hr{top:-7px;right:-2px}.wmx .wma{display:flex;overflow-x:auto;min-height:0;padding:7px 4px 4px;margin-bottom:4px}.wmx .wma button{flex:none;padding:2px 8px}.wmx .wma button small{display:none}.wmx .wma button b{display:inline}.wmx .wma em{position:static;margin-left:5px}.wmx .wma .here em.hr,.wmx .wma .fit em.ft{display:inline-block}}""")
# ----- 装備の窓：上がっている分を、能力の窓と同じならびに -----
R("""<p style="margin:24px 0 0;font-size:12px;line-height:1.7;max-width:400px">装備で上がっている分：<span style="color:#7ae08a">${Object.keys(OPT_N).filter(k=>b[k]).map(k=>`${OPT_N[k]} +${k==='cri'||k==='eva'?Math.round(b[k]*10)/10+'%':Math.round(b[k]).toLocaleString()}`).join('　')||'なし'}</span></p>""",
"""<div class="ci eqsum"><b class="eqh">装備で上がっている分</b>${[['hp','mp','str','dex','int','vit'],['atk','mag','def','cri','eva',...Object.keys(OPT_N).filter(k=>b[k]&&!/^(hp|mp|str|dex|int|vit|atk|mag|def|cri|eva)$/.test(k))]].map(L=>`<div class="sec">${L.map(k=>`<div><span>${OPT_N[k]||k}</span><b class="${b[k]?'':'no'}">${b[k]?'+'+(k==='cri'||k==='eva'?Math.round(b[k]*10)/10+'%':Math.round(b[k]).toLocaleString()):'—'}</b></div>`).join('')}</div>`).join('')}</div>""")
R(".wma{display:grid;",".ci.eqsum{width:auto;max-width:400px;margin:24px 0 6px}.eqsum .eqh{display:block;font-size:13px;color:#ffe08a;margin-bottom:2px}.eqsum .sec{margin-top:5px}.eqsum .sec b{color:#9af0a0!important}.eqsum .sec b.no{color:#7f93a0!important;font-weight:400}\n.wma{display:grid;")
# ----- 装備の説明：能力を1行ずつ、数字を右にそろえる -----
R("const eqBox=(it,hd)=>","""const itRows=(L,h,c)=>L.length?`<div class="itr" style="--c:${c}">${h?`<em>${h}</em>`:''}${L.map(x=>`<div><span>${x[0]}</span><b>+${x[1]}</b></div>`).join('')}</div>`:'',itOp=(a,it)=>(a||[]).map(o=>[OPT_N[o.k],Number(optV(o,it)).toLocaleString()+(o.k==='cri'||o.k==='eva'?'%':'')]);
const eqBox=(it,hd)=>""")
R("${clsTxt(it)}<br>${itTxt(it)}${cbTxt(it)}${it.opt&&it.opt.length?`<br><span style=\"color:#7ae08a\">${optTxt(it)}</span>`:''}<br><small>売値","${clsTxt(it)}${itRows(Object.keys(ST_N).filter(k=>it[k]).map(k=>[ST_N[k],Math.round(it[k]*eqMul(it)).toLocaleString()]),'','#fff')}${itRows(itOp(it.cb,it),'職業ボーナス','#ffd87a')}${itRows(itOp(it.opt,it),'追加の能力','#7ae08a')}<small>売値")
R(".wma{display:grid;",".itr{margin:4px 0;padding:3px 7px;border-radius:6px;background:rgba(255,255,255,.07);min-width:180px}.itr em{display:block;font-style:normal;font-size:10.5px;font-weight:800;color:var(--c)}.itr div{display:flex;justify-content:space-between;gap:14px;line-height:1.45}#tip .itr b{font-size:12.5px;color:var(--c)}\n.wma{display:grid;")
# ===== v183 装備の戦闘力 =====
R("const eqBox=(it,hd)=>","""/* 装備を付けたつもり・外したつもりで戦闘力を計算し、その差＝装備の戦闘力。装備中の物は今の欄、ほかは空いている欄（なければ1つ目）で数える */
function cpWith(eq){const o=P.eq,hp=P.hp,mp=P.mp;try{P.eq=eq;derive();return cpower()}finally{P.eq=o;derive();P.hp=hp;P.mp=mp}}
function eqCp(it){if(!canWear(it))return null;const key=Object.keys(P.eq).find(k=>P.eq[k]&&(P.eq[k]===it||it.id!=null&&P.eq[k].id===it.id))||freeKey(it.slot);return cpWith({...P.eq,[key]:it})-cpWith({...P.eq,[key]:null})}
const eqCpAll=()=>cpower()-cpWith({}),eqCpBox=it=>{const v=eqCp(it);return`<div class="itcp"><span>戦闘力</span>${v==null?'<small>この職業では使えない</small>':`<b>+${v.toLocaleString()}</b>`}</div>`};
const eqBox=(it,hd)=>""")
R("${clsTxt(it)}${itRows(Object","${clsTxt(it)}${eqCpBox(it)}${itRows(Object")
R("""<div class="ci eqsum"><b class="eqh">""","""<div class="ci eqsum"><div class="big"><span>装備の戦闘力</span><b>+${eqCpAll().toLocaleString()}</b></div><b class="eqh">""")
R("""<b>${cpower().toLocaleString()}</b></div><p style="margin:4px 0 0">""","""<b>${cpower().toLocaleString()}<small class="cpe">うち装備 +${eqCpAll().toLocaleString()}</small></b></div><p style="margin:4px 0 0">""")
R(".itr{margin:4px 0;",".itcp{display:flex;justify-content:space-between;align-items:baseline;gap:10px;margin:5px 0;padding:3px 7px;border-radius:6px;border:1px solid #e8b04a;background:rgba(232,176,74,.16);font-weight:800;color:#ffe9b0}#tip .itcp b{font-size:15px;color:#ffe08a}.cpe{display:block;text-align:right;font-size:12px;line-height:1.3;color:#9af0a0!important}.eqsum .big{margin:0 0 8px}.eqsum .big b{color:#ffe08a}\n.itr{margin:4px 0;")
R(".itr{margin:4px 0;","#wequip .eqs{width:54px;height:54px}#wequip .eqs .ic.pic{width:45px;height:45px}#wequip .eqsum{margin:20px 0 4px}#wequip .eqsum .big{padding:3px 12px;margin-bottom:5px}#wequip .eqsum .big b{font-size:18px}#wequip .eqsum .sec{padding:4px 10px;margin-top:4px;gap:1px 18px}.ci .big b:has(.cpe){text-align:right}\n.itr{margin:4px 0;")
R("""<small style="display:block;max-width:400px">持ち物から装備をつかんで、同じ部位の枠に置くと装備します。ダブルクリックや右クリックでも装備・解除できます。</small>""","""<small style="display:block;max-width:400px;line-height:1.35">持ち物からつかんで枠に置くと装備。ダブルクリックや右クリックでも、装備・解除できます。</small>""")
# ===== v184 ペットの拾う範囲を、自分を中心に見せる =====
R("function renderPet(){","""/* 「拾う範囲」にマウスをのせている間（スマホは押して4秒）、自分を中心に範囲を描く。広さを見るためだけの表示で、拾う動き（ペットが中心）は変えない */
const PRG={id:null,t:0};
function prgNow(){let id=null;if(isOpen('petw')){const h=document.querySelector('[data-prg]:hover');id=h&&matchMedia('(hover:hover)').matches?h.dataset.prg:performance.now()<PRG.t?PRG.id:null}const e=WIN.petw&&WIN.petw.el;if(e)e.classList.toggle('prgon',!!id);return id}
function drawPrg(){const id=prgNow(),d=id&&PETS[id];if(!d||!P)return;const R=d.range||150,rx=d.roam?150:R,ry=d.roam?60:d.magnet?R/.6:R/1.5,x=P.x,y=P.y,t=performance.now()/1000,path=()=>{cx.beginPath();if(d.roam)cx.roundRect(x-rx,y-ry,rx*2,ry*2,14);else cx.ellipse(x,y,rx,ry,0,0,Math.PI*2)};
 cx.save();path();const g=cx.createRadialGradient(x,y,0,x,y,Math.max(rx,ry));g.addColorStop(0,'rgba(120,255,200,.10)');g.addColorStop(1,'rgba(120,255,200,.26)');cx.fillStyle=g;cx.fill();
 cx.lineWidth=5;cx.strokeStyle='rgba(6,40,34,.75)';path();cx.stroke();cx.lineWidth=2.5;cx.strokeStyle='#a8ffdc';cx.setLineDash([14,8]);cx.lineDashOffset=-t*26;path();cx.stroke();cx.setLineDash([]);
 cx.lineWidth=2;cx.strokeStyle='#fff';cx.beginPath();cx.moveTo(x-rx,y);cx.lineTo(x+rx,y);cx.globalAlpha=.45;cx.stroke();cx.globalAlpha=1;
 cx.font="800 14px 'Noto Sans JP',sans-serif";cx.textAlign='center';cx.lineWidth=4;cx.strokeStyle='#06281f';cx.fillStyle='#d8fff0';const s=`${d.name}が拾う範囲　左右 ${rx}`,ty=Math.max(cam.y+30,y-ry-10);cx.strokeText(s,x,ty);cx.fillText(s,x,ty);cx.restore()}
function renderPet(){""")
R("<small>拾う範囲 ${PETS[id].range||150}${PETS[id].magnet?'・一度に何個も':''}</small><small>${PETS[id].tip}","<button class=\"prg\" data-prg=\"${id}\">◎ 拾う範囲 ${PETS[id].roam?150:PETS[id].range||150}${PETS[id].magnet?'・一度に何個も':''}</button><small>${PETS[id].tip}")
R(" w.querySelectorAll('[data-pr]').forEach("," w.querySelectorAll('[data-prg]').forEach(b=>b.addEventListener('click',()=>{PRG.id=b.dataset.prg;PRG.t=performance.now()+4000}));\n w.querySelectorAll('[data-pr]').forEach(")
R(" const pbk=P.pose==='climb';if(PET.on&&!pbk)"," drawPrg();const pbk=P.pose==='climb';if(PET.on&&!pbk)")
R(".itcp{display:flex;","button.prg{display:block;width:fit-content;height:auto;margin:3px 0;padding:2px 10px;border-radius:12px;border:1px solid #58c8a0;background:#12453c;color:#c8ffe8;font-size:11.5px;font-weight:800;line-height:1.5;cursor:help}button.prg:hover{background:#1f7a64;color:#fff}.prgon{opacity:.2;transition:opacity .15s}\n.itcp{display:flex;")
# ===== v185 タブはボタンの音なし =====
R("{let on=0;const ok=e=>{","{let on=0,tb=0;/* タブ・ページの切りかえは鳴らさない（設定のえらぶボタンは鳴る） */const isTab=e=>{const b=e.target&&e.target.closest?e.target.closest('button'):null;return!!b&&!b.dataset.o&&!!b.closest('.tabs,#ctabs,.wmb,.wma,.ivp')};const ok=e=>{")
R("if(e.button>0||!ok(e))return;on=1;ckT=performance.now();ckSnd(0)});","if(e.button>0||!ok(e))return;if(tb=isTab(e)){ckT=performance.now();return}on=1;ckT=performance.now();ckSnd(0)});")
R("addEventListener('pointerup',()=>{if(!on)return;","addEventListener('pointerup',()=>{if(tb){tb=0;ckT=performance.now()}if(!on)return;")
# ===== v187 数字を縦に積む／レア物の帯／画面のゆがみのオンオフ =====
R("let selSlot=0;",F('dmg187.js')+"let selSlot=0;")
R("function popDmg(x,y,v,k){if(!OPT.dmg)return;","if(OPT.dmgSt===undefined)OPT.dmgSt=1;if(OPT.warp===undefined)OPT.warp=1;\nfunction popDmg(x,y,v,k,tg){if(!OPT.dmg)return;if(tg&&OPT.dmgSt){dstPush(tg.x,tg.y-tg.d.h-(tg.pvp?26:12),v,k||'n',tg);return}")
R("popDmg(m.x+Math.floor(idx/8)*34,m.y-m.d.h-12-idx%8*24,d,cr?'c':'n')","popDmg(m.x+Math.floor(idx/8)*34,m.y-m.d.h-12-idx%8*24,d,cr?'c':'n',m)")
R("popDmg(f.x+Math.floor(idx/8)*34,f.y-f.d.h-26-idx%8*24,d,cr?'c':'n')","popDmg(f.x+Math.floor(idx/8)*34,f.y-f.d.h-26-idx%8*24,d,cr?'c':'n',f)")
R("popDmg(m.x,m.y-m.d.h-8,d,'o')","popDmg(m.x,m.y-m.d.h-8,d,'o',m)")
R("function drawTexts(dt){drawOtherGraves();drawGrave(dt);\n for(const t of texts){\n","function drawTexts(dt){drawOtherGraves();drawGrave(dt);dstDraw(dt);\n for(const t of texts){\n  if(t.col)continue;\n")
R("const lv=()=>OPT.post*(OPT.fxMe>0?1:0);","const lv=()=>OPT.warp===0?0:OPT.post*(OPT.fxMe>0?1:0);")
R("${seg('post',[[2,'強い'],[1,'ふつう'],[0,'なし']])}</div>","${seg('post',[[2,'強い'],[1,'ふつう'],[0,'なし']])}${chk('warp','画面のゆがみ（大技の時のゆがみ・ブレ・色ずれ）')}</div>\n  <div><b>ダメージの数字</b>${seg('dmgSt',[[1,'縦に積む'],[0,'前の表示']])}</div>")
R("/^(hq|ptc|post)$/","/^(hq|ptc|post|dmgSt)$/")
R(" if(!pkMute)pkSnd(it);else if(!pkIt"," rareBn(it);if(!pkMute)pkSnd(it);else if(!pkIt")
R("if(addItem(it)){pkSnd(it);","if(addItem(it)){rareBn(it);pkSnd(it);")
R(" pkSnd(it);best.fly=1;"," rareBn(it);pkSnd(it);best.fly=1;")
R('<div id="toast"></div>','<div id="toast"></div><div id="rbn" role="status"></div>')
R(".itcp{display:flex;","""#rbn{position:absolute;left:50%;top:calc(96px + env(safe-area-inset-top));z-index:40;display:none;align-items:center;justify-content:center;pointer-events:none;--rc:#ffd24a;transform:translateX(-50%);width:max-content;max-width:98vw;filter:drop-shadow(0 4px 10px rgba(0,0,0,.45))}
#rbn.on,#rbn.out{display:flex}#rbn.on{animation:rbin .42s cubic-bezier(.2,1.5,.4,1) both}#rbn.out{animation:rbout .26s ease-in both}@keyframes rbin{from{opacity:0;transform:translateX(-50%) translateY(-18px) scaleX(.6)}}@keyframes rbout{to{opacity:0;transform:translateX(-50%) translateY(-14px)}}
#rbn svg{flex:none;margin-right:-9px;position:relative;z-index:1}#rbn .rbr{transform:scaleX(-1);display:flex}
.rbp{position:relative;overflow:hidden;display:flex;align-items:center;gap:10px;min-width:0;padding:6px 24px 6px 20px;border-radius:9px;border:2px solid #e8c06a;outline:1px solid #5a3a10;background:linear-gradient(#1c4450,#0c2028 55%,#0a181e);box-shadow:inset 0 0 0 1px rgba(255,240,190,.35),inset 0 0 22px color-mix(in srgb,var(--rc) 38%,transparent)}
.rbp .ic{flex:none;width:38px;height:38px}.rbp>div{min-width:0}.rbp small{display:block;white-space:nowrap;font-size:11px;font-weight:900;line-height:1.2;color:var(--rc)!important;letter-spacing:.12em}.rbp p{margin:0;font-size:15px;font-weight:800;line-height:1.35;color:#fff;text-shadow:0 1px 2px #000}.rbp p b{color:var(--rc)}
.rbs{position:absolute;top:-10px;bottom:-10px;width:46px;left:-70px;transform:skewX(-20deg);background:linear-gradient(90deg,transparent,rgba(255,255,255,.4),transparent);animation:rbsh .9s .35s ease-out both}@keyframes rbsh{to{left:110%}}
@media(max-width:640px){#rbn{top:150px}#rbn svg{width:40px;height:35px;margin-right:-6px}.rbp{padding:5px 14px;gap:7px}.rbp .ic{width:30px;height:30px}.rbp p{font-size:12.5px}}
@media(prefers-reduced-motion:reduce){#rbn.on,#rbn.out,.rbs{animation:none}}
.itcp{display:flex;""")
# ===== v188 ダメージのスキン =====
R("let selSlot=0;",F('fontdata189.js')+F('skin188.js')+F('skin193.js')+F('skin194.js')+"if(!SKN[OPT.dskin])OPT.dskin='def';\nlet selSlot=0;")
R("   const sz=t.size*pop;cx.font=`900 ${sz}px","   const sz=t.size*pop;if((OPT.dskin!=='def'||OPT.dfont)&&(t.dm==='n'&&!/[A-Z]/.test(t.s)||t.dm==='c')){DST.age=t.t;DST.q=texts.length>80?.4:texts.length>36?.65:1;sknDraw(cx,OPT.dskin,t.s,t.x,y,t.dm,sz);DST.age=1;cx.restore();continue}cx.font=`900 ${sz}px")
R("[0,'前の表示']])}</div>","[0,'前の表示']])}<div style=\"margin-top:8px\"><b>数字のスキン</b><small>　上がふつう、下が会心</small>${sknList()}</div><div style=\"margin-top:8px\"><b>数字のフォント</b><small>　スキンと自由に組み合わせられます（<a href=\"font-license.txt\" target=\"_blank\" rel=\"noopener\" style=\"color:#9fd8ff\">ライセンス</a>）</small>${dfList()}</div></div>")
R(" w.querySelectorAll('[data-o]').forEach("," sknPaint(w);w.querySelectorAll('[data-o]').forEach(")
R(".itcp{display:flex;",".skn{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px;max-height:286px;overflow-y:auto;margin-top:5px;padding:4px;border-radius:9px;background:rgba(0,0,0,.25);overscroll-behavior:contain}.skn button[hidden]{display:none}.skct{margin:5px 0 0!important;flex-wrap:wrap}.skct button{padding:3px 9px;font-size:12px}.skn button{padding:3px 2px 4px;border-radius:8px;border:2px solid #35607a;background:linear-gradient(#5a88a4,#2c5068);color:#fff;text-align:center;line-height:1.2;min-width:0}.skn button:hover{border-color:#a8d4ec}.skn button.on{border-color:#ffe08a;box-shadow:0 0 0 2px #e8b04a;background:linear-gradient(#6a98b0,#3a6278)}.skn canvas{display:block;width:100%;height:auto}.skn small{font-size:11px;font-weight:800;color:#fff!important}\n.itcp{display:flex;")
# ----- 窓を下に動かした時、題名の下に中身が透けないように -----
R("let selSlot=0;","document.addEventListener('scroll',e=>{const w=e.target;if(w.classList&&w.classList.contains('win'))w.classList.toggle('scd',w.scrollTop>3)},{capture:true,passive:true});\nlet selSlot=0;")
R(".itcp{display:flex;",".win.scd>.wh{background:linear-gradient(#17353f,#12292f)!important;box-shadow:0 -9px 0 #17353f,0 4px 8px rgba(0,0,0,.45)!important}\n.itcp{display:flex;")
# ===== v190 自分のダメージと、ほかの人のダメージを見分ける =====
R("function popDmg(x,y,v,k,tg){if(!OPT.dmg)return;if(tg&&OPT.dmgSt){dstPush(tg.x,tg.y-tg.d.h-(tg.pvp?26:12),v,k||'n',tg);return}","function popDmg(x,y,v,k,tg,who){if(!OPT.dmg)return;if(tg&&OPT.dmgSt){dstPush(tg.x,tg.y-tg.d.h-(tg.pvp?26:12),v,k||'n',tg,who);return}if(who){texts.push({x:x+(who.id.charCodeAt(0)%2?1:-1)*112,y,s:who.n+' '+fmtD(v),dm:who.p?'p':'o',size:15,t:0,life:1.2});if(texts.length>300)texts.splice(0,texts.length-300);return}")
R("popDmg(m.x,m.y-m.d.h-8,d,'o',m)","popDmg(m.x,m.y-m.d.h-8,d,'o',m,{id:String(o.peer||o.name||'?'),n:String(o.name||'ほかの人').slice(0,10),p:!!myParty&&o.pty===myParty?1:0})")
R("const DMGK={","const DMGK={p:['#f0f8ff','#9accff','#4a90e8'],")
# ===== v191 ダメージの合計表示 =====
R("if(!OPT.dmg)return;if(tg&&OPT.dmgSt){dstPush(","if(!OPT.dmg)return;if(tg&&!who&&OPT.dmgTot&&(k==='n'||k==='c')){totPush(x,y,v,k,tg);return}if(tg&&OPT.dmgSt){dstPush(")
R("[0,'前の表示']])}<div style=","[0,'前の表示']])}${chk('dmgTot','合計で表示（同時に当たったダメージを、1つにまとめる）')}<div style=")
# ===== v192 ダメージの位の区切り =====
R("const fmtD=v=>{if(typeof v!=='number'||v<1e8)return String(v);","""if(!['man','com','sho','no'].includes(OPT.dmgU))OPT.dmgU='man';
const fmtD=v=>{if(typeof v!=='number'||v<1e4)return String(v);const U=OPT.dmgU;
 if(U==='com')return Math.round(v).toLocaleString('en-US');
 if(U==='man'){v=Math.round(v);let o='',f=0;for(const[u,n]of[[1e12,'兆'],[1e8,'億'],[1e4,'万'],[1,'']]){const q=Math.floor(v/u);v-=q*u;if(!q&&!f)continue;o+=(f?String(q).padStart(4,'0'):q)+n;f=1}return o}
 if(U==='sho'&&v<1e8){const q=v/1e4;return(q<100?Math.floor(q*10)/10:Math.floor(q))+'万'}
 if(v<1e8)return String(v);""")
R("[0,'前の表示']])}${chk('dmgTot'","[0,'前の表示']])}<div style=\"margin-top:6px\"><b>位の区切り</b>${seg('dmgU',[['man','5271万0613'],['com','52,710,613'],['sho','5271万'],['no','なし']])}</div>${chk('dmgTot'")
# ===== v194 設定にダメージのプレビュー =====
R("function drawTexts(dt){drawOtherGraves();drawGrave(dt);dstDraw(dt);","function drawTexts(dt){drawOtherGraves();drawGrave(dt);drawNums(dt)}\nfunction drawNums(dt){dstDraw(dt);")
R("<div><b>ダメージの数字</b>${seg('dmgSt'","<div class=\"dmw\"><b>ダメージの数字</b>${dmoHtml()}${seg('dmgSt'")
R(".skn button[hidden]",".dmo{position:sticky;top:36px;z-index:1;margin:4px 0 8px;border:2px solid #e8c06a;border-radius:10px;overflow:hidden;background:#5a9ac8;box-shadow:0 6px 12px rgba(0,0,0,.5)}.dmo canvas{display:block;width:100%;height:auto}.dmo span{position:absolute;left:0;top:0;padding:2px 9px 3px;border-radius:0 0 9px 0;background:rgba(10,30,38,.86);color:#ffe08a;font-size:11.5px;font-weight:800}.dmo span b{margin-left:8px;color:#fff}.skn button[hidden]")
# ===== v196 狩りが遅かった4系統：全スキルの範囲を広げる =====
R("let selSlot=0;","""/* v196 からくり弓士・精霊弓士・兵団・暗殺者の系統：全スキルの範囲（横・高さ・背中側）を広げる */
for(const[e,x]of Object.entries({kikai10:1.15,serei10:1.25,hei10:1.15,shi10:1.18}))for(const k of new Set(lineage(e).filter(j=>JOBS[j].tier>=2).flatMap(j=>JOBS[j].skills)))for(const q of['r','h','bk'])if(SK[k][q]>0)SK[k][q]=Math.round(SK[k][q]*x);
let selSlot=0;""")
# ----- v196 アプリ版の案内 -----
R('<title>ローグ・アセント オンライン</title>','<title>ローグ・アセント オンライン</title>\n<link rel="manifest" href="app/manifest.webmanifest"><link rel="icon" type="image/png" href="app/icon-192.png"><link rel="apple-touch-icon" href="app/icon-180.png"><meta name="theme-color" content="#1c1238"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="ローグ・アセント"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">')
R('  <div id="tvr"><a id="secr"','  <div id="tvr"><button id="appb" style="display:none"><img src="app/icon-192.png" alt="" width="38" height="38"><span><b>アプリ版をインストール</b><small>アイコンからすぐ遊べる・全画面で広い</small></span></button><a id="secr"')
R(' <div class="scr" id="scrP">',' <div id="appd" role="dialog" aria-modal="true" aria-label="アプリ版の入れ方"><div><img src="app/icon-192.png" alt="" width="64" height="64"><h2>アプリ版の入れ方</h2><ol id="appt"></ol><p>アプリ版は、ブラウザ版とセーブが別になることがあります。先に<b>Googleでログイン</b>しておくと、同じキャラで遊べます。</p><div><button id="appok">もう入れた</button><button id="appx">閉じる</button></div></div></div>\n <div class="scr" id="scrP">')
R("let selSlot=0;",F('appinst196.js')+"let selSlot=0;")
R(".itcp{display:flex;","""#appb{position:absolute;right:0;bottom:calc(100% + 14px);align-items:center;gap:10px;width:max-content;max-width:92vw;padding:7px 16px 7px 8px;border-radius:14px;border:2px solid #ffe08a;background:linear-gradient(#7a56d8,#4a2ea0);color:#fff;text-align:left;cursor:pointer;box-shadow:0 4px 14px rgba(0,0,0,.45);animation:apb 2.6s ease-in-out infinite}#appb:hover{background:linear-gradient(#8e6af0,#5a3cb8)}#appb img{flex:none;border-radius:9px;display:block}#appb b{display:block;font-size:15px;line-height:1.25;white-space:nowrap}#appb small{display:block;font-size:11px;line-height:1.3;color:#e8dcff}@keyframes apb{0%,70%,100%{transform:none}80%{transform:translateY(-4px)}90%{transform:none}}
#appd{display:none;position:fixed;inset:0;z-index:90;align-items:center;justify-content:center;padding:16px;background:rgba(8,4,24,.6)}#appd>div{width:min(420px,100%);max-height:92vh;overflow:auto;padding:20px 22px;border-radius:16px;border:2px solid #e8c06a;background:#2a1c5a;color:#fff;text-align:center}#appd img{border-radius:14px}#appd h2{margin:6px 0 8px;font-size:20px}#appd ol{margin:0 0 10px;padding-left:1.5em;text-align:left;font-size:15px;line-height:1.75}#appd ol b,#appd p b{color:#ffe08a}#appd p{margin:0 0 14px;font-size:12.5px;line-height:1.6;color:#dcd0ff;text-align:left}#appd div div{display:flex;gap:10px;justify-content:center}#appd button{padding:10px 18px;border-radius:10px;border:1.5px solid #d8b06a;background:#4a3690;color:#fff;font-size:14px;font-weight:800;cursor:pointer}
@media(max-height:460px){#appb{padding:4px 12px 4px 6px;bottom:calc(100% + 9px)}#appb img{width:30px;height:30px}#appb b{font-size:13px}#appb small{display:none}}
@media(prefers-reduced-motion:reduce){#appb{animation:none}}
.itcp{display:flex;""")
# ===== v197 後半ほど、装備をちゃんとそろえないと勝てないように =====
R("let selSlot=0;","""/* v197 敵のHP：レベル1から順に育てた時の装備（ほとんどレジェンド、2〜3段前、使える緑が1個に約4行、強化10・上限5〜8。インフィニティなし）を基準に決めた倍率。
   m＝雑魚、f＝狩場のボス、r＝ボス部屋。Lv200までは変えない */
const HP197={m:[[200,1],[300,1.4],[400,1.8],[500,2.1],[600,2.4],[700,2.7],[800,2.9],[900,3.1],[1000,3.3]],f:[[200,1],[300,1.9],[400,2.7],[500,4],[600,5.7],[700,7],[800,10],[900,13.5],[901,4.4],[950,5],[1000,6.5]],r:[[200,1],[300,2.1],[400,2.7],[500,3.1],[600,4.5],[700,6.4],[800,8.5],[900,11],[901,4],[950,4.4],[1000,5.9]]};
const hp197=(T,l)=>{if(l<=T[0][0])return 1;let i=1;while(i<T.length-1&&T[i][0]<l)i++;const[a,x]=T[i-1],[b,y]=T[i];return x*Math.pow(y/x,Math.max(0,Math.min(1,(l-a)/(b-a))))};
for(const k in MOBS){const d=MOBS[k];if(k==='dummy'||/^sm_/.test(k)||!(d.exp>0))continue;d.hp=Math.round(d.hp*hp197(HP197[d.room?'r':d.boss?'f':'m'],d.lv))}
/* 同じ装備の時に、ボスへの強さが職業でずれないように（5次からのボス用の技） */
const BAL197={"yume10": 1.121, "rei10": 1.194, "kikai10": 0.938, "mugen10": 0.827, "seijo10": 1.168, "sei10": 0.976, "muk10": 1.066, "kon10": 1.161, "gin10": 1.074, "ten10": 1.187, "gou10": 0.839, "serei10": 0.817, "shi10": 0.897, "kai10": 0.884, "gek10": 1.039, "ryu10": 0.996, "ank10": 1.048, "hei10": 0.909};
for(const e in BAL197)for(const k of new Set(lineage(e).flatMap(j=>JOBS[j].skills)))if(SK[k].bs&&SK[k].m)SK[k].m=+(SK[k].m*BAL197[e]).toFixed(5);
let selSlot=0;""")

R("{slot:k,lv,opt:false}),lin[2]||lin[1]);s.eq[k]=it}","""{slot:k,lv,opt:false}),lin[2]||lin[1]);if(lv>200){/* v197 体験の装備も、ふつうに育てたくらいに */const mn=useMag(job)?'mag':'atk',ms=mainSt(job);it.r=3;it.enh=10;it.lim=3;let b=null,n=-1;for(let i=0;i<8;i++){const o=rollOpts(lv,3),c=o.filter(x=>x.k===mn||x.k===ms).length;if(c>n){n=c;b=o}}it.opt=b}s.eq[k]=it}""")

# ===== v198 下のほうのグループボスを、もう少し長く戦えるように =====
R("let selSlot=0;","""/* v198 Lv120〜840のグループボスのHP。ふつうに育てた装備のひとりで、Lv130の約80秒からLv890の約4分まで、なめらかに長くなるように */
{const T=[[110,1],[120,1.15],[130,1.2],[140,1.5],[155,1.9],[240,1.75],[300,1.55],[380,1.65],[440,1.5],[490,1.43],[540,1.33],[590,1.24],[690,1.15],[790,1.1],[840,1.04],[890,1]];for(const k in MOBS){const d=MOBS[k];if(d.room)d.hp=Math.round(d.hp*hp197(T,d.lv))}}
let selSlot=0;""")

# ===== v199 雑魚は平均的な装備で主な技1回・下のほうのボスをもっと長く =====
R("let selSlot=0;","""/* v199 雑魚（全部の場所）：そのレベルまで順に育てた平均的な装備なら、主な狩りの技1回で倒せるHPに。ボス：下のほうほど多めに足す（f＝狩場のボス、r＝グループボス） */
{const T={m:[[1,1],[15,.75],[30,.65],[45,.55],[52,.6],[60,.9],[80,1],[450,1],[499,.65],[500,.6],[600,.55],[700,.46],[800,.45],[900,.43],[1000,.41]],
f:[[110,1],[120,1.5],[155,1.6],[200,2],[250,1.8],[300,1.8],[395,1.6],[495,1.5],[595,1.25],[695,1.15],[795,1.1],[895,1]],
r:[[110,1],[120,1.5],[155,1.55],[240,1.6],[300,1.55],[380,1.4],[440,1.28],[490,1.18],[590,1.13],[690,1.1],[790,1.07],[890,1.08],[940,1]]};
for(const k in MOBS){const d=MOBS[k];if(k==='dummy'||/^sm_/.test(k)||!(d.exp>0))continue;d.hp=Math.max(1,Math.round(d.hp*hp197(T[d.room?'r':d.boss?'f':'m'],d.lv)))}}
let selSlot=0;""")

# ===== v200 雑魚：狩り用マクロでワンパン（少し弱め）・1発で約3割 =====
R("let selSlot=0;","""/* v200 雑魚のHP：順に育てた平均的な装備で、狩り用マクロを押しっぱなしにした時に、約9割が0.5秒以内に倒れる強さ。転職で強くなる所で段がつく。Lv60より下はv199のまま */
{const T=[[60,2000],[80,2450],[95,5000],[100,11000],[130,18500],[160,22000],[195,35000],[200,72000],[250,90000],[290,99000],[300,106000],[390,150000],[400,340000],[490,560000],[500,980000],[590,1350000],[600,2050000],[690,2800000],[700,3850000],[790,5000000],[800,7000000],[890,8700000],[900,11500000],[1000,12500000]];
for(const k in MOBS){const d=MOBS[k];if(k==='dummy'||/^sm_/.test(k)||d.boss||!(d.exp>0)||d.lv<=60)continue;d.hp=Math.round(hp197([[59,1],...T],d.lv))}}
let selSlot=0;""")
R("m.d.lv>400&&!TRIAL?mobPct(m.d)","(m.d.lv>400||m.d.exp>0)&&!TRIAL?mobPct(m.d)")
R("t=Math.max(0,Math.min(1,(d.lv-400)/100)),u=r/(.055-.022*Math.max(0,Math.min(1,(d.lv-500)/400))),q=.3*Math.max(.4,Math.min(1.6,Math.pow(u,u<1?.2:.27)));","t=Math.max(0,Math.min(1,d.lv/30)),u=r/hp197([[1,.04],[15,.037],[45,.025],[60,.0177],[100,.0125],[160,.0155],[250,.0132],[400,.0099],[401,.0099],[450,.0133],[500,.0191],[600,.017],[700,.0158],[800,.0133],[900,.0112],[1000,.0083]],d.lv),q=.345*Math.max(.5,Math.min(1.5,Math.pow(u,.22)));")
R("/* v162 Lv400から上の雑魚：最大HPの割合。400→500で少しずつ、500からは強化した装備の人で約30%。固い職は少なく、弱い装備だと多い */","/* v200 雑魚の攻撃：最大HPの割合。そのレベルまで順に育てた平均的な装備で、1発約30%。固い職は少なく、弱い装備だと多い。Lv30までは少しずつ上がる */")

# ===== v202 アプリ版の案内を最初から出す =====
R('<link rel="manifest" href="app/manifest.webmanifest">','<script>addEventListener("beforeinstallprompt",function(e){e.preventDefault();window.__bip=e})</script><link rel="manifest" href="app/manifest.webmanifest">')
R('<ol id="appt"></ol>','<button id="appgo" style="display:none;margin:4px 0 12px;padding:10px 22px;border-radius:12px;border:2px solid #ffe08a;background:linear-gradient(#ffb84a,#e8842a);color:#fff;font-weight:800;font-size:16px;cursor:pointer">今すぐインストール</button><ol id="appt"></ol>')

# ===== v204 忍者（盗賊の6つ目） =====
R("/* ===== v166 竜騎士・暗黒騎士・兵団の10次 ===== */","/* ===== v204 忍者：範囲はせまいが、瞬身して敵を一瞬で倒す ===== */\nObject.assign(N8,{"+F('nin203.js').strip()+"});\n/* ===== v166 竜騎士・暗黒騎士・兵団の10次 ===== */")
R("/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */",F('motif203.js')+"/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */")
R(" karin:{name:'カリン',"," shigure:{name:'シグレ',role:'忍者の師',hair:'#4a5a8a',hs:3,fc:2,col:'#2a3050',cape:'#c83a4a',wpn:'dagger',wl:8,hi:'……後ろだ。……いや、もう前か。忍びに興味があるなら、まず足音を消してこい。',low:'まだ気配が大きい。レベルが上がったら、だれにも言わずに来い。',ok:'今日からお前も里の者だ。……お祝いのだんごは、そこの屋根に置いてある。'},\n karin:{name:'カリン',")
R("MAPS.thief_town.npcs.push(['misty',820],['karin',1130]);","MAPS.thief_town.npcs.push(['misty',820],['karin',1130],['shigure',1590]);")
R("ank2:'astral',hei2:'gori'}","ank2:'astral',hei2:'gori',nin2:'wa'}")
R("ank2:'黒血',hei2:'翔刃'}","ank2:'黒血',hei2:'翔刃',nin2:'瞬影'}")
R("const PXL={muk:'slash',","const PXL={nin:'slash',muk:'slash',")
R("p.vx=((R?1:0)-(L?1:0))*SPD*(1+pbv('spd'))","p.vx=((R?1:0)-(L?1:0))*SPD*(isLine('nin2')?1.25:1)*(1+pbv('spd'))")
R("d=Math.round(d);\n m.hp-=d;dpHit(m,d);","d=Math.round(d);if(!m.d.boss&&m.d.exp>0&&m.hp>d&&m.hp-d<(m.mhp||m.d.hp)*.3&&isLine('nin2'))d=Math.ceil(m.hp);/* v204 忍者：残り3割より少なくなった雑魚は、その場で倒す */\n m.hp-=d;dpHit(m,d);")
R(" pushCast(id);act8(p,id);skFx(sk.id,p.x,p.y,p.dir,s,0);"," if(id!=='basic'&&!sk.ult&&/^(melee|zone|dash)$/.test(s.t)&&isLine('nin2'))ninZip(s);\n pushCast(id);act8(p,id);skFx(sk.id,p.x,p.y,p.dir,s,0);")
R("function upLv(){","""/* v204 忍者の瞬身：技がだれにもとどかない時、向いている方のいちばん近い敵の目の前へ、一瞬で移ってから斬る */
let nzT=0;
function ninZip(s){const p=P,n=performance.now();if(n-nzT<220&&n>=nzT||mobsIn(hitBox(s)).length)return;let t=null,b=1e9;for(const m of mobs){if(m.dead||m.dying)continue;const dx=(m.x-p.x)*p.dir,dy=Math.abs(m.y-p.y);if(dx<-20||dx>560||dy>190)continue;const v=dx+dy*1.6;if(v<b){b=v;t=m}}if(!t)return;nzT=n;const x0=p.x,y0=p.y,d=p.dir;p.x=Math.max(20,Math.min(M.w-20,t.x-d*(t.d.w/2+34)));p.y=t.y;p.vy=0;settle(p);p.inv=Math.max(p.inv,.25);mvFx({mv:'flash',id:'ninzip',ic:'#9a8aff',name:'瞬身'},x0,y0,p.x,p.y,d)}
function upLv(){""")
R("let selSlot=0;","""/* v204 忍者：範囲はせまい（ふつうの約75%）。移動技はすぐまた使える */
for(const k of new Set(lineage('nin10').filter(j=>JOBS[j].tier>=2).flatMap(j=>JOBS[j].skills))){const s=SK[k];if(s.t==='mv'){s.cd=+(s.cd*.7).toFixed(3);if(s.r)s.r=Math.round(s.r*1.12);continue}if(!s.m||s.ult)continue;for(const q of['r','h','bk'])if(s[q]>0)s[q]=Math.round(s[q]*.75);const T=+(k.match(/^nin(\\d+)/)||[0,2])[1];s.m=+(s.m*(s.bs?(T<7?.9:.88):T<5?1.02:T<6?1.08:1.25)).toFixed(5)}
let selSlot=0;""")

R("const pxMo=(n,X,Y,s,r,k,d,life)=>","""/* v204 忍者のドット絵（手裏剣・クナイ）：3ドット単位の小さな絵にして、色数をへらし、くっきり拡大する */
const PXN={nshuri:1,nfuma:1,nkunai:1,nkun1:1},PXNC=new Map();
function pxNin(n,s,kq){const U=s>2.4?4:s>1.3?3:2.4,q=Math.max(.4,Math.round(s*5)/5),K=n+q+'|'+kq;let g=PXNC.get(K);if(g)return g;const R=Math.ceil(84*q/U),c=document.createElement('canvas');c.width=c.height=R*2;const x=c.getContext('2d',{willReadFrequently:true}),a=PXF.act;PXF.act=0;PXF.sp=1;try{swapCtx(x,()=>{x.translate(R,R);x.scale(q/U,q/U);x.lineJoin='round';MO[n](kq/6)})}catch(e){}PXF.act=a;PXF.sp=0;
 const im=x.getImageData(0,0,R*2,R*2),p=im.data;for(let i=0;i<p.length;i+=4){if(p[i+3]<120){p[i+3]=0;continue}p[i+3]=255;for(let j=0;j<3;j++)p[i+j]=Math.min(255,Math.round(p[i+j]/36)*36)}x.setTransform(1,0,0,1,0,0);x.putImageData(im,0,0);c._u=U;if(PXNC.size>220)PXNC.delete(PXNC.keys().next().value);PXNC.set(K,c);return c}
const pxNinPut=(n,X,Y,s,r,k,d)=>{const spin=/^(nshuri|nfuma|ninx)$/.test(n),g=pxNin(n,s,spin?Math.floor(((k%1)+1)%1*5.99):1),z=g.width*g._u;cx.save();cx.translate(Math.round(X),Math.round(Y));if(r&&!spin)cx.rotate(Math.round(r*4)/4);cx.scale(d<0?-1:1,1);cx.imageSmoothingEnabled=false;cx.globalCompositeOperation='source-over';cx.drawImage(g,-z/2,-z/2,z,z);cx.restore()};
const pxMo=(n,X,Y,s,r,k,d,life)=>PXN[n]&&s<=1.75?pxNinPut(n,X,Y,s,r,k,d):""")


# 忍者（とこれからの新しい職業）のアイコンはドット絵：32×32に描いて色をへらし、くっきり拡大
R("for(const k in{...SK7,...SKM8}){const q=SK7[k]||SKM8[k];D[k]=()=>{","""const DOTI=/^nin\\d/,dotIc=q=>{const n=32,c=document.createElement('canvas'),x0=c.getContext('2d',{willReadFrequently:true});c.width=c.height=n;const m=document.createElement('canvas');m.width=m.height=n;const x=m.getContext('2d',{willReadFrequently:true}),B=[0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5],h=(s,o)=>parseInt(s.slice(o,o+2),16),C=[.5,.22,-.02,-.24,-.45].map(a=>{const s=tint(q.c,a);return s[0]==='#'?[h(s,1),h(s,3),h(s,5)]:s.match(/\\d+/g).slice(0,3).map(Number)}),d=x0.createImageData(n,n);
 for(let j=0;j<n;j++)for(let i=0;i<n;i++){const r=Math.hypot(i-15.5,j-14)/21*4,v=Math.max(0,Math.min(4,Math.floor(r+(B[(j&3)<<2|i&3]+.5)/16))),o=(j*n+i)*4;for(let e=0;e<3;e++)d.data[o+e]=C[v][e];d.data[o+3]=255}
 const a=PXF.act;PXF.act=0;PXF.sp=1;try{swapCtx(x,()=>{x.translate(16,16);x.scale(.225,.225);x.lineJoin='round';MO[q.mo](.3)})}finally{PXF.act=a;PXF.sp=0}
 const g=x.getImageData(0,0,n,n).data,on=(i,j)=>i>=0&&j>=0&&i<n&&j<n&&g[(j*n+i)*4+3]>105;for(let j=0;j<n;j++)for(let i=0;i<n;i++){const o=(j*n+i)*4;if(on(i,j)){for(let e=0;e<3;e++)d.data[o+e]=Math.min(255,Math.round(g[o+e]*255/Math.max(1,g[o+3])*g[o+3]/255/32)*32)}else if(on(i-1,j)||on(i+1,j)||on(i,j-1)||on(i,j+1)){d.data[o]=26;d.data[o+1]=16;d.data[o+2]=40}}
 x0.putImageData(d,0,0);return c};
for(const k in{...SK7,...SKM8}){const q=SK7[k]||SKM8[k];if(DOTI.test(k)){D[k]=()=>{const s=dotIc(q),z=document.createElement('canvas');z.width=z.height=192;const y=z.getContext('2d');y.imageSmoothingEnabled=false;y.drawImage(s,0,0,192,192);return`<image href="${z.toDataURL()}" width="64" height="64"/>`};continue}D[k]=()=>{""")

# ===== v205 「もう入れた」をなくす =====
R('<button id="appok">もう入れた</button>','')

# ===== v206 おまかせのマクロには、前へ進む技を入れない =====
R("&&!SK[k].ult&&/^(melee|proj|zone|dash)$/.test(SK[k].t)),hunt=","&&!SK[k].ult&&/^(melee|proj|zone)$/.test(SK[k].t))/* v206 前へ進む技（dash）は入れない */,hunt=")

R("let selSlot=0;","""/* v206 おまかせのマクロから前へ進む技が抜けて弱くなる系統は、3〜5次の残りの技を強くして、前と同じ強さにする */
for(const[e,x]of Object.entries({muk10:1.26,seijo10:1.22,ank10:1.2,hei10:1.2,kai10:1.18,shi10:1.2,nin10:1.13}))for(const j of lineage(e))if(JOBS[j].tier>2&&JOBS[j].tier<6)for(const k of JOBS[j].skills){const s=SK[k];if(s.m&&!s.ult&&/^(melee|proj|zone)$/.test(s.t))s.m=+(s.m*x).toFixed(5)}
let selSlot=0;""")

# ===== v207 1ヒットごとに当たった音 =====
R("function hitSnd(sk,cr,idx){const now=performance.now(),id=sk&&sk.id||'basic',h=HSK[id]=HSK[id]||{t:0,n:0};if(now-h.t>420)h.n=0;const gap=h.n?300:0;if(h.n>=2||now-h.t<gap||now-HSG.t<290)return;if(!h.n||now-h.t>=300){const first=!h.n;h.n++;h.t=now;HSG.t=now;\n const f=HSF[typeof PXK!=='undefined'&&PXK[id]]||'hs',k=f+(1+(HSG.i++&1));if(!sfOk[k]){sfx(cr?'crit':'hit',.5);return}const v=.92+Math.random()*.16;sfx(k,(first?.6:.3)*v,.97+Math.random()*.06);if(cr&&first&&now-HSG.c>900){HSG.c=now;sfx('crit',.42,1.02)}}}","""/* v207 当たるたびに鳴らす。1発目はしっかり、続きは短く歯切れよく。同じ瞬間に何体に当たっても1回、1秒に最大22回。たくさん続く時は少しずつ小さくして、うるさくならないようにする */
function hitSnd(sk,cr,idx){const now=performance.now(),id=sk&&sk.id||'basic',h=HSK[id]=HSK[id]||{t:0,n:0};if(now-h.t>420)h.n=0;const first=!h.n&&now-HSG.f>200;if(now-HSG.t<(first?30:45))return;h.n++;h.t=now;HSG.t=now;if(first)HSG.f=now;
 const Q=HSG.q=(HSG.q||[]).filter(t=>now-t<900);Q.push(now);const f=HSF[typeof PXK!=='undefined'&&PXK[id]]||'hs',k=f+(1+(HSG.i++&1));if(!sfOk[k]){sfx(cr?'crit':'hit',.5);return}
 if(first)sfx(k,.19*(.92+Math.random()*.16),.97+Math.random()*.06);else hitTick(k,(cr?.4:.32)/(1+Math.max(0,Q.length-5)*.05),.98+Math.random()*.04);if(cr&&now-HSG.c>900){HSG.c=now;sfx('crit',.2,1.02)}}
/* 続きのヒット：同じ音の頭だけを、短く切って鳴らす */
function hitTick(k,vol,rate){const a=AC;if(!a||!OPT.se||!BUF[k])return;const q=seMeas(k),V=OPT.se*Math.pow(vol,.6)*.4*q.g,t=a.currentTime,g=a.createGain(),s=a.createBufferSource();g.gain.setValueAtTime(V,t);g.gain.setValueAtTime(V,t+.03);g.gain.exponentialRampToValueAtTime(V*.02,t+.11);g.connect(SEOUT||a.destination);s.buffer=BUF[k];s.playbackRate.value=rate;s.connect(g);s._d=V;s.start(t,q.off,.13)}""")
R("WSG.t=n;sfx(k,sk.n>1?.8:.7","WSG.t=n;sfx(k,sk.n>1?.7:.6")
R("HSG={t:0,c:0,i:0}","HSG={t:0,c:0,i:0,f:-1e9}")

# ===== v207 おまかせのマクロ：強い技から順に入れる。ぶちかましは入れない =====
R("const fight=own.filter(k=>SK[k].m&&","const fight=own.filter(k=>k!=='bash'&&SK[k].m&&")
R("let L=(kind==='h'&&hunt.length?hunt:fight).sort((a,b)=>val(b)/Math.max(.3,(skUp(b)||SK[b]).cd)-val(a)/Math.max(.3,(skUp(a)||SK[a]).cd));L=L.slice(0,MAC_K);\n return[...S,...L].slice(0,MAC_K)}","/* v207 1回で当たる合計の威力が高い順（ボス用は、ボス用の技が先）。召喚は最後の枠に入れる */const bs=k=>kind==='b'&&SK[k].bs?1:0;const L=(kind==='h'&&hunt.length?hunt:fight).sort((a,b)=>bs(b)-bs(a)||tot(b)-tot(a));\n return[...L.slice(0,MAC_K-S.length),...S]}")

# ===== v209 ポータル：どこから入っても、戻るポータルの前に出る =====
R("let selSlot=0;","""/* v209 戻る入口がない所に、入口を足す（町は台の上から、空いている所へ）。ボス部屋は案内人から入るので、そのまま */
{const has=(D,k)=>D.portals.some(q=>q.to===k);for(const k in MAPS)if(!BROOMS[k]&&k!=='trial')for(const p of[...MAPS[k].portals||[]]){const D=MAPS[p.to];if(!D||BROOMS[p.to]||!D.portals||has(D,k))continue;
 const far=(x,y)=>D.portals.every(q=>Math.abs((q.y||D.ground)-y)>90||Math.abs(q.x-x)>=150)&&(D.npcs||[]).every(n=>Math.abs(D.ground-y)>90||Math.abs(n[1]-x)>=88),C=[];
 if(D.npcs&&D.npcs.length>2){for(const f of D.plats)if(f.y>=D.ground-320)for(let x=f.x+75;x<=f.x+f.w-75;x+=5)C.push([x,f.y,0]);for(let x=150;x<=D.w-150;x+=5)C.push([x,D.ground,5000])}
 else{const y0=ptY0(D,p.tx);for(const f of[...D.plats,{x:0,w:D.w,y:D.ground}])if(Math.abs(f.y-y0)<4)for(let x=f.x+60;x<=f.x+f.w-60;x+=5)C.push([x,f.y,0])}
 const L=C.filter(c=>far(c[0],c[1])).sort((a,b)=>a[2]+Math.abs(a[0]-p.tx)-b[2]-Math.abs(b[0]-p.tx));const c=L[0];if(!c)continue;D.portals.push({x:c[0],...(c[1]===D.ground?{}:{y:c[1]}),to:k,tx:p.x,label:'↑ '+MAPS[k].name+'へ'})}
 function ptY0(D,x){let b=null;for(const q of D.portals)if(q.y&&Math.abs(q.x-x)<=130)b=q;return b?b.y:D.ground}}
let selSlot=0;""")
R("p.portT=.6;enterMap(pt.to,pt.tx);return}","if(p.upH)break;p.portT=.6;p.upH=1;{const q=(MAPS[pt.to].portals||[]).find(q=>q.to===mapId);enterMap(pt.to,q?q.x:pt.tx)}return}")
R("function ptY(from,x){let b=null;","function ptY(from,x){const e=M.portals.find(p=>p.to===from&&Math.abs(p.x-x)<2);if(e)return e.y||M.ground;let b=null;")

R("/* v209 戻る入口がない所に、","/* 名前の頭が欠けていたポータル（薔薇園・宮殿・森）を直す */\nfor(const k of['eljion','rootia','noctia','asterio','omeria','blanche'])for(const p of MAPS[k].portals)if(p.x===1790)p.label='↑ '+MAPS[p.to].name;\n/* v209 戻る入口がない所に、")

# ===== v210 範囲の外で切れていた魔法陣・衝撃波・光を、範囲に収まる大きさにする =====
R("t:y-h,b:y+6+dn,x,y};rngWave(C,sk)}","t:y-h,b:y+6+dn,x,y};if(PXF.on)rngFit(C,sk);rngWave(C,sk)}")
R("/* 当たる範囲の外の光を、ふわっと消す */","""/* v210 魔法陣・衝撃波・はじける光は、当たる範囲に収まる大きさと位置にする（はしで切れて見えないように） */
function rngFit(C,sk){const b=C.bx,z=sk.fz||1,ox=b.x,oy=b.y,L=ox+(b.l-34-ox)/z,R=ox+(b.r+34-ox)/z,T=oy+(b.t-8-oy)/z,B=oy+(b.b+52-oy)/z,cl=(v,a,c)=>a>c?(a+c)/2:Math.max(a,Math.min(c,v)),c0=C.cir,s0=C.sh,b0=C.b;
 C.cir=(x,y,r,...a)=>{const full=a[4],q=Math.min(r,(R-L)/2,full?(B-T)/2:1e9);return c0.call(C,cl(x,L+q,R-q),full?cl(y,T+q,B-q):y,q,...a)};
 C.sh=(x,y,r,...a)=>{const q=Math.min(r,(R-L)/2);return s0.call(C,cl(x,L+q,R-q),y,q,...a)};
 C.b=(x,y,r,...a)=>{const q=Math.max(30,Math.min(r,(R-L)*.42,(B-T)*.55));return b0.call(C,cl(x,L+q*.7,R-q*.7),cl(y,T+q*.7,B-q*.55),q,...a)}}
/* 当たる範囲の外の光を、ふわっと消す */""")

R("if(PXF.on)rngFit(C,sk);rngWave(C,sk)}","if(PXF.on){rngFit(C,sk);if(da){const b=C.bx,Z=sk.fz||1,l=x+((d>0?b.l+16:b.r-16)-x)/Z,e=x+((d>0?b.r-20:b.l+20)-x)/Z,c=sk.ic||'#a8d0ff',H=Math.min(60,h*.5);C.ln(l,y-H*.55,e,y-H*.8,c,26,.02,.34).ln(l,y-H*.9,e,y-H*.55,'#ffffff',10,.05,.3).ln(l,y-H*.25,e,y-H*.4,c,14,.08,.3)}}rngWave(C,sk)}")



R("const C=stage(x,y,d,{r:r/(sk.fz||1),h,T,rem,z:sk.fz})","/* v211 絵の大きさの倍率（fz）が敵の位置にもかかり、絵が敵より手前に出ていたのを直す */if(sk.fz&&sk.fz!==1)T=T.map(m=>({...m,x:x+(m.x-x)/sk.fz,y:y+(m.y-y)/sk.fz}));const C=stage(x,y,d,{r:r/(sk.fz||1),h,T,rem,z:sk.fz})")

# ===== v212 ペットの自動バフで体が止まらない =====
R("useSkill(b.id);PET.bt=.7;return}}","{/* v212 ペットがかけるバフ：自分の体には技の動きをつけない（歩き・ジャンプ・攻撃が止まらない） */const a0=p.actT,c0=p.ac;useSkill(b.id);p.actT=a0;p.ac=c0}PET.bt=.7;return}}")


# ===== v213 人形使い（盗賊の7つ目）と、忍者・人形使いだけの装備の絵 =====
R("/* ===== v204 忍者：範囲はせまいが、瞬身して敵を一瞬で倒す ===== */","/* ===== v213 人形使い：人形をたくさん置いて戦う ===== */\nObject.assign(N8,{"+F('pup213.js').strip()+"});\n/* ===== v204 忍者：範囲はせまいが、瞬身して敵を一瞬で倒す ===== */")
R("/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */",F('motif213.js')+"/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */")
R(" shigure:{name:'シグレ',"," koyori:{name:'コヨリ',role:'人形使いの師',hair:'#e8a8b8',hs:7,fc:1,col:'#c86a8a',cape:'#6a8ac8',wpn:'doll',wl:6,hi:'いらっしゃい。……ふふ、今しゃべったのは、この子のほう。人形に好かれる手をしてるね。',low:'糸がまだ重たそう。レベルが上がったら、またこの子に会いに来て。',ok:'はい、あなたの最初の一体。名前は、今夜いっしょに考えようね。'},\n shigure:{name:'シグレ',")
R("['karin',1130],['shigure',1590]);","['karin',1130],['shigure',1590],['koyori',1825]);")
R("hei2:'gori',nin2:'wa'}","hei2:'gori',nin2:'shin',nui2:'doll'}")
R("hei2:'翔刃',nin2:'瞬影'}","hei2:'翔刃',nin2:'瞬影',nui2:'綾糸'}")
R("const CSUB8={ryu2:'腕輪',","const CPT2={nui2:{head:'ぬいぐるみ帽',body:'縫い衣装',bottom:'つぎはぎズボン',shoes:'ぽんぽん靴',glove:'糸の手袋',sub:'操り糸',cape:'つぎはぎケープ',shoulder:'ボタン肩当て',belt:'糸巻き帯'}},CSUB8={ryu2:'腕輪',")
R("s==='sub'&&CSUB8[cls]||CPART[L][s];","s==='sub'&&CSUB8[cls]||CPT2[cls]&&CPT2[cls][s]||CPART[L][s];")
R("const PXL={nin:'slash',","const PXL={nin:'slash',nui:'star',uta:'star',mas:'lance',")
R("const DOTI=/^nin\\d/","const DOTI=/^(nin|nui|uta|mas)\\d/")
# 武器の種類「人形」
R("gsword:'大剣',blade:'硬質剣'};","gsword:'大剣',blade:'硬質剣',doll:'人形'};")
R("gsword:'大剣',blade:'硬質剣（両手）'};","gsword:'大剣',blade:'硬質剣（両手）',doll:'人形'};")
R("gsword:[-12,56],blade:[-8,44]}[w]","gsword:[-12,56],blade:[-8,44],doll:[-5,36],ninto:[-10,37]}[w]")
R("const thr=/spear|fist|dagger/.test(lk.wpn)","const thr=/spear|fist|dagger|ninto|doll/.test(lk.wpn)")
R(":bow?-.35:-.55;if(wk)wr+=s*.06;",":bow?-.35:lk.wpn==='doll'?-1.25:-.55;if(wk)wr+=s*.06;")
R("thr=w==='spear'||w==='fist'||w==='dagger';","thr=w==='spear'||w==='fist'||w==='dagger'||w==='ninto'||w==='doll';")
R("if(a==='dagger')X.scale(1.350,1.350)}dW(a,n)}","if(a==='dagger'||a==='ninto'&&GR(n)<1)X.scale(1.350,1.350);if(a==='doll'){X.rotate(-.786);X.scale(1.300,1.300);X.translate(-14,0)}}dW(a,n)}")
R("else if(kind==='e')EQD[a](GR(n),TP(n),cl,cl&&JOBS[cl]?lineOf(cl):'');","else if(kind==='e')(EQ2[cl]&&EQ2[cl][a]||EQD[a])(GR(n),TP(n),cl,cl&&JOBS[cl]?lineOf(cl):'');")
R("/* 持ち物の絵：同じ絵を切り抜いて正方形に */",F('gear213.js')+"/* 持ち物の絵：同じ絵を切り抜いて正方形に */")
R(" else if(b==='wa'){pleat(-17,-4.500",F('wear213.js').rstrip('\n')+"\n else if(b==='wa'){pleat(-17,-4.500")
R("zev:['tight','snk'],","zev:['tight','snk'],shin:['pants','boot2'],doll:['sock','loaf'],")
R("function cape(b,lk,sw){const a=lk.cape;if(b==='zev'){","function cape(b,lk,sw){const a=lk.cape;if(b==='zev'||b==='shin'){")
R("if(b==='zev')L('M-2.600 2.500H2.800',lk.cape||'#9e2336',1);","if(b==='zev')L('M-2.600 2.500H2.800',lk.cape||'#9e2336',1);if(b==='shin'){S('M-2.700 2.500H3L3.100 8H-2.700Z',mix('#c8ccd8',m,.25),{h:.3});L('M-2.600 5H3',t3(m,-.4),.6)}if(b==='doll'){S('M-3.400 -1.500Q0 -5.500 3.800 -1.500L3.600 3Q0 5 -3.400 3Z',m);R(-2.700,7,5.700,1.400,WH)}")
# 職業だけの見た目：武器と帽子
R("function eqVis(eq){","const GSK={nin2:'ninto'},hatK=c=>c==='nin2'||c==='nui2'?c:lineOf(c),wArt=it=>it.cls&&GSK[it.cls]||it.w;\nfunction eqVis(eq){")
R("v.w=eq.wpn.w;v.wl=","v.w=wArt(eq.wpn);v.wl=")
R("if(eq.head.cls)v.hj=lineOf(eq.head.cls)}","if(eq.head.cls)v.hj=hatK(lineage(eq.head.cls)[2]||eq.head.cls)}")
R("if(Object.hasOwn(WNAME,E.w))ev.w=E.w;","if(Object.hasOwn(WNAME,E.w)||E.w==='ninto')ev.w=E.w;")
R("['warrior','mage','archer','thief'].includes(E.hj)","['warrior','mage','archer','thief','nin2','nui2'].includes(E.hj)")
R("DOT.icon('w',it.w,tierOf(it.lv||1)):DOT.icon('h',it.cls&&JOBS[it.cls]?lineOf(it.cls):'',","DOT.icon('w',wArt(it),tierOf(it.lv||1)):DOT.icon('h',it.cls&&JOBS[it.cls]?hatK(it.cls):'',")
R("w:JOBS[trSel].wpn,wl:n,hl:n,hj:lineOf(trSel)}","w:GSK[lineage(trSel)[2]]||JOBS[trSel].wpn,wl:n,hl:n,hj:hatK(lineage(trSel)[2]||trSel)}")
R(" dagger(t,n){return p(n<3?"," doll(t,n){return p('M22 20L18 2L28 14ZM42 20L46 2L36 14Z',t.m)+c(32,24,14,t.m)+c(27,23,2.6,O)+c(37,23,2.6,O)+p('M22 36H42L46 56H18Z',t.t)+c(32,44,4,t.g)},\n dagger(t,n){return p(n<3?")
# 置いた人形：6種類いっしょに置ける
R("if(same.length>2)SUMS.splice(","if(same.length>(/pdoll/.test(sk.beast)?5:2))SUMS.splice(")
R("['sm_paperdragon',170,130,'bug'],","['sm_paperdragon',170,130,'bug'],...[1,2,3,4,5,6].map(i=>['sm_pdoll'+i,62+i*4,78+i*5,'plant']),")
R("function drawSums(){","""/* v213 人形使いの人形：技の絵と同じドット絵。上から糸でつられて、攻撃の時に体をのばす */
function dollDraw(s){const n=+s.sk.beast.slice(8),k=s.t*(s.lunge>0?2.2:.55),S=.74+n*.045,g=pxNin('pdoll'+n,S,Math.floor(((k%1)+1)%1*5.99)),z=g.width*g._u,b=Math.sin(s.t*2.2+n)*2-s.lunge*7,o=cx.imageSmoothingEnabled;
 cx.save();cx.globalAlpha*=.6;cx.strokeStyle='#fff';cx.lineWidth=1.6;for(const x of[-18,0,18]){cx.beginPath();cx.moveTo(x*.75,b-S*104);cx.lineTo(x,-S*104-58);cx.stroke()}cx.fillStyle='#b87a4a';cx.fillRect(-24,-S*104-62,48,5);cx.fillRect(-3,-S*104-68,6,16);cx.restore();
 cx.imageSmoothingEnabled=false;cx.save();cx.translate(0,b);cx.rotate(s.lunge*-.16);cx.drawImage(g,-z/2,-z/2-58*S,z,z);cx.restore();cx.imageSmoothingEnabled=o}
function drawSums(){""")
R("cx.scale(-s.dir,1);if(sumOk(s.sk.beast))","cx.scale(-s.dir,1);if(/pdoll/.test(s.sk.beast))dollDraw(s);else if(sumOk(s.sk.beast))")
R("im=MOBART.sprite(s.sk.beast,d,Math.floor(s.t*(s.lunge?9:4))%2),a=Math.min(1,s.t*4","im=/pdoll/.test(s.sk.beast)?0:MOBART.sprite(s.sk.beast,d,Math.floor(s.t*(s.lunge?9:4))%2),a=Math.min(1,s.t*4")
R("   if(b==='sm_wolf')C.ln(","""   if(/pdoll/.test(b)){if(i>5)return;const q=s.sk.ic,c2=tint(q,.5),z=+b.slice(8),D=i*.03,X=s.x+s.dir*22,W=C.rs||1;
    if(z===1)C.a(D,.3,k=>DR.swoosh(m.x,my,46,.3+i,s.dir,k,c2,1.3)).b(m.x,my,38,q,D+.05,9);
    else if(z===2)C.ln(X,Y+4,m.x,my,'#ffd08a',18,D,.22).b(m.x,my,50,q,D+.08,11).b(m.x,my,28,'#ffffff',D+.1,8,.2);
    else if(z===3)C.ln(X,Y-20,m.x,my,'#ffffff',10,D,.24).b(m.x,my,48,i%2?q:'#ffd24a',D+.07,10).p({k:'star',c:[q,'#ffd86a'],n:4,x:m.x,y:my,v:[80,220],l:.4,s:.5,dl:D+.07});
    else if(z===4)C.a(D,.34,k=>{for(let j=0;j<3;j++)DR.swoosh(m.x,my+(j-1)*13,50,.4,s.dir,k,j%2?'#ffffff':q,1.2,.8)}).b(m.x,my,40,c2,D+.08,8);
    else if(z===5)C.ln(X,Y-24,m.x,my,'#ff6a7a',26,D,.3).ln(X,Y-24,m.x,my,'#ffffff',10,D,.26).b(m.x,my,54,q,D+.08,11);
    else C.ln(X,Y-20,m.x,my,q,36,D,.34).ln(X,Y-20,m.x,my,'#ffe08a',16,D+.03,.3).b(m.x,my,60,'#ffb06a',D+.09,12)}
   else if(b==='sm_wolf')C.ln(""")
R("sm_griffonbird:'slash2',sm_leo:'zap'}[b],SUMS.length>5?.22:.4","sm_griffonbird:'slash2',sm_leo:'zap',sm_pdoll1:'punch',sm_pdoll2:'boom',sm_pdoll3:'ping',sm_pdoll4:'slash2',sm_pdoll5:'zap',sm_pdoll6:'fireball'}[b],/pdoll/.test(b)?.16:SUMS.length>5?.22:.4")
R("const PXN={nshuri:1,nfuma:1,nkunai:1,nkun1:1}","const PXN={nshuri:1,nfuma:1,nkunai:1,nkun1:1,pdoll1:1,pdoll2:1,pdoll3:1,pdoll4:1,pdoll5:1,pdoll6:1,pnd1:1,pgift:1,pland:1,pclock:1,pstage:1,pfin:1,unote:1,uduo:1,utuo:1,uclef:1,uharp:1,uscore:1,udrum:1,uflute:1,ubird:1,umetro:1,ubell:1,ukeys:1,uorgan:1,ubox:1,ugram:1,ufin:1,xken:1,xfist:1,xsaw:1,xcann:1,xwing:1,xplate:1,xshld:1,xhelm:1,xcore:1,xbolt:1,xgate:1,xfort:1,xgiant:1,xfin:1,xfistd:1}")
R("function pxNin(n,s,kq){const U=s>2.4?4","function pxNin(n,s,kq){const U=/^[pux]/.test(n)?s>3?5:s>2?4:s>1.2?3:2:s>2.4?4")
R("const spin=/^(nshuri|nfuma|ninx)$/.test(n)","const spin=/^(nshuri|nfuma|ninx|pdoll.|pland|pclock|pfin|pgift|pstage|ubird|umetro|ubell|uorgan|ubox|ugram|ufin|udrum|xsaw|xcore|xgate|xfort|xgiant|xfin|xwing|xcann)$/.test(n)")
# おまかせマクロ：置く人形は全部入れる
R("...sum.filter(k=>!SK[k].kb).slice(-2)]","...sum.filter(k=>!SK[k].kb).slice(isLine('nui2')?-6:-2)]")
R("let selSlot=0;","""/* v213 人形使い：置いた人形の威力。同じ次の広範囲技の合計を1回分の目安にする。置く動きは軽く、同じ人形は1体だけ */
const DOLLX={nui2b:[0,1.7],nui3b:['nui3c',.82],nui4c:['nui4b',.62],nui5c:['nui5b',.62],nui7b:['nui6b',1.12],nui9b:['nui8b',1.05]};
for(const k in DOLLX){const s=SK[k],[z,x]=DOLLX[k],Z=z&&SK[z],T=Z?Z.m*(Z.hits||1)*(Z.mh||1):.17*8;s.m=+(T*x*s.per/s.hits).toFixed(5);s.cd=.6;s.sp=[1.5,.2];delete s.dist;delete s.kb}
let selSlot=0;""")
R("const pxMo=(n,X,Y,s,r,k,d,life)=>PXN[n]&&s<=1.75?","const pxMo=(n,X,Y,s,r,k,d,life)=>PXN[n]&&(/fin$/.test(n)?s>2.2:s<=1.75||/^[pux]/.test(n))?")
R("Math.round(p[i+j]/36)*36)}x.setTransform(1,0,0,1,0,0);","Math.round(p[i+j]/36)*36)}if(/^[pux]/.test(n)&&s>1.75){/* v213 大きい人形：左上を明るく右下を暗く、点の影で布の感じを出す */const W=R*2,q0=p.slice(),al=(x,y)=>x<0||y<0||x>=W||y>=W?0:q0[(y*W+x)*4+3],B=[0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5],D=Math.max(3,Math.round(R*.1));for(let y=0;y<W;y++)for(let x=0;x<W;x++){const i=(y*W+x)*4;if(!p[i+3]||q0[i]+q0[i+1]+q0[i+2]<230)continue;let v=((x+y)/W-1)*.9+(al(x+D,y+D)?0:.55)-(al(x-D,y-D)?0:.4)+(B[(y&3)<<2|x&3]/16-.5)*.42;v=v>.42?.74:v>.12?.87:v<-.45?1.16:1;for(let j=0;j<3;j++)p[i+j]=Math.min(255,p[i+j]*v+(v<1&&j===2?10:v>1?8:0))}}x.setTransform(1,0,0,1,0,0);")
R("const pxNinPut=(n,X,Y,s,r,k,d)=>{","const pxNinPut=(n,X,Y,s,r,k,d)=>{if(/^[pux]/.test(n))s=Math.min(s,n==='pstage'?3.6:3.2);")

# ===== v214 当たる音を、どの職業も「ザザザ」（斬る音）にそろえる =====
R("const HSF={slash:'hs',lance:'hl',crystal:'hc',flame:'hf',star:'ht'}","const HSF={slash:'hs',lance:'hs',crystal:'hs',flame:'hs',star:'hs'}")


# ===== v215 吟遊詩人（弓使いの新しい2次職） =====
R("/* ===== v213 人形使い：人形をたくさん置いて戦う ===== */","/* ===== v215 吟遊詩人：音符と五線の波 ===== */\nObject.assign(N8,{"+F('uta215.js').strip()+"});\n/* ===== v213 人形使い：人形をたくさん置いて戦う ===== */")
R("/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */",F('motif215.js')+"/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */")
R(" koyori:{name:'コヨリ',"," kanon:{name:'カノン',role:'吟遊詩人の師',hair:'#e8c87a',hs:2,fc:1,col:'#3a8a8a',cape:'#e8a04a',wpn:'harp',wl:6,hi:'いい風だね。……今の風、ファの音だったよ。あなたの足音も、なかなかいい拍子だ。',low:'まだ歌にするには、旅が短いかな。レベルが上がったら、つづきを聞かせて。',ok:'おめでとう。最初の歌は、もうできてるよ。題名は「きょう」。'},\n koyori:{name:'コヨリ',")
R("['shigure',1590],['koyori',1825]);","['shigure',1590],['koyori',1825]);MAPS.archer_town.npcs.push(['kanon',1590]);")
R("nin2:'shin',nui2:'doll'}","nin2:'shin',nui2:'doll',uta2:'bard'}")
R("nin2:'瞬影',nui2:'綾糸'}","nin2:'瞬影',nui2:'綾糸',uta2:'詩風'}")
R("const CPT2={","const CPT2={uta2:{head:'旅の羽根帽子',body:'楽士の衣',bottom:'しま模様の旅ズボン',shoes:'おどり靴',glove:'爪弾きの手袋',sub:'楽譜',cape:'五線のマント',shoulder:'音符の肩当て',belt:'笛さしの帯'},")
R("blade:'硬質剣',doll:'人形'};","blade:'硬質剣',doll:'人形',harp:'竪琴'};")
R("blade:'硬質剣（両手）',doll:'人形'};","blade:'硬質剣（両手）',doll:'人形',harp:'竪琴'};")
R("X.translate(38,42);if(w==='bow')","X.translate(38,42);if(w==='bow'||w==='harp')")
R("tx=atk?(lk.wpn==='bow'?","tx=atk?(lk.wpn==='bow'||lk.wpn==='harp'?")
R("bow=lk.wpn==='bow',two8=","bow=lk.wpn==='bow'||lk.wpn==='harp',two8=")
R("bowW=w==='bow',thr=","bowW=w==='bow'||w==='harp',thr=")
R("if(kind==='w'){if(a==='bow')X.rotate(-.3);","if(kind==='w'){if(a==='harp'){X.rotate(.12);X.scale(1.150,1.150)}else if(a==='bow')X.rotate(-.3);")
R("/* 持ち物の絵：同じ絵を切り抜いて正方形に */",F('gear215.js')+"/* 持ち物の絵：同じ絵を切り抜いて正方形に */")
R(" else if(b==='wa'){pleat(-17,-4.500",F('wear215.js').rstrip('\n')+"\n else if(b==='wa'){pleat(-17,-4.500")
R("shin:['pants','boot2'],doll:['sock','loaf'],","shin:['pants','boot2'],doll:['sock','loaf'],bard:['tight','boot'],")
R("hatK=c=>c==='nin2'||c==='nui2'?c:lineOf(c)","hatK=c=>/^(nin|nui|uta)2$/.test(c)?c:lineOf(c)")
R("'thief','nin2','nui2'].includes(E.hj)","'thief','nin2','nui2','uta2'].includes(E.hj)")
R(" doll(t,n){return p('M22 20"," harp(t,n){return l('M24 14V44M32 14V44M40 14V44','#fff',2.4)+l('M14 8Q8 40 26 52H38Q56 40 50 8',t.m,7)+l('M14 18Q32 26 50 18',t.t,5)+c(32,52,5,t.g)},\n doll(t,n){return p('M22 20")
# 音：竪琴のひと鳴らしと、波
R(" magic:[.7,()=>{"," harp:[1.1,()=>{[67,72,76,79,84,88].forEach((n,i)=>{pluck(n,i*.032,.55,.34,'triangle');bell(n+12,i*.032+.004,.4,.05)})}],wave:[.9,()=>{N(0,.75,.5,'bandpass',500,2600,1.6,.12);N(.05,.6,.22,'highpass',3000,6500,1,.15);pad([55,62,67],0,.7,.12,'triangle',1500)}],\n magic:[.7,()=>{")
R("ping flower'.split(' '))","ping flower harp wave'.split(' '))")
R("let selSlot=0;","""/* v215 吟遊詩人：基本攻撃は音の一弾き。範囲と威力は、前の次より必ず大きく */
{const UR={uta2b:270,uta3a:290,uta3b:320,uta3c:350,uta4a:360,uta4b:400,uta4c:430,uta5b:440,uta5c:460,uta6b:500,uta7b:560,uta8b:610,uta9b:660,uta10b:710,uta2a:300,uta5a:480,uta6a:520,uta7a:560,uta8a:600,uta9a:640,uta10a:690},UH={2:210,3:230,4:270,5:300,6:320,7:340,8:360,9:380,10:400},done=new Set();
 for(const k in UR){const s=SK[k],T=+k.match(/\\d+/)[0];s.r=UR[k];s.h=UH[T];delete s.fz;s.m=+(s.m*(k==='uta3b'?.92:k==='uta3c'?.88:T<4?1:/uta5[bc]/.test(k)?.96:T<6?.86:.82)).toFixed(5)}
 for(const j of lineage('uta10'))if(JOBS[j].tier>1){const b=JOBS[j].basic;if(done.has(b))continue;done.add(b);b.t='melee';b.r=250;b.h=150;b.n=1;b.hits=(b.hits||1)*(b.mh||1);for(const q of['mh','spd','pierce','wide'])delete b[q];b.id=b.fxid='b_uta'}}
let selSlot=0;""")


# ===== v216 魔装士（戦士の新しい2次職・よろいに変身） =====
R("/* ===== v215 吟遊詩人：音符と五線の波 ===== */","/* ===== v216 魔装士：よろいに変身して戦う ===== */\nObject.assign(N8,{"+F('mas216.js').strip()+"});\n/* ===== v215 吟遊詩人：音符と五線の波 ===== */")
R("/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */",F('motif216.js')+"/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */")
R(" kanon:{name:'カノン',"," hagane:{name:'ハガネ',role:'魔装士の師',hair:'#c8ccd8',hs:3,fc:2,col:'#4a5678',cape:'#d8683a',wpn:'maken',wl:8,hi:'このよろいか？ 重くはない。こいつのほうが、おれを着ているからな。',low:'まだ呼んでも来てくれないだろう。レベルが上がったら、もう一度ためしてみろ。',ok:'聞こえたか、今の音。お前のよろいが、返事をしたんだ。'},\n kanon:{name:'カノン',")
R("MAPS.archer_town.npcs.push(['kanon',1590]);","MAPS.archer_town.npcs.push(['kanon',1590]);MAPS.warrior_town.npcs.push(['hagane',1825]);")
R("nui2:'doll',uta2:'bard'}","nui2:'doll',uta2:'bard',mas2:'kou'}")
R("nui2:'綾糸',uta2:'詩風'}","nui2:'綾糸',uta2:'詩風',mas2:'魔装'}")
R("const CPT2={","const CPT2={mas2:{head:'額当て',body:'戦衣',bottom:'脚衣',shoes:'脚甲',glove:'腕甲',sub:'核',cape:'背翼',shoulder:'肩甲',belt:'帯核'},")
R("blade:'硬質剣',doll:'人形',harp:'竪琴'};","blade:'硬質剣',doll:'人形',harp:'竪琴',maken:'魔剣'};")
R("blade:'硬質剣（両手）',doll:'人形',harp:'竪琴'};","blade:'硬質剣（両手）',doll:'人形',harp:'竪琴',maken:'魔剣'};")
R("doll:[-5,36],ninto:[-10,37]}[w]","doll:[-5,36],ninto:[-10,37],maken:[-11,50]}[w]")
R("/* 持ち物の絵：同じ絵を切り抜いて正方形に */",F('gear216.js')+"/* 持ち物の絵：同じ絵を切り抜いて正方形に */")
R(" else if(b==='wa'){pleat(-17,-4.500",F('wear216.js').strip('\n')+"\n else if(b==='wa'){pleat(-17,-4.500")
R("bard:['tight','boot'],","bard:['tight','boot'],kou:['pants','boot2'],maso:['pants','boot2'],")
R("function cape(b,lk,sw){const a=lk.cape;","""function cape(b,lk,sw){const a=lk.cape;if(b==='kou'||b==='maso'){const M=b==='maso',c=M?lk.gl||'#8af0ff':'#8af0ff',k=M?1:.62,w=sw*.5;for(const[s,y]of[[-1,0],[1,3]]){const p=(x,z)=>`${(s*x*k+(s<0?-2:1)).toFixed(1)} ${(-27+y+(z-w)*k).toFixed(1)}`;if(M)S(`M${p(6,2)}L${p(34,-24)}L${p(27,-6)}L${p(37,0)}L${p(26,6)}L${p(31,17)}L${p(17,14)}L${p(18,27)}L${p(5,15)}Z`,mix(c,'#ffffff',.35),{l:.6,lc:t3(c,-.45),k:.2});S(`M${p(4,0)}L${p(26,-20)}L${p(20,-5)}L${p(28,1)}L${p(18,5)}L${p(22,14)}L${p(11,11)}L${p(4,12)}Z`,M?lk.col:a||'#66728c');L(`M${p(8,1)}L${p(20,-11)}M${p(9,6)}L${p(20,2)}`,c,.9)}return}""")
R("if(b==='doll'){S('M-3.400 -1.500Q0 -5.500","if(b==='kou'||b==='maso'){const M=b==='maso',k=lk.cape||'#c8d4e8';S('M-3 3H3.300L3.700 9H-3.300Z',M?lk.col:mix(k,'#ffffff',.2));L('M-2.200 6H2.600',M?lk.gl||'#8af0ff':'#8af0ff',.9);S(M?'M-6 -.5Q-5.500 -7 .5 -7Q6.500 -6 6 1Q1 4.500 -6 -.5Z':'M-4 -.5Q-3.500 -5 .6 -5Q5 -4 4.500 1Q0 3 -4 -.5Z',M?k:m);if(M)S('M-1.500 -5.500L-6 -11L3.500 -6.500Z',k,{h:.3})}if(b==='doll'){S('M-3.400 -1.500Q0 -5.500")
R("hatK=c=>/^(nin|nui|uta)2$/.test(c)?c:lineOf(c)","hatK=c=>/^(nin|nui|uta|mas)2$/.test(c)?c:lineOf(c)")
R("'nui2','uta2'].includes(E.hj)","'nui2','uta2','mas2'].includes(E.hj)")
R(" harp(t,n){return l('M24 14"," maken(t,n){return W.sword(t,n)},\n harp(t,n){return l('M24 14")
R("return{draw,cache,build,icon,wcv}})();","return{draw,cache,build,icon,wcv,MSF}})();")
# 変身
R("applyPB(sk.buf,v,dur);castParty(","applyPB(sk.buf,v,dur);if(id==='mas2e'){const n=performance.now();if(!tfOn())p.tfS=n+440;p.tfU=n+dur*1000}castParty(")
R("function myLook(){const l=lookOf(P.job,P.look,eqVis(P.eq));","""/* v216 魔装士の変身：見た目だけを、転職の段階ごとのよろいに変える */
const tfForm=j=>[0,0,0,1,2,3,3,4,4,5,5][JOBS[j]?.tier||2]||0,tfOn=()=>P.hp>0&&(P.tfU||0)>performance.now()&&!(P.tfS>performance.now()&&P.tfS<performance.now()+500)&&isLine('mas2');
function tfLook(l,f){const[m,k,g]=DOT.MSF[f]||DOT.MSF[0];return Object.assign(l,{tf:f+1,cs:0,bdn:'maso',hat:m,hj:'maso',hl:f*2+1,col:m,cape:k,gl:g,leg:tint(m,-.3),shoe:k,glove:k,hs:0,hair:tint(m,-.45),ear:0})}
function myLook(){const l=lookOf(P.job,P.look,eqVis(P.eq));if(tfOn())tfLook(l,tfForm(P.job));""")
R("e:eqVis(P.eq)}","e:tfOn()?{...eqVis(P.eq),tf:1}:eqVis(P.eq)}")
R("o.ev=ev}","if(E.tf&&lineage(o.job).includes('mas2'))ev.tf=1;o.ev=ev}")
R("DOT.draw(x,y,dir,pose,walkT,lk,alpha,imgKey)}","""if(!lk.tf)return DOT.draw(x,y,dir,pose,walkT,lk,alpha,imgKey);const c=lk.gl,T=performance.now()/1000;cx.save();cx.translate(x,y);cx.save();cx.globalAlpha*=.8;glow(0,-44,62+Math.sin(T*4)*5,c,.34);for(let i=0;i<5;i++){const u=(T*.8+i*.2)%1;cx.globalAlpha=(alpha??1)*Math.sin(u*3.14)*.9;cx.fillStyle=i%2?'#ffffff':c;const z=i%2?2:3;cx.fillRect(Math.round(Math.sin(i*2.4+T)*26),Math.round(-8-u*84),z,z*2)}cx.restore();cx.scale(1.16,1.16);DOT.draw(0,0,dir,pose,walkT,lk,alpha,imgKey);cx.restore()}""")
R("let selSlot=0;","""/* v216 魔装士：範囲は、前の次より必ず大きく */
{const UR={mas2a:215,mas2b:230,mas3a:255,mas3b:275,mas3c:340,mas4a:305,mas4b:330,mas4c:400,mas5b:370,mas5c:440,mas6b:475,mas7b:515,mas8b:560,mas9b:605,mas10b:655,mas5a:290,mas6a:310,mas7a:335,mas8a:360,mas9a:385,mas10a:415},UH={2:200,3:220,4:250,5:270,6:290,7:310,8:330,9:350,10:370};
 for(const k in UR){const s=SK[k],T=+k.match(/\\d+/)[0];s.r=UR[k];s.h=Math.max(s.h||0,UH[T]);delete s.fz;s.m=+(s.m*({mas2b:.85,mas3a:1.6,mas3b:1.4,mas3c:1.12,mas4b:1.1,mas5b:1.15,mas10a:1.12,mas10b:1.06}[k]||1)).toFixed(5)}}
let selSlot=0;""")
R(" return{hair:look.hair||HAIRS[0],col:ev.body"," const L0={hair:look.hair||HAIRS[0],col:ev.body")
R("hl:ev.hl|0,hj:ev.hj||''}}","hl:ev.hl|0,hj:ev.hj||''};return ev.tf?tfLook(L0,tfForm(job)):L0}")


# ===== v217 変身の姿を描き直し・職業ごとの個性 =====
R("return{draw,cache,build,icon,wcv,MSF}})();",F('knight217.js')+"return{draw,cache,build,icon,wcv,MSF,KN}})();")
R("cx.scale(1.16,1.16);DOT.draw(0,0,dir,pose,walkT,lk,alpha,imgKey);cx.restore()}","cx.restore();return DOT.KN.draw(x,y,dir,pose,walkT,lk.at,lk.tf-1,alpha??1,OLW)}")

R("let selSlot=0;",F('trait217.js')+"let selSlot=0;")
R("let d=power(sk)*mult*(.85+Math.random()*.3);","let d=power(sk)*mult*trMul(m,sk,cr)*(.85+Math.random()*.3);")
R("(isLine('nin2')?1.25:1)*(1+pbv('spd'))","(isLine('nin2')?1.25:trOf()?.mv||1)*(1+pbv('spd'))")
R("(p.pas?.dr||0)+pbv('dr'))))","(p.pas?.dr||0)+pbv('dr')+trDr())))")
R("v:Math.max(1,Math.round(g/n)),t:0,ground:false});","v:Math.max(1,Math.round(g*(trLn()==='kaitou'?1.2:1)/n)),t:0,ground:false});")
R("if(!m.d.boss){m.pl={x:","if(!m.d.boss){m._pT=performance.now();m.pl={x:")
R("<p>${J.desc||''}</p></div></div>\n <div class=\"trl\">","<p>${J.desc||''}</p></div></div>${trHtml(trSel)}\n <div class=\"trl\">")
R("`【${j.name}】${j.desc}`","`【${j.name}】${j.desc}${TRAIT[id]?'\\n得意：'+TRAIT[id].g+'\\n苦手：'+TRAIT[id].b:''}`")
R("<div class=\"tabs skt\">${tabs}</div>","<div class=\"tabs skt\">${tabs}</div>${trHtml(p.job)}")

# ===== v218 どの職業にも移動技 =====
R("const p=P,k=s.mv,x0=p.x,y0=p.y,{dx,dy}=mvDir();","let AL=0;{const q=mvDir();if(s.alt&&(q.dx||q.dy>0)){AL=s.alt.cd;s={...s,...s.alt}}}const p=P,k=s.mv,x0=p.x,y0=p.y,{dx,dy}=mvDir();if(AL)p.cd[id]=Math.min(p.cd[id]||AL,AL);")

# ===== v219 契約獣が飛び回る・角笛の音をやめる =====
R("function updateSums(dt){",F('beast219.js')+"function updateSums(dt){")
R("  if(!s.sk.fix){const kp=KPOS[s.sk.beast]","  const KB=KBST[s.id]&&BRK[s.sk.beast]!==undefined,bh=KB&&s.t>0?beastFly(s,w,dt):null;\n  if(!KB&&!s.sk.fix){const kp=KPOS[s.sk.beast]")
R("s.lunge=Math.max(0,s.lunge-dt*3.4);s.at-=dt;if(s.at>0)continue;s.at=s.sk.per;","s.lunge=Math.max(0,s.lunge-dt*3.4);s.at-=dt;if(KB){if(!bh){if(s.at<=0&&!s.go&&s.t>0){const m=bPick(s,w);if(!m){s.at=.2;continue}const x1=m.x,y1=m.y-30,D=Math.hypot(x1-s.x,y1-s.y),sg=x1>s.x?1:-1;s.go={m,x0:s.x,y0:s.y,x1,y1,cx:(s.x+x1)/2+(Math.random()-.5)*120,cy:Math.min(s.y,y1)-30-Math.random()*D*.32,t:0,d:Math.max(.12,Math.min(.3,D/1900)),s:sg};s.at=s.sk.per}continue}}else{if(s.at>0)continue;s.at=s.sk.per}const hR=KB?150+BRK[s.sk.beast]*17:s.sk.r;")
R("Math.abs(m.x-s.x)<s.sk.r&&Math.abs(m.y-m.d.h*.5-(s.y-30))<340)","Math.abs(m.x-s.x)<hR&&Math.abs(m.y-m.d.h*.5-(s.y-30))<(KB?hR*.8+40:340))")
R("if(!ts.length){s.at=.25;continue}\n  s.dir=ts[0].x>s.x?1:-1;","if(!ts.length){if(!KB)s.at=.25;continue}\n  if(!KB)s.dir=ts[0].x>s.x?1:-1;")
R("if(!/bird|dragon/.test(s.sk.beast))E(s.x,s.y,d.w*.34,6,'rgba(30,20,40,.25)',null);cx.translate(","if(KBST[s.id])beastTrail(s);else if(!/bird|dragon/.test(s.sk.beast))E(s.x,s.y,d.w*.34,6,'rgba(30,20,40,.25)',null);cx.translate(")
R("cx.scale(-s.dir,1);if(/pdoll/.test(s.sk.beast))","cx.scale(-s.dir,1);if(KBST[s.id]&&s.tl)cx.rotate(-s.tl);if(/pdoll/.test(s.sk.beast))")
R("s.at=.3+i*.09;s.t=-i*.05})}","s.at=.3+i*.09;s.t=-i*.05;s.n=i;s.an=i*2.4;s.vx=(i%2?-1:1)*(200+i*50);s.vy=-260-i*30})}")
R("flower glass gravity hammer hc1 hc2 heal hf1 hf2 hit hit2 hit3 hit4 hl1 hl2 holy horn hs1","flower glass gravity hammer hc1 hc2 heal hf1 hf2 hit hit2 hit3 hit4 hl1 hl2 holy hs1")
R("horn:[1.1,()=>{pad([50,57,62],0,.32,.4,'sawtooth',1500);pad([55,62,67],.26,.76,.42,'sawtooth',1900)}]","horn:[.9,()=>{N(0,.3,.42,'bandpass',700,4600,1.6,.16);N(.24,.3,.3,'highpass',5200,8200,.8,.01);[79,84,88,91].forEach((n,i)=>bell(n,.22+i*.035,.6,.2))}]")
R("N(.05,.6,.22,'highpass',3000,6500,1,.15);pad([55,62,67],0,.7,.12,'triangle',1500)}]","N(.05,.6,.22,'highpass',3000,6500,1,.15)}]")
R("この技を使うと、覚えた契約獣が全部いっしょに出る。","この技を使うと、覚えた契約獣が全部いっしょに出て、1体ずつ自由に飛び回って攻撃する。強い獣ほど遠くまで飛んでいく。")

# v220 兵団のワイヤー滑空
R("function mvFx(s,x0,y0,x1,y1,d,rem,i=0){",F('wire220.js')+"function mvFx(s,x0,y0,x1,y1,d,rem,i=0){")
R("if(WIRE8[id]&&(k!=='multi'||i<8))wire8(","if(WIRE8[id]&&rem)wire8(")
R("if(k==='flash'){const u=p.mvU[id]||0;if(!p.ground&&u>=s.ch)return cancel('空中では'+s.ch+'回まで');\n  let a=dx,b=dy;if(!a&&!b)a=d;if(p.ground&&b>0&&!a){const f=onSurf(p.x,p.y);if(f==='g'){b=0;a=d}}","if(k==='flash'){const u=p.mvU[id]||0;if(!p.ground&&u>=s.ch)return cancel('空中では'+s.ch+'回まで');\n  let a=dx,b=dy;if(!a&&!b)a=d;if(p.ground&&b>0){const f=onSurf(p.x,p.y);if(f==='g'&&(!a||WIRE8[id])){b=0;a=a||d}}if(WIRE8[id])return(s.sct?swBurst:swGo)(id,s,lv,a,b);")
R("function mvTick(dt){const p=P;wing8(dt);","function mvTick(dt){const p=P;wing8(dt);if(swTick(dt))return true;")
R("if(P){P.pull=P.slam=null;P.flyT=0}","if(P){P.pull=P.slam=null;P.flyT=0;swStop()}")
R("p.pull=p.slam=null;p.flyT=0;p.knock=0;p.exp=","p.pull=p.slam=null;swStop();p.flyT=0;p.knock=0;p.exp=")
R("p.dj=2;p.airT=.4;","p.dj=2;p.airT=.4;if(isLine('hei2'))swGlide();")
R("else draw8(P,()=>{wingDraw(P,1);drawChibi(","else swDraw(),swTilt(P,1,()=>draw8(P,()=>{wingDraw(P,1);drawChibi(")
R("'ch_'+P.job);wingBar()});","'ch_'+P.job);wingBar()}));")
R("else draw8(o,()=>{wingDraw(o);drawChibi(o.x,o.y,o.dir,o.pose,o.walkT,lookOf(o.job,o.look,o.ev),1,'ch_'+o.job)});","else swTilt(o,0,()=>draw8(o,()=>{wingDraw(o);drawChibi(o.x,o.y,o.dir,o.pose,o.walkT,lookOf(o.job,o.look,o.ev),1,'ch_'+o.job)}));")

R("let selSlot=0;","""{ACT8.hei2f=ACT8.hei4d='';const Z='回まで。敵に当てると回数が戻る。空中ジャンプからも、そのまま滑れる。';
SK.hei2f.tip='ワイヤーを撃ちこみ、巻き取る勢いで空中を滑る。押している方向（左右・上・下・ななめ）へ飛び、勢いは次のワイヤーへつながる。滑りながら攻撃できる。空中では'+SK.hei2f.ch+Z;
SK.hei4d.tip='もっと速く、もっと長く、ワイヤーで空中を滑りつづける。左右・上・下・ななめへ自由に飛べて、滑りながら攻撃できる。空中では'+SK.hei4d.ch+Z;
for(const[k,d,r,h]of[['hei3g',330,460,350],['hei5d',400,590,400]]){const s=SK[k];s.mv='flash';s.sct=1;s.dist=d;s.r=r;s.h=h;s.ch=4;s.norf=1}
for(let t=5;t<11;t++){const s=SK['hei'+t+'a'];s.r=s.bk=480+t*24;s.h=300+t*14;s.tip+=' ワイヤーで敵へ飛びこみ、斬りぬけた勢いで通りすぎる。続けて使うと、折り返して何度も斬る。'}
SK.hei3g.name='散刃滑空';SK.hei3g.tip='押している方向へ滑りながら、折れた刃をまわりへ飛び散らせる。敵は追わず、最後は勢いのまま滑りぬける。';SK.hei5d.tip='目にも止まらない速さで押している方向へ滑り、たくさんの刃を広く飛び散らせる。敵は追わず、最後は勢いのまま滑りぬける。';
TRAIT.hei2.g='ワイヤーで空中を滑りつづけて斬る。上下にも強い'}
let selSlot=0;""")

# v221 兵団：転職するほど速く
R("if(!p.ground&&u>=s.ch)return cancel('空中では'+s.ch+'回まで');\n  let a=dx,b=dy;if(!a&&!b)a=d;if(p.ground&&b>0){","{const ch=WIRE8[id]?swCh(s):s.ch;if(!p.ground&&u>=ch)return cancel('空中では'+ch+'回まで')}\n  let a=dx,b=dy;if(!a&&!b)a=d;if(p.ground&&b>0){")
R("cam.x+=(tx-cam.x)*Math.min(1,dt*6);cam.y+=(ty-cam.y)*Math.min(1,dt*6);","{const cf=P.sw?6+Math.hypot(P.vx,P.vy)/190:6;cam.x+=(tx-cam.x)*Math.min(1,dt*cf);cam.y+=(ty-cam.y)*Math.min(1,dt*cf)}")
R("空中ジャンプからも、そのまま滑れる。'","転職するたびに速くなり、9次からは回数の限りなく滑れる。'")

R("function act8(o,id){","function act8(o,id){if(o===P&&HEIB.test(id))swHome(id);")

# v223 戦乙女・暗殺者・パラディンの見た目と、戦乙女のヒット数
R("function hitFx(m,cr,sk){","function hitFx(m,cr,sk){if(sk&&LFK[sk.id]&&Math.random()<.22){const q=LFK[sk.id][0],x=m.x+rnd(-20,20),y=m.y-m.d.h*.5+rnd(-20,20);q==='v'?lfAdd({k:'pet',i:Math.random()*3|0,p:0,x,y,vx:rnd(-160,160),vy:rnd(-200,-40),g:120,sw:30,L:1.1}):q==='s'?lfAdd({k:'cut',x,y,r:rnd(-1.2,1.2),vr:0,L:.22,s:.75}):lfAdd({k:'str',x,y,vy:-90,dr:.5,L:.7,s:1.1,r:0,vr:0})}")
R("else if(sk.t==='proj')C.s('zap')}","else if(sk.t==='proj')C.s('zap');if(LFK[id])lineFx(id,x,y,d,sk,rem)}")
R("function mvFx(s,x0,y0,x1,y1,d,rem,i=0){if((rem?OPT.fxOther:1)<=0)return;","function mvFx(s,x0,y0,x1,y1,d,rem,i=0){if((rem?OPT.fxOther:1)<=0)return;if(LFK[s.id]&&!i){lineFx(s.id,x0,y0,d,s,rem);lineFx(s.id,x1,y1,d,s,rem)}")
R("if(_u)BLM.end();drawLoot()}","if(_u)BLM.end();lfDraw(dt);drawLoot()}")
R("let selSlot=0;",F('line223.js')+"""/* v223 戦乙女の系譜：ヒット数をさらに2倍、1回の威力を半分（合計は同じ） */
{const f=s=>{if(!s||!s.m||s._h2||!/^(melee|zone|proj|dash|mv)$/.test(s.t))return;s._h2=1;if(s.mh)s.mh*=2;else s.hits=(s.hits||1)*2;s.m=+(s.m/2).toFixed(7)};for(const j of lineage('sei10').slice(2)){for(const k of JOBS[j].skills){if(SK[k].uk)continue;f(SK[k]);SK[k].tip=SK[k].tip.replace(/(\\d+)(?=連撃|回(舞|つら))/g,n=>n*2)}f(JOBS[j].basic)}}
let selSlot=0;""")

R("if(PXF.on){rngFit(C,sk);","if(PXF.on&&!HEIB.test(id)){rngFit(C,sk);")

R("rngWave(C,sk)}if(!rem&&PXF.on!==undefined","if((LFK[id]||'')[0]!=='s')rngWave(C,sk)}if(!rem&&PXF.on!==undefined")

# 使い回しの光の柱・波紋・はねる光を、専用のエフェクトがある職業では出さない
R(":C=>{f0(C);flair(C,q,t0)}",":C=>{f0(C);if(!LFK[k])flair(C,q,t0)}")
R("if((LFK[id]||'')[0]!=='s')rngWave(C,sk)}","if(!LFK[id])rngWave(C,sk)}")
R("""q==='s'?lfAdd({k:'cut'""","""q==='t'?lfAdd({k:'gls',c:0,x,y,vx:rnd(-160,160),vy:rnd(-220,-50),g:260,vr:6,L:.6,s:1}):q==='k'?lfAdd({k:'gem',c:Math.random()*5|0,x,y,vx:rnd(-150,150),vy:rnd(-230,-70),g:320,L:.7,s:1,vr:0,r:0}):q==='h'?lfAdd({k:'bld',x,y,vx:rnd(-260,260),vy:rnd(-300,-80),g:420,vr:rnd(-14,14),L:.7,s:.7}):q==='s'?lfAdd({k:'cut'""")
# ヒット数がとても多い技は、当たった光を半分にして軽くする（数字と音はそのまま）
R("if(OPT.fxMe>0&&(!idx||fx.length<150))hitFx(m,cr,sk);","if(OPT.fxMe>0&&(!idx||fx.length<150)&&!((idx&1)&&(sk.hits||1)*(sk.mh||1)>40))hitFx(m,cr,sk);")

# ===== v224 飛剣士（戦士の新しい2次職・剣30本） =====
R("/* ===== v216 魔装士：よろいに変身して戦う ===== */","/* ===== v224 飛剣士：体のまわりの剣が1本ずつ飛ぶ ===== */\nObject.assign(N8,{"+F('tsu222.js').strip()+"});\n/* ===== v216 魔装士：よろいに変身して戦う ===== */")
R("/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */",F('motif222.js')+"/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */")
R(" hagane:{name:'ハガネ',"," saya:{name:'サヤ',role:'飛剣士の師',hair:'#5a6ac8',hs:4,fc:1,col:'#2c3458',cape:'#8ac8ff',wpn:'hiken',wl:8,hi:'剣はね、投げたら帰ってくるの。ちゃんと名前をよんであげればね。',low:'まだ剣のほうが、あなたを見つけられないみたい。もう少し強くなったら、またおいで。',ok:'ほら、三本。もうあなたのまわりを回りはじめた。気に入られたね。'},\n hagane:{name:'ハガネ',")
R("MAPS.warrior_town.npcs.push(['hagane',1825]);","MAPS.warrior_town.npcs.push(['hagane',1825]);MAPS.warrior_town.npcs.push(['saya',175]);")
R("mas2:'kou'}","mas2:'kou',tsu2:'ken'}")
R("mas2:'魔装'}","mas2:'魔装',tsu2:'飛剣'}")
R("const CPT2={","const CPT2={tsu2:{head:'剣冠',body:'礼装',bottom:'脚衣',shoes:'靴',glove:'手袋',sub:'剣環',cape:'剣衣',shoulder:'剣飾り',belt:'剣帯'},")
R("blade:'硬質剣',doll:'人形',harp:'竪琴',maken:'魔剣'};","blade:'硬質剣',doll:'人形',harp:'竪琴',maken:'魔剣',hiken:'飛剣'};")
R("blade:'硬質剣（両手）',doll:'人形',harp:'竪琴',maken:'魔剣'};","blade:'硬質剣（両手）',doll:'人形',harp:'竪琴',maken:'魔剣',hiken:'飛剣'};")
R("maken:[-11,50]}[w]","maken:[-11,50],hiken:[-13,49]}[w]")
R("/* 持ち物の絵：同じ絵を切り抜いて正方形に */",F('gear222.js')+"/* 持ち物の絵：同じ絵を切り抜いて正方形に */")
R(" else if(b==='wa'){pleat(-17,-4.500",F('wear222.js').strip('\n')+"\n else if(b==='wa'){pleat(-17,-4.500")
R("kou:['pants','boot2'],","kou:['pants','boot2'],ken:['pants','boot2'],")
R("hatK=c=>/^(nin|nui|uta|mas)2$/","hatK=c=>/^(nin|nui|uta|mas|tsu)2$/")
R("'uta2','mas2'].includes(E.hj)","'uta2','mas2','tsu2'].includes(E.hj)")
R(" maken(t,n){return W.sword(t,n)},"," maken(t,n){return W.sword(t,n)},hiken(t,n){return W.sword(t,n)},")
R("uta:'star',mas:'lance',","uta:'star',mas:'lance',tsu:'lance',")
R("const DOTI=/^(nin|nui|uta|mas)\\d/","const DOTI=/^(nin|nui|uta|mas|tsu)\\d/")
R("xfin:1,xfistd:1}","xfin:1,xfistd:1,xt2:1,xt3:1,xt4:1,xt5:1,xt6:1,xt7:1,xt8:1,xt9:1,xt10:1,xtring:1,xtshd:1,xtbig:1,xtvol:1,xtbigd:1,xtfin:1}")
R("|xfin|xwing|xcann)$/","|xfin|xwing|xcann|xtring|xtfin)$/")
R("mas2:{r:1.22,h:1.1,","tsu2:{r:1.1,cd:1,mv:1.08,dr:-.05,hu:.98,bo:.95,st:[4,5,4,4,5,2],g:'体のまわりの剣が、それぞれ休まずに敵をつらぬきつづける。剣を投げて、どこへでも飛べる',b:'剣が帰ってくるまで、自分の一撃は軽め。打たれ弱い',s:['ひとりでに飛ぶ剣','敵が近くにいると、まわりの剣がそれぞれ敵をつらぬいて帰ってくるのを、ずっとくり返す。転職するたびに剣がふえる（2次3本→10次30本）。']},\nmas2:{r:1.22,h:1.1,")
R("/* 魔装士：長い噴射の突進。4次からは翼で飛ぶ */","""/* 飛剣士：剣を投げて、剣の所へ飛ぶ */
{const K='左右・上・下・ななめに投げられる。空中では',E='回まで。敵に当てると回数が戻る。';mvAs('tsu2f','tsubame',{dist:300,ch:4,cd:.42,h:95,tip:'剣を投げて、剣の所へ一瞬で飛ぶ。'+K+'4'+E});mvAs('tsu3g','tsubame',{dist:330,ch:8,cd:.4,r:420,h:260,tg:1,tip:'剣を敵につき立て、そこへ飛ぶ。飛んだあと、少しのあいだ空中にとまる。敵がいなければ、押している方向へ飛ぶ。'+K+'8'+E});mvAs('tsu4d','tsubame',{dist:380,ch:14,cd:.33,h:110,tip:'黄金の剣を遠くまで投げ、星の道のように次々と飛びうつる。'+K+'14'+E});mvAs('tsu5d','tsubame',{dist:410,ch:20,cd:.28,r:560,h:330,tg:1,n:14,tip:'遠くの敵に剣をつき立て、まばたきの間に飛ぶ。すぐまた投げられる。敵がいなければ、押している方向へ飛ぶ。'+K+'20'+E})}
/* 魔装士：長い噴射の突進。4次からは翼で飛ぶ */""")
R("let selSlot=0;","""/* v224 飛剣士：範囲は、前の次より必ず大きく */
{const UR={tsu2a:225,tsu2b:200,tsu3a:260,tsu3b:235,tsu3c:320,tsu4a:310,tsu4b:290,tsu4c:390,tsu5b:380,tsu5c:440,tsu6b:485,tsu7b:530,tsu8b:580,tsu9b:630,tsu10b:690,tsu5a:340,tsu6a:365,tsu7a:390,tsu8a:420,tsu9a:450,tsu10a:490},UH={2:190,3:215,4:245,5:270,6:295,7:320,8:345,9:370,10:400};
 for(const k in UR){const s=SK[k],T=+k.match(/\\d+/)[0];s.r=UR[k];s.h=Math.max(s.h||0,UH[T]);delete s.fz;if(/^tsu([23457]|9)b$/.test(k)&&!/5b/.test(k)){s.t='zone';s.bk=s.r}}}
let selSlot=0;""")
R("if(WIRE8[id])return(s.sct","if(TSW[id])return tsThrow(id,s,lv,a,b,u);if(WIRE8[id])return(s.sct")
R("function mvFx(s,x0,y0,x1,y1,d,rem,i=0){",F('blade224.js')+"function mvFx(s,x0,y0,x1,y1,d,rem,i=0){")
R("if(swTick(dt))return true;","tsWarp(dt);if(swTick(dt))return true;")
R("function updateSums(dt){","function updateSums(dt){tsTick(dt);")
R("P.flyT=0;swStop()}","P.flyT=0;swStop();P.tp=null;P.hang=0;TSB.length=0}")
R("else swDraw(),swTilt(P,1,","else tsDraw(P,1,0),swDraw(),swTilt(P,1,")
R("'ch_'+P.job);wingBar()}));","'ch_'+P.job);wingBar()})),tsDraw(P,1,1);")
R("else swTilt(o,0,()=>draw8(o,()=>{wingDraw(o);drawChibi(o.x,o.y,o.dir,o.pose,o.walkT,lookOf(o.job,o.look,o.ev),1,'ch_'+o.job)}));","else tsDraw(o,0,0),swTilt(o,0,()=>draw8(o,()=>{wingDraw(o);drawChibi(o.x,o.y,o.dir,o.pose,o.walkT,lookOf(o.job,o.look,o.ev),1,'ch_'+o.job)})),tsDraw(o,0,1);")

# 1体をねらう技の絵を、本当に当たる敵の場所に合わせる
R("function skFx(id,x,y,d,sk,rem){","const aimM=C=>{const b=C.bx;if(!b)return null;const m=(C.rem?mobs:tg()).filter(m=>!m.dying&&!m.dead&&m.x+m.d.w/2>b.l&&m.x-m.d.w/2<b.r&&m.y>b.t&&m.y-m.d.h<b.b).sort((p,q)=>Math.abs(p.x-C.x)-Math.abs(q.x-C.x))[0];return m?{x:m.x,y:m.y,h:Math.min(150,m.d.h)}:null};\nfunction skFx(id,x,y,d,sk,rem){")
# v225 まわりの剣が当たった時は、剣が見えるように小さな斬り跡だけ
R("function hitFx(m,cr,sk){","function hitFx(m,cr,sk){if(sk===TSK){const x=m.x+rnd(-.35,.35)*m.d.w,y=m.y-m.d.h*rnd(.25,.8),a=rnd(-.7,.7),c=TSC[2+(Math.random()*(JOBS[P.job].tier-1)|0)]||'#a8d0ff',X=Math.cos(a)*30,Y=Math.sin(a)*30;stage(x,y,1).ln(x-X,y-Y,x+X,y+Y,c,cr?9:6,0,.14).ln(x-X,y-Y,x+X,y+Y,'#ffffff',cr?4:2.5,0,.12);if(Math.random()<.4)lfAdd({k:'gls',c:Math.random()*3|0,x,y,vx:rnd(-190,190),vy:rnd(-220,-40),g:280,vr:6,L:.5,s:1});return}")
# v227 飛剣士：ボス戦の強さを、どの次数でもそろえる
R("case'hei2':if(!p.ground)v*=1.15;break;","case'hei2':if(!p.ground)v*=1.15;break;\n case'tsu2':if(m.d.boss)v*=[1,1,.95,.93,.95,.87,.93,.98,1.02,1.06,1.11][JOBS[p.job].tier];break;")
# v228 怪盗：狩りの強さを、どの次数でもそろえる
R("let selSlot=0;","""/* v228 怪盗：2〜5次は範囲を広く・間かくを短く、6次からの広範囲技は、ほかの職業と同じくらいの間かくに */
{const L=lineage('mugen10').slice(2),Z=(j,t)=>JOBS[j].skills.find(k=>SK[k].t===t&&!SK[k].ult&&!SK[k].bs&&!SK[k].uk);
 const A=[[1.2,.72,4,.0],[1.32,.68,4,1.35],[1.1,.72,3,1.2],[1.06,.74,2,1.2]];L.forEach((j,i)=>{const z=SK[Z(j,'zone')];if(!z)return;if(i<4){const[r,c,n,q]=A[i];z.r=Math.round(z.r*r);z.cd=+(z.cd*c).toFixed(3);z.n+=n;const m=q&&Z(j,'melee')&&SK[Z(j,'melee')];if(m){m.r=Math.round(m.r*q);m.n+=2}}else z.cd=.86;z.bk=[170,195,220,235,240,250,260,270,285][i];z.h=Math.max(z.h||0,[215,235,275,290,305,325,345,372,402][i])})}
let selSlot=0;""")
R("if(LFK[id])lineFx(id,x,y,d,sk,rem)}","if(LFK[id])lineFx(id,x,y,d,sk,rem);else if(LFG[id])rangeFx(id,x,y,d,sk,rem)}")
# v229 怪盗：9〜10次のボス戦を平均くらいに
R("case'hei2':if(!p.ground)v*=1.15;break;","case'hei2':if(!p.ground)v*=1.15;break;\n case'kaitou':if(m.d.boss)v*=[1,1,1,1,1,1,1,1,1,1.16,1.17][JOBS[p.job].tier];break;")
# v229 飛剣士：8〜9次の雑魚への威力を少しおさえる
R("*=[1,1,.95,.93,.95,.87,.93,.98,1.02,1.06,1.11][JOBS[p.job].tier];break;","*=[1,1,.95,.93,.95,.87,.93,.98,1.02,1.06,1.11][JOBS[p.job].tier];else v*=[1,1,1,1,1,1,.95,.95,.9,.8,1][JOBS[p.job].tier];break;")

# ===== v230 巨刃士（戦士の新しい2次職・広い範囲へ、光の大剣の一撃） =====
R("/* ===== v224 飛剣士：体のまわりの剣が1本ずつ飛ぶ ===== */","/* ===== v230 巨刃士：光の大剣を振り下ろす ===== */\nObject.assign(N8,{"+F('kyo230.js').strip()+"});\n/* ===== v224 飛剣士：体のまわりの剣が1本ずつ飛ぶ ===== */")
R("/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */",F('det244.js')+F('dfx245.js')+F('gsw248.js')+F('motif230.js')+"/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */")
R(" saya:{name:'サヤ',"," iwao:{name:'イワオ',role:'巨刃士の師',hair:'#8a5a3a',hs:3,fc:2,col:'#7a4a2a',cape:'#ffb648',wpn:'kyoken',wl:8,hi:'剣が大きすぎる、だと？ 敵のほうが遠すぎるのだ。だから、とどく剣にした。',low:'まだ持ち上がらんだろう。はは、わしも最初は柄だけ持って帰った。',ok:'よし、振ってみろ。……待て、町の中ではだめだ。外で振れ。'},\n saya:{name:'サヤ',")
R("MAPS.warrior_town.npcs.push(['saya',175]);","MAPS.warrior_town.npcs.push(['saya',175]);MAPS.warrior_town.npcs.push(['iwao',800]);")
R("mas2:'kou',tsu2:'ken'}","mas2:'kou',tsu2:'ken',kyo2:'dai'}")
R("mas2:'魔装',tsu2:'飛剣'}","mas2:'魔装',tsu2:'飛剣',kyo2:'巨刃'}")
R("const CPT2={","const CPT2={kyo2:{head:'鉢金',body:'剛衣',bottom:'脚衣',shoes:'踏靴',glove:'剛腕甲',sub:'光柄',cape:'陣羽織',shoulder:'大肩当て',belt:'力帯'},")
R("blade:'硬質剣',doll:'人形',harp:'竪琴',maken:'魔剣',hiken:'飛剣'};","blade:'硬質剣',doll:'人形',harp:'竪琴',maken:'魔剣',hiken:'飛剣',kyoken:'光大剣'};")
R("blade:'硬質剣（両手）',doll:'人形',harp:'竪琴',maken:'魔剣',hiken:'飛剣'};","blade:'硬質剣（両手）',doll:'人形',harp:'竪琴',maken:'魔剣',hiken:'飛剣',kyoken:'光大剣（両手）'};")
R("hiken:[-13,49]}[w]","hiken:[-13,49],kyoken:[-14,62]}[w]")
R("/* 持ち物の絵：同じ絵を切り抜いて正方形に */",F('gear230.js')+"/* 持ち物の絵：同じ絵を切り抜いて正方形に */")
R(" else if(b==='wa'){pleat(-17,-4.500",F('wear230.js').strip('\n')+"\n else if(b==='wa'){pleat(-17,-4.500")
R("ken:['pants','boot2'],","ken:['pants','boot2'],dai:['pants','boot2'],")
R("hatK=c=>/^(nin|nui|uta|mas|tsu)2$/","hatK=c=>/^(nin|nui|uta|mas|tsu|kyo)2$/")
R("'mas2','tsu2'].includes(E.hj)","'mas2','tsu2','kyo2'].includes(E.hj)")
R("hiken(t,n){return W.sword(t,n)},","hiken(t,n){return W.sword(t,n)},kyoken(t,n){return W.sword(t,n)},")
R("mas:'lance',tsu:'lance',","mas:'lance',tsu:'lance',kyo:'slash',")
R("const DOTI=/^(nin|nui|uta|mas|tsu)\\d/","const DOTI=/^(nin|nui|uta|mas|tsu|kyo)\\d/")
R("xtbigd:1,xtfin:1}","xtbigd:1,xtfin:1,xg2:1,xg3:1,xg4:1,xg5:1,xg6:1,xg7:1,xg8:1,xg9:1,xg10:1,xghilt:1,xgshd:1,xgmark:1,xgfly:1,xgfin:1,xga2:1,xgb2:1,xgc2:1,xgd2:1,xge2:1,xgu2:1,xga3:1,xgb3:1,xgc3:1,xgd3:1,xge3:1,xgu3:1,xga4:1,xgb4:1,xgc4:1,xgd4:1,xge4:1,xgu4:1,xga5:1,xgb5:1,xgc5:1,xgd5:1,xge5:1,xgu5:1,xga6:1,xgb6:1,xgc6:1,xgd6:1,xge6:1,xgu6:1,xga7:1,xgb7:1,xgc7:1,xgd7:1,xge7:1,xgu7:1,xga8:1,xgb8:1,xgc8:1,xgd8:1,xge8:1,xgu8:1,xga9:1,xgb9:1,xgc9:1,xgd9:1,xge9:1,xgu9:1,xga10:1,xgb10:1,xgc10:1,xgd10:1,xge10:1,xgu10:1}")
R("tsu2:{r:1.1,cd:1,mv:1.08,","""kyo2:{r:1.3,h:1.3,cd:1.62,mv:.92,dr:.05,hu:.82,bo:.83,st:[5,1,5,3,2,4],g:'光の大剣で、とても広い範囲を一撃で断つ。1回の数字が、どの職業よりも大きい',b:'次のひと振りまでが、いちばん長い',s:['三の太刀','技を3回振るごとに、大剣が金色にかがやき、威力が1.6倍になる。']},
tsu2:{r:1.1,cd:1,mv:1.08,""")
R("case'tsu2':if(m.d.boss)","case'hou2':v*=(m.d.boss?[1,1,.9,.9,.87,1,2.5,2.8,3.4,3.75,4.15]:[1,1,1,1.05,1.1,1.15,1.1,1.05,1,.95,.85])[JOBS[p.job].tier];break;\n case'kyo2':if(sk.k3)v*=1.6;if(!m.d.boss)v*=[1,1,1,1,1,.72,.85,.85,.85,.8,.72][JOBS[p.job].tier];break;\n case'tsu2':if(m.d.boss)")
R("/* 飛剣士：剣を投げて、剣の所へ飛ぶ */","""/* 巨刃士：大剣をかまえて跳び、剣ごと落ちる。4次からは大剣の上に立って飛ぶ */
mvAs('kyo2f','tatetobi',{dist:300,r:150,h:150,cd:.7,hits:1,m:1.1,tip:'大きく跳び、足もとへ向けた大剣ごと落ちて、まわりの敵をたたき割る。左右を押すと、その方向へ跳ぶ。'});mvAs('kyo3g','tatetobi',{dist:345,r:185,h:175,cd:.62,hits:1,m:1.4,tip:'滝をのぼるように高く跳び、水の大剣ごと落ちる。左右を押すと、その方向へ遠く跳ぶ。'});mvAs('kyo4d','flygear',{dur:2.4,cd:1.9,tip:'大剣の上に立って、しばらくの間空をすべる。飛びながら技も使える。'+Z});mvAs('kyo5d','jetwing',{dur:3.2,cd:1.7,tip:'嵐の大剣の上に立って、しばらくの間空を自由にすべる。飛びながら技も使える。'+Z});
/* 飛剣士：剣を投げて、剣の所へ飛ぶ */""")
R("let selSlot=0;","""/* v230 巨刃士：範囲は前の次より必ず大きく。何回も当てるかわりに、1回でぜんぶの威力を出す */
const KYD={};
{const UR={kyo2a:[265],kyo2b:[235,150],kyo3a:[305],kyo3b:[280,180],kyo3c:[390,140],kyo4a:[350],kyo4b:[325,210],kyo4c:[460,170],kyo5b:[420],kyo5c:[530,200],kyo6b:[430,430],kyo7b:[600,340],kyo8b:[510,510],kyo9b:[730,370],kyo10b:[620,620],kyo5a:[350],kyo6a:[380],kyo7a:[410],kyo8a:[440],kyo9a:[475],kyo10a:[515]},UH={2:240,3:270,4:300,5:325,6:350,7:375,8:400,9:425,10:450},TM={ofu:.2,ohan:.2,ojou:.28,owari:.24,oitto:.22};
 for(const j of lineage('kyo10').slice(2))for(const k of JOBS[j].skills){const s=SK[k];if(!s.m||s.uk||s.t==='mv')continue;const T=JOBS[j].tier,u=UR[k],an=SK7[k]?.an;if(u){s.r=u[0];if(u[1]){s.t='zone';s.bk=u[1]}else delete s.bk;s.h=UH[T];delete s.fz}
  const H=(s.hits||1)*(s.mh||1),n=s.u5?10:1;delete s.mh;s.hits=n;s.m=+(s.m*H/n).toFixed(5);KYD[k]=s.u5?0:s.ult?.84:(TM[an]||.2)-(s.t==='zone'?.06:0)}
 for(const j of lineage('kyo10').slice(2)){const b=JOBS[j].basic;if(b&&b.hits>1){b.m=+(b.m*b.hits).toFixed(5);b.hits=1}}}
let kyN=0;
/* 振り下ろした瞬間に当てる：場所は、振った時のまま */
function kyLate(s){const p=P,x=p.x,y=p.y,d=p.dir,mp=mapId;setTimeout(()=>{if(mapId!==mp||P.hp<=0)return;const a=[P.x,P.y,P.dir];P.x=x;P.y=y;P.dir=d;try{s.t==='melee'?doMelee(s):doZone(s)}finally{[P.x,P.y,P.dir]=a}},KYD[s.id]*1000)}
let selSlot=0;""")
R("pushCast(id);act8(p,id);skFx(sk.id,p.x,p.y,p.dir,s,0);","pushCast(id);act8(p,id);if(KYD[sk.id]!==undefined&&!sk.ult){kyN=(kyN+1)%3;s.k3=kyN?0:1}KY3=s.k3||0;skFx(sk.id,p.x,p.y,p.dir,s,0);KY3=0;if(KYD[sk.id]>0){kyLate(s);return}")
R("function mvFx(s,x0,y0,x1,y1,d,rem,i=0){if((rem?OPT.fxOther:1)<=0)return;",F('blade230.js')+"function mvFx(s,x0,y0,x1,y1,d,rem,i=0){if((rem?OPT.fxOther:1)<=0)return;if(KYM[s.id])return kyMv(s,x0,y0,d,rem);")
R("c=s.ic,big=s.r>200;C.b(p.x,p.y-14","c=s.ic,big=!KYM[s.id]&&s.r>200;if(KYM[s.id])kyLand(s);C.b(p.x,p.y-14")
R("else tsDraw(P,1,0),","else kyDraw(P),tsDraw(P,1,0),")
# 専用の粒：断つものの、かけら
R("tsu2:'t',kaitou:'k'}","tsu2:'t',kaitou:'k',kyo2:'g'}")
R("const LFG={};","""Object.assign(PAT,{kg2:{g:420,vr:8,p:[['..xxx..','.xwwxx.','xwwxxxx','xwxxxxx','.xxxxx.','..xx...']],c:['#c89858','#8a5a30','#ffd078']},kg3:{g:380,vr:0,p:[['...x...','..xx...','..xxx..','.xwxxx.','.xwxxx.','..xxx..'],['.xx.','xwxx','xxxx','.xx.']],c:['#58d0f0','#c8f8ff','#3a98e0']},kg4:{g:60,vr:3,sw:40,p:[['....xx.','..xxwx.','.xxwxx.','xxwxxx.','xwxxx..','xxxx...','x......']],c:['#58c860','#b0e868','#e4ffb0']},kg5:{g:0,vr:0,p:[['...xxx.','..xwx..','.xwx...','xwwwxx.','..xwx..','.xwx...','xx.....']],c:['#ffd830','#b890ff','#fffbc8']},kg6:{g:-60,vr:0,sw:24,p:[['...x...','..xxx..','..xxx..','.xwxxx.','xwxxxxx','xwxxxxx','.xxxxx.','..xxx..']],c:['#58a0ff','#b0e0ff','#ffffff']},kg7:{g:40,vr:1,p:[['...x...','...x...','..xwx..','xxwwwxx','..xwx..','...x...','...x...'],['.x.','xwx','.x.']],c:['#a888ff','#fff0a0','#ffffff']},kg8:{g:-20,vr:2,p:[['..xxx..','.xxw...','xxw....','xxw....','xxw....','.xxw...','..xxx..']],c:['#d8e4ff','#fff4c8','#a8b8f0']},kg9:{g:-160,vr:0,p:[['...x...','..xx...','..xxx.x','.xxwx.x','xxwwxxx','xxwwwxx','.xwwwx.','..xxx..']],c:['#ff7a2a','#ffc83a','#ff4a2a']},kg10:{g:30,sw:40,vr:1,p:[['.....xx','...xxwx','..xwwx.','.xwwx..','xwxx...','xx.....'],['...x...','..xwx..','.xwwwx.','..xwx..','...x...']],c:['#ffffff','#8ad0ff','#b8e870','#ffd86a']}});
const LFG={};""")
R("else if(ty==='t'){if(mv||buff)return;","""else if(ty==='g'){if(mv||buff)return;/* 巨刃士：断ったもののかけら。振り下ろした時に、範囲のすみまで飛ぶ */const L='kg'+t,Q=PAT[L],m=Q.p.length*Q.c.length,N=Math.round(Math.max(10,n*.9)),T0=sk.ult?.9:.2;for(let i=0;i<N;i++){const u=(i+.5)/N;lfAdd({k:'pat',c:L,i:(i*5+(Math.random()*3|0))%m,x:l+w*u,y:y-8-(h-16)*((i*.618+.2)%1),vx:rnd(-90,90)+d*30,vy:rnd(-190,-20),g:Q.g,sw:Q.sw||0,vr:rnd(-1,1)*(Q.vr||0),r:Q.vr?rnd(-3,3):0,L:rnd(.55,1),s:rnd(.9,1.35)*(1+t*.03),dl:T0+Math.abs(l+w*u-x)/Math.max(200,w)*.14,o})}}
 else if(ty==='t'){if(mv||buff)return;""")
R("q==='t'?lfAdd({k:'gls',c:0,x,y,","q==='g'?lfAdd({k:'pat',c:'kg'+LFK[sk.id].slice(1),i:Math.random()*3|0,x,y,vx:rnd(-200,200),vy:rnd(-260,-60),g:300,vr:4,L:.6,s:1.2}):q==='t'?lfAdd({k:'gls',c:0,x,y,")

# ===== v231 衛砲士（弓使いの新しい2次職・ロボの体と、ひとりでに撃つ砲台） =====
R("/* ===== v230 巨刃士：光の大剣を振り下ろす ===== */","/* ===== v231 衛砲士：飛ぶ砲台と光線 ===== */\nObject.assign(N8,{"+F('hou231.js').strip()+"});\n/* ===== v230 巨刃士：光の大剣を振り下ろす ===== */")
R("/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */",F('motif231.js')+"/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */")
R(" iwao:{name:'イワオ',"," natsume:{name:'ナツメ',role:'衛砲士の師',hair:'#d86a4a',hs:4,fc:1,col:'#3a4460',cape:'#5ad0ff',wpn:'gatl',wl:6,hi:'あ、うごかないで。いま、この子があなたの背の高さを測ってるところ。……うん、いい機体が組めそう。',low:'まだ機体のほうが重いかな。レベルが上がったら、もう一度測らせて。',ok:'起動、よし！ ほら、砲台たちがもう、あなたのまわりをただよいはじめた。'},\n iwao:{name:'イワオ',")
R("MAPS.warrior_town.npcs.push(['iwao',800]);","MAPS.warrior_town.npcs.push(['iwao',800]);MAPS.archer_town.npcs.push(['natsume',1825]);")
R("tsu2:'ken',kyo2:'dai'}","tsu2:'ken',kyo2:'dai',hou2:'kou'}")
R("tsu2:'飛剣',kyo2:'巨刃'}","tsu2:'飛剣',kyo2:'巨刃',hou2:'衛砲'}")
R("const CPT2={","const CPT2={hou2:{head:'通信ヘルム',body:'機装',bottom:'脚部装甲',shoes:'浮遊靴',glove:'操縦手袋',sub:'操縦盤',cape:'推進翼',shoulder:'砲台肩当て',belt:'弾帯'},")
R("hiken:'飛剣',kyoken:'光大剣'};","hiken:'飛剣',kyoken:'光大剣',gatl:'回転砲'};")
R("hiken:'飛剣',kyoken:'光大剣（両手）'};","hiken:'飛剣',kyoken:'光大剣（両手）',gatl:'回転砲（両手）'};")
R("kyoken:[-14,62]}[w]","kyoken:[-14,62],gatl:[-14,49]}[w]")
R("const thr=/spear|fist|dagger|ninto|doll/","const thr=/spear|fist|dagger|ninto|doll|gatl/")
R("w==='ninto'||w==='doll';","w==='ninto'||w==='doll'||w==='gatl';")
R("/* 持ち物の絵：同じ絵を切り抜いて正方形に */",F('gear231.js')+"/* 持ち物の絵：同じ絵を切り抜いて正方形に */")
R("hatK=c=>/^(nin|nui|uta|mas|tsu|kyo)2$/","hatK=c=>/^(nin|nui|uta|mas|tsu|kyo|hou)2$/")
R("'tsu2','kyo2'].includes(E.hj)","'tsu2','kyo2','hou2'].includes(E.hj)")
R("kyoken(t,n){return W.sword(t,n)},","kyoken(t,n){return W.sword(t,n)},gatl(t,n){return W.sword(t,n)},")
R("tsu:'lance',kyo:'slash',","tsu:'lance',kyo:'slash',hou:'lance',")
R("const DOTI=/^(nin|nui|uta|mas|tsu|kyo)\\d/","const DOTI=/^(nin|nui|uta|mas|tsu|kyo|hou)\\d/")
R("const PXN={","const PXN={xh2:1,xh3:1,xh4:1,xh5:1,xh6:1,xh7:1,xh8:1,xh9:1,xh10:1,xha2:1,xhb2:1,xhc2:1,xhd2:1,xhe2:1,xhn2:1,xhu2:1,xha3:1,xhb3:1,xhc3:1,xhd3:1,xhe3:1,xhn3:1,xhu3:1,xha4:1,xhb4:1,xhc4:1,xhd4:1,xhe4:1,xhn4:1,xhu4:1,xha5:1,xhb5:1,xhc5:1,xhd5:1,xhe5:1,xhn5:1,xhu5:1,xha6:1,xhb6:1,xhc6:1,xhd6:1,xhe6:1,xhn6:1,xhu6:1,xha7:1,xhb7:1,xhc7:1,xhd7:1,xhe7:1,xhn7:1,xhu7:1,xha8:1,xhb8:1,xhc8:1,xhd8:1,xhe8:1,xhn8:1,xhu8:1,xha9:1,xhb9:1,xhc9:1,xhd9:1,xhe9:1,xhn9:1,xhu9:1,xha10:1,xhb10:1,xhc10:1,xhd10:1,xhe10:1,xhn10:1,xhu10:1,xhmis:1,xhgat:1,xheye:1,xhgear:1,xhsig:1,xhjet:1,")
# 機体：いつもロボの姿
R("return{draw,cache,build,icon,wcv,MSF,KN}})();",F('robo231.js')+"return{draw,cache,build,icon,wcv,MSF,KN,RB,olCv}})();")
R("return DOT.KN.draw(x,y,dir,pose,walkT,lk.at,lk.tf-1,","return DOT[lk.tf>10?'RB':'KN'].draw(x,y,dir,pose,walkT,lk.at,lk.tf>10?lk.tf-11:lk.tf-1,")
R("return ev.tf?tfLook(L0,tfForm(job)):L0}","return lineage(job)[2]==='hou2'?hoLook(L0,JOBS[job].tier):ev.tf?tfLook(L0,tfForm(job)):L0}")
R("function tfLook(l,f){","""function hoLook(l,t){const[m,k,g]=DOT.RB.CK[t-2]||DOT.RB.CK[0];return Object.assign(l,{tf:t+9,cs:0,col:m,cape:k,gl:g,ear:0})}
function tfLook(l,f){""")
R("kyo2:{r:1.3,h:1.3,cd:1.62,","""hou2:{h:1.1,cd:1.22,mv:1,dr:-.04,hu:.9,bo:.95,st:[4,4,4,4,4,2],g:'まわりの砲台が敵の所まで飛び、何体もつらぬく光線をひとりでに撃つ。極太レーザーとマルチミサイル',b:'打たれ弱い。ボス用のガトリングをうっている間は動けない',s:['ひとりでに撃つ砲台','敵が近くにいると、砲台が取りかこんで、線の上の敵みんなに当たる光線をうつ。転職するたびに砲台がふえる（2次4機→10次24機）。']},
kyo2:{r:1.3,h:1.3,cd:1.62,""")
R("/* 巨刃士：大剣をかまえて跳び、剣ごと落ちる。4次からは大剣の上に立って飛ぶ */","""/* 衛砲士：反動で飛ぶ。4次からは砲台に乗って飛ぶ */
mvAs('hou2f','tsubame',{dist:290,ch:4,cd:.42,h:95,tip:'砲をうしろへうち、その反動で一瞬で飛ぶ。左右・上・下・ななめに飛べる。空中では4回まで。敵に当てると回数が戻る。'});mvAs('hou4d','flygear',{dur:2.8,cd:1.8,tip:'2機の砲台に乗って、しばらくの間空を飛ぶ。飛びながら技も使える。'+Z});mvAs('hou5d','jetwing',{dur:4,cd:1.6,tip:'推進翼を全開にして、長い間空を自由に飛ぶ。飛びながら技も使える。'+Z});
/* 巨刃士：大剣をかまえて跳び、剣ごと落ちる。4次からは大剣の上に立って飛ぶ */""")
R("let selSlot=0;","""/* v231 衛砲士：範囲は、前の次より必ず大きく。ガトリングは、うっている間は動けない */
const HGT={},HGL=.66;
{const UR={hou2a:[290],hou2b:[215,215],hou3a:[335],hou3b:[390,0,150],hou3c:[370,130],hou4a:[460,0,170],hou4b:[340,270],hou4c:[440,170],hou5b:[550,0,195],hou5c:[500,210],hou6b:[480,390],hou7b:[620,340],hou8b:[540,540],hou9b:[600,600,250],hou10b:[660,640],hou5a:[480],hou6a:[520],hou7a:[560],hou8a:[600],hou9a:[640],hou10a:[690]},UH={2:210,3:235,4:260,5:285,6:305,7:330,8:355,9:380,10:405};
 for(const k in UR){const s=SK[k],T=+k.match(/\\d+/)[0],[r,b,h]=UR[k];if(b){s.t='zone';s.bk=b}else delete s.bk;s.r=r;s.h=h||UH[T];delete s.fz;if(SK7[k].an==='gatl'){HGT[k]=1;s.m=+(s.m*.7/s.cd).toFixed(5);s.cd=.7}}
 for(const[k,c]of[['hou6b',1.12],['hou7b',1.12],['hou8b',1.15],['hou9b',1.2],['hou10b',1.4]])SK[k].cd=+(SK[k].cd*c).toFixed(3);const done=new Set();for(const j of lineage('hou10'))if(JOBS[j].tier>1){const b=JOBS[j].basic;if(done.has(b))continue;done.add(b);b.t='melee';b.r=260;b.h=140;b.n=2;b.hits=(b.hits||1)*(b.mh||1);for(const q of['mh','spd','pierce','wide'])delete b[q];b.id=b.fxid='b_hou'}}
let selSlot=0;""")
R("const p=P,sk=skillDef(id);if(!sk||","const p=P,sk=skillDef(id);if(p.gat>0)return;if(!sk||")
R("p.mp-=mp;p.cd[id]=sk.cd;p.actT=Math.min(.24,sk.cd*.8);","p.mp-=mp;p.cd[id]=sk.cd;p.actT=Math.min(.24,sk.cd*.8);if(HGT[id])p.gat=p.actT=HGL;")
R(" if(mvTick(dt))return;"," if(p.gat>0){p.gat-=dt;p.vx=0;p.knock=0;p.slide=0;pressed.jump=0;if(!p.ground&&!p.rope){p.vy=-GRAV*dt;p.flyT=Math.max(p.flyT||0,0)}p.actT=Math.max(p.actT,.12);if(p.ground||!p.rope){p.pose='attack';if(p.gat>0)return}}\n if(mvTick(dt))return;")
R("function mvFx(s,x0,y0,x1,y1,d,rem,i=0){if((rem?OPT.fxOther:1)<=0)return;if(KYM[s.id])",F('blade231.js')+"function mvFx(s,x0,y0,x1,y1,d,rem,i=0){if((rem?OPT.fxOther:1)<=0)return;if(HOM[s.id])return hoMv(s,x0,y0,x1,y1,d,rem);if(KYM[s.id])")
R("function updateSums(dt){tsTick(dt);","function updateSums(dt){tsTick(dt);hoTick(dt);")
R("else kyDraw(P),tsDraw(P,1,0),","else kyDraw(P),hoDraw(P,1,0),tsDraw(P,1,0),")
R("'ch_'+P.job);wingBar()})),tsDraw(P,1,1);","'ch_'+P.job);wingBar()})),tsDraw(P,1,1),hoDraw(P,1,1);")
R("else tsDraw(o,0,0),","else hoDraw(o,0,0),tsDraw(o,0,0),")
R("'ch_'+o.job)})),tsDraw(o,0,1);","'ch_'+o.job)})),tsDraw(o,0,1),hoDraw(o,0,1);")
R("if(sk===TSK){const x=m.x+rnd(-.35,.35)","if(sk===HOSK&&Math.random()<.6)return;if(sk===TSK||sk===HOSK){const x=m.x+rnd(-.35,.35)")
R("c=TSC[2+(Math.random()*(JOBS[P.job].tier-1)|0)]||'#a8d0ff',X=","c=(sk===HOSK?HC[JOBS[P.job].tier][0]:TSC[2+(Math.random()*(JOBS[P.job].tier-1)|0)])||'#a8d0ff',X=")
# 専用の粒：光の角ばったかけらと、から薬きょう
R("kaitou:'k',kyo2:'g'}","kaitou:'k',kyo2:'g',hou2:'o'}")
R("const LFG={};","for(let t=2;t<11;t++)PAT['kh'+t]={p:[['.xxx.','xwwwx','xwwwx','xwwwx','.xxx.'],['xxxx......','.xwwxxx...','..xwwwwxx.','.xwwxxx...','xxxx......'],['...x...','...x...','.xxwxx.','...x...','...x...']],c:[HC[t][0],HC[t][1],HC[t][2]]};\nconst LFG={};")
R("else if(ty==='g'){if(mv||buff)return;","""else if(ty==='o'){if(mv||buff||sk.n===1)return;/* 衛砲士：光の角ばったかけらが、範囲のすみまで散る */const L='kh'+t,N=Math.round(Math.max(9,n*.8));for(let i=0;i<N;i++){const u=(i+.5)/N;lfAdd({k:'pat',c:L,i:(i*4+(Math.random()*3|0))%9,x:l+w*u,y:y-8-(h-16)*((i*.618+.2)%1),vx:rnd(40,220)*d,vy:rnd(-60,40),g:20,vr:0,r:0,L:rnd(.4,.8),s:rnd(.8,1.15),dl:rnd(.03,.25),o})}}
 else if(ty==='g'){if(mv||buff)return;""")
R("q==='g'?lfAdd({k:'pat',c:'kg'","q==='o'?lfAdd({k:'pat',c:'kh'+LFK[sk.id].slice(1),i:Math.random()*9|0,x,y,vx:rnd(-220,220),vy:rnd(-160,80),g:0,L:.4,s:1}):q==='g'?lfAdd({k:'pat',c:'kg'")
R("function hitFx(m,cr,sk){","function hitFx(m,cr,sk){if(sk&&sk!==HOSK&&(LFK[sk.id]||'')[0]==='o'){const x=m.x+rnd(-.4,.4)*m.d.w,y=m.y-m.d.h*rnd(.2,.85),c=HC[+LFK[sk.id].slice(1)];if(Math.random()<.45)stage(x,y,1).b(x,y,cr?24:16,cr?'#ffffff':c[0],0,6,.14);if(Math.random()<.4)lfAdd({k:'pat',c:'kh'+LFK[sk.id].slice(1),i:Math.random()*9|0,x,y,vx:rnd(-240,240),vy:rnd(-180,60),g:60,L:.4,s:1});return}")
# 砲台は、大きくしても細かいドットで
R("const U=/^[pux]/.test(n)?s>3?5:","const U=/^xh(\\d|m|gat)/.test(n)?s>2?2.4:s>1.2?2:s>.32?1.8:1.1:/^[pux]/.test(n)?s>3?5:")
R("p[i+j]=Math.min(255,Math.round(p[i+j]/36)*36)}if(/^[pux]/.test(n)&&s>1.75)","p[i+j]=/^xh/.test(n)?Math.min(255,Math.round(p[i+j]/18)*18):Math.min(255,Math.round(p[i+j]/36)*36)}if(/^[pux]/.test(n)&&!/^xh/.test(n)&&s>1.75)")
R("*=(m.d.boss?[1,1,.9,.9,.87,1,2.5,2.8,3.4,3.75,4.15]:[1,1,1,1.05,1.1,1.15,1.1,1.05,1,.95,.85])","*=(m.d.boss?[1,1,.9,.9,.87,1,2.5,2.8,3.4,3.75,4.15]:[1,1,.95,1.05,1.1,1,.75,.78,.72,.75,.68])")

# ===== v233 閃駆士（盗賊の新しい2次職・本当に走って切り抜ける） =====
R("/* ===== v231 衛砲士：飛ぶ砲台と光線 ===== */","/* ===== v233 閃駆士：線になって切り抜ける ===== */\nObject.assign(N8,{"+F('sen233.js').strip()+"});\n/* ===== v231 衛砲士：飛ぶ砲台と光線 ===== */")
R("/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */",F('motif233.js')+"/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */")
R(" natsume:{name:'ナツメ',"," hayate:{name:'ソウマ',role:'閃駆士の師',hair:'#3ac8a0',hs:3,fc:2,col:'#1c2438',cape:'#3affb0',wpn:'sento',wl:8,hi:'おっと、ぶつかるところだった。……いや、もうぶつかって、あやまって、帰るところだった。',low:'まだ足より先に、頭が出てる。レベルが上がったら、また来い。すぐ来い。',ok:'よし、走れ！ ……もう走ったのか？ 気に入った。'},\n natsume:{name:'ナツメ',")
R("MAPS.archer_town.npcs.push(['natsume',1825]);","MAPS.archer_town.npcs.push(['natsume',1825]);MAPS.thief_town.npcs.push(['hayate',1350]);")
R("kyo2:'dai',hou2:'kou'}","kyo2:'dai',hou2:'kou',sen2:'hay'}")
R("kyo2:'巨刃',hou2:'衛砲'}","kyo2:'巨刃',hou2:'衛砲',sen2:'閃駆'}")
R("const CPT2={","const CPT2={sen2:{head:'風切り面',body:'疾装',bottom:'脚衣',shoes:'迅靴',glove:'駆け手甲',sub:'加速輪',cape:'長襟巻き',shoulder:'流線肩当て',belt:'鞘帯'},")
R("kyoken:'光大剣',gatl:'回転砲'};","kyoken:'光大剣',gatl:'回転砲',sento:'閃刀'};")
R("kyoken:'光大剣（両手）',gatl:'回転砲（両手）'};","kyoken:'光大剣（両手）',gatl:'回転砲（両手）',sento:'閃刀'};")
R("gatl:[-14,49]}[w]","gatl:[-14,49],sento:[-14,53]}[w]")
R("/* 持ち物の絵：同じ絵を切り抜いて正方形に */",F('gear233.js')+"/* 持ち物の絵：同じ絵を切り抜いて正方形に */")
R(" else if(b==='wa'){pleat(-17,-4.500",F('wear233.js').strip('\n')+"\n else if(b==='wa'){pleat(-17,-4.500")
R("dai:['pants','boot2'],","dai:['pants','boot2'],hay:['tight','boot2'],")
R("function cape(b,lk,sw){const a=lk.cape;","function cape(b,lk,sw){const a=lk.cape;if(b==='hay'){const c=a||'#3affb0',w=sw;S(`M-3 -30Q-14 -27 ${-22-w} ${-21+w}Q${-28-w*1.400} ${-17-w} ${-36-w*1.500} ${-22+w*1.500}L${-33-w} ${-14+w}Q${-22-w} ${-12-w} -3 -24Z`,t3(c,-.25));S(`M-3 -32Q-15 -36 ${-24-w} ${-30-w}Q${-32-w*1.300} ${-26+w} ${-41-w*1.600} ${-33-w*1.500}L${-38-w} ${-24-w}Q${-24-w} ${-19+w} -3 -27Z`,c);L(`M-6 -30Q-17 -32 ${-26-w} ${-27-w*.6}Q${-31-w} ${-24} ${-36-w*1.300} ${-28-w}`,mix(c,'#ffffff',.5),.9);return}")
R("hatK=c=>/^(nin|nui|uta|mas|tsu|kyo|hou)2$/","hatK=c=>/^(nin|nui|uta|mas|tsu|kyo|hou|sen)2$/")
R("'kyo2','hou2'].includes(E.hj)","'kyo2','hou2','sen2'].includes(E.hj)")
R("gatl(t,n){return W.sword(t,n)},","gatl(t,n){return W.sword(t,n)},sento(t,n){return W.sword(t,n)},")
R("kyo:'slash',hou:'lance',","kyo:'slash',hou:'lance',sen:'slash',")
R("const DOTI=/^(nin|nui|uta|mas|tsu|kyo|hou)\\d/","const DOTI=/^(nin|nui|uta|mas|tsu|kyo|hou|sen)\\d/")
R("const PXN={","const PXN={xsa2:1,xsb2:1,xsc2:1,xsd2:1,xse2:1,xsu2:1,xsa3:1,xsb3:1,xsc3:1,xsd3:1,xse3:1,xsu3:1,xsa4:1,xsb4:1,xsc4:1,xsd4:1,xse4:1,xsu4:1,xsa5:1,xsb5:1,xsc5:1,xsd5:1,xse5:1,xsu5:1,xsa6:1,xsb6:1,xsc6:1,xsd6:1,xse6:1,xsu6:1,xsa7:1,xsb7:1,xsc7:1,xsd7:1,xse7:1,xsu7:1,xsa8:1,xsb8:1,xsc8:1,xsd8:1,xse8:1,xsu8:1,xsa9:1,xsb9:1,xsc9:1,xsd9:1,xse9:1,xsu9:1,xsa10:1,xsb10:1,xsc10:1,xsd10:1,xse10:1,xsu10:1,xsfoot:1,xsgrip:1,xseye:1,xsmv:1,")
R("hou2:{h:1.1,cd:1.22,","""sen2:{cd:1,mv:1.22,dr:-.07,hu:1,bo:1,st:[1,5,4,3,5,1],g:'自分が線になって、敵から敵へ次々に切り抜ける。ありえない速さ',b:'当たるのは、走った線の上だけ。とても打たれ弱い',s:['加速','敵を切り抜けるほど速くなり、威力が上がる（20回で最大20%）。2.6秒斬らないと、もとにもどる。']},
hou2:{h:1.1,cd:1.22,""")
R("case'hou2':v*=","case'sen2':v*=(1+krSt()*.01)*(m.d.boss?[1,1,1.24,1.26,1.27,1.27,1.34,1.73,2.05,2.38,2.32]:[1,1,.85,.85,.88,1.05,.85,.8,.8,.8,.85])[JOBS[p.job].tier];break;\n case'hou2':v*=")
R("/* 衛砲士：反動で飛ぶ。4次からは砲台に乗って飛ぶ */","""/* 閃駆士：8方向へ、すぐまた走れる */
{const K='左右・上・下・ななめへ、一瞬で駆けぬける。すぐまた使える。空中では',E='回まで。敵に当てると回数が戻る。';mvAs('sen2f','tsubame',{dist:310,ch:6,cd:.2,h:80,tip:K+'6'+E});mvAs('sen3g','tsubame',{dist:355,ch:10,cd:.17,h:84,tip:'風の上を走る。'+K+'10'+E});mvAs('sen4d','tsubame',{dist:400,ch:16,cd:.14,h:88,tip:'音より先に着く。'+K+'16'+E});mvAs('sen5d','tsubame',{dist:450,ch:30,cd:.11,h:92,tip:'いなずまより速く走る。'+K+'30'+E})}
/* 衛砲士：反動で飛ぶ。4次からは砲台に乗って飛ぶ */""")
R("let selSlot=0;","""/* v233 閃駆士：r＝次の敵をさがす広さ（または走る長さ） h＝上下。当たるのは走った線の上だけ */
{const UR={sen2a:[250,90],sen2b:[250,150],sen3a:[300,94],sen3b:[300,175],sen3c:[340,195],sen4a:[350,98],sen4b:[350,210],sen4c:[385,225],sen5a:[330,230],sen5b:[400,245],sen5c:[430,102],sen6a:[360,250],sen6b:[440,270],sen7a:[390,270],sen7b:[480,295],sen8a:[420,290],sen8b:[525,320],sen9a:[450,310],sen9b:[570,345],sen10a:[485,335],sen10b:[620,375]};
 for(const k in UR){const s=SK[k];s.r=UR[k][0];s.h=UR[k][1];if(s.t==='zone')s.bk=s.r;else delete s.bk;delete s.fz;delete s.shake;if(!s.bs)s.cd=+(s.cd*(/a$/.test(k)?1.2:1.45)).toFixed(3)}
 for(const j of lineage('sen10').slice(2)){const b=JOBS[j].basic;b.id=b.fxid='b_sen'}}
let selSlot=0;""")
R("const p=P,sk=skillDef(id);if(p.gat>0)return;","const p=P,sk=skillDef(id);if(p.gat>0||p.kr)return;")
R("pushCast(id);act8(p,id);if(KYD[sk.id]!==undefined","pushCast(id);act8(p,id);if(krAn(sk.id)){krGo(sk.id,s);return}if(KYD[sk.id]!==undefined")
R("tsWarp(dt);if(swTick(dt))return true;","tsWarp(dt);if(krTick(dt))return true;if(swTick(dt))return true;")
R("if(HOM[s.id])return hoMv(s,x0,y0,x1,y1,d,rem);","if(KRM[s.id]){if(!rem&&s.id)krAdd(0);return krMv(s,x0,y0,x1,y1,d,rem)}if(HOM[s.id])return hoMv(s,x0,y0,x1,y1,d,rem);")
R("/* ===== v231 衛砲士：ひとりでに飛んで撃つ砲台。",F('blade233.js')+"/* ===== v231 衛砲士：ひとりでに飛んで撃つ砲台。")
R("else kyDraw(P),hoDraw(P,1,0),","else krDraw(P),kyDraw(P),hoDraw(P,1,0),")
R("P.walkT,myLook(),blink?.45:1,'ch_'+P.job);wingBar()","P.walkT,myLook(),P.kr?0:blink?.45:1,'ch_'+P.job);wingBar()")
R("kyo2:'g',hou2:'o'}","kyo2:'g',hou2:'o',sen2:'z'}")
R("for(let t=2;t<11;t++)PAT['kh'+t]=","for(let t=2;t<11;t++)PAT['ks'+t]={p:[['xxxxxxxxxx','.wwwwwwww.'],['.......xx.','....xxxwx.','.xxxwwxx..','xxxxx.....'],['...x...','..xwx..','.xwwwx.','..xwx..','...x...']],c:[KC[t][0],KC[t][1],KC[t][2]]};for(let t=2;t<11;t++)PAT['kh'+t]=")
R("else if(ty==='o'){","else if(ty==='z'){/* 閃駆士：走った線の光だけ。ほかの粒は出さない */if(sk.ult)for(let i=0;i<n;i++)lfAdd({k:'pat',c:'ks'+t,i:Math.random()*9|0,x:rnd(l,l+w),y:y-rnd(10,380),vx:rnd(200,600)*(i%2?1:-1),vy:0,g:0,vr:0,r:0,L:.4,s:1.2,dl:rnd(.1,1.6),o})}\n else if(ty==='o'){")
R("if(sk&&sk!==HOSK&&(LFK[sk.id]||'')[0]==='o'){","if(sk&&(LFK[sk.id]||'')[0]==='z'){const t=+LFK[sk.id].slice(1),x=m.x+rnd(-.35,.35)*m.d.w,y=m.y-m.d.h*rnd(.2,.85),a=rnd(-1.2,1.2),L=26+t*2,c=KC[t];if(Math.random()<.5)stage(x,y,1).ln(x-Math.cos(a)*L,y-Math.sin(a)*L,x+Math.cos(a)*L,y+Math.sin(a)*L,c[0],cr?9:6,0,.13).ln(x-Math.cos(a)*L,y-Math.sin(a)*L,x+Math.cos(a)*L,y+Math.sin(a)*L,'#ffffff',cr?4:2.5,0,.11);return}if(sk&&sk!==HOSK&&(LFK[sk.id]||'')[0]==='o'){")
# 走っている間・ガトリング中にたおれたら、そこで止める
R("if(p.hp<=0){p.wfOn=0;p.flyT=0;return}","if(p.hp<=0){p.wfOn=0;p.flyT=0;p.kr=null;p.gat=0;return}")
# 砲台は、小さい大きさのままで描く（ふつうの絵は0.4より小さくならない）
R("q=Math.max(.4,Math.round(s*5)/5),K=n+q","q=/^xh\\d/.test(n)&&s<.5?Math.max(.15,Math.round(s*20)/20):Math.max(.4,Math.round(s*5)/5),K=n+q")

# ===== v235 隕星師（魔法使いの新しい2次職・隕石を落としつづける） =====
R("/* ===== v233 閃駆士：線になって切り抜ける ===== */","/* ===== v235 隕星師：隕石を落とす ===== */\nObject.assign(N8,{"+F('ins235.js').strip()+"});\n/* ===== v233 閃駆士：線になって切り抜ける ===== */")
R("/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */",F('met246.js')+F('motif235.js')+"globalThis.inPut=(t,z,r)=>pxNinPut('xm'+t,0,0,z,r,0,1);\n/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */")
R(" hayate:{name:'ソウマ',"," tsubute:{name:'ツブテ',role:'隕星師の師',hair:'#b8683a',hs:5,fc:3,col:'#3a2a34',cape:'#ff7a2a',wpn:'metst',wl:8,hi:'そこ、立たないほうがいいよ。……うん、もう一歩右。よし、今落ちた。',low:'空はまだ、あなたの声を聞いてないみたい。レベルが上がったら、もう一度よんでみて。',ok:'ほら、手をあげて。……来るよ。首は、すくめてね。'},\n hayate:{name:'ソウマ',")
R("MAPS.thief_town.npcs.push(['hayate',1350]);","MAPS.thief_town.npcs.push(['hayate',1350]);MAPS.mage_town.npcs.push(['tsubute',1585]);")
R("hou2:'kou',sen2:'hay'}","hou2:'kou',sen2:'hay',ins2:'inse'}")
R("hou2:'衛砲',sen2:'閃駆'}","hou2:'衛砲',sen2:'閃駆',ins2:'隕星'}")
R("const CPT2={","const CPT2={ins2:{head:'石冠',body:'岩衣',bottom:'裾ころも',shoes:'岩靴',glove:'熱手甲',sub:'隕鉄盤',cape:'灰まとい',shoulder:'うき岩',belt:'鎖帯'},")
R("gatl:'回転砲',sento:'閃刀'};","gatl:'回転砲',sento:'閃刀',metst:'隕杖'};")
R("gatl:'回転砲（両手）',sento:'閃刀'};","gatl:'回転砲（両手）',sento:'閃刀',metst:'隕杖'};")
R("sento:[-14,53]}[w]","sento:[-14,53],metst:[-25,48]}[w]")
R("lk.wpn==='staff'?-.86:","lk.wpn==='staff'||lk.wpn==='metst'?-.86:")
R("/* 持ち物の絵：同じ絵を切り抜いて正方形に */",F('gear235.js')+"/* 持ち物の絵：同じ絵を切り抜いて正方形に */")
R(" else if(b==='wa'){pleat(-17,-4.500",F('wear235.js').strip('\n')+"\n else if(b==='wa'){pleat(-17,-4.500")
R("hay:['tight','boot2'],","hay:['tight','boot2'],inse:['tight','boot'],")
R("hatK=c=>/^(nin|nui|uta|mas|tsu|kyo|hou|sen)2$/","hatK=c=>/^(nin|nui|uta|mas|tsu|kyo|hou|sen|ins)2$/")
R("'hou2','sen2'].includes(E.hj)","'hou2','sen2','ins2'].includes(E.hj)")
R("sento(t,n){return W.sword(t,n)},","sento(t,n){return W.sword(t,n)},metst(t,n){return W.staff(t,n)},")
R("hou:'lance',sen:'slash',","hou:'lance',sen:'slash',ins:'star',")
R("const DOTI=/^(nin|nui|uta|mas|tsu|kyo|hou|sen)\\d/","const DOTI=/^(nin|nui|uta|mas|tsu|kyo|hou|sen|ins)\\d/")
R("const PXN={","const PXN={xm2:1,xma2:1,xmb2:1,xmc2:1,xmo2:1,xme2:1,xmu2:1,xm3:1,xma3:1,xmb3:1,xmc3:1,xmo3:1,xme3:1,xmu3:1,xm4:1,xma4:1,xmb4:1,xmc4:1,xmo4:1,xme4:1,xmu4:1,xm5:1,xma5:1,xmb5:1,xmc5:1,xmo5:1,xme5:1,xmu5:1,xm6:1,xma6:1,xmb6:1,xmc6:1,xmo6:1,xme6:1,xmu6:1,xm7:1,xma7:1,xmb7:1,xmc7:1,xmo7:1,xme7:1,xmu7:1,xm8:1,xma8:1,xmb8:1,xmc8:1,xmo8:1,xme8:1,xmu8:1,xm9:1,xma9:1,xmb9:1,xmc9:1,xmo9:1,xme9:1,xmu9:1,xm10:1,xma10:1,xmb10:1,xmc10:1,xmo10:1,xme10:1,xmu10:1,xmride:1,xmward:1,xmbook:1,xmsig:1,")
R("const U=/^xh(\\d|m|gat)/.test(n)?","const U=/^xm\\d/.test(n)?s>2?3:s>1?2.4:s>.32?2:1.4:/^xh(\\d|m|gat)/.test(n)?")
R("q=/^xh\\d/.test(n)&&s<.5?","q=/^x[hm]\\d/.test(n)&&s<.5?")
R("p[i+j]=/^xh/.test(n)?","p[i+j]=/^x(h|m\\d)/.test(n)?");R("&&!/^xh/.test(n)&&s>1.75)","&&!/^x(h|m\\d)/.test(n)&&s>1.75)")
R("sen2:{cd:1,mv:1.22,","""ins2:{cd:1.6,mv:.95,dr:0,hu:1,bo:1,st:[5,1,5,3,3,3],g:'とても広い範囲に、大きな隕石を落としつづける。範囲は全職業でいちばん広い',b:'落ちるまでに少し時間がかかる。次の技までも長め',s:['残るくぼ地','隕石が落ちた所に、くぼ地が3.6秒残る。くぼ地には、小さい隕石がひとりでに落ちつづける。くぼ地は2〜3次で1つ、4〜6次で2つ、7次から3つまで。']},
sen2:{cd:1,mv:1.22,""")
R("case'sen2':v*=","case'ins2':v*=(m.d.boss?[1,1,1,.95,.96,1,1,1,1,.98,1.07]:[1,1,.92,.92,.95,.92,.94,.94,.94,.94,.96])[JOBS[p.job].tier];break;\n case'sen2':v*=")
R("/* 閃駆士：8方向へ、すぐまた走れる */","""/* 隕星師：隕石に乗って突っこむ。4次からは隕石に立って飛ぶ */
mvAs('ins2c','beastride',{dist:310,cd:.72,h:90,mag:1,tip:'燃える石に乗って、まっすぐ突っこむ。ぶつかった敵をはね飛ばす。空中でも使える。'});mvAs('ins3d','beastride',{dist:365,cd:.66,h:98,n:12,mag:1,tip:'鉄の星に乗って、もっと遠くまで突っこむ。ぶつかった敵をはね飛ばす。空中でも使える。'});mvAs('ins4d','flygear',{dur:2.8,cd:1.9,mag:1,tip:'氷の星に立って、しばらくの間空を飛ぶ。飛びながら技も使える。'+Z});mvAs('ins5d','jetwing',{dur:3.6,cd:1.7,mag:1,tip:'溶岩の大岩に立って、長い間空を自由に飛ぶ。飛びながら技も使える。'+Z});
/* 閃駆士：8方向へ、すぐまた走れる */""")
R("let selSlot=0;","""/* v235 隕星師：範囲は全職業でいちばん広い。落ちた瞬間に当てる */
{const UR={ins2a:[270,60],ins2b:[330,330],ins3a:[310,70],ins3b:[385,385],ins3c:[440,40],ins4a:[350,80],ins4b:[440,440],ins4c:[500,45],ins5b:[500,500],ins5c:[565,50],ins5a:[420,0],ins6b:[550,550],ins6a:[450,0],ins7b:[600,600],ins7a:[480,0],ins8b:[650,650],ins8a:[510,0],ins9b:[705,705],ins9a:[545,0],ins10b:[760,760],ins10a:[580,0]},UH={2:245,3:275,4:305,5:330,6:355,7:380,8:405,9:430,10:460},TM={okk:.3,oam:.3,ona:.24,odk:.42,ohi:.28};
 for(const k in UR){const s=SK[k],T=+k.match(/\\d+/)[0],an=SK7[k].an;s.r=UR[k][0];s.bk=UR[k][1];s.h=UH[T];s.t='zone';delete s.fz;delete s.shake;delete s.spd;delete s.pierce;if(s.bs){const c=.95;s.m=+(s.m*c/s.cd).toFixed(5);s.cd=c;s.n=1}if(s.mh){s.hits=(s.hits||1)*s.mh;delete s.mh}if(!s.hits||s.hits<5){s.m=+(s.m*(s.hits||1)/5).toFixed(5);s.hits=5}if(an!=='ohi'&&s.n<10)s.n=10;KYD[k]=TM[an]-.06}
 for(const[k,r]of[['ins4e',560],['ins5e',600],['ins6c',620],['ins7c',650],['ins8c',680],['ins9c',720],['ins10c',780]]){const s=SK[k];s.r=r;if(s.bk)s.bk=r;s.h=Math.max(s.h,430)}
 const done=new Set();for(const j of lineage('ins10').slice(2)){const b=JOBS[j].basic;if(done.has(b))continue;done.add(b);b.id=b.fxid='b_ins'}}
let selSlot=0;""")
R("p.x=x;p.y=y;p.dir=d;try{","P.x=x;P.y=y;P.dir=d;try{") if 0 else None
R("function kyLate(s){","function kyLate(s){if(/^ins\\d/.test(s.id))inLate(s);")
R("/* ===== v233 閃駆士：本当に走って、敵を切り抜ける =====",F('blade235.js')+"""/* 当たる場所に、くぼ地を作る */
function inLate(s){const d=P.dir,x=P.x,y=P.y,an=SK7[s.id].an,mp=mapId;let X=x+(an==='odk'||an==='oam'?0:d*(s.r-s.bk)/2),Y=y,w=an==='ohi'?120:an==='odk'||an==='oam'?s.r*.75:(s.r+s.bk)/2;if(an==='ohi'){const t=bsSort(mobsIn(hitBox(s)),s)[0];if(t){X=t.x;Y=t.y}else return}setTimeout(()=>{if(mapId===mp&&P.hp>0)inPit(X,Y,w,s.h)},KYD[s.id]*1000+60)}
/* ===== v233 閃駆士：本当に走って、敵を切り抜ける =====""")
R("if(KRM[s.id]){","if(INM[s.id])return inMv(s,x0,y0,x1,y1,d,rem);if(KRM[s.id]){")
R("function updateSums(dt){tsTick(dt);hoTick(dt);","function updateSums(dt){tsTick(dt);hoTick(dt);inTick(dt);")
R("else krDraw(P),kyDraw(P),","else inDraw(),inRide(P),krDraw(P),kyDraw(P),")
R("hou2:'o',sen2:'z'}","hou2:'o',sen2:'z',ins2:'i'}")
R("else if(ty==='z'){","else if(ty==='i'){/* 隕星師：岩のかけらは技の絵の中で出す */}\n else if(ty==='z'){")
R("if(sk&&(LFK[sk.id]||'')[0]==='z'){","if(sk&&(sk===INSK||(LFK[sk.id]||'')[0]==='i')){const t=JOBS[P.job]?.tier||2,x=m.x+rnd(-.4,.4)*m.d.w,y=m.y-m.d.h*rnd(.15,.85),c=MC[t]||MC[2];if(Math.random()<.45)stage(x,y,1).b(x,y,cr?26:17,cr?'#ffffff':c[0],0,8,.15);if(Math.random()<.3)stage(x,y,1).p({k:'rock',c:[c[0],c[1],c[2]],n:2,x,y,a:[-2.6,-.5],v:[160,420],g:1100,l:.45});return}if(sk&&(LFK[sk.id]||'')[0]==='z'){")

# ===== v236 遠灯師（弓使いの新しい2次職・横にどこまでもとどく光） =====
R("/* ===== v235 隕星師：隕石を落とす ===== */","/* ===== v236 遠灯師：どこまでもとどく光 ===== */\nObject.assign(N8,{"+F('tom236.js').strip()+"});\n/* ===== v235 隕星師：隕石を落とす ===== */")
R("/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */",F('motif236.js')+"/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */")
R(" tsubute:{name:'ツブテ',"," akari:{name:'アカリ',role:'遠灯師の師',hair:'#e8a04a',hs:3,fc:2,col:'#2c4468',cape:'#ffb84a',wpn:'touro',wl:8,hi:'あ、ちょっと待って。今そっちを照らすから。……うん、ちゃんと顔が見えた。いらっしゃい。',low:'この灯はまだ重たいと思う。レベルが上がったら、また照らしに来て。',ok:'じゃあ、火をわけてあげる。遠くのだれかが見つけてくれるように、大きくね。'},\n tsubute:{name:'ツブテ',")
R("MAPS.mage_town.npcs.push(['tsubute',1585]);","MAPS.mage_town.npcs.push(['tsubute',1585]);MAPS.archer_town.npcs.push(['akari',1300]);")
R("ins2:'inse'}","ins2:'inse',tom2:'tobi'}")
R("ins2:'隕星'}","ins2:'隕星',tom2:'遠灯'}")
R("const CPT2={","const CPT2={tom2:{head:'灯台帽',body:'夜海の上着',bottom:'作業ズボン',shoes:'岬靴',glove:'レンズ手袋',sub:'予備の灯',cape:'灯台外套',shoulder:'丸窓肩当て',belt:'灯さげ帯'},")
RA("metst:'隕杖'}","metst:'隕杖',touro:'大灯'}")
R("metst:[-25,48]}[w]","metst:[-25,48],touro:[-15,50]}[w]")
R("const thr=/spear|fist|dagger|ninto|doll|gatl/","const thr=/spear|fist|dagger|ninto|doll|gatl|touro/")
R("w==='doll'||w==='gatl';","w==='doll'||w==='gatl'||w==='touro';")
R("/* 持ち物の絵：同じ絵を切り抜いて正方形に */",F('gear236.js')+"/* 持ち物の絵：同じ絵を切り抜いて正方形に */")
R(" else if(b==='wa'){pleat(-17,-4.500",F('wear236.js').strip('\n')+"\n else if(b==='wa'){pleat(-17,-4.500")
R("inse:['tight','boot'],","inse:['tight','boot'],tobi:['tight','boot2'],")
R("tsu|kyo|hou|sen|ins)2$/","tsu|kyo|hou|sen|ins|tom)2$/")
R("'sen2','ins2'].includes(E.hj)","'sen2','ins2','tom2'].includes(E.hj)")
R("metst(t,n){return W.staff(t,n)},","metst(t,n){return W.staff(t,n)},touro(t,n){return W.sword(t,n)},")
R("sen:'slash',ins:'star',","sen:'slash',ins:'star',tom:'lance',")
R("tsu|kyo|hou|sen|ins)\\d/","tsu|kyo|hou|sen|ins|tom)\\d/")
R("const PXN={","const PXN={xl2:1,xla2:1,xlb2:1,xlt2:1,xln2:1,xle2:1,xlu2:1,xl3:1,xla3:1,xlb3:1,xlt3:1,xln3:1,xle3:1,xlu3:1,xl4:1,xla4:1,xlb4:1,xlt4:1,xln4:1,xle4:1,xlu4:1,xl5:1,xla5:1,xlb5:1,xlt5:1,xln5:1,xle5:1,xlu5:1,xl6:1,xla6:1,xlb6:1,xlt6:1,xln6:1,xle6:1,xlu6:1,xl7:1,xla7:1,xlb7:1,xlt7:1,xln7:1,xle7:1,xlu7:1,xl8:1,xla8:1,xlb8:1,xlt8:1,xln8:1,xle8:1,xlu8:1,xl9:1,xla9:1,xlb9:1,xlt9:1,xln9:1,xle9:1,xlu9:1,xl10:1,xla10:1,xlb10:1,xlt10:1,xln10:1,xle10:1,xlu10:1,xleye:1,xlgear:1,xlsig:1,xlgo:1,")
R("const U=/^xm\\d/.test(n)?","const U=/^x[ml]\\d/.test(n)?")
R("q=/^x[hm]\\d/.test(n)&&s<.5?","q=/^x[hml]\\d/.test(n)&&s<.5?")
R("p[i+j]=/^x(h|m\\d)/.test(n)?","p[i+j]=/^x(h|[ml]\\d)/.test(n)?");R("&&!/^x(h|m\\d)/.test(n)&&s>1.75)","&&!/^x(h|[ml]\\d)/.test(n)&&s>1.75)")
R("ins2:{cd:1.6,mv:.95,","""tom2:{cd:1.2,mv:1,dr:-.03,hu:1,bo:1,st:[5,3,4,3,4,2],g:'横にどこまでもとどく光。遠くはなれた敵にも、うしろの敵にも当たる',b:'遠い敵ほど、光は少し弱くなる。光は横にまっすぐなので、上や下の足場にいる敵には当たりにくい。打たれ弱い',s:['焦点','同じ向きにうちつづけると、焦点が5つまでたまる。1つにつき、光が9%太くなり、威力が5%上がる。ふり向くか、3.5秒うたないと消える。']},
ins2:{cd:1.6,mv:.95,""")
R("case'ins2':v*=","case'tom2':v*=(1+.05*(LTK[sk.id]?ltN():0))*(m.d.boss?[1,1,1,1,.95,.84,.8,.76,.74,.73,.72][JOBS[p.job].tier]:[1,1,.85,.88,.98,1.05,.9,.42,.6,.48,.48][JOBS[p.job].tier]*Math.max(.5,1.1-Math.abs(m.x-p.x)/1600));break;\n case'ins2':v*=")
R("/* 隕星師：隕石に乗って突っこむ。4次からは隕石に立って飛ぶ */","""/* 遠灯師：光になって、押している方向へ。長さは全職業でいちばん */
mvAs('tom2f','leafwarp',{dist:270,cd:.62,tip:'光になって、押している方向へ一瞬で移る。上や下の足場へも行ける。'});mvAs('tom4d','moonroad',{dist:350,r:130,h:140,cd:.55,tip:'鏡から鏡へうつり、もっと遠くへ一瞬で移る。上や下の足場へも行ける。'});mvAs('tom5d','moonwarp',{dist:410,r:140,h:150,cd:.5,tip:'虹をわたって、とても遠くへ一瞬で移る。上や下の足場へも行ける。'});
/* 隕星師：隕石に乗って突っこむ。4次からは隕石に立って飛ぶ */""")
R("let selSlot=0;","""/* v236 遠灯師：横はマップのはしまで。hは光の太さ */
{const UH={2:[92],3:[112,140,200],4:[165,128,235],5:[110,190,265],6:[125,165],7:[135,300],8:[150,195],9:[165,260],10:[180,330]},FAR=8000;
 for(const t in UH)UH[t].forEach((h,i)=>{const k='tom'+t+'abc'[i],s=SK[k],an=SK7[k].an;s.t='zone';s.h=h;s.r=FAR;if(an==='lryo')s.bk=FAR;else delete s.bk;for(const q of['fz','shake','spd','pierce','wide','dist','chain'])delete s[q];if(s.mh){s.hits=(s.hits||1)*s.mh;delete s.mh}if(!s.hits||s.hits<5){s.m=+(s.m*(s.hits||1)/5).toFixed(5);s.hits=5}if(an==='lten'){const c=1.05;s.m=+(s.m*c/s.cd).toFixed(5);s.cd=c;s.n=1}LTK[k]=1});
 for(const[k,n]of Object.entries({tom2a:5,tom2b:5,tom3a:5,tom3b:5,tom3c:6,tom4a:6,tom4b:6,tom4c:6,tom5b:7,tom5c:7,tom6b:7,tom7b:8,tom8b:8,tom9b:8,tom10b:9})){const s=SK[k],T=+k.match(/\\d+/)[0];s.n=n;s.cd=+(s.cd*[0,0,1.5,1.6,1.3,1.3,1.5,1.6,1.8,2,2.2][T]).toFixed(3)}
 {const s=SK.tom2b;s.t='zone';s.h=86;s.r=s.bk=FAR;LTK.tom2b=1;for(const q of['fz','shake','spd','pierce','wide','dist','chain'])delete s[q];if(s.mh){s.hits=(s.hits||1)*s.mh;delete s.mh}if(!s.hits||s.hits<5){s.m=+(s.m*(s.hits||1)/5).toFixed(5);s.hits=5}}
 for(const k of['tom4e','tom5e','tom6c','tom7c','tom8c','tom9c','tom10c']){const s=SK[k];s.r=s.bk=FAR;s.h=Math.max(s.h,430)}
 const done=new Set();for(const j of lineage('tom10').slice(2)){const b=JOBS[j].basic;if(done.has(b))continue;done.add(b);b.t='melee';b.r=300;b.h=110;b.n=2;b.hits=(b.hits||1)*(b.mh||1);for(const q of['mh','spd','pierce','wide'])delete b[q];b.id=b.fxid='b_tom'}}
let selSlot=0;""")
R("t:p.y-sk.h,b:p.y+6+zDn(sk,p.x,p.y)}}","t:p.y-sk.h*ltH(sk),b:p.y+6+zDn(sk,p.x,p.y)}}")
R("if(HGT[id])p.gat=p.actT=HGL;","if(HGT[id])p.gat=p.actT=HGL;ltFocus(id);")
R("/* ===== v235 隕星師：くぼ地に、小さい隕石が落ちつづける ===== */",F('blade236.js')+"/* ===== v235 隕星師：くぼ地に、小さい隕石が落ちつづける ===== */")
R("if(INM[s.id])return inMv(","if(LTV[s.id])return ltMv(s,x0,y0,x1,y1,d,rem);if(INM[s.id])return inMv(")
R("else inDraw(),inRide(P),","else inDraw(),inRide(P),ltDraw(),")
R("sen2:'z',ins2:'i'}","sen2:'z',ins2:'i',tom2:'l'}")
R("else if(ty==='i'){","else if(ty==='l'){/* 遠灯師：光は技の絵の中で出す */}\n else if(ty==='i'){")
R("if(sk&&(sk===INSK||","if(sk&&(LFK[sk.id]||'')[0]==='l'){const t=JOBS[P.job]?.tier||2,x=m.x+rnd(-.4,.4)*m.d.w,y=m.y-m.d.h*rnd(.15,.85),c=LC[t]||LC[2];if(Math.random()<.4)stage(x,y,1).b(x,y,cr?26:16,cr?'#ffffff':c[1],0,8,.15);return}if(sk&&(sk===INSK||")

# ===== v237 影刈士（盗賊の新しい2次職・大鎌で広く刈り、影を食べて回復する） =====
R("/* ===== v236 遠灯師：どこまでもとどく光 ===== */","/* ===== v237 影刈士：大鎌 ===== */\nObject.assign(N8,{"+F('kam237.js').strip()+"});\n/* ===== v236 遠灯師：どこまでもとどく光 ===== */")
R("/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */",F('scy244.js')+F('motif237.js')+"/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */")
R(" akari:{name:'アカリ',"," kurone:{name:'クロネ',role:'影刈士の師',hair:'#8a8098',hs:4,fc:3,col:'#241a30',cape:'#b01a3a',wpn:'ogama',wl:8,hi:'……あんたの影、うまそうだな。いや、食わねえよ。たぶん。',low:'まだ影がうすい。レベルが上がったら、また来な。',ok:'なら、この鎌を持ってみな。重いだろ。それ、今まで食った影の重さだ。'},\n akari:{name:'アカリ',")
R("MAPS.archer_town.npcs.push(['akari',1300]);","MAPS.archer_town.npcs.push(['akari',1300]);MAPS.thief_town.npcs.push(['kurone',910]);")
R("tom2:'tobi'}","tom2:'tobi',kam2:'karu'}")
R("tom2:'遠灯'}","tom2:'遠灯',kam2:'影刈'}")
R("const CPT2={","const CPT2={kam2:{head:'影頭巾',body:'やぶれ長衣',bottom:'裂け袴',shoes:'爪靴',glove:'爪手甲',sub:'影の小びん',cape:'夜裂き布',shoulder:'牙肩当て',belt:'髑髏帯'},")
RA("touro:'大灯'}","touro:'大灯',ogama:'大鎌'}")
R("touro:[-15,50]}[w]","touro:[-15,50],ogama:[-29,58]}[w]")
R("/* 持ち物の絵：同じ絵を切り抜いて正方形に */",F('gear237.js')+"/* 持ち物の絵：同じ絵を切り抜いて正方形に */")
R(" else if(b==='wa'){pleat(-17,-4.500",F('wear237.js').strip('\n')+"\n else if(b==='wa'){pleat(-17,-4.500")
R("tobi:['tight','boot2'],","tobi:['tight','boot2'],karu:['tight','boot2'],")
R("hou|sen|ins|tom)2$/","hou|sen|ins|tom|kam)2$/")
R("'ins2','tom2'].includes(E.hj)","'ins2','tom2','kam2'].includes(E.hj)")
R("touro(t,n){return W.sword(t,n)},","touro(t,n){return W.sword(t,n)},ogama(t,n){return W.spear(t,n)},")
R("ins:'star',tom:'lance',","ins:'star',tom:'lance',kam:'slash',")
R("hou|sen|ins|tom)\\d/","hou|sen|ins|tom|kam)\\d/")
R("const PXN={","const PXN={xj2:1,xja2:1,xjb2:1,xjc2:1,xjd2:1,xje2:1,xju2:1,xj3:1,xja3:1,xjb3:1,xjc3:1,xjd3:1,xje3:1,xju3:1,xj4:1,xja4:1,xjb4:1,xjc4:1,xjd4:1,xje4:1,xju4:1,xj5:1,xja5:1,xjb5:1,xjc5:1,xjd5:1,xje5:1,xju5:1,xj6:1,xja6:1,xjb6:1,xjc6:1,xjd6:1,xje6:1,xju6:1,xj7:1,xja7:1,xjb7:1,xjc7:1,xjd7:1,xje7:1,xju7:1,xj8:1,xja8:1,xjb8:1,xjc8:1,xjd8:1,xje8:1,xju8:1,xj9:1,xja9:1,xjb9:1,xjc9:1,xjd9:1,xje9:1,xju9:1,xj10:1,xja10:1,xjb10:1,xjc10:1,xjd10:1,xje10:1,xju10:1,xjfoot:1,xjwhet:1,xjroar:1,xjmv:1,")
R("const U=/^x[ml]\\d/.test(n)?","const U=/^x[mlj]\\d/.test(n)?")
R("q=/^x[hml]\\d/.test(n)&&s<.5?","q=/^x[hmlj]\\d/.test(n)&&s<.5?")
R("p[i+j]=/^x(h|[ml]\\d)/.test(n)?","p[i+j]=/^x(h|[mlj]\\d)/.test(n)?");R("&&!/^x(h|[ml]\\d)/.test(n)&&s>1.75)","&&!/^x(h|[mlj]\\d)/.test(n)&&s>1.75)")
R("tom2:{cd:1.2,mv:1,","""kam2:{cd:1.3,mv:1.02,dr:.04,hu:1,bo:1,st:[4,2,4,3,3,4],g:'大きな鎌で、前もうしろも広く刈りとる。敵の影を食べてHPが回復する',b:'鎌が重く、次の技までが少し長い。敵に当てないと回復できない',s:['影食い','敵を刈ると影を食べ、HPが回復する。10食べると5秒のあいだ「荒ぶる影」になり、影の大鎌がひとりでにまわりを刈りつづけ、回復も1.5倍になる。']},
tom2:{cd:1.2,mv:1,""")
R("case'tom2':v*=","case'kam2':v*=(m.d.boss?[1,1,1,1,1,.95,1,1,1,1.03,1]:[1,1,1.08,1.12,1.14,1.12,1.12,1.12,1.14,1.16,1.22])[JOBS[p.job].tier];break;\n case'tom2':v*=")
R("/* 遠灯師：光になって、押している方向へ。長さは全職業でいちばん */","""/* 影刈士：影になって跳び、鎌ごと落ちる。3次は鎌を引きずって走る。4次からは鎌の柄に立って飛ぶ */
mvAs('kam2f','tatetobi',{dist:300,r:130,cd:.66,tip:'影になって高く跳び、落ちた場所を大鎌で刈りとる。'});mvAs('kam3g','beastride',{dist:355,cd:.66,h:100,n:12,tip:'鎌を地面に引きずりながら走り、ぶつかった敵を刈りとばす。空中でも使える。'});mvAs('kam4d','flygear',{dur:2.9,cd:1.8,tip:'大鎌の柄に立って、しばらくの間空を飛ぶ。飛びながら技も使える。'+Z});mvAs('kam5d','jetwing',{dur:3.7,cd:1.7,tip:'黒い炎をひく大鎌に立って、長い間空を自由に飛ぶ。飛びながら技も使える。'+Z});
/* 遠灯師：光になって、押している方向へ。長さは全職業でいちばん */""")
R("let selSlot=0;","""/* v237 影刈士：前もうしろも広い */
{const UR={kam2a:[245,85],kam2b:[225,225],kam3a:[285,105],kam3b:[262,262],kam3c:[350,55],kam4a:[330,125],kam4b:[430,130],kam4c:[330,330],kam5a:[340,0],kam5b:[350,350],kam5c:[490,170],kam6a:[370,0],kam6b:[410,410],kam7a:[400,0],kam7b:[455,455],kam8a:[430,0],kam8b:[610,330],kam9a:[465,0],kam9b:[540,540],kam10a:[500,0],kam10b:[600,600]},UH={2:195,3:220,4:248,5:276,6:302,7:328,8:354,9:384,10:420},TM={jnag:.14,jmaw:.16,jsak:.16,jtob:.14,jhik:.12};
 for(const k in UR){const s=SK[k],T=+k.match(/\\d+/)[0],an=SK7[k].an;s.r=UR[k][0];s.bk=UR[k][1];if(!s.bk)delete s.bk;s.h=UH[T];s.t='zone';for(const q of['fz','shake','spd','pierce','wide','dist','chain'])delete s[q];if(s.mh){s.hits=(s.hits||1)*s.mh;delete s.mh}if(!s.hits||s.hits<4){s.m=+(s.m*(s.hits||1)/4).toFixed(5);s.hits=4}if(an==='jhik'){const c=1;s.m=+(s.m*c/s.cd).toFixed(5);s.cd=c;s.n=1}else if(s.n<8)s.n=8;KYD[k]=TM[an]-.06}
 for(const[k,r]of[['kam4e',560],['kam5e',580],['kam6c',600],['kam7c',620],['kam8c',640],['kam9c',660],['kam10c',720]]){const s=SK[k];s.r=r;if(s.bk||s.t==='zone')s.bk=r;s.h=Math.max(s.h,430)}
 const done=new Set();for(const j of lineage('kam10').slice(2)){const b=JOBS[j].basic;if(done.has(b))continue;done.add(b);b.t='melee';b.r=150;b.h=110;b.n=3;b.hits=(b.hits||1)*(b.mh||1);for(const q of['mh','spd','pierce','wide'])delete b[q];b.id=b.fxid='b_kam'}}
let selSlot=0;""")
R("m.mine=1;m.hitT=.18;drain8(m);","m.mine=1;m.hitT=.18;drain8(m);kmEat(m,sk);")
R("/* ===== v236 遠灯師：横はどこまでも。",F('blade237.js')+"/* ===== v236 遠灯師：横はどこまでも。")
R("if(LTV[s.id])return ltMv(","if(KMV[s.id])return kmMv(s,x0,y0,x1,y1,d,rem);if(LTV[s.id])return ltMv(")
R("function updateSums(dt){tsTick(dt);hoTick(dt);inTick(dt);","function updateSums(dt){tsTick(dt);hoTick(dt);inTick(dt);kmTick(dt);")
R("else inDraw(),inRide(P),ltDraw(),","else inDraw(),inRide(P),kmDraw(P),kmRide(P),ltDraw(),")
R("ins2:'i',tom2:'l'}","ins2:'i',tom2:'l',kam2:'j'}")
R("else if(ty==='l'){","else if(ty==='j'){/* 影刈士：刈り跡は技の絵の中で出す */}\n else if(ty==='l'){")
R("if(sk&&(LFK[sk.id]||'')[0]==='l'){","if(sk&&(sk===KMSK||(LFK[sk.id]||'')[0]==='j')){const t=JOBS[P.job]?.tier||2,x=m.x+rnd(-.3,.3)*m.d.w,y=m.y-m.d.h*rnd(.2,.85),a=rnd(-.9,.9),L=30+t*2,c=JC[t]||JC[2];if(Math.random()<.5)stage(x,y,1).ln(x-Math.cos(a)*L,y-Math.sin(a)*L,x+Math.cos(a)*L,y+Math.sin(a)*L,c[1],cr?11:8,0,.15).ln(x-Math.cos(a)*L*.8,y-Math.sin(a)*L*.8,x+Math.cos(a)*L*.8,y+Math.sin(a)*L*.8,cr?'#ffffff':'#140c20',cr?5:4,0,.15);return}if(sk&&(LFK[sk.id]||'')[0]==='l'){")
# 影とびの着地に、大鎌の一刈りを合わせる
R("if(KYM[s.id])kyLand(s);C.b(","if(KYM[s.id])kyLand(s);if(s.id==='kam2f'){kmLand(s,p.x,p.y,p.dir);return}C.b(")

# ===== v238 滑走士（戦士の新しい2次職・地面を滑り、真上へ噴き上げる） =====
R("/* ===== v237 影刈士：大鎌 ===== */","/* ===== v238 滑走士：滑る板 ===== */\nObject.assign(N8,{"+F('sbe238.js').strip()+"});\n/* ===== v237 影刈士：大鎌 ===== */")
R("/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */",F('motif238.js')+"/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */")
R(" kurone:{name:'クロネ',"," nagi:{name:'ナギ',role:'滑走士の師',hair:'#4ab8e8',hs:3,fc:1,col:'#22406a',cape:'#8ae0f8',wpn:'suita',wl:8,hi:'よっ、とと。……ふう、止まるのだけは今でも苦手なんだ。で、すべりに来たの？',low:'今すべったら、町の外まで行っちゃうよ。レベルが上がったら、またおいで。',ok:'はい、板。乗ったら、こわがらないこと。ころぶ前に、もう進んでるからね。'},\n kurone:{name:'クロネ',")
R("MAPS.thief_town.npcs.push(['kurone',910]);","MAPS.thief_town.npcs.push(['kurone',910]);MAPS.warrior_town.npcs.push(['nagi',600]);")
R("kam2:'karu'}","kam2:'karu',sbe2:'suba'}")
R("kam2:'影刈'}","kam2:'影刈',sbe2:'滑走'}")
R("const CPT2={","const CPT2={sbe2:{head:'風切り帽',body:'風よけ着',bottom:'すべり袴',shoes:'刃靴',glove:'つりあい手袋',sub:'速さ計',cape:'風のたすき',shoulder:'流線肩当て',belt:'留め帯'},")
RA("ogama:'大鎌'}","ogama:'大鎌',suita:'滑刃板'}")
R("ogama:[-29,58]}[w]","ogama:[-29,58],suita:[-19,62]}[w]")
R("/* 持ち物の絵：同じ絵を切り抜いて正方形に */",F('gear238.js')+"/* 持ち物の絵：同じ絵を切り抜いて正方形に */")
R(" else if(b==='wa'){pleat(-17,-4.500",F('wear238.js').strip('\n')+"\n else if(b==='wa'){pleat(-17,-4.500")
R("karu:['tight','boot2'],","karu:['tight','boot2'],suba:['tight','boot2'],")
R("sen|ins|tom|kam)2$/","sen|ins|tom|kam|sbe)2$/")
R("'tom2','kam2'].includes(E.hj)","'tom2','kam2','sbe2'].includes(E.hj)")
R("ogama(t,n){return W.spear(t,n)},","ogama(t,n){return W.spear(t,n)},suita(t,n){return W.sword(t,n)},")
R("tom:'lance',kam:'slash',","tom:'lance',kam:'slash',sbe:'slash',")
R("sen|ins|tom|kam)\\d/","sen|ins|tom|kam|sbe)\\d/")
R("const PXN={","const PXN={xz2:1,xza2:1,xzb2:1,xzc2:1,xze2:1,xzu2:1,xz3:1,xza3:1,xzb3:1,xzc3:1,xze3:1,xzu3:1,xz4:1,xza4:1,xzb4:1,xzc4:1,xze4:1,xzu4:1,xz5:1,xza5:1,xzb5:1,xzc5:1,xze5:1,xzu5:1,xz6:1,xza6:1,xzb6:1,xzc6:1,xze6:1,xzu6:1,xz7:1,xza7:1,xzb7:1,xzc7:1,xze7:1,xzu7:1,xz8:1,xza8:1,xzb8:1,xzc8:1,xze8:1,xzu8:1,xz9:1,xza9:1,xzb9:1,xzc9:1,xze9:1,xzu9:1,xz10:1,xza10:1,xzb10:1,xzc10:1,xze10:1,xzu10:1,xzwax:1,xzdod:1,xzwhi:1,xzmv:1,")
R("const U=/^x[mlj]\\d/.test(n)?","const U=/^x[mljz]\\d/.test(n)?")
R("q=/^x[hmlj]\\d/.test(n)&&s<.5?","q=/^x[hmljz]\\d/.test(n)&&s<.5?")
R("p[i+j]=/^x(h|[mlj]\\d)/.test(n)?","p[i+j]=/^x(h|[mljz]\\d)/.test(n)?");R("&&!/^x(h|[mlj]\\d)/.test(n)&&s>1.75)","&&!/^x(h|[mljz]\\d)/.test(n)&&s>1.75)")
R("kam2:{cd:1.3,mv:1.02,","""sbe2:{cd:1.15,mv:1.12,dr:0,hu:1,bo:1,st:[4,5,4,3,5,3],g:'地面を高速で滑り、攻撃しながらでも止まらない。真上の範囲は全職業でいちばん広く、上の足場の敵にもとどく',b:'横の範囲はひかえめ。いきおいがつくと、すぐには止まれない',s:['滑った跡','滑ると勢いがついて、どんどん速くなる。敵の近くを滑ると、通った跡から真上へひとりでに噴き上がって、敵に当たる。速いほど強い。']},
kam2:{cd:1.3,mv:1.02,""")
R("case'kam2':v*=","case'sbe2':v*=(m.d.boss?[1,1,1,1,1,1,1,1,1,1.04,1.04]:[1,1,.9,.74,.86,.8,.88,.92,.96,1,1.08])[JOBS[p.job].tier];break;\n case'kam2':v*=")
R("/* 影刈士：影になって跳び、鎌ごと落ちる。","""/* 滑走士：一気に滑りぬける。4次からは板に乗って空も滑る */
mvAs('sbe2f','beastride',{dist:360,cd:.5,h:120,tip:'板に乗って、一気に滑りぬける。通った跡から噴き上がる。空中でも使える。'});mvAs('sbe3g','beastride',{dist:440,cd:.45,h:140,n:12,tip:'もっと遠くまで、一気に滑りぬける。通った跡から噴き上がる。空中でも使える。'});mvAs('sbe4d','flygear',{dur:3,cd:1.7,tip:'板に乗って、しばらくの間空を滑る。飛びながら技も使える。'+Z});mvAs('sbe5d','jetwing',{dur:3.9,cd:1.6,tip:'風をつかんで、長い間空を自由に滑る。飛びながら技も使える。'+Z});
/* 影刈士：影になって跳び、鎌ごと落ちる。""")
R("let selSlot=0;","""/* v238 滑走士：hがとても高い。横はひかえめ */
{const UR={sbe2a:[230,40],sbe2b:[135,135],sbe3a:[260,45],sbe3b:[155,155],sbe3c:[210,210],sbe4a:[290,50],sbe4b:[175,175],sbe4c:[240,240],sbe5a:[300,0],sbe5b:[325,55],sbe5c:[265,265],sbe6a:[325,0],sbe6b:[215,215],sbe7a:[350,0],sbe7b:[320,320],sbe8a:[375,0],sbe8b:[255,255],sbe9a:[400,0],sbe9b:[370,370],sbe10a:[430,0],sbe10b:[300,300]},UH={2:430,3:475,4:520,5:565,6:610,7:655,8:700,9:750,10:820},TM={zsub:.14,zmaw:.16,zkab:.14,zten:.1};
 for(const k in UR){const s=SK[k],T=+k.match(/\\d+/)[0],an=SK7[k].an;s.r=UR[k][0];s.bk=UR[k][1];if(!s.bk)delete s.bk;s.h=UH[T];s.t='zone';for(const q of['fz','shake','spd','pierce','wide','dist','chain'])delete s[q];if(s.mh){s.hits=(s.hits||1)*s.mh;delete s.mh}if(!s.hits||s.hits<4){s.m=+(s.m*(s.hits||1)/4).toFixed(5);s.hits=4}if(an==='zten'){const c=.95;s.m=+(s.m*c/s.cd).toFixed(5);s.cd=c;s.n=1}else if(s.n<8||!s.n)s.n=8+T;if(T<6&&an!=='zten')s.n=[0,0,4,4,6,6][T];KYD[k]=TM[an]-.06}
 for(const[k,r]of[['sbe4e',560],['sbe5e',580],['sbe6c',600],['sbe7c',620],['sbe8c',640],['sbe9c',660],['sbe10c',720]]){const s=SK[k];s.r=r;if(s.bk||s.t==='zone')s.bk=r;s.h=Math.max(s.h,560)}
 const done=new Set();for(const j of lineage('sbe10').slice(2)){const b=JOBS[j].basic;if(done.has(b))continue;done.add(b);b.t='melee';b.r=140;b.h=190;b.n=3;b.hits=(b.hits||1)*(b.mh||1);for(const q of['mh','spd','pierce','wide'])delete b[q];b.id=b.fxid='b_sbe'}}
let selSlot=0;""")
R("p.vx=((R?1:0)-(L?1:0))*SPD*(isLine('nin2')?1.25:trOf()?.mv||1)*(1+pbv('spd'))*(acting||p.crouch?0:1);","p.vx=sbIs(p)?sbRun(p,dt,L,R,acting):((R?1:0)-(L?1:0))*SPD*(isLine('nin2')?1.25:trOf()?.mv||1)*(1+pbv('spd'))*(acting||p.crouch?0:1);")
R("/* ===== v237 影刈士：影を食べてHPを回復し、",F('blade238.js')+"/* ===== v237 影刈士：影を食べてHPを回復し、")
R("if(KMV[s.id])return kmMv(","if(SBV[s.id])return sbMv(s,x0,y0,x1,y1,d,rem);if(KMV[s.id])return kmMv(")
R("inTick(dt);kmTick(dt);","inTick(dt);kmTick(dt);sbTick(dt);")
R("inRide(P),kmDraw(P),","inRide(P),sbDraw(P),kmDraw(P),")
R("tom2:'l',kam2:'j'}","tom2:'l',kam2:'j',sbe2:'y'}")
R("else if(ty==='j'){","else if(ty==='y'){/* 滑走士：柱は技の絵の中で出す */}\n else if(ty==='j'){")
R("if(sk&&(sk===KMSK||","if(sk&&(sk===SBSK||(LFK[sk.id]||'')[0]==='y')){const t=JOBS[P.job]?.tier||2,x=m.x+rnd(-.3,.3)*m.d.w,y=m.y-m.d.h*rnd(.2,.85),L=26+t*2,c=VC[t]||VC[2];if(Math.random()<.45)stage(x,y,1).ln(x-6,y+L,x+6,y-L*1.3,c[1],cr?11:8,0,.14).ln(x-5,y+L*.8,x+5,y-L*1.1,'#ffffff',cr?5:3,0,.14);return}if(sk&&(sk===KMSK||")

# ===== v239 巨腕士（戦士の新しい2次職・大きな機械の腕で、拳をためてなぐる） =====
R("/* ===== v238 滑走士：滑る板 ===== */","/* ===== v239 巨腕士：大きな腕 ===== */\nObject.assign(N8,{"+F('kob239.js').strip()+"});\n/* ===== v238 滑走士：滑る板 ===== */")
R("/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */",F('arm245.js')+F('motif239.js')+"/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */")
R(" nagi:{name:'ナギ',"," gantetsu:{name:'ガンテツ',role:'巨腕士の師',hair:'#6a4a3a',hs:3,fc:3,col:'#5a3a2c',cape:'#e8824a',wpn:'kyowan',wl:8,hi:'おう、握手……はやめとくか。この腕だと、加減がむずかしくてな。',low:'その体じゃ、腕に持ち上げられちまう。レベルが上がったら、また来い。',ok:'よし、つけてみろ。重い？ 最初はみんなそう言う。そのうち、体のほうが軽く感じるぞ。'},\n nagi:{name:'ナギ',")
R("MAPS.warrior_town.npcs.push(['nagi',600]);","MAPS.warrior_town.npcs.push(['nagi',600]);MAPS.warrior_town.npcs.push(['gantetsu',415]);")
R("sbe2:'suba'}","sbe2:'suba',kob2:'kowa'}")
R("sbe2:'滑走'}","sbe2:'滑走',kob2:'巨腕'}")
R("const CPT2={","const CPT2={kob2:{head:'鉄かぶと',body:'作業装甲',bottom:'すね当て袴',shoes:'鉄底靴',glove:'鉄手袋',sub:'予備の芯',cape:'背負い炉',shoulder:'鉄肩',belt:'留め金帯'},")
RA("suita:'滑刃板'}","suita:'滑刃板',kyowan:'巨腕'}")
R("suita:[-19,62]}[w]","suita:[-19,62],kyowan:[-25,48]}[w]")
R("gatl|touro/","gatl|touro|kyowan/")
R("w==='gatl'||w==='touro';","w==='gatl'||w==='touro'||w==='kyowan';")
R("/* 持ち物の絵：同じ絵を切り抜いて正方形に */",F('gear239.js')+"/* 持ち物の絵：同じ絵を切り抜いて正方形に */")
R(" else if(b==='wa'){pleat(-17,-4.500",F('wear239.js').strip('\n')+"\n else if(b==='wa'){pleat(-17,-4.500")
R("suba:['tight','boot2'],","suba:['tight','boot2'],kowa:['pants','boot2'],")
R("ins|tom|kam|sbe)2$/","ins|tom|kam|sbe|kob)2$/")
R("'kam2','sbe2'].includes(E.hj)","'kam2','sbe2','kob2'].includes(E.hj)")
R("suita(t,n){return W.sword(t,n)},","suita(t,n){return W.sword(t,n)},kyowan(t,n){return W.fist(t,n)},")
R("kam:'slash',sbe:'slash',","kam:'slash',sbe:'slash',kob:'slash',")
R("ins|tom|kam|sbe)\\d/","ins|tom|kam|sbe|kob)\\d/")
R("const PXN={","const PXN={xv2:1,xva2:1,xvb2:1,xvc2:1,xvd2:1,xve2:1,xvu2:1,xv3:1,xva3:1,xvb3:1,xvc3:1,xvd3:1,xve3:1,xvu3:1,xv4:1,xva4:1,xvb4:1,xvc4:1,xvd4:1,xve4:1,xvu4:1,xv5:1,xva5:1,xvb5:1,xvc5:1,xvd5:1,xve5:1,xvu5:1,xv6:1,xva6:1,xvb6:1,xvc6:1,xvd6:1,xve6:1,xvu6:1,xv7:1,xva7:1,xvb7:1,xvc7:1,xvd7:1,xve7:1,xvu7:1,xv8:1,xva8:1,xvb8:1,xvc8:1,xvd8:1,xve8:1,xvu8:1,xv9:1,xva9:1,xvb9:1,xvc9:1,xvd9:1,xve9:1,xvu9:1,xv10:1,xva10:1,xvb10:1,xvc10:1,xvd10:1,xve10:1,xvu10:1,xv6b:1,xvpalm:1,xvbolt:1,xvgrd:1,xvkia:1,xvmv:1,")
R("const U=/^x[mljz]\\d/.test(n)?","const U=/^x[mljzv](\\d|palm)/.test(n)?")
R("q=/^x[hmljz]\\d/.test(n)&&s<.5?","q=/^x[hmljzv]\\d/.test(n)&&s<.5?")
R("p[i+j]=/^x(h|[mljz]\\d)/.test(n)?","p[i+j]=/^x(h|[mljzv]\\d|vpalm)/.test(n)?");R("&&!/^x(h|[mljz]\\d)/.test(n)&&s>1.75)","&&!/^x(h|[mljzv]\\d|vpalm)/.test(n)&&s>1.75)")
R("sbe2:{cd:1.15,mv:1.12,","""kob2:{cd:1.4,mv:.94,dr:.08,hu:1,bo:1,st:[4,1,4,4,3,5],g:'大きな腕の重い一撃。技のキーを押しつづけると拳をためて、はなした時に強く大きくなぐる。打たれ強い',b:'ためている間は足がおそい。次の技までが長め',s:['ためる拳','技のキーを押しつづけると、3回までたまる（約1秒）。威力は1.4倍、1.85倍、2.5倍になり、範囲も広がる。ためずに8回なぐると、次の1発は最初から最大までたまる。']},
sbe2:{cd:1.15,mv:1.12,""")
R("case'sbe2':v*=","case'kob2':v*=(m.d.boss?[1,1,.9,.87,.87,.84,.88,.9,.93,.92,.89]:[1,1,1.12,1.18,1.18,1.08,1.14,1.18,1.22,1.27,1.35])[JOBS[p.job].tier];break;\n case'sbe2':v*=")
R("/* 滑走士：一気に滑りぬける。4次からは板に乗って空も滑る */","""/* 巨腕士：打ち出した拳にひっぱられて飛ぶ。4次からは腕の火で空を飛ぶ */
mvAs('kob2f','beastride',{dist:320,cd:.68,h:110,tip:'打ち出した大きな拳にひっぱられて、まっすぐ飛ぶ。ぶつかった敵をはね飛ばす。空中でも使える。'});mvAs('kob3g','beastride',{dist:375,cd:.62,h:120,n:12,tip:'もっと大きな拳にひっぱられて、遠くまで飛ぶ。ぶつかった敵をはね飛ばす。空中でも使える。'});mvAs('kob4d','flygear',{dur:2.8,cd:1.9,tip:'両腕から蒸気をふき出して、しばらくの間空を飛ぶ。飛びながら技も使える。'+Z});mvAs('kob5d','jetwing',{dur:3.6,cd:1.7,tip:'両腕の炉を全開にして、長い間空を自由に飛ぶ。飛びながら技も使える。'+Z});
/* 滑走士：一気に滑りぬける。4次からは板に乗って空も滑る */""")
R("let selSlot=0;","""/* v239 巨腕士：1発が大きい。KBC＝ためられる技 */
{const UR={kob2a:[270,40],kob2b:[215,215],kob3a:[305,45],kob3b:[250,250],kob3c:[330,40],kob4a:[345,50],kob4b:[285,285],kob4c:[375,45],kob5a:[330,0],kob5b:[390,55],kob5c:[330,330],kob6a:[360,0],kob6b:[380,380],kob7a:[390,0],kob7b:[430,430],kob8a:[420,0],kob8b:[640,60],kob9a:[450,0],kob9b:[520,520],kob10a:[485,0],kob10b:[590,590]},UH={2:180,3:205,4:232,5:258,6:285,7:312,8:340,9:370,10:405},TM={gseg:.14,gkud:.18,gren:.1,gfur:.13,gten:.09};
 for(const k in UR){const s=SK[k],T=+k.match(/\\d+/)[0],an=SK7[k].an;s.r=UR[k][0];s.bk=UR[k][1];if(!s.bk)delete s.bk;s.h=UH[T];s.t='zone';for(const q of['fz','shake','spd','pierce','wide','dist','chain'])delete s[q];if(s.mh){s.hits=(s.hits||1)*s.mh;delete s.mh}if(!s.hits||s.hits<4){s.m=+(s.m*(s.hits||1)/4).toFixed(5);s.hits=4}if(an==='gten'){const c=1.05;s.m=+(s.m*c/s.cd).toFixed(5);s.cd=c;s.n=1}else if(s.n<8||!s.n)s.n=8+T;KYD[k]=TM[an]-.06;KBC[k]=1}
 for(const[k,r]of[['kob4e',560],['kob5e',580],['kob6c',600],['kob7c',620],['kob8c',640],['kob9c',660],['kob10c',720]]){const s=SK[k];s.r=r;if(s.bk||s.t==='zone')s.bk=r;s.h=Math.max(s.h,440)}
 const done=new Set();for(const j of lineage('kob10').slice(2)){const b=JOBS[j].basic;if(done.has(b))continue;done.add(b);b.t='melee';b.r=170;b.h=110;b.n=3;b.hits=(b.hits||1)*(b.mh||1);for(const q of['mh','spd','pierce','wide'])delete b[q];b.id=b.fxid='b_kob'}}
let selSlot=0;""")
R("const p=P,sk=skillDef(id);if(p.gat>0||p.kr)return;","const p=P,sk=skillDef(id);if(p.gat>0||p.kr||p.az)return;")
R("p.mp-=mp;p.cd[id]=sk.cd;p.actT=Math.min(.24,sk.cd*.8);if(HGT[id])","if(kbHold(id))return;p.mp-=mp;p.cd[id]=sk.cd;p.actT=Math.min(.24,sk.cd*.8);if(HGT[id])")
R("dur:(sk.dur||0)*(1+.05*(lv-1))};\n if(sk.name&&sk.t!=='mv')","dur:(sk.dur||0)*(1+.05*(lv-1))};kbSet(id,s);\n if(sk.name&&sk.t!=='mv')")
R("/* ===== v238 滑走士：地面を滑る。",F('blade239.js')+"/* ===== v238 滑走士：地面を滑る。")
R("if(SBV[s.id])return sbMv(","if(KBV[s.id])return kbMv(s,x0,y0,x1,y1,d,rem);if(SBV[s.id])return sbMv(")
R("kmTick(dt);sbTick(dt);","kmTick(dt);sbTick(dt);kbTick(dt);")
R("(acting||p.crouch?0:1);","(p.az&&!p.crouch?.45:acting||p.crouch?0:1);")
R("else inDraw(),inRide(P),","else kbDraw(P,0),inDraw(),inRide(P),")
R("tsDraw(P,1,1),hoDraw(P,1,1);","tsDraw(P,1,1),hoDraw(P,1,1),kbDraw(P,1);")
R("else hoDraw(o,0,0),tsDraw(o,0,0),","else kbDraw(o,0),sbDraw(o),hoDraw(o,0,0),tsDraw(o,0,0),")
R("tsDraw(o,0,1),hoDraw(o,0,1);","tsDraw(o,0,1),hoDraw(o,0,1),kbDraw(o,1);")
R("kam2:'j',sbe2:'y'}","kam2:'j',sbe2:'y',kob2:'w'}")
R("else if(ty==='y'){","else if(ty==='w'){/* 巨腕士：かけらは技の絵の中で出す */}\n else if(ty==='y'){")
R("if(sk&&(sk===SBSK||","if(sk&&(LFK[sk.id]||'')[0]==='w'){const t=JOBS[P.job]?.tier||2,x=m.x+rnd(-.3,.3)*m.d.w,y=m.y-m.d.h*rnd(.2,.85),c=BCL[t]||BCL[2];if(Math.random()<.45)stage(x,y,1).b(x,y,cr?30:20,cr?'#ffffff':c.g[1],0,7,.16);return}if(sk&&(sk===SBSK||")

# ===== v240 操機士（魔法使いの新しい2次職・大きな人型ロボに乗る） =====
R("/* ===== v239 巨腕士：大きな腕 ===== */","/* ===== v240 操機士：大きなロボ ===== */\nObject.assign(N8,{"+F('mec240.js').strip()+"});\n/* ===== v239 巨腕士：大きな腕 ===== */")
R("/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */",F('mech240.js')+F('robo247.js')+F('motif240.js')+"/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */")
R(" gantetsu:{name:'ガンテツ',"," donna:{name:'ドンナ',role:'操機士の師',hair:'#c86a3a',hs:4,fc:2,col:'#3a5a7a',cape:'#8ab868',wpn:'soujuu',wl:8,hi:'しーっ。今、この子がやっと寝たとこなの。……機体の話よ？',low:'操縦席の椅子、まだ足がとどかないみたい。レベルが上がったら、もう一度すわってみて。',ok:'はい、これがかぎ。乗ったら、まず「よろしく」って言うこと。いい子だから、ちゃんと聞いてるの。'},\n gantetsu:{name:'ガンテツ',")
R("MAPS.warrior_town.npcs.push(['gantetsu',415]);","MAPS.warrior_town.npcs.push(['gantetsu',415]);MAPS.mage_town.npcs.push(['donna',895]);")
R("kob2:'kowa'}","kob2:'kowa',mec2:'sosu'}")
R("kob2:'巨腕'}","kob2:'巨腕',mec2:'操機'}")
R("const CPT2={","const CPT2={mec2:{head:'操縦帽',body:'操縦服',bottom:'操縦ズボン',shoes:'操縦靴',glove:'計器手袋',sub:'動力コア',cape:'落下傘袋',shoulder:'操縦肩当て',belt:'計器帯'},")
RA("kyowan:'巨腕'}","kyowan:'巨腕',soujuu:'ビームソード'}")
R("kyowan:[-25,48]}[w]","kyowan:[-25,48],soujuu:[-24,46]}[w]")
R("gatl|touro|kyowan/","gatl|touro|kyowan|soujuu/")
R("w==='touro'||w==='kyowan';","w==='touro'||w==='kyowan'||w==='soujuu';")
R("/* 持ち物の絵：同じ絵を切り抜いて正方形に */",F('gear240.js')+"/* 持ち物の絵：同じ絵を切り抜いて正方形に */")
R(" else if(b==='wa'){pleat(-17,-4.500",F('wear240.js').strip('\n')+"\n else if(b==='wa'){pleat(-17,-4.500")
R("kowa:['pants','boot2'],","kowa:['pants','boot2'],sosu:['pants','boot2'],")
R("tom|kam|sbe|kob)2$/","tom|kam|sbe|kob|mec)2$/")
R("'sbe2','kob2'].includes(E.hj)","'sbe2','kob2','mec2'].includes(E.hj)")
R("kyowan(t,n){return W.fist(t,n)},","kyowan(t,n){return W.fist(t,n)},soujuu(t,n){return W.staff(t,n)},")
R("sbe:'slash',kob:'slash',","sbe:'slash',kob:'slash',mec:'star',")
R("tom|kam|sbe|kob)\\d/","tom|kam|sbe|kob|mec)\\d/")
R("const PXN={","const PXN={xru2:1,xrf2:1,xrt2:1,xrs2:1,xrb2:1,xrq2:1,xrz2:1,xrh2:1,xrd2:1,xrp2:1,xrw2:1,xru3:1,xrf3:1,xrt3:1,xrs3:1,xrb3:1,xrq3:1,xrz3:1,xrh3:1,xrd3:1,xrp3:1,xrw3:1,xru4:1,xrf4:1,xrt4:1,xrs4:1,xrb4:1,xrq4:1,xrz4:1,xrh4:1,xrd4:1,xrp4:1,xrw4:1,xru5:1,xrf5:1,xrt5:1,xrs5:1,xrb5:1,xrq5:1,xrz5:1,xrh5:1,xrd5:1,xrp5:1,xrw5:1,xru6:1,xrf6:1,xrt6:1,xrs6:1,xrb6:1,xrq6:1,xrz6:1,xrh6:1,xrd6:1,xrp6:1,xrw6:1,xru7:1,xrf7:1,xrt7:1,xrs7:1,xrb7:1,xrq7:1,xrz7:1,xrh7:1,xrd7:1,xrp7:1,xrw7:1,xru8:1,xrf8:1,xrt8:1,xrs8:1,xrb8:1,xrq8:1,xrz8:1,xrh8:1,xrd8:1,xrp8:1,xrw8:1,xru9:1,xrf9:1,xrt9:1,xrs9:1,xrb9:1,xrq9:1,xrz9:1,xrh9:1,xrd9:1,xrp9:1,xrw9:1,xru10:1,xrf10:1,xrt10:1,xrs10:1,xrb10:1,xrq10:1,xrz10:1,xrh10:1,xrd10:1,xrp10:1,xrw10:1,xrka2:1,xrkb2:1,xrkc2:1,xrkd2:1,xrke2:1,xrku2:1,xrka3:1,xrkb3:1,xrkc3:1,xrkd3:1,xrke3:1,xrku3:1,xrka4:1,xrkb4:1,xrkc4:1,xrkd4:1,xrke4:1,xrku4:1,xrka5:1,xrkb5:1,xrkc5:1,xrkd5:1,xrke5:1,xrku5:1,xrka6:1,xrkb6:1,xrkc6:1,xrkd6:1,xrke6:1,xrku6:1,xrka7:1,xrkb7:1,xrkc7:1,xrkd7:1,xrke7:1,xrku7:1,xrka8:1,xrkb8:1,xrkc8:1,xrkd8:1,xrke8:1,xrku8:1,xrka9:1,xrkb9:1,xrkc9:1,xrkd9:1,xrke9:1,xrku9:1,xrka10:1,xrkb10:1,xrkc10:1,xrkd10:1,xrke10:1,xrku10:1,xrkmv:1,xrkgrd:1,xrkbook:1,xrksig:1,")
R("const U=/^x[mljzv](\\d|palm)/.test(n)?","const U=/^x([mljzv]|r[a-z])(\\d|palm)/.test(n)?")
R("q=/^x[hmljzv]\\d/.test(n)&&s<.5?","q=/^x([hmljzv]|r[a-z])\\d/.test(n)&&s<.5?")
R("p[i+j]=/^x(h|[mljzv]\\d|vpalm)/.test(n)?","p[i+j]=/^x(h|([mljzv]|r[a-z])\\d|vpalm)/.test(n)?");R("&&!/^x(h|[mljzv]\\d|vpalm)/.test(n)&&s>1.75)","&&!/^x(h|([mljzv]|r[a-z])\\d|vpalm)/.test(n)&&s>1.75)")
R("kob2:{cd:1.4,mv:.94,","""mec2:{cd:1.35,mv:.98,dr:.16,hu:1,bo:1,st:[5,2,5,3,5,3],g:'大きな人型ロボに乗って戦う。前もうしろも上も、とても広い範囲を攻撃する。装甲がかたい。転職するほど速く長く飛べて、10次ではずっと飛んでいられる',b:'体が大きいので、はなれていても敵の攻撃をもらいやすい',s:['大きな機体','背の高さは、人の3倍くらい。敵に当たる大きさも、機体に合わせて大きくなる。受けるダメージは16%へる。町の中と、ロープを登る時は、機体からおりる。']},
kob2:{cd:1.4,mv:.94,""")
R("case'kob2':v*=","case'mec2':v*=(m.d.boss?[1,1,.97,.97,1,1.05,1,1,1,1.03,1.08]:[1,1,.88,.96,.84,.88,.9,.94,1,1.05,1.12])[JOBS[p.job].tier];break;\n case'kob2':v*=")
R("/* 巨腕士：打ち出した拳にひっぱられて飛ぶ。4次からは腕の火で空を飛ぶ */","""/* 操機士：機体で跳ぶ・突っこむ。4次からは推進器で空を飛ぶ */
mvAs('mec2c','tatetobi',{dist:310,r:150,h:120,cd:.76,mag:1,tip:'機体で高く跳び、落ちた場所をふみつぶす。'});mvAs('mec3d','beastride',{dist:370,cd:.68,h:190,n:12,mag:1,tip:'背中の推進器をふかして、まっすぐ突っこむ。ぶつかった敵をはね飛ばす。空中でも使える。'});mvAs('mec4d','flygear',{dur:2.9,cd:1.9,mag:1,tip:'背中の翼をひらいて、しばらくの間空を飛ぶ。飛びながら技も使える。'+Z});mvAs('mec5d','jetwing',{dur:3.8,cd:1.7,mag:1,tip:'翼を全部ひらいて、空を自由に飛ぶ。転職するほど、速く長く飛べる。10次では、ずっと高速で飛んでいられる。ジャンプか、もう一度使うとおりる。飛びながら技も使える。'+Z});
/* 巨腕士：打ち出した拳にひっぱられて飛ぶ。4次からは腕の火で空を飛ぶ */""")
R("let selSlot=0;","""/* v240 操機士：前もうしろも上も広い */
{const UR={mec2a:[262,95],mec2b:[262,262],mec3a:[302,115],mec3b:[302,302],mec3c:[370,20],mec4a:[345,135],mec4b:[345,345],mec4c:[425,20],mec5a:[360,0],mec5b:[392,392],mec5c:[392,160],mec6a:[390,0],mec6b:[440,440],mec7a:[420,0],mec7b:[495,495],mec8a:[450,0],mec8b:[620,400],mec9a:[485,0],mec9b:[600,600],mec10a:[520,0],mec10b:[670,670]},UH={2:262,3:290,4:318,5:345,6:370,7:395,8:420,9:448,10:480},TM={mnag:.15,mmaw:.14,mfum:.18,mhou:.14,mten:.1};
 for(const k in UR){const s=SK[k],T=+k.match(/\\d+/)[0],an=SK7[k].an;s.r=UR[k][0];s.bk=UR[k][1];if(!s.bk)delete s.bk;s.h=UH[T];s.t='zone';for(const q of['fz','shake','spd','pierce','wide','dist','chain'])delete s[q];if(s.mh){s.hits=(s.hits||1)*s.mh;delete s.mh}if(!s.hits||s.hits<4){s.m=+(s.m*(s.hits||1)/4).toFixed(5);s.hits=4}if(an==='mten'){const c=1.02;s.m=+(s.m*c/s.cd).toFixed(5);s.cd=c;s.n=1}else if(s.n<8||!s.n)s.n=8+T;KYD[k]=TM[an]-.06}
 for(const[k,r]of[['mec4e',570],['mec5e',590],['mec6c',610],['mec7c',630],['mec8c',650],['mec9c',680],['mec10c',740]]){const s=SK[k];s.r=r;if(s.bk||s.t==='zone')s.bk=r;s.h=Math.max(s.h,460)}
 const done=new Set();for(const j of lineage('mec10').slice(2)){const b=JOBS[j].basic;if(done.has(b))continue;done.add(b);b.t='melee';b.r=200;b.h=170;b.n=3;b.hits=(b.hits||1)*(b.mh||1);for(const q of['mh','spd','pierce','wide'])delete b[q];b.id=b.fxid='b_mec'}}
let selSlot=0;""")
R("kbSet(id,s);\n","kbSet(id,s);mcAct(id);\n")
R("/* ===== v239 巨腕士：押しつづけると",F('blade240.js')+"/* ===== v239 巨腕士：押しつづけると")
R("if(KBV[s.id])return kbMv(","if(MCV[s.id])return mcMv(s,x0,y0,x1,y1,d,rem);if(KBV[s.id])return kbMv(")
R("sbTick(dt);kbTick(dt);","sbTick(dt);kbTick(dt);mcTick(dt);")
R("if(s.id==='kam2f'){kmLand(s,p.x,p.y,p.dir);return}","if(s.id==='kam2f'){kmLand(s,p.x,p.y,p.dir);return}if(s.id==='mec2c'){mcLand(s,p.x,p.y,p.dir);return}")
R("swTilt(P,1,()=>draw8(P,()=>{wingDraw(P,1);drawChibi(","mcDraw(P),mcSv||swTilt(P,1,()=>draw8(P,()=>{wingDraw(P,1);drawChibi(")
R("swTilt(o,0,()=>draw8(o,()=>{wingDraw(o);drawChibi(","mcDraw(o),mcSv||swTilt(o,0,()=>draw8(o,()=>{wingDraw(o);drawChibi(")
R("sbe2:'y',kob2:'w'}","sbe2:'y',kob2:'w',mec2:'q'}")
R("else if(ty==='w'){","else if(ty==='q'){/* 操機士：かけらは技の絵の中で出す */}\n else if(ty==='w'){")
R("if(sk&&(LFK[sk.id]||'')[0]==='w'){","if(sk&&(LFK[sk.id]||'')[0]==='q'){const t=JOBS[P.job]?.tier||2,x=m.x+rnd(-.3,.3)*m.d.w,y=m.y-m.d.h*rnd(.2,.85),g=(MKC[t]||MKC[2]).g,a=rnd(-.8,.8),L=28+t*2;if(Math.random()<.45)stage(x,y,1).ln(x-Math.cos(a)*L,y-Math.sin(a)*L,x+Math.cos(a)*L,y+Math.sin(a)*L,g[1],cr?11:7,0,.14).ln(x-Math.cos(a)*L*.7,y-Math.sin(a)*L*.7,x+Math.cos(a)*L*.7,y+Math.sin(a)*L*.7,'#ffffff',cr?5:3,0,.14);return}if(sk&&(LFK[sk.id]||'')[0]==='w'){")
# 機体に乗っている間は、敵に当たる大きさが広い（しゃがめば、ほかの職業と同じ低さでよけられる）
R("const pBox=()=>({l:P.x-10,r:P.x+10,t:P.y-(P.crouch?32:P.sit?40:60),b:P.y-2});","const pBox=()=>mcOn(P)?{l:P.x-36,r:P.x+36,t:P.y-(P.crouch?32:158),b:P.y-2}:{l:P.x-10,r:P.x+10,t:P.y-(P.crouch?32:P.sit?40:60),b:P.y-2};")
R("const inside=p.x+10>l&&p.x-10<r&&p.y>t.y0&&p.y-60<t.y1&&","const inside=p.x+(mcOn(p)?36:10)>l&&p.x-(mcOn(p)?36:10)<r&&p.y>t.y0&&p.y-(mcOn(p)&&!p.crouch?158:60)<t.y1&&")
R("if(Math.hypot(P.x-o.x,P.y-32-o.y)<26&&","if((Math.hypot(P.x-o.x,P.y-32-o.y)<26||mcOn(P)&&!P.crouch&&Math.abs(P.x-o.x)<42&&o.y>P.y-172&&o.y<P.y)&&")
R("popText(p.x,p.y-104,sk.name,'#ffe9a8',15,1);","popText(p.x,p.y-(mcOn(p)?222:104),sk.name,'#ffe9a8',15,1);")
# ===== v241 幻獣化身（戦士の新しい2次職・けものに変身して、四つ足で駆ける） =====
R("/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */",F('beast241.js')+"/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */")
R("const PXN={","const PXN={xrr2:1,xrr3:1,xrr4:1,xrr5:1,xrr6:1,xrr7:1,xrr8:1,xrr9:1,xrr10:1,xrg2:1,xri2:1,xrj2:1,xrl2:1,xrm2:1,xrc2:1,xro2:1,xrn2:1,xrx2:1,xrv2:1,xra2:1,xre2:1,xrg3:1,xri3:1,xrj3:1,xrl3:1,xrm3:1,xrc3:1,xro3:1,xrn3:1,xrx3:1,xrv3:1,xra3:1,xre3:1,xrg4:1,xri4:1,xrj4:1,xrl4:1,xrm4:1,xrc4:1,xro4:1,xrn4:1,xrx4:1,xrv4:1,xra4:1,xre4:1,xrg5:1,xri5:1,xrj5:1,xrl5:1,xrm5:1,xrc5:1,xro5:1,xrn5:1,xrx5:1,xrv5:1,xra5:1,xre5:1,xrg6:1,xri6:1,xrj6:1,xrl6:1,xrm6:1,xrc6:1,xro6:1,xrn6:1,xrx6:1,xrv6:1,xra6:1,xre6:1,xrg7:1,xri7:1,xrj7:1,xrl7:1,xrm7:1,xrc7:1,xro7:1,xrn7:1,xrx7:1,xrv7:1,xra7:1,xre7:1,xrg8:1,xri8:1,xrj8:1,xrl8:1,xrm8:1,xrc8:1,xro8:1,xrn8:1,xrx8:1,xrv8:1,xra8:1,xre8:1,xrg9:1,xri9:1,xrj9:1,xrl9:1,xrm9:1,xrc9:1,xro9:1,xrn9:1,xrx9:1,xrv9:1,xra9:1,xre9:1,xrg10:1,xri10:1,xrj10:1,xrl10:1,xrm10:1,xrc10:1,xro10:1,xrn10:1,xrx10:1,xrv10:1,xra10:1,xre10:1,xrya2:1,xryb2:1,xryc2:1,xryd2:1,xrye2:1,xryu2:1,xrya3:1,xryb3:1,xryc3:1,xryd3:1,xrye3:1,xryu3:1,xrya4:1,xryb4:1,xryc4:1,xryd4:1,xrye4:1,xryu4:1,xrya5:1,xryb5:1,xryc5:1,xryd5:1,xrye5:1,xryu5:1,xrya6:1,xryb6:1,xryc6:1,xryd6:1,xrye6:1,xryu6:1,xrya7:1,xryb7:1,xryc7:1,xryd7:1,xrye7:1,xryu7:1,xrya8:1,xryb8:1,xryc8:1,xryd8:1,xrye8:1,xryu8:1,xrya9:1,xryb9:1,xryc9:1,xryd9:1,xrye9:1,xryu9:1,xrya10:1,xryb10:1,xryc10:1,xryd10:1,xrye10:1,xryu10:1,xrymv:1,xryfur:1,xrydod:1,xryhow:1,")
R("/* ===== v240 操機士：大きなロボ ===== */","/* ===== v241 幻獣化身：けもの ===== */\nObject.assign(N8,{"+F('juu241.js').strip()+"});\n/* ===== v240 操機士：大きなロボ ===== */")
R("/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */",F('motif241.js')+"/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */")
R(" donna:{name:'ドンナ',"," hakuro:{name:'ハクロ',role:'幻獣化身の師',hair:'#c8d4e8',hs:3,fc:3,col:'#4a5a88',cape:'#8ab4f0',wpn:'juuso',wl:8,hi:'……足音で分かったよ。きみ、けさ、焼き魚を食べたね。',low:'けものは、まだきみのにおいを知らない。レベルが上がったら、また来て。',ok:'目をとじて、ひと息。……うん、しっぽが出た。だいじょうぶ、町ではちゃんと人にもどるから。'},\n donna:{name:'ドンナ',")
R("MAPS.mage_town.npcs.push(['donna',895]);","MAPS.mage_town.npcs.push(['donna',895]);MAPS.warrior_town.npcs.push(['hakuro',1170]);")
R("mec2:'sosu'}","mec2:'sosu',juu2:'kemo'}")
R("mec2:'操機'}","mec2:'操機',juu2:'幻獣'}")
R("const CPT2={","const CPT2={juu2:{head:'狼頭巾',body:'毛皮の胴着',bottom:'毛皮袴',shoes:'けもの靴',glove:'爪手袋',sub:'きば笛',cape:'毛皮外とう',shoulder:'けもの肩',belt:'きば帯'},")
RA("soujuu:'ビームソード'}","soujuu:'ビームソード',juuso:'獣爪'}")
R("soujuu:[-24,46]}[w]","soujuu:[-24,46],juuso:[-25,48]}[w]")
R("kyowan|soujuu/","kyowan|soujuu|juuso/")
R("w==='kyowan'||w==='soujuu';","w==='kyowan'||w==='soujuu'||w==='juuso';")
R("/* 持ち物の絵：同じ絵を切り抜いて正方形に */",F('gear241.js')+"/* 持ち物の絵：同じ絵を切り抜いて正方形に */")
R(" else if(b==='wa'){pleat(-17,-4.500",F('wear241.js').strip('\n')+"\n else if(b==='wa'){pleat(-17,-4.500")
R("sosu:['pants','boot2'],","sosu:['pants','boot2'],kemo:['pants','boot2'],")
R("tom|kam|sbe|kob|mec)2$/","tom|kam|sbe|kob|mec|juu)2$/")
R("'kob2','mec2'].includes(E.hj)","'kob2','mec2','juu2'].includes(E.hj)")
R("soujuu(t,n){return W.staff(t,n)},","soujuu(t,n){return W.staff(t,n)},juuso(t,n){return W.fist(t,n)},")
R("kob:'slash',mec:'star',","kob:'slash',mec:'star',juu:'slash',")
R("tom|kam|sbe|kob|mec)\\d/","tom|kam|sbe|kob|mec|juu)\\d/")
R("mec2:{cd:1.35,mv:.98,","""juu2:{cd:.92,mv:1.18,hu:1,bo:1,st:[4,5,4,4,5,2],g:'けものに変身して戦う。いつも四つ足で、足がとても速い。技と技の間が短く、休まず引きさく',b:'守りはうすめ。遠くの敵にはとどきにくい',s:['野生','技を10回出すと、6秒間「野生」になる。体から光がふき出し、つぎの技までの時間が24%短くなる。町の中と、ロープを登る時は、人の姿にもどる。']},
mec2:{cd:1.35,mv:.98,""")
R("case'mec2':v*=","case'juu2':v*=(m.d.boss?[1,1,.78,.79,.8,.76,.79,.8,.82,.84,.87]:[1,1,1,1,1,1,1,1,1,1,1])[JOBS[p.job].tier];break;\n case'mec2':v*=")
R("/* 操機士：機体で跳ぶ・突っこむ。","""/* 幻獣化身：四つ足で駆けぬける。4次からは空も駆ける */
mvAs('juu2f','beastride',{dist:330,cd:.6,h:100,tip:'四つ足で、まっすぐ駆けぬける。通った敵を爪で引きさく。空中でも使える。'});mvAs('juu3g','beastride',{dist:400,cd:.55,h:110,n:12,tip:'炎をまとって、もっと遠くまで駆けぬける。通った敵を爪で引きさく。空中でも使える。'});mvAs('juu4d','flygear',{dur:3,cd:1.8,tip:'しばらくの間、空を駆ける。駆けながら技も使える。'+Z});mvAs('juu5d','jetwing',{dur:3.9,cd:1.6,tip:'長い間、空を自由に駆けまわる。駆けながら技も使える。'+Z});
/* 操機士：機体で跳ぶ・突っこむ。""")
R("let selSlot=0;","""/* v241 幻獣化身：近めの範囲を、すばやく何度も */
{const UR={juu2a:[235,45],juu2b:[205,205],juu3a:[265,50],juu3b:[235,235],juu3c:[340,0],juu4a:[300,60],juu4b:[265,265],juu4c:[290,290],juu5a:[320,0],juu5b:[420,0],juu5c:[330,330],juu6a:[350,0],juu6b:[375,375],juu7a:[380,0],juu7b:[470,400],juu8a:[410,0],juu8b:[470,470],juu9a:[440,0],juu9b:[525,525],juu10a:[470,0],juu10b:[590,590]},UH={2:195,3:218,4:242,5:268,6:294,7:320,8:348,9:378,10:412},TM={btsu:.08,bhoe:.12,btob:.18,bkak:.1,bten:.08};
 for(const k in UR){const s=SK[k],T=+k.match(/\\d+/)[0],an=SK7[k].an;s.r=UR[k][0];s.bk=UR[k][1];if(!s.bk)delete s.bk;s.h=UH[T];s.t='zone';for(const q of['fz','shake','spd','pierce','wide','dist','chain'])delete s[q];if(s.mh){s.hits=(s.hits||1)*s.mh;delete s.mh}if(!s.hits||s.hits<4){s.m=+(s.m*(s.hits||1)/4).toFixed(5);s.hits=4}if(an==='bten'){const c=.95;s.m=+(s.m*c/s.cd).toFixed(5);s.cd=c;s.n=1}else if(s.n<8||!s.n)s.n=8+T;KYD[k]=TM[an]-.06}
 for(const[k,r]of[['juu4e',560],['juu5e',580],['juu6c',600],['juu7c',620],['juu8c',640],['juu9c',660],['juu10c',720]]){const s=SK[k];s.r=r;if(s.bk||s.t==='zone')s.bk=r;s.h=Math.max(s.h,440)}
 const done=new Set();for(const j of lineage('juu10').slice(2)){const b=JOBS[j].basic;if(done.has(b))continue;done.add(b);b.t='melee';b.r=165;b.h=110;b.n=3;b.hits=(b.hits||1)*(b.mh||1);for(const q of['mh','spd','pierce','wide'])delete b[q];b.id=b.fxid='b_juu'}}
let selSlot=0;""")
R("kbSet(id,s);mcAct(id);\n","kbSet(id,s);mcAct(id);btAct(id);\n")
R("/* ===== v240 操機士：大きなロボに乗る ===== */",F('blade241.js')+"/* ===== v240 操機士：大きなロボに乗る ===== */")
R("if(MCV[s.id])return mcMv(","if(BTV[s.id])return btMv(s,x0,y0,x1,y1,d,rem);if(MCV[s.id])return mcMv(")
R("kbTick(dt);mcTick(dt);","kbTick(dt);mcTick(dt);btTick(dt);")
R("mcDraw(P),mcSv||swTilt(","btDraw(P),btSv||mcDraw(P),btSv||mcSv||swTilt(")
R("mcDraw(o),mcSv||swTilt(","btDraw(o),btSv||mcDraw(o),btSv||mcSv||swTilt(")
R("popText(p.x,p.y-(mcOn(p)?222:104)","popText(p.x,p.y-(mcOn(p)?222:btOn(p)?146:104)")
R("p.cd[id]=sk.cd;p.actT=","p.cd[id]=sk.cd*btCd(id);p.actT=")
R("mec2:'q'}","mec2:'q',juu2:'x'}")
R("else if(ty==='q'){","else if(ty==='x'){/* 幻獣化身：かけらは技の絵の中で出す */}\n else if(ty==='q'){")
R("if(sk&&(LFK[sk.id]||'')[0]==='q'){","if(sk&&(LFK[sk.id]||'')[0]==='x'){const t=JOBS[P.job]?.tier||2,x=m.x+rnd(-.3,.3)*m.d.w,y=m.y-m.d.h*rnd(.25,.8);if(Math.random()<.25)btClaw(stage(x,y,1),t,x,y,(cr?46:32)+t*1.5,Math.random()<.5?.7:2.44,0,3,.1,.34);return}if(sk&&(LFK[sk.id]||'')[0]==='q'){")

# v243 大きく出す機体の武器・けものの頭は、細かいドットで描く
R("function pxNin(n,s,kq){const U=/^x([mljzv]","function pxNin(n,s,kq){const U=/^(xr[wae]|xv|xm|xh|xg)[\\dpmgabcdeu]/.test(n)?s>2?1.5:s>1.2?1.2:s>.5?1:.8:/^x([mljzv]")
# v243 操機士：転職するほど速く長く飛ぶ。10次は時間の制限なし
R("if(k==='fly'){p.flyT=s.dur+lv*.12;","if(k==='fly'){if(mcIs(p)&&p.flyT>0&&JOBS[p.job].tier>9){p.flyT=0;return true}p.flyT=mcIs(p)?mcFT(JOBS[p.job].tier,s.dur+lv*.12):s.dur+lv*.12;")
R("if(p.flyT>0){p.flyT-=dt;if(p.rope||","if(p.flyT>0){p.flyT-=dt;const fq=mcOn(p)?mcFS[JOBS[p.job].tier]:1;if(mcIs(p)&&JOBS[p.job].tier>9&&pressed.jump&&p.flyT<p.flyM-.25){p.flyT=0;pressed.jump=0;p.dj=1;p.jh=-1}else if(p.rope||")
R("p.vy=(keys.up?-300:keys.down?260:-18+Math.sin(p.flyT*7)*26)-GRAV*dt;const w=((keys.right?1:0)-(keys.left?1:0))*330;","p.vy=(keys.up?-300*Math.min(2,fq):keys.down?260*Math.min(2,fq):-18+Math.sin(p.flyT*7)*26)-GRAV*dt;const w=((keys.right?1:0)-(keys.left?1:0))*330*fq;")
R("if(Math.random()<dt*14)stage(p.x,p.y,1).p({k:'feather'","if(!mcOn(p)&&Math.random()<dt*14)stage(p.x,p.y,1).p({k:'feather'")

# v249 狙撃手：矢・大弓・技・奥義・移動の絵を全部かき直し
R("let selSlot=0;",F('gou249.js')+F('gofx249.js')+"let selSlot=0;")
R("function drawProj(pr){","function drawProj(pr){if(guIs(pr.sk.id))return guProj(pr);")
R("function projHit(pr,x,y){","function projHit(pr,x,y){if(guIs(pr.sk.id))return guHit(pr,x,y);")
R("function mvFx(s,x0,y0,x1,y1,d,rem,i=0){if((rem?OPT.fxOther:1)<=0)return;","function mvFx(s,x0,y0,x1,y1,d,rem,i=0){if((rem?OPT.fxOther:1)<=0)return;if(GUM[s.id])return guMv(s,x0,y0,x1,y1,d,rem);")
R("function hitFx(m,cr,sk){","function hitFx(m,cr,sk){if(sk&&(LFK[sk.id]||'')[0]==='b')return guSpk(m,cr,sk.id);")
R("big=sk.ult?2.2:1,q=OPT.ptc===0?.5:1;","big=sk.ult?2.2:1,q=OPT.ptc===0?.5:1;if(ty==='b')return;/* 狙撃手：飾りは技の絵の中で出す */")

# v250 からくり弓士：弾・仕掛け・砲台・機兵・奥義の絵を全部かき直し
R("let selSlot=0;",F('ka250.js')+F('kb255.js')+F('kafx250.js')+"let selSlot=0;")
R("function drawProj(pr){","function drawProj(pr){if(kaIs(pr.sk.id))return kaProj(pr);")
R("function projHit(pr,x,y){","function projHit(pr,x,y){if(kaIs(pr.sk.id))return kaHit(pr,x,y);")
R("if(GUM[s.id])return guMv(s,x0,y0,x1,y1,d,rem);","if(GUM[s.id])return guMv(s,x0,y0,x1,y1,d,rem);if(KAM[s.id])return kaMv(s,x0,y0,x1,y1,d,rem);")
R("function hitFx(m,cr,sk){","function hitFx(m,cr,sk){if(sk&&(LFK[sk.id]||'')[0]==='c')return kaSpk(m,cr,sk.id);")
R("if(ty==='b')return;/* 狙撃手：飾りは技の絵の中で出す */","if(ty==='b'||ty==='c')return;/* 狙撃手・からくり弓士：飾りは技の絵の中で出す */")
R("if(/pdoll/.test(s.sk.beast))dollDraw(s);","if(kaSum(s)){}else if(/pdoll/.test(s.sk.beast))dollDraw(s);")

# v251 精霊弓士：矢・草花・木・精霊・奥義の絵を全部かき直し
R("let selSlot=0;",F('se251.js')+F('sf257.js')+F('sefx251.js')+"let selSlot=0;")
R("function drawProj(pr){","function drawProj(pr){if(seIs(pr.sk.id))return seProj(pr);")
R("function projHit(pr,x,y){","function projHit(pr,x,y){if(seIs(pr.sk.id))return seHit(pr,x,y);")
R("if(KAM[s.id])return kaMv(s,x0,y0,x1,y1,d,rem);","if(KAM[s.id])return kaMv(s,x0,y0,x1,y1,d,rem);if(SEM[s.id])return seMv(s,x0,y0,x1,y1,d,rem);")
R("function hitFx(m,cr,sk){","function hitFx(m,cr,sk){if(sk&&(LFK[sk.id]||'')[0]==='e')return seSpk(m,cr,sk.id);")
R("if(ty==='b'||ty==='c')return;","if(ty==='b'||ty==='c'||ty==='e')return;")

# v252 魔弓士：月の矢・月・森・兎・舟・奥義の絵を全部かき直し
R("let selSlot=0;",F('mk252.js')+F('mg258.js')+F('mkfx252.js')+"let selSlot=0;")
R("function drawProj(pr){","function drawProj(pr){if(mkIs(pr.sk.id))return mkProj(pr);")
R("function projHit(pr,x,y){","function projHit(pr,x,y){if(mkIs(pr.sk.id))return mkHit(pr,x,y);")
R("if(SEM[s.id])return seMv(s,x0,y0,x1,y1,d,rem);","if(SEM[s.id])return seMv(s,x0,y0,x1,y1,d,rem);if(MKM[s.id])return mkMv(s,x0,y0,x1,y1,d,rem);")
R("function hitFx(m,cr,sk){","function hitFx(m,cr,sk){if(sk&&(LFK[sk.id]||'')[0]==='m')return mkSpk(m,cr,sk.id);")
R("if(ty==='b'||ty==='c'||ty==='e')return;","if(ty==='b'||ty==='c'||ty==='e'||ty==='m')return;")

# v253 星詠み：星・彗星・惑星・銀河・奥義の絵を全部かき直し
R("let selSlot=0;",F('hs253.js')+F('hy259.js')+F('hsfx253.js')+"let selSlot=0;")
R("function drawProj(pr){","function drawProj(pr){if(hsIs(pr.sk.id))return hsProj(pr);")
R("function projHit(pr,x,y){","function projHit(pr,x,y){if(hsIs(pr.sk.id))return hsHit(pr,x,y);")
R("if(MKM[s.id])return mkMv(s,x0,y0,x1,y1,d,rem);","if(MKM[s.id])return mkMv(s,x0,y0,x1,y1,d,rem);if(HYM[s.id])return hsMv(s,x0,y0,x1,y1,d,rem);")
R("function hitFx(m,cr,sk){","function hitFx(m,cr,sk){if(sk&&(LFK[sk.id]||'')[0]==='n')return hsSpk(m,cr,sk.id);")
R("if(ty==='b'||ty==='c'||ty==='e'||ty==='m')return;","if(ty==='b'||ty==='c'||ty==='e'||ty==='m'||ty==='n')return;")

# v254 大魔術師：魔法陣・六つの世界・本・扉・奥義の絵を全部かき直し
R("let selSlot=0;",F('sg254.js')+F('sg260.js')+F('sgfx254.js')+"let selSlot=0;")
R("function drawProj(pr){","function drawProj(pr){if(sgIs(pr.sk.id))return sgProj(pr);")
R("function projHit(pr,x,y){","function projHit(pr,x,y){if(sgIs(pr.sk.id))return sgHit(pr,x,y);")
R("if(HYM[s.id])return hsMv(s,x0,y0,x1,y1,d,rem);","if(HYM[s.id])return hsMv(s,x0,y0,x1,y1,d,rem);if(SGM[s.id])return sgMv(s,x0,y0,x1,y1,d,rem);")
R("function hitFx(m,cr,sk){","function hitFx(m,cr,sk){if(sk&&(LFK[sk.id]||'')[0]==='a')return sgSpk(m,cr,sk.id);")
R("if(ty==='b'||ty==='c'||ty==='e'||ty==='m'||ty==='n')return;","if(ty==='b'||ty==='c'||ty==='e'||ty==='m'||ty==='n'||ty==='a')return;")

# v261 残りの職業の土台と召喚士
R("let selSlot=0;",F('jb261.js')+F('rj261.js')+F('rjfx261.js')+"let selSlot=0;")
R("function drawProj(pr){","function drawProj(pr){if(JB.P[pr.sk.id])return JB.P[pr.sk.id].proj(pr);")
R("function projHit(pr,x,y){","function projHit(pr,x,y){if(JB.P[pr.sk.id])return JB.P[pr.sk.id].phit(pr,x,y);")
R("if(HYM[s.id])return hsMv(s,x0,y0,x1,y1,d,rem);","if(HYM[s.id])return hsMv(s,x0,y0,x1,y1,d,rem);if(JB.M[s.id])return JB.M[s.id].mv(s,x0,y0,x1,y1,d,rem);")
R("function hitFx(m,cr,sk){","function hitFx(m,cr,sk){if(sk&&JB.L[(LFK[sk.id]||'')[0]])return JB.L[LFK[sk.id][0]].spk(m,cr,sk.id);")
R("if(ty==='b'||ty==='c'||ty==='e'||ty==='m'||ty==='n'||ty==='a')return;","if(ty==='b'||ty==='c'||ty==='e'||ty==='m'||ty==='n'||ty==='a'||JB.L[ty])return;")
# v262 魔法少女
R("let selSlot=0;",F('mj262.js')+F('mjfx262.js')+"let selSlot=0;")
# v263 司教
R("let selSlot=0;",F('bi263.js')+F('bifx263.js')+"let selSlot=0;")
# v264 剣聖と土台の追加
R("let selSlot=0;",F('jbx264.js')+F('kz264.js')+F('knfx264.js')+"let selSlot=0;")
# v265 竜騎士
R("let selSlot=0;",F('ry265.js')+F('ryfx265.js')+"let selSlot=0;")
# v266 暗黒騎士
R("let selSlot=0;",F('ax266.js')+F('axfx266.js')+"let selSlot=0;")
# v267 吟遊詩人
R("let selSlot=0;",F('ut267.js')+F('utfx267.js')+"let selSlot=0;")
# v268 人形使い
R("let selSlot=0;",F('pp268.js')+F('ppfx268.js')+"let selSlot=0;")
# v269 忍者
R("let selSlot=0;",F('nj269.js')+F('njfx269.js')+"let selSlot=0;")
# v270 魔装士
R("let selSlot=0;",F('mx270.js')+F('mxfx270.js')+"let selSlot=0;")
# v271 アミューズメントスタッフ
R("let selSlot=0;",F('en271.js')+F('enfx271.js')+"let selSlot=0;")
# v272 画面の点検（スマホの並び・切れる文字・窓のわく）
R("let selSlot=0;",F('ui272.js')+"let selSlot=0;")
R("Escape:'閉じる・戻る',ArrowLeft","Escape:'閉じる',ArrowLeft")
R("{cls='a';inner=ACTS[a]}\n const lab","{cls='a'+(ACTS[a].length>5?' lg':'');inner={wmapw:'地図',qalw:'クエスト通知',mmap:'ミニ<br>マップ',optw:'設定'}[a]||ACTS[a]}\n const lab")
R("""const sw=(k,lab,arr)=>`<div class="sw" style="flex-wrap:wrap;max-width:330px">""","""const sw=(k,lab,arr)=>`<div class="sw${lab.length>5?' wd':''}" style="flex-wrap:wrap;max-width:330px">""")
#R("name:'召喚士（名前は準備中）'","name:'召喚士'")
R("コアで強化中：威力 +","「強化」の技で、威力 +")
R("let selSlot=0;","/* v272 10次の奥義の説明：同じ文が2回出ていたのを1回に */for(const k in SK)if(SK[k].uk&&SK[k].tip.includes('攻撃しつづけ'))SK[k].tip=SK[k].tip.replace('まわり全部の敵に当たり、出している間は攻撃を受けない。','');\nlet selSlot=0;")
# v272 刃の先の1点が消えていた（ごく小さいマイナスの累乗）
R("q=R-w*Math.pow(Math.sin(u*3.1416),1.15)","q=R-w*Math.pow(Math.max(0,Math.sin(u*3.1416)),1.15)")
R("h=w*k*(v>.84?Math.pow(1-(v-.84)/.16,.6):1)","h=w*k*(v>.84?Math.pow(Math.max(0,1-(v-.84)/.16),.6):1)")
# v273 あとから足した職業（竜騎士〜忍者）が、ページを開きなおすと見習い冒険者に戻っていたのを直す
R("if(!JOBS[c.job])c.job='beginner'});","});")
R("let selSlot=0;",F('load273.js')+"let selSlot=0;")
R("if(okChar(c)){try{L.push(migrate(c))}catch(e){}}","if(okChar(c)){try{const m2=migrate(c);__jobFix(m2);L.push(m2)}catch(e){}}")
R("throw Error('このゲームより新しい版のデータです。ページを開き直してください');return migrate(c)})","throw Error('このゲームより新しい版のデータです。ページを開き直してください');const m2=migrate(c);__jobFix(m2);return m2})")
# v274 スマホの細かい直し
R("chatTab==='pt'?'パーティーに送る（Enter）':'メッセージを入力してEnter'","document.body.classList.contains('tch')?(chatTab==='pt'?'パーティーに送る':'メッセージ'):chatTab==='pt'?'パーティーに送る（Enter）':'メッセージを入力してEnter'")
R("let selSlot=0;",F('ui274.js')+"let selSlot=0;")
R("toast('転職できるようになりました！ 左の電球を押してください')","toast('転職できるようになりました！ '+(document.body.classList.contains('tch')?'':'左の')+'電球を押してください')")
# v275 1つの絵で思わぬエラーが出ても、画面全体がちらつかないようにする（その絵だけ消す）
R("if(f.k==='cu')f.fn(Math.min(1,k),f.t);","if(f.k==='cu'){try{f.fn(Math.min(1,k),f.t)}catch(e){f.t=f.life+1;f.fn=()=>{};window.__fxe=(window.__fxe||[]).slice(-9);window.__fxe.push(String(e)+' '+(e.stack||''));window.__fxr=1}}")
R(" cx.setTransform(S,0,0,S,0,0);\n if(!playing)drawTitleBG(now/1000);"," if(window.__fxr){window.__fxr=0;for(let i=0;i<90;i++)cx.restore()}\n cx.setTransform(S,0,0,S,0,0);\n if(!playing)drawTitleBG(now/1000);")
# v276 機械の絵を先に作っておく
R("let selSlot=0;",F('warm276.js')+"let selSlot=0;")
R("let selSlot=0;",F('hold276.js')+"let selSlot=0;")
# v277 はじめて入った時・入りなおした時に、高い所の「天門の都」への出口の前に立っていたのを、地面に
R("mp=ex[0];sx=ex[1]}enterMap(mp,sx)}PET.x","mp=ex[0];sx=ex[1]}enterMap(mp,sx);P.y=M.ground}PET.x")
R("let selSlot=0;",F('ui277.js')+"let selSlot=0;")
# v278 ない音「fire」を呼んでいて、炎の技で音が1つ足りなかった
R("function sfx(k,vol=1,rate=1){\n","function sfx(k,vol=1,rate=1){if(k==='fire'){k='fireball';vol*=.65}\n")
# v278 スマホで、ボスのHPが上の枠のうしろにかくれていたのを、あいている所に
R(" cx.save();const bw=Math.min(560,VW*.6,Math.max(240,VW-590)),bx=(VW-bw)/2,al="," cx.save();let bw=Math.min(560,VW*.6,Math.max(240,VW-590)),bx=(VW-bw)/2;BTY=0;if(document.body.classList.contains('tch')){const u=600/innerHeight;if(innerHeight<=520)BTY=80*u;else if(innerWidth<=560){BTY=186*u;bw=VW-28;bx=14}else{bx=290*u;bw=Math.max(150,(innerWidth-150-296)*u)}cx.translate(0,BTY)}const al=")
R("function bossTop(){","let BTY=0;\nfunction bossTop(){")
R("y=cam.y+Math.max(96,VH*.2),","y=cam.y+Math.max(96,VH*.2,BTY?BTY+72:0),")
R("y=cam.y+Math.max(96,VH*.2,BTY?BTY+72:0),","y=cam.y+Math.max(96,VH*.3,BTY?BTY+104:0),")
R("cx.arc(r0-5-i*13,18,4.4,0,7)","cx.arc(bw<330?bx+bw-10-i*13:r0-5-i*13,bw<330?34:18,4.4,0,7)")
R("formName(g)+'  Lv.'+g.d.lv:'';cx.fillText(nm,bx,23);","formName(g)+(bw<330?'':'  Lv.'+g.d.lv):'';cx.fillText(nm,bx,23,bw-(M.bossRoom?84:0));")
R("cx.textAlign='center';cx.font='800 24px \"M PLUS Rounded 1c\"';cx.lineWidth=6;cx.lineJoin='round';cx.strokeStyle='#3a0420'","cx.textAlign='center';cx.font=`800 ${Math.min(24,VW/26)}px \"M PLUS Rounded 1c\"`;cx.lineWidth=6;cx.lineJoin='round';cx.strokeStyle='#3a0420'")
R("cx.font='800 15px \"M PLUS Rounded 1c\"';cx.lineWidth=4;const q=safe?","cx.font=`800 ${Math.min(15,VW/21)}px \"M PLUS Rounded 1c\"`;cx.lineWidth=4;const q=safe?")
R("let selSlot=0;",F('touch279.js')+"let selSlot=0;")
R("let selSlot=0;",F('tate280.js')+"let selSlot=0;")
# v281 絵が古いままだった敵7体（mobart/ で作る）
R("11:'images/dot/forms.webp'}","11:'images/dot/forms.webp',12:'images/dot/mobs12.webp'}")
R("/* どんな絵でも1単位=1ドット（kで粗さ）にして、色の段階をそろえる */","Object.assign(MOBD,"+open('/home/claude/ra-online/mobart/mobs12.json').read()+");\n/* どんな絵でも1単位=1ドット（kで粗さ）にして、色の段階をそろえる */")

# ===== v282 魔銃士（弓使いの新しい2次職・二丁の魔法の銃。六発目は魔弾） =====
R("/* ===== v241 幻獣化身：けもの ===== */","/* ===== v282 魔銃士：二丁の魔法の銃 ===== */\nObject.assign(N8,{"+F('maj282.js').strip()+"});\n/* ===== v241 幻獣化身：けもの ===== */")
R("/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */",F('gn282.js')+F('motif282.js')+"/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */")
R("const PXN={","const PXN={"+''.join('xq%s%d:1,'%(a,t) for a in 'abcweu' for t in range(2,11))+"xqeye:1,xqcar:1,xqsig:1,xqgo:1,")
R(" hakuro:{name:'ハクロ',"," rutica:{name:'ルティカ',role:'魔銃士の師',hair:'#d8683a',hs:3,fc:2,col:'#6a3a2a',cape:'#f0b05a',wpn:'majuu',wl:8,hi:'いらっしゃい。あ、右の銃にはさわらないでね。今、すねてるから。',low:'この二丁は、まだきみの言うことを聞かないと思う。レベルが上がったら、またおいで。',ok:'六発目だけは、よく考えてから撃つこと。……いちばん、いい弾だからね。'},\n hakuro:{name:'ハクロ',")
R("MAPS.archer_town.npcs.push(['akari',1300]);","MAPS.archer_town.npcs.push(['akari',1300]);MAPS.archer_town.npcs.push(['rutica',445]);")
R("juu2:'kemo'}","juu2:'kemo',maj2:'juushi'}")
R("juu2:'幻獣'}","juu2:'幻獣',maj2:'魔銃'}")
R("const CPT2={","const CPT2={maj2:{head:'羽根つき帽',body:'銃士の長衣',bottom:'弾帯ズボン',shoes:'拍車の長靴',glove:'早撃ち手袋',sub:'替えの弾倉',cape:'旅の外とう',shoulder:'弾入り肩当て',belt:'六連の弾帯'},")
RA("juuso:'獣爪'}","juuso:'獣爪',majuu:'魔銃'}")
R("juuso:[-25,48]}[w]","juuso:[-25,48],majuu:[-15,42]}[w]")
R("soujuu|juuso/","soujuu|juuso|majuu/")
R("w==='soujuu'||w==='juuso';","w==='soujuu'||w==='juuso'||w==='majuu';")
R("/* 持ち物の絵：同じ絵を切り抜いて正方形に */",F('gear282.js')+"/* 持ち物の絵：同じ絵を切り抜いて正方形に */")
R(" else if(b==='wa'){pleat(-17,-4.500",F('wear282.js').strip('\n')+"\n else if(b==='wa'){pleat(-17,-4.500")
R("kemo:['pants','boot2'],","kemo:['pants','boot2'],juushi:['tight','boot2'],")
R("tom|kam|sbe|kob|mec|juu)2$/","tom|kam|sbe|kob|mec|juu|maj)2$/")
R("'mec2','juu2'].includes(E.hj)","'mec2','juu2','maj2'].includes(E.hj)")
R("juuso(t,n){return W.fist(t,n)},","juuso(t,n){return W.fist(t,n)},majuu(t,n){return W.sword(t,n)},")
R("mec:'star',juu:'slash',","mec:'star',juu:'slash',maj:'lance',")
R("tom|kam|sbe|kob|mec|juu)\\d/","tom|kam|sbe|kob|mec|juu|maj)\\d/")
R("juu2:{cd:.92,mv:1.18,","""maj2:{cd:1,mv:1.08,dr:-.05,hu:1,bo:1,st:[4,4,4,4,5,1],g:'二丁の銃を休まず撃つ。前へ長くとどき、六発ごとに強い魔弾が出る',b:'とても打たれ弱い。魔弾を撃ったあと、弾をこめる間だけ、すきができる',s:['六連弾倉','技を出すたびに弾倉が1つ回り、六発目は威力が75%高い「魔弾」になる。のこりの弾は、体のうしろの弾倉で分かる。9秒撃たないと、弾倉ははじめにもどる。']},
juu2:{cd:.92,mv:1.18,""")
R("case'juu2':v*=","case'maj2':v*=mjP()*(m.d.boss?[1,1,.84,.81,.78,.8,.78,.74,.73,.74,.735]:[1,1,1,1.08,1.05,1,1.02,1,.95,.88,.76])[JOBS[p.job].tier];break;\n case'juu2':v*=")
R("/* 幻獣化身：四つ足で駆けぬける。4次からは空も駆ける */","""/* 魔銃士：うしろへ撃って、その反動でとぶ */
mvAs('maj2f','leafwarp',{dist:245,cd:.62,tip:'うしろへ撃って、その反動で、押している方向へとぶ。上や下の足場へも行ける。'});mvAs('maj4d','moonroad',{dist:285,r:130,h:140,cd:.72,tip:'魔法陣から魔法陣へ、一瞬で移る。上や下の足場へも行ける。'});mvAs('maj5d','moonwarp',{dist:320,r:140,h:150,cd:.72,tip:'虹色の風にのって、とても遠くへ一瞬で移る。上や下の足場へも行ける。'});
/* 幻獣化身：四つ足で駆けぬける。4次からは空も駆ける */""")
R("let selSlot=0;","""/* v282 魔銃士：前へ長い弾と、まわりへの弾幕 */
{const UR={maj2a:[300,40],maj2b:[225,40],maj3a:[345,45],maj3b:[255,255],maj3c:[268,268],maj4a:[392,50],maj4b:[300,300],maj4c:[372,60],maj5a:[405,0],maj5b:[440,70],maj5c:[335,335],maj6a:[435,0],maj6b:[380,380],maj7a:[465,0],maj7b:[505,430],maj8a:[495,0],maj8b:[610,90],maj9a:[525,0],maj9b:[530,530],maj10a:[555,0],maj10b:[600,600]},UH={2:180,3:205,4:232,5:258,6:286,7:314,8:342,9:372,10:408},TM={mjs:.08,mjb:.1,mjc:.13,mjw:.12,mjt:.1};
 for(const k in UR){const s=SK[k],T=+k.match(/\\d+/)[0],an=SK7[k].an;s.r=UR[k][0];s.bk=UR[k][1];if(!s.bk)delete s.bk;s.h=UH[T];s.t='zone';for(const q of['fz','shake','spd','pierce','wide','dist','chain'])delete s[q];if(s.mh){s.hits=(s.hits||1)*s.mh;delete s.mh}if(!s.hits||s.hits<5){s.m=+(s.m*(s.hits||1)/5).toFixed(5);s.hits=5}if(an==='mjt'){const c=1;s.m=+(s.m*c/s.cd).toFixed(5);s.cd=c;s.n=1}else if(s.n<8||!s.n)s.n=8+T;KYD[k]=TM[an]-.06}
 for(const[k,h]of Object.entries({maj2a:112,maj2b:128,maj3a:128,maj3b:136,maj4a:146,maj4c:165,maj5b:200,maj8b:285}))SK[k].h=h;
 for(const[k,c]of Object.entries({maj6b:.76,maj7b:.88,maj8b:.98,maj9b:1.07,maj10b:1.16})){SK[k].cd=c;SK[k].n=12+ +k.match(/\\d+/)[0]}
 for(const[k,r]of[['maj4e',565],['maj5e',585],['maj6c',605],['maj7c',625],['maj8c',645],['maj9c',665],['maj10c',720]]){const s=SK[k];s.r=r;if(s.bk||s.t==='zone')s.bk=r;s.h=Math.max(s.h,440)}
 const done=new Set();for(const j of lineage('maj10').slice(2)){const b=JOBS[j].basic;if(done.has(b))continue;done.add(b);b.t='melee';b.r=290;b.h=100;b.n=2;b.hits=(b.hits||1)*(b.mh||1);for(const q of['mh','spd','pierce','wide'])delete b[q];b.id=b.fxid='b_maj'}}
let selSlot=0;""")
R("kbSet(id,s);mcAct(id);btAct(id);\n","kbSet(id,s);mcAct(id);btAct(id);mjAct(id);\n")
R("/* ===== v240 操機士：大きなロボに乗る ===== */",F('blade282.js')+"/* ===== v240 操機士：大きなロボに乗る ===== */")
R("btDraw(P),btSv||mcDraw(P),btSv||mcSv||swTilt(","mjDraw(),btDraw(P),btSv||mcDraw(P),btSv||mcSv||swTilt(")
R("let selSlot=0;",F('majfx282.js')+"let selSlot=0;")

# ===== v284 重力の魔女（魔法使いの新しい2次職・浮かべて、集めて、落とす） =====
R("/* ===== v282 魔銃士：二丁の魔法の銃 ===== */","/* ===== v284 重力の魔女 ===== */\nObject.assign(N8,{"+F('omo284.js').strip()+"});\n/* ===== v282 魔銃士：二丁の魔法の銃 ===== */")
R("/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */",F('gv284.js')+F('motif284.js')+"/* ===== v166 10次の奥義の絵：5秒間、画面いっぱい ===== */")
R("const PXN={","const PXN={"+''.join('xo%s%d:1,'%(a,t) for a in 'ableu' for t in range(2,11))+"xoride:1,xoward:1,xobook:1,xosig:1,")
R(" rutica:{name:'ルティカ',"," fuwari:{name:'フワリ',role:'重力の魔女の師',hair:'#b8a0f0',hs:2,fc:4,col:'#4a3080',cape:'#b07aff',wpn:'omokasa',wl:8,hi:'あ、待って。今おりるね。……よいしょ。うん、地面って、かたいね。',low:'きみはまだ、ちゃんと足が地面についてる。もう少し強くなったら、また来て。',ok:'だいじょうぶ、こわくないよ。いやなことから順番に、軽くしていこう。'},\n rutica:{name:'ルティカ',")
R("MAPS.archer_town.npcs.push(['rutica',445]);","MAPS.archer_town.npcs.push(['rutica',445]);MAPS.mage_town.npcs.push(['fuwari',1825]);")
R("maj2:'juushi'}","maj2:'juushi',omo2:'omoki'}")
R("maj2:'魔銃'}","maj2:'魔銃',omo2:'重力'}")
R("const CPT2={","const CPT2={omo2:{head:'浮き帽',body:'軽い上着',bottom:'ふくらみ裾',shoes:'浮き靴',glove:'重さ手袋',sub:'びんづめの重さ',cape:'宵まとい',shoulder:'ふくらみ肩',belt:'分銅帯'},")
RA("majuu:'魔銃'}","majuu:'魔銃',omokasa:'重傘'}")
R("majuu:[-15,42]}[w]","majuu:[-15,42],omokasa:[-28,46]}[w]")
R("lk.wpn==='staff'||lk.wpn==='metst'?-.86:","lk.wpn==='staff'||lk.wpn==='metst'||lk.wpn==='omokasa'?-.86:")
R("/* 持ち物の絵：同じ絵を切り抜いて正方形に */",F('gear284.js')+"/* 持ち物の絵：同じ絵を切り抜いて正方形に */")
R(" else if(b==='wa'){pleat(-17,-4.500",F('wear284.js').strip('\n')+"\n else if(b==='wa'){pleat(-17,-4.500")
R("juushi:['tight','boot2'],","juushi:['tight','boot2'],omoki:['tight','boot'],")
R("tom|kam|sbe|kob|mec|juu|maj)2$/","tom|kam|sbe|kob|mec|juu|maj|omo)2$/")
R("'juu2','maj2'].includes(E.hj)","'juu2','maj2','omo2'].includes(E.hj)")
R("majuu(t,n){return W.sword(t,n)},","majuu(t,n){return W.sword(t,n)},omokasa(t,n){return W.staff(t,n)},")
R("juu:'slash',maj:'lance',","juu:'slash',maj:'lance',omo:'star',")
R("tom|kam|sbe|kob|mec|juu|maj)\\d/","tom|kam|sbe|kob|mec|juu|maj|omo)\\d/")
R("maj2:{cd:1,mv:1.08,","""omo2:{cd:1.35,mv:.97,dr:.02,hu:1,bo:1,st:[4,2,4,4,3,3],g:'まわりの敵を引きよせて、まとめて押しつぶす。同じ敵に当てつづけるほど強くなる',b:'落ちるまでに少し時間がかかる。最初の1発は弱め',s:['重さ','当てるたびに、敵に「重さ」が1つたまる（10まで・5秒）。1つにつき威力が3%上がる。範囲の敵は、技のまん中へ引きよせられる（ボスは動かない）。いつも少しだけ浮いている。']},
maj2:{cd:1,mv:1.08,""")
R("case'maj2':v*=mjP()*","case'omo2':v*=omW(m)*(m.d.boss?[1,1,.73,.73,.76,.87,.94,.85,.835,.77,.885]:[1,1,1,1,1,1,1,1,1,1,1])[JOBS[p.job].tier];break;\n case'maj2':v*=mjP()*")
R("/* 魔銃士：うしろへ撃って、その反動でとぶ */","""/* 重力の魔女：押している方向へ「落ちる」。4次からは傘で空を飛ぶ */
mvAs('omo2c','leafwarp',{dist:250,cd:.7,mag:1,tip:'押している方向が「下」になり、そこへ落ちる。上や下の足場へも行ける。'});mvAs('omo3d','moonroad',{dist:300,r:120,h:130,cd:.68,mag:1,tip:'体を羽根より軽くして、もっと遠くへ落ちる。上や下の足場へも行ける。'});mvAs('omo4d','flygear',{dur:2.8,cd:1.9,mag:1,tip:'傘をひらいて、しばらくの間空にうかぶ。うかびながら技も使える。'+Z});mvAs('omo5d','jetwing',{dur:3.7,cd:1.7,mag:1,tip:'くらげのように傘をひらき、長い間空を自由にただよう。うかびながら技も使える。'+Z});
/* 魔銃士：うしろへ撃って、その反動でとぶ */""")
R("let selSlot=0;","""/* v284 重力の魔女：集めて落とす。落ちた瞬間に当てる */
{const UR={omo2a:[255,60],omo2b:[222,222],omo3a:[290,65],omo3b:[256,256],omo3c:[350,40],omo4a:[325,75],omo4b:[300,300],omo4c:[395,45],omo5a:[360,0],omo5b:[345,345],omo5c:[450,50],omo6a:[390,0],omo6b:[400,400],omo7a:[420,0],omo7b:[455,455],omo8a:[450,0],omo8b:[510,510],omo9a:[480,0],omo9b:[565,565],omo10a:[510,0],omo10b:[625,625]},UH={2:195,3:220,4:248,5:275,6:302,7:330,8:358,9:388,10:425},TM={gza:.3,gzb:.38,gzl:.2,gzt:.16};
 for(const k in UR){const s=SK[k],T=+k.match(/\\d+/)[0],an=SK7[k].an;s.r=UR[k][0];s.bk=UR[k][1];if(!s.bk)delete s.bk;s.h=an==='gzl'?Math.round(UH[T]*.72):UH[T];s.t='zone';for(const q of['fz','shake','spd','pierce','wide','dist','chain'])delete s[q];if(s.mh){s.hits=(s.hits||1)*s.mh;delete s.mh}if(!s.hits||s.hits<5){s.m=+(s.m*(s.hits||1)/5).toFixed(5);s.hits=5}if(an==='gzt'){const c=1;s.m=+(s.m*c/s.cd).toFixed(5);s.cd=c;s.n=1}else if(s.n<9||!s.n)s.n=9+T;KYD[k]=TM[an]-.06}
 for(const[k,r]of[['omo4e',565],['omo5e',590],['omo6c',610],['omo7c',632],['omo8c',655],['omo9c',680],['omo10c',735]]){const s=SK[k];s.r=r;if(s.bk||s.t==='zone')s.bk=r;s.h=Math.max(s.h,440)}
 const done=new Set();for(const j of lineage('omo10').slice(2)){const b=JOBS[j].basic;if(done.has(b))continue;done.add(b);b.t='melee';b.r=230;b.h=110;b.n=2;b.hits=(b.hits||1)*(b.mh||1);for(const q of['mh','spd','pierce','wide'])delete b[q];b.id=b.fxid='b_omo'}}
let selSlot=0;""")
R("btAct(id);mjAct(id);\n","btAct(id);mjAct(id);omAct(id,s);\n")
R("/* ===== v240 操機士：大きなロボに乗る ===== */",F('blade284.js')+"/* ===== v240 操機士：大きなロボに乗る ===== */")
R("mjDraw(),btDraw(P),btSv||","mjDraw(),omDraw(),btDraw(P),btSv||")
R("drawChibi(P.x,P.y,P.dir,P.pose,P.walkT,myLook(),","drawChibi(P.x,P.y-omF(P),P.dir,omPo(P,P.pose),P.walkT,myLook(),")
R("tsDraw(o,0,0),btDraw(o),btSv||","tsDraw(o,0,0),omFoot(o),btDraw(o),btSv||")
R("drawChibi(o.x,o.y,o.dir,o.pose,o.walkT,lookOf(o.job,o.look,o.ev),1,'ch_'+o.job)})),tsDraw(o,0,1)","drawChibi(o.x,o.y-omF(o),o.dir,omPo(o,o.pose),o.walkT,lookOf(o.job,o.look,o.ev),1,'ch_'+o.job)})),tsDraw(o,0,1)")
R("let selSlot=0;",F('omofx284.js')+"let selSlot=0;")

# ===== v285 クエストの作り直し：物語12章・今日の依頼・地図の調べもの・道しるべ =====
R("let selSlot=0;",F('story285.js')+F('quest285.js')+F('questui285.js')+"let selSlot=0;")
R("function renderQuest(){\n","function renderQuest(){return qwWin();\n")
R("function renderQal(){\n","function renderQal(){return qwAl();\n")
R("function talk(n){\n","function talk(n){\n if(qwTalk(n))return;\n")
R("function npcQuestMark(id){","function npcQuestMark(id){if(!TRIAL&&P){const b=qsB();if(b&&b.t&&P.lv>=qsLv()&&qsN(b)===id&&(!b.at||b.at===mapId))return'*'}")
R("if(q==='?')bulb(n.x,n.y-112,1);else if(q==='!'","if(q==='*')qMk(n.x,n.y-118);else if(q==='?')bulb(n.x,n.y-112,1);else if(q==='!'")
R("function questKill(type){\n","function questKill(type,m){\n qwKill(type,m);\n")
R("gainExp(Math.max(1,Math.round(m.d.exp*k*pb)));\n questKill(m.type);","gainExp(Math.max(1,Math.round(m.d.exp*k*pb)));\n questKill(m.type,m);if(m.d.qe)qwElite(m);")
R(" questAuto();renderQal();"," questAuto();qwAuto();renderQal();")
R("updatePlayer(dt);updatePet(dt);updateMobs(dt);","updatePlayer(dt);qwTick();updatePet(dt);updateMobs(dt);")
R("mobs.forEach(drawMob);\n  let cnt=1;","mobs.forEach(drawMob);qDraw();\n  let cnt=1;")
R("cx.scale(sc,sc);\n cx.scale(m.dir>0?-1:1,1);","cx.scale(sc,sc);if(d.qe)cx.scale(1.65,1.65);\n cx.scale(m.dir>0?-1:1,1);")
R("<b>クエストアラーム</b>","<b>クエスト</b>")
R("function wmQuest(){const q={};","function wmQuest(){const q={};{const b=qsB();if(b&&!b.end&&P.lv>=qsLv()){const t=qTgtS();if(t)for(const m of t.m)if(WMN[m])(q[m]=q[m]||[]).push('物語')}for(const x of qDly().L)if(!x.d){const m=x.k==='boss'?BROOMS[x.m].exit[0]:x.m;if(WMN[m])(q[m]=q[m]||[]).push('依頼：'+qdName(x))}}")

# ===== v286 ボス戦の強さをそろえる・遠灯師の移動を短く =====
R("let selSlot=0;",F('bal286.js')+"let selSlot=0;")
R("let v=m.d.boss?T.bo:T.hu;","let v=(m.d.boss?T.bo:T.hu)*bsX(k,m);")

# ===== v288 狩りが遅い4職業の範囲を少し広げる =====
R("let selSlot=0;",F('rng288.js')+"let selSlot=0;")

# ===== v290 お金・強化石・狩場ボスのバランス =====
R("let selSlot=0;",F('bal290.js')+"let selSlot=0;")
