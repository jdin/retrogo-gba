# Big comic heart: tomato body, pink rim light, darker crescent, white shine, sparkles around it.
from common import *

def heart_mask(ox, oy, s):
    """Heart from two circles + a point (s = lobe diameter), as a set of pixels."""
    m = new_canvas()
    d = ImageDraw.Draw(m)
    d.ellipse([ox, oy, ox + s, oy + s], fill=WHITE)
    d.ellipse([ox + s - 1, oy, ox + 2 * s - 1, oy + s], fill=WHITE)
    d.polygon([(ox + 1, oy + s * 0.62), (ox + 2 * s - 2, oy + s * 0.62), (ox + s - 1, oy + 2 * s - 2)], fill=WHITE)
    return solid(m)

def sparkle(d, x, y, r, c):
    d.line([x - r, y, x + r, y], fill=c)
    d.line([x, y - r, x, y + r], fill=c)

def draw():
    im = new_canvas()
    px = im.load()
    body = heart_mask(4, 9, 18)
    up = {(x - 2, y - 2) for (x, y) in body}     # shifted copies carve the shading bands
    dn = {(x + 2, y + 2) for (x, y) in body}
    for p in body:
        if p not in up:
            px[p] = dark(TOMATO, 0.3) + (255,)
        elif p not in dn:
            px[p] = PINK + (255,)
        else:
            px[p] = TOMATO + (255,)
    d = ImageDraw.Draw(im)
    # shine on the left lobe
    d.rectangle([10, 14, 13, 16], fill=WHITE)
    d.rectangle([8, 17, 10, 20], fill=WHITE)
    d.point((15, 13), fill=WHITE)
    # sparkles
    sparkle(d, 38, 6, 2, SUN)
    sparkle(d, 6, 39, 2, SUN)
    sparkle(d, 40, 36, 1, WHITE)
    return comic_outline(im)
