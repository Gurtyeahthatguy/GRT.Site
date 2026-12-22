"""Draws the site's pictures as SVG with the engine of GRT Video."""

import os
import sys

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENGINE = os.path.join(os.path.dirname(SITE), "GRT Video", "src")
sys.path.insert(0, ENGINE)

from videos import *  # noqa: E402,F403


def svg(name, w, h, draw):
    path = os.path.join(SITE, "img", name)
    surface = cairo.SVGSurface(path, w, h)
    surface.restrict_to_version(cairo.SVG_VERSION_1_2)
    ctx = cairo.Context(surface)
    draw(ctx)
    surface.finish()
    print(path)


def hen(**kw):
    def draw(ctx):
        Hen(x=200, y=330, s=0.8, **kw).draw(ctx, 0.0)
    return draw


def wordmark(ctx):
    text(ctx, "GRT", 150, 64, 120, YELLOW, BLACKLETTER)


def nest(ctx):
    for k in range(9):
        line(ctx, [(30 + k * 40, 300), (60 + k * 40, 280), (90 + k * 40, 300)], hexc("8a5a2a"), 7, seed=0, base=900 + k * 7)
    egg(ctx, 82, 262, 0.55, 0.0)
    egg(ctx, 318, 262, 0.55, 0.0)
    Hen(x=200, y=300, s=0.62, eye="closed").draw(ctx, 0.0)


def person(ctx):
    ctx.rectangle(0, 0, 200, 200)
    ctx.set_source_rgba(*hexc("161412"))
    ctx.fill()
    egg(ctx, 100, 112, 1.1, 0.0)


svg("wordmark.svg", 300, 128, wordmark)
svg("hen-cap.svg", 400, 340, hen(legs=True, hat="cap", eye="happy"))
svg("hen-helmet.svg", 400, 340, hen(legs=True, hat="helmet", eye="angry"))
svg("hen-sentry.svg", 400, 340, hen(legs=True, hat="glasses", held=held_magnifier, wing=0.6, face=-1))
svg("hen-bible.svg", 400, 340, hen(hat="glasses", eye="dot"))
svg("hen-os.svg", 400, 340, hen(legs=True, hat="shades", face=-1))
svg("nest.svg", 400, 320, nest)
svg("person.svg", 200, 200, person)
