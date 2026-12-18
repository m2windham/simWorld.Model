"""The town's store at its real size, one building per age (`Granary`, `Storehouse`, `Horreum`, `TitheBarn`,
`Warehouse`, `DistributionCentre`, `AutomatedDepot`), with their frames and blueprints.

Each age stores its harvest in the building that age really built, at the size the sim gives it (x by z cells,
one unit per cell). The front, which the sim turns to the town's door, is the -z side and carries the doors.
Authored like recipes/era_props.py: Unity axes, footprint centred, resting on y = 0.

- Granary (2 x 2, farming): a weatherboarded store raised on staddle stones against rats and damp, under a
  steep hipped thatch, with a ladder to its door.
- Storehouse (4 x 3, Bronze): a mud-brick storeroom with a flat roof on protruding beams, a parapet and one door.
- Horreum (12 x 6, Classical): a Roman warehouse, a long plastered hall on a stone plinth under a tiled roof,
  a row of cell doors along the front and a pedimented entrance in the middle.
Every building stays under 4 units tall, the height the Host's chunk culling box reaches (MapRenderer
ChunkCullHeight), so none is culled while its roof is still on screen.

- Tithe barn (20 x 8, Medieval): a great buttressed stone barn under a steep roof, with tall cart doors in a
  gabled porch on the long front side.
- Warehouse (24 x 10, Industrial): a railway goods shed of brick with loading doors behind a raised platform,
  a canopy along the front, rails in front and a slate roof with a glazed ridge.
- Distribution centre (28 x 12, Information): a big-box shed of grey cladding with a flat roof, a row of
  loading-dock doors along the front and a glazed office at one end.
- Automated depot (20 x 12, Exotic): a tall sealed high-bay of white panels with a lit band, one drone port
  and a conveyor portal at the front.
"""

from __future__ import annotations

import random

from recipes.era_props import Prop as _Prop
from recipes.era_props import _jitter, _rod, blueprint_outline


class Prop(_Prop):
    """A building authored on its exact footprint: the builder keeps the origin at the footprint's centre."""

    centred = True


def hip_roof(p: Prop, w: float, d: float, y0: float, h: float, ridge: float, swatch: str, shade=2) -> None:
    """A hipped roof over a w x d (half-widths) plan from eave height y0, rising h to a ridge of half-length ridge
    along x."""
    a, b, c, e = p.v(-w, y0, -d), p.v(w, y0, -d), p.v(w, y0, d), p.v(-w, y0, d)
    r0, r1 = p.v(-ridge, y0 + h, 0.0), p.v(ridge, y0 + h, 0.0)
    p.face([a, b, r1, r0], swatch, shade + 1)
    p.face([c, e, r0, r1], swatch, shade)
    p.face([b, c, r1], swatch, shade)
    p.face([e, a, r0], swatch, shade)
    p.face([e, c, b, a], swatch, max(0, shade - 2))


def gable_roof(p: Prop, x0: float, x1: float, d: float, y0: float, h: float, swatch: str, shade=2, thick=0.06):
    """A gabled roof with its ridge along x, eaves at +-d, as a solid slab (so it has an underside)."""
    prof = [(-d, y0), (-d, y0 + thick), (0.0, y0 + h + thick), (d, y0 + thick), (d, y0), (0.0, y0 + h)]
    p.prism_x(x0, x1, prof, swatch, [max(0, shade - 2), shade + 1, shade, max(0, shade - 1), max(0, shade - 2), shade])


def gable_end(p: Prop, x: float, d: float, y0: float, h: float, swatch: str, shade=2, t=0.05):
    """A triangular wall filling the gable at x, from eave height y0 up h."""
    p.prism_x(x - t, x + t, [(-d, y0), (d, y0), (0.0, y0 + h)], swatch, [shade])


# ---- granary (2 x 2) ---------------------------------------------------------------------------------


def granary(rng: random.Random) -> Prop:
    p = Prop()
    # Nine staddle stones: a tapered stone post with a wider cap, so rats cannot climb into the store.
    for x in (-0.62, 0.0, 0.62):
        for z in (-0.62, 0.0, 0.62):
            p.cyl_y(x, z, 0.08, 0.0, 0.24, "granite", 2, seg=6, r1=0.05)
            p.cyl_y(x, z, 0.14, 0.24, 0.3, "granite", 3, seg=8, top=3)
    # The timber floor, then weatherboarded walls in courses.
    p.box(-0.76, 0.76, 0.3, 0.36, -0.76, 0.76, "timber_dark", 1)
    y = 0.36
    k = 0
    while y < 1.12:
        p.box(-0.72, 0.72, y, y + 0.1, -0.72, 0.72, "plank", 2 + (k % 2), top=2)
        y += 0.095
        k += 1
    for x in (-0.72, 0.72):
        for z in (-0.72, 0.72):
            p.box(x - 0.04, x + 0.04, 0.36, 1.14, z - 0.04, z + 0.04, "timber_dark", 1)
    # The door, up a short ladder.
    p.box(-0.18, 0.18, 0.4, 0.98, -0.74, -0.72, "timber_dark", 0)
    p.box(-0.02, 0.02, 0.62, 0.72, -0.76, -0.74, "iron", 1)
    for s in (-1, 1):
        _rod(p, (s * 0.15, 0.0, -1.0), (s * 0.15, 0.38, -0.76), 0.02, "wood_pale", 2)
    for t in (0.25, 0.5, 0.75):
        p.box(-0.15, 0.15, 0.38 * t - 0.012, 0.38 * t + 0.012, -1.0 + 0.24 * t - 0.012, -1.0 + 0.24 * t + 0.012,
              "wood_pale", 2)
    # A steep hipped thatch with deep eaves, and a ridge roll.
    hip_roof(p, 0.92, 0.92, 1.12, 0.78 + _jitter(rng, 0.04), 0.22, "thatch", 2)
    p.cyl_x(-0.26, 0.26, 1.12 + 0.78, 0.0, 0.05, "thatch", 1, seg=6)
    # A sack or two waiting at the foot of the ladder.
    for _ in range(rng.randint(1, 2)):
        x = rng.uniform(-0.7, 0.7)
        if abs(x) < 0.28:
            x = 0.5 if x >= 0 else -0.5
        p.cyl_y(x, -0.9, 0.1, 0.0, 0.22, "cloth", 2, seg=7, r1=0.07, top=2)
    return p


# ---- storehouse (4 x 3) ----------------------------------------------------------------------------


def storehouse(rng: random.Random) -> Prop:
    p = Prop()
    W, D, H = 1.9, 1.35, 1.35
    # Mud-brick walls on a stone footing, plastered in places, a door and slit vents.
    p.box(-W - 0.04, W + 0.04, 0.0, 0.12, -D - 0.04, D + 0.04, "stone_wall", 1, top=2)
    p.box(-W, W, 0.12, H, -D, D, "daub", 2, top=2)
    for k in range(rng.randint(2, 3)):
        x = rng.uniform(-W + 0.5, W - 0.5)
        p.box(x - 0.3, x + 0.3, 0.3, 0.9, -D - 0.012, -D, "plaster", 2)
    p.box(-0.32, 0.32, 0.12, 0.98, -D - 0.03, -D + 0.02, "timber_dark", 0)
    p.box(-0.4, 0.4, 0.98, 1.08, -D - 0.04, -D + 0.02, "wood_pale", 1)
    for x in (-1.3, 1.3):
        p.box(x - 0.04, x + 0.04, 0.9, 1.15, -D - 0.01, -D + 0.01, "soil", 0)
    for z in (-0.6, 0.6):
        p.box(-W - 0.01, -W + 0.01, 0.9, 1.15, z - 0.04, z + 0.04, "soil", 0)
    # The flat roof: a mud slab on beams whose ends show along the front and back, with a low parapet.
    p.box(-W, W, H, H + 0.06, -D, D, "soil", 2, top=1)
    for k in range(9):
        x = -W + 0.2 + k * (2 * W - 0.4) / 8
        for z in (-D, D):
            p.cyl_z(z - 0.08 if z < 0 else z, z if z < 0 else z + 0.08, x, H - 0.06, 0.035, "bark", 1, seg=5)
    for x0, x1, z0, z1 in ((-W, W, -D, -D + 0.08), (-W, W, D - 0.08, D), (-W, -W + 0.08, -D, D), (W - 0.08, W, -D, D)):
        p.box(x0, x1, H + 0.06, H + 0.2, z0, z1, "daub", 3, top=3)
    # A ladder up to the roof at one side, and jars along the wall.
    s = rng.choice((-1, 1))
    for dz in (-0.14, 0.14):
        _rod(p, (s * (W + 0.09), 0.0, dz), (s * (W + 0.02), H + 0.3, dz), 0.02, "wood_pale", 2)
    for k in range(rng.randint(2, 4)):
        x = rng.uniform(0.6, W - 0.2) * rng.choice((-1, 1))
        z = -D - 0.05
        p.cyl_y(x, z, 0.06, 0.0, 0.12, "roof_tile", 2, seg=7, r1=0.1)
        p.cyl_y(x, z, 0.1, 0.12, 0.26, "roof_tile", 2, seg=7, r1=0.04, top=1)
    return p


# ---- horreum (12 x 6) ------------------------------------------------------------------------------


def horreum(rng: random.Random) -> Prop:
    p = Prop()
    W, D, H = 5.6, 2.4, 1.7
    # A stone plinth, plastered walls with pilasters, a dark base band.
    p.box(-W - 0.1, W + 0.1, 0.0, 0.25, -D - 0.1, D + 0.1, "stone_wall", 2, top=3)
    p.box(-W, W, 0.25, H, -D, D, "plaster", 3, top=3)
    p.box(-W - 0.01, W + 0.01, 0.25, 0.42, -D - 0.01, D + 0.01, "roof_tile", 1)
    n = 12
    for k in range(n + 1):
        x = -W + k * (2 * W) / n
        p.box(x - 0.09, x + 0.09, 0.25, H, -D - 0.06, -D, "limestone", 3)
        p.box(x - 0.09, x + 0.09, 0.25, H, D, D + 0.06, "limestone", 3)
    # A cell door between each pair of pilasters, with a stone lintel; the middle bay is the entrance.
    for k in range(n):
        x = -W + (k + 0.5) * (2 * W) / n
        if k in (5, 6):
            continue
        p.box(x - 0.22, x + 0.22, 0.25, 1.05, -D - 0.03, -D + 0.02, "timber_dark", 0)
        p.box(x - 0.28, x + 0.28, 1.05, 1.14, -D - 0.05, -D + 0.02, "limestone", 4)
        p.box(x - 0.1, x + 0.1, 1.3, 1.42, -D - 0.02, -D + 0.02, "iron", 0)
    # The entrance: a wider double door under a little pediment, up three steps.
    p.box(-0.55, 0.55, 0.25, 1.3, -D - 0.035, -D + 0.02, "timber_dark", 0)
    p.box(-0.8, 0.8, 1.3, 1.42, -D - 0.25, -D + 0.02, "limestone", 4)
    p.prism_x(-0.8, 0.8, [(-D - 0.25, 1.42), (-D + 0.02, 1.42), (-D + 0.02, 1.78), (-D - 0.25, 1.78)], "limestone", [4])
    p.prism_z(-D - 0.27, -D - 0.2, [(-0.8, 1.42), (0.8, 1.42), (0.0, 1.78)], "limestone", [3])
    for x in (-0.7, 0.7):
        p.cyl_y(x, -D - 0.16, 0.07, 0.25, 1.3, "limestone", 4, seg=8)
    for k in range(3):
        p.box(-0.9 + k * 0.05, 0.9 - k * 0.05, 0.25 * k / 3, 0.25 * (k + 1) / 3, -D - 0.5 + k * 0.08, -D - 0.1,
              "stone_wall", 3)
    # The tiled roof, ridge along the hall, with gable ends and a ridge cap.
    gable_roof(p, -W - 0.25, W + 0.25, D + 0.3, H, 1.15, "roof_tile", 2)
    for x in (-W, W):
        gable_end(p, x, D, H, 1.15 * D / (D + 0.3), "plaster", 3)
    p.box(-W - 0.25, W + 0.25, H + 1.2, H + 1.27, -0.06, 0.06, "roof_tile", 1)
    # Amphorae stacked by one end.
    x = rng.choice((-1, 1)) * (W - 0.6)
    for k in range(rng.randint(3, 5)):
        xx = x + (k - 2) * 0.22
        p.cyl_y(xx, -D - 0.32, 0.05, 0.0, 0.12, "roof_tile", 2, seg=7, r1=0.09)
        p.cyl_y(xx, -D - 0.32, 0.09, 0.12, 0.32, "roof_tile", 3, seg=7, r1=0.03, top=2)
    return p


# ---- tithe barn (20 x 8) ---------------------------------------------------------------------------


def tithe_barn(rng: random.Random) -> Prop:
    p = Prop()
    W, D, H = 9.8, 3.0, 1.6
    roof = rng.choice(("roof_tile", "thatch", "stone_wall"))
    # Long walls of coursed stone with buttresses between narrow slit windows.
    p.box(-W, W, 0.0, H, -D, D, "stone_wall", 2, top=2)
    p.box(-W - 0.02, W + 0.02, 0.0, 0.2, -D - 0.02, D + 0.02, "granite", 2)
    n = 10
    for k in range(n + 1):
        x = -W + 0.2 + k * (2 * W - 0.4) / n
        for z, s in ((-D, -1), (D, 1)):
            p.prism_x(x - 0.16, x + 0.16, [(z, 0.0), (z + s * 0.5, 0.0), (z + s * 0.18, H * 0.85), (z, H * 0.9)]
                      if s > 0 else [(z - 0.5, 0.0), (z, 0.0), (z, H * 0.9), (z - 0.18, H * 0.85)], "granite", [2])
        if k < n:
            xm = x + (2 * W - 0.4) / n / 2
            if abs(xm) > 1.6:
                p.box(xm - 0.05, xm + 0.05, 0.7, 1.4, -D - 0.01, -D + 0.01, "timber_dark", 0)
    # The steep main roof and its gable ends.
    RH = 2.3
    gable_roof(p, -W - 0.2, W + 0.2, D + 0.35, H, RH, roof, 2, thick=0.1)
    for x in (-W, W):
        gable_end(p, x, D, H, RH * D / (D + 0.35), "stone_wall", 2, t=0.1)
    # The cart porch: a projecting gabled bay on the long front with tall double doors.
    PW, PD, PH = 1.5, 0.95, 2.3
    p.box(-PW, PW, 0.0, PH, -D - PD, -D + 0.1, "stone_wall", 2, top=2)
    p.box(-1.05, 1.05, 0.0, 2.05, -D - PD - 0.03, -D - PD + 0.05, "timber_dark", 0)
    p.box(-0.02, 0.02, 0.0, 2.05, -D - PD - 0.05, -D - PD + 0.05, "plank", 1)
    p.prism_z(-D - PD - 0.04, -D - PD + 0.05, [(-1.05, 2.05), (1.05, 2.05), (0.0, 2.28)], "timber_dark", [0])
    p.prism_z(-D - PD - 0.05, -D + 0.6, [(-PW - 0.2, PH), (PW + 0.2, PH), (0.0, PH + 1.4)], roof, [3])
    p.prism_z(-D - PD - 0.05, -D + 0.6, [(-PW - 0.2, PH - 0.08), (PW + 0.2, PH - 0.08), (PW + 0.2, PH),
                                         (-PW - 0.2, PH)], roof, [1])
    p.prism_z(-D - PD, -D - PD + 0.1, [(-PW, PH), (PW, PH), (0.0, PH + 1.2)], "stone_wall", [3])
    # A small door at the back gable end.
    p.box(W - 0.01, W + 0.02, 0.0, 1.0, -0.3, 0.3, "timber_dark", 0)
    return p


# ---- warehouse (24 x 10) ---------------------------------------------------------------------------


def warehouse(rng: random.Random) -> Prop:
    p = Prop()
    W, H = 11.8, 2.4
    # The brick shed: the building stands back from the front to leave room for a platform and rails.
    zb, zk = -2.35, 4.8
    p.box(-W, W, 0.0, H, zb, zk, "roof_tile", 1, top=1)
    p.box(-W - 0.02, W + 0.02, 0.0, 0.25, zb - 0.02, zk + 0.02, "stone_wall", 2)
    p.box(-W - 0.02, W + 0.02, H - 0.15, H, zb - 0.02, zk + 0.02, "stone_wall", 3)
    # Pilasters and loading doors along the front, each with a stone lintel.
    n = 8
    for k in range(n + 1):
        x = -W + k * (2 * W) / n
        p.box(x - 0.16, x + 0.16, 0.0, H, zb - 0.08, zb, "roof_tile", 0)
    for k in range(n):
        x = -W + (k + 0.5) * (2 * W) / n
        p.box(x - 0.7, x + 0.7, 0.75, 2.0, zb - 0.03, zb + 0.02, "timber_dark", 1)
        p.box(x - 0.02, x + 0.02, 0.75, 2.0, zb - 0.05, zb + 0.02, "plank", 0)
        p.box(x - 0.8, x + 0.8, 2.0, 2.12, zb - 0.06, zb + 0.02, "stone_wall", 3)
    # The raised loading platform along the front, and the canopy over it on iron brackets.
    p.box(-W, W, 0.0, 0.75, zb - 1.3, zb, "stone_wall", 2, top=3)
    p.box(-W, W, 0.72, 0.78, zb - 1.32, zb - 1.24, "plank", 2)
    p.box(-W - 0.1, W + 0.1, 2.25, 2.33, zb - 1.5, zb, "ore_steel", 2, top=3)
    for k in range(n + 1):
        x = -W + k * (2 * W) / n
        _rod(p, (x, 1.6, zb - 0.02), (x, 2.25, zb - 1.2), 0.03, "iron", 0)
    # Crates and sacks on the platform.
    for k in range(rng.randint(4, 7)):
        x = rng.uniform(-W + 0.5, W - 0.5)
        if rng.random() < 0.5:
            p.box(x - 0.2, x + 0.2, 0.78, 1.14, zb - 0.9, zb - 0.5, "plank", rng.randint(1, 3))
        else:
            p.cyl_y(x, zb - 0.7, 0.14, 0.78, 1.06, "cloth", 2, seg=7, r1=0.1)
    # The rails in front of the platform: two iron rails on a gravel bed with sleepers.
    p.box(-W, W, 0.0, 0.03, zb - 2.6, zb - 1.4, "granite", 1)
    for zr in (zb - 2.3, zb - 1.7):
        p.box(-W, W, 0.03, 0.08, zr - 0.03, zr + 0.03, "iron", 1)
    for k in range(24):
        x = -W + 0.3 + k * (2 * W - 0.6) / 23
        p.box(x - 0.08, x + 0.08, 0.02, 0.05, zb - 2.5, zb - 1.5, "bark", 1)
    # A slate roof with a glazed strip along the ridge, and two chimneys.
    zc = (zb + zk) / 2
    dd = (zk - zb) / 2
    p.box(-W, W, H, H + 0.02, zb, zk, "stone_wall", 1)
    p.prism_x(-W - 0.15, W + 0.15, [(zc - dd - 0.15, H), (zc + dd + 0.15, H), (zc + 0.3, H + 1.3),
                                     (zc - 0.3, H + 1.3)], "granite", [1, 1, 2, 2])
    p.box(-W + 0.4, W - 0.4, H + 1.3, H + 1.36, zc - 0.3, zc + 0.3, "glass", 2, top=3)
    for x in (-W + 1.5, W - 3.0):
        p.box(x - 0.2, x + 0.2, H, H + 1.5, zc + 0.8, zc + 1.2, "roof_tile", 1)
    return p


# ---- distribution centre (28 x 12) -----------------------------------------------------------------


def distribution_centre(rng: random.Random) -> Prop:
    p = Prop()
    W, D, H = 13.85, 5.85, 2.8
    yard = 1.6
    zb = -D + yard
    # The shed: grey cladding with a darker base band, set back from the front for a lorry apron.
    p.box(-W, W, 0.0, 0.04, -D, zb, "granite", 1, top=1)
    p.box(-W, W, 0.0, H, zb, D, "limestone", 3, top=2)
    p.box(-W - 0.01, W + 0.01, 0.0, 0.5, zb - 0.01, D + 0.01, "stone_wall", 1)
    p.box(-W - 0.02, W + 0.02, H - 0.12, H + 0.15, zb - 0.02, D + 0.02, "ore_steel", 2, top=2)
    # Vertical cladding seams along the front and sides.
    for k in range(29):
        x = -W + k * (2 * W) / 28
        p.box(x - 0.015, x + 0.015, 0.5, H - 0.12, zb - 0.015, zb, "ore_silver", 3)
    # The row of dock doors: a roller shutter in a dark dock seal above a bumper, each with a stripe of light.
    nd = 10
    span = 2 * W - 6.0
    for k in range(nd):
        x = -W + 1.0 + (k + 0.5) * span / nd
        p.box(x - 0.62, x + 0.62, 0.55, 2.0, zb - 0.06, zb, "iron", 0)
        p.box(x - 0.5, x + 0.5, 0.6, 1.95, zb - 0.08, zb - 0.05, "ore_steel", 3)
        for xx in (x - 0.42, x + 0.42):
            p.box(xx - 0.07, xx + 0.07, 0.38, 0.55, zb - 0.16, zb, "iron", 0)
        p.box(x - 0.02, x + 0.02, 0.0, 0.012, zb - 1.5, zb - 0.1, "plaster", 4)
    # A glazed two-storey office at one end of the front, with a canopy over its door.
    xo = W - 2.3
    p.box(xo - 2.2, xo + 2.2, 0.0, H + 0.3, zb - 0.7, zb + 0.3, "plaster", 4, top=3)
    for y0 in (0.5, 1.75):
        p.box(xo - 2.0, xo + 2.0, y0, y0 + 0.8, zb - 0.72, zb - 0.69, "glass", 2)
    p.box(xo - 0.5, xo + 0.5, 0.0, 0.45, zb - 0.73, zb - 0.69, "glass", 3)
    p.box(xo - 0.8, xo + 0.8, 0.5, 0.56, zb - 1.3, zb - 0.7, "ore_steel", 3, top=3)
    # Roof plant: air units and roof lights on the flat roof.
    for k in range(rng.randint(3, 5)):
        x = rng.uniform(-W + 1.5, W - 1.5)
        z = rng.uniform(zb + 1.0, D - 1.0)
        p.box(x - 0.45, x + 0.45, H + 0.15, H + 0.6, z - 0.35, z + 0.35, "ore_silver", 2, top=3)
        p.cyl_y(x, z, 0.22, H + 0.6, H + 0.64, "iron", 0, seg=8)
    for k in range(6):
        x = -W + 2.5 + k * (2 * W - 5) / 5
        p.box(x - 0.6, x + 0.6, H + 0.15, H + 0.22, -0.4, 0.4, "glass", 3)
    return p


# ---- automated depot (20 x 12) ---------------------------------------------------------------------


def automated_depot(rng: random.Random) -> Prop:
    p = Prop()
    W, H = 9.85, 3.4
    zf, zk = -3.9, 5.85
    # A tall sealed high-bay: white panels on a dark plinth, a lit band near the top, rounded top edges.
    p.box(-W, W, 0.0, 0.3, zf, zk, "iron", 0, top=1)
    p.box(-W + 0.05, W - 0.05, 0.3, H, zf + 0.05, zk - 0.05, "plaster", 4, top=4)
    p.prism_x(-W + 0.05, W - 0.05, [(zf + 0.05, H), (zk - 0.05, H), (zk - 0.45, H + 0.4), (zf + 0.45, H + 0.4)],
              "plaster", [3, 4, 4, 4])
    p.box(-W + 0.03, W - 0.03, H - 0.7, H - 0.6, zf + 0.03, zk - 0.03, "blueprint", 4)
    # Panel joints on the long faces.
    for k in range(11):
        x = -W + 0.05 + k * (2 * W - 0.1) / 10
        p.box(x - 0.02, x + 0.02, 0.3, H - 0.7, zf + 0.03, zf + 0.05, "limestone", 3)
    # The drone port: a dark square opening framed in light, high on the front.
    p.box(-1.6, 1.6, 1.7, 2.6, zf + 0.02, zf + 0.06, "iron", 0)
    for x0, x1, y0, y1 in ((-1.7, 1.7, 1.62, 1.7), (-1.7, 1.7, 2.6, 2.68), (-1.7, -1.6, 1.7, 2.6), (1.6, 1.7, 1.7, 2.6)):
        p.box(x0, x1, y0, y1, zf + 0.01, zf + 0.06, "blueprint", 4)
    p.box(-1.2, 1.2, 1.65, 1.7, zf - 0.8, zf + 0.05, "plaster", 3, top=4)
    # A drone or two waiting on the landing shelf.
    for k in range(rng.randint(1, 2)):
        x = rng.uniform(-0.8, 0.8)
        p.box(x - 0.16, x + 0.16, 1.7, 1.78, zf - 0.5, zf - 0.2, "plaster", 4)
        for dx in (-0.16, 0.16):
            for dz in (-0.5, -0.2):
                p.cyl_y(x + dx, zf + dz, 0.07, 1.78, 1.8, "iron", 1, seg=6)
    # The conveyor portal at ground level, off to one side, a belt running out to a loading pad.
    xc = rng.choice((-1, 1)) * (W - 3.0)
    p.box(xc - 0.8, xc + 0.8, 0.3, 1.2, zf + 0.02, zf + 0.06, "iron", 0)
    p.box(xc - 0.9, xc + 0.9, 1.2, 1.28, zf + 0.01, zf + 0.06, "blueprint", 4)
    p.box(xc - 0.5, xc + 0.5, 0.0, 0.5, zf - 1.4, zf + 0.02, "ore_steel", 2, top=0)
    p.box(xc - 0.45, xc + 0.45, 0.5, 0.52, zf - 1.4, zf + 0.02, "iron", 0)
    p.box(xc - 0.8, xc + 0.8, 0.0, 0.03, zf - 2.05, zf - 1.4, "blueprint", 3)
    for k in range(rng.randint(1, 3)):
        z = zf - 0.3 - k * 0.45
        p.box(xc - 0.25, xc + 0.25, 0.52, 0.8, z - 0.18, z + 0.18, "plaster", 3)
    return p


# ---- frames: the foundation and the first walls ----------------------------------------------------


def storage_frame(width: float, depth: float, height: float, wall: str, post: str):
    """Being built: the footprint's foundation laid, corner and wall posts up to part height, a course or two of
    the walls, a scaffold pole at each corner and a stack of material."""

    def make(rng: random.Random) -> Prop:
        p = Prop()
        w, d = width / 2, depth / 2
        p.box(-w, w, 0.0, 0.1, -d, d, "stone_wall", 2, top=3)
        h = height * 0.45
        n = max(2, int(round(width / 2.0)))
        for k in range(n + 1):
            x = -w + k * width / n
            for z in (-d, d):
                p.box(x - 0.06, x + 0.06, 0.1, h, z - 0.06, z + 0.06, post, 1)
        m = max(1, int(round(depth / 2.0)))
        for k in range(1, m):
            z = -d + k * depth / m
            for x in (-w, w):
                p.box(x - 0.06, x + 0.06, 0.1, h, z - 0.06, z + 0.06, post, 1)
        for x0, x1, z0, z1 in ((-w, w, -d, -d + 0.1), (-w, w, d - 0.1, d), (-w, -w + 0.1, -d, d), (w - 0.1, w, -d, d)):
            p.box(x0, x1, 0.1, 0.1 + h * 0.35, z0, z1, wall, 2, top=3)
        for x in (-w + 0.12, w - 0.12):
            for z in (-d + 0.12, d - 0.12):
                p.cyl_y(x, z, 0.03, 0.0, h + 0.4, "wood_pale", 2, seg=5)
        x = rng.uniform(-w + 0.5, w - 0.5)
        for k in range(3):
            p.box(x - 0.35 + k * 0.05, x + 0.35 - k * 0.05, 0.1 + k * 0.1, 0.2 + k * 0.1, -d + 0.2, -d + 0.5, wall, 2)
        return p

    return make


FAMILIES = {
    "Granary": granary,
    "Storehouse": storehouse,
    "Horreum": horreum,
    "TitheBarn": tithe_barn,
    "Warehouse": warehouse,
    "DistributionCentre": distribution_centre,
    "AutomatedDepot": automated_depot,
    "Frame_Granary": storage_frame(1.9, 1.9, 1.9, "plank", "timber_dark"),
    "Frame_Storehouse": storage_frame(3.8, 2.8, 1.5, "daub", "bark"),
    "Frame_Horreum": storage_frame(11.8, 5.8, 2.9, "plaster", "timber_dark"),
    "Frame_TitheBarn": storage_frame(19.6, 6.8, 4.0, "stone_wall", "timber_dark"),
    "Frame_Warehouse": storage_frame(23.6, 9.6, 3.7, "roof_tile", "iron"),
    "Frame_DistributionCentre": storage_frame(27.7, 11.7, 3.0, "limestone", "ore_steel"),
    "Frame_AutomatedDepot": storage_frame(19.7, 11.7, 3.8, "plaster", "ore_steel"),
    "Blueprint_Granary": blueprint_outline(1.9, 1.9, 1.9),
    "Blueprint_Storehouse": blueprint_outline(3.8, 2.8, 1.5),
    "Blueprint_Horreum": blueprint_outline(11.8, 5.8, 2.9),
    "Blueprint_TitheBarn": blueprint_outline(19.6, 7.8, 4.0),
    "Blueprint_Warehouse": blueprint_outline(23.6, 9.6, 3.7),
    "Blueprint_DistributionCentre": blueprint_outline(27.7, 11.7, 3.0),
    "Blueprint_AutomatedDepot": blueprint_outline(19.7, 11.7, 3.8),
}

