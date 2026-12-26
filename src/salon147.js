/* ===== v147 美容室だけの髪型・髪の色・顔。作成画面には出さない（ここより前が最初から選べる分） ===== */
const HAIR0=HAIRS.length,HST0=HSTYLES.length,FACE0=FACES.length;
HAIRS.push('#ffffff','#1a1a3a','#8a1c34','#ff5a4a','#ff9a3a','#ffd84a','#8ad84a','#2a9a5a','#2ac0c0','#5ab8ff','#6a4ae0','#c04ae0','#ff5aa8','#ffc8dc',
 '#f4a8d0#8ab8ff','#ffe08a#ff7aa8','#6a5ae0#5ae0e0','#2a2a48#e04a6a','#e8f4ff#5aa8ff','#ff9a5a#b03a8a','#a8f0d0#a890ff','#3a2a5a#c88aff');
HSTYLES.push('姫カットロング','縦ロールツイン','三つ編みおさげ','サイドポニー','ぱっつん丸ボブ','片目かくれ','オールバック','ねこみみヘア','ハイツインロング','おだんごウェーブ');
FACES.push('ハートの瞳','星の瞳','オッドアイ','ウインク','ジト目','うるうる目','泣きぼくろ','照れ顔');
/* 2色の髪は「#根元#毛先」と書く */
const hairBg=c=>c.length>7?`linear-gradient(${c.slice(0,7)} 35%,${c.slice(7)})`:c;
