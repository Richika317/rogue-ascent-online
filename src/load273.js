/* ===== v273 セーブを読んだあとの点検 =====
   職業の一覧がぜんぶそろってから調べる（前は、あとから足した職業を読む前に調べていたので、見習い冒険者に戻っていた）。
   前のバグで戻されてしまったキャラは、覚えている技から元の職業に戻す。次の職業の技は、転職しないと覚えられないので、まちがえて上がることはない */
{const OWN={};for(const j in JOBS)if(JOBS[j].tier)for(const k of JOBS[j].skills)(OWN[k]=OWN[k]||[]).push(j);
 const ONE=Object.keys(OWN).filter(k=>OWN[k].length===1&&k!=='bash'&&k!=='airstep'&&k!=='tsukikusari');
 window.__jobFix=c=>{if(!c)return;
  /* v278 ない種類の装備・ないペットは外す（1つでもあると窓が開かなくなる） */
  try{const bad=x=>x&&x.cat==='eq'&&!SLOTS[x.slot];if(c.pouch&&Array.isArray(c.pouch.eq))c.pouch.eq=c.pouch.eq.map(x=>bad(x)?null:x);for(const k in c.eq||{})if(bad(c.eq[k]))c.eq[k]=null;if(c.pet&&Array.isArray(c.pet.owned)){c.pet.owned=c.pet.owned.filter(k=>PETS[k]);if(c.pet.active&&!PETS[c.pet.active])c.pet.active=null}}catch(e){}
  if(!JOBS[c.job])c.job='beginner';let b=null;for(const k of ONE){if(!(c.sk&&c.sk[k]>0))continue;const j=OWN[k][0],J=JOBS[j];if(c.lv>=J.req&&(!b||J.tier>JOBS[b].tier))b=j}
  if(b&&JOBS[b].tier>JOBS[c.job].tier&&lineage(b).includes(c.job)){c.job=b;return 1}};
 CH.list.forEach(window.__jobFix);
 /* 読めないセーブは、上書きされる前に別の名前で取っておく */
 try{const r=localStorage.getItem('ra_chars');if(r)try{JSON.parse(r)}catch(e){localStorage.setItem('ra_chars_broken',r)}}catch(e){}}
