from lib import *
from data import *
ACT=[('logs','file','Logs'),('term','monitor','Terminal'),('files','folder','Dateien öffnen'),('view','eye','Ansehen'),('edit','edit','Bearbeiten'),('restart','refresh','Neu starten'),('pause','pause','Pausieren'),('stop','power','Stoppen'),('del','trash','Löschen')]
def avail(s):
    return {'run':{'logs','term','files','view','edit','restart','pause','stop','del'},
            'stop':{'logs','files','view','edit','stop','del'},
            'crash':{'logs','files','view','edit','restart','stop','del'},
            'pause':{'logs','files','view','edit','restart','stop','del'}}[s]
def acell(k,i,t,on,s='run',stack=False):
    if not on: return '<td class="c-ac"><span class="ac-empty"></span></td>'
    if k=='stop' and s!='run': i,t='play','Starten'
    cls='btn sm quiet icon-only'+(' dgo-i' if k=='del' else '')
    return f'<td class="c-ac"><a class="{cls}" href="container-detail.html" aria-label="{t}" title="{t}">{IC(i)}</a></td>'
def ports(p):
    if not p: return '<span class="muted">—</span>'
    if len(p)>1: return f'<a class="port" href="#" target="_blank" rel="noopener" title="Im Browser öffnen">{p[0]}</a><span class="muted" title="{", ".join(p[1:])}">+{len(p)-1}</span>'
    return ' '.join(f'<a class="port" href="#" target="_blank" rel="noopener" title="Im Browser öffnen">{x}</a>' for x in p)
def meter(c):
    return c
def sh(t): return re.sub(r' ([KMG])B',r'\1',t)
def crow(c,stack,child=False,menu=False,sel=False):
    a=avail(c['s'])
    img,_,tag=c['img'].rpartition(':') if ':' in c['img'] else (c['img'],'','')
    up=f'<span class="dk-up" title="Neue Version da">{IC("up")}</span>' if c['flags']=='up' else ''
    ram=c['ram'] if c['lim']=='—' or c['ram']=='—' else f"{c['ram'].split()[0] if c['ram'].split()[1]==c['lim'].split()[1] else c['ram']} <span class='muted'>/ {c['lim']}</span>"
    if c['ram']=='—': ram='<span class="muted">—</span>'
    cpu=c['cpu']; 
    warn=' warnv' if c['flags']=='oom' else ''
    rs=f'<b class="rsw">{c["rs"]}</b>' if c['rs']>=3 else str(c['rs'])
    ctx=''
    if menu:
        items=''.join(f'<a class="menu-item" href="#">{IC(i)}<span class="grow">{t}</span></a>' for k,i,t in ACT if k in a)
        items=items.replace('class="menu-item" href="#">'+IC('trash'),'class="menu-item danger" href="#">'+IC('trash'))
        ctx=f'<div class="ctx menu" role="menu">{items.replace(IC("power"),IC("power")) }</div>'
        ctx=ctx.replace('<a class="menu-item" href="#">'+IC('trash'),'<div class="menu-sep"></div><a class="menu-item danger" href="#">'+IC('trash'))
    pad='<span class="ind"></span>' if child else ''
    return (f'<tr class="t-row{" t-child" if child else ""}{" ctx-on" if menu else ""}"><td class="c-sel"><input class="dk-chk" type="checkbox" aria-label="Auswählen"{" checked" if sel else ""}></td>'
      f'<td class="c-name">{pad}<span class="anc"><a href="container-detail.html"><b>{c["n"]}</b></a>{ctx}</span></td>'
      f'<td class="c-img"><span class="cut" title="{c["img"]}">{c["img"].split("/")[-1]}</span>{up}</td>'
      f'<td>{st(c["s"])}</td><td>{hl(c["h"])}</td><td class="num">{c["up"]}</td><td class="num">{rs}</td><td class="num{warn}">{cpu}</td><td class="num">{ram}</td>'
      f'<td class="num">{sh(c["net"])}</td><td class="num">{sh(c["disk"])}</td><td class="mono">{c["ip"]}</td><td class="c-ports">{ports(c["ports"])}</td><td><a class="stk" href="stacks.html">{stack}</a></td>'
      +''.join(acell(k,i,t,k in a,c['s']) for k,i,t in ACT)+'</tr>')
HEAD=('<colgroup><col class="w-sel"><col class="w-name"><col class="w-img"><col class="w-st"><col class="w-hl"><col class="w-up"><col class="w-rs"><col class="w-cpu"><col class="w-ram"><col class="w-net"><col class="w-disk"><col class="w-ip"><col class="w-ports"><col class="w-stk">'+'<col class="w-ac">'*9+'</colgroup>'
 '<thead><tr><th class="c-sel"><input class="dk-chk" type="checkbox" aria-label="Alle auswählen"></th><th class="sortable asc">Name'+IC('up')+'</th><th class="sortable">Image</th><th class="sortable">Status</th><th class="sortable">Health<span class="hint" title="Prüft, ob das Programm im Container wirklich antwortet">'+IC('help')+'</span></th><th class="sortable num">Laufzeit</th><th class="sortable num">Neustarts</th><th class="sortable num">CPU</th><th class="sortable num">RAM / Limit</th><th class="num">Netz ↓↑</th><th class="num">Disk r/w</th><th>IP</th><th>Ports</th><th class="sortable">Stack</th><th class="c-ac-h" colspan="9">Aktionen</th></tr></thead>')
def toolbar(chips,buttons,ph='Container suchen'):
    ch=''.join(f'<a class="chip{" on" if on else ""}" href="#"{" aria-current=\"true\"" if on else ""}>{t} <span class="cn">{n}</span></a>' for t,n,on in chips)
    return f'<div class="tb"><div class="search tb-search">{IC("search")}<input class="input" type="search" placeholder="{ph}" aria-label="{ph}"></div><div class="chips swipe" role="group" aria-label="Filter">{ch}</div><span class="grow"></span><div class="tb-btns">{buttons}</div></div>'
def mrow(c,stack,child=False):
    x=f'{c["img"]}'+('' if c['cpu']=='—' else f' · {c["cpu"]} · {c["ram"]}')
    if c['rs']>=3: x+=f' · {c["rs"]} Neustarts'
    return f'<li class="m-row{" child" if child else ""}"><a href="container-detail.html"><span class="m-t"><b>{c["n"]}</b></span><span class="m-b">{st(c["s"]) if c["h"]!="bad" else hl("bad")}</span><span class="m-x">{x}</span></a></li>'
