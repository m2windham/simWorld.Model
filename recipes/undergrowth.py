"""Wild undergrowth by the ground it grows on (`WildPlant`, `WildPlant_<Ground>`).

The core's `WildPlant` is "undergrowth and scrub, as thick as the local biome allows", scattered over every fertile
cell of a map and regrown as it is cleared, so it is the commonest thing on screen. It shipped as one look, three
green balls on a stick, the same on desert sand as in a marsh. Real undergrowth is set by its ground first: dry
sand carries sparse grey scrub, bunchgrass and pads; stony gravel a low heath of heather, tussock and creeping
juniper; ordinary soil the bramble, grass and saplings of a field edge; rich soil ferns and broad-leaved herbs; wet
marsh reeds, cattails and sedge. The Host picks the family from the ground under the plant (simWorld.Host
Assets/Scripts/GroundLooks.cs) and grows it by scaling, so these are full-grown.

Each family's four variants are four kinds of growth for that ground, not four seeds of one, so a patch of scrub
mixes them as a real one does. Budget: the Host's WildPlant class, 600 visual plus collision; these stay well under,
since a map carries thousands.
"""

from __future__ import annotations

import math
import random

from recipes.trees import Tree, blob, leaf_plate, limb


def _j(rng, span):
    return rng.uniform(-span, span)


def blade(p: Tree, rng, x, z, h, w, ang, lean, swatch, shade=2):
    """One grass blade or reed: a thin three-sided spike from a small triangle on the ground to a point leaning
    `lean` outward along `ang`."""
    # Drawn wider than a real blade: at the god view's distance a true-to-life blade is thinner than a pixel.
    w *= 1.8
    base = [p.v(x + w * math.cos(ang + k * 2.094), 0.0, z + w * math.sin(ang + k * 2.094)) for k in range(3)]
    tip = p.v(x + lean * math.cos(ang), h, z + lean * math.sin(ang))
    for k in range(3):
        p.face([base[k], base[(k + 1) % 3], tip], swatch, max(0, min(4, shade + rng.choice((-1, 0, 0, 1)))))


def tuft(p: Tree, rng, x, z, n, h, w=0.012, spread=0.05, lean=0.08, swatches=(("leaf", 2),)):
    """A clump of n blades round (x, z), leaning out from the middle."""
    a0 = rng.uniform(0, 2 * math.pi)
    for i in range(n):
        a = a0 + 2 * math.pi * i / n + _j(rng, 0.4)
        r = spread * rng.uniform(0.2, 1.0)
        sw, sh = swatches[rng.randrange(len(swatches))]
        blade(p, rng, x + r * math.cos(a), z + r * math.sin(a), h * rng.uniform(0.7, 1.1), w, a, lean * rng.uniform(0.5, 1.2), sw, sh)


def _spots(rng, n, r):
    a0 = rng.uniform(0, 2 * math.pi)
    return [(r * rng.uniform(0.4, 1.0) * math.cos(a0 + 2 * math.pi * i / n + _j(rng, 0.5)),
             r * rng.uniform(0.4, 1.0) * math.sin(a0 + 2 * math.pi * i / n + _j(rng, 0.5))) for i in range(n)]


def _make(kinds):
    def make(rng: random.Random, variant: int) -> Tree:
        p = Tree()
        kinds[variant](p, rng)
        return p

    make.per_variant = True
    return make


# ---- ordinary soil: a field edge -------------------------------------------------------------------------


def soil_bramble(p, rng):
    # A bramble or hawthorn clump: a few rough leaf masses over a short stem, grass at its foot.
    for x, z in _spots(rng, 3, 0.12):
        blob(p, rng, x, 0.16 + rng.uniform(0.0, 0.08), z, 0.14, 0.12, 0.14, "leaf", rng.choice((1, 2)), sub=1, rough=0.2)
    if rng.random() < 0.6:
        for x, z in _spots(rng, 4, 0.13):
            blob(p, rng, x, 0.28 + rng.uniform(0.0, 0.05), z, 0.018, 0.018, 0.018, "berry", 1, sub=0, light=False)
    for x, z in _spots(rng, 2, 0.28):
        tuft(p, rng, x, z, 6, 0.16)


def soil_meadow(p, rng):
    # Long grass with flowering herbs standing out of it: white umbels and yellow heads on thin stalks.
    for x, z in _spots(rng, 4, 0.22):
        tuft(p, rng, x, z, 7, 0.22, swatches=(("leaf", 2), ("leaf", 3), ("leaf_dry", 3)))
    for x, z in _spots(rng, 4, 0.2):
        h = rng.uniform(0.26, 0.36)
        limb(p, (x, 0.0, z), (x + _j(rng, 0.03), h, z + _j(rng, 0.03)), 0.008, 0.006, "leaf", 2, seg=3)
        sw = rng.choice((("plaster", 4), ("ore_gold", 3)))
        blob(p, rng, x, h, z, 0.035, 0.018, 0.035, sw[0], sw[1], sub=0, light=False)


def soil_sapling(p, rng):
    # A young tree come up in the grass: a thin stem and two small crowns.
    h = rng.uniform(0.42, 0.5)
    limb(p, (0.0, 0.0, 0.0), (_j(rng, 0.03), h, _j(rng, 0.03)), 0.018, 0.01, "bark", 2, seg=4)
    blob(p, rng, 0.0, h, 0.0, 0.1, 0.09, 0.1, "leaf", 2, sub=1)
    blob(p, rng, 0.05, h - 0.1, -0.03, 0.07, 0.06, 0.07, "leaf", 3, sub=0)
    for x, z in _spots(rng, 3, 0.2):
        tuft(p, rng, x, z, 5, 0.14)


def soil_bush(p, rng):
    # A low spreading bush, wider than it is tall, with a tuft either side.
    blob(p, rng, 0.0, 0.1, 0.0, 0.24, 0.11, 0.2, "leaf", 2, sub=1, rough=0.18)
    blob(p, rng, 0.08, 0.17, 0.05, 0.12, 0.07, 0.11, "leaf", 3, sub=0)
    for x, z in _spots(rng, 2, 0.3):
        tuft(p, rng, x, z, 6, 0.15, swatches=(("leaf", 2), ("leaf_dry", 3)))


# ---- rich soil: woodland floor -------------------------------------------------------------------------


def _fern(p, rng, x, z, n, length):
    a0 = rng.uniform(0, 2 * math.pi)
    for i in range(n):
        a = a0 + 2 * math.pi * i / n + _j(rng, 0.25)
        leaf_plate(p, (x, 0.1, z), a, length * rng.uniform(0.8, 1.1), 0.06, -0.12 + 0.2 * rng.random(),
                   "leaf", rng.choice((1, 2)), thick=0.008, segs=3)


def rich_ferns(p, rng):
    # A bracken clump: fronds rising from the middle and arching out.
    _fern(p, rng, 0.0, 0.0, 8, 0.34)


def rich_dock(p, rng):
    # Broad-leaved herbs, dock and burdock, low and spreading, with a seed stalk.
    a0 = rng.uniform(0, 2 * math.pi)
    for i in range(6):
        a = a0 + i * 1.047 + _j(rng, 0.2)
        leaf_plate(p, (0.0, 0.02, 0.0), a, rng.uniform(0.22, 0.28), 0.085, 0.04, "leaf", 1, thick=0.01, segs=2)
    limb(p, (0.0, 0.0, 0.0), (_j(rng, 0.04), 0.4, _j(rng, 0.04)), 0.012, 0.008, "headgear", 2, seg=3)
    blob(p, rng, 0.0, 0.4, 0.0, 0.03, 0.06, 0.03, "headgear", 2, sub=0, light=False)


def rich_thicket(p, rng):
    # A dense thicket, darker and taller than a field-edge bush.
    for x, z in _spots(rng, 3, 0.1):
        blob(p, rng, x, 0.2 + rng.uniform(0.0, 0.1), z, 0.17, 0.16, 0.17, "leaf", rng.choice((0, 1)), sub=1, rough=0.2)


def rich_mix(p, rng):
    # Ferns at the foot of a small leafy shrub.
    blob(p, rng, 0.06, 0.16, 0.04, 0.13, 0.13, 0.13, "leaf", 1, sub=1)
    _fern(p, rng, -0.12, -0.08, 5, 0.24)


# ---- sand: dry scrub -----------------------------------------------------------------------------------


def sand_saltbush(p, rng):
    # Saltbush: small grey-green clumps, sparse, with bare sand showing between them.
    for x, z in _spots(rng, 3, 0.16):
        blob(p, rng, x, 0.07, z, 0.1, 0.07, 0.1, "moss", rng.choice((2, 3)), sub=0, rough=0.25)


def sand_bunchgrass(p, rng):
    # Bunchgrass: a dense, pale tussock, tall and fine, drying from the tips.
    tuft(p, rng, 0.0, 0.0, 14, 0.3, w=0.01, spread=0.07, lean=0.12, swatches=(("leaf_dry", 2), ("leaf_dry", 3), ("thatch", 3)))


def sand_creosote(p, rng):
    # A creosote or tamarisk shrub: dark twigs fanning up from the ground, small leaves at their tips.
    a0 = rng.uniform(0, 2 * math.pi)
    for i in range(6):
        a = a0 + i * 1.047 + _j(rng, 0.3)
        r = rng.uniform(0.1, 0.2)
        tip = (r * math.cos(a), rng.uniform(0.26, 0.38), r * math.sin(a))
        limb(p, (0.0, 0.0, 0.0), tip, 0.01, 0.005, "bark", 1, seg=3)
        blob(p, rng, tip[0], tip[1], tip[2], 0.04, 0.03, 0.04, "moss", 2, sub=0, light=False)


def sand_pads(p, rng):
    # A prickly pear: flat oval pads stood on one another, and a dry tuft beside it.
    pads = [(0.0, 0.1, 0.0, 0.0), (0.06, 0.24, 0.0, 0.5), (-0.06, 0.22, 0.02, -0.6), (0.02, 0.35, 0.01, 0.2)]
    for x, y, z, tilt in pads[: rng.randint(3, 4)]:
        b = len(p.verts)
        blob(p, rng, x, y, z, 0.075, 0.1, 0.025, "leaf", 2, sub=0, rough=0.08)
        for k in range(b, len(p.verts)):
            vx, vy, vz = p.verts[k]
            dx, dy = vx - x, vy - y
            p.verts[k] = (x + dx * math.cos(tilt) - dy * math.sin(tilt), y + dx * math.sin(tilt) + dy * math.cos(tilt), vz)
    tuft(p, rng, 0.18, 0.12, 7, 0.16, swatches=(("leaf_dry", 3),))


# ---- gravel: heath -------------------------------------------------------------------------------------


def gravel_heather(p, rng):
    # Heather: low cushions with their purple flowering tops.
    for x, z in _spots(rng, 3, 0.15):
        blob(p, rng, x, 0.04, z, 0.12, 0.07, 0.12, "moss", 1, sub=0, rough=0.2)
        blob(p, rng, x, 0.09, z, 0.08, 0.03, 0.08, "cloth", 3, sub=0, light=False)


def gravel_tussock(p, rng):
    # A tussock of wiry grass over a mossy hummock.
    blob(p, rng, 0.0, 0.0, 0.0, 0.14, 0.05, 0.14, "moss", 2, sub=0)
    tuft(p, rng, 0.0, 0.0, 10, 0.2, w=0.01, spread=0.08, lean=0.1, swatches=(("leaf_dry", 2), ("moss", 3)))


def gravel_juniper(p, rng):
    # A creeping juniper: dark, flat, hugging the stones.
    for x, z in _spots(rng, 3, 0.14):
        blob(p, rng, x, 0.03, z, 0.16, 0.06, 0.12, "leaf", 0, sub=0, rough=0.22)


def gravel_stones(p, rng):
    # Lichened stones with a little grass between.
    for x, z in _spots(rng, 2, 0.15):
        p.rock(rng, x, 0.0, z, 0.14, 0.08, 0.12, "granite", 2)
        p.box(x - 0.04, x + 0.03, 0.06, 0.083, z - 0.03, z + 0.04, "moss", 3)
    tuft(p, rng, 0.0, 0.0, 6, 0.14, swatches=(("leaf_dry", 3),))


# ---- marsh: reeds and sedge ----------------------------------------------------------------------------


def marsh_reeds(p, rng):
    # A reed bed: tall, close blades.
    tuft(p, rng, 0.0, 0.0, 16, 0.6, w=0.012, spread=0.14, lean=0.06, swatches=(("leaf", 2), ("leaf", 3), ("leaf_dry", 3)))


def marsh_cattails(p, rng):
    # Cattails: stems with their brown heads, among flat leaves.
    for x, z in _spots(rng, 5, 0.12):
        h = rng.uniform(0.44, 0.56)
        limb(p, (x, 0.0, z), (x, h, z), 0.008, 0.007, "leaf", 2, seg=3)
        p.cyl_y(x, z, 0.022, h - 0.12, h - 0.02, "headgear", 1, seg=5)
    tuft(p, rng, 0.0, 0.0, 8, 0.42, w=0.014, spread=0.12, lean=0.12)


def marsh_sedge(p, rng):
    # A sedge tussock, arching out low.
    tuft(p, rng, 0.0, 0.0, 14, 0.3, w=0.012, spread=0.05, lean=0.2, swatches=(("leaf", 1), ("leaf", 2), ("moss", 2)))


def marsh_rushes(p, rng):
    # Rushes, green and browning, in two clumps.
    for x, z in _spots(rng, 2, 0.14):
        tuft(p, rng, x, z, 9, 0.4, w=0.009, spread=0.05, lean=0.06, swatches=(("leaf", 2), ("leaf_dry", 2)))


FAMILIES = {
    "WildPlant": _make((soil_bramble, soil_meadow, soil_sapling, soil_bush)),
    "WildPlant_Rich": _make((rich_ferns, rich_dock, rich_thicket, rich_mix)),
    "WildPlant_Sand": _make((sand_saltbush, sand_bunchgrass, sand_creosote, sand_pads)),
    "WildPlant_Gravel": _make((gravel_heather, gravel_tussock, gravel_juniper, gravel_stones)),
    "WildPlant_Marsh": _make((marsh_reeds, marsh_cattails, marsh_sedge, marsh_rushes)),
}
