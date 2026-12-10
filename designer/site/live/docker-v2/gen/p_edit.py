from tab import *
FILE='stack-edit'
YML='''services:
  todo-app:
    image: ghcr.io/example/todo:1.3.1
    restart: unless-stopped
    depends_on:
      todo-db:
        condition: service_healthy
    environment:
      TZ: ${TZ}
      DB_HOST: todo-db
      DB_NAME: ${DB_NAME}
      DB_USER: ${DB_USER}
      DB_PASSWORD: ${DB_PASSWORD}
      MAIL_HOST: ${MAIL_HOST}
      MAIL_KEY: ${MAIL_KEY}
    ports:
      - "8082:8080"
    networks: [proxy, default]
    healthcheck:
      test: ["CMD", "wget", "-qO-", "http://localhost:8080/health"]
      interval: 30s
  todo-db:
    image: postgres:17.2
    restart: unless-stopped
    volumes:
      - todo-data:/var/lib/postgresql/data
    environment:
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    networks: [default]
volumes:
  todo-data:
networks:
  proxy:
    external: true'''.split('\n')
ENV=[('TZ','Europe/Berlin',0),('BASE_URL','https://todo.example.com',0),('DB_NAME','todo',0),('DB_USER','todo',0),('DB_PASSWORD','',1),('MAIL_HOST','mail.example.com',0),('MAIL_KEY','',1)]
def build():
    ln='\n'.join(str(i+1) for i in range(len(YML)))
    code=YML[0] and '\n'.join(l.replace('&','&amp;').replace('<','&lt;') for l in YML)
    er=''.join(f'<tr><td class="mono"><b>{k}</b></td><td>'+(f'<span class="mask">••••••••••</span> <span class="muted">(geheim)</span>' if s else f'<span class="mono">{v}</span>')+f'</td><td class="c-ac"><a class="btn sm quiet icon-only" href="#" aria-label="{"Wert ändern" if s else "Bearbeiten"}" title="Wert ändern">{IC("edit")}</a></td><td class="c-ac"><a class="btn sm quiet icon-only dgo-i" href="#" aria-label="Entfernen" title="Entfernen">{IC("trash")}</a></td></tr>' for k,v,s in ENV)
    er+=f'<tr><td><input class="input mono" type="text" placeholder="NAME" aria-label="Name"></td><td><input class="input mono" type="text" placeholder="Wert" aria-label="Wert"></td><td class="c-ac" colspan="2"><a class="btn sm icon-only" href="#" aria-label="Hinzufügen" title="Hinzufügen">{IC("plus")}</a></td></tr>'
    actions=f'<span class="dk-only-m">{btn("Speichern","check","go")}</span>'
    tabs=''.join(f'<a class="tabbar-item" href="#"'+(' aria-current="page"' if i==0 else '')+f'><span>{t}</span></a>' for i,t in enumerate(['Compose-Datei','Umgebung','Versionen']))
    body=(head('todo bearbeiten','Die Compose-Datei beschreibt, welche Container laufen. Darunter stehen die Umgebungsvariablen (Einstellungen, die jeder Container beim Start bekommt).',actions)+
      f'''<div class="page stack"><nav class="tabbar swipe dk-only-m" aria-label="Bereich">{tabs}</nav><div class="ed"><section class="panel"><div class="pane-h"><h2>Compose-Datei</h2><span class="muted" style="font-size:12px">/srv/stacks/todo/compose.yml</span><span class="grow"></span><span class="badge warn">{IC("alert")}geändert</span></div><div class="dk-editor"><pre class="dk-ln">{ln}</pre><pre class="dk-code">{code}</pre></div></section>
<div class="ed-col ed-env"><section class="panel"><div class="pane-h"><h2>Umgebungsvariablen</h2><span class="muted" style="font-size:12px">stehen in der Datei .env</span></div><div class="table-wrap"><table class="table dense plain env" aria-label="Umgebungsvariablen"><colgroup><col style="width:36%"><col><col style="width:28px"><col style="width:28px"></colgroup><thead><tr><th>Name</th><th>Wert</th><th class="c-ac" colspan="2"><span class="sr-only">Aktionen</span></th></tr></thead><tbody>{er}</tbody></table></div><p class="field-hint" style="padding:var(--s2) var(--s3) var(--s3)">Geheime Werte (Passwörter, Schlüssel) werden nie angezeigt. Du kannst sie nur neu setzen.</p></section>
<section class="panel help ed-flow">{IC("info")}<span><b>Was passiert beim Speichern?</b><br>1. Die Datei wird geprüft, Fehler siehst du sofort.<br>2. Sie wird als neue Version abgelegt, die alte bleibt unter „Versionen“.<br>3. Die Container werden neu gestartet.<br>Läuft danach etwas nicht, holt das Programm die letzte gute Version automatisch zurück.</span></section></div></div></div>''')
    pe=f'<div class="pill-act pd">{IC("info")}<span class="action-bar-text">Noch nicht gespeichert</span><button class="btn" type="button">Verwerfen</button><button class="btn go" type="button">Speichern und neu starten</button></div>'
    return page('todo bearbeiten','stacks',body,head_title='todo bearbeiten',back=('stacks.html','Stacks'),pillextra=pe)
