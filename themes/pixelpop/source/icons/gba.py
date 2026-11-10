# Wide 32-bit handheld: purple body, big screen, d-pad left, two buttons right.
from common import *

def draw():
    im = new_canvas()
    d = ImageDraw.Draw(im)
    # body with rounded "wings"
    d.rounded_rectangle([3, 14, 42, 35], radius=7, fill=GRAPE)
    d.rectangle([11, 13, 34, 36], fill=GRAPE)
    d.line([12, 35, 33, 35], fill=dark(GRAPE))          # bottom edge shading
    d.line([5, 16, 8, 15], fill=light(GRAPE, 0.45))     # highlight on the left wing
    # screen bezel + screen
    d.rectangle([12, 16, 33, 32], fill=INK)
    d.rectangle([14, 18, 31, 30], fill=light(TEAL, 0.35))
    d.rectangle([15, 19, 17, 19], fill=WHITE)           # glare
    d.point((15, 20), fill=WHITE)
    # d-pad
    d.rectangle([5, 23, 9, 25], fill=INK)
    d.rectangle([6, 22, 8, 26], fill=INK)
    # A / B buttons
    d.rectangle([36, 21, 38, 23], fill=TOMATO)
    d.rectangle([39, 24, 41, 26], fill=TOMATO)
    d.point((36, 21), fill=light(TOMATO)); d.point((39, 24), fill=light(TOMATO))
    # start/select
    d.point((6, 30), fill=dark(GRAPE)); d.point((8, 30), fill=dark(GRAPE))
    return comic_outline(im)
