from tab import *
def build():
    allc=[(c,s[0]) for s in STACKS for c in s[3]]
    allc.sort(key=lambda x:x[0]['n'])
    rows=''
    for i,(c,s) in enumerate(allc):
        rows+=crow(c,s,menu=(c['n']=='hub-app'),sel=False)
    n=len(allc); run=sum(1 for c,_ in allc if c['s']=='run'); stop=sum(1 for c,_ in allc if c['s']=='stop')
    chips=[('Alle',n,True),('Läuft',run,False),('Gestoppt',stop,False),('Braucht Blick',3,False)]
    btns=btn('Updates prüfen','refresh')+btn('Alle aktualisieren','upload','go')+btn('Aufräumen','trash')
    tb=toolbar(chips,btns)
    mob=''.join(mrow(c,s) for c,s in allc)
    body=(head('Container','Ein Container ist ein einzelnes laufendes Programm. Ein Klick auf den Namen öffnet seine Seite.')+
      f'<div class="page stack">{tb}<section class="panel table-panel dk-only-d"><div class="table-wrap"><table class="table dense ctab" aria-label="Container">{HEAD}<tbody>{rows}</tbody></table></div></section>'
      f'<section class="panel table-panel dk-only-m"><ul class="m-list">{mob}</ul></section></div>')
    return page('Container','container',body)
