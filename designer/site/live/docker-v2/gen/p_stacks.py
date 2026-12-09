from tab import *
# Stacks page v2: its own few columns, every value under its head (owner decisions S1-S3)
HINT={'ollama':'Kaputt','paperless':'Nicht übernommen','mealie':'Keine feste Version','monitoring':'Update da','proxy':'dev-Build','mqtt':'Kein Health-Check','finance':'Datenbank aus'}
NEWV={'todo':'1.3.2 da','monitoring':'11.4.0 da','paperless':'2.14.0 da'}
ADDR={'web':'www.example.com','todo':'todo.example.com','calendar':'calendar.example.com','mealie':'mealie.example.com','notes':'notes.example.com','paperless':'paperless.example.com','docker':'docker.example.com','files':'files.example.com','hub':'hub.example.com','monitoring':'grafana.example.com','vault':'vault.example.com','ollama':'ai.example.com','pages':'pages.example.com','finance':'finance.example.com','proxy':'192.0.2.10'}
SLOTS=[('logs','file','Logs'),('term','monitor','Terminal'),('edit','edit','Bearbeiten'),('restart','refresh','Neu starten'),('upd','upload','Update'),('stop','power','Stoppen'),('del','trash','Löschen')]
def kind(cs):
    run=sum(1 for c in cs if c['s']=='run')
    if any(c['s']=='crash' for c in cs): return 'crash'
    if run==0: return 'stop'
    if run<len(cs) or any(c['h']=='bad' for c in cs): return 'part'
    return 'run'
def stt(k):
    return '<span class="st warn">'+IC('alert')+'Teilweise</span>' if k=='part' else st(k)
def sum_cpu(cs): return sum(float(c['cpu'].replace(' %','').replace(',','.')) for c in cs if c['cpu']!='—')
def sum_ram(cs): return sum(float(c['ram'].split()[0].replace(',','.'))*(1000 if 'GB' in c['ram'] else 1) for c in cs if c['ram']!='—')
def ramt(r): return f'{r/1000:.1f} GB'.replace('.',',') if r>=1000 else f'{r:.0f} MB'
def acts(slots,k):
    o=''
    for key,i,t in SLOTS:
        if key not in slots: o+='<td class="c-ac"><span class="ac-empty"></span></td>'; continue
        if key=='stop' and k!='run' and k!='part': i,t='play','Starten'
        o+=f'<td class="c-ac"><a class="btn sm quiet icon-only{" dgo-i" if key=="del" else ""}" href="stacks.html" aria-label="{t}" title="{t}">{IC(i)}</a></td>'
    return o
def link(a): return f'<a class="addr" href="#" target="_blank" rel="noopener" title="Im Browser öffnen">{a}</a>' if a else ''
def srow(s,open_):
    name,art,path,cs=s; k=kind(cs); run=sum(1 for c in cs if c['s']=='run')
    nv=NEWV.get(name); slots={'edit','restart','stop','del'}|({'upd'} if nv else set())
    upd=f'<span class="upd-new" title="Neue Version da">{nv}</span>' if nv else '<span class="muted">aktuell</span>'
    h=HINT.get(name,''); hc=f'<span class="hint-w{" bad" if name=="ollama" else ""}">{h}</span>' if h else ''
    return (f'<tr class="t-row t-stack"><td class="c-name"><span class="nm"><button class="fold" type="button" aria-expanded="{str(open_).lower()}" aria-label="{"Zuklappen" if open_ else "Aufklappen"}">{IC("down" if open_ else "right")}</button><a href="stacks.html"><b>{name}</b></a></span></td>'
      f'<td>{stt(k)}</td><td>{art}</td><td class="num">{run}/{len(cs)}</td><td class="num">{f"{sum_cpu(cs):.1f}".replace(".",",")} %</td><td class="num">{ramt(sum_ram(cs))}</td><td>{upd}</td><td class="c-hint">{hc}</td><td class="c-addr">{link(ADDR.get(name))}</td>'+acts(slots,k)+'</tr>')
def crow(c,stack):
    k={'run':'run','stop':'stop','crash':'crash'}[c['s']]
    if c['h']=='bad': stc='<span class="st warn">'+IC('alert')+'Ungesund</span>'
    else: stc=st(k)
    if c['rs']>=3: mid=f'<b class="rsw">{c["rs"]} Neustarts</b>'
    else: mid={'ok':'Gesund','bad':'Ungesund','none':'<span class="muted">—</span>','wait':'Prüft …'}[c['h']]
    h='Speicher voll' if c['flags']=='oom' else ('Ungesund' if c['h']=='bad' else ('Kein Health-Check' if c['h']=='none' and c['s']=='run' and 'postgres' not in c['img'] and 'redis' not in c['img'] else ''))
    if c['h']=='bad': h='Neustart-Schleife'
    hc=f'<span class="hint-w{" bad" if c["flags"]=="oom" or c["h"]=="bad" else ""}">{h}</span>' if h else ''
    p=f':{c["ports"][0].split("→")[0]}' if c['ports'] else ''
    slots={'logs','term','restart','stop','del'} if c['s']=='run' else {'logs','restart','stop','del'} if c['s']=='crash' else {'logs','stop','del'}
    cpu=c['cpu'] if c['cpu']!='—' else '<span class="muted">—</span>'
    ram=c['ram'] if c['ram']!='—' else '<span class="muted">—</span>'
    return (f'<tr class="t-row t-child"><td class="c-name"><span class="nm nmi"><a href="container-detail.html"><b>{c["n"]}</b></a></span></td><td>{stc}</td>'
      f'<td><span class="cut mono" title="{c["img"]}">{c["img"].split("/")[-1]}</span></td><td class="num">{mid}</td><td class="num">{cpu}</td><td class="num">{ram}</td><td></td><td class="c-hint">{hc}</td><td class="c-addr">{link(p)}</td>'+acts(slots,c['s'])+'</tr>')
def build():
    rows=''; mob=''; nh=0; nrun=0; nstop=0
    for s in sorted(STACKS,key=lambda s:s[0]):
        o=s[0]=='todo'; k=kind(s[3])
        nh+=1 if s[0] in HINT else 0; nrun+=1 if k in('run','part','crash') and any(c['s']=='run' for c in s[3]) else 0; nstop+=1 if k=='stop' else 0
        rows+=srow(s,o)
        run=sum(1 for c in s[3] if c['s']=='run'); h=HINT.get(s[0])
        mob+=(f'<li class="m-row stk"><a href="stacks.html"><span class="m-t">{IC("down" if o else "right")}<b>{s[0]}</b></span><span class="m-b">{stt(k)}</span><span class="m-x">{s[1]} · {run}/{len(s[3])} Container'+(f' · <em class="m-h">{h}</em>' if h else '')+'</span></a></li>')
        if o:
            for c in s[3]:
                rows+=crow(c,s[0]); mob+=mrow(c,s[0],True)
    chips=[('Alle',len(STACKS),True),('Läuft',nrun,False),('Gestoppt',nstop,False),('Hinweise',nh,False)]
    btns=btn('Neuer Stack','plus','go')+btn('Updates prüfen','refresh')+btn('Alle aktualisieren','upload')+btn('Aufräumen','trash')
    cols=''.join(f'<col class="s-{n}">' for n in ['name','st','art','cnt','cpu','ram','upd','hint','addr'])+'<col class="s-ac">'*7
    th=('<th class="sortable asc">Name'+IC('up')+'</th><th>Status</th><th>Art</th><th class="num">Container</th><th class="num">CPU</th><th class="num">RAM</th><th>Update</th><th>Hinweis</th><th>Adresse</th>'
        +''.join(f'<th class="c-ac-h" title="{t}">{IC(i)}</th>' for k,i,t in SLOTS))
    body=(head('Stacks','Ein Stack ist eine Gruppe von Containern, die zusammen eine App bilden.')+
      f'<div class="page stack">{toolbar(chips,btns,"Stack oder Container suchen")}<section class="panel table-panel dk-only-d"><div class="table-wrap"><table class="table dense ctab stk2" aria-label="Stacks"><colgroup>{cols}</colgroup><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table></div></section><section class="panel table-panel dk-only-m"><ul class="m-list">{mob}</ul></section></div>')
    return page('Stacks','stacks',body)
