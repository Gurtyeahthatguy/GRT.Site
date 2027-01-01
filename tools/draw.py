"""Draws the site's pictures as SVG: the hand-drawn hen, as traced in GRT Logo,
with the props of GRT Video."""

import os
import re
import sys

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for folder in (("GRT Video", "src"), ("GRT Logo",)):
    sys.path.insert(0, os.path.join(os.path.dirname(SITE), *folder))

from videos import *  # noqa: E402,F403
import trace_hen  # noqa: E402
from trace_hen import COLOURS  # noqa: E402

GROUND_SIT, GROUND_LEGS = 350, 382
PAPER, LINE = COLOURS["paper"], COLOURS["ink"]

# All in the coordinates of the drawing, 500 x 500. She faces left, turned a
# little towards us: one eye, at (233, 177), and the beak hides the other side.

# Her belly without the nest, and a line just above every strand of the nest.
BELLY = [(160, 288), (164, 308), (180, 325), (208, 334), (243, 333), (280, 320), (312, 299), (335, 274), (344, 250)]
ABOVE_NEST = [(338, 250), (322, 270), (293, 290), (262, 309), (220, 310), (180, 312), (168, 290)]

# The glasses are those of the GRT Read icon.
NEAR_LENS = [(219, 177), (221, 170), (230, 164), (240, 164), (249, 170), (251, 178), (247, 186), (238, 190),
             (227, 190), (221, 185)]
FAR_LENS = [(199, 174), (195, 169), (189, 167), (184, 170), (181, 175)]
BRIDGE = [(219, 175), (212, 171), (207, 169), (202, 171), (199, 175)]
ARM = [(249, 168), (253, 164), (256, 162), (258, 166), (256, 170)]


def svg(name, w, h, draw):
    path = os.path.join(SITE, "img", name)
    surface = cairo.SVGSurface(path, w, h)
    surface.restrict_to_version(cairo.SVG_VERSION_1_2)
    ctx = cairo.Context(surface)
    draw(ctx)
    surface.finish()
    with open(path) as f:
        s = f.read()
    # a tenth of a pixel is enough, and half the size
    s = re.sub(r' d="[^"]+"', lambda d: re.sub(r"-?\d+\.\d+", lambda m: f"{float(m[0]):.1f}", d[0]), s)
    with open(path, "w") as f:
        f.write(s)
    print(path)


def standing(ctx):
    """Her drawing down to the belly, with the nest taken away."""
    ctx.save()
    curve(ctx, BELLY, False)
    for p in ((500, 250), (500, 0), (0, 0), (0, 288)):
        ctx.line_to(*p)
    ctx.close_path()
    ctx.clip()
    trace_hen.draw(ctx, 251, 350, 1, COLOURS)
    curve(ctx, BELLY, False)
    for p in ABOVE_NEST:
        ctx.line_to(*p)
    ctx.close_path()
    ctx.set_source_rgba(*PAPER)
    ctx.fill()
    ctx.restore()
    line(ctx, BELLY, LINE, 5.5, amp=0.6, base=40)


def legs(ctx):
    for k, x in enumerate((222, 262)):
        for colour, width in ((LINE, 10), (ORANGE, 5)):
            line(ctx, [(x, 318), (x, 350), (x - 1, 376)], colour, width, amp=0.4, base=800 + k * 30)
            line(ctx, [(x - 16, 380), (x - 1, 376), (x + 8, 380)], colour, width, amp=0.4, base=820 + k * 30)


def glasses(ctx):
    shape(ctx, NEAR_LENS, None, LINE, 3.6, amp=0.3, base=700)
    for k, pts in enumerate((FAR_LENS, BRIDGE, ARM)):
        line(ctx, pts, LINE, 3.6, amp=0.3, base=720 + k * 10)


def shades(ctx):
    near = [(215, 169), (233, 163), (254, 165), (253, 180), (243, 191), (228, 190), (218, 182)]
    far = [(201, 172), (190, 168), (181, 171), (180, 189), (190, 183)]
    shape(ctx, far, BLACK, LINE, 3, amp=0.3, base=700)
    shape(ctx, near, BLACK, LINE, 3, amp=0.3, base=720)
    line(ctx, [(216, 171), (208, 168), (200, 172)], LINE, 4, amp=0.3, base=740)
    line(ctx, [(253, 167), (258, 163), (261, 167), (259, 172)], LINE, 3.6, amp=0.3, base=750)
    line(ctx, [(226, 172), (233, 170)], PAPER, 2.5, amp=0.2, base=760)


def helmet(ctx):
    """A hard hat with the shape of the helmet of the GRT Sentry icon, its peak over the beak."""
    shape(ctx, [(170, 148), (171, 124), (185, 103), (211, 93), (240, 99), (259, 120), (266, 148)],
          YELLOW, LINE, 5, amp=0.5, base=700)
    line(ctx, [(184, 143), (187, 121), (205, 95)], LINE, 3.5, amp=0.4, base=720)
    line(ctx, [(201, 143), (203, 119), (217, 95)], LINE, 3.5, amp=0.4, base=730)
    shape(ctx, [(140, 158), (152, 147), (178, 141), (225, 141), (266, 143), (273, 149), (262, 154), (210, 152),
                (165, 156)], YELLOW, LINE, 5, amp=0.4, base=740)


WORN = {"glasses": glasses, "shades": shades, "helmet": helmet}


def hen(ctx, x, y, s, up=False, wears=None, held=None, face=1):
    """x is her middle, y the ground. Sitting, she has her nest; up on her legs, she has not."""
    ground = GROUND_LEGS if up else GROUND_SIT
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s * face, s)
    ctx.translate(-250, -ground)
    if up:
        ctx.save()
        ctx.translate(242, ground + 2)
        ctx.scale(1, 0.18)
        ctx.arc(0, 0, 85, 0, 2 * math.pi)
        ctx.restore()
        ctx.set_source_rgba(0, 0, 0, 0.28)
        ctx.fill()
        legs(ctx)
    ctx.save()
    if wears == "helmet":
        # no comb comes out from under it
        ctx.rectangle(0, 138, 500, 400)
        ctx.clip()
        ctx.new_path()
    if up:
        standing(ctx)
    else:
        trace_hen.draw(ctx, 251, 350, 1, COLOURS)
    ctx.restore()
    if wears:
        WORN[wears](ctx)
    if held:
        # from the tip of her wing
        ctx.translate(203, 268)
        held(ctx, 0.0)
    ctx.restore()


def alone(**kw):
    return lambda ctx: hen(ctx, 200, 330, 1.0, **kw)


def nest(ctx):
    egg(ctx, 62, 268, 0.55, 0.0)
    egg(ctx, 340, 268, 0.55, 0.0)
    hen(ctx, 200, 300, 0.95)


def person(ctx):
    ctx.rectangle(0, 0, 200, 200)
    ctx.set_source_rgba(*hexc("161412"))
    ctx.fill()
    egg(ctx, 100, 112, 1.1, 0.0)


svg("hen-helmet.svg", 400, 340, alone(up=True, wears="helmet"))
svg("hen-sentry.svg", 400, 340, alone(up=True, wears="glasses", held=held_magnifier, face=-1))
svg("hen-bible.svg", 400, 340, alone(wears="glasses"))
svg("hen-os.svg", 400, 340, alone(up=True, wears="shades", face=-1))
svg("nest.svg", 400, 320, nest)
svg("person.svg", 200, 200, person)
