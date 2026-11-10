# Round red alarm clock: white face, ink hands, twin bells on top, little feet, ring lines.
from common import *

def draw():
    im = new_canvas()
    d = ImageDraw.Draw(im)
    # feet (behind body)
    d.rectangle([10, 35, 13, 41], fill=dark(TOMATO, 0.3))
    d.rectangle([30, 35, 33, 41], fill=dark(TOMATO, 0.3))
    # bells + hammer knob (behind body)
    d.pieslice([6, 5, 18, 17], 180, 360, fill=SUN)
    d.pieslice([25, 5, 37, 17], 180, 360, fill=SUN)
    d.line([7, 11, 17, 11], fill=dark(SUN, 0.3))
    d.line([26, 11, 36, 11], fill=dark(SUN, 0.3))
    d.rectangle([20, 6, 23, 9], fill=GREY)
    # body
    d.ellipse([8, 10, 35, 37], fill=TOMATO)
    d.arc([8, 10, 35, 37], 30, 150, fill=dark(TOMATO))      # bottom shading
    d.arc([9, 11, 34, 36], 195, 245, fill=light(TOMATO, 0.45))
    # face
    d.ellipse([12, 14, 31, 33], fill=WHITE)
    # ticks
    d.line([21, 16, 22, 16], fill=INK); d.line([21, 31, 22, 31], fill=INK)
    d.line([14, 23, 14, 24], fill=INK); d.line([29, 23, 29, 24], fill=INK)
    # hands
    d.line([21, 18, 21, 24], fill=INK); d.line([22, 18, 22, 24], fill=INK)   # minute -> 12
    d.line([22, 24, 26, 26], fill=INK); d.line([22, 23, 26, 25], fill=INK)   # hour -> 4
    d.point((21, 24), fill=TOMATO)
    # bell shine
    d.point((9, 8), fill=WHITE); d.point((10, 7), fill=WHITE)
    d.point((28, 8), fill=WHITE); d.point((29, 7), fill=WHITE)
    out = comic_outline(im)
    # ringing lines: plain ink strokes beside the bells/body (no outline)
    o = ImageDraw.Draw(out)
    o.line([3, 14, 5, 16], fill=INK)
    o.line([2, 21, 5, 21], fill=INK)
    o.line([3, 27, 5, 26], fill=INK)
    o.line([42, 14, 40, 16], fill=INK)
    o.line([43, 21, 40, 21], fill=INK)
    o.line([42, 27, 40, 26], fill=INK)
    return out
