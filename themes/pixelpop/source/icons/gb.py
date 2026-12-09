# Classic vertical brick handheld: off-white body, green screen in a dark bezel, d-pad, two tomato buttons, speaker slits.
from common import *

def draw():
    im = new_canvas()
    d = ImageDraw.Draw(im)
    body = light(GREY, 0.55)
    # body: square corners except a big rounded bottom-right
    d.rounded_rectangle([11, 5, 34, 42], radius=7, fill=body)
    d.rectangle([11, 5, 34, 20], fill=body)
    d.rectangle([11, 5, 20, 42], fill=body)
    d.line([12, 7, 33, 7], fill=dark(body, 0.15))        # top ridge
    d.line([12, 41, 28, 41], fill=dark(body, 0.2))       # bottom edge shading
    d.line([12, 9, 12, 38], fill=light(body, 0.6))       # left highlight
    # screen bezel (rounded bottom-right like the real one)
    d.rounded_rectangle([14, 9, 31, 23], radius=3, fill=dark(GREY, 0.45))
    d.rectangle([14, 9, 31, 18], fill=dark(GREY, 0.45))
    d.rectangle([14, 9, 25, 23], fill=dark(GREY, 0.45))
    d.point((15, 13), fill=TOMATO)                       # power LED
    # 4-shade green screen
    g0, g1, g2, g3 = mix(LIME, PAPER, 0.45), LIME, dark(LIME, 0.4), dark(LIME, 0.7)
    d.rectangle([17, 11, 28, 21], fill=g0)
    d.rectangle([17, 19, 28, 21], fill=g1)               # ground
    d.rectangle([20, 16, 22, 18], fill=g3)               # little block hero
    d.point((21, 15), fill=g3)
    d.rectangle([25, 13, 26, 14], fill=g2)               # floating block
    # d-pad
    d.rectangle([13, 30, 19, 32], fill=INK)
    d.rectangle([15, 28, 17, 34], fill=INK)
    # A / B buttons (diagonal)
    d.ellipse([24, 30, 27, 33], fill=TOMATO)
    d.ellipse([29, 27, 32, 30], fill=TOMATO)
    d.point((25, 31), fill=light(TOMATO)); d.point((30, 28), fill=light(TOMATO))
    # start / select pills
    d.line([18, 37, 19, 36], fill=dark(GREY, 0.3))
    d.line([21, 37, 22, 36], fill=dark(GREY, 0.3))
    # speaker slits
    for i in range(3):
        d.line([25 + 3 * i, 40, 28 + 3 * i, 37], fill=dark(GREY, 0.3))
    return comic_outline(im)
