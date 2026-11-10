# Three-button crescent 16-bit pad: charcoal body, big d-pad left, three bright round buttons right.
from common import *

BODY = mix(INK, WHITE, 0.2)

def draw():
    im = new_canvas()
    d = ImageDraw.Draw(im)
    # crescent body: wide top bar + two rounded grips, concave bottom middle
    d.rounded_rectangle([3, 13, 41, 30], radius=8, fill=BODY)
    d.ellipse([3, 17, 19, 37], fill=BODY)
    d.ellipse([25, 17, 41, 37], fill=BODY)
    d.ellipse([15, 28, 29, 38], fill=(0, 0, 0, 0))     # carve the crescent
    d.line([12, 14, 32, 14], fill=light(BODY, 0.3))     # top highlight
    # d-pad well + cross
    d.ellipse([5, 17, 18, 30], fill=light(BODY, 0.22))
    d.rectangle([7, 22, 16, 25], fill=INK)
    d.rectangle([10, 19, 13, 28], fill=INK)
    d.line([10, 20, 12, 20], fill=dark(GREY, 0.3)); d.line([8, 23, 8, 24], fill=dark(GREY, 0.3))
    # start button
    d.rounded_rectangle([20, 17, 25, 19], radius=1, fill=ORANGE)
    # three buttons on a slanted row
    for (x, y), c in zip(((24, 24), (30, 22), (36, 20)), (SUN, ORANGE, TOMATO)):
        d.ellipse([x, y, x + 5, y + 5], fill=INK)
        d.ellipse([x, y, x + 4, y + 4], fill=c)
        d.point((x + 1, y + 1), fill=light(c)); d.point((x + 2, y + 1), fill=light(c))
    return comic_outline(im)
