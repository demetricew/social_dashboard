# Forest set: Stay Connected + Salvation (two versions each) with the forest scene behind the dark panels.
# Usage (from production/): python3 tools/forest_bars.py <scratch dir>
import os,shutil,subprocess,sys
W=sys.argv[1];d=W+'/theme-forest';os.makedirs(d+'/out',exist_ok=True)
for f in ['base.html','qr.json','links.json']: shutil.copy('tools/'+f,d)
subprocess.run(['python3','tools/forest.py',d+'/forest.svg','1800','320','7'],check=True)
bg=lambda pos:f'<div style="position:absolute;inset:0;background:url(forest.svg) {pos} / cover no-repeat"></div><div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(5,18,12,.72) 0%,rgba(5,18,12,.35) 55%,rgba(5,18,12,.1) 100%)"></div>'
for f,old,pos in [('bars.js','<div style="position:absolute;inset:-40%;background:repeating-conic-gradient(from 0deg at 30% 0%,rgba(228,199,126,.11) 0deg 3deg,transparent 3deg 9deg)"></div>','62% 100%'),
                  ('waybars.js','<div style="position:absolute;inset:-60%;background:repeating-conic-gradient(from 0deg at 25% 0%,rgba(228,199,126,.10) 0deg 3deg,transparent 3deg 9deg)"></div>','50% 100%')]:
    s=open('tools/'+f).read();assert old in s,f
    s=s.replace(old,bg(pos)).replace('#4a3815','#1f4f3c').replace('#241b0b','#0e2b20').replace('#150f06','#06170f').replace('#140f06','#06170f')
    open(f'{d}/{f}','w').write(s)
for f in ['waybars.js','bars.js']: subprocess.run(['node',f'{d}/{f}',d+'/out'],check=True,capture_output=True)
o='lower-thirds/forest/forest-';os.makedirs('lower-thirds/forest',exist_ok=True)
for src,dst in [('bar-connect-two-tier','stay-connected-version-1'),('bar-connect','stay-connected-version-2'),('bar-salvation-two-tier','salvation-version-1'),('bar-salvation','salvation-version-2')]:
    shutil.copy(f'{d}/out/{src}.png',o+dst+'.png')
print('ok')
