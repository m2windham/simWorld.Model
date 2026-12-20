"""Irrigation channels and power conduits that join their neighbours, with a look per age.

A real irrigation ditch is one cut: water running between two banks from the river to the fields, turning and
branching where the fields need it. Drawn one square of water per cell with the age at its four corners, a run read
as a grid of puddles with posts standing in the water. A power line is the same: a cable running on, not a plus
sign in every cell. So, as for fences (recipes/fences.py), a family's variants are the pieces a run is made of, and
the Host picks the piece and its turn from which neighbouring cells hold the same thing (simWorld.Host
Assets/Scripts/FenceLinks.cs). A channel also joins open water beside it, so its mouth opens onto the river.

- `_a` an end: one half-length reaching east (+x).
- `_b` a straight: a length running west to east; also a cell standing alone.
- `_c` a corner: half-lengths reaching east and north (+x, +z).
- `_d` a tee: half-lengths reaching east, west and north.
- `_e` a crossing: half-lengths reaching all four sides. Channels and conduits do cross where fields or lines meet
  in a grid, so these families have a fifth piece; a fence keeps four, where four meet it draws the tee.

Every half-length reaches the cell's edge, where the neighbour's meets it, with its banks or its cable at the same
offsets, so a run is one unbroken line. Pieces are authored on the cell, its centre at the origin (`centred`).

Channel looks (`IrrigationChannel`, the farming earth ditch, and `IrrigationChannel_<Era>`): spoil banks grassed
over with reeds in the water (farming), mud-brick facing with reed bundles (Bronze, after Mesopotamian canals),
dressed limestone with a coping (Classical), wattle hurdles held by driven stakes (Medieval), engineering brick
under a blue-grey coping (Industrial), precast concrete with a gauge post here and there (Information), white
kerbs with a seam of light (Exotic).

Conduit looks (`PowerConduit`, the Industrial look, and `PowerConduit_<Era>`): a black rubber cable on short stakes
with porcelain insulators and a cast-iron junction box where lines meet (Industrial), a galvanised ladder tray
with sheathed cables and a junction box (Information), a flush white channel with a lit seam and a hub (Exotic).
"""

from __future__ import annotations

import random

from recipes.era_props import Prop as _Prop
from recipes.era_props import _jitter, blueprint_outline

PIECE_COUNT = 5


class Prop(_Prop):
    centred = True


E, S, W, N = (1.0, 0.0), (0.0, -1.0), (-1.0, 0.0), (0.0, 1.0)
SIDES = (E, S, W, N)
PIECES = ((E,), (E, W), (E, N), (E, W, N), (E, S, W, N))   # a..e: end, straight, corner, tee, crossing


def _rect(d, a: float, b: float, l0: float, l1: float):
    """The x and z ranges of a strip along direction d, from a to b out of the centre, lateral l0 to l1."""
    dx, dz = d
    if dx != 0:
        x0, x1 = sorted((dx * a, dx * b))
        return x0, x1, l0, l1
    z0, z1 = sorted((dz * a, dz * b))
    return l0, l1, z0, z1


def _straight(arms) -> bool:
    return len(arms) == 2 and arms[0][0] == -arms[1][0] and arms[0][1] == -arms[1][1]


def _make(build):
    def make(rng: random.Random, variant: int) -> Prop:
        p = Prop()
        build(p, rng, PIECES[variant])
        return p

    make.per_variant = True
    make.pieces = PIECE_COUNT
    return make


# ---- irrigation channel -----------------------------------------------------------------------------------
#
# The water is a band hw either side of the run's line; the banks stand outside it, bt thick. Each side of the cell
# either carries an arm (water to the edge, a bank either side of it) or is closed (a bank across the end of the
# water). The four corner squares are filled with bank too, so the banks run on unbroken round every turn. Posts,
# where a look has them, stand at the middle of each closed side: along a straight run that is once per cell.

HW = 0.22


class Channel:
    bt = 0.1
    water_shade = 3
    end = False   # set while an end piece is built, for what only stands at the head of a cut

    def bank(self, p: Prop, rng: random.Random, x0, x1, z0, z1, inner):
        """A length of bank over the rectangle; inner is the (dx, dz) unit vector toward the water."""
        raise NotImplementedError

    def post(self, p: Prop, rng: random.Random, x: float, z: float, inner):
        pass

    def inner_corner(self, p: Prop, rng: random.Random, x: float, z: float):
        pass

    def extra(self, p: Prop, rng: random.Random, arms):
        pass


def channel_piece(look: Channel):
    def build(p: Prop, rng: random.Random, arms):
        hw, bt = HW, look.bt
        look.end = len(arms) == 1
        # The water: the middle square and each arm out to the cell's edge.
        p.box(-hw, hw, 0.0, 0.016, -hw, hw, "glass", look.water_shade, top=look.water_shade + 1)
        for d in arms:
            x0, x1, z0, z1 = _rect(d, hw, 0.5, -hw, hw)
            p.box(x0, x1, 0.0, 0.016, z0, z1, "glass", look.water_shade, top=look.water_shade + 1)
        for d in SIDES:
            if d in arms:
                for s in (-1, 1):
                    l0, l1 = sorted((s * hw, s * (hw + bt)))
                    x0, x1, z0, z1 = _rect(d, hw + bt, 0.5, l0, l1)
                    inner = (0.0, -s) if d[0] != 0 else (-s, 0.0)
                    look.bank(p, rng, x0, x1, z0, z1, inner)
            else:
                x0, x1, z0, z1 = _rect(d, hw, hw + bt, -hw, hw)
                look.bank(p, rng, x0, x1, z0, z1, (-d[0], -d[1]))
                look.post(p, rng, d[0] * (hw + bt * 0.5), d[1] * (hw + bt * 0.5), (-d[0], -d[1]))
        for sx in (-1, 1):
            for sz in (-1, 1):
                x0, x1 = sorted((sx * hw, sx * (hw + bt)))
                z0, z1 = sorted((sz * hw, sz * (hw + bt)))
                ex, ez = (sx, 0.0) in arms, (0.0, sz) in arms
                # Toward the water: diagonally in at an inner corner, else across from the closed side.
                inner = (-sx if not ex else 0.0, -sz if not ez else 0.0)
                if ex and ez:
                    inner = (-sx * 0.7, -sz * 0.7)
                look.bank(p, rng, x0, x1, z0, z1, inner)
                if ex and ez:
                    look.inner_corner(p, rng, sx * (hw + bt * 0.5), sz * (hw + bt * 0.5))
        look.extra(p, rng, arms)

    return build


def _reeds(p, rng, x, z, n=5):
    for _ in range(n):
        rx, rz = x + _jitter(rng, 0.04), z + _jitter(rng, 0.04)
        p.box(rx - 0.008, rx + 0.008, 0.016, 0.18 + rng.uniform(0.0, 0.1), rz - 0.008, rz + 0.008, rng.choice(["leaf", "leaf_dry"]), 2)


def _water_spots(arms, rng, n):
    """Points just inside the banks, for reeds or a gauge: along the arms and the closed sides."""
    spots = []
    for d in SIDES:
        if d in arms:
            for s in (-1, 1):
                x0, x1, z0, z1 = _rect(d, 0.36, 0.36, s * (HW - 0.05), s * (HW - 0.05))
                spots.append((x0, z0))
        else:
            spots.append((d[0] * (HW - 0.05), d[1] * (HW - 0.05)))
    rng.shuffle(spots)
    return spots[:n]


class Farming(Channel):
    bt = 0.17
    water_shade = 2

    def bank(self, p, rng, x0, x1, z0, z1, inner):
        # Dug spoil thrown up and grassed over: an earth bank, the grass held back from its water edge.
        p.box(x0, x1, 0.0, 0.07, z0, z1, "soil", 2, top=2)
        gx0, gx1, gz0, gz1 = x0, x1, z0, z1
        if inner[0] > 0:
            gx0 += 0.05
        elif inner[0] < 0:
            gx1 -= 0.05
        if inner[1] > 0:
            gz0 += 0.05
        elif inner[1] < 0:
            gz1 -= 0.05
        p.box(gx0, gx1, 0.07, 0.09, gz0, gz1, "moss", 2, top=3)

    def extra(self, p, rng, arms):
        # Reeds take hold where the water slows, at the ends and the turns; a straight piece repeats down every
        # length of a run, so it is left clear rather than putting a clump in the same place in every cell.
        if not _straight(arms):
            for x, z in _water_spots(arms, rng, rng.randint(1, 2)):
                _reeds(p, rng, x, z)


class Bronze(Channel):
    bt = 0.13

    def bank(self, p, rng, x0, x1, z0, z1, inner):
        # Two courses of sun-dried mud brick facing the cut.
        p.box(x0, x1, 0.0, 0.055, z0, z1, "daub", 1)
        p.box(x0, x1, 0.055, 0.11, z0, z1, "daub", 2, top=3)

    def post(self, p, rng, x, z, inner):
        if self.end and rng.random() < 0.6:
            # A tied bundle of reeds leant on the bank at the head of the cut, for mending the facing.
            p.cyl_y(x, z, 0.028, 0.11, 0.32, "thatch", 2, seg=5, r1=0.02)
            p.cyl_y(x, z, 0.031, 0.18, 0.2, "wattle", 1, seg=5)


class Classical(Channel):
    bt = 0.14

    def bank(self, p, rng, x0, x1, z0, z1, inner):
        # Dressed limestone under a paler coping course.
        p.box(x0, x1, 0.0, 0.09, z0, z1, "limestone", 2, top=2)
        p.box(x0, x1, 0.09, 0.11, z0, z1, "limestone", 3, top=4)


class Medieval(Channel):
    bt = 0.07

    def bank(self, p, rng, x0, x1, z0, z1, inner):
        # A woven wattle hurdle holding the bank back from the leat.
        p.box(x0, x1, 0.0, 0.13, z0, z1, "wattle", 1, top=2)

    def post(self, p, rng, x, z, inner):
        p.cyl_y(x, z, 0.028, 0.0, 0.22 + _jitter(rng, 0.03), "timber_dark", 2, seg=5)

    def inner_corner(self, p, rng, x, z):
        p.cyl_y(x, z, 0.028, 0.0, 0.23, "timber_dark", 2, seg=5)


class Industrial(Channel):
    bt = 0.13

    def bank(self, p, rng, x0, x1, z0, z1, inner):
        # Engineering brick under a blue-grey stone coping.
        p.box(x0, x1, 0.0, 0.085, z0, z1, "roof_tile", 1)
        p.box(x0, x1, 0.085, 0.11, z0, z1, "stone_wall", 2, top=3)

    def post(self, p, rng, x, z, inner):
        if self.end:
            # An iron ring let into the coping at the head of the cut, for a sluice board or a boat.
            p.cyl_y(x, z, 0.018, 0.11, 0.135, "iron", 0, seg=5)


class Information(Channel):
    bt = 0.12

    def bank(self, p, rng, x0, x1, z0, z1, inner):
        # Precast concrete channel units.
        p.box(x0, x1, 0.0, 0.1, z0, z1, "stone_wall", 3, top=4)

    def extra(self, p, rng, arms):
        if len(arms) == 1:
            # A steel gauge post in the water at the end of the line, with red depth marks.
            (x, z), = _water_spots(arms, rng, 1)
            p.box(x - 0.014, x + 0.014, 0.016, 0.34, z - 0.014, z + 0.014, "ore_silver", 3)
            for y in (0.12, 0.2, 0.28):
                p.box(x - 0.019, x + 0.019, y, y + 0.02, z - 0.019, z + 0.019, "berry", 2)


class Exotic(Channel):
    bt = 0.1
    water_shade = 4

    def bank(self, p, rng, x0, x1, z0, z1, inner):
        # A white kerb with a thin seam of light along its top.
        p.box(x0, x1, 0.0, 0.08, z0, z1, "plaster", 4, top=4)
        if x1 - x0 >= z1 - z0:
            zc = (z0 + z1) / 2
            p.box(x0, x1, 0.08, 0.086, zc - 0.012, zc + 0.012, "blueprint", 4)
        else:
            xc = (x0 + x1) / 2
            p.box(xc - 0.012, xc + 0.012, 0.08, 0.086, z0, z1, "blueprint", 4)

    def inner_corner(self, p, rng, x, z):
        p.cyl_y(x, z, 0.05, 0.08, 0.11, "plaster", 4, seg=8, top=4)
        p.cyl_y(x, z, 0.022, 0.11, 0.115, "blueprint", 4, seg=8)


# ---- power conduit ----------------------------------------------------------------------------------------


def conduit_industrial(p: Prop, rng: random.Random, arms):
    # A black rubber cable run low along the ground on short stakes with white porcelain insulators; where lines
    # meet or end, a cast-iron junction box takes them.
    junction = not _straight(arms)
    start = 0.09 if junction else 0.0
    for d in arms:
        x0, x1, z0, z1 = _rect(d, start, 0.5, -0.016, 0.016)
        p.box(x0, x1, 0.07, 0.1, z0, z1, "iron", 0)
    if junction:
        p.box(-0.09, 0.09, 0.0, 0.14, -0.09, 0.09, "iron", 1, top=0)
        p.box(-0.1, 0.1, 0.14, 0.155, -0.1, 0.1, "iron", 0)
        p.box(-0.03, 0.03, 0.155, 0.17, -0.03, 0.03, "copper", 2)
    else:
        for x in (-0.25, 0.25):
            p.box(x - 0.018, x + 0.018, 0.0, 0.07, -0.018, 0.018, "timber_dark", 2)
            p.cyl_y(x, 0.0, 0.026, 0.06, 0.085, "plaster", 4, seg=6)


def conduit_information(p: Prop, rng: random.Random, arms):
    # A galvanised ladder tray on the ground with grey sheathed cables in it, and a junction box where lines meet
    # or end.
    junction = not _straight(arms)
    start = 0.1 if junction else 0.0
    for d in arms:
        for s in (-1, 1):
            x0, x1, z0, z1 = _rect(d, start, 0.5, *sorted((s * 0.06, s * 0.075)))
            p.box(x0, x1, 0.0, 0.04, z0, z1, "ore_silver", 3)
        x0, x1, z0, z1 = _rect(d, start, 0.5, -0.05, 0.05)
        p.box(x0, x1, 0.015, 0.042, z0, z1, "ore_steel", 2)
        for k in range(2):
            a = 0.2 + k * 0.2
            x0, x1, z0, z1 = _rect(d, a - 0.01, a + 0.01, -0.06, 0.06)
            p.box(x0, x1, 0.0, 0.012, z0, z1, "ore_silver", 2)
    if junction:
        p.box(-0.1, 0.1, 0.0, 0.12, -0.1, 0.1, "plaster", 3, top=4)
        p.box(-0.03, 0.03, 0.12, 0.125, -0.03, 0.03, "berry", 4)


def conduit_exotic(p: Prop, rng: random.Random, arms):
    # A low white channel set flush in the ground with a lit seam down it, meeting at a round lit hub.
    junction = not _straight(arms)
    start = 0.07 if junction else 0.0
    for d in arms:
        x0, x1, z0, z1 = _rect(d, start, 0.5, -0.04, 0.04)
        p.box(x0, x1, 0.0, 0.025, z0, z1, "plaster", 4)
        x0, x1, z0, z1 = _rect(d, start, 0.5, -0.012, 0.012)
        p.box(x0, x1, 0.025, 0.03, z0, z1, "blueprint", 4)
    if junction:
        p.cyl_y(0.0, 0.0, 0.1, 0.0, 0.05, "plaster", 4, seg=12)
        p.cyl_y(0.0, 0.0, 0.07, 0.05, 0.06, "blueprint", 4, seg=12)


FAMILIES = {
    "IrrigationChannel": _make(channel_piece(Farming())),
    "IrrigationChannel_Bronze": _make(channel_piece(Bronze())),
    "IrrigationChannel_Classical": _make(channel_piece(Classical())),
    "IrrigationChannel_Medieval": _make(channel_piece(Medieval())),
    "IrrigationChannel_Industrial": _make(channel_piece(Industrial())),
    "IrrigationChannel_Information": _make(channel_piece(Information())),
    "IrrigationChannel_Exotic": _make(channel_piece(Exotic())),
    "PowerConduit": _make(conduit_industrial),
    "PowerConduit_Information": _make(conduit_information),
    "PowerConduit_Exotic": _make(conduit_exotic),
}
