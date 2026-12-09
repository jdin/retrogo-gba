# Converts m6x11plus (Daniel Linssen) to a retro-go rg_font_t C file.
# usage: python3 -I make_font.py m6x11plus.ttf m6x11.ttf out.c preview.png
import sys
from PIL import Image, ImageDraw, ImageFont

plus_path, base_path, out_c, out_png = sys.argv[1:5]
SIZE, HEIGHT = 18, 18
plus = ImageFont.truetype(plus_path, SIZE)
base = ImageFont.truetype(base_path, 16)   # same pixel grid, caps 4 rows higher
CHARS = list(range(32, 127)) + list(range(160, 256))

def render(font, c, dy=0):
    im = Image.new('1', (48, 28), 0)
    d = ImageDraw.Draw(im); d.fontmode = '1'
    d.text((8, 0), c, font=font, fill=1)
    bb = im.getbbox()
    if not bb:
        return None
    rows = [''.join('#' if im.getpixel((x, y)) else '.' for x in range(bb[0], bb[2])) for y in range(bb[1], bb[3])]
    return dict(x=bb[0] - 8, y=bb[1] + dy, rows=rows, adv=round(font.getlength(c)))

notdef = render(plus, '')
def is_notdef(g):
    return g and g['rows'] == notdef['rows'] and g['y'] == notdef['y']

# Glyphs m6x11plus lacks: borrow from m6x11 (shifted to the plus baseline) or draw here.
BORROW = '`²³´µ¹'
HAND = {
    0xAF: (4, 7, ['#####']),
    0xB7: (9, 4, ['##', '##']),
    0xB8: (15, 4, ['.#', '..#', '##.']),
    0xBC: (4, 9, ['.#....#.', '##...#..', '.#..#....', '.#.#.#.#', '..#..###', '.#.....#', '#......#']),
    0xBD: (4, 9, ['.#....#.', '##...#..', '.#..#....', '.#.#.##.', '..#.#..#', '.#....#.', '#....####']),
    0xBE: (4, 9, ['##.....#', '..#...#.', '.#...#...', '..#.#..#', '##.#.###', '..#....#', '.#.....#']),
    0xD0: (4, 8, ['.#####.', '.######', '.##..##', '.##..##', '.##..##', '####.##', '####.##', '.##..##', '.##..##', '.######', '.#####.']),
    0xF0: (4, 8, ['..##.#.', '...##..', '..#.##.', '..#####', '.######', '.##..##', '.##..##', '.##..##', '.##..##', '.######', '..####.']),
}

glyphs = []
for code in CHARS:
    c = chr(code)
    if code in (0x20, 0xA0):
        glyphs.append(dict(code=code, x=0, y=0, rows=[], adv=round(plus.getlength(' '))))
        continue
    if code == 0xAD:
        g = render(plus, '-')
    elif code in HAND:
        y, adv, rows = HAND[code]
        w = max(len(r) for r in rows)
        rows = [r.ljust(w, '.') for r in rows]
        lead = min(len(r) - len(r.lstrip('.')) for r in rows)
        g = dict(x=lead, y=y, rows=[r[lead:] for r in rows], adv=adv)
    elif c in BORROW:
        g = render(base, c, dy=4)
    else:
        g = render(plus, c)
        assert g, hex(code)
    g['code'] = code
    glyphs.append(g)

def pack(g):
    bits = ''.join(r.replace('#', '1').replace('.', '0') for r in g['rows'])
    bits += '0' * (-len(bits) % 8)
    return [int(bits[i:i + 8], 2) for i in range(0, len(bits), 8)]

out = []
for g in glyphs:
    w = len(g['rows'][0]) if g['rows'] else 0
    h = len(g['rows'])
    assert g['x'] >= 0 and g['y'] + h <= HEIGHT and g['x'] + w < 32, (hex(g['code']), g)
    out.append(([g['code'] & 0xFF, g['code'] >> 8, g['y'], w, h, g['x'], g['adv']], pack(g) if w else []))

mem = sum(len(h) + len(b) + 1 for h, b in out)
src = ['#include "../rg_gui.h"', '',
       '// m6x11plus by Daniel Linssen (https://managore.itch.io/m6x11), free to use with attribution.',
       '// Converted to a 1-bit bitmap font for the "pixelpop" theme. Glyphs m6x11plus lacks',
       '// (` ² ³ ´ µ ¹) come from m6x11; ¯ · ¸ ¼ ½ ¾ Ð ð were drawn to match.', '',
       f'// Pixel Size     : {HEIGHT}',
       f'// Memory usage   : {mem} bytes',
       f'// Characters     : {len(out)} (32-126, 160-255)', '',
       'const rg_font_t font_m6x11plus18 = {',
       '    .name = "m6x11plus 18",', '    .type = 1,', '    .width = 0,',
       f'    .height = {HEIGHT},', f'    .chars = {len(out)},', '    .data = {']
for (hdr, bm), g in zip(out, glyphs):
    ch = chr(g['code']) if g['code'] not in (0xA0, 0xAD) else ' '
    src.append(f"        /* U+{g['code']:04X} '{ch}' */")
    src.append('        ' + ', '.join(f'0x{b:02X}' for b in hdr + bm) + ',')
src += ['', '        // Terminator', '        0x00, 0x00,', '    },', '};', '']
open(out_c, 'w', encoding='utf-8').write('\n'.join(src))

# Round-trip check: decode the byte stream the way rg_gui.c get_glyph() does and draw a specimen.
stream = [b for hdr, bm in out for b in hdr + bm] + [0, 0]
def decode(c):
    p = 0
    while stream[p] | stream[p + 1] << 8:
        code = stream[p] | stream[p + 1] << 8
        y, w, h, x, adv = stream[p + 2:p + 7]
        nb = ((w * h - 1) // 8 + 1) if w else 0
        if code == c:
            rows = [0] * HEIGHT
            data = stream[p + 7:p + 7 + nb]
            for i in range(w * h):
                if data[i // 8] & (0x80 >> (i % 8)):
                    rows[y + i // w] |= 1 << (x + i % w)
            return rows, max(w, adv)
        p += 7 + nb
    return None, 0

text = ['Super Mario Advance 4 (USA).gba', 'Metroid - Zero Mission [!]',
        'Élan Ça déjà über Größe ÅÆØ ñ ¿¡ «» ©',
        '` ¯ ² ³ ´ µ · ¸ ¹ ¼ ½ ¾ Ð ð º ª ± ¶ ×÷',
        ''.join(map(chr, range(33, 80))), ''.join(map(chr, range(80, 127))),
        ''.join(map(chr, range(161, 208))), ''.join(map(chr, range(208, 256)))]
img = Image.new('RGB', (440, len(text) * 20 + 4), (29, 26, 47))
for li, line in enumerate(text):
    x = 4
    for ch in line:
        rows, adv = decode(ord(ch))
        assert rows is not None, ch
        for yy, r in enumerate(rows):
            for b in range(32):
                if r >> b & 1:
                    img.putpixel((x + b, 4 + li * 20 + yy), (255, 241, 214))
        x += adv
img.resize((img.width * 3, img.height * 3), Image.NEAREST).save(out_png)
print('glyphs', len(out), 'bytes', mem)
