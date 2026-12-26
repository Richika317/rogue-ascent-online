# GitHub用の一式を site/ に作る（ゲーム本体 + Firebaseの通信）
import os,shutil,hashlib,glob,json,re
S='/home/claude/ra-online';G='/home/claude/gh';O=G+'/site'
os.makedirs(O,exist_ok=True)
s=open(S+'/index.html',encoding='utf8').read()
i=s.index('<script data-esc>')
s=s[:i]+''.join(f'<script src="{x}"></script>\n' for x in('vendor/firebase-app-compat.js','vendor/firebase-auth-compat.js','vendor/firebase-database-compat.js','config.js','net.js'))+s[i:]
if not s.lstrip().lower().startswith('<!doctype'):s='<!DOCTYPE html>\n'+s
open(O+'/index.html','w',encoding='utf8').write(s)
shutil.copytree(S+'/images',O+'/images',dirs_exist_ok=True);shutil.copytree(G+'/vendor',O+'/vendor',dirs_exist_ok=True)
for f in('net.js','database.rules.json','config.js','README.md'):shutil.copy(G+'/'+f,O)
open(O+'/.nojekyll','w').close()
shutil.copy(S+'/version.json',O);shutil.copy(S+'/font-license.txt',O);shutil.copytree(S+'/app',O+'/app',dirs_exist_ok=True)
want=json.load(open(G+'/files.json'));H={}
for f in glob.glob('/tmp/claude-tool-results/*/*.mp3')+glob.glob(G+'/audio/*'):H[hashlib.sha256(open(f,'rb').read()).hexdigest()]=f
os.makedirs(G+'/audio',exist_ok=True);os.makedirs(O+'/audio',exist_ok=True);miss=[]
for p,h in want.items():
    if p.startswith('audio/'):
        if h in H:
            for d in(G,O):
                if os.path.abspath(H[h])!=d+'/'+p:shutil.copy(H[h],d+'/'+p)
        else:miss.append(p)
    elif p!='index.html' and not os.path.exists(O+'/'+p):miss.append(p)
if os.path.isdir(S+'/audio/se'):shutil.rmtree(O+'/audio/se',ignore_errors=True);shutil.copytree(S+'/audio/se',O+'/audio/se')
print('足りない',miss)
