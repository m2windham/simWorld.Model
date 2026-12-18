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
  animal legs with a headrest (Bronze), the shipped plank bed (Classical), a bed under a celure canopy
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
- Campfire, the fire that heats a room: the shipped ring of stones (Stone Age), a clay hearth with a pot
  on three stones (farming), a kerbed hearth with horned clay firedogs (Bronze), a bronze tripod brazier
  (Classical), a stone central hearth under an iron tripod and kettle (Medieval), a cast-iron pot-belly
  stove (Industrial), a steel wood-burner with a fire window (Information), a heat column.
- Sculpture: a standing stone with ochre circles (Stone Age), a carved post figure (farming), a stele
  told in bands (Bronze), a marble figure on a pedestal (Classical), a stone man-at-arms with a painted
  shield (Medieval), a weathered bronze bust on granite (Industrial), steel rings on a concrete pad
  (Information), a floating light crystal. SculptureGold and SculptureJade keep their own looks.
- StorageHut: a cache on poles under hides (Stone Age), a round daub hut under a thatch cone (farming),
  a flat-roofed mud-brick store (Bronze), a plastered store under terracotta tiles (Classical), the
  shipped log hut (Medieval), a corrugated-iron shed (Industrial), a shipping container (Information),
  a store pod.
- TrapSpike (from farming, the shipped stakes): Roman lilia pits under brushwood (Classical), spiked
  boards and caltrops (Medieval), a barbed-wire entanglement (Industrial), concertina razor wire
  (Information), a retractable spike plate.
- PassiveCooler (from the Bronze Age, the shipped zeer pot): a mud-brick malqaf over a basin (Classical),
  a plastered badgir tower (Medieval), an ice tub behind a wet sacking screen (Industrial), a clay
  honeycomb evaporative cooler (Information), a radiative cooling panel.
- Heater, Cooler and Battery (from the Industrial age; the shipped models are today's): a copper bowl
  fire, a walnut console room cooler and glass-jar cells on a rack (Industrial); a glowing panel, a
  frost-fin pillar and a capsule cell.
- WindTurbine and Turret_Mini (today's shipped models): a helical vertical-axis turbine and a sentry dome.
- TrapIED and TrapIEDIncendiary (from the gunpowder age; the shipped charges are today's): a stone
  fougasse and clay naphtha pots (Medieval), a buried shell and a flame fougasse drum (Industrial), and
  smart mines.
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
    # A joined medieval bedstead under a celure: a cloth canopy over the head of the bed carried on two tall
    # head posts, a hanging behind the bolster and its curtains gathered back at the posts, short posts at
    # the foot, a feather bed with a bolster at the head and a coverlet. The canopy covers only the head end,
    # so whoever sleeps there can be seen from above.
    cloth = rng.choice(["cloth", "tunic", "leaf"])
    for x in (-0.42, 0.42):
        p.box(x - 0.035, x + 0.035, 0.0, 1.5, -0.895, -0.825, "timber_dark", 2)
        p.box(x - 0.035, x + 0.035, 0.0, 0.56, 0.825, 0.895, "timber_dark", 2)
        p.box(x - 0.045, x + 0.045, 0.56, 0.62, 0.815, 0.905, "timber_dark", 1)
        p.box(x - 0.03, x + 0.03, 0.18, 0.28, -0.84, 0.84, "timber_dark", 1)
    for z in (-0.86, 0.86):
        p.box(-0.4, 0.4, 0.18, 0.28, z - 0.03, z + 0.03, "timber_dark", 1)
    p.box(-0.46, 0.46, 1.5, 1.58, -0.9, -0.58, cloth, 2, top=1)
    p.box(-0.48, 0.48, 1.4, 1.5, -0.92, -0.86, cloth, 1)
    p.box(-0.48, 0.48, 1.4, 1.5, -0.62, -0.56, cloth, 1)
    for x in (-0.47, 0.47):
        p.box(x - 0.01, x + 0.01, 1.4, 1.5, -0.9, -0.58, cloth, 1)
    p.box(-0.4, 0.4, 0.3, 1.5, -0.9, -0.88, cloth, 1)
    for x in (-0.44, 0.44):
        p.box(x - 0.04, x + 0.04, 0.3, 1.4, -0.82, -0.66, cloth, 2)
        p.box(x - 0.045, x + 0.045, 0.86, 0.9, -0.83, -0.65, "ore_gold", 2)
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
        _fbox(p, side, -0.36, 0.36, 0.94, 1.0, 0.0, 0.035, "plaster", 4)
        _fbox(p, side, -0.25, 0.25, 0.82, 0.94, 0.0, 0.03, "plaster", 4)
    p.box(-0.535, 0.535, 0.0, 0.06, -0.3, 0.3, "granite", 3, top=3)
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
    # wall, a hood over it and a concrete step, both kept inside the wall's own cell so nothing reaches into
    # the cell a person walks through.
    leaf = rng.choice(["wood_pale", "iron", "plaster"])
    _door_frame(p, "ore_silver", 3, "ore_silver", 3, top=0.84, width=0.26, cap_to=1.0)
    for side in ("+x", "-x"):
        for u0, u1 in ((-0.5, -0.3), (0.3, 0.5)):
            _fbox(p, side, u0, u1, 0.0, 0.12, 0.0, 0.03, "iron", 1)
            _fbox(p, side, u0, u1, 0.92, 1.02, 0.0, 0.035, "plaster", 4)
        for u0, u1 in ((-0.3, -0.26), (0.26, 0.3)):
            _fbox(p, side, u0, u1, 0.0, 0.88, 0.0, 0.03, "plaster", 4)
        _fbox(p, side, -0.36, 0.36, 0.88, 0.92, 0.0, 0.035, "plaster", 4)
    p.box(-0.535, 0.535, 0.0, 0.05, -0.32, 0.32, "limestone", 3, top=3)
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



# ---------------------------------------------------------------- batch 5: hearths, sculpture, storage huts
#
# Campfire (the house fire that heats a room): the shipped ring of stones is the Stone Age fire; then a clay
# house hearth with a pot on three stones (farming), a kerbed hearth with horned clay firedogs (Bronze,
# as found across Late Bronze Age Europe), a bronze tripod brazier (Classical), a stone central hearth under
# an iron tripod and kettle (Medieval), a cast-iron pot-belly stove (Industrial), a steel box wood-burner
# with a fire window (Information), a heat column.
# Sculpture: a standing stone with ochre marks (Stone Age), a carved post figure (farming), a stele with
# relief registers (Bronze), a marble figure on a pedestal (Classical), a stone figure with a painted
# shield (Medieval), a bronze bust on a granite pedestal (Industrial), a steel ring piece (Information),
# a floating light crystal.
# StorageHut: a cache on poles under hides (Stone Age), a round daub hut under a thatch cone (farming), a
# flat-roofed mud-brick store (Bronze), a plastered store under terracotta tiles (Classical), the shipped
# log hut (Medieval), a corrugated-iron shed (Industrial), a shipping container (Information), a pod.


def _rod(p, a, b, r, swatch, shade):
    """A square rod from point a to point b, for legs, ladders and anything set at a slant."""
    d = [b[i] - a[i] for i in range(3)]
    n = math.sqrt(sum(c * c for c in d))
    d = [c / n for c in d]
    up = (0.0, 1.0, 0.0) if abs(d[1]) < 0.9 else (1.0, 0.0, 0.0)
    u = [d[1] * up[2] - d[2] * up[1], d[2] * up[0] - d[0] * up[2], d[0] * up[1] - d[1] * up[0]]
    un = math.sqrt(sum(c * c for c in u))
    u = [c / un for c in u]
    w = [d[1] * u[2] - d[2] * u[1], d[2] * u[0] - d[0] * u[2], d[0] * u[1] - d[1] * u[0]]
    offs = [(1, 1), (-1, 1), (-1, -1), (1, -1)]
    ra = [p.v(*[a[i] + r * (s * u[i] + t * w[i]) for i in range(3)]) for s, t in offs]
    rb = [p.v(*[b[i] + r * (s * u[i] + t * w[i]) for i in range(3)]) for s, t in offs]
    for i in range(4):
        j = (i + 1) % 4
        p.face([ra[i], ra[j], rb[j], rb[i]], swatch, shade)
    p.face(list(reversed(ra)), swatch, shade)
    p.face(rb, swatch, shade)


def _flames(p, rng, cx, cz, y0, r, n=5, h=0.24):
    """Tongues of flame over a bed of coals: thin four-sided cones in ember colours."""
    p.cyl_y(cx, cz, r, y0, y0 + 0.012, "ore_gold", 4, seg=7)
    for i in range(n):
        a = 2 * math.pi * i / n + _jitter(rng, 0.4)
        d = r * 0.45 * rng.random()
        hh = h * rng.uniform(0.55, 1.0)
        w = r * rng.uniform(0.28, 0.4)
        p.cyl_y(cx + d * math.cos(a), cz + d * math.sin(a), w, y0 + 0.01, y0 + hh,
                rng.choice(["ore_gold", "copper"]), 4, seg=4, r1=0.004)


def _logs(p, rng, cx, cz, y, n, length, r=0.035, swatch="bark"):
    for i in range(n):
        a = math.pi * i / n + _jitter(rng, 0.2)
        dx, dz = length / 2 * math.cos(a), length / 2 * math.sin(a)
        _rod(p, (cx - dx, y + r, cz - dz), (cx + dx, y + r + 0.03, cz + dz), r, swatch, 1)


def _octahedron(p, cx, cy, cz, rx, ry, swatches):
    top, bot = p.v(cx, cy + ry, cz), p.v(cx, cy - ry, cz)
    ring = [p.v(cx + rx * math.cos(k * math.pi / 2), cy, cz + rx * math.sin(k * math.pi / 2)) for k in range(4)]
    for k in range(4):
        j = (k + 1) % 4
        sw, sh = swatches[k % len(swatches)]
        p.face([ring[k], ring[j], top], sw, sh)
        p.face([ring[j], ring[k], bot], sw, max(0, sh - 1))


def campfire_farming(rng: random.Random) -> Prop:
    p = Prop()
    # The first farmers' house hearth: a round clay platform with a raised lip, the fire on it, a coarse pot
    # on three stones at its edge and a bundle of kindling waiting beside.
    p.cyl_y(0.0, 0.0, 0.4, 0.0, 0.05, "daub", 2, seg=10, top=3)
    for k in range(10):
        a = 2 * math.pi * (k + 0.5) / 10
        p.box(0.36 * math.cos(a) - 0.05, 0.36 * math.cos(a) + 0.05, 0.05, 0.09, 0.36 * math.sin(a) - 0.05,
              0.36 * math.sin(a) + 0.05, "daub", 1, top=2)
    _logs(p, rng, -0.04, 0.02, 0.05, 3, 0.36)
    _flames(p, rng, -0.04, 0.02, 0.05, 0.13, n=5, h=0.26)
    for a in (0.2, 2.3, 4.4):
        p.rock(rng, 0.2 + 0.06 * math.cos(a), 0.05, -0.16 + 0.06 * math.sin(a), 0.06, 0.07, 0.06, "granite", 1)
    p.cyl_y(0.2, -0.16, 0.08, 0.12, 0.26, "soil", 2, seg=8, r1=0.1, top=1)
    p.cyl_x(0.12, 0.44, 0.04, 0.33, 0.05, "leaf_dry", 3, seg=6)
    p.box(0.26, 0.28, 0.0, 0.09, 0.27, 0.39, "wattle", 1)
    return p


def campfire_bronze(rng: random.Random) -> Prop:
    p = Prop()
    # A Bronze Age hearth: a clay floor kerbed with dressed sandstone, and a pair of horned fired-clay
    # firedogs holding the logs off the coals.
    p.box(-0.4, 0.4, 0.0, 0.03, -0.34, 0.34, "daub", 3)
    for x0, x1, z0, z1 in ((-0.46, 0.46, -0.42, -0.34), (-0.46, 0.46, 0.34, 0.42),
                           (-0.46, -0.4, -0.34, 0.34), (0.4, 0.46, -0.34, 0.34)):
        p.box(x0, x1, 0.0, 0.08, z0, z1, "sandstone", 2, top=3)
    for x in (-0.2, 0.2):
        p.box(x - 0.04, x + 0.04, 0.03, 0.09, -0.12, 0.12, "roof_tile", 2)
        for s in (-1, 1):
            p.prism_x(x - 0.03, x + 0.03, [(s * 0.05, 0.08), (s * 0.12, 0.08), (s * 0.15, 0.24), (s * 0.11, 0.25)],
                      "roof_tile", [2, 3, 2, 1])
    for z in (-0.05, 0.05):
        p.cyl_x(-0.3, 0.3, 0.13, z, 0.04, "bark", 1, seg=5)
    _flames(p, rng, 0.0, 0.0, 0.03, 0.14, n=6, h=0.3)
    p.cyl_y(0.32, 0.26, 0.05, 0.08, 0.2, "roof_tile", 3, seg=7, r1=0.03)
    return p


def campfire_classical(rng: random.Random) -> Prop:
    p = Prop()
    # A Roman brazier: a shallow bronze bowl of glowing charcoal on three tall legs ending in lion's paws,
    # standing on a stone slab so the floor does not scorch.
    p.box(-0.36, 0.36, 0.0, 0.04, -0.36, 0.36, "limestone", 2, top=3)
    for k in range(3):
        a = 2 * math.pi * k / 3 + math.pi / 2
        fx, fz = 0.24 * math.cos(a), 0.24 * math.sin(a)
        tx, tz = 0.15 * math.cos(a), 0.15 * math.sin(a)
        p.box(fx - 0.04, fx + 0.04, 0.04, 0.08, fz - 0.04, fz + 0.04, "copper", 1, top=2)
        _rod(p, (fx, 0.07, fz), (tx, 0.56, tz), 0.018, "copper", 2)
    p.cyl_y(0.0, 0.0, 0.1, 0.5, 0.56, "copper", 1, seg=8)
    p.cyl_y(0.0, 0.0, 0.14, 0.56, 0.68, "copper", 2, seg=10, r1=0.27, top=3)
    p.cyl_y(0.0, 0.0, 0.25, 0.68, 0.7, "copper", 3, seg=10, r1=0.28)
    p.cyl_y(0.0, 0.0, 0.23, 0.7, 0.72, "ore_gold", 4, seg=10, r1=0.2)
    _flames(p, rng, 0.0, 0.0, 0.72, 0.12, n=4, h=0.14)
    return p


def campfire_medieval(rng: random.Random) -> Prop:
    p = Prop()
    # A medieval open hearth in the middle of the floor: a square of stone flags with a kerb, logs crossed
    # on the fire, and an iron tripod with a kettle hung over it on a chain.
    p.box(-0.42, 0.42, 0.0, 0.03, -0.42, 0.42, "stone_wall", 2, top=3)
    for x0, x1, z0, z1 in ((-0.46, 0.46, -0.46, -0.38), (-0.46, 0.46, 0.38, 0.46),
                           (-0.46, -0.38, -0.38, 0.38), (0.38, 0.46, -0.38, 0.38)):
        p.box(x0, x1, 0.0, 0.07 + _jitter(rng, 0.01), z0, z1, "stone_wall", 1, top=2)
    p.box(-0.22, 0.22, 0.03, 0.035, -0.22, 0.22, "soil", 1)
    _logs(p, rng, 0.0, 0.0, 0.035, 4, 0.42)
    _flames(p, rng, 0.0, 0.0, 0.035, 0.15, n=6, h=0.28)
    for k in range(3):
        a = 2 * math.pi * k / 3 + 0.3
        _rod(p, (0.34 * math.cos(a), 0.03, 0.34 * math.sin(a)), (0.0, 0.86, 0.0), 0.014, "iron", 0)
    p.box(-0.006, 0.006, 0.5, 0.84, -0.006, 0.006, "iron", 1)
    p.cyl_y(0.0, 0.0, 0.1, 0.34, 0.5, "iron", 0, seg=8, r1=0.08, top=1)
    p.cyl_y(0.0, 0.0, 0.08, 0.5, 0.51, "iron", 1, seg=8)
    return p


def campfire_industrial(rng: random.Random) -> Prop:
    p = Prop()
    # A cast-iron pot-belly stove on a stone hearth slab, its door glowing, a stovepipe up to the roof, and
    # a coal scuttle beside it.
    p.box(-0.4, 0.4, 0.0, 0.04, -0.4, 0.4, "granite", 2, top=3)
    for x in (-0.11, 0.11):
        for z in (-0.11, 0.11):
            p.box(x - 0.02, x + 0.02, 0.04, 0.12, z - 0.02, z + 0.02, "iron", 0)
    p.cyl_y(0.0, 0.0, 0.16, 0.12, 0.3, "iron", 1, seg=10, r1=0.22)
    p.cyl_y(0.0, 0.0, 0.22, 0.3, 0.5, "iron", 1, seg=10, r1=0.17)
    p.cyl_y(0.0, 0.0, 0.19, 0.5, 0.54, "iron", 0, seg=10, top=1)
    p.cyl_y(0.0, 0.0, 0.08, 0.54, 0.62, "iron", 1, seg=8)
    p.box(-0.09, 0.09, 0.2, 0.38, -0.235, -0.205, "iron", 0)
    p.box(-0.06, 0.06, 0.23, 0.35, -0.24, -0.235, "ore_gold", 4)
    p.box(-0.12, 0.12, 0.3, 0.32, -0.25, -0.235, "ore_silver", 2)
    p.cyl_y(0.0, 0.0, 0.05, 0.62, 1.45, "iron", 0, seg=8)
    p.cyl_y(0.0, 0.0, 0.065, 1.0, 1.04, "iron", 1, seg=8)
    p.cyl_y(0.29, -0.24, 0.07, 0.04, 0.2, "copper", 1, seg=8, r1=0.08, top=0)
    p.cyl_y(0.29, -0.24, 0.07, 0.2, 0.22, "iron", 0, seg=8)
    return p


def campfire_modern(rng: random.Random) -> Prop:
    p = Prop()
    # A steel box wood-burner on a slate hearth plate: a fire window in the door, a flue straight up, and
    # a basket of split logs beside it.
    p.box(-0.42, 0.42, 0.0, 0.03, -0.42, 0.36, "stone_wall", 0, top=1)
    p.box(-0.2, 0.2, 0.03, 0.08, -0.12, 0.2, "iron", 0)
    p.box(-0.21, 0.21, 0.08, 0.56, -0.16, 0.22, "iron", 1, top=0)
    p.box(-0.17, 0.17, 0.14, 0.46, -0.175, -0.16, "iron", 0)
    p.box(-0.13, 0.13, 0.18, 0.42, -0.18, -0.175, "glass", 0)
    p.box(-0.11, 0.11, 0.19, 0.24, -0.185, -0.18, "ore_gold", 4)
    for k in range(3):
        x = -0.08 + k * 0.08
        p.box(x - 0.03, x + 0.03, 0.24, 0.24 + 0.06 + rng.uniform(0.0, 0.08), -0.186, -0.183,
              rng.choice(["ore_gold", "copper"]), 4)
    p.box(0.17, 0.19, 0.24, 0.36, -0.19, -0.175, "ore_silver", 3)
    p.cyl_y(0.0, 0.03, 0.06, 0.56, 1.45, "iron", 0, seg=8)
    p.box(0.26, 0.44, 0.03, 0.18, -0.36, -0.16, "wattle", 2, top=1)
    for k in range(3):
        p.cyl_z(-0.35, -0.17, 0.29 + k * 0.06, 0.2 + (k % 2) * 0.02, 0.028, "wood_pale", 2, seg=5)
    return p


def campfire_exotic(rng: random.Random) -> Prop:
    p = Prop()
    # A heat column of the coming age: a white plinth with a lit ring, a glass sleeve, and a glowing core
    # that warms the room without smoke or flame.
    p.cyl_y(0.0, 0.0, 0.34, 0.0, 0.08, "plaster", 4, seg=12)
    p.cyl_y(0.0, 0.0, 0.3, 0.08, 0.1, "blueprint", 4, seg=12)
    p.cyl_y(0.0, 0.0, 0.2, 0.1, 0.16, "plaster", 4, seg=12)
    p.cyl_y(0.0, 0.0, 0.09, 0.16, 0.86, "blueprint", 4, seg=8)
    for k in range(4):
        a = math.pi / 4 + k * math.pi / 2
        x, z = 0.14 * math.cos(a), 0.14 * math.sin(a)
        p.box(x - 0.03, x + 0.03, 0.16, 0.86, z - 0.03, z + 0.03, "plaster", 4)
    for y in (0.36, 0.62):
        p.cyl_y(0.0, 0.0, 0.15, y, y + 0.03, "plaster", 4, seg=10)
    p.cyl_y(0.0, 0.0, 0.18, 0.86, 0.92, "plaster", 4, seg=12, top=4)
    p.cyl_y(0.0, 0.0, 0.16, 0.92, 0.93, "blueprint", 4, seg=12)
    return p


def sculpture_stone_age(rng: random.Random) -> Prop:
    p = Prop()
    # A standing stone, raised and marked with ochre circles, a ring of small stones round its foot.
    p.prism_x(-0.17, 0.17, [(-0.11, 0.0), (0.11, 0.0), (0.08, 1.02 + _jitter(rng, 0.05)), (-0.05, 1.08)],
              "granite", [1, 2, 3, 2])
    def front(y):
        return -0.11 + 0.06 * y / 1.08
    for cx, cy, s in ((-0.04, 0.72, 0.1), (0.06, 0.5, 0.08), (-0.03, 0.3, 0.07)):
        f = front(cy)
        for x0, x1, y0, y1 in ((cx - s, cx + s, cy + s - 0.015, cy + s), (cx - s, cx + s, cy - s, cy - s + 0.015),
                               (cx - s, cx - s + 0.015, cy - s, cy + s), (cx + s - 0.015, cx + s, cy - s, cy + s)):
            p.box(x0, x1, y0, y1, f - 0.012, f + 0.006, "berry", 1)
        p.box(cx - 0.015, cx + 0.015, cy - 0.015, cy + 0.015, f - 0.012, f + 0.006, "berry", 1)
    for k in range(7):
        a = 2 * math.pi * k / 7 + _jitter(rng, 0.2)
        p.rock(rng, 0.34 * math.cos(a), 0.0, 0.34 * math.sin(a), 0.1, 0.07, 0.09, "granite", 2)
    return p


def sculpture_farming(rng: random.Random) -> Prop:
    p = Prop()
    # A carved post figure, the kind farming villages set up by the door or the field: a round timber post
    # with a face cut into its head, arms carved flat against the body and a painted band, on a low mound.
    p.mound(0.3, 0.08, 0.3, "soil", 2)
    p.cyl_y(0.0, 0.0, 0.1, 0.0, 0.78, "timber_dark", 2, seg=7)
    p.cyl_y(0.0, 0.0, 0.11, 0.78, 0.98, "wood_pale", 2, seg=7, r1=0.09, top=1)
    for x in (-0.04, 0.04):
        p.box(x - 0.02, x + 0.02, 0.88, 0.9, -0.115, -0.1, "timber_dark", 0)
    p.box(-0.015, 0.015, 0.83, 0.86, -0.12, -0.1, "timber_dark", 0)
    p.box(-0.11, 0.11, 0.62, 0.68, -0.12, 0.12, "berry", 2)
    for s in (-1, 1):
        p.box(s * 0.1 - 0.025, s * 0.1 + 0.025, 0.36, 0.64, -0.05, 0.05, "timber_dark", 1)
    p.cyl_y(0.18, -0.16, 0.06, 0.06, 0.11, "soil", 3, seg=7, r1=0.07)
    return p


def sculpture_bronze(rng: random.Random) -> Prop:
    p = Prop()
    # A carved stele: a round-topped sandstone slab with its picture told in bands, a sun disc at the top,
    # on a stepped base.
    p.box(-0.3, 0.3, 0.0, 0.08, -0.18, 0.18, "limestone", 2, top=3)
    p.box(-0.24, 0.24, 0.08, 0.13, -0.13, 0.13, "limestone", 2, top=3)
    p.prism_z(-0.06, 0.06, [(-0.19, 0.13), (0.19, 0.13), (0.19, 0.84), (0.13, 0.94), (0.0, 0.98),
                            (-0.13, 0.94), (-0.19, 0.84)], "sandstone", [2])
    for y in (0.3, 0.52, 0.72):
        p.box(-0.16, 0.16, y, y + 0.015, -0.07, -0.06, "sandstone", 0)
    for k in range(4):
        x = -0.12 + k * 0.08
        p.box(x - 0.02, x + 0.02, 0.33, 0.48, -0.072, -0.06, "sandstone", 1)
        p.box(x - 0.025, x + 0.025, 0.55, 0.68, -0.072, -0.06, "copper", 1)
    p.cyl_z(-0.075, -0.06, 0.0, 0.84, 0.07, "ore_gold", 3, seg=8)
    return p


def sculpture_classical(rng: random.Random) -> Prop:
    p = Prop()
    # A marble figure on a moulded pedestal: one leg bearing the weight and one relaxed, a draped cloak,
    # an arm raised, as Greek and Roman statues stood in every forum.
    p.box(-0.24, 0.24, 0.0, 0.06, -0.24, 0.24, "limestone", 2, top=3)
    p.box(-0.2, 0.2, 0.06, 0.4, -0.2, 0.2, "limestone", 3, top=3)
    p.box(-0.23, 0.23, 0.4, 0.45, -0.23, 0.23, "limestone", 2, top=3)
    w = 4
    p.box(-0.08, -0.02, 0.45, 0.78, -0.04, 0.04, "limestone", w)
    p.box(0.02, 0.08, 0.45, 0.56, -0.08, 0.0, "limestone", w)
    p.box(0.02, 0.08, 0.56, 0.78, -0.05, 0.03, "limestone", w)
    p.box(-0.1, 0.1, 0.78, 1.04, -0.05, 0.05, "limestone", w)
    p.prism_z(0.05, 0.07, [(-0.1, 0.6), (0.1, 0.6), (0.1, 1.04), (-0.1, 1.04)], "limestone", [3])
    p.box(-0.04, 0.04, 1.04, 1.08, -0.03, 0.03, "limestone", w)
    p.box(-0.055, 0.055, 1.08, 1.2, -0.06, 0.05, "limestone", w)
    p.box(-0.14, -0.1, 0.8, 1.02, -0.03, 0.03, "limestone", 3)
    _rod(p, (0.12, 1.0, 0.0), (0.2, 1.24, -0.04), 0.022, "limestone", w)
    return p


def sculpture_medieval(rng: random.Random) -> Prop:
    p = Prop()
    # A carved stone figure of a man in arms, hands on his sword hilt, a painted shield at his side, on an
    # eight-sided plinth, the way lords and guildsmen were set up in stone over gates and in market squares.
    p.cyl_y(0.0, 0.0, 0.25, 0.0, 0.08, "stone_wall", 1, seg=8, top=2)
    p.cyl_y(0.0, 0.0, 0.2, 0.08, 0.36, "stone_wall", 2, seg=8, top=3)
    p.cyl_y(0.0, 0.0, 0.14, 0.36, 0.86, "stone_wall", 3, seg=6, r1=0.1)
    p.box(-0.075, 0.075, 0.86, 1.02, -0.075, 0.075, "stone_wall", 3, top=2)
    p.box(-0.08, 0.08, 0.92, 0.94, -0.085, -0.075, "iron", 0)
    p.box(-0.012, 0.012, 0.42, 0.78, -0.15, -0.13, "iron", 1)
    p.box(-0.06, 0.06, 0.7, 0.72, -0.15, -0.12, "iron", 1)
    p.prism_x(0.11, 0.14, [(-0.12, 0.72), (0.08, 0.72), (0.08, 0.52), (-0.02, 0.42), (-0.12, 0.52)], "berry", [2])
    p.prism_x(0.14, 0.145, [(-0.07, 0.68), (0.03, 0.68), (0.03, 0.6), (-0.02, 0.56), (-0.07, 0.6)], "ore_gold", [3])
    return p


def sculpture_industrial(rng: random.Random) -> Prop:
    p = Prop()
    # A bronze bust of a notable on a tall granite pedestal, a brass plate on its face, the bronze weathered
    # green, as Victorian towns put up their founders and benefactors.
    p.box(-0.22, 0.22, 0.0, 0.08, -0.22, 0.22, "granite", 2, top=3)
    p.box(-0.16, 0.16, 0.08, 0.7, -0.16, 0.16, "granite", 3, top=3)
    p.box(-0.19, 0.19, 0.7, 0.75, -0.19, 0.19, "granite", 2, top=3)
    p.box(-0.08, 0.08, 0.36, 0.46, -0.17, -0.16, "ore_gold", 3)
    p.prism_x(-0.16, 0.16, [(-0.07, 0.75), (0.07, 0.75), (0.06, 0.86), (0.0, 0.9), (-0.06, 0.86)], "moss", [0, 1, 1, 0, 1])
    p.cyl_y(0.0, -0.005, 0.04, 0.88, 0.96, "moss", 0, seg=6)
    p.cyl_y(0.0, -0.005, 0.07, 0.96, 1.08, "moss", 1, seg=8, r1=0.065)
    p.cyl_y(0.0, -0.005, 0.065, 1.08, 1.13, "moss", 0, seg=8, r1=0.04)
    p.box(-0.015, 0.015, 1.0, 1.05, -0.09, -0.07, "moss", 0)
    return p


def sculpture_modern(rng: random.Random) -> Prop:
    p = Prop()
    # A public sculpture of the late twentieth century: two big steel rings, one upright and one leaning
    # through it, painted red on a square concrete pad.
    p.box(-0.42, 0.42, 0.0, 0.05, -0.42, 0.42, "granite", 3, top=4)
    col = rng.choice(["berry", "berry", "tunic"])
    def ring(cy, r, tilt, seg=12):
        pts = []
        for k in range(seg):
            a = 2 * math.pi * k / seg
            x, y = r * math.cos(a), r * math.sin(a)
            pts.append((x, cy + y * math.cos(tilt), y * math.sin(tilt)))
        for k in range(seg):
            _rod(p, pts[k], pts[(k + 1) % seg], 0.03, col, 2 + (k % 2))
    ring(0.43, 0.36, 0.0)
    ring(0.43, 0.3, 1.1)
    return p


def sculpture_exotic(rng: random.Random) -> Prop:
    p = Prop()
    # A light sculpture of the coming age: a crystal turning in the air over a white plinth, held by a field
    # the plinth's lit ring throws up.
    p.cyl_y(0.0, 0.0, 0.26, 0.0, 0.3, "plaster", 4, seg=10, r1=0.2, top=4)
    p.cyl_y(0.0, 0.0, 0.18, 0.3, 0.32, "blueprint", 4, seg=10)
    _octahedron(p, 0.0, 0.78, 0.0, 0.17, 0.28, [("glass", 3), ("blueprint", 4)])
    for k in range(12):
        a0, a1 = 2 * math.pi * k / 12, 2 * math.pi * (k + 1) / 12
        _rod(p, (0.27 * math.cos(a0), 0.78, 0.27 * math.sin(a0)), (0.27 * math.cos(a1), 0.78, 0.27 * math.sin(a1)),
             0.008, "blueprint", 4)
    return p


def hut_stone_age(rng: random.Random) -> Prop:
    p = Prop()
    # A cache on poles: a platform lashed to four posts, out of reach of animals and the wet, the stores
    # heaped on it under hides tied down, and a notched log to climb.
    for x in (-0.36, 0.36):
        for z in (-0.36, 0.36):
            p.cyl_y(x, z, 0.04, 0.0, 0.62 + _jitter(rng, 0.03), "bark", 2, seg=5)
    p.box(-0.44, 0.44, 0.48, 0.54, -0.44, 0.44, "bark", 1, top=2)
    p.rock(rng, -0.08, 0.54, 0.04, 0.62, 0.4, 0.74, "hide", 2)
    p.rock(rng, 0.24, 0.54, -0.2, 0.32, 0.26, 0.32, "thatch", 2)
    p.rock(rng, 0.22, 0.54, 0.22, 0.3, 0.22, 0.3, "hide", 1)
    _rod(p, (0.2, 0.0, -0.66), (0.12, 0.56, -0.44), 0.04, "bark", 1)
    for k in range(3):
        p.cyl_y(-0.26 + k * 0.17, -0.58, 0.06, 0.0, 0.14, "wattle", 2, seg=6, r1=0.07)
    return p


def hut_farming(rng: random.Random) -> Prop:
    p = Prop()
    # A round store of wattle and daub under a steep thatch cone, the low doorway facing the yard, and
    # sealed clay jars set by it.
    p.cyl_y(0.0, 0.0, 0.44, 0.0, 0.08, "granite", 1, seg=12)
    p.cyl_y(0.0, 0.0, 0.41, 0.08, 0.6, "daub", 2, seg=12, top=1)
    p.cyl_y(0.0, 0.0, 0.54, 0.56, 1.2 + _jitter(rng, 0.05), "thatch", 2, seg=12, r1=0.02)
    p.cyl_y(0.0, 0.0, 0.53, 0.54, 0.56, "thatch", 1, seg=12)
    p.box(-0.1, 0.1, 0.08, 0.48, -0.42, -0.39, "timber_dark", 0)
    p.box(-0.12, 0.12, 0.48, 0.52, -0.43, -0.39, "wood_pale", 1)
    for x in (-0.3, 0.28):
        p.cyl_y(x, -0.5, 0.06, 0.0, 0.18, "roof_tile", 2, seg=7, r1=0.07)
        p.cyl_y(x, -0.5, 0.04, 0.18, 0.21, "daub", 1, seg=7)
    return p


def hut_bronze(rng: random.Random) -> Prop:
    p = Prop()
    # A mud-brick store with a flat roof of beams and packed earth, the beam ends showing, a small door,
    # and a ladder to the roof where grain dries in the sun.
    p.box(-0.44, 0.44, 0.0, 0.72, -0.4, 0.42, "sandstone", 2, top=1)
    p.box(-0.46, 0.46, 0.72, 0.8, -0.42, 0.44, "daub", 2, top=3)
    for k in range(5):
        x = -0.36 + k * 0.18
        p.cyl_z(-0.48, -0.42, x, 0.68, 0.025, "timber_dark", 1, seg=5)
    for k in range(4):
        y = 0.1 + k * 0.16
        p.box(-0.44, 0.44, y, y + 0.012, -0.405, -0.4, "sandstone", 1)
    p.box(-0.1, 0.1, 0.0, 0.46, -0.415, -0.4, "timber_dark", 0)
    p.box(-0.12, 0.12, 0.46, 0.5, -0.42, -0.4, "timber_dark", 1)
    for x in (0.5, 0.64):
        _rod(p, (x, 0.0, -0.1), (x, 0.88, 0.1), 0.016, "wood_pale", 2)
    for k in range(4):
        y = 0.15 + k * 0.2
        z = -0.1 + 0.2 * y / 0.88
        p.box(0.5, 0.64, y, y + 0.02, z - 0.012, z + 0.012, "wood_pale", 1)
    p.box(-0.3, 0.1, 0.8, 0.82, -0.2, 0.2, "ore_gold", 2)
    p.cyl_y(0.3, 0.26, 0.06, 0.8, 0.96, "roof_tile", 2, seg=7, r1=0.04)
    return p


def hut_classical(rng: random.Random) -> Prop:
    p = Prop()
    # A Roman store: plastered walls on a stone footing, a gable roof of terracotta tiles with its eaves
    # out over the walls, a dressed stone door frame and a plank door.
    p.box(-0.44, 0.44, 0.0, 0.1, -0.44, 0.44, "limestone", 2, top=3)
    p.box(-0.42, 0.42, 0.1, 0.74, -0.42, 0.42, "plaster", 3, top=2)
    p.prism_z(-0.42, 0.42, [(-0.42, 0.74), (0.42, 0.74), (0.0, 1.0)], "plaster", [3])
    p.prism_z(-0.5, 0.5, [(-0.52, 0.71), (-0.5, 0.71), (0.0, 1.03), (0.0, 1.07), (-0.52, 0.75)],
              "roof_tile", [2, 2, 2, 3, 2])
    p.prism_z(-0.5, 0.5, [(0.5, 0.71), (0.52, 0.71), (0.52, 0.75), (0.0, 1.07), (0.0, 1.03)],
              "roof_tile", [2, 2, 3, 2, 2])
    p.box(-0.14, 0.14, 0.1, 0.56, -0.435, -0.42, "limestone", 3)
    p.box(-0.1, 0.1, 0.1, 0.5, -0.44, -0.435, "timber_dark", 1)
    p.box(-0.16, 0.16, 0.56, 0.62, -0.44, -0.42, "limestone", 2)
    p.cyl_y(0.32, -0.52, 0.06, 0.0, 0.34, "roof_tile", 3, seg=7, r1=0.03)
    return p


def hut_industrial(rng: random.Random) -> Prop:
    p = Prop()
    # A corrugated-iron shed on a brick footing, its roof sloping off to the back, a boarded door, and a
    # barrel by the corner.
    p.box(-0.44, 0.44, 0.0, 0.08, -0.42, 0.42, "roof_tile", 2, top=1)
    p.box(-0.42, 0.42, 0.08, 0.84, -0.4, 0.4, "ore_steel", 2)
    for side, u0, u1 in (("-z", -0.42, 0.42), ("+x", -0.4, 0.4), ("-x", -0.4, 0.4), ("+z", -0.42, 0.42)):
        u = u0 + 0.02
        k = 0
        while u < u1 - 0.03:
            if side in ("-z", "+z"):
                z0, z1 = (-0.41, -0.4) if side == "-z" else (0.4, 0.41)
                if side == "-z" and -0.16 < u < 0.16:
                    u += 0.06
                    continue
                p.box(u, u + 0.03, 0.08, 0.84 if side == "-z" else 0.78, z0, z1, "ore_steel", 3)
            else:
                x0, x1 = (0.42, 0.43) if side == "+x" else (-0.43, -0.42)
                p.box(x0, x1, 0.08, 0.8, u, u + 0.03, "ore_steel", 3)
            u += 0.06
            k += 1
    p.prism_x(-0.47, 0.47, [(-0.47, 0.84), (0.47, 0.76), (0.47, 0.8), (-0.47, 0.88)], "ore_steel", [1, 1, 2, 2])
    p.box(-0.14, 0.14, 0.08, 0.6, -0.415, -0.4, "plank", 2)
    p.box(-0.14, 0.14, 0.3, 0.33, -0.42, -0.415, "plank", 1)
    p.cyl_y(0.36, -0.52, 0.09, 0.0, 0.3, "timber_dark", 2, seg=8, top=1)
    for y in (0.06, 0.24):
        p.cyl_y(0.36, -0.52, 0.095, y, y + 0.02, "iron", 0, seg=8)
    return p


def hut_modern(rng: random.Random) -> Prop:
    p = Prop()
    # A steel shipping container used as a store, as every yard and allotment has one: ribbed sides, double
    # doors with locking bars at the front, cast corners.
    col = rng.choice(["berry", "tunic", "moss", "berry"])
    p.box(-0.4, 0.4, 0.0, 0.84, -0.46, 0.46, col, 1, top=2)
    for s in (-1, 1):
        for k in range(10):
            z = -0.42 + k * 0.09
            x0, x1 = (0.4, 0.415) if s > 0 else (-0.415, -0.4)
            p.box(x0, x1, 0.04, 0.8, z, z + 0.04, col, 2)
    for k in range(9):
        x = -0.36 + k * 0.09
        p.box(x, x + 0.04, 0.84, 0.85, -0.44, 0.44, col, 2)
    p.box(-0.38, -0.005, 0.03, 0.81, -0.475, -0.46, col, 2)
    p.box(0.005, 0.38, 0.03, 0.81, -0.475, -0.46, col, 2)
    for x in (-0.24, -0.1, 0.1, 0.24):
        p.cyl_y(x, -0.49, 0.016, 0.04, 0.8, "ore_silver", 3, seg=4)
    for x in (-0.4, 0.4):
        for y in (0.0, 0.8):
            for z in (-0.46, 0.46):
                p.box(x - 0.03 if x > 0 else x, x if x > 0 else x + 0.03, y, y + 0.05,
                      z if z < 0 else z - 0.03, z + 0.03 if z < 0 else z, "iron", 0)
    return p


def hut_exotic(rng: random.Random) -> Prop:
    p = Prop()
    # A store pod: a white shell dome on a lit ring, an entrance hood at the front with a lit door seam.
    p.cyl_y(0.0, 0.0, 0.46, 0.0, 0.04, "blueprint", 4, seg=12)
    p.cyl_y(0.0, 0.0, 0.44, 0.04, 0.1, "plaster", 3, seg=12)
    p.mound(0.44, 0.84, 0.44, "plaster", 4, rings=5, seg=12)
    p.box(-0.16, 0.16, 0.04, 0.58, -0.52, -0.22, "plaster", 4, top=4)
    p.box(-0.08, 0.08, 0.08, 0.5, -0.525, -0.52, "glass", 1)
    for x in (-0.085, 0.085):
        p.box(x - 0.006, x + 0.006, 0.08, 0.5, -0.53, -0.52, "blueprint", 4)
    p.cyl_y(0.0, 0.0, 0.12, 0.84, 0.86, "blueprint", 4, seg=10)
    return p


# ---------------------------------------------------------------- batch 6: traps, cooling, heat, power


def _frustum(p, a, b, r0, r1, swatch, shade, seg=8, cap0=True, cap1=True):
    """A cylinder or cone from point a (radius r0) to point b (radius r1), at any slant."""
    d = [b[i] - a[i] for i in range(3)]
    n = math.sqrt(sum(c * c for c in d))
    d = [c / n for c in d]
    up = (0.0, 1.0, 0.0) if abs(d[1]) < 0.9 else (1.0, 0.0, 0.0)
    u = [d[1] * up[2] - d[2] * up[1], d[2] * up[0] - d[0] * up[2], d[0] * up[1] - d[1] * up[0]]
    un = math.sqrt(sum(c * c for c in u))
    u = [c / un for c in u]
    w = [d[1] * u[2] - d[2] * u[1], d[2] * u[0] - d[0] * u[2], d[0] * u[1] - d[1] * u[0]]

    def ring(c, r):
        out = []
        for k in range(seg):
            t = 2 * math.pi * k / seg
            out.append(p.v(*[c[i] + r * (math.cos(t) * u[i] + math.sin(t) * w[i]) for i in range(3)]))
        return out

    ra = ring(a, r0)
    rb = [p.v(*b)] * seg if r1 <= 0 else ring(b, r1)
    for k in range(seg):
        j = (k + 1) % seg
        if r1 <= 0:
            p.face([ra[k], ra[j], rb[0]], swatch, shade)
        else:
            p.face([ra[k], ra[j], rb[j], rb[k]], swatch, shade)
    if cap0:
        p.face(list(reversed(ra)), swatch, max(0, shade - 1))
    if cap1 and r1 > 0:
        p.face(rb, swatch, shade)


def _ground_pad(p, rng, swatch="soil", shade=1, r=0.48, h=0.02, seg=9):
    """Trodden earth under a trap, slightly irregular so neighbouring traps do not tile."""
    p.cyl_y(_jitter(rng, 0.01), _jitter(rng, 0.01), r, 0.0, h, swatch, shade, seg=seg, top=shade + 1)


def trap_lilia(rng: random.Random) -> Prop:
    p = Prop()
    # Lilia, as dug before a Roman siege line: round pits, each with a fire-hardened stake standing in it,
    # the mouths half hidden under brushwood and a few iron-hooked stimuli logs between them.
    _ground_pad(p, rng, "soil", 1)
    for cx in (-0.22, 0.22):
        for cz in (-0.22, 0.22):
            cx2, cz2 = cx + _jitter(rng, 0.02), cz + _jitter(rng, 0.02)
            # the spoil heaped round the pit mouth, the dark hole inside it
            p.cyl_y(cx2, cz2, 0.17, 0.02, 0.06, "soil", 2, seg=8, top=3, r1=0.14)
            p.cyl_y(cx2, cz2, 0.12, 0.06, 0.062, "soil", 0, seg=8)
            h = rng.uniform(0.3, 0.38)
            _frustum(p, (cx2, 0.05, cz2), (cx2 + _jitter(rng, 0.02), 0.05 + h, cz2 + _jitter(rng, 0.02)),
                     0.03, 0.0, "wood_pale", 3, seg=5)
            for k in range(3):
                a = rng.uniform(0, math.pi)
                dx, dz = 0.13 * math.cos(a), 0.13 * math.sin(a)
                _rod(p, (cx2 - dx, 0.075, cz2 - dz), (cx2 + dx, 0.085, cz2 + dz), 0.008,
                     rng.choice(["leaf_dry", "bark"]), 2)
    for cx in (-0.02, 0.03):
        cz = _jitter(rng, 0.3)
        p.box(cx - 0.03, cx + 0.03, 0.02, 0.06, cz - 0.05, cz + 0.05, "bark", 1)
        _rod(p, (cx, 0.06, cz), (cx, 0.11, cz - 0.02), 0.006, "iron", 1)
    return p


def _caltrop(p, rng, cx, cz, s=0.035):
    """Four iron points from a centre, so one always stands up however it falls."""
    c = (cx, s * 0.35 + 0.02, cz)
    a0 = rng.uniform(0, 2 * math.pi)
    tips = [(cx, c[1] + s, cz)]
    for k in range(3):
        a = a0 + k * 2 * math.pi / 3
        tips.append((cx + s * 0.94 * math.cos(a), 0.02, cz + s * 0.94 * math.sin(a)))
    for t in tips:
        _frustum(p, c, t, 0.006, 0.0, "iron", 1, seg=3, cap0=False)


def trap_caltrops(rng: random.Random) -> Prop:
    p = Prop()
    # A medieval approach sown against men and horses: nail-studded planks laid in the grass with the
    # points up, and iron caltrops scattered round them.
    _ground_pad(p, rng, "soil", 2)
    for k, (cx, cz, a) in enumerate(((-0.17, -0.12, 0.1), (0.16, 0.14, -0.25))):
        a += _jitter(rng, 0.1)
        ca, sa = math.cos(a), math.sin(a)
        # a plank turned by a, built from its corners
        corners = [(-0.3, -0.07), (0.3, -0.07), (0.3, 0.07), (-0.3, 0.07)]
        lo = [p.v(cx + x * ca - z * sa, 0.02, cz + x * sa + z * ca) for x, z in corners]
        hi = [p.v(cx + x * ca - z * sa, 0.045, cz + x * sa + z * ca) for x, z in corners]
        for i in range(4):
            j = (i + 1) % 4
            p.face([lo[i], lo[j], hi[j], hi[i]], "plank", 1)
        p.face(list(reversed(lo)), "plank", 0)
        p.face(hi, "plank", 2)
        for i in range(5):
            for zz in (-0.035, 0.035):
                x = -0.24 + i * 0.12
                px, pz = cx + x * ca - zz * sa, cz + x * sa + zz * ca
                _frustum(p, (px, 0.045, pz), (px, 0.1, pz), 0.006, 0.0, "iron", 1, seg=3, cap0=False)
    for _ in range(9):
        _caltrop(p, rng, rng.uniform(-0.4, 0.4), rng.uniform(-0.4, 0.4))
    return p


def _barb_line(p, rng, a, b, r=0.004, barbs=5):
    _rod(p, a, b, r, "iron", 1)
    for k in range(barbs):
        t = (k + 0.5) / barbs
        c = [a[i] + (b[i] - a[i]) * t for i in range(3)]
        p.box(c[0] - 0.012, c[0] + 0.012, c[1] - 0.004, c[1] + 0.004, c[2] - 0.004, c[2] + 0.004, "iron", 2)


def trap_barbed_wire(rng: random.Random) -> Prop:
    p = Prop()
    # A barbed-wire entanglement of the Great War: iron screw pickets in two rows, wire strung between them
    # at shin and knee height and crossed diagonally, so a man cannot step through.
    _ground_pad(p, rng, "soil", 1)
    posts = []
    for z in (-0.3, 0.3):
        for x in (-0.36, 0.0, 0.36):
            px, pz = x + _jitter(rng, 0.03), z + _jitter(rng, 0.03)
            h = 0.5 + _jitter(rng, 0.04)
            p.box(px - 0.016, px + 0.016, 0.02, h, pz - 0.006, pz + 0.006, "iron", 0)
            p.box(px - 0.006, px + 0.006, 0.02, h, pz - 0.016, pz + 0.016, "iron", 1)
            posts.append((px, h, pz))
    front, back = posts[:3], posts[3:]
    for row in (front, back):
        for (x0, h0, z0), (x1, h1, z1) in zip(row, row[1:]):
            for y in (0.16, 0.34, 0.48):
                if y < min(h0, h1):
                    _barb_line(p, rng, (x0, y + _jitter(rng, 0.01), z0), (x1, y + _jitter(rng, 0.01), z1), barbs=2)
    for (x0, h0, z0), (x1, h1, z1) in zip(front, back):
        _barb_line(p, rng, (x0, h0 - 0.02, z0), (x1, 0.08, z1), barbs=3)
        _barb_line(p, rng, (x0, 0.08, z0), (x1, h1 - 0.02, z1), barbs=3)
    return p


def trap_razor_wire(rng: random.Random) -> Prop:
    p = Prop()
    # Concertina razor wire as laid today: a coil stretched across the ground, held by angle-iron pickets,
    # bright steel against the dirt.
    _ground_pad(p, rng, "soil", 1)
    r, n, seg = 0.24, 8, 8
    for k in range(n):
        x = -0.4 + 0.8 * k / (n - 1)
        tilt = 0.35 * (1 if k % 2 else -1)
        pts = []
        for i in range(seg):
            t = 2 * math.pi * i / seg
            y, z = 0.03 + r + r * math.sin(t), r * math.cos(t) * 0.95
            pts.append((x + tilt * r * math.cos(t) * 0.25, y, z + _jitter(rng, 0.005)))
        for i in range(seg):
            _rod(p, pts[i], pts[(i + 1) % seg], 0.006, "ore_silver", 3)
    for x in (-0.42, 0.42):
        p.box(x - 0.015, x + 0.015, 0.0, 0.56, -0.015, 0.015, "ore_steel", 1)
        p.box(x - 0.015, x + 0.004, 0.0, 0.56, -0.015, -0.004, "ore_steel", 0)
    _rod(p, (-0.42, 0.52, 0.0), (0.42, 0.52, 0.0), 0.004, "ore_silver", 2)
    return p


def trap_spike_plate(rng: random.Random) -> Prop:
    p = Prop()
    # A retractable spike plate of the coming age: a dark plate laid flush in the path, seams lit along its
    # edges, a field of short blades half raised and a sensor stud at its corner.
    p.box(-0.46, 0.46, 0.0, 0.03, -0.46, 0.46, "plaster", 3, top=4)
    p.box(-0.4, 0.4, 0.03, 0.04, -0.4, 0.4, "iron", 0)
    for x0, x1, z0, z1 in ((-0.42, 0.42, -0.42, -0.4), (-0.42, 0.42, 0.4, 0.42),
                           (-0.42, -0.4, -0.4, 0.4), (0.4, 0.42, -0.4, 0.4)):
        p.box(x0, x1, 0.03, 0.036, z0, z1, "blueprint", 4)
    for i in range(5):
        for j in range(5):
            x, z = -0.32 + i * 0.16, -0.32 + j * 0.16
            h = 0.05 + 0.05 * ((i + j + rng.randrange(2)) % 3)
            _frustum(p, (x, 0.04, z), (x, 0.04 + h, z), 0.022, 0.0, "ore_silver", 3, seg=4, cap0=False)
    p.cyl_y(0.36, 0.36, 0.03, 0.04, 0.06, "blueprint", 4, seg=8)
    return p


# PassiveCooler: from the Bronze Age clay pot to the radiative panel.


def cooler_malqaf(rng: random.Random) -> Prop:
    p = Prop()
    # A malqaf as built in Egypt and the Levant: a squat mud-brick shaft with one wide mouth turned to the
    # prevailing wind, its sloped roof, and a water basin at its foot that the air crosses before the room.
    p.box(-0.4, 0.4, 0.0, 0.06, -0.4, 0.4, "sandstone", 2, top=3)
    p.box(-0.3, 0.3, 0.06, 1.05, 0.0, 0.36, "daub", 2, top=3)
    # the mouth: an opening on the -z face, framed in timber, a dark void behind
    p.box(-0.26, 0.26, 0.7, 1.05, -0.04, 0.0, "daub", 2)
    p.box(-0.22, 0.22, 0.74, 0.98, -0.045, -0.04, "timber_dark", 0)
    p.box(-0.26, 0.26, 0.7, 0.73, -0.06, -0.04, "timber_dark", 1)
    p.prism_x(-0.32, 0.32, [(-0.06, 1.05), (0.38, 1.05), (0.38, 1.12), (-0.06, 1.28)], "daub", [2, 2, 3, 3])
    # mud-brick coursing on the face
    for y in (0.3, 0.5):
        p.box(-0.305, 0.305, y, y + 0.015, -0.005, 0.365, "plaster", 1)
    # the basin before it, and a water jar
    p.box(-0.3, 0.3, 0.06, 0.16, -0.38, -0.08, "sandstone", 2, top=3)
    p.box(-0.26, 0.26, 0.12, 0.15, -0.34, -0.12, "glass", 1)
    p.cyl_y(0.33, -0.3, 0.06, 0.06, 0.26, "daub", 1, seg=7, r1=0.04)
    return p


def cooler_badgir(rng: random.Random) -> Prop:
    p = Prop()
    # A Persian badgir: a tall plastered windcatcher tower open on four sides, its shafts split by thin
    # vertical vanes, a timber cornice and a cool pool at its foot.
    p.box(-0.42, 0.42, 0.0, 0.05, -0.42, 0.42, "sandstone", 2, top=3)
    p.box(-0.26, 0.26, 0.05, 1.3, -0.26, 0.26, "plaster", 2, top=3)
    for side in range(4):
        for k in range(4):
            u = -0.18 + k * 0.12
            if side == 0:
                p.box(u - 0.035, u + 0.035, 1.3, 1.78, -0.26, -0.18, "plaster", 2)
            elif side == 1:
                p.box(u - 0.035, u + 0.035, 1.3, 1.78, 0.18, 0.26, "plaster", 2)
            elif side == 2:
                p.box(-0.26, -0.18, 1.3, 1.78, u - 0.035, u + 0.035, "plaster", 2)
            else:
                p.box(0.18, 0.26, 1.3, 1.78, u - 0.035, u + 0.035, "plaster", 2)
    p.box(-0.18, 0.18, 1.3, 1.78, -0.18, 0.18, "timber_dark", 0)
    p.box(-0.3, 0.3, 1.78, 1.84, -0.3, 0.3, "timber_dark", 1, top=2)
    p.box(-0.27, 0.27, 1.84, 1.9, -0.27, 0.27, "plaster", 3, top=3)
    p.box(-0.3, 0.3, 1.26, 1.3, -0.3, 0.3, "timber_dark", 1)
    p.box(-0.06, 0.06, 0.05, 0.4, -0.265, -0.26, "timber_dark", 0)
    p.box(-0.34, 0.34, 0.05, 0.1, -0.42, -0.28, "sandstone", 3)
    p.box(-0.3, 0.3, 0.08, 0.105, -0.4, -0.3, "glass", 1)
    return p


def cooler_icebox(rng: random.Random) -> Prop:
    p = Prop()
    # How a room was cooled before machines: a block of cut ice from the ice house in a galvanised tub on
    # an iron stand, and a wet sacking screen hung on a frame in front of it to catch the draught.
    for x in (-0.18, 0.18):
        for z in (-0.3, 0.0):
            p.box(x - 0.015, x + 0.015, 0.0, 0.3, z - 0.015, z + 0.015, "iron", 0)
    p.cyl_y(0.0, -0.15, 0.24, 0.3, 0.5, "ore_silver", 2, seg=10, r1=0.27, top=1)
    p.cyl_y(0.0, -0.15, 0.255, 0.48, 0.5, "ore_silver", 3, seg=10)
    p.box(-0.13, 0.13, 0.44, 0.68, -0.27, -0.04, "glass", 3, top=4)
    p.box(-0.1, 0.12, 0.68, 0.72, -0.22, -0.06, "glass", 4)
    # the screen: two posts and a rail, sacking hanging in folds
    for x in (-0.34, 0.34):
        p.box(x - 0.02, x + 0.02, 0.0, 0.92, 0.22, 0.26, "wood_pale", 1)
    p.box(-0.36, 0.36, 0.9, 0.93, 0.22, 0.26, "wood_pale", 2)
    for k in range(6):
        x0 = -0.32 + k * 0.107
        z = 0.24 + (0.012 if k % 2 else -0.012)
        p.box(x0, x0 + 0.107, 0.12, 0.9, z - 0.006, z + 0.006, "hide", 2 + (k % 2))
    p.box(-0.32, 0.32, 0.0, 0.03, 0.16, 0.34, "iron", 1, top=2)
    return p


def cooler_honeycomb(rng: random.Random) -> Prop:
    p = Prop()
    # A present-day clay evaporative cooler: a honeycomb of terracotta tubes in a steel frame, water from a
    # tank on top trickling over them, a slim fan behind pulling air through.
    p.box(-0.4, 0.4, 0.0, 0.08, -0.2, 0.24, "ore_steel", 1, top=2)
    p.box(-0.36, 0.36, 0.08, 0.12, -0.16, 0.2, "glass", 2)
    for row in range(5):
        y = 0.22 + row * 0.13
        off = 0.06 if row % 2 else 0.0
        for col in range(5):
            x = -0.26 + off + col * 0.12
            if abs(x) > 0.33:
                continue
            _frustum(p, (x, y, -0.12), (x, y, 0.08), 0.058, 0.058, "sandstone", 2 + (row + col) % 2, seg=6)
            _frustum(p, (x, y, -0.121), (x, y, -0.12), 0.03, 0.03, "soil", 0, seg=6, cap0=False)
    for x in (-0.38, 0.38):
        p.box(x - 0.02, x + 0.02, 0.08, 0.92, -0.14, 0.1, "ore_steel", 1)
    p.box(-0.4, 0.4, 0.86, 0.96, -0.16, 0.12, "ore_steel", 2, top=3)
    p.cyl_y(0.0, 0.26, 0.14, 0.0, 0.7, "ore_steel", 0, seg=10)
    p.cyl_y(0.0, 0.26, 0.12, 0.7, 0.72, "iron", 0, seg=10)
    return p


def cooler_radiative(rng: random.Random) -> Prop:
    p = Prop()
    # A radiative cooling panel of the coming age: a white film panel tilted to the open sky that sheds
    # heat even at noon, a lit edge, and the cold loop pipes running down into the floor.
    p.box(-0.38, 0.38, 0.0, 0.06, -0.3, 0.3, "plaster", 4, top=4)
    for x in (-0.3, 0.3):
        _rod(p, (x, 0.06, 0.18), (x, 0.72, 0.18), 0.02, "plaster", 3)
        _rod(p, (x, 0.06, -0.18), (x, 0.38, -0.18), 0.02, "plaster", 3)
    lo, hi = (0.32, -0.3), (0.82, 0.26)  # (y, z) of the panel's low and high edge
    corners = [(-0.42, lo), (0.42, lo), (0.42, hi), (-0.42, hi)]
    a = [p.v(x, y, z) for x, (y, z) in corners]
    b = [p.v(x, y + 0.03, z + 0.015) for x, (y, z) in corners]
    p.face(b, "plaster", 4)
    p.face(list(reversed(a)), "plaster", 2)
    for i in range(4):
        j = (i + 1) % 4
        p.face([a[i], a[j], b[j], b[i]], "blueprint", 4)
    for k in range(5):
        x = -0.32 + k * 0.16
        _rod(p, (x, lo[0] + 0.035, lo[1] + 0.02), (x, hi[0] + 0.035, hi[1] + 0.02), 0.004, "blueprint", 4)
    for x in (-0.08, 0.08):
        _rod(p, (x, 0.06, 0.0), (x, 0.55, 0.0), 0.02, "copper", 2)
    return p


# Heater, Cooler and Battery: their shipped models are today's; the Industrial age gets its own.


def heater_bowl_fire(rng: random.Random) -> Prop:
    p = Prop()
    # An electric bowl fire of the 1920s and 30s: a polished copper dish on a cast-iron foot, a glowing
    # element cone at its centre behind a wire guard, the flex running off to the wall.
    p.cyl_y(0.0, 0.05, 0.17, 0.0, 0.03, "iron", 0, seg=10, top=1)
    p.cyl_y(0.0, 0.05, 0.03, 0.03, 0.3, "iron", 0, seg=6)
    # the dish: a shallow cone opening toward -z
    _frustum(p, (0.0, 0.46, 0.08), (0.0, 0.46, -0.02), 0.06, 0.25, "copper", 3, seg=12, cap1=False)
    _frustum(p, (0.0, 0.46, -0.02), (0.0, 0.46, -0.035), 0.25, 0.26, "copper", 4, seg=12, cap0=False, cap1=False)
    _frustum(p, (0.0, 0.46, 0.081), (0.0, 0.46, 0.08), 0.06, 0.06, "copper", 2, seg=12, cap0=False)
    _frustum(p, (0.0, 0.46, 0.07), (0.0, 0.46, -0.05), 0.05, 0.03, "ore_gold", 4, seg=8)
    for k in range(4):
        t = math.pi / 4 + k * math.pi / 2
        _rod(p, (0.25 * math.cos(t), 0.46 + 0.25 * math.sin(t), -0.035), (0.0, 0.46, -0.13), 0.004, "ore_silver", 2)
    _rod(p, (0.0, 0.3, 0.08), (0.0, 0.42, 0.08), 0.02, "iron", 1)
    _rod(p, (0.0, 0.02, 0.2), (0.32, 0.01, 0.4), 0.006, "cloth", 1)
    return p


def heater_panel(rng: random.Random) -> Prop:
    p = Prop()
    # A warm panel of the coming age: a slim white sheet on two feet, its face glowing a soft amber, a lit
    # seam round its edge.
    for x in (-0.28, 0.28):
        p.box(x - 0.04, x + 0.04, 0.0, 0.03, -0.1, 0.1, "plaster", 3)
        p.box(x - 0.015, x + 0.015, 0.03, 0.12, -0.012, 0.012, "plaster", 3)
    p.box(-0.34, 0.34, 0.12, 0.86, -0.025, 0.025, "plaster", 4, top=4)
    p.box(-0.3, 0.3, 0.16, 0.82, -0.03, -0.025, "ore_gold", 4)
    for y in (0.12, 0.86):
        p.box(-0.34, 0.34, y - 0.005, y + 0.005, -0.031, -0.026, "blueprint", 4)
    return p


def aircooler_console(rng: random.Random) -> Prop:
    p = Prop()
    # A room cooler of the 1930s, made to stand in a parlour like a radio: a walnut cabinet on short legs,
    # a chrome grille across its top, louvres in the front and a dial.
    for x in (-0.36, 0.36):
        for z in (-0.2, 0.2):
            p.box(x - 0.025, x + 0.025, 0.0, 0.08, z - 0.025, z + 0.025, "timber_dark", 0)
    p.box(-0.4, 0.4, 0.08, 0.78, -0.24, 0.24, "timber_dark", 1, top=2)
    p.box(-0.42, 0.42, 0.78, 0.82, -0.26, 0.26, "timber_dark", 2, top=3)
    p.box(-0.34, 0.34, 0.5, 0.74, -0.245, -0.24, "iron", 0)
    for k in range(9):
        x = -0.32 + k * 0.08
        p.box(x - 0.008, x + 0.008, 0.5, 0.74, -0.255, -0.245, "ore_silver", 3)
    for k in range(5):
        y = 0.16 + k * 0.06
        p.box(-0.3, 0.3, y, y + 0.025, -0.25, -0.24, "timber_dark", 2)
    p.cyl_z(-0.26, -0.24, 0.3, 0.44, 0.03, "ore_silver", 3, seg=8)
    return p


def aircooler_frost(rng: random.Random) -> Prop:
    p = Prop()
    # A cold pillar of the coming age: a white column wrapped in clear fins that frost over, a lit ring at
    # its foot and crown, drawing heat from the room in silence.
    p.cyl_y(0.0, 0.0, 0.3, 0.0, 0.06, "plaster", 4, seg=12)
    p.cyl_y(0.0, 0.0, 0.27, 0.06, 0.08, "blueprint", 4, seg=12)
    p.cyl_y(0.0, 0.0, 0.12, 0.08, 0.96, "plaster", 4, seg=10)
    for k in range(8):
        a = 2 * math.pi * k / 8
        x, z = 0.17 * math.cos(a), 0.17 * math.sin(a)
        ca, sa = math.cos(a), math.sin(a)
        # a fin is a thin slab standing radially
        pts = [(0.1, 0.14), (0.24, 0.18), (0.24, 0.86), (0.1, 0.9)]
        lo = [p.v(r * ca - 0.008 * sa, y, r * sa + 0.008 * ca) for r, y in pts]
        hi = [p.v(r * ca + 0.008 * sa, y, r * sa - 0.008 * ca) for r, y in pts]
        p.face(lo, "ore_silver", 4)
        p.face(list(reversed(hi)), "ore_silver", 4)
        for i in range(4):
            j = (i + 1) % 4
            p.face([lo[i], lo[j], hi[j], hi[i]], "ore_silver", 3)
    p.cyl_y(0.0, 0.0, 0.2, 0.96, 1.0, "blueprint", 4, seg=12)
    p.cyl_y(0.0, 0.0, 0.18, 1.0, 1.04, "plaster", 4, seg=12)
    return p


def battery_jars(rng: random.Random) -> Prop:
    p = Prop()
    # An accumulator room of the electric age: lead-acid cells in glass jars on a two-tier timber rack, the
    # plates standing in them, copper bus bars joining the terminals and a fuse board on a post at the end.
    for x in (-0.4, 0.4):
        for z in (-0.22, 0.22):
            p.box(x - 0.025, x + 0.025, 0.0, 0.41, z - 0.025, z + 0.025, "timber_dark", 1)
    for y in (0.08, 0.38):
        p.box(-0.42, 0.42, y, y + 0.03, -0.24, 0.24, "plank", 2, top=3)
        for i in range(3):
            for j in range(2):
                x, z = -0.26 + i * 0.26, -0.1 + j * 0.2
                p.box(x - 0.08, x + 0.08, y + 0.03, y + 0.25, z - 0.075, z + 0.075, "glass", 2, top=1)
                for k in range(3):
                    xx = x - 0.04 + k * 0.04
                    p.box(xx - 0.008, xx + 0.008, y + 0.05, y + 0.22, z - 0.06, z + 0.06, "iron", 0)
                for xx in (x - 0.04, x + 0.04):
                    p.box(xx - 0.012, xx + 0.012, y + 0.25, y + 0.29, z - 0.012, z + 0.012, "iron", 1)
            p.box(-0.32, 0.32, y + 0.27, y + 0.29, -0.11, -0.09, "copper", 3)
            p.box(-0.32, 0.32, y + 0.27, y + 0.29, 0.09, 0.11, "copper", 3)
    # the fuse board on a post at the end of the rack
    p.box(0.39, 0.43, 0.41, 0.82, -0.02, 0.02, "timber_dark", 1)
    p.box(0.36, 0.44, 0.6, 0.8, -0.12, -0.02, "limestone", 3)
    p.box(0.355, 0.36, 0.66, 0.74, -0.09, -0.05, "iron", 0)
    return p


def battery_capsule(rng: random.Random) -> Prop:
    p = Prop()
    # A storage cell of the coming age: a white capsule lying in a low cradle, a charge band lit along its
    # side, and the feed running into the floor.
    p.box(-0.4, 0.4, 0.0, 0.05, -0.3, 0.3, "plaster", 3, top=4)
    for x in (-0.24, 0.24):
        p.box(x - 0.05, x + 0.05, 0.05, 0.22, -0.26, 0.26, "plaster", 3)
    p.cyl_x(-0.34, 0.34, 0.38, 0.0, 0.22, "plaster", 4, seg=12)
    for x in (-0.34, 0.34):
        _frustum(p, (x, 0.38, 0.0), (x + (0.1 if x > 0 else -0.1), 0.38, 0.0), 0.22, 0.12, "plaster", 4, seg=12,
                 cap0=False)
    p.box(-0.3, 0.3, 0.37, 0.4, -0.225, -0.215, "blueprint", 4)
    p.box(-0.3, 0.3 * rng.uniform(0.2, 1.0), 0.372, 0.398, -0.226, -0.22, "ore_gold", 4)
    p.cyl_y(0.0, 0.18, 0.04, 0.05, 0.18, "iron", 0, seg=6)
    return p


def windturbine_helical(rng: random.Random) -> Prop:
    p = Prop()
    # A helical vertical-axis turbine of the coming age: three twisted white blades round a slim mast,
    # turning to wind from any quarter, a lit ring at the hub, on a small base.
    p.cyl_y(0.0, 0.0, 0.3, 0.0, 0.08, "plaster", 3, seg=10, top=4)
    p.cyl_y(0.0, 0.0, 0.06, 0.08, 2.7, "plaster", 4, seg=8)
    p.cyl_y(0.0, 0.0, 0.1, 1.0, 1.06, "blueprint", 4, seg=10)
    y0, y1, r, steps = 1.1, 2.6, 0.34, 8
    for b in range(3):
        prev = None
        for s in range(steps + 1):
            t = s / steps
            a = b * 2 * math.pi / 3 + t * 2 * math.pi / 3
            rr = r
            pt = (rr * math.cos(a), y0 + (y1 - y0) * t, rr * math.sin(a))
            if prev:
                _rod(p, prev, pt, 0.03, "plaster", 4)
            prev = pt
        for y, t in ((y0, 0.0), (y1, 1.0)):
            a = b * 2 * math.pi / 3 + t * 2 * math.pi / 3
            _rod(p, (0.0, y, 0.0), (r * math.cos(a), y, r * math.sin(a)), 0.015, "plaster", 3)
    return p


def _dome(p, cx, cz, r, y0, h, swatch, shade, rings=4, seg=12):
    """A half-ellipsoid dome resting at height y0."""
    prev = None
    for k in range(rings + 1):
        phi = math.pi / 2 * k / rings
        rr, y = r * math.cos(phi), y0 + h * math.sin(phi)
        if prev is not None:
            pr, py = prev
            if k == rings:
                p.cyl_y(cx, cz, pr, py, y, swatch, min(4, shade + 1), seg=seg, r1=0.001)
            else:
                p.cyl_y(cx, cz, pr, py, y, swatch, shade, seg=seg, r1=rr)
        prev = (rr, y)


def turret_dome(rng: random.Random) -> Prop:
    p = Prop()
    # A sentry dome of the coming age: a squat white dome on a lit ring that turns to its target, a dark
    # sensor band and a short muzzle at its face.
    p.cyl_y(0.0, 0.0, 0.34, 0.0, 0.06, "plaster", 3, seg=12, top=4)
    p.cyl_y(0.0, 0.0, 0.3, 0.06, 0.08, "blueprint", 4, seg=12)
    p.cyl_y(0.0, 0.0, 0.27, 0.08, 0.28, "plaster", 4, seg=12)
    p.cyl_y(0.0, 0.0, 0.275, 0.3, 0.34, "iron", 0, seg=12)
    p.cyl_y(0.0, 0.0, 0.27, 0.28, 0.3, "plaster", 4, seg=12)
    _dome(p, 0.0, 0.0, 0.27, 0.34, 0.2, "plaster", 4)
    p.box(-0.08, 0.08, 0.305, 0.335, -0.283, -0.27, "blueprint", 4)
    _frustum(p, (0.0, 0.2, -0.25), (0.0, 0.2, -0.42), 0.045, 0.035, "iron", 0, seg=8)
    _frustum(p, (0.0, 0.2, -0.42), (0.0, 0.2, -0.425), 0.02, 0.02, "blueprint", 4, seg=8, cap0=False)
    return p


# TrapIED: gunpowder mines from the Middle Ages on; the shipped buried charge is today's.


def ied_fougasse(rng: random.Random) -> Prop:
    p = Prop()
    # A stone fougasse of the gunpowder age: a keg of powder buried at the back of a sloped pit, a heap of
    # field stones packed over its mouth to be thrown forward, and a slow match laid back to the defenders.
    p.mound(0.44, 0.14, 0.42, "soil", 2, rings=3, seg=9)
    p.cyl_y(0.0, 0.14, 0.13, 0.0, 0.2, "timber_dark", 1, seg=8, top=2)
    for y in (0.05, 0.17):
        p.cyl_y(0.0, 0.14, 0.135, y, y + 0.02, "iron", 0, seg=8)
    for _ in range(9):
        cx, cz = rng.uniform(-0.25, 0.25), rng.uniform(-0.3, 0.0)
        s = rng.uniform(0.08, 0.13)
        p.rock(rng, cx, 0.06 + 0.06 * (1 - abs(cx) / 0.3), cz, s, s * 0.7, s, rng.choice(["granite", "limestone"]), 2)
    pts = [(0.0, 0.2, 0.14), (0.08, 0.12, 0.28), (0.2, 0.04, 0.36), (0.36, 0.02, 0.42)]
    for a, b in zip(pts, pts[1:]):
        _rod(p, a, b, 0.008, "hide", 1)
    return p


def ied_shell(rng: random.Random) -> Prop:
    p = Prop()
    # An improvised mine of the shell age: an artillery round buried nose up in fresh earth, only its brass
    # fuse and the top of the steel casing showing, clods thrown round it.
    p.mound(0.4, 0.07, 0.4, "soil", 2, rings=3, seg=9)
    p.cyl_y(0.0, 0.0, 0.07, 0.04, 0.16, "ore_steel", 1, seg=10)
    _frustum(p, (0.0, 0.16, 0.0), (0.0, 0.26, 0.0), 0.07, 0.03, "ore_steel", 1, seg=10, cap0=False)
    _frustum(p, (0.0, 0.26, 0.0), (0.0, 0.32, 0.0), 0.03, 0.012, "copper", 3, seg=8, cap0=False)
    p.cyl_y(0.0, 0.0, 0.073, 0.12, 0.14, "copper", 2, seg=10)
    for _ in range(6):
        a, d = rng.uniform(0, 2 * math.pi), rng.uniform(0.14, 0.34)
        s = rng.uniform(0.05, 0.08)
        p.rock(rng, d * math.cos(a), 0.02, d * math.sin(a), s, s * 0.6, s, "soil", 3)
    return p


def ied_smart(rng: random.Random) -> Prop:
    p = Prop()
    # A smart mine of the coming age: a low dark dome set into the ground, a lit ring round its rim and a
    # sensor eye on top.
    p.cyl_y(0.0, 0.0, 0.3, 0.0, 0.02, "soil", 1, seg=12, top=2)
    p.cyl_y(0.0, 0.0, 0.22, 0.02, 0.05, "iron", 0, seg=12)
    p.cyl_y(0.0, 0.0, 0.225, 0.05, 0.06, "blueprint", 4, seg=12)
    _dome(p, 0.0, 0.0, 0.2, 0.06, 0.09, "iron", 1, rings=3)
    p.cyl_y(0.0, 0.0, 0.03, 0.15, 0.17, "blueprint", 4, seg=8)
    return p


def ied_naphtha(rng: random.Random) -> Prop:
    p = Prop()
    # A fire trap of the gunpowder age: clay pots of naphtha sunk in a shallow pit, their necks stopped with
    # oily rags, straw strewn over them and a match cord leading off.
    p.cyl_y(0.0, 0.0, 0.42, 0.0, 0.03, "soil", 1, seg=10, top=2)
    p.cyl_y(0.0, 0.0, 0.3, 0.03, 0.04, "soil", 0, seg=10)
    for k in range(5):
        a = 2 * math.pi * k / 5 + _jitter(rng, 0.2)
        d = 0.16 if k else 0.0
        cx, cz = d * math.cos(a), d * math.sin(a)
        if k == 0:
            cx, cz = 0.0, 0.0
        p.cyl_y(cx, cz, 0.06, 0.03, 0.12, "sandstone", 2, seg=8, r1=0.085)
        p.cyl_y(cx, cz, 0.085, 0.12, 0.18, "sandstone", 2, seg=8, r1=0.04)
        p.cyl_y(cx, cz, 0.03, 0.18, 0.22, "sandstone", 1, seg=6)
        p.cyl_y(cx, cz, 0.035, 0.22, 0.25, "cloth", 1, seg=6)
    for _ in range(10):
        a = rng.uniform(0, math.pi)
        cx, cz = rng.uniform(-0.25, 0.25), rng.uniform(-0.25, 0.25)
        dx, dz = 0.14 * math.cos(a), 0.14 * math.sin(a)
        _rod(p, (cx - dx, 0.2, cz - dz), (cx + dx, 0.16, cz + dz), 0.006, "thatch", 3)
    pts = [(0.0, 0.25, 0.0), (0.18, 0.06, 0.2), (0.4, 0.02, 0.38)]
    for a, b in zip(pts, pts[1:]):
        _rod(p, a, b, 0.008, "hide", 1)
    return p


def ied_flame_fougasse(rng: random.Random) -> Prop:
    p = Prop()
    # A flame fougasse as dug in 1940: a forty-gallon drum of fuel buried on its side in a bank, its end
    # facing the road, a charge box behind it and the firing wire run back along the ground.
    p.mound(0.46, 0.34, 0.44, "soil", 2, rings=4, seg=10)
    _frustum(p, (0.0, 0.17, -0.36), (0.0, 0.17, 0.1), 0.15, 0.15, "iron", 1, seg=10, cap0=False)
    p.cyl_z(-0.37, -0.36, 0.0, 0.17, 0.155, "iron", 2, seg=10)
    p.cyl_z(-0.375, -0.37, 0.07, 0.24, 0.02, "iron", 0, seg=6)
    for z in (-0.25, -0.1):
        p.cyl_z(z, z + 0.015, 0.0, 0.17, 0.156, "iron", 2, seg=10)
    p.box(-0.08, 0.08, 0.3, 0.38, 0.12, 0.24, "timber_dark", 1, top=2)
    pts = [(0.0, 0.34, 0.24), (0.12, 0.18, 0.36), (0.36, 0.02, 0.44)]
    for a, b in zip(pts, pts[1:]):
        _rod(p, a, b, 0.006, "iron", 0)
    return p


def ied_incendiary_smart(rng: random.Random) -> Prop:
    p = Prop()
    # An incendiary smart mine of the coming age: a low dome like its blast-mine cousin, banded and lit in
    # amber to say fire.
    p.cyl_y(0.0, 0.0, 0.3, 0.0, 0.02, "soil", 1, seg=12, top=2)
    p.cyl_y(0.0, 0.0, 0.22, 0.02, 0.05, "iron", 0, seg=12)
    p.cyl_y(0.0, 0.0, 0.225, 0.05, 0.06, "ore_gold", 4, seg=12)
    _dome(p, 0.0, 0.0, 0.2, 0.06, 0.09, "iron", 1, rings=3)
    p.cyl_y(0.0, 0.0, 0.16, 0.095, 0.1, "ore_gold", 4, seg=12)
    p.cyl_y(0.0, 0.0, 0.03, 0.15, 0.17, "ore_gold", 4, seg=8)
    return p



# ---------------------------------------------------------------- batch 7: smelting and power (1x1, front at -z)
# SmeltingFurnace (shipped model: the Bronze clay shaft) -> a Roman brick shaft furnace with pot bellows
# (Classical), a stone wind furnace with a chimney and great bellows (Medieval), a riveted cupola with its wind
# belt and blower (Industrial), an induction furnace tilting in its yoke beside a control cabinet
# (Information), a sealed plasma pod (Exotic).
# Bloomery (shipped: the Classical clay shaft) -> a square stone Stueckofen with lever bellows and a bloom on
# the block (Medieval), a small riveted blast furnace with its downcomer and a domed hot-blast stove
# (Industrial), an oxygen converter on its trunnions under a lance and hood (Information), a hydrogen
# reduction shaft ringed with feed pipes beside its tank (Exotic).
# ElectricSmelter (shipped: the Industrial pot) -> an arc furnace with three electrodes on a mast and its
# transformer (Information), a crucible of metal held by a ring of coils (Exotic).
# WoodFiredGenerator (shipped: the Industrial boiler) -> a containerised chip-fired gen-set (Information), a
# white turbine pod (Exotic). PowerConduit (shipped: the Industrial wire cross) -> a cable-tray cross with a
# junction box (Information), lit strips meeting at a hub (Exotic). Every conduit look keeps its arms to the
# cell edges so neighbouring cells join.


def _glow(p, x0, x1, y0, y1, z0, z1):
    p.box(x0, x1, y0, y1, z0, z1, "ore_gold", 4)


def smelt_classical(rng: random.Random) -> Prop:
    p = Prop()
    # A Roman shaft furnace: a square brick stack narrowing to its throat, an arched tapping mouth glowing at
    # the front, clay tuyeres from two pot bellows of hide at the side, and charcoal heaped at the back.
    p.box(-0.42, 0.42, 0.0, 0.04, -0.42, 0.42, "granite", 2, top=3)
    p.prism_z(-0.26, 0.26, [(-0.26, 0.04), (0.26, 0.04), (0.18, 0.86), (-0.18, 0.86)], "roof_tile", [2, 1, 2, 1])
    p.box(-0.2, 0.2, 0.86, 0.92, -0.2, 0.2, "roof_tile", 3, top=2)
    p.box(-0.12, 0.12, 0.92, 0.93, -0.12, 0.12, "ore_gold", 4)
    for y in (0.3, 0.58):
        w = 0.26 - (y - 0.04) / 0.82 * 0.08 + 0.005
        p.box(-w, w, y, y + 0.015, -0.265, 0.265, "limestone", 2)
    p.box(-0.1, 0.1, 0.04, 0.26, -0.28, -0.26, "iron", 0)
    p.prism_z(-0.285, -0.27, [(-0.07, 0.06), (0.07, 0.06), (0.07, 0.2), (0.0, 0.25), (-0.07, 0.2)], "ore_gold", [4] * 5)
    for z in (-0.1, 0.1):
        _frustum(p, (0.4, 0.22, z), (0.22, 0.16, z * 0.6), 0.03, 0.025, "roof_tile", 3, seg=6)
        p.cyl_y(0.42, z, 0.07, 0.04, 0.16, "roof_tile", 3, seg=8)
        p.cyl_y(0.42, z, 0.072, 0.16, 0.2, "hide", 2, seg=8, top=3)
        p.box(0.41, 0.43, 0.2, 0.34, z - 0.01, z + 0.01, "wood_pale", 2)
    for i in range(5):
        p.rock(rng, -0.3 + _jitter(rng, 0.06), 0.06, 0.34 + _jitter(rng, 0.04), 0.06, 0.04, 0.05, "iron", 0)
    return p


def smelt_medieval(rng: random.Random) -> Prop:
    p = Prop()
    # A medieval wind furnace for copper and bell metal: a square block of rubble stone, a grate glowing in
    # its front, a tall chimney at the back, great leather bellows on a timber frame worked by a lever pole,
    # and a crucible standing ready on the floor.
    p.box(-0.36, 0.2, 0.0, 0.5, -0.24, 0.3, "stone_wall", 2, top=3)
    p.box(-0.38, 0.22, 0.5, 0.56, -0.26, 0.32, "stone_wall", 3)
    p.box(-0.24, 0.08, 0.56, 1.32, 0.08, 0.3, "stone_wall", 2, top=1)
    p.box(-0.26, 0.1, 1.32, 1.38, 0.06, 0.32, "stone_wall", 3)
    p.box(-0.22, 0.06, 0.12, 0.34, -0.255, -0.24, "iron", 0)
    for k in range(4):
        x = -0.19 + k * 0.07
        p.box(x, x + 0.03, 0.14, 0.32, -0.26, -0.255, "ore_gold", 4)
    p.box(-0.24, 0.0, 0.56, 0.58, -0.2, 0.02, "ore_gold", 4)
    # bellows frame at +x
    for z in (-0.2, 0.2):
        p.box(0.3, 0.34, 0.0, 0.5, z - 0.02, z + 0.02, "timber_dark", 1)
    p.box(0.28, 0.36, 0.5, 0.54, -0.24, 0.24, "timber_dark", 2)
    p.prism_z(-0.14, 0.14, [(0.24, 0.24), (0.44, 0.2), (0.44, 0.34), (0.24, 0.28)], "hide", [2, 3, 2, 2])
    _rod(p, (0.24, 0.26, 0.0), (0.2, 0.28, 0.0), 0.02, "iron", 0)
    _rod(p, (0.44, 0.34, 0.0), (0.46, 0.68, 0.0), 0.015, "wood_pale", 2)
    _rod(p, (0.46, 0.68, -0.2), (0.46, 0.68, 0.2), 0.015, "wood_pale", 2)
    # crucible and tongs in front
    p.cyl_y(0.24, -0.32, 0.06, 0.0, 0.14, "roof_tile", 2, seg=8, r1=0.075, top=3)
    p.cyl_y(0.24, -0.32, 0.06, 0.14, 0.145, "ore_gold", 4, seg=8)
    _rod(p, (0.06, 0.01, -0.42), (0.3, 0.01, -0.44), 0.01, "iron", 0)
    return p


def smelt_industrial(rng: random.Random) -> Prop:
    p = Prop()
    # A foundry cupola: a riveted iron shell lined with firebrick, standing on four legs over its sand bed, a
    # wind belt round its foot fed by a pipe from a fan blower, a charging door half way up, a stack above,
    # and the tapping spout running iron at the front.
    p.box(-0.4, 0.4, 0.0, 0.03, -0.4, 0.4, "sandstone", 1, top=2)
    for x in (-0.16, 0.16):
        for z in (-0.16, 0.16):
            p.box(x - 0.025, x + 0.025, 0.03, 0.2, z - 0.025, z + 0.025, "iron", 0)
    p.cyl_y(0.0, 0.0, 0.2, 0.2, 0.82, "iron", 1, seg=12, top=0)
    for y in (0.36, 0.56, 0.76):
        p.cyl_y(0.0, 0.0, 0.207, y, y + 0.015, "iron", 2, seg=12)
    p.cyl_y(0.0, 0.0, 0.26, 0.24, 0.34, "iron", 2, seg=12, top=1)
    _frustum(p, (0.0, 0.82, 0.0), (0.0, 0.92, 0.0), 0.2, 0.1, "iron", 1, seg=12, cap0=False, cap1=False)
    p.cyl_y(0.0, 0.0, 0.08, 0.92, 1.4, "iron", 0, seg=8)
    p.box(-0.08, 0.08, 0.56, 0.7, -0.215, -0.19, "iron", 0)
    p.box(-0.06, 0.06, 0.58, 0.68, -0.22, -0.215, "ore_gold", 4)
    p.prism_z(-0.36, -0.18, [(-0.04, 0.26), (0.04, 0.26), (0.03, 0.22), (-0.03, 0.22)], "iron", [1, 0, 1, 0])
    p.box(-0.025, 0.025, 0.24, 0.26, -0.37, -0.19, "ore_gold", 4)
    # blower and blast pipe at +x
    p.box(0.28, 0.44, 0.0, 0.22, 0.1, 0.36, "iron", 1, top=2)
    p.cyl_x(0.26, 0.28, 0.13, 0.23, 0.09, "iron", 2, seg=10)
    p.cyl_x(0.26, 0.42, 0.22, 0.0, 0.035, "iron", 0, seg=6)
    p.cyl_z(0.0, 0.23, 0.42, 0.22, 0.035, "iron", 0, seg=6)
    return p


def smelt_information(rng: random.Random) -> Prop:
    p = Prop()
    # A coreless induction furnace: a steel box housing the water-cooled copper coil, the crucible tilting in
    # its yoke for the pour, a pouring lip at the front, and the power cabinet with its panel beside it.
    p.box(-0.42, 0.42, 0.0, 0.04, -0.42, 0.42, "ore_steel", 1, top=2)
    for x in (-0.34, 0.06):
        p.box(x - 0.04, x + 0.04, 0.04, 0.5, -0.08, 0.08, "ore_steel", 2)
    p.box(-0.26, -0.02, 0.18, 0.62, -0.18, 0.18, "ore_steel", 3, top=2)
    for y in (0.26, 0.34, 0.42, 0.5):
        p.box(-0.265, -0.015, y, y + 0.025, -0.185, 0.185, "copper", 3)
    p.box(-0.22, -0.06, 0.62, 0.64, -0.14, 0.14, "ore_gold", 4)
    p.prism_z(-0.26, -0.18, [(-0.18, 0.58), (-0.1, 0.58), (-0.12, 0.64), (-0.16, 0.64)], "ore_steel", [3, 2, 3, 2])
    p.box(-0.3, 0.02, 0.0, 0.12, -0.36, -0.22, "granite", 1, top=2)
    p.box(0.16, 0.42, 0.04, 0.74, 0.04, 0.38, "plaster", 3, top=4, front=4)
    p.box(0.2, 0.38, 0.44, 0.66, 0.035, 0.04, "iron", 0)
    p.box(0.22, 0.28, 0.56, 0.6, 0.03, 0.035, "blueprint", 4)
    p.box(0.3, 0.36, 0.48, 0.52, 0.03, 0.035, "berry", 4)
    p.cyl_x(-0.02, 0.16, 0.12, 0.14, 0.03, "iron", 0, seg=6)
    return p


def smelt_exotic(rng: random.Random) -> Prop:
    p = Prop()
    # A plasma smelter of the coming age: a sealed white pod on a lit plinth, a round port showing the white
    # heat inside, a hopper feeding it from behind and the ingot mould sliding out at the front.
    p.cyl_y(0.0, 0.0, 0.4, 0.0, 0.06, "plaster", 3, seg=14)
    p.cyl_y(0.0, 0.0, 0.37, 0.06, 0.08, "blueprint", 4, seg=14)
    p.cyl_y(0.0, 0.0, 0.3, 0.08, 0.36, "plaster", 4, seg=12)
    _dome(p, 0.0, 0.0, 0.3, 0.36, 0.3, "plaster", 4, rings=4, seg=12)
    p.cyl_z(-0.32, -0.28, 0.0, 0.34, 0.1, "ore_silver", 3, seg=10)
    p.cyl_z(-0.33, -0.32, 0.0, 0.34, 0.075, "ore_gold", 4, seg=10)
    p.box(-0.1, 0.1, 0.08, 0.12, -0.44, -0.26, "ore_silver", 3)
    p.box(-0.06, 0.06, 0.12, 0.15, -0.42, -0.34, "ore_gold", 4)
    p.cyl_y(0.0, 0.28, 0.08, 0.5, 0.74, "ore_silver", 2, seg=8, r1=0.12)
    return p


def bloom_medieval(rng: random.Random) -> Prop:
    p = Prop()
    # A Stueckofen: a tall square shaft of stone, bound with timber, its arched breast glowing at the front;
    # lever bellows on a frame at the side, and the bloom being worked on a stone block with a sledge.
    p.box(-0.3, 0.14, 0.0, 1.06, -0.08, 0.36, "stone_wall", 2, top=1)
    for y in (0.3, 0.62, 0.94):
        p.box(-0.315, 0.155, y, y + 0.04, -0.095, 0.375, "timber_dark", 1)
    p.box(-0.2, 0.04, 1.06, 1.08, 0.02, 0.26, "ore_gold", 4)
    p.prism_z(-0.1, -0.08, [(-0.16, 0.04), (0.0, 0.04), (0.0, 0.24), (-0.08, 0.3), (-0.16, 0.24)], "iron", [0] * 5)
    p.box(-0.14, -0.02, 0.06, 0.2, -0.105, -0.1, "ore_gold", 4)
    for z in (-0.04, 0.32):
        p.box(0.26, 0.3, 0.0, 0.56, z - 0.02, z + 0.02, "timber_dark", 1)
    p.box(0.24, 0.32, 0.56, 0.6, -0.08, 0.36, "timber_dark", 2)
    p.prism_z(0.0, 0.28, [(0.16, 0.22), (0.4, 0.18), (0.4, 0.34), (0.16, 0.28)], "hide", [2, 3, 2, 2])
    _rod(p, (0.4, 0.34, 0.14), (0.44, 0.74, 0.14), 0.015, "wood_pale", 2)
    p.box(-0.04, 0.24, 0.0, 0.2, -0.44, -0.2, "granite", 2, top=3)
    p.rock(rng, 0.1, 0.25, -0.32, 0.07, 0.05, 0.06, "ore_gold", 4)
    _rod(p, (0.32, 0.01, -0.42), (0.1, 0.01, -0.22), 0.015, "wood_pale", 2)
    p.box(0.3, 0.4, 0.0, 0.07, -0.46, -0.38, "iron", 0)
    return p


def bloom_industrial(rng: random.Random) -> Prop:
    p = Prop()
    # A small blast furnace: a riveted steel shell on a brick hearth with its bustle pipe and tuyeres, a
    # downcomer from the top falling to the ground, and a domed hot-blast stove of brick beside it.
    p.box(-0.42, 0.42, 0.0, 0.04, -0.42, 0.42, "granite", 1, top=2)
    p.cyl_y(-0.12, 0.0, 0.22, 0.04, 0.22, "roof_tile", 1, seg=10, top=2)
    p.cyl_y(-0.12, 0.0, 0.2, 0.22, 0.68, "iron", 1, seg=10, r1=0.24)
    p.cyl_y(-0.12, 0.0, 0.24, 0.68, 0.98, "iron", 1, seg=10, r1=0.16)
    p.cyl_y(-0.12, 0.0, 0.16, 0.98, 1.06, "iron", 2, seg=10)
    for y in (0.4, 0.6, 0.82):
        r = 0.2 + (min(y, 0.68) - 0.22) / 0.46 * 0.04 if y < 0.68 else 0.24 - (y - 0.68) / 0.3 * 0.08
        p.cyl_y(-0.12, 0.0, r + 0.008, y, y + 0.015, "iron", 2, seg=10)
    p.cyl_y(-0.12, 0.0, 0.27, 0.26, 0.3, "iron", 0, seg=10)
    p.box(-0.18, -0.06, 0.06, 0.16, -0.235, -0.2, "iron", 0)
    p.box(-0.16, -0.08, 0.08, 0.14, -0.24, -0.235, "ore_gold", 4)
    p.box(-0.16, -0.08, 0.04, 0.05, -0.4, -0.22, "ore_gold", 4)
    _frustum(p, (-0.12, 1.06, 0.0), (0.12, 1.12, 0.12), 0.04, 0.04, "iron", 0, seg=6)
    _frustum(p, (0.12, 1.12, 0.12), (0.18, 0.04, 0.2), 0.04, 0.04, "iron", 0, seg=6)
    p.cyl_y(0.28, 0.24, 0.13, 0.04, 0.7, "roof_tile", 2, seg=10)
    _dome(p, 0.28, 0.24, 0.13, 0.7, 0.1, "roof_tile", 3, rings=3, seg=10)
    _frustum(p, (0.18, 0.28, 0.16), (0.06, 0.28, 0.06), 0.035, 0.035, "iron", 0, seg=6)
    return p


def bloom_information(rng: random.Random) -> Prop:
    p = Prop()
    # An oxygen converter: a pear-shaped steel vessel hung on trunnions between two piers, the oxygen lance
    # coming down from a gantry into its mouth under a fume hood, and the ladle car waiting beneath.
    p.box(-0.42, 0.42, 0.0, 0.04, -0.42, 0.42, "ore_steel", 1, top=2)
    for x in (-0.36, 0.28):
        p.box(x - 0.06, x + 0.06, 0.04, 0.5, -0.1, 0.1, "ore_steel", 2, top=3)
    p.cyl_y(-0.04, 0.0, 0.14, 0.14, 0.3, "iron", 1, seg=12, r1=0.24)
    p.cyl_y(-0.04, 0.0, 0.24, 0.3, 0.56, "iron", 1, seg=12)
    _frustum(p, (-0.04, 0.56, 0.0), (-0.04, 0.7, 0.0), 0.24, 0.11, "iron", 1, seg=12, cap0=False)
    p.cyl_y(-0.04, 0.0, 0.08, 0.7, 0.705, "ore_gold", 4, seg=10)
    p.cyl_x(-0.3, 0.22, 0.44, 0.0, 0.04, "ore_steel", 3, seg=8)
    for x in (-0.38, 0.3):
        p.box(x - 0.03, x + 0.03, 0.5, 1.0, -0.03, 0.03, "ore_steel", 2)
    p.box(-0.42, 0.34, 1.0, 1.08, -0.12, 0.12, "ore_steel", 2, top=3)
    p.cyl_y(-0.04, 0.0, 0.015, 0.74, 1.0, "ore_silver", 3, seg=5)
    _frustum(p, (-0.04, 0.96, 0.0), (-0.04, 0.82, 0.0), 0.1, 0.18, "ore_steel", 2, seg=8, cap0=False, cap1=False)
    p.box(-0.2, 0.12, 0.04, 0.1, -0.4, -0.18, "iron", 0)
    p.cyl_y(-0.04, -0.29, 0.09, 0.1, 0.22, "iron", 1, seg=8, r1=0.1, top=0)
    return p


def bloom_exotic(rng: random.Random) -> Prop:
    p = Prop()
    # A hydrogen reduction shaft of the coming age: a slim white tower ringed with lit feed pipes, ore going
    # in at the top and clean iron coming out at the foot, its hydrogen held in a sphere beside it.
    p.box(-0.42, 0.42, 0.0, 0.04, -0.42, 0.42, "plaster", 3, top=4)
    p.cyl_y(-0.1, 0.0, 0.16, 0.04, 1.12, "plaster", 4, seg=10)
    _frustum(p, (-0.1, 1.12, 0.0), (-0.1, 1.2, 0.0), 0.16, 0.08, "plaster", 3, seg=10, cap0=False)
    for y in (0.3, 0.52, 0.74):
        p.cyl_y(-0.1, 0.0, 0.19, y, y + 0.03, "blueprint", 4, seg=10)
    p.box(-0.16, -0.04, 0.04, 0.12, -0.36, -0.14, "ore_silver", 3)
    p.box(-0.14, -0.06, 0.12, 0.14, -0.34, -0.2, "ore_steel", 2)
    p.cyl_y(0.26, 0.2, 0.04, 0.04, 0.2, "ore_silver", 2, seg=6)
    _dome(p, 0.26, 0.2, 0.16, 0.2, 0.16, "plaster", 4, rings=3, seg=10)
    _frustum(p, (0.26, 0.2, 0.2), (0.26, 0.12, 0.2), 0.16, 0.0, "plaster", 3, seg=10, cap0=False)
    _frustum(p, (0.16, 0.3, 0.14), (0.04, 0.42, 0.02), 0.025, 0.025, "ore_silver", 3, seg=6)
    return p


def esmelt_information(rng: random.Random) -> Prop:
    p = Prop()
    # An electric arc furnace: a squat steel shell with water-cooled panels, a domed refractory roof pierced by
    # three graphite electrodes held on arms from a mast, the tapping spout at the front and the transformer
    # vault behind.
    p.box(-0.42, 0.42, 0.0, 0.04, -0.42, 0.42, "ore_steel", 1, top=2)
    p.cyl_y(-0.04, -0.06, 0.26, 0.04, 0.38, "ore_steel", 2, seg=12)
    for y in (0.14, 0.26):
        p.cyl_y(-0.04, -0.06, 0.267, y, y + 0.02, "copper", 2, seg=12)
    _dome(p, -0.04, -0.06, 0.28, 0.38, 0.1, "roof_tile", 2, rings=3, seg=12)
    for k in range(3):
        a = 2 * math.pi * k / 3 + 0.5
        x, z = -0.04 + 0.1 * math.cos(a), -0.06 + 0.1 * math.sin(a)
        p.cyl_y(x, z, 0.03, 0.44, 0.78, "iron", 0, seg=6)
        p.cyl_y(x, z, 0.035, 0.46, 0.48, "ore_gold", 4, seg=6)
        _rod(p, (x, 0.72, z), (0.3, 0.72 + 0.04 * k, 0.28), 0.02, "ore_steel", 3)
    p.box(0.27, 0.35, 0.04, 0.9, 0.25, 0.33, "ore_steel", 2, top=3)
    p.prism_z(-0.46, -0.3, [(-0.08, 0.16), (0.0, 0.16), (-0.01, 0.12), (-0.07, 0.12)], "ore_steel", [2, 1, 2, 1])
    p.box(-0.06, -0.02, 0.159, 0.161, -0.44, -0.32, "ore_gold", 4)
    p.box(-0.42, -0.14, 0.04, 0.4, 0.22, 0.42, "stone_wall", 3, top=4)
    for x in (-0.36, -0.28, -0.2):
        p.cyl_y(x, 0.32, 0.02, 0.4, 0.5, "plaster", 3, seg=6)
    return p


def esmelt_exotic(rng: random.Random) -> Prop:
    p = Prop()
    # A levitation smelter of the coming age: a ring of white coil housings on three legs holding a glowing
    # drop of molten metal in the air, nothing touching it, a catch basin below on a lit plinth.
    p.cyl_y(0.0, 0.0, 0.38, 0.0, 0.05, "plaster", 3, seg=14)
    p.cyl_y(0.0, 0.0, 0.35, 0.05, 0.07, "blueprint", 4, seg=14)
    p.cyl_y(0.0, 0.0, 0.18, 0.07, 0.16, "ore_silver", 2, seg=12, r1=0.22, top=1)
    for k in range(3):
        a = 2 * math.pi * k / 3 + 0.3
        x, z = 0.3 * math.cos(a), 0.3 * math.sin(a)
        _rod(p, (x, 0.05, z), (0.24 * math.cos(a), 0.76, 0.24 * math.sin(a)), 0.025, "plaster", 4)
    for k in range(8):
        a = 2 * math.pi * k / 8
        x, z = 0.24 * math.cos(a), 0.24 * math.sin(a)
        p.cyl_y(x, z, 0.07, 0.74, 0.86, "plaster", 4, seg=6)
        p.cyl_y(x, z, 0.072, 0.78, 0.81, "blueprint", 4, seg=6)
    _dome(p, 0.0, 0.0, 0.11, 0.42, 0.11, "ore_gold", 4, rings=3, seg=10)
    _frustum(p, (0.0, 0.42, 0.0), (0.0, 0.3, 0.0), 0.11, 0.0, "ore_gold", 4, seg=10, cap0=False)
    return p


def gen_information(rng: random.Random) -> Prop:
    p = Prop()
    # A containerised wood-chip generator set: a ribbed steel box on skids with its louvred end, a radiator
    # grille, a silenced exhaust stack with a rain cap, and a chip hopper and auger at the back.
    for z in (-0.3, 0.3):
        p.box(-0.42, 0.42, 0.0, 0.04, z - 0.04, z + 0.04, "iron", 0)
    p.box(-0.42, 0.42, 0.04, 0.5, -0.24, 0.24, "berry", 2, top=3)
    for k in range(9):
        x = -0.36 + k * 0.09
        for z in (-0.245, 0.24):
            p.box(x - 0.015, x + 0.015, 0.06, 0.48, z, z + 0.005, "berry", 3)
    p.box(-0.425, -0.42, 0.08, 0.46, -0.2, 0.2, "ore_steel", 2)
    for y in (0.14, 0.22, 0.3, 0.38):
        p.box(-0.43, -0.425, y, y + 0.02, -0.18, 0.18, "iron", 0)
    p.box(0.42, 0.425, 0.12, 0.42, -0.18, 0.18, "iron", 0)
    p.cyl_y(-0.2, 0.0, 0.045, 0.5, 0.92, "ore_silver", 2, seg=8)
    p.cyl_y(-0.2, 0.0, 0.07, 0.6, 0.76, "ore_silver", 3, seg=8)
    p.box(-0.26, -0.14, 0.92, 0.935, -0.06, 0.06, "ore_silver", 3)
    p.cyl_y(0.18, 0.34, 0.1, 0.24, 0.56, "ore_steel", 2, seg=8, r1=0.16)
    p.cyl_y(0.18, 0.34, 0.03, 0.04, 0.24, "ore_steel", 1, seg=6)
    p.cyl_y(0.18, 0.34, 0.14, 0.555, 0.56, "bark", 2, seg=8)
    p.box(0.1, 0.3, 0.2, 0.38, -0.25, -0.245, "plaster", 4)
    return p


def gen_exotic(rng: random.Random) -> Prop:
    p = Prop()
    # A turbine pod of the coming age: a white body rounded at the ends, a lit band, a glass panel over the
    # spinning core, a quiet vent on top and the feed running into the floor.
    p.box(-0.38, 0.38, 0.0, 0.04, -0.3, 0.3, "plaster", 3, top=4)
    p.cyl_x(-0.22, 0.22, 0.3, 0.0, 0.24, "plaster", 4, seg=12)
    for s in (-1, 1):
        _frustum(p, (0.22 * s, 0.3, 0.0), (0.36 * s, 0.3, 0.0), 0.24, 0.1, "plaster", 4, seg=12, cap0=False)
    p.box(-0.2, 0.2, 0.29, 0.33, -0.245, -0.235, "blueprint", 4)
    p.box(-0.12, 0.12, 0.36, 0.46, -0.21, -0.2, "glass", 4)
    p.box(-0.08, 0.08, 0.53, 0.58, -0.08, 0.08, "ore_silver", 3)
    for k in range(3):
        x = -0.05 + k * 0.05
        p.box(x - 0.012, x + 0.012, 0.58, 0.585, -0.07, 0.07, "iron", 0)
    for x in (-0.2, 0.2):
        p.box(x - 0.05, x + 0.05, 0.04, 0.1, -0.16, 0.16, "plaster", 3)
    return p


def conduit_information(rng: random.Random) -> Prop:
    p = Prop()
    # A ground-level cable tray cross: galvanised ladder trays running to each edge of the cell, grey
    # sheathed cables laid in them, and a junction box at the crossing.
    for axis in ("x", "z"):
        for s in (-1, 1):
            if axis == "x":
                p.box(0.08 * s if s > 0 else -0.5, 0.5 if s > 0 else -0.08, 0.0, 0.04, -0.07, -0.06, "ore_silver", 3)
                p.box(0.08 * s if s > 0 else -0.5, 0.5 if s > 0 else -0.08, 0.0, 0.04, 0.06, 0.07, "ore_silver", 3)
                p.box(0.08 * s if s > 0 else -0.5, 0.5 if s > 0 else -0.08, 0.02, 0.045, -0.05, 0.05, "ore_steel", 2)
                for k in range(3):
                    x = s * (0.16 + k * 0.12)
                    p.box(x - 0.01, x + 0.01, 0.0, 0.012, -0.06, 0.06, "ore_silver", 2)
            else:
                z0, z1 = (0.08, 0.5) if s > 0 else (-0.5, -0.08)
                p.box(-0.07, -0.06, 0.0, 0.04, z0, z1, "ore_silver", 3)
                p.box(0.06, 0.07, 0.0, 0.04, z0, z1, "ore_silver", 3)
                p.box(-0.05, 0.05, 0.02, 0.045, z0, z1, "ore_steel", 2)
    p.box(-0.1, 0.1, 0.0, 0.12, -0.1, 0.1, "plaster", 3, top=4)
    p.box(-0.03, 0.03, 0.12, 0.125, -0.03, 0.03, "berry", 4)
    return p


def conduit_exotic(rng: random.Random) -> Prop:
    p = Prop()
    # Power lines of the coming age: low white channels set flush with the ground, a lit seam down each one,
    # meeting at a round hub with a lit ring.
    for x0, x1, z0, z1 in ((-0.5, -0.06, -0.04, 0.04), (0.06, 0.5, -0.04, 0.04), (-0.04, 0.04, -0.5, -0.06), (-0.04, 0.04, 0.06, 0.5)):
        p.box(x0, x1, 0.0, 0.025, z0, z1, "plaster", 4)
        if x1 - x0 > z1 - z0:
            p.box(x0, x1, 0.025, 0.03, -0.012, 0.012, "blueprint", 4)
        else:
            p.box(-0.012, 0.012, 0.025, 0.03, z0, z1, "blueprint", 4)
    p.cyl_y(0.0, 0.0, 0.1, 0.0, 0.05, "plaster", 4, seg=12)
    p.cyl_y(0.0, 0.0, 0.07, 0.05, 0.06, "blueprint", 4, seg=12)
    return p



# ---------------------------------------------------------------- batch 8: the iron stove and the irrigation channel
#
# IronStove (core heat lane, gated on CokeSmelting, Industrial): the shipped model is the Industrial look, a
# black cast-iron kitchen range on a brick hearth with nickel trim, a firebox and an oven door, hob lids, a
# kettle and a pipe up the back (the household range that spread once cast iron was cheap). Information: an
# enamelled wood stove (cream, red, green or blue by household) with a tall glass door, a log niche under it
# and a stainless twin-wall flue. Exotic: a soapstone mass heater, stone courses with a glowing slot, a
# pellet hopper and a thin flue. Each is kept apart from the Campfire looks of the same ages (the pot-belly
# stove, the black steel box, the white heat column) by its shape and colour.
# IrrigationChannel (Agrarian): one cell of ditch with water. A channel has no direction in the core (it is
# spawned unturned and joins any neighbour), so every look is square: water over the whole cell, low lips on
# the four edges and the age shown at the corners: spoil banks and reeds (farming), mud-brick piers (Bronze,
# after Mesopotamian canals), dressed stone (Classical), stakes and wattle hurdles (Medieval), engineering
# brick with a coping (Industrial), precast concrete with a gauge post on some cells (Information), white
# nodes with lit strips (Exotic). The ground sits at y = 0, so the water is a thin sheet and the banks stand
# up from it, as a ditch's spoil does.


def ironstove_industrial(rng: random.Random) -> Prop:
    p = Prop()
    # Brick hearth, legs, the black range body and its back panel with a warming shelf.
    p.box(-0.46, 0.46, 0.0, 0.05, -0.4, 0.36, "roof_tile", 2, top=3)
    for x in (-0.32, 0.32):
        for z in (-0.18, 0.22):
            p.box(x - 0.03, x + 0.03, 0.05, 0.16, z - 0.03, z + 0.03, "iron", 0)
    p.box(-0.37, 0.37, 0.16, 0.62, -0.22, 0.26, "iron", 1, top=0, front=1)
    p.box(-0.38, 0.38, 0.6, 0.63, -0.235, 0.27, "iron", 0, top=0)
    p.box(-0.38, 0.38, 0.6, 0.63, -0.245, -0.235, "ore_silver", 3)
    p.box(-0.37, 0.37, 0.63, 0.92, 0.22, 0.27, "iron", 1)
    p.box(-0.37, 0.37, 0.88, 0.91, 0.1, 0.22, "iron", 0, top=1)
    # Firebox door with its glowing draught slot, ash door, oven door with a nickel latch.
    p.box(-0.33, -0.05, 0.32, 0.56, -0.235, -0.22, "iron", 0)
    p.box(-0.26, -0.12, 0.35, 0.385, -0.24, -0.235, "ore_gold", 4)
    p.box(-0.3, -0.08, 0.19, 0.28, -0.235, -0.22, "iron", 0)
    p.box(0.01, 0.33, 0.2, 0.56, -0.235, -0.22, "iron", 0)
    p.box(0.25, 0.3, 0.36, 0.4, -0.25, -0.235, "ore_silver", 3)
    p.cyl_x(-0.36, 0.36, 0.48, -0.29, 0.012, "ore_silver", 3, seg=4)
    for x in (-0.3, 0.3):
        p.box(x - 0.012, x + 0.012, 0.46, 0.5, -0.29, -0.235, "ore_silver", 3)
    # Hob lids, a kettle on one, and the stovepipe up from the back with a damper collar.
    for x in (-0.2, 0.12):
        p.cyl_y(x, -0.02, 0.09, 0.63, 0.64, "iron", 0, seg=8)
    kx = rng.choice([-0.2, 0.12])
    p.cyl_y(kx, -0.02, 0.085, 0.64, 0.76, "copper", 2, seg=8, r1=0.07)
    p.cyl_y(kx, -0.02, 0.03, 0.76, 0.8, "copper", 3, seg=6)
    p.cyl_z(-0.02 - 0.15, -0.02 - 0.07, kx, 0.72, 0.015, "copper", 2, seg=4)
    p.cyl_y(0.24, 0.17, 0.06, 0.92, 1.62, "iron", 0, seg=8)
    p.cyl_y(0.24, 0.17, 0.072, 1.2, 1.24, "iron", 1, seg=8)
    if rng.random() < 0.6:
        # A coal scuttle at the hearth's front corner.
        p.cyl_y(-0.38, -0.32, 0.06, 0.05, 0.17, "iron", 1, seg=6, r1=0.07, top=0)
        p.cyl_y(-0.38, -0.32, 0.055, 0.17, 0.18, "iron", 0, seg=6)
    return p


_ENAMEL = [("plaster", 4), ("berry", 2), ("leaf", 1), ("tunic", 2)]


def ironstove_information(rng: random.Random) -> Prop:
    p = Prop()
    enamel, shade = _ENAMEL[rng.randrange(len(_ENAMEL))]
    # A slate hearth plate, a short plinth with a log niche, the enamelled body and its black top plate.
    p.box(-0.42, 0.42, 0.0, 0.03, -0.42, 0.34, "stone_wall", 0, top=1)
    p.box(-0.25, 0.25, 0.03, 0.06, -0.18, 0.22, "iron", 0)
    p.box(-0.25, 0.25, 0.06, 0.2, -0.18, 0.22, enamel, shade)
    p.box(-0.2, 0.2, 0.08, 0.18, -0.185, -0.17, "iron", 0)
    for k in range(3):
        p.cyl_x(-0.17, 0.17, 0.105 + (k % 2) * 0.03, -0.16 + k * 0.035, 0.022, "wood_pale", 2, seg=5)
    p.box(-0.26, 0.26, 0.2, 0.76, -0.19, 0.23, enamel, shade, top=shade, front=shade)
    p.box(-0.27, 0.27, 0.76, 0.8, -0.2, 0.24, "iron", 0, top=1)
    # The tall glass door: a black frame, dark glass and the fire low behind it.
    p.box(-0.19, 0.19, 0.26, 0.7, -0.2, -0.19, "iron", 0)
    p.box(-0.15, 0.15, 0.3, 0.66, -0.205, -0.2, "glass", 0)
    p.box(-0.12, 0.12, 0.31, 0.37, -0.21, -0.205, "ore_gold", 4)
    for k in range(2):
        x = -0.05 + k * 0.1
        p.box(x - 0.03, x + 0.03, 0.37, 0.43 + rng.uniform(0.0, 0.07), -0.21, -0.205, rng.choice(["ore_gold", "copper"]), 4)
    p.box(0.2, 0.225, 0.4, 0.58, -0.215, -0.2, "ore_silver", 3)
    # A stainless twin-wall flue straight up, with a collar where it meets the top.
    p.cyl_y(0.0, 0.04, 0.085, 0.8, 0.86, "iron", 0, seg=8)
    p.cyl_y(0.0, 0.04, 0.07, 0.86, 1.62, "ore_silver", 3, seg=8)
    p.cyl_y(0.0, 0.04, 0.08, 1.3, 1.33, "ore_silver", 2, seg=8)
    return p


def ironstove_exotic(rng: random.Random) -> Prop:
    p = Prop()
    # A soapstone mass heater: a lit plinth, stone courses that hold the heat, a glowing slot behind a white
    # frame, a pellet hopper on the side and a thin flue.
    p.box(-0.34, 0.34, 0.0, 0.08, -0.3, 0.3, "plaster", 4, top=4)
    p.box(-0.3, 0.3, 0.08, 0.1, -0.26, 0.26, "blueprint", 4)
    p.box(-0.26, 0.26, 0.1, 1.06, -0.22, 0.22, "granite", 1, top=2, front=1)
    for y in (0.3, 0.52, 0.74, 0.94):
        p.box(-0.265, 0.265, y, y + 0.02, -0.225, 0.225, "granite", 3)
    p.box(-0.17, 0.17, 0.36, 0.5, -0.23, -0.22, "plaster", 4)
    p.box(-0.13, 0.13, 0.39, 0.47, -0.235, -0.23, "ore_gold", 4)
    p.box(0.26, 0.38, 0.1, 0.62, -0.1, 0.12, "plaster", 4, top=3)
    p.box(0.27, 0.37, 0.62, 0.66, -0.09, 0.11, "iron", 0)
    p.box(0.38, 0.385, 0.3, 0.5, -0.02, 0.04, "blueprint", 4)
    p.cyl_y(0.0, 0.08, 0.045, 1.06, 1.58, "ore_silver", 3, seg=6)
    p.cyl_y(0.0, 0.08, 0.055, 1.58, 1.6, "ore_silver", 2, seg=6)
    return p


def ironstove_frame(rng: random.Random) -> Prop:
    p = Prop()
    # Being set up: the brick hearth laid, the legs and bottom plate bolted, two side plates up, and the pipe
    # lengths lying on the floor.
    p.box(-0.46, 0.46, 0.0, 0.05, -0.4, 0.36, "roof_tile", 2, top=3)
    for x in (-0.32, 0.32):
        for z in (-0.18, 0.22):
            p.box(x - 0.03, x + 0.03, 0.05, 0.16, z - 0.03, z + 0.03, "iron", 0)
    p.box(-0.37, 0.37, 0.16, 0.19, -0.22, 0.26, "iron", 1)
    p.box(-0.37, -0.34, 0.19, 0.62, -0.22, 0.26, "iron", 1)
    p.box(-0.37, 0.37, 0.19, 0.62, 0.23, 0.26, "iron", 1)
    for k in range(2):
        p.cyl_x(-0.1 + k * 0.08, 0.34 + k * 0.08, 0.11, -0.36 + k * 0.03, 0.06, "iron", 0, seg=8)
    return p


# -- irrigation channel
#
# A channel has no direction in the core (it is spawned unturned and joins any neighbour), so every look is
# square: water over the whole cell and the age shown by what stands at its four corners. A run of cells is
# one unbroken band of water with its banks marked at every cell, and a bend or a fork joins up the same way.


def _channel_water(p, shade=3):
    p.box(-0.5, 0.5, 0.0, 0.016, -0.5, 0.5, "glass", shade, top=shade + 1)


_CORNERS = [(-1, -1), (1, -1), (1, 1), (-1, 1)]


def _corner_l(p, sx, sz, arm, w, y0, y1, swatch, shade, top=None):
    """An L of two short walls hugging a cell corner, one arm along each edge."""
    x, z = sx * 0.5, sz * 0.5
    p.box(min(x, x - sx * arm), max(x, x - sx * arm), y0, y1, min(z, z - sz * w), max(z, z - sz * w), swatch, shade, top=top)
    p.box(min(x, x - sx * w), max(x, x - sx * w), y0, y1, min(z - sz * w, z - sz * arm), max(z - sz * w, z - sz * arm), swatch, shade, top=top)


def _corner_box(p, sx, sz, size, y0, y1, swatch, shade, top=None):
    x0, x1 = sorted((sx * 0.5, sx * (0.5 - size)))
    z0, z1 = sorted((sz * 0.5, sz * (0.5 - size)))
    p.box(x0, x1, y0, y1, z0, z1, swatch, shade, top=top)


def _reeds(p, rng, x, z, n=5):
    for _ in range(n):
        rx, rz = x + _jitter(rng, 0.05), z + _jitter(rng, 0.05)
        p.box(rx - 0.008, rx + 0.008, 0.02, 0.2 + rng.uniform(0.0, 0.1), rz - 0.008, rz + 0.008, rng.choice(["leaf", "leaf_dry"]), 2)


def channel_farming(rng: random.Random) -> Prop:
    p = Prop()
    # An earth ditch: the dug spoil heaped and grassed at the corners, reeds standing in the water at two.
    _channel_water(p, 2)
    for sx, sz in _CORNERS:
        p.rock(rng, sx * 0.43, 0.0, sz * 0.43, 0.16, 0.07, 0.16, "soil", 2)
        p.rock(rng, sx * 0.45, 0.05, sz * 0.45, 0.1, 0.03, 0.1, "moss", 2)
    for sx, sz in rng.sample(_CORNERS, 2):
        _reeds(p, rng, sx * 0.32, sz * 0.32)
    return p


def channel_bronze(rng: random.Random) -> Prop:
    p = Prop()
    # A canal faced with mud brick: two brick courses at each corner, a tied bundle of reeds at one.
    _channel_water(p)
    for sx, sz in _CORNERS:
        _corner_l(p, sx, sz, 0.2, 0.07, 0.0, 0.045, "daub", 1)
        _corner_l(p, sx, sz, 0.14, 0.07, 0.045, 0.09, "daub", 2, top=3)
    sx, sz = rng.choice(_CORNERS)
    p.cyl_y(sx * 0.36, sz * 0.36, 0.03, 0.0, 0.26, "thatch", 2, seg=5, r1=0.022)
    p.cyl_y(sx * 0.36, sz * 0.36, 0.033, 0.15, 0.17, "wattle", 1, seg=5)
    return p


def channel_classical(rng: random.Random) -> Prop:
    p = Prop()
    # Dressed stone: a squared limestone block with a drafted top at each corner.
    _channel_water(p)
    for sx, sz in _CORNERS:
        _corner_box(p, sx, sz, 0.16, 0.0, 0.09, "limestone", 2, top=3)
        _corner_box(p, sx, sz, 0.13, 0.09, 0.1, "limestone", 3)
    return p


def channel_medieval(rng: random.Random) -> Prop:
    p = Prop()
    # A leat held by wattle hurdles round each corner and a driven stake.
    _channel_water(p)
    for sx, sz in _CORNERS:
        _corner_l(p, sx, sz, 0.26, 0.035, 0.0, 0.08, "wattle", 1, top=2)
        p.cyl_y(sx * 0.45, sz * 0.45, 0.025, 0.0, 0.15 + _jitter(rng, 0.02), "timber_dark", 2, seg=5)
    return p


def channel_industrial(rng: random.Random) -> Prop:
    p = Prop()
    # Engineering brick with a blue-grey coping, an iron mooring ring at one corner.
    _channel_water(p)
    for sx, sz in _CORNERS:
        _corner_l(p, sx, sz, 0.24, 0.07, 0.0, 0.07, "roof_tile", 1)
        _corner_l(p, sx, sz, 0.26, 0.08, 0.07, 0.09, "stone_wall", 2, top=3)
    sx, sz = rng.choice(_CORNERS)
    p.cyl_y(sx * 0.46, sz * 0.4, 0.02, 0.09, 0.12, "iron", 0, seg=5)
    return p


def channel_modern(rng: random.Random) -> Prop:
    p = Prop()
    # Precast concrete corner units, and on some cells a steel gauge post with red marks.
    _channel_water(p)
    for sx, sz in _CORNERS:
        _corner_l(p, sx, sz, 0.2, 0.06, 0.0, 0.07, "limestone", 3, top=4)
    if rng.random() < 0.5:
        sx, sz = rng.choice(_CORNERS)
        x, z = sx * 0.46, sz * 0.46
        p.box(x - 0.015, x + 0.015, 0.07, 0.36, z - 0.015, z + 0.015, "ore_silver", 3)
        for y in (0.14, 0.22, 0.3):
            p.box(x - 0.02, x + 0.02, y, y + 0.02, z - 0.02, z + 0.02, "berry", 2)
    return p


def channel_exotic(rng: random.Random) -> Prop:
    p = Prop()
    # White corner nodes, each ringed with light.
    _channel_water(p, 4)
    for sx, sz in _CORNERS:
        p.cyl_y(sx * 0.44, sz * 0.44, 0.06, 0.0, 0.07, "plaster", 4, seg=8, top=4)
        p.cyl_y(sx * 0.44, sz * 0.44, 0.065, 0.03, 0.04, "blueprint", 4, seg=8)
        p.cyl_y(sx * 0.44, sz * 0.44, 0.025, 0.07, 0.075, "blueprint", 4, seg=8)
    return p


def channel_frame(rng: random.Random) -> Prop:
    p = Prop()
    # Being dug: the bare cut, spoil heaped on two sides, a spade stuck in the spoil and a basket.
    p.box(-0.46, 0.46, 0.0, 0.01, -0.46, 0.46, "soil", 1)
    for sx in (-1, 1):
        p.rock(rng, sx * 0.4, 0.0, _jitter(rng, 0.08), 0.18, 0.12 + _jitter(rng, 0.02), 0.7, "soil", 2)
    sx = rng.choice([-1, 1])
    p.box(sx * 0.4 - 0.012, sx * 0.4 + 0.012, 0.1, 0.5, -0.012, 0.012, "plank", 2)
    p.box(sx * 0.4 - 0.05, sx * 0.4 + 0.05, 0.03, 0.14, -0.006, 0.006, "iron", 1)
    p.cyl_y(-sx * 0.12, -0.25, 0.09, 0.01, 0.12, "wattle", 2, seg=7, r1=0.11, top=1)
    p.cyl_y(-sx * 0.12, -0.25, 0.08, 0.1, 0.11, "soil", 2, seg=7)
    return p


FAMILIES = {
    "IronStove": ironstove_industrial,
    "IronStove_Information": ironstove_information,
    "IronStove_Exotic": ironstove_exotic,
    "Frame_IronStove": ironstove_frame,
    "Blueprint_IronStove": blueprint_outline(0.92, 0.76, 1.62),
    "IrrigationChannel": channel_farming,
    "IrrigationChannel_Bronze": channel_bronze,
    "IrrigationChannel_Classical": channel_classical,
    "IrrigationChannel_Medieval": channel_medieval,
    "IrrigationChannel_Industrial": channel_industrial,
    "IrrigationChannel_Information": channel_modern,
    "IrrigationChannel_Exotic": channel_exotic,
    "Frame_IrrigationChannel": channel_frame,
    "Blueprint_IrrigationChannel": blueprint_outline(0.96, 0.96, 0.12),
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
    "Campfire_Agrarian": campfire_farming,
    "Campfire_Bronze": campfire_bronze,
    "Campfire_Classical": campfire_classical,
    "Campfire_Medieval": campfire_medieval,
    "Campfire_Industrial": campfire_industrial,
    "Campfire_Information": campfire_modern,
    "Campfire_Exotic": campfire_exotic,
    "Sculpture_SticksAndStones": sculpture_stone_age,
    "Sculpture_Agrarian": sculpture_farming,
    "Sculpture_Bronze": sculpture_bronze,
    "Sculpture_Classical": sculpture_classical,
    "Sculpture_Medieval": sculpture_medieval,
    "Sculpture_Industrial": sculpture_industrial,
    "Sculpture_Information": sculpture_modern,
    "Sculpture_Exotic": sculpture_exotic,
    "StorageHut_SticksAndStones": hut_stone_age,
    "StorageHut_Agrarian": hut_farming,
    "StorageHut_Bronze": hut_bronze,
    "StorageHut_Classical": hut_classical,
    "StorageHut_Industrial": hut_industrial,
    "StorageHut_Information": hut_modern,
    "StorageHut_Exotic": hut_exotic,
    "TrapSpike_Classical": trap_lilia,
    "TrapSpike_Medieval": trap_caltrops,
    "TrapSpike_Industrial": trap_barbed_wire,
    "TrapSpike_Information": trap_razor_wire,
    "TrapSpike_Exotic": trap_spike_plate,
    "PassiveCooler_Classical": cooler_malqaf,
    "PassiveCooler_Medieval": cooler_badgir,
    "PassiveCooler_Industrial": cooler_icebox,
    "PassiveCooler_Information": cooler_honeycomb,
    "PassiveCooler_Exotic": cooler_radiative,
    "Heater_Industrial": heater_bowl_fire,
    "Heater_Exotic": heater_panel,
    "Cooler_Industrial": aircooler_console,
    "Cooler_Exotic": aircooler_frost,
    "Battery_Industrial": battery_jars,
    "Battery_Exotic": battery_capsule,
    "WindTurbine_Exotic": windturbine_helical,
    "Turret_Mini_Exotic": turret_dome,
    "TrapIED_Medieval": ied_fougasse,
    "TrapIED_Industrial": ied_shell,
    "TrapIED_Exotic": ied_smart,
    "TrapIEDIncendiary_Medieval": ied_naphtha,
    "TrapIEDIncendiary_Industrial": ied_flame_fougasse,
    "TrapIEDIncendiary_Exotic": ied_incendiary_smart,
    "SmeltingFurnace_Classical": smelt_classical,
    "SmeltingFurnace_Medieval": smelt_medieval,
    "SmeltingFurnace_Industrial": smelt_industrial,
    "SmeltingFurnace_Information": smelt_information,
    "SmeltingFurnace_Exotic": smelt_exotic,
    "Bloomery_Medieval": bloom_medieval,
    "Bloomery_Industrial": bloom_industrial,
    "Bloomery_Information": bloom_information,
    "Bloomery_Exotic": bloom_exotic,
    "ElectricSmelter_Information": esmelt_information,
    "ElectricSmelter_Exotic": esmelt_exotic,
    "WoodFiredGenerator_Information": gen_information,
    "WoodFiredGenerator_Exotic": gen_exotic,
    "PowerConduit_Information": conduit_information,
    "PowerConduit_Exotic": conduit_exotic,
}
