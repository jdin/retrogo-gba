# Renders icons/<tab>.py logos as a contact sheet: 1x and 4x, on the accent band and on paper.
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'icons'))
from common import *
from tabs import TABS

names = sys.argv[2:] or [t['name'] for t in TABS]
acc = {t['name']: t['accent'] for t in TABS}
Z = 4
cell_w, cell_h = 46 * Z + 46 * 2 + 30, 50 * Z + 24
sheet = Image.new('RGB', (cell_w * min(4, len(names)), cell_h * ((len(names) + 3) // 4)), (60, 60, 60))
font = RgFont()
for i, n in enumerate(names):
    icon = importlib.import_module(n).draw()
    assert icon.size == (46, 50), (n, icon.size)
    logo = flatten(icon)
    x0, y0 = (i % 4) * cell_w, (i // 4) * cell_h
    for k, bg in enumerate((acc[n], PAPER)):
        tile = Image.new('RGB', (46, 50), bg)
        tile.paste(logo, (0, 0), icon.getchannel('A').point(lambda v: 255 if v > 127 else 0))
        sheet.paste(tile.resize((46 * Z, 50 * Z), Image.NEAREST) if k == 0 else tile, (x0 + 4 + (0 if k == 0 else 46 * Z + 8), y0 + 4))
        if k == 1:
            t2 = Image.new('RGB', (46, 50), acc[n]); t2.paste(logo, (0, 0), icon.getchannel('A').point(lambda v: 255 if v > 127 else 0))
            sheet.paste(t2, (x0 + 4 + 46 * Z + 8, y0 + 4 + 56))
    font.draw(sheet, (x0 + 4, y0 + 50 * Z + 4), n, (255, 255, 255))
sheet.save(sys.argv[1])
