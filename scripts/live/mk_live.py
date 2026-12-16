# usage: python3 -I mk_live.py <capdir> <destdir> "name=path name=path"
# turns saved server pages into static kit pages: assets relative, no server-calling scripts, links to saved pages only, forms inert
import re,sys,os,shutil,glob
cap,dest,pages=sys.argv[1],sys.argv[2],sys.argv[3]
pm={}
for pp in pages.split():
    n,u=pp.split('=',1); pm.setdefault(u.split('?')[0],n)
KEEP={'Chart.js','Color.js','Copy.js','Dock.js','Dropdown.js','Menu.js','Table.js','SidePanel.js','CategoryPicker.js','FileDrop.js','dom.js','kit.js','menu-at.js'}
# the scripts of the JulOS desk (windows, dock, launcher, icons, search, clock): kept only on a page with <b-desk>; they run against the stand-in below. Notify.js (live stream) and pwa.js are not kept.
DESK={'Desk.js','DeskOpenFilter.js','DeskIcons.js','Switch.js','ContextMenu.js','Clock.js','Grid.js','Home.js','Search.js','Zone.js','Widgets.js'}
os.makedirs(dest+'/assets',exist_ok=True)
# assets: everything fetched, minus the scripts that talk to the server or the browser's service worker
for f in glob.glob(cap+'/_a/**/*',recursive=True):
    if os.path.isdir(f): continue
    rel=f[len(cap+'/_a/'):]
    rel=re.sub(r'^a/[0-9a-f]+/','',rel)
    if rel.endswith('.js') and os.path.basename(rel) not in KEEP|DESK: continue
    t=dest+'/assets/'+rel;os.makedirs(os.path.dirname(t),exist_ok=True);shutil.copy(f,t)
# kept scripts import the live stream; a static page follows no stream, so it gets a stand-in that does nothing
for d in glob.glob(dest+'/assets/**/',recursive=True):
    if any('./stream.js' in open(j,encoding='utf-8').read() for j in glob.glob(d+'*.js')):
        open(d+'stream.js','w').write('// stand-in: a static page follows no live stream\nexport function subscribe() { return () => {}; }\n')
NEUTRAL='<script>addEventListener("submit",function(e){e.preventDefault()},true);</script>'
for n in [pp.split('=',1)[0] for pp in pages.split()]:   # every named page, also several of one path (with different queries)
    h=open(cap+'/'+n+'.html',encoding='utf-8').read()
    def part(mm):
        f=cap+'/_parts/'+mm.group(2).replace('/','_').replace('?','_').replace('&','_').replace('=','_')+'.html'
        return mm.group(1)+open(f,encoding='utf-8').read()+'</b-deferred>' if os.path.exists(f) else mm.group(0)
    h=re.sub(r'(<b-deferred[^>]*data-src="([^"]*)"[^>]*>).*?</b-deferred>',part,h,flags=re.S)
    h=re.sub(r'<link rel="(?:manifest|apple-touch-icon|preload)"[^>]*>','',h)
    h=re.sub(r'href="/icon.svg"','href="assets/icon.svg"',h)
    def script(m):
        tag=m.group(0);s=re.search(r'src="([^"]+)"',tag)
        if s and (os.path.basename(s.group(1)) in KEEP or (desk and os.path.basename(s.group(1)) in DESK)): return tag
        return ''
    desk='<b-desk' in h
    h=re.sub(r'<script\b[^>]*?(?:/>|>.*?</script>)',script,h,flags=re.S)
    if desk:   # a static desk reaches nothing: no request leaves the page (the saves of the desk, a window's frame, the search), the save calls get an empty answer
        h=h.replace('<head>','<head><meta http-equiv="Content-Security-Policy" content="connect-src \'none\'; frame-src \'none\'"><style>.d-wbody>iframe{visibility:hidden}</style><script>window.fetch=function(){return Promise.resolve(new Response(null,{status:204}))};</script>',1)
    h=re.sub(r'/a/[0-9a-f]+/','assets/',h)
    def link(m):
        u=m.group(1)
        if u.startswith(('#','assets/','mailto:')): return m.group(0)
        if u.startswith('/'):
            p=u.split('?')[0].split('#')[0]
            return 'href="%s.html"'%pm[p] if p in pm else 'href="#"'
        return 'href="#"' if re.match(r'https?:',u) else m.group(0)
    h=re.sub(r'href="([^"]*)"',link,h)
    h=re.sub(r'(<input[^>]*name="_token"[^>]*value=")[^"]*"',r'\1x"',h)
    h=re.sub(r'(data-token="|data-action=")[^"]*"',r'\1"',h)
    h=h.replace('walker','alex');h=re.sub(r'(class="avatar">)w(<)',r'\1a\2',h)
    h=h.replace('</body>',NEUTRAL+'</body>')
    open(dest+'/'+n+'.html','w',encoding='utf-8').write(h)
print('ok',[pp.split('=',1)[0] for pp in pages.split()])
