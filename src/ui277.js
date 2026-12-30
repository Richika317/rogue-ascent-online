/* ===== v277 画面の比率を 16:9・4:3 にした時：右下のボタンやスロットが黒い所にはみ出さないように、まん中の画面の中に入れる ===== */
{const s=document.createElement('style');s.textContent=`#stage.nar{transform:translateZ(0)}#stage.nar.nar2 #stbox{bottom:98px!important;left:max(50%,526px)!important;transform:translateX(-50%)!important;width:300px!important}`;document.body.append(s);
 const go=()=>{const e=$('stage'),w=e.clientWidth,n=w<innerWidth-2||e.clientHeight<innerHeight-2;e.classList.toggle('nar',n);e.classList.toggle('nar2',n&&w<1190&&!document.body.classList.contains('tch'))};
 const OA=applyOpt;applyOpt=function(){OA();go()};addEventListener('resize',()=>setTimeout(go,0));go()}
