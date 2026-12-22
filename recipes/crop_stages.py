"""Sown crops at their first two stages of growth (`<Crop>_Sprout`, `<Crop>_Growing`).

The Host grows a plant by scaling its one model, so a field sown yesterday showed the ripe crop in miniature: tiny
potato plants already in flower, rice already golden in the ear, cotton already open in the boll. A real field is
bare hills with green shoots for weeks, then leafy and green, and only shows its harvest at the end. So each crop
has two more families, drawn by the Host while the plant is young (simWorld.Host Assets/Scripts/CropStages.cs, by
MapRenderer.GrowthStage: under a quarter grown a sprout, under three fifths growing, then the crop's own model).

The Host still scales the plant with its growth inside each stage (0.25 to 0.44 of full size while a sprout, 0.44
to 0.7 while growing), so these are authored larger than they will show: a sprout here stands about a third of a
unit, to show a hand high on the field.

- Potato: shoots of dark leaves out of an earthed-up hill; then a leafy plant on its hill, no flowers yet.
- Rice: a clump of fine green shoots; then a tall green tuft, no ears yet.
- Cotton: two-leaved seedlings; then a green bush in bud.
- Berry: a young shoot; then a green bush, no berries yet.
- Healroot: a small rosette; then a fuller rosette, no flower spike yet.
"""

from __future__ import annotations

import math
import random

from recipes.trees import Tree, blob, leaf_plate, limb, lathe
from recipes.undergrowth import _spots, tuft


def _j(rng, span):
    return rng.uniform(-span, span)


def hill(p: Tree, rng, r=0.32, h=0.1):
    """The earthed-up hill or tilled patch the plant comes out of."""
    lathe(p, rng, 0.0, 0.0, [(r, 0.0), (r * 0.8, h * 0.6), (r * 0.45, h), (0.0, h * 1.05)], "soil", 2, seg=8, rough=0.08)


def _rosette(p, rng, n, length, width, y, swatch="leaf", shade=2, droop=0.05):
    a0 = rng.uniform(0, 2 * math.pi)
    for i in range(n):
        a = a0 + 2 * math.pi * i / n + _j(rng, 0.2)
        leaf_plate(p, (0.0, y, 0.0), a, length * rng.uniform(0.85, 1.1), width, droop, swatch, shade, thick=0.01, segs=2)


def potato_sprout(p, rng):
    hill(p, rng)
    for x, z in _spots(rng, 3, 0.08):
        limb(p, (x, 0.08, z), (x + _j(rng, 0.02), 0.2, z + _j(rng, 0.02)), 0.014, 0.01, "leaf", 1, seg=3)
        blob(p, rng, x, 0.22, z, 0.05, 0.035, 0.05, "leaf", 1, sub=0)


def potato_growing(p, rng):
    hill(p, rng)
    for x, z in _spots(rng, 4, 0.12):
        blob(p, rng, x, 0.22 + rng.uniform(0.0, 0.06), z, 0.14, 0.11, 0.14, "leaf", rng.choice((1, 2)), sub=1, rough=0.18)


def rice_sprout(p, rng):
    hill(p, rng, 0.3, 0.05)
    for x, z in _spots(rng, 3, 0.1):
        tuft(p, rng, x, z, 5, 0.3, w=0.01, spread=0.03, lean=0.05, swatches=(("leaf", 3), ("leaf", 4)))


def rice_growing(p, rng):
    hill(p, rng, 0.3, 0.05)
    tuft(p, rng, 0.0, 0.0, 16, 0.62, w=0.012, spread=0.1, lean=0.14, swatches=(("leaf", 2), ("leaf", 3)))


def cotton_sprout(p, rng):
    hill(p, rng)
    for x, z in _spots(rng, 3, 0.09):
        limb(p, (x, 0.08, z), (x, 0.24, z), 0.01, 0.008, "leaf", 2, seg=3)
        a = rng.uniform(0, math.pi)
        for s in (0, math.pi):
            leaf_plate(p, (x, 0.24, z), a + s, 0.08, 0.04, 0.02, "leaf", 3, thick=0.008, segs=2)


def cotton_growing(p, rng):
    hill(p, rng)
    for x, z in _spots(rng, 3, 0.09):
        limb(p, (x, 0.08, z), (x + _j(rng, 0.03), 0.42, z + _j(rng, 0.03)), 0.016, 0.01, "bark", 2, seg=4)
        blob(p, rng, x, 0.42, z, 0.11, 0.1, 0.11, "leaf", 2, sub=1)
        # Green buds, not yet flowering, let alone the bolls of the ripe crop.
        for _ in range(2):
            blob(p, rng, x + _j(rng, 0.08), 0.46 + rng.uniform(0.0, 0.05), z + _j(rng, 0.08), 0.022, 0.026, 0.022, "leaf", 3, sub=0, light=False)


def berry_sprout(p, rng):
    hill(p, rng)
    limb(p, (0.0, 0.08, 0.0), (_j(rng, 0.03), 0.3, _j(rng, 0.03)), 0.016, 0.01, "bark", 2, seg=4)
    blob(p, rng, 0.0, 0.3, 0.0, 0.07, 0.06, 0.07, "leaf", 2, sub=0)
    blob(p, rng, 0.04, 0.22, -0.02, 0.05, 0.04, 0.05, "leaf", 3, sub=0)


def berry_growing(p, rng):
    hill(p, rng)
    limb(p, (0.0, 0.08, 0.0), (0.0, 0.2, 0.0), 0.02, 0.016, "bark", 2, seg=4)
    for x, z in _spots(rng, 3, 0.09):
        blob(p, rng, x, 0.34 + rng.uniform(0.0, 0.06), z, 0.15, 0.13, 0.15, "leaf", 2, sub=1, rough=0.18)


def healroot_sprout(p, rng):
    hill(p, rng)
    _rosette(p, rng, 5, 0.14, 0.045, 0.1, shade=3, droop=-0.03)


def healroot_growing(p, rng):
    hill(p, rng)
    _rosette(p, rng, 7, 0.26, 0.07, 0.1, shade=2, droop=0.04)
    _rosette(p, rng, 4, 0.14, 0.05, 0.14, shade=3, droop=-0.05)


def _make(build):
    def make(rng: random.Random) -> Tree:
        p = Tree()
        build(p, rng)
        return p

    return make


FAMILIES = {
    "Plant_Potato_Sprout": _make(potato_sprout),
    "Plant_Potato_Growing": _make(potato_growing),
    "Plant_Rice_Sprout": _make(rice_sprout),
    "Plant_Rice_Growing": _make(rice_growing),
    "Plant_Cotton_Sprout": _make(cotton_sprout),
    "Plant_Cotton_Growing": _make(cotton_growing),
    "Plant_Berry_Sprout": _make(berry_sprout),
    "Plant_Berry_Growing": _make(berry_growing),
    "Plant_Healroot_Sprout": _make(healroot_sprout),
    "Plant_Healroot_Growing": _make(healroot_growing),
}
