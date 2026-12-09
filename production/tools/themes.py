# Feb 4 uses emerald; Jan 7 uses the New Year set (tools/scene_bars.py newyear, copied into by-episode/jan7).
# Re-renders the per-episode Stay Connected / Salvation bars in each episode's color.
# Usage (from production/): python3 tools/themes.py <scratch dir>
import os,shutil,subprocess,sys
W=sys.argv[1]
T={'feb4':('emerald',['#1f4f3c','#0e2b20','#06170f'])}
for ep,(name,(a,b,c)) in T.items():
    d=f'{W}/theme-{name}';os.makedirs(d+'/out',exist_ok=True)
    for f in ['base.html','qr.json','links.json']: shutil.copy('tools/'+f,d)
    for f in ['bars.js','waybars.js']:
        s=open('tools/'+f).read()
        for old,new in [('#4a3815',a),('#241b0b',b),('#150f06',c),('#140f06',c)]: s=s.replace(old,new)
        open(f'{d}/{f}','w').write(s)
    for f in ['waybars.js','bars.js']: subprocess.run(['node',f'{d}/{f}',d+'/out'],check=True)
    o=f'lower-thirds/by-episode/{ep}/{ep}-'
    for src,dst in [('bar-connect-two-tier','stay-connected-version-1'),('bar-connect','stay-connected-version-2'),('bar-salvation-two-tier','salvation-version-1'),('bar-salvation','salvation-version-2')]:
        shutil.copy(f'{d}/out/{src}.png',o+dst+'.png')
