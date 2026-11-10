# Angular 8-bit console in 3/4 view: black wedge body, red stripe, cartridge slot, small red power button.
from common import *

def draw():
    im = new_canvas()
    d = ImageDraw.Draw(im)
    TOP = mix(INK, GREY, 0.40)
    # top surface (wedge, rear raised)
    d.polygon([(8, 14), (37, 14), (42, 25), (3, 25)], fill=TOP)
    d.line([9, 14, 36, 14], fill=mix(INK, GREY, 0.65))  # rear ridge highlight
    # angular front face with chamfered bottom corners
    d.polygon([(3, 27), (42, 27), (42, 33), (39, 36), (6, 36), (3, 33)], fill=INK)
    d.line([3, 26, 42, 26], fill=TOMATO)                # red stripe along the edge
    d.line([3, 25, 42, 25], fill=dark(TOMATO, 0.3))
    # cartridge slot on top
    d.polygon([(13, 17), (31, 17), (32, 20), (12, 20)], fill=INK)
    d.line([14, 18, 30, 18], fill=dark(TOP, 0.2))
    # grill slits on top front-left
    for x in range(6, 16, 2):
        d.line([x, 22, x, 23], fill=INK)
    # red power button + grey pause
    d.rectangle([35, 21, 38, 23], fill=TOMATO)
    d.point((35, 21), fill=light(TOMATO))
    d.rectangle([30, 22, 32, 23], fill=GREY)
    # front: red grill stripe + power light
    d.line([6, 30, 22, 30], fill=TOMATO)
    d.line([6, 32, 22, 32], fill=dark(TOMATO, 0.4))
    d.point((38, 30), fill=LIME)
    return comic_outline(im)
