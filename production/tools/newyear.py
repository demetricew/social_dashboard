# Draws an original New Year's scene (fireworks, bokeh, confetti, sparkles) as SVG.
# Usage: python3 newyear.py out.svg [width] [height] [seed]
import random,sys,math
out=sys.argv[1];W=int(sys.argv[2]) if len(sys.argv)>2 else 1800;H=int(sys.argv[3]) if len(sys.argv)>3 else 320
R=random.Random(int(sys.argv[4]) if len(sys.argv)>4 else 27)
GOLDS=['#f6dc95','#e4c77e','#c9a13b','#fff3d0','#e8b4a0','#f2d0a9']
s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" preserveAspectRatio="xMidYMid slice">',
'''<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#060a1c"/><stop offset="1" stop-color="#1a2148"/></linearGradient>
<radialGradient id="glow" cx=".7" cy=".45" r=".5"><stop offset="0" stop-color="#e4c77e" stop-opacity=".28"/><stop offset="1" stop-color="#e4c77e" stop-opacity="0"/></radialGradient>
<radialGradient id="bk"><stop offset="0" stop-color="#f6dc95" stop-opacity=".55"/><stop offset=".7" stop-color="#f6dc95" stop-opacity=".18"/><stop offset="1" stop-color="#f6dc95" stop-opacity="0"/></radialGradient>
<radialGradient id="bk2"><stop offset="0" stop-color="#e8b4a0" stop-opacity=".45"/><stop offset="1" stop-color="#e8b4a0" stop-opacity="0"/></radialGradient>
<radialGradient id="core"><stop offset="0" stop-color="#fff8e0" stop-opacity=".9"/><stop offset="1" stop-color="#fff8e0" stop-opacity="0"/></radialGradient></defs>''',
f'<rect width="{W}" height="{H}" fill="url(#sky)"/><rect width="{W}" height="{H}" fill="url(#glow)"/>']
# bokeh
for _ in range(int(W/40)):
    s.append(f'<circle cx="{R.uniform(0,W):.0f}" cy="{R.uniform(0,H):.0f}" r="{R.uniform(10,38):.0f}" fill="url(#{R.choice(["bk","bk","bk2"])})" opacity="{R.uniform(.35,.8):.2f}"/>')
# fireworks
def burst(cx,cy,r,col,n):
    o=f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r*.35:.0f}" fill="url(#core)" opacity=".5"/>'
    for k in range(n):
        a=2*math.pi*k/n+R.uniform(-.05,.05);rr=r*R.uniform(.75,1.05);r0=r*R.uniform(.12,.25)
        x0,y0=cx+math.cos(a)*r0,cy+math.sin(a)*r0;x1,y1=cx+math.cos(a)*rr,cy+math.sin(a)*rr+rr*.06
        o+=f'<path d="M{x0:.1f},{y0:.1f} Q{(x0+x1)/2:.1f},{(y0+y1)/2-2:.1f} {x1:.1f},{y1:.1f}" stroke="{col}" stroke-width="{R.uniform(1.4,2.6):.1f}" stroke-linecap="round" fill="none" opacity="{R.uniform(.55,.95):.2f}"/>'
        o+=f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="{R.uniform(1.8,3.4):.1f}" fill="{col}"/>'
        if R.random()<.5:
            x2,y2=cx+math.cos(a)*rr*1.12,cy+math.sin(a)*rr*1.12+rr*.12
            o+=f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="1.4" fill="{col}" opacity=".7"/>'
    return o
spots=[(W*.08,H*.35,95),(W*.3,H*.22,70),(W*.52,H*.4,110),(W*.72,H*.28,130),(W*.9,H*.45,90),(W*.62,H*.75,60),(W*.2,H*.78,55)]
for cx,cy,r in spots: s.append(burst(cx+R.uniform(-30,30),cy,r*H/320,R.choice(GOLDS),R.randint(22,34)))
# confetti
for _ in range(int(W/7)):
    x,y=R.uniform(0,W),R.uniform(0,H);c=R.choice(GOLDS+['#fffcf4']);w,h=R.uniform(3,7),R.uniform(6,13)
    if R.random()<.25: s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{w/2:.1f}" fill="{c}" opacity="{R.uniform(.5,1):.2f}"/>')
    else: s.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.1f}" height="{h:.1f}" rx="1" fill="{c}" opacity="{R.uniform(.5,1):.2f}" transform="rotate({R.uniform(0,180):.0f} {x:.0f} {y:.0f})"/>')
# streamers
for _ in range(8):
    x=R.uniform(0,W);y=R.uniform(-20,H*.6);c=R.choice(GOLDS)
    s.append(f'<path d="M{x:.0f},{y:.0f} c20,15 -10,30 10,45 s-10,30 10,45" stroke="{c}" stroke-width="3" fill="none" opacity=".7"/>')
# sparkles
for _ in range(int(W/60)):
    x,y,r=R.uniform(0,W),R.uniform(0,H),R.uniform(5,12)
    s.append(f'<path d="M{x},{y-r} Q{x},{y} {x+r},{y} Q{x},{y} {x},{y+r} Q{x},{y} {x-r},{y} Q{x},{y} {x},{y-r}Z" fill="#fff8e0" opacity="{R.uniform(.6,1):.2f}"/>')
s.append('</svg>');open(out,'w').write(''.join(s))
