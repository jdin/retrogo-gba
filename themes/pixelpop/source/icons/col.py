# Early-80s keypad controller: charcoal body, stubby joystick on top, 3x4 silver keypad, orange side buttons.
from common import *

BODY = mix(INK, WHITE, 0.2)

def draw():
    im = new_canvas()
    d = ImageDraw.Draw(im)
    # orange side buttons (drawn first so the body overlaps them)
    d.rounded_rectangle([9, 16, 14, 24], radius=2, fill=ORANGE)
    d.rounded_rectangle([31, 16, 36, 24], radius=2, fill=ORANGE)
    d.line([10, 17, 10, 22], fill=light(ORANGE)); d.line([35, 17, 35, 22], fill=light(ORANGE))
    # body
    d.rounded_rectangle([12, 13, 33, 43], radius=3, fill=BODY)
    d.line([14, 14, 31, 14], fill=light(BODY, 0.3))
    # joystick: disc base, short stick, round knob
    d.ellipse([15, 13, 30, 17], fill=dark(BODY, 0.5))
    d.rectangle([21, 8, 24, 15], fill=INK)
    d.ellipse([18, 4, 27, 10], fill=BODY)
    d.point((20, 5), fill=light(BODY, 0.4)); d.point((19, 6), fill=light(BODY, 0.4))
    # keypad: silver panel with 3x4 keys
    d.rectangle([15, 21, 30, 40], fill=light(GREY, 0.3))
    for r in range(4):
        for c in range(3):
            x, y = 16 + c * 5, 22 + r * 5
            d.rectangle([x, y, x + 3, y + 3], fill=dark(GREY, 0.35))
            d.rectangle([x, y, x + 2, y + 2], fill=light(GREY, 0.75))
    return comic_outline(im)
