"""The town's great work, stage by stage (`MonumentSite`, `MonumentFoundations`, `MonumentWalls`, `Monument`).

The great work (simWorld's GreatWorks system, Medieval age) is one wonder a town raises over many seasons on a
5 x 5 site; each finished stage stands in the place of the one before. The real-life blueprint is the great stone
church or hall a medieval town built over generations, with its stout tower at the front: the ground set out with
stakes and cords, then deep footings, then walls racked back course by course inside timber scaffolding with a
treadwheel crane lifting the stone, then the roofed work. Nothing here is taken from any game's look.

Authored like recipes/storage_forms.py: Unity axes, x across, y up, z along, footprint centred on the origin
(`centred`) and resting on y = 0. The front, with the tower and its great door, is the -z side (Blender +Y). The
plan is the same in every stage, so the stages read as one building rising: a square tower (x +-0.95, z -2.25 to
-0.35) and a nave behind it (x +-1.35, z -0.35 to 2.2), on a paved plinth that fills the site to +-2.4.

- MonumentSite: the levelled ground, staked at every corner of the plan, cords between the stakes and down the
  middle line, rough stone carted in and a stack of logs for scaffolding.
- MonumentFoundations: the deep footings laid as a low wall around the plan, wider than the walls they will carry,
  the plinth stones laid under the tower, the first scaffold poles at the tower corners, shear legs over the
  footing, stone piled ready and a mortar trough.
- MonumentWalls: the walls part-built and open to the sky, their tops racked back in steps the way masons leave a
  course to bond the next, window openings left between the buttresses, putlog scaffolding with plank decks along
  one side and round the tower, and a treadwheel crane beside the tower with a stone on its rope.
- Monument: the finished work, settlement register (hard edges, dark trim): a buttressed nave under a steep roof
  with lancet windows and a rose window in its back gable, and the tower in front with string courses, clasping
  buttresses, belfry louvres, a corbelled parapet with corner pinnacles and a spire. Variants change the roof (a slate,
  b and d clay tile, c lead) and the spire (b and c eight-sided, a and d four-sided).

Every stage stays under 4 units tall, the height the Host's chunk culling box reaches (MapRenderer
ChunkCullHeight), so none is culled while its top is still on screen; the spire's finial stops at 3.97.
"""

from __future__ import annotations

import random

from recipes.era_props import Prop as _Prop
from recipes.era_props import _jitter, _rod
from recipes.storage_forms import hip_roof


class Prop(_Prop):
    """A building authored on its exact footprint: the builder keeps the origin at the footprint's centre."""

    centred = True


# The plan, shared by every stage.
SITE = 2.4                      # the paved plinth / levelled ground, half-width
PLINTH = 0.18                   # plinth top
TX, TZ0, TZ1 = 0.95, -2.25, -0.35   # tower half-width and z extent
NX, NZ0, NZ1 = 1.35, -0.35, 2.2     # nave half-width and z extent
WALL = 0.2                      # wall thickness
BUTTRESS_Z = (0.25, 1.0, 1.75)  # nave buttresses along each long side
WINDOW_Z = (0.62, 1.38)         # nave windows, between the buttresses
CORD = "thatch"                 # hemp cord and rope
MASONRY, DRESSING, BASE = "stone_wall", "limestone", "granite"


# ---- small shared pieces ------------------------------------------------------------------------------


def _plinth(p: Prop) -> None:
    """A paved plinth over the whole site, a step at its edge."""
    p.box(-SITE, SITE, 0.0, 0.1, -SITE, SITE, BASE, 2, top=2)
    p.box(-SITE + 0.12, SITE - 0.12, 0.1, PLINTH, -SITE + 0.12, SITE - 0.12, BASE, 2, top=3)


def _stake(p: Prop, x: float, z: float, h: float = 0.32) -> None:
    p.cyl_y(x, z, 0.025, 0.0, h, "wood_pale", 2, seg=4, r1=0.018)


def _cord(p: Prop, a: tuple[float, float], b: tuple[float, float], y: float) -> None:
    """A cord stretched between two stakes, along x or along z."""
    (x0, z0), (x1, z1) = a, b
    t = 0.008
    if abs(z1 - z0) < 1e-6:
        p.box(min(x0, x1), max(x0, x1), y - t, y + t, z0 - t, z0 + t, CORD, 3)
    else:
        p.box(x0 - t, x0 + t, y - t, y + t, min(z0, z1), max(z0, z1), CORD, 3)


def _rubble(p: Prop, rng: random.Random, cx: float, cz: float, y0: float, n: int, size: float = 0.22) -> None:
    """A heap of rough stone as carted from the quarry: a few big pieces, smaller ones on top."""
    for k in range(n):
        layer = 0 if k < n // 2 else (1 if k < n - 1 else 2)
        s = size * rng.uniform(0.7, 1.0) * (1.0, 0.8, 0.65)[layer]
        spread = (0.26, 0.15, 0.04)[layer]
        x, z = cx + _jitter(rng, spread), cz + _jitter(rng, spread)
        y = y0 + layer * size * 0.45
        stone = rng.choice((BASE, BASE, DRESSING))
        p.rock(rng, x, y, z, s, s * 0.7, s * rng.uniform(0.8, 1.2), stone, rng.randint(1, 3))


def _blocks(p: Prop, rng: random.Random, cx: float, cz: float, y0: float, rows: int, along_x: bool = True) -> None:
    """Dressed blocks stacked in a pile, each course one block shorter, ready for the wall."""
    bw, bh, bd = 0.24, 0.13, 0.17
    for r in range(rows):
        n = rows - r + 1
        for k in range(n):
            o = (k - (n - 1) / 2) * (bw + 0.015)
            if along_x:
                x0, z0 = cx + o - bw / 2, cz - bd / 2
                p.box(x0, x0 + bw, y0 + r * bh, y0 + (r + 1) * bh, z0, z0 + bd, DRESSING, rng.randint(2, 3), top=3)
            else:
                x0, z0 = cx - bd / 2, cz + o - bw / 2
                p.box(x0, x0 + bd, y0 + r * bh, y0 + (r + 1) * bh, z0, z0 + bw, DRESSING, rng.randint(2, 3), top=3)


def _logs(p: Prop, rng: random.Random, cx: float, cz: float, y0: float, length: float = 1.2) -> None:
    """Scaffold poles and timber stacked on two bearers, ready to be put up."""
    for x in (cx - length * 0.35, cx + length * 0.35):
        p.box(x - 0.05, x + 0.05, y0, y0 + 0.06, cz - 0.22, cz + 0.22, "timber_dark", 1)
    r = 0.045
    for row in range(2):
        for k in range(4 - row):
            z = cz - 0.15 + (k + row * 0.5) * 0.1
            p.cyl_x(cx - length / 2 + _jitter(rng, 0.05), cx + length / 2 + _jitter(rng, 0.05),
                    y0 + 0.06 + r + row * 0.08, z, r, "bark", rng.choice((1, 2, 2)), seg=5)


def _trough(p: Prop, x: float, z: float, y0: float) -> None:
    """A mason's mortar trough: a plank box with lime mortar in it."""
    p.box(x - 0.28, x + 0.28, y0, y0 + 0.14, z - 0.16, z + 0.16, "plank", 1, top=2)
    p.box(x - 0.24, x + 0.24, y0 + 0.14, y0 + 0.15, z - 0.12, z + 0.12, "plaster", 2)


def _pole(p: Prop, x: float, z: float, y0: float, y1: float) -> None:
    p.cyl_y(x, z, 0.028, y0, y1, "wood_pale", 2, seg=4)


def _lancet_x(p: Prop, x0: float, x1: float, z: float, y0: float, y1: float, half: float, swatch: str, shade: int):
    """A pointed (lancet) shape on a face along z: profile in (z, y), pushed through x0..x1."""
    spring = y1 - half * 1.6
    prof = [(z - half, y0), (z + half, y0), (z + half, spring), (z, y1), (z - half, spring)]
    p.prism_x(x0, x1, prof, swatch, [shade])


def _lancet_z(p: Prop, z0: float, z1: float, x: float, y0: float, y1: float, half: float, swatch: str, shade: int):
    """A pointed shape on a face along x: profile in (x, y), pushed through z0..z1."""
    spring = y1 - half * 1.6
    prof = [(x - half, y0), (x + half, y0), (x + half, spring), (x, y1), (x - half, spring)]
    p.prism_z(z0, z1, prof, swatch, [shade])


def _gable_roof_z(p: Prop, z0: float, z1: float, d: float, y0: float, h: float, swatch: str, shade: int,
                  thick: float = 0.08) -> None:
    """A gabled roof with its ridge along z and eaves at x = +-d, as a solid slab."""
    prof = [(-d, y0), (-d, y0 + thick), (0.0, y0 + h + thick), (d, y0 + thick), (d, y0), (0.0, y0 + h)]
    p.prism_z(z0, z1, prof, swatch, [max(0, shade - 2), shade + 1, shade, max(0, shade - 1), max(0, shade - 2),
                                     shade])


# ---- MonumentSite: staked, corded, stone carted in ------------------------------------------------------


def monument_site(rng: random.Random) -> Prop:
    p = Prop()
    # The levelled ground, scraped back to bare earth.
    p.box(-SITE, SITE, 0.0, 0.03, -SITE, SITE, "soil", 2, top=3)
    y = 0.03
    # Stakes at every corner of the plan, and the cords run between them at knee height.
    corners = [(-TX, TZ0), (TX, TZ0), (TX, TZ1), (-TX, TZ1), (-NX, NZ1), (NX, NZ1), (-NX, NZ0), (NX, NZ0)]
    for x, z in corners:
        _stake(p, x, z, y + 0.3)
    cy = y + 0.2
    _cord(p, (-TX, TZ0), (TX, TZ0), cy)
    _cord(p, (-TX, TZ0), (-TX, TZ1), cy)
    _cord(p, (TX, TZ0), (TX, TZ1), cy)
    _cord(p, (-NX, NZ0), (NX, NZ0), cy)
    _cord(p, (-NX, NZ0), (-NX, NZ1), cy)
    _cord(p, (NX, NZ0), (NX, NZ1), cy)
    _cord(p, (-NX, NZ1), (NX, NZ1), cy)
    # The middle line, from a stake beyond the front to one beyond the back, that the whole work is set out from.
    _stake(p, 0.0, -SITE + 0.08, y + 0.36)
    _stake(p, 0.0, SITE - 0.08, y + 0.36)
    _cord(p, (0.0, -SITE + 0.08), (0.0, SITE - 0.08), y + 0.26)
    # Rough stone carted in, heaped outside the lines, and a stack of logs for the scaffolds to come.
    side = rng.choice((-1, 1))
    _rubble(p, rng, side * 1.85, 1.6 + _jitter(rng, 0.2), y, rng.randint(8, 10), size=0.3)
    _rubble(p, rng, -side * 1.85, -1.5 + _jitter(rng, 0.2), y, rng.randint(6, 8), size=0.28)
    if rng.random() < 0.6:
        _rubble(p, rng, side * 1.85, -0.3 + _jitter(rng, 0.25), y, rng.randint(4, 6), size=0.24)
    _blocks(p, rng, -side * 1.85, 0.0 + _jitter(rng, 0.2), y, 2, along_x=False)
    _logs(p, rng, -side * 1.75, 1.2 + _jitter(rng, 0.3), y, length=1.1)
    return p


# ---- MonumentFoundations: footings and plinth, first poles, shear legs -----------------------------------


def _footing_ring(p: Prop, x0: float, x1: float, z0: float, z1: float, t: float, h: float, open_side=None) -> None:
    """A rectangle of footing wall, `t` thick and `h` high, inside x0..x1, z0..z1."""
    sides = {
        "-z": (x0, x1, z0, z0 + t),
        "+z": (x0, x1, z1 - t, z1),
        "-x": (x0, x0 + t, z0 + t, z1 - t),
        "+x": (x1 - t, x1, z0 + t, z1 - t),
    }
    for name, (a, b, c, d) in sides.items():
        if name != open_side:
            p.box(a, b, 0.0, h, c, d, MASONRY, 2, top=3)


def monument_foundations(rng: random.Random) -> Prop:
    p = Prop()
    p.box(-SITE, SITE, 0.0, 0.03, -SITE, SITE, "soil", 1, top=2)
    # The deep footings, wider than the walls they carry, brought up to the plinth.
    ft, fh = 0.34, PLINTH + 0.06
    _footing_ring(p, -NX - 0.07, NX + 0.07, NZ0, NZ1 + 0.07, ft, fh, open_side="-z")
    # Buttress pads, out from the long sides.
    for z in BUTTRESS_Z:
        for s in (-1, 1):
            p.box(min(s * NX, s * (NX + 0.42)), max(s * NX, s * (NX + 0.42)), 0.0, fh, z - 0.17, z + 0.17, MASONRY, 2,
                  top=3)
    # The tower stands on a solid raft: its plinth stones laid, and the first courses of its walls begun.
    p.box(-TX - 0.12, TX + 0.12, 0.0, fh, TZ0 - 0.12, TZ1, BASE, 2, top=3)
    first = fh + 0.22
    for x0, x1, z0, z1 in ((-TX, TX, TZ0, TZ0 + WALL), (-TX, -TX + WALL, TZ0, TZ1), (TX - WALL, TX, TZ0, TZ1)):
        p.box(x0, x1, fh, first, z0, z1, MASONRY, 2, top=3)
    # A corner of the tower one course higher, where the masons started.
    cx = rng.choice((-1, 1))
    p.box(min(cx * TX, cx * (TX - 0.55)), max(cx * TX, cx * (TX - 0.55)), first, first + 0.14, TZ0, TZ0 + WALL,
          DRESSING, 3)
    # The first scaffold poles at the tower's corners, with one ledger and a deck on the started side.
    for x in (-TX - 0.28, TX + 0.28):
        for z in (TZ0 - 0.2, TZ1 + 0.05):
            _pole(p, x, z, 0.03, 1.45)
    p.cyl_z(TZ0 - 0.2, TZ1 + 0.05, cx * (TX + 0.28), 0.85, 0.022, "wood_pale", 2, seg=4)
    p.box(min(cx * (TX + 0.06), cx * (TX + 0.36)), max(cx * (TX + 0.06), cx * (TX + 0.36)), 0.86, 0.9,
          TZ0 - 0.2, TZ1, "plank", 2, top=3)
    # Shear legs over the nave footing: two poles lashed at the top, a rope and a stone on it.
    sx, sz = -cx * 0.7, 1.0 + _jitter(rng, 0.25)
    top = (sx, 1.55, sz)
    _rod(p, (sx - 0.45, 0.03, sz - 0.12), top, 0.022, "wood_pale", 2)
    _rod(p, (sx + 0.45, 0.03, sz + 0.12), top, 0.022, "wood_pale", 2)
    _rod(p, (sx, 0.03, sz + 0.75), top, 0.02, "wood_pale", 1)
    p.box(sx - 0.007, sx + 0.007, 0.55, 1.55, sz - 0.007, sz + 0.007, CORD, 3)
    p.box(sx - 0.13, sx + 0.13, 0.36, 0.55, sz - 0.1, sz + 0.1, DRESSING, 3)
    # Stone piled ready: dressed blocks by the tower, rough stone at the back, and the mortar trough.
    _blocks(p, rng, -cx * 1.85, -1.4 + _jitter(rng, 0.2), 0.03, 3, along_x=False)
    _rubble(p, rng, cx * 1.85, 1.7 + _jitter(rng, 0.2), 0.03, rng.randint(5, 7))
    _blocks(p, rng, -cx * 1.9, 1.75, 0.03, 2, along_x=False)
    _trough(p, cx * 1.85, 0.3 + _jitter(rng, 0.2), 0.03)
    return p


# ---- MonumentWalls: racked-back walls, scaffolds, treadwheel crane ---------------------------------------


def _racked_wall_x(p: Prop, x0: float, x1: float, z0: float, z1: float, y0: float, tops: list[float]) -> None:
    """A wall along x whose top steps between heights, the way masons rack a course back."""
    n = len(tops)
    for k, h in enumerate(tops):
        a = x0 + (x1 - x0) * k / n
        b = x0 + (x1 - x0) * (k + 1) / n
        p.box(a, b, y0, h, z0, z1, MASONRY, 2, top=3)


def _nave_side_wall(p: Prop, s: int, y0: float, top: float, rng: random.Random) -> None:
    """One long nave wall (x = s * NX), solid between window openings left from the sill up."""
    x0, x1 = sorted((s * NX, s * (NX - WALL)))
    sill = y0 + 0.55
    edges = [NZ0 + WALL]
    for z in WINDOW_Z:
        edges += [z - 0.13, z + 0.13]
    edges.append(NZ1 - WALL)
    for i in range(0, len(edges) - 1):
        za, zb = edges[i], edges[i + 1]
        h = top + _jitter(rng, 0.06) if i % 2 == 0 else sill
        # The top of each pier steps back toward the front, where the work started.
        if i % 2 == 0:
            h -= 0.1 * (i // 2)
        p.box(x0, x1, y0, h, za, zb, MASONRY, 2, top=3)
        if i % 2 == 1:
            # The dressed sill stone under the opening.
            p.box(x0 - 0.02, x1 + 0.02, sill, sill + 0.04, za, zb, DRESSING, 3)


def _scaffold_x(p: Prop, s: int, z0: float, z1: float, levels: list[float], y0: float, out: float) -> None:
    """Putlog scaffolding along a wall at x = s * out: standards, ledgers and a plank deck at each level."""
    n = max(2, int(round((z1 - z0) / 0.6)))
    xs = s * out
    for k in range(n + 1):
        _pole(p, xs, z0 + (z1 - z0) * k / n, y0, levels[-1] + 0.45)
    for y in levels:
        p.cyl_z(z0, z1, xs, y, 0.02, "wood_pale", 2, seg=4)
        a, b = sorted((xs, xs - s * 0.3))
        p.box(a, b, y + 0.01, y + 0.045, z0 + 0.05, z1 - 0.05, "plank", 2, top=3)
    # A diagonal brace and a ladder up to the first deck.
    _rod(p, (xs, y0, z0), (xs, levels[-1], z1), 0.016, "wood_pale", 1)
    lx = xs + s * 0.1
    for dz in (-0.1, 0.1):
        _rod(p, (lx, y0, z1 - 0.3 + dz), (lx - s * 0.08, levels[0] + 0.4, z1 - 0.3 + dz), 0.014, "wood_pale", 2)
    for r in range(4):
        yy = y0 + 0.15 + r * (levels[0] + 0.2 - y0) / 4
        p.box(lx - 0.012 - s * 0.02 * r, lx + 0.012 - s * 0.02 * r, yy, yy + 0.02, z1 - 0.42, z1 - 0.18, "wood_pale", 2)


def _scaffold_z(p: Prop, s: int, x0: float, x1: float, levels: list[float], y0: float, out: float,
                deck: float = 0.3) -> None:
    """Putlog scaffolding along a wall at z = out (front or back), its decks reaching `deck` toward the wall."""
    n = max(2, int(round((x1 - x0) / 0.6)))
    zs = out
    for k in range(n + 1):
        _pole(p, x0 + (x1 - x0) * k / n, zs, y0, levels[-1] + 0.45)
    for y in levels:
        p.cyl_x(x0, x1, y, zs, 0.02, "wood_pale", 2, seg=4)
        a, b = sorted((zs, zs - s * deck))
        p.box(x0 + 0.05, x1 - 0.05, y + 0.01, y + 0.045, a, b, "plank", 2, top=3)
    _rod(p, (x0, y0, zs), (x1, levels[-1], zs), 0.016, "wood_pale", 1)


def _treadwheel_crane(p: Prop, rng: random.Random, s: int, y0: float) -> None:
    """A treadwheel crane beside the tower: the great wheel in its frame, a jib reaching over the wall, the rope
    and a stone being lifted."""
    cx, cz = s * 1.85, -1.55
    r, w = 0.5, 0.17
    # The wheel, its rim and spokes read as one drum, and the axle through the frame.
    p.cyl_x(cx - w, cx + w, y0 + 0.08 + r, cz, r, "plank", 2, seg=12)
    p.cyl_x(cx - w - 0.02, cx + w + 0.02, y0 + 0.08 + r, cz, r * 0.18, "timber_dark", 0, seg=6)
    ay = y0 + 0.08 + r
    # The A-frames each side of the wheel, on sole-plates.
    for dx in (-w - 0.08, w + 0.08):
        x = cx + dx
        p.box(x - 0.05, x + 0.05, y0, y0 + 0.07, cz - 0.6, cz + 0.6, "timber_dark", 1)
        _rod(p, (x, y0 + 0.07, cz - 0.55), (x, ay + 0.05, cz), 0.03, "plank", 1)
        _rod(p, (x, y0 + 0.07, cz + 0.55), (x, ay + 0.05, cz), 0.03, "plank", 1)
    # The jib: a mast from the frame, the boom leaning in over the tower wall.
    mast_top = (cx, ay + 1.15, cz + 0.05)
    _rod(p, (cx, ay + 0.05, cz + 0.05), mast_top, 0.035, "timber_dark", 1)
    tip = (s * (TX - 0.35), 2.85, cz + 0.1)
    _rod(p, (cx, ay + 0.6, cz + 0.05), tip, 0.03, "timber_dark", 1)
    _rod(p, mast_top, tip, 0.01, CORD, 3)
    # The rope hangs from the tip; a block of stone on it, swung just clear of the wall top.
    hang = 2.85 - rng.uniform(0.55, 0.8)
    tx, _, tz = tip
    p.box(tx - 0.008, tx + 0.008, hang + 0.12, 2.85, tz - 0.008, tz + 0.008, CORD, 3)
    p.box(tx - 0.13, tx + 0.13, hang - 0.06, hang + 0.12, tz - 0.1, tz + 0.1, DRESSING, 3)


def monument_walls(rng: random.Random) -> Prop:
    p = Prop()
    _plinth(p)
    y0 = PLINTH
    # The tower, its four walls raised to about two-thirds, racked back at the top.
    t_top = 1.95
    _racked_wall_x(p, -TX, TX, TZ0, TZ0 + WALL, y0,
                   [t_top - 0.14, t_top, t_top, t_top - 0.14] if rng.random() < 0.5 else [t_top, t_top, t_top - 0.14,
                                                                                         t_top - 0.28])
    p.box(-TX, TX, y0, t_top - 0.28, TZ1 - WALL, TZ1, MASONRY, 2, top=3)
    for s in (-1, 1):
        a, b = sorted((s * TX, s * (TX - WALL)))
        p.box(a, b, y0, t_top, TZ0 + WALL, TZ1 - WALL, MASONRY, 2, top=3)
        # Clasping buttresses at the tower's front corners, risen with the walls.
        p.box(min(s * TX, s * (TX + 0.16)), max(s * TX, s * (TX + 0.16)), y0, t_top - 0.35, TZ0 - 0.16, TZ0 + 0.3,
              MASONRY, 2, top=3)
    # The great door's opening, framed in dressed stone, and its arch already turned.
    p.box(-0.32, 0.32, y0, y0 + 1.0, TZ0 - 0.03, TZ0 + WALL + 0.01, "timber_dark", 0)
    _lancet_z(p, TZ0 - 0.04, TZ0 + 0.02, 0.0, y0 + 0.95, y0 + 1.35, 0.36, DRESSING, 3)
    # A string course laid round the tower at its first stage.
    p.box(-TX - 0.03, TX + 0.03, 1.2, 1.26, TZ0 - 0.03, TZ1, DRESSING, 3)
    # The nave: long walls standing to the sills and above between the window openings, the back wall lower.
    nave_top = 1.3
    for s in (-1, 1):
        _nave_side_wall(p, s, y0, nave_top, rng)
        for k, z in enumerate(BUTTRESS_Z):
            h = nave_top - 0.05 - 0.12 * k
            p.box(min(s * NX, s * (NX + 0.38)), max(s * NX, s * (NX + 0.38)), y0, h, z - 0.15, z + 0.15, MASONRY, 2,
                  top=3)
    _racked_wall_x(p, -NX, NX, NZ1 - WALL, NZ1, y0, [0.75, 0.95, 0.95, 0.6])
    for s in (-1, 1):
        p.box(min(s * NX, s * (NX + 0.3)), max(s * NX, s * (NX + 0.3)), y0, 0.85, NZ1 - 0.3, NZ1, MASONRY, 2, top=3)
    # Scaffolding along one long side, and round the tower's front and the crane's side.
    side = rng.choice((-1, 1))
    _scaffold_x(p, side, NZ0 + 0.2, NZ1 - 0.1, [0.75, 1.3], y0, NX + 0.5)
    # The front one stands just inside the site's edge, its decks bridging the gap to the wall.
    _scaffold_z(p, -1, -TX - 0.3, TX + 0.3, [0.85, 1.55], y0, TZ0 - 0.2, deck=0.18)
    _scaffold_x(p, -side, TZ0 - 0.1, TZ1 - 0.05, [0.85, 1.55], y0, TX + 0.3)
    # The treadwheel crane stands on the tower's other side, lifting stone onto the wall.
    _treadwheel_crane(p, rng, side, y0)
    # Stone and timber on hand, and the mortar trough.
    _blocks(p, rng, -side * 1.95, 1.8 + _jitter(rng, 0.15), y0, 3, along_x=False)
    _blocks(p, rng, side * 0.0 + _jitter(rng, 0.3), 1.5, y0, 2)
    _rubble(p, rng, side * 1.95, 1.9, y0, rng.randint(4, 6), size=0.2)
    _trough(p, -side * 1.95, 0.25 + _jitter(rng, 0.2), y0)
    return p


# ---- Monument: the finished work ---------------------------------------------------------------------------


# Each variant's roof and spire, so all three roofs appear: (roof swatch, eight-sided spire).
LOOKS = (("glass", False), ("roof_tile", True), (MASONRY, True), ("roof_tile", False))  # slate, tile, lead, tile


def monument(rng: random.Random, variant: int = 0) -> Prop:
    p = Prop()
    _plinth(p)
    y0 = PLINTH
    roof, octagonal = LOOKS[variant % len(LOOKS)]

    # -- the nave: walls, buttresses, lancets, the steep roof and its back gable
    nave_h = 1.55
    p.box(-NX, NX, y0, nave_h, NZ0, NZ1, MASONRY, 2, top=2)
    p.box(-NX - 0.03, NX + 0.03, y0, y0 + 0.16, NZ0, NZ1 + 0.03, DRESSING, 2)          # a plinth course
    for s in (-1, 1):
        for z in BUTTRESS_Z + (NZ1 - 0.15,):
            # A buttress stepped once, with a sloped dressed cap at each step.
            xo = s * NX
            p.prism_z(z - 0.15, z + 0.15, [(xo, y0), (xo + s * 0.4, y0), (xo + s * 0.4, 0.8), (xo + s * 0.25, 0.95),
                                           (xo + s * 0.25, nave_h - 0.12), (xo, nave_h)] if s > 0 else
                      [(xo - 0.25, nave_h - 0.12), (xo - 0.25, 0.95), (xo - 0.4, 0.8), (xo - 0.4, y0), (xo, y0),
                       (xo, nave_h)], MASONRY, [2])
        for z in WINDOW_Z:
            x0, x1 = sorted((s * NX, s * (NX + 0.025)))
            _lancet_x(p, x0, x1, z, 0.65, 1.38, 0.13, "glass", 1)
            x0, x1 = sorted((s * NX, s * (NX + 0.04)))
            p.box(x0, x1, 0.6, 0.65, z - 0.17, z + 0.17, DRESSING, 3)                 # the sill
    # Dark trim: the wall-plate under the eaves along both long sides.
    for s in (-1, 1):
        a, b = sorted((s * NX, s * (NX + 0.06)))
        p.box(a, b, nave_h - 0.1, nave_h, NZ0, NZ1, "timber_dark", 0)
    rh = 1.15
    _gable_roof_z(p, NZ0 + 0.05, NZ1 + 0.12, NX + 0.2, nave_h, rh, roof, 2)
    # The back gable in stone, with a parapet coping and a rose window.
    p.prism_z(NZ1 - 0.1, NZ1, [(-NX, nave_h), (NX, nave_h), (0.0, nave_h + rh * NX / (NX + 0.2))], MASONRY, [2])
    p.prism_z(NZ1, NZ1 + 0.14, [(-NX - 0.06, nave_h), (-NX + 0.08, nave_h), (0.0, nave_h + rh + 0.02),
                                (NX - 0.08, nave_h), (NX + 0.06, nave_h), (0.0, nave_h + rh + 0.16)], DRESSING, [3])
    p.cyl_z(NZ1 - 0.01, NZ1 + 0.03, 0.0, nave_h + 0.45, 0.24, DRESSING, 3, seg=10)
    p.cyl_z(NZ1 + 0.02, NZ1 + 0.05, 0.0, nave_h + 0.45, 0.18, "glass", 1, seg=10)
    # The back wall below the gable: a tall east window.
    _lancet_z(p, NZ1, NZ1 + 0.025, 0.0, 0.55, 1.4, 0.2, "glass", 1)
    # A small cross on the gable's peak.
    gy = nave_h + rh + 0.16
    p.box(-0.02, 0.02, gy, gy + 0.22, NZ1 + 0.05, NZ1 + 0.09, "iron", 0)
    p.box(-0.08, 0.08, gy + 0.12, gy + 0.16, NZ1 + 0.05, NZ1 + 0.09, "iron", 0)

    # -- the tower: square, in three stages, at the front
    t_h = 2.85
    p.box(-TX, TX, y0, t_h, TZ0, TZ1, MASONRY, 2, top=2)
    p.box(-TX - 0.03, TX + 0.03, y0, y0 + 0.16, TZ0 - 0.03, TZ1, DRESSING, 2)
    # String courses marking the stages.
    for y in (1.2, 2.08):
        p.box(-TX - 0.035, TX + 0.035, y, y + 0.06, TZ0 - 0.035, TZ1 + 0.035, DRESSING, 3)
    # Clasping buttresses at the four corners, set back at each stage.
    for sx in (-1, 1):
        for sz, zc in ((-1, TZ0), (1, TZ1)):
            for y_a, y_b, o in ((y0, 1.2, 0.17), (1.2, 2.08, 0.11), (2.08, t_h - 0.05, 0.06)):
                xa, xb = sorted((sx * (TX - 0.25), sx * (TX + o)))
                za, zb = sorted((zc - sz * 0.25, zc + sz * o))
                p.box(xa, xb, y_a, y_b, za, zb, MASONRY, 3 if o < 0.1 else 2, top=3)
    # The great door: a dark timber leaf in a deep dressed arch, iron straps.
    zf = TZ0
    _lancet_z(p, zf - 0.05, zf + 0.01, 0.0, y0, y0 + 1.1, 0.4, DRESSING, 3)
    _lancet_z(p, zf - 0.07, zf - 0.04, 0.0, y0, y0 + 1.0, 0.3, "timber_dark", 0)
    for y in (0.45, 0.8):
        p.box(-0.28, 0.28, y, y + 0.03, zf - 0.08, zf - 0.06, "iron", 0)
    # A window over the door at the second stage.
    _lancet_z(p, zf - 0.03, zf, 0.0, 1.45, 1.92, 0.12, "glass", 1)
    # Belfry openings, two to a face, with dark louvres.
    for k in (-0.28, 0.28):
        _lancet_z(p, zf - 0.03, zf, k, 2.18, 2.7, 0.12, "timber_dark", 0)
        _lancet_z(p, TZ1, TZ1 + 0.03, k, 2.18, 2.7, 0.12, "timber_dark", 0)
        for s in (-1, 1):
            x0, x1 = sorted((s * TX, s * (TX + 0.03)))
            _lancet_x(p, x0, x1, (TZ0 + TZ1) / 2 + k, 2.18, 2.7, 0.12, "timber_dark", 0)
    # The corbelled parapet: a projecting course, a solid parapet over it, and pinnacles at the corners.
    zc = (TZ0 + TZ1) / 2
    hw = TX + 0.07
    p.box(-hw, hw, t_h - 0.06, t_h + 0.02, zc - hw, zc + hw, DRESSING, 3, top=3)
    ph = t_h + 0.2
    for a, b, c, d in ((-hw, hw, zc - hw, zc - hw + 0.1), (-hw, hw, zc + hw - 0.1, zc + hw),
                       (-hw, -hw + 0.1, zc - hw + 0.1, zc + hw - 0.1), (hw - 0.1, hw, zc - hw + 0.1, zc + hw - 0.1)):
        p.box(a, b, t_h + 0.02, ph, c, d, MASONRY, 3, top=3)
    for sx in (-1, 1):
        for sz in (-1, 1):
            x, z = sx * (hw - 0.07), zc + sz * (hw - 0.07)
            p.box(x - 0.08, x + 0.08, ph, ph + 0.1, z - 0.08, z + 0.08, DRESSING, 3)
            p.cyl_y(x, z, 0.08, ph + 0.1, ph + 0.48, DRESSING, 3, seg=4, r1=0.0)
    # The spire rising from inside the parapet: four-sided or eight-sided, roofed like the nave, to an iron finial.
    s_base, s_top = t_h + 0.02, 3.8
    if octagonal:
        p.cyl_y(0.0, zc, 0.78, s_base, s_top, roof, 2, seg=8, r1=0.03, top=2)
    else:
        b0 = len(p.verts)
        hip_roof(p, 0.8, 0.8, s_base, s_top - s_base, 0.0, roof, 2)
        p.verts = p.verts[:b0] + [(x, y, z + zc) for x, y, z in p.verts[b0:]]
    p.cyl_y(0.0, zc, 0.025, s_top - 0.02, 3.97, "iron", 0, seg=4)
    p.cyl_y(0.0, zc, 0.06, 3.82, 3.86, "copper", 3, seg=6)
    return p


monument.per_variant = True

FAMILIES = {
    "MonumentSite": monument_site,
    "MonumentFoundations": monument_foundations,
    "MonumentWalls": monument_walls,
    "Monument": monument,
}
