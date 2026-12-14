"""Furniture and fixtures that change with the town's age, and the apothecary's bench.

Each family here is a defName family or an era look of one: `Bed_SticksAndStones_a..d` is the bed the
Host draws while the town is in the Stone Age, `Bed` itself is the look it falls back to (see
`Assets/Scripts/EraLooks.cs` in simWorld.Host). A look serves its own era and every later one up to the
next look, so a ladder only names the eras where the thing really changed.

Pieces are authored in Unity's axes through the kit Builder (recipes/kit_house.py): x across, y up, z
along, the footprint centred on the origin and resting on y = 0. A two-cell thing (Bed, Grave) runs
z in [-0.9, 0.9] with its head at -z, which is Blender +Y, where the shipped Bed and Grave put theirs.

Each look is drawn from how people really slept, buried and studied in that age, not from any game:

- Bed: a straw-and-hide pallet on the floor (Stone Age), a low timber frame with a straw tick and a
  wool blanket (farming villages to the Bronze Age), the shipped plank bed (Classical to Medieval), an
  iron bedstead with a sprung mattress (Industrial), an upholstered divan (Information onwards).
- Grave: an earth mound under a cairn (Stone Age, farming), a standing stele (Bronze, Classical), a
  plain round-topped headstone (Medieval), a headstone with a stone kerb round the plot (Industrial on).
- ResearchBench: an elder's log seat by a flat stone with tally sticks and a pot (Stone Age, farming),
  the shipped lectern (Bronze to Medieval), a laboratory bench with glassware (Industrial), a computer
  desk (Information onwards).
- DiningTable: a reed mat round a flat stone with log seats (Stone Age), the shipped trestle table and
  bench (farming to Medieval), a turned-leg table under a cloth with bentwood chairs (Industrial), a plain
  table on steel legs with upholstered chairs (Information onwards).
- TableButcher: a hide pegged out by a cutting stone, with meat drying on a pole rack (Stone Age), the
  shipped gallows and table (farming to Medieval), a shop counter with a chopping block and a hook rail
  (Industrial on). TableTailor: a treadle sewing machine and a dressmaker's form (Industrial on).
  TableStonecutter: a powered saw bench with a circular blade (Industrial on).
- Apothecary: a Medieval bench with mortar and pestle, a still over a brazier, scales and jars, as the
  core describes it ("A bench with mortar, still and scales").
"""

from __future__ import annotations

import math
import random

from recipes.kit_house import Builder


class Prop(Builder):
    """The kit Builder plus the round and irregular shapes furniture needs."""

    def cyl_y(self, cx, cz, r, y0, y1, swatch, shade=2, seg=6, top=None, r1=None):
        """An upright cylinder (or a frustum, with r1 the top radius)."""
        r1 = r if r1 is None else r1
        a = [self.v(cx + r * math.cos(2 * math.pi * i / seg), y0, cz + r * math.sin(2 * math.pi * i / seg)) for i in range(seg)]
        b = [self.v(cx + r1 * math.cos(2 * math.pi * i / seg), y1, cz + r1 * math.sin(2 * math.pi * i / seg)) for i in range(seg)]
        for i in range(seg):
            j = (i + 1) % seg
            self.face([a[i], a[j], b[j], b[i]], swatch, shade)
        self.face(list(reversed(a)), swatch, max(0, shade - 1))
        self.face(b, swatch, shade if top is None else top)

    def cyl_x(self, x0, x1, cy, cz, r, swatch, shade=2, seg=6):
        """A cylinder lying along x."""
        prof = [(cz + r * math.cos(2 * math.pi * i / seg), cy + r * math.sin(2 * math.pi * i / seg)) for i in range(seg)]
        self.prism_x(x0, x1, prof, swatch, [shade])

    def cyl_z(self, z0, z1, cx, cy, r, swatch, shade=2, seg=6):
        """A cylinder lying along z."""
        prof = [(cx + r * math.cos(2 * math.pi * i / seg), cy + r * math.sin(2 * math.pi * i / seg)) for i in range(seg)]
        self.prism_z(z0, z1, prof, swatch, [shade])

    def rock(self, rng, cx, cy, cz, sx, sy, sz, swatch, shade=2):
        """A rough stone: a box with its upper corners pulled in at random, so no two read the same."""
        b = len(self.verts)
        self.box(cx - sx / 2, cx + sx / 2, cy, cy + sy, cz - sz / 2, cz + sz / 2, swatch, shade, top=shade + 1)
        for k in range(b, len(self.verts)):
            x, y, z = self.verts[k]
            if y > cy + 1e-6:
                x += (cx - x) * rng.uniform(0.1, 0.45)
                z += (cz - z) * rng.uniform(0.1, 0.45)
                y -= sy * rng.uniform(0.0, 0.3)
            self.verts[k] = (x, y, z)

    def mound(self, w, h, length, swatch, shade=2, rings=4, seg=8, z0=0.0):
        """A long earth mound: a half-ellipsoid of half-width w, height h and half-length `length`."""
        rows = []
        for r in range(rings + 1):
            t = r / rings  # 0 at the ground ring, 1 at the crown
            phi = t * math.pi / 2
            rw, rl, y = w * math.cos(phi), length * math.cos(phi), h * math.sin(phi)
            if r == rings:
                rows.append([self.v(0.0, h, z0)])
                break
            rows.append([self.v(rw * math.cos(2 * math.pi * i / seg), y, z0 + rl * math.sin(2 * math.pi * i / seg)) for i in range(seg)])
        for r in range(rings):
            lo, hi = rows[r], rows[r + 1]
            for i in range(seg):
                j = (i + 1) % seg
                s = shade + (1 if r >= rings - 2 else 0)
                if len(hi) == 1:
                    self.face([lo[i], lo[j], hi[0]], swatch, s)
                else:
                    self.face([lo[i], lo[j], hi[j], hi[i]], swatch, s)
        self.face(list(reversed(rows[0])), swatch, max(0, shade - 1))


def _jitter(rng: random.Random, span: float) -> float:
    return rng.uniform(-span, span)


# ---------------------------------------------------------------- beds (1x2, head at -z)


def bed_stone_age(rng: random.Random) -> Prop:
    p = Prop()
    # Two split logs kerb the bedding, as they did a hut's sleeping place, so the straw stays put.
    for x in (-0.4, 0.4):
        p.cyl_z(-0.86, 0.86, x + _jitter(rng, 0.02), 0.06, 0.06, "bark", 1, seg=5)
    # A thick bed of straw and bracken, then a hide thrown over most of it.
    p.box(-0.34, 0.34, 0.0, 0.09, -0.82, 0.82, "thatch", 2, top=3)
    hx = rng.uniform(0.27, 0.31)
    p.box(-hx, hx, 0.09, 0.12, -0.55 + _jitter(rng, 0.04), 0.7, "hide", 2, top=3)
    # A rolled fur for a pillow at the head.
    p.cyl_x(-0.25, 0.25, 0.15, -0.66, 0.07, "hide", 1)
    return p


def bed_farming(rng: random.Random) -> Prop:
    p = Prop()
    # A low frame of split timber on four stubby legs.
    for x in (-0.38, 0.38):
        for z in (-0.82, 0.82):
            p.box(x - 0.05, x + 0.05, 0.0, 0.24 if z < 0 else 0.2, z - 0.05, z + 0.05, "timber_dark", 2)
    for x in (-0.38, 0.38):
        p.box(x - 0.04, x + 0.04, 0.12, 0.2, -0.78, 0.78, "plank", 1)
    for z in (-0.82, 0.82):
        p.box(-0.34, 0.34, 0.12, 0.2, z - 0.04, z + 0.04, "plank", 1)
    # A linen tick stuffed with straw, plump in the middle, and a wool blanket over the lower half.
    p.box(-0.35, 0.35, 0.18, 0.3, -0.78, 0.78, "plaster", 2, top=3)
    p.box(-0.37, 0.37, 0.3, 0.33, -0.1 + _jitter(rng, 0.06), 0.8, rng.choice(["tunic", "wattle", "hide"]), 2, top=3)
    p.box(-0.22, 0.22, 0.3, 0.38, -0.74, -0.52, "plaster", 3, top=4)
    return p


def bed_industrial(rng: random.Random) -> Prop:
    p = Prop()
    # An iron bedstead: four posts, a taller head end with a top rail and spindles.
    for x in (-0.42, 0.42):
        p.cyl_y(x, -0.85, 0.03, 0.0, 0.82, "iron", 1, seg=5, top=2)
        p.cyl_y(x, 0.85, 0.03, 0.0, 0.56, "iron", 1, seg=5, top=2)
        p.cyl_z(-0.85, 0.85, x, 0.22, 0.02, "iron", 1, seg=4)
    for z, top in ((-0.85, 0.78), (0.85, 0.52)):
        p.cyl_x(-0.42, 0.42, top, z, 0.02, "iron", 2, seg=4)
        p.cyl_x(-0.42, 0.42, 0.3, z, 0.02, "iron", 1, seg=4)
        for x in (-0.2, 0.0, 0.2):
            p.box(x - 0.012, x + 0.012, 0.3, top, z - 0.012, z + 0.012, "iron", 1)
    # A thick ticking mattress, a white sheet turned down, a pillow and a coloured counterpane.
    p.box(-0.39, 0.39, 0.22, 0.38, -0.81, 0.81, "limestone", 3, top=4)
    p.box(-0.41, 0.41, 0.38, 0.41, -0.35 + _jitter(rng, 0.05), 0.82, rng.choice(["tunic", "berry", "headgear"]), 2, top=3)
    p.box(-0.4, 0.4, 0.38, 0.42, -0.45, -0.32, "plaster", 4)
    p.box(-0.27, 0.27, 0.38, 0.47, -0.78, -0.56, "plaster", 4, top=4)
    return p


def bed_modern(rng: random.Random) -> Prop:
    p = Prop()
    # An upholstered divan base on short feet, a deep mattress, a duvet and a padded headboard.
    for x in (-0.38, 0.38):
        for z in (-0.78, 0.78):
            p.box(x - 0.03, x + 0.03, 0.0, 0.06, z - 0.03, z + 0.03, "timber_dark", 1)
    base = rng.choice(["granite", "ore_steel", "tunic"])
    p.box(-0.44, 0.44, 0.06, 0.26, -0.84, 0.86, base, 1, top=2)
    p.box(-0.43, 0.43, 0.26, 0.42, -0.82, 0.84, "plaster", 4)
    p.box(-0.45, 0.45, 0.42, 0.46, -0.3 + _jitter(rng, 0.05), 0.87, rng.choice(["berry", "tunic", "leaf_dry", "wood_pale"]), 3, top=3)
    p.box(-0.46, 0.46, 0.06, 0.92, -0.9, -0.84, base, 2, front=2)
    for x in (-0.2, 0.2):
        p.box(x - 0.17, x + 0.17, 0.42, 0.53, -0.8, -0.6, "plaster", 4)
    return p


# ---------------------------------------------------------------- graves (1x2, head at -z)


def grave_cairn(rng: random.Random) -> Prop:
    p = Prop()
    p.mound(0.38, 0.22, 0.8, "soil", 2)
    # Stones piled at the head, and a few more laid along the mound.
    for k in range(6):
        size = rng.uniform(0.18, 0.26) - 0.02 * k
        p.rock(rng, _jitter(rng, 0.14 - 0.02 * k), 0.06 + 0.05 * k, -0.62 + _jitter(rng, 0.1), size, rng.uniform(0.12, 0.18), size, "granite", 2)
    for i in range(4):
        z = -0.25 + i * 0.28 + _jitter(rng, 0.05)
        p.rock(rng, _jitter(rng, 0.08), 0.12 + 0.08 * math.cos(z), z, 0.12, 0.08, 0.12, "granite", 2)
    return p


def grave_stele(rng: random.Random) -> Prop:
    p = Prop()
    p.mound(0.36, 0.14, 0.72, "soil", 2, z0=0.08)
    # A standing slab of dressed stone, a little narrower at the top, on a footing block.
    p.box(-0.22, 0.22, 0.0, 0.08, -0.84, -0.66, "limestone", 1, top=2)
    w0, w1 = 0.15, 0.12 + _jitter(rng, 0.01)
    p.prism_z(-0.8, -0.71, [(-w0, 0.08), (w0, 0.08), (w1, 0.82), (0.0, 0.9), (-w1, 0.82)], "limestone", [2, 3, 3, 3, 2])
    # A carved band where the name would go.
    p.box(-0.11, 0.11, 0.55, 0.62, -0.72, -0.705, "stone_wall", 1)
    return p


def grave_headstone(rng: random.Random) -> Prop:
    p = Prop()
    p.mound(0.34, 0.1, 0.7, "soil", 2, z0=0.05)
    # A round-topped headstone.
    arc = [(0.17 * math.cos(math.pi * i / 6), 0.5 + 0.17 * math.sin(math.pi * i / 6)) for i in range(7)]
    prof = [(-0.17, 0.0), (0.17, 0.0)] + arc
    p.prism_z(-0.82, -0.74, prof, rng.choice(["limestone", "granite", "sandstone"]), [2, 2, 3])
    return p


def grave_kerbed(rng: random.Random) -> Prop:
    p = Prop()
    stone = rng.choice(["granite", "limestone"])
    # A stone kerb round the plot, filled with chippings, and a headstone on a plinth.
    for x in (-0.4, 0.4):
        p.box(x - 0.05, x + 0.05, 0.0, 0.12, -0.72, 0.88, stone, 2, top=3)
    p.box(-0.35, 0.35, 0.0, 0.12, 0.83, 0.88, stone, 2, top=3)
    p.box(-0.35, 0.35, 0.0, 0.07, -0.72, 0.83, rng.choice(["ore_rock", "limestone", "leaf"]), 3)
    p.box(-0.45, 0.45, 0.0, 0.12, -0.9, -0.72, stone, 2, top=3)
    arc = [(0.2 * math.cos(math.pi * i / 6), 0.6 + 0.1 * math.sin(math.pi * i / 6)) for i in range(7)]
    p.prism_z(-0.86, -0.77, [(-0.2, 0.12), (0.2, 0.12)] + arc, stone, [3, 3, 3])
    # A small vase of flowers on the plinth.
    p.cyl_y(0.32, -0.81, 0.04, 0.12, 0.22, "iron", 2, seg=5)
    p.cyl_y(0.32, -0.81, 0.03, 0.22, 0.29, rng.choice(["berry", "ore_gold", "plaster"]), 3, seg=5, r1=0.07)
    return p


# ---------------------------------------------------------------- research bench (1x1, front at -z)


def research_stone_age(rng: random.Random) -> Prop:
    p = Prop()
    # An elder's seat: a sawn log on end, and a flat stone in front of it to lay things out on.
    p.cyl_y(0.0, 0.28, 0.15, 0.0, 0.34, "bark", 1, seg=7, top=3)
    p.rock(rng, 0.0, 0.0, -0.18, 0.62, 0.16, 0.38, "granite", 2)
    # Notched tally sticks bundled on the stone, a few loose, and a clay pot beside it.
    for i in range(4):
        x = -0.18 + i * 0.07 + _jitter(rng, 0.01)
        p.box(x - 0.012, x + 0.012, 0.15, 0.175, -0.3, -0.06, "wood_pale", 3)
    p.cyl_y(0.22, -0.16, 0.05, 0.15, 0.17, "ore_rock", 2, seg=5)
    p.cyl_y(-0.36, 0.0, 0.08, 0.0, 0.18, "daub", 2, seg=6, r1=0.06)
    # A hide spread under the seat.
    p.box(-0.4, 0.4, 0.0, 0.02, 0.05, 0.45, "hide", 2, top=3)
    return p


def research_laboratory(rng: random.Random) -> Prop:
    p = Prop()
    # A heavy laboratory bench: thick wooden top on a cabinet, a shelf of reagents at the back.
    p.box(-0.46, 0.46, 0.0, 0.66, -0.2, 0.36, "timber_dark", 1, front=2)
    p.box(-0.48, 0.48, 0.66, 0.72, -0.24, 0.38, "timber_dark", 2, top=3)
    p.box(-0.46, 0.46, 0.72, 1.12, 0.32, 0.38, "plank", 1)
    p.box(-0.46, 0.46, 0.92, 0.95, 0.2, 0.36, "plank", 2)
    for i in range(5):
        x = -0.36 + i * 0.18
        p.cyl_y(x, 0.27, 0.035, 0.95, 1.05, rng.choice(["ore_silver", "copper", "berry", "plaster"]), 3, seg=5)
    # Flasks and a retort stand, and a brass microscope.
    p.cyl_y(-0.28, 0.0, 0.07, 0.72, 0.8, "ore_silver", 3, seg=6, r1=0.025)
    p.cyl_y(-0.28, 0.0, 0.022, 0.8, 0.9, "ore_silver", 3, seg=5)
    p.cyl_y(-0.1, 0.08, 0.045, 0.72, 0.88, "ore_silver", 3, seg=6)
    p.cyl_y(0.06, 0.12, 0.012, 0.72, 1.0, "iron", 1, seg=4)
    p.cyl_x(0.0, 0.14, 0.96, 0.12, 0.02, "iron", 1, seg=4)
    p.box(0.22, 0.36, 0.72, 0.75, -0.06, 0.08, "copper", 2)
    p.cyl_y(0.29, 0.06, 0.022, 0.75, 0.9, "copper", 3, seg=5)
    p.box(0.25, 0.33, 0.9, 0.95, -0.02, 0.06, "copper", 2)
    # A stool at the front.
    p.cyl_y(0.0, -0.42, 0.13, 0.42, 0.47, "plank", 2, seg=6, top=3)
    p.cyl_y(0.0, -0.42, 0.03, 0.0, 0.42, "iron", 1, seg=4)
    return p


def research_computer(rng: random.Random) -> Prop:
    p = Prop()
    top = rng.choice(["plaster", "wood_pale", "plank"])
    # A desk: a pale top on metal legs and a drawer pedestal.
    p.box(-0.48, 0.48, 0.66, 0.7, -0.08, 0.4, top, 3, top=4)
    for x in (-0.44, 0.44):
        p.box(x - 0.02, x + 0.02, 0.0, 0.66, -0.05, 0.37, "iron", 1)
    p.box(0.18, 0.42, 0.0, 0.66, 0.0, 0.36, "ore_steel", 2, front=3)
    # A monitor on a stand, a keyboard, and a second, smaller screen.
    p.box(-0.04, 0.04, 0.7, 0.86, 0.26, 0.3, "iron", 1)
    p.box(-0.26, 0.26, 0.82, 1.12, 0.24, 0.28, "iron", 0)
    p.box(-0.24, 0.24, 0.84, 1.1, 0.236, 0.24, "glass", 4)
    p.box(-0.18, 0.12, 0.7, 0.72, 0.02, 0.14, "iron", 1)
    p.box(0.3, 0.42, 0.7, 0.86, 0.06, 0.16, "iron", 0)
    # An office chair at the front: a five-foot base, a column, a seat and a back.
    p.cyl_y(0.0, -0.35, 0.18, 0.0, 0.05, "iron", 0, seg=5)
    p.cyl_y(0.0, -0.35, 0.025, 0.05, 0.42, "iron", 1, seg=4)
    chair = rng.choice(["tunic", "granite", "berry"])
    p.box(-0.18, 0.18, 0.42, 0.48, -0.53, -0.17, chair, 2, top=3)
    p.box(-0.17, 0.17, 0.5, 0.92, -0.58, -0.52, chair, 2)
    return p


# ---------------------------------------------------------------- apothecary (1x1, front at -z)


def apothecary(rng: random.Random) -> Prop:
    return _apothecary(rng, full=True)


def apothecary_frame(rng: random.Random) -> Prop:
    return _apothecary(rng, full=False)


def _apothecary(rng: random.Random, full: bool) -> Prop:
    p = Prop()
    # A trestle bench, with a back board and two shelves.
    for x in (-0.42, 0.42):
        for z in (-0.25, 0.28):
            p.box(x - 0.035, x + 0.035, 0.0, 0.62, z - 0.035, z + 0.035, "timber_dark", 2)
    p.box(-0.42, 0.42, 0.14, 0.17, -0.25, 0.28, "timber_dark", 1)
    if not full:
        # The frame: legs, a stretcher and the uprights of the back, before the top and the shelves.
        for x in (-0.42, 0.42):
            p.box(x - 0.03, x + 0.03, 0.62, 1.35, 0.25, 0.31, "plank", 2)
        p.box(-0.45, 0.45, 0.58, 0.62, -0.28, -0.24, "plank", 2)
        p.box(-0.45, 0.45, 0.58, 0.62, 0.27, 0.31, "plank", 2)
        return p
    p.box(-0.48, 0.48, 0.62, 0.68, -0.3, 0.34, "plank", 2, top=3)
    p.box(-0.46, 0.46, 0.68, 1.35, 0.33, 0.38, "plank", 1)
    for y in (0.98, 1.24):
        p.box(-0.46, 0.46, y, y + 0.03, 0.2, 0.36, "plank", 2, top=3)
        for i in range(5):
            x = -0.36 + i * 0.18 + _jitter(rng, 0.02)
            if rng.random() < 0.85:
                p.cyl_y(x, 0.28, 0.04, y + 0.03, y + 0.03 + rng.uniform(0.08, 0.13), rng.choice(["daub", "ore_silver", "copper", "ore_rock", "glass"]), 3, seg=5)
    # Bunches of herbs drying from the top board.
    for i in range(4):
        x = -0.33 + i * 0.22 + _jitter(rng, 0.02)
        p.box(x - 0.005, x + 0.005, 1.15, 1.33, 0.12, 0.13, "wattle", 1)
        p.cyl_y(x, 0.125, 0.045, 1.0, 1.15, rng.choice(["leaf_dry", "leaf", "moss"]), 2, seg=5, r1=0.015)
    p.box(-0.46, 0.46, 1.33, 1.36, 0.1, 0.38, "plank", 2, top=3)
    # A stone mortar with its pestle.
    p.cyl_y(-0.28, -0.08, 0.09, 0.68, 0.8, "granite", 2, seg=7, top=1)
    p.cyl_y(-0.25, -0.08, 0.018, 0.8, 0.9, "granite", 3, seg=4)
    # A small still: a copper pot over a brazier, its pipe running to a jar.
    p.cyl_y(0.15, 0.04, 0.09, 0.68, 0.74, "iron", 1, seg=6)
    p.cyl_y(0.15, 0.04, 0.08, 0.74, 0.9, "copper", 2, seg=7, r1=0.05)
    p.cyl_y(0.15, 0.04, 0.03, 0.9, 0.97, "copper", 3, seg=5, r1=0.015)
    p.box(0.15, 0.36, 0.95, 0.97, 0.03, 0.05, "copper", 2)
    p.cyl_y(0.36, -0.05, 0.05, 0.68, 0.84, "ore_silver", 3, seg=6, r1=0.03)
    # A balance: a post, a beam and two pans.
    p.box(-0.06, -0.04, 0.68, 0.88, -0.2, -0.18, "copper", 2)
    p.box(-0.16, 0.06, 0.88, 0.9, -0.2, -0.18, "copper", 2)
    for x in (-0.15, 0.05):
        p.cyl_y(x, -0.19, 0.04, 0.78, 0.8, "copper", 3, seg=5)
    return p


# ---------------------------------------------------------------- tables and workshop benches (1x1, front at -z)


def dining_stone_age(rng: random.Random) -> Prop:
    p = Prop()
    # People ate sitting on the floor round the hearth: a reed mat, a flat stone to set food on, two log seats.
    p.box(-0.46, 0.46, 0.0, 0.02, -0.4, 0.4, "thatch", 2, top=3)
    for i in range(5):
        z = -0.32 + i * 0.16
        p.box(-0.45, 0.45, 0.02, 0.025, z - 0.01, z + 0.01, "wattle", 2)
    p.rock(rng, 0.0, 0.02, 0.0, 0.42, 0.12, 0.34, "granite", 2)
    p.cyl_y(-0.08, -0.04, 0.07, 0.14, 0.18, "wood_pale", 2, seg=6, r1=0.08)
    p.cyl_y(0.1, 0.06, 0.06, 0.14, 0.2, "daub", 2, seg=6, r1=0.045)
    p.box(0.02, 0.14, 0.14, 0.16, -0.12, -0.06, "berry", 3)
    for x in (-0.36, 0.36):
        p.cyl_z(-0.18 + _jitter(rng, 0.03), 0.18 + _jitter(rng, 0.03), x, 0.08, 0.075, "bark", 1, seg=6)
    return p


def dining_industrial(rng: random.Random) -> Prop:
    p = Prop()
    cloth = rng.choice(["plaster", "limestone"])
    # A turned-leg table under a cloth, two bentwood chairs, plates and a lamp.
    for x in (-0.3, 0.3):
        for z in (-0.18, 0.18):
            p.cyl_y(x, z, 0.025, 0.0, 0.48, "timber_dark", 1, seg=5)
    p.box(-0.36, 0.36, 0.48, 0.52, -0.24, 0.24, "timber_dark", 2)
    p.box(-0.38, 0.38, 0.42, 0.53, -0.26, 0.26, cloth, 3, top=4)
    for x in (-0.18, 0.18):
        p.cyl_y(x, 0.0, 0.065, 0.53, 0.545, "plaster", 4, seg=7)
    p.cyl_y(0.0, 0.1, 0.03, 0.53, 0.6, "copper", 2, seg=5)
    p.cyl_y(0.0, 0.1, 0.045, 0.6, 0.68, "ore_silver", 3, seg=6, r1=0.03)
    for x, z0, z1 in ((-0.42, -0.08, 0.14), (0.42, -0.14, 0.08)):
        side = -1 if x < 0 else 1
        p.box(x - 0.1, x + 0.1, 0.28, 0.32, -0.1, 0.1, "plank", 2, top=3)
        for dx in (-0.08, 0.08):
            for dz in (-0.08, 0.08):
                p.cyl_y(x + dx, dz, 0.012, 0.0, 0.28, "timber_dark", 1, seg=4)
        bx = x + side * 0.09
        p.box(bx - 0.015, bx + 0.015, 0.32, 0.62, -0.09, 0.09, "timber_dark", 1)
    return p


def dining_modern(rng: random.Random) -> Prop:
    p = Prop()
    top = rng.choice(["wood_pale", "plaster", "plank"])
    # A plain table on four steel legs, two upholstered chairs, a bowl and two place mats.
    p.box(-0.38, 0.38, 0.5, 0.54, -0.26, 0.26, top, 3, top=4)
    for x in (-0.34, 0.34):
        for z in (-0.22, 0.22):
            p.box(x - 0.015, x + 0.015, 0.0, 0.5, z - 0.015, z + 0.015, "iron", 1)
    for x in (-0.18, 0.18):
        p.box(x - 0.09, x + 0.09, 0.54, 0.545, -0.2, -0.08, "granite", 2)
    p.cyl_y(0.0, 0.08, 0.07, 0.54, 0.6, "glass", 3, seg=7, r1=0.09)
    p.cyl_y(0.0, 0.08, 0.05, 0.56, 0.6, "berry", 3, seg=6)
    seat = rng.choice(["tunic", "granite", "hide"])
    for x in (-0.18, 0.18):
        z = -0.4
        p.box(x - 0.1, x + 0.1, 0.27, 0.32, z - 0.08, z + 0.1, seat, 2, top=3)
        p.box(x - 0.1, x + 0.1, 0.32, 0.62, z - 0.1, z - 0.07, seat, 2)
        for dx in (-0.08, 0.08):
            p.box(x + dx - 0.01, x + dx + 0.01, 0.0, 0.27, z - 0.08, z + 0.08, "iron", 1)
    return p


def butcher_stone_age(rng: random.Random) -> Prop:
    p = Prop()
    # A hide pegged out on the ground, a broad flat stone to cut on, flint knives, a drying rack of strips.
    p.box(-0.44, 0.3, 0.0, 0.02, -0.42, 0.1, "hide", 2, top=3)
    for x, z in ((-0.44, -0.42), (0.3, -0.42), (-0.44, 0.1), (0.3, 0.1)):
        p.cyl_y(x, z, 0.012, 0.0, 0.06, "wood_pale", 2, seg=4)
    p.rock(rng, -0.06, 0.02, -0.16, 0.48, 0.14, 0.32, "granite", 2)
    p.box(-0.18, 0.02, 0.16, 0.18, -0.22, -0.14, "berry", 2, top=3)
    for x in (0.06, 0.12):
        p.box(x, x + 0.03, 0.16, 0.175, -0.24, -0.1, "ore_rock", 1)
    # A rack of two forked poles and a crossbar with meat strips drying over it, at the back.
    for x in (-0.36, 0.36):
        p.cyl_y(x, 0.32, 0.025, 0.0, 0.78, "bark", 1, seg=5)
    p.cyl_x(-0.38, 0.38, 0.76, 0.32, 0.02, "wood_pale", 2, seg=5)
    for i in range(5):
        x = -0.26 + i * 0.13 + _jitter(rng, 0.015)
        p.box(x - 0.03, x + 0.03, 0.5 + _jitter(rng, 0.04), 0.76, 0.31, 0.33, "berry", 2)
    return p


def butcher_industrial(rng: random.Random) -> Prop:
    p = Prop()
    # A shop butcher's: a zinc-topped counter, a thick end-grain chopping block, a rail of hooks behind.
    p.box(-0.46, 0.06, 0.0, 0.7, -0.24, 0.2, "plank", 1, front=2)
    p.box(-0.48, 0.08, 0.7, 0.74, -0.26, 0.22, "ore_steel", 3, top=4)
    p.box(-0.36, -0.16, 0.74, 0.77, -0.14, 0.0, "berry", 2, top=3)
    p.box(-0.08, 0.0, 0.74, 0.76, -0.14, -0.02, "iron", 1)
    p.cyl_y(0.28, -0.12, 0.17, 0.0, 0.62, "wood_pale", 2, seg=8, top=3)
    for x in (0.2, 0.36):
        p.cyl_y(x, -0.12, 0.13 if x < 0.3 else 0.11, 0.0, 0.08, "timber_dark", 1, seg=4)
    p.box(0.22, 0.34, 0.62, 0.64, -0.16, -0.12, "iron", 1)
    p.box(0.33, 0.37, 0.62, 0.66, -0.16, -0.12, "timber_dark", 1)
    for x in (-0.46, 0.46):
        p.box(x - 0.02, x + 0.02, 0.0, 1.15, 0.38, 0.42, "iron", 1)
    p.box(-0.46, 0.46, 1.12, 1.15, 0.38, 0.42, "iron", 1)
    for i in range(3):
        x = -0.28 + i * 0.28
        p.box(x - 0.005, x + 0.005, 0.95, 1.12, 0.395, 0.405, "iron", 1)
        p.cyl_y(x, 0.4, 0.075, 0.62, 0.95, "berry", 2, seg=6, r1=0.04)
        p.cyl_y(x, 0.4, 0.04, 0.58, 0.62, "plaster", 3, seg=5)
    return p


def tailor_industrial(rng: random.Random) -> Prop:
    p = Prop()
    # A treadle sewing machine: open cast-iron side frames and treadle, a wooden table, the black machine
    # head, and a dressmaker's form beside it with cloth pinned on.
    for x in (-0.36, 0.12):
        for z in (-0.18, 0.1):
            p.box(x - 0.018, x + 0.018, 0.0, 0.7, z - 0.018, z + 0.018, "iron", 0)
        p.box(x - 0.018, x + 0.018, 0.06, 0.1, -0.18, 0.1, "iron", 0)
        p.box(x - 0.018, x + 0.018, 0.6, 0.64, -0.18, 0.1, "iron", 0)
    p.box(-0.3, 0.06, 0.08, 0.1, -0.2, -0.02, "iron", 1)
    p.cyl_x(0.08, 0.1, 0.36, -0.02, 0.12, "iron", 0, seg=8)
    p.box(-0.44, 0.2, 0.7, 0.74, -0.22, 0.14, "timber_dark", 2, top=3)
    p.box(-0.24, 0.06, 0.74, 0.78, -0.08, 0.04, "iron", 0)
    p.box(0.0, 0.06, 0.78, 0.94, -0.06, 0.02, "iron", 0)
    p.box(-0.24, 0.06, 0.92, 0.98, -0.06, 0.02, "iron", 0)
    p.box(-0.24, -0.19, 0.8, 0.92, -0.06, 0.02, "iron", 1)
    p.cyl_y(-0.05, -0.02, 0.025, 0.98, 1.02, "copper", 3, seg=5)
    cloth = rng.choice(["cloth", "tunic", "berry"])
    p.box(-0.42, -0.26, 0.74, 0.76, -0.2, 0.1, cloth, 2, top=3)
    p.box(0.08, 0.18, 0.74, 0.8, -0.18, -0.08, "wattle", 2, top=3)
    # The form: a tripod foot, a stand, a torso and a shoulder cap, with a length of cloth over one shoulder.
    fx, fz = 0.36, 0.24
    p.cyl_y(fx, fz, 0.1, 0.0, 0.03, "iron", 0, seg=5)
    p.cyl_y(fx, fz, 0.015, 0.03, 0.6, "iron", 1, seg=4)
    p.cyl_y(fx, fz, 0.09, 0.6, 0.88, "plaster", 3, seg=8, r1=0.11)
    p.cyl_y(fx, fz, 0.11, 0.88, 0.95, "plaster", 3, seg=8, r1=0.05)
    p.box(fx - 0.12, fx - 0.08, 0.6, 0.94, fz - 0.07, fz + 0.03, cloth, 2)
    return p


def stonecutter_industrial(rng: random.Random) -> Prop:
    p = Prop()
    # A powered stone saw: a steel bed on a frame, a big circular blade standing through a slot in the bed
    # under a half guard, a block being fed to it, the belt drive and motor below, a water bucket.
    for x in (-0.42, 0.42):
        for z in (-0.24, 0.24):
            p.box(x - 0.03, x + 0.03, 0.0, 0.56, z - 0.03, z + 0.03, "iron", 0)
    p.box(-0.46, 0.46, 0.56, 0.62, -0.28, 0.28, "ore_steel", 2, top=3)
    p.box(-0.42, 0.42, 0.16, 0.19, -0.24, 0.24, "iron", 1)
    # The blade spins in the yz plane at x = 0.12, showing above the bed in front of its guard.
    p.cyl_x(0.11, 0.13, 0.62, -0.02, 0.2, "ore_silver", 3, seg=12)
    p.prism_x(0.09, 0.15, [(0.02, 0.7), (0.24, 0.7), (0.24, 0.84), (0.02, 0.84)], "iron", [1])
    p.box(-0.36, 0.0, 0.62, 0.78, -0.18, 0.12, "limestone", 2, top=3)
    p.box(0.22, 0.4, 0.62, 0.7, -0.2, -0.04, "limestone", 3)
    # Motor and belt under the bed.
    p.cyl_x(-0.2, 0.06, 0.32, 0.12, 0.1, "iron", 0, seg=8)
    p.box(0.1, 0.14, 0.32, 0.6, 0.08, 0.12, "hide", 1)
    p.cyl_y(-0.4, -0.4, 0.07, 0.0, 0.16, "plank", 2, seg=6, r1=0.08)
    p.cyl_y(-0.4, -0.4, 0.07, 0.14, 0.15, "glass", 3, seg=6)
    for i in range(2):
        p.box(0.16 + i * 0.12, 0.26 + i * 0.12, 0.0, 0.1, -0.44, -0.32, "limestone", 2, top=3)
    return p


def blueprint_outline(width: float, depth: float, height: float):
    """The ghost outline every Blueprint_<X> uses: bars along the twelve edges of the footprint box."""

    def make(rng: random.Random) -> Prop:
        p = Prop()
        w, d, h, b = width / 2, depth / 2, height, 0.03
        for x in (-w, w):
            for z in (-d, d):
                p.box(x - b / 2, x + b / 2, 0.0, h, z - b / 2, z + b / 2, "blueprint", 3)
        for y in (0.0, h - b):
            for z in (-d, d):
                p.box(-w, w, y, y + b, z - b / 2, z + b / 2, "blueprint", 3)
            for x in (-w, w):
                p.box(x - b / 2, x + b / 2, y, y + b, -d, d, "blueprint", 3)
        return p

    return make


FAMILIES = {
    "Bed_SticksAndStones": bed_stone_age,
    "Bed_Agrarian": bed_farming,
    "Bed_Industrial": bed_industrial,
    "Bed_Information": bed_modern,
    "Grave_SticksAndStones": grave_cairn,
    "Grave_Bronze": grave_stele,
    "Grave_Medieval": grave_headstone,
    "Grave_Industrial": grave_kerbed,
    "ResearchBench_SticksAndStones": research_stone_age,
    "ResearchBench_Industrial": research_laboratory,
    "ResearchBench_Information": research_computer,
    "Apothecary": apothecary,
    "Frame_Apothecary": apothecary_frame,
    "Blueprint_Apothecary": blueprint_outline(0.96, 0.7, 1.36),
    "DiningTable_SticksAndStones": dining_stone_age,
    "DiningTable_Industrial": dining_industrial,
    "DiningTable_Information": dining_modern,
    "TableButcher_SticksAndStones": butcher_stone_age,
    "TableButcher_Industrial": butcher_industrial,
    "TableTailor_Industrial": tailor_industrial,
    "TableStonecutter_Industrial": stonecutter_industrial,
}
