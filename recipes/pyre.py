"""The funeral pyre and the leftovers a child's meal leaves (`FuneralPyre`, `FuneralPyre_Classical`, `Leftovers`).

A settlement raises a pyre beside its dump in the ages whose custom was fire, the Bronze Age urnfield cultures and
the Greeks and Romans, and lays strangers' dead inside it; a body on a pyre is inside it, so the model shows only
the stacked wood. 2 x 2 cells, authored on its footprint (`centred`), resting on y = 0.

- FuneralPyre (Bronze): a crib of rough logs laid crosswise in alternate courses on a bed of brushwood, the way an
  open-air pyre is built so that air draws through it.
- Classical: the Greek and Roman pyre, a taller, squarer stack of split timber with a bier board on top, garlands
  of greenery hung on its sides and an offering jar at its foot.
- Frame: the bottom courses laid and logs waiting beside them. Blueprint: the outline.
- Leftovers: what is left of a cooked meal after a child has had its share: a clay pot of cold stew, its lid set
  aside, a ladle resting across it. An item, so small, like the meals beside it.
"""

from __future__ import annotations

import math
import random

from recipes.era_props import Prop as _Prop
from recipes.era_props import _jitter, _rod, blueprint_outline


class Prop(_Prop):
    centred = True


def _crib(p: Prop, rng, half: float, courses: int, r: float, swatch: str, round_=True, step=None):
    """Logs in alternate courses, n across, each course turned a quarter from the last."""
    y = 0.0
    step = step or r * 1.9
    for k in range(courses):
        n = 5
        for i in range(n):
            o = -half + 0.12 + i * (2 * half - 0.24) / (n - 1) + _jitter(rng, 0.03)
            shade = rng.choice((1, 2, 2, 3))
            if k % 2 == 0:
                if round_:
                    p.cyl_x(-half + _jitter(rng, 0.04), half + _jitter(rng, 0.04), y + r, o, r, swatch, shade, seg=6)
                else:
                    p.box(-half, half, y, y + 2 * r, o - r, o + r, swatch, shade, top=shade + 1)
            else:
                if round_:
                    p.cyl_z(-half + _jitter(rng, 0.04), half + _jitter(rng, 0.04), o, y + r, r, swatch, shade, seg=6)
                else:
                    p.box(o - r, o + r, y, y + 2 * r, -half, half, swatch, shade, top=shade + 1)
        y += step
    return y


def pyre_bronze(rng: random.Random) -> Prop:
    p = Prop()
    # A bed of brushwood and straw under the crib, spilling out at the edges.
    p.box(-0.82, 0.82, 0.0, 0.05, -0.82, 0.82, "thatch", 1, top=2)
    for _ in range(6):
        x, z = rng.uniform(-0.85, 0.85), rng.choice((-1, 1)) * rng.uniform(0.75, 0.9)
        if rng.random() < 0.5:
            x, z = z, x
        p.rock(rng, x, 0.0, z, 0.16, 0.08, 0.16, "leaf_dry", 1)
    base = len(p.verts)
    top = _crib(p, rng, 0.72, 5, 0.06, "bark")
    p.verts = p.verts[:base] + [(x, y + 0.04, z) for x, y, z in p.verts[base:]]
    top += 0.04
    # Two stakes driven at the corners to hold the stack.
    for x, z in ((-0.76, -0.76), (0.76, 0.76)):
        p.cyl_y(x, z, 0.03, 0.0, top + 0.2, "bark", 1, seg=5)
    return p


def pyre_classical(rng: random.Random) -> Prop:
    p = Prop()
    # A stone-kerbed hearth, the squared stack in courses, a bier board on top.
    p.box(-0.88, 0.88, 0.0, 0.06, -0.88, 0.88, "stone_wall", 2, top=2)
    p.box(-0.8, 0.8, 0.06, 0.08, -0.8, 0.8, "thatch", 1)
    base = len(p.verts)
    top = _crib(p, rng, 0.7, 7, 0.055, "plank", round_=False, step=0.1)
    p.verts = p.verts[:base] + [(x, y + 0.08, z) for x, y, z in p.verts[base:]]
    top += 0.08
    p.box(-0.62, 0.62, top, top + 0.05, -0.36, 0.36, "wood_pale", 3, top=4)
    # Garlands of greenery along two faces, and an offering jar at the front.
    for z in (-0.72, 0.72):
        for k in range(4):
            x = -0.52 + k * 0.35
            p.rock(rng, x, top - 0.28, z, 0.14, 0.1, 0.05, "leaf", 2)
    x = rng.choice((-0.6, 0.6))
    p.cyl_y(x, -0.95, 0.04, 0.0, 0.08, "roof_tile", 2, seg=7, r1=0.065)
    p.cyl_y(x, -0.95, 0.065, 0.08, 0.17, "roof_tile", 3, seg=7, r1=0.025, top=2)
    return p


def pyre_frame(rng: random.Random) -> Prop:
    p = Prop()
    # The first courses laid, logs waiting beside them.
    _crib(p, rng, 0.72, 2, 0.06, "bark")
    for k in range(3):
        z = 0.9 - k * 0.07
        p.cyl_x(-0.6, 0.6, 0.06 + (0.1 if k == 2 else 0.0), z if k < 2 else 0.865, 0.055, "bark", 2, seg=6)
    return p


def leftovers(rng: random.Random) -> Prop:
    p = Prop()
    # A clay pot of cold stew, the lid set down beside it, a wooden ladle across the rim.
    p.cyl_y(0.0, 0.0, 0.08, 0.0, 0.04, "daub", 0, seg=10, r1=0.11)
    p.cyl_y(0.0, 0.0, 0.11, 0.04, 0.13, "daub", 1, seg=10, r1=0.1)
    p.cyl_y(0.0, 0.0, 0.088, 0.12, 0.134, "bark", rng.choice((1, 2)), seg=10)
    for _ in range(rng.randint(2, 3)):
        a, r = rng.uniform(0, 6.28), rng.uniform(0.0, 0.05)
        p.box(math.cos(a) * r - 0.014, math.cos(a) * r + 0.014, 0.13, 0.145, math.sin(a) * r - 0.014,
              math.sin(a) * r + 0.014, rng.choice(("berry", "leaf", "sandstone")), 2)
    lx = rng.choice((-1, 1)) * 0.17
    p.cyl_y(lx, 0.05, 0.075, 0.0, 0.02, "daub", 2, seg=10, top=3)
    p.cyl_y(lx, 0.05, 0.015, 0.02, 0.04, "daub", 3, seg=6)
    _rod(p, (-0.13, 0.17, -0.02), (0.1, 0.145, 0.02), 0.008, "wood_pale", 2)
    p.cyl_y(0.06, 0.01, 0.03, 0.134, 0.146, "wood_pale", 2, seg=6)
    return p


FAMILIES = {
    "FuneralPyre": pyre_bronze,
    "FuneralPyre_Classical": pyre_classical,
    "Frame_FuneralPyre": pyre_frame,
    "Blueprint_FuneralPyre": blueprint_outline(1.8, 1.8, 0.7),
    "Leftovers": leftovers,
}
