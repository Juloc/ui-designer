"""Makes the app icons of the JulOS shell mockups (assets/app-icons/<app>.svg).

Real icons are copied unchanged from the app repositories; an app without an icon file gets the icon the
base draws for it (Pwa.Svg in the base: 512 px, rx 112, accent fill, the glyph at 0.52, strokes of 2).
Standard library only. Run: python3 -I scripts/live/mk_app_icons.py [repos_dir]   (repos_dir defaults to ~)
"""
import math, os, re, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'designer/src/live/julos-shell/assets/app-icons')
KIT = os.path.join(ROOT, 'designer/src/kit/icons.svg')
REPOS = os.path.expanduser(sys.argv[1] if len(sys.argv) > 1 else '~')

# apps that bring their own icon file
REAL = {
    'caddy': 'caddy/src/Caddy/wwwroot/icon.svg',
    'kalender': 'calendar/src/Calendar/wwwroot/icon.svg',
    'finanzen': 'finance/src/Finance/wwwroot/icon.svg',
    'seiten': 'pages/src/Pages/wwwroot/icon.svg',
    'julos': 'JulOS/src/JulOS.Frontend/wwwroot/icon.svg',
    'schulnotizen': 'school-notes/src/JuNotes.Frontend/wwwroot/icon.svg',
}
# drawn by the base: app -> (kit icon, AccentColor hex or None, AccentHue)
JULOS = ('#1b1b1f', None)   # JulOS names no accent in its options: parts of JulOS share this one
DRAWN = {
    'todo': ('check', '#2b6cdf', None),
    'ki': ('spark', None, 270),
    'docker': ('grid', None, 215),
    'rechner': ('cpu',) + JULOS, 'terminal': ('bolt',) + JULOS, 'dateien': ('file',) + JULOS,
    'dokumente': ('folder',) + JULOS, 'cloud': ('cloud',) + JULOS, 'sicherheit': ('shield',) + JULOS,
    'einstellungen': ('sliders',) + JULOS, 'verbindungen': ('monitor',) + JULOS, 'store': ('bag',) + JULOS,
    'telefon': ('phone',) + JULOS, 'nachrichten': ('mail',) + JULOS, 'browser': ('globe',) + JULOS,
}

lin = lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
gam = lambda c: 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055

def from_oklch(L, C, H):
    # a colour outside the screen gamut loses chroma until it fits (as Pwa.FromOklch)
    for _ in range(40):
        a, b = C * math.cos(math.radians(H)), C * math.sin(math.radians(H))
        l, m, s = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3, (L - 0.1055613458 * a - 0.0638541728 * b) ** 3, (L - 0.0894841775 * a - 1.2914855480 * b) ** 3
        r = 4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s
        g = -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s
        bl = -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s
        if all(-0.0005 <= v <= 1.0005 for v in (r, g, bl)) or C < 1e-4:
            return tuple(gam(min(max(v, 0), 1)) for v in (r, g, bl))
        C *= 0.92
    return (gam(L),) * 3

def parse(h): return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
def hexa(c): return '#' + ''.join('%02x' % round(min(max(v, 0), 1) * 255) for v in c)

def hue_of(c):
    r, g, b = map(lin, c)
    l = (0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b) ** (1 / 3)
    m = (0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b) ** (1 / 3)
    s = (0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b) ** (1 / 3)
    return math.degrees(math.atan2(0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s, 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s)) % 360

def colours(color, hue):
    fill = parse(color) if color else from_oklch(0.483, 0.15, hue)
    r, g, b = map(lin, fill)
    return fill, ((0, 0, 0) if 0.2126 * r + 0.7152 * g + 0.0722 * b > 0.1795 else (1, 1, 1))

def glyph(name, kit):
    m = re.search(r'<symbol id="%s" viewBox="0 0 24 24">(.*?)</symbol>' % re.escape(name), kit, re.S)
    # as IconSprite.Glyph: an area has no fill of the page's variable, a dot is marked class="d"
    return m.group(1).replace(' fill="var(--icon-area,none)"', '').replace(' fill="currentColor" stroke="none"', ' class="d"')

def svg(g, bg, fg):
    scale = 512 * 0.52 / 24
    at = (512 - 24 * scale) / 2
    f = lambda v: ('%.3f' % v).rstrip('0').rstrip('.')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><style>.d{fill:%s;stroke:none}</style>'
            '<rect width="512" height="512" rx="112" fill="%s"/>'
            '<g transform="translate(%s %s) scale(%s)" fill="none" stroke="%s" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">%s</g></svg>\n'
            % (hexa(fg), hexa(bg), f(at), f(at), f(scale), hexa(fg), g))

os.makedirs(OUT, exist_ok=True)
kit = open(KIT, encoding='utf-8').read()
for app, rel in REAL.items():
    shutil.copyfile(os.path.join(REPOS, rel), os.path.join(OUT, app + '.svg'))
for app, (icon, color, hue) in DRAWN.items():
    fill, on = colours(color, hue)
    open(os.path.join(OUT, app + '.svg'), 'w', encoding='utf-8').write(svg(glyph(icon, kit), fill, on))
print('app icons:', len(REAL) + len(DRAWN))
