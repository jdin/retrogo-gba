# Landscape LCD game-and-watch handheld: light metal body, orange face plate, grey-green LCD with a stick figure, round buttons each side.
from common import *

def draw():
    im = new_canvas()
    d = ImageDraw.Draw(im)
    METAL = light(GREY, 0.55)
    # metal body (card-sized landscape slab)
    d.rounded_rectangle([3, 13, 42, 37], radius=3, fill=METAL)
    d.line([5, 36, 40, 36], fill=GREY)                  # bottom edge shading
    d.line([5, 14, 40, 14], fill=WHITE)                 # top edge highlight
    # orange face plate
    d.rectangle([5, 16, 40, 34], fill=ORANGE)
    d.line([5, 34, 40, 34], fill=dark(ORANGE, 0.25))
    # screen bezel + LCD
    d.rectangle([12, 17, 33, 32], fill=INK)
    LCD = mix(LIME, GREY, 0.55)
    d.rectangle([14, 19, 31, 30], fill=LCD)
    d.line([14, 29, 31, 29], fill=dark(LCD, 0.25))      # floor line
    d.line([15, 20, 16, 20], fill=light(LCD, 0.5)); d.point((15, 21), fill=light(LCD, 0.5))  # glare
    # stick figure juggler (arms up) with two balls in the air
    d.rectangle([22, 21, 23, 22], fill=INK)             # head
    d.line([22, 23, 22, 25], fill=INK)                  # body
    d.point((20, 22), fill=INK); d.point((21, 23), fill=INK)   # left arm
    d.point((23, 23), fill=INK); d.point((24, 22), fill=INK)   # right arm
    d.point((21, 26), fill=INK); d.point((20, 27), fill=INK); d.point((20, 28), fill=INK)  # legs
    d.point((23, 26), fill=INK); d.point((24, 27), fill=INK); d.point((24, 28), fill=INK)
    d.rectangle([17, 20, 18, 21], fill=INK)             # balls
    d.rectangle([27, 20, 28, 21], fill=INK)
    # round buttons left and right
    d.ellipse([6, 24, 10, 28], fill=TOMATO)
    d.ellipse([35, 24, 39, 28], fill=TOMATO)
    d.point((7, 25), fill=light(TOMATO)); d.point((36, 25), fill=light(TOMATO))
    # tiny game/time keys top right
    d.line([36, 18, 38, 18], fill=INK); d.line([36, 20, 38, 20], fill=INK)
    return comic_outline(im)
