/* ===== アイテムの絵（64×64のSVG。全部オリジナル） ===== */
const ICO=(()=>{
const O='#2a2136';
const sh=(h,a)=>{const n=parseInt(h.slice(1),16);return'#'+[16,8,0].map(s=>{const v=n>>s&255;return Math.max(0,Math.min(255,Math.round(a>0?v+(255-v)*a:v*(1+a)))).toString(16).padStart(2,'0')}).join('')};
const p=(d,f,x='')=>`<path d="${d}" fill="${f}" ${x}/>`;
const l=(d,c,w=3,x='')=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" ${x}/>`;
const ol=(d,c,w=4)=>l(d,O,w+4.5)+l(d,c,w);           // ふち付きの線
const hi=(d,w=2.5,o=.65)=>l(d,'#fff',w,`opacity="${o}"`);
const c=(x,y,r,f,s='')=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${f}" ${s}/>`;
const el=(x,y,a,b,f,s='')=>`<ellipse cx="${x}" cy="${y}" rx="${a}" ry="${b}" fill="${f}" ${s}/>`;
const N='stroke="none"';
const rot=(a,s,x=32,y=32)=>`<g transform="rotate(${a} ${x} ${y})">${s}</g>`;
const mv=(x,y,k,s)=>`<g transform="translate(${x} ${y}) scale(${k})">${s}</g>`;
const spark=(x,y,r,f='#fff')=>p(`M${x} ${y-r}L${x+r*.28} ${y-r*.28}L${x+r} ${y}L${x+r*.28} ${y+r*.28}L${x} ${y+r}L${x-r*.28} ${y+r*.28}L${x-r} ${y}L${x-r*.28} ${y-r*.28}Z`,f,N);
const star=(x,y,r,f,s='')=>{let d='';for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,q=i%2?r*.45:r;d+=(i?'L':'M')+(x+Math.cos(a)*q).toFixed(1)+' '+(y+Math.sin(a)*q).toFixed(1)}return p(d+'Z',f,s)};
const jewel=(x,y,r,f)=>p(`M${x} ${y-r}L${x+r*.8} ${y}L${x} ${y+r}L${x-r*.8} ${y}Z`,f,'stroke-width="2"')+p(`M${x} ${y-r*.6}L${x-r*.45} ${y}L${x} ${y}Z`,'#fff',N+' opacity=".6"');
/* 9段階：m=本体 t=ふち飾り g=宝石 h=持ち手・革 */
const T=[
 {m:'#b98a58',t:'#8a6038',g:'#d8c8a0',h:'#7a5232'},{m:'#a4abb8',t:'#737b8c',g:'#c8d0dc',h:'#6a4a36'},{m:'#c9d8ea',t:'#5f83b4',g:'#4a9aff',h:'#3e4c70'},
 {m:'#7cc070',t:'#b98a48',g:'#c8f070',h:'#5a4228'},{m:'#eef3fa',t:'#a8b6cc',g:'#8ae0f0',h:'#54688a'},{m:'#4f7ce0',t:'#a9d2ff',g:'#8af0ff',h:'#26366e'},
 {m:'#ffcb3a',t:'#c8791e',g:'#ff5a5a',h:'#7a2a2a'},{m:'#fff4dc',t:'#f0b838',g:'#ff8ad0',h:'#b04a7a'},{m:'#8450d8',t:'#ffd85a',g:'#ff6af0',h:'#33206a'}];
/* ===== 武器（右上に向けて構えた形。まっすぐ描いて45度回す） ===== */
const W={
 sword(t,n){const b=n<2?'M27 40V12L32 4L37 12V40Z':n<5?'M26 40V14L32 2L38 14V40Z':'M25 40L27 26L23 18L32 0L41 18L37 26L39 40Z';
  return p(b,t.m)+l(n<5?'M32 12V38':'M32 9V38',sh(t.m,-.25),2)+hi(n<5?'M29.5 15V37':'M29 18L30 37')+ol('M32 46V56',t.h,4)
  +(n<2?p('M20 39H44V45H20Z',t.t):n<5?p('M17 37Q32 43 47 37L45 46Q32 47 19 46Z',t.t):p('M12 33Q22 40 32 38Q42 40 52 33Q50 46 32 47Q14 46 12 33Z',t.t))+c(32,59,3.6,t.t)+(n>1?jewel(32,42.5,4.5,t.g):'')},
 dagger(t,n){return p(n<3?'M27 36V18L32 10L37 18V36Z':n<6?'M26 36L25 20Q27 12 36 6Q40 22 38 36Z':'M26 36L22 24L27 22L25 14Q30 6 40 3Q43 22 38 36Z',t.m)+hi(n<3?'M30 19V34':'M31 18Q30 26 31 34')+ol('M32 42V53',t.h,5)+l('M29.5 45H34.5M29.5 49H34.5',sh(t.h,.35),1.6)+p(n<3?'M21 35H43V41H21Z':'M18 40Q19 33 25 35H39Q45 33 46 40L39 42H25Z',t.t)+c(32,56,4,n>1?t.g:t.t)},
 spear(t,n){return ol('M32 20V63',t.h,3.6)+l('M32 30V34M32 48V52',t.t,4.2)+(n<3?p('M32 1L39 14L32 23L25 14Z',t.m):n<6?p('M32 -2L40 13L36 23H28L24 13Z',t.m)+p('M28 21L19 16L22 26L28 27Z',t.t)+p('M36 21L45 16L42 26L36 27Z',t.t):p('M32 -4L39 10L37 23H27L25 10Z',t.m)+p('M27 24Q15 22 15 8Q22 14 28 16Z',t.t)+p('M37 24Q49 22 49 8Q42 14 36 16Z',t.t))+hi('M30 8V19',2.2)+p('M27 23H37V28H27Z',t.t)+(n>1?c(32,25.5,2.6,t.g,'stroke-width="1.6"'):'')},
 staff(t,n){return ol('M32 22V63',t.h,4.4)+(n<2?ol('M32 24Q20 20 22 11Q25 3 34 5Q42 8 38 15Q35 18 32 15',t.m,4)
   :n<5?p('M32 27Q17 24 19 7Q23 16 28 18H36Q41 16 45 7Q47 24 32 27Z',t.m)+c(32,10,7,t.g)+hi('M28.5 9Q29 6 32 5.5',2.2,.9)
   :p('M32 28Q12 25 12 4Q19 9 24 19Q28 21 32 21Q36 21 40 19Q45 9 52 4Q52 25 32 28Z',t.m)+p('M32 -3L40 8L32 19L24 8Z',t.g)+p('M32 1L28 8H32Z','#fff',N+' opacity=".75"'))+p('M27 27H37V32H27Z',t.t)+l('M32 58V63',t.t,4.6)},
 rod(t,n){return ol('M32 28V58',t.h,4.6)+c(32,59,3.6,t.t)+(n<2?c(32,17,10,t.m)+hi('M26 16Q27 10 33 10')
   :n<5?star(32,16,15,t.m)+c(32,17,5,t.g,'stroke-width="2"')
   :p('M30 24Q8 26 5 9Q14 12 20 11Q14 7 13 2Q24 4 30 13Z',t.t)+p('M34 24Q56 26 59 9Q50 12 44 11Q50 7 51 2Q40 4 34 13Z',t.t)+c(32,15,10,t.m)+star(32,15,7,t.g,'stroke-width="1.8"'))+p('M26 27H38V32H26Z',t.t)},
 hammer(t,n){return ol('M32 24V62',t.h,5)+l('M32 52V58',t.t,5.4)+(n<3?p('M12 7H52V25H12Z',t.m)+p('M12 7H19V25H12ZM45 7H52V25H45Z',t.t)
   :n<6?p('M8 4H20L24 8H40L44 4H56V28H44L40 24H24L20 28H8Z',t.m)+p('M8 4H15V28H8ZM49 4H56V28H49Z',t.t)
   :p('M20 6L4 0L9 16L4 31L20 26H44L60 31L55 16L60 0L44 6Z',t.m)+p('M26 6H38V26H26Z',t.t))+hi(n<3?'M22 11H42':n<6?'M25 12H39':'M12 6L20 10',2.6)+(n>1?jewel(32,16,6,t.g):'')},
 bow(t,n){const b=n<3?'M30 4Q56 14 54 32Q56 50 30 60':n<6?'M26 6Q36 2 44 12Q50 22 46 32Q50 42 44 52Q36 62 26 58':'M20 8Q36 -4 46 10Q54 20 45 32Q54 44 46 54Q36 68 20 56';
  const s=n<3?'M30 4L30 60':n<6?'M26 6V58':'M20 8V56';return l(s,O,3.6)+l(s,'#fff',1.6)+ol(b,t.m,n<3?4.5:6)+l(b,sh(t.m,.45),1.6)+ol('M8 32H46',t.h,2.4)+p('M58 32L46 26V38Z',t.t)+p('M6 27L14 32L6 37L2 32Z',t.g)+ol(n<3?'M53 27V37':'M46 27V37',t.t,5)},
 fist(t,n){return p('M16 30Q14 14 24 13Q28 8 34 11Q40 8 44 13Q52 13 51 24V34Q51 44 44 46H22Q17 42 16 30Z',t.m)+l('M26 14V27M34 12V27M43 14V27',sh(t.m,-.35),2.4)+p('M15 28Q8 30 11 38Q15 43 28 40V33Q20 34 15 28Z',sh(t.m,.15))+p('M20 45H47L50 58H18Z',t.h)+l('M19.5 51.5H48.5',t.t,3.4)
   +(n<2?'':n<5?c(24,19,3,t.t,'stroke-width="2"')+c(33,18,3,t.t,'stroke-width="2"')+c(43,19,3,t.t,'stroke-width="2"'):p('M20 15L20 0L28 12ZM30 11L34 -4L39 11ZM42 13L51 0L50 17Z',t.t))+(n>1?jewel(38,38,5,t.g):'')}
};
/* ===== 防具・アクセサリー ===== */
const A={
 sub(t,n){const d=n<2?'M32 6A26 26 0 1 1 31.9 6Z':n<5?'M10 11Q22 12 32 5Q42 12 54 11V31Q53 50 32 60Q11 50 10 31Z':'M32 2L42 9L57 8L54 24Q60 34 50 44L32 62L14 44Q4 34 10 24L7 8L22 9Z';
  return p(d,t.t)+mv(32,32,.74,`<g transform="translate(-32 -32)">${p(d,t.m)}</g>`)+(n<2?c(32,32,7,t.t)+hi('M18 27Q22 17 32 15'):n<5?l('M32 14V50M17 28H47',t.t,4)+jewel(32,28,8,t.g):star(32,29,14,t.t)+jewel(32,30,7,t.g))+(n>=2?hi('M17 20V31Q18 38 22 43',2.5,.5):'')},
 head(t,n){return n<1?p('M12 40Q12 14 32 13Q52 14 52 40Z',t.m)+p('M4 40Q32 32 60 40Q58 50 32 50Q6 50 4 40Z',t.t)+l('M14 36Q32 30 50 36',t.h,3.5)+hi('M19 30Q21 20 30 18')
  :n<3?p('M11 40Q10 10 32 9Q54 10 53 40V52H42V38H22V52H11Z',t.m)+p('M29 6H35V38H29Z',t.t)+p('M11 34H53V40H11Z',t.t)+hi('M17 31Q17 19 25 15')
  :n==3||n==5?p('M34 3Q48 8 43 24L54 42H10L21 24Q22 9 34 3Z',t.m)+p('M4 43Q32 34 60 43Q58 54 32 54Q6 54 4 43Z',t.t)+l('M18 33Q32 28 47 33',t.g,4)+hi('M25 25Q26 15 32 10')+(n==3?p('M44 32Q54 20 60 22Q58 34 46 36Z','#8ad060'):star(47,28,7,t.g,'stroke-width="2"'))
  :n<6?p('M12 40Q10 12 32 11Q54 12 52 40L46 54L40 42H24L18 54Z',t.m)+p('M14 28Q2 24 3 8Q12 16 20 17ZM50 28Q62 24 61 8Q52 16 44 17Z',t.t)+p('M12 36H52V41H12Z',t.t)+jewel(32,26,7,t.g)+hi('M19 28Q20 20 26 17')
  :p('M8 50L5 16L19 28L32 7L45 28L59 16L56 50Z',t.m)+p('M8 46H56V56H8Z',t.t)+c(5,15,4,t.g,'stroke-width="2"')+c(59,15,4,t.g,'stroke-width="2"')+c(32,7,4.5,t.g,'stroke-width="2"')+jewel(32,37,8,t.g)+hi('M13 42L11 28')},
 face(t,n){return n<3?p('M6 24Q32 16 58 24Q59 42 48 45Q38 46 32 37Q26 46 16 45Q5 42 6 24Z',t.m)+p('M14 30Q22 26 27 33Q20 39 14 30ZM50 30Q42 26 37 33Q44 39 50 30Z',O)+hi('M12 26Q20 23 28 23')
  :n<6?p('M10 26Q32 18 54 26V38Q46 56 32 56Q18 56 10 38Z',t.m)+l('M10 27L3 20M54 27L61 20',O,3)+l('M23 40H41M25 46H39',t.t,3)+p('M10 26Q32 18 54 26V31Q32 24 10 31Z',t.t)+hi('M16 35Q18 43 23 48')
  :p('M4 12Q18 18 32 14Q46 18 60 12Q62 34 50 41Q40 44 32 36Q24 44 14 41Q2 34 4 12Z',t.m)+p('M13 27Q22 22 28 31Q19 37 13 27ZM51 27Q42 22 36 31Q45 37 51 27Z',O)+jewel(32,17,6,t.g)+l('M18 44Q18 54 22 58M46 44Q46 54 42 58',t.t,3)},
 eye(t,n){return n<3?ol('M27 32Q32 27 37 32',t.t,3)+ol('M9 31L4 25M55 31L60 25',t.t,3)+c(18,34,11,sh(t.g,.4),`stroke="${O}" stroke-width="7"`)+c(18,34,11,'none',`stroke="${t.m}" stroke-width="3.5"`)+c(46,34,11,sh(t.g,.4),`stroke="${O}" stroke-width="7"`)+c(46,34,11,'none',`stroke="${t.m}" stroke-width="3.5"`)+hi('M12 33Q13 28 18 27M40 33Q41 28 46 27',2.4,.9)
  :n<6?p('M4 24H60V32Q58 46 44 46Q36 46 32 38Q28 46 20 46Q6 46 4 32Z',t.m)+p('M10 29H27Q27 40 20 40Q11 40 10 29ZM37 29H54Q53 40 44 40Q37 40 37 29Z',t.g)+hi('M14 32L20 32M41 32L47 32',2.4,.9)
  :ol('M30 30Q12 32 5 20',t.t,3.4)+c(38,34,16,t.m)+c(38,34,10,t.g)+hi('M31 33Q32 27 38 26',3,.9)+ol('M46 48Q50 56 44 61',t.t,2.4)+star(12,40,6,t.t,'stroke-width="2"')},
 ear(t,n){const e=(x,y)=>ol(`M${x} ${y}q-7 -10 0 -12q7 2 0 12`,t.t,2.4)+(n<2?c(x,y+11,8,t.m)+hi(`M${x-4} ${y+10}q1 -4 4 -4`,2.2,.8):n<5?p(`M${x} ${y+1}q12 16 0 24q-12 -8 0 -24Z`,t.g)+c(x,y+1,3.5,t.m,'stroke-width="2"')+hi(`M${x-3} ${y+16}q0 -4 3 -8`,2,.9):star(x,y+9,10,t.m)+p(`M${x} ${y+17}l5 8l-5 8l-5 -8Z`,t.g));return e(19,20)+e(45,n<5?26:22)},
 body(t,n){const base='M20 8L6 18L11 32L18 29V57H46V29L53 32L58 18L44 8Q32 18 20 8Z';
  return n<1?p(base,t.m)+p('M20 8Q32 18 44 8L40 7Q32 12 24 7Z',t.h)+l('M18 42H46',t.h,5)+l('M32 15V38',t.t,2.4)+hi('M23 20V36')
  :n<3?p(base,t.m)+p('M6 18L20 8L24 13L18 29L11 32Z',t.t)+p('M58 18L44 8L40 13L46 29L53 32Z',t.t)+l('M18 37H46M18 46H46M32 15V57',sh(t.m,-.3),2.4)+hi('M24 20V33')+(n>1?jewel(32,24,5,t.g):'')
  :n==3||n==5?p('M22 6L6 24L13 34L20 28L12 60H52L44 28L51 34L58 24L42 6Q32 14 22 6Z',t.m)+p('M27 11L32 30L37 11L42 6L36 34L38 60H26L28 34L22 6Z',t.t)+l('M19 36H45',t.g,4)+hi('M20 40L17 55')
  :p('M18 8L2 14Q2 28 12 32L18 28V44L14 58H50L46 44V28L52 32Q62 28 62 14L46 8Q32 18 18 8Z',t.m)+p('M18 8L2 14Q2 26 10 28Q20 22 18 8ZM46 8L62 14Q62 26 54 28Q44 22 46 8Z',t.t)+l('M18 44H46',t.t,4.5)+l('M23 44L21 57M32 46V57M41 44L43 57',sh(t.m,-.25),2.2)+jewel(32,27,7,t.g)+hi('M23 21V38')+(n>5?p('M20 24Q26 32 32 34Q38 32 44 24L42 36Q32 42 22 36Z',t.t)+jewel(32,29,7,t.g):'')},
 bottom(t,n){return n==3||n==5||n==8?p('M18 8H46L58 54Q48 60 40 54Q32 62 24 54Q16 60 6 54Z',t.m)+p('M17 6H47V15H17Z',t.t)+l('M26 16L21 52M38 16L43 52M32 16V54',sh(t.m,-.25),2.4)+jewel(32,11,5,t.g)+hi('M20 20L13 48')
  :p('M16 7H48L53 57H36L32 27L28 57H11Z',t.m)+p('M15 5H49V14H15Z',t.t)+hi('M20 20L17 50')+(n<2?l('M13 50H28M36 50H51',t.h,3):p('M14 32H28L27 42H14ZM36 32H50V42H37Z',t.t)+l('M12 53H28M36 53H52',t.t,3.4))+(n>1?jewel(32,10,4.5,t.g):'')},
 shoes(t,n){const b=(x,y)=>`<g transform="translate(${x} ${y})">${n<1?p('M8 8H22V22Q34 23 36 34H6Z',t.m)+p('M4 33H38V38H4Z',t.h)+hi('M12 12V24'):n<4?p('M6 2H22V20Q35 22 37 33H5Z',t.m)+p('M4 0H24V8H4Z',t.t)+p('M3 32H39V38H3Z',t.h)+hi('M10 12V26'):p('M6 2H22V20Q36 21 40 33H5Z',t.m)+p('M4 0H24V8H4Z',t.t)+p('M3 32H42V38H3Z',t.h)+p('M9 12Q-4 10 -7 0Q-9 16 0 20Q2 24 10 22Z',n>5?'#ffffff':t.t)+jewel(15,15,4.5,t.g)}</g>`;return b(20,3)+b(8+(n>3?2:0),22)},
 glove(t,n){return p('M19 36Q15 14 20 11Q24 9 26 15Q26 5 31 5Q35 5 35 14Q38 6 42 9Q46 12 43 24Q48 18 52 21Q55 25 47 35L43 42H21Z',t.m)+l('M27 15V25M35 14V25',sh(t.m,-.3),2.2)+hi('M23 24V34')+(n<2?p('M19 40H45V50H19Z',t.h)+l('M20 45H44',t.t,2.4):p('M20 39H44L51 60H13Z',t.t)+l('M18.5 46H45.5',t.m,3)+jewel(32,53,5,t.g))+(n>4?p('M20 46L6 40L14 56ZM44 46L58 40L50 56Z',t.m):'')},
 cape(t,n){return p(n<3?'M20 10H44L52 54Q42 50 32 56Q22 50 12 54Z':n<6?'M18 10H46L58 50L48 48L44 59L32 52L20 59L16 48L6 50Z':'M18 12H46Q50 30 62 40L52 42L54 54L42 50L32 63L22 50L10 54L12 42L2 40Q14 30 18 12Z',t.m)+l('M25 18L20 47M32 18V49M39 18L44 47',sh(t.m,-.28),2.4)+hi('M21 20L16 42',2.4,.5)+p('M16 6Q32 14 48 6L46 16Q32 22 18 16Z',t.t)+(n<2?c(32,14,4,t.g):jewel(32,14,6,t.g))},
 shoulder(t,n){const one=p('M4 45Q3 53 7 57Q17 51 28 55Q30 49 28 42Z',sh(t.m,-.28))+p('M3 36Q2 44 5 49Q17 43 30 47Q31 40 29 34Z',sh(t.m,-.12))+p('M2 39Q0 16 20 13Q30 13 30 24V38Q16 33 2 39Z',t.m)+l('M4 34Q16 28 29 33',t.t,3.2)+hi('M7 28Q9 20 17 17')
   +(n>3?p('M6 22L1 6L15 15Z',t.t):'')+(n<2?c(19,23,3,t.t,'stroke-width="2"'):n<6?jewel(19,23,5.5,t.g):star(19,23,8,t.t,'stroke-width="2"')+jewel(19,23,4,t.g,''));
  return ol('M24 22Q32 32 40 22',t.h,3.4)+one+`<g transform="translate(64 0) scale(-1 1)">${one}</g>`},
 belt(t,n){return p('M3 24Q32 34 61 24V40Q32 50 3 40Z',t.m)+l('M5 28Q32 38 59 28M5 37Q32 47 59 37',sh(t.m,-.3),1.8,'stroke-dasharray="4 3"')+(n<2?p('M22 25H42V47H22Z',t.t)+p('M27 30H37V42H27Z',t.h)+l('M32 36H42',t.g,3):n<6?p('M32 18L48 36L32 54L16 36Z',t.t)+jewel(32,36,10,t.g):star(32,37,21,t.t)+c(32,38,8,t.g)+hi('M28 37Q29 33 32 33',2.2,.9))},
 ring(t,n){return `<circle cx="32" cy="40" r="17" fill="none" stroke="${O}" stroke-width="11"/><circle cx="32" cy="40" r="17" fill="none" stroke="${t.m}" stroke-width="6.5"/>`+hi('M17 40Q18 30 25 27',2.2)+(n<2?c(32,20,6,t.g):n<5?p('M32 4L43 13L38 25H26L21 13Z',t.g)+l('M21 13H43M32 5V24',sh(t.g,-.25),1.5)+hi('M26 12L31 8',2.2,.9):p('M20 24L8 14L22 13ZM44 24L56 14L42 13Z',t.t)+p('M32 0L45 12L32 28L19 12Z',t.g)+hi('M25 11L31 5',2.6,.9))},
 neck(t,n){return ol('M10 5Q12 36 32 38Q52 36 54 5',t.t,3)+l('M10 5Q12 36 32 38Q52 36 54 5','#fff',1.4,'stroke-dasharray="2 5" opacity=".7"')+(n<2?c(32,45,10,t.m)+c(32,45,4.5,t.g,'stroke-width="2"'):n<5?p('M32 32Q48 48 40 56Q32 63 24 56Q16 48 32 32Z',t.g)+p('M25 34H39L36 40H28Z',t.m)+hi('M26 50Q27 45 31 41',2.4,.9):p('M32 40Q14 48 8 34Q18 38 26 32ZM32 40Q50 48 56 34Q46 38 38 32Z',t.m)+star(32,45,15,t.m)+jewel(32,46,7,t.g))}
};
/* 職業専用の形（L：warrior・mage・archer・thief） */
const J={
 mage:{head:(t,n)=>p('M37 1Q50 5 45 14L41 13L53 41H11L24 18Q28 5 37 1Z',t.m)+p('M3 43Q32 33 61 43Q59 55 32 55Q5 55 3 43Z',t.t)+l('M16 34Q32 28 50 34',t.g,4.5)+star(33,31,7,t.g,'stroke-width="2"')+hi('M26 24Q28 13 34 7'),
  body:(t,n)=>p('M22 6L4 30L12 40L20 32L9 61H55L44 32L52 40L60 30L42 6Q32 14 22 6Z',t.m)+p('M26 9L32 26L38 9L43 7L37 34L41 61H23L27 34L21 7Z',t.t)+p('M4 30L12 40L15 35L8 26ZM60 30L52 40L49 35L56 26Z',t.g)+l('M18 37H46',t.h,4)+star(32,37,6,t.g,'stroke-width="2"')+hi('M18 42L14 55'),
  bottom:(t,n)=>p('M19 6H45L60 58Q46 52 40 60Q32 52 24 60Q18 52 4 58Z',t.m)+p('M18 4H46V13H18Z',t.t)+l('M27 15L18 52M37 15L46 52',sh(t.m,-.25),2.4)+star(32,34,8,t.g,'stroke-width="2"')+hi('M21 19L13 46'),
  sub:(t,n)=>p('M8 12Q20 6 32 13Q44 6 56 12V54Q44 48 32 55Q20 48 8 54Z',t.m)+p('M13 16Q22 12 30 17V48Q22 44 13 47ZM51 16Q42 12 34 17V48Q42 44 51 47Z','#fff8e4')+l('M17 23L26 25M17 30L26 32M17 37L26 39',sh(t.m,-.2),2)+star(42,30,7,t.g,'stroke-width="2"')+l('M32 13V55',t.t,3.5)},
 archer:{head:(t,n)=>p('M12 40Q10 18 26 12Q44 8 53 40Z',t.m)+p('M2 41Q24 30 62 38Q58 50 32 50Q8 50 2 41Z',t.t)+l('M14 35Q32 28 51 34',t.h,4)+p('M42 32Q40 12 58 1Q64 18 50 33Z',t.g)+l('M46 31Q49 18 57 6',sh(t.g,-.35),2)+hi('M19 30Q21 20 28 17'),
  body:(t,n)=>p('M20 8L6 18L11 32L18 29V58H46V29L53 32L58 18L44 8Q32 18 20 8Z',t.m)+p('M20 8L28 13L26 58H18V29L14 14ZM44 8L36 13L38 58H46V29L50 14Z',t.h)+l('M19 14L46 44',t.t,5)+l('M18 46H46',t.t,4)+jewel(32,46,5,t.g)+p('M44 7Q52 2 58 6Q54 13 46 13Z',t.g)+hi('M32 19V25'),
  bottom:(t,n)=>p('M16 7H48L51 57H37L32 29L27 57H13Z',t.m)+p('M15 5H49V14H15Z',t.t)+p('M13 40H29L27 57H12ZM35 40H51L52 57H37Z',t.h)+l('M13 46H28M36 46H51',t.t,2.4)+p('M40 16H50V28H41Z',t.t)+hi('M21 19L19 36'),
  sub:(t,n)=>`<g transform="rotate(18 32 32)">`+[[22,2],[31,-3],[40,3]].map(a=>l(`M${a[0]} ${a[1]+4}V30`,t.h,3)+p(`M${a[0]} ${a[1]+14}L${a[0]-5} ${a[1]+8}V${a[1]-2}L${a[0]} ${a[1]+4}L${a[0]+5} ${a[1]-2}V${a[1]+8}Z`,t.g,'stroke-width="2"')).join('')+p('M16 20H46L42 60H20Z',t.m)+p('M15 19H47V27H15ZM19 48H44L43 55H20Z',t.t)+jewel(31,38,6,t.g)+'</g>'},
 thief:{head:(t,n,ch)=>p('M11 52Q6 8 32 6Q58 8 53 52Q46 46 32 46Q18 46 11 52Z',t.m)+(ch?'':p('M17 38Q17 20 32 19Q47 20 47 38Q40 32 32 32Q24 32 17 38Z',O))+p('M10 33Q32 24 54 33V41Q32 32 10 41Z',t.t)+jewel(32,31,6,t.g)+p('M52 36L64 42L60 48L63 56L50 46Z',t.t)+hi('M17 24Q20 13 29 11'),
  body:(t,n)=>p('M20 8L6 18L11 32L18 29V58H46V29L53 32L58 18L44 8Q32 14 20 8Z',t.m)+p('M20 8L24 7L42 38H46V44L20 10ZM44 8L40 7L18 38V46L46 12Z',t.t)+p('M17 38H47V46H17Z',t.h)+p('M40 44L50 60L42 57L38 46Z',t.g)+l('M9 22L15 26M55 22L49 26',t.g,3)+hi('M22 26V34'),
  bottom:(t,n)=>p('M16 7H48L55 38L46 57H37L32 28L27 57H18L9 38Z',t.m)+p('M15 5H49V14H15Z',t.h)+l('M17 44L28 47M17 51L27 54M47 44L36 47M47 51L37 54',t.t,3)+p('M40 12L54 26L45 25L38 14Z',t.g)+hi('M20 20L15 35'),
  sub:(t,n)=>[45,-45].map(a=>`<g transform="rotate(${a} 32 32)">`+p('M32 -4L41 19L32 30L23 19Z',t.m)+p('M28 28H36V46H28Z',t.h)+c(32,53,6,'none',`stroke="${O}" stroke-width="7"`)+c(32,53,6,'none',`stroke="${t.t}" stroke-width="3.4"`)+hi('M32 3L28 18')+'</g>').join('')+jewel(32,32,6,t.g)}
};
J.warrior={head:(t,n)=>A.head(t,n<4?2:n<6?4:6)+p('M32 0Q46 2 50 14Q40 9 32 14Q24 9 14 14Q18 2 32 0Z',t.g),body:(t,n)=>A.body(t,n<3?2:n<6?4:6)+p('M18 40H46V47H18Z',t.g),bottom:(t,n)=>A.bottom(t,4),sub:(t,n)=>A.sub(t,n<3?3:n<6?4:7)};
const EMB={warrior:['#c84a3a',l('M8 0L-1 9M-4 4L2 10','#fff',3)],mage:['#5a6ae0',star(3,4,6,'#fff',N)],archer:['#3a9a5a',l('M-3 10L8 -1M8 -1H2M8 -1V5','#fff',2.8)],thief:['#6a4a9a',p('M6 -3Q-4 0 0 8Q4 12 9 8Q1 6 6 -3Z','#fff',N)]};
function eqJ(cls,slot,w,lv){const L=lineOf(cls),n=tierOf(lv),t=T[n];let s;if(J[L][slot]){s=mv(32,32,.96,`<g transform="translate(-32 -32)">${J[L][slot](t,n)}</g>`);if(n>=7)s+=spark(9,12,7)}else s=eq(slot,w,lv);
 const e=EMB[L],two=JOBS[cls].tier===2;return s+`<g transform="translate(${10} ${52})">`+c(1,1,two?11:9.5,two?'#ffd24a':e[0],'stroke-width="2.4"')+(two?c(1,1,7.8,e[0],N):'')+`<g transform="translate(-1.6 -2.4) scale(.82)">${e[1]}</g></g>`}
function eq(slot,w,lv){let n=0;[10,25,45,70,100,130,160,185].forEach((x,i)=>{if(lv>=x)n=i+1});const t=T[n];
 let s=slot==='wpn'?mv(n>4&&w!=='fist'&&w!=='bow'?30.5:32,n>4&&w!=='fist'&&w!=='bow'?33.5:32,(n>4?.87:n>2?.94:1)*({sword:1.27,dagger:1.12,spear:1.22,staff:1.12,rod:1.02,hammer:.96,bow:.95}[w]||.9),`<g transform="rotate(${w==='fist'?0:w==='bow'?-45:45}) translate(-32 -32)">${(W[w]||W.sword)(t,n)}</g>`):mv(32,32,.93,`<g transform="translate(-32 -32)">${(A[slot]||A.sub)(t,n)}</g>`);
 if(n>=7)s+=spark(9,12,7)+spark(56,54,6);if(n>=8)s+=spark(54,10,5,'#ffe98a');return s}
/* ===== 素材の形 ===== */
const F={
 crystal:k=>p('M8 56L4 36L14 26L24 38L22 57Z',sh(k,-.2))+p('M40 57L42 34L52 25L60 38L55 56Z',sh(k,-.1))+p('M18 58L15 24L32 4L48 24L45 58Z',k)+p('M32 4L15 24L28 27Z','#fff',N+' opacity=".55"')+l('M15 24L28 27L48 24M28 27L30 58M32 4L28 27',sh(k,-.35),1.8),
 hexgem:k=>p('M32 3L57 17V47L32 61L7 47V17Z',sh(k,-.25))+p('M32 14L47 23V41L32 50L17 41V23Z',sh(k,.25))+l('M32 3V14M57 17L47 23M57 47L47 41M32 61V50M7 47L17 41M7 17L17 23',sh(k,-.5),2)+star(32,32,10,'#ffe6a0','stroke-width="1.8"')+hi('M13 20L28 11',3),
 gaunt:k=>mv(0,0,1,A.glove({m:k,t:sh(k,-.3),g:'#ffd24a',h:'#4a3030'},5)),
 mirror:k=>ol('M32 46V60',sh(k,-.45),5)+el(32,26,21,23,'#b08ad0')+el(32,26,15,17,k)+l('M32 9L28 21L36 26L25 43M36 26L47 31M28 21L17 25',O,2.2)+hi('M21 21Q23 14 28 12',3,.9),
 horn:(k,x)=>p('M14 56Q4 22 46 5Q56 3 52 11Q32 22 36 52Q26 62 14 56Z',k)+l('M13 44Q23 48 35 43M16 32Q26 36 37 31M24 21Q32 25 41 20',sh(k,-.3),2.6)+hi('M19 42Q19 26 32 16')+(x||''),
 curl:k=>p('M8 44Q4 12 32 8Q58 8 58 32Q56 54 36 53Q22 50 24 36Q27 27 36 29Q41 32 37 37Q44 39 45 31Q42 20 32 21Q20 24 20 44Q18 56 8 44Z',k)+l('M9 32L20 36M14 19L24 27M29 9L31 21M46 13L41 24M57 29L45 31M51 47L42 37',sh(k,-.3),2.4)+hi('M14 29Q18 17 30 14',2.2),
 fang:(k,x)=>p('M16 8Q32 14 48 8Q50 38 28 59Q18 38 16 8Z',k)+p('M16 8Q32 14 48 8L47 19Q32 24 17 19Z',sh(k,-.28))+hi('M23 27Q24 38 28 47',3)+(x||''),
 antler:k=>ol('M30 60Q26 40 34 28Q42 18 38 5M31 42Q14 38 12 20M33 29Q50 28 54 12M20 34L8 34',k,6)+hi('M29 52Q29 42 34 32',2),
 nugget:k=>p('M8 40L18 18L34 9L52 20L58 40L44 55L20 56Z',k)+p('M18 18L34 9L40 24L26 32Z',sh(k,.55))+p('M26 32L40 24L58 40L44 55Z',sh(k,-.2))+l('M26 32L20 56',sh(k,-.4),2)+spark(13,14,8)+spark(54,12,5),
 rock:(k,x)=>p('M6 44L12 24L28 11L46 15L58 34L54 52L34 58L14 55Z',k)+p('M12 24L28 11L46 15L36 28L20 32Z',sh(k,.3))+p('M36 28L58 34L54 52L34 58Z',sh(k,-.2),N)+l('M20 32L18 55M36 28L34 57',sh(k,-.35),2)+(x||''),
 pebble:k=>el(32,38,24,18,k)+el(25,31,10,5,sh(k,.4),N+' transform="rotate(-18 25 31)"')+c(42,42,2.5,sh(k,-.3),N)+c(35,48,2,sh(k,-.3),N)+c(48,34,1.8,sh(k,-.3),N),
 collar:k=>`<ellipse cx="32" cy="28" rx="23" ry="17" fill="none" stroke="${O}" stroke-width="13"/><ellipse cx="32" cy="28" rx="23" ry="17" fill="none" stroke="${k}" stroke-width="8.5"/>`+[[10,24],[20,14],[44,14],[54,24],[14,37],[50,37]].map(a=>c(a[0],a[1],2.8,'#e8ecf4','stroke-width="1.6"')).join('')+c(32,52,9,'#ffd24a')+l('M28 52H36',O,2),
 plate:k=>p('M10 10L36 6L56 16L50 32L56 44L38 58L28 48L12 52L16 32Z',k)+l('M22 14L18 42M10 30L30 34M42 14L34 30L44 48',sh(k,-.4),2.2)+c(19,18,2.6,sh(k,.5),'stroke-width="1.6"')+c(45,22,2.6,sh(k,.5),'stroke-width="1.6"')+el(34,42,6,4,'#c8602a',N+' opacity=".65"')+el(25,24,4,3,'#c8602a',N+' opacity=".65"'),
 feather:(k,x)=>p('M12 57Q6 28 28 12Q42 3 56 5Q60 22 48 36L40 37L43 42Q32 53 20 50L15 60Z',k)+l('M13 59Q24 34 50 12',sh(k,-.45),2.8)+l('M23 40L20 28M30 31L30 19M27 36L40 37M36 25L49 27',sh(k,-.28),2)+hi('M18 32Q24 19 38 12',2.2)+(x||''),
 gear:k=>{let d='';for(let i=0;i<8;i++){const a=i*Math.PI/4,q=(r,b)=>(32+Math.cos(a+b)*r).toFixed(1)+' '+(32+Math.sin(a+b)*r).toFixed(1);d+=(i?'L':'M')+q(20,-.3)+'L'+q(28,-.2)+'L'+q(28,.2)+'L'+q(20,.3)}return p(d+'Z',k)+c(32,32,13,sh(k,-.2))+c(32,32,6.5,'#dfe5ee')+hi('M16 27Q19 19 26 16')},
 flamecry:k=>p('M32 2Q38 14 50 22Q62 38 50 52Q42 61 32 61Q22 61 14 52Q3 38 16 24Q20 30 24 28Q24 12 32 2Z',k)+p('M32 24L43 39L32 56L21 39Z','#ffe98a')+p('M32 24L26 39H32Z','#fff',N+' opacity=".8"'),
 shell:(k,x)=>p('M5 44Q6 12 32 10Q58 12 59 44Q32 54 5 44Z',k)+p('M32 17L44 25L41 38H23L20 25Z',sh(k,.22))+l('M32 17V10M44 25L54 24M41 38L46 48M23 38L18 48M20 25L10 24',x||sh(k,-.45),3)+p('M4 43Q32 54 60 43V50Q32 61 4 50Z',sh(k,-.35))+hi('M13 32Q16 22 23 18',2.4),
 beetle:k=>p('M32 8Q56 12 55 36Q54 58 32 59Q10 58 9 36Q8 12 32 8Z',k)+l('M32 9V59',O,2.6)+l('M12 26Q32 34 52 26',O,2.4)+hi('M16 38Q17 48 24 53M22 17Q26 14 29 14',3),
 scale:k=>p('M32 4Q56 16 54 36Q50 52 32 61Q14 52 10 36Q8 16 32 4Z',k)+l('M32 14Q46 22 44 36Q41 46 32 52Q23 46 20 36Q18 22 32 14Z',sh(k,-.3),2.6)+l('M32 24V46',sh(k,-.3),2.4)+hi('M16 33Q15 22 26 13',3),
 orb:(k,x)=>c(32,33,27,k,'opacity=".28" stroke="none"')+c(32,33,20,k)+c(32,33,12,sh(k,.5),N)+hi('M19 31Q20 21 29 18',3.4,.9)+(x||''),
 fluff:(k,x)=>p('M16 50Q2 48 6 36Q4 26 15 25Q16 12 29 14Q38 5 46 15Q58 16 56 28Q64 38 54 45Q50 55 38 51Q28 59 16 50Z',k)+l('M20 32Q26 27 30 33M36 26Q44 23 46 31M29 43Q37 39 42 45',sh(k,-.22),2.6)+(x||''),
 drop:(k,x)=>p('M32 3Q54 31 51 43Q48 60 32 60Q16 60 13 43Q10 31 32 3Z',k)+p('M20 44Q22 54 32 55Q24 48 23 38Z','#fff',N+' opacity=".7"')+el(38,28,3,6,'#fff',N+' opacity=".5"')+(x||''),
 screw:k=>rot(35,p('M16 6H48V18H16Z',k)+l('M24 12H40',O,3)+p('M25 18H39V46L32 60L25 46Z',sh(k,.2))+l('M24 26L40 22M24 34L40 30M24 42L40 38',sh(k,-.45),3)+hi('M20 9H28',2)),
 seed:(k,x)=>p('M32 6Q54 20 48 44Q42 60 32 60Q22 60 16 44Q10 20 32 6Z','#b88a5a')+p('M32 6Q42 16 40 24L32 19L24 24Q22 16 32 6Z',k)+l('M26 32Q23 43 28 52M38 32Q41 43 36 52',sh('#b88a5a',-.3),2.4)+c(32,8,5,k)+(x||''),
 starsh:k=>star(32,33,28,k)+p('M32 5L24 24L32 33Z','#fff',N+' opacity=".7"')+l('M32 33L32 6M32 33L58 25M32 33L48 56M32 33L16 56M32 33L6 25',sh(k,-.3),1.8)+spark(54,8,7),
 lantern:k=>p('M22 12Q32 -2 42 12','none')+p('M18 12H46L50 20H14Z','#6a5a7a')+p('M17 20H47V52H17Z',sh(k,.72))+p('M32 25Q44 38 38 46Q32 51 26 46Q20 38 32 25Z',k)+el(32,43,3.4,5,'#fff',N)+p('M14 51H50V59H14Z','#6a5a7a')+l('M17 20V52M47 20V52',O,2.5),
 emblem:(k,x)=>p('M10 8Q32 14 54 8V34Q50 52 32 61Q14 52 10 34Z','#e8c860')+p('M16 15Q32 19 48 15V34Q45 47 32 54Q19 47 16 34Z',k)+(x||star(32,32,12,'#fff4c0')),
 fur:(k,x)=>p('M20 6L28 12L38 6L42 14L54 12L51 22L60 28L52 34L56 46L46 45L42 57L33 50L23 59L20 48L8 50L13 38L4 31L13 24L10 12L20 15Z',k)+l('M22 22L26 29M36 20L38 28M26 38L30 45M42 34L42 42M18 33L22 39',sh(k,-.35),2.8)+(x||''),
 eyeb:k=>c(32,32,26,'#fdf4ff')+c(32,32,15,k)+el(32,32,4,12,O,N)+c(26,26,4,'#fff',N)+l('M8 28L16 30M10 40L17 37M55 26L48 29M54 41L47 37','#e05a8a',2),
 ear:k=>ol('M30 61Q30 36 40 14','#8a9a3a',3)+[[40,10,20],[31,20,-35],[46,21,60],[28,31,-35],[43,33,60],[27,42,-35],[39,44,60]].map(a=>`<ellipse cx="${a[0]}" cy="${a[1]}" rx="5" ry="9" fill="${k}" transform="rotate(${a[2]} ${a[0]} ${a[1]})"/>`).join(''),
 cloth:k=>p('M8 12L24 7L40 13L57 8L53 30L58 50L49 47L45 58L36 50L26 59L20 50L9 55L12 34Z',k)+l('M20 16Q24 32 18 46M36 18Q34 34 38 44M47 17L45 36',sh(k,-.3),2.4)+p('M36 24H48V36H36Z',sh(k,.35),'stroke-width="2" stroke-dasharray="3 2.5"'),
 spool:k=>p('M14 6H50V15H14ZM14 49H50V58H14Z','#a8743a')+p('M18 15H46Q52 32 46 49H18Q12 32 18 15Z',k)+l('M17 22L47 27M16 29L48 34M16 36L48 41M18 43L46 47',sh(k,-.28),2.2)+ol('M47 42Q60 44 57 58',k,1.8),
 helm:k=>A.head({m:k,t:sh(k,-.3),g:'#d8a040',h:'#4a3a30'},2)+p('M22 42H42V48H22Z',O,N),
 bell:k=>p('M26 4H38V12H26Z','#d84a5a')+c(32,33,22,k)+l('M10 34Q32 42 54 34',sh(k,-.35),3)+c(32,45,4,O,N)+l('M32 47V54',O,3)+hi('M17 27Q19 17 28 15',3.4,.9),
 book:k=>p('M10 8H48Q54 8 54 14V56H16Q10 56 10 50Z',k)+p('M12 48Q12 44 18 44H54V56H16Q12 55 12 48Z','#fff6e0')+p('M10 8H18V44Q12 44 10 50Z',sh(k,-.35))+l('M25 18H46M25 25H42M25 32H46',sh(k,-.5),2.6)+l('M20 50H52',sh('#fff6e0',-.25),1.8),
 jelly:k=>p('M6 48Q8 14 32 12Q56 14 58 48Q58 58 48 56H16Q6 58 6 48Z',k)+c(24,40,4,sh(k,.55),N)+c(41,34,5.5,sh(k,.5),N)+c(37,48,3,sh(k,.55),N)+hi('M15 35Q18 22 28 19',4,.8),
 blob:k=>p('M8 46Q4 34 16 30Q16 14 32 13Q48 14 48 28Q62 32 57 46Q58 58 44 54Q36 61 28 54Q12 59 8 46Z',k)+el(24,34,5,4,sh(k,.35),'stroke-width="1.8"')+el(41,40,6,5,sh(k,.35),'stroke-width="1.8"')+c(33,24,3,sh(k,.35),'stroke-width="1.8"')+l('M18 6Q14 11 18 15M46 4Q42 9 46 14',sh(k,-.2),2.6),
 mask:k=>p('M8 14Q32 4 56 14Q58 44 32 60Q6 44 8 14Z',k)+p('M14 26Q22 20 28 30Q20 36 14 26ZM50 26Q42 20 36 30Q44 36 50 26Z','#ffe06a')+l('M24 46Q32 50 40 46','#d8c8e8',2.6)+l('M14 36L18 48M50 36L46 48','#c85a8a',3)+hi('M16 17Q22 13 29 12',2.4),
 crown:(k,x)=>p('M7 52L4 18L19 32L32 8L45 32L60 18L57 52Z',k)+p('M7 45H57V56H7Z',sh(k,-.25))+c(4,17,4,'#fff0b0','stroke-width="2"')+c(60,17,4,'#fff0b0','stroke-width="2"')+c(32,8,4.5,'#ff6a7a','stroke-width="2"')+hi('M12 41L10 29',2.4)+(x||jewel(32,38,7,'#6ae0ff')),
 claw:k=>p('M14 60Q4 40 14 26Q16 8 38 4Q30 14 33 22Q42 12 57 16Q58 36 40 44Q32 46 28 60Z',k)+l('M33 22Q30 30 22 33',O,2.6)+l('M12 50H29',sh(k,-.35),3)+hi('M17 34Q18 20 27 12',3),
 pick:k=>rot(40,ol('M32 14V61','#a06a3a',5)+p('M4 24Q14 4 32 5Q50 4 60 24Q46 15 32 17Q18 15 4 24Z',k)+hi('M16 12Q24 9 31 9',2.2)),
 wing:k=>p('M6 50Q4 16 34 5Q58 4 61 18Q52 20 54 30Q44 28 43 40Q33 36 29 48Q18 42 6 50Z',k)+l('M10 45Q22 20 56 13M27 25Q42 24 54 30M20 32Q32 32 43 40',sh(k,-.45),2.6)+c(9,49,4,sh(k,.3)),
 whisker:k=>ol('M8 54Q24 40 56 34',k,3)+ol('M8 54Q22 28 50 13',sh(k,.25),3)+ol('M8 54Q12 28 26 6',k,3)+c(9,54,6,sh(k,.4))+spark(54,50,7,'#ffe98a'),
 seashell:k=>p('M32 57L22 53Q2 40 8 22Q12 14 19 18Q24 4 32 6Q40 4 45 18Q52 14 56 22Q62 40 42 53Z',k)+l('M30 52L14 24M31 50L24 15M32 50V11M33 50L40 15M34 52L50 24',sh(k,-.25),2.6)+p('M24 52H40V60H24Z',sh(k,-.12))+c(47,46,6,'#fff6fa'),
 earring:k=>ol('M32 18Q20 12 26 5Q34 0 39 8Q40 14 32 18',sh(k,-.15),3)+`<circle cx="32" cy="38" r="17" fill="none" stroke="${O}" stroke-width="10"/><circle cx="32" cy="38" r="17" fill="none" stroke="${k}" stroke-width="5.5"/>`+p('M32 40L39 50L32 62L25 50Z','#e85a5a')+hi('M17 37Q18 28 25 24',2),
 tail:k=>ol('M10 54Q38 60 40 40Q40 26 30 26Q20 28 26 37Q36 42 50 30Q60 18 52 6',k,6.5)+l('M17 53L18 58M29 54L31 58M37 46L43 49M52 24L57 27M51 14L57 14',sh(k,-.35),2),
 shard:k=>p('M30 2L46 20L40 34L50 44L30 62L16 42L22 28L14 18Z',k)+p('M30 2L30 30L16 42L22 28L14 18Z',sh(k,.3),N)+hi('M27 12L22 20',2.6)+c(54,16,3,k)+c(10,54,3.5,k),
 knife:k=>rot(45,p('M26 38V12Q28 4 38 2V38Z',k)+p('M22 37H42V43H22Z','#6a5a4a')+ol('M32 45V60','#8a5a3a',6)+el(33,20,3,4,'#b8683a',N+' opacity=".7"')+hi('M30 13V33',2.2)),
 hinge:k=>p('M4 14H29V50H4ZM35 14H60V50H35Z',k)+p('M28 9H36V55H28Z',sh(k,.35))+l('M28 24H36M28 40H36',O,2.4)+[[12,22],[12,42],[52,22],[52,42]].map(a=>c(a[0],a[1],3,sh(k,-.45),'stroke-width="1.6"')).join('')+hi('M18 19H24',2.2),
 leaf:k=>p('M8 56Q2 14 56 7Q62 54 18 54Z',k)+l('M10 57Q24 34 48 16',sh(k,-.4),3)+l('M22 40L18 27M31 31L29 18M26 36L42 40M36 27L50 29',sh(k,-.3),2.2)+hi('M14 34Q19 20 36 14',2.4),
 bugwing:k=>p('M30 58Q4 40 10 14Q28 10 33 50Z',sh(k,.35),'fill-opacity=".9"')+p('M33 58Q34 18 56 8Q62 36 36 58Z',k,'fill-opacity=".9"')+l('M31 54Q22 34 16 20M24 34L13 32M35 54Q42 32 52 16M41 36L53 34',sh(k,-.35),2),
 root:(k,x)=>ol('M22 40Q12 48 5 44M42 42Q52 52 59 46M32 50Q34 58 28 62',k,4)+p('M20 22Q32 14 44 22Q50 38 38 52Q32 58 26 52Q14 38 20 22Z',k)+l('M22 32Q30 35 34 31M30 43Q36 45 41 40',sh(k,-.35),2.2)+p('M32 20Q16 18 14 5Q28 4 32 16Q36 2 52 6Q48 20 32 20Z','#6ac050')+(x||''),
 puff:k=>ol('M32 34V62','#7aa84a',3)+[0,40,80,120,160,200,240,280,320].map(a=>{const r=a*Math.PI/180,x=32+Math.cos(r)*20,y=25+Math.sin(r)*20;return l(`M32 25L${x.toFixed(1)} ${y.toFixed(1)}`,O,2)+c(x.toFixed(1),y.toFixed(1),5.5,k,'stroke-width="2"')}).join('')+c(32,25,8,sh(k,.4)),
 thornv:k=>p('M16 43L10 30L25 36ZM31 28L24 14L40 21ZM40 41L55 47L46 32ZM22 51L30 63L33 48Z',sh(k,.35))+ol('M6 56Q20 52 26 38Q34 20 58 10',k,7)+hi('M22 42Q30 24 48 14',2,.45),
 vines:k=>ol('M10 60Q8 36 26 34Q46 32 40 18Q34 8 26 16Q22 24 30 25',k,4.5)+p('M12 44Q-1 38 4 26Q18 28 12 44ZM40 30Q50 20 60 27Q56 41 40 30ZM30 38Q44 42 40 56Q26 54 30 38Z',sh(k,.3)),
 petal:k=>p('M32 60Q6 44 12 20Q16 6 27 6Q31 9 32 14Q33 9 37 6Q48 6 52 20Q58 44 32 60Z',k)+l('M32 56Q30 36 32 24M29 50Q21 38 21 26M35 50Q43 38 43 26',sh(k,-.22),2.2)+hi('M18 28Q18 18 24 13',3,.8),
 bark:k=>p('M14 6Q32 12 50 5L54 24L48 38L53 58Q32 53 12 59L16 40L9 26Z',k)+l('M22 12Q18 34 23 53M34 12Q38 30 32 52M44 11Q41 34 45 50',sh(k,-.4),2.6)+el(31,31,5,8,sh(k,.25),'stroke-width="2"')+p('M46 14Q58 6 62 12Q60 22 48 20Z','#7ac05a'),
 branch:k=>ol('M6 58Q24 46 34 32Q44 20 58 12M26 43Q22 28 12 22M38 28Q50 34 58 32',k,6)+p('M12 22Q2 18 4 6Q16 8 12 22ZM56 13Q50 2 60 0Q66 8 56 13ZM56 33Q62 40 54 46Q48 40 56 33Z','#7ac05a')+l('M12 53Q24 44 31 34',sh(k,.35),1.8)
};
const bolt='M38 20L24 40H33L28 58L46 34H37L43 20Z';
const swirl=k=>l('M20 36Q22 22 36 24Q46 28 40 37Q33 42 30 35',k,3.4);
const M={estone:'crystal',lstone:'hexgem',champion:'gaunt',sylvia:'mirror',volt:['horn',p(bolt,'#6af0ff')],goldguard:'nugget',wardog:'collar',rustknight:'plate',ironbat:['feather',hi('M22 46L36 26',3)],siegegolem:'gear',flamesprite:'flamecry',
 lavaturtle:['shell','#ffb03a'],cinderimp:'horn',firedrake:'scale',volga:['orb',p('M32 15Q46 32 40 42Q32 50 24 42Q18 32 32 15Z','#ffe06a')],cloudsheep:'fluff',windfairy:['drop',swirl('#3a9a88')],gardenmage:'screw',skybloom:'seed',starshard:'starsh',voidwisp:'lantern',
 astralknight:'emblem',nebula:['fur',spark(24,20,7,'#ffe98a')+spark(42,30,5)+spark(28,42,5,'#8af0ff')],lilith:'eyeb',tallgrass:'ear',hawk:['feather',l('M20 27L32 38M31 16L43 29','#5a3a22',4)],ramhorn:'curl',windgolem:['rock',swirl('#e8fff8')],
 thunderbird:['feather',mv(10,8,.72,p(bolt,'#ff9a2a'))],cloudgiant:['fluff',c(32,33,10,'#7ac8ff')+hi('M27 32Q28 28 32 27',2.4,.9)],skyserpent:'scale',galeknight:['emblem',swirl('#ffffff')],roc:['feather',spark(52,50,9,'#8ae0ff')],ghoul:'cloth',cavespider:'spool',oldguard:'helm',mudcroc:'fang',blackcat:'bell',smuggler:'book',
 abyssslime:'jelly',nightstalker:'mask',shadowking:'crown',rockling:'pebble',scorpion:'claw',ironbeetle:'beetle',cragboar:'rock',magmaslime:['rock',l('M14 40L24 36L30 46L42 38L52 44M28 16L34 24','#ffe06a',3.4)],stonegob:'pick',emberwolf:['fur',p('M32 16Q42 30 38 38Q32 44 26 38Q22 30 32 16Z','#ffd24a')],gargo:'wing',
 pixie:['orb',spark(50,12,8,'#ffb83a')+spark(12,52,6,'#ffb83a')],mooncat:'whisker',crystalbug:'crystal',lakeimp:'seashell',starjelly:['drop',star(32,41,10,'#fff0a0','stroke-width="2"')],harpychick:'feather',cliffgoat:'curl',galebird:['feather',l('M44 52Q54 52 56 44M48 60Q60 58 62 50','#5a9ac0',3)],stormgob:'earring',rat:'tail',bat:'wing',shade:'shard',
 cutthroat:'knife',sludge:'blob',crocling:'scale',sewerking:['crown',jewel(32,38,6,'#8a9a5a')+el(17,46,5,3,'#a8582a',N)+el(46,38,4,3,'#a8582a',N)],mimic:'hinge',leafslime:'leaf',bug:'bugwing',weed:'root',boar:'fang',dandelion:'puff',goblin:'earring',thorn:'thornv',deer:'antler',
 grassboar:['fur',p('M22 40Q14 28 20 20Q30 28 22 40ZM42 46Q34 34 42 24Q50 34 42 46Z','#5ab04a')],blossom:'petal',horn:['horn',p('M12 48Q24 53 37 47L36 55Q24 63 13 57Z','#ffd24a')],fslime:'drop',fwolf:'fur',mandra:['root',c(27,35,2.6,O,N)+c(37,35,2.6,O,N)+el(32,43,3,4,O,N)],barkgob:'bark',vine:'vines',treant:'branch',elder:['fang',l('M20 30L30 34L25 41L33 47','#4ab86a',3)+jewel(32,14,8,'#6ae08a')],golem:['orb',p('M32 21L43 33L32 46L21 33Z','#fff0c0')]};
/* ===== 消費 ===== */
const pot=(k,n,k2,top)=>{const b=['M25 22V28Q12 32 12 44Q12 58 32 58Q52 58 52 44Q52 32 39 28V22Z','M25 18V25Q14 30 14 40V54Q14 60 21 60H43Q50 60 50 54V40Q50 30 39 25V18Z','M26 18V24L8 38L18 58Q32 64 46 58L56 38L38 24V18Z'][n];
 const y=[41,38,38][n],f=[`M13 ${y}Q22 ${y-5} 32 ${y}Q42 ${y+5} 51 ${y}`,`M14 ${y}Q22 ${y-4} 32 ${y}Q42 ${y+4} 50 ${y}`,`M9 ${y}Q20 ${y-4} 32 ${y}Q44 ${y+4} 55 ${y}`][n],bt=[`Q53 58 32 58Q11 58 13 ${y}Z`,`V54Q50 60 43 60H21Q14 60 14 54Z`,`L46 58Q32 64 18 58Z`][n];
 return p(b,'#eef6ff')+p(f+bt,k,N)+(k2?p(`M32 ${y}V${n==2?61:n?60:58}`+['Q52 58 51 41','H43Q50 60 50 54V38','Q40 61 46 58L55 38'][n]+`Q42 ${y+4} 32 ${y}Z`,k2,N):'')+p(b,'none')+p('M22 14H42V22H22Z',n?'#ffd24a':'#d8c0a0')+(top||p('M26 5H38V14H26Z','#a8743a'))+c(38,49,2.6,'#fff',N+' opacity=".7"')+c(28,53,1.8,'#fff',N+' opacity=".7"')+hi(['M18 42Q19 36 25 33','M19 42V52','M16 40L22 52'][n],3.2,.8)};
const U={
 pot:()=>pot('#f04848',0),expot:()=>pot('#ff7a2a',1),infpot:()=>pot('#ff6aa8',2,'',p('M32 15Q18 6 25 1Q30 -1 32 4Q34 -1 39 1Q46 6 32 15Z','#ff4a7a'))+spark(10,16,7)+spark(55,20,5),
 mpot:()=>pot('#3a8af0',0),mexpot:()=>pot('#4a5af0',1),minfpot:()=>pot('#9a5aff',2,'',star(32,7,9,'#b8e0ff'))+spark(10,16,7)+spark(55,20,5),
 xpot:()=>pot('#f04a5a',1,'#3a8af0'),opot:()=>pot('#ff5a6a',2,'#4a7aff',p('M22 14L20 1L27 7L32 -1L37 7L44 1L42 14Z','#ffd24a'))+spark(9,14,8,'#ffe98a')+spark(56,16,6,'#ffe98a'),
 ret:()=>F.feather('#fff6d8',l('M8 40Q2 30 8 20M5 21L9 18L12 23','#5ac0e8',3.4)),
 tstone:()=>c(32,34,28,'#8ae8ff','opacity=".3" stroke="none"')+p('M32 4L50 16L54 40L40 58H24L10 40L14 16Z','#5ab8f0')+p('M32 4L14 16L24 26L32 20Z','#fff',N+' opacity=".5"')+`<circle cx="32" cy="35" r="11" fill="none" stroke="#fff" stroke-width="3"/>`+p('M32 27L36 35L32 43L28 35Z','#fff',N),
 chair:()=>ol('M16 38V60M48 38V60M20 34V8M44 34V8','#8a5a2e',5)+p('M16 6H48V16H16Z','#c88a4a')+p('M18 21H46V28H18Z','#c88a4a')+p('M10 34H54V43H10Z','#e0a45e')+l('M17 38H44',sh('#e0a45e',-.25),1.8)
};
const bag=k=>c(12,53,6,'#ffd24a')+c(53,54,6,'#ffd24a')+p('M22 18Q4 34 8 50Q12 60 32 60Q52 60 56 50Q60 34 42 18Z','#c8924a')+p('M16 4L26 9L32 3L38 9L48 4L42 18H22Z','#dcae68')+p('M20 15H44V22H20Z',k)+c(32,41,11,'#ffd24a')+c(32,41,6.5,k,'stroke-width="2"')+hi('M14 43Q15 34 22 28',3,.5);
const svg=s=>`<svg viewBox="0 0 64 64" xmlns="http://www.w3.org/2000/svg" stroke="${O}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round">${s}</svg>`;
const cache={},img={};
const key=it=>it.cat==='eq'?`${it.slot}|${it.w||''}|${[10,25,45,70,100,130,160,185].filter(x=>it.lv>=x).length}|${it.cls||''}`:it.cat+'|'+it.id;
function get(it){const k=key(it);if(k in cache)return cache[k];let s='';
 if(it.cat==='eq')s=it.cls&&JOBS[it.cls]?eqJ(it.cls,it.slot,it.w,it.lv||1):eq(it.slot,it.w,it.lv||1);
 else if(it.cat==='use')s=U[it.id]?U[it.id]():/^gbag_/.test(it.id)?bag(ETCC[it.id.slice(5)]||'#8a94a8'):'';
 else{const m=M[it.id];if(m)s=Array.isArray(m)?F[m[0]](itColor(it),m[1]):F[m](itColor(it))}
 return cache[k]=s?svg(s):''}
function image(it){const k=key(it);if(img[k])return img[k];const s=get(it);if(!s)return null;const i=new Image();i.src='data:image/svg+xml,'+encodeURIComponent(s.replace('<svg ','<svg width="96" height="96" '));return img[k]=i}
return{get,image,M,W,A,U};
})();
