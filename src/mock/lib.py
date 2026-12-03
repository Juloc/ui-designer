# Shared parts of the mock generator: the shell of the base (side menu, head, pill) and the kit's small parts as functions.
# Every text and every name in the mocks is made up (example.com, invented people). Run: python3 -I src/mock/gen.py (from the repository root).
import re, html as _h

KIT = '../../kit/'
_icons = open('src/kit/icons.svg').read()
SPRITE = '<svg class="sprite" width="0" height="0" aria-hidden="true" focusable="false">' + _icons[_icons.find('<symbol'):_icons.rfind('</svg>')] + '</svg>'


def esc(s):
    return _h.escape(s, quote=True)


def ic(name, cls=''):
    return '<svg class="icon%s" aria-hidden="true" focusable="false"><use href="#%s"></use></svg>' % (' ' + cls if cls else '', name)


def shell(app, icon, hue, places, current, body, avatar, person, title_phone=''):
    """places: [(icon, label, foot?)]; current: label of the place the page belongs to."""
    main = [p for p in places if not p[2]]
    foot = [p for p in places if p[2]]
    nav = lambda ps: ''.join('<a class="nav-item" href="#"%s>%s<span>%s</span></a>' % (' aria-current="page"' if l == current else '', ic(i), l) for i, l, _ in ps)
    tabs = ''.join('<a class="tab" href="#"%s><span class="tab-pill">%s</span><span>%s</span></a>' % (' aria-current="page"' if l == current else '', ic(i), l) for i, l, _ in places)
    return ('<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>%s</title><link rel="stylesheet" href="%stokens.css"><link rel="stylesheet" href="%skit.css"><link rel="stylesheet" href="../mock.css">'
            '<style>:root{--accent-hue:%d}</style></head><body>%s'
            '<div class="shell"><a class="skip" href="#main">Zum Inhalt</a>'
            '<aside class="side"><a class="brand" href="#"><span class="btile">%s</span><b>%s</b></a>'
            '<nav class="nav" aria-label="Navigation">%s</nav><nav class="nav nav-foot" aria-label="Navigation">%s</nav>'
            '<button class="person" type="button"><span class="avatar">%s</span><span class="person-name">%s</span>%s</button></aside>'
            '<div class="shell-body"><header class="shell-head"><a class="head-brand" href="#"><span class="btile">%s</span><b>%s</b></a>'
            '<div class="shell-title" aria-hidden="true">%s</div><span class="grow"></span><button class="person-button" type="button" aria-label="Personenmenü"><span class="avatar">%s</span></button></header>'
            '<main class="shell-main" id="main" tabindex="-1">%s</main></div>'
            '<div class="pill"><nav class="shell-tabs" aria-label="Navigation"><div class="tabs-scroll">%s</div></nav></div></div>'
            '<script src="%skit.js"></script></body></html>') % (
        esc(app), KIT, KIT, hue, SPRITE, ic(icon), esc(app), nav(main), nav(foot), esc(avatar), esc(person), ic('more'),
        ic(icon), esc(app), esc(title_phone), esc(avatar), body, tabs, KIT)


def head(title, sub=None, actions='', back=None):
    b = ('<a class="btn ghost icon-only page-back" href="#" aria-label="Zurück" title="Zurück">%s</a>' % ic('left')) if back else ''
    return ('<div class="page-head">%s<div class="page-head-text"><h1 class="page-title">%s</h1>%s</div>%s</div>'
            % (b, esc(title), ('<p class="page-sub">%s</p>' % esc(sub)) if sub else '', ('<div class="page-actions">%s</div>' % actions) if actions else ''))


def btn(label, kind='', icon=None, extra=''):
    return '<button class="btn%s" type="button"%s>%s%s</button>' % ((' ' + kind) if kind else '', extra, ic(icon) if icon else '', esc(label))


def ibtn(icon, label, kind='ghost'):
    return '<button class="btn %s icon-only" type="button" aria-label="%s" title="%s">%s</button>' % (kind, esc(label), esc(label), ic(icon))


def card(title, *parts, cls='card pad stack'):
    return '<section class="%s">%s%s</section>' % (cls, ('<h2 class="ct">%s</h2>' % esc(title)) if title else '', ''.join(parts))


def muted(t):
    return '<p class="muted">%s</p>' % esc(t)


def notice(text, kind='', icon=None, extra=''):
    icon = icon or {'warn': 'alert', 'danger': 'alert', 'ok': 'check-circle'}.get(kind, 'info')
    return '<div class="notice%s" role="note">%s<div class="notice-text">%s</div></div>' % ((' ' + kind) if kind else '', ic(icon), text + extra)


def badge(text, kind=''):
    return '<span class="badge%s">%s</span>' % ((' ' + kind) if kind else '', esc(text))


def row(title, subs=(), lead=None, end='', tone='', tag='div'):
    """A list row: a tile, name and second lines, then what stands at the end."""
    dot = ('<span class="dot%s">%s</span>' % ((' ' + tone) if tone else '', ic(lead))) if lead else ''
    g = '<div class="g"><span class="rn">%s</span>%s</div>' % (title, ''.join('<span class="rm">%s</span>' % s for s in subs))
    return '<li><%s class="row wrap">%s%s%s</%s></li>' % (tag, dot, g, end, tag)


def ul(*rows):
    return '<ul class="list lines">%s</ul>' % ''.join(rows)


def field(label, name, value='', typ='text', hint=None, ph='', extra=''):
    h = ('<p class="field-hint">%s</p>' % esc(hint)) if hint else ''
    return '<div class="field"><label for="f-%s">%s</label><input class="input" id="f-%s" name="%s" type="%s" value="%s" placeholder="%s"%s>%s</div>' % (name, esc(label), name, name, typ, esc(value), esc(ph), extra, h)


def area(label, name, value='', hint=None, rows=3):
    h = ('<p class="field-hint">%s</p>' % esc(hint)) if hint else ''
    return '<div class="field"><label for="f-%s">%s</label><textarea class="textarea" id="f-%s" name="%s" rows="%d">%s</textarea>%s</div>' % (name, esc(label), name, name, rows, esc(value), h)


def select(label, name, options, value, hint=None, disabled=False):
    o = ''.join('<option value="%s"%s>%s</option>' % (esc(v), ' selected' if v == value else '', esc(t)) for v, t in options)
    h = ('<p class="field-hint">%s</p>' % esc(hint)) if hint else ''
    return '<div class="field"><label for="f-%s">%s</label><select class="select" id="f-%s" name="%s"%s>%s</select>%s</div>' % (name, esc(label), name, name, ' disabled' if disabled else '', o, h)


def switch(label, name, checked=False, hint=None, disabled=False):
    h = ('<span class="field-hint">%s</span>' % esc(hint)) if hint else ''
    return ('<label class="switch reverse"><input type="checkbox" role="switch" name="%s" value="1"%s%s><span class="sw"></span>'
            '<span class="switch-text"><span>%s</span>%s</span></label>') % (name, ' checked' if checked else '', ' disabled' if disabled else '', esc(label), h)


def pair(*fields):
    return '<div class="cluster">%s</div>' % ''.join('<div class="grow">%s</div>' % f for f in fields)


def form(*parts):
    return '<form class="stack" onsubmit="return false">%s</form>' % ''.join(parts)


def chips(items):
    """items: [(label, on)] -> a row of chips."""
    return '<div class="chips swipe" role="group">%s</div>' % ''.join('<a class="chip%s" href="#"%s>%s</a>' % (' on' if on else '', ' aria-current="true"' if on else '', esc(l)) for l, on in items)


def facts(*pairs):
    return '<dl class="facts">%s</dl>' % ''.join('<dt>%s</dt><dd>%s</dd>' % (esc(k), v) for k, v in pairs)


def empty(icon, title, text, action=''):
    return '<div class="empty"><div class="empty-mark">%s</div><h2 class="empty-title">%s</h2><p class="empty-text">%s</p>%s</div>' % (ic(icon), esc(title), esc(text), action)


def segmented(name, label, opts, value):
    o = ''.join('<label><input type="radio" name="%s" value="%s"%s><span>%s%s</span></label>' % (name, v, ' checked' if v == value else '', ic(i), esc(t)) for v, t, i in opts)
    return '<div class="field"><span class="field-label">%s</span><div class="mini" role="radiogroup" aria-label="%s"><span class="thumb" aria-hidden="true"></span>%s</div></div>' % (esc(label), esc(label), o)
