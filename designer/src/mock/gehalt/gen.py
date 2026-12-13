# Makes the drafts of the Gehalt pages (milestone 1: three per page, owner picks one): python3 -I designer/src/mock/gehalt/gen.py (run in designer/).
# Reads docs/plans/M1-drafts.md of the gehalt repository as the brief. Kit markup only (classes of src/kit/kit.css), made-up data.
# Writes src/live/gehalt/<page>.html and src/apps/gehalt.json. gehalt.css holds the few layout helpers (nothing restyles a kit part).
import re, os, json, sys
HERE = 'src/mock/gehalt/'
OUT = 'src/live/gehalt/'
HUE = 160
SPR = open('src/kit/icons.svg').read()

# the helper functions of the Finanzen mocks (card, trio, chart_frame, area, meter, fold, ...): the part of its generator above "write"
_f = open('src/mock/finance/gen.py').read()
_f = _f[:_f.index('# ---------- write ----------')]
_f = _f.replace("HERE = 'src/mock/finance/'", '')
exec(_f)

# ---------- the places of the menu ----------
PLACES = [('uebersicht', 'Übersicht', 'home'), ('rechner', 'Rechner', 'receipt'), ('verlauf', 'Verlauf', 'activity'), ('einkuenfte', 'Weitere Einkünfte', 'piggy')]
FOOT = ('einstellungen', 'Einstellungen', 'sliders')
CUR = {}

def shell(cur, title, body, bar=None, back=None, key=''):
    f = lambda k: f'{k}-a.html'
    link = lambda k: ('#' if k == 'einstellungen' else f'{k}-a.html')
    nav = ''.join(f'<a class="nav-item" href="{link(k)}"{" aria-current=\"page\"" if k == cur else ""}>{ic(i)}<span>{t}</span></a>' for k, t, i in PLACES)
    k, t, i = FOOT
    foot = f'<a class="nav-item" href="#">{ic(i)}<span>{t}</span></a>'
    tabs = ''.join(f'<a class="tab" href="{link(k)}"{" aria-current=\"page\"" if k == cur else ""}><span class="tab-pill">{ic(i)}</span><span>{t}</span></a>' for k, t, i in PLACES + [FOOT])
    brand = lambda c: f'<a class="{c}" href="uebersicht-a.html"><span class="btile">{ic("coins")}</span><b>Gehalt</b></a>'
    act = ''
    if bar:
        act = f'<div class="pill-act" role="region" aria-label="Aktionen"><a class="btn go pill-add" href="#">{ic("plus")}<span>{bar}</span></a></div>'
    return f'''<div class="shell"><a class="skip" href="#main">Zum Inhalt</a>
<aside class="side">{brand("brand")}<nav class="nav" aria-label="Menü">{nav}</nav><nav class="nav nav-foot" aria-label="Menü">{foot}</nav>
<button class="person" type="button"><span class="avatar">A</span><span class="person-name">alex</span>{ic("more")}</button></aside>
<div class="shell-body"><header class="shell-head">{brand("head-brand")}<div class="shell-title" aria-hidden="true">{title}</div><span class="grow"></span><button class="person-button" type="button" aria-label="Menü der Person"><span class="avatar">A</span></button></header>
<main class="shell-main" id="main" tabindex="-1">{body}</main></div>
<div class="pill"><nav class="shell-tabs many" aria-label="Menü"><div class="tabs-scroll">{tabs}</div></nav>{act}</div></div>'''

# ---------- small parts of the drafts ----------
def head(title, sub=None, actions=''):
    return (f'<div class="page-head"><div class="page-head-text"><h1 class="page-title">{title}</h1>' + (f'<p class="page-sub">{sub}</p>' if sub else '') + '</div>' +
            (f'<div class="page-actions">{actions}</div>' if actions else '') + '</div>')
def btn(label, kind='', icon=None): return f'<a class="btn {kind}" href="#">' + (ic(icon) if icon else '') + f'{label}</a>'
def G(*a): return '<div class="page stack">' + ''.join(a) + '</div>'
def cols(cls, *a): return f'<div class="cols {cls}">' + ''.join(a) + '</div>'
def col(*a): return '<div class="stack">' + ''.join(a) + '</div>'
def lst(*rows): return '<ul class="list lines">' + ''.join(rows) + '</ul>'
def M(i, c=0): return f'<span class="dot">{ic(i)}</span>'
def tag(t, k=''): return f'<span class="badge {k}">{t}</span>'
CALC = tag('berechnet', 'wait')
def plain(label, value, sub='', t=''):
    return f'<div class="row wrap"><div class="g"><span class="rn">{label}</span>' + (f'<span class="rm">{sub}</span>' if sub else '') + f'</div>{t}<span class="rn tail">{value}</span></div>'
def facts2(*pairs):
    return '<div class="block vals">' + ''.join(f'<div class="kv"><span class="k">{k}</span><span class="v">{v}</span></div>' for k, v in pairs) + '</div>'

# fields
def fld(label, name, value, hint=None, suffix='', typ='text'):
    h = f'<p class="field-hint">{hint}</p>' if hint else ''
    return f'<div class="field"><label for="f-{name}">{label}</label><input class="input" id="f-{name}" name="{name}" type="{typ}" inputmode="decimal" value="{value}">{h}</div>'
def sel(label, name, options, value, hint=None):
    o = ''.join(f'<option{" selected" if v == value else ""}>{v}</option>' for v in options)
    h = f'<p class="field-hint">{hint}</p>' if hint else ''
    return f'<div class="field"><label for="f-{name}">{label}</label><select class="select" id="f-{name}" name="{name}">{o}</select>{h}</div>'
def swt(label, name, on=False, hint=None):
    h = f'<span class="field-hint">{hint}</span>' if hint else ''
    return f'<label class="switch reverse"><input type="checkbox" role="switch" name="{name}"{" checked" if on else ""}><span class="sw"></span><span class="switch-text"><span>{label}</span>{h}</span></label>'
def seg(label, name, opts, value):
    o = ''.join(f'<label><input type="radio" name="{name}" value="{v}"{" checked" if v == value else ""}><span>{v}</span></label>' for v in opts)
    return f'<div class="field"><span class="field-label">{label}</span><div class="mini" role="radiogroup" aria-label="{label}"><span class="thumb" aria-hidden="true"></span>{o}</div></div>'
def pair(*a): return '<div class="fld-pair">' + ''.join(a) + '</div>'
def fgroup_gehalt(k=''):
    return [seg('Eingabe als', 'art' + k, ['Jahresbrutto', 'Monatsbrutto'], 'Jahresbrutto'),
            pair(fld('Jahresbrutto', 'brutto' + k, '68.900 €'), sel('Gehälter pro Jahr', 'anz' + k, ['12', '13', '14'], '13')),
            pair(sel('Monat des 13. Gehalts', 'm13' + k, ['März', 'Juni', 'Juli', 'November', 'Dezember'], 'November'), sel('Zahltag', 'tag' + k, ['letzter Werktag', '15.', '25.', '28.'], '28.'))]
def fgroup_steuer(k=''):
    return [pair(sel('Steuerklasse', 'sk' + k, ['I', 'II', 'III', 'IV', 'V', 'VI'], 'I'), sel('Kirche', 'kirche' + k, ['keine', 'evangelisch', 'katholisch'], 'keine')),
            pair(fld('Kinder', 'kinder' + k, '0'), sel('Krankenkasse', 'kk' + k, ['gesetzlich', 'privat'], 'gesetzlich')),
            sel('Bundesland', 'land' + k, ['Bayern', 'Hessen', 'Nordrhein-Westfalen', 'Sachsen'], 'Nordrhein-Westfalen'),
            fld('Zusatzbeitrag der Krankenkasse', 'zb' + k, '2,9 %', 'Beispiel, ändert sich je Kasse')]
def fgroup_extras(k=''):
    return [fld('Betriebliche Altersvorsorge (bAV)', 'bav' + k, '100 € pro Monat'), fld('Bonus im Jahr', 'bonus' + k, '0 €'), swt('Firmenwagen', 'fw' + k, False, 'Geldwerter Vorteil nach der Ein-Prozent-Regel')]
def form(*parts): return '<form class="stack" onsubmit="return false">' + ''.join(parts) + '</form>'

RES = [('Lohnsteuer', '657,00 €', '9.285 € im Jahr'), ('Solidaritätszuschlag', '0,00 €', ''), ('Kirchensteuer', '0,00 €', 'keine'),
       ('Rentenversicherung', '483,60 €', '9,3 %'), ('Arbeitslosenversicherung', '67,60 €', '1,3 %'), ('Krankenversicherung', '455,00 €', '8,75 % mit Zusatzbeitrag'), ('Pflegeversicherung', '124,80 €', '2,4 % ohne Kinder')]
def result_rows():
    return lst(*[plain(a, b, c) for a, b, c in RES])
def result_card(compact=False, title='Ergebnis'):
    top = trio([('3.412 €', 'Netto Monat'), ('43.712 €', 'Netto Jahr')], '')
    if compact: return card(top, 'card pad stack')
    return card(top + result_rows() + plain('Arbeitgeberkosten', '6.360 €', 'im Monat · 82.340 € im Jahr') + f'<p class="quiet">Regeln des Steuerjahres 2026 · Beispielrechnung</p>', 'card pad stack', title)

MONTHS = ['Jan.', 'Feb.', 'Mär.', 'Apr.', 'Mai', 'Jun.', 'Jul.', 'Aug.', 'Sep.', 'Okt.', 'Nov.', 'Dez.']
def donut(a, b, c):
    C = 314.16; sa, sb, sc = (round(C * x / 100, 1) for x in (a, b, c))
    ring = lambda cl, s, off: f'<circle class="{cl}" cx="60" cy="60" r="50" stroke-dasharray="{s} {round(C - s, 1)}" stroke-dashoffset="{-off}"></circle>'
    return ('<div class="donut"><svg viewBox="0 0 120 120" role="img" aria-label="Netto 63 %, Steuern 14 %, Sozialabgaben 21 %, bAV 2 %"><circle class="t" cx="60" cy="60" r="50"></circle>' +
            ring('s1', sa, 0) + ring('s2', sb, sa) + ring('s3', sc, sa + sb) + '</svg>' +
            f'<div class="legend"><span><i class="s1"></i>Netto · 63 %</span><span><i class="s2"></i>Steuern · 14 %</span><span><i class="s3"></i>Sozialabgaben · 21 %</span><span><i class="s4"></i>bAV · 2 %</span></div></div>')

PAGES = {}   # key -> (title, html)
def page(key, cur, title, body, bar=None):
    PAGES[key] = (title, shell(cur, title, body, bar))

# ============ 1. Übersicht ============
YEAR = facts2(('Brutto', '63.600 €'), ('Netto', '40.300 €'), ('Steuern', '8.628 €'), ('Sozialabgaben', '13.572 €'), ('bAV', '1.100 €'))
HINT = notice('Steuertarif 2027 ist noch nicht verkündet. Gehalt rechnet 2027 vorläufig mit dem Tarif 2026, die Sozialabgaben 2027 sind schon drin.', 'accent', 'info')
hero = card(f'<div class="hs">{CALC}<span class="rm">Nächstes Gehalt</span></div><div class="big">3.412 €</div><div class="rm">netto am Mo, 28. Dez. 2026</div>' +
            trio([('5.300 €', 'Brutto Monat'), ('3.412 €', 'Netto Monat'), ('35,6 %', 'Abzüge')]), 'card hero2 stack')
page('uebersicht-a', 'uebersicht', 'Übersicht', head('Übersicht', 'Alex Beispiel · Muster GmbH') + G(
    cols('c2', col(hero, HINT), col(card(f'<div class="bt">Dieses Jahr bisher<span>bis 28. Nov.</span></div>' + YEAR.replace('block vals', 'block vals'), 'card pad stack'),
                                  card(lst(plain('Letzte Änderung', '+6,7 % brutto', '1. Jan. 2026 · Gehaltserhöhung')), 'card pad stack')))))

def bars12(sel=11):
    h = [55, 55, 55, 55, 55, 55, 55, 55, 55, 55, 100, 55]
    return '<div class="bars" role="group" aria-label="Netto je Monat">' + ''.join(f'<div{" class=\"now\"" if i == sel else ""}><i class="h-{(round(v / 10)) * 10}" style="--h:{v}%"></i><span>{MONTHS[i][0]}</span></div>' for i, v in enumerate(h)) + '</div>'
page('uebersicht-b', 'uebersicht', 'Übersicht', head('Übersicht', 'Alex Beispiel · Muster GmbH') + G(
    card(f'<div class="hs">{CALC}<span class="rm">Netto je Monat 2026</span></div>' + bars12() + '<p class="quiet">Der Betrag im November ist das 13. Gehalt. Tippe einen Monat an.</p>', 'card pad stack'),
    cols('c2', card('<div class="bt">Dezember 2026<span>aktueller Monat</span></div>' + lst(plain('Brutto', '5.300 €'), plain('Netto', '3.412 €', 'Zahltag Mo, 28. Dez.', CALC), plain('Quelle', 'Rechner', 'Profil seit 1. Jan. 2026')), 'card pad stack'),
         card(f'<div class="bt">Dieses Jahr bisher<span>bis 28. Nov.</span></div>' + YEAR, 'card pad stack')), HINT))

page('uebersicht-c', 'uebersicht', 'Übersicht', head('Übersicht', 'Alex Beispiel · Muster GmbH') + G(
    card(lst(plain('Nächstes Gehalt', '3.412 €', 'Mo, 28. Dez. 2026 · netto', CALC),
             plain('Dieser Monat', '3.412 €', 'Brutto 5.300 € · Abzüge 35,6 %', CALC),
             plain('Dieses Jahr', '40.300 €', 'netto bis 28. Nov. · Brutto 63.600 €', CALC),
             plain('Letzte Änderung', '+6,7 %', '1. Jan. 2026 · Gehaltserhöhung, brutto')), 'card pad stack'), HINT))

# ============ 2. Rechner ============
def gcard(title, parts): return card(form(*parts), 'card pad stack', title)
bar = f'<div class="action-bar phone-only" role="region" aria-label="Ergebnis">{ic("coins")}<span class="action-bar-text">Netto 3.412 € im Monat</span><a class="btn go" href="#ergebnis">Details</a></div>'
page('rechner-a', 'rechner', 'Rechner', head('Rechner', 'Rechne dein Netto aus dem Profil') + G(
    cols('c23', col(gcard('Gehalt', fgroup_gehalt('a')), gcard('Steuer', fgroup_steuer('a')), gcard('Extras', fgroup_extras('a'))),
         f'<div class="stack" id="ergebnis">{result_card()}</div>') + bar))
def grp(title, sub, parts, k, op, effect):
    return fold(title, sub, form(*parts), '', '', op) + card(trio([('3.412 €', 'Netto Monat'), ('43.712 €', 'Netto Jahr')], '') + f'<p class="rm">{effect}</p>', 'card pad stack')
page('rechner-b', 'rechner', 'Rechner', head('Rechner', 'In drei Schritten zum Netto') + G(
    cols('c2', col(grp('Gehalt', '68.900 € · 13 Gehälter · Zahltag 28.', fgroup_gehalt('b'), 'b', True, 'Brutto im Monat 5.300 €'),
                   grp('Steuer', 'Klasse I · keine Kirche · gesetzlich', fgroup_steuer('b'), 'b', False, change('0 € zum letzten Schritt', 'up')),
                   grp('Extras', 'bAV 100 € · kein Firmenwagen', fgroup_extras('b'), 'b', False, 'bAV senkt das Netto um 49 € im Monat, die Steuer um 51 €')),
         col(result_card()))))
page('rechner-c', 'rechner', 'Rechner', head('Rechner', 'Regeln des Steuerjahres 2026', btn('Angaben ändern', '', 'edit')) + G(
    card('<div class="hs">' + CALC + '<span class="rm">Netto im Monat</span></div><div class="big">3.412 €</div><p class="rm">43.712 € im Jahr · Brutto 68.900 €</p>' + donut(63.4, 13.5, 21.3 - 0.0) .replace('', ''), 'card pad stack'),
    cols('c2', card(result_rows() + plain('Arbeitgeberkosten', '6.360 €', 'im Monat'), 'card pad stack', 'Abzüge im Monat'),
         f'<details class="panel fold-card" open><summary class="fold-toggle">{ic("down", "icon fold-chevron")}<span class="fold-text"><strong>Angaben ändern</strong><span>so öffnet sich das Blatt</span></span></summary><div class="fold-body">' +
         form(*fgroup_gehalt('c'), *fgroup_steuer('c'), *fgroup_extras('c'), f'<div class="cluster">{btn("Übernehmen", "go", "check")}{btn("Abbrechen", "ghost")}</div>') + '</div></details>')))

# ============ 3. Verlauf ============
CH = [('1. Jan. 2026', 'Gehalt', 'Gehaltserhöhung', '+6,7 % brutto · +6,4 % netto · real +4,3 %', 'ok', 'up', 'Jahresbrutto 64.575 € auf 68.900 €'),
      ('1. Jan. 2025', 'Gehalt', 'Gehaltserhöhung', '+5,0 % brutto · +4,6 % netto · real +2,3 %', 'ok', 'up', 'Jahresbrutto 61.500 € auf 64.575 €'),
      ('1. Jul. 2024', 'Extras', 'bAV 100 € im Monat', '±0 % brutto · −1,0 % netto', 'wait', 'down', 'Entgeltumwandlung neu'),
      ('1. Apr. 2024', 'Job', 'Teamleitung', '+11,6 % brutto · +9,5 % netto · real +7,1 %', 'ok', 'up', 'Jahresbrutto 55.120 € auf 61.500 €'),
      ('1. Jan. 2023', 'Gehalt', 'Gehaltserhöhung', '+6,0 % brutto · +5,3 % netto · real −0,6 %', 'ok', 'up', 'Jahresbrutto 52.000 € auf 55.120 €'),
      ('1. Sep. 2022', 'Job', 'Einstieg bei Muster GmbH', 'Jahresbrutto 52.000 €', '', 'up', 'Softwareentwicklerin')]
SRC = '<p class="quiet">Reale Veränderung: nach den Verbraucherpreisen des Statistischen Bundesamts (Destatis, Beispielwerte).</p>'
ADD = '<span class="wide-only">' + btn('Änderung hinzufügen', 'go', 'plus') + '</span>'
def tl_item(d, t, title, line, k, ic_, note):
    return (f'<li class="timeline-item"><span class="timeline-node">{ic("check" if k != "wait" else "clock")}</span><div class="timeline-card"><div class="timeline-top"><b>{title}</b>{tag(t)}<span class="timeline-time">{d}</span></div>'
            f'<div class="timeline-meta">{line}</div><div class="timeline-body">{note}</div><div class="cluster mt">{btn("Bearbeiten", "ghost", "edit")}{btn("Löschen", "ghost", "trash")}</div></div></li>')
page('verlauf-a', 'verlauf', 'Verlauf', head('Verlauf', 'Alle Änderungen, die neueste oben', ADD) + G(
    '<div class="timeline"><div class="timeline-day"><ol class="timeline-items">' + ''.join(tl_item(*c) for c in CH) + '</ol></div></div>', SRC), bar='Hinzufügen')

YEARS = [('2022', 52000, 34100, '', ''), ('2023', 55120, 35900, '+5,3 %', '−0,6 %'), ('2024', 61500, 39300, '+9,5 %', '+7,1 %'), ('2025', 64575, 41100, '+4,6 %', '+2,3 %'), ('2026', 68900, 43712, '+6,4 %', '+4,3 %')]
def eur(v): return f'{v:,.0f}'.replace(',', '.') + ' €'
def linepts(vals, lo, top):
    n = len(vals); return ' '.join(('M' if i == 0 else 'L') + f'{i * 300 / (n - 1):.1f} {130 - (v - lo) / (top - lo) * 130:.1f}' for i, v in enumerate(vals))
ych = card('<div class="ch-legend" role="group"><span class="ch-key"><i class="ch-swatch ch-s0"></i>Brutto</span><span class="ch-key"><i class="ch-swatch ch-s2"></i>Netto</span></div>'
           '<div class="lines" role="img" aria-label="Brutto und Netto je Jahr, 2022 bis 2026"><svg viewBox="0 0 300 130" preserveAspectRatio="none" aria-hidden="true">'
           + ''.join(f'<path class="ch-guide" d="M{x} 0V130"></path>' for x in (0, 75, 150, 225)) +
           f'<path class="s1" d="{linepts([y[2] for y in YEARS], 30000, 70000)}"></path><path class="s2" d="{linepts([y[1] for y in YEARS], 30000, 70000)}"></path></svg></div>'
           '<div class="head2">' + ''.join(f'<span class="rm">{y[0]}</span>' for y in YEARS) + '</div>'
           '<p class="rm">Achse 30.000 bis 70.000 €. Senkrechte Linien: Änderungen (Einstieg, Erhöhung, Teamleitung, bAV)</p>', 'card pad stack', 'Brutto und Netto im Jahr')
tbl = ('<div class="table-wrap"><table class="table" aria-label="Jahre"><thead><tr><th>Jahr</th><th class="num wide-only">Brutto</th><th class="num">Netto</th><th class="num">Netto nominal</th><th class="num">real</th></tr></thead><tbody>' +
       ''.join(f'<tr><td>{y[0]}</td><td class="num wide-only">{eur(y[1])}</td><td class="num">{eur(y[2])}</td><td class="num">{y[3] or "–"}</td><td class="num">{y[4] or "–"}</td></tr>' for y in reversed(YEARS)) + '</tbody></table></div>')
page('verlauf-b', 'verlauf', 'Verlauf', head('Verlauf', 'Brutto und Netto je Jahr', ADD) + G(
    cols('c32', col(ych), col(card(tbl, 'card pad stack', 'Jahre'), SRC))), bar='Hinzufügen')

def stufe(y, brutto, plus, others, first=False):
    inner = ''.join(f'<div class="row wrap sub"><div class="g"><span class="rn">{a}</span><span class="rm">{b}</span></div><span class="rm">{c}</span></div>' for a, b, c in others)
    body = f'<details class="panel fold-card"><summary class="fold-toggle">{ic("down", "icon fold-chevron")}<span class="fold-text"><strong>{y} · {brutto}</strong><span>{plus}</span></span></summary><div class="fold-body">{inner}</div></details>' if others else \
           f'<div class="panel pad"><div class="row wrap"><div class="g"><span class="rn">{y} · {brutto}</span><span class="rm">{plus}</span></div></div></div>'
    return body
page('verlauf-c', 'verlauf', 'Verlauf', head('Verlauf', 'Gehaltsstufen: jede Änderung des Vertrags-Brutto beginnt eine Stufe', ADD) + G(
    cols('c2', col(stufe('Seit 1. Jan. 2026', '68.900 €', '+4.325 € im Jahr, +6,7 %', [('Steuerjahr 2026', 'Regeln aktualisiert', '1. Jan. 2026')]),
                   stufe('Seit 1. Jan. 2025', '64.575 €', '+3.075 € im Jahr, +5,0 %', []),
                   stufe('Seit 1. Apr. 2024', '61.500 €', '+6.380 € im Jahr, +11,6 % · Teamleitung', [('bAV 100 € im Monat', 'Extras', '1. Jul. 2024')])),
         col(stufe('Seit 1. Jan. 2023', '55.120 €', '+3.120 € im Jahr, +6,0 %', []),
             stufe('Seit 1. Sep. 2022', '52.000 €', 'Einstieg bei Muster GmbH', []), SRC))), bar='Hinzufügen')

# ============ 4. Weitere Einkünfte ============
INC = [('Vermietung', 'Garage Musterstraße', '120 €', 'seit 03.2024', '03.2024', '–', 'ja', 'house-loan', ''),
       ('Nebentätigkeit', 'Lehrauftrag Muster-Hochschule', '250 €', 'seit 10.2025 · bis 03.2027', '10.2025', '03.2027', 'ja', 'school', ''),
       ('Zinsen', 'Tagesgeld Beispielbank', '35 €', 'seit 01.2026', '01.2026', '–', 'nein', 'piggy', ''),
       ('Nebentätigkeit', 'Wochenendjob', '180 €', 'beendet 12.2025', '06.2024', '12.2025', 'ja', 'bag', 'ended')]
def inc_row(t, name, amt_, sub, a, b, z, icn, st):
    return f'<li><a class="row wrap" href="#">{M(icn)}<div class="g"><span class="rn">{name}</span><span class="rm">{t}{" · zählt zum Einkommen" if z == "ja" else " · zählt nicht"}</span></div><span class="tail"><span class="rn">{amt_}</span><span class="rm">{sub}</span></span></a></li>'
addrow = f'<li><a class="row wrap addrow" href="#">{M("plus")}<div class="g"><span class="rn">Einkunft hinzufügen</span></div></a></li>'
page('einkuenfte-a', 'einkuenfte', 'Weitere Einkünfte', head('Weitere Einkünfte', 'Regelmäßiges Einkommen neben dem Gehalt') + G(
    card('<ul class="list lines">' + ''.join(inc_row(*i) for i in INC) + addrow + '</ul>', 'card pad stack'),
    notice('Gezählt wird nur, was zum persönlichen Einkommen gehört. Der Betrag steht im Monat.', 'accent', 'info')))
def year_line(a, b):
    def pos(s):
        if s == '–': return 100
        m, y = s.split('.'); return max(0, min(100, ((int(y) - 2024) * 12 + int(m) - 1) / 36 * 100))
    l = pos(a); r = pos(b) if b != '–' else 100
    return f'<span class="meter" role="img" aria-label="von {a} bis {b}"><i class="mfill" style="width:{max(r - l, 4):.0f}%;margin-left:{l:.0f}%"></i></span>'
def inc_card(t, name, amt_, sub, a, b, z, icn, st):
    return card(f'<div class="row wrap">{M(icn)}<div class="g"><span class="rn">{name}</span><span class="rm">{t}</span></div><span class="rn tail">{amt_}<span class="rm">im Monat</span></span></div>' + year_line(a, b) +
                f'<div class="head2"><span class="rm">2024</span><span class="rm">2025</span><span class="rm">2026</span><span class="rm">2027</span></div><p class="rm">{a} bis {b if b != "–" else "offen"} · {"zählt zum Einkommen" if z == "ja" else "zählt nicht zum Einkommen"}</p>', 'card pad stack')
page('einkuenfte-b', 'einkuenfte', 'Weitere Einkünfte', head('Weitere Einkünfte', 'Jede Einkunft mit ihrem Zeitraum', '<span class="wide-only">' + btn('Einkunft hinzufügen', 'go', 'plus') + '</span>') + G(
    cols('c2', *[inc_card(*i) for i in INC])), bar='Einkunft')
trs = ''.join(f'<tr><td>{i[0]}</td><td>{i[1]}</td><td class="num">{i[2]}</td><td class="num">{i[4]}</td><td class="num">{i[5]}</td><td class="wide-only">{i[6]}</td><td class="wide-only">{btn("", "ghost icon-only", "edit")}</td></tr>' for i in INC)
page('einkuenfte-c', 'einkuenfte', 'Weitere Einkünfte', head('Weitere Einkünfte', 'Alle Einkünfte in einer Tabelle', btn('Einkunft hinzufügen', 'go', 'plus')) + G(
    card('<div class="table-wrap"><table class="table" aria-label="Weitere Einkünfte"><thead><tr><th>Art</th><th>Bezeichnung</th><th class="num">Monat</th><th class="num">von</th><th class="num">bis</th><th class="wide-only">zählt</th><th class="wide-only"></th></tr></thead><tbody>' + trs + '</tbody></table></div>', 'card pad stack')), bar='Einkunft')

# ============ 5. Dialogs ============
def sheet(title, body, foot):
    return f'<dialog class="sheet as-page size-s" aria-labelledby="st" open><div class="sheet-head"><h1 class="sheet-title" id="st">{title}</h1><a class="btn ghost icon-only" href="verlauf-a.html" aria-label="Schließen" title="Schließen">{ic("x")}</a></div><div class="sheet-body">{body}</div><div class="sheet-foot">{foot}</div></dialog>'
add_body = form(fld('Datum', 'datum', '1. Jan. 2027'), sel('Art', 'art', ['Gehalt', 'Steuer', 'Job', 'Extras'], 'Gehalt'), fld('Titel', 'titel', 'Gehaltserhöhung'),
                '<div class="field"><label for="f-note">Notiz</label><textarea class="textarea" id="f-note" rows="2">Jahresgespräch</textarea></div>',
                notice('Das Profil unten gilt am 1. Jan. 2027 und ist aus dem Profil davor übernommen. Ändere nur, was neu ist.', 'accent', 'info'),
                '<h2 class="section-title">Profil ab diesem Tag</h2>', *fgroup_gehalt('d'), *fgroup_steuer('d'), *fgroup_extras('d'))
page('dialog-hinzufuegen', 'verlauf', 'Verlauf', sheet('Änderung hinzufügen', add_body, f'<div class="sheet-foot-end">{btn("Abbrechen", "ghost")}{btn("Speichern", "go", "check")}</div>'))
del_body = (notice('Die Änderung „Teamleitung“ vom 1. Apr. 2024 wird gelöscht.', 'warn', 'alert') +
            '<p>Was mit den späteren Änderungen passiert:</p>' + lst(plain('1. Jul. 2024 · bAV 100 €', 'bleibt', 'Werte werden neu berechnet'), plain('1. Jan. 2025 · Gehaltserhöhung', 'bleibt', 'Jahresbrutto wird neu berechnet'), plain('1. Jan. 2026 · Gehaltserhöhung', 'bleibt', 'Jahresbrutto wird neu berechnet')) +
            '<p class="quiet">Das Profil ab 1. Apr. 2024 gilt dann wieder wie davor (55.120 € Jahresbrutto). Die Prozente der späteren Änderungen ändern sich.</p>')
page('dialog-loeschen', 'verlauf', 'Verlauf', sheet('Änderung löschen?', del_body, f'<div class="sheet-foot-end">{btn("Abbrechen", "ghost")}{btn("Löschen", "dgo", "trash")}</div>'))

# ---------- write ----------
def write(key, title, inner):
    used = sorted(set(re.findall(r'<use href="#([a-z0-9-]+)"', inner)))
    syms = ''.join(re.findall(r'<symbol id="%s".*?</symbol>' % re.escape(u), SPR, re.S)[0] for u in used)
    html = f'''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Gehalt · {title}</title>
<link rel="stylesheet" href="../../kit/tokens.css">
<link rel="stylesheet" href="../../kit/kit.css">
<link rel="stylesheet" href="../mock.css">
<link rel="stylesheet" href="gehalt.css">
</head>
<body>
<svg class="sprite" width="0" height="0" aria-hidden="true" focusable="false">{syms}</svg>
{inner}
<script src="../../kit/kit.js"></script>
</body>
</html>
'''
    open(OUT + key + '.html', 'w').write(html)
for k, (t, inner) in PAGES.items(): write(k, t, inner)

NAMES = {'uebersicht-a': 'Übersicht A · Karte oben', 'uebersicht-b': 'Übersicht B · Monate', 'uebersicht-c': 'Übersicht C · Liste',
         'rechner-a': 'Rechner A · Zwei Spalten', 'rechner-b': 'Rechner B · Schritte', 'rechner-c': 'Rechner C · Ergebnis zuerst',
         'verlauf-a': 'Verlauf A · Zeitleiste', 'verlauf-b': 'Verlauf B · Jahre', 'verlauf-c': 'Verlauf C · Stufen',
         'einkuenfte-a': 'Einkünfte A · Liste', 'einkuenfte-b': 'Einkünfte B · Karten', 'einkuenfte-c': 'Einkünfte C · Tabelle',
         'dialog-hinzufuegen': 'Dialog · Änderung hinzufügen', 'dialog-loeschen': 'Dialog · Änderung löschen'}
app = {'name': 'Gehalt', 'brand': 'Gehalt', 'icon': 'coins', 'side': [], 'real': True,
       'pages': [{'name': NAMES[k], 'kind': 'live', 'phone': '', 'wide': '', 'body': '', 'src': f'live/gehalt/{k}.html'} for k in NAMES],
       'accent': f'light-dark(oklch(0.52 0.12 {HUE}), oklch(0.78 0.14 {HUE}))'}
open('src/apps/gehalt.json', 'w').write(json.dumps(app, ensure_ascii=False, indent=1))
print(len(PAGES), 'drafts')
