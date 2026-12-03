# Writes src/apps/<app>.json (real kind, like caddy.json) from the pictures in src/real/<app>/. Run in the repository root: python3 -I src/mock/mkjson.py calendar|pages
import json, sys
APPS = {
 'calendar': ('Kalender', 'clock', [('Tag', 'day'), ('Woche', 'week'), ('Plan: Routinen', 'plan'), ('Plan: Aufgaben', 'tasks'), ('Plan: Google Tasks', 'import'), ('Änderungen', 'changes'), ('Änderung (Durchlauf)', 'run'), ('Einstellungen', 'settings')]),
 'pages': ('Pages', 'globe', [('Seiten', 'sites'), ('Seite (Entwurf)', 'site-draft'), ('Seite (live)', 'site-live'), ('Einstellungen', 'settings')]),
}
key = sys.argv[1]; name, icon, pages = APPS[key]
img = lambda f: {'phone': 'real/%s/%s-phone-375.jpg' % (key, f), 'phoneDark': 'real/%s/%s-phone-dark-375.jpg' % (key, f), 'wide': 'real/%s/%s-wide-1440.jpg' % (key, f), 'wideDark': 'real/%s/%s-wide-dark-1440.jpg' % (key, f)}
d = {'name': name, 'brand': name, 'icon': icon, 'side': [], 'real': True,
     'pages': [{'name': n, 'kind': 'real', 'phone': '', 'wide': '', 'body': '', 'img': img(f)} for n, f in pages]}
open('src/apps/%s.json' % key, 'w').write(json.dumps(d, ensure_ascii=False, indent=1))
