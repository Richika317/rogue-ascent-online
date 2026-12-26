import json,html
from playwright.sync_api import sync_playwright
from PIL import Image
import glob,os
W='/home/claude/audit/sk3';e=html.escape
os.makedirs(W+'/c',exist_ok=True)
for f in glob.glob(W+'/*.jpg'):
    im=Image.open(f);u=f[-5] in 'e' and f[-6] in '45' or f[-5]=='c' and f[-6] in '6789';im.crop((0,0,780,370 if u else 336)).resize((780,370) if u else (780,336)).save(W+'/c/'+os.path.basename(f),quality=90)
CSS="""*{box-sizing:border-box;margin:0}body{width:1800px;background:#10242c;color:#eef4f6;font-family:"Noto Sans CJK JP","Noto Sans JP",sans-serif}.p{padding:30px 34px}
h1{font-size:42px;color:#ffe9b0}h2{font-size:30px;margin:30px 0 12px;color:#9fe0ff;border-bottom:2px solid #2c4a54;padding-bottom:6px}h2 small{font-size:19px;color:#b8ccd2;font-weight:400;margin-left:14px}
.g{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}.c{background:#183540;border-radius:12px;overflow:hidden}.c img{width:100%;height:186px;object-fit:cover;object-position:50% 100%;display:block}.c.u{outline:2px solid #ffd24a}.x{padding:10px 14px 14px}
.x b{font-size:22px}.k{float:right;font-size:16px;padding:2px 9px;border-radius:9px;background:#2c5866}.u .k{background:#a07818}.bs .k{background:#8a3440}.x p{font-size:17px;line-height:1.5;margin-top:6px}.n{color:#ffe08a;font-size:17px;margin-top:6px}
.s{display:grid;grid-template-columns:repeat(4,1fr);gap:10px 16px;margin-top:14px}.s div{background:#142d37;border-radius:9px;padding:9px 13px;font-size:16px;line-height:1.45}.s b{color:#8af0c0;font-size:18px;display:block}"""
def f(v):return f'{v:.2f}'.rstrip('0').rstrip('.')
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/google-chrome');pg=b.new_page(viewport={'width':1800,'height':900})
 for i,(E,N) in enumerate([('ryu9','竜騎士'),('ank9','暗黒騎士'),('hei9','兵団')]):
  L=json.load(open(f'{W}/{E}.json'))
  for part,rg in((1,(2,3,4,5)),(2,(6,7,8,9))):
   H=f'<h1>{N}の技　{rg[0]}次〜{rg[-1]}次</h1>'
   for J in L:
    if J['t'] not in rg:continue
    H+=f"<h2>{J['t']}次　{e(J['n'])}<small>Lv.{J['req']}〜　{e(J['d'])}</small></h2><div class=g>";P=''
    for s in J['s']:
     if s['t']=='pas':
      if not s['k'].startswith('up'):P+=f"<div><b>{e(s['n'])}</b>{e(s['d'] or '')}</div>"
      continue
     k='奥義' if s['u'] else 'ボス用' if s['bs'] else '移動' if s['t']=='mv' else '強化' if not s['pw'] else '1体' if s['c']==1 else '範囲'
     nm=f"威力 {s['pw']:,.0f}% × {s['h']}回　{s['c']}体まで<br>" if s['pw'] else ''
     H+=f"<div class='c {'u' if s['u'] else 'bs' if s['bs'] else ''}'><img src='c/{s['k']}.jpg'><div class=x><span class=k>{k}</span><b>{e(s['n'].replace('奥義・',''))}</b><div class=n>{nm}{f(s['cd'] or 0)}秒ごと　MP {s['mp']}</div><p>{e(s['d'] or '')}</p></div></div>"
    H+='</div>'+(f'<div class=s>{P}</div>' if P else '')
   if part==2:H+='<h2>6次〜9次で、次ごとに覚える「強化」<small>3職業とも同じ</small></h2><div class=s><div><b>ボス用の技</b>威力アップ。Lv.30で再使用が早くなる。</div><div><b>狩り用の技</b>威力アップ。当たる数と範囲もふえる。</div><div><b>攻撃力</b>物理攻撃が、いつも上がる。</div><div><b>奥義</b>奥義の威力アップ。</div><div><b>移動技・昔の技</b>4次までの技の威力アップ。</div></div>'
   H+='<p style="margin-top:22px;color:#b8ccd2;font-size:17px">威力は、技のレベルがいちばん高い時の1回分です。</p>'
   open(W+'/p.html','w').write(f'<meta charset=utf8><style>{CSS}</style><div class=p>{H}</div>');pg.goto(f'file://{W}/p.html');pg.wait_for_timeout(500);pg.screenshot(path=f'{W}/{N}の技 {rg[0]}次から{rg[-1]}次.png',full_page=True)
