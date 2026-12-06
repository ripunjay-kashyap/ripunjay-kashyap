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
    if kind=='hack':    # clock ring
        return f'<circle cx="368" cy="166" r="24" fill="none" stroke="{O}" stroke-opacity=".25" stroke-width="4"/><path d="M368 166 L368 150 M368 166 L380 172" stroke="{O}" stroke-opacity=".4" stroke-width="3" stroke-linecap="round"/>'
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
 ('soundreverse.svg','voice & audio','voice','SoundReverse','Reverse-engineers the EQ, compression and gain used to master a track, from stems.',['langgraph','demucs','modal'],'live ↗'),
 ('audio-sonic-mcp.svg','voice & audio','voice','Audio Sonic MCP','MCP server that pulls tempo, key, stems and a CLAP embedding from any song. Offline, no API keys.',['fastmcp','pytorch','clap'],'mcp'),
 ('zerotrust.svg','voice & audio','voice','ZeroTrust Wire','Listens to a live call, fact-checks claims as they are said, and talks back. Self-hosted Kokoro TTS on a T4, ~250 ms.',['websockets','kokoro-82m','modal'],'live ↗'),
 ('voicepraxis.svg','voice · hackathon','voice','VoicePraxis','Narrated work video in, robot training labels out: word-level transcripts, steps and the why behind each one.',['stt','next.js','python'],'built in 1 day'),
 ('mimic.svg','agents','agents','MIMIC','Six AI personas test your site in parallel and report where they got stuck, with screenshots.',['langgraph','playwright','fastapi'],'live ↗'),
 ('zenic.svg','retrieval','agents','Zenic','Nutrition RAG that cites sources and says when it does not know. RAGAS faithfulness 0.937.',['bm25 + rerank','qdrant','ragas'],'demo ↗'),
 ('quidly.svg','hackathon','hack','Quidly','Job board where companies lose a $5 deposit if they ghost an applicant for 72 hours.',['paypal','fastify','postgres'],'paypal ai hack'),
 ('g-valuate.svg','hackathon','hack','G-valuate','One-button check for "digital arrest" scam calls, built for parents and first-time phone users.',['gemini','next.js','tts'],'promptwars blr'),
]
for c in C: card(*c)

# terminal
L=[('$','whoami'),('','ripunjay kashyap · ai + backend engineer · bengaluru'),
   ('$','cat focus.txt'),('','voice ai: stt + tts pipelines, self-hosted speech models on gpu'),('','also: multi-agent pipelines, rag with evals, backends that don\'t time out'),
   ('$','ls achievements/'),('','3x-hackathon-winner   ieee-iciss-2025   b.e-cse-2025'),
   ('$','cat status.txt'),('','open to ai + backend roles  →  linkedin.com/in/ripunjay-kashyap')]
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
