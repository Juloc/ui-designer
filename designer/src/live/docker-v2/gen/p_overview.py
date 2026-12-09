from lib import *
import random
random.seed(4)
def item(kind,title,why,btnt,ic):
    return f'<li class="ov-i {kind}"><span class="ov-ic">{IC(ic)}</span><span class="ov-t"><b>{title}</b><span>{why}</span></span><a class="btn sm" href="#">{btnt}</a></li>'
def spark(base,var,hi=None):
    v=[max(6,min(100,int(base+random.randint(-var,var)))) for _ in range(48)]
    return '<div class="dk-sp">'+''.join(f'<i style="--h:{x}%"></i>' for x in v)+'</div>'
def build():
    tiles=[('Läuft','34','von 37 Containern',''),('Gestoppt','2','mit Absicht aus',''),('Kaputt','2','abgestürzt oder antwortet nicht','d'),('Neustarts','8','in den letzten 24 Std.','w'),('Updates offen','6','2 davon Sicherheits-Updates','w')]
    tl=''.join(f'<div class="dk-tile {c}"><span class="rm">{a}</span><b>{b}</b><span class="rm">{d}</span></div>' for a,b,d,c in tiles)
    must=[('danger','ollama-server ist abgestürzt','Der Arbeitsspeicher war voll (Fehler 137). Er ist 5-mal neu gestartet und gibt auf.','Logs ansehen','x-circle'),
          ('danger','ollama-webui antwortet nicht','Der Health-Check (Test, ob das Programm wirklich antwortet) schlägt seit 1 Std. fehl.','Ansehen','alert'),
          ('danger','finance-db ist aus, finance-app läuft noch','Die App kann ohne ihre Datenbank nichts speichern. Die Datenbank sollte laufen.','Starten','database'),
          ('warn','restic-runner läuft nicht','Gestoppt seit 5 Tagen: die letzte Sicherung ist damit 5 Tage alt.','Starten','power'),
          ('warn','6 Updates warten, 2 davon für die Sicherheit','Zum Beispiel grafana 11.3.0 → 11.4.0 und todo-app 1.3.1 → 1.3.2.','Updates ansehen','upload')]
    risk=[('warn','3 Stacks ohne feste Version (:latest)','Mit „:latest“ weiß niemand, welche Version läuft. Besser eine feste Nummer.','Anzeigen','tag'),
          ('warn','7 Container ohne Health-Check','Wenn sie hängen, merkt es niemand. Ein Health-Check prüft das automatisch.','Anzeigen','shield'),
          ('warn','21 GB alte Images – Aufräumen','Images, die kein Container mehr braucht. Löschen gibt den Platz frei.','Aufräumen','trash'),
          ('warn','5 Container ohne Speicher-Limit','Ein einzelner Container könnte den ganzen Arbeitsspeicher belegen.','Anzeigen','memory'),
          ('warn','Festplatte zu 65 % voll','Bei diesem Tempo ist sie in etwa 40 Tagen voll.','Speicher ansehen','disk')]
    mk=lambda l:'<ul class="ov-list">'+''.join(item(*x) for x in l)+'</ul>'
    top_cpu=[('paperless-webserver','2,1 %',21),('prometheus','1,2 %',12),('web-app','1,4 %',14),('postgres-shared','0,9 %',9),('docker-app','0,9 %',9)]
    top_ram=[('paperless-webserver','1,1 GB',55),('paperless-ngx-…-worker','640 MB',32),('prometheus','520 MB',26),('ollama-webui','420 MB',21),('postgres-shared','410 MB',20)]
    tl2=lambda l:'<ul class="ov-top">'+''.join(f'<li><a href="container-detail.html">{n}</a><span class="meter"><span class="mfill meter-w-{w}"></span></span><b>{v}</b></li>' for n,v,w in l)+'</ul>'
    ev=[('14:31','x-circle','ollama-webui: Health-Check fehlgeschlagen'),('14:02','refresh','ollama-webui neu gestartet (3. Mal)'),('13:40','upload','Update-Prüfung fertig: 6 Updates gefunden'),('11:12','x-circle','ollama-server abgestürzt: Speicher voll'),('03:00','check-circle','Zeitplan „Alte Images aufräumen“ lief durch'),('03:00','check-circle','Sicherung postgres-shared fertig (4,2 GB)'),('Gestern','power','restic-runner von juli gestoppt')]
    evl='<ul class="ov-ev">'+''.join(f'<li class="{"d" if "x-circle" in i else ""}"><time>{t}</time>{IC(i)}<span>{x}</span></li>' for t,i,x in ev)+'</ul>'
    body=(head('Übersicht','So geht es deinen Containern, was zu tun ist und wie der Rechner ausgelastet ist.')+
     f'''<div class="page stack ov">
<h2 class="sec">Wie läuft es</h2><div class="dk-tiles">{tl}</div>
<div class="ov-two"><section class="card pad"><div class="card-head"><h2 class="ct">Muss getan werden</h2><span class="badge danger">{IC("alert")}5</span></div>{mk(must)}</section>
<section class="card pad"><div class="card-head"><h2 class="ct">Riskant</h2><span class="badge warn">{IC("alert")}5</span></div>{mk(risk)}</section></div>
<h2 class="sec">Auslastung und Platz</h2>
<div class="ov-four">
<section class="card pad"><div class="card-head"><h2 class="ct">Rechner-Last, letzte Stunde</h2></div><div class="ov-k"><span>Prozessor</span><b>14 %</b></div>{spark(18,9)}<div class="ov-k"><span>Arbeitsspeicher</span><b>11,6 von 32 GB</b></div>{spark(36,4)}<div class="ov-k"><span>Netzwerk</span><b>1,8 MB/s rein · 0,9 MB/s raus</b></div>{spark(22,12)}<div class="dk-mm"><span>vor 60 Min.</span><span>jetzt</span></div></section>
<section class="card pad"><div class="card-head"><h2 class="ct">Speicherplatz nach Art</h2></div><div class="ov-k"><span>Belegt</span><b>332 von 512 GB</b></div><div class="dk-stack"><i class="c1" style="--w:38"></i><i class="c2" style="--w:25"></i><i class="c3" style="--w:30"></i><i class="c4" style="--w:7"></i></div>
<div class="dk-leg"><span class="c1">Images (Programme zum Starten)<b>126 GB</b></span><span class="c2">Container (laufende Kopien)<b>83 GB</b></span><span class="c3">Volumes (gespeicherte Daten)<b>100 GB</b></span><span class="c4">Zwischenspeicher<b>23 GB</b></span></div><p class="field-hint">Davon 21 GB alte Images, die du löschen kannst.</p></section>
<section class="card pad"><div class="card-head"><h2 class="ct">Größte Verbraucher</h2></div><h3 class="dk-h3">Prozessor</h3>{tl2(top_cpu)}<h3 class="dk-h3">Arbeitsspeicher</h3>{tl2(top_ram)}</section>
<section class="card pad"><div class="card-head"><h2 class="ct">Letzte Ereignisse</h2><a class="more" href="history.html">Alle</a></div>{evl}</section>
</div></div>''')
    return page('Übersicht','overview',body)
