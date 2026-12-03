# Makes the static mocks of the Finanzen pages: python3 -I src/mock/finance/gen.py (run in the repository root).
# Kit markup only (classes of src/kit/kit.css); mock.css holds the few layout helpers and the accent-hue colours of the series.
# The structure of every page follows finance/docs/PAGES.md (what the app has), the data is made up.
import re, os, math
HERE = 'src/mock/finance/'
SPR = open('src/kit/icons.svg').read()

def ic(n, cls='icon'): return f'<svg class="{cls}" aria-hidden="true" focusable="false"><use href="#{n}"></use></svg>'
def attr(s): return s.replace('"', '&quot;')

# ---------- the places of the menu (PAGES.md: the menu of the whole app) ----------
PLACES = [('start', 'Start', 'home'), ('konten', 'Konten', 'bank'), ('buchungen', 'Buchungen', 'list'), ('planung', 'Planung', 'clock'),
          ('vermoegen', 'Vermögen', 'coin'), ('analyse', 'Analyse', 'activity')]
FOOT = ('einstellungen', 'Einstellungen', 'sliders')

def shell(cur, title, body, bar=None, back=None):
    nav = ''.join(f'<a class="nav-item" href="{k}.html"{" aria-current=\"page\"" if k == cur else ""}>{ic(i)}<span>{t}</span></a>' for k, t, i in PLACES)
    k, t, i = FOOT
    foot = f'<a class="nav-item" href="{k}.html"{" aria-current=\"page\"" if k == cur else ""}>{ic(i)}<span>{t}</span></a>'
    tabs = ''.join(f'<a class="tab" href="{k}.html"{" aria-current=\"page\"" if k == cur else ""}><span class="tab-pill">{ic(i)}</span><span>{t}</span></a>' for k, t, i in PLACES + [FOOT])
    brand = lambda c: f'<a class="{c}" href="start.html"><span class="btile">{ic("wallet")}</span><b>Finanzen</b></a>'
    backb = f'<a class="btn ghost icon-only" href="{back}" aria-label="Zurück" title="Zurück">{ic("left")}</a>' if back else ''
    act = ''
    if bar:
        add, more = bar
        extra = ''.join(f'<a class="btn" href="#">{x}</a>' for x in (more or []))
        act = f'<div class="pill-act" role="region" aria-label="Aktionen"><a class="btn go pill-add" href="#">{ic("plus")}<span>{add}</span></a>' + \
              (f'<button class="btn outline icon-only pill-more-btn" type="button" aria-label="Mehr" title="Mehr">{ic("more")}</button><div class="menu pill-more" id="pill-more" popover>{extra}</div>' if more else '') + '</div>'
    return f'''<div class="shell"><a class="skip" href="#main">Zum Inhalt</a>
<aside class="side">{brand("brand")}<nav class="nav" aria-label="Menü">{nav}</nav><nav class="nav nav-foot" aria-label="Menü">{foot}</nav>
<button class="person" type="button"><span class="avatar">J</span><span class="person-name">julia</span>{ic("more")}</button></aside>
<div class="shell-body"><header class="shell-head{" has-back" if back else ""}">{backb}{brand("head-brand")}<div class="shell-title" aria-hidden="true">{title}</div><span class="grow"></span><button class="person-button" type="button" aria-label="Menü der Person"><span class="avatar">J</span></button></header>
<main class="shell-main" id="main" tabindex="-1">{body}</main></div>
<div class="pill"><nav class="shell-tabs" aria-label="Menü"><div class="tabs-scroll">{tabs}</div></nav>{act}</div></div>'''

# ---------- small parts ----------
def capsule(items, cur):
    return '<nav class="capsule swipe" aria-label="Bereich">' + ''.join(f'<a class="capsule-item" href="{h}"{" aria-current=\"page\"" if t == cur else ""}>{t}</a>' for t, h in items) + '</nav>'
PLAN = [('Verträge', 'vertraege.html'), ('Budgets', 'budgets.html'), ('Prognose', 'prognose.html')]
ANAL = [('Auswertung', 'analyse.html'), ('Sammlungen', '#')]

def card(inner, cls='card pad stack', title=None):
    return f'<section class="{cls}">' + (f'<h2 class="ct">{title}</h2>' if title else '') + inner + '</section>'
def mark(icon=None, cat=0, txt=None, cls='av-row'):
    return f'<span class="avatar {cls} cat-{cat} cat-soft" aria-hidden="true">{ic(icon) if icon else txt}</span>'
def row(m, name, sub, end='', tag='', cls='row wrap'):
    return f'<li><div class="{cls}">{m}<div class="g"><span class="rn">{name}</span><span class="rm">{sub}</span></div>{tag}{end}</div></li>'
def amt(v, plus=False):
    return f'<span class="rn{" inc" if plus else ""}">{v}</span>'
def badge(t, k='no'): return f'<span class="badge {k}">{t}</span>'
def trio(items, n=None):
    c = {1: ' n1', 2: ' n2', 4: ' n4'}.get(len(items), '') if n is None else n
    out = ''
    for it in items:
        v, l = it[0], it[1]; ch = it[2] if len(it) > 2 else ''
        out += f'<div><b>{v}{ch}</b><span>{l}</span></div>'
    return f'<div class="trio{c}" role="group">{out}</div>'
def change(txt, d='up', tone=''): return f'<span class="number-change {d} {tone}">{ic(d)}{txt}</span>'
def meter(label, text, pct, tone='', cat=None, mark=None):
    c = (' ' + tone if tone else '') + (f' cat-{cat}' if cat is not None else '')
    return f'<div class="meter-row{c}" role="meter" aria-label="{attr(label)}" aria-valuemin="0" aria-valuemax="100" aria-valuenow="{pct}"><div class="meter-head"><span class="meter-label">{label}</span><span class="meter-text">{text}</span></div><span class="meter"><i class="mfill meter-w-{min(pct,100)}"></i>' + (f'<i class="mark meter-m-{mark}"></i>' if mark else '') + '</span></div>'
def spark(vals, tone=''):
    lo, hi = min(vals), max(vals); n = len(vals)
    pts = [(i * 100 / (n - 1), 29 - (v - lo) / ((hi - lo) or 1) * 25) for i, v in enumerate(vals)]
    d = ' L'.join(f'{x:.2f} {y:.2f}' for x, y in pts)
    return f'<svg class="spark {tone}" viewBox="0 0 100 32" preserveAspectRatio="none" focusable="false" aria-hidden="true"><path class="sp-area" d="M{d} L100 32 L0 32 Z"></path><path class="sp-line" d="M{d}"></path></svg>'
def chips(items, cur=None):
    return '<div class="chips swipe" role="group">' + ''.join(f'<a class="chip{" on" if t == cur or (isinstance(cur, list) and t in cur) else ""}" href="#">{t}</a>' for t in items) + '</div>'
def toolbar(ph='Suchen', filt='Filter', chipsx='', more=False):
    return f'<div class="list-bar" role="search"><div class="list-bar-row"><div class="search list-bar-search">{ic("search")}<input class="input" type="search" placeholder="{ph}" aria-label="{ph}"></div>' + \
        (f'<a class="btn" href="#">{ic("filter")}<span>{filt}</span></a>' if filt else '') + (f'<button class="btn ghost icon-only" type="button" aria-label="Mehr" title="Mehr">{ic("more")}</button>' if more else '') + f'</div>{chipsx}</div>'
def active(chs):
    return '<div class="list-bar-chips" role="list">' + ''.join(f'<span class="chip on list-bar-chip" role="listitem"><span>{c}</span><a class="chip-x" href="#">{ic("x")}</a></span>' for c in chs) + '</div>'
def notice(t, k='', i='info'): return f'<div class="notice {k}" role="note">{ic(i)}<div class="notice-text">{t}</div></div>'
def sect(t): return f'<h2 class="section-title">{t}</h2>'
def fold(title, sub, inner, extra='', lead='', open_=True):
    return f'<details class="panel fold-card"{" open" if open_ else ""}><summary class="fold-toggle">{ic("down","icon fold-chevron")}{lead}<span class="fold-text"><strong>{title}</strong><span>{sub}</span></span>' + \
        (f'<div class="fold-extra">{extra}</div>' if extra else '') + f'</summary><div class="fold-body">{inner}</div></details>'
def day(label, val, rows, cls=''):
    return f'<section class="day {cls}"><h3 class="day-head"><span class="day-label{" today" if "today" in cls else ""}">{label}</span><span class="day-value">{val}</span></h3><ul class="day-rows">{rows}</ul></section>'
def drow(m, title, sub, amount, exp=False):
    return f'<li class="day-item"><a class="day-row{" day-expected" if exp else ""}" href="#"><span class="day-lead has-mark">{m}</span><span class="day-text"><span class="day-title">{title}</span><span class="day-sub">{sub}</span></span><span class="day-amount">{amount}</span></a></li>'
def inc(v): return f'<span class="inc">{v}</span>'
def tile(m, name, sub, end='', tag=''):
    return f'<div class="row wrap">{m}<div class="g"><span class="rn">{name}</span><span class="rm">{sub}</span></div>{tag}{end}</div>'
def empty_none(): return ''
def lv(name, hint='', ctrl=''):
    return f'<div class="lv"><div><div class="rn">{name}</div>' + (f'<div class="rm">{hint}</div>' if hint else '') + f'</div>{ctrl}</div>'
def sw(on): return f'<button class="sw" role="switch" aria-checked="{"true" if on else "false"}"></button>'

# ---------- charts (the kit's chart look; series colours come from the accent hue in mock.css) ----------
def smooth(pts):
    d = f'M{pts[0][0]:.2f} {pts[0][1]:.2f}'
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        cx = (x0 + x1) / 2; d += f' C{cx:.2f} {y0:.2f} {cx:.2f} {y1:.2f} {x1:.2f} {y1:.2f}'
    return d
def chart_frame(title, legend, svg, ylabels, xlabels, h=190, extra=''):
    leg = ''.join(f'<span class="ch-key"><i class="ch-swatch ch-s{s}"></i>{n}</span>' for s, n in legend)
    ys = ''.join(f'<span class="ch-y-{g}">{t}</span>' for g, t in zip((75, 50, 25), ylabels))
    guides = ''.join(f'<path class="ch-guide" d="M0 {100-g}H100"></path>' for g in (25, 50, 75))
    xs = ''
    for i, t in enumerate(xlabels):
        p = round(i / (len(xlabels) - 1) * 100); k = ' first' if i == 0 else (' last' if i == len(xlabels) - 1 else '')
        xs += f'<span class="ch-x-{p}{k}">{t}</span>'
    hh = f' ch-h-{h}' if h != 190 else ''
    return f'''<figure class="panel chart"><figcaption class="ch-head"><strong>{title}</strong></figcaption><div class="ch-legend" role="group">{leg}</div>{extra}
<b-chart class="ch-body ch-yw-6"><div class="ch-plot{hh}" role="group"><div class="ch-y" aria-hidden="true">{ys}</div><svg class="ch-svg" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true" focusable="false">{guides}{svg}</svg></div><div class="ch-axis" aria-hidden="true">{xs}</div></b-chart></figure>'''
def area(vals, top, s, lo=0):
    n = len(vals); Y = lambda v: 100 - (v - lo) / (top - lo) * 100
    up = [(i * 100 / (n - 1), Y(v)) for i, v in enumerate(vals)]
    base = Y(max(lo, 0))
    d = smooth(up) + f' L100 {base:.2f} L0 {base:.2f} Z'
    return f'<path class="ch-layer ch-s{s}" d="{d}"></path>'

# ---------- write ----------
PAGES = {}
def page(key, cur, title, body, bar=None, back=None):
    PAGES[key] = (title, shell(cur, title, body, bar, back))

exec(open(HERE + 'pages.py').read())

def write(key, title, inner):
    used = sorted(set(re.findall(r'<use href="#([a-z0-9-]+)"', inner)))
    syms = ''.join(re.findall(r'<symbol id="%s".*?</symbol>' % re.escape(u), SPR, re.S)[0] for u in used)
    html = f'''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Finanzen · {title}</title>
<link rel="stylesheet" href="../../kit/tokens.css">
<link rel="stylesheet" href="../../kit/kit.css">
<link rel="stylesheet" href="mock.css">
</head>
<body>
<svg class="sprite" width="0" height="0" aria-hidden="true" focusable="false">{syms}</svg>
{inner}
<script src="../../kit/kit.js"></script>
</body>
</html>
'''
    open(HERE + key + '.html', 'w').write(html)

for k, (t, inner) in PAGES.items(): write(k, t, inner)
print(list(PAGES))
