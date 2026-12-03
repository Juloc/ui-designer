# The real pages of the Pages app (pages repository, src/Pages/wwwroot/app.js): the sites, one site (draft and live), the settings.
from lib import *
import basecards as B

APP, HUE = 'Pages', 215
PLACES = [('globe', 'Seiten', False), ('sliders', 'Einstellungen', True)]
OUT = 'src/mock/pages/%s.html'


def page(name, current, body, title_phone=''):
    open(OUT % name, 'w').write(shell(APP, 'globe', HUE, PLACES, current, body, 'J', 'jonas', title_phone))


def sites():
    def s(name, summary, published):
        return '<li><a class="row" href="#"><span class="dot">%s</span><div class="g"><span class="rn">%s</span><span class="rm">%s</span></div><span class="row-end">%s%s</span></a></li>' % (
            ic('globe'), name, summary, badge('Veröffentlicht', 'ok') if published else badge('Entwurf', 'wait'), ic('right'))
    rows = [s('blog', '14 Dateien · 1,2 MB', True), s('verein', '38 Dateien · 6,4 MB', True), s('urlaubsfotos', '112 Dateien · 48 MB', False), s('speisekarte', '3 Dateien · 84 KB', True), s('tests', '1 Dateien · 2,1 KB', False)]
    body = (head('Seiten', 'Kleine statische Websites: ein Name und ein Ordner mit Dateien.', btn('Neue Seite', 'go', 'plus')) +
            '<div class="page stack"><ul class="list card flush">%s</ul></div>' % ''.join(rows))
    page('sites', 'Seiten', body, 'Seiten')


def site(draft):
    state = badge('Entwurf', 'wait') if draft else badge('Veröffentlicht', 'ok')
    route = badge('Keine Route') if draft else '<span class="schip ok">%s Route aktiv</span>' % ic('check')
    lines = '' if draft else '<p class="muted">Die Seite ist im Netz.</p><p class="muted">Zertifikat gültig bis 3. März 2027</p>'
    buttons = (btn('Veröffentlichen', 'go', 'check') if draft else btn('Zurücknehmen', 'outline')) + btn('Vorschau', 'outline', 'external')
    publishing = card(None, '<div class="cluster between"><h2 class="ct">Veröffentlichen</h2><span class="cluster">%s%s</span></div>' % (state, route),
                      muted('Einen Entwurf siehst nur du, über die Vorschau. Niemand sonst kann ihn öffnen.' if draft else 'Die Seite antwortet unter ihrem Hostnamen, sobald die Route auf diese App zeigt.'),
                      facts(('Hostname', '<code>%s.example.com</code>' % ('urlaubsfotos' if draft else 'blog'))), lines, '<div class="cluster">%s</div>' % buttons)

    def f(path, size, text=True):
        end = (ibtn('edit', 'Bearbeiten') if text else '') + ibtn('more', 'Aktionen')
        return '<li><div class="row"><div class="g"><span class="rn">%s</span><span class="rm">%s</span></div><span class="row-end">%s</span></div></li>' % (path, size, end)
    files = [('index.html', '4,2 KB', True), ('about.html', '2,8 KB', True), ('css/site.css', '6,1 KB', True), ('js/app.js', '3,4 KB', True), ('img/header.jpg', '412 KB', False), ('img/logo.svg', '3,0 KB', True), ('fonts/body.woff2', '96 KB', False)]
    filesc = card('Dateien', '<div class="cluster">%s%s%s</div>' % (btn('Dateien hochladen', 'go', 'plus'), btn('Ordner hochladen', 'outline', 'folder'), btn('Neue Datei', 'outline', 'file')),
                  muted('14 von 2000 Dateien · 1,2 MB von 200 MB · eine Datei höchstens 50 MB'),
                  '<div class="meter" role="meter" aria-label="Belegter Platz"><i class="mfill" style="width:1%"></i></div>',
                  '<ul class="list lines">%s</ul>' % ''.join(f(*x) for x in files))
    sett = card('Einstellungen', switch('Darf von anderen Servern laden', 'external', False, 'Aus: die Seite darf nur ihre eigenen Dateien nutzen. An: Bilder, Schriften, Stile, Medien und Skripte dürfen auch von anderen Servern über https kommen. Die Seite kann trotzdem keine Daten an andere Server schicken und keine fremden Seiten in Rahmen zeigen.'),
                switch('Jede unbekannte Adresse zeigt die Startseite', 'fallback', False, 'Für Seiten, die alle Adressen selbst behandeln. Aus: unbekannte Adressen zeigen „nicht gefunden“.'),
                facts(('Angelegt', '1. Dez. 2026, 18:20'), ('Geändert', '3. Dez. 2026, 09:41')))
    name = 'urlaubsfotos' if draft else 'blog'
    body = (head(name, actions=ibtn('edit', 'Seite umbenennen') + ibtn('trash', 'Löschen', 'ghost dgo'), back=True) +
            '<div class="page stack"><div class="split"><div class="side-col">%s%s</div>%s</div></div>' % (publishing, sett, filesc))
    page('site-draft' if draft else 'site-live', 'Seiten', body, name)


def settings():
    pages = card('Seiten', form(field('Domain der Seiten', 'domain', 'example.com', 'text', 'Eine Seite namens blog wird als blog.<Domain> ausgeliefert. Zum Ausprobieren auf diesem Rechner zum Beispiel localhost:8081.'),
                              field('Ziel der Seiten', 'target', 'server:8091', 'text', 'Adresse, unter der der Proxy den Seiten-Port erreicht, zum Beispiel server:8091. Nur für den Hinweis bei jeder Seite.'),
                              field('Vorschau-Host', 'preview', 'preview.example.com', 'text', 'Ein eigener Hostname, der Entwürfe zeigt, zum Beispiel preview.<Domain>. Leer lassen für keine Vorschau.'), btn('Speichern', 'go')))
    proxy = card('Proxy-App', muted('Wenn eine Seite veröffentlicht wird, fragt diese App den Proxy nach Route und Zertifikat. Ohne diese Einstellungen legst du die Route von Hand an.'),
                 form(field('Adresse der Schnittstelle', 'purl', 'http://caddy-app:8080/api/apps/v1', 'url', 'Zum Beispiel http://caddy-app:8080/api/apps/v1 im gemeinsamen Netz. Nur http oder https, ohne Zugangsdaten.'),
                      field('Schlüssel', 'pkey', '', 'password', 'Schlüssel gesetzt: cdy_4f2a. Leer lassen, um ihn zu behalten.', '••••••••'),
                      switch('Routen automatisch anfragen', 'penabled', True, 'Aus: Seiten werden veröffentlicht und die Route legst du von Hand an.'),
                      notice('Seiten-Proxy: 3 von 20 Routen in Gebrauch.', 'ok'),
                      '<div class="cluster">%s%s</div>' % (btn('Verbindung testen', 'outline'), btn('Speichern', 'go'))))
    cards = [B.appearance(), pages, proxy, B.security('jonas'), B.devices(), B.history(), B.people(), B.hub(), B.installation(), B.about('Pages', '0.2.0', '0.3.4')]
    body = head('Einstellungen') + '<div class="page columns">%s</div>' % ''.join(cards)
    page('settings', 'Einstellungen', body, 'Einstellungen')


def build():
    sites(); site(True); site(False); settings()
