# 16-bit dog-bone controller: grey pill body, d-pad left, four-colour button diamond right, shoulder buttons.
from common import *

def draw():
    im = new_canvas()
    d = ImageDraw.Draw(im)
    body = light(GREY, 0.6)
    well = mix(body, GREY, 0.6)
    # shoulder buttons
    d.rounded_rectangle([6, 12, 15, 16], radius=1, fill=dark(GREY, 0.15))
    d.rounded_rectangle([30, 12, 39, 16], radius=1, fill=dark(GREY, 0.15))
    # bone body: two round lobes joined by a narrower waist
    d.ellipse([3, 14, 22, 34], fill=body)
    d.ellipse([23, 14, 42, 34], fill=body)
    d.rectangle([12, 16, 33, 30], fill=body)
    d.line([16, 30, 29, 30], fill=dark(body, 0.25))     # waist shading
    d.line([7, 17, 10, 16], fill=WHITE)                 # highlight
    # d-pad in a shallow well
    d.ellipse([6, 18, 18, 30], fill=well)
    d.rectangle([8, 23, 16, 25], fill=INK)
    d.rectangle([11, 20, 13, 28], fill=INK)
    # start / select slanted pills
    d.line([19, 26, 21, 24], fill=INK)
    d.line([24, 26, 26, 24], fill=INK)
    # button well + four-colour diamond (X top, A right, B bottom, Y left)
    d.ellipse([26, 17, 40, 31], fill=well)
    for (cx, cy, c) in ((33, 19, SKY), (37, 24, TOMATO), (33, 28, SUN), (29, 24, LIME)):
        d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=c)
        d.point((cx - 1, cy - 1), fill=light(c))
    return comic_outline(im)
