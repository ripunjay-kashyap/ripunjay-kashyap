"""Draws the profile README images (banner, terminal, project cards) as SVGs. Runs in the profile graphs workflow."""
import textwrap, html, sys, os
from accent import FLAT, SHEEN, grad
OUT=os.environ.get('OUT_DIR','dist').rstrip('/')+'/'
os.makedirs(OUT, exist_ok=True)
ANIM = '--static' not in sys.argv
O=FLAT; M='url(#m)'; BG='#0D1117'; BD='#30363D'; T1='#F0F6FC'; T2='#C9D1D9'; T3='#8B949E'
SANS="-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO="ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"
e=html.escape

def motif(kind):
    if kind=='voice':   # waveform bars bottom-right
        hs=[10,22,34,18,40,26,14,30,20,8]
        return ''.join(f'<rect x="{318+i*9}" y="{190-h}" width="5" height="{h}" rx="2.5" fill="{M}" opacity="{0.35+0.1*(i%3)}"/>' for i,h in enumerate(hs))
    if kind=='agents':  # node graph
        pts=[(330,170),(362,148),(392,176),(366,192),(400,150)]
        lines=''.join(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{M}" stroke-opacity=".4" stroke-width="2"/>' for a,b in [(pts[0],pts[1]),(pts[1],pts[2]),(pts[2],pts[3]),(pts[0],pts[3]),(pts[1],pts[4])])
        return lines+''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="{M}" opacity=".6"/>' for x,y in pts)
    if kind=='curve':   # wear over time
        return f'<path d="M322 142 C352 144 376 154 400 192" fill="none" stroke="{M}" stroke-opacity=".65" stroke-width="3" stroke-linecap="round"/><path d="M322 194 H402" stroke="{M}" stroke-opacity=".4" stroke-width="2"/>'
    return ''

def card(fn, cat, kind, title, desc, tags, corner):
    lines=textwrap.wrap(desc, 50)[:3]
    desc_svg=''.join(f'<text x="24" y="{98+i*19}" font-family="{SANS}" font-size="13.5" fill="{T2}">{e(l)}</text>' for i,l in enumerate(lines))
    x=24; tag_svg=''
    for t in tags:
        w=len(t)*6.6+18
        tag_svg+=f'<rect x="{x}" y="160" width="{w:.0f}" height="22" rx="11" fill="#161B22" stroke="{BD}"/><text x="{x+w/2:.0f}" y="175" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{T2}">{e(t)}</text>'
        x+=w+8
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 210" width="420" height="210">
<defs>{SHEEN}<radialGradient id="g" cx="1" cy="0" r="0.9"><stop offset="0" stop-color="{O}" stop-opacity=".22"/><stop offset="1" stop-color="{O}" stop-opacity="0"/></radialGradient></defs>
<rect x="1" y="1" width="418" height="208" rx="14" fill="{BG}" stroke="{BD}"/>
<rect x="1" y="1" width="418" height="208" rx="14" fill="url(#g)"/>
{motif(kind)}
<circle cx="28" cy="31" r="4" fill="{M}"/>
<text x="40" y="35" font-family="{MONO}" font-size="11" letter-spacing="1.2" fill="{T3}">{e(cat.upper())}</text>
<text x="396" y="35" text-anchor="end" font-family="{MONO}" font-size="11" fill="{M}">{e(corner)}</text>
<text x="24" y="70" font-family="{SANS}" font-size="23" font-weight="700" fill="{T1}">{e(title)}</text>
{desc_svg}{tag_svg}
</svg>'''
    open(OUT+fn,'w').write(svg)

C=[
 ('soundreverse.svg','voice & audio','voice','SoundReverse','Upload a song, get a mastering plan. Code sets the numbers, agents explain them and a critic checks the result.',['langgraph','llm apis','fastapi'],'live ↗'),
 ('mimic.svg','agents','agents','MIMIC','Six AI personas try to use your site at once, then show where each one got stuck, with screenshots.',['langgraph','playwright','fastapi'],'code'),
 ('audio-sonic-mcp.svg','voice & audio','voice','Audio Sonic MCP','Lets AI agents read a song: its tempo, key and stems, all on your own machine.',['fastmcp','pytorch'],'open source'),
 ('zenic.svg','retrieval','agents','Zenic','Answers nutrition and exercise questions with sources, and says so when the evidence is too thin.',['langgraph','qdrant'],'video demo'),
 ('shps.svg','prediction','curve','SHPSv2','Estimates how long a structure has before it needs maintenance, and shows what drove the number.',['xgboost','keras','shap'],'demo ↗'),
 ('guru.svg','ai tutor','agents','Guru','Reads handwritten maths and physics, finds the first wrong step and points to it without giving the answer away.',['sympy','fastapi','llm apis'],'code'),
]
for c in C: card(*c)

# terminal
L=[('$','whoami'),('','ripunjay kashyap'),('','ai systems engineer & founder · bengaluru'),
   ('$','cat now.txt'),('','running fluvvo, framejar and columly'),('','building stow, a mac app for messy folders'),
   ('$','ls wins/'),('','3x-hackathon-winner \u00a0ieee-iciss-2025'),('','b.e-cse-2025'),
   ('$','cat status.txt'),('','open to ai + full-stack roles'),('','→ linkedin.com/in/ripunjay-kashyap')]
y0=100; LH=40; rows=''
for i,(p,t) in enumerate(L):
    y=y0+i*LH; d=0.35+i*0.32
    style=f' style="opacity:0;animation:s .25s {d:.2f}s forwards"' if ANIM else ''
    if p: rows+=f'<g class="k"{style}><text x="28" y="{y}" font-family="{MONO}" font-size="26" fill="{M}">❯</text><text x="62" y="{y}" font-family="{MONO}" font-size="26" fill="{T1}" font-weight="600">{e(t)}</text></g>'
    else: rows+=f'<g class="k"{style}><text x="62" y="{y}" font-family="{MONO}" font-size="26" fill="{T2}">{e(t)}</text></g>'
yc=y0+len(L)*LH; dc=0.35+len(L)*0.32
cur_style=f' style="opacity:0;animation:s .2s {dc:.2f}s forwards, b 1s {dc+0.2:.2f}s step-end infinite"' if ANIM else ''
H=yc+28
term=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 {H}" width="840" height="{H}">
<style>@keyframes s{{to{{opacity:1}}}}@keyframes b{{50%{{opacity:0}}}}@media(prefers-reduced-motion:reduce){{.k{{opacity:1!important;animation:none!important}}}}</style>
<defs>{SHEEN}<radialGradient id="g" cx="1" cy="0" r="0.8"><stop offset="0" stop-color="{O}" stop-opacity=".16"/><stop offset="1" stop-color="{O}" stop-opacity="0"/></radialGradient></defs>
<rect x="1" y="1" width="838" height="{H-2}" rx="14" fill="{BG}" stroke="{BD}"/>
<rect x="1" y="1" width="838" height="{H-2}" rx="14" fill="url(#g)"/>
<path d="M1 52 H839" stroke="{BD}"/>
<circle cx="26" cy="27" r="7" fill="#FF5F57" opacity=".85"/><circle cx="50" cy="27" r="7" fill="#FEBC2E" opacity=".85"/><circle cx="74" cy="27" r="7" fill="#28C840" opacity=".85"/>
<text x="420" y="33" text-anchor="middle" font-family="{MONO}" font-size="18" fill="{T3}">ripun@bengaluru: ~</text>
{rows}
<rect class="k" x="28" y="{yc-22}" width="15" height="28" fill="{M}"{cur_style}/>
</svg>'''
open(OUT+'terminal.svg','w').write(term)

# banner: the name on one half, a laptop made of characters on the other. Its light and shade are in laptop.txt, darkest character first in RAMP
RAMP='.:-=+*#%@'; CW,CH,LX,LY=5.0,9.2,428,14
def chars(row, col, text, opacity, size=8.6):  # every character gets its own place, so any monospace font lines up
    at=[(c,x) for x,c in enumerate(text) if c.strip()]
    return f'<text y="{LY+(row+.8)*CH:.1f}" x="{" ".join(f"{LX+(col+x)*CW:.0f}" for _,x in at)}" font-size="{size}" opacity="{opacity:.2f}">{e("".join(c for c,_ in at))}</text>' if at else ''
art=''
for r,line in enumerate(open(os.path.join(os.path.dirname(__file__),'laptop.txt')).read().splitlines()):
    for i,c in enumerate(RAMP): art+=chars(r,0,''.join(x if x==c else ' ' for x in line),.46+.54*i/8)
SCREEN=[('❯ ripun ps',1),('fluvvo      live',.92),('framejar    live',.92),('columly     live',.92),('stow        building',.92)]
SW,SX,SY=11,LX+15*CW,LY+3.1*CH
shown=''
for i,(t,o) in enumerate(SCREEN):
    style=f' style="opacity:0;animation:s .2s {.5+i*.35:.2f}s forwards"' if ANIM else ''
    at=[(c,x) for x,c in enumerate(t) if c!=' ']
    shown+=f'<g class="k"{style}><text y="{SY+i*25:.0f}" x="{" ".join(f"{SX+x*SW:.0f}" for _,x in at)}" font-size="18" font-weight="600" opacity="{o}">{e("".join(c for c,_ in at))}</text></g>'
cur=f' style="animation:b 1s step-end infinite"' if ANIM else ''
METAL=grad('lap','x1="430" y1="20" x2="800" y2="260"',[(0,3),(.22,4),(.34,5),(.46,4),(.7,3),(.86,5),(1,3)])
banner=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 304" width="840" height="304">
<style>@keyframes s{{to{{opacity:1}}}}@keyframes b{{50%{{opacity:0}}}}@media(prefers-reduced-motion:reduce){{.k{{opacity:1!important;animation:none!important}}}}</style>
<defs>{METAL}<radialGradient id="g" gradientUnits="userSpaceOnUse" cx="623" cy="140" r="330"><stop offset="0" stop-color="{O}" stop-opacity=".17"/><stop offset="1" stop-color="{O}" stop-opacity="0"/></radialGradient></defs>
<rect width="840" height="304" rx="14" fill="{BG}"/><rect width="840" height="304" rx="14" fill="url(#g)"/>
<g font-family="{SANS}"><text x="34" y="138" font-size="72" font-weight="800" letter-spacing="-2.4" fill="{T1}"><tspan>Ripunjay</tspan><tspan x="34" dy="70">Kashyap</tspan></text>
<text x="37" y="250" font-size="22" fill="{T2}">ai systems engineer &amp; founder</text></g>
<g font-family="{MONO}" fill="url(#lap)">{art}{shown}<rect class="k" x="{SX}" y="{SY+5*25-15:.0f}" width="11" height="19"{cur}/></g>
</svg>'''
open(OUT+'banner.svg','w').write(banner)
print('wrote banner, terminal and cards')
