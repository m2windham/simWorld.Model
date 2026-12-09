"""Outfit kit: the worn shells for the everyday garments a settler's body does not already show.

The four settler bodies (`Human_a..d`) are modelled dressed: a tunic over the torso, trousers and boots,
a belt, and each its own strap, scarf or apron. So `Apparel_Shirt` and `Apparel_Pants` need no shell: the
body *is* the shirt and trousers, as it always has been. What the body cannot show is the garment that
changes a person's outline, and until now those were a colour only:

- `Apparel_Parka` (Shell layer: torso, arms, neck): a hip-length fur-trimmed anorak over everything else,
  hood down, sleeves to the wrist. Hip length, not knee length, because a settler's hands hang at the
  hip; a longer coat would swallow them. (Real anoraks are cut this length for the same reason.)
- `Apparel_TribalRobe` (Middle layer: torso, legs): a hide garment shown as its front and back panels
  hanging from the waist to the knee or shin, belted with a cord, some with a short cape over the
  shoulders. The tunic above reads as the robe's bodice, because the host tints it to the robe's hide.

Four cuts of each (`_a.._d`), so a village in winter is not one coat repeated: the Host picks a variant by
the pawn's id, the way every variant is picked.

**Colour and the faction tint.** The body of each garment is painted with the palette's `tunic` swatch,
the one colour the pawn shader recolours per instance (`_TunicTint`, `PawnMarks.TunicTint` in the Host).
So a raider's parka wears its band's colour and the player's own wears the garment's (parka: wattle,
robe: hide), exactly as the tunic already does. Fur, cord, toggles and fringe use other swatches and keep
their own colour.

**Frame.** Authored in `Human_a`'s model space, Unity axes (x right, y up from the feet, z back; the body
faces -z), in metres of a one-unit-tall cell. `swm/kit_build.py` moves each piece so its lowest point is
at y = 0 (a dropped garment then rests on the floor) and its x/z origin is the torso socket, and writes
the sidecar that hangs it back on the torso socket at the right height. Sizes clear all four bodies,
measured: the widest arms (`Human_c`, |x| 0.291), hands (|x| 0.143 to 0.261, y 0.25 to 0.40), a beard
(z -0.149) and long hair at the back (z 0.174), and the armour shells a parka may be worn over
(`Apparel_PlateArmor`'s pauldrons, |x| 0.292).
"""

from __future__ import annotations

import random

from recipes.kit_house import Builder

COAT = "tunic"  # recoloured per instance: the faction's colour, or the garment's own for the player's


def frustum(b: Builder, bot, top, swatch: str, shade: int = 2, top_shade=None, cap_bottom=True) -> None:
    """A box whose bottom rectangle (x0, x1, z0, z1, y) and top rectangle differ: a flared skirt, a
    tapered sleeve. Six quads, closed."""
    bx0, bx1, bz0, bz1, by = bot
    tx0, tx1, tz0, tz1, ty = top
    p = [
        b.v(bx0, by, bz0), b.v(bx1, by, bz0), b.v(bx1, by, bz1), b.v(bx0, by, bz1),
        b.v(tx0, ty, tz0), b.v(tx1, ty, tz0), b.v(tx1, ty, tz1), b.v(tx0, ty, tz1),
    ]
    b.face([p[0], p[1], p[5], p[4]], swatch, shade)  # front (-z)
    b.face([p[2], p[3], p[7], p[6]], swatch, shade)  # back
    b.face([p[3], p[0], p[4], p[7]], swatch, shade)  # x0 side
    b.face([p[1], p[2], p[6], p[5]], swatch, shade)  # x1 side
    b.face([p[4], p[5], p[6], p[7]], swatch, shade if top_shade is None else top_shade)  # top
    b.face([p[3], p[2], p[1], p[0]], swatch, max(0, shade - 1))  # bottom


def octagon(hx: float, zf: float, zb: float, c: float, y, cx: float = 0.0, cz: float = 0.0):
    """Eight points of a chamfered rectangle around (cx, cz): half-width hx, front face at zf (< 0),
    back face at zb, corners cut by c. `y` is one height for all eight, or a function of (x, z) for a
    ring whose edge rises and falls. Ordered front-left round to the back and back again."""
    # A chamfer can never be deeper than half the ring, or the outline crosses itself (Unity then
    # discards the cap polygon at import).
    c = min(c, 0.45 * (zb - zf), 0.9 * hx)
    pts = [
        (-hx + c, zf), (hx - c, zf), (hx, zf + c), (hx, zb - c),
        (hx - c, zb), (-hx + c, zb), (-hx, zb - c), (-hx, zf + c),
    ]
    pts = [(cx + x, cz + z) for x, z in pts]
    return [(x, y(x - cx, z - cz) if callable(y) else y, z) for x, z in pts]


def loft(b: Builder, rings, swatch: str, shade: int = 2, caps: bool = True) -> None:
    """A closed solid through rings of equal point count, bottom to top: quads between rings, and a
    cap at each end."""
    ids = [[b.v(*p) for p in ring] for ring in rings]
    n = len(ids[0])
    for r in range(len(ids) - 1):
        lo, hi = ids[r], ids[r + 1]
        for i in range(n):
            j = (i + 1) % n
            b.face([lo[i], lo[j], hi[j], hi[i]], swatch, shade)
    if caps:
        b.face(list(reversed(ids[0])), swatch, max(0, shade - 1))
        b.face(ids[-1], swatch, min(4, shade + 1))


def band(b: Builder, inner, outer, y0: float, y1: float, swatch: str, shade: int) -> None:
    """A thick ring (a collar, a cuff, a fur hem) between two closed outlines of (x, z) points, from
    y0 to y1."""
    n = len(inner)
    ib = [b.v(x, y0, z) for x, z in inner]
    it = [b.v(x, y1, z) for x, z in inner]
    ob = [b.v(x, y0, z) for x, z in outer]
    ot = [b.v(x, y1, z) for x, z in outer]
    for i in range(n):
        j = (i + 1) % n
        b.face([ob[i], ob[j], ot[j], ot[i]], swatch, shade)  # outside
        b.face([ib[j], ib[i], it[i], it[j]], swatch, shade)  # inside
        b.face([ot[i], ot[j], it[j], it[i]], swatch, min(4, shade + 1))  # top
        b.face([ib[i], ib[j], ob[j], ob[i]], swatch, max(0, shade - 1))  # underside


def flat(hx, zf, zb, c, cx=0.0, cz=0.0):
    return [(x, z) for x, _, z in octagon(hx, zf, zb, c, 0.0, cx, cz)]


# ---------------------------------------------------------------- parka

HEM, SHOULDER = 0.40, 0.70  # body y of the parka's hem and shoulder line
CUFF = 0.41  # sleeve ends here: hands below, on every body
# The torso, hem to yoke: (y, half-width, front, back, chamfer). Roomy enough over a mail shirt.
TORSO = [
    (HEM, 0.232, -0.195, 0.195, 0.07),
    (0.48, 0.218, -0.19, 0.19, 0.07),
    (0.6, 0.212, -0.185, 0.19, 0.07),
    (0.67, 0.19, -0.165, 0.175, 0.07),
    (0.71, 0.13, -0.12, 0.15, 0.05),
]
# One sleeve, cuff to shoulder: (y, centre x, centre z, half-width, half-depth, chamfer). Its centre
# follows the arm, which hangs a little forward of the body; the shoulder is deep enough for a
# pauldron under it.
SLEEVE = [
    (CUFF, 0.238, -0.055, 0.078, 0.085, 0.03),
    (0.53, 0.245, -0.035, 0.08, 0.1, 0.035),
    (0.64, 0.24, -0.01, 0.085, 0.15, 0.045),
    (0.695, 0.2, 0.0, 0.07, 0.15, 0.04),
]


def _torso_ring(r, grow=0.0):
    y, hx, zf, zb, c = r
    return octagon(hx + grow, zf - grow, zb + grow, c, y)


def _sleeve_ring(r, side, grow=0.0):
    y, cx, cz, hx, hz, c = r
    return octagon(hx + grow, -hz - grow, hz + grow, c, y, side * cx, cz)


def _parka_body(b: Builder) -> None:
    loft(b, [_torso_ring(r) for r in TORSO], COAT)
    for side in (-1, 1):
        loft(b, [_sleeve_ring(r, side) for r in SLEEVE], COAT)


def _fur_cuffs(b: Builder, swatch: str, shade: int) -> None:
    y, cx, cz, hx, hz, c = SLEEVE[0]
    for side in (-1, 1):
        inner = flat(hx - 0.01, -hz + 0.01, hz - 0.01, c, side * cx, cz)
        outer = flat(hx + 0.022, -hz - 0.022, hz + 0.022, c + 0.01, side * cx, cz)
        band(b, inner, outer, CUFF - 0.012, CUFF + 0.045, swatch, shade)


def _fur_hem(b: Builder, swatch: str, shade: int) -> None:
    y, hx, zf, zb, c = TORSO[0]
    band(b, flat(hx - 0.01, zf + 0.01, zb - 0.01, c), flat(hx + 0.024, zf - 0.024, zb + 0.024, c + 0.012),
         HEM - 0.014, HEM + 0.05, swatch, shade)


def _collar(b: Builder, swatch: str, shade: int) -> None:
    """A thick fur ring around the neck, clear of every head, beard and plait inside it."""
    band(b, flat(0.158, -0.182, 0.192, 0.06), flat(0.205, -0.222, 0.228, 0.075), 0.665, 0.73, swatch, shade)


def _hood(b: Builder, swatch: str, shade: int, rim: str | None, rim_shade: int) -> None:
    """The hood, down: bunched on the back of the shoulders behind the hair."""
    rings = [
        octagon(0.15, 0.19, 0.25, 0.04, 0.6),
        octagon(0.165, 0.195, 0.29, 0.05, 0.69),
        octagon(0.13, 0.2, 0.28, 0.05, 0.765),
        octagon(0.07, 0.205, 0.25, 0.03, 0.79),
    ]
    loft(b, rings, swatch, shade)
    if rim:
        band(b, flat(0.12, 0.2, 0.262, 0.03), flat(0.16, 0.19, 0.3, 0.05), 0.755, 0.79, rim, rim_shade)


def _toggles(b: Builder, n: int) -> None:
    zf = TORSO[1][2]
    for i in range(n):
        y = 0.47 + i * 0.065
        b.box(-0.032, 0.032, y, y + 0.024, zf - 0.016, zf + 0.006, "plaster", 3)


def _belt(b: Builder) -> None:
    y = 0.455
    band(b, flat(0.215, -0.188, 0.188, 0.07), flat(0.232, -0.205, 0.205, 0.075), y, y + 0.036, "timber_dark", 2)
    b.box(-0.035, 0.035, y - 0.006, y + 0.042, -0.216, -0.2, "iron", 3)


def parka_a(rng: random.Random) -> Builder:
    """Fur collar, hood and hem, fur cuffs, a row of bone toggles: the coat people picture."""
    b = Builder()
    _parka_body(b)
    _fur_hem(b, "plaster", 2)
    _fur_cuffs(b, "plaster", 2)
    _collar(b, "plaster", 3)
    _hood(b, COAT, 2, "plaster", 3)
    _toggles(b, 3)
    return b


def parka_b(rng: random.Random) -> Builder:
    """Belted, a brown fur collar, no hood: a working coat."""
    b = Builder()
    _parka_body(b)
    _fur_cuffs(b, "hide", 3)
    _collar(b, "hide", 3)
    _belt(b)
    return b


def parka_c(rng: random.Random) -> Builder:
    """Hood with no rim, fur cuffs, a dark front placket and a patch pocket on the chest."""
    b = Builder()
    _parka_body(b)
    _fur_cuffs(b, "hide", 4)
    _collar(b, "hide", 4)
    _hood(b, COAT, 2, None, 0)
    zf = TORSO[2][2]
    b.box(-0.022, 0.022, HEM + 0.01, 0.66, zf - 0.016, zf + 0.012, "timber_dark", 3)  # placket
    b.box(0.07, 0.165, 0.52, 0.6, zf - 0.012, zf + 0.01, COAT, 1)  # pocket
    b.box(0.065, 0.17, 0.585, 0.607, zf - 0.02, zf + 0.008, "timber_dark", 2)  # its flap
    return b


def parka_d(rng: random.Random) -> Builder:
    """The full winter coat: fur hem, collar and hood rim, toggles and a belt."""
    b = Builder()
    _parka_body(b)
    _fur_hem(b, "hide", 4)
    _fur_cuffs(b, "hide", 4)
    _collar(b, "plaster", 2)
    _hood(b, COAT, 2, "plaster", 2)
    _toggles(b, 2)
    _belt(b)
    return b


# ---------------------------------------------------------------- tribal robe

SKIRT_TOP = 0.34  # its waist, under the tunic's hem at front, sides-behind and back
HAND_GAP = 0.238  # where the hands hang (front corners), the edge steps down below them
SKIRT_TOP_RING = (0.205, -0.17, 0.2, 0.07)  # half-width, front, back, chamfer at the waist


def _waist(x: float, z: float) -> float:
    """The skirt's top edge: at the waist, except at the two front corners where the hands hang beside
    the hips, where it drops below the hands."""
    return HAND_GAP if (abs(x) > 0.12 and z < -0.05) else SKIRT_TOP


def _skirt(b: Builder, hem: float, flare: float) -> None:
    hx, zf, zb, c = SKIRT_TOP_RING
    rings = [
        octagon(hx + flare, zf - flare * 0.6, zb + flare * 0.6, c + flare * 0.5, hem),
        octagon(hx + flare * 0.4, zf - flare * 0.25, zb + flare * 0.25, c + flare * 0.2, (hem + HAND_GAP) / 2),
        octagon(hx, zf, zb, c, _waist),
    ]
    loft(b, rings, COAT)
    # The wrap's overlapping front flap, up to the waist between the hands.
    zf2 = zf - 0.006
    frustum(b, (-0.12 - flare * 0.4, 0.12 + flare * 0.4, zf2 - flare * 0.6 - 0.012, zf2 - flare * 0.6 + 0.004, hem + 0.004),
            (-0.112, 0.112, zf2 - 0.012, zf2 + 0.004, SKIRT_TOP), COAT, 3)


def _cord(b: Builder) -> None:
    """A cord belt round the waist, knotted at the front with its ends hanging."""
    hx, zf, zb, c = SKIRT_TOP_RING
    y = SKIRT_TOP - 0.045
    b.box(-0.13, 0.13, y, y + 0.024, zf - 0.012, zf + 0.012, "timber_dark", 2)
    b.box(-0.13, 0.13, y, y + 0.024, zb - 0.012, zb + 0.012, "timber_dark", 2)
    for x in (0.03, 0.065):
        b.box(x, x + 0.016, y - 0.12, y, zf - 0.022, zf - 0.006, "timber_dark", 3)


def _hem_trim(b: Builder, hem: float, flare: float, swatch: str, shade: int, depth: float) -> None:
    hx, zf, zb, c = SKIRT_TOP_RING
    inner = flat(hx + flare - 0.01, zf - flare * 0.6 + 0.01, zb + flare * 0.6 - 0.01, c + flare * 0.5)
    outer = flat(hx + flare + 0.018, zf - flare * 0.6 - 0.018, zb + flare * 0.6 + 0.018, c + flare * 0.5 + 0.008)
    band(b, inner, outer, hem - depth, hem + 0.03, swatch, shade)


def _fringe(b: Builder, hem: float, flare: float) -> None:
    """Cut leather fringe all round below the hem."""
    pts = octagon(SKIRT_TOP_RING[0] + flare, SKIRT_TOP_RING[1] - flare * 0.6, SKIRT_TOP_RING[2] + flare * 0.6,
                  SKIRT_TOP_RING[3] + flare * 0.5, hem)
    for i in range(len(pts)):
        (x0, _, z0), (x1, _, z1) = pts[i], pts[(i + 1) % len(pts)]
        for t in (0.25, 0.75):
            x, z = x0 + (x1 - x0) * t, z0 + (z1 - z0) * t
            b.box(x - 0.012, x + 0.012, hem - 0.05, hem + 0.01, z - 0.012, z + 0.012, "hide", 1)


def _shell(b: Builder, outer, inner, swatch: str, shade: int) -> None:
    """A closed garment of some thickness: up the outside through the `outer` rings, then back down the
    inside through `inner` (the same rings pulled in), closed at both edges."""
    rings = list(outer) + list(reversed(inner))
    ids = [[b.v(*p) for p in ring] for ring in rings]
    n = len(ids[0])
    for r in range(len(ids)):
        lo, hi = ids[r], ids[(r + 1) % len(ids)]
        for i in range(n):
            j = (i + 1) % n
            b.face([lo[i], lo[j], hi[j], hi[i]], swatch, shade)


# A shoulder cape, neck to mid upper arm: (y, half-width, front, back, chamfer), outside surface.
MANTLE = [
    (0.545, 0.32, -0.19, 0.235, 0.13),
    (0.665, 0.282, -0.185, 0.225, 0.12),
    (0.73, 0.176, -0.19, 0.208, 0.07),
]


def _mantle(b: Builder, swatch: str, shade: int, edge: str | None) -> None:
    """A short cape draped over the shoulders and the top of the arms, closed at the throat."""
    t = 0.02
    outer = [octagon(hx, zf, zb, c, y) for y, hx, zf, zb, c in MANTLE]
    inner = [octagon(hx - t, zf + t, zb - t, c, y - (t if i < 2 else 0)) for i, (y, hx, zf, zb, c) in enumerate(MANTLE)]
    _shell(b, outer, inner, swatch, shade)
    if edge:
        y, hx, zf, zb, c = MANTLE[0]
        band(b, flat(hx - 0.022, zf + 0.022, zb - 0.022, c), flat(hx + 0.016, zf - 0.016, zb + 0.016, c),
             y - 0.025, y + 0.03, edge, 2)


def robe_a(rng: random.Random) -> Builder:
    """A wrapped hide skirt to the knee, belted with a cord."""
    b = Builder()
    _skirt(b, 0.13, 0.03)
    _cord(b)
    return b


def robe_b(rng: random.Random) -> Builder:
    """Fringed all round below the knee."""
    b = Builder()
    _skirt(b, 0.15, 0.03)
    _fringe(b, 0.15, 0.03)
    _cord(b)
    return b


def robe_c(rng: random.Random) -> Builder:
    """Long, to the shin, under a fur mantle."""
    b = Builder()
    _skirt(b, 0.085, 0.045)
    _cord(b)
    _mantle(b, "plaster", 2, None)
    return b


def robe_d(rng: random.Random) -> Builder:
    """Fur-banded hem and a hide mantle edged in fur: the robe of someone who has done well."""
    b = Builder()
    _skirt(b, 0.12, 0.035)
    _hem_trim(b, 0.12, 0.035, "plaster", 2, 0.02)
    _cord(b)
    _mantle(b, COAT, 2, "plaster")
    return b


PIECES = {
    "Apparel_Parka_Worn_a": parka_a,
    "Apparel_Parka_Worn_b": parka_b,
    "Apparel_Parka_Worn_c": parka_c,
    "Apparel_Parka_Worn_d": parka_d,
    "Apparel_TribalRobe_Worn_a": robe_a,
    "Apparel_TribalRobe_Worn_b": robe_b,
    "Apparel_TribalRobe_Worn_c": robe_c,
    "Apparel_TribalRobe_Worn_d": robe_d,
}
