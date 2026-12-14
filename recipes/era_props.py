"""Furniture and fixtures that change with the town's age, and the apothecary's bench.

Each family here is a defName family or an era look of one: `Bed_SticksAndStones_a..d` is the bed the
Host draws while the town is in the Stone Age, `Bed` itself is the look it falls back to (see
`Assets/Scripts/EraLooks.cs` in simWorld.Host). A look serves its own era and every later one up to the
next look, so a ladder only names the eras where the thing really changed.

Pieces are authored in Unity's axes through the kit Builder (recipes/kit_house.py): x across, y up, z
along, the footprint centred on the origin and resting on y = 0. A two-cell thing (Bed, Grave) runs
z in [-0.9, 0.9] with its head at -z, which is Blender +Y, where the shipped Bed and Grave put theirs.

Each look is drawn from how people really slept, buried and studied in that age, not from any game:

Every age gets a look of its own wherever the thing exists in it, so the town's age reads at a glance
from its furniture: shape first, then material (stone and hide; timber and wicker; fired clay and bronze;
dressed stone and terracotta; timber and iron; brick and cast iron; steel, plastic and glass; white
shells with light strips), then palette and finish.

- Bed: straw-and-hide pallet (Stone Age), lashed pole frame with a straw tick (farming), Egyptian bed on
  animal legs with a headrest (Bronze), the shipped plank bed (Classical), a curtained four-poster
  (Medieval), an iron bedstead (Industrial), an upholstered divan (Information), a hooded sleep pod.
- Grave: earth mound under a cairn (Stone Age), turf mound with a carved post and offerings (farming),
  a standing stele (Bronze), a kerbed plot with a Roman cippus (Classical), a round-topped headstone
  (Medieval), a kerbed headstone (Industrial), a lawn plot with a flush plaque (Information), a tree
  burial with a small lit marker.
- ResearchBench: elder's seat by a tally stone (Stone Age), a calendar post with tally sticks (farming),
  clay tablets on a mud-brick bench (Bronze), scrolls and an armillary sphere (Classical), the shipped
  lectern (Medieval), a laboratory bench (Industrial), a computer desk (Information), a hologram table.
- DiningTable: a reed mat round a flat stone (Stone Age), a low plank table with log stools (farming),
  a pedestal table with beer jar (Bronze), a Roman couch and round mensa (Classical), the shipped trestle
  table (Medieval), a clothed table with bentwood chairs (Industrial), steel legs and upholstered chairs
  (Information), a glass pedestal table with shell chairs.
- TableButcher: a hide and a cutting stone with a drying rack (Stone Age), a carcass on a pole tripod
  (farming), a bench under a reed shade (Bronze), a Roman stall with a tiled roof and steelyard
  (Classical), the shipped gallows and table (Medieval), a shop counter with a hook rail (Industrial),
  a steel table and band saw (Information), a cultured-meat tank and hooded bench.
- TableTailor: a hide laced in a pole frame (Stone Age), a band loom and drop spindle (farming), an
  Egyptian ground loom (Bronze), a dye vat and drying rack (Classical), the shipped loom (Medieval), a
  treadle machine (Industrial), an electric machine and clothes rail (Information), a knitting unit.
- TableStonecutter (from the Bronze Age): wedges and a copper saw with sand (Bronze), a mason's banker
  with a column drum (Classical), the shipped bench (Medieval), a powered saw bench (Industrial), a
  bridge saw over a water table (Information), a robotic mill.
- Smithy: a clay bowl furnace with bag bellows (Stone Age), a daub hearth behind a wattle screen
  (farming), a mud-brick furnace with ingot moulds (Bronze), a stone hearth with board bellows
  (Classical), the shipped forge (Medieval), a brick forge with a hood and crank blower (Industrial),
  a welding bench and gas forge (Information), a lit fabrication cell.
- FueledStove: a stone ring hearth (Stone Age), a daub dome oven (farming), a tannur and cauldron
  (Bronze), a Pompeii masonry cooking bench (Classical), a raised hearth with crane (Medieval), the
  shipped iron range (Industrial), an enamel gas cooker (Information), an induction island.
- Apothecary (from the Middle Ages): the shipped bench with mortar, still and scales (Medieval), a
  chemist's counter with carboys (Industrial), a pharmacy counter under a green cross (Information),
  a dispensing cabinet.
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

    def mound(self, w, h, length, swatch, shade=2, rings=4, seg=8, z0=0.0, x0=0.0):
        """A long earth mound: a half-ellipsoid of half-width w, height h and half-length `length`."""
        rows = []
        for r in range(rings + 1):
            t = r / rings  # 0 at the ground ring, 1 at the crown
            phi = t * math.pi / 2
            rw, rl, y = w * math.cos(phi), length * math.cos(phi), h * math.sin(phi)
            if r == rings:
                rows.append([self.v(x0, h, z0)])
                break
            rows.append([self.v(x0 + rw * math.cos(2 * math.pi * i / seg), y, z0 + rl * math.sin(2 * math.pi * i / seg)) for i in range(seg)])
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
    # A low frame of round poles lashed on four stubby log legs, as a farming village could make it.
    for x in (-0.38, 0.38):
        for z in (-0.82, 0.82):
            p.cyl_y(x, z, 0.055, 0.0, 0.24 if z < 0 else 0.2, "bark", 1, seg=5, top=2)
    for x in (-0.38, 0.38):
        p.cyl_z(-0.84, 0.84, x, 0.16, 0.045, "bark", 1, seg=5)
    for z in (-0.82, 0.82):
        p.cyl_x(-0.4, 0.4, 0.16, z, 0.04, "bark", 1, seg=5)
    # A linen tick stuffed with straw, plump in the middle, and a wool blanket over the lower half.
    p.box(-0.35, 0.35, 0.18, 0.3, -0.78, 0.78, "plaster", 2, top=3)
    p.box(-0.37, 0.37, 0.3, 0.33, -0.1 + _jitter(rng, 0.06), 0.8, rng.choice(["wattle", "hide", "leaf_dry"]), 2, top=3)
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


# ---------------------------------------------------------------- smithy (1x1, the smith works from -z)


def _ring_of_rocks(p, rng, cx, cz, r, n, size, swatch="granite"):
    for i in range(n):
        a = 2 * math.pi * i / n + _jitter(rng, 0.15)
        s = size * rng.uniform(0.8, 1.2)
        p.rock(rng, cx + r * math.cos(a), 0.0, cz + r * math.sin(a), s, s * 0.7, s, swatch, 2)


def smithy_stone_age(rng: random.Random) -> Prop:
    p = Prop()
    # The first metalworking: a clay-lined bowl furnace dug into the ground, blown by two hide bag bellows,
    # green copper ore beside it, a flat stone for an anvil and a hammerstone. No straight edge anywhere.
    p.box(-0.46, 0.46, 0.0, 0.015, -0.46, 0.46, "soil", 1, top=2)
    p.cyl_y(0.06, 0.08, 0.2, 0.0, 0.16, "daub", 2, seg=9, r1=0.16, top=1)
    p.cyl_y(0.06, 0.08, 0.12, 0.16, 0.175, "ore_gold", 4, seg=8)
    _ring_of_rocks(p, rng, 0.06, 0.08, 0.24, 7, 0.1)
    for x in (-0.06, 0.18):
        p.cyl_z(0.26, 0.46, x, 0.08, 0.075 + _jitter(rng, 0.01), "hide", 2, seg=6)
        p.cyl_z(0.16, 0.27, x * 0.6 + 0.02, 0.06, 0.015, "wood_pale", 2, seg=4)
    p.rock(rng, -0.28, 0.0, -0.24, 0.26, 0.12, 0.22, "granite", 2)
    p.rock(rng, -0.27, 0.12, -0.26, 0.09, 0.07, 0.08, "ore_rock", 2)
    for i in range(4):
        p.rock(rng, 0.3 + _jitter(rng, 0.07), 0.0, -0.28 + _jitter(rng, 0.07), 0.08, 0.06, 0.08, "moss", 1)
    for i in range(5):
        p.rock(rng, -0.32 + _jitter(rng, 0.08), 0.0, 0.26 + _jitter(rng, 0.08), 0.08, 0.05, 0.08, "iron", 0)
    return p


def smithy_farming(rng: random.Random) -> Prop:
    p = Prop()
    # A village smith's open hearth: a raised clay hearth under a wattle windbreak, blown through clay
    # pipes, a stone anvil set on a timber stump, and charcoal in a wicker basket.
    for x in (-0.42, 0.0, 0.42):
        p.cyl_y(x, 0.4, 0.025, 0.0, 0.82, "bark", 1, seg=5)
    p.box(-0.44, 0.44, 0.08, 0.78, 0.38, 0.42, "wattle", 2)
    p.box(-0.3, 0.2, 0.0, 0.3, -0.02, 0.32, "daub", 2, top=1)
    p.box(-0.16, 0.06, 0.3, 0.32, 0.06, 0.22, "ore_gold", 4)
    for x in (-0.22, 0.12):
        p.box(x, x + 0.06, 0.3, 0.34, 0.04, 0.24, "iron", 0)
    p.cyl_z(0.26, 0.38, -0.05, 0.24, 0.03, "daub", 1, seg=5)
    p.cyl_y(-0.3, -0.26, 0.11, 0.0, 0.3, "bark", 1, seg=7, top=2)
    p.rock(rng, -0.3, 0.3, -0.26, 0.18, 0.08, 0.15, "granite", 2)
    p.cyl_y(0.32, -0.22, 0.1, 0.0, 0.2, "wattle", 2, seg=7, r1=0.12)
    p.cyl_y(0.32, -0.22, 0.1, 0.18, 0.21, "iron", 0, seg=7)
    p.cyl_y(0.34, 0.12, 0.07, 0.0, 0.16, "daub", 2, seg=6, r1=0.06)
    p.cyl_y(0.34, 0.12, 0.05, 0.155, 0.165, "glass", 3, seg=6)
    return p


def smithy_bronze(rng: random.Random) -> Prop:
    p = Prop()
    # A bronze-caster's: a waist-high mud-brick furnace, two pot bellows worked by sticks and hide covers,
    # stone moulds with a cast axe, a crucible, and oxhide-shaped ingots of copper waiting to be melted.
    p.box(-0.26, 0.14, 0.0, 0.52, 0.02, 0.4, "sandstone", 2, top=3)
    for y in (0.13, 0.26, 0.39):
        p.box(-0.265, 0.145, y, y + 0.012, 0.015, 0.405, "sandstone", 1)
    p.box(-0.16, 0.04, 0.52, 0.54, 0.12, 0.3, "ore_gold", 4)
    p.box(-0.14, 0.02, 0.06, 0.22, 0.0, 0.03, "iron", 0)
    for z in (0.08, 0.3):
        p.cyl_y(0.32, z, 0.08, 0.0, 0.14, "roof_tile", 2, seg=7, r1=0.07)
        p.cyl_y(0.32, z, 0.075, 0.14, 0.16, "hide", 2, seg=7)
        p.cyl_y(0.32, z, 0.012, 0.16, 0.5 + _jitter(rng, 0.04), "wood_pale", 2, seg=4)
    p.cyl_x(0.14, 0.32, 0.06, 0.19, 0.02, "roof_tile", 1, seg=4)
    for x in (-0.36, -0.12):
        p.box(x - 0.1, x + 0.1, 0.0, 0.06, -0.42, -0.24, "granite", 2, top=3)
    p.box(-0.42, -0.3, 0.06, 0.075, -0.36, -0.3, "copper", 3)
    p.box(-0.32, -0.28, 0.06, 0.075, -0.38, -0.28, "copper", 3)
    p.cyl_y(0.06, -0.2, 0.06, 0.0, 0.08, "roof_tile", 1, seg=6, r1=0.07)
    p.cyl_y(0.06, -0.2, 0.05, 0.07, 0.085, "ore_gold", 4, seg=6)
    for i in range(2):
        y = 0.0 + i * 0.035
        p.prism_x(0.18, 0.42, [(-0.4, y), (-0.24, y), (-0.27, y + 0.03), (-0.37, y + 0.03)], "copper", [2, 3, 3, 3])
    return p


def smithy_classical(rng: random.Random) -> Prop:
    p = Prop()
    # A Greek or Roman forge: a waist-high hearth of dressed stone with a low back wall, leather bellows
    # between two boards, an iron anvil on a stone block, and a terracotta trough to quench in.
    p.box(-0.42, 0.14, 0.0, 0.5, 0.04, 0.42, "limestone", 2, top=3)
    p.box(-0.42, 0.14, 0.5, 0.82, 0.34, 0.42, "limestone", 2, top=3)
    p.box(-0.44, 0.16, 0.48, 0.52, 0.02, 0.44, "limestone", 3)
    p.box(-0.32, 0.04, 0.52, 0.54, 0.1, 0.3, "ore_gold", 4)
    p.box(-0.36, 0.08, 0.52, 0.55, 0.3, 0.34, "iron", 0)
    p.prism_x(0.18, 0.4, [(0.08, 0.42), (0.42, 0.5), (0.42, 0.62), (0.08, 0.46)], "hide", [2, 2, 3, 2])
    p.box(0.17, 0.41, 0.4, 0.42, 0.06, 0.44, "plank", 2)
    p.box(0.27, 0.31, 0.0, 0.41, 0.36, 0.42, "plank", 1)
    p.box(-0.38, -0.12, 0.0, 0.3, -0.4, -0.18, "limestone", 2, top=3)
    p.box(-0.33, -0.17, 0.3, 0.38, -0.34, -0.24, "iron", 1, top=2)
    p.box(-0.36, -0.14, 0.38, 0.42, -0.35, -0.23, "iron", 1, top=2)
    p.box(0.1, 0.42, 0.0, 0.26, -0.44, -0.24, "roof_tile", 2, top=3)
    p.box(0.13, 0.39, 0.22, 0.25, -0.41, -0.27, "glass", 3)
    p.box(-0.08, 0.06, 0.38, 0.4, -0.3, -0.27, "iron", 0)
    return p


def smithy_industrial(rng: random.Random) -> Prop:
    p = Prop()
    # A Victorian smithy: a brick coal forge under a cast-iron hood and flue, a hand-cranked fan blower
    # instead of bellows, a steel anvil on a stump, a leg vice on a post, a coal bin and a quench tub.
    p.box(-0.42, 0.08, 0.0, 0.62, 0.06, 0.44, "roof_tile", 1, top=2)
    for y in (0.15, 0.3, 0.45):
        p.box(-0.425, 0.085, y, y + 0.01, 0.055, 0.445, "stone_wall", 1)
    p.box(-0.32, -0.02, 0.62, 0.64, 0.12, 0.34, "iron", 0)
    p.box(-0.24, -0.1, 0.64, 0.66, 0.18, 0.28, "ore_gold", 4)
    for x in (-0.4, 0.06):
        p.box(x - 0.02, x + 0.02, 0.62, 0.9, 0.38, 0.42, "iron", 0)
    p.box(-0.42, 0.08, 0.9, 0.98, 0.04, 0.44, "iron", 1, top=0)
    p.box(-0.3, -0.04, 0.98, 1.06, 0.14, 0.4, "iron", 1, top=0)
    p.cyl_y(-0.17, 0.28, 0.055, 1.06, 1.5, "iron", 0, seg=6)
    p.cyl_x(0.12, 0.22, 0.44, 0.24, 0.12, "iron", 0, seg=10)
    p.cyl_x(0.08, 0.12, 0.38, 0.24, 0.035, "iron", 0, seg=5)
    p.box(0.22, 0.25, 0.42, 0.6, 0.23, 0.25, "iron", 1)
    p.box(0.22, 0.32, 0.58, 0.6, 0.23, 0.25, "wood_pale", 2)
    for z in (0.16, 0.32):
        p.box(0.15, 0.19, 0.0, 0.34, z - 0.02, z + 0.02, "iron", 0)
    p.cyl_y(0.0, -0.28, 0.11, 0.0, 0.34, "timber_dark", 2, seg=7, top=3)
    p.box(-0.12, 0.1, 0.34, 0.44, -0.33, -0.23, "iron", 1, top=2)
    p.box(-0.08, 0.06, 0.44, 0.5, -0.34, -0.22, "ore_steel", 2, top=3)
    p.cyl_x(0.1, 0.24, 0.47, -0.28, 0.035, "ore_steel", 2, seg=5)
    p.box(0.33, 0.39, 0.0, 0.78, -0.44, -0.38, "timber_dark", 2)
    p.box(0.31, 0.41, 0.66, 0.76, -0.48, -0.36, "iron", 1)
    p.box(-0.44, -0.24, 0.0, 0.2, -0.44, -0.24, "iron", 1)
    p.box(-0.42, -0.26, 0.2, 0.22, -0.42, -0.26, "iron", 0)
    p.cyl_y(0.32, -0.06, 0.1, 0.0, 0.26, "plank", 2, seg=8)
    p.cyl_y(0.32, -0.06, 0.09, 0.25, 0.255, "glass", 3, seg=8)
    return p


def smithy_modern(rng: random.Random) -> Prop:
    p = Prop()
    # A metal shop: a steel welding bench with a vice, a propane forge on its stand with its bottle, a
    # welding set on the floor with its cable, and an anvil on a steel stand.
    p.box(-0.44, 0.12, 0.72, 0.76, -0.12, 0.26, "ore_steel", 3, top=4)
    for x in (-0.42, 0.1):
        for z in (-0.1, 0.24):
            p.box(x - 0.02, x + 0.02, 0.0, 0.72, z - 0.02, z + 0.02, "iron", 1)
    p.box(-0.42, 0.1, 0.18, 0.2, -0.1, 0.24, "iron", 1)
    p.box(0.0, 0.1, 0.76, 0.86, -0.14, -0.06, "tunic", 2)
    p.box(-0.3, -0.06, 0.76, 0.79, 0.02, 0.1, "ore_silver", 3)
    p.box(-0.42, -0.2, 0.2, 0.44, 0.04, 0.24, "berry", 2, top=3)
    p.box(-0.38, -0.24, 0.44, 0.46, 0.08, 0.2, "iron", 0)
    p.cyl_z(0.28, 0.42, 0.3, 0.68, 0.1, "iron", 0, seg=8)
    p.cyl_z(0.27, 0.28, 0.3, 0.68, 0.06, "ore_gold", 4, seg=8)
    for x in (0.22, 0.38):
        p.box(x - 0.015, x + 0.015, 0.0, 0.6, 0.33, 0.37, "iron", 1)
    p.box(0.2, 0.4, 0.58, 0.6, 0.3, 0.4, "iron", 1)
    p.cyl_y(0.4, 0.14, 0.07, 0.0, 0.4, "plaster", 4, seg=8, top=3)
    p.cyl_y(0.4, 0.14, 0.025, 0.4, 0.45, "ore_silver", 2, seg=5)
    p.box(0.18, 0.32, 0.0, 0.38, -0.44, -0.3, "ore_steel", 1, top=2)
    p.box(0.14, 0.36, 0.38, 0.46, -0.45, -0.29, "iron", 1, top=2)
    p.cyl_x(0.36, 0.44, 0.43, -0.37, 0.025, "iron", 1, seg=5)
    return p


def smithy_exotic(rng: random.Random) -> Prop:
    p = Prop()
    # A fabrication cell: metal printed layer by layer behind glass, a tending arm beside it, white
    # housings and a light strip, no fire and no soot.
    p.box(-0.44, 0.18, 0.0, 0.14, -0.28, 0.42, "ore_silver", 2, top=3)
    p.box(-0.44, 0.18, 0.04, 0.07, -0.29, -0.28, "blueprint", 4)
    p.box(-0.4, 0.14, 0.14, 0.74, -0.24, 0.38, "glass", 4, top=4)
    p.box(-0.28, 0.02, 0.14, 0.18, -0.06, 0.2, "ore_silver", 2)
    p.box(-0.2, -0.06, 0.18, 0.36, 0.0, 0.14, "ore_silver", 3, top=4)
    p.box(-0.44, 0.18, 0.74, 0.86, -0.28, 0.42, "ore_silver", 3, top=4)
    p.box(-0.16, -0.1, 0.5, 0.74, 0.04, 0.1, "ore_silver", 2)
    p.cyl_y(0.34, -0.02, 0.09, 0.0, 0.1, "ore_silver", 2, seg=8)
    p.box(0.3, 0.38, 0.1, 0.62, -0.06, 0.02, "plaster", 4)
    p.box(0.12, 0.38, 0.56, 0.64, -0.06, 0.02, "plaster", 4)
    p.box(0.12, 0.18, 0.44, 0.56, -0.05, 0.01, "ore_silver", 2)
    p.box(0.3, 0.46, 0.0, 0.5, 0.24, 0.44, "ore_silver", 2, front=3)
    p.box(0.32, 0.44, 0.36, 0.44, 0.235, 0.24, "blueprint", 4)
    return p


# ---------------------------------------------------------------- the cooking hearth (1x1, cook at -z)


def stove_stone_age(rng: random.Random) -> Prop:
    p = Prop()
    # A family hearth: a ring of stones round the embers, a coarse pot set on three stones, a flat stone
    # propped by the fire to bake on, and firewood stacked behind.
    p.cyl_y(0.0, 0.02, 0.26, 0.0, 0.02, "soil", 1, seg=9)
    p.cyl_y(0.0, 0.02, 0.17, 0.02, 0.035, "ore_gold", 4, seg=8)
    _ring_of_rocks(p, rng, 0.0, 0.02, 0.26, 9, 0.11)
    for a in (0.3, 2.4, 4.4):
        p.rock(rng, 0.06 * math.cos(a), 0.02, 0.02 + 0.06 * math.sin(a), 0.07, 0.08, 0.07, "granite", 1)
    p.cyl_y(0.0, 0.02, 0.1, 0.1, 0.26, "soil", 2, seg=8, r1=0.12, top=1)
    p.cyl_y(0.0, 0.02, 0.1, 0.25, 0.255, "berry", 2, seg=8)
    p.prism_x(-0.38, -0.18, [(-0.3, 0.0), (-0.12, 0.12), (-0.1, 0.15), (-0.3, 0.03)], "granite", [2, 3, 2, 1])
    for i in range(4):
        y = 0.04 + (i % 2) * 0.07
        x0 = 0.12 + (i // 2) * 0.03
        p.cyl_z(0.3, 0.46, x0 + i * 0.07, y, 0.035, "bark", 1, seg=5)
    return p


def stove_farming(rng: random.Random) -> Prop:
    p = Prop()
    # A farming village's bread oven: a clay dome on a stone footing with its mouth to the front, a low
    # clay hearth beside it with a pot, and a wicker basket of loaves.
    p.cyl_y(-0.16, 0.1, 0.29, 0.0, 0.06, "granite", 2, seg=10)
    p.mound(0.26, 0.42, 0.26, "daub", 2, rings=4, seg=10, z0=0.1, x0=-0.16)
    p.box(-0.26, -0.06, 0.06, 0.22, -0.155, -0.14, "iron", 0)
    p.box(-0.28, -0.04, 0.06, 0.24, -0.17, -0.155, "daub", 1)
    p.box(-0.24, -0.08, 0.08, 0.2, -0.18, -0.165, "iron", 0)
    p.cyl_y(-0.16, 0.1, 0.03, 0.48, 0.52, "daub", 1, seg=5)
    p.box(0.12, 0.46, 0.0, 0.12, -0.36, 0.06, "daub", 2, top=1)
    p.box(0.2, 0.38, 0.12, 0.13, -0.28, -0.02, "ore_gold", 4)
    p.cyl_y(0.29, -0.15, 0.08, 0.13, 0.28, "soil", 2, seg=7, r1=0.09)
    p.cyl_y(0.3, 0.32, 0.12, 0.0, 0.14, "wattle", 2, seg=8, r1=0.14)
    for i in range(3):
        p.cyl_y(0.26 + i * 0.05, 0.3 + _jitter(rng, 0.03), 0.045, 0.12, 0.18, "thatch", 3, seg=6)
    p.cyl_x(-0.44, -0.1, 0.03, -0.38, 0.015, "wood_pale", 2, seg=4)
    p.box(-0.1, 0.0, 0.0, 0.03, -0.42, -0.34, "wood_pale", 2)
    return p


def stove_bronze(rng: random.Random) -> Prop:
    p = Prop()
    # A Bronze Age kitchen: a tannur, the tall open-topped clay oven flat bread is slapped inside, on a
    # mud-brick bench beside a bronze cauldron on a tripod over the fire, and fired-clay storage jars.
    p.box(-0.46, 0.04, 0.0, 0.16, 0.0, 0.46, "sandstone", 2, top=3)
    p.cyl_y(-0.2, 0.22, 0.2, 0.16, 0.66, "roof_tile", 2, seg=10, r1=0.15, top=1)
    p.cyl_y(-0.2, 0.22, 0.11, 0.66, 0.67, "iron", 0, seg=8)
    p.box(-0.26, -0.14, 0.18, 0.28, 0.0, 0.03, "iron", 0)
    p.cyl_y(0.2, -0.16, 0.13, 0.0, 0.02, "ore_gold", 4, seg=7)
    for a in (0.0, 2.1, 4.2):
        p.box(0.2 + 0.15 * math.cos(a) - 0.012, 0.2 + 0.15 * math.cos(a) + 0.012, 0.0, 0.42,
              -0.16 + 0.15 * math.sin(a) - 0.012, -0.16 + 0.15 * math.sin(a) + 0.012, "copper", 1)
    p.cyl_y(0.2, -0.16, 0.1, 0.18, 0.36, "copper", 3, seg=8, r1=0.12, top=2)
    p.cyl_y(0.2, -0.16, 0.1, 0.355, 0.36, "berry", 1, seg=8)
    for x, z in ((0.3, 0.3), (0.16, 0.38)):
        p.cyl_y(x, z, 0.06, 0.0, 0.3, "roof_tile", 3, seg=7, r1=0.08)
        p.cyl_y(x, z, 0.04, 0.3, 0.36, "roof_tile", 2, seg=7, r1=0.03)
    return p


def stove_classical(rng: random.Random) -> Prop:
    p = Prop()
    # A Roman kitchen bench as found at Pompeii: a plastered masonry bench at working height with an arched
    # fuel store underneath, charcoal laid on top under an iron gridiron, pots on trivets, an amphora.
    p.box(-0.46, 0.46, 0.0, 0.6, 0.02, 0.46, "plaster", 2, top=3)
    p.box(-0.47, 0.47, 0.58, 0.63, 0.0, 0.47, "limestone", 2, top=3)
    p.box(-0.3, 0.3, 0.06, 0.34, 0.015, 0.02, "iron", 0)
    p.prism_z(0.015, 0.02, [(-0.3, 0.34), (0.3, 0.34), (0.2, 0.44), (0.0, 0.48), (-0.2, 0.44)], "iron", [0])
    for x in (-0.22, 0.0, 0.2):
        p.cyl_x(x - 0.08, x + 0.08, 0.1, 0.12, 0.04, "bark", 1, seg=5)
    for x0 in (-0.4, 0.06):
        p.box(x0, x0 + 0.32, 0.63, 0.65, 0.08, 0.38, "iron", 0)
        p.box(x0 + 0.04, x0 + 0.28, 0.65, 0.66, 0.12, 0.34, "ore_gold", 4)
    for i in range(5):
        x = -0.38 + i * 0.065
        p.box(x - 0.006, x + 0.006, 0.7, 0.71, 0.1, 0.36, "iron", 1)
    p.box(-0.4, -0.08, 0.66, 0.7, 0.1, 0.12, "iron", 1)
    p.box(-0.4, -0.08, 0.66, 0.7, 0.34, 0.36, "iron", 1)
    p.cyl_y(0.22, 0.23, 0.1, 0.72, 0.84, "roof_tile", 2, seg=8, r1=0.11, top=1)
    for a in (0.0, 2.1, 4.2):
        p.box(0.22 + 0.08 * math.cos(a) - 0.01, 0.22 + 0.08 * math.cos(a) + 0.01, 0.65, 0.72,
              0.23 + 0.08 * math.sin(a) - 0.01, 0.23 + 0.08 * math.sin(a) + 0.01, "iron", 1)
    p.cyl_y(-0.38, -0.3, 0.07, 0.0, 0.12, "roof_tile", 2, seg=7, r1=0.1)
    p.cyl_y(-0.38, -0.3, 0.1, 0.12, 0.4, "roof_tile", 2, seg=7, r1=0.06)
    p.cyl_y(-0.38, -0.3, 0.03, 0.4, 0.5, "roof_tile", 1, seg=6)
    return p


def stove_medieval(rng: random.Random) -> Prop:
    p = Prop()
    # A medieval hall or cottage hearth: a raised stone hearth against a stone fire-back, iron firedogs
    # holding the logs, and a swinging iron crane with a cauldron hung over the fire.
    p.box(-0.44, 0.44, 0.0, 0.14, -0.2, 0.44, "stone_wall", 2, top=3)
    p.box(-0.44, 0.44, 0.14, 0.92, 0.34, 0.44, "stone_wall", 2, top=3)
    p.box(-0.3, 0.3, 0.4, 0.92, 0.335, 0.34, "iron", 0)
    p.box(-0.22, 0.22, 0.14, 0.16, -0.04, 0.3, "ore_gold", 4)
    for x in (-0.16, 0.16):
        p.box(x - 0.015, x + 0.015, 0.14, 0.26, -0.08, 0.28, "iron", 0)
        p.box(x - 0.015, x + 0.015, 0.26, 0.34, -0.08, -0.05, "iron", 0)
    for z in (0.02, 0.14):
        p.cyl_x(-0.24, 0.24, 0.24, z, 0.045, "bark", 1, seg=5)
    p.box(-0.38, -0.34, 0.14, 0.88, 0.28, 0.32, "iron", 0)
    p.box(-0.38, 0.06, 0.8, 0.83, 0.28, 0.31, "iron", 0)
    p.prism_z(0.28, 0.31, [(-0.36, 0.5), (-0.34, 0.5), (0.0, 0.8), (-0.04, 0.8)], "iron", [0])
    p.box(0.0, 0.01, 0.52, 0.8, 0.29, 0.3, "iron", 1)
    p.cyl_y(0.0, 0.29, 0.13, 0.32, 0.52, "iron", 0, seg=8, r1=0.15, top=1)
    p.cyl_y(0.0, 0.29, 0.13, 0.515, 0.52, "soil", 2, seg=8)
    p.cyl_y(0.32, -0.36, 0.09, 0.0, 0.32, "timber_dark", 2, seg=6, top=3)
    return p


def stove_modern(rng: random.Random) -> Prop:
    p = Prop()
    # A fitted kitchen: an enamel gas cooker between two worktop cupboards, four burners, an oven door with
    # its window and handle, a steel splashback, and a pan on the go.
    body = rng.choice(["plaster", "plaster", "ore_silver"])
    p.box(-0.24, 0.24, 0.0, 0.86, -0.28, 0.32, body, 3, top=3)
    p.box(-0.24, 0.24, 0.86, 0.88, -0.28, 0.32, "iron", 0)
    for x in (-0.12, 0.12):
        for z in (-0.14, 0.14):
            p.cyl_y(x, z, 0.06, 0.88, 0.9, "iron", 1, seg=6)
    p.box(-0.18, 0.18, 0.18, 0.6, -0.285, -0.28, "iron", 0)
    p.box(-0.12, 0.12, 0.3, 0.52, -0.29, -0.285, "glass", 2)
    p.box(-0.16, 0.16, 0.63, 0.65, -0.31, -0.29, "ore_silver", 3)
    for i in range(4):
        x = -0.15 + i * 0.1
        p.cyl_z(-0.3, -0.28, x, 0.76, 0.02, "iron", 0, seg=5)
    for x0, x1 in ((-0.46, -0.24), (0.24, 0.46)):
        p.box(x0, x1, 0.0, 0.86, -0.26, 0.32, "plaster", 4)
        p.box(x0, x1, 0.86, 0.9, -0.28, 0.34, "wood_pale", 3, top=4)
    p.box(-0.46, 0.46, 0.9, 1.3, 0.32, 0.34, "ore_steel", 3)
    p.cyl_y(0.12, -0.14, 0.09, 0.9, 1.0, "ore_steel", 2, seg=8, top=3)
    p.box(0.2, 0.34, 0.95, 0.97, -0.15, -0.13, "iron", 0)
    return p


def stove_exotic(rng: random.Random) -> Prop:
    p = Prop()
    # A kitchen of the coming age: a white island with a seamless dark cooktop that heats the pan itself,
    # its rings lit, and a tall cooking column behind with a glass display.
    p.box(-0.44, 0.44, 0.0, 0.84, -0.3, 0.2, "plaster", 4)
    p.box(-0.44, 0.44, 0.04, 0.06, -0.31, -0.3, "blueprint", 4)
    p.box(-0.46, 0.46, 0.84, 0.88, -0.32, 0.22, "glass", 0, top=1)
    for x in (-0.22, 0.18):
        p.cyl_y(x, -0.06, 0.1, 0.88, 0.885, "blueprint", 4, seg=10)
        p.cyl_y(x, -0.06, 0.08, 0.885, 0.89, "glass", 0, seg=10)
    p.cyl_y(0.18, -0.06, 0.09, 0.89, 0.97, "ore_silver", 3, seg=10, top=4)
    p.box(-0.44, 0.44, 0.0, 1.4, 0.3, 0.46, "ore_silver", 3, top=4)
    p.box(-0.3, 0.3, 0.9, 1.25, 0.29, 0.3, "glass", 3)
    p.box(-0.2, 0.2, 0.3, 0.6, 0.29, 0.3, "glass", 2)
    return p


# ---------------------------------------------------------------- apothecary, after the Middle Ages


def apothecary_industrial(rng: random.Random) -> Prop:
    p = Prop()
    # A chemist's shop: a mahogany counter with brass scales and two great glass show carboys of coloured
    # water, and behind it a tall case of small labelled drawers with bottles along the top.
    p.box(-0.46, 0.46, 0.0, 0.78, -0.34, -0.06, "timber_dark", 2, front=1)
    p.box(-0.48, 0.48, 0.78, 0.82, -0.36, -0.04, "timber_dark", 3, top=4)
    p.box(-0.46, 0.46, 0.0, 1.34, 0.22, 0.46, "timber_dark", 2)
    for r in range(5):
        for c in range(6):
            x0 = -0.42 + c * 0.14
            y0 = 0.08 + r * 0.16
            p.box(x0, x0 + 0.12, y0, y0 + 0.13, 0.21, 0.22, "plank", 3)
    p.box(-0.46, 0.46, 0.92, 0.94, 0.18, 0.22, "timber_dark", 3)
    for i in range(6):
        x = -0.38 + i * 0.15
        p.cyl_y(x, 0.2, 0.03, 0.94, 1.04 + 0.02 * (i % 2), rng.choice(["glass", "glass", "ore_gold"]), 3, seg=5)
    for x, liquid in ((-0.38, rng.choice(["berry", "cloth"])), (0.38, rng.choice(["leaf", "tunic"]))):
        p.cyl_y(x, -0.2, 0.05, 0.82, 0.88, "copper", 2, seg=6)
        p.cyl_y(x, -0.2, 0.09, 0.88, 1.06, liquid, 3, seg=8, r1=0.1)
        p.cyl_y(x, -0.2, 0.1, 1.06, 1.12, "glass", 3, seg=8, r1=0.04)
        p.cyl_y(x, -0.2, 0.03, 1.12, 1.2, "glass", 3, seg=6)
        p.cyl_y(x, -0.2, 0.04, 1.2, 1.24, "copper", 3, seg=6)
    p.box(-0.14, 0.14, 0.82, 0.84, -0.24, -0.16, "copper", 2)
    p.box(-0.01, 0.01, 0.84, 1.02, -0.21, -0.19, "copper", 3)
    p.box(-0.13, 0.13, 1.0, 1.02, -0.21, -0.19, "copper", 3)
    for x in (-0.12, 0.12):
        p.cyl_y(x, -0.2, 0.05, 0.92, 0.94, "copper", 3, seg=6)
    return p


def apothecary_modern(rng: random.Random) -> Prop:
    p = Prop()
    # A pharmacy dispensary: a white counter with a till screen, steel shelving of boxed medicines behind,
    # and the green cross sign above.
    p.box(-0.46, 0.46, 0.0, 0.86, -0.34, -0.06, "plaster", 4, front=3)
    p.box(-0.48, 0.48, 0.86, 0.9, -0.36, -0.04, "ore_steel", 3, top=4)
    p.box(0.06, 0.32, 0.9, 1.08, -0.16, -0.14, "iron", 0)
    p.box(0.17, 0.21, 0.9, 0.98, -0.14, -0.1, "iron", 1)
    p.box(0.06, 0.3, 0.9, 0.91, -0.3, -0.2, "iron", 1)
    for x in (-0.44, 0.44):
        p.box(x - 0.02, x + 0.02, 0.0, 1.3, 0.24, 0.44, "ore_steel", 2)
    for k in range(5):
        y = 0.1 + k * 0.26
        p.box(-0.44, 0.44, y, y + 0.02, 0.24, 0.44, "ore_steel", 3)
        x = -0.4
        while x < 0.38:
            w = rng.uniform(0.06, 0.12)
            if x + w > 0.4:
                break
            p.box(x, x + w, y + 0.02, y + rng.uniform(0.1, 0.18), 0.27, 0.42, rng.choice(["plaster", "plaster", "berry", "tunic", "leaf", "ore_gold"]), 3)
            x += w + 0.01
    p.box(-0.07, 0.07, 1.32, 1.64, 0.3, 0.34, "leaf", 4)
    p.box(-0.16, 0.16, 1.41, 1.55, 0.3, 0.34, "leaf", 4)
    p.box(-0.02, 0.02, 1.3, 1.32, 0.31, 0.33, "iron", 1)
    return p


def apothecary_exotic(rng: random.Random) -> Prop:
    p = Prop()
    # Medicine made and dispensed on the spot: a tall white cabinet with a glass front showing its racks
    # and picking head, a dispensing hatch, and a free-standing screen to ask it at.
    p.box(-0.46, 0.46, 0.0, 1.36, 0.06, 0.46, "plaster", 4)
    p.box(-0.4, 0.4, 0.36, 1.26, 0.05, 0.06, "glass", 3)
    for k in range(4):
        y = 0.44 + k * 0.22
        p.box(-0.38, 0.38, y, y + 0.015, 0.06, 0.1, "ore_silver", 3)
    p.box(0.06, 0.16, 0.7, 0.8, 0.06, 0.12, "ore_silver", 2)
    p.box(-0.4, 0.4, 0.98, 1.0, 0.06, 0.1, "ore_silver", 2)
    p.box(-0.16, 0.16, 0.16, 0.28, 0.045, 0.06, "iron", 0)
    p.box(-0.46, 0.46, 0.02, 0.04, 0.045, 0.06, "blueprint", 4)
    p.cyl_y(-0.24, -0.26, 0.08, 0.0, 0.02, "ore_silver", 2, seg=8)
    p.cyl_y(-0.24, -0.26, 0.02, 0.02, 0.9, "ore_silver", 3, seg=5)
    p.box(-0.36, -0.12, 0.9, 1.08, -0.27, -0.25, "glass", 4)
    p.box(-0.37, -0.11, 0.89, 1.09, -0.25, -0.24, "plaster", 4)
    return p


# ---------------------------------------------------------------- the remaining ages for batches 1 and 2


def bed_bronze(rng: random.Random) -> Prop:
    p = Prop()
    # An Egyptian or Near Eastern bed: a wooden frame on carved animal legs with a cord webbing, a
    # footboard at the foot, a linen sheet, and a wooden headrest in place of a pillow.
    for x in (-0.38, 0.38):
        for z in (-0.82, 0.82):
            p.cyl_y(x, z, 0.05, 0.0, 0.34, "timber_dark", 2, seg=5, r1=0.035, top=2)
            p.box(x - 0.06, x + 0.06, 0.0, 0.04, z - 0.07, z + 0.05, "timber_dark", 1)
        p.box(x - 0.035, x + 0.035, 0.26, 0.34, -0.86, 0.86, "plank", 2)
    for z in (-0.86, 0.86):
        p.box(-0.36, 0.36, 0.26, 0.34, z - 0.035, z + 0.035, "plank", 2)
    p.box(-0.35, 0.35, 0.29, 0.31, -0.82, 0.82, "wattle", 3, top=3)
    for i in range(7):
        z = -0.72 + i * 0.24
        p.box(-0.35, 0.35, 0.31, 0.315, z - 0.015, z + 0.015, "thatch", 2)
    p.box(-0.33, 0.33, 0.31, 0.34, -0.5 + _jitter(rng, 0.05), 0.8, "plaster", 3, top=4)
    p.box(-0.4, 0.4, 0.34, 0.62, 0.86, 0.9, "plank", 2, front=3)
    for x in (-0.24, 0.0, 0.24):
        p.box(x - 0.03, x + 0.03, 0.4, 0.58, 0.855, 0.86, rng.choice(["ore_gold", "tunic"]), 3)
    p.box(-0.1, 0.1, 0.31, 0.34, -0.7, -0.6, "timber_dark", 2)
    p.box(-0.025, 0.025, 0.34, 0.42, -0.67, -0.63, "timber_dark", 2)
    p.prism_x(-0.12, 0.12, [(-0.7, 0.42), (-0.6, 0.42), (-0.58, 0.48), (-0.62, 0.44), (-0.68, 0.44), (-0.72, 0.48)], "timber_dark", [2, 3, 3, 3, 3, 3])
    return p


def bed_medieval(rng: random.Random) -> Prop:
    p = Prop()
    # A joined medieval bedstead: four tall posts carrying a tester, curtains hung round it and drawn back
    # at the foot, a feather bed with a bolster at the head and a coverlet.
    cloth = rng.choice(["cloth", "tunic", "leaf"])
    for x in (-0.42, 0.42):
        for z in (-0.86, 0.86):
            p.box(x - 0.035, x + 0.035, 0.0, 1.5, z - 0.035, z + 0.035, "timber_dark", 2)
        p.box(x - 0.03, x + 0.03, 0.18, 0.28, -0.84, 0.84, "timber_dark", 1)
    for z in (-0.86, 0.86):
        p.box(-0.4, 0.4, 0.18, 0.28, z - 0.03, z + 0.03, "timber_dark", 1)
    p.box(-0.46, 0.46, 1.5, 1.58, -0.9, 0.9, cloth, 2, top=1)
    p.box(-0.48, 0.48, 1.44, 1.5, -0.92, -0.86, cloth, 1)
    p.box(-0.48, 0.48, 1.44, 1.5, 0.86, 0.92, cloth, 1)
    p.box(-0.4, 0.4, 0.3, 1.44, -0.9, -0.88, cloth, 1)
    for x in (-0.44, 0.44):
        p.box(x - 0.01, x + 0.01, 0.3, 1.44, -0.86, -0.1, cloth, 2)
        p.box(x - 0.04, x + 0.04, 0.3, 1.44, 0.62, 0.84, cloth, 2)
    p.box(-0.38, 0.38, 0.26, 0.42, -0.84, 0.84, "plaster", 3, top=4)
    p.cyl_x(-0.36, 0.36, 0.47, -0.72, 0.07, "plaster", 4, seg=6)
    p.box(-0.4, 0.4, 0.42, 0.45, -0.45 + _jitter(rng, 0.05), 0.85, rng.choice(["berry", "headgear", "hide"]), 2, top=3)
    return p


def bed_exotic(rng: random.Random) -> Prop:
    p = Prop()
    # A sleeping pod of the coming age: a low rounded platform on a light strip, a deep pale mattress, and a
    # shell hood curving up and over the head end with a soft light inside it.
    p.box(-0.42, 0.42, 0.04, 0.18, -0.84, 0.84, "ore_silver", 2, top=3)
    p.box(-0.38, 0.38, 0.0, 0.04, -0.8, 0.8, "blueprint", 4)
    p.cyl_z(-0.84, 0.84, 0.0, 0.18, 0.06, "ore_silver", 2, seg=6)
    p.box(-0.4, 0.4, 0.18, 0.32, -0.82, 0.82, "plaster", 4)
    p.box(-0.41, 0.41, 0.32, 0.36, 0.0 + _jitter(rng, 0.05), 0.83, rng.choice(["tunic", "leaf", "berry"]), 3, top=4)
    outer = [(-0.88 + 0.5 * (1 - math.cos(math.pi * i / 6)), 0.18 + 0.64 * math.sin(math.pi * i / 6)) for i in range(7)]
    for i in range(6):
        z0, y0 = outer[i]
        z1, y1 = outer[i + 1]
        p.prism_x(-0.44, 0.44, [(z0, y0), (z1, y1), (z1, y1 - 0.04), (z0, y0 - 0.04)], "plaster", [4])
    p.box(-0.3, 0.3, 0.7, 0.71, -0.66, -0.56, "blueprint", 4)
    for x in (-0.18, 0.18):
        p.box(x - 0.15, x + 0.15, 0.32, 0.42, -0.78, -0.6, "plaster", 4)
    return p


def grave_farming(rng: random.Random) -> Prop:
    p = Prop()
    # A farming people's grave: a long earth mound grown over with turf, a carved wooden post at the head,
    # and pots of food and drink left at the foot for the dead.
    p.mound(0.4, 0.26, 0.78, "moss", 2)
    p.box(-0.06, 0.06, 0.0, 0.72 + _jitter(rng, 0.05), -0.86, -0.78, "bark", 1, top=2)
    for y in (0.4, 0.52, 0.64):
        p.box(-0.065, 0.065, y, y + 0.03, -0.865, -0.775, "wood_pale", 2)
    for x in (-0.18, 0.12):
        p.cyl_y(x, 0.8, 0.06, 0.0, 0.12, "daub", 2, seg=6, r1=0.05)
        p.cyl_y(x, 0.8, 0.045, 0.115, 0.12, "berry", 2, seg=6)
    return p


def grave_classical(rng: random.Random) -> Prop:
    p = Prop()
    # A Roman grave marker: an altar-shaped stone (a cippus) on a plinth at the head, with its moulded top
    # and side rolls and a panel for the inscription, over a plot edged with low stones.
    p.box(-0.34, 0.34, 0.0, 0.06, -0.8, 0.8, "soil", 2, top=2)
    for x in (-0.34, 0.34):
        p.box(x - 0.04, x + 0.04, 0.0, 0.08, -0.8, 0.8, "limestone", 2, top=3)
    p.box(-0.3, 0.3, 0.0, 0.08, 0.72, 0.8, "limestone", 2, top=3)
    p.box(-0.26, 0.26, 0.0, 0.12, -0.88, -0.66, "limestone", 2, top=3)
    p.box(-0.2, 0.2, 0.12, 0.62, -0.84, -0.7, "limestone", 3, front=3)
    p.box(-0.23, 0.23, 0.62, 0.68, -0.86, -0.68, "limestone", 3, top=4)
    for x in (-0.17, 0.17):
        p.cyl_z(-0.86, -0.68, x, 0.72, 0.045, "limestone", 3, seg=6)
    p.box(-0.14, 0.14, 0.3, 0.52, -0.705, -0.695, "stone_wall", 2)
    p.prism_z(-0.705, -0.695, [(-0.14, 0.26), (0.14, 0.26), (0.0, 0.2)], "leaf", [3])
    return p


def grave_lawn(rng: random.Random) -> Prop:
    p = Prop()
    # A lawn cemetery plot: level grass with a bronze plaque set flush in a granite surround at the head,
    # and a small vase of flowers beside it.
    p.box(-0.36, 0.36, 0.0, 0.03, -0.82, 0.82, "leaf", 2, top=3)
    p.box(-0.24, 0.24, 0.0, 0.05, -0.8, -0.56, "granite", 2, top=3)
    p.box(-0.18, 0.18, 0.05, 0.06, -0.76, -0.6, "copper", 3)
    p.box(-0.14, 0.14, 0.06, 0.065, -0.7, -0.66, "copper", 1)
    p.cyl_y(0.3, -0.68, 0.03, 0.03, 0.14, "copper", 2, seg=6)
    for i in range(4):
        p.cyl_y(0.3 + _jitter(rng, 0.03), -0.68 + _jitter(rng, 0.03), 0.025, 0.14, 0.2, rng.choice(["berry", "ore_gold", "plaster"]), 3, seg=5)
    return p


def grave_natural(rng: random.Random) -> Prop:
    p = Prop()
    # A natural burial of the coming age: a grassed plot under a young tree planted for the dead, with a
    # small flat stone at its foot and a faint light set in it.
    p.box(-0.36, 0.36, 0.0, 0.03, -0.82, 0.82, "moss", 2, top=3)
    p.cyl_y(0.0, -0.6, 0.03, 0.03, 0.62, "bark", 1, seg=5)
    h = rng.uniform(1.15, 1.35)
    p.cyl_y(0.0, -0.6, 0.18, 0.55, 0.85, "leaf", 2, seg=7, r1=0.24, top=3)
    p.cyl_y(0.0, -0.6, 0.24, 0.85, h, "leaf", 3, seg=7, r1=0.08, top=3)
    p.box(-0.12, 0.12, 0.03, 0.06, -0.36, -0.24, "granite", 2, top=3)
    p.box(-0.08, 0.08, 0.06, 0.065, -0.32, -0.28, "blueprint", 4)
    return p


def research_farming(rng: random.Random) -> Prop:
    p = Prop()
    # A farming village's reckoning: a notched calendar post for the seasons, clay counting tokens in a
    # bowl, tally sticks on a woven mat, and the sheaf the reckoning is for.
    p.box(-0.42, 0.42, 0.0, 0.015, -0.36, 0.3, "wattle", 2, top=3)
    p.box(-0.05, 0.05, 0.0, 0.92, 0.32, 0.42, "wood_pale", 2, top=3)
    for k in range(9):
        y = 0.16 + k * 0.08
        p.box(-0.055, 0.0, y, y + 0.02, 0.315, 0.32, "bark", 1)
    p.cyl_y(-0.2, -0.1, 0.1, 0.015, 0.1, "daub", 2, seg=7, r1=0.12)
    for i in range(6):
        p.cyl_y(-0.2 + _jitter(rng, 0.06), -0.1 + _jitter(rng, 0.06), 0.02, 0.1, 0.13, "sandstone", 2, seg=4)
    for i in range(5):
        x = 0.06 + i * 0.05
        p.box(x - 0.01, x + 0.01, 0.015, 0.035, -0.28, -0.02, "wood_pale", 3)
    p.cyl_y(0.3, 0.12, 0.06, 0.0, 0.5, "thatch", 2, seg=6, r1=0.1)
    p.cyl_y(-0.32, 0.12, 0.1, 0.0, 0.18, "bark", 1, seg=6, top=2)
    return p


def research_bronze(rng: random.Random) -> Prop:
    p = Prop()
    # A Bronze Age scribe's place: a mud-brick bench with clay tablets drying on a board, a reed stylus, a
    # jar of water to keep the clay soft, a basket of finished tablets and a reed-mat stool.
    p.box(-0.44, 0.44, 0.0, 0.42, 0.06, 0.4, "sandstone", 2, top=3)
    p.box(-0.42, 0.42, 0.42, 0.44, 0.1, 0.36, "plank", 2, top=3)
    for i in range(4):
        x = -0.34 + i * 0.16
        p.box(x - 0.05, x + 0.05, 0.44, 0.465, 0.14 + _jitter(rng, 0.02), 0.26, "daub", 3, top=3)
    p.box(-0.01, 0.12, 0.45, 0.455, 0.27, 0.3, "wood_pale", 2)
    p.box(-0.44, 0.44, 0.0, 0.7, 0.4, 0.46, "sandstone", 1, top=2)
    for i in range(5):
        x = -0.36 + i * 0.17
        p.box(x - 0.06, x + 0.06, 0.48, 0.62, 0.38, 0.4, "daub", 2)
    p.cyl_y(0.34, -0.14, 0.07, 0.0, 0.3, "roof_tile", 2, seg=7, r1=0.05)
    p.cyl_y(0.34, -0.14, 0.05, 0.3, 0.34, "roof_tile", 1, seg=6)
    p.cyl_y(-0.32, -0.22, 0.12, 0.0, 0.16, "wattle", 2, seg=8, r1=0.13)
    p.box(-0.38, -0.26, 0.16, 0.2, -0.26, -0.18, "daub", 3)
    p.cyl_y(0.0, -0.22, 0.13, 0.0, 0.16, "thatch", 2, seg=8, top=3)
    return p


def research_classical(rng: random.Random) -> Prop:
    p = Prop()
    # A Greek or Roman study: a stone-footed table with a scroll unrolled on it and a set of wax tablets, a
    # round leather case of scrolls, a bronze armillary sphere on a stand, and a folding stool.
    p.box(-0.42, 0.42, 0.62, 0.66, -0.06, 0.34, "plank", 2, top=3)
    for x in (-0.36, 0.36):
        p.box(x - 0.04, x + 0.04, 0.0, 0.62, 0.0, 0.28, "limestone", 3)
        p.box(x - 0.06, x + 0.06, 0.0, 0.05, -0.02, 0.3, "limestone", 2)
    p.box(-0.24, 0.12, 0.66, 0.665, 0.04, 0.2, "plaster", 4)
    for x in (-0.25, 0.13):
        p.cyl_z(0.03, 0.21, x, 0.68, 0.02, "plaster", 3, seg=5)
    p.box(0.18, 0.36, 0.66, 0.69, 0.02, 0.26, "timber_dark", 2, top=1)
    p.box(0.2, 0.34, 0.69, 0.7, 0.04, 0.24, "leaf_dry", 2)
    p.cyl_y(-0.36, -0.28, 0.09, 0.0, 0.3, "hide", 2, seg=8)
    for i in range(5):
        p.cyl_y(-0.36 + _jitter(rng, 0.04), -0.28 + _jitter(rng, 0.04), 0.022, 0.3, 0.38, "plaster", 3, seg=5)
    p.cyl_y(0.32, -0.26, 0.06, 0.0, 0.03, "copper", 2, seg=6)
    p.cyl_y(0.32, -0.26, 0.012, 0.03, 0.62, "copper", 2, seg=4)
    p.cyl_y(0.32, -0.26, 0.12, 0.74, 0.75, "copper", 3, seg=10)
    p.cyl_x(0.315, 0.325, 0.745, -0.26, 0.12, "copper", 3, seg=10)
    p.cyl_z(-0.265, -0.255, 0.32, 0.745, 0.12, "copper", 3, seg=10)
    p.cyl_y(0.32, -0.26, 0.03, 0.72, 0.77, "ore_gold", 3, seg=6)
    p.box(-0.12, 0.12, 0.34, 0.37, -0.36, -0.22, "hide", 2)
    for x in (-0.1, 0.1):
        p.box(x - 0.012, x + 0.012, 0.0, 0.34, -0.38, -0.2, "copper", 1)
    return p


def research_exotic(rng: random.Random) -> Prop:
    p = Prop()
    # A study of the coming age: a round white table whose top shows a lit model hanging in the air above
    # it, and a moulded chair.
    p.cyl_y(0.0, 0.1, 0.08, 0.0, 0.66, "plaster", 3, seg=8, r1=0.06)
    p.cyl_y(0.0, 0.1, 0.36, 0.66, 0.72, "plaster", 4, seg=12)
    p.cyl_y(0.0, 0.1, 0.33, 0.72, 0.725, "glass", 1, seg=12)
    for k, r in enumerate((0.16, 0.12, 0.07)):
        p.cyl_y(0.0, 0.1, r, 0.86 + k * 0.1, 0.875 + k * 0.1, "blueprint", 4, seg=10)
    p.cyl_y(0.0, 0.1, 0.012, 0.725, 1.1, "blueprint", 4, seg=4)
    p.cyl_y(0.0, -0.34, 0.1, 0.0, 0.03, "ore_silver", 2, seg=8)
    p.cyl_y(0.0, -0.34, 0.025, 0.03, 0.4, "ore_silver", 3, seg=5)
    p.box(-0.16, 0.16, 0.4, 0.46, -0.44, -0.24, "plaster", 4)
    p.prism_x(-0.16, 0.16, [(-0.46, 0.46), (-0.42, 0.46), (-0.4, 0.78), (-0.46, 0.74)], "plaster", [4])
    return p


def dining_farming(rng: random.Random) -> Prop:
    p = Prop()
    # A farming household's meal: a low plank table on squat legs with earthenware bowls, a flat loaf and a
    # jug of milk, two log stools, and a reed mat underneath.
    p.box(-0.42, 0.42, 0.0, 0.01, -0.36, 0.32, "wattle", 2, top=3)
    p.box(-0.32, 0.32, 0.3, 0.35, -0.16, 0.18, "plank", 2, top=3)
    for x in (-0.26, 0.26):
        for z in (-0.12, 0.14):
            p.box(x - 0.035, x + 0.035, 0.0, 0.3, z - 0.035, z + 0.035, "bark", 1)
    for x in (-0.16, 0.12):
        p.cyl_y(x, -0.06, 0.06, 0.35, 0.4, "daub", 2, seg=6, r1=0.075)
    p.cyl_y(0.02, 0.1, 0.08, 0.35, 0.38, "thatch", 3, seg=7)
    p.cyl_y(0.22, 0.08, 0.04, 0.35, 0.5, "daub", 2, seg=6, r1=0.03)
    for x in (-0.18, 0.18):
        p.cyl_y(x + _jitter(rng, 0.03), -0.34, 0.08, 0.0, 0.22, "bark", 1, seg=6, top=3)
    return p


def dining_bronze(rng: random.Random) -> Prop:
    p = Prop()
    # An Egyptian household meal: a small pedestal table heaped with loaves and fruit, a tall beer jar on a
    # ring stand, low stools with woven seats, all on a reed mat.
    p.box(-0.42, 0.42, 0.0, 0.01, -0.36, 0.34, "thatch", 2, top=3)
    p.cyl_y(0.0, 0.02, 0.06, 0.01, 0.4, "timber_dark", 2, seg=6, r1=0.04)
    p.cyl_y(0.0, 0.02, 0.2, 0.4, 0.44, "plank", 3, seg=10)
    for i in range(5):
        a = i * 1.25
        p.cyl_y(0.1 * math.cos(a), 0.02 + 0.1 * math.sin(a), 0.045, 0.44, 0.5, "thatch", 3, seg=6)
    p.cyl_y(0.0, 0.02, 0.05, 0.44, 0.54, "leaf", 3, seg=6, r1=0.02)
    p.cyl_y(0.32, 0.22, 0.06, 0.01, 0.06, "roof_tile", 1, seg=6)
    p.cyl_y(0.32, 0.22, 0.08, 0.06, 0.34, "roof_tile", 2, seg=7, r1=0.03)
    for x in (-0.24, 0.2):
        z = -0.28
        p.box(x - 0.1, x + 0.1, 0.18, 0.22, z - 0.08, z + 0.08, "wattle", 3, top=3)
        for dx in (-0.08, 0.08):
            for dz in (-0.06, 0.06):
                p.box(x + dx - 0.012, x + dx + 0.012, 0.0, 0.18, z + dz - 0.012, z + dz + 0.012, "timber_dark", 1)
    return p


def dining_classical(rng: random.Random) -> Prop:
    p = Prop()
    # A Roman dinner: a dining couch to recline on, with its mattress, cushions and raised head end, a small
    # round three-legged table in front with dishes, and a bronze wine mixing bowl.
    cloth = rng.choice(["cloth", "tunic", "berry"])
    for x in (-0.42, 0.42):
        for z in (0.12, 0.42):
            p.box(x - 0.03, x + 0.03, 0.0, 0.34, z - 0.03, z + 0.03, "timber_dark", 2)
    p.box(-0.44, 0.44, 0.3, 0.36, 0.08, 0.46, "timber_dark", 2, top=3)
    p.box(-0.43, 0.43, 0.36, 0.44, 0.09, 0.45, cloth, 2, top=3)
    p.prism_z(0.09, 0.45, [(-0.46, 0.36), (-0.4, 0.36), (-0.4, 0.5), (-0.46, 0.62)], "timber_dark", [2, 3, 3, 2])
    for x in (-0.3, -0.06):
        p.box(x - 0.08, x + 0.08, 0.44, 0.52, 0.28, 0.42, cloth, 3)
    p.cyl_y(0.0, -0.18, 0.16, 0.4, 0.43, "limestone", 3, seg=10)
    for a in (0.5, 2.6, 4.7):
        p.box(0.11 * math.cos(a) - 0.015, 0.11 * math.cos(a) + 0.015, 0.0, 0.4,
              -0.18 + 0.11 * math.sin(a) - 0.015, -0.18 + 0.11 * math.sin(a) + 0.015, "copper", 2)
    for x in (-0.06, 0.07):
        p.cyl_y(x, -0.2, 0.05, 0.43, 0.45, "roof_tile", 3, seg=6)
    p.cyl_y(0.0, -0.1, 0.03, 0.43, 0.5, "copper", 3, seg=5)
    p.cyl_y(0.34, -0.3, 0.06, 0.0, 0.08, "copper", 2, seg=6)
    p.cyl_y(0.34, -0.3, 0.06, 0.08, 0.28, "copper", 3, seg=8, r1=0.12)
    p.cyl_y(0.34, -0.3, 0.11, 0.27, 0.28, "cloth", 1, seg=8)
    return p


def dining_exotic(rng: random.Random) -> Prop:
    p = Prop()
    # A table of the coming age: a round white pedestal table with a glass top and a lit centre, and two
    # moulded shell chairs on single stems.
    p.cyl_y(0.0, 0.0, 0.16, 0.0, 0.03, "ore_silver", 2, seg=10)
    p.cyl_y(0.0, 0.0, 0.05, 0.03, 0.5, "plaster", 4, seg=8)
    p.cyl_y(0.0, 0.0, 0.32, 0.5, 0.53, "plaster", 4, seg=12)
    p.cyl_y(0.0, 0.0, 0.3, 0.53, 0.535, "glass", 3, seg=12)
    p.cyl_y(0.0, 0.0, 0.05, 0.535, 0.6, "blueprint", 4, seg=8)
    shell = rng.choice(["plaster", "tunic", "leaf"])
    for x in (-0.22, 0.22):
        z = -0.36
        p.cyl_y(x, z, 0.08, 0.0, 0.02, "ore_silver", 2, seg=8)
        p.cyl_y(x, z, 0.02, 0.02, 0.28, "ore_silver", 3, seg=5)
        p.cyl_y(x, z, 0.12, 0.28, 0.33, shell, 3, seg=8, r1=0.13)
        p.prism_x(x - 0.12, x + 0.12, [(z - 0.13, 0.32), (z - 0.08, 0.32), (z - 0.06, 0.58), (z - 0.12, 0.6)], shell, [3])
    return p


def butcher_farming(rng: random.Random) -> Prop:
    p = Prop()
    # A farmstead's slaughter place: a carcass hung from a tripod of poles, a log chopping block with a
    # stone-headed axe in it, and a wooden trough under the carcass.
    for a in (0.6, 2.7, 4.8):
        p.prism_x(-0.02, 0.02, [(0.12 + 0.3 * math.sin(a) - 0.02, 0.0), (0.12 + 0.3 * math.sin(a) + 0.02, 0.0), (0.14, 1.12), (0.1, 1.12)], "bark", [1])
        p.box(0.3 * math.cos(a) - 0.025, 0.3 * math.cos(a) + 0.025, 0.0, 0.04, 0.12 + 0.3 * math.sin(a) - 0.025, 0.12 + 0.3 * math.sin(a) + 0.025, "bark", 1)
    for a in (0.6, 2.7, 4.8):
        x, z = 0.3 * math.cos(a), 0.12 + 0.3 * math.sin(a)
        p.prism_z(z - 0.02, z + 0.02, [(x - 0.02, 0.0), (x + 0.02, 0.0), (0.02, 1.12), (-0.02, 1.12)], "bark", [1])
    p.box(-0.006, 0.006, 0.82, 1.1, 0.114, 0.126, "hide", 1)
    p.cyl_y(0.0, 0.12, 0.08, 0.36, 0.82, "berry", 2, seg=6, r1=0.11)
    p.cyl_y(0.0, 0.12, 0.05, 0.3, 0.36, "plaster", 3, seg=5)
    p.box(-0.18, 0.18, 0.0, 0.1, 0.02, 0.22, "wood_pale", 2, top=1)
    p.cyl_y(-0.28, -0.28, 0.13, 0.0, 0.34, "bark", 1, seg=7, top=3)
    p.box(-0.3, -0.26, 0.34, 0.6, -0.3, -0.26, "wood_pale", 2)
    p.rock(rng, -0.28, 0.52, -0.3, 0.12, 0.08, 0.05, "granite", 2)
    return p


def butcher_bronze(rng: random.Random) -> Prop:
    p = Prop()
    # A Bronze Age butcher's yard: a mud-brick bench with a stone slab and a bronze knife, joints hung from a
    # beam on two forked posts, and fired-clay jars of salt for curing.
    p.box(-0.44, 0.1, 0.0, 0.5, -0.3, 0.02, "sandstone", 2, top=3)
    p.box(-0.42, 0.08, 0.5, 0.54, -0.28, 0.0, "granite", 2, top=3)
    p.box(-0.3, -0.1, 0.54, 0.58, -0.22, -0.06, "berry", 2, top=3)
    p.box(-0.04, 0.06, 0.54, 0.55, -0.2, -0.12, "copper", 3)
    for x in (-0.44, 0.44):
        for z in (-0.4, 0.4):
            p.cyl_y(x, z, 0.022, 0.0, 1.12, "wood_pale", 2, seg=5)
    p.box(-0.48, 0.48, 1.12, 1.15, -0.44, 0.44, "wattle", 3, top=3)
    for i in range(3):
        x = -0.24 + i * 0.24
        p.box(x - 0.005, x + 0.005, 0.86, 1.12, 0.335, 0.345, "hide", 1)
        p.cyl_y(x, 0.34, 0.05, 0.6, 0.86, "berry", 2, seg=6, r1=0.07)
    for x, z in ((0.3, -0.2), (0.22, 0.02)):
        p.cyl_y(x, z, 0.08, 0.0, 0.26, "roof_tile", 2, seg=7, r1=0.06)
        p.cyl_y(x, z, 0.06, 0.26, 0.28, "plaster", 4, seg=7)
    return p


def butcher_classical(rng: random.Random) -> Prop:
    p = Prop()
    # A Roman butcher's stall: a marble-topped counter with a cleaver and joints, a hook rail with cuts
    # hanging, and the steelyard balance the Romans weighed meat on.
    p.box(-0.44, 0.44, 0.0, 0.66, -0.34, -0.04, "plaster", 2, front=2)
    p.box(-0.46, 0.46, 0.66, 0.71, -0.36, -0.02, "limestone", 3, top=4)
    p.box(-0.3, -0.06, 0.71, 0.75, -0.26, -0.12, "berry", 2, top=3)
    p.box(0.0, 0.12, 0.71, 0.72, -0.24, -0.14, "iron", 1)
    p.box(0.1, 0.16, 0.71, 0.73, -0.2, -0.18, "timber_dark", 1)
    for x in (-0.42, 0.42):
        p.box(x - 0.025, x + 0.025, 0.0, 1.2, 0.36, 0.42, "timber_dark", 2)
    p.box(-0.44, 0.44, 1.14, 1.2, 0.36, 0.42, "timber_dark", 2)
    for i in range(4):
        x = -0.3 + i * 0.2
        p.box(x - 0.005, x + 0.005, 0.96, 1.14, 0.385, 0.395, "iron", 1)
        p.cyl_y(x, 0.39, 0.06, 0.66, 0.96, "berry", 2, seg=6, r1=0.035)
    p.box(0.26, 0.27, 0.96, 1.14, 0.06, 0.07, "iron", 1)
    p.box(0.06, 0.4, 0.95, 0.965, 0.055, 0.075, "copper", 3)
    p.cyl_y(0.1, 0.065, 0.06, 0.82, 0.84, "copper", 3, seg=7)
    p.box(0.095, 0.105, 0.84, 0.95, 0.06, 0.07, "copper", 2)
    p.cyl_y(0.36, 0.065, 0.03, 0.88, 0.95, "copper", 2, seg=5)
    p.box(0.25, 0.28, 1.14, 1.2, 0.04, 0.42, "timber_dark", 2)
    p.prism_x(-0.5, 0.5, [(0.48, 1.2), (0.48, 1.26), (-0.16, 1.08), (-0.16, 1.02)], "roof_tile", [2])
    p.box(-0.44, 0.44, 0.08, 0.16, -0.345, -0.34, "berry", 2)
    return p


def butcher_modern(rng: random.Random) -> Prop:
    p = Prop()
    # A modern cutting room: a stainless steel table with a plastic chopping board, a band saw on its stand,
    # and white tubs for the cuts.
    p.box(-0.46, 0.08, 0.84, 0.88, -0.3, 0.1, "ore_silver", 3, top=4)
    for x in (-0.43, 0.05):
        for z in (-0.27, 0.07):
            p.box(x - 0.015, x + 0.015, 0.0, 0.84, z - 0.015, z + 0.015, "ore_silver", 2)
    p.box(-0.44, 0.06, 0.22, 0.24, -0.28, 0.08, "ore_silver", 2)
    p.box(-0.36, -0.08, 0.88, 0.9, -0.24, 0.0, "plaster", 4)
    p.box(-0.3, -0.16, 0.9, 0.94, -0.18, -0.06, "berry", 2, top=3)
    p.box(0.18, 0.44, 0.0, 0.8, 0.1, 0.42, "plaster", 4)
    p.box(0.16, 0.46, 0.8, 0.84, 0.08, 0.44, "ore_silver", 3)
    p.box(0.2, 0.42, 0.84, 1.5, 0.3, 0.42, "plaster", 4)
    p.box(0.2, 0.42, 1.38, 1.5, 0.08, 0.3, "plaster", 4)
    p.box(0.29, 0.33, 0.84, 1.38, 0.18, 0.2, "ore_silver", 3)
    for x, z in ((-0.3, 0.3), (-0.08, 0.32)):
        p.box(x - 0.1, x + 0.1, 0.0, 0.2, z - 0.1, z + 0.1, "plaster", 4, top=3)
    return p


def butcher_exotic(rng: random.Random) -> Prop:
    p = Prop()
    # A meat station of the coming age: cultured meat taken from a lit growth tank, cut under a glass hood on
    # a white bench, and packed in trays.
    p.box(-0.46, 0.46, 0.0, 0.8, -0.32, 0.06, "plaster", 4)
    p.box(-0.46, 0.46, 0.04, 0.06, -0.33, -0.32, "blueprint", 4)
    p.box(-0.46, 0.46, 0.8, 0.84, -0.34, 0.08, "ore_silver", 3, top=4)
    p.box(-0.36, 0.0, 0.84, 1.14, -0.26, 0.02, "glass", 4, top=4)
    p.box(-0.26, -0.1, 0.84, 0.9, -0.18, -0.06, "berry", 3)
    for i in range(3):
        x = 0.1 + i * 0.11
        p.box(x - 0.045, x + 0.045, 0.84, 0.87, -0.24, -0.1, "plaster", 4, top=3)
        p.box(x - 0.035, x + 0.035, 0.87, 0.875, -0.22, -0.12, "berry", 3)
    p.cyl_y(0.28, 0.3, 0.13, 0.0, 0.08, "ore_silver", 2, seg=10)
    p.cyl_y(0.28, 0.3, 0.12, 0.08, 1.2, "glass", 4, seg=10)
    p.cyl_y(0.28, 0.3, 0.07, 0.3, 0.9, "berry", 3, seg=8)
    p.cyl_y(0.28, 0.3, 0.13, 1.2, 1.3, "ore_silver", 3, seg=10)
    return p


def tailor_stone_age(rng: random.Random) -> Prop:
    p = Prop()
    # Stone Age clothing work: a hide laced into a pole frame for scraping, a scraping stone and a bone awl
    # with sinew, and a fur cloak drying over a rock.
    for x in (-0.36, 0.36):
        p.cyl_y(x, 0.32, 0.025, 0.0, 1.0, "bark", 1, seg=5)
    for y in (0.14, 0.94):
        p.cyl_x(-0.38, 0.38, y, 0.32, 0.022, "bark", 1, seg=5)
    p.box(-0.28, 0.28, 0.2, 0.88, 0.31, 0.33, "hide", 3)
    for k in range(5):
        y = 0.24 + k * 0.15
        p.box(-0.34, -0.28, y, y + 0.01, 0.315, 0.325, "plaster", 3)
        p.box(0.28, 0.34, y, y + 0.01, 0.315, 0.325, "plaster", 3)
    p.rock(rng, -0.2, 0.0, -0.18, 0.34, 0.2, 0.26, "granite", 2)
    p.box(-0.34, -0.04, 0.14, 0.22, -0.3, -0.06, "hide", 2, top=1)
    p.rock(rng, 0.2, 0.0, -0.22, 0.12, 0.05, 0.08, "ore_rock", 2)
    p.box(0.3, 0.32, 0.0, 0.015, -0.3, -0.14, "plaster", 4)
    p.cyl_y(0.34, -0.06, 0.04, 0.0, 0.03, "leaf_dry", 2, seg=5)
    return p


def tailor_farming(rng: random.Random) -> Prop:
    p = Prop()
    # A farming household's spinning and weaving: a band loom tied between a post and a peg, a distaff of
    # flax and a drop spindle, and a basket of fleece by a log stool.
    p.box(-0.42, -0.34, 0.0, 0.8, 0.32, 0.4, "bark", 1, top=2)
    p.box(0.32, 0.38, 0.0, 0.2, -0.06, 0.0, "wood_pale", 2)
    p.prism_x(-0.43, -0.33, [(0.34, 0.6), (0.36, 0.6), (-0.04, 0.17), (-0.06, 0.17)], rng.choice(["tunic", "cloth", "berry"]), [3])
    p.box(-0.46, -0.3, 0.15, 0.19, -0.08, -0.04, "wood_pale", 2)
    p.cyl_y(-0.2, -0.22, 0.1, 0.0, 0.22, "bark", 1, seg=6, top=3)
    p.cyl_y(0.06, -0.24, 0.015, 0.0, 0.7, "wood_pale", 2, seg=4)
    p.cyl_y(0.06, -0.24, 0.06, 0.52, 0.68, "leaf_dry", 3, seg=6, r1=0.03)
    p.cyl_y(0.18, -0.3, 0.008, 0.1, 0.4, "wood_pale", 3, seg=4)
    p.cyl_y(0.18, -0.3, 0.035, 0.1, 0.13, "daub", 2, seg=6)
    p.cyl_y(0.3, 0.14, 0.12, 0.0, 0.18, "wattle", 2, seg=8, r1=0.14)
    p.cyl_y(0.3, 0.14, 0.12, 0.17, 0.22, "plaster", 4, seg=8, r1=0.08)
    return p


def tailor_bronze(rng: random.Random) -> Prop:
    p = Prop()
    # An Egyptian ground loom: the warp stretched between two beams pegged to the floor, white linen half
    # woven, a spinning bowl with its thread, and folded linen on a stool.
    for z in (-0.38, 0.38):
        p.cyl_x(-0.32, 0.32, 0.05, z, 0.03, "timber_dark", 2, seg=5)
        for x in (-0.36, 0.36):
            p.box(x - 0.02, x + 0.02, 0.0, 0.12, z - 0.02, z + 0.02, "plank", 2)
    p.box(-0.28, 0.28, 0.07, 0.075, -0.36, 0.36, "wood_pale", 3)
    p.box(-0.28, 0.28, 0.075, 0.085, -0.36, 0.0, "plaster", 4)
    p.cyl_x(-0.3, 0.3, 0.1, 0.02, 0.015, "plank", 2, seg=4)
    p.cyl_x(-0.3, 0.3, 0.1, 0.12, 0.012, "plank", 2, seg=4)
    p.cyl_y(0.4, -0.14, 0.06, 0.0, 0.06, "roof_tile", 2, seg=7, r1=0.08)
    p.cyl_y(0.4, -0.14, 0.006, 0.06, 0.5, "plaster", 4, seg=3)
    p.box(0.3, 0.46, 0.0, 0.22, 0.14, 0.3, "plank", 2, top=3)
    p.box(0.31, 0.45, 0.22, 0.28, 0.16, 0.28, "plaster", 4)
    return p


def tailor_classical(rng: random.Random) -> Prop:
    p = Prop()
    # A Classical dyer and cloth seller: a stone dye vat, a pole rack with dyed lengths of wool drying, a
    # table with a folded tunic and iron shears, and a basket of raw wool.
    p.cyl_y(-0.24, -0.18, 0.18, 0.0, 0.4, "limestone", 2, seg=8, top=3)
    p.cyl_y(-0.24, -0.18, 0.15, 0.39, 0.4, "cloth", 1, seg=8)
    for x in (-0.42, 0.42):
        p.box(x - 0.02, x + 0.02, 0.0, 1.1, 0.38, 0.42, "timber_dark", 2)
    p.box(-0.44, 0.44, 1.06, 1.1, 0.38, 0.42, "timber_dark", 2)
    for i, c in enumerate(("cloth", "ore_gold", "tunic")):
        x = -0.26 + i * 0.26
        p.box(x - 0.1, x + 0.1, 0.42, 1.06, 0.395, 0.405, c, 3)
    p.box(0.06, 0.44, 0.5, 0.54, -0.36, -0.08, "plank", 2, top=3)
    for x in (0.1, 0.4):
        p.box(x - 0.02, x + 0.02, 0.0, 0.5, -0.32, -0.12, "plank", 1)
    p.box(0.12, 0.3, 0.54, 0.58, -0.3, -0.14, "plaster", 4)
    p.box(0.32, 0.36, 0.54, 0.55, -0.3, -0.16, "iron", 1)
    p.cyl_y(-0.32, 0.18, 0.1, 0.0, 0.16, "wattle", 2, seg=7, r1=0.12)
    p.cyl_y(-0.32, 0.18, 0.11, 0.15, 0.2, "plaster", 4, seg=7, r1=0.07)
    return p


def tailor_modern(rng: random.Random) -> Prop:
    p = Prop()
    # A modern workroom: an electric sewing machine and an overlocker on a white desk, a pressing table with
    # a steam iron, and a rail of finished clothes on hangers.
    p.box(-0.46, 0.1, 0.72, 0.75, -0.28, 0.06, "plaster", 4)
    for x in (-0.44, 0.08):
        p.box(x - 0.02, x + 0.02, 0.0, 0.72, -0.26, 0.04, "ore_silver", 2)
    p.box(-0.36, -0.08, 0.75, 0.8, -0.16, -0.04, "plaster", 4)
    p.box(-0.14, -0.08, 0.8, 0.96, -0.14, -0.06, "plaster", 4)
    p.box(-0.36, -0.08, 0.94, 1.0, -0.14, -0.06, "plaster", 4)
    p.box(-0.36, -0.32, 0.8, 0.94, -0.14, -0.06, "tunic", 2)
    p.box(-0.02, 0.08, 0.75, 0.88, -0.16, -0.04, "ore_steel", 2)
    p.box(-0.4, -0.12, 0.75, 0.76, -0.26, -0.18, rng.choice(["berry", "leaf", "tunic"]), 3)
    for x in (-0.42, 0.42):
        p.box(x - 0.015, x + 0.015, 0.0, 1.3, 0.38, 0.42, "ore_silver", 2)
    p.box(-0.44, 0.44, 1.28, 1.3, 0.38, 0.42, "ore_silver", 3)
    for i in range(6):
        x = -0.32 + i * 0.13
        p.box(x - 0.055, x + 0.055, 0.6, 1.24, 0.36, 0.44, rng.choice(["berry", "tunic", "plaster", "leaf", "ore_gold", "iron"]), 3)
    p.box(0.2, 0.46, 0.8, 0.84, -0.44, -0.24, "ore_steel", 3, top=4)
    p.box(0.3, 0.34, 0.0, 0.8, -0.36, -0.32, "ore_silver", 2)
    p.box(0.32, 0.42, 0.84, 0.9, -0.38, -0.32, "plaster", 4)
    return p


def tailor_exotic(rng: random.Random) -> Prop:
    p = Prop()
    # A garment maker of the coming age: a white knitting unit fed from a rack of coloured spools, turning
    # out a finished garment behind glass, with a body scanner frame to measure the wearer.
    p.box(-0.46, 0.14, 0.0, 0.9, -0.2, 0.3, "plaster", 4)
    p.box(-0.46, 0.14, 0.04, 0.06, -0.21, -0.2, "blueprint", 4)
    p.box(-0.38, 0.06, 0.4, 0.8, -0.21, -0.2, "glass", 4)
    p.box(-0.26, -0.06, 0.46, 0.72, -0.2, -0.12, rng.choice(["berry", "tunic", "leaf"]), 3)
    p.box(-0.46, 0.14, 0.9, 0.94, -0.2, 0.3, "ore_silver", 3, top=4)
    for i, c in enumerate(("berry", "tunic", "leaf", "ore_gold", "plaster")):
        x = -0.4 + i * 0.12
        p.cyl_y(x, 0.2, 0.04, 0.94, 1.06, c, 3, seg=6)
    for x in (0.24, 0.44):
        p.box(x - 0.02, x + 0.02, 0.0, 1.3, -0.05, 0.05, "ore_silver", 3)
    p.box(0.22, 0.46, 1.26, 1.3, -0.05, 0.05, "ore_silver", 3)
    p.box(0.26, 0.42, 0.0, 0.02, -0.12, 0.12, "blueprint", 4)
    p.box(0.255, 0.265, 0.2, 1.2, -0.01, 0.01, "blueprint", 4)
    return p


def stonecutter_bronze(rng: random.Random) -> Prop:
    p = Prop()
    # A Bronze Age stoneworker's yard: a limestone block being split with wooden wedges along a row of slots,
    # a copper saw with its trough of sand, dolerite pounding stones, and a water jar to swell the wedges.
    p.box(-0.42, 0.12, 0.0, 0.4, -0.06, 0.38, "limestone", 2, top=3)
    for i in range(4):
        z = 0.0 + i * 0.11
        p.box(-0.18, -0.1, 0.4, 0.46, z - 0.02, z + 0.02, "wood_pale", 2)
    p.box(-0.42, 0.12, 0.395, 0.4, 0.15, 0.17, "stone_wall", 1)
    p.box(0.16, 0.44, 0.0, 0.08, -0.36, -0.14, "plank", 1, top=1)
    p.box(0.18, 0.42, 0.075, 0.085, -0.34, -0.16, "sandstone", 3)
    p.box(0.14, 0.46, 0.09, 0.1, -0.26, -0.24, "copper", 3)
    p.box(0.42, 0.46, 0.09, 0.2, -0.26, -0.24, "wood_pale", 2)
    for i in range(3):
        p.rock(rng, -0.3 + i * 0.13, 0.0, -0.32 + _jitter(rng, 0.04), 0.1, 0.09, 0.1, "iron", 1)
    p.cyl_y(0.32, 0.22, 0.08, 0.0, 0.3, "roof_tile", 2, seg=7, r1=0.05)
    return p


def stonecutter_classical(rng: random.Random) -> Prop:
    p = Prop()
    # A Greek or Roman mason's banker: a column drum on a stone bench with its fluting half cut, a capital
    # roughed out on the ground beside it, iron chisels and a mallet, and a rule.
    p.box(-0.44, 0.1, 0.0, 0.32, -0.2, 0.3, "limestone", 2, top=3)
    seg = 12
    p.cyl_y(-0.17, 0.05, 0.2, 0.32, 0.66, "limestone", 3, seg=seg, top=4)
    for i in range(0, seg, 2):
        a = 2 * math.pi * (i + 0.5) / seg
        x, z = -0.17 + 0.2 * math.cos(a), 0.05 + 0.2 * math.sin(a)
        p.box(x - 0.012, x + 0.012, 0.34, 0.64, z - 0.012, z + 0.012, "stone_wall", 2)
    p.box(0.16, 0.44, 0.0, 0.12, 0.04, 0.32, "limestone", 3, top=4)
    p.cyl_y(0.3, 0.18, 0.12, 0.12, 0.2, "limestone", 3, seg=10, r1=0.16)
    for x in (0.18, 0.42):
        p.cyl_z(0.06, 0.3, x, 0.18, 0.04, "limestone", 3, seg=6)
    p.box(-0.06, 0.1, 0.32, 0.33, -0.16, -0.12, "iron", 1)
    p.box(0.0, 0.12, 0.32, 0.335, -0.06, -0.04, "iron", 1)
    p.cyl_x(-0.42, -0.28, 0.36, -0.12, 0.04, "wood_pale", 2, seg=6)
    p.box(-0.3, -0.26, 0.335, 0.345, -0.13, -0.11, "wood_pale", 2)
    p.box(0.16, 0.44, 0.0, 0.01, -0.34, -0.3, "wood_pale", 3)
    return p


def stonecutter_modern(rng: random.Random) -> Prop:
    p = Prop()
    # A modern stone shop: a bridge saw cutting a slab on its water table, a stack of polished slabs on an
    # A-frame, and a hose to keep the blade wet.
    p.box(-0.46, 0.2, 0.0, 0.62, -0.3, 0.3, "ore_steel", 2, top=2)
    p.box(-0.44, 0.18, 0.62, 0.64, -0.28, 0.28, "glass", 3)
    p.box(-0.4, 0.14, 0.64, 0.68, -0.2, 0.18, "granite", 3, top=4)
    for x in (-0.44, 0.18):
        for z in (-0.28, 0.28):
            p.box(x - 0.025, x + 0.025, 0.62, 1.1, z - 0.025, z + 0.025, "ore_gold", 3)
        p.box(x - 0.03, x + 0.03, 1.06, 1.12, -0.3, 0.3, "ore_gold", 3)
    p.box(-0.46, 0.2, 1.06, 1.12, -0.05, 0.05, "ore_gold", 3, top=4)
    p.box(-0.2, -0.04, 0.82, 1.06, -0.08, 0.08, "ore_gold", 2)
    p.cyl_z(-0.01, 0.01, -0.12, 0.76, 0.12, "ore_silver", 3, seg=10)
    p.prism_z(0.22, 0.44, [(0.24, 0.0), (0.46, 0.0), (0.37, 0.9), (0.33, 0.9)], "iron", [1])
    for i in range(3):
        x = 0.27 - i * 0.03
        p.box(x - 0.015, x + 0.015, 0.04, 0.8, 0.0, 0.42, rng.choice(["granite", "limestone", "sandstone"]), 4)
    return p


def stonecutter_exotic(rng: random.Random) -> Prop:
    p = Prop()
    # Stonework of the coming age: a white robotic mill carving a sculpted form out of a block under its
    # gantry, the offcuts going down a chute, a light strip at its foot.
    p.box(-0.46, 0.46, 0.0, 0.4, -0.3, 0.3, "plaster", 4)
    p.box(-0.46, 0.46, 0.04, 0.06, -0.31, -0.3, "blueprint", 4)
    p.box(-0.42, 0.42, 0.4, 0.42, -0.26, 0.26, "ore_silver", 3)
    p.box(-0.18, 0.18, 0.42, 0.62, -0.14, 0.14, "limestone", 3, top=4)
    p.cyl_y(0.0, 0.0, 0.1, 0.62, 0.78, "limestone", 4, seg=8, r1=0.04)
    for x in (-0.44, 0.44):
        p.box(x - 0.025, x + 0.025, 0.4, 1.1, -0.04, 0.04, "ore_silver", 3)
    p.box(-0.46, 0.46, 1.06, 1.12, -0.05, 0.05, "ore_silver", 3)
    p.box(0.06, 0.16, 0.86, 1.06, -0.06, 0.06, "plaster", 4)
    p.cyl_y(0.11, 0.0, 0.015, 0.8, 0.86, "blueprint", 4, seg=4)
    p.prism_x(0.3, 0.44, [(0.3, 0.0), (0.44, 0.0), (0.44, 0.36), (0.3, 0.2)], "ore_silver", [2])
    return p


# ---- Walls and doors (batch 4) -------------------------------------------------------------------------
# A wall cell is a block filling its cell: the body stands to +-0.5, the dressing on each face reaches out to
# +-0.535 (HouseKit.WallFace in the Host, where window and corner dressing sit), and the top is at about 1.02.
# Every face is dressed alike, since a wall is seen from inside and outside. A door's passage runs along x,
# its leaf in the plane x = 0, and the wall line it sits in runs along z, as in the shipped Door.

_SIDES = ("+x", "-x", "+z", "-z")


def _fbox(p, side, u0, u1, y0, y1, d0, d1, swatch, shade, top=None):
    """A box on one face of a wall cell: u along the face, y up, d outward from the body's face at 0.5."""
    if side == "+x":
        p.box(0.5 + d0, 0.5 + d1, y0, y1, u0, u1, swatch, shade, top=top)
    elif side == "-x":
        p.box(-0.5 - d1, -0.5 - d0, y0, y1, u0, u1, swatch, shade, top=top)
    elif side == "+z":
        p.box(u0, u1, y0, y1, 0.5 + d0, 0.5 + d1, swatch, shade, top=top)
    else:
        p.box(u0, u1, y0, y1, -0.5 - d1, -0.5 - d0, swatch, shade, top=top)


def _fprism(p, side, profile, d0, d1, swatch, shade):
    """A flat shape (u, y points) laid on one face of a wall cell, d0..d1 out from the body."""
    if side in ("+x", "-x"):
        x0, x1 = (0.5 + d0, 0.5 + d1) if side == "+x" else (-0.5 - d1, -0.5 - d0)
        p.prism_x(x0, x1, profile, swatch, [shade])
    else:
        z0, z1 = (0.5 + d0, 0.5 + d1) if side == "+z" else (-0.5 - d1, -0.5 - d0)
        p.prism_z(z0, z1, profile, swatch, [shade])


def _coping(p, y0, y1, drip, swatch, shades):
    """A coping over a wall cell: a slab the width of the cell, so it runs on unbroken into the next cell
    whichever way the wall runs, and a drip edge standing proud of each face just under its top. Nothing in
    it reaches past the cell's edge at its top, so two cells side by side never lay one top over another."""
    p.box(-0.5, 0.5, y0, y1, -0.5, 0.5, swatch, shades[-1], top=shades[-1])
    for side in _SIDES:
        _fbox(p, side, -0.5, 0.5, y0 - 0.03, y1 - 0.04, 0.0, drip, swatch, shades[0])


def wall_stone_age(rng: random.Random) -> Prop:
    p = Prop()
    # The windbreak hut's wall: branches woven between corner poles with hides lashed over them, brush heaped
    # along the top. Branch and hide, as the hut is described, and as Upper Palaeolithic shelters were built.
    p.box(-0.47, 0.47, 0.0, 0.9, -0.47, 0.47, "bark", 1, top=1)
    for x in (-0.47, 0.47):
        for z in (-0.47, 0.47):
            p.cyl_y(x, z, 0.06, 0.0, 1.08 + _jitter(rng, 0.06), "bark", 2, seg=5)
    for side in _SIDES:
        u = -0.42
        while u < 0.42:
            w = 0.26 + _jitter(rng, 0.06)
            u1 = min(u + w, 0.43)
            _fbox(p, side, u, u1, 0.08 + _jitter(rng, 0.04), 0.86 + _jitter(rng, 0.06), -0.03, 0.0,
                  rng.choice(["hide", "hide", "leaf_dry"]), rng.choice([2, 3]))
            u = u1 + 0.02
        _fbox(p, side, -0.5, 0.5, 0.5, 0.54, 0.0, 0.025, "bark", 1)
    for i in range(5):
        p.rock(rng, _jitter(rng, 0.3), 0.88, _jitter(rng, 0.3), 0.5, 0.18, 0.5, "leaf_dry", rng.choice([1, 2]))
    return p


def wall_farming(rng: random.Random) -> Prop:
    p = Prop()
    # Wattle and daub: hazel rods woven between stakes, clay and dung pressed over the lower part, the weave
    # left bare above, a thatch coping to keep the rain off the top. The walls of the first farmers' houses.
    p.box(-0.5, 0.5, 0.0, 0.94, -0.5, 0.5, "daub", 2, top=2)
    for side in _SIDES:
        _fbox(p, side, -0.5, 0.5, 0.0, 0.52 + _jitter(rng, 0.05), 0.0, 0.03, "daub", 3)
        for k in range(4):
            y = 0.56 + k * 0.09
            off = 0.0 if k % 2 else 0.012
            _fbox(p, side, -0.5, 0.5, y, y + 0.07, off, off + 0.02, "wattle", 2 + k % 2)
        for u in (-0.33, 0.0, 0.33):
            _fbox(p, side, u - 0.02, u + 0.02, 0.5, 0.94, 0.0, 0.035, "bark", 1)
    _coping(p, 0.9, 1.06, 0.05, "thatch", [2, 3])
    return p


def wall_bronze(rng: random.Random) -> Prop:
    p = Prop()
    # A Bronze Age town house wall: clay and rubble plastered and lime-washed, laced with horizontal timbers at
    # the foot, the middle and the top (as at Troy, Knossos and the Anatolian towns), on a stone footing.
    p.box(-0.5, 0.5, 0.0, 1.0, -0.5, 0.5, "plaster", 3, top=3)
    for side in _SIDES:
        _fbox(p, side, -0.5, 0.5, 0.0, 0.12, 0.0, 0.035, "sandstone", 2)
        for y in (0.14, 0.5, 0.9):
            _fbox(p, side, -0.5, 0.5, y, y + 0.07, 0.0, 0.03, "timber_dark", 1)
    p.box(-0.5, 0.5, 1.0, 1.03, -0.5, 0.5, "daub", 3, top=3)
    return p


def wall_classical(rng: random.Random) -> Prop:
    p = Prop()
    # A Roman house wall: plastered over its rubble and timber, painted red below and white above, as the walls
    # of Pompeii and Herculaneum still are, on a stone plinth, with a coping of terracotta tiles.
    p.box(-0.5, 0.5, 0.0, 0.94, -0.5, 0.5, "plaster", 4, top=4)
    for side in _SIDES:
        _fbox(p, side, -0.5, 0.5, 0.0, 0.08, 0.0, 0.035, "limestone", 3)
        _fbox(p, side, -0.5, 0.5, 0.08, 0.4, 0.0, 0.02, "roof_tile", 2)
        _fbox(p, side, -0.5, 0.5, 0.4, 0.43, 0.0, 0.03, "ore_rock", 2)
    _coping(p, 0.94, 1.04, 0.04, "roof_tile", [2, 3])
    return p


def wall_medieval(rng: random.Random) -> Prop:
    p = Prop()
    # A timber-framed wall: an oak frame of sill, posts, rail and plate with a brace in each bay, the panels
    # filled with wattle and daub and lime-washed, as on the timber-framed houses of medieval towns.
    p.box(-0.5, 0.5, 0.0, 1.0, -0.5, 0.5, "plaster", 3, top=3)
    for side in _SIDES:
        _fbox(p, side, -0.5, 0.5, 0.0, 0.1, 0.0, 0.035, "timber_dark", 1)
        _fbox(p, side, -0.5, 0.5, 0.92, 1.02, 0.0, 0.035, "timber_dark", 1)
        _fbox(p, side, -0.5, 0.5, 0.48, 0.55, 0.0, 0.03, "timber_dark", 1)
        for u in (-0.5, -0.02, 0.44):
            _fbox(p, side, u, u + 0.06, 0.1, 0.92, 0.0, 0.035, "timber_dark", 1)
        lean = 1 if side in ("+x", "+z") else -1
        _fprism(p, side, [(-0.44 * lean, 0.1), (-0.36 * lean, 0.1), (-0.02 * lean, 0.48), (-0.1 * lean, 0.48)],
                0.0, 0.03, "timber_dark", 1)
        _fprism(p, side, [(0.04 * lean, 0.55), (0.12 * lean, 0.55), (0.44 * lean, 0.92), (0.36 * lean, 0.92)], 0.0, 0.03, "timber_dark", 1)
    return p


def wall_industrial(rng: random.Random) -> Prop:
    p = Prop()
    # A weatherboarded wall: lapped boards painted blue-grey, white corner boards, on a brick footing, as on the
    # clapboard houses and cottages of the nineteenth century. One colour for every variant, since the variant
    # is picked per wall cell and a house painted in patches would look wrong.
    paint = "tunic"
    p.box(-0.5, 0.5, 0.0, 1.0, -0.5, 0.5, paint, 2, top=2)
    for side in _SIDES:
        _fbox(p, side, -0.5, 0.5, 0.0, 0.14, 0.0, 0.035, "roof_tile", 1)
        for k in range(7):
            y = 0.14 + k * 0.12
            _fbox(p, side, -0.5, 0.5, y, y + 0.12, 0.0, 0.025, paint, 3)
            _fbox(p, side, -0.5, 0.5, y, y + 0.015, 0.0, 0.03, paint, 1)
        for u in (-0.5, 0.45):
            _fbox(p, side, u, u + 0.05, 0.14, 1.0, 0.0, 0.035, "plaster", 4)
    p.box(-0.5, 0.5, 1.0, 1.03, -0.5, 0.5, "plaster", 4, top=4)
    return p


def wall_modern(rng: random.Random) -> Prop:
    p = Prop()
    # A modern house wall: render and panel cladding in pale grey with vertical joints, a dark plinth and a
    # white fascia along the top, as on the timber-frame and block houses of the late twentieth century.
    p.box(-0.5, 0.5, 0.0, 1.0, -0.5, 0.5, "ore_silver", 3, top=3)
    for side in _SIDES:
        _fbox(p, side, -0.5, 0.5, 0.0, 0.12, 0.0, 0.03, "iron", 1)
        _fbox(p, side, -0.5, 0.5, 0.12, 0.92, 0.0, 0.025, "ore_silver", 3)
        for u in (-0.35, -0.02, 0.31):
            _fbox(p, side, u, u + 0.03, 0.12, 0.92, 0.0, 0.03, "ore_steel", 2)
        _fbox(p, side, -0.5, 0.5, 0.92, 1.02, 0.0, 0.035, "plaster", 4)
    return p


def wall_exotic(rng: random.Random) -> Prop:
    p = Prop()
    # A wall of the coming age: smooth white shell panels with rounded joints, a band of dark glass along the
    # top and a light strip at the foot.
    p.box(-0.5, 0.5, 0.0, 1.0, -0.5, 0.5, "plaster", 4, top=4)
    for side in _SIDES:
        _fbox(p, side, -0.5, 0.5, 0.06, 0.1, 0.0, 0.03, "blueprint", 4)
        _fbox(p, side, -0.46, 0.46, 0.12, 0.7, 0.0, 0.03, "plaster", 4)
        _fbox(p, side, -0.5, 0.5, 0.74, 0.94, 0.0, 0.025, "glass", 4)
    return p


def _door_frame(p, jamb, jamb_shade, lintel, lintel_shade, top=0.84, width=0.28, cap_to=1.02):
    """Jambs either side of the passage and a lintel over it, the wall line running along z."""
    for z0, z1 in ((-0.5, -width), (width, 0.5)):
        p.box(-0.5, 0.5, 0.0, cap_to, z0, z1, jamb, jamb_shade, top=jamb_shade)
    p.box(-0.5, 0.5, top, cap_to, -width, width, lintel, lintel_shade, top=lintel_shade)


# A door cell is as deep as the wall, a whole cell, so a single leaf in the middle would sit in shadow at the
# end of a tunnel. Each door here hangs a leaf just inside both faces, so the door reads from either side of
# the wall, as a door does on a real house however thick its wall.
_LEAF = (-0.44, 0.44)


def door_stone_age(rng: random.Random) -> Prop:
    p = Prop()
    # A hide hung over the hut's doorway between two poles, a pole across the top, brush heaped over it.
    _door_frame(p, "bark", 1, "bark", 1, top=0.86, width=0.3, cap_to=0.9)
    for z in (-0.3, 0.3):
        for x in (-0.47, 0.47):
            p.cyl_y(x, z, 0.05, 0.0, 1.08, "bark", 2, seg=5)
    for side in ("+x", "-x"):
        for u0, u1 in ((-0.46, -0.34), (0.34, 0.46)):
            _fbox(p, side, u0, u1, 0.08, 0.84, 0.0, 0.025, "hide", 2)
    for side in ("+z", "-z"):
        _fbox(p, side, -0.42, 0.42, 0.08, 0.84, 0.0, 0.025, "hide", 3)
    for xc in _LEAF:
        p.box(xc - 0.02, xc + 0.02, 0.12, 0.86, -0.29, 0.29, "hide", 3)
        p.box(xc - 0.035, xc + 0.035, 0.8, 0.86, -0.31, 0.31, "hide", 2)
    for i in range(4):
        p.rock(rng, _jitter(rng, 0.3), 0.88, _jitter(rng, 0.3), 0.5, 0.16, 0.5, "leaf_dry", rng.choice([1, 2]))
    return p


def door_farming(rng: random.Random) -> Prop:
    p = Prop()
    # A wattle hurdle for a door, set in a wattle-and-daub wall under a thatch coping, a post at either side.
    _door_frame(p, "daub", 2, "bark", 1, top=0.82, width=0.28, cap_to=0.94)
    for side in ("+x", "-x"):
        for u0, u1 in ((-0.5, -0.32), (0.32, 0.5)):
            _fbox(p, side, u0, u1, 0.0, 0.52, 0.0, 0.03, "daub", 3)
            for k in range(4):
                y = 0.56 + k * 0.09
                _fbox(p, side, u0, u1, y, y + 0.07, 0.0, 0.02 + 0.012 * (k % 2), "wattle", 2 + k % 2)
        for u0, u1 in ((-0.32, -0.27), (0.27, 0.32)):
            _fbox(p, side, u0, u1, 0.0, 0.94, 0.0, 0.035, "bark", 1)
    for xc in _LEAF:
        for k in range(7):
            y = 0.06 + k * 0.105
            o = 0.01 * (k % 2)
            p.box(xc - 0.025 + o, xc + 0.025 + o, y, y + 0.08, -0.27, 0.27, "wattle", 2 + k % 2)
        for z in (-0.2, 0.0, 0.2):
            p.box(xc - 0.035, xc + 0.035, 0.02, 0.8, z - 0.015, z + 0.015, "bark", 1)
    _coping(p, 0.9, 1.06, 0.05, "thatch", [2, 3])
    return p


def door_bronze(rng: random.Random) -> Prop:
    p = Prop()
    # A lime-washed doorway in a timber-laced wall, a timber lintel and stone threshold, the door a reed mat
    # rolled up under the lintel by day, as in the mud-brick and plaster towns of the Bronze Age.
    _door_frame(p, "plaster", 3, "plaster", 3, top=0.8, width=0.26, cap_to=1.0)
    p.box(-0.5, 0.5, 0.0, 0.04, -0.26, 0.26, "sandstone", 2)
    for side in ("+x", "-x"):
        for u0, u1 in ((-0.5, -0.26), (0.26, 0.5)):
            _fbox(p, side, u0, u1, 0.0, 0.12, 0.0, 0.035, "sandstone", 2)
            _fbox(p, side, u0, u1, 0.14, 0.21, 0.0, 0.03, "timber_dark", 1)
            _fbox(p, side, u0, u1, 0.5, 0.57, 0.0, 0.03, "timber_dark", 1)
        _fbox(p, side, -0.5, 0.5, 0.74, 0.82, 0.0, 0.035, "timber_dark", 1)
        _fbox(p, side, -0.5, 0.5, 0.9, 0.97, 0.0, 0.03, "timber_dark", 1)
    for xc in _LEAF:
        p.cyl_z(-0.25, 0.25, xc, 0.68, 0.055, "wattle", 3, seg=7)
        p.box(xc - 0.012, xc + 0.012, 0.42, 0.68, -0.22, 0.22, "wattle", 2)
    p.box(-0.5, 0.5, 1.0, 1.03, -0.5, 0.5, "daub", 3, top=3)
    return p


def door_classical(rng: random.Random) -> Prop:
    p = Prop()
    # A Roman house door: two leaves studded with bronze in a dressed stone frame, a stone threshold and a
    # moulded lintel, the wall painted red below, as at the house doors of Pompeii.
    _door_frame(p, "plaster", 4, "limestone", 3, top=0.82, width=0.3, cap_to=0.94)
    p.box(-0.5, 0.5, 0.0, 0.04, -0.3, 0.3, "limestone", 3)
    for side in ("+x", "-x"):
        for u0, u1 in ((-0.5, -0.36), (0.36, 0.5)):
            _fbox(p, side, u0, u1, 0.0, 0.08, 0.0, 0.035, "limestone", 3)
            _fbox(p, side, u0, u1, 0.08, 0.4, 0.0, 0.02, "roof_tile", 2)
        for u0, u1 in ((-0.36, -0.3), (0.3, 0.36)):
            _fbox(p, side, u0, u1, 0.0, 0.88, 0.0, 0.04, "limestone", 3)
        _fbox(p, side, -0.4, 0.4, 0.82, 0.9, 0.0, 0.05, "limestone", 3)
    for xc in _LEAF:
        for z0, z1 in ((-0.29, -0.005), (0.005, 0.29)):
            p.box(xc - 0.025, xc + 0.025, 0.04, 0.82, z0, z1, "timber_dark", 2)
            for k in range(3):
                y = 0.18 + k * 0.24
                for zz in (z0 + 0.07, z1 - 0.07):
                    p.box(xc - 0.035, xc + 0.035, y, y + 0.03, zz - 0.015, zz + 0.015, "copper", 3)
    _coping(p, 0.94, 1.04, 0.04, "roof_tile", [2, 3])
    return p


def door_medieval(rng: random.Random) -> Prop:
    p = Prop()
    # A door in a timber-framed wall: oak boards on ledges with long iron strap hinges, between two stout door
    # posts under a timber head cut to a pointed arch, the frame round it the same oak as the wall's.
    _door_frame(p, "plaster", 3, "plaster", 3, top=0.7, width=0.27, cap_to=1.0)
    for side in ("+x", "-x"):
        for u0, u1 in ((-0.5, -0.33), (0.33, 0.5)):
            _fbox(p, side, u0, u1, 0.0, 0.1, 0.0, 0.035, "timber_dark", 1)
            _fbox(p, side, u0, u1, 0.48, 0.55, 0.0, 0.03, "timber_dark", 1)
        _fbox(p, side, -0.5, 0.5, 0.92, 1.02, 0.0, 0.035, "timber_dark", 1)
        for u0, u1 in ((-0.5, -0.44), (-0.34, -0.27), (0.27, 0.34), (0.44, 0.5)):
            _fbox(p, side, u0, u1, 0.0, 0.92, 0.0, 0.035, "timber_dark", 1)
        _fprism(p, side, [(-0.27, 0.66), (-0.27, 0.74), (0.0, 0.9), (0.27, 0.74), (0.27, 0.66), (0.0, 0.82)],
                0.0, 0.035, "timber_dark", 1)
    for xc in _LEAF:
        p.box(xc - 0.025, xc + 0.025, 0.0, 0.7, -0.27, 0.27, "wood_pale", 2)
        p.prism_x(xc - 0.025, xc + 0.025, [(-0.27, 0.7), (0.27, 0.7), (0.0, 0.84)], "wood_pale", [2])
        for z in (-0.135, 0.0, 0.135):
            p.box(xc - 0.03, xc + 0.03, 0.0, 0.72, z - 0.005, z + 0.005, "timber_dark", 2)
        for y in (0.16, 0.52):
            p.box(xc - 0.04, xc + 0.04, y, y + 0.04, -0.26, 0.2, "iron", 1)
    return p


def door_industrial(rng: random.Random) -> Prop:
    p = Prop()
    # A nineteenth-century front door: four panels painted a strong colour, a brass knob, a semicircular
    # fanlight of glass over it, in a white doorcase with a stone step, in a weatherboarded wall.
    paint = rng.choice(["berry", "leaf", "timber_dark", "iron"])
    _door_frame(p, "tunic", 2, "tunic", 2, top=0.82, width=0.25, cap_to=1.0)
    p.box(-0.5, 0.5, 1.0, 1.03, -0.5, 0.5, "plaster", 4, top=4)
    for side in ("+x", "-x"):
        for u0, u1 in ((-0.5, -0.31), (0.31, 0.5)):
            _fbox(p, side, u0, u1, 0.0, 0.14, 0.0, 0.035, "roof_tile", 1)
            for k in range(7):
                y = 0.14 + k * 0.12
                _fbox(p, side, u0, u1, y, y + 0.12, 0.0, 0.025, "tunic", 3)
                _fbox(p, side, u0, u1, y, y + 0.015, 0.0, 0.03, "tunic", 1)
        for u0, u1 in ((-0.31, -0.25), (0.25, 0.31)):
            _fbox(p, side, u0, u1, 0.0, 0.96, 0.0, 0.035, "plaster", 4)
        _fbox(p, side, -0.36, 0.36, 0.94, 1.0, 0.0, 0.045, "plaster", 4)
        _fbox(p, side, -0.25, 0.25, 0.82, 0.94, 0.0, 0.03, "plaster", 4)
    p.box(-0.58, 0.58, 0.0, 0.06, -0.3, 0.3, "granite", 3, top=3)
    for xc in _LEAF:
        p.box(xc - 0.025, xc + 0.025, 0.06, 0.82, -0.25, 0.25, paint, 2)
        p.prism_x(xc - 0.02, xc + 0.02, [(-0.25, 0.7), (-0.18, 0.79), (-0.06, 0.82), (0.06, 0.82), (0.18, 0.79),
                                          (0.25, 0.7)], "glass", [3])
        for y0, y1 in ((0.12, 0.34), (0.4, 0.64)):
            for z0, z1 in ((-0.21, -0.03), (0.03, 0.21)):
                p.box(xc - 0.035, xc + 0.035, y0, y1, z0, z1, paint, 3)
        p.box(xc - 0.05, xc + 0.05, 0.36, 0.39, 0.15, 0.18, "copper", 4)
    return p


def door_modern(rng: random.Random) -> Prop:
    p = Prop()
    # A modern front door: a flush door with a tall strip of glass beside the handle, a white frame in clad
    # wall, a small canopy over it and a concrete step.
    leaf = rng.choice(["wood_pale", "iron", "plaster"])
    _door_frame(p, "ore_silver", 3, "ore_silver", 3, top=0.84, width=0.26, cap_to=1.0)
    for side in ("+x", "-x"):
        for u0, u1 in ((-0.5, -0.3), (0.3, 0.5)):
            _fbox(p, side, u0, u1, 0.0, 0.12, 0.0, 0.03, "iron", 1)
            _fbox(p, side, u0, u1, 0.92, 1.02, 0.0, 0.035, "plaster", 4)
        for u0, u1 in ((-0.3, -0.26), (0.26, 0.3)):
            _fbox(p, side, u0, u1, 0.0, 0.88, 0.0, 0.03, "plaster", 4)
        _fbox(p, side, -0.36, 0.36, 0.88, 0.91, 0.0, 0.16, "plaster", 4)
    p.box(-0.62, 0.62, 0.0, 0.05, -0.32, 0.32, "limestone", 3, top=3)
    for xc in _LEAF:
        p.box(xc - 0.025, xc + 0.025, 0.05, 0.84, -0.26, 0.26, leaf, 3)
        p.box(xc - 0.03, xc + 0.03, 0.12, 0.76, 0.12, 0.18, "glass", 4)
        p.box(xc - 0.045, xc + 0.045, 0.42, 0.44, -0.2, -0.12, "ore_steel", 3)
    return p


def door_exotic(rng: random.Random) -> Prop:
    p = Prop()
    # A door of the coming age: a silver panel that slides into the wall, held a hand's width open, its frame
    # traced with a light strip, in a white shell wall.
    _door_frame(p, "plaster", 4, "plaster", 4, top=0.88, width=0.28, cap_to=1.0)
    for side in ("+x", "-x"):
        _fbox(p, side, -0.5, 0.5, 0.06, 0.1, 0.0, 0.03, "blueprint", 4)
        for u0, u1 in ((-0.31, -0.28), (0.28, 0.31)):
            _fbox(p, side, u0, u1, 0.0, 0.9, 0.0, 0.03, "blueprint", 4)
        _fbox(p, side, -0.31, 0.31, 0.88, 0.91, 0.0, 0.03, "blueprint", 4)
        _fbox(p, side, -0.5, -0.31, 0.74, 0.94, 0.0, 0.025, "glass", 4)
        _fbox(p, side, 0.31, 0.5, 0.74, 0.94, 0.0, 0.025, "glass", 4)
    for xc in _LEAF:
        p.box(xc - 0.025, xc + 0.025, 0.0, 0.88, -0.28, 0.18, "ore_silver", 3)
        p.box(xc - 0.03, xc + 0.03, 0.4, 0.44, 0.1, 0.16, "blueprint", 4)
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
    "Smithy_SticksAndStones": smithy_stone_age,
    "Smithy_Agrarian": smithy_farming,
    "Smithy_Bronze": smithy_bronze,
    "Smithy_Classical": smithy_classical,
    "Smithy_Industrial": smithy_industrial,
    "Smithy_Information": smithy_modern,
    "Smithy_Exotic": smithy_exotic,
    "FueledStove_SticksAndStones": stove_stone_age,
    "FueledStove_Agrarian": stove_farming,
    "FueledStove_Bronze": stove_bronze,
    "FueledStove_Classical": stove_classical,
    "FueledStove_Medieval": stove_medieval,
    "FueledStove_Information": stove_modern,
    "FueledStove_Exotic": stove_exotic,
    "Apothecary_Industrial": apothecary_industrial,
    "Apothecary_Information": apothecary_modern,
    "Apothecary_Exotic": apothecary_exotic,
    "Bed_Bronze": bed_bronze,
    "Bed_Medieval": bed_medieval,
    "Bed_Exotic": bed_exotic,
    "Grave_Agrarian": grave_farming,
    "Grave_Classical": grave_classical,
    "Grave_Information": grave_lawn,
    "Grave_Exotic": grave_natural,
    "ResearchBench_Agrarian": research_farming,
    "ResearchBench_Bronze": research_bronze,
    "ResearchBench_Classical": research_classical,
    "ResearchBench_Exotic": research_exotic,
    "DiningTable_Agrarian": dining_farming,
    "DiningTable_Bronze": dining_bronze,
    "DiningTable_Classical": dining_classical,
    "DiningTable_Exotic": dining_exotic,
    "TableButcher_Agrarian": butcher_farming,
    "TableButcher_Bronze": butcher_bronze,
    "TableButcher_Classical": butcher_classical,
    "TableButcher_Information": butcher_modern,
    "TableButcher_Exotic": butcher_exotic,
    "TableTailor_SticksAndStones": tailor_stone_age,
    "TableTailor_Agrarian": tailor_farming,
    "TableTailor_Bronze": tailor_bronze,
    "TableTailor_Classical": tailor_classical,
    "TableTailor_Information": tailor_modern,
    "TableTailor_Exotic": tailor_exotic,
    "TableStonecutter_Bronze": stonecutter_bronze,
    "TableStonecutter_Classical": stonecutter_classical,
    "TableStonecutter_Information": stonecutter_modern,
    "TableStonecutter_Exotic": stonecutter_exotic,
    "Wall_SticksAndStones": wall_stone_age,
    "Wall_Agrarian": wall_farming,
    "Wall_Bronze": wall_bronze,
    "Wall_Classical": wall_classical,
    "Wall_Medieval": wall_medieval,
    "Wall_Industrial": wall_industrial,
    "Wall_Information": wall_modern,
    "Wall_Exotic": wall_exotic,
    "Door_SticksAndStones": door_stone_age,
    "Door_Agrarian": door_farming,
    "Door_Bronze": door_bronze,
    "Door_Classical": door_classical,
    "Door_Medieval": door_medieval,
    "Door_Industrial": door_industrial,
    "Door_Information": door_modern,
    "Door_Exotic": door_exotic,
}
