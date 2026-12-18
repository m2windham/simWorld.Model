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

The look follows what the fence is built of first (the sim's stuff: wood, stone or metal), as a stone wall built in
the Middle Ages is still stone, and the age second, for the style within that material; it follows how livestock
really were penned. A material's own family is `Fence_<StuffCategory>` (`Fence` itself is wood), and its age
looks hang off it as any era look does (`Fence_Stony_Medieval`):

- Wood: woven wattle hurdles (farming), split post-and-rail (Medieval), a painted picket fence (Industrial),
  sawn posts with stock netting under a top rail (Information), curved laminated slats with a light strip (Exotic).
- Stone: rough field stones laid dry (farming), dressed ashlar with a cap (Classical), dry stone under coping
  stones set on edge (Medieval), a mortared wall with piers and flat coping (Industrial), wire gabions packed with
  stone (Information), cast stone with a seam of light (Exotic).
- Metal: wrought-iron railings with spear heads (the first look), cast-iron estate railings (Industrial), chain
  link on steel posts (Information), slim posts with a band of light (Exotic).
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


def _straight(arms) -> bool:
    """A piece that only runs through: a wall needs no pier there, only where it turns or ends."""
    return len(arms) == 2 and arms[0][0] == -arms[1][0] and arms[0][1] == -arms[1][1]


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


# ---- more wood ----------------------------------------------------------------------------------------------


def picket(p: Prop, rng, arms) -> None:
    # A painted picket fence: square posts, two rails, pointed pickets close together.
    p.box(-0.04, 0.04, 0.0, 0.62, -0.04, 0.04, "plaster", 3, top=4)
    p.cyl_y(0.0, 0.0, 0.045, 0.62, 0.68, "plaster", 4, seg=4, r1=0.0)
    for d in arms:
        for y in (0.14, 0.42):
            _span(p, d, 0.0, 0.5, y, y + 0.04, 0.03, "plaster", 2)
        for k in range(3):
            t = 0.12 + k * 0.14
            x, z = d[0] * t, d[1] * t
            p.box(x - 0.025, x + 0.025, 0.04, 0.5, z - 0.025, z + 0.025, "plaster", 4, top=4)
            p.cyl_y(x, z, 0.035, 0.5, 0.56, "plaster", 4, seg=4, r1=0.0)


def netting(p: Prop, rng, arms) -> None:
    # Sawn square posts, a top rail and stock netting stapled beneath it.
    p.box(-0.04, 0.04, 0.0, 0.7, -0.04, 0.04, "plank", 2, top=3)
    for d in arms:
        _span(p, d, 0.0, 0.5, 0.62, 0.68, 0.05, "plank", 3, top=3)
        _span(p, d, 0.04, 0.5, 0.06, 0.56, 0.008, "ore_steel", 3)
        for y in (0.2, 0.38):
            _span(p, d, 0.04, 0.5, y, y + 0.01, 0.014, "iron", 1)


def slats(p: Prop, rng, arms) -> None:
    # Curved laminated timber slats on a slim plinth, a strip of light along the top.
    p.box(-0.05, 0.05, 0.0, 0.6, -0.05, 0.05, "wood_pale", 3, top=4)
    for d in arms:
        _span(p, d, 0.0, 0.5, 0.0, 0.06, 0.14, "plaster", 4)
        for y in (0.12, 0.26, 0.4):
            _span(p, d, 0.0, 0.5, y, y + 0.1, 0.05, "wood_pale", 3, top=4)
        _span(p, d, 0.0, 0.5, 0.52, 0.55, 0.06, "blueprint", 4)


# ---- stone ----------------------------------------------------------------------------------------------------


def fieldstone(p: Prop, rng, arms) -> None:
    # Rough field stones cleared from the plots and laid dry, no coping: the first stone fold.
    p.rock(rng, 0.0, 0.0, 0.0, 0.3, 0.4, 0.3, "granite", 2)
    for d in arms:
        _span(p, d, 0.0, 0.5, 0.0, 0.26, 0.3, "granite", 1, top=2)
        for k in range(2):
            t = 0.14 + k * 0.22
            p.rock(rng, d[0] * t, 0.2, d[1] * t, 0.22, 0.16 + _jitter(rng, 0.03), 0.22, "granite", 2)


def ashlar(p: Prop, rng, arms) -> None:
    # Dressed stone blocks in courses under a smooth cap, a pier where the wall turns or ends.
    if not _straight(arms):
        p.box(-0.18, 0.18, 0.0, 0.62, -0.18, 0.18, "limestone", 3, top=4)
        p.box(-0.2, 0.2, 0.62, 0.68, -0.2, 0.2, "limestone", 4)
    for d in arms:
        _span(p, d, 0.0, 0.5, 0.0, 0.5, 0.26, "limestone", 3, top=3)
        _span(p, d, 0.0, 0.5, 0.24, 0.26, 0.27, "limestone", 2)
        _span(p, d, 0.0, 0.5, 0.5, 0.56, 0.3, "limestone", 4, top=4)


def mortared(p: Prop, rng, arms) -> None:
    # A mortared rubble wall with a square pier at the post and flat coping slabs.
    if not _straight(arms):
        p.box(-0.17, 0.17, 0.0, 0.7, -0.17, 0.17, "stone_wall", 2, top=3)
        p.box(-0.19, 0.19, 0.7, 0.75, -0.19, 0.19, "granite", 3)
    for d in arms:
        _span(p, d, 0.0, 0.5, 0.0, 0.56, 0.24, "stone_wall", 2, top=2)
        _span(p, d, 0.0, 0.5, 0.56, 0.61, 0.3, "granite", 3, top=3)


def gabion(p: Prop, rng, arms) -> None:
    # Wire gabion baskets packed with stone, a steel corner post at each join.
    p.box(-0.03, 0.03, 0.0, 0.58, -0.03, 0.03, "ore_silver", 3)
    for d in arms:
        _span(p, d, 0.02, 0.5, 0.0, 0.52, 0.26, "granite", 2, top=2)
        # The basket's wire edges, along both faces, and stones showing at the top.
        for y in (0.0, 0.26, 0.5):
            for side in (-0.135, 0.135):
                if d[0]:
                    x0, x1 = sorted((d[0] * 0.02, d[0] * 0.5))
                    p.box(x0, x1, y, y + 0.02, side - 0.008, side + 0.008, "ore_silver", 3)
                else:
                    z0, z1 = sorted((d[1] * 0.02, d[1] * 0.5))
                    p.box(side - 0.008, side + 0.008, y, y + 0.02, z0, z1, "ore_silver", 3)
        for k in range(2):
            t = 0.14 + k * 0.22
            p.rock(rng, d[0] * t, 0.5, d[1] * t, 0.17, 0.05, 0.17, "granite", 2)


def cast_stone(p: Prop, rng, arms) -> None:
    # Smooth cast stone with a seam of light along its face.
    if not _straight(arms):
        p.box(-0.15, 0.15, 0.0, 0.62, -0.15, 0.15, "plaster", 3, top=4)
    for d in arms:
        _span(p, d, 0.0, 0.5, 0.0, 0.54, 0.22, "plaster", 3, top=4)
        _span(p, d, 0.0, 0.5, 0.3, 0.33, 0.23, "blueprint", 4)


# ---- metal ----------------------------------------------------------------------------------------------------


def wrought_iron(p: Prop, rng, arms) -> None:
    # Hand-forged railings: square bars with spear heads, two flat rails, a heavier post.
    p.box(-0.03, 0.03, 0.0, 0.74, -0.03, 0.03, "iron", 0)
    p.cyl_y(0.0, 0.0, 0.05, 0.74, 0.82, "iron", 0, seg=4, r1=0.0)
    for d in arms:
        for y in (0.1, 0.56):
            _span(p, d, 0.0, 0.5, y, y + 0.025, 0.02, "iron", 1)
        for k in range(3):
            t = 0.12 + k * 0.13
            x, z = d[0] * t, d[1] * t
            p.box(x - 0.01, x + 0.01, 0.04, 0.66, z - 0.01, z + 0.01, "iron", 0)
            p.cyl_y(x, z, 0.025, 0.66, 0.72, "iron", 0, seg=4, r1=0.0)


def chain_link(p: Prop, rng, arms) -> None:
    # Chain link on galvanised steel posts, a top rail and the mesh as a pale grey screen.
    p.cyl_y(0.0, 0.0, 0.03, 0.0, 0.8, "ore_silver", 3, seg=6, top=4)
    for d in arms:
        _span(p, d, 0.0, 0.5, 0.72, 0.75, 0.03, "ore_silver", 3)
        _span(p, d, 0.03, 0.5, 0.04, 0.72, 0.006, "ore_steel", 2)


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
    "Fence_Medieval": _make(post_and_rail),
    "Fence_Industrial": _make(picket),
    "Fence_Information": _make(netting),
    "Fence_Exotic": _make(slats),
    "Fence_Stony": _make(fieldstone),
    "Fence_Stony_Classical": _make(ashlar),
    "Fence_Stony_Medieval": _make(drystone),
    "Fence_Stony_Industrial": _make(mortared),
    "Fence_Stony_Information": _make(gabion),
    "Fence_Stony_Exotic": _make(cast_stone),
    "Fence_Metallic": _make(wrought_iron),
    "Fence_Metallic_Industrial": _make(iron_railing),
    "Fence_Metallic_Information": _make(chain_link),
    "Fence_Metallic_Exotic": _make(light_fence),
    "Frame_Fence": fence_frame,
    "Blueprint_Fence": blueprint_outline(0.12, 0.12, 0.55),
}
