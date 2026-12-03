# The pages (exec'd by gen.py). Structure and order follow finance/docs/PAGES.md; all data is made up.
G = lambda *a: '<div class="page-gap">' + ''.join(a) + '</div>'
def cols(cls, *a): return f'<div class="cols {cls}">' + ''.join(a) + '</div>'
def col(*a): return '<div class="stack">' + ''.join(a) + '</div>'
def lst(*rows): return '<ul class="list">' + ''.join(rows) + '</ul>'
def cardl(title, *rows): return card(lst(*rows), 'card pad stack', title)
M = lambda i, c=0: mark(i, c)

# ============ Start ============
hints = card(lst(
    row(M('alert', 8), 'Budget „Lebensmittel“ ist fast aufgebraucht', 'noch 38,00 € bis Monatsende', ic('right', 'icon chev')),
    row(M('clock', 1), 'Kündigung bis 15. Jan.: Streaming Beispiel', 'in 43 Tagen, Vertrag verlängert sich', ic('right', 'icon chev')),
    row(M('chart', 5), 'Der Kontostand fällt am 14. Dez. voraussichtlich unter 0', 'um 120 €, siehe Prognose', ic('right', 'icon chev')),
    row(M('check-circle', 2), 'Kategorien prüfen', '7 Buchungen mit vorgeschlagener Kategorie', badge('7', 'wait')),
    row(M('arrows', 6), 'Mögliche Umbuchungen', '3 Paare, die zusammengehören', badge('3', 'wait')),
) + '<a class="btn ghost wide" href="#">Alle 9 ansehen</a>', 'card pad stack', 'Hinweise')
t_wealth = card(f'<div class="head2"><div><div class="big">48.215 €</div><div class="rm">{change("1.240 € in 30 Tagen")}</div></div></div>' + spark([40, 41, 40.5, 42, 43, 42.6, 44, 45.1, 46, 47, 48.2]) + '<p class="quiet">letzte 90 Tage</p>', 'card pad stack', 'Vermögen')
t_avail = card(f'<div class="big">6.480 €</div><div class="rm">Verfügbar, gebucht auf den liquiden Konten</div><div class="rm">bis Monatsende voraussichtlich 5.910 €</div>', 'card pad stack', 'Verfügbar')
t_month = card(trio([('2.350 €', 'Einnahmen'), ('1.612 €', 'Ausgaben'), ('31 %', 'Sparquote')]) + '<p class="quiet">bis zum gleichen Tag im Vormonat: Ausgaben ' + change('84 € weniger', 'down', 'ok') + '</p>', 'card pad stack', 'Diesen Monat')
t_budget = card(meter('Lebensmittel', 'noch 38,00 € · 91 %', 91, 'warn', 0) + meter('Freizeit', 'noch 32,00 € · 84 %', 84, 'warn', 6), 'card pad stack', 'Budgets')
t_next = card(lst(
    row(M('house-loan', 3), 'Miete', 'morgen · Vertrag', amt('−780,00 €')),
    row(M('briefcase', 2), 'Gehalt', '28. Dez. · Einkommen', amt('+2.350,00 €', True)),
    row(M('plug', 4), 'Stadtwerke', '2. Jan. · Vertrag', amt('−86,00 €'), badge('Zahlung fehlt', 'danger')),
    row(M('tag', 6), 'Streaming Beispiel', '3. Jan. · Vertrag', amt('−11,99 €'), badge('Kündigung bis 15. Jan.', 'wait')),
    row(M('clock', 7), 'Vorgemerkt Beispiel', '4. Jan. · vorgemerkt', amt('−20,50 €')),
), 'card pad stack', 'Als Nächstes')
page('start', 'start', 'Start', G(cols('c2', col(hints, t_wealth, t_month), col(t_avail, t_budget, t_next))))

# ============ Konten ============
def acct(icn, cat, name, sub, val, refresh=True, plain=False):
    end = f'<span class="tail"><span class="rn">{val}</span></span>' if val else '<button class="btn sm" type="button">Stand eintragen</button>'
    ref = f'<button class="btn ghost icon-only wide-only" aria-label="Jetzt aktualisieren" title="Jetzt aktualisieren">{ic("refresh")}</button>' if refresh else ''
    return row(M(icn, cat), name, sub, end + ref + f'<button class="btn ghost icon-only" aria-label="Mehr" title="Mehr">{ic("more")}</button>')
g1 = fold('Alltag', '3 Konten', lst(
    acct('bank', 0, 'Girokonto', 'Beispielbank · Girokonto · gebucht 3. Dez. · aktualisiert vor 2 Std.', '3.412,18 €'),
    acct('card', 1, 'Kreditkarte', 'Beispielbank · Kreditkarte · gebucht 2. Dez. · Zustimmung endet in 4 Tagen', '−286,40 €'),
    acct('wallet', 5, 'Bargeld', 'Bargeld · eingetragen 28. Nov.', '85,00 €', refresh=False)), '<span class="rn">3.210,78 €</span>', '', True)
g2 = fold('Sparen', '2 Konten', lst(
    acct('piggy', 2, 'Tagesgeld', 'Beispielbank · Tagesgeld · gebucht 3. Dez. · aktualisiert vor 2 Std.', '9.400,00 €'),
    acct('safe', 4, 'Notgroschen', 'Beispiel-Direktbank · Festgeld · eingetragen 1. Dez.', '', refresh=False)), '<span class="rn">9.400,00 €</span>', '', True)
g3 = fold('Depots', '1 Konto', lst(acct('coin', 6, 'Wertpapierdepot', 'Beispiel-Direktbank · Depot · Bericht 2. Dez.', '14.870,52 €')), '<span class="rn">14.870,52 €</span>', '', True)
g4 = fold('Ausgeblendet', '1 Konto', lst(acct('bank', 9, 'Altes Girokonto', 'Beispielbank · Girokonto · gebucht 12. Mai', '0,00 €', refresh=False)), '', '', False)
shared = card(lst(row(M('user', 7), 'Haushaltskonto', 'geteilt von Alex, nur lesen', amt('1.120,00 €'))), 'card pad stack', 'Geteilt mit mir')
page('konten', 'konten', 'Konten', G(cols('c2', col(g1, g2), col(g3, g4, shared))), ('Konto', ['Datei einlesen']))

# ============ Buchungen ============
def b(m, who, sub, a, plus=False, cat=None, acc='Girokonto', exp=False):
    extra = (f'<span class="badge cat-soft cat-{cat[1]} wide-only">{cat[0]}</span>' if cat else '') + f'<span class="rm wide-only">{acc}</span>'
    return drow(m, who, sub, inc(a) if plus else a, exp).replace('<span class="day-amount">', extra + '<span class="day-amount">')
mk = lambda i, c: mark(i, c)
ini = lambda t: mark(None, 8, t)
fut = day('Fr. 19. Dez.', 'voraussichtlich 4.012,08 €', b(mk('house-loan', 3), 'Miete', 'Vertrag · monatlich', '−780,00 €', cat=('Wohnen', 3), exp=True), 'future') + \
      day('Mo. 8. Dez.', 'voraussichtlich 4.790,08 €', b(mk('tag', 6), 'Streaming Beispiel', 'Vertrag · Kündigung bis 15. Jan.', '−11,99 €', cat=('Freizeit', 6), exp=True) +
          b(mk('cart', 0), 'Budget Lebensmittel', 'Budget · noch 38,00 €', '−38,00 €', cat=('Lebensmittel', 0), exp=True), 'future') + \
      day('Fr. 5. Dez.', 'voraussichtlich 4.840,07 €', b(ini('V'), 'Vorgemerkt Beispiel', 'Zahlung 2 · vorgemerkt', '−40,50 €'), 'future')
today = day('Heute', '4.880,57 €', b(mk('cart', 0), 'Supermarkt Beispiel', 'Einkauf Nr. 41 · Lebensmittel', '−42,17 €', cat=('Lebensmittel', 0)) +
            b(mk('coffee', 5), 'Bäckerei Beispiel', 'Frühstück · Umbuchung offen', '−6,80 €', cat=('Café', 5)), 'today')
past = day('Fr. 28. Nov.', '4.929,54 €', b(mk('briefcase', 2), 'Arbeitgeber Beispiel GmbH', 'Gehalt November', '+2.350,00 €', True, ('Einkommen', 2))) + \
       day('Do. 27. Nov.', '2.579,54 €', b(mk('plug', 4), 'Stadtwerke Musterstadt', 'Abschlag Strom · Vertrag', '−86,00 €', cat=('Wohnen', 3)) +
           b(mk('ticket', 7), 'Kino Beispiel', 'Aufgeteilt · 2 Zeilen', '−24,00 €', cat=('Freizeit', 6))) + \
       day('Mi. 26. Nov.', '2.689,54 €', b(ini('M'), 'Markthalle', 'Einkauf Nr. 40', '−31,95 €', cat=('Lebensmittel', 0)))
bk = G(f'<div class="stack">{toolbar("Buchungen suchen", "Filter", active(["Girokonto"]), True)}</div>',
       notice('3 mögliche Umbuchungen. <a href="#">Ansehen</a>', '', 'arrows'),
       '<div class="head2"><div class="chips"><a class="chip" href="#">Heute</a></div><button class="btn sm" type="button">Auswählen</button></div>',
       f'<div class="day-list marks-round"><div class="day-days">{fut}{today}{past}</div></div>')
page('buchungen', 'buchungen', 'Buchungen', bk, ('Buchung', ['Auswählen']))

# ============ Planung: Verträge ============
def ct(i, c, name, sub, a, plus=False, tag=''):
    return row(M(i, c), name, sub, amt(a, plus), tag)
vt = G(capsule(PLAN, 'Verträge'), toolbar('Verträge suchen', None, chips(['Aktiv', 'Beendet', 'Einnahmen'], 'Aktiv')),
  cols('c2', col(card(trio([('864 €', 'Pro Monat'), ('10.368 €', 'Pro Jahr')]) + '<p class="quiet">Aktive Ausgaben, die als Fixkosten zählen.</p>', 'card pad stack'),
      fold('Vorschläge', '2 erkannte Verträge', lst(
          row(M('tag', 6), 'Streaming Musik Beispiel', 'monatlich · 9,99 € · 14 Zahlungen', '<button class="btn go sm" type="button">Anlegen</button><button class="btn ghost sm" type="button">Nein</button>', badge('sicher', 'ok')),
          row(M('plane', 5), 'Fitness Beispiel', 'monatlich · 24,90 € · 7 Zahlungen', '<button class="btn go sm" type="button">Anlegen</button><button class="btn ghost sm" type="button">Nein</button>', badge('wahrscheinlich', 'wait'))), '', '', True),
      card(lst(row(M('arrows', 1), 'Streaming Beispiel', '9,99 € → 11,99 € (+20 %)', '<button class="btn go sm" type="button">Übernehmen</button><button class="btn ghost sm" type="button">Ignorieren</button>')), 'card pad stack', 'Preisänderungen')),
    col(card(lst(
        ct('house-loan', 3, 'Miete', 'monatlich · nächste Zahlung 19. Dez.', '−780,00 €'),
        ct('briefcase', 2, 'Gehalt', 'monatlich · nächste Zahlung 28. Dez.', '+2.350,00 €', True),
        ct('plug', 4, 'Stadtwerke Strom', 'monatlich · nächste Zahlung 2. Jan.', '−86,00 €', badge('Zahlung fehlt', 'danger')),
        ct('tag', 6, 'Streaming Beispiel', 'monatlich · nächste Zahlung 3. Jan.', '−11,99 €', badge('Kündigung bis 15. Jan.', 'wait')),
        ct('shield', 8, 'Haftpflicht Beispiel', 'jährlich · nächste Zahlung 1. Mär.', '−62,00 €'),
        ct('wifi', 5, 'Internet Beispiel', 'monatlich · nächste Zahlung 5. Jan.', '−39,99 €', badge('zählt nicht als Fixkosten', 'no')),
        ct('piggy', 7, 'Altes Fitnessstudio', 'beendet am 30. Sept.', '−29,90 €', badge('gekündigt', 'gone'))), 'card pad stack'))))
page('vertraege', 'planung', 'Planung', vt, ('Vertrag', ['Zusammenführen']))

# ============ Planung: Budgets ============
def bud(i, c, name, per, spent, of, extra, tone=''):
    pct = round(spent / of * 100)
    return f'<div class="row wrap tall">{M(i, c)}<div class="g"><span class="rn">{name}</span><span class="rm">{per}</span>{meter("", extra, pct, tone, c, 80).replace("<span class=\"meter-label\"></span>", "")}</div></div>'
bgt = G(capsule(PLAN, 'Budgets'), toolbar('Budgets suchen', None),
  cols('c2', col(sect('Monatlich'),
     card(trio([('1.200 €', 'Budgetiert'), ('842 €', 'Ausgegeben'), ('358 €', 'Übrig')]), 'card pad stack'),
     card(bud('cart', 0, 'Lebensmittel', 'Dezember 2026', 362, 400, 'noch 38,00 € · 28 Tage', 'warn') + bud('ticket', 6, 'Freizeit', 'Dezember 2026', 168, 200, 'noch 32,00 € · 28 Tage inkl. 25,00 € Übertrag', 'warn') +
          bud('car', 4, 'Mobilität', 'Dezember 2026', 92, 300, 'noch 208,00 €', ''), 'card pad stack')),
   col(sect('Wöchentlich'),
     card(bud('coffee', 5, 'Café und Snacks', '1.–7. Dez. (bis heute)', 24, 20, 'überzogen um 4,00 €', 'danger'), 'card pad stack'),
     sect('Quartalsweise'),
     card(bud('gift', 3, 'Geschenke', '4. Quartal 2026', 140, 300, 'noch 160,00 € · ohne 1 Buchung in USD', ''), 'card pad stack'))))
page('budgets', 'planung', 'Planung', bgt, ('Budget', None))

# ============ Planung: Prognose ============
plan = [3412, 3000, 2300, 1500, 700, -120, 400, 2300, 1900, 1500, 1000, 700, 300, 2900]
fixed = [3412, 3250, 2900, 2500, 2100, 1700, 1500, 3500, 3300, 3100, 2900, 2700, 2500, 4100]
ch = chart_frame('Kontostand, voraussichtlich', [(1, 'Nur Verträge und Einnahmen'), (0, 'Mit Budgets bis zum Rand')],
    area(fixed, 3000, 1, -1000) + area(plan, 3000, 0, -1000), ['2.000 €', '1.000 €', '0 €'], ['Heute', '15. Dez.', '1. Jan.', '15. Jan.', '1. Feb.'], 220)
bew = lambda a, s: s
prog = G(capsule(PLAN, 'Prognose'),
  f'<div class="stack">{chips(["30 Tage", "3 Monate", "1 Jahr", "+ 1 Jahr"], "3 Monate")}{active(["Ohne Streaming Beispiel", "Einmalig −800 € am 3. Feb."])}</div>',
  cols('c32', col(ch + '<p class="quiet">voraussichtlich · Beträge in Fremdwährung zum heutigen Kurs</p>',
        notice('Am 14. Dez. fällt der Kontostand voraussichtlich unter 0, um 120 €. <a href="#">Was bewegt es?</a>', 'warn', 'alert')),
      col(card(trio([('−120 €', 'Tiefster Stand · 14. Dez.'), ('2.180 €', 'Stand am Ende · 3. Mär.')], '') , 'card pad stack'),
          f'<div class="day-list marks-round"><div class="day-days">' + day('Mo. 8. Dez.', 'selektierter Tag', b(mk('tag', 6), 'Streaming Beispiel', 'Vertrag', '−11,99 €', exp=True, acc='') + b(mk('cart', 0), 'Budget Lebensmittel', 'Budget · Tagesanteil 4,00 €', '−4,00 €', exp=True, acc='') + b(ini('V'), 'Vorgemerkt Beispiel', 'vorgemerkt', '−20,50 €', exp=True, acc=''), 'future') +
          day('Fr. 19. Dez.', '', b(mk('house-loan', 3), 'Miete', 'Vertrag', '−780,00 €', exp=True, acc=''), 'future') + day('Fr. 28. Dez.', '', b(mk('briefcase', 2), 'Gehalt', 'Einkommen', '+2.350,00 €', True, exp=True, acc=''), 'future') + '</div></div>')),
  '')
page('prognose', 'planung', 'Planung', prog, ('Was wäre wenn', ['Ohne Vertrag …', 'Einmalige Zahlung']))

# ============ Vermögen ============
hist = chart_frame('Verlauf', [(0, 'Vermögen')],
    area([41200, 41800, 42100, 41900, 43000, 44200, 45100, 46000, 46900, 47500, 48215], 50000, 0, 30000), ['45.000 €', '40.000 €', '35.000 €'], ['Dez. 25', 'Mär.', 'Jun.', 'Sep.', 'Dez. 26'], 200,
    '<nav class="tabbar swipe" aria-label="Zeitraum">' + ''.join(f'<a class="tabbar-item" href="#"{" aria-current=\"page\"" if t == "1 Jahr" else ""}><span>{t}</span></a>' for t in ['3 Monate', '6 Monate', '1 Jahr', '5 Jahre', 'Alles']) + '</nav>') + \
    '<p class="quiet mt">14 Tage ohne Kurs für USD · Konto Tagesgeld ab 12. Sept.</p>'
head = card(f'<div class="big">48.215 €</div><div class="rm">{change("1.240 € in 12 Monaten")}</div><p class="quiet">ohne 2 Beträge in USD · <a href="#">Kurse</a></p><details><summary class="rm">in Originalwährungen</summary>' + lst(row(M('coin', 2), 'Euro', '', amt('47.915,00 €')), row(M('coin', 5), 'US-Dollar', 'ohne Kurs, nicht gezählt', amt('330,00 $'))) + '</details>', 'card pad stack')
comp = card(
    meter('Konten', '13.567 € · 28 %', 28, '', 0).replace('class="meter-row', 'class="meter-row') +
    meter('Depots', '14.871 € · 31 %', 31, '', 1) + meter('Sachwerte', '38.000 € · 79 %', 79, '', 2) +
    f'<div class="meter-head"><span class="meter-label">Schulden</span><span class="meter-text">−18.223 €</span></div>', 'card pad stack', 'Zusammensetzung')
sach = card('<p class="section-title">Immobilien</p>' + lst(row(M("house-loan", 3), 'Wohnung Beispielstadt', 'bewertet am 12. Mai 2026', amt('38.000 €'), badge('älter als 12 Monate', 'wait'))) +
  '<p class="section-title">Fahrzeuge</p>' + lst(row(M("car", 4), 'Kleinwagen', 'bewertet am 3. Nov. 2026', amt('9.200 €'))), 'card pad stack', 'Sachwerte')
depot = fold('Wertpapierdepot', 'Beispiel-Direktbank · Bericht 2. Dez.', chips(['1 Monat', '3 Monate', 'seit Jahresbeginn', '1 Jahr', 'Gesamt'], '1 Jahr') +
  trio([('+4,2 %', 'Zeitgewichtet'), ('nicht verfügbar', 'Geldgewichtet')]) + '<p class="quiet">Geldgewichtet braucht alle Käufe.</p>' +
  sect('Positionen') + lst(row(mark(None, 0, 'W'), 'Welt-Fonds Beispiel', '120 Stück · 98,40 € am 2. Dez.', amt('11.808 €')),
       row(mark(None, 1, 'A'), 'Anleihe Beispiel', '30 Stück · 101,50 € am 2. Dez.', amt('3.045 €')),
       row(mark(None, 2, 'A'), 'Aktie Beispiel', '12 Stück · Kurs fehlt', '<button class="btn sm" type="button">Kurs eintragen</button>')), '<span class="rn">14.871 €</span>', M('coin', 1), True)
kredit = fold('Kredit Wohnung', 'laut Plan · 18.223 € Restschuld', trio([('620 €', 'Rate'), ('3,1 %', 'Zins'), ('18.223 €', 'Restschuld'), ('Mär. 2030', 'Ende')]) +
  chart_frame('Restschuld', [(3, 'Restschuld')], area([18223, 14800, 11200, 7400, 3400, 0], 20000, 3), ['15.000 €', '10.000 €', '5.000 €'], ['2026', '2027', '2028', '2029', '2030'], 140) +
  '<button class="btn wide" type="button">Neue Restschuld eintragen</button>', '<span class="rn">−18.223 €</span>', M('house-loan', 3), False)
vm = G(cols('c32', col(head, hist), col(comp, sach)), cols('c2', col(sect('Depots'), depot), col(sect('Kredite'), kredit)))
page('vermoegen', 'vermoegen', 'Vermögen', vm, ('Wert', ['+ Kredit', 'Kurse aktualisieren']))

# ============ Analyse: Auswertung ============
months = ['Jul.', 'Aug.', 'Sep.', 'Okt.', 'Nov.', 'Dez.']
inc_v = [2300, 2350, 2350, 2350, 2900, 2350]; out_v = [1850, 1620, 1710, 1980, 1790, 1612]
def bars(a, b, top, ws=(0, 1)):
    n = len(a); out = ''
    for i in range(n):
        x = 100 * i / n
        for k, (v, s) in enumerate(((a[i], ws[0]), (b[i], ws[1]))):
            h = v / top * 100; w = 100 / n * 0.34; xx = x + 100 / n * (0.14 + k * 0.38)
            out += f'<rect class="ch-layer ch-s{s}" x="{xx:.2f}" y="{100-h:.2f}" width="{w:.2f}" height="{h:.2f}" rx="0.6"></rect>'
    return out
bch = chart_frame('Einnahmen und Ausgaben', [(0, 'Einnahmen'), (4, 'Ausgaben')], bars(inc_v, out_v, 3000, (0, 4)), ['2.250 €', '1.500 €', '750 €'], months, 200)
def cr(i, c, name, a, pct, kids=''):
    return f'<li><div class="row wrap tall">{M(i, c)}<div class="g"><span class="rn">{name}</span>{meter("", str(pct) + " %", pct, "", c).replace("<span class=\"meter-label\"></span>", "")}</div>{amt(a)}</div>{kids}</li>'
def ck(name, a): return f'<div class="row wrap"><span class="avatar av-row" aria-hidden="true"></span><div class="g"><span class="rm">{name}</span></div><span class="rm">{a}</span></div>'
cat_t = card('<ul class="list">' + cr('house-loan', 3, 'Wohnen', '866,00 €', 54, ck('Miete', '780,00 €') + ck('Strom', '86,00 €')) + cr('cart', 0, 'Lebensmittel', '362,10 €', 22, ck('Supermarkt', '298,30 €') + ck('Bäckerei', '63,80 €')) +
             cr('ticket', 6, 'Freizeit', '168,00 €', 10) + cr('car', 4, 'Mobilität', '92,00 €', 6) + cr('tag', 8, 'Ohne Kategorie', '123,90 €', 8) + '</ul>', 'card pad stack', 'Ausgaben nach Kategorie')
mer = card(lst(row(M('cart', 0), 'Supermarkt Beispiel', '9 Buchungen', amt('298,30 €')), row(M('house-loan', 3), 'Hausverwaltung Beispiel', '1 Buchung', amt('780,00 €')),
               row(mark(None, 8, 'M'), 'Markthalle', '4 Buchungen', amt('96,40 €')), row(M('plug', 4), 'Stadtwerke Musterstadt', '1 Buchung', amt('86,00 €')),
               row(M('coffee', 5), 'Weitere', '12 Buchungen', amt('212,30 €'))), 'card pad stack', 'Händler')
ana = G(capsule(ANAL, 'Auswertung'),
  f'<div class="head2">{chips(["Monat", "Quartal", "Jahr", "12 Monate", "Gehaltszyklus", "Zeitraum"], "Monat")}<div class="step" role="group"><a class="btn ghost icon-only" href="#" aria-label="Zurück">{ic("left")}</a><span class="period-name"><span class="period-text">Dezember 2026</span></span><a class="btn ghost icon-only" href="#" aria-label="Weiter">{ic("right")}</a></div></div>',
  card(trio([('2.350 €', 'Einnahmen', change('0 €', 'up')), ('1.612 €', 'Ausgaben', change('84 €', 'down', 'ok')), ('738 €', 'Zurückgelegt'), ('31 %', 'Sparquote', change('4 Pkt.', 'up', 'ok'))]) + '<p class="quiet">3 vorgemerkte Buchungen nicht gezählt. Änderungen bis zum gleichen Tag im Vormonat.</p>', 'card pad stack'),
  cols('c32', col(bch, cat_t), col(mer)))
page('analyse', 'analyse', 'Analyse', ana)

# ============ Einstellungen ============
def go(i, c, name, sub, end=''):
    return f'<li><a class="row wrap" href="#">{M(i, c)}<div class="g"><span class="rn">{name}</span><span class="rm">{sub}</span></div>{end}{ic("right", "icon chev")}</a></li>'
st = G(cols('c2', col(card(lst(go('tag', 0, 'Kategorien', '24 Kategorien'), go('filter', 1, 'Regeln', '8 eigene Regeln'), go('bag', 2, 'Händler', '63 Händler'), go('folder', 3, 'Sammlungen', '3 Sammlungen')), 'card pad stack', 'Ordnen'),
      card(lst(go('upload', 4, 'Import aus Datei', 'CSV und Finanzguru, 4 frühere Importe'), go('bank', 5, 'Bankverbindungen', '1 Verbindung · Zustimmung endet in 4 Tagen', badge('Handeln', 'wait')), go('user', 6, 'Teilen', 'Haushaltskonto mit 1 Person'), go('receipt', 7, 'Steuern', 'Analyse › Steuern', sw(True))), 'card pad stack', 'Finanzen')),
   col(card(lst(go('download', 8, 'Daten', 'Exportieren und Wiederherstellen'), go('key', 9, 'Apps', 'Wer meine Daten abfragen darf'), go('spark', 0, 'KI', 'Einwilligung und was das Haus verlässt'), go('bell', 1, 'Mitteilungen', 'Schalter und Schwellen')), 'card pad stack', 'Daten und Zugriff'),
      card(f'<div class="field"><span class="field-label">Aussehen</span><div class="mini" role="radiogroup"><span class="thumb" aria-hidden="true"></span><label><input type="radio" name="v" checked><span>Automatisch</span></label><label><input type="radio" name="v"><span>Hell</span></label><label><input type="radio" name="v"><span>Dunkel</span></label></div></div>' +
           lv('Passkeys', 'Anmelden ohne Passwort', '<a class="btn sm" href="#">Verwalten</a>'), 'card pad stack', 'Allgemein'))))
page('einstellungen', 'einstellungen', 'Einstellungen', st)

# ============ Kategorien (Einstellungen > Ordnen) ============
def kids(*xs): return lst(*[row(M(i, c), n, f'{k} Buchungen', f'<button class="btn ghost icon-only" aria-label="Mehr">{ic("more")}</button>') for i, c, n, k in xs])
kat = G(toolbar('Kategorien suchen', None, chips(['Archivierte zeigen'])),
  cols('c2', col(
    fold('Wohnen', '128 Buchungen', kids(('house-loan', 3, 'Miete', 12), ('plug', 3, 'Strom', 12), ('wifi', 3, 'Internet', 11)), '', M('house-loan', 3), True),
    fold('Lebensmittel', '212 Buchungen', kids(('cart', 0, 'Supermarkt', 140), ('coffee', 0, 'Bäckerei', 72)), '', M('cart', 0), True),
    fold('Freizeit', '64 Buchungen', kids(('ticket', 6, 'Kino und Konzerte', 20), ('plane', 6, 'Reisen', 44)), '', M('ticket', 6), False)),
   col(fold('Mobilität', '41 Buchungen', kids(('car', 4, 'Auto', 20), ('bus', 4, 'Bahn und Bus', 21)), '', M('car', 4), False),
       fold('Einkommen', '24 Buchungen', kids(('briefcase', 2, 'Gehalt', 12), ('gift', 2, 'Sonstiges', 12)), '', M('briefcase', 2), False),
       fold('Gesundheit', '18 Buchungen', kids(('pill', 8, 'Apotheke', 18)), '', M('pill', 8), False))))
page('kategorien', 'einstellungen', 'Kategorien', kat, ('Kategorie', ['Vorschläge der KI']), 'einstellungen.html')

# ============ Import (Einstellungen > Import aus Datei) ============
steps = '<div class="chips"><span class="chip on">1 Datei</span><span class="chip">2 Konten und Stände</span><span class="chip">3 Probelauf</span></div>'
drop = f'<div class="card pad stack"><div class="empty"><div class="empty-mark">{ic("upload")}</div><h2 class="empty-title">Datei hierher ziehen</h2><p class="empty-text">CSV oder Finanzguru-Export, höchstens 50 MB.</p><a class="btn go" href="#">{ic("file")}Datei wählen</a></div></div>'
hist_i = card(lst(
    row(M('file', 0), 'finanzguru-export.xlsx', '412 neue Buchungen · 28. Nov.', f'<button class="btn ghost icon-only" aria-label="Mehr">{ic("more")}</button>'),
    row(M('file', 1), 'beispielbank-2026.csv', '96 neue, 12 ergänzt · 3. Nov.', f'<button class="btn ghost icon-only" aria-label="Mehr">{ic("more")}</button>'),
    row(M('file', 2), 'kreditkarte-okt.csv', '31 neue Buchungen · 1. Nov. · zurückgenommen', badge('zurückgenommen', 'gone'))), 'card pad stack', 'Bisher')
page('import', 'einstellungen', 'Import aus Datei', G(steps, cols('c2', drop, hist_i)), ('Probelauf ansehen', None), 'einstellungen.html')
