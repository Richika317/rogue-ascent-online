/* v093 セーブの引っ越し：キャラ全部を1つの文字列にして、別の場所へ持っていく */
const b64=u=>{let s='';for(let i=0;i<u.length;i+=8192)s+=String.fromCharCode(...u.subarray(i,i+8192));return btoa(s)},unb64=t=>Uint8Array.from(atob(t),c=>c.charCodeAt(0));
async function packSave(){const d=new TextEncoder().encode(JSON.stringify({list:CH.list}));if(!window.CompressionStream)return'RA0:'+b64(d);return'RA1:'+b64(new Uint8Array(await new Response(new Blob([d]).stream().pipeThrough(new CompressionStream('gzip'))).arrayBuffer()))}
async function unpackSave(t){t=t.replace(/\s+/g,'');const k=t.slice(0,4),d=unb64(t.slice(4));if(k==='RA0:')return JSON.parse(new TextDecoder().decode(d));if(k!=='RA1:')throw 0;
 const rd=new Blob([d]).stream().pipeThrough(new DecompressionStream('gzip')).getReader(),a=[];let n=0;for(;;){const{done,value}=await rd.read();if(done)break;n+=value.length;if(n>8e6)throw 0;a.push(value)}return JSON.parse(await new Blob(a).text())}
const okChar=c=>c&&typeof c==='object'&&typeof c.name==='string'&&JOBS[c.job]&&c.look&&typeof c.look==='object'&&c.st&&c.sk&&c.keys&&(c.v===2||c.v===3)&&['lv','exp','gold','bhp','bmp'].every(k=>Number.isFinite(c[k]))&&c.lv>=1&&c.lv<=MAX_LV;
$('smove').addEventListener('click',()=>{$('xmsg').textContent='';$('xtx').value='';$('xout').disabled=!CH.list.length;scr('X')});
$('xout').addEventListener('click',async()=>{try{const t=await packSave();$('xtx').value=t;try{await navigator.clipboard.writeText(t);$('xmsg').textContent=`${CH.list.length}人分をコピーしました。引っ越し先で貼ってください。`}catch(e){$('xtx').focus();$('xtx').select();$('xmsg').textContent='下の枠に文字を出しました。全部選んでコピーしてください。'}}catch(e){$('xmsg').textContent='書き出せませんでした。'}});
$('xin').addEventListener('click',async()=>{const m=$('xmsg');let d;try{d=await unpackSave($('xtx').value)}catch(e){m.textContent='読み込めませんでした。文字が全部入っているか確かめてください。';return}
 const all=Array.isArray(d&&d.list)?d.list.slice(0,6):[],L=[];for(const c of all)if(okChar(c)){try{L.push(migrate(c))}catch(e){}}
 if(!L.length){m.textContent='読み込めるキャラが入っていませんでした。';return}
 const have=new Set(CH.list.map(c=>JSON.stringify(c))),nw=L.filter(c=>!have.has(JSON.stringify(c))),room=6-CH.list.length,add=nw.slice(0,room);
 if(!nw.length){m.textContent='同じキャラがもう入っています。';return}if(!add.length){m.textContent='キャラがいっぱいです（6人まで）。';return}
 CH.list.push(...add);saveChars();$('xout').disabled=false;$('xtx').value='';m.textContent=`${add.length}人を読み込みました。`+(nw.length>add.length?`（${nw.length-add.length}人は、いっぱいで入りませんでした）`:'')});
