# Writes src/apps/<app>.json (live kind: the page src/live/<app>/<name>.html in a frame, switched by the stage). Run in the repository root: python3 -I src/mock/mkjson.py calendar|pages
import json, sys
APPS = {
 'calendar': ('Kalender', 'clock', [('Tag', 'day'), ('Woche', 'week'), ('Plan: Routinen', 'plan'), ('Plan: Aufgaben', 'tasks'), ('Plan: Google Tasks', 'import'), ('Änderungen', 'changes'), ('Änderung (Durchlauf)', 'run'), ('Einstellungen', 'settings')]),
 'pages': ('Pages', 'globe', [('Seiten', 'sites'), ('Seite (Entwurf)', 'site-draft'), ('Seite (live)', 'site-live'), ('Einstellungen', 'settings')]),
}
key = sys.argv[1]; name, icon, pages = APPS[key]
d = {'name': name, 'brand': name, 'icon': icon, 'side': [], 'real': True,
     'pages': [{'name': n, 'kind': 'live', 'phone': '', 'wide': '', 'body': '', 'src': 'live/%s/%s.html' % (key, f)} for n, f in pages]}
open('src/apps/%s.json' % key, 'w').write(json.dumps(d, ensure_ascii=False, indent=1))
