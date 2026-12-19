# Builds designer/site from the parts in designer/src/: python3 -I designer/src/build.py (from anywhere)
import json, re, glob, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))   # always works in designer/, wherever it is called from
S='src/'
css=open(S+'base.css').read()+'\n'+open(S+'stage.css').read()
css=re.sub(r'rgba\(76,50,170,([.\d]+)\)',r'oklch(from var(--shc) l c h / \1)',css).replace('rgba(var(--grgb),','oklch(from var(--shc) l c h / ')
syms=open(S+'symbols.svg').read()
syms=syms.replace('</svg>',''.join(re.findall(r'<symbol id="(?:check|warn|unplug|moon|globe)".*?</symbol>',open(S+'symbols-a.svg').read(),re.S))+'</svg>',1)
k=open(S+'kit/icons.svg').read(); syms=syms.replace('</svg>',k[k.find('<symbol'):k.rfind('</svg>')]+'</svg>',1)
def js(x): return json.dumps(x,ensure_ascii=False).replace('</','<\\/')   # JSON for a <script>: '</' can never end it ('<\/' is the same string in JS)
ORDER=['base','anfragen','ki','julos','finance','todo','calendar','files','remote','caddy','docker','pages']
APPS={}
for key in ORDER+sorted(os.path.basename(f)[:-5] for f in glob.glob(S+'apps/*.json')):
    if key in APPS or not os.path.exists(S+'apps/%s.json'%key): continue
    APPS[key]=json.load(open(S+'apps/%s.json'%key))
if 'catalog' in APPS: APPS['catalog']=APPS.pop('catalog')   # the tab "Alle Elemente" is the last one
html=open(S+'stage.html').read().replace('/*CSS*/',css).replace('/*APPS*/',js(APPS)).replace('/*ELS*/',js(open(S+'elements.html').read()))   # elements.html is the one source of the Elemente page
head,body=html.split('<!--SYMS-->',1)   # stage.html: title, meta and style come first, the page after the symbols marker (the symbols are inserted here)
page='<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'+head+'</head><body>'+syms+body+'</body></html>'
os.makedirs('site',exist_ok=True); open('site/index.html','w').write(page)
import shutil
shutil.rmtree('site/live',ignore_errors=True)   # no stale pages
shutil.copytree(S+'kit','site/kit',dirs_exist_ok=True)
# the kit's demo page links to the base app's own catalogue (/base/catalog), which does not exist here: those links stay on the page
d=open('site/kit/demo.html').read(); open('site/kit/demo.html','w').write(re.sub(r'href="/base/catalog[^"]*"','href="#"',d))
shutil.rmtree('site/compare',ignore_errors=True)
shutil.copytree(S+'compare','site/compare')   # the comparison view's one extra css file; scripts/compare-serve.sh serves it live from src instead
if os.path.isdir(S+'live'): shutil.copytree(S+'live','site/live',dirs_exist_ok=True)   # live pages (HTML); the kit lies next to them in site/kit

# ---- the catalogue page (live/catalog/examples.html): the examples of the kit demo found by section[data-example] (no fixed count), each with its preview and its id.
# An example is linked to the base app's /base/catalog?only=<id> only when the id is the slug of a title in the base's catalogue examples (the copy in ../base) and, for the named parts of
# catalog-links.json, when the example has all the classes the real markup uses. The catalogue needs a session: offline the page shows the preview and the id.
def examples(demo):
    out=[]
    for m in re.finditer(r'<section class="el" data-example="([^"]+)">',demo):
        depth,pos=1,m.end()
        for t in re.finditer(r'<section\b|</section>',demo[pos:]):
            depth+=1 if t.group(0)!='</section>' else -1
            if depth==0: break
        html_=re.sub(r'href="/base/catalog[^"]*"','href="#"',demo[m.end():pos+t.start()])   # the preview is inert: its own demo links go nowhere
        title=re.search(r'<p class="plabel">(.*?)</p>',html_,re.S)
        out.append({'id':m.group(1),'title':re.sub(r'<[^>]+>','',title.group(1)) if title else m.group(1),'html':html_,
                    'classes':{c for x in re.findall(r'class="([^"]*)"',html_) for c in x.split()}})
    return out
def catalogue_ids():
    slug=lambda t:''.join(c if (c.isascii() and c.isalnum()) else '-' for c in t.lower()).strip('-')
    ids=set()
    for f in glob.glob('../base/src/Base.Web/Catalogue/CatalogueExamples*.cs'):
        ids|={slug(t) for t in re.findall(r'\[Example\(\s*"[^"]+"\s*,\s*"([^"]+)"',open(f,encoding='utf-8').read())}
    return ids
def catalog_page():
    import html as H
    demo=open(S+'kit/demo.html',encoding='utf-8').read(); ex=examples(demo); cat=catalogue_ids(); byid={e['id']:e for e in ex}
    a=demo.index('<svg class="sprite"'); b=re.compile(r'</symbol>\s*</svg>').search(demo,a).end()
    ver=open(S+'kit/VERSION').read().strip(); cfg=json.load(open(S+'catalog-links.json',encoding='utf-8'))['targets']
    def foot(e,why=''):
        link=('<a class="btn" href="/base/catalog?only=%s" target="_blank" rel="noopener">Im Katalog öffnen (mit Anmeldung)</a>'%H.escape(e['id'])) if e['id'] in cat else '<span class="badge no">nicht verlinkt: Id nicht im Katalog der Basis gefunden</span>'
        return '<p class="rm cat-foot">%s<code>%s</code> %s</p>'%(why,H.escape(e['id']),link)
    first,used,rows=[],set(),[]
    for t in cfg:
        need=set(t['classes']); cand=[e for e in ex if need<=e['classes']]; e=byid.get(t['id']) if t['id'] else None
        ok=e is not None and e in cand and e['id'] in cat
        head='<p class="plabel">%s</p><p class="rm">%s · Klassen: %s</p>'%(H.escape(t['name']),H.escape(t['where']),H.escape(' '.join('.'+c for c in t['classes'])))
        if ok:
            used.add(e['id']); first.append('<section class="el" data-example="%s">%s%s</section>'%(H.escape(e['id']),head,e['html'].split('</p>',1)[1]+foot(e,'<b>bestätigt</b> · ')))
            rows.append((t['name'],e['id'],'bestätigt'))
        else:
            near=sorted(ex,key=lambda x:-len(need&x['classes']))[:3]; near=[x for x in near if need&x['classes']]
            why='kein Beispiel der Demo hat alle Klassen' if not cand else 'Zuordnung nicht bestätigt (Id %s)'%t['id']
            first.append('<section class="el">%s<div class="notice warn" role="note"><div class="notice-text"><b>offen:</b> %s. Ähnlich, nicht bestätigt und nicht verlinkt: %s.</div></div></section>'%(head,H.escape(why),', '.join('<code>%s</code>'%H.escape(x['id']) for x in near) or 'keines'))
            rows.append((t['name'],None,'offen'))
    rest=[]
    for e in ex:
        if e['id'] in used: continue
        rest.append('<section class="el" data-example="%s">%s%s</section>'%(H.escape(e['id']),e['html'].split('</p>',1)[0]+'</p>',e['html'].split('</p>',1)[1]+foot(e)))
    n=len(ex); linked=sum(1 for e in ex if e['id'] in cat)
    page=('<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Katalog-Beispiele</title>'
      '<link rel="stylesheet" href="../../kit/tokens.css"><link rel="stylesheet" href="../../kit/kit.css"><style>.cat-intro .rm,.els .el>p.rm{white-space:normal;overflow:visible;text-overflow:clip}.cat-intro{max-width:1500px;margin:0 auto;padding:18px 16px 0}.cat-intro h1{margin:0 0 6px;font-size:22px}.cat-foot{display:flex;flex-wrap:wrap;gap:6px 10px;align-items:center}.cat-foot code{font-size:12px;overflow-wrap:anywhere}</style></head><body>'
      +demo[a:b]+'<div class="cat-intro"><h1>Beispiele der Basis</h1><p class="rm">%d Beispiele in der Demo des Kits (Stand %s, gefunden an <code>section[data-example]</code>), %d davon haben einen Eintrag im Katalog der Basis und sind verlinkt. Der Katalog braucht eine Anmeldung und zeigt den C#-Code; hier steht offline die Vorschau und die Id. Zuerst die Teile, die Finanzen braucht.</p></div>'%(n,H.escape(ver),linked)
      +'<main class="els">'+''.join(first)+''.join(rest)+'</main><script>addEventListener("submit",function(e){e.preventDefault()},true);</script></body></html>')
    os.makedirs('site/live/catalog',exist_ok=True); open('site/live/catalog/examples.html','w',encoding='utf-8').write(page)
    return n,linked,rows
catalog_n=catalog_page()
print('site/index.html',len(page),list(APPS),'catalog examples/linked/parts:',catalog_n)
