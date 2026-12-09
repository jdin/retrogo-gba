# Boxy 8-bit controller: grey shell, dark face plate, d-pad left, start/select pills, two red buttons right, cord on top.
from common import *

def draw():
    im = new_canvas()
    d = ImageDraw.Draw(im)
    shell = light(GREY, 0.55)
    face = dark(GREY, 0.6)
    # cord curling out of the top
    cord = dark(GREY, 0.3)
    d.line([22, 14, 22, 10], fill=cord)
    d.line([23, 9, 25, 8, 27, 8, 28, 7, 28, 5], fill=cord)
    # shell
    d.rounded_rectangle([3, 15, 42, 34], radius=2, fill=shell)
    d.line([4, 34, 41, 34], fill=dark(shell, 0.25))     # bottom edge shading
    d.line([5, 16, 40, 16], fill=WHITE)                 # top highlight
    # dark face plate
    d.rectangle([5, 18, 40, 32], fill=face)
    # d-pad (raised cross)
    d.rectangle([7, 23, 15, 26], fill=INK)
    d.rectangle([10, 20, 12, 29], fill=INK)
    d.point((11, 21), fill=GREY)
    # centre grey stripes with start/select pills
    d.rectangle([17, 20, 25, 21], fill=shell)
    d.rectangle([17, 24, 25, 28], fill=shell)
    d.rectangle([17, 30, 25, 30], fill=shell)
    d.rectangle([18, 26, 20, 27], fill=INK)
    d.rectangle([22, 26, 24, 27], fill=INK)
    d.rectangle([18, 24, 20, 24], fill=TOMATO)          # red label strips (no text)
    d.rectangle([22, 24, 24, 24], fill=TOMATO)
    # B / A buttons in light square wells
    for x in (27, 34):
        d.rectangle([x, 21, x + 6, 27], fill=shell)
        d.ellipse([x + 1, 22, x + 5, 26], fill=TOMATO)
        d.point((x + 2, 23), fill=light(TOMATO))
        d.line([x + 2, 26, x + 4, 26], fill=dark(TOMATO))
    return comic_outline(im)
