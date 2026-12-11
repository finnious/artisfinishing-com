"""Comic cutout scenes of Will + social images for artisfinishing.com.

Will cutouts (design/src/will-*.png) are real photos from the "On Ramp" shoot, polo recolored black.
Props are cartoon SVG. Run:  python3 design/scenes.py   (needs `npm install` first for fonts)
Writes PNG masters to design/out/ and web sizes (webp + jpg) to public/images/ and public/og/.
"""
import math
import os
from PIL import Image
from render import Renderer, src, svg, INK, PAPER, ICE, COLD, RED, GOLD, FILLET, ROOT

OUT = os.path.join(ROOT, 'design', 'out')
IMG = os.path.join(ROOT, 'public', 'images')
OG = os.path.join(ROOT, 'public', 'og')

CSS = f"""
.abs {{ position:absolute; }}
.will {{ position:absolute; filter: drop-shadow(10px 12px 0 rgba(22,18,15,.45)); }}
.stamp {{ position:absolute; font-family:'Anton'; color:{PAPER}; background:{RED}; border:4px solid {INK}; text-align:center; line-height:.95; }}
.label {{ position:absolute; font-family:'Anton'; color:{INK}; text-align:center; line-height:.9; }}
.halftone {{ position:absolute; inset:0; background-image: radial-gradient({INK} 1.6px, transparent 1.8px); background-size: 14px 14px; opacity:.10; }}
"""


# ---------- props ----------
def burst(cx, cy, r, n=22, color=GOLD, inner=.78, stroke=INK):
    pts = []
    for i in range(n * 2):
        a = i / (n * 2) * 2 * math.pi - math.pi / 2
        rr = r if i % 2 == 0 else r * inner
        pts.append(f'{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}')
    return f'<polygon points="{" ".join(pts)}" fill="{color}" stroke="{stroke}" stroke-width="5" stroke-linejoin="round"/>'


def rays(w, h, cx, cy, c1, c2, n=32):
    R = max(w, h) * 2
    p = []
    for i in range(0, n, 2):
        a0, a1 = i / n * 2 * math.pi, (i + 1) / n * 2 * math.pi
        p.append(f'<path d="M{cx} {cy} L{cx + R * math.cos(a0):.0f} {cy + R * math.sin(a0):.0f} L{cx + R * math.cos(a1):.0f} {cy + R * math.sin(a1):.0f}Z" fill="{c2}"/>')
    return f'<svg class="abs" style="inset:0" width="{w}" height="{h}"><rect width="{w}" height="{h}" fill="{c1}"/>{"".join(p)}</svg>'


def flake(x, y, s=40, color=PAPER, sw=None, rot=0):
    sw = sw or max(3, s / 7)
    arm = f'<path d="M0 0v-{s}M0 -{s * .62:.1f}l-{s * .26:.1f} -{s * .26:.1f}M0 -{s * .62:.1f}l{s * .26:.1f} -{s * .26:.1f}"/>'
    arms = ''.join(f'<g transform="rotate({a})">{arm}</g>' for a in range(0, 360, 60))
    return f'<svg class="abs" style="left:{x - s - 6}px;top:{y - s - 6}px;overflow:visible" width="{2 * s + 12}" height="{2 * s + 12}"><g transform="translate({s + 6} {s + 6}) rotate({rot})" stroke="{color}" stroke-width="{sw:.1f}" stroke-linecap="round" fill="none">{arms}</g></svg>'


def cooler(x, y, w=300, sticker=True, rot=0):
    h = w * .72
    dots = ''.join(f'<circle cx="{10 + (i * 37) % (w - 20)}" cy="{h * .3 + (i * 23) % (h * .62):.0f}" r="2.2" fill="#d9d2c2"/>' for i in range(26))
    st = ''
    if sticker:
        st = f'''<g transform="translate({w / 2} {h * .62}) rotate(-5)"><rect x="{-w * .4}" y="-30" width="{w * .8}" height="60" rx="6" fill="{RED}" stroke="{INK}" stroke-width="4"/>
        <text y="-5" text-anchor="middle" font-family="Anton" font-size="{w * .075:.0f}" fill="{PAPER}" letter-spacing="1">ASK ME ABOUT</text>
        <text y="22" text-anchor="middle" font-family="Anton" font-size="{w * .09:.0f}" fill="{GOLD}" letter-spacing="1">THE CHICKEN</text></g>'''
    return f'''<svg class="abs" style="left:{x}px;top:{y}px;overflow:visible;transform:rotate({rot}deg)" width="{w}" height="{h}">
      <path d="M8 {h * .22} H{w - 8} L{w - 22} {h - 6} H22 Z" fill="#FBF8F1" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>{dots}
      <rect x="0" y="{h * .06}" width="{w}" height="{h * .2}" rx="10" fill="#FFFDF8" stroke="{INK}" stroke-width="5"/>
      <rect x="{w * .38}" y="0" width="{w * .24}" height="{h * .09}" rx="6" fill="#FFFDF8" stroke="{INK}" stroke-width="4"/>
      <path d="M{w * .1} {h * .14} H{w * .9}" stroke="#e6dfd0" stroke-width="5" stroke-linecap="round"/>{st}</svg>'''


def chicken_box(x, y, w=230, rot=0, price='$9.99'):
    h = w * .46
    return f'''<svg class="abs" style="left:{x}px;top:{y}px;overflow:visible;transform:rotate({rot}deg)" width="{w}" height="{h}">
      <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="4" fill="#FFFFFF" stroke="{INK}" stroke-width="4"/>
      <text x="{w * .06}" y="{h * .42}" font-family="Anton" font-size="{w * .1:.0f}" fill="{RED}">IQF FROZEN CHICKEN</text>
      <text x="{w * .06}" y="{h * .72}" font-family="Anton" font-size="{w * .085:.0f}" fill="{RED}">BREAST FILLETS</text>
      <text x="{w * .94}" y="{h * .86}" text-anchor="end" font-family="Anton" font-size="{w * .09:.0f}" fill="{INK}">{price}</text></svg>'''


def chest_freezer(x, y, w=440):
    h = w * .66
    return f'''<svg class="abs" style="left:{x}px;top:{y - h * .45}px;overflow:visible" width="{w}" height="{h * 1.45}">
      <g transform="translate(0 {h * .45})">
      <path d="M{w * .08} 0 L{w * .02} {-h * .42} H{w * .98} L{w * .92} 0 Z" fill="#EAF6FC" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>
      <path d="M{w * .3} {-h * .2} q10 -40 -6 -70 M{w * .5} {-h * .2} q14 -50 -4 -90 M{w * .7} {-h * .2} q10 -40 -6 -66" stroke="#ffffff" stroke-width="10" fill="none" stroke-linecap="round" opacity=".95"/>
      <rect x="0" y="0" width="{w}" height="{h}" rx="14" fill="#FFFFFF" stroke="{INK}" stroke-width="5"/>
      <rect x="0" y="0" width="{w}" height="{h * .16}" rx="10" fill="{ICE}" stroke="{INK}" stroke-width="5"/>
      <rect x="{w * .08}" y="{h * .78}" width="{w * .84}" height="{h * .1}" rx="4" fill="#e6eef2"/>
      <g transform="translate({w * .5} {h * .5}) rotate(-6)"><rect x="{-w * .34}" y="-46" width="{w * .68}" height="92" rx="8" fill="{GOLD}" stroke="{INK}" stroke-width="4"/>
      <text y="-8" text-anchor="middle" font-family="Anton" font-size="{w * .085:.0f}" fill="{INK}">COLD CHAIN</text>
      <text y="30" text-anchor="middle" font-family="Anton" font-size="{w * .07:.0f}" fill="{RED}" letter-spacing="3">CERTIFIED™</text></g></g></svg>'''


def guitar(x, y, h=520, rot=-14):
    w = h * .42
    return f'''<svg class="abs" style="left:{x}px;top:{y}px;overflow:visible;transform:rotate({rot}deg);transform-origin:50% 100%" width="{w}" height="{h}" viewBox="0 0 210 500">
      <rect x="92" y="10" width="26" height="250" fill="{GOLD}" stroke="{INK}" stroke-width="5"/>
      <g stroke="{INK}" stroke-width="3">{''.join(f'<path d="M92 {40 + i * 26}h26"/>' for i in range(9))}</g>
      <rect x="84" y="-34" width="42" height="56" rx="8" fill="{INK}"/>
      <g fill="{PAPER}" stroke="{INK}" stroke-width="3">{''.join(f'<circle cx="{78 if i < 3 else 132}" cy="{-24 + (i % 3) * 17}" r="6"/>' for i in range(6))}</g>
      <path d="M105 230 C40 220 10 260 30 310 C46 345 20 370 26 410 C36 480 174 480 184 410 C190 370 164 345 180 310 C200 260 170 220 105 230Z" fill="{RED}" stroke="{INK}" stroke-width="6"/>
      <circle cx="105" cy="330" r="30" fill="{INK}"/><rect x="70" y="400" width="70" height="14" rx="4" fill="{INK}"/>
      <g stroke="{PAPER}" stroke-width="1.6" opacity=".8"><path d="M98 20V407M105 20V407M112 20V407"/></g></svg>'''


def tee(x, y, w=260, rot=4, lines=('I SAW THEM LIVE', '& BOUGHT POULTRY')):
    h = w * .95
    t = ''.join(f'<text x="{w / 2}" y="{h * .45 + i * w * .09:.0f}" text-anchor="middle" font-family="Anton" font-size="{w * .072:.0f}" fill="{PAPER}">{l}</text>' for i, l in enumerate(lines))
    return f'''<svg class="abs" style="left:{x}px;top:{y}px;overflow:visible;transform:rotate({rot}deg)" width="{w}" height="{h}">
      <path d="M{w * .3} 4 Q{w / 2} {w * .1} {w * .7} 4 L{w} {h * .2} L{w * .86} {h * .38} L{w * .78} {h * .32} V{h - 4} H{w * .22} V{h * .32} L{w * .14} {h * .38} L0 {h * .2} Z" fill="{COLD}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>{t}</svg>'''


def will(name, x, y, h):
    return f'<img class="will" src="{src("will-" + name + ".png")}" style="left:{x}px;top:{y}px;height:{h}px">'


def binder_label(x0, y0, scale):
    # binder centre/angle measured on will-pointing.png (775x1000): centre ~ (608,595), rotated ~18deg
    cx, cy = x0 + 606 * scale, y0 + 598 * scale
    w, h = 150 * scale, 92 * scale
    return f'''<div class="label" style="left:{cx - w / 2}px;top:{cy - h / 2}px;width:{w}px;height:{h}px;transform:rotate(18deg);background:{GOLD};border:{4 * scale:.0f}px solid {INK};border-radius:{6 * scale:.0f}px;padding-top:{10 * scale:.0f}px">
      <div style="font-size:{22 * scale:.0f}px;letter-spacing:{4 * scale:.0f}px">THE</div><div style="font-size:{46 * scale:.0f}px">SYSTEM<span style="font-size:{18 * scale:.0f}px;vertical-align:top">™</span></div></div>'''


# ---------- scenes ----------
def scene_hero(r):
    W, H = 1000, 1100
    s = 1.0
    wx, wy = 130, 120
    body = f'''<svg class="abs" style="inset:0" width="{W}" height="{H}">{burst(520, 470, 450, 24, GOLD)}</svg>
      {flake(140, 170, 44)}{flake(880, 820, 36, INK, rot=12)}{flake(860, 190, 28, INK, rot=20)}
      {will('pointing', wx, wy, 1000 * s)}{binder_label(wx, wy, s)}
      <div class="stamp" style="left:40px;top:700px;width:190px;height:190px;border-radius:50%;padding-top:42px;transform:rotate(-14deg)"><div style="font-size:26px">COHORT</div><div style="font-size:64px">No. 1</div></div>'''
    return r.render(body, W, H, os.path.join(OUT, 'hero-system.png'), CSS, transparent=True)


def scene_freezer(r):
    W, H = 1000, 1050
    body = f'''<svg class="abs" style="inset:0" width="{W}" height="{H}">{burst(430, 420, 400, 20, ICE)}</svg>
      {flake(120, 140, 40, INK, rot=8)}{flake(780, 120, 30, INK)}
      {will('crossed-smile', 80, 50, 1000)}{chest_freezer(500, 690, 470)}'''
    return r.render(body, W, H, os.path.join(OUT, 'will-freezer.png'), CSS, transparent=True)


def scene_merch(r):
    W, H = 1300, 950
    table_y = 560
    body = f'''<svg class="abs" style="inset:0" width="{W}" height="{H}">{burst(640, 380, 470, 26, GOLD)}</svg>
      {tee(60, 80, 250, -6)}{tee(990, 70, 230, 7, ('35 SHIRTS', 'WAS A GOOD NIGHT'))}
      {will('standing-smile', 440, 20, 900)}
      <svg class="abs" style="left:90px;top:{table_y}px" width="1120" height="380"><rect x="0" y="0" width="1120" height="36" rx="6" fill="{PAPER}" stroke="{INK}" stroke-width="5"/>
        <path d="M14 36 H1106 V380 H14 Z" fill="{INK}"/><rect x="380" y="90" width="360" height="110" rx="6" fill="{RED}" stroke="{PAPER}" stroke-width="4"/>
        <text x="560" y="176" text-anchor="middle" font-family="Anton" font-size="84" fill="{PAPER}" letter-spacing="6">MERCH</text>
        <text x="560" y="270" text-anchor="middle" font-family="Permanent Marker" font-size="40" fill="{GOLD}">now with protein</text></svg>
      {cooler(140, table_y - 200, 290)}{cooler(860, table_y - 182, 270, rot=3)}
      {chicken_box(470, table_y - 64, 220, -2)}{chicken_box(560, table_y - 118, 210, 4)}
      {guitar(1050, 330, 540, 10)}'''
    return r.render(body, W, H, os.path.join(OUT, 'merch-table.png'), CSS, transparent=True)


def scene_mastermind(r):
    W, H = 1000, 1000
    body = f'''<svg class="abs" style="inset:0" width="{W}" height="{H}">{burst(500, 430, 430, 22, ICE)}</svg>
      {flake(130, 150, 46, INK, rot=10)}{flake(860, 210, 34, INK)}{flake(840, 640, 26, PAPER)}
      {will('seated-steeple', 160, 30, 870)}
      <svg class="abs" style="left:40px;top:780px;overflow:visible" width="920" height="150"><path d="M0 30 H920 L890 75 L920 120 H0 L30 75 Z" fill="{INK}"/><rect x="60" y="12" width="800" height="126" fill="{RED}" stroke="{INK}" stroke-width="6"/>
        <text x="460" y="100" text-anchor="middle" font-family="Anton" font-size="68" fill="{PAPER}" letter-spacing="2">FREEZER BURN MASTERMIND</text></svg>'''
    return r.render(body, W, H, os.path.join(OUT, 'mastermind.png'), CSS, transparent=True)


def scene_404(r):
    W, H = 900, 1000
    body = f'''<svg class="abs" style="inset:0" width="{W}" height="{H}">{burst(450, 420, 400, 18, FILLET)}</svg>
      {will('crossed-serious', 170, 30, 960)}
      <div class="stamp" style="left:420px;top:560px;width:420px;padding:16px 10px 10px;transform:rotate(-10deg);font-size:92px">THAWED</div>'''
    return r.render(body, W, H, os.path.join(OUT, 'will-404.png'), CSS, transparent=True)


# ---------- social cards 1200x630 ----------
OG_CARDS = [
    ('home', ICE, 'pointing', 'Your merch table is leaving money in the cooler.', 'The Cold Chain Method™ for touring musicians'),
    ('the-system', GOLD, 'pointing', 'Three packages. One freezer.', '$297 · $997 · $4,997 — by application only'),
    ('about', ICE, 'crossed-smile', '100+ Panic shows. One cold chain.', 'Meet Will Finney, founder of ArtIsFinishing'),
    ('the-dream', FILLET, 'standing-smile', '35 shirts was a good night.', 'Now we count pounds.'),
    ('apply', GOLD, 'seated-steeple', 'Cohort 1 is forming. Apply before it thaws.', 'Applications reviewed by Will, personally'),
    ('faq', ICE, 'crossed-serious', 'Is this a joke? Is 35 shirts a joke?', 'Frequently asked questions'),
]


def og_card(r, slug, bg, pose, head, sub):
    W, H = 1200, 630
    label = binder_label(690, 40, .66) if pose == 'pointing' else ''
    body = f'''{rays(W, H, 930, 330, bg, PAPER if bg != GOLD else '#FFD34D')}<div class="halftone"></div>
      <div class="abs" style="left:0;top:0;width:640px;height:100%;background:{INK}"></div>
      <div class="abs" style="left:56px;top:54px;width:330px;color:{PAPER}">{svg('logo-a-lockup.svg').replace('<svg ', '<svg style="width:330px;height:auto" ')}</div>
      <div class="abs anton" style="left:56px;top:180px;width:540px;color:{PAPER};font-size:{88 if len(head) < 36 else 76}px;line-height:1">{head}</div>
      <div class="abs sans" style="left:58px;bottom:56px;width:540px;color:{GOLD};font-size:28px;font-weight:600">{sub}</div>
      {will(pose, 690 if pose == 'pointing' else 780, 40, 660)}{label}'''
    out = os.path.join(OUT, f'og-{slug}.png')
    r.render(body, W, H, out, CSS + f'.will{{height:660px}}')
    return out


def export_web(path, name, widths, folder=IMG):
    im = Image.open(path)
    os.makedirs(folder, exist_ok=True)
    for w in widths:
        h = round(im.height * w / im.width)
        v = im.resize((w, h), Image.LANCZOS)
        v.save(os.path.join(folder, f'{name}-{w}.webp'), quality=84, method=6)
        if v.mode == 'RGBA':
            v.save(os.path.join(folder, f'{name}-{w}.png'))
        else:
            v.convert('RGB').save(os.path.join(folder, f'{name}-{w}.jpg'), quality=86)


def export_legacy():
    for f, name in [('boxes-in-freezer-3.jpg', 'boxes-freezer'), ('female-chicken-r-oo.jpg', 'festival-box'), ('festival-mood-1.jpg', 'festival-crowd'), ('boxes-in-freezer-2.jpg', 'boxes-stack')]:
        im = Image.open(os.path.join(ROOT, 'design', 'src', f)).convert('RGB')
        for w in (480, 784):
            v = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
            v.save(os.path.join(IMG, f'{name}-{w}.webp'), quality=82, method=6)
            v.save(os.path.join(IMG, f'{name}-{w}.jpg'), quality=84)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    with Renderer() as r:
        export_web(scene_hero(r), 'hero-system', [560, 900])
        export_web(scene_freezer(r), 'will-freezer', [520, 900])
        export_web(scene_merch(r), 'merch-table', [700, 1200])
        export_web(scene_mastermind(r), 'mastermind', [520, 900])
        export_web(scene_404(r), 'will-404', [480, 800])
        for c in OG_CARDS:
            p = og_card(r, *c)
            Image.open(p).convert('RGB').save(os.path.join(OG, f'{c[0]}.jpg'), quality=86)
        # favicon / touch icon from logo A mark
        r.render(svg('logo-a-mark.svg').replace('<svg ', '<svg style="width:512px;height:512px" '), 512, 512, os.path.join(OUT, 'icon-512.png'), transparent=True)
    Image.open(os.path.join(OUT, 'icon-512.png')).resize((180, 180), Image.LANCZOS).save(os.path.join(ROOT, 'public', 'apple-touch-icon.png'))
    export_legacy()
    print('done')
