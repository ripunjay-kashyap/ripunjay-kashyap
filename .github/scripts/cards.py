"""Draws the profile README cards (terminal + project cards) as SVGs. Runs in the profile graphs workflow."""
import textwrap, html, sys, os
OUT=os.environ.get('OUT_DIR','dist').rstrip('/')+'/'
os.makedirs(OUT, exist_ok=True)
ANIM = '--static' not in sys.argv
O='#FF5A1F'; BG='#0D1117'; BD='#30363D'; T1='#F0F6FC'; T2='#C9D1D9'; T3='#8B949E'
SANS="-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO="ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"
e=html.escape

def motif(kind):
    if kind=='voice':   # waveform bars bottom-right
        hs=[10,22,34,18,40,26,14,30,20,8]
        return ''.join(f'<rect x="{318+i*9}" y="{190-h}" width="5" height="{h}" rx="2.5" fill="{O}" opacity="{0.18+0.05*(i%3)}"/>' for i,h in enumerate(hs))
    if kind=='agents':  # node graph
        pts=[(330,170),(362,148),(392,176),(366,192),(400,150)]
        lines=''.join(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{O}" stroke-opacity=".22" stroke-width="2"/>' for a,b in [(pts[0],pts[1]),(pts[1],pts[2]),(pts[2],pts[3]),(pts[0],pts[3]),(pts[1],pts[4])])
        return lines+''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="{O}" opacity=".35"/>' for x,y in pts)
    if kind=='table':   # spreadsheet cells
        return ''.join(f'<rect x="{326+c*27}" y="{140+r*16}" width="23" height="12" rx="2.5" fill="{O}" opacity="{.4 if r==0 else .2}"/>' for r in range(4) for c in range(3))
    if kind=='curve':   # wear over time
        return f'<path d="M322 142 C352 144 376 154 400 192" fill="none" stroke="{O}" stroke-opacity=".4" stroke-width="3" stroke-linecap="round"/><path d="M322 194 H402" stroke="{O}" stroke-opacity=".22" stroke-width="2"/>'
    if kind=='waves':   # moving wallpaper
        return ''.join(f'<path d="M318 {150+i*14} q11 -12 22 0 t22 0 t22 0 t22 0" fill="none" stroke="{O}" stroke-opacity="{.42-.1*i:.2f}" stroke-width="3" stroke-linecap="round"/>' for i in range(4))
    if kind=='files':   # sorted files
        return ''.join(f'<rect x="{326+i*20}" y="{146+i*10}" width="34" height="26" rx="4" fill="{BG}" stroke="{O}" stroke-opacity="{.25+.1*i:.2f}" stroke-width="2"/>' for i in range(3))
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
<defs><radialGradient id="g" cx="1" cy="0" r="0.9"><stop offset="0" stop-color="{O}" stop-opacity=".22"/><stop offset="1" stop-color="{O}" stop-opacity="0"/></radialGradient></defs>
<rect x="1" y="1" width="418" height="208" rx="14" fill="{BG}" stroke="{BD}"/>
<rect x="1" y="1" width="418" height="208" rx="14" fill="url(#g)"/>
{motif(kind)}
<circle cx="28" cy="31" r="4" fill="{O}"/>
<text x="40" y="35" font-family="{MONO}" font-size="11" letter-spacing="1.2" fill="{T3}">{e(cat.upper())}</text>
<text x="396" y="35" text-anchor="end" font-family="{MONO}" font-size="11" fill="{O}">{e(corner)}</text>
<text x="24" y="70" font-family="{SANS}" font-size="23" font-weight="700" fill="{T1}">{e(title)}</text>
{desc_svg}{tag_svg}
</svg>'''
    open(OUT+fn,'w').write(svg)

C=[
 ('fluvvo.svg','mac app','waves','Fluvvo','Live wallpapers for Mac that move with your music.',['swift','metal'],'live ↗'),
 ('framejar.svg','creator tools','voice','Framejar','Free video and image tools for Shorts, Reels and YouTube. Your files never leave your device.',['astro','react','ffmpeg'],'live ↗'),
 ('columly.svg','data cleaning','table','Columly','An upload link that cleans your clients\' messy spreadsheets and emails you the clean file.',['next.js','postgres','llm apis'],'live ↗'),
 ('stow.svg','mac app','files','Stow','A Mac app that names and sorts the files in any messy folder.',['swift','apple intelligence'],'coming soon'),
 ('soundreverse.svg','voice & audio','voice','SoundReverse','Upload a song and AI agents return a mastering plan. A critic checks the settings and sends bad ones back.',['langgraph','llm apis','fastapi'],'live ↗'),
 ('mimic.svg','agents','agents','MIMIC','Six AI personas test your site and show where they got stuck, with the evidence.',['langgraph','playwright','fastapi'],'code'),
 ('audio-sonic-mcp.svg','voice & audio','voice','Audio Sonic MCP','Reads a song\'s tempo, key and stems so AI agents can work with it.',['fastmcp','pytorch'],'open source'),
 ('zenic.svg','retrieval','agents','Zenic','A nutrition and exercise assistant that cites its sources.',['langgraph','qdrant'],'video demo'),
 ('shps.svg','prediction','curve','SHPSv2','Estimates how long a structure has before it needs maintenance, and shows why.',['xgboost','keras','shap'],'demo ↗'),
 ('guru.svg','ai tutor','agents','Guru','Finds the first wrong step in handwritten maths and physics working, checked with SymPy, without giving the answer away.',['sympy','fastapi','llm apis'],'code'),
]
for c in C: card(*c)

# terminal
L=[('$','whoami'),('','ripunjay kashyap · ai systems engineer · bengaluru'),
   ('$','cat focus.txt'),('','ai agents, audio tools and prediction models'),('','and the apps around them'),
   ('$','ls achievements/'),('','3x-hackathon-winner   ieee-iciss-2025   b.e-cse-2025'),
   ('$','cat status.txt'),('','open to ai + full-stack roles  →  linkedin.com/in/ripunjay-kashyap')]
y0=74; rows=''
for i,(p,t) in enumerate(L):
    y=y0+i*24; d=0.35+i*0.32
    style=f' style="opacity:0;animation:s .25s {d:.2f}s forwards"' if ANIM else ''
    if p: rows+=f'<g{style}><text x="28" y="{y}" font-family="{MONO}" font-size="14" fill="{O}">❯</text><text x="48" y="{y}" font-family="{MONO}" font-size="14" fill="{T1}" font-weight="600">{e(t)}</text></g>'
    else: rows+=f'<g{style}><text x="48" y="{y}" font-family="{MONO}" font-size="14" fill="{T2}">{e(t)}</text></g>'
yc=y0+len(L)*24; dc=0.35+len(L)*0.32
cur_style=f' style="opacity:0;animation:s .2s {dc:.2f}s forwards, b 1s {dc+0.2:.2f}s step-end infinite"' if ANIM else ''
H=yc+28
term=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 {H}" width="840" height="{H}">
<style>@keyframes s{{to{{opacity:1}}}}@keyframes b{{50%{{opacity:0}}}}</style>
<defs><radialGradient id="g" cx="1" cy="0" r="0.8"><stop offset="0" stop-color="{O}" stop-opacity=".16"/><stop offset="1" stop-color="{O}" stop-opacity="0"/></radialGradient></defs>
<rect x="1" y="1" width="838" height="{H-2}" rx="14" fill="{BG}" stroke="{BD}"/>
<rect x="1" y="1" width="838" height="{H-2}" rx="14" fill="url(#g)"/>
<path d="M1 44 H839" stroke="{BD}"/>
<circle cx="26" cy="23" r="6" fill="#FF5F57" opacity=".85"/><circle cx="46" cy="23" r="6" fill="#FEBC2E" opacity=".85"/><circle cx="66" cy="23" r="6" fill="#28C840" opacity=".85"/>
<text x="420" y="27" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{T3}">ripun@bengaluru: ~</text>
{rows}
<rect x="28" y="{yc-13}" width="9" height="17" fill="{O}"{cur_style}/>
</svg>'''
open(OUT+'terminal.svg','w').write(term)
print('wrote cards + terminal')
