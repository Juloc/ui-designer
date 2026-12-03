# fetch the static assets linked by the saved pages (and what css/js link in turn) into <out>/_a/<same path>
import re,sys,os,urllib.request,urllib.parse,glob
addr,out=sys.argv[1],sys.argv[2]
seen=set();todo=[]
def add(u):
    u=u.split('#')[0].split('?')[0]
    if u.startswith('/') and not u.startswith('//') and u not in seen: seen.add(u);todo.append(u)
for f in glob.glob(out+'/*.html'):
    h=open(f,encoding='utf-8').read()
    for m in re.finditer(r'(?:href|src)="(/[^"]+)"',h):
        if m.group(1).startswith('/a/') or m.group(1) in ('/icon.svg',): add(m.group(1))
while todo:
    u=todo.pop()
    try: data=urllib.request.urlopen(addr+u).read()
    except Exception as e: print('FAIL',u,e);continue
    p=out+'/_a'+u;os.makedirs(os.path.dirname(p),exist_ok=True);open(p,'wb').write(data)
    base=os.path.dirname(u)+'/'
    if u.endswith('.css'):
        for m in re.finditer(r'url\(\s*["\']?([^)"\']+)',data.decode()):
            r=m.group(1)
            if not r.startswith(('data:','http')): add(urllib.parse.urljoin(base,r) if not r.startswith('/') else r)
        for m in re.finditer(r'@import\s+(?:url\()?["\']([^"\']+)',data.decode()): add(urllib.parse.urljoin(base,m.group(1)))
    if u.endswith('.js'):
        for m in re.finditer(r'(?:from|import)\s*\(?\s*["\'](\.[^"\']+)',data.decode()): add(urllib.parse.urljoin(base,m.group(1)))
print(len(seen),'assets')
