"""Village wells and the town pump, each with a look per age (`Well`, `Well_<Era>`, `WaterPump`, ...).

The well comes with farming villages and stays in the street from then on, so each later age draws it the way
that age really drew water; the pump comes with town sanitation in the industrial age. A look serves its own age
and later ones up to the next look (simWorld.Host Assets/Scripts/EraLooks.cs); the bare family is the earliest.

Authored like recipes/era_props.py: Unity axes, x across, y up, z along, footprint centred, front toward -z.
Water is drawn with the glass swatch, as the irrigation channel's is (terrain water is not in the prop atlas).

- Well (farming): a timber-cribbed pit well, a log windlass on two forked posts, a rope and a wooden bucket.
- Bronze: a mud-brick curb under a shaduf, the counterweighted sweep pole of Egypt and Mesopotamia.
- Classical: a Roman puteal, a carved stone drum on a paved step, an iron arch with a pulley, a water jar.
- Medieval: a round fieldstone well with a roofed windlass frame and a crank.
- Industrial: a brick well under a cast-iron frame with a flywheel crank and a hinged iron lid.
- Information: a concrete well head capped over a borehole, a small electric pump box and a tap.
- Exotic: a sealed white water column with a lit ring and a basin at its foot.
- WaterPump (industrial): a cast-iron parish pump with a curved handle over a stone trough.
- WaterPump Information: a steel street standpipe and drinking fountain on a concrete pad.
- WaterPump Exotic: a white dispenser pillar with a lit ring over a round basin.
"""

from __future__ import annotations

import math
import random

from recipes.era_props import Prop, _dome, _glow, _jitter, _rod, blueprint_outline


def _ring(p: Prop, r0: float, r1: float, y0: float, y1: float, swatch: str, shade=2, seg: int = 12, top=None) -> None:
    """A hollow round curb: outer radius r0, inner r1, from y0 to y1, open in the middle so the water shows."""
    def ring(r, y):
        return [p.v(r * math.cos(2 * math.pi * i / seg), y, r * math.sin(2 * math.pi * i / seg)) for i in range(seg)]

    ob, ot, ib, it = ring(r0, y0), ring(r0, y1), ring(r1, y0), ring(r1, y1)
    for i in range(seg):
        j = (i + 1) % seg
        p.face([ob[i], ob[j], ot[j], ot[i]], swatch, shade)
        p.face([ib[j], ib[i], it[i], it[j]], swatch, max(0, shade - 1))
        p.face([ot[i], ot[j], it[j], it[i]], swatch, shade if top is None else top)
        p.face([ob[j], ob[i], ib[i], ib[j]], swatch, max(0, shade - 1))


def _bucket(p: Prop, x: float, y: float, z: float, swatch="plank", band="iron", r=0.06) -> None:
    p.cyl_y(x, z, r * 0.85, y, y + r * 1.5, swatch, 2, seg=7, r1=r, top=1)
    p.cyl_y(x, z, r * 0.93, y + r * 1.15, y + r * 1.27, band, 0, seg=7)


def _windlass(p: Prop, x0: float, x1: float, y: float, r: float, swatch: str, shade: int, crank: str) -> None:
    p.cyl_x(x0, x1, y, 0.0, r, swatch, shade, seg=7)
    # The crank on the +x end: an arm and a handle.
    p.box(x1, x1 + 0.025, y - 0.02, y + 0.13, -0.02, 0.02, crank, 1)
    p.cyl_x(x1 + 0.025, x1 + 0.1, y + 0.11, 0.0, 0.016, crank, 1, seg=5)


# ---- the well ---------------------------------------------------------------------------------


def well_farming(rng: random.Random) -> Prop:
    p = Prop()
    # A square crib of logs laid alternately, notched at the corners, around a dark pit.
    w = 0.3
    y = 0.0
    for k in range(4):
        h = 0.075
        if k % 2 == 0:
            for z in (-w, w):
                p.cyl_x(-w - 0.06, w + 0.06, y + h / 2, z, h / 2, "bark", 2 + (k % 2), seg=6)
        else:
            for x in (-w, w):
                p.cyl_z(-w - 0.06, w + 0.06, x, y + h / 2, h / 2, "bark", 2, seg=6)
        y += h * 0.92
    p.cyl_y(0.0, 0.0, 0.26, 0.11, 0.12, "glass", 1, seg=10, top=1)
    p.box(-w + 0.03, w - 0.03, 0.0, 0.11, -w + 0.03, w - 0.03, "soil", 0)
    # Two forked posts carry a log windlass with a crank.
    for x in (-0.36, 0.36):
        p.cyl_y(x, 0.0, 0.035, 0.0, 0.62, "bark", 1, seg=6)
        for s in (-1, 1):
            _rod(p, (x, 0.58, 0.0), (x, 0.68, s * 0.05), 0.014, "bark", 1)
    _windlass(p, -0.36, 0.36, 0.6, 0.045, "wood_pale", 2, "timber_dark")
    p.box(-0.006, 0.006, 0.28, 0.56, -0.006, 0.006, "hide", 3)
    _bucket(p, 0.0, 0.2, 0.0, "plank", "bark")
    # A second bucket set down on the crib, on some wells.
    if rng.random() < 0.6:
        _bucket(p, w + 0.02, 0.3, -w + 0.05 + _jitter(rng, 0.05), "plank", "bark", r=0.055)
    return p


def well_bronze(rng: random.Random) -> Prop:
    p = Prop()
    # A round curb of mud brick, plastered at the lip.
    p.cyl_y(0.0, 0.0, 0.2, 0.0, 0.16, "glass", 1, seg=10, top=1)
    _ring(p, 0.27, 0.2, 0.0, 0.26, "daub", 2, seg=10, top=3)
    _ring(p, 0.29, 0.2, 0.26, 0.3, "plaster", 2, seg=10, top=3)
    # The shaduf: two posts and a cross-beam, a long sweep pivoting on it, a stone counterweight on the short end
    # resting low and a leather bucket hanging from the raised long end over the water.
    for z in (-0.1, 0.1):
        p.cyl_y(-0.4, z, 0.032, 0.0, 0.72, "bark", 1, seg=6)
    p.cyl_z(-0.14, 0.14, -0.4, 0.72, 0.025, "bark", 1, seg=6)
    piv = (-0.4, 0.74, 0.0)
    long_end = (0.02, 1.0, 0.0)
    d = [long_end[i] - piv[i] for i in range(3)]
    short_end = tuple(piv[i] - d[i] * 0.5 for i in range(3))
    _rod(p, short_end, long_end, 0.02, "wood_pale", 2)
    p.rock(rng, short_end[0], short_end[1] - 0.1, short_end[2], 0.14, 0.14, 0.13, "granite", 2)
    p.box(long_end[0] - 0.006, long_end[0] + 0.006, 0.44, long_end[1], long_end[2] - 0.006, long_end[2] + 0.006,
          "hide", 3)
    p.cyl_y(long_end[0], long_end[2], 0.05, 0.34, 0.45, "hide", 2, seg=7, r1=0.06)
    # Clay water jars by the curb.
    for k in range(rng.randint(1, 2)):
        a = rng.uniform(-0.5, 0.9)
        x, z = 0.36 * math.cos(a), 0.3 + 0.08 * math.sin(a)
        p.cyl_y(x, z, 0.05, 0.0, 0.1, "roof_tile", 2, seg=7, r1=0.08)
        p.cyl_y(x, z, 0.08, 0.1, 0.18, "roof_tile", 2, seg=7, r1=0.035, top=1)
    return p


def well_classical(rng: random.Random) -> Prop:
    p = Prop()
    # A square paved step, then the puteal: a carved stone drum with a moulded foot and lip.
    p.box(-0.42, 0.42, 0.0, 0.06, -0.42, 0.42, "stone_wall", 2, top=3)
    p.cyl_y(0.0, 0.0, 0.2, 0.06, 0.3, "glass", 1, seg=12, top=1)
    _ring(p, 0.29, 0.2, 0.06, 0.1, "limestone", 3, top=4)
    _ring(p, 0.26, 0.2, 0.1, 0.36, "limestone", 4)
    _ring(p, 0.265, 0.25, 0.2, 0.24, "limestone", 2)
    _ring(p, 0.29, 0.2, 0.36, 0.41, "limestone", 3, top=4)
    # A wrought-iron arch with a pulley wheel.
    for x in (-0.27, 0.27):
        p.box(x - 0.015, x + 0.015, 0.41, 0.84, -0.015, 0.015, "iron", 0)
    p.box(-0.285, 0.285, 0.84, 0.87, -0.018, 0.018, "iron", 0)
    p.cyl_z(-0.02, 0.02, 0.0, 0.78, 0.05, "iron", 1, seg=8)
    p.box(-0.005, 0.005, 0.5, 0.78, 0.04, 0.05, "hide", 3)
    _bucket(p, 0.0, 0.42, 0.045, "copper", "iron", r=0.05)
    # A terracotta jar standing on the step.
    x, z = rng.choice((-0.33, 0.33)), -0.32
    p.cyl_y(x, z, 0.045, 0.06, 0.12, "roof_tile", 2, seg=8, r1=0.075)
    p.cyl_y(x, z, 0.075, 0.12, 0.22, "roof_tile", 2, seg=8, r1=0.03, top=1)
    return p


def well_medieval(rng: random.Random) -> Prop:
    p = Prop()
    # A round well of coursed fieldstone, capped with a dressed rim.
    p.cyl_y(0.0, 0.0, 0.23, 0.0, 0.24, "glass", 1, seg=10, top=1)
    for k in range(3):
        _ring(p, 0.3 - 0.005 * k, 0.23, 0.11 * k, 0.11 * (k + 1), "stone_wall", 1 + (k % 2), seg=10)
    _ring(p, 0.32, 0.23, 0.33, 0.38, "granite", 3, seg=10, top=3)
    # Two posts, a windlass with a crank, and a small pitched roof of shingles over it.
    for x in (-0.3, 0.3):
        p.box(x - 0.03, x + 0.03, 0.3, 0.92, -0.03, 0.03, "timber_dark", 1)
    _windlass(p, -0.3, 0.3, 0.68, 0.04, "plank", 2, "iron")
    p.box(-0.006, 0.006, 0.44, 0.64, -0.006, 0.006, "hide", 3)
    _bucket(p, 0.0, 0.34, 0.0, "plank", "iron")
    p.box(-0.04, 0.04, 0.92, 0.96, -0.24, 0.24, "timber_dark", 1)
    prof = [(-0.3, 0.88), (0.3, 0.88), (0.0, 1.14)]
    roof = rng.choice(("thatch", "plank"))
    p.prism_x(-0.4, 0.4, [(z, y) for z, y in prof], roof, [2, 3, 1])
    p.box(-0.41, 0.41, 1.12, 1.16, -0.02, 0.02, "timber_dark", 0)
    return p


def well_industrial(rng: random.Random) -> Prop:
    p = Prop()
    # A brick curb with a stone coping, a cast-iron A-frame and a flywheel crank, an iron lid half open.
    p.cyl_y(0.0, 0.0, 0.24, 0.0, 0.26, "glass", 1, seg=12, top=1)
    _ring(p, 0.3, 0.24, 0.0, 0.34, "roof_tile", 1)
    _ring(p, 0.32, 0.24, 0.34, 0.39, "stone_wall", 2, top=3)
    p.box(-0.26, 0.0, 0.39, 0.41, -0.22, 0.22, "iron", 0, top=1)
    for x in (-0.3, 0.3):
        _rod(p, (x, 0.39, -0.18), (x, 0.92, 0.0), 0.018, "iron", 0)
        _rod(p, (x, 0.39, 0.18), (x, 0.92, 0.0), 0.018, "iron", 0)
    _windlass(p, -0.31, 0.31, 0.9, 0.035, "iron", 1, "iron")
    # The flywheel: a rim and four spokes on the crank end.
    cx = 0.36
    for k in range(10):
        a0, a1 = 2 * math.pi * k / 10, 2 * math.pi * (k + 1) / 10
        _rod(p, (cx, 0.9 + 0.16 * math.sin(a0), 0.16 * math.cos(a0)), (cx, 0.9 + 0.16 * math.sin(a1), 0.16 * math.cos(a1)),
             0.012, "iron", 1)
    for k in range(4):
        a = math.pi / 4 + k * math.pi / 2
        _rod(p, (cx, 0.9, 0.0), (cx, 0.9 + 0.16 * math.sin(a), 0.16 * math.cos(a)), 0.007, "iron", 1)
    p.box(-0.005, 0.005, 0.5, 0.87, -0.005, 0.005, "iron", 2)
    _bucket(p, 0.06, 0.4, 0.06, "ore_steel", "iron", r=0.055)
    return p


def well_modern(rng: random.Random) -> Prop:
    p = Prop()
    # A concrete well head over a borehole: a raised round cap with a bolted hatch, an electric pump box on its
    # side and a steel pipe to a tap with a drain below.
    p.box(-0.4, 0.4, 0.0, 0.04, -0.4, 0.4, "limestone", 2, top=3)
    p.cyl_y(0.0, 0.0, 0.26, 0.04, 0.3, "limestone", 3, seg=12, top=4)
    p.cyl_y(0.0, 0.0, 0.16, 0.3, 0.32, "ore_steel", 2, seg=10, top=3)
    for k in range(6):
        a = 2 * math.pi * k / 6
        p.cyl_y(0.14 * math.cos(a), 0.14 * math.sin(a), 0.012, 0.32, 0.335, "iron", 1, seg=4)
    p.box(0.12, 0.34, 0.04, 0.3, 0.12, 0.32, rng.choice(("tunic", "leaf", "berry")), 2, top=3)
    p.box(0.14, 0.32, 0.22, 0.27, 0.11, 0.115, "glass", 1)
    _rod(p, (0.2, 0.3, 0.2), (0.2, 0.44, 0.2), 0.016, "ore_silver", 3)
    _rod(p, (0.2, 0.44, 0.2), (0.2, 0.44, -0.24), 0.016, "ore_silver", 3)
    _rod(p, (0.2, 0.44, -0.24), (0.2, 0.36, -0.24), 0.016, "ore_silver", 3)
    p.box(0.12, 0.28, 0.04, 0.06, -0.34, -0.16, "iron", 0)
    return p


def well_exotic(rng: random.Random) -> Prop:
    p = Prop()
    # A sealed water column: a white drum standing in a shallow round basin, a lit ring at its waist.
    p.cyl_y(0.0, 0.0, 0.37, 0.0, 0.06, "glass", 1, seg=14, top=1)
    _ring(p, 0.42, 0.37, 0.0, 0.09, "plaster", 3, seg=14, top=4)
    p.cyl_y(0.0, 0.0, 0.16, 0.06, 0.52, "plaster", 4, seg=12)
    p.cyl_y(0.0, 0.0, 0.17, 0.52, 0.56, "blueprint", 4, seg=12)
    p.cyl_y(0.0, 0.0, 0.16, 0.56, 0.72, "plaster", 4, seg=12)
    _dome(p, 0.0, 0.0, 0.16, 0.72, 0.08, "plaster", 4, rings=3, seg=12)
    # A spout of light over the basin where water is drawn.
    p.box(-0.04, 0.04, 0.36, 0.4, -0.3, -0.14, "plaster", 4)
    _glow(p, -0.025, 0.025, 0.34, 0.36, -0.29, -0.25)
    return p


def well_frame(rng: random.Random) -> Prop:
    p = Prop()
    # Being dug: a square pit with spoil heaped beside it, a shovel and a tripod over the hole.
    p.box(-0.26, 0.26, 0.0, 0.02, -0.26, 0.26, "soil", 0)
    p.mound(0.2, 0.16, 0.14, "soil", 1, x0=0.3, z0=0.25)
    p.mound(0.14, 0.1, 0.1, "soil", 2, x0=-0.32, z0=0.3)
    for k in range(3):
        a = 2 * math.pi * k / 3 + 0.3
        _rod(p, (0.33 * math.cos(a), 0.0, 0.33 * math.sin(a)), (0.0, 0.78, 0.0), 0.018, "wood_pale", 2)
    p.box(-0.005, 0.005, 0.3, 0.77, -0.005, 0.005, "hide", 3)
    _bucket(p, 0.0, 0.22, 0.0, "plank", "bark", r=0.05)
    _rod(p, (-0.36, 0.02, -0.3), (-0.12, 0.3, -0.36), 0.012, "wood_pale", 2)
    p.box(-0.42, -0.34, 0.0, 0.015, -0.33, -0.25, "iron", 1)
    return p


# ---- the town pump ----------------------------------------------------------------------------


def pump_industrial(rng: random.Random) -> Prop:
    p = Prop()
    # A cast-iron parish pump: a fluted column on a stone base, a spout over a stone trough, a curved handle.
    p.box(-0.42, 0.42, 0.0, 0.05, -0.38, 0.38, "stone_wall", 2, top=3)
    p.box(-0.18, 0.18, 0.05, 0.1, 0.06, 0.3, "granite", 3)
    p.cyl_y(0.0, 0.18, 0.08, 0.1, 0.18, "iron", 0, seg=8, r1=0.065)
    p.cyl_y(0.0, 0.18, 0.06, 0.18, 0.78, "iron", 1, seg=8)
    for y in (0.3, 0.6):
        p.cyl_y(0.0, 0.18, 0.068, y, y + 0.03, "iron", 0, seg=8)
    _dome(p, 0.0, 0.18, 0.07, 0.78, 0.08, "iron", 0, rings=2, seg=8)
    p.cyl_y(0.0, 0.18, 0.012, 0.86, 0.9, "iron", 0, seg=4)
    # The spout, out over the trough.
    _rod(p, (0.0, 0.44, 0.12), (0.0, 0.42, -0.04), 0.022, "iron", 0)
    p.cyl_y(0.0, -0.04, 0.02, 0.38, 0.42, "iron", 0, seg=6)
    # The handle: a pivot on the column's side, a long curved arm sweeping down.
    _rod(p, (0.06, 0.7, 0.18), (0.22, 0.74, 0.18), 0.016, "iron", 0)
    _rod(p, (0.22, 0.74, 0.18), (0.34, 0.6, 0.2), 0.014, "iron", 0)
    _rod(p, (0.34, 0.6, 0.2), (0.38, 0.44, 0.22), 0.014, "iron", 0)
    # The stone trough below the spout, holding water.
    p.box(-0.34, 0.34, 0.05, 0.1, -0.34, -0.08, "stone_wall", 1)
    for x0, x1, z0, z1 in ((-0.34, 0.34, -0.34, -0.29), (-0.34, 0.34, -0.13, -0.08), (-0.34, -0.29, -0.29, -0.13),
                           (0.29, 0.34, -0.29, -0.13)):
        p.box(x0, x1, 0.1, 0.25, z0, z1, "stone_wall", 2, top=3)
    p.box(-0.29, 0.29, 0.1, 0.2, -0.29, -0.13, "glass", 1, top=1)
    return p


def pump_modern(rng: random.Random) -> Prop:
    p = Prop()
    # A steel street standpipe and drinking fountain: a slim post with a push tap on a concrete pad and grid.
    p.box(-0.32, 0.32, 0.0, 0.04, -0.32, 0.32, "limestone", 3, top=4)
    p.box(-0.18, 0.18, 0.04, 0.045, -0.3, -0.08, "iron", 0)
    p.cyl_y(0.0, 0.08, 0.06, 0.04, 0.82, "ore_silver", 3, seg=10, top=4)
    p.cyl_y(0.0, 0.08, 0.065, 0.62, 0.66, rng.choice(("tunic", "leaf")), 2, seg=10)
    _rod(p, (0.0, 0.56, 0.04), (0.0, 0.55, -0.1), 0.014, "ore_silver", 3)
    p.box(-0.025, 0.025, 0.66, 0.7, 0.0, 0.04, "iron", 1)
    # A low bowl to drink from on the side.
    p.cyl_y(0.16, 0.08, 0.02, 0.04, 0.5, "ore_silver", 3, seg=6)
    p.cyl_y(0.16, 0.08, 0.06, 0.5, 0.56, "ore_silver", 3, seg=10, r1=0.09, top=1)
    return p


def pump_exotic(rng: random.Random) -> Prop:
    p = Prop()
    # A white dispenser pillar with a lit ring, standing in a round basin.
    p.cyl_y(0.0, 0.0, 0.31, 0.0, 0.07, "glass", 1, seg=14, top=1)
    _ring(p, 0.36, 0.31, 0.0, 0.1, "plaster", 3, seg=14, top=4)
    p.box(-0.1, 0.1, 0.08, 0.9, 0.04, 0.22, "plaster", 4)
    p.box(-0.105, 0.105, 0.62, 0.64, 0.035, 0.225, "blueprint", 4)
    p.box(-0.06, 0.06, 0.48, 0.5, -0.1, 0.04, "plaster", 4)
    _glow(p, -0.03, 0.03, 0.46, 0.48, -0.09, -0.05)
    return p


def pump_frame(rng: random.Random) -> Prop:
    p = Prop()
    # Being set: the stone base and trough laid, the iron column lying beside them.
    p.box(-0.42, 0.42, 0.0, 0.05, -0.38, 0.38, "stone_wall", 2, top=3)
    p.box(-0.34, 0.34, 0.05, 0.16, -0.34, -0.08, "stone_wall", 1, top=2)
    p.cyl_x(-0.3, 0.3, 0.11, 0.2, 0.06, "iron", 1, seg=8)
    p.box(-0.06, 0.06, 0.0, 0.2, 0.3, 0.42, "plank", 2)
    return p


FAMILIES = {
    "Well": well_farming,
    "Well_Bronze": well_bronze,
    "Well_Classical": well_classical,
    "Well_Medieval": well_medieval,
    "Well_Industrial": well_industrial,
    "Well_Information": well_modern,
    "Well_Exotic": well_exotic,
    "WaterPump": pump_industrial,
    "WaterPump_Information": pump_modern,
    "WaterPump_Exotic": pump_exotic,
    "Frame_Well": well_frame,
    "Blueprint_Well": blueprint_outline(0.9, 0.9, 0.9),
    "Frame_WaterPump": pump_frame,
    "Blueprint_WaterPump": blueprint_outline(0.84, 0.76, 0.9),
}
