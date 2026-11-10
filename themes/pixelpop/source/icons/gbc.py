# Compact colour handheld: translucent teal body, colourful sun-and-hill screen, d-pad left, two buttons right.
from common import *

def draw():
    im = new_canvas()
    d = ImageDraw.Draw(im)
    body = TEAL
    # shorter, narrower body than gb: square-ish top, round bottom
    d.rounded_rectangle([12, 8, 33, 40], radius=7, fill=body)
    d.rounded_rectangle([12, 8, 33, 24], radius=2, fill=body)
    d.line([13, 10, 13, 34], fill=light(TEAL, 0.5))      # translucent sheen
    d.line([14, 10, 16, 10], fill=light(TEAL, 0.5))
    d.line([17, 39, 28, 39], fill=dark(TEAL, 0.3))       # bottom shading
    # bezel with curved bottom edge
    d.rectangle([14, 10, 31, 19], fill=INK)
    d.rounded_rectangle([14, 14, 31, 23], radius=4, fill=INK)
    d.point((15, 13), fill=TOMATO)                       # power LED
    # colourful mini scene
    d.rectangle([17, 12, 28, 20], fill=light(SKY, 0.45))
    d.ellipse([24, 13, 27, 16], fill=SUN)                # sun
    d.rectangle([17, 19, 28, 20], fill=LIME)             # hill
    d.rectangle([18, 18, 24, 18], fill=LIME)
    d.rectangle([19, 17, 22, 17], fill=LIME)
    d.point((26, 18), fill=dark(LIME, 0.2)); d.rectangle([25, 19, 28, 19], fill=dark(LIME, 0.2))
    # d-pad
    d.rectangle([14, 29, 20, 31], fill=INK)
    d.rectangle([16, 27, 18, 33], fill=INK)
    # buttons
    d.ellipse([24, 29, 27, 32], fill=GRAPE)
    d.ellipse([28, 26, 31, 29], fill=GRAPE)
    d.point((25, 30), fill=light(GRAPE)); d.point((29, 27), fill=light(GRAPE))
    # start / select
    d.line([19, 36, 20, 36], fill=dark(TEAL, 0.45))
    d.line([23, 36, 24, 36], fill=dark(TEAL, 0.45))
    # speaker dots
    for (x, y) in ((28, 35), (30, 35), (29, 37), (27, 37)):
        d.point((x, y), fill=dark(TEAL, 0.45))
    return comic_outline(im)
