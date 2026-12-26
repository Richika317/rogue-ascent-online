import json,html,sys;sys.path.insert(0,'/tmp')
from playwright.sync_api import sync_playwright
D=json.load(open('eq.json'));e=html.escape
CSS="""*{box-sizing:border-box;margin:0}body{width:1600px;background:#10242c;color:#eef4f6;font-family:"Noto Sans CJK JP","Noto Sans JP",sans-serif}
.p{padding:28px 32px}h1{font-size:38px;color:#ffe9b0}h1 small{font-size:20px;color:#b8ccd2;margin-left:14px;font-weight:400}
.g{display:grid;grid-template-columns:448px 1fr;gap:26px;margin-top:18px;align-items:start}.w{width:448px;display:block}
.st{display:grid;grid-template-columns:1fr 1fr;gap:0 18px;margin-top:16px;font-size:19px}.st div{display:flex;justify-content:space-between;border-bottom:1px solid #2c4a54;padding:7px 2px}.st b{color:#ffe08a}
table{border-collapse:collapse;width:100%;font-size:15.5px;line-height:1.4}td{padding:5px 8px;border-bottom:1px solid #2c4a54;vertical-align:top}td:first-child{white-space:nowrap;color:#b8ccd2;width:84px}.n{font-weight:700;color:#ffd0f4;width:236px}.b{color:#ffe08a}.c{color:#8af0c0}
.o{display:grid;grid-template-columns:repeat(5,1fr);gap:18px;margin-top:20px}.o div{text-align:center;font-size:20px;font-weight:700}.o img{width:100%;display:block;margin-bottom:6px}"""
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']);pg=b.new_page(viewport={'width':1600,'height':900})
 def shot(body,out):
  open('/home/claude/audit/card.html','w').write(f'<meta charset=utf8><style>{CSS}</style><div class=p>{body}</div>');pg.goto('file:///home/claude/audit/card.html');pg.wait_for_timeout(250);pg.screenshot(path=out,full_page=True)
 for i,d in enumerate(D):
  rows=''.join(f"<tr><td>{x['s']}<td class=n>{e(x['n'].replace('★（ユニーク）',''))}<td><span class=b>{'　'.join(x['b'])}</span><br>{'　'.join(x['o'])}"+(f"<br><span class=c>職業ボーナス　{'　'.join(x['c'])}</span>" if x['c'] else '')+'</tr>' for x in d['it'])
  st=''.join(f'<div>{("魔法攻撃" if d["mg"] else "物理攻撃") if a=="攻撃" else a}<b>{v}</b></div>' for a,v in d['s'])
  shot(f"<h1>{e(d['n'])}<small>Lv.899　全部ユニーク・強化+10・リミット10</small></h1><div class=g><div><img class=w src=eqcard/w{i:02d}.png><div class=st>{st}</div></div><table>{rows}</table></div>",f'/home/claude/audit/eqcard/{i+1:02d}_{d["n"]}.png')
 shot('<h1>動画で使った装備<small>9次職15人　Lv.899　全部ユニーク・強化+10・リミット10</small></h1><div class=o>'+''.join(f'<div><img src=eqcard/w{i:02d}.png>{e(d["n"])}</div>' for i,d in enumerate(D))+'</div>','/home/claude/audit/eqcard/00_全員の装備.png')
