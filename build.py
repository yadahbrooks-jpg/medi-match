# Builds public/index.html from src/index.html with the app script scrambled (as Ballot Match was).
import re, subprocess, tempfile, os
s=open('src/index.html').read()
m=re.search(r'<script>\n(\{.*?\n\})\n</script>',s,re.S)
with tempfile.TemporaryDirectory() as d:
    i=os.path.join(d,'a.js');o=os.path.join(d,'b.js');open(i,'w').write(m.group(1))
    subprocess.run(['javascript-obfuscator',i,'--output',o,'--compact','true','--string-array','true','--string-array-encoding','base64','--self-defending','false'],check=True,capture_output=True)
    js=open(o).read()
open('public/index.html','w').write(s[:m.start()]+'<script>'+js+'</script>'+s[m.end():])
