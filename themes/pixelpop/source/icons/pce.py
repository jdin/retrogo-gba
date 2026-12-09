# Tiny square white console seen from above, a game card sliding into its front slot.
from common import *

def draw():
    im = new_canvas()
    d = ImageDraw.Draw(im)
    # body: top face + grey front face
    d.rounded_rectangle([5, 5, 40, 35], radius=2, fill=WHITE)
    d.rectangle([5, 30, 40, 35], fill=light(GREY, 0.3))
    d.line([5, 30, 40, 30], fill=GREY)
    d.line([39, 7, 39, 29], fill=light(GREY, 0.6))        # right side shading
    # orange / grey stripe across the top
    d.rectangle([5, 18, 40, 20], fill=ORANGE)
    d.line([5, 21, 40, 21], fill=GREY)
    # ventilation slots (two short rows)
    for x in range(9, 36, 3):
        d.line([x, 8, x, 10], fill=INK)
        d.line([x, 13, x, 15], fill=INK)
    # power switch + LED
    d.rectangle([32, 24, 36, 26], fill=INK)
    d.rectangle([33, 25, 34, 25], fill=TOMATO)
    d.point((9, 25), fill=LIME)
    # controller port on the front face
    d.rectangle([35, 32, 37, 33], fill=INK)
    # card slot on the front face
    d.rectangle([12, 32, 31, 33], fill=INK)
    # game card sliding into the slot
    d.rectangle([14, 34, 29, 43], fill=SKY)
    d.line([14, 34, 29, 34], fill=dark(SKY, 0.3))         # shadow under the slot
    d.rectangle([16, 36, 27, 41], fill=WHITE)             # label
    d.rectangle([17, 37, 21, 40], fill=TOMATO)            # label art
    d.point((18, 38), fill=SUN)
    d.line([23, 37, 26, 37], fill=GREY)
    d.line([23, 39, 25, 39], fill=GREY)
    return comic_outline(im)
