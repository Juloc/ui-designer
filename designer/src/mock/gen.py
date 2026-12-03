# Writes the static mocks src/mock/<app>/<page>.html. Run in the repository root: python3 -I src/mock/gen.py
# (-I keeps the folder out of the import path, so the folder is added here on purpose.)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_calendar
gen_calendar.build()
try:
    import gen_pages
    gen_pages.build()
except ImportError:
    pass
print('mocks written')
