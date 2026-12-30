/* ===== v274 スマホの細かい直し：チャットのタブ・入力の字・転職の電球・ペット窓の位置 ===== */
{const s=document.createElement('style');s.textContent=`
#dlg p{overscroll-behavior:contain;padding-right:4px;scrollbar-width:thin;scrollbar-color:#a8743a #0000}
.win.nar>.wb>*{width:auto!important;max-width:100%!important}
#ctabs button{white-space:nowrap}
.tch #ctabs button{padding-left:3px!important;padding-right:3px!important;font-size:10.5px!important;letter-spacing:-.05em}
@media (max-height:520px){.tch #jbulb{top:8px!important;left:174px;width:44px;height:44px;padding:2px}.tch #jbulb svg{width:36px;height:36px}.tch #dlg canvas{display:none}.tch #dlg{padding-left:34px!important;width:min(720px,96vw)}.tch #dlg .bs{gap:5px}.tch #dlg .bs button{padding:4px 11px;font-size:12px}.tch #dlg p{font-size:12.5px;line-height:1.5;margin-bottom:6px}.tch #jblist{top:62px!important;left:234px}}
@media (max-width:560px){.tch #jbulb{top:42px!important;left:206px;width:48px;height:48px;padding:3px}.tch #jbulb svg{width:38px;height:38px}.tch #jblist{top:98px!important;left:100px}}
`;document.body.append(s);
 const OR=renderPet;renderPet=function(){const w=WIN.petw.body,a=w.scrollTop,l=w.querySelector('.skl'),b=l?l.scrollTop:0;OR();w.scrollTop=a;const n=w.querySelector('.skl');if(n)n.scrollTop=b};
 /* お店・倉庫と持ち物：せまい画面では、よこに並べるか、上と下に分ける */
 const PR=()=>{const k=['shop','whw'].find(isOpen);if(!k||!isOpen('invw'))return;const a=WIN[k],b=WIN.invw,A=a.el.getBoundingClientRect(),B=b.el.getBoundingClientRect();
  if(A.right<=B.left||B.right<=A.left||A.bottom<=B.top||B.bottom<=A.top)return;
  if(A.width+B.width+8<=innerWidth||innerHeight<innerWidth){a.el.style.left='4px';const l=Math.max(4,innerWidth-B.width-4);b.el.style.left=l+'px';if(l-8>=220&&A.width>l-8){a.el.classList.add('nar');a.el.style.width=l-8+'px';a.half=1}return}
  const H=Math.floor(innerHeight/2);for(const [w,y] of [[a,4],[b,H+2]]){const wb=w.el.querySelector('.wb'),x=w.el.offsetHeight-wb.offsetHeight;wb.style.maxHeight=(H-8-x)+'px';w.el.style.top=y+'px';w.half=1}};
 const OP=openWin;openWin=function(a){OP(a);if(a==='shop'||a==='whw'||a==='invw')PR()};
 const CO=closeWin;closeWin=function(a){CO(a);if(a==='shop'||a==='whw'||a==='invw')for(const k of['shop','whw','invw'])if(WIN[k].half&&!((isOpen('shop')||isOpen('whw'))&&isOpen('invw'))){WIN[k].half=0;WIN[k].el.querySelector('.wb').style.maxHeight='';WIN[k].el.style.width='';WIN[k].el.classList.remove('nar')}};
 /* 会話の窓：字が多くて画面の上にはみ出す時は、文の所だけを動かせるようにする */
 {const d=$('dlg'),q=d.querySelector('p'),bs=d.querySelector('.bs');let lk=0;
  const fitD=()=>{if(lk||d.style.display!=='block')return;lk=1;q.style.maxHeight='';q.style.overflowY='';d.style.bottom='';
   const up=()=>{const c=d.querySelector('canvas').getBoundingClientRect(),t=d.getBoundingClientRect().top-30;return c.height?Math.min(t,c.top):t};
   if(up()<4){d.style.bottom='8px';const o=4-up();if(o>0){q.style.overflowY='auto';q.style.maxHeight=Math.max(48,q.offsetHeight-o)+'px';q.scrollTop=0}}
   setTimeout(()=>lk=0,0)};
  new MutationObserver(fitD).observe(d,{attributes:true,attributeFilter:['style'],childList:true,subtree:true,characterData:true});addEventListener('resize',()=>{lk=0;fitD()})}
}
