"""Fence lengths that join their neighbours, with a look per age (`Fence`, `Fence_<Era>`).

A real fence is one line: posts and rails running on from length to length, turning at corners and stopping at a
gate post. So a fence family's four variants are not four looks of one piece but the four pieces a run is made
of, and the Host picks the piece and its turn from which neighbouring cells hold fence too (simWorld.Host
Assets/Scripts/FenceLinks.cs):

- `_a` an end: a post with one half-length reaching east (+x), the gate post or the end of a run.
- `_b` a straight: a length running west to east, a post at its middle; also a fence standing alone.
- `_c` a corner: half-lengths reaching east and north (+x, +z).
- `_d` a tee: half-lengths reaching east, west and north; also used where four lengths meet.

Every half-length reaches the cell's edge, where the neighbour's meets it. Pieces are authored on the cell, its
centre at the origin (`centred`), so a piece with one arm is not shifted to centre its own bounds.

The look follows how livestock really were penned in each age (the fold the sim builds from the farming age on):

- Fence (farming): woven wattle hurdles between driven stakes.
- Bronze: a low mud-brick fold wall with a rounded top.
- Classical: a dry-stone wall of rough field stones under a row of coping stones.
- Medieval: post-and-rail of split timber.
- Industrial: iron estate railings, flat bars between round iron posts.
- Information: galvanised posts and a top rail with strained wire between them.
- Exotic: slim white posts with a band of light strung between them.
"""

from __future__ import annotations

import random

from recipes.era_props import Prop as _Prop
from recipes.era_props import _glow, _jitter, blueprint_outline


class Prop(_Prop):
    centred = True


E, S, W, N = (1.0, 0.0), (0.0, -1.0), (-1.0, 0.0), (0.0, 1.0)
PIECES = ((E,), (E, W), (E, N), (E, W, N))   # a, b, c, d: end, straight, corner, tee


def _span(p: Prop, d, a: float, b: float, y0: float, y1: float, w: float, swatch: str, shade=2, top=None):
    """A box along direction d from distance a to b out of the cell centre, w thick, from y0 to y1."""
    dx, dz = d
    if dx != 0:
        x0, x1 = sorted((dx * a, dx * b))
        p.box(x0, x1, y0, y1, -w / 2, w / 2, swatch, shade, top=top)
    else:
        z0, z1 = sorted((dz * a, dz * b))
        p.box(-w / 2, w / 2, y0, y1, z0, z1, swatch, shade, top=top)


def _post_at(p: Prop, d, dist: float, r: float, y1: float, swatch: str, shade=2, round_=True):
    x, z = d[0] * dist, d[1] * dist
    if round_:
        p.cyl_y(x, z, r, 0.0, y1, swatch, shade, seg=6, top=shade + 1)
    else:
        p.box(x - r, x + r, 0.0, y1, z - r, z + r, swatch, shade, top=shade + 1)


def _make(look):
    def make(rng: random.Random, variant: int) -> Prop:
        p = Prop()
        look(p, rng, PIECES[variant])
        return p

    make.per_variant = True
    return make


# ---- the looks --------------------------------------------------------------------------------------------


def wattle(p: Prop, rng, arms) -> None:
    # Hurdles of woven hazel: a stake at the centre and one near each cell edge, panels woven between them.
    p.cyl_y(0.0, 0.0, 0.035, 0.0, 0.52, "bark", 1, seg=5, top=2)
    for d in arms:
        _post_at(p, d, 0.42, 0.028, 0.5 + _jitter(rng, 0.03), "bark", 1)
        _span(p, d, 0.0, 0.5, 0.04, 0.44, 0.05, "wattle", 2, top=3)
        for y in (0.14, 0.28, 0.4):
            _span(p, d, 0.02, 0.5, y, y + 0.03, 0.065, "wattle", 1)


def mudbrick(p: Prop, rng, arms) -> None:
    # A low fold wall of mud brick, plastered, its top rounded off by the weather.
    p.cyl_y(0.0, 0.0, 0.11, 0.0, 0.5, "daub", 2, seg=8, top=3)
    _dome_cap(p, 0.11, 0.5, "daub")
    for d in arms:
        _span(p, d, 0.0, 0.5, 0.0, 0.46, 0.2, "daub", 2, top=3)
        _span(p, d, 0.0, 0.5, 0.46, 0.5, 0.16, "daub", 3, top=3)
        _span(p, d, 0.0, 0.5, 0.0, 0.06, 0.22, "soil", 1)


def _dome_cap(p: Prop, r: float, y: float, swatch: str) -> None:
    p.cyl_y(0.0, 0.0, r, y, y + 0.03, swatch, 3, seg=8, r1=r * 0.6, top=3)


def drystone(p: Prop, rng, arms) -> None:
    # Field stones laid dry in two faces, battered in, under a row of coping stones set on edge.
    p.rock(rng, 0.0, 0.0, 0.0, 0.3, 0.46, 0.3, "stone_wall", 2)
    for d in arms:
        _span(p, d, 0.0, 0.5, 0.0, 0.36, 0.3, "stone_wall", 2, top=2)
        _span(p, d, 0.0, 0.5, 0.0, 0.08, 0.34, "granite", 1)
        for k in range(3):
            t = 0.08 + k * 0.15
            x, z = d[0] * (t + 0.06), d[1] * (t + 0.06)
            sx, sz = (0.12, 0.24) if d[0] != 0 else (0.24, 0.12)
            p.rock(rng, x, 0.34, z, sx, 0.12 + _jitter(rng, 0.02), sz, "granite", 2)


def post_and_rail(p: Prop, rng, arms) -> None:
    # Split oak posts with two rails mortised through them.
    p.box(-0.045, 0.045, 0.0, 0.62, -0.045, 0.045, "timber_dark", 1, top=2)
    for d in arms:
        for y in (0.22, 0.46):
            _span(p, d, 0.0, 0.5, y, y + 0.07, 0.045, "wood_pale", 2, top=3)
        if rng.random() < 0.35:
            _span(p, d, 0.15, 0.36, 0.3, 0.33, 0.03, "wood_pale", 1)


def iron_railing(p: Prop, rng, arms) -> None:
    # Iron estate fencing: round posts with a ball finial, flat bars threaded through them.
    p.cyl_y(0.0, 0.0, 0.028, 0.0, 0.62, "iron", 0, seg=6)
    p.cyl_y(0.0, 0.0, 0.04, 0.62, 0.68, "iron", 0, seg=6, r1=0.02)
    for d in arms:
        _post_at(p, d, 0.25, 0.012, 0.56, "iron", 0)
        for y in (0.12, 0.3, 0.48):
            _span(p, d, 0.0, 0.5, y, y + 0.03, 0.014, "iron", 1)


def wire(p: Prop, rng, arms) -> None:
    # Galvanised steel posts and a top rail, with strained wire below it.
    p.cyl_y(0.0, 0.0, 0.03, 0.0, 0.72, "ore_silver", 3, seg=6, top=4)
    for d in arms:
        _span(p, d, 0.0, 0.5, 0.66, 0.69, 0.035, "ore_silver", 3)
        for y in (0.12, 0.3, 0.48):
            _span(p, d, 0.0, 0.5, y, y + 0.012, 0.01, "ore_steel", 2)
        _span(p, d, 0.0, 0.5, 0.0, 0.015, 0.06, "granite", 1)


def light_fence(p: Prop, rng, arms) -> None:
    # Slim white posts with a band of light strung between them at knee height.
    p.box(-0.04, 0.04, 0.0, 0.58, -0.04, 0.04, "plaster", 4, top=4)
    _glow(p, -0.045, 0.045, 0.5, 0.53, -0.045, 0.045)
    for d in arms:
        x, z = d[0] * 0.5, d[1] * 0.5
        lo, hi = sorted((0.0, x)) if d[0] else sorted((0.0, z))
        if d[0]:
            p.box(lo, hi, 0.34, 0.38, -0.012, 0.012, "blueprint", 4)
        else:
            p.box(-0.012, 0.012, 0.34, 0.38, lo, hi, "blueprint", 4)
        _span(p, d, 0.0, 0.5, 0.0, 0.02, 0.1, "plaster", 3)


def fence_frame(rng: random.Random) -> Prop:
    p = Prop()
    # Being set out: a post driven, its hole's spoil beside it, a stake and string, rails waiting on the ground.
    p.box(-0.04, 0.04, 0.0, 0.45, -0.04, 0.04, "wood_pale", 2, top=3)
    p.mound(0.1, 0.05, 0.08, "soil", 1, x0=0.2, z0=0.18)
    for k in range(2):
        p.box(-0.32, 0.32, 0.01 + k * 0.035, 0.04 + k * 0.035, -0.24 - k * 0.05, -0.2 - k * 0.05, "wood_pale", 2)
    return p


FAMILIES = {
    "Fence": _make(wattle),
    "Fence_Bronze": _make(mudbrick),
    "Fence_Classical": _make(drystone),
    "Fence_Medieval": _make(post_and_rail),
    "Fence_Industrial": _make(iron_railing),
    "Fence_Information": _make(wire),
    "Fence_Exotic": _make(light_fence),
    "Frame_Fence": fence_frame,
    "Blueprint_Fence": blueprint_outline(0.12, 0.12, 0.55),
}
