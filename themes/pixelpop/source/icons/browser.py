# Open manila folder with a dark SD card (gold contacts, notched corner) poking out.
from common import *

def draw():
    im = new_canvas()
    d = ImageDraw.Draw(im)
    back = dark(SUN, 0.12)
    # back panel with tab
    d.rounded_rectangle([4, 9, 17, 14], radius=2, fill=back)
    d.rectangle([4, 12, 38, 40], fill=back)
    d.line([6, 10, 15, 10], fill=light(SUN, 0.45))           # tab highlight
    d.line([5, 13, 5, 20], fill=light(SUN, 0.45))
    # SD card (notched top-right)
    card = mix(INK, SKY, 0.18)
    d.polygon([(16, 5), (29, 5), (33, 9), (33, 30), (16, 30)], fill=card)
    for x in range(18, 30, 3):
        d.rectangle([x, 7, x + 1, 11], fill=SUN)
    d.rectangle([18, 14, 31, 22], fill=light(SKY, 0.3))      # label
    d.line([19, 16, 26, 16], fill=WHITE)
    d.line([19, 18, 23, 18], fill=WHITE)
    # front panel (open, skewed)
    d.polygon([(8, 23), (41, 23), (37, 41), (3, 41)], fill=ORANGE)
    d.line([8, 24, 40, 24], fill=light(ORANGE, 0.45))
    d.line([4, 40, 36, 40], fill=dark(ORANGE, 0.25))
    d.line([10, 27, 13, 27], fill=light(ORANGE, 0.45))       # little sheen
    return comic_outline(im)
