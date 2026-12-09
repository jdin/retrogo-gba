# Cute horned demon face: red-brown head, curved bone horns, angry glowing yellow eyes, fanged grin.
from common import *

def draw():
    im = new_canvas()
    d = ImageDraw.Draw(im)
    BONE = light(GREY, 0.6)
    SKIN = mix(TOMATO, dark(ORANGE, 0.5), 0.35)      # red-brown, stands off the tomato band
    # horns (curving up and out from the top of the head)
    d.polygon([(11, 18), (6, 13), (4, 8), (5, 4), (7, 8), (11, 11), (17, 13)], fill=BONE)
    d.polygon([(34, 18), (39, 13), (41, 8), (40, 4), (38, 8), (34, 11), (28, 13)], fill=BONE)
    d.line([(5, 9), (9, 14)], fill=GREY)
    d.line([(40, 9), (36, 14)], fill=GREY)
    # head: wide skull, narrower jaw
    d.ellipse([8, 11, 37, 36], fill=SKIN)
    d.rounded_rectangle([12, 28, 33, 43], radius=6, fill=SKIN)
    d.line([14, 42, 31, 42], fill=dark(SKIN, 0.3))
    d.line([33, 30, 33, 38], fill=dark(SKIN, 0.3))
    d.line([14, 15, 17, 13], fill=light(SKIN, 0.4))   # highlight
    d.line([11, 17, 11, 19], fill=light(SKIN, 0.4))
    # angry brow + eye sockets
    d.polygon([(10, 19), (21, 24), (21, 28), (17, 29), (11, 26)], fill=INK)
    d.polygon([(35, 19), (24, 24), (24, 28), (28, 29), (34, 26)], fill=INK)
    d.rectangle([14, 24, 18, 26], fill=SUN)
    d.rectangle([27, 24, 31, 26], fill=SUN)
    d.rectangle([15, 24, 16, 24], fill=WHITE); d.rectangle([29, 24, 30, 24], fill=WHITE)
    # nose slits
    d.point((21, 31), fill=INK); d.point((24, 31), fill=INK)
    # grin with fangs
    d.rounded_rectangle([14, 33, 31, 39], radius=2, fill=INK)
    d.polygon([(16, 33), (19, 33), (17, 36)], fill=WHITE)
    d.polygon([(26, 33), (29, 33), (28, 36)], fill=WHITE)
    d.polygon([(21, 39), (24, 39), (22, 37)], fill=WHITE)
    return comic_outline(im)
