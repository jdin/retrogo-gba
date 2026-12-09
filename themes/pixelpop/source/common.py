# Shared palette, font and drawing helpers for the "pixelpop" retro-go theme.
import os, re, sys
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_C = os.environ.get('PP_FONT_C', os.path.join(HERE, '..', '..', '..', 'components', 'retro-go', 'fonts', 'm6x11plus18.c'))

# Comic palette (RGB888; the device stores RGB565)
INK    = (29, 26, 47)
PAPER  = (255, 241, 214)
WHITE  = (255, 253, 247)
TOMATO = (242, 84, 91)
SUN    = (255, 201, 60)
TEAL   = (46, 196, 182)
SKY    = (77, 157, 224)
PINK   = (255, 143, 171)
ORANGE = (255, 159, 28)
GRAPE  = (155, 93, 229)
LIME   = (138, 201, 38)
GREY   = (168, 154, 140)
MAGENTA = (255, 0, 255)   # retro-go transparency key (RGB565 0xF81F)

def mix(a, b, t):
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))

def dark(c, t=0.35):
    return mix(c, INK, t)

def light(c, t=0.5):
    return mix(c, WHITE, t)

def to565(c):
    return ((c[0] >> 3) << 11) | ((c[1] >> 2) << 5) | (c[2] >> 3)

def from565(v):
    r, g, b = (v >> 11) & 31, (v >> 5) & 63, v & 31
    return (r << 3 | r >> 2, g << 2 | g >> 4, b << 3 | b >> 2)

def quantize(im):
    """Round an RGB image through RGB565 like the device does."""
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            px[x, y] = from565(to565(px[x, y][:3]))
    return im

# ---------------------------------------------------------------- bitmap font
class RgFont:
    """Reads a retro-go rg_font_t C file and draws text exactly like rg_gui_draw_text()."""
    def __init__(self, path=FONT_C):
        src = open(path, encoding='utf-8').read()
        self.height = int(re.search(r'\.height\s*=\s*(\d+)', src).group(1))
        body = src[src.index('.data = {'):]
        body = re.sub(r'/\*.*?\*/', '', body)
        body = re.sub(r'//[^\n]*', '', body)
        data = [int(h, 16) for h in re.findall(r'0x([0-9A-Fa-f]{2})', body)]
        self.glyphs = {}
        p = 0
        while data[p] | data[p + 1] << 8:
            code = data[p] | data[p + 1] << 8
            y, w, h, x, adv = data[p + 2:p + 7]
            nb = ((w * h - 1) // 8 + 1) if w else 0
            bits = data[p + 7:p + 7 + nb]
            pix = [(x + i % w, y + i // w) for i in range(w * h) if bits[i // 8] & (0x80 >> (i % 8))]
            self.glyphs[code] = (pix, max(w, adv))
            p += 7 + nb

    def width(self, text, scale=1):
        return sum(self.glyphs.get(ord(c), ([], 0))[1] for c in text) * scale

    def draw(self, im, xy, text, color, scale=1):
        x0, y0 = xy
        d = ImageDraw.Draw(im)
        for c in text:
            pix, adv = self.glyphs.get(ord(c), ([], 0))
            for (px, py) in pix:
                d.rectangle([x0 + px * scale, y0 + py * scale,
                             x0 + px * scale + scale - 1, y0 + py * scale + scale - 1], fill=color)
            x0 += adv * scale
        return x0

# ---------------------------------------------------------------- icon helpers
def new_canvas(w=46, h=50):
    return Image.new('RGBA', (w, h), (0, 0, 0, 0))

def solid(im):
    """Set of opaque pixel coordinates."""
    a = im.getchannel('A').load()
    return {(x, y) for y in range(im.height) for x in range(im.width) if a[x, y] > 127}

def comic_outline(im, color=INK, shadow=(2, 2), shadow_color=INK):
    """Adds a 1px ink outline around the silhouette and a hard offset drop shadow."""
    filled = solid(im)
    out = Image.new('RGBA', im.size, (0, 0, 0, 0))
    od = out.load()
    edge = set()
    for (x, y) in filled:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            q = (x + dx, y + dy)
            if q not in filled and 0 <= q[0] < im.width and 0 <= q[1] < im.height:
                edge.add(q)
    body = filled | edge
    if shadow:
        for (x, y) in body:
            q = (x + shadow[0], y + shadow[1])
            if q not in body and 0 <= q[0] < im.width and 0 <= q[1] < im.height:
                od[q] = shadow_color + (255,)
    for q in edge:
        od[q] = color + (255,)
    src = im.load()
    for q in filled:
        od[q] = src[q][:3] + (255,)
    return out

def flatten(im, bg=MAGENTA):
    """RGBA -> RGB with retro-go's magenta transparency, no partial alpha."""
    out = Image.new('RGB', im.size, bg)
    a = im.getchannel('A').point(lambda v: 255 if v > 127 else 0)
    out.paste(im.convert('RGB'), (0, 0), a)
    return out
