# 80s home computer: dark keyboard wedge with tiny keys and a coloured cartridge in the top slot.
from common import *

def draw():
    im = new_canvas()
    d = ImageDraw.Draw(im)
    BODY = dark(GREY, 0.55)
    KEY = light(GREY, 0.35)
    # cartridge sticking up from the slot
    d.rectangle([14, 6, 29, 17], fill=TOMATO)
    d.rectangle([16, 8, 27, 13], fill=WHITE)              # label
    d.rectangle([17, 9, 20, 12], fill=SKY)
    d.line([22, 9, 26, 9], fill=GREY); d.line([22, 11, 25, 11], fill=GREY)
    d.line([15, 15, 28, 15], fill=dark(TOMATO, 0.25))
    # wedge body: sloped top + front face
    d.polygon([(6, 16), (39, 16), (42, 36), (3, 36)], fill=BODY)
    d.rectangle([3, 37, 42, 41], fill=dark(BODY, 0.35))
    d.line([7, 17, 38, 17], fill=light(BODY, 0.25))       # back edge highlight
    # cartridge slot
    d.rectangle([13, 18, 30, 18], fill=INK)
    # function keys row (coloured)
    cols = [TOMATO, SUN, LIME, SKY, GRAPE]
    for i, c in enumerate(cols):
        x = 8 + i * 4
        d.rectangle([x, 20, x + 2, 21], fill=c)
    d.rectangle([30, 20, 32, 21], fill=KEY); d.rectangle([34, 20, 36, 21], fill=KEY)
    # key rows
    for r, (x0, x1) in enumerate([(7, 38), (8, 39), (6, 39), (7, 40)]):
        y = 23 + r * 3
        for x in range(x0, x1 - 1, 3):
            d.rectangle([x, y, x + 1, y + 1], fill=KEY)
    d.rectangle([36, 26, 37, 30], fill=SUN)              # big return key
    # space bar + arrow cluster
    d.rectangle([12, 35, 30, 35], fill=KEY)
    d.rectangle([12, 34, 30, 34], fill=KEY)
    # power LED on front
    d.point((38, 39), fill=LIME)
    return comic_outline(im)
