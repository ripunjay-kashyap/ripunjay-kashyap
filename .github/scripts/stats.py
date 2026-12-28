"""Draws the contributions graph as an SVG in dist/.
Runs in the snake workflow with GITHUB_TOKEN. No dependencies beyond the standard library.
Local preview: python3 stats.py --data data.json"""
import json, os, sys, urllib.request, datetime as dt, html
from accent import FLAT, ROD, SHEEN

USER = os.environ.get('GH_USER', 'ripunjay-kashyap')
OUT = os.environ.get('OUT_DIR', 'dist')
O, BG, BD, T1, T2, T3 = FLAT, '#0D1117', '#30363D', '#F0F6FC', '#C9D1D9', '#8B949E'
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"
e = html.escape


def gh(url, body=None):
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body else None,
                                 headers={'Authorization': f"bearer {os.environ['GITHUB_TOKEN']}", 'User-Agent': USER,
                                          'Accept': 'application/vnd.github+json'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def fetch():
    q = 'query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}'
    u = gh('https://api.github.com/graphql', {'query': q, 'variables': {'u': USER}})['data']['user']
    return {d['date']: d['contributionCount'] for w in u['contributionsCollection']['contributionCalendar']['weeks'] for d in w['contributionDays']}


def frame(w, h, title, sub=''):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            f'<defs><radialGradient id="g" cx="1" cy="0" r="0.85"><stop offset="0" stop-color="{O}" stop-opacity=".16"/><stop offset="1" stop-color="{O}" stop-opacity="0"/></radialGradient>'
            f'{SHEEN}{ROD}</defs>'
            f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14" fill="{BG}" stroke="{BD}"/><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14" fill="url(#g)"/>'
            f'<circle cx="28" cy="31" r="4" fill="url(#m)"/><text x="40" y="35" font-family="{MONO}" font-size="11" letter-spacing="1.2" fill="{T3}">{e(title.upper())}</text>'
            + (f'<text x="{w-24}" y="35" text-anchor="end" font-family="{MONO}" font-size="11" fill="url(#m)">{e(sub)}</text>' if sub else ''))


def streaks(days):
    ds = sorted(days); longest = cur = run = 0
    for d in ds:
        run = run + 1 if days[d] else 0
        longest = max(longest, run)
    today = ds[-1]; i = len(ds) - 1
    if days[today] == 0: i -= 1          # today isn't over yet
    while i >= 0 and days[ds[i]]: cur += 1; i -= 1
    return cur, longest


def activity_svg(days):
    ds = sorted(days)[-364:]
    weeks = [sum(days[d] for d in ds[i:i + 7]) for i in range(0, len(ds), 7)]
    total = sum(days[d] for d in ds); active = sum(1 for d in ds if days[d])
    cur, longest = streaks({d: days[d] for d in ds})
    best = max(ds, key=lambda d: days[d]); bd = dt.date.fromisoformat(best)
    W, H = 840, 300
    s = frame(W, H, 'contributions · last 12 months', 'updated daily')
    stats = [(f'{total}', 'contributions'), (f'{active}', 'active days'), (f'{longest}d', 'longest streak'), (f'{days[best]}', f'best day · {bd:%b %-d}'.lower())]
    for i, (v, l) in enumerate(stats):
        x = 28 + i * 200
        s += f'<text x="{x}" y="84" font-family="{SANS}" font-size="30" font-weight="700" fill="{T1}">{e(v)}</text>'
        s += f'<text x="{x}" y="104" font-family="{MONO}" font-size="11" fill="{T3}">{e(l)}</text>'
    x0, y0, cw, ch = 28, 268, (W - 56) / len(weeks), 130
    m = max(weeks) or 1
    s += f'<line x1="{x0}" y1="{y0}" x2="{W-28}" y2="{y0}" stroke="{BD}"/>'
    for i, v in enumerate(weeks):
        h = max(2, v / m * ch) if v else 2
        s += f'<rect x="{x0 + i * cw + 1.5:.1f}" y="{y0 - h:.1f}" width="{cw - 3:.1f}" height="{h:.1f}" rx="2.5" fill="{"url(#bar)" if v else "#21262D"}"/>'
    months = [dt.date.fromisoformat(d).strftime('%b').lower() for d in ds[::7]]
    last = None
    for i, mo in enumerate(months):
        if mo != last and months[i:i + 3] == [mo] * 3:  # a month cut short at either end has no room for its name
            s += f'<text x="{x0 + i * cw:.1f}" y="{y0 + 18}" font-family="{MONO}" font-size="10" fill="{T3}">{mo}</text>'
        last = mo
    return s + '</svg>'


if __name__ == '__main__':
    days = json.load(open(sys.argv[sys.argv.index('--data') + 1]))['days'] if '--data' in sys.argv else fetch()
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, 'activity.svg'), 'w').write(activity_svg(days)); print('wrote activity.svg')
