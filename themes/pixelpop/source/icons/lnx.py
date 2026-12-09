# Very wide colour handheld: grey body with chunky grip bumps at both ends, bright backlit screen, d-pad left, buttons right.
from common import *

BODY = mix(INK, GREY, 0.45)

def draw():
    im = new_canvas()
    d = ImageDraw.Draw(im)
    # deep centre band + grip bumps bulging out at both ends
    d.rounded_rectangle([3, 14, 42, 36], radius=4, fill=BODY)
    d.rounded_rectangle([3, 10, 11, 40], radius=4, fill=BODY)
    d.rounded_rectangle([34, 10, 42, 40], radius=4, fill=BODY)
    d.line([12, 35, 33, 35], fill=dark(BODY, 0.45))     # bottom edge shading
    d.line([5, 39, 9, 39], fill=dark(BODY, 0.45))
    d.line([36, 39, 40, 39], fill=dark(BODY, 0.45))
    d.line([5, 11, 8, 11], fill=light(BODY, 0.4))       # highlight on the left grip
    d.line([13, 15, 32, 15], fill=light(BODY, 0.2))     # top edge highlight
    # screen bezel + backlit landscape screen with a sunset scene
    d.rectangle([13, 17, 32, 33], fill=INK)
    d.rectangle([15, 19, 30, 31], fill=GRAPE)
    d.rectangle([15, 24, 30, 31], fill=PINK)
    d.ellipse([20, 21, 25, 26], fill=SUN)
    d.rectangle([15, 27, 30, 31], fill=TEAL)
    d.rectangle([15, 26, 18, 26], fill=TEAL)
    d.rectangle([26, 26, 30, 26], fill=TEAL)
    d.rectangle([16, 20, 17, 20], fill=WHITE); d.point((16, 21), fill=WHITE)
    # d-pad on the left grip
    d.rectangle([4, 24, 10, 26], fill=INK)
    d.rectangle([6, 22, 8, 28], fill=INK)
    # A / B buttons on the right grip
    d.ellipse([35, 26, 38, 29], fill=ORANGE)
    d.ellipse([38, 21, 41, 24], fill=ORANGE)
    d.point((36, 26), fill=light(ORANGE)); d.point((39, 21), fill=light(ORANGE))
    # option buttons
    d.point((6, 34), fill=INK); d.point((8, 34), fill=INK)
    d.point((37, 34), fill=INK); d.point((39, 34), fill=INK)
    return comic_outline(im)
