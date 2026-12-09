# Themed sets of Stay Connected + Salvation (two versions each) with a drawn scene behind the dark panels.
# Usage (from production/): python3 tools/scene_bars.py <theme> <scratch dir>     theme = forest | newyear
import os,shutil,subprocess,sys
THEMES={
 'forest':{'scene':'forest.py','seed':'7','dark':['#1f4f3c','#0e2b20','#06170f'],'shade':'5,18,12','text':[]},
 'newyear':{'scene':'newyear.py','seed':'27','dark':['#1b2350','#0c1230','#05081a'],'shade':'5,8,26','text':[
   ("title:'Stay <span style=\"font-style:italic;color:#e4c77e\">Connected</span>'","title:'Stay Connected in <span style=\"font-style:italic;color:#e4c77e\">2027</span>'"),
   ("title:'Say Yes to <span style=\"font-style:italic;color:#e4c77e\">Jesus</span>'","title:'Start 2027 with <span style=\"font-style:italic;color:#e4c77e\">Jesus</span>'"),
   ("ways:w.join(sep),qr:s.qr}","ways:w.join(sep),qr:s.qr,sig:false}"),
   ("{kick:'Stay connected',label:'Connect'","{kick:'Stay connected · 2027',label:'Connect'"),
   ("{kick:'Romans 10:9',label:'Say Yes'","{kick:'New year · new life',label:'Say Yes'"),
   ("main:`Ready to follow ${gold('Jesus')}? Pray with me.`","main:`New year. New life in ${gold('Jesus')}. Pray with me.`"),
   ("sub:`Then comment “YES”${dot}I’ll send your next steps`","sub:`Romans 10:9${dot}comment “YES”${dot}I’ll send your next steps`")]}}
name=sys.argv[1];T=THEMES[name];d=f'{sys.argv[2]}/theme-{name}';os.makedirs(d+'/out',exist_ok=True)
for f in ['base.html','qr.json','links.json']: shutil.copy('tools/'+f,d)
subprocess.run(['python3','tools/'+T['scene'],d+'/scene.svg','1800','320',T['seed']],check=True)
bg=lambda pos:f'<div style="position:absolute;inset:0;background:url(scene.svg) {pos} / cover no-repeat"></div><div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba({T["shade"]},.72) 0%,rgba({T["shade"]},.35) 55%,rgba({T["shade"]},.1) 100%)"></div>'
a,b,c=T['dark']
for f,old,pos in [('bars.js','<div style="position:absolute;inset:-40%;background:repeating-conic-gradient(from 0deg at 30% 0%,rgba(228,199,126,.11) 0deg 3deg,transparent 3deg 9deg)"></div>','62% 100%'),
                  ('waybars.js','<div style="position:absolute;inset:-60%;background:repeating-conic-gradient(from 0deg at 25% 0%,rgba(228,199,126,.10) 0deg 3deg,transparent 3deg 9deg)"></div>','50% 100%')]:
    s=open('tools/'+f).read();assert old in s,f
    s=s.replace(old,bg(pos)).replace('#4a3815',a).replace('#241b0b',b).replace('#150f06',c).replace('#140f06',c)
    for o,n in T['text']:
        if o in s: s=s.replace(o,n)
    open(f'{d}/{f}','w').write(s)
missing=[o for o,n in T['text'] if not any(o in open('tools/'+f).read() for f in ['bars.js','waybars.js'])]
assert not missing,missing
for f in ['waybars.js','bars.js']: subprocess.run(['node',f'{d}/{f}',d+'/out'],check=True,capture_output=True)
os.makedirs(f'lower-thirds/{name}',exist_ok=True);o=f'lower-thirds/{name}/{name}-'
for src,dst in [('bar-connect-two-tier','stay-connected-version-1'),('bar-connect','stay-connected-version-2'),('bar-salvation-two-tier','salvation-version-1'),('bar-salvation','salvation-version-2')]:
    shutil.copy(f'{d}/out/{src}.png',o+dst+'.png')
print(name,'ok')
