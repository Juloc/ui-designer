from tab import *
import random
random.seed(7)
LINES=[('web-nginx','','192.0.2.14 - GET /todo/ 200 3512'),('todo-app','','GET /api/items 200 4 ms'),('todo-db','','checkpoint complete: wrote 31 buffers (0,2 %)'),('web-nginx','','192.0.2.22 - GET /api/health 200 17'),('todo-app','w','Langsame Abfrage: items.list 212 ms'),('todo-app','','GET /today 200 9 ms'),('web-app','','request id 8f2a done in 11 ms'),('todo-db','','automatic vacuum of table "public.items": 0 pages removed'),('todo-app','e','Erinnerung konnte nicht gesendet werden: Zeitüberschreitung (mail.example.com:587)'),('web-nginx','','192.0.2.14 - POST /todo/items 201 88'),('web-app','w','Cache voll, älteste Einträge werden entfernt'),('todo-app','','POST /items 201 12 ms'),('web-app','','request id 90c1 done in 8 ms'),('todo-db','','connection received: host=172.18.1.2 port=51722'),('todo-app','','GET /api/health 200 1 ms'),('web-nginx','','192.0.2.22 - GET /api/health 200 17')]
def build():
    rows=[]
    t=14*3600+31*60+58
    for i in range(34):
        n,c,m=LINES[i%len(LINES)]
        ts=f'{(t//3600)%24:02d}:{(t//60)%60:02d}:{t%60:02d}'; t-=random.randint(1,9)
        rows.append(f'<div class="lg {c}"><span class="t">{ts}</span><span class="n" title="{n}">{n}</span><span class="m">{m}</span></div>')
    chips=''.join(f'<span class="chip on">{n}<button class="rm-x" type="button" aria-label="{n} entfernen" style="all:unset;display:inline-grid;margin-left:4px;cursor:pointer">{IC("x")}</button></span>' for n in ['todo-app','todo-db','web-nginx','web-app'])
    body=(head('Logs','Die Ausgaben mehrerer Container zusammen, live und nach Uhrzeit sortiert. Wähle oben, welche du sehen willst.',btn('Alle 4 herunterladen','download'))+
      f'''<div class="page stack lg-page"><div class="pick"><b class="muted" style="font-size:12px">Container</b>{chips}<button class="btn sm" type="button">{IC("plus")}<span>Container wählen</span></button></div>
<section class="panel"><div class="pane-h"><span class="lvd"><i></i>Live</span><div class="search">{IC("search")}<input class="input" type="search" placeholder="In allen Logs suchen" aria-label="Suchen"></div><div class="chips swipe" role="group" aria-label="Stufe"><a class="chip on" href="#">Alle</a><a class="chip" href="#">Warnung 2</a><a class="chip" href="#">Fehler 1</a></div><label class="switch sw-line"><input type="checkbox" role="switch" checked><span class="sw"></span><span class="switch-text">Zeitstempel</span></label>{btn("Pause","pause")}</div><div class="dk-log mono" role="log" aria-label="Zusammengeführte Logs">{''.join(rows)}</div></section></div>''')
    return page('Logs','logs',body)
