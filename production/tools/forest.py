# Draws an original forest-and-wildflowers scene as SVG (no photos or outside art).
# Usage: python3 forest.py out.svg [width] [height] [seed]
import random,sys,math
out=sys.argv[1];W=int(sys.argv[2]) if len(sys.argv)>2 else 1800;H=int(sys.argv[3]) if len(sys.argv)>3 else 320
R=random.Random(int(sys.argv[4]) if len(sys.argv)>4 else 7)
s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" preserveAspectRatio="xMidYMid slice">',
'''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f2a20"/><stop offset=".55" stop-color="#2c5a45"/><stop offset="1" stop-color="#4f7a5c"/></linearGradient>
<radialGradient id="sun" cx=".72" cy=".38" r=".45"><stop offset="0" stop-color="#f6dc95" stop-opacity=".75"/><stop offset=".35" stop-color="#e4c77e" stop-opacity=".28"/><stop offset="1" stop-color="#e4c77e" stop-opacity="0"/></radialGradient>
<linearGradient id="mist" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfe0c8" stop-opacity="0"/><stop offset="1" stop-color="#cfe0c8" stop-opacity=".22"/></linearGradient>
<radialGradient id="ff"><stop offset="0" stop-color="#fff3c4"/><stop offset=".4" stop-color="#f3d27a" stop-opacity=".7"/><stop offset="1" stop-color="#f3d27a" stop-opacity="0"/></radialGradient>
</defs>''',
f'<rect width="{W}" height="{H}" fill="url(#sky)"/><rect width="{W}" height="{H}" fill="url(#sun)"/>']
# light shafts
for i in range(7):
    x=W*.72+R.uniform(-200,200);a=R.uniform(-35,-10)
    s.append(f'<polygon points="{x},{-10} {x+40},{-10} {x+40+H*math.tan(math.radians(-a))*1.2},{H} {x-30+H*math.tan(math.radians(-a))*1.2},{H}" fill="#f6dc95" opacity="{R.uniform(.04,.09):.3f}"/>')
def pine(x,base,h,w,col):
    pts=[];tiers=5
    for t in range(tiers):
        y0=base-h*t/tiers*0.92;y1=base-h*(t+1.4)/tiers;ww=w*(1-t/tiers*0.75)
        pts.append(f'<polygon points="{x-ww/2:.1f},{y0:.1f} {x+ww/2:.1f},{y0:.1f} {x:.1f},{y1:.1f}" fill="{col}"/>')
    pts.append(f'<rect x="{x-w*.05:.1f}" y="{base-h*.12:.1f}" width="{w*.1:.1f}" height="{h*.14:.1f}" fill="{col}"/>')
    return ''.join(pts)
def leafy(x,base,h,w,col):
    o=f'<rect x="{x-w*.06:.1f}" y="{base-h*.45:.1f}" width="{w*.12:.1f}" height="{h*.46:.1f}" fill="{col}"/>'
    for _ in range(9):
        o+=f'<circle cx="{x+R.uniform(-w*.42,w*.42):.1f}" cy="{base-h*R.uniform(.5,.92):.1f}" r="{w*R.uniform(.22,.34):.1f}" fill="{col}"/>'
    return o
layers=[('#3f6b54',.55,(H*.35,H*.55),26,.0),('#2a5040',.75,(H*.45,H*.7),20,.04),('#17362a',.9,(H*.55,H*.85),14,.08),('#0a1f16',1,(H*.75,H*1.05),8,.1)]
for li,(col,op,(hmin,hmax),n,sink) in enumerate(layers):
    g=[f'<g opacity="{op}">']
    base=H*(.86+sink)
    xs=sorted(R.uniform(-60,W+60) for _ in range(n))
    if li==3: xs=[R.uniform(-80,W*.18) for _ in range(4)]+[R.uniform(W*.86,W+80) for _ in range(4)]
    for x in xs:
        h=R.uniform(hmin,hmax);w=h*R.uniform(.36,.5)
        g.append(pine(x,base,h,w,col) if R.random()<.72 else leafy(x,base,h*.8,w*1.3,col))
    g.append(f'<rect x="0" y="{base-2:.1f}" width="{W}" height="{H}" fill="{col}"/>')
    g.append('</g>');s+=g
    if li==1: s.append(f'<rect width="{W}" height="{H}" fill="url(#mist)"/>')
# ground
s.append(f'<path d="M0,{H*.9} C{W*.25},{H*.84} {W*.55},{H*.95} {W},{H*.88} L{W},{H} L0,{H}Z" fill="#0c2419"/>')
# grass blades
for _ in range(int(W/5)):
    x=R.uniform(0,W);h=R.uniform(10,34);c=R.choice(['#1d4532','#2b5a40','#15372a'])
    s.append(f'<path d="M{x:.1f},{H} q{R.uniform(-6,6):.1f},{-h/2:.1f} {R.uniform(-10,10):.1f},{-h:.1f}" stroke="{c}" stroke-width="2" fill="none"/>')
# wildflowers
cols=['#fdf4dc','#f2c6b8','#e4c77e','#f7e7a8','#d9a7c7']
def flower(x,y,r,c):
    o=''
    for k in range(5):
        a=k*72+R.uniform(-8,8);px=x+math.cos(math.radians(a))*r*.62;py=y+math.sin(math.radians(a))*r*.62
        o+=f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="{r*.55:.1f}" ry="{r*.36:.1f}" transform="rotate({a:.0f} {px:.1f} {py:.1f})" fill="{c}"/>'
    return o+f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r*.32:.1f}" fill="#c9a13b"/>'
for _ in range(int(W/14)):
    x=R.uniform(0,W);sh=R.uniform(12,46);y=H-sh;r=R.uniform(3.5,8)
    s.append(f'<path d="M{x:.1f},{H} q{R.uniform(-5,5):.1f},{-sh/2:.1f} 0,{-sh:.1f}" stroke="#2f6347" stroke-width="1.6" fill="none"/>')
    if R.random()<.5: s.append(f'<ellipse cx="{x+4:.1f}" cy="{H-sh*.45:.1f}" rx="5" ry="2.2" transform="rotate(-30 {x+4:.1f} {H-sh*.45:.1f})" fill="#2f6347"/>')
    s.append(flower(x,y,r,R.choice(cols)))
# fireflies
for _ in range(int(W/45)):
    x=R.uniform(0,W);y=R.uniform(H*.2,H*.8);r=R.uniform(4,9)
    s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="url(#ff)" opacity="{R.uniform(.5,1):.2f}"/>')
s.append('</svg>');open(out,'w').write(''.join(s))
