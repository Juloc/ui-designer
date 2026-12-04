# Makes the pages of "Base 1.6 (Vorschlag)": python3 designer/src/base16-gen.py  (then designer/src/build.py).
# Every frame is a small real page of the kit in live/base16/f/; the five mock pages embed them as iframes, so the kit's own media queries (375 px, 900 px) decide the layout.
import os, html
O = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'live', 'base16')
os.makedirs(O + '/f', exist_ok=True)

def ic(n, cls=''):
    return '<svg class="icon %s" aria-hidden="true" focusable="false"><use href="../icons.svg#%s"></use></svg>' % (cls, n)

def frame_doc(title, body, extra_head='', bodycls=''):
    return ('<!doctype html>\n<html lang="de">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>%s</title>\n'
            '<link rel="stylesheet" href="../tokens.css">\n<link rel="stylesheet" href="../kit.css">\n<link rel="stylesheet" href="../proposal.css">\n%s</head>\n<body class="%s">\n%s\n</body>\n</html>\n') % (title, extra_head, bodycls, body)

def save(name, doc):
    open(O + '/' + name, 'w').write(doc)

# ---------- the shell, written as the base writes it (Shell.cs) ----------
APP_PLACES = [('Routen', 'grid'), ('Zertifikate', 'shield'), ('Protokoll', 'list'), ('Domains', 'globe')]
SET_PLACES = [('Darstellung', 'sun'), ('Konto und Sicherheit', 'lock'), ('Geräte', 'phone'), ('Personen', 'user'), ('Verbindungen', 'plug'), ('KI-Werkzeuge', 'bot'), ('Installation', 'download')]
SET_GROUPS = [('Für dich', SET_PLACES[:3]), ('System', SET_PLACES[3:])]
PSHORT = {'Konto und Sicherheit': 'Konto', 'Verbindungen': 'Verbind.', 'KI-Werkzeuge': 'KI', 'Installation': 'Install.'}

def brand(cls):
    return '<a class="%s" href="#"><span class="btile">%s</span><b>Hosts</b></a>' % (cls, ic('spark'))

def person_menu_before():
    items = [('Konto', 'user'), ('Personen', 'user'), ('Geräte', 'phone'), ('Verbindungen', 'plug'), ('KI-Werkzeuge', 'bot'), ('Darstellung', 'sun'), ('Installation', 'download')]
    m = '<div class="menu-label">Mia Beispiel</div>' + ''.join('<a class="menu-item" href="#" role="menuitem">%s<span class="grow">%s</span></a>' % (ic(i), t) for t, i in items)
    m += '<div class="menu-sep" role="separator"></div>'
    for t, i, on in (('System', 'monitor', 1), ('Hell', 'sun', 0), ('Dunkel', 'moon', 0)):
        m += '<button class="menu-item" type="button" role="menuitemradio" aria-checked="%s">%s<span class="grow">%s</span>%s</button>' % ('true' if on else 'false', ic(i), t, ic('check') if on else '')
    m += '<div class="menu-sep" role="separator"></div>'
    for t, on in (('Deutsch', 1), ('English', 0)):
        m += '<button class="menu-item" type="button" role="menuitemradio" aria-checked="%s">%s<span class="grow">%s</span>%s</button>' % ('true' if on else 'false', ic('globe'), t, ic('check') if on else '')
    m += '<div class="menu-sep" role="separator"></div><button class="menu-item" type="button" role="menuitem">%s<span class="grow">Abmelden</span></button>' % ic('logout')
    return m

def person_menu_after():
    return ('<div class="menu-label"><b class="pm-name">Mia Beispiel</b><br>Verwalterin</div>'
            '<a class="menu-item" href="#" role="menuitem">%s<span class="grow">Konto</span></a>'
            '<a class="menu-item" href="#" role="menuitem">%s<span class="grow">Einstellungen</span></a>'
            '<div class="menu-sep" role="separator"></div>'
            '<button class="menu-item" type="button" role="menuitem">%s<span class="grow">Abmelden</span></button>') % (ic('user'), ic('sliders'), ic('logout'))

def shell(main, *, mode='app', cur='Routen', menu=None, menu_open=False, bar='', pill_html=None, dialog='', title='Routen', head_back=False, bodycls='', head='', script=''):
    # side menu (wide)
    def nav_item(t, i, current=False, extra=''):
        return '<a class="nav-item%s" href="#"%s>%s<span>%s</span></a>' % (extra, ' aria-current="page"' if current else '', ic(i), t)
    if mode == 'app':
        side_nav = '<nav class="nav" aria-label="Menü">' + ''.join(nav_item(t, i, t == cur) for t, i in APP_PLACES) + '</nav>'
        tabs = [(t, i, t == cur) for t, i in APP_PLACES]
    else:
        side_nav = '<nav class="nav" aria-label="Menü">' + nav_item('Zurück zur App', 'left', False, ' back-item') + '<div class="nav-sep" role="separator"></div>'
        for g, items in SET_GROUPS:
            side_nav += '<div class="nav-head">%s</div>' % g + ''.join(nav_item(t, i, t == cur) for t, i in items)
        side_nav += '</nav>'
        tabs = [('Zurück', 'left', False)] + [(PSHORT.get(t, t), i, t == cur) for t, i in SET_PLACES]
    person = '<button class="person" type="button" popovertarget="pm" aria-haspopup="menu"><span class="avatar" aria-hidden="true">MB</span><span class="person-name">Mia Beispiel</span>%s</button>' % ic('more')
    side = '<aside class="side">%s%s%s</aside>' % (brand('brand'), side_nav, person)
    back = '<a class="btn quiet icon-only" href="#" aria-label="Zurück zur App" title="Zurück zur App">%s</a>' % ic('left') if head_back else ''
    hd = ('<header class="shell-head%s">%s%s<div class="shell-title" aria-hidden="true">%s</div><span class="grow"></span>'
          '<button class="person-button" type="button" popovertarget="pm" aria-label="Profilmenü" aria-haspopup="menu"><span class="avatar" aria-hidden="true">MB</span></button></header>') % (' has-back' if head_back else '', back, brand('head-brand'), title)
    if pill_html is None:
        pill_html = '<nav class="shell-tabs" aria-label="Menü"><div class="tabs-scroll">' + ''.join(
            '<a class="tab" href="#"%s><span class="tab-pill">%s</span><span>%s</span></a>' % (' aria-current="page"' if c else '', ic(i), t) for t, i, c in tabs) + '</div></nav>'
    pill = '<div class="pill">%s</div>' % pill_html
    pm = '<div class="menu" id="pm" popover role="menu">%s</div>' % (menu or (person_menu_after()))
    opener = "<script>addEventListener('load',()=>{const m=document.getElementById('pm');try{m.showPopover()}catch(e){}})</script>" if menu_open else ''
    return ('<div class="shell">%s<div class="shell-body">%s<main class="shell-main" id="main">%s</main></div>%s%s%s</div>%s%s%s') % (side, hd, main, pill, bar, pm, dialog, opener, script)

def page_head(title, sub='', actions=''):
    return '<div class="page-head"><div class="page-head-text"><h1 class="page-title">%s</h1>%s</div>%s</div>' % (title, '<p class="page-sub">%s</p>' % sub if sub else '', '<div class="page-actions">%s</div>' % actions if actions else '')

# ---------- A: settings that save only while changed ----------
def srow(icon, name, line, control='', chg=False, trailing=''):
    return ('<li><div class="row wrap srow%s"><span class="dot">%s</span><div class="g"><span class="rn">%s%s</span><span class="rm">%s</span>%s</div>%s</div></li>'
            % (' chg' if chg else '', ic(icon), name, '<span class="chgmark">geändert</span>' if chg else '', line, control, trailing))

def seg(name, opts, on):
    return '<div class="mini" role="radiogroup" aria-label="%s"><span class="thumb" aria-hidden="true"></span>%s</div>' % (name, ''.join(
        '<label><input type="radio" name="%s" value="%s"%s><span>%s</span></label>' % (name, o, ' checked' if o == on else '', o) for o in opts))

def switch(name, on, label):
    return '<label class="switch"><input type="checkbox" role="switch" name="%s"%s aria-label="%s"><span class="sw"></span></label>' % (name, ' checked' if on else '', label)

def settings_main(state):
    d = state != 'clean'
    dark = 'Dunkel' if d else 'System'
    mail = 'admin@example.com' if d else 'ops@example.com'
    stat_on = not d
    groups = [
        ('Für dich', [
            srow('sun', 'Darstellung', 'Hell, dunkel oder wie das Gerät', '<div class="ctl">%s</div>' % seg('Darstellung', ['System', 'Hell', 'Dunkel'], dark), d),
            srow('lock', 'Anmeldung und Sicherheit', 'Passwort, Authenticator, Wiederherstellungscodes', '', False, '<span class="rm">Aktiv</span>%s' % ic('right', 'chev')),
            srow('phone', 'Geräte', '3 Geräte angemeldet', '', False, ic('right', 'chev'))]),
        ('Proxy', [
            srow('mail', 'E-Mail für Zertifikate', 'Dorthin schreibt die Zertifizierungsstelle', '<div class="ctl"><input class="input" type="email" name="mail" value="%s" aria-label="E-Mail für Zertifikate"></div>' % mail, d),
            srow('activity', 'Statistik', '412 MB von 4 GB', '', d, switch('stat', stat_on, 'Statistik')),
            srow('wifi', 'Erreichbarkeit prüfen', 'Alle 5 Minuten, Adresse 192.0.2.1', '', False, switch('probe', True, 'Erreichbarkeit prüfen'))]),
        ('System', [
            srow('globe', 'Adresse dieser App', 'Für die Login-Seite vor Routen', '<div class="ctl"><input class="input" type="text" name="addr" value="https://hosts.example.com" aria-label="Adresse dieser App"></div>'),
            srow('user', 'Personen', '3 Personen, 1 Einladung offen', '', False, ic('right', 'chev'))])]
    out = page_head('Einstellungen', 'Gespeichert wird nur, was du geändert hast.')
    out += '<form class="page narrow stack l" id="sf" onsubmit="return false">'
    for g, rows in groups:
        out += '<section class="stack s"><h2 class="ct">%s</h2><div class="card"><ul class="list">%s</ul></div></section>' % (g, ''.join(rows))
    return out + '</form>'

SAVEBAR = ('<div class="action-bar savebar" role="region" aria-label="Ungespeicherte Änderungen"><span class="action-bar-text">%s</span>'
           '<button class="btn ghost" type="button" data-discard>' + ic('x') + 'Verwerfen</button>'
           '<button class="btn go" type="button" data-save>' + ic('check') + 'Änderungen speichern</button></div>')

def dirty_dialog():
    return ('<dialog class="sheet blocking size-s" id="leave" aria-labelledby="lt"><div class="sheet-head"><h2 class="sheet-title" id="lt">Änderungen speichern?</h2></div>'
            '<div class="sheet-body"><p>Du hast 3 Änderungen auf dieser Seite, die noch nicht gespeichert sind.</p></div>'
            '<div class="sheet-foot"><div class="sheet-foot-end"><button class="btn go" type="button">%s Speichern</button><button class="btn ghost dgo" type="button">%s Verwerfen</button><button class="btn" type="button" data-stay>%s Bleiben</button></div></div></dialog>'
            % (ic('check'), ic('x'), ic('left')))

A_SCRIPT = ("<script>(()=>{const b=document.body;const mark=()=>b.classList.add('dirty');addEventListener('input',mark);addEventListener('change',mark);"
            "document.addEventListener('click',e=>{if(e.target.closest('[data-discard],[data-save]'))location.reload()})})()</script>")
A_DIALOG_SCRIPT = "<script>addEventListener('load',()=>{const d=document.getElementById('leave');try{d.showModal()}catch(e){d.setAttribute('open','')}});document.addEventListener('click',e=>{if(e.target.closest('[data-stay]'))document.getElementById('leave').close()})</script>"

save('f/a-clean.html', frame_doc('A1 nichts geändert', shell(settings_main('clean'), mode='set', cur='Darstellung', bar=SAVEBAR % 'Du hast Änderungen', script=A_SCRIPT, title='Einstellungen'), bodycls='a-live'))
save('f/a-dirty.html', frame_doc('A2 geändert', shell(settings_main('dirty'), mode='set', cur='Darstellung', bar=SAVEBAR % '3 Änderungen', title='Einstellungen'), bodycls='dirty'))
save('f/a-leave.html', frame_doc('A3 Frage beim Verlassen', shell(settings_main('dirty'), mode='set', cur='Darstellung', bar=SAVEBAR % '3 Änderungen', dialog=dirty_dialog(), script=A_DIALOG_SCRIPT, title='Einstellungen'), bodycls='dirty'))

# ---------- the table of routes (Table.cs markup), used by B to E ----------
ROUTES = [
    ('app.example.com', '192.0.2.10:8080', 'bis 12.02.', '1.284', 'ok'),
    ('wiki.example.com', '192.0.2.11:3000', 'bis 12.02.', '412', 'ok'),
    ('files.example.com', '192.0.2.12:9000', 'bis 03.03.', '96', 'ok'),
    ('grafana.example.com', '192.0.2.20:3000', 'wartet', '0', 'wait'),
    ('git.example.com', '192.0.2.14:3001', 'bis 03.03.', '0', 'gone'),
    ('status.example.com', 'Weiterleitung zu example.com/status', 'bis 12.02.', '58', 'ok'),
    ('mail.example.com', '192.0.2.30:8025', 'bis 21.01.', '17', 'ok'),
    ('dev.example.com', '192.0.2.40:5173', 'wartet', '3', 'wait'),
]
STATE = {'ok': ('ok', 'Aktiv'), 'wait': ('wait', 'Wartet'), 'gone': ('gone', 'Aus')}

def link_ext(text, url):
    return '<a class="ext" href="%s" target="_blank" rel="noopener noreferrer">%s%s</a>' % (url, text, ic('external'))

def table(rows=ROUTES, *, chosen=(), acts='menu', menu_row=None, ext=False, panel_cls='', sel=True):
    h = '<div class="panel table-panel marks-round %s%s"><div class="table-wrap"><table class="table rich" aria-label="Routen"><thead><tr>' % ('selecting ' if sel else '', panel_cls)
    if sel: h += '<th class="c-sel" scope="col"><span class="sr-only">Zeile wählen</span></th>'
    h += '<th class="c-title" scope="col">Host</th><th class="m-hide" scope="col">Ziel</th><th class="m-hide t-from-m" scope="col">Zertifikat</th><th class="r m-hide" scope="col">Anfragen heute</th><th class="m-hide" scope="col">Status</th><th class="c-act" scope="col"><span class="sr-only">Aktionen</span></th></tr></thead><tbody>'
    for n, (host, tgt, cert, req, st) in enumerate(rows):
        cls, label = STATE[st]
        is_ip = tgt[0].isdigit()
        hostc = link_ext(host, 'https://' + host) if ext and n == 0 else host
        tgtc = link_ext(tgt, 'http://' + tgt) if ext and is_ip and n == 0 else tgt
        h += '<tr class="t-row%s">' % (' selected' if n in chosen else '')
        if sel: h += '<td class="c-sel"><input class="t-check" type="checkbox" aria-label="Zeile wählen"%s></td>' % (' checked' if n in chosen else '')
        h += '<td class="c-title"><div class="t-name"><span class="t-text">%s</span></div><div class="t-sub-m"><span>%s</span><span><span class="badge %s">%s</span></span></div></td>' % (hostc, tgtc, cls, label)
        h += '<td class="c-col m-hide">%s</td><td class="c-col m-hide">%s</td><td class="c-col m-hide r">%s</td><td class="c-col m-hide"><span class="badge %s">%s</span></td>' % (tgtc, cert, req, cls, label)
        if acts == 'menu':
            op = ' open' if menu_row == n else ''
            h += ('<td class="c-act"><div class="t-acts"><b-menu><details class="menu-wrap"%s><summary class="btn ghost icon-only sm rowmenu" aria-label="Aktionen für %s" title="Aktionen"><svg class="icon" aria-hidden="true" focusable="false"><use href="../icons.svg#more"></use></svg></summary>'
                  '<div class="menu"><a class="menu-item" href="#">%s<span class="grow">Bearbeiten</span></a><a class="menu-item" href="#">%s<span class="grow">Statistik</span></a><a class="menu-item" href="#">%s<span class="grow">Kopieren</span></a><div class="menu-sep" role="separator"></div><a class="menu-item danger" href="#">%s<span class="grow">Löschen</span></a></div></details></b-menu></div></td>'
                  % (op, host, ic('edit'), ic('chart'), ic('copy'), ic('trash')))
        else:
            h += '<td class="c-act"><div class="t-acts"><a class="btn sm quiet icon-only" href="#" aria-label="Statistik" title="Statistik">%s</a><a class="btn sm quiet icon-only" href="#" aria-label="Bearbeiten" title="Bearbeiten">%s</a></div></td>' % (ic('chart'), ic('edit'))
        h += '</tr>'
    return h + '</tbody></table></div></div>'

def routes_page(**kw):
    kw.setdefault('sel', False)
    return page_head('Routen', '8 Routen auf 2 Domains', '<a class="btn go" href="#">%s Neue Route</a>' % ic('plus')) + table(**kw)

# ---------- B ----------
save('f/b-menu-before.html', frame_doc('B Profilmenü heute', shell(routes_page(), menu=person_menu_before(), menu_open=True)))
save('f/b-menu-after.html', frame_doc('B Profilmenü nachher', shell(routes_page(), menu=person_menu_after(), menu_open=True)))

def look_main():
    return (page_head('Darstellung', 'So sieht die App für dich aus.') + '<div class="page narrow stack l"><div class="card"><ul class="list">' +
            srow('sun', 'Hell oder dunkel', 'System folgt dem Gerät', '<div class="ctl">%s</div>' % seg('Darstellung', ['System', 'Hell', 'Dunkel'], 'System')) +
            srow('globe', 'Sprache', 'Deutsch', '<div class="ctl">%s</div>' % seg('Sprache', ['Deutsch', 'English'], 'Deutsch')) +
            srow('drop', 'Farbe', 'Der Ton der App', '') + '</ul></div></div>')
save('f/b-settings.html', frame_doc('B Einstellungen', shell(look_main(), mode='set', cur='Darstellung', title='Darstellung', head_back=True)))

# ---------- C: wide layout, today and proposed ----------
def kv(pairs):
    return '<div class="block vals">' + ''.join('<div class="kv"><span class="k">%s</span><span class="v">%s</span></div>' % p for p in pairs) + '</div>'

def detail_cards():
    gen = kv([('Host', 'app.example.com'), ('Pfad', 'alles'), ('Login davor', 'Ja'), ('Typ', 'Reverse Proxy')])
    tgt = kv([('Ziel', '192.0.2.10:8080'), ('HTTPS zum Ziel', 'Nein'), ('Host-Header', 'weitergeben')])
    cert = kv([('Zertifikat', 'gültig bis 12.02.2027'), ('Ausgestellt von', 'Beispiel-CA'), ('Erneuerung', 'automatisch')])
    bars = '<div class="bars" role="img" aria-label="Anfragen der letzten Tage">' + ''.join('<div><i class="h-%d"></i><span>%s</span></div>' % (h, d) for h, d in [(40, 'Do'), (60, 'Fr'), (30, 'Sa'), (20, 'So'), (70, 'Mo'), (90, 'Di'), (80, 'Mi')]) + '</div>'
    hist = '<ul class="list">' + ''.join('<li><div class="row"><span class="dot %s">%s</span><div class="g"><span class="rn">%s</span><span class="rm">%s</span></div></div></li>' % (c, ic(i), a, b) for c, i, a, b in [('', 'check', 'Angewendet', 'Heute, 09:14, Mia'), ('', 'edit', 'Ziel geändert', 'Gestern, 17:40, Mia'), ('', 'plus', 'Route angelegt', '03.11., Jan')]) + '</ul>'
    return gen, tgt, cert, bars, hist

def before_list():
    return shell(page_head('Routen', '8 Routen auf 2 Domains', '<a class="btn go" href="#">%s Neue Route</a>' % ic('plus')) + table(acts='buttons', sel=False), cur='Routen')

def before_detail():
    gen, tgt, cert, bars, hist = detail_cards()
    cards = ''.join('<section class="card pad stack"><h2 class="ct">%s</h2>%s</section>' % (t, b) for t, b in [('Allgemein', gen), ('Ziel', tgt), ('Zertifikat', cert), ('Anfragen', bars), ('Verlauf', hist)])
    return shell(page_head('app.example.com', 'Reverse Proxy', '<a class="btn" href="#">%s Bearbeiten</a>' % ic('edit')) + '<div class="page narrow stack">%s</div>' % cards, cur='Routen', head_back=True)

def after_list():
    gen, tgt, cert, bars, hist = detail_cards()
    pane = ('<aside class="card pad stack pane" aria-label="Details"><div class="pane-head"><div><h2 class="pane-title">app.example.com</h2><p class="rm">Reverse Proxy · <span class="badge ok">Aktiv</span></p></div>'
            '<a class="btn sm" href="#">%s Bearbeiten</a></div><h3 class="ct">Ziel</h3>%s<h3 class="ct">Zertifikat</h3>%s<h3 class="ct">Anfragen, 7 Tage</h3>%s</aside>') % (ic('edit'), tgt, cert, bars)
    chips = '<div class="toolbar-pc"><div class="search">%s<input class="input" type="search" placeholder="Routen suchen" aria-label="Suchen"></div><div class="mini" role="radiogroup" aria-label="Filter"><span class="thumb" aria-hidden="true"></span><label><input type="radio" name="f" checked><span>Alle</span></label><label><input type="radio" name="f"><span>Wartet (2)</span></label><label><input type="radio" name="f"><span>Aus (1)</span></label></div></div>' % ic('search')
    main = page_head('Routen', '8 Routen auf 2 Domains', '<a class="btn go" href="#">%s Neue Route</a>' % ic('plus')) + chips + '<div class="split-view"><div class="split-list">%s</div>%s</div>' % (table(acts='menu', menu_row=1, chosen=(0,), sel=False, panel_cls='dense'), pane)
    return shell(main, cur='Routen', bodycls='pc')

def after_detail():
    gen, tgt, cert, bars, hist = detail_cards()
    cards = ''.join('<section class="card pad stack"><h2 class="ct">%s</h2>%s</section>' % (t, b) for t, b in [('Allgemein', gen), ('Ziel', tgt), ('Zertifikat', cert), ('Anfragen, 7 Tage', bars), ('Verlauf', hist)])
    cards += '<section class="card pad stack"><h2 class="ct">Schutz</h2>' + kv([('Login davor', 'Ja'), ('Erlaubt', 'Gruppe „Familie“'), ('Zuletzt abgelehnt', 'vor 2 Std.')]) + '</section>'
    main = ('<div class="crumbs"><a href="#">Routen</a>' + ic('right') + '<span>app.example.com</span></div>'
            + page_head('app.example.com', 'Reverse Proxy · <span class="badge ok">Aktiv</span>', '<a class="btn" href="#">%s Statistik</a><a class="btn" href="#">%s Bearbeiten</a><a class="btn ghost dgo" href="#">%s Löschen</a>' % (ic('chart'), ic('edit'), ic('trash')))
            + '<div class="pc-grid">%s</div>' % cards)
    return shell(main, cur='Routen', bodycls='pc')
save('f/c-before-list.html', frame_doc('C heute Liste', before_list()))
save('f/c-before-detail.html', frame_doc('C heute Detail', before_detail()))
save('f/c-after-list.html', frame_doc('C nachher Liste', after_list(), bodycls='pc'))
save('f/c-after-detail.html', frame_doc('C nachher Detail', after_detail(), bodycls='pc'))

# ---------- D: selection ----------
def sel_bar(n):
    return ('<div class="selection-bar" role="region" aria-label="Auswahl"><span class="selection-bar-text" aria-live="polite">%d gewählt</span>'
            '<button class="btn" type="button">%s Aktivieren</button><button class="btn" type="button">%s Deaktivieren</button><button class="btn dgo" type="button">%s Löschen</button>'
            '<button class="btn icon-only" type="button" aria-label="Auswahl aufheben" title="Auswahl aufheben">%s</button></div>') % (n, ic('play'), ic('pause'), ic('trash'), ic('x'))

def sel_pill(n):
    return ('<nav class="shell-tabs" aria-label="Auswahl"><div class="tabs-scroll">'
            '<a class="tab" href="#"><span class="tab-pill">%s</span><span>%d gewählt</span></a>'
            '<a class="tab" href="#"><span class="tab-pill">%s</span><span>Aktivieren</span></a>'
            '<a class="tab" href="#"><span class="tab-pill">%s</span><span>Deaktiv.</span></a>'
            '<a class="tab danger-tab" href="#"><span class="tab-pill">%s</span><span>Löschen</span></a></div></nav>') % (ic('x'), n, ic('play'), ic('pause'), ic('trash'))

# wide: the dark pill at the foot; phone: the navigation pill turns into the actions
save('f/d-wide-none.html', frame_doc('D Computer ohne Auswahl', shell(routes_page(acts='buttons', sel=True), cur='Routen')))
save('f/d-wide-sel.html', frame_doc('D Computer 3 gewählt', shell(routes_page(chosen=(0, 2, 3), acts='buttons', sel=True), cur='Routen', bar=sel_bar(3))))
save('f/d-phone-none.html', frame_doc('D Handy ohne Auswahl', shell(routes_page(sel=True), cur='Routen')))
save('f/d-phone-sel.html', frame_doc('D Handy 3 gewählt', shell(routes_page(chosen=(0, 2, 3), sel=True), cur='Routen', pill_html=sel_pill(3))))

# ---------- E: external link ----------
def e_main(focus=False):
    cls = ' is-focus' if focus else ''
    detail = ('<section class="card pad stack"><h2 class="ct">Adressen</h2><div class="block vals">'
              '<div class="kv"><span class="k">Öffentlich</span><span class="v">%s</span></div>'
              '<div class="kv"><span class="k">Ziel</span><span class="v">%s</span></div>'
              '<div class="kv"><span class="k">Zertifikat</span><span class="v">gültig bis 12.02.2027</span></div></div>'
              '<p class="rm">Ein Link, ein Ziel, ein Fokusring: der Pfeil gehört zum Link, nicht daneben.</p></section>') % (
        link_ext('https://app.example.com', 'https://app.example.com').replace('class="ext"', 'class="ext"'),
        link_ext('192.0.2.10:8080', 'http://192.0.2.10:8080'))
    return page_head('Externe Links', 'Tabellenzeile und Detailzeile') + table(ext=True, acts='buttons', sel=False) + '<div class="stack" style="margin-top:16px">' + detail + '</div>'
def e_focus():
    return ('<div class="page narrow stack"><section class="card pad stack"><h2 class="ct">Fokus mit der Tastatur</h2><p>Tab springt auf den Link; der Ring umfasst Text und Pfeil zusammen.</p>'
            '<p><a class="ext is-focus" href="https://app.example.com" target="_blank" rel="noopener noreferrer">https://app.example.com%s</a></p>'
            '<p><a class="ext is-focus" href="http://192.0.2.10:8080" target="_blank" rel="noopener noreferrer">192.0.2.10:8080%s</a></p></section></div>') % (ic('external'), ic('external'))
save('f/e-wide.html', frame_doc('E Computer', shell(e_main(), cur='Routen')))
save('f/e-phone.html', frame_doc('E Handy', shell(e_main(), cur='Routen')))
save('f/e-focus.html', frame_doc('E Fokus', shell(e_focus(), cur='Routen')))
print('frames written')

# ---------- the five mock pages ----------
def fr(src, kind, h, cap, w=1280):
    if kind == 'phone':
        return '<figure class="fb phone"><figcaption>%s</figcaption><iframe src="%s" title="%s" width="375" height="%d"></iframe></figure>' % (cap, src, cap, h)
    return '<figure class="fb wide" data-w="%d" data-h="%d"><figcaption>%s</figcaption><div class="fw"><iframe src="%s" title="%s" width="%d" height="%d"></iframe></div></figure>' % (w, h, cap, src, cap, w, h)

def mock(name, title, decide, intro, body, extra_script=''):
    doc = ('<!doctype html>\n<html lang="de">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>%s</title>\n'
           '<link rel="stylesheet" href="tokens.css">\n<link rel="stylesheet" href="kit.css">\n<link rel="stylesheet" href="mock.css">\n<script src="mock.js" defer></script>\n</head>\n<body>\n'
           '<main class="mk"><h1 class="mk-title">%s</h1><p class="mk-intro">%s</p><div class="decide"><b>Zu entscheiden:</b> %s</div>\n%s\n</main>\n</body>\n</html>\n') % (title, title, intro, decide, body)
    open(O + '/' + name, 'w').write(doc)

def sec(head, *figs, note=''):
    return '<section class="mk-sec"><h2 class="mk-h">%s</h2>%s<div class="frames">%s</div></section>' % (head, '<p class="mk-note">%s</p>' % note if note else '', ''.join(figs))

mock('a.html', 'A Einstellungen speichern nur bei Änderung',
     'Speichern nur, wenn etwas geändert ist (Leiste unten), mit der Frage beim Verlassen. Ja oder nein?',
     'Eine Einstellungsseite ohne Speichern-Knopf. Erst nach einer Änderung erscheint unten eine Leiste. Der erste Rahmen ist echt bedienbar: ändere etwas.',
     sec('Drei Zustände (Handy)', fr('f/a-clean.html', 'phone', 760, '1 · Nichts geändert: kein Knopf'), fr('f/a-dirty.html', 'phone', 760, '2 · Geändert: Leiste „Änderungen speichern“'), fr('f/a-leave.html', 'phone', 760, '3 · Beim Verlassen: Speichern / Verwerfen / Bleiben'),
         note='Geänderte Zeilen tragen die Marke „geändert“. Die Leiste ist die vorhandene Aktionsleiste des Kits (Haken, Kreuz, wie KIT-03).')
     + sec('Computer, Zustand 2', fr('f/a-dirty.html', 'wide', 760, 'Geändert, breit', 1280)))

mock('b.html', 'B Einstellungen als Seitenmenü und kurzes Profilmenü',
     'Reihenfolge im Profilmenü (Vorschlag: Name und Rolle, Konto, Einstellungen, Abmelden zuletzt). Und: bleiben Hell/Dunkel und Sprache im Menü, oder ziehen sie nach „Darstellung“?',
     'Das Profilmenü wird kurz: „Einstellungen“ ist ein einziger Eintrag. Er tauscht das Seitenmenü gegen die Orte der Einstellungen; „Zurück zur App“ steht zuerst.',
     sec('Profilmenü, Computer', fr('f/b-menu-before.html', 'wide', 640, 'Heute: alle Einstellungsorte, Hell/Dunkel und Sprache im Menü', 1100), fr('f/b-menu-after.html', 'wide', 640, 'Nachher: Name und Rolle, Konto, Einstellungen, Abmelden', 1100))
     + sec('Nach „Einstellungen“, Computer', fr('f/b-settings.html', 'wide', 640, 'Seitenmenü der Einstellungen: „Zurück zur App“ zuerst', 1100))
     + sec('Handy', fr('f/b-menu-before.html', 'phone', 760, 'Heute: Profilmenü'), fr('f/b-menu-after.html', 'phone', 760, 'Nachher: Profilmenü'), fr('f/b-settings.html', 'phone', 760, 'Einstellungen: die Leiste zeigt die Orte, „Zurück“ zuerst'),
         note='Auf dem Handy ist das Seitenmenü die Leiste unten. In den Einstellungen zeigt sie die Einstellungsorte; ihr erster Eintrag ist der Pfeil zurück zur App.'))

mock('c.html', 'C Breites Layout am Computer',
     'Dichte und Schrift am PC: Tabellenzeile 40 px statt 50 px, Tabellenschrift 13 px und Seitentitel 26 px statt 34 px, Abstände 16 px statt 24 px, Seitenrand 24 px statt 32 px. Ja, oder dichter / lockerer?',
     'Am PC soll es sich wie eine PC-Oberfläche anfühlen, nicht wie ein großes Handy. Das Handy bleibt wie es ist. Zwei Reiter: heute und nachher, je eine Listenseite und eine Detailseite bei 1440 px.',
     '<div class="tabs" role="tablist"><button role="tab" aria-selected="true" data-tab="after">Nachher</button><button role="tab" aria-selected="false" data-tab="before">Heute</button></div>'
     '<div class="tabpane" data-pane="after">'
     + sec('Liste mit Detail daneben', fr('f/c-after-list.html', 'wide', 720, 'Dichte Tabelle mit echten Spalten, Detailfläche rechts; „⋯“ erscheint beim Darüberfahren oder Fokus, öffnet per Maus und Tastatur', 1440),
         note='Zeilen 40 px, Tabellenschrift 13 px, Körper 14 px, Karten-Abstand 16 px. Das Zeilenmenü öffnet mit dem „⋯“-Knopf (Tab, Eingabe, Pfeile, Esc) und zeigt sich beim Darüberfahren.')
     + sec('Detailseite in Spalten', fr('f/c-after-detail.html', 'wide', 760, 'Karten in einem Raster mit drei Spalten, Brotkrumen, Aktionen oben rechts', 1440))
     + sec('Handy, wie es ist', fr('f/c-after-list.html', 'phone', 760, 'Liste (unverändert)'), fr('f/c-after-detail.html', 'phone', 760, 'Detail (unverändert)'))
     + '</div><div class="tabpane" data-pane="before" hidden>'
     + sec('Heute', fr('f/c-before-list.html', 'wide', 820, 'Liste heute: Zeilen 50 px, locker, kein Detail', 1440), fr('f/c-before-detail.html', 'wide', 820, 'Detail heute: eine schmale Spalte, links angeklebt', 1440))
     + '</div>')

mock('d.html', 'D Zeilen auswählen, Aktionen unten',
     '„Auswählen“ als Link über der Spalte entfällt; Zeilen werden mit ihrem runden Haken gewählt. Computer: dunkle Leiste am Tabellenfuß. Handy: die Navigationsleiste wird zur Aktionsleiste. Haken immer sichtbar, oder erst nach langem Druck?',
     'Sobald eine Zeile gewählt ist, erscheinen die Sammelaktionen („n gewählt · Aktivieren · Deaktivieren · Löschen“). Jeder Textknopf hat sein Symbol (KIT-03).',
     sec('Computer', fr('f/d-wide-none.html', 'wide', 560, 'Nichts gewählt', 1100), fr('f/d-wide-sel.html', 'wide', 560, '3 gewählt: dunkle Leiste unten', 1100))
     + sec('Handy', fr('f/d-phone-none.html', 'phone', 760, 'Nichts gewählt: Navigationsleiste'), fr('f/d-phone-sel.html', 'phone', 760, '3 gewählt: die Leiste zeigt die Aktionen'),
         note='Auf dem Handy ersetzt die Leiste unten die Navigation, solange Zeilen gewählt sind; das Kreuz links hebt die Auswahl auf.'))

mock('e.html', 'E Externer Link mit Symbol',
     'Beide Adressen sind unterstrichene Links, das Symbol „extern“ liegt im Link (ein Ziel, ein Fokusring). Auch die IP-Adresse mit Port als Link?',
     'Eine Tabellenzeile und eine Detailzeile mit einer Adresse (https://app.example.com) und einer IP (192.0.2.10:8080). Link öffnet in neuem Tab; der Pfeil gehört zum Link.',
     sec('Computer', fr('f/e-wide.html', 'wide', 600, 'Tabellenzeile und Detailzeile', 1100))
     + sec('Handy', fr('f/e-phone.html', 'phone', 760, 'Zeile und Detail'), fr('f/e-focus.html', 'phone', 480, 'Mit Tastaturfokus'),
         note='Der Ring umfasst Text und Pfeil. Ein Klick auf den Pfeil und auf den Text tut dasselbe.'))
print('pages written')
