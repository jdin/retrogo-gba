# Wide colour handheld: charcoal pill body, big screen in a black bezel, d-pad left, blue + red buttons right.
from common import *

BODY = mix(INK, WHITE, 0.16)

def draw():
    im = new_canvas()
    d = ImageDraw.Draw(im)
    # chunky pill-shaped body with flat top and bottom
    d.rounded_rectangle([3, 12, 42, 37], radius=10, fill=BODY)
    d.rectangle([12, 12, 33, 37], fill=BODY)
    d.line([11, 36, 34, 36], fill=dark(BODY, 0.5))       # bottom edge shading
    d.line([6, 16, 9, 13], fill=light(BODY, 0.35))       # highlight on the left end
    # screen bezel + screen with a tiny scene
    d.rectangle([12, 14, 33, 34], fill=INK)
    d.rectangle([14, 16, 31, 31], fill=SKY)
    d.rectangle([14, 28, 31, 31], fill=LIME)
    d.rectangle([20, 27, 25, 27], fill=LIME)            # little hill
    d.rectangle([27, 18, 29, 20], fill=SUN)
    d.rectangle([15, 17, 17, 17], fill=WHITE)           # glare
    d.point((15, 18), fill=WHITE)
    d.line([22, 33, 23, 33], fill=TOMATO)               # power light under the screen
    # round d-pad pad with a cross
    d.ellipse([4, 21, 10, 27], fill=light(BODY, 0.22))
    d.rectangle([5, 23, 9, 25], fill=INK)
    d.rectangle([6, 22, 8, 26], fill=INK)
    # round buttons: one blue, one red
    d.ellipse([34, 25, 38, 29], fill=SKY)
    d.ellipse([37, 20, 41, 24], fill=TOMATO)
    d.point((35, 26), fill=light(SKY)); d.point((38, 21), fill=light(TOMATO))
    # small start button
    d.rectangle([36, 15, 37, 16], fill=SKY)
    # speaker dots
    for x in (5, 7, 9):
        d.point((x, 31), fill=INK)
    return comic_outline(im)
