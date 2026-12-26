python3 - <<'P'
p=open('/tmp/p129.py').read();i=p.rindex("\ni=s.index('<script>\\n')")+1
p=p[:i]+open('/tmp/ins130.py').read()+p[i:];p=p.replace("'v128')","'v229')");open('/tmp/p130.py','w').write(p)
P
cd /home/claude/ra-online;python3 -W ignore /tmp/p130.py </dev/null
