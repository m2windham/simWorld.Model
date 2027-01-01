"""Building kit pieces: the dressing that tells one public building from another (smithy, works,
workshop, mill, healing house, market, counting house, school, hall, temple) and marks the denser
homes.

Like the house kit (`recipes/kit_house.py`, whose `Builder` this uses), these are not defName
families. The Host draws a building's walls and procedural roof as it draws a house's, then lays
these pieces over them for identity, so they live in `Resources/Kits/Building`, not
`Resources/Models`, and each is authored in a *kit frame*, not on a 1x1 cell. Files are
`Kit_Bldg_<Name>.fbx`.

Every piece is authored in **Unity's** axes (x right, y up, z forward) through the builder, which
`swm/kit_build.py` maps to Blender for the exporter, exactly as the house kit. One unit is one cell;
the Host's walls stand 1.05 tall (`RoofBlocks.EaveHeight`) and a storey is that height again.

Kit frames, in Unity units before the Host's placement matrix. Sizes are the piece's own bounds.

**Wall pieces** (the `Kit_Wall_*` frame): dressing on one wall face. x in [-0.5, 0.5] along the
face, y up from the ground, z outward from the face (0 = the face, the Host's `HouseKit.WallFace`).
Placed one per cell, unscaled, like the house kit's windows, unless the entry says the Host
stretches it.

- `Kit_Bldg_ForgeFront`  an open forge: stone hearth and dark fire mouth, coals, a hood up to y 1.0,
  and an anvil on its block standing out in front (z to 0.62). x in [-0.46, 0.46].
- `Kit_Bldg_SignAnvil`, `Kit_Bldg_SignHealer`, `Kit_Bldg_SignBook`  hanging bracket signs, drawn a
  quarter over true size so they read from the god view. The wall plate is at x = 0 on the face, y
  0.58 to 0.94; the iron arm runs out along +z to 0.54 at y 0.85..0.89, and the board hangs under it
  in the y-z plane (it faces along the street, as a real hanging sign does), y 0.4 to 0.75, z 0.075
  to 0.5.
- `Kit_Bldg_LoadingDoor`  a wide double door with a heavy lintel and a hoist beam over it; x in
  [-0.46, 0.46], y to 1.03, hoist beam out to z 0.42. Takes a whole cell.
- `Kit_Bldg_ShopFront`  a shop window whose lower shutter folds down as the counter (out to z 0.3)
  and whose upper shutter is propped up as a hood; x in [-0.37, 0.37], y 0.17 to 1.01.
- `Kit_Bldg_SignBoard`  a painted board over the door, x in [-0.34, 0.34], y 0.8 to 1.0, flat on the
  face.
- `Kit_Bldg_WaterWheel`  an undershot wheel, rims 1.1 across and paddle tips 1.22 (x +/-0.61),
  turning in the x-y plane about an axle along z at **(0, 0.5)**; rims at z 0.16 to 0.40, so the
  wheel clears the face. Its lowest paddle dips to y -0.11, into the race. To spin it, rotate about
  the axis through (0, 0.5, z).
- `Kit_Bldg_Porch`  a lean-to porch over a door: posts at x +/-0.39, z 0.53, roof from the wall at y
  1.03 down to y 0.83 at z 0.68, a step 0.06 high. x in [-0.5, 0.5].
- `Kit_Bldg_ArcadeBay`  one bay of an arcade: half piers at both ends (x +/-0.36..0.5), so bays
  placed side by side share a whole pier; a round arch springing at y 0.5, crown at 0.98, cornice to
  y 1.05; dark shade in the opening. Proud of the face to z 0.18.
- `Kit_Bldg_StallAwning`  a market stall against the wall: a striped awning (two swatches) from y
  0.95 at the wall out to z 0.62, scalloped edge, and a counter with baskets under it. x in [-0.5,
  0.5].
- `Kit_Bldg_HeavyDoor`  an iron-banded door in a stone surround with a heavy lintel; x in [-0.36,
  0.36], y to 0.95, step out to z 0.2.
- `Kit_Bldg_BarredWindow`  a small window with iron bars in a stone surround; x in [-0.22, 0.22], y
  0.4 to 0.82.
- `Kit_Bldg_ColumnFront`  one bay of a columned portico: one column at x = 0, z 0.42, on a
  stylobate, under an entablature spanning x [-0.5, 0.5]; y to 1.1, out to z 0.58. A row of bays
  gives a colonnade one column per cell; the Host may stretch x to the bay spacing.
- `Kit_Bldg_TallWindow`  a tall round-headed window with mullion and transom; x in [-0.22, 0.22], y
  0.19 to 0.96.
- `Kit_Bldg_Steps`  wide front steps, three treads, y 0 to 0.18, z 0 to 0.62, x in [-0.5, 0.5]; the
  Host stretches x to the width of the front (the cheek blocks at the ends stretch with it).
- `Kit_Bldg_StoreyBand`  a stone string course marking a floor line: x in [-0.5, 0.5] (the Host
  stretches x to the face's length), y in [-0.045, 0.03] **centred on the floor line** (place it at
  y = storey * 1.05), z 0 to 0.05.
- `Kit_Bldg_StairDoor`  a tenement's common entrance: panelled door, fanlight, stone surround with
  keystone, two steps; x in [-0.3, 0.3], y to 0.94, steps out to z 0.24.

**Gable pieces** (the `Kit_Roof_Gable_*` frame): x in [-0.5, 0.5] across the house, y in [0, 1] from
the eave line to the apex, thin in z. The Host scales x and y to the gable.

- `Kit_Bldg_Pediment`  a classical pediment over a portico: tympanum with raking and level cornices;
  x to +/-0.62 with the raking cornices' overhang, apex block to y 1.08, z -0.05..0.08.
- `Kit_Bldg_PartyWallCap`  the raised wall top between two row houses: a brick parapet following the
  roof line and standing proud of it, stone coping and kneelers at the eaves. x in [-0.66, 0.66]
  (the kneelers and coping run past the eaves), y 0 to 1.21, z in [-0.12, 0.12], centred on the
  party wall.

**Gable-face pieces**: `Kit_Bldg_MillSails`  four sails on a cap, the hub at the **origin** (x, y in
the gable face's plane, z outward from it), sails set on the diagonal reaching about radius 1.0
(+/-0.85 on each axis) at z 0.33..0.39; the cap and windshaft run from z 0 to 0.34. The Host puts
the origin on the gable face under the apex; to turn the sails, rotate about z.

**Top pieces** (the `Kit_Chimney` frame): a stack standing from y = 0, centred on x = z = 0.

- `Kit_Bldg_ForgeStack_Stone`, `Kit_Bldg_ForgeStack_Brick`  a wide, squat forge chimney, base 0.84 x
  0.6, 1.6 tall to the flue like `Kit_Chimney` (the brick one's iron cowl reaches 1.72); the Host
  may scale y the same way so its top clears the ridge.
- `Kit_Bldg_WorksStack`  a tall round brick factory stack on a square plinth, 3.88 tall, plinth 0.9
  square. Stands on the ground beside a works, or on its roof; not meant to be scaled in x or z.
- `Kit_Bldg_ClockTower`  a square brick tower with a clock on each face and a pyramid roof, 2.66
  tall to the finial, 0.72 square at the cornice.
- `Kit_Bldg_Tower_Stone`  a square bell tower with paired belfry openings, 0.92 square; the flat
  deck inside its parapet is at **y 2.52**, where a `Kit_Bldg_Spire` stands (the parapet reaches
  2.6).
- `Kit_Bldg_Spire`  an octagonal slate spire with small lucarnes, base 0.72 across, 1.78 tall to the
  finial. Sits on `Kit_Bldg_Tower_Stone`'s deck, or on a ridge.
- `Kit_Bldg_BellCote`  a small stone bell gable for a ridge: its base skirt runs from y -0.12
  (buried in the roof) and the ridge line is y = 0; the opening faces along x (along the ridge),
  0.58 across in z, 0.8 tall above the ridge line. Not scaled.
- `Kit_Bldg_Finial`  a classical ornament for a roof corner or apex: plinth and urn, 0.49 tall, 0.26
  square.

Colour is per face, by palette swatch and shade (0 darkest .. 4 lightest), as UVs into Palette.png,
so every piece draws with the shared M_Palette material. The palette has no brick swatch; brick is
`roof_tile`, fired clay like the tiles, one or two shades down. The healer's sign is a green leaf on
a pale board: a herbalist's mark, not a red cross or any real medical emblem.
"""

from __future__ import annotations

import math
import random

from recipes.kit_house import Builder

BRICK = "roof_tile"


def _sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def _cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def _norm(a):
    n = math.sqrt(a[0] ** 2 + a[1] ** 2 + a[2] ** 2)
    return (a[0] / n, a[1] / n, a[2] / n)


class Kit(Builder):
    """The house kit's builder plus oriented boxes, beams and n-sided prisms and frustums."""

    def obox(self, c, u, v, w, hu, hv, hw, swatch, shade=2, top=None):
        """A box centred on c with axes u, v, w (unit, orthogonal) and half sizes hu, hv, hw. `top`
        is the +v face's shade.
        """
        p = []
        for sw in (-1, 1):
            for sv in (-1, 1):
                for su in (-1, 1):
                    p.append(
                        self.v(
                            *(
                                c[i] + su * hu * u[i] + sv * hv * v[i] + sw * hw * w[i]
                                for i in range(3)
                            )
                        )
                    )
        self.face([p[0], p[1], p[3], p[2]], swatch, shade)
        self.face([p[4], p[6], p[7], p[5]], swatch, shade)
        self.face([p[0], p[4], p[5], p[1]], swatch, max(0, shade - 1))
        self.face([p[2], p[3], p[7], p[6]], swatch, shade if top is None else top)
        self.face([p[0], p[2], p[6], p[4]], swatch, shade)
        self.face([p[1], p[5], p[7], p[3]], swatch, shade)

    def beam(self, p0, p1, hint, hw, hd, swatch, shade=2):
        """A square-ish beam from p0 to p1; `hint` picks which way its width (hw) lies."""
        d = _sub(p1, p0)
        length = math.sqrt(sum(x * x for x in d))
        u = _norm(d)
        w = _norm(_cross(u, hint))
        v = _cross(w, u)
        c = tuple((p0[i] + p1[i]) / 2 for i in range(3))
        self.obox(c, u, v, w, length / 2, hd, hw, swatch, shade)

    def ngon(self, axis, c, r0, r1, a0, a1, n, swatch, shades, rot=None):
        """An n-sided prism or frustum along `axis` ('x', 'y' or 'z') from a0 to a1, centred on c
        (the two coordinates across the axis), radius r0 at a0 and r1 at a1. r1 = 0 makes a pyramid.
        `shades` is one shade per side (cycled), the caps take the first. By default a flat side
        faces +z (or +y for z).
        """
        if rot is None:
            rot = math.pi / n
        if isinstance(shades, int):
            shades = [shades]

        def at(r, a, k):
            t = rot + 2 * math.pi * k / n - math.pi / 2
            s, q = r * math.cos(t), r * math.sin(t)
            if axis == "y":
                return (c[0] + s, a, c[1] - q)
            if axis == "z":
                return (c[0] + s, c[1] - q, a)
            return (a, c[1] - q, c[0] + s)  # axis x: c is (z, y)

        lo = [self.v(*at(r0, a0, k)) for k in range(n)]
        if r1 <= 0:
            apex = self.v(
                *(
                    (c[0], a1, c[1])
                    if axis == "y"
                    else (c[0], c[1], a1)
                    if axis == "z"
                    else (a1, c[1], c[0])
                )
            )
            for k in range(n):
                self.face([lo[k], lo[(k + 1) % n], apex], swatch, shades[k % len(shades)])
        else:
            hi = [self.v(*at(r1, a1, k)) for k in range(n)]
            for k in range(n):
                j = (k + 1) % n
                self.face([lo[k], lo[j], hi[j], hi[k]], swatch, shades[k % len(shades)])
            self.face(hi, swatch, shades[0])
        self.face(list(reversed(lo)), swatch, max(0, shades[0] - 1))

    def ring_z(self, cx, cy, r_in, r_out, z0, z1, n, swatch, shade, rot=0.0):
        """A closed ring (a wheel's rim) in the x-y plane, n segments, from z0 to z1."""

        def pt(r, k, z):
            t = rot + 2 * math.pi * k / n
            return (cx + r * math.cos(t), cy + r * math.sin(t), z)

        oi = [self.v(*pt(r_out, k, z0)) for k in range(n)]
        ii = [self.v(*pt(r_in, k, z0)) for k in range(n)]
        oo = [self.v(*pt(r_out, k, z1)) for k in range(n)]
        io = [self.v(*pt(r_in, k, z1)) for k in range(n)]
        for k in range(n):
            j = (k + 1) % n
            self.face([oi[k], oi[j], oo[j], oo[k]], swatch, shade)  # outer tread
            self.face([ii[k], io[k], io[j], ii[j]], swatch, max(0, shade - 1))  # inner
            self.face([oi[k], ii[k], ii[j], oi[j]], swatch, shade)  # back
            self.face([oo[k], oo[j], io[j], io[k]], swatch, shade + 1 if shade < 4 else 4)  # front

    def arch_z(self, cx, cy, r_in, r_out, z0, z1, segs, swatch, shade):
        """A half ring (an arch's voussoirs) over (cx, cy), each segment its own convex block."""
        for i in range(segs):
            a, b2 = math.pi * i / segs, math.pi * (i + 1) / segs
            prof = [
                (cx + r_in * math.cos(a), cy + r_in * math.sin(a)),
                (cx + r_out * math.cos(a), cy + r_out * math.sin(a)),
                (cx + r_out * math.cos(b2), cy + r_out * math.sin(b2)),
                (cx + r_in * math.cos(b2), cy + r_in * math.sin(b2)),
            ]
            self.prism_z(z0, z1, prof, swatch, [shade])

    def fan_z(self, cx, cy, r, z0, z1, segs, swatch, shade):
        """A half disc (a fanlight's or window head's glass) over (cx, cy), as convex slices."""
        for i in range(segs):
            a, b2 = math.pi * i / segs, math.pi * (i + 1) / segs
            prof = [
                (cx, cy),
                (cx + r * math.cos(a), cy + r * math.sin(a)),
                (cx + r * math.cos(b2), cy + r * math.sin(b2)),
            ]
            self.prism_z(z0, z1, prof, swatch, [shade])

    def spandrel_z(self, cx, cy, r, top, z0, z1, segs, swatch, shade):
        """The wall over an arch, from its extrados (radius r) up to y = top, as convex slices."""
        for i in range(segs):
            a, b2 = math.pi * i / segs, math.pi * (i + 1) / segs
            xa, ya = cx + r * math.cos(a), cy + r * math.sin(a)
            xb, yb = cx + r * math.cos(b2), cy + r * math.sin(b2)
            self.prism_z(z0, z1, [(xa, ya), (xa, top), (xb, top), (xb, yb)], swatch, [shade])


# ---------------------------------------------------------------- hanging signs


SIGN_PIVOT_Y = 0.9
SIGN_SCALE = 1.25


def _enlarge(b: Kit, k: float, pivot=(0.0, 0.0, 0.0)) -> Kit:
    """Scales a finished piece by k about pivot: a sign drawn at its true size is a speck at the god
    view's distance, so the hanging signs (and the finial) are drawn a size up, as a game's signage
    always is.
    """
    b.verts = [tuple(pivot[i] + (p[i] - pivot[i]) * k for i in range(3)) for p in b.verts]
    return b


def _bracket(b: Kit) -> None:
    """The wall plate, the iron arm out along +z and its brace, and the two hooks the board hangs
    from.
    """
    b.box(-0.04, 0.04, 0.64, 0.93, 0.0, 0.025, "iron", 1)
    b.box(-0.016, 0.016, 0.86, 0.89, 0.0, 0.42, "iron", 2, top=3)
    b.beam((0.0, 0.68, 0.02), (0.0, 0.865, 0.3), (1.0, 0.0, 0.0), 0.013, 0.013, "iron", 1)
    for z in (0.11, 0.35):
        b.box(-0.008, 0.008, 0.78, 0.86, z - 0.008, z + 0.008, "iron", 0)
    b.box(-0.03, 0.03, 0.845, 0.905, 0.405, 0.435, "iron", 2)  # the finial at the arm's end


def sign_anvil(rng: random.Random) -> Kit:
    """The smith's sign: an anvil in black iron on a board, hung from an iron bracket, as a forge's
    sign hung over the street long before anyone could read a name on one."""
    b = Kit()
    _bracket(b)
    b.box(-0.016, 0.016, 0.5, 0.78, 0.06, 0.4, "timber_dark", 2)
    b.box(-0.02, 0.02, 0.52, 0.76, 0.08, 0.38, "plank", 3)
    # The anvil, standing proud of the board on both faces: face, horn, waist, foot.
    b.box(-0.03, 0.03, 0.655, 0.705, 0.13, 0.29, "iron", 1, top=2)
    b.prism_x(-0.03, 0.03, [(0.29, 0.655), (0.29, 0.705), (0.36, 0.7)], "iron", [1])
    b.box(-0.03, 0.03, 0.6, 0.655, 0.18, 0.24, "iron", 0)
    b.box(-0.03, 0.03, 0.56, 0.6, 0.14, 0.28, "iron", 1)
    return _enlarge(b, SIGN_SCALE, (0.0, SIGN_PIVOT_Y, 0.0))


def sign_healer(rng: random.Random) -> Kit:
    """The healer's sign: a green leaf on a pale round board, the herb-seller's mark. Deliberately
    no cross and no real medical emblem.
    """
    b = Kit()
    _bracket(b)
    zc, yc = 0.23, 0.63
    b.ngon("x", (zc, yc), 0.165, 0.165, -0.016, 0.016, 10, "timber_dark", 2)
    b.ngon("x", (zc, yc), 0.135, 0.135, -0.021, 0.021, 10, "plaster", 4)
    # The leaf: a pointed oval leaning over, with a darker midrib and a stem.
    ang = math.radians(35)
    ca, sa = math.cos(ang), math.sin(ang)

    def rot(z, y):
        return (zc + z * ca - y * sa, yc + z * sa + y * ca)

    leaf = [
        rot(-0.1, 0.0),
        rot(-0.05, -0.04),
        rot(0.03, -0.045),
        rot(0.1, 0.0),
        rot(0.03, 0.045),
        rot(-0.05, 0.04),
    ]
    b.prism_x(-0.028, 0.028, leaf, "leaf", [3])
    rib = [rot(-0.09, -0.006), rot(0.09, -0.006), rot(0.09, 0.006), rot(-0.09, 0.006)]
    b.prism_x(-0.032, 0.032, rib, "moss", [1])
    stem = [rot(-0.13, -0.008), rot(-0.09, -0.008), rot(-0.09, 0.008), rot(-0.13, 0.008)]
    b.prism_x(-0.03, 0.03, stem, "moss", [1])
    return _enlarge(b, SIGN_SCALE, (0.0, SIGN_PIVOT_Y, 0.0))


def sign_book(rng: random.Random) -> Kit:
    """The school's or library's sign: an open book, red covers and pale pages, on a dark board."""
    b = Kit()
    _bracket(b)
    b.box(-0.016, 0.016, 0.5, 0.78, 0.06, 0.4, "timber_dark", 2)
    zc, yc = 0.23, 0.63
    # Covers a little past the pages; each half a convex quad, the spine dipping at the middle.
    for s in (-1, 1):
        cover = [
            (zc, yc - 0.075),
            (zc + s * 0.135, yc - 0.045),
            (zc + s * 0.135, yc + 0.085),
            (zc, yc + 0.055),
        ]
        page = [
            (zc, yc - 0.055),
            (zc + s * 0.12, yc - 0.028),
            (zc + s * 0.12, yc + 0.07),
            (zc, yc + 0.045),
        ]
        b.prism_x(-0.024, 0.024, cover if s > 0 else cover[::-1], "cloth", [2])
        b.prism_x(-0.03, 0.03, page if s > 0 else page[::-1], "plaster", [4])
        # Two lines of text on each page, as dark strokes.
        for k, dy in enumerate((0.03, 0.0)):
            z0, z1 = zc + s * 0.025, zc + s * (0.095 - 0.02 * k)
            lo, hi = min(z0, z1), max(z0, z1)
            b.box(-0.033, 0.033, yc + dy, yc + dy + 0.01, lo, hi, "iron", 1)
    return _enlarge(b, SIGN_SCALE, (0.0, SIGN_PIVOT_Y, 0.0))


# ---------------------------------------------------------------- forge and works


def _forge_stack(b: Kit, sw: str, body: int) -> None:
    b.box(-0.42, 0.42, 0.0, 0.55, -0.3, 0.3, sw, body, top=body + 1)
    b.prism_z(
        -0.3,
        0.3,
        [(-0.42, 0.55), (0.42, 0.55), (0.26, 0.85), (-0.26, 0.85)],
        sw,
        [body - 1, body + 1, body + 1, body + 1],
    )
    b.box(-0.26, 0.26, 0.85, 1.45, -0.22, 0.22, sw, body)


def forge_stack_stone(rng: random.Random) -> Kit:
    """A forge's stone chimney: broad at the hearth, drawn in over weathered shoulders, a wide
    sooted flue under a stone cap. Much squatter and wider than a house chimney: a forge draws a lot
    of air.
    """
    b = Kit()
    _forge_stack(b, "stone_wall", 2)
    b.box(-0.265, 0.265, 1.32, 1.45, -0.225, 0.225, "stone_wall", 0)  # soot
    b.box(-0.32, 0.32, 1.45, 1.53, -0.28, 0.28, "granite", 3, top=3)
    b.box(-0.17, 0.17, 1.53, 1.6, -0.13, 0.13, "iron", 0, top=0)
    return b


def forge_stack_brick(rng: random.Random) -> Kit:
    """The later forge chimney, in brick with darker courses, a corbelled cap and an iron cowl on
    legs to keep rain off the fire.
    """
    b = Kit()
    _forge_stack(b, BRICK, 2)
    b.box(-0.425, 0.425, 0.3, 0.34, -0.305, 0.305, BRICK, 0)
    for y in (1.05, 1.25):
        b.box(-0.265, 0.265, y, y + 0.04, -0.225, 0.225, BRICK, 0)
    b.box(-0.3, 0.3, 1.45, 1.5, -0.26, 0.26, BRICK, 3, top=3)
    b.box(-0.2, 0.2, 1.5, 1.52, -0.16, 0.16, "iron", 0, top=0)
    for sx in (-1, 1):
        for sz in (-1, 1):
            b.box(
                sx * 0.18 - 0.012,
                sx * 0.18 + 0.012,
                1.5,
                1.6,
                sz * 0.14 - 0.012,
                sz * 0.14 + 0.012,
                "iron",
                1,
            )
    b.ngon("y", (0.0, 0.0), 0.3, 0.0, 1.6, 1.72, 4, "iron", [2, 1, 2, 1], rot=math.pi / 4)
    return b


def forge_front(rng: random.Random) -> Kit:
    """An open forge on the outside wall: a raised stone hearth with glowing coals in a dark fire
    mouth, a stone hood over it on a dark beam, and the anvil on its block in front, where the smith
    stands.
    """
    b = Kit()
    b.box(-0.44, -0.32, 0.0, 0.62, 0.0, 0.09, "stone_wall", 2)
    b.box(0.32, 0.44, 0.0, 0.62, 0.0, 0.09, "stone_wall", 2)
    b.box(-0.32, 0.32, 0.0, 0.32, 0.0, 0.28, "stone_wall", 2, top=3)
    b.box(-0.32, 0.32, 0.32, 0.62, -0.02, 0.012, "iron", 0)
    for x, z in ((-0.15, 0.1), (0.0, 0.16), (0.14, 0.09)):
        b.box(x - 0.06, x + 0.06, 0.32, 0.355, z - 0.05, z + 0.05, "copper", 4, top=4)
    b.box(-0.46, 0.46, 0.62, 0.68, 0.0, 0.36, "timber_dark", 2)
    b.prism_x(
        -0.46, 0.46, [(0.0, 0.68), (0.34, 0.68), (0.1, 1.0), (0.0, 1.0)], "stone_wall", [1, 3, 3, 3]
    )
    # The anvil on its stump.
    b.box(-0.08, 0.08, 0.0, 0.17, 0.46, 0.62, "bark", 2, top=3)
    b.box(-0.1, 0.07, 0.21, 0.27, 0.5, 0.58, "iron", 1, top=2)
    b.prism_z(0.5, 0.58, [(0.07, 0.21), (0.16, 0.255), (0.07, 0.27)], "iron", [1])
    b.box(-0.035, 0.03, 0.17, 0.21, 0.515, 0.565, "iron", 0)
    return b


def works_stack(rng: random.Random) -> Kit:
    """A works' chimney: a round brick stack tapering up from a square plinth with a stone cap, dark
    corbel bands, and a sooted, corbelled crown. It is the tallest thing in an industrial town."""
    b = Kit()
    b.box(-0.42, 0.42, 0.0, 0.6, -0.42, 0.42, BRICK, 1, top=2)
    b.box(-0.45, 0.45, 0.6, 0.68, -0.45, 0.45, "stone_wall", 3, top=4)
    n = 12
    b.ngon("y", (0.0, 0.0), 0.34, 0.22, 0.68, 3.55, n, BRICK, [2, 3, 2, 2])
    for y0 in (1.6, 2.55):
        t = (y0 - 0.68) / (3.55 - 0.68)
        r = 0.34 + (0.22 - 0.34) * t + 0.025
        b.ngon("y", (0.0, 0.0), r, r - 0.004, y0, y0 + 0.07, n, BRICK, [0])
    b.ngon("y", (0.0, 0.0), 0.225, 0.3, 3.55, 3.7, n, BRICK, [3])
    b.ngon("y", (0.0, 0.0), 0.3, 0.29, 3.7, 3.86, n, "iron", [1, 2])
    b.ngon("y", (0.0, 0.0), 0.19, 0.19, 3.86, 3.88, n, "iron", [0])
    return b


def loading_door(rng: random.Random) -> Kit:
    """A works' or warehouse's loading door: two braced leaves with iron straps under a heavy
    lintel, and a hoist beam with its pulley and hook over the door.
    """
    b = Kit()
    b.box(-0.46, 0.46, 0.86, 0.96, 0.0, 0.1, "timber_dark", 2, top=3)
    b.box(-0.46, -0.38, 0.0, 0.86, 0.0, 0.07, "timber_dark", 2)
    b.box(0.38, 0.46, 0.0, 0.86, 0.0, 0.07, "timber_dark", 2)
    for x0, x1 in ((-0.38, -0.006), (0.006, 0.38)):
        b.box(x0, x1, 0.02, 0.86, -0.02, 0.03, "plank", 2)
        b.beam(
            (x0 + 0.04, 0.12, 0.035),
            (x1 - 0.04, 0.76, 0.035),
            (0.0, 0.0, 1.0),
            0.01,
            0.025,
            "plank",
            1,
        )
        for y in (0.18, 0.68):
            b.box(x0 + 0.02, x1 - 0.02, y, y + 0.035, 0.03, 0.045, "iron", 0)
    b.box(-0.04, 0.04, 0.96, 1.03, 0.0, 0.42, "timber_dark", 2, top=3)
    b.box(-0.03, 0.03, 0.88, 0.96, 0.35, 0.41, "iron", 1)
    b.box(-0.007, 0.007, 0.56, 0.88, 0.373, 0.387, "hide", 3)
    b.box(-0.025, 0.025, 0.52, 0.56, 0.36, 0.4, "iron", 1)
    return b


# ---------------------------------------------------------------- workshop and market


def shop_front(rng: random.Random) -> Kit:
    """A shop window as medieval shops had them: the lower shutter let down on brackets as the
    counter, the upper propped up as a hood, the wares set out on the board.
    """
    b = Kit()
    b.box(-0.34, 0.34, 0.38, 0.8, -0.02, 0.006, "iron", 0)
    b.box(-0.37, -0.34, 0.34, 0.84, 0.0, 0.05, "timber_dark", 2)
    b.box(0.34, 0.37, 0.34, 0.84, 0.0, 0.05, "timber_dark", 2)
    b.box(-0.37, 0.37, 0.8, 0.84, 0.0, 0.05, "timber_dark", 2, top=3)
    b.box(-0.34, 0.34, 0.34, 0.38, 0.0, 0.3, "plank", 3, top=3)
    for sx in (-1, 1):
        b.beam(
            (sx * 0.28, 0.18, 0.0),
            (sx * 0.28, 0.345, 0.26),
            (1.0, 0.0, 0.0),
            0.015,
            0.015,
            "timber_dark",
            2,
        )
    # The upper shutter, hinged at the head and propped out 60 degrees.
    ang = math.radians(60)
    u = (0.0, math.cos(ang), math.sin(ang))
    w = (0.0, -math.sin(ang), math.cos(ang))
    c = (0.0, 0.84 + 0.16 * u[1], 0.02 + 0.16 * u[2])
    b.obox(c, (1.0, 0.0, 0.0), u, w, 0.36, 0.16, 0.014, "plank", 2)
    # Wares: a copper pot, a bolt of cloth, a small crate.
    b.ngon("y", (-0.2, 0.16), 0.05, 0.06, 0.38, 0.45, 8, "copper", [3, 2])
    b.box(-0.06, 0.1, 0.38, 0.43, 0.08, 0.2, "cloth", 2, top=3)
    b.box(0.16, 0.28, 0.38, 0.46, 0.08, 0.22, "wattle", 2, top=3)
    return b


def sign_board(rng: random.Random) -> Kit:
    """A painted shop board over the door: a dark frame, a red ground and pale lettering, on two
    brackets.
    """
    b = Kit()
    b.box(-0.34, 0.34, 0.84, 1.0, 0.0, 0.03, "timber_dark", 2, top=3)
    b.box(-0.31, 0.31, 0.86, 0.98, 0.0, 0.038, "cloth", 2)
    for x0, x1 in ((-0.26, -0.15), (-0.12, -0.02), (0.01, 0.08), (0.11, 0.26)):
        b.box(x0, x1, 0.905, 0.935, 0.0, 0.044, "plaster", 4)
    for sx in (-1, 1):
        b.box(sx * 0.28 - 0.015, sx * 0.28 + 0.015, 0.8, 0.84, 0.0, 0.05, "iron", 1)
    return b


def arcade_bay(rng: random.Random) -> Kit:
    """One bay of an arcade: a round arch of stone voussoirs on half piers, plaster spandrels, a
    cornice, and the shade of the walk behind showing through the opening. Bays side by side share
    piers.
    """
    b = Kit()
    cy, r_in, r_out = 0.55, 0.36, 0.43
    for sx in (-1, 1):
        x0, x1 = sorted((sx * 0.36, sx * 0.5))
        b.box(x0, x1, 0.0, 0.06, 0.0, 0.18, "stone_wall", 2, top=3)
        b.box(x0, x1, 0.06, 0.5, 0.0, 0.16, "stone_wall", 3)
        xi0, xi1 = sorted((sx * 0.34, sx * 0.5))
        b.box(xi0, xi1, 0.5, 0.55, 0.0, 0.18, "stone_wall", 4, top=4)
        xs0, xs1 = sorted((sx * r_out, sx * 0.5))
        b.box(xs0, xs1, 0.55, 1.0, 0.0, 0.12, "plaster", 3)
    b.arch_z(0.0, cy, r_in, r_out, 0.0, 0.15, 8, "stone_wall", 3)
    b.spandrel_z(0.0, cy, r_out, 1.0, 0.0, 0.12, 8, "plaster", 3)
    b.box(-0.5, 0.5, 1.0, 1.05, 0.0, 0.17, "stone_wall", 3, top=4)
    b.box(-0.36, 0.36, 0.0, cy + r_in, -0.01, 0.004, "iron", 0)
    return b


def stall_awning(rng: random.Random) -> Kit:
    """A market stall against the wall: a striped canvas awning on iron stays with a scalloped edge,
    and a counter with baskets of fruit and greens under it.
    """
    b = Kit()
    stripes = 6
    y_wall, y_edge, z_edge = 0.95, 0.72, 0.62
    for s in range(stripes):
        x0 = -0.5 + s / stripes
        x1 = x0 + 1 / stripes
        sw = "cloth" if s % 2 == 0 else "plaster"
        sh = 3 if s % 2 == 0 else 4
        b.prism_x(
            x0,
            x1,
            [(0.0, y_wall), (0.0, y_wall + 0.025), (z_edge, y_edge + 0.025), (z_edge, y_edge)],
            sw,
            [sh - 1, sh, sh, sh - 1],
        )
        # A scallop under the edge, in the stripe's colour.
        xm = (x0 + x1) / 2
        b.prism_z(
            z_edge - 0.02,
            z_edge + 0.005,
            [(x0 + 0.005, y_edge), (x1 - 0.005, y_edge), (xm, y_edge - 0.07)],
            sw,
            [sh],
        )
    for sx in (-1, 1):
        b.beam(
            (sx * 0.46, 0.55, 0.0),
            (sx * 0.46, y_edge - 0.01, z_edge - 0.04),
            (1.0, 0.0, 0.0),
            0.01,
            0.01,
            "iron",
            1,
        )
    b.box(-0.42, 0.42, 0.38, 0.43, 0.05, 0.5, "plank", 3, top=3)
    b.box(-0.42, 0.42, 0.0, 0.38, 0.45, 0.49, "plank", 1)
    for xc, fill in ((-0.26, "berry"), (0.0, "leaf"), (0.26, "leaf_dry")):
        b.box(xc - 0.1, xc + 0.1, 0.43, 0.5, 0.14, 0.36, "wattle", 2)
        b.box(xc - 0.085, xc + 0.085, 0.5, 0.525, 0.155, 0.345, fill, 3, top=3)
    return b


# ---------------------------------------------------------------- mill


def water_wheel(rng: random.Random) -> Kit:
    """An undershot water wheel: two timber rims, plank paddles between them, spokes to an
    iron-bound hub, its axle running into a stone bearing block on the wall.
    """
    b = Kit()
    cx, cy, r, n = 0.0, 0.5, 0.55, 12
    b.box(-0.11, 0.11, 0.38, 0.62, 0.0, 0.1, "stone_wall", 2, top=3)
    b.ngon("z", (cx, cy), 0.04, 0.04, 0.0, 0.44, 8, "iron", [1])
    b.ngon("z", (cx, cy), 0.09, 0.09, 0.15, 0.41, 8, "timber_dark", [2])
    for z0, z1 in ((0.16, 0.2), (0.36, 0.4)):
        b.ring_z(cx, cy, r - 0.07, r, z0, z1, n, "timber_dark", 2)
        for k in range(3):
            t = math.pi * k / 3 + math.pi / 6
            d = (math.cos(t), math.sin(t), 0.0)
            p0 = (cx - d[0] * (r - 0.05), cy - d[1] * (r - 0.05), (z0 + z1) / 2)
            p1 = (cx + d[0] * (r - 0.05), cy + d[1] * (r - 0.05), (z0 + z1) / 2)
            b.beam(p0, p1, (0.0, 0.0, 1.0), 0.016, 0.02, "timber_dark", 1)
    for k in range(n):
        t = 2 * math.pi * k / n
        u = (math.cos(t), math.sin(t), 0.0)
        v = (-math.sin(t), math.cos(t), 0.0)
        c = (cx + u[0] * (r - 0.03), cy + u[1] * (r - 0.03), 0.28)
        b.obox(c, u, v, (0.0, 0.0, 1.0), 0.09, 0.012, 0.125, "plank", 3)
    return b


def mill_sails(rng: random.Random) -> Kit:
    """A windmill's four sails: stocks crossing at the hub, each carrying a canvas sail on a lattice
    of laths to one side, on a timber cap and iron windshaft. Set on the diagonal, as a mill at
    rest.
    """
    b = Kit()
    b.box(-0.16, 0.16, -0.16, 0.16, 0.0, 0.22, "timber_dark", 2, top=3)
    b.ngon("z", (0.0, 0.0), 0.06, 0.06, 0.22, 0.34, 8, "iron", [1])
    b.ngon("z", (0.0, 0.0), 0.09, 0.09, 0.33, 0.4, 8, "iron", [2])
    for k in range(4):
        t = math.pi / 4 + k * math.pi / 2
        u = (math.cos(t), math.sin(t), 0.0)
        s = (-math.sin(t), math.cos(t), 0.0)  # the side the sail is hung on
        w = (0.0, 0.0, 1.0)

        def at(along, side, z, u=u, s=s):
            return (u[0] * along + s[0] * side, u[1] * along + s[1] * side, z)

        b.obox(at(0.5, 0.0, 0.365), u, s, w, 0.5, 0.025, 0.025, "timber_dark", 2)
        b.obox(at(0.61, 0.12, 0.35), u, s, w, 0.36, 0.09, 0.008, "plaster", 3)
        b.obox(at(0.61, 0.215, 0.36), u, s, w, 0.37, 0.012, 0.014, "timber_dark", 2)
        for a in (0.3, 0.55, 0.8):
            b.obox(at(a, 0.12, 0.362), u, s, w, 0.01, 0.105, 0.01, "timber_dark", 1)
    return b


# ---------------------------------------------------------------- care


def porch(rng: random.Random) -> Kit:
    """A small lean-to porch over a door: a tiled roof on a front beam and two posts, a stone step,
    and a bench each side to wait on.
    """
    b = Kit()
    b.box(-0.42, 0.42, 0.0, 0.06, 0.0, 0.6, "stone_wall", 3, top=4)
    for sx in (-1, 1):
        x0, x1 = sorted((sx * 0.36, sx * 0.42))
        b.box(x0, x1, 0.06, 0.84, 0.5, 0.56, "timber_dark", 2)
        b.box(x0, x1, 0.8, 0.86, 0.0, 0.56, "timber_dark", 2)
        bx0, bx1 = sorted((sx * 0.22, sx * 0.34))
        b.box(bx0, bx1, 0.2, 0.24, 0.05, 0.45, "plank", 3, top=3)
        b.box(bx0, bx1, 0.06, 0.2, 0.08, 0.11, "plank", 1)
        b.box(bx0, bx1, 0.06, 0.2, 0.39, 0.42, "plank", 1)
    b.box(-0.45, 0.45, 0.8, 0.86, 0.5, 0.6, "timber_dark", 2, top=3)
    b.prism_x(
        -0.5, 0.5, [(0.0, 0.98), (0.68, 0.83), (0.68, 0.88), (0.0, 1.03)], BRICK, [1, 2, 3, 2]
    )
    return b


# ---------------------------------------------------------------- money


def heavy_door(rng: random.Random) -> Kit:
    """A strongroom's or counting house's door: dark oak bound with three iron bands and studs, set
    in a stone surround under a heavy lintel.
    """
    b = Kit()
    b.box(-0.36, 0.36, 0.0, 0.05, 0.0, 0.2, "stone_wall", 3, top=4)
    b.box(-0.32, -0.24, 0.05, 0.82, 0.0, 0.09, "stone_wall", 3)
    b.box(0.24, 0.32, 0.05, 0.82, 0.0, 0.09, "stone_wall", 3)
    b.box(-0.36, 0.36, 0.82, 0.95, 0.0, 0.11, "stone_wall", 3, top=4)
    b.box(-0.24, 0.24, 0.05, 0.82, -0.02, 0.025, "timber_dark", 2)
    for y in (0.16, 0.43, 0.7):
        b.box(-0.235, 0.235, y, y + 0.05, 0.025, 0.04, "iron", 1)
    for y in (0.3, 0.57):
        for x in (-0.15, 0.0, 0.15):
            b.box(x - 0.015, x + 0.015, y - 0.015, y + 0.015, 0.025, 0.045, "iron", 2)
    b.box(0.13, 0.19, 0.46, 0.52, 0.04, 0.06, "iron", 2)
    return b


def barred_window(rng: random.Random) -> Kit:
    """A small window with iron bars, in a stone surround: the window of a strongroom or a bank's
    ground floor.
    """
    b = Kit()
    b.box(-0.14, 0.14, 0.44, 0.76, -0.02, 0.01, "glass", 0)
    b.box(-0.22, 0.22, 0.4, 0.44, 0.0, 0.08, "stone_wall", 3, top=4)
    b.box(-0.22, 0.22, 0.76, 0.82, 0.0, 0.07, "stone_wall", 3, top=4)
    b.box(-0.2, -0.14, 0.44, 0.76, 0.0, 0.06, "stone_wall", 3)
    b.box(0.14, 0.2, 0.44, 0.76, 0.0, 0.06, "stone_wall", 3)
    for x in (-0.09, -0.03, 0.03, 0.09):
        b.box(x - 0.01, x + 0.01, 0.44, 0.76, 0.015, 0.04, "iron", 1)
    b.box(-0.14, 0.14, 0.595, 0.615, 0.02, 0.045, "iron", 1)
    return b


def column_front(rng: random.Random) -> Kit:
    """One bay of a columned portico: a column (base, tapering shaft, capital, abacus) on the
    stylobate, under an architrave, frieze and cornice that run the bay's full width.
    """
    b = Kit()
    zc = 0.42
    b.box(-0.5, 0.5, 0.0, 0.06, 0.0, 0.58, "stone_wall", 3, top=4)
    b.box(-0.1, 0.1, 0.06, 0.1, zc - 0.1, zc + 0.1, "plaster", 3, top=4)
    b.ngon("y", (0.0, zc), 0.08, 0.065, 0.1, 0.86, 10, "plaster", [4, 3])
    b.ngon("y", (0.0, zc), 0.065, 0.09, 0.86, 0.9, 10, "plaster", [4])
    b.box(-0.1, 0.1, 0.9, 0.93, zc - 0.1, zc + 0.1, "plaster", 4, top=4)
    b.box(-0.5, 0.5, 0.93, 0.99, 0.0, 0.52, "plaster", 4)
    b.box(-0.5, 0.5, 0.99, 1.05, 0.0, 0.5, "plaster", 3)
    b.box(-0.5, 0.5, 1.05, 1.1, 0.0, 0.56, "stone_wall", 3, top=4)
    return b


def pediment(rng: random.Random) -> Kit:
    """A classical pediment for the front of a portico: a plaster tympanum framed by stone raking
    cornices and a level cornice. In the gable frame, so the Host fits it to the portico's width and
    pitch.
    """
    b = Kit()
    b.prism_z(-0.03, 0.03, [(-0.5, 0.06), (0.5, 0.06), (0.0, 1.0)], "plaster", [3, 3, 3])
    b.box(-0.56, 0.56, 0.0, 0.06, -0.05, 0.08, "stone_wall", 3, top=4)
    for sx in (-1, 1):
        b.beam(
            (sx * 0.56, 0.05, 0.015),
            (0.0, 1.05, 0.015),
            (0.0, 0.0, 1.0),
            0.065,
            0.035,
            "stone_wall",
            3,
        )
    b.box(-0.05, 0.05, 0.98, 1.08, -0.05, 0.08, "stone_wall", 4, top=4)
    return b


# ---------------------------------------------------------------- learning


def bell_cote(rng: random.Random) -> Kit:
    """A small bell gable for a ridge: two stone piers under a little gable, a bronze bell hanging
    in the opening, the whole on a base that straddles the ridge.
    """
    b = Kit()
    b.box(-0.1, 0.1, -0.12, 0.06, -0.26, 0.26, "stone_wall", 2, top=3)
    for sz in (-1, 1):
        z0, z1 = sorted((sz * 0.13, sz * 0.23))
        b.box(-0.08, 0.08, 0.06, 0.44, z0, z1, "stone_wall", 3)
    b.box(-0.08, 0.08, 0.44, 0.52, -0.23, 0.23, "stone_wall", 3, top=3)
    b.prism_x(-0.08, 0.08, [(-0.27, 0.52), (0.27, 0.52), (0.0, 0.74)], "stone_wall", [2, 3, 3])
    b.prism_x(
        -0.1, 0.1, [(-0.29, 0.51), (-0.25, 0.51), (0.02, 0.76), (-0.02, 0.76)], "granite", [3]
    )
    b.prism_x(-0.1, 0.1, [(0.25, 0.51), (0.29, 0.51), (0.02, 0.76), (-0.02, 0.76)], "granite", [3])
    b.box(-0.05, 0.05, 0.38, 0.44, -0.02, 0.02, "timber_dark", 1)
    b.ngon("y", (0.0, 0.0), 0.1, 0.055, 0.2, 0.36, 8, "copper", [3, 2])
    b.ngon("y", (0.0, 0.0), 0.055, 0.02, 0.36, 0.385, 8, "copper", [3])
    b.ngon("y", (0.0, 0.0), 0.035, 0.0, 0.74, 0.8, 6, "granite", [3])
    return b


def tall_window(rng: random.Random) -> Kit:
    """A tall round-headed window with a mullion and transom in a stone surround with a keystone:
    the window of a library or a schoolroom, made tall for reading light.
    """
    b = Kit()
    cy, r = 0.75, 0.13
    b.box(-0.13, 0.13, 0.25, cy, -0.02, 0.01, "glass", 1)
    b.fan_z(0.0, cy, r, -0.02, 0.01, 6, "glass", 2)
    b.box(-0.19, -0.13, 0.23, cy, 0.0, 0.06, "stone_wall", 3)
    b.box(0.13, 0.19, 0.23, cy, 0.0, 0.06, "stone_wall", 3)
    b.arch_z(0.0, cy, r, r + 0.06, 0.0, 0.06, 6, "stone_wall", 3)
    b.box(-0.03, 0.03, cy + r + 0.02, cy + r + 0.08, 0.0, 0.075, "stone_wall", 4, top=4)
    b.box(-0.012, 0.012, 0.25, cy + r - 0.01, 0.0, 0.03, "plaster", 4)
    b.box(-0.13, 0.13, 0.55, 0.57, 0.0, 0.03, "plaster", 4)
    b.box(-0.22, 0.22, 0.19, 0.23, 0.0, 0.08, "stone_wall", 3, top=4)
    return b


# ---------------------------------------------------------------- hall


def steps(rng: random.Random) -> Kit:
    """Wide stone front steps, three treads, with a cheek block at each end."""
    b = Kit()
    b.box(-0.5, 0.5, 0.0, 0.06, 0.0, 0.6, "stone_wall", 3, top=4)
    b.box(-0.5, 0.5, 0.06, 0.12, 0.0, 0.4, "stone_wall", 3, top=4)
    b.box(-0.5, 0.5, 0.12, 0.18, 0.0, 0.2, "stone_wall", 3, top=4)
    for sx in (-1, 1):
        x0, x1 = sorted((sx * 0.45, sx * 0.5))
        b.box(x0, x1, 0.0, 0.22, 0.0, 0.62, "stone_wall", 2, top=3)
    return b


def clock_tower(rng: random.Random) -> Kit:
    """A town hall's clock tower: a square brick shaft with slit windows, a stone string course, a
    clock stage with a face on every side, a cornice and a slated pyramid roof with a finial.
    """
    b = Kit()
    h = 0.32
    b.box(-h, h, 0.0, 1.5, -h, h, BRICK, 2, top=2)
    for lo, hi in ((-h - 0.005, -h + 0.01), (h - 0.01, h + 0.005)):  # slit windows, one per face
        b.box(-0.03, 0.03, 0.75, 1.15, lo, hi, "iron", 0)
        b.box(lo, hi, 0.75, 1.15, -0.03, 0.03, "iron", 0)
    b.box(-0.345, 0.345, 1.5, 1.56, -0.345, 0.345, "stone_wall", 4, top=4)
    b.box(-0.3, 0.3, 1.56, 1.98, -0.3, 0.3, BRICK, 3)
    yc = 1.77
    for axis, sgn in (("z", 1), ("z", -1), ("x", 1), ("x", -1)):
        a0, a1 = (0.3, 0.315) if sgn > 0 else (-0.315, -0.3)
        f0, f1 = (0.3, 0.325) if sgn > 0 else (-0.325, -0.3)
        if axis == "z":
            b.ngon("z", (0.0, yc), 0.17, 0.17, a0, a1, 12, "iron", [1])
            b.ngon("z", (0.0, yc), 0.145, 0.145, f0, f1, 12, "plaster", [4])
            z0, z1 = (0.325, 0.335) if sgn > 0 else (-0.335, -0.325)
            b.box(-0.012, 0.012, yc, yc + 0.12, z0, z1, "iron", 0)
            b.box(0.0, 0.085, yc - 0.012, yc + 0.012, z0, z1, "iron", 0)
        else:
            b.ngon("x", (0.0, yc), 0.17, 0.17, a0, a1, 12, "iron", [1])
            b.ngon("x", (0.0, yc), 0.145, 0.145, f0, f1, 12, "plaster", [4])
            x0, x1 = (0.325, 0.335) if sgn > 0 else (-0.335, -0.325)
            b.box(x0, x1, yc, yc + 0.12, -0.012, 0.012, "iron", 0)
            b.box(x0, x1, yc - 0.012, yc + 0.012, 0.0, 0.085, "iron", 0)
    b.box(-0.36, 0.36, 1.98, 2.05, -0.36, 0.36, "stone_wall", 4, top=4)
    b.ngon(
        "y",
        (0.0, 0.0),
        0.34 * math.sqrt(2),
        0.0,
        2.05,
        2.5,
        4,
        "glass",
        [3, 2, 3, 2],
        rot=math.pi / 4,
    )
    b.box(-0.01, 0.01, 2.45, 2.62, -0.01, 0.01, "iron", 1)
    b.ngon("y", (0.0, 0.0), 0.035, 0.035, 2.6, 2.66, 6, "copper", [3])
    return b


# ---------------------------------------------------------------- faith


def finial(rng: random.Random) -> Kit:
    """A classical finial for a roof corner or apex: a stone plinth carrying a pale urn with a lid
    and knob.
    """
    b = Kit()
    b.box(-0.1, 0.1, 0.0, 0.08, -0.1, 0.1, "stone_wall", 3, top=4)
    b.ngon("y", (0.0, 0.0), 0.05, 0.035, 0.08, 0.12, 8, "plaster", [3])
    b.ngon("y", (0.0, 0.0), 0.035, 0.1, 0.12, 0.2, 8, "plaster", [4, 3])
    b.ngon("y", (0.0, 0.0), 0.1, 0.075, 0.2, 0.28, 8, "plaster", [4, 3])
    b.ngon("y", (0.0, 0.0), 0.06, 0.02, 0.28, 0.34, 8, "plaster", [4])
    b.ngon("y", (0.0, 0.0), 0.025, 0.0, 0.34, 0.38, 6, "plaster", [4])
    return _enlarge(b, 1.3)


def tower_stone(rng: random.Random) -> Kit:
    """A square stone bell tower: a plinth, a string course, paired belfry openings on every face, a
    cornice and a low parapet round a flat deck on which a spire may stand."""
    b = Kit()
    h = 0.42
    b.box(-0.46, 0.46, 0.0, 0.15, -0.46, 0.46, "stone_wall", 1, top=2)
    b.box(-h, h, 0.15, 2.45, -h, h, "stone_wall", 2, top=2)
    b.box(-0.44, 0.44, 1.15, 1.2, -0.44, 0.44, "stone_wall", 3, top=4)
    b.box(-0.44, 0.44, 1.88, 1.92, -0.44, 0.44, "stone_wall", 3, top=4)
    for x0, x1 in ((-0.25, -0.06), (0.06, 0.25)):
        b.box(x0, x1, 1.96, 2.32, -h - 0.006, -h + 0.01, "iron", 0)
        b.box(x0, x1, 1.96, 2.32, h - 0.01, h + 0.006, "iron", 0)
        b.box(-h - 0.006, -h + 0.01, 1.96, 2.32, x0, x1, "iron", 0)
        b.box(h - 0.01, h + 0.006, 1.96, 2.32, x0, x1, "iron", 0)
    b.box(-0.46, 0.46, 2.45, 2.52, -0.46, 0.46, "stone_wall", 3, top=3)
    for sx in (-1, 1):
        for sz in (-1, 1):
            x0, x1 = sorted((sx * 0.3, sx * 0.46))
            z0, z1 = sorted((sz * 0.3, sz * 0.46))
            b.box(x0, x1, 2.52, 2.6, z0, z1, "stone_wall", 3, top=4)
        lo, hi = sorted((sx * 0.38, sx * 0.46))
        b.box(-0.08, 0.08, 2.52, 2.6, lo, hi, "stone_wall", 3, top=4)
        b.box(lo, hi, 2.52, 2.6, -0.08, 0.08, "stone_wall", 3, top=4)
    return b


def spire(rng: random.Random) -> Kit:
    """An octagonal slate spire on a stone base course, with a small gabled lucarne on each cardinal
    face and an iron finial with a copper ball (no creed's emblem: the town's faith is the core's to
    name).
    """
    b = Kit()
    b.box(-0.36, 0.36, 0.0, 0.08, -0.36, 0.36, "stone_wall", 3, top=3)
    r = 0.36 / math.cos(math.pi / 8)
    b.ngon("y", (0.0, 0.0), r, 0.0, 0.08, 1.6, 8, "glass", [3, 2])
    for k in range(4):
        t = k * math.pi / 2
        u = (math.sin(t), 0.0, math.cos(t))  # outward
        s = (math.cos(t), 0.0, -math.sin(t))  # across
        c = (u[0] * 0.3, 0.32, u[2] * 0.3)
        b.obox(c, s, (0.0, 1.0, 0.0), u, 0.06, 0.07, 0.06, "stone_wall", 3)
        roof = [(-0.08, 0.38), (0.08, 0.38), (0.0, 0.47)]
        ids0 = [
            b.v(c[0] + s[0] * x - u[0] * 0.06, y, c[2] + s[2] * x - u[2] * 0.06) for x, y in roof
        ]
        ids1 = [
            b.v(c[0] + s[0] * x + u[0] * 0.08, y, c[2] + s[2] * x + u[2] * 0.08) for x, y in roof
        ]
        for i in range(3):
            j = (i + 1) % 3
            b.face([ids0[i], ids0[j], ids1[j], ids1[i]], "glass", 2)
        b.face(list(reversed(ids0)), "glass", 2)
        b.face(ids1, "glass", 3)
        front = (c[0] + u[0] * 0.061, c[2] + u[2] * 0.061)
        b.obox((front[0], 0.32, front[1]), s, (0.0, 1.0, 0.0), u, 0.025, 0.04, 0.004, "iron", 0)
    b.box(-0.01, 0.01, 1.55, 1.78, -0.01, 0.01, "iron", 1)
    b.ngon("y", (0.0, 0.0), 0.035, 0.035, 1.66, 1.72, 6, "copper", [3])
    return b


# ---------------------------------------------------------------- denser homes


def party_wall_cap(rng: random.Random) -> Kit:
    """The raised wall between two row houses: a brick parapet that follows the roof line and stands
    proud of it, with stone coping down both slopes and kneeler stones at the eaves. Gable frame.
    """
    b = Kit()
    b.prism_z(
        -0.09,
        0.09,
        [(-0.55, 0.0), (0.55, 0.0), (0.55, 0.1), (0.0, 1.12), (-0.55, 0.1)],
        BRICK,
        [1, 2, 2, 2, 2],
    )
    for sx in (-1, 1):
        b.beam(
            (sx * 0.55, 0.13, 0.0), (0.0, 1.15, 0.0), (0.0, 0.0, 1.0), 0.12, 0.03, "stone_wall", 4
        )
        x0, x1 = sorted((sx * 0.5, sx * 0.6))
        b.box(x0, x1, 0.0, 0.16, -0.12, 0.12, "stone_wall", 3, top=4)
    b.box(-0.05, 0.05, 1.1, 1.2, -0.12, 0.12, "stone_wall", 4, top=4)
    return b


def storey_band(rng: random.Random) -> Kit:
    """A stone string course along a face, marking a floor: a band with a drip under it."""
    b = Kit()
    b.box(-0.5, 0.5, -0.03, 0.03, 0.0, 0.05, "stone_wall", 3, top=4)
    b.box(-0.5, 0.5, -0.045, -0.03, 0.0, 0.035, "stone_wall", 2)
    return b


def stair_door(rng: random.Random) -> Kit:
    """A tenement's common entrance: a painted panelled door under a radiating fanlight, in a stone
    surround with a keystone, up two steps from the street."""
    b = Kit()
    cy, r = 0.69, 0.17
    b.box(-0.3, 0.3, 0.0, 0.04, 0.0, 0.24, "stone_wall", 3, top=4)
    b.box(-0.27, 0.27, 0.04, 0.08, 0.0, 0.12, "stone_wall", 3, top=4)
    b.box(-0.17, 0.17, 0.08, 0.66, -0.02, 0.012, "cloth", 1)
    for y0, y1 in ((0.13, 0.33), (0.39, 0.61)):
        for x0, x1 in ((-0.14, -0.02), (0.02, 0.14)):
            b.box(x0, x1, y0, y1, 0.012, 0.024, "cloth", 2)
    b.box(-0.015, 0.015, 0.36, 0.39, 0.012, 0.04, "copper", 3)
    b.box(-0.17, 0.17, 0.66, 0.69, 0.0, 0.03, "plaster", 4)
    b.fan_z(0.0, cy, r, -0.02, 0.01, 6, "glass", 2)
    for k in range(1, 4):
        t = math.pi * k / 4
        b.beam(
            (0.0, cy, 0.018),
            (r * math.cos(t), cy + r * math.sin(t), 0.018),
            (0.0, 0.0, 1.0),
            0.008,
            0.008,
            "plaster",
            4,
        )
    for sx in (-1, 1):
        x0, x1 = sorted((sx * 0.17, sx * 0.24))
        b.box(x0, x1, 0.08, cy, 0.0, 0.06, "stone_wall", 3)
    b.arch_z(0.0, cy, r, r + 0.07, 0.0, 0.06, 6, "stone_wall", 3)
    b.box(-0.035, 0.035, cy + r + 0.0, cy + r + 0.08, 0.0, 0.075, "stone_wall", 4, top=4)
    return b


PIECES = {
    "Kit_Bldg_ForgeStack_Stone": forge_stack_stone,
    "Kit_Bldg_ForgeStack_Brick": forge_stack_brick,
    "Kit_Bldg_ForgeFront": forge_front,
    "Kit_Bldg_SignAnvil": sign_anvil,
    "Kit_Bldg_WorksStack": works_stack,
    "Kit_Bldg_LoadingDoor": loading_door,
    "Kit_Bldg_ShopFront": shop_front,
    "Kit_Bldg_SignBoard": sign_board,
    "Kit_Bldg_WaterWheel": water_wheel,
    "Kit_Bldg_MillSails": mill_sails,
    "Kit_Bldg_Porch": porch,
    "Kit_Bldg_SignHealer": sign_healer,
    "Kit_Bldg_ArcadeBay": arcade_bay,
    "Kit_Bldg_StallAwning": stall_awning,
    "Kit_Bldg_HeavyDoor": heavy_door,
    "Kit_Bldg_BarredWindow": barred_window,
    "Kit_Bldg_ColumnFront": column_front,
    "Kit_Bldg_Pediment": pediment,
    "Kit_Bldg_BellCote": bell_cote,
    "Kit_Bldg_TallWindow": tall_window,
    "Kit_Bldg_SignBook": sign_book,
    "Kit_Bldg_Steps": steps,
    "Kit_Bldg_ClockTower": clock_tower,
    "Kit_Bldg_Finial": finial,
    "Kit_Bldg_Tower_Stone": tower_stone,
    "Kit_Bldg_Spire": spire,
    "Kit_Bldg_PartyWallCap": party_wall_cap,
    "Kit_Bldg_StoreyBand": storey_band,
    "Kit_Bldg_StairDoor": stair_door,
}
