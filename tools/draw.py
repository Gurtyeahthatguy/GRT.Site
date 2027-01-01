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


def hen(ctx, x, y, s, legs=False, hat=None, held=None, at=(160, 275), face=1):
    """x is her middle, y the ground. The drawing itself is not altered."""
    ground = GROUND_LEGS if legs else GROUND_SIT
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s * face, s)
    ctx.translate(-250, -ground)
    props = Hen(hat=hat)
    if legs:
        ctx.save()
        ctx.translate(250, ground + 2)
        ctx.scale(1, 0.18)
        ctx.arc(0, 0, 95, 0, 2 * math.pi)
        ctx.restore()
        ctx.set_source_rgba(0, 0, 0, 0.28)
        ctx.fill()
        props._legs(ctx, 0)
    ctx.save()
    if hat in ("cap", "helmet"):
        # her comb is under it
        ctx.rectangle(0, 130, 500, 400)
        ctx.clip()
        ctx.new_path()
    trace_hen.draw(ctx, 251, 350, 1, COLOURS)
    ctx.restore()
    if hat:
        ctx.save()
        if hat in ("cap", "helmet"):
            ctx.translate(-7, 0)
        props._hat(ctx, 0, 0.0)
        ctx.restore()
    if held:
        ctx.translate(*at)
        held(ctx, 0.0)
    ctx.restore()


def alone(**kw):
    return lambda ctx: hen(ctx, 200, 330, 0.8, **kw)


def nest(ctx):
    for k in range(9):
        line(ctx, [(30 + k * 40, 300), (60 + k * 40, 280), (90 + k * 40, 300)], hexc("8a5a2a"), 7, seed=0, base=900 + k * 7)
    egg(ctx, 82, 262, 0.55, 0.0)
    egg(ctx, 318, 262, 0.55, 0.0)
    hen(ctx, 200, 300, 0.78)


def person(ctx):
    ctx.rectangle(0, 0, 200, 200)
    ctx.set_source_rgba(*hexc("161412"))
    ctx.fill()
    egg(ctx, 100, 112, 1.1, 0.0)


svg("hen-cap.svg", 400, 340, alone(legs=True, hat="cap"))
svg("hen-helmet.svg", 400, 340, alone(legs=True, hat="helmet"))
svg("hen-sentry.svg", 400, 340, alone(legs=True, hat="glasses", held=held_magnifier, face=-1))
svg("hen-bible.svg", 400, 340, alone(hat="glasses"))
svg("hen-os.svg", 400, 340, alone(legs=True, hat="shades", face=-1))
svg("nest.svg", 400, 320, nest)
svg("person.svg", 200, 200, person)
