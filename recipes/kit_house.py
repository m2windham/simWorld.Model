"""House kit pieces: roof coverings, ridges, gable trim, a chimney and wall dressing (windows, corner posts).

Kit pieces are not defName families. The Host lays them itself over the houses it already draws
(`Assets/Scripts/RoofKit.cs` in simWorld.Host), so they live in `Resources/Kits/House`, not
`Resources/Models`, and they are authored in a *kit frame* the Host scales to fit, not on a 1x1 cell.

Every piece is authored here in **Unity's** axes (x right, y up, z forward) through `U()`, which maps a
Unity point to Blender for the exporter (Blender (bx, by, bz) arrives in Unity as (-bx, bz, -by)).
Pieces are symmetric in x, so the handedness of that flip never shows.

Kit frames, in Unity units before the Host's placement matrix:

- `*_Slope`  one bay of roof covering: x in [-0.5, 0.5] along the ridge, z in [0, 1] up the slope
  (eave at z = 0), y outward from the roof plane, 0 at the plane. The Host stretches x to the bay's
  length and z to the slope's length, and leaves y alone, so thickness stays true.
- `*_Ridge`  one bay of ridge cap: x in [-0.5, 0.5], centred on the ridge line at y = 0, z across it.
- `Kit_Roof_Barge`  the gable's edge board: thin in x, z in [0, 1] up the slope, y outward.
- `Kit_Roof_Gable_*`  the gable end wall: x in [-0.5, 0.5] across the house, y in [0, 1] to the apex,
  thin in z; the Host scales x and y to the gable under the roof.
- `Kit_Chimney`  a stack 1.6 tall from y = 0; the Host scales y so its top clears the ridge.
- `Kit_Wall_*`  dressing on one wall face: x in [-0.5, 0.5] along the face, y up from the ground,
  z outward from the face (0 = the face). `Kit_Wall_CornerPost` is centred on the corner instead.

Colour is per face, by palette swatch and shade (0 darkest .. 4 lightest), as UVs into Palette.png,
so every piece draws with the shared M_Palette material.
"""

from __future__ import annotations

import math
import random


class Builder:
    """A closed-solid mesh in Unity axes: vertices, and faces each with a swatch and a shade."""

    def __init__(self) -> None:
        self.verts: list[tuple[float, float, float]] = []
        self.faces: list[tuple[list[int], str, int]] = []

    def v(self, x: float, y: float, z: float) -> int:
        self.verts.append((x, y, z))
        return len(self.verts) - 1

    def face(self, idx: list[int], swatch: str, shade: int) -> None:
        self.faces.append((idx, swatch, shade))

    def box(self, x0, x1, y0, y1, z0, z1, swatch, shade=2, top=None, front=None):
        """An axis-aligned box; `top` and `front` (the -z face) may take their own shade."""
        p = [self.v(x, y, z) for z in (z0, z1) for y in (y0, y1) for x in (x0, x1)]
        # index: x + 2y + 4z
        self.face([p[0], p[1], p[3], p[2]], swatch, shade if front is None else front)  # z0
        self.face([p[4], p[6], p[7], p[5]], swatch, shade)  # z1
        self.face([p[0], p[4], p[5], p[1]], swatch, max(0, shade - 1))  # y0 underside
        self.face([p[2], p[3], p[7], p[6]], swatch, shade if top is None else top)  # y1 top
        self.face([p[0], p[2], p[6], p[4]], swatch, shade)  # x0
        self.face([p[1], p[5], p[7], p[3]], swatch, shade)  # x1

    def prism_x(self, x0, x1, profile, swatch, shades):
        """Extrude a closed (z, y) profile along x. `shades` is one shade per profile edge; `swatch` is one
        swatch, or one per profile edge (the ends take the first)."""
        n = len(profile)
        sw = [swatch] if isinstance(swatch, str) else list(swatch)
        a = [self.v(x0, y, z) for z, y in profile]
        b = [self.v(x1, y, z) for z, y in profile]
        for i in range(n):
            j = (i + 1) % n
            self.face([a[i], a[j], b[j], b[i]], sw[i % len(sw)], shades[i % len(shades)])
        self.face(list(reversed(a)), sw[0], shades[0])
        self.face(b, sw[0], shades[0])

    def prism_z(self, z0, z1, profile, swatch, shades):
        """Extrude a closed (x, y) profile along z."""
        n = len(profile)
        a = [self.v(x, y, z0) for x, y in profile]
        b = [self.v(x, y, z1) for x, y in profile]
        for i in range(n):
            j = (i + 1) % n
            self.face([a[i], a[j], b[j], b[i]], swatch, shades[i % len(shades)])
        self.face(list(reversed(a)), swatch, shades[0])
        self.face(b, swatch, shades[0])

    def half_cylinder_x(self, x0, x1, r, segments, swatch, shades, y0=0.0):
        """A half cylinder lying along x, flat side down at y0, arched over z = 0."""
        prof = []
        for i in range(segments + 1):
            a = math.pi * i / segments
            prof.append((r * math.cos(a), y0 + r * math.sin(a)))
        self.prism_x(x0, x1, prof, swatch, shades)


# ---------------------------------------------------------------- roofs


def thatch_slope(rng: random.Random) -> Builder:
    """Long-straw thatch: a thick, soft coat laid in three courses, each with a rounded, darker lower
    edge, a little uneven along the bay the way a real coat is, never ruled-straight."""
    b = Builder()
    strips = 2
    for c in range(3):
        z0, z1 = c / 3, (c + 1) / 3 + 0.05
        for s in range(strips):
            x0 = -0.5 + s / strips
            x1 = x0 + 1 / strips
            t = 0.18 + rng.uniform(-0.01, 0.01)
            prof = [(z0, 0.0), (z0, t * 0.55), (z0 + 0.025, t * 0.85), (z0 + 0.07, t), (z1, t * 0.7), (z1, 0.0)]
            # edges: lip, nose, shoulder, coat, back, underside. Weathered straw, not new gold: a
            # thatch a few winters old dulls to a grey-brown (light wattle on the coat, daub where
            # it catches the sky), darkest at the cut ends of each course, where the straw ends
            # face out and hold the damp.
            b.prism_x(x0, x1, prof, ["wattle", "wattle", "daub", "wattle", "wattle", "wattle"], [0, 1, 0, 4, 3, 0])
    return b


def thatch_ridge(rng: random.Random) -> Builder:
    """A wrapped ridge roll with two hazel bands across it, as a ridged thatch is finished."""
    b = Builder()
    b.half_cylinder_x(-0.5, 0.5, 0.17, 6, "wattle", [4, 4, 3, 3, 4, 4, 1], y0=-0.04)
    for xc in (-0.25, 0.25):
        b.half_cylinder_x(xc - 0.03, xc + 0.03, 0.19, 6, "timber_dark", [3], y0=-0.04)
    return b


def tile_slope(rng: random.Random) -> Builder:
    """Clay tiles in three courses, each a row of rounded caps over the pans between them, its
    lower edge lifted where it laps the course below."""
    b = Builder()
    humps = 4
    seg = humps * 4
    for c in range(3):
        z0, z1 = c / 3, (c + 1) / 3 + 0.02
        lift = 0.03
        prof_top = []
        for i in range(seg + 1):
            x = -0.5 + i / seg
            h = 0.03 + 0.06 * abs(math.sin(math.pi * humps * (x + 0.5)))
            prof_top.append((x, h))
        # One solid per course, its top following the curve, its lower edge lifted where it laps.
        lo = [b.v(x, 0.0, z0) for x, _ in prof_top]
        hi0 = [b.v(x, h + lift, z0) for x, h in prof_top]
        lo1 = [b.v(x, 0.0, z1) for x, _ in prof_top]
        hi1 = [b.v(x, h, z1) for x, h in prof_top]
        for i in range(seg):
            hump = (prof_top[i][1] + prof_top[i + 1][1]) * 0.5 > 0.06
            b.face([hi0[i], hi0[i + 1], hi1[i + 1], hi1[i]], "roof_tile", 3 if hump else 1)  # top
            b.face([lo[i], lo[i + 1], hi0[i + 1], hi0[i]], "roof_tile", 1)  # lapped lower edge
            b.face([lo1[i], hi1[i], hi1[i + 1], lo1[i + 1]], "roof_tile", 2)  # upper edge, under the next
        b.face([lo[0], lo1[0], lo1[seg], lo[seg]], "roof_tile", 0)  # underside
        b.face([lo[0], hi0[0], hi1[0], lo1[0]], "roof_tile", 2)
        b.face([lo[seg], lo1[seg], hi1[seg], hi0[seg]], "roof_tile", 2)
    return b


def tile_ridge(rng: random.Random) -> Builder:
    """Half-round ridge tiles, a shade darker than the courses."""
    b = Builder()
    for k in range(2):
        x0 = -0.5 + k * 0.5
        b.half_cylinder_x(x0 + 0.01, x0 + 0.49, 0.1, 6, "roof_tile", [2, 2, 1, 1, 2, 2, 0], y0=-0.03)
    return b


def slate_slope(rng: random.Random) -> Builder:
    """Slates in four courses, broken bond (each course half a slate over), a few a shade off,
    as a real slate roof never is one colour."""
    b = Builder()
    courses, per = 4, 4
    for c in range(courses):
        z0, z1 = c / courses, (c + 1) / courses + 0.05
        off = (0.5 / per) if c % 2 else 0.0
        for s in range(per + 1):
            x0 = max(-0.5, -0.5 + (s / per) - off)
            x1 = min(0.5, -0.5 + ((s + 1) / per) - off)
            if x1 - x0 < 0.02:
                continue
            gap = 0.008
            # Slate is dark blue-grey (Welsh slate, about #505A62), each slate a little off its
            # neighbours: cool steel grey and the darker blue-grey of glass, never a warm stone.
            swatch = "ore_steel" if rng.random() < 0.3 else "glass"
            shade = rng.choice([2, 3, 3, 4]) if swatch == "glass" else 0
            t0, t1 = 0.045, 0.02
            p = [
                b.v(x0 + gap, 0.0, z0), b.v(x1 - gap, 0.0, z0), b.v(x1 - gap, t0, z0), b.v(x0 + gap, t0, z0),
                b.v(x0 + gap, 0.0, z1), b.v(x1 - gap, 0.0, z1), b.v(x1 - gap, t1, z1), b.v(x0 + gap, t1, z1),
            ]
            b.face([p[0], p[1], p[2], p[3]], swatch, 0)
            b.face([p[3], p[2], p[6], p[7]], swatch, shade)
            b.face([p[4], p[7], p[6], p[5]], swatch, shade)
            b.face([p[0], p[4], p[5], p[1]], swatch, 0)
            b.face([p[0], p[3], p[7], p[4]], swatch, 1)
            b.face([p[1], p[5], p[6], p[2]], swatch, 1)
    return b


def slate_ridge(rng: random.Random) -> Builder:
    """A lead-dressed ridge: an inverted V rolled over the top course of slates."""
    b = Builder()
    prof = [(-0.16, -0.06), (-0.13, -0.08), (0.0, 0.04), (0.13, -0.08), (0.16, -0.06), (0.0, 0.08)]
    b.prism_x(-0.5, 0.5, prof, "iron", [2, 1, 1, 2, 3, 3])
    return b


def barge(rng: random.Random) -> Builder:
    """The gable's barge board: a dark timber along the roof's edge, the line the eye follows."""
    b = Builder()
    b.box(-0.045, 0.045, -0.08, 0.2, 0.0, 1.0, "timber_dark", 2, top=3, front=1)
    return b


def chimney(rng: random.Random) -> Builder:
    """A stone stack with a corbelled cap and a sooted flue."""
    b = Builder()
    b.box(-0.2, 0.2, 0.0, 1.42, -0.2, 0.2, "stone_wall", 2, top=3)
    b.box(-0.25, 0.25, 1.42, 1.52, -0.25, 0.25, "granite", 3, top=3)
    b.box(-0.21, 0.21, 1.52, 1.58, -0.21, 0.21, "stone_wall", 2, top=2)
    b.box(-0.09, 0.09, 1.58, 1.6, -0.09, 0.09, "iron", 0, top=0)
    return b


def gable_daub(rng: random.Random) -> Builder:
    """A timber-framed gable: wattle and daub between a tie beam and a king post, the end wall of a
    thatched or medieval house. x in [-0.5, 0.5] across the house, y in [0, 1] up to the apex, thin in z."""
    b = Builder()
    b.prism_z(-0.02, 0.02, [(-0.5, 0.0), (0.5, 0.0), (0.0, 1.0)], "daub", [3, 2, 2])
    b.box(-0.5, 0.5, 0.0, 0.08, -0.035, 0.035, "timber_dark", 2, top=2)
    b.box(-0.035, 0.035, 0.08, 0.96, -0.035, 0.035, "timber_dark", 2)
    return b


def gable_stone(rng: random.Random) -> Builder:
    """A masonry gable with a small vent under the apex: the end wall of a tiled or slated house."""
    b = Builder()
    b.prism_z(-0.02, 0.02, [(-0.5, 0.0), (0.5, 0.0), (0.0, 1.0)], "stone_wall", [2, 3, 3])
    b.box(-0.05, 0.05, 0.55, 0.7, -0.03, 0.03, "iron", 0)
    return b


# ---------------------------------------------------------------- walls


def window_shutter(rng: random.Random) -> Builder:
    """A small timber-framed window with its shutters folded back and a plank sill: the window of
    a hand-built house before glass was cheap."""
    b = Builder()
    b.box(-0.17, 0.17, 0.46, 0.8, -0.04, 0.015, "iron", 0)  # the dark opening
    b.box(-0.21, -0.17, 0.42, 0.84, -0.04, 0.045, "timber_dark", 2)
    b.box(0.17, 0.21, 0.42, 0.84, -0.04, 0.045, "timber_dark", 2)
    b.box(-0.21, 0.21, 0.8, 0.84, -0.04, 0.045, "timber_dark", 2, top=3)
    b.box(-0.24, 0.24, 0.4, 0.44, -0.04, 0.07, "plank", 2, top=3)
    b.box(-0.39, -0.22, 0.46, 0.8, -0.04, 0.03, "plank", 1)
    b.box(0.22, 0.39, 0.46, 0.8, -0.04, 0.03, "plank", 1)
    return b


def window_sash(rng: random.Random) -> Builder:
    """A tall sash window: pale frame, glazing bars, a stone sill. The window of a brick town house."""
    b = Builder()
    b.box(-0.16, 0.16, 0.36, 0.86, -0.04, 0.012, "glass", 1)
    for x0, x1 in ((-0.19, -0.16), (0.16, 0.19), (-0.015, 0.015)):
        b.box(x0, x1, 0.34, 0.88, -0.04, 0.035, "plaster", 4)
    for y0, y1 in ((0.84, 0.88), (0.59, 0.62)):
        b.box(-0.19, 0.19, y0, y1, -0.04, 0.035, "plaster", 4, top=4)
    b.box(-0.23, 0.23, 0.31, 0.35, -0.04, 0.07, "stone_wall", 3, top=4)
    return b


def corner_post(rng: random.Random) -> Builder:
    """A timber-framed house's corner post, standing proud of the infill at the corner."""
    b = Builder()
    b.box(-0.075, 0.075, 0.0, 1.04, -0.075, 0.075, "timber_dark", 2, top=1)
    return b


PIECES = {
    "Kit_Roof_Thatch_Slope": thatch_slope,
    "Kit_Roof_Thatch_Ridge": thatch_ridge,
    "Kit_Roof_Tile_Slope": tile_slope,
    "Kit_Roof_Tile_Ridge": tile_ridge,
    "Kit_Roof_Slate_Slope": slate_slope,
    "Kit_Roof_Slate_Ridge": slate_ridge,
    "Kit_Roof_Barge": barge,
    "Kit_Roof_Gable_Daub": gable_daub,
    "Kit_Roof_Gable_Stone": gable_stone,
    "Kit_Chimney": chimney,
    "Kit_Wall_WindowShutter": window_shutter,
    "Kit_Wall_WindowSash": window_sash,
    "Kit_Wall_CornerPost": corner_post,
}
