# Generates the "pixelpop" retro-go theme and mock launcher screenshots.
# usage: python3 -I gen.py <theme_out_dir> <mock_out_dir>
import importlib, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'icons'))
from common import *
from tabs import TABS

OUT, MOCK = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True); os.makedirs(MOCK, exist_ok=True)
W, H = 320, 240
HEADER_HEIGHT, LOGO_WIDTH = 50, 46
BAND = 52          # accent band height; the ink rule sits right under it
font = RgFont()

# ---------------------------------------------------------------- backgrounds
DOTS = {1: [(0, 0)],
        2: [(0, 0), (1, 0), (0, 1), (1, 1)],
        3: [(0, -1), (-1, 0), (0, 0), (1, 0), (0, 1)],
        4: [(x, y) for x in (-1, 0, 1) for y in (-1, 0, 1)]}

def halftone(im, box, color, size_at, step=6):
    px = im.load()
    x0, y0, x1, y1 = box
    for j, y in enumerate(range(y0, y1, step)):
        for x in range(x0 + (step // 2 if j % 2 else 0), x1, step):
            s = size_at(x, y)
            for dx, dy in DOTS.get(s, []):
                if x0 <= x + dx < x1 and y0 <= y + dy < y1:
                    px[x + dx, y + dy] = color

def background(accent):
    im = Image.new('RGB', (W, H), PAPER)
    d = ImageDraw.Draw(im)
    # Ben-Day dots on the paper, growing towards the bottom-right corner
    def paper_dots(x, y):
        t = (x / W) * 0.55 + ((y - BAND) / (H - BAND)) * 0.45
        return 0 if t < 0.30 else 1 if t < 0.52 else 2 if t < 0.72 else 3 if t < 0.88 else 4
    halftone(im, (0, BAND + 2, W, H), mix(accent, PAPER, 0.72), paper_dots)
    # accent title band with its own fine dot texture fading to the right
    d.rectangle([0, 0, W - 1, BAND - 1], fill=accent)
    # band texture: dots grow to the right; kept above the status line (y >= 34) so it stays readable
    def band_dots(x, y):
        if y > 30:
            return 0
        t = x / W - (y / 30) * 0.25
        return 0 if t < 0.25 else 1 if t < 0.5 else 2 if t < 0.72 else 3
    halftone(im, (0, 0, W, BAND), light(accent, 0.25), band_dots, step=5)
    # a burst of pale speed lines behind the carousel header (centred at y=120)
    rays = Image.new('L', (W, H), 0)
    rd = ImageDraw.Draw(rays)
    import math
    cx, cy = 23, 120
    for k in range(0, 360, 12):
        a0, a1 = math.radians(k), math.radians(k + 5)
        rd.polygon([(cx, cy), (cx + 600 * math.cos(a0), cy + 600 * math.sin(a0)),
                    (cx + 600 * math.cos(a1), cy + 600 * math.sin(a1))], fill=255)
    rp = rays.load(); px = im.load(); ray_col = mix(accent, PAPER, 0.86)
    for y in range(BAND + 2, H):
        for x in range(W):
            if rp[x, y] and px[x, y] == PAPER:
                px[x, y] = ray_col
    d.rectangle([0, BAND, W - 1, BAND + 1], fill=INK)
    return im

# ---------------------------------------------------------------- banners
BANNER_W, BANNER_H = 272, 26

def outlined_text(im, xy, text, fill, scale, shadow=2):
    """Comic lettering: text with a 1px ink outline and a hard ink drop shadow."""
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0))
    font.draw(layer, xy, text, fill + (255,), scale)
    im.alpha_composite(comic_outline(layer, shadow=(shadow, shadow)))

def banner(t):
    im = Image.new('RGBA', (BANNER_W, BANNER_H), (0, 0, 0, 0))
    # 2x label: caps sit on font rows 4..14 -> rows 8..29 at 2x; shift up so the caps start at row 1
    x = 3
    outlined_text(im, (x, 1 - 8), t['label'], WHITE, 2)
    x += font.width(t['label'], 2) + 8
    # subtitle tag: small white plate with ink border and shadow, text baseline aligned with the label
    sub = t['sub']
    tw = font.width(sub)
    plate = [x, 9, x + tw + 6, 9 + 14]
    d = ImageDraw.Draw(im)
    d.rectangle([plate[0] + 2, plate[1] + 2, plate[2] + 2, plate[3] + 2], fill=INK + (255,))
    d.rectangle(plate, fill=INK + (255,))
    d.rectangle([plate[0] + 1, plate[1] + 1, plate[2] - 1, plate[3] - 1], fill=WHITE + (255,))
    font.draw(im, (x + 4, plate[1] - 3), sub, INK + (255,))
    return im

# ---------------------------------------------------------------- theme.json
def hex565(c):
    return '0x%04X' % to565(c)

theme = {
    'description': 'Pixelpop - retro comic theme with the m6x11 pixel font',
    'author': 'pixelpop generator; m6x11 font by Daniel Linssen',
    'website': 'https://managore.itch.io/m6x11',
    'font': 'm6x11plus 18',
    'launcher': {'__comment': 'browse_shade: how much to darken the background behind the list (1 = not at all)',
                 'browse_shade': 1},
    'dialog': {
        'background': hex565(PAPER), 'foreground': hex565(INK), 'border': hex565(INK),
        'header': hex565(TOMATO), 'scrollbar': hex565(TOMATO), 'shadow': hex565(INK),
        'item_standard': hex565(INK), 'item_disabled': hex565(GREY), 'item_message': hex565(dark(SKY, 0.3)),
    },
}
VARIANTS = [  # selected bar bg/fg per "Color theme" option
    ('Sunflower bar', SUN, INK), ('Ink bar', INK, PAPER), ('Tomato bar', TOMATO, WHITE), ('Teal bar', TEAL, INK)]
for i, (name, sbg, sfg) in enumerate(VARIANTS):
    theme['launcher_%d' % (i + 1)] = {
        '__comment': name, 'background': hex565(PAPER), 'foreground': hex565(INK),
        'list_standard_bg': 'transparent', 'list_standard_fg': hex565(INK),
        'list_selected_bg': hex565(sbg), 'list_selected_fg': hex565(sfg)}
with open(os.path.join(OUT, 'theme.json'), 'w') as f:
    json.dump(theme, f, indent=4); f.write('\n')

# ---------------------------------------------------------------- assets
assets = {}
for t in TABS:
    n = t['name']
    bg = quantize(background(t['accent']))
    logo = importlib.import_module(n).draw()
    ban = banner(t)
    bg.save(os.path.join(OUT, f'background_{n}.png'))
    quantize(flatten(logo)).save(os.path.join(OUT, f'logo_{n}.png'))
    quantize(flatten(ban)).save(os.path.join(OUT, f'banner_{n}.png'))
    assets[n] = (bg, logo, ban)
# generic fallback background for tabs this theme doesn't know about
quantize(background(SKY)).save(os.path.join(OUT, 'background.png'))

# ---------------------------------------------------------------- launcher simulator
def c565(c):
    return from565(to565(c))

def draw_text(im, x, y, width, text, fg, bg, align='left'):
    """rg_gui_draw_text() with padding 1, no multiline. Returns line height."""
    lh = font.height + 2
    if width == 0:
        width = font.width(text) + 2
    if bg is not None:
        ImageDraw.Draw(im).rectangle([x, y, x + width - 1, y + lh - 1], fill=c565(bg))
    tw = 0
    for ch in text:
        a = font.glyphs.get(ord(ch), ([], 0))[1]
        if tw + a > width - 1: break
        tw += a
    xo = 1 if align == 'left' else (width - (tw + 1)) if align == 'right' else (width - tw) // 2
    shown = ''
    for ch in text:
        if font.width(shown + ch) > width - 1: break
        shown += ch
    font.draw(im, (x + xo, y + 1), shown, c565(fg))
    return lh

def paste_keyed(im, src, xy):
    src = src.convert('RGB') if src.mode != 'RGBA' else flatten(src)
    mask = Image.eval(src.convert('RGB'), lambda v: v).point(lambda v: v)
    px = src.load(); dst = im.load()
    for y in range(src.height):
        for x in range(src.width):
            if px[x, y] != MAGENTA and 0 <= xy[0] + x < W and 0 <= xy[1] + y < H:
                dst[xy[0] + x, xy[1] + y] = c565(px[x, y])

def battery(im):
    d = ImageDraw.Draw(im)
    lh = font.height + 2; ih = max(8, lh - 4); top = max(0, (lh - ih - 1) // 2)
    x = W - 22
    d.rectangle([x, top, x + 17, top + ih - 1], outline=(192, 192, 192))
    d.rectangle([x + 18, top + 2, x + 19, top + ih - 3], outline=(192, 192, 192))
    d.rectangle([x + 1, top + 1, x + 12, top + ih - 2], fill=(34, 139, 34))
    d.rectangle([x + 13, top + 1, x + 16, top + ih - 2], fill=(0, 0, 0))

def header(im, n, offset):
    bg, logo, ban = assets[n]
    paste_keyed(im, logo, (0, offset))
    paste_keyed(im, ban, (LOGO_WIDTH + 1, offset + 8))

def screen_carousel(n):
    im = assets[n][0].copy()
    header(im, n, (H - HEADER_HEIGHT) // 2)
    return im

GAMES = ['Advance Wars (USA)', 'Castlevania - Aria of Sorrow', 'Golden Sun (Europe)', 'Kirby & the Amazing Mirror',
         'Mario Kart Super Circuit', 'Metroid - Zero Mission [!]', 'Minish Cap (Europe) (En,Fr,De)',
         'Pokémon Émeraude (France)', 'Super Mario Advance 4 (USA)', 'Wario Land 4', 'Zelda - Wind Waker']

def screen_list(n, variant=0, cursor=5, status=('Games: 11', 'Overclock')):
    v = theme['launcher_%d' % (variant + 1)]
    get = lambda k: None if v[k] == 'transparent' else from565(int(v[k], 16))
    im = assets[n][0].copy()   # browse_shade 1 -> undimmed
    header(im, n, 0)
    fg = get('foreground')
    draw_text(im, LOGO_WIDTH + 12, HEADER_HEIGHT - 16, W - (LOGO_WIDTH + 12), status[1], fg, None, 'right')
    draw_text(im, LOGO_WIDTH + 12, HEADER_HEIGHT - 16, 0, status[0], fg, None)
    battery(im)
    lh = font.height + 2
    top = HEADER_HEIGHT + 6
    lines = (H - top) // lh
    top += ((H - top) - lines * lh) // 2
    off = cursor - lines // 2
    for i in range(lines):
        idx = off + i
        sel = idx == cursor
        label = GAMES[idx] if 0 <= idx < len(GAMES) else ''
        top += draw_text(im, 0, top, W, label or ' ', get('list_selected_fg') if sel else get('list_standard_fg'),
                         get('list_selected_bg') if sel else get('list_standard_bg'))
    return im

def screen_dialog(n):
    im = screen_list(n)
    dl = theme['dialog']; col = lambda k: from565(int(dl[k], 16))
    opts = [('Brightness', '80%'), ('Volume', '60%'), ('Font type', 'm6x11plus 18'), ('Theme', 'pixelpop'),
            ('Color theme', 'Sunflower bar'), ('Startup app', 'Last used')]
    sep = font.width(': ')
    c1 = max(font.width(a) + 2 for a, _ in opts); c2 = max(font.width(b) + 2 for _, b in opts)
    inner = max(c1 + c2 + sep, font.width('Options') + 2)
    bw = inner + 16 + 12; lh = font.height + 2
    bh = 12 + font.height + 6 + lh * len(opts)
    bx, by = (W - bw) // 2, (H - bh) // 2
    d = ImageDraw.Draw(im)
    d.rectangle([bx + 2, by + bh + 1, bx + bw, by + bh + 3], fill=c565(col('shadow')))
    d.rectangle([bx + bw + 1, by + 2, bx + bw + 3, by + bh + 3], fill=c565(col('shadow')))
    d.rectangle([bx, by, bx + bw - 1, by + bh - 1], fill=c565(col('background')))
    d.rectangle([bx - 1, by - 1, bx + bw, by + bh], outline=c565(col('border')))
    x, y = bx + 6, by + 6
    draw_text(im, x, y, inner + 16, 'Options', col('header'), col('background'), 'center')
    y += font.height + 6
    for i, (a, b) in enumerate(opts):
        hl = i == 2
        fg, bg = (col('background'), col('item_standard')) if hl else (col('item_standard'), col('background'))
        d.rectangle([x, y, x + inner + 15, y + lh - 1], fill=c565(bg))
        draw_text(im, x + 8, y, c1, a, fg, bg)
        draw_text(im, x + 8 + c1, y, sep, ': ', fg, bg)
        draw_text(im, x + 8 + c1 + sep, y, c2, b, fg, bg)
        y += lh
    return im

# preview.png (160x120): title band, four icons, a two-line list sample
pv = Image.new('RGB', (160, 120), PAPER)
halftone(pv, (0, 34, 160, 120), mix(TOMATO, PAPER, 0.72), lambda x, y: 1 if x + y < 170 else 2 if x + y < 220 else 3)
ImageDraw.Draw(pv).rectangle([0, 0, 159, 31], fill=TOMATO)
ImageDraw.Draw(pv).rectangle([0, 32, 159, 33], fill=INK)
lay = Image.new('RGBA', (160, 120), (0, 0, 0, 0))
font.draw(lay, (6, 1 - 8 + 4), 'PIXELPOP', WHITE + (255,), 2)
pv_rgba = pv.convert('RGBA'); pv_rgba.alpha_composite(comic_outline(lay)); pv = pv_rgba.convert('RGB')
for i, n in enumerate(['gba', 'snes', 'nes', 'gb']):
    paste = flatten(assets[n][1])
    px = paste.load()
    for yy in range(50):
        for xx in range(46):
            if px[xx, yy] != MAGENTA and 0 <= 2 + i * 39 + xx - 4 < 160:
                pv.putpixel((2 + i * 39 + xx - 4, 36 + yy - 8), px[xx, yy])
ImageDraw.Draw(pv).rectangle([0, 98, 159, 117], fill=SUN)
font.draw(pv, (4, 99 - 1), 'Metroid - Zero Mission', INK)
quantize(pv).save(os.path.join(OUT, 'preview.png'))

# mocks
for n in [t['name'] for t in TABS]:
    screen_carousel(n).save(os.path.join(MOCK, f'carousel_{n}.png'))
screen_list('gba').save(os.path.join(MOCK, 'list_gba.png'))
for i in range(4):
    screen_list('snes', i).save(os.path.join(MOCK, f'list_snes_v{i + 1}.png'))
screen_dialog('gba').save(os.path.join(MOCK, 'dialog.png'))
print('ok', len(os.listdir(OUT)), 'theme files')
