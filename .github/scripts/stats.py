"""Draws the profile graphs (contributions, commit hours, languages) as SVGs in dist/.
Runs in the snake workflow with GITHUB_TOKEN. No dependencies beyond the standard library.
Local preview: python3 stats.py --data data.json"""
import json, os, sys, urllib.request, datetime as dt, html
from collections import Counter

USER = os.environ.get('GH_USER', 'ripunjay-kashyap')
OUT = os.environ.get('OUT_DIR', 'dist')
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
O, BG, BD, T1, T2, T3 = '#FF5A1F', '#0D1117', '#30363D', '#F0F6FC', '#C9D1D9', '#8B949E'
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
    q = '''query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{weeks{contributionDays{date contributionCount}}}}
      repositories(ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC,first:100){nodes{name languages(first:10,orderBy:{field:SIZE,direction:DESC}){edges{size node{name}}}}}}}'''
    u = gh('https://api.github.com/graphql', {'query': q, 'variables': {'u': USER}})['data']['user']
    days = {d['date']: d['contributionCount'] for w in u['contributionsCollection']['contributionCalendar']['weeks'] for d in w['contributionDays']}
    langs = Counter()
    for r in u['repositories']['nodes']:
        for ed in r['languages']['edges']:
            langs[ed['node']['name']] += ed['size']
    hours = Counter()
    for r in u['repositories']['nodes']:
        try:
            for c in gh(f"https://api.github.com/repos/{USER}/{r['name']}/commits?author={USER}&per_page=100"):
                t = dt.datetime.fromisoformat(c['commit']['author']['date'].replace('Z', '+00:00')).astimezone(IST)
                hours[t.hour] += 1
        except Exception as ex:  # empty repos return 409
            print('skip', r['name'], ex)
    return days, dict(langs), dict(hours)


def frame(w, h, title, sub=''):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            f'<defs><radialGradient id="g" cx="1" cy="0" r="0.85"><stop offset="0" stop-color="{O}" stop-opacity=".16"/><stop offset="1" stop-color="{O}" stop-opacity="0"/></radialGradient>'
            f'<linearGradient id="bar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{O}"/><stop offset="1" stop-color="#7A2C10"/></linearGradient></defs>'
            f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14" fill="{BG}" stroke="{BD}"/><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14" fill="url(#g)"/>'
            f'<circle cx="28" cy="31" r="4" fill="{O}"/><text x="40" y="35" font-family="{MONO}" font-size="11" letter-spacing="1.2" fill="{T3}">{e(title.upper())}</text>'
            + (f'<text x="{w-24}" y="35" text-anchor="end" font-family="{MONO}" font-size="11" fill="{O}">{e(sub)}</text>' if sub else ''))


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
    last = None
    for i in range(len(weeks)):
        mo = dt.date.fromisoformat(ds[i * 7]).strftime('%b').lower()
        if mo != last and i < len(weeks) - 2:
            s += f'<text x="{x0 + i * cw:.1f}" y="{y0 + 18}" font-family="{MONO}" font-size="10" fill="{T3}">{mo}</text>'
        last = mo
    return s + '</svg>'


def hours_svg(hours):
    W, H = 410, 260
    tot = sum(hours.values()) or 1
    peak = max(range(24), key=lambda h: hours.get(h, 0))
    def lab(h): return f'{(h % 12) or 12} {"am" if h < 12 else "pm"}'
    s = frame(W, H, 'when i commit · ist', f'peak {lab(peak)}')
    night = sum(hours.get(h, 0) for h in list(range(22, 24)) + list(range(0, 5))) / tot
    note = f'{night:.0%} of commits between 10 pm and 5 am'
    s += f'<text x="24" y="70" font-family="{SANS}" font-size="15" font-weight="600" fill="{T1}">{e(note)}</text>'
    x0, y0, cw, ch = 24, 212, (W - 48) / 24, 110
    m = max(hours.values()) if hours else 1
    for h in range(24):
        v = hours.get(h, 0); bh = max(2, v / m * ch) if v else 2
        s += f'<rect x="{x0 + h * cw + 1.5:.1f}" y="{y0 - bh:.1f}" width="{cw - 3:.1f}" height="{bh:.1f}" rx="2.5" fill="{"url(#bar)" if v else "#21262D"}"/>'
    for h in (0, 6, 12, 18):
        s += f'<text x="{x0 + h * cw:.1f}" y="{y0 + 18}" font-family="{MONO}" font-size="10" fill="{T3}">{lab(h)}</text>'
    return s + '</svg>'


def langs_svg(langs):
    W, H = 410, 260
    skip = {'Jupyter Notebook', 'HTML', 'CSS', 'Dockerfile', 'Makefile', 'Shell', 'Procfile', 'Mako'}
    ranked = [(k, v) for k, v in sorted(langs.items(), key=lambda kv: -kv[1]) if k not in skip]
    allv = sum(v for _, v in ranked) or 1
    items = [(k, v) for k, v in ranked if v / allv >= 0.01][:6]
    tot = sum(v for _, v in items) or 1
    s = frame(W, H, 'top languages', 'public repos')
    shades = [O, '#E04E1B', '#B83F14', '#8F3212', '#6B2610', '#4A1C0B']
    x = 24
    for i, (k, v) in enumerate(items):
        w = (W - 48) * v / tot
        s += f'<rect x="{x:.1f}" y="56" width="{max(w - 2, 1):.1f}" height="10" rx="3" fill="{shades[i]}"/>'; x += w
    for i, (k, v) in enumerate(items):
        y = 98 + (i % 3) * 32; cx = 24 + (i // 3) * 190
        s += f'<circle cx="{cx + 5}" cy="{y - 4}" r="5" fill="{shades[i]}"/>'
        s += f'<text x="{cx + 18}" y="{y}" font-family="{SANS}" font-size="14" font-weight="600" fill="{T1}">{e(k.lower())}</text>'
        s += f'<text x="{cx + 168}" y="{y}" text-anchor="end" font-family="{MONO}" font-size="12" fill="{T3}">{v / tot:.0%}</text>'
    s += f'<text x="24" y="{H - 24}" font-family="{MONO}" font-size="11" fill="{T3}">by code size, excluding notebooks and markup</text>'
    return s + '</svg>'


if __name__ == '__main__':
    if '--data' in sys.argv:
        d = json.load(open(sys.argv[sys.argv.index('--data') + 1])); days, langs, hours = d['days'], d['langs'], {int(k): v for k, v in d['hours'].items()}
    else:
        days, langs, hours = fetch()
    os.makedirs(OUT, exist_ok=True)
    for name, svg in (('activity.svg', activity_svg(days)), ('hours.svg', hours_svg(hours)), ('languages.svg', langs_svg(langs))):
        open(os.path.join(OUT, name), 'w').write(svg); print('wrote', name)
