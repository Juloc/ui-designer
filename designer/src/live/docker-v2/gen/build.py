import sys,os
sys.path.insert(0,'/tmp/g2')
OUT='/home/user/ui-designer/designer/src/live/docker-v2/'
import importlib
for name in sys.argv[1:] or ['container','stacks']:
    m=importlib.import_module('p_'+name)
    open(OUT+m.FILE+'.html' if hasattr(m,'FILE') else OUT+name+'.html','w').write(m.build())
