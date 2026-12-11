"""Shared helpers: render HTML snippets to PNG with headless Chrome (Playwright), brand fonts loaded."""
import os
from playwright.sync_api import sync_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
NM = os.path.join(ROOT, 'node_modules')
SRC = os.path.join(ROOT, 'design', 'src')
BRAND = os.path.join(ROOT, 'public', 'brand')

INK, PAPER, ICE, COLD, RED, GOLD, FILLET = '#16120F', '#F3EBDC', '#7FD0F0', '#0C3B57', '#E0301E', '#F5B800', '#F4A391'

FONTS = f"""
@font-face {{ font-family: 'Anton'; src: url('file://{NM}/@fontsource/anton/files/anton-latin-400-normal.woff2'); }}
@font-face {{ font-family: 'Alfa Slab One'; src: url('file://{NM}/@fontsource/alfa-slab-one/files/alfa-slab-one-latin-400-normal.woff2'); }}
@font-face {{ font-family: 'Permanent Marker'; src: url('file://{NM}/@fontsource/permanent-marker/files/permanent-marker-latin-400-normal.woff2'); }}
@font-face {{ font-family: 'Work Sans'; font-weight: 100 900; src: url('file://{NM}/@fontsource-variable/work-sans/files/work-sans-latin-wght-normal.woff2'); }}
html,body {{ margin:0; padding:0; background:transparent; }}
* {{ box-sizing:border-box; }}
.anton {{ font-family:'Anton'; }} .slab {{ font-family:'Alfa Slab One'; }} .marker {{ font-family:'Permanent Marker'; }} .sans {{ font-family:'Work Sans'; }}
"""


def svg(name):
    with open(os.path.join(BRAND, name)) as f:
        return f.read()


def src(name):
    return 'file://' + os.path.join(SRC, name)


class Renderer:
    def __enter__(self):
        self.pw = sync_playwright().start()
        self.browser = self.pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        return self

    def __exit__(self, *a):
        self.browser.close()
        self.pw.stop()

    def render(self, body, w, h, out, css='', transparent=False, scale=1):
        page = self.browser.new_page(viewport={'width': w, 'height': h}, device_scale_factor=scale)
        html = f"<!doctype html><html><head><style>{FONTS}{css}</style></head><body><div id='root' style='width:{w}px;height:{h}px;position:relative;overflow:hidden'>{body}</div></body></html>"
        tmp = os.path.join('/tmp', 'af_render.html')
        with open(tmp, 'w') as f:
            f.write(html)
        page.goto('file://' + tmp)
        page.evaluate('document.fonts.ready')
        page.wait_for_timeout(150)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        page.locator('#root').screenshot(path=out, omit_background=transparent)
        page.close()
        return out
