import re
IC=lambda n,c='':f'<svg class="icon {c}" aria-hidden="true" focusable="false"><use href="assets/icons.svg#{n}"></use></svg>'
NAV=[('Übersicht','home','overview'),('Stacks','list','stacks'),('Container','cpu','container'),('Images','file','images'),('Volumes','disk','volumes'),('Netze','globe','networks'),('Logs','activity','logs'),('Updates','upload','updates'),('Zeitpläne','clock','schedules'),('Verlauf','bookmark','history')]
def side(cur,back=None):
    n=''.join(f'<a class="nav-item" href="{h}.html"'+(' aria-current="page"' if h==cur else '')+f'>{IC(i)}<span>{t}</span></a>' for t,i,h in NAV)
    bk=(f'<a class="side-back" href="{back[0]}">{IC("left")}<span>{back[1]}</span></a>' if back else '')
    return f'<aside class="side">{bk}<a class="brand" href="overview.html"><span class="btile">{IC("grid")}</span><b>Docker</b></a><nav class="nav" aria-label="Bereiche">{n}</nav><nav class="nav nav-foot" aria-label="Bereiche"><a class="nav-item" href="#">{IC("sliders")}<span>Einstellungen</span></a></nav><button class="person" type="button" popovertarget="person-menu" aria-haspopup="menu"><span class="avatar">j</span><span class="person-name">juli</span>{IC("more")}</button></aside>'
def mbar():
    return f'<div class="mbar"><span class="mb-name">{IC("monitor")}<b>server-01</b></span><span class="mb-i m-hide">Docker 29.4.1</span><span class="mb-i m-hide">12 Kerne</span><span class="mb-i m-hide">32 GB Arbeitsspeicher</span><span class="mb-i m-hide">{IC("disk")}180 GB frei von 512 GB</span><span class="mb-i m-hide">{IC("clock")}läuft seit 14 Tagen</span><span class="grow"></span><span class="mb-live"><i></i>Live</span></div>'
def pill(cur,extra=''):
    tabs=[('Übersicht','home','overview'),('Stacks','list','stacks'),('Container','cpu','container'),('Updates','upload','updates')]
    t=''.join(f'<a class="tab" href="{h}.html"'+(' aria-current="page"' if h==cur else '')+f'><span class="tab-pill">{IC(i)}</span><span>{n}</span></a>' for n,i,h in tabs)
    more=(' aria-current="page"' if cur in('images','volumes','networks','logs','schedules','history') else '')
    t+=f'<button class="tab" type="button" popovertarget="more-menu"{more}><span class="tab-pill">{IC("menu")}</span><span>Mehr</span></button>'
    return f'<div class="pill"><nav class="shell-tabs" aria-label="Bereiche"><div class="tabs-scroll">{t}</div></nav>{extra}</div>'
MORE=''.join(f'<a class="menu-item" href="{h}.html">{IC(i)}<span class="grow">{t}</span></a>' for t,i,h in NAV if h in('images','volumes','networks','logs','schedules','history'))+f'<a class="menu-item" href="#">{IC("sliders")}<span class="grow">Einstellungen</span></a>'
def page(title,cur,body,head_title=None,back=None,pillextra='',css=''):
    bl=back
    ht=head_title or title
    brand=(f'<a class="head-back" href="{back[0]}" aria-label="Zurück zu {back[1]}">{IC("left")}</a>' if back else f'<a class="head-brand" href="overview.html"><span class="btile">{IC("grid")}</span><b>Docker</b></a>')
    return f'''<!doctype html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{title} · Docker</title><link rel="icon" type="image/svg+xml" href="assets/icon.svg"><link rel="stylesheet" href="assets/tokens.css"><link rel="stylesheet" href="assets/kit.css"><link rel="stylesheet" href="assets/app.css"><link rel="stylesheet" href="assets/v2.css"><script type="module" src="assets/c/Dock.js"></script></head>
<body><div class="shell"><a class="skip" href="#main">Zum Inhalt</a>{side(cur,back)}
<div class="shell-body"><header class="shell-head">{brand}<div class="shell-title" aria-hidden="true">{ht}</div><span class="grow"></span><span class="mb-live"><i></i>Live</span><button class="person-button" type="button" aria-label="Personenmenü" aria-haspopup="menu" popovertarget="person-menu"><span class="avatar">j</span></button></header>
{mbar()}
<main class="shell-main" id="main" tabindex="-1">{body}</main></div>
{pill(cur,pillextra)}
<div class="menu dk-more" id="more-menu" popover="" role="menu">{MORE}</div>
<div class="menu" id="person-menu" popover="" role="menu"><div class="menu-label">juli</div><a class="menu-item" href="#" role="menuitem">{IC("shield")}<span class="grow">Konto</span></a><div class="menu-sep" role="separator"></div><a class="menu-item" href="#" role="menuitem">{IC("logout")}<span class="grow">Abmelden</span></a></div>
<script>addEventListener("submit",function(e){{e.preventDefault()}},true);</script></div></body></html>
'''
def st(kind):
    m={'run':('ok','check-circle','Läuft'),'stop':('off','circle','Gestoppt'),'crash':('danger','x-circle','Kaputt'),'pause':('warn','pause','Pausiert'),'start':('warn','refresh','Startet')}
    c,i,w=m[kind]; return f'<span class="st {c}">{IC(i)}{w}</span>'
def hl(kind):
    m={'ok':('ok','check-circle','Gesund'),'bad':('danger','alert','Ungesund'),'none':('off','minus','Keiner'),'wait':('warn','clock','Prüft …')}
    c,i,w=m[kind]; return f'<span class="st {c}">{IC(i)}{w}</span>'
def head(title,sub='',actions='',back=None):
    return f'<div class="page-head"><div class="page-head-text"><h1 class="page-title">{title}</h1>'+(f'<p class="page-sub">{sub}</p>' if sub else '')+f'</div><div class="page-actions">{actions}</div></div>'
def btn(t,i=None,c=''):
    return f'<button class="btn sm {c}" type="button">'+(IC(i) if i else '')+f'<span>{t}</span></button>'
