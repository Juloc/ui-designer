# The settings cards every app of the base has (base ui/account.js, people.js, hub.js): German texts of the base, made-up data.
from lib import *


def appearance():
    sw = ''.join('<label class="swatch-pick%s"><input type="radio" name="colour"%s aria-label="Farbe %d"><span class="swatch-dot" style="background:%s"></span></label>' % (
        ' on' if i == 0 else '', ' checked' if i == 0 else '', i + 1, c) for i, c in enumerate(['var(--accent-color,var(--accent))', '#1a6fe0', '#00897b', '#2e7d32', '#f9a825', '#ef6c00', '#d32f2f', '#c2185b', '#7b1fa2', '#546e7a']))
    return card('Darstellung',
                segmented('scheme', 'Design', [('auto', 'System', 'monitor'), ('light', 'Hell', 'sun'), ('dark', 'Dunkel', 'moon')], 'auto'),
                '<div class="field"><span class="field-label">Farbe</span><div class="swatches">%s</div><p class="field-hint">Deine eigene Farbe für diese App. Jede andere Farbe folgt ihr.</p></div>' % sw,
                select('Sprache', 'lang', [('', 'System'), ('de', 'Deutsch'), ('en', 'English')], ''))


def security(name='anna', role='Administration'):
    r = lambda ic_, t, s, b: row(t, [s], lead=ic_, end='<button class="btn outline" type="button">%s</button>' % b)
    return card('Konto und Sicherheit', ul(
        '<li><div class="row"><span class="avatar av-row">%s</span><div class="g"><span class="rn">%s</span><span class="rm">%s</span></div></div></li>' % (name[0], name, role),
        r('lock', 'Passwort', 'Ändern meldet alle anderen Geräte ab.', 'Ändern'),
        r('shield', 'Authenticator', 'Noch 8 Wiederherstellungscodes', 'Neu einrichten')), cls='card flush stack')


def devices():
    return card('Geräte', ul(
        row('Firefox auf Linux', ['Jetzt aktiv · 192.0.2.17 · angemeldet seit 30. Nov. 2026'], lead='laptop', end=badge('Dieses Gerät', 'wait')),
        row('Safari auf iOS', ['Zuletzt vor 2 Std. · 192.0.2.44 · angemeldet seit 21. Nov. 2026'], lead='phone', end='<button class="btn ghost dgo" type="button">Abmelden</button>')),
        btn('Alle anderen abmelden', 'ghost'), cls='card pad stack')


def history():
    rows = [('Angemeldet', 'vor 3 Min.', '192.0.2.17'), ('Passwort geändert', 'gestern 20:14', '192.0.2.17'), ('Gerät abgemeldet', '2. Dez. 2026 09:02', '192.0.2.44'),
            ('Anmeldung fehlgeschlagen', '1. Dez. 2026 22:40', '198.51.100.9'), ('Angemeldet', '30. Nov. 2026 18:31', '192.0.2.44')]
    return card('Verlauf der Sicherheit', ul(*[row(e if 'fehl' not in e else e, [w + ' · ' + ip], end=badge('Fehler', 'fail') if 'fehl' in e else '') for e, w, ip in rows]), cls='card pad stack')


def people():
    return card('Personen', ul(
        row('anna ' + badge('Aktiv', 'ok'), ['Administration · zuletzt aktiv vor 3 Min.'], end=ibtn('more', 'Aktionen für anna')),
        row('sam ' + badge('Aktiv', 'ok'), ['Mitglied · zuletzt aktiv gestern'], end=ibtn('more', 'Aktionen für sam')),
        row('mia ' + badge('Eingeladen', 'wait'), ['Mitglied · Link gültig bis 9. Dez. 2026'], end=ibtn('more', 'Aktionen für mia'))),
        btn('Person hinzufügen', 'go', 'plus'))


def hub():
    return card('Zentrale', muted('Wer in der Zentrale ein Konto mit einer Rolle für diese App hat, kann sich damit hier anmelden. Das eigene Formular bleibt, auch wenn die Zentrale ausfällt.'),
                form(field('Adresse der Zentrale', 'hub-url', 'https://hub.example.com', 'url', 'Mit https:// und ohne Pfad. Nur für diesen Rechner ist http erlaubt.'),
                     field('Client-Id', 'hub-id', 'app-3f9c'),
                     field('Geheimnis', 'hub-secret', '', 'password', 'Ein Geheimnis ist gespeichert. Leer lassen, um es zu behalten.', '••••••••'),
                     switch('Anmeldung über die Zentrale', 'hub-on', True, 'Zeigt auf der Anmeldeseite zusätzlich den Knopf der Zentrale.'),
                     '<div class="cluster">%s%s%s</div>' % (btn('Verbindung entfernen', 'ghost dgo'), btn('Verbindung prüfen', 'outline'), btn('Speichern', 'go'))))


def connections():
    return card('Verbindungen', muted('Die Adresse der Zentrale und der Schlüssel, den sie für diese App gemacht hat. Damit kann die App die KI der Zentrale nutzen.'),
                notice('Eingerichtet für hub.example.com.', 'ok'),
                form(field('Adresse der Zentrale', 'c-url', 'https://hub.example.com', 'url', 'Die Adresse, die Menschen öffnen, mit https:// und ohne Pfad.'),
                     field('App-Schlüssel', 'c-key', '', 'password', 'Ein Schlüssel ist gespeichert. Leer lassen, um ihn zu behalten.', '••••••••'),
                     '<div class="cluster">%s%s%s</div>' % (btn('Verbindung entfernen', 'ghost dgo'), btn('Verbindung prüfen', 'outline'), btn('Speichern', 'go'))))


def installation():
    return card('Installation', form(area('Vertraute Proxys', 'proxies', '192.0.2.10\n192.0.2.0/24', 'Adressen oder Netze des Reverse-Proxys vor dieser App, eine je Zeile. Leer: jedes private Netz gilt als Proxy.'), btn('Speichern', 'go')))


def about(app, version, base):
    return card('Über', facts(('App', esc(app)), ('Version', '<code>%s</code>' % version), ('Basis', '<code>%s</code>' % base)),
                '<div><a class="btn outline" href="#">%sKatalog der Oberfläche</a></div>' % ic('external'))
