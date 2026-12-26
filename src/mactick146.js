/* v146 マクロに入れた技を、一斉に出す。押し続けると、再使用が終わった技からまた出る。使えない技（再使用待ち・MP不足・覚えていない）は飛ばす */
function macTick(){
 if(!mcR)return;const p=P,n=mcR.n,L=p.mac[n]||[];if(p.hp<=0){mcR=null;return}let mvd=0;
 for(const id of L){if(!id)continue;const s=SK[id],lv=p.sk[id]||0,mv=s.t==='tele'||s.t==='mv';
  if(!(lv>0)&&!s.free||(p.cd[id]||0)>0||macOn(s)||p.mp<Math.round((s.mp||0)*(1+.01*(lv-1))))continue;
  if(p.pull||p.rope&&!mv)return; /* 鎖で登っている間などは待つ */
  if(mv&&mvd)continue;p.actT=0;useSkill(id);if(mv)mvd=1}
 if(!keys['mc:'+n])mcR=null}
