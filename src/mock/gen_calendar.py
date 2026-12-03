# The real pages of the Kalender app (calendar repository, src/Calendar/wwwroot: day.js, week.js, plan.js, tasks.js, import.js, changes.js, settings.js) in the kit's look.
from lib import *
import basecards as B

APP, HUE = 'Kalender', 28
PLACES = [('list', 'Tag', False), ('grid', 'Woche', False), ('check-circle', 'Plan', False), ('activity', 'Änderungen', False), ('sliders', 'Einstellungen', True)]
OUT = 'src/mock/calendar/%s.html'


def page(name, current, body, title_phone=''):
    open(OUT % name, 'w').write(shell(APP, 'clock', HUE, PLACES, current, body, 'A', 'anna', title_phone))


def m(h, mi=0):
    return h * 60 + mi


def mins(s):
    a, b = s.split(':')
    return int(a) * 60 + int(b)


# ---------- shared: the day navigation, the sentence field, the notice row ----------

def daynav(prev, nxt):
    return ('<div class="cluster between daynav">%s%s%s</div>' % (ibtn('left', prev), btn('Heute', 'outline'), ibtn('right', nxt)))


def parse_field():
    return ('<form class="card pad stack ai-parse" onsubmit="return false">%s%s</form>'
            % (field('Sag, was du planen möchtest', 'text', '', 'text', None, 'z. B. Zahnarzt nächsten Dienstag 15 Uhr, eine Stunde'),
               btn('Vorschlagen', 'go', 'spark')))


# ---------- Tag ----------

def day_events():
    # (kind, title, from, to, lane, lanes, state)
    return [('task', 'Projektbericht schreiben', '08:00', '08:45', 0, 1, ''),
            ('own', 'Team-Besprechung', '09:00', '10:00', 0, 1, ''),
            ('own', 'Gespräch mit Sam', '11:30', '12:15', 0, 1, ''),
            ('routine', 'Spaziergang', '12:25', '13:10', 0, 1, 'done'),
            ('own', 'Zahnarzt', '14:00', '15:00', 0, 1, ''),
            ('routine', 'Training', '17:00', '18:00', 0, 1, ''),
            ('own', 'Chorprobe', '18:30', '19:30', 0, 2, ''),
            ('read', 'Elternabend Schule', '18:45', '19:45', 1, 2, ''),
            ('routine', 'Lesen', '20:00', '20:45', 0, 1, '')]


def timeline():
    start, end, row_h = 7, 21, 56
    hours = ''.join('<span class="tl-hour" style="--top:%dpx">%02d:00</span>' % ((h - start) * row_h, h) for h in range(start, end))
    evs = ''
    for kind, title, a, b, lane, lanes, state in day_events():
        top = (mins(a) - start * 60) / 60 * row_h
        hgt = max((mins(b) - mins(a)) / 60 * row_h, 22)
        evs += ('<button class="tl-ev ev %s %s" type="button" style="--top:%dpx;--h:%dpx;--lane:%d;--lanes:%d"><span class="ev-title">%s</span><span class="ev-time">%s–%s</span></button>'
                % (kind, state, top, hgt, lane, lanes, esc(title), a, b))
    return ('<section class="card flush tl-card"><div class="tl-wrap"><div class="tl" style="--rows:%d;--row-h:%dpx">%s%s</div></div></section>' % (end - start, row_h, hours, evs))


def day():
    overview = card('Übersicht des Tages',
                    '<ul class="overview-lines stack s" style="list-style:none;margin:0;padding:0">'
                    '<li>Termine: 09:00 Team-Besprechung, 11:30 Gespräch mit Sam, 14:00 Zahnarzt +1 weitere</li>'
                    '<li>Routinen und Pausen: 12:25 Spaziergang, 17:00 Training, 20:00 Lesen</li>'
                    '<li>Erste Aufgaben: 08:00 Projektbericht schreiben</li>'
                    '<li>Hat nicht gepasst: Yoga</li></ul>')
    hints = '<section class="stack hints" aria-label="Hinweise zum Plan">%s</section>' % notice('„Yoga“ hat nicht gepasst: keine freie Zeit in seinem Zeitfenster.', 'warn')
    allday = '<div class="chips tight"><button class="chip ev fixed" type="button">Müllabfuhr: Biotonne</button><button class="chip ev birthday" type="button">Geburtstag Oma Rose</button></div>'
    side = '<div class="side-col">%s%s%s%s</div>' % (parse_field(), overview, hints, allday)
    body = (head('Montag, 7. Dezember', actions=btn('Neuer Eintrag', 'go', 'plus')) +
            '<div class="page stack">%s<div class="split">%s%s</div></div>' % (daynav('Vorheriger Tag', 'Nächster Tag'), side, timeline()))
    page('day', 'Tag', body, 'Montag, 7. Dezember')


# ---------- Woche ----------

def week():
    days = [
        ('Mo. 7. Dez.', True, [('task', '08:00–08:45', 'Projektbericht schreiben'), ('own', '09:00–10:00', 'Team-Besprechung'), ('own', '11:30–12:15', 'Gespräch mit Sam'), ('routine', '12:25–13:10', 'Spaziergang'), ('own', '14:00–15:00', 'Zahnarzt'), ('routine', '17:00–18:00', 'Training'), ('own', '18:30–19:30', 'Chorprobe'), ('routine', '20:00–20:45', 'Lesen')]),
        ('Di. 8. Dez.', False, [('own', '08:30–12:00', 'Workshop'), ('break', '12:10–12:25', 'Pause'), ('routine', '12:25–13:10', 'Spaziergang'), ('task', '13:10–13:55', 'Steuerunterlagen sortieren'), ('own', '19:00–20:00', 'Elterngespräch'), ('routine', '20:10–20:55', 'Lesen')]),
        ('Mi. 9. Dez.', False, [('birthday', 'Ganztägig', 'Geburtstag Oma Rose'), ('own', '09:00–10:00', 'Team-Besprechung'), ('routine', '12:00–12:45', 'Spaziergang'), ('own', '15:30–16:00', 'Friseur'), ('routine', '17:00–18:00', 'Training'), ('routine', '20:00–20:45', 'Lesen')]),
        ('Do. 10. Dez.', False, [('task', '08:00–08:45', 'Keller aufräumen'), ('own', '12:30–13:30', 'Mittagessen mit Jo'), ('routine', '13:40–14:25', 'Spaziergang'), ('own', '16:00–17:30', 'Projektreview'), ('break', '17:40–17:55', 'Pause'), ('routine', '20:00–20:45', 'Lesen')]),
        ('Fr. 11. Dez.', False, [('task', '09:00–09:30', 'Plan für nächste Woche'), ('routine', '12:00–12:45', 'Spaziergang'), ('own', '17:00–18:00', 'Autowerkstatt'), ('routine', '18:15–19:15', 'Training'), ('routine', '20:00–20:45', 'Lesen')]),
        ('Sa. 12. Dez.', False, [('fixed', 'Ganztägig', 'Müllabfuhr: Papier'), ('task', '08:00–08:45', 'Keller aufräumen'), ('own', '10:00–11:00', 'Wochenmarkt'), ('routine', '12:00–12:45', 'Spaziergang'), ('own', '15:00–18:00', 'Sams Geburtstagsfeier'), ('routine', '20:00–20:45', 'Lesen')]),
        ('So. 13. Dez.', False, [('own', '11:00–13:00', 'Familienbrunch'), ('break', '13:10–13:25', 'Pause'), ('routine', '13:25–14:10', 'Spaziergang'), ('routine', '20:00–20:45', 'Lesen')]),
    ]
    cols = ''
    for label, today, evs in days:
        items = ''.join('<li><button class="week-ev ev %s" type="button"><span class="week-time">%s</span><span class="week-title">%s</span></button></li>' % (k, t, esc(n)) for k, t, n in evs)
        cols += '<section class="week-day card%s"><a class="week-head" href="#">%s</a>%s</section>' % (' today' if today else '', label, ('<ul class="week-list">%s</ul>' % items) if items else '<p class="week-empty">nichts</p>')
    hints = '<section class="stack hints" aria-label="Hinweise zum Plan">%s%s</section>' % (
        notice('Mo. 7. Dez. · „Yoga“ hat nicht gepasst: keine freie Zeit in seinem Zeitfenster.', 'warn'),
        notice('Sa. 12. Dez. · „Pause“ hat nicht gepasst: keine freie Zeit in seinem Zeitfenster.', 'warn'))
    body = (head('Woche · 7. Dez.') + '<div class="page stack">%s%s%s%s<div class="week">%s</div></div>' % (
        daynav('Vorherige Woche', 'Nächste Woche'), parse_field(), hints, switch('Familie zeigen', 'family', False), cols))
    page('week', 'Woche', body, 'Woche · 7. Dez.')


# ---------- Plan: Routinen ----------

PLAN_TABS = lambda on: chips([(l, l == on) for l in ('Routinen', 'Aufgaben', 'Google Tasks')])


def plan():
    unplaced = card('Was nicht gepasst hat', muted('Die App sagt es, statt Blöcke zu stapeln. Schaffe Platz, kürze etwas oder lass es so.'),
                    ul(row('Yoga', ['Mo. 7. Dez. · keine freie Zeit in seinem Zeitfenster'], end=badge('nicht gelegt', 'gone')),
                       row('Pause', ['Sa. 12. Dez. · freie Zeit ist da, aber nur in zu kurzen Stücken'], end=badge('nicht gelegt', 'gone'))))

    def routine(title, when, stat, active=True, often=None):
        subs = [when, stat] + ([often] if often else [])
        return row(esc(title) + ('' if active else ' (pausiert)'), subs, end=ibtn('power' if active else 'check-circle', 'Routine pausieren' if active else 'Routine fortsetzen'))
    rows = [routine('Spaziergang', '45 Min · 12:00–18:00', 'Diese Woche 2 von 5 erledigt, 0 übersprungen. Letzte vier Wochen 14 von 20 erledigt.'),
            routine('Training', '60 Min · 3 Mal pro Woche · Mo, Mi, Fr · 17:00–20:00 · zu fester Zeit', 'Diese Woche 1 von 3 erledigt, 1 übersprungen. Letzte vier Wochen 8 von 12 erledigt.'),
            routine('Lesen', '45 Min · jeden Tag · 20:00–22:00', 'Diese Woche 3 von 5 erledigt, 2 übersprungen. Letzte vier Wochen 9 von 20 erledigt.', often='Oft übersprungen: kürzer machen, Zeitfenster verschieben oder pausieren?'),
            routine('Pause', '15 Min · Pause nach 90 Min Terminen · 09:00–18:00', 'Diese Woche 1 von 2 erledigt, 0 übersprungen. Letzte vier Wochen 5 von 8 erledigt.'),
            routine('Yoga', '30 Min · 2 Mal pro Woche · Di, Do · 07:00–09:00', 'Noch nichts war fällig.', active=False)]
    routines = card('Routinen', muted('Was du regelmäßig tun willst. Die App legt es in die freie Zeit, hält Abstand zu Terminen und ein Limit pro Tag ein.'),
                    ul(*rows), btn('Routine hinzufügen', 'outline', 'plus'))
    body = (head('Plan', actions=btn('Jetzt planen', 'go', 'refresh')) +
            '<div class="page stack l">%s<div class="two">%s%s</div></div>' % (PLAN_TABS('Routinen'), unplaced, routines))
    page('plan', 'Plan', body, 'Plan')


# ---------- Plan: Aufgaben ----------

def tasks():
    quick = card('Neue Aufgabe', form(field('Was zu tun ist', 'title', '', 'text', None, '', ' required maxlength="200"'),
                                    pair(field('Wie lange (Minuten)', 'minutes', '30', 'number'), field('Fällig am (optional)', 'due', '', 'date')),
                                    btn('Hinzufügen', 'go', 'plus')))

    def task(title, sub, area=None):
        tick = '<button class="tick" type="button" aria-label="Als erledigt markieren">%s</button>' % ic('circle')
        return '<li><div class="row wrap item">%s<div class="g"><span class="rn">%s</span><span class="rm">%s</span></div>%s</div></li>' % (tick, esc(title), esc(sub), badge(area, 'wait') if area else '')
    rows = [task('Projektbericht schreiben', '45 Min · fällig Mi. 9. Dez.', 'Arbeit'), task('Steuerunterlagen sortieren', '45 Min · fällig Fr. 11. Dez. · 20 Min erledigt', 'Haus'),
            task('Keller aufräumen', '90 Min', 'Haus'), task('Zahnarzttermin für Mia ausmachen', '10 Min · fällig Di. 8. Dez. · von notes'),
            task('Plan für nächste Woche', '30 Min · fällig Fr. 11. Dez.', 'Arbeit'), task('Geschenk für Oma Rose besorgen', '60 Min · fällig Mi. 9. Dez.', 'Familie'),
            task('Fahrradreifen wechseln', '60 Min'), task('Rezepte für die Feiertage sammeln', '30 Min', 'Familie')]
    flt = chips([('Alle', True), ('Diese Woche fällig', False), ('Ohne Datum', False), ('Ohne Bereich', False)])
    lst = '<ul class="list lines card flush">%s</ul>' % ''.join(rows)
    body = (head('Plan') + '<div class="page stack l">%s<div class="split">%s<div class="stack">%s%s</div></div></div>' % (PLAN_TABS('Aufgaben'), quick, flt, lst))
    page('tasks', 'Plan', body, 'Plan')


# ---------- Plan: Google Tasks ----------

def imp():
    first = card('Google Tasks einlesen (einmal)',
                 muted('Deine alten Google-Aufgaben werden einmal gelesen, nur gelesen, und mit einem Vorschlag in deine Bereiche sortiert, den du bestätigst. In Google Tasks wird nie etwas geschrieben. Danach kannst du die Erlaubnis wieder abgeben.'),
                 '<div class="stack s">%s%s%s</div>' % (switch('Auch die erledigten Aufgaben', 'completed', False), btn('Meine Aufgaben einlesen', 'go', 'download'), btn('Erlaubnis abgeben', 'ghost')),
                 muted('Neu 4, vorgeschlagen 3, zu Aufgaben gemacht 12, ausgelassen 2'))

    def item(title, sub, by, why=None):
        subs = [sub] + ([why] if why else [])
        return row(esc(title), [esc(s) for s in subs], end=badge(by, 'wait' if by == 'KI' else '') + ibtn('check', 'Zur Aufgabe machen') + ibtn('x', 'Auslassen'))
    sort = card('Das Gelesene sortieren', muted('Ein Vorschlag je Aufgabe: Bereich, Größe und Datum. Nichts wird zur Aufgabe, bevor du es annimmst.'),
                '<div class="stack s">%s%s%s</div>' % (switch('Von der KI vorschlagen lassen', 'useAi', False, 'Über die Zentrale. Heute noch 17 Aufrufe.'),
                                                       switch('Die KI die Notizen lesen lassen', 'notes', False, 'Die Notizen dieser Aufgaben werden an die KI gesendet. Standardmäßig aus.'),
                                                       btn('Vorschläge machen', 'outline', 'spark')),
                btn('Alle angenommen, die ich gesehen habe', 'go', 'check-circle'),
                ul(item('Fahrradreifen wechseln', 'Meine Aufgaben · Bereich Haus · 60 Min', 'KI', 'Passt zum Haus, braucht ein trockenes Wochenende.'),
                   item('Steuererklärung 2025', 'Meine Aufgaben · Bereich Haus · 120 Min · fällig Fr. 18. Dez.', 'Regeln'),
                   item('Geschenke für Weihnachten', 'Familie · Bereich Familie · 90 Min · fällig Do. 17. Dez.', 'KI', 'Fällig vor dem Fest, deshalb früh.'),
                   item('Zahnreinigung buchen', 'Meine Aufgaben · Kein Bereich · 15 Min', 'Regeln')))
    body = head('Plan') + '<div class="page stack l">%s<div class="two">%s%s</div></div>' % (PLAN_TABS('Google Tasks'), first, sort)
    page('import', 'Plan', body, 'Plan')


# ---------- Änderungen ----------

def changes():
    def run(who, ago, counts, undone=False):
        return '<li><a class="row" href="#"><div class="g"><span class="rn">%s · %s</span><span class="rm">%s</span></div>%s<span class="row-end">%s</span></a></li>' % (who, ago, counts, badge('zurückgenommen') if undone else '', ic('right'))
    rows = [run('Der Morgenplan', 'vor 4 Std.', '9 neu, 2 verschoben, 0 entfernt'), run('Eine Änderung kam herein', 'vor 5 Std.', '0 neu, 2 verschoben, 1 entfernt'),
            run('Du hast einen Plan angefordert', 'gestern', '6 neu, 0 verschoben, 0 entfernt', True), run('Der Morgenplan', 'gestern', '8 neu, 1 verschoben, 0 entfernt'),
            run('Der Morgenplan', 'vor 2 Tagen', '7 neu, 3 verschoben, 2 entfernt')]
    body = (head('Änderungen') + '<div class="page stack">%s<ul class="list lines card flush">%s</ul></div>' % (
        muted('Jedes Mal, wenn der Planer etwas geändert hat, mit dem Grund. Ein Tipp nimmt einen ganzen Durchlauf zurück.'), ''.join(rows)))
    page('changes', 'Änderungen', body, 'Änderungen')


def run_page():
    def ch(title, line, reason, undone=False):
        return row(esc(title), [esc(line), esc(reason)], end=badge('zurückgenommen') if undone else '')
    rows = [ch('Spaziergang', 'gelegt: 2026-12-07 12:25–13:10', 'neu in der freien Zeit'), ch('Training', 'gelegt: 2026-12-07 17:00–18:00', 'neu in der freien Zeit'),
            ch('Lesen', 'verschoben: 2026-12-07 19:00–19:45 → 2026-12-07 20:00–20:45', 'verschoben, weil ein Termin dazukam'),
            ch('Projektbericht schreiben', 'gelegt: 2026-12-07 08:00–08:45', 'neu in der freien Zeit'), ch('Yoga', 'entfernt: 2026-12-08 07:30–08:00', 'entfernt, die Routine ist weg oder pausiert')]
    body = (head('Der Morgenplan · 7. Dez. 2026', actions=btn('Zurücknehmen', 'dgo', 'refresh'), back=True) +
            '<div class="page stack"><ul class="list lines card flush">%s</ul></div>' % ''.join(rows))
    page('run', 'Änderungen', body, 'Der Morgenplan')


# ---------- Einstellungen ----------

def settings():
    google = card('Google', muted('Die App liest die Kalender, die du ankreuzt, und schreibt nur in einen eigenen Kalender. In deinen anderen Kalendern wird nie etwas geändert.'),
                  notice('Google lässt die App alle Kalender deines Kontos lesen. Die App liest und speichert nur die, die du ankreuzt.'),
                  facts(('Zustand', badge('verbunden', 'ok')), ('Konto', 'anna@example.com')),
                  '<div class="cluster">%s%s</div>' % (btn('Jetzt abgleichen', 'outline', 'refresh'), btn('Trennen', 'ghost dgo', 'power')))

    def cal(name, hint, on, own=False, ai='busy', share='off'):
        return ('<li class="cal-row stack s">%s<div class="cluster"><div class="grow">%s</div><div class="grow">%s</div></div></li>' % (
            switch(name, 'c-' + name[:4], on, hint, disabled=own),
            select('Was die KI sehen darf', 'ai-' + name[:4], [('none', 'nichts'), ('busy', 'nur belegt'), ('all', 'alles')], ai, disabled=not on),
            select('Mit der Familie teilen', 'sh-' + name[:4], [('off', 'nicht geteilt'), ('busy', 'als belegt'), ('all', 'mit Titeln')], share, disabled=not on)))
    cals = card('Kalender', '<ul class="list lines">%s</ul>' % ''.join([
        cal('Dein eigener Kalender (hier schreibt die App)', 'Plan', True, own=True, ai='all', share='busy'),
        cal('Privat', 'Zugriff: owner', True, ai='all', share='busy'), cal('Arbeit', 'Zugriff: owner', True, ai='busy'),
        cal('Chor', 'Zugriff: reader', True, ai='busy'), cal('Familie', 'Zugriff: writer', False)]),
        btn('Liste neu lesen', 'outline', 'refresh'))
    fixed = card('Feste Termine', muted('Abo-Links (Müllabfuhr, Feiertage, Schulferien) werden gelesen und in der Tages- und Wochenansicht gezeigt. Sie werden nie nach Google kopiert. Ein Link ist geheim: Er wird verschlüsselt gespeichert und nur sein Server wird wieder angezeigt.'),
                 ul(row('Müllabfuhr', ['feeds.example.com · 48 Termine · gelesen vor 2 Std.'], end=ibtn('refresh', 'Neu lesen') + ibtn('trash', 'Löschen')),
                    row('Feiertage', ['holidays.example.com · 14 Termine · gelesen vor 2 Std.'], end=ibtn('refresh', 'Neu lesen') + ibtn('trash', 'Löschen')),
                    row('Schulferien', ['schule.example.com · 0 Termine', ], end=badge('Der Link ist nicht erreichbar.', 'fail') + ibtn('refresh', 'Neu lesen') + ibtn('trash', 'Löschen'))),
                 btn('Link hinzufügen', 'outline', 'plus'))
    bd = card('Geburtstage', muted('Eine Liste von Geburtstagen, die jedes Jahr als Termine erscheinen. Sie bleiben hier und werden nie nach Google kopiert.'),
              ul(row('Oma Rose', ['9. Dezember 1948'], end=ibtn('edit', 'Bearbeiten')), row('Sam', ['12. Dezember'], end=ibtn('edit', 'Bearbeiten'))),
              btn('Geburtstag hinzufügen', 'outline', 'plus'))
    areas = card('Bereiche', muted('Deine eigenen Worte für die Teile deines Lebens, zu denen Aufgaben gehören (Gesundheit, Haus ...). Ein Etikett, mehr nicht.'),
                 ul(*[row(n, [], end=ibtn('edit', 'Bearbeiten')) for n in ('Arbeit', 'Haus', 'Familie')]), btn('Bereich hinzufügen', 'outline', 'plus'))
    keys = card('Zugang für andere Apps', muted('Eine andere App der Familie (zum Beispiel notes) kann dir mit einem Schlüssel Aufgaben und Termine senden. Sie darf senden und deren Stand erfragen, sonst nichts: Sie kann weder deinen Plan noch deine Kalender lesen und nicht in Google schreiben. Du machst einen Schlüssel pro App.'),
                ul(row('notes', ['zuletzt benutzt 3.12.2026, 08:15 · 4 Aufrufe heute'], end=ibtn('trash', 'Löschen', 'ghost dgo'))), btn('Schlüssel machen', 'outline', 'plus'))
    ai = card('KI', muted('Manche Funktionen dieser App können die KI der Zentrale fragen. Gesendet wird nur, was so eine Funktion braucht, und nur, wenn du sie nutzt.'),
              switch('KI für mich nutzen', 'aiEnabled', True, 'Aus, bis du sie einschaltest.'),
              field('Aufrufe am Tag', 'aiLimit', '20', 'number', '1 bis 100. Die Installation hat außerdem eine Grenze für alle.'), '<p class="field-hint">Heute: 3 von 20 Aufrufen</p>')
    plan = card('Zeit und Tag', form(field('Zeitzone', 'zone', 'Europe/Berlin', 'text', 'Zum Beispiel Europe/Berlin.'),
                                     pair(field('Der Tag beginnt', 'ds', '07:00', 'time'), field('Der Tag endet', 'de', '21:00', 'time')),
                                     field('Limit geplanter Zeit pro Tag (Minuten)', 'mp', '360', 'number'),
                                     pair(field('Abstand vor einem Termin (Minuten)', 'b1', '10', 'number'), field('Abstand nach einem Termin (Minuten)', 'b2', '10', 'number')),
                                     pair(field('Abstand vor einem Termin außer Haus (Minuten)', 'b3', '30', 'number'), field('Abstand nach einem Termin außer Haus (Minuten)', 'b4', '30', 'number')),
                                     field('So viele Tage vorausplanen', 'hz', '14', 'number'), btn('Speichern', 'go')))
    client = card('Google-Client der Installation', muted('Einmal von der Administration eingetragen, aus dem Projekt in der Google-Konsole. Das Geheimnis wird verschlüsselt gespeichert und nie wieder angezeigt.'),
                  '<p class="muted">Ein Client ist eingerichtet. 123456789-abcdef.apps.example.com</p>',
                  form(field('Client-ID', 'cid', '123456789-abcdef.apps.example.com'), field('Client-Geheimnis', 'cs', '', 'password', None, '••••••••'), btn('Speichern', 'go')),
                  '<div class="stack s"><span class="field-hint">Weiterleitungsadresse für die Google-Konsole</span><div class="cluster"><code>https://calendar.example.com/google/callback</code>%s</div></div>' % ibtn('copy', 'Kopieren'))
    own = card('Eigene Adressen dieser Installation', muted('Ein Link darf nie hierher führen (zum Beispiel zur öffentlichen Adresse dieses Servers oder seines Proxys), auch wenn sie öffentlich sind. Hinter einem Proxy, der Adressen des Heimnetzes vertraut, könnte ein Link sonst die App erreichen. Eine Adresse, ein Netz oder ein Name pro Zeile.'),
               form(area('Adressen, Netze oder Namen', 'own', '203.0.113.7\ncalendar.example.com', 'Zum Beispiel 203.0.113.7, 2001:db8::/32 oder calendar.example.com'), btn('Speichern', 'go')))
    cards = [google, cals, fixed, bd, areas, keys, ai, plan, client, own, B.appearance(), B.security(), B.devices(), B.history(), B.people(), B.hub(), B.connections(), B.installation(), B.about('Kalender', '0.2.0', '0.5.0')]
    body = head('Einstellungen') + '<div class="page columns">%s</div>' % ''.join(cards)
    page('settings', 'Einstellungen', body, 'Einstellungen')


def build():
    day(); week(); plan(); tasks(); imp(); changes(); run_page(); settings()
