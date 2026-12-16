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
ORDER=['anfragen','ki','julos','finance','todo','calendar','files','remote','caddy','docker','pages']
APPS={}
for key in ORDER+sorted(os.path.basename(f)[:-5] for f in glob.glob(S+'apps/*.json')):
    if key in APPS or not os.path.exists(S+'apps/%s.json'%key): continue
    APPS[key]=json.load(open(S+'apps/%s.json'%key))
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
print('site/index.html',len(page),list(APPS))
