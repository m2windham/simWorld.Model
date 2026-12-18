"""The world's trees: one mature model per species, four variants each (`Plant_Tree<Species>_a..d`).

Trees belong to the land register (orders/MANIFEST.md): soft, rounded silhouettes, the warm earth palette and a
value spread per facet, nothing with a hard outline. So crowns are built from rough, smooth-shaded leaf masses,
trunks are smooth tapered limbs, and only the colours come from the palette (leaf, leaf_dry, moss, bark, ...).

Scale: a person in the game is one unit tall and the shipped poplar about 2.8, so a tree is not drawn at real
size. Each species keeps its real height relative to the others, mapped as 0.9 + 0.08 x (mature height in
metres), the mapping the poplar's 25 m and 2.8 units already sit on. Crowns spill past their own cell, as real
canopies do; trees are pass-through. The Host grows a plant by scaling this mature model (0.25 + 0.75 x growth),
so there are no growth stages here.

Each species is drawn from the real tree, the shape a forester would know it by at a distance:

- Oak: thick furrowed trunk, low spreading limbs, a broad irregular crown wider than tall.
- Maple: smooth grey trunk under a dense, rounded crown.
- Birch: slender white trunk with dark marks, a narrow airy crown of small leaf masses.
- Willow: short stout trunk, a wide dome with long drooping curtains nearly to the ground.
- Pine: tall straight trunk, orange-brown above, a high crown of flat long-needled tufts.
- Spruce: a dark, dense cone of tiers to the ground.
- Cypress (the Mediterranean one): a narrow dark flame.
- Olive: a short gnarled, twisted trunk under a wide silver-green crown.
- Acacia: a thin trunk forking into a flat-topped umbrella.
- Dragon tree: a thick trunk forking again and again into an umbrella of stiff leaf tufts.
- Palm: a bare ringed trunk, gently curved, under a crown of drooping fronds.
- Trumpet tree (cecropia): a pale trunk with a few candelabra branches, each ending in huge hand-shaped leaves.
- Teak: a very tall straight trunk with a crown of large leaves high up.
- Bamboo: a clump of thin jointed green stems, a giant grass, feathery at the top.
"""

from __future__ import annotations

import math
import random

from recipes.era_props import Prop, _frustum


def scale_for(metres: float) -> float:
    """Mature height in game units for a tree of the given real height (see module doc)."""
    return 0.9 + 0.08 * metres


class Tree(Prop):
    """A Prop that marks some faces smooth-shaded (swm/prop_build.py reads `smooth`)."""

    def __init__(self) -> None:
        super().__init__()
        self.smooth: set[int] = set()

    def smoothing(self):
        """Context: every face added inside is smooth-shaded."""
        tree = self

        class _S:
            def __enter__(self):
                self.start = len(tree.faces)

            def __exit__(self, *exc):
                tree.smooth.update(range(self.start, len(tree.faces)))

        return _S()


# ---- shapes ----------------------------------------------------------------------------------

_T = (1 + 5 ** 0.5) / 2
_ICO_V = [(-1, _T, 0), (1, _T, 0), (-1, -_T, 0), (1, -_T, 0), (0, -1, _T), (0, 1, _T), (0, -1, -_T), (0, 1, -_T),
          (_T, 0, -1), (_T, 0, 1), (-_T, 0, -1), (-_T, 0, 1)]
_ICO_F = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6),
          (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10),
          (8, 6, 7), (9, 8, 1)]


def _unit(v):
    n = math.sqrt(sum(c * c for c in v))
    return tuple(c / n for c in v)


def _icosphere(sub: int):
    verts = [_unit(v) for v in _ICO_V]
    faces = list(_ICO_F)
    for _ in range(sub):
        mid = {}

        def m(a, b):
            key = (min(a, b), max(a, b))
            if key not in mid:
                verts.append(_unit(tuple((verts[a][i] + verts[b][i]) / 2 for i in range(3))))
                mid[key] = len(verts) - 1
            return mid[key]

        nf = []
        for a, b, c in faces:
            ab, bc, ca = m(a, b), m(b, c), m(c, a)
            nf += [(a, ab, ca), (b, bc, ab), (c, ca, bc), (ab, bc, ca)]
        faces = nf
    return verts, faces


_ICO = {s: _icosphere(s) for s in (0, 1)}


def blob(p: Tree, rng, cx, cy, cz, rx, ry, rz, swatch, shade=2, sub=1, rough=0.14, light=True):
    """A rough leaf mass: an icosphere of radii (rx, ry, rz) with each vertex pushed in or out at random.
    Faces turned to the sky take a lighter shade and faces underneath a darker one, the shading of a real
    crown, plus a little noise so no two masses read the same."""
    verts, faces = _ICO[sub]
    idx = []
    for x, y, z in verts:
        k = 1 + rng.uniform(-rough, rough)
        idx.append(p.v(cx + x * rx * k, cy + y * ry * k, cz + z * rz * k))
    with p.smoothing():
        for a, b, c in faces:
            ny = (verts[a][1] + verts[b][1] + verts[c][1]) / 3
            s = shade
            if light:
                s += 1 if ny > 0.45 else (-1 if ny < -0.35 else 0)
            if rng.random() < 0.07:
                s += rng.choice((-1, 1))
            p.face([idx[a], idx[c], idx[b]], swatch, max(0, min(4, s)))


def limb(p: Tree, a, b, r0, r1, swatch, shade=2, seg=7):
    """A smooth tapered limb from a to b."""
    with p.smoothing():
        _frustum(p, a, b, r0, r1, swatch, shade, seg=seg)


def trunk(p: Tree, rng, h, r0, r1, swatch="bark", shade=2, flare=True, lean=(0.0, 0.0), seg=7):
    """An upright trunk from the ground to height h, with root flare at its foot. Returns the top point."""
    top = (lean[0], h, lean[1])
    limb(p, (0.0, 0.0, 0.0), top, r0, r1, swatch, shade, seg)
    if flare:
        n = rng.randint(3, 4)
        a0 = rng.uniform(0, 2 * math.pi)
        for i in range(n):
            a = a0 + 2 * math.pi * i / n + _j(rng, 0.3)
            out = r0 * rng.uniform(1.9, 2.5)
            limb(p, (0.0, r0 * 1.4, 0.0), (out * math.cos(a), 0.0, out * math.sin(a)), r0 * 0.55, r0 * 0.18,
                 swatch, max(0, shade - 1), seg=4)
    return top


def lathe(p: Tree, rng, cx, cz, rings, swatch, shade=2, seg=8, rough=0.1):
    """A smooth shape of revolution from (radius, height) rings, bottom to top, closed at both ends."""
    rows = []
    for r, y in rings:
        if r <= 0:
            rows.append([p.v(cx, y, cz)])
            continue
        rows.append([p.v(cx + r * (1 + _j(rng, rough)) * math.cos(2 * math.pi * i / seg), y,
                         cz + r * (1 + _j(rng, rough)) * math.sin(2 * math.pi * i / seg)) for i in range(seg)])
    with p.smoothing():
        for k in range(len(rows) - 1):
            lo, hi = rows[k], rows[k + 1]
            frac = k / max(1, len(rows) - 2)
            s = max(0, min(4, shade + (1 if frac > 0.6 else 0) + (rng.choice((-1, 0, 0, 1)))))
            for i in range(seg):
                j = (i + 1) % seg
                if len(lo) == 1:
                    p.face([lo[0], hi[j], hi[i]], swatch, max(0, shade - 1))
                elif len(hi) == 1:
                    p.face([lo[i], lo[j], hi[0]], swatch, s)
                else:
                    p.face([lo[i], lo[j], hi[j], hi[i]], swatch, s)


def leaf_plate(p: Tree, c, ang, length, width, droop, swatch, shade=2, thick=0.012, segs=3):
    """A thin, slightly drooping blade from point c outward at angle ang (radians, about y), for fronds and big
    leaves. Built as a thin closed solid so it shows from both sides."""
    ca, sa = math.cos(ang), math.sin(ang)
    pts = []
    n = segs
    for k in range(n + 1):
        t = k / n
        d = length * t
        y = c[1] - droop * t * t
        w = width * math.sin(math.pi * min(1.0, 0.15 + t * 0.85)) * (1 - 0.3 * t)
        pts.append((c[0] + ca * d, y, c[2] + sa * d, w))
    for k in range(n):
        x0, y0, z0, w0 = pts[k]
        x1, y1, z1, w1 = pts[k + 1]
        # a flat quad across the blade, as a thin box section
        q = [(x0 - sa * w0, y0, z0 + ca * w0), (x0 + sa * w0, y0, z0 - ca * w0), (x1 + sa * w1, y1, z1 - ca * w1),
             (x1 - sa * w1, y1, z1 + ca * w1)]
        top = [p.v(x, y + thick, z) for x, y, z in q]
        bot = [p.v(x, y, z) for x, y, z in q]
        p.face(top, swatch, min(4, shade + 1))
        p.face(list(reversed(bot)), swatch, max(0, shade - 1))
        for i in range(4):
            j = (i + 1) % 4
            p.face([bot[i], bot[j], top[j], top[i]], swatch, shade)


def _j(rng, span):
    return rng.uniform(-span, span)


def _ring_points(rng, n, r, jitter=0.35):
    a0 = rng.uniform(0, 2 * math.pi)
    return [(a0 + 2 * math.pi * i / n + _j(rng, jitter), r * rng.uniform(0.75, 1.1)) for i in range(n)]


# ---- species ---------------------------------------------------------------------------------


def oak(rng: random.Random) -> Tree:
    p = Tree()
    H = scale_for(22) * rng.uniform(0.92, 1.06)
    fork = H * rng.uniform(0.34, 0.4)
    top = trunk(p, rng, fork, 0.12, 0.09, "bark", 1)
    # Three or four low, spreading limbs, each carrying part of the crown.
    for a, r in _ring_points(rng, rng.randint(3, 4), 0.55):
        end = (math.cos(a) * r, fork + H * rng.uniform(0.22, 0.32), math.sin(a) * r)
        limb(p, top, end, 0.07, 0.035, "bark", 1, seg=5)
        blob(p, rng, end[0], end[1] + 0.12, end[2], rng.uniform(0.38, 0.5), rng.uniform(0.28, 0.36),
             rng.uniform(0.38, 0.5), "leaf", 2)
    # The crown's top and heart: broad, wider than tall.
    blob(p, rng, _j(rng, 0.1), H - 0.42, _j(rng, 0.1), 0.62, 0.42, 0.6, "leaf", 2)
    for a, r in _ring_points(rng, 3, 0.4):
        blob(p, rng, math.cos(a) * r, H - 0.62 + _j(rng, 0.1), math.sin(a) * r, 0.42, 0.32, 0.42, "leaf", 2)
    return p


def maple(rng: random.Random) -> Tree:
    p = Tree()
    H = scale_for(22) * rng.uniform(0.9, 1.04)
    top = trunk(p, rng, H * 0.42, 0.095, 0.07, "granite", 2)
    cy = H - 0.72
    blob(p, rng, 0.0, cy, 0.0, 0.66, 0.68, 0.66, "leaf", 3, rough=0.1)
    for a, r in _ring_points(rng, 5, 0.42, 0.25):
        blob(p, rng, math.cos(a) * r, cy + _j(rng, 0.25), math.sin(a) * r, 0.36, 0.34, 0.36, "leaf", 3)
    blob(p, rng, _j(rng, 0.1), H - 0.3, _j(rng, 0.1), 0.36, 0.3, 0.36, "leaf", 3)
    limb(p, top, (0.0, cy, 0.0), 0.07, 0.04, "granite", 2, seg=5)
    return p


def birch(rng: random.Random) -> Tree:
    p = Tree()
    H = scale_for(15) * rng.uniform(0.92, 1.06)
    lean = (_j(rng, 0.08), _j(rng, 0.08))
    top = trunk(p, rng, H * 0.92, 0.055, 0.025, "limestone", 4, flare=False, lean=lean, seg=6)
    # Dark marks on the white bark: short dark bands, as lenticels and fissures read at a distance.
    for k in range(rng.randint(4, 6)):
        t = rng.uniform(0.08, 0.6)
        y = H * 0.92 * t
        cx, cz = lean[0] * t, lean[1] * t
        r = 0.055 + (0.025 - 0.055) * t + 0.004
        a = rng.uniform(0, 2 * math.pi)
        p.box(cx + math.cos(a) * r - 0.02, cx + math.cos(a) * r + 0.02, y, y + 0.025, cz + math.sin(a) * r - 0.02,
              cz + math.sin(a) * r + 0.02, "timber_dark", 1)
    # A narrow airy crown: loose clusters of small leaf masses hung off the upper trunk, light showing between.
    n = rng.randint(4, 5)
    for i in range(n):
        t = 0.45 + 0.5 * i / (n - 1)
        a = rng.uniform(0, 2 * math.pi)
        r = rng.uniform(0.14, 0.26) * (1.1 - 0.6 * (t - 0.45))
        x, z = lean[0] * t + math.cos(a) * r, lean[1] * t + math.sin(a) * r
        s = rng.uniform(0.17, 0.24) * (1.15 - 0.5 * (t - 0.45))
        limb(p, (lean[0] * t, H * t - 0.12, lean[1] * t), (x, H * t, z), 0.012, 0.008, "timber_dark", 1, seg=3)
        blob(p, rng, x, H * t, z, s, s * 1.15, s * 0.9, "leaf", 3, sub=1, rough=0.24)
        blob(p, rng, x + math.cos(a + 1.6) * s * 0.8, H * t - s * 0.5, z + math.sin(a + 1.6) * s * 0.8, s * 0.6,
             s * 0.7, s * 0.6, "leaf", 3, sub=0, rough=0.2)
    blob(p, rng, top[0], H - 0.06, top[2], 0.12, 0.16, 0.12, "leaf", 3, sub=0)
    return p


def willow(rng: random.Random) -> Tree:
    p = Tree()
    H = scale_for(12) * rng.uniform(0.94, 1.06)
    fork = H * 0.38
    top = trunk(p, rng, fork, 0.12, 0.09, "bark", 2)
    for a, r in _ring_points(rng, 3, 0.3):
        limb(p, top, (math.cos(a) * r, H * 0.78, math.sin(a) * r), 0.06, 0.03, "bark", 2, seg=5)
    # The dome, then the curtains hanging from its rim nearly to the ground.
    blob(p, rng, 0.0, H * 0.8, 0.0, 0.62, 0.34, 0.62, "moss", 3, rough=0.1)
    for a, r in _ring_points(rng, 2, 0.28, 0.6):
        blob(p, rng, math.cos(a) * r, H * 0.86, math.sin(a) * r, 0.34, 0.22, 0.34, "moss", 3, rough=0.14)
    n = rng.randint(13, 15)
    a0 = rng.uniform(0, 2 * math.pi)
    for i in range(n):
        a = a0 + 2 * math.pi * i / n + _j(rng, 0.15)
        r = rng.uniform(0.46, 0.58) if i % 2 else rng.uniform(0.3, 0.44)
        bottom = H * rng.uniform(0.14, 0.44)
        top_y = H * 0.76
        w = rng.uniform(0.1, 0.14)
        cx, cz = math.cos(a) * r, math.sin(a) * r
        # A hanging strand: widest just under the dome, tapering to a tip, drooping a little outward.
        rings = [(0.0, bottom), (w * 0.5, bottom + 0.1), (w, bottom + (top_y - bottom) * 0.5), (w * 0.8, top_y)]
        lathe(p, rng, cx, cz, rings, "moss", 3 if i % 3 else 4, seg=5, rough=0.2)
    return p


def pine(rng: random.Random) -> Tree:
    p = Tree()
    H = scale_for(25) * rng.uniform(0.92, 1.06)
    lean = (_j(rng, 0.05), _j(rng, 0.05))
    low = H * 0.5
    limb(p, (0.0, 0.0, 0.0), (lean[0] * 0.5, low, lean[1] * 0.5), 0.085, 0.06, "bark", 1)
    for i in range(3):
        a = rng.uniform(0, 2 * math.pi) + i * 2.1
        limb(p, (0.0, 0.1, 0.0), (0.2 * math.cos(a), 0.0, 0.2 * math.sin(a)), 0.05, 0.015, "bark", 0, seg=4)
    # The upper trunk of a Scots pine is orange-brown.
    top = (lean[0], H * 0.88, lean[1])
    limb(p, (lean[0] * 0.5, low, lean[1] * 0.5), top, 0.06, 0.03, "sandstone", 1, seg=6)
    # A high crown of flat tufts on short branches.
    n = rng.randint(5, 6)
    for i in range(n):
        t = i / (n - 1)
        y = H * (0.62 + 0.3 * t)
        a = rng.uniform(0, 2 * math.pi)
        r = (0.42 - 0.3 * t) * rng.uniform(0.8, 1.1)
        bx, bz = lean[0] + math.cos(a) * r, lean[1] + math.sin(a) * r
        limb(p, (lean[0] * (0.5 + 0.5 * t), y - 0.06, lean[1] * (0.5 + 0.5 * t)), (bx, y, bz), 0.025, 0.015, "bark",
             1, seg=4)
        s = 0.34 - 0.14 * t
        blob(p, rng, bx, y + 0.04, bz, s, s * 0.42, s, "leaf", 1, rough=0.18)
    blob(p, rng, top[0], H - 0.12, top[2], 0.2, 0.14, 0.2, "leaf", 1)
    return p


def spruce(rng: random.Random) -> Tree:
    p = Tree()
    H = scale_for(25) * rng.uniform(0.9, 1.05)
    limb(p, (0.0, 0.0, 0.0), (0.0, 0.35, 0.0), 0.07, 0.06, "bark", 1, seg=6)
    # Tiers of dark, drooping cones, each skirt reaching out past the one above, to the ground.
    n = 5
    base = 0.18
    for i in range(n):
        t = i / n
        y0 = base + (H - base) * t * 0.92
        r = 0.6 * (1 - t) ** 0.9 + 0.06
        h = (H - base) * 0.34 * (1 - 0.35 * t)
        rings = [(r * 0.45, y0 + 0.05), (r * (1 + _j(rng, 0.06)), y0), (r * 0.62, y0 + h * 0.45),
                 (r * 0.2, y0 + h * 0.85), (0.0, y0 + h)]
        lathe(p, rng, 0.0, 0.0, rings, "leaf", 0 if i < 3 else 1, seg=8, rough=0.12)
    return p


def cypress(rng: random.Random) -> Tree:
    p = Tree()
    H = scale_for(17) * rng.uniform(0.92, 1.06)
    limb(p, (0.0, 0.0, 0.0), (0.0, 0.3, 0.0), 0.06, 0.05, "bark", 1, seg=6)
    w = 0.25 * rng.uniform(0.9, 1.1)
    rings = [(0.0, 0.16), (w * 0.75, 0.2), (w, 0.5), (w * 0.98, H * 0.4), (w * 0.82, H * 0.62), (w * 0.55, H * 0.8),
             (w * 0.25, H * 0.93), (0.0, H)]
    lathe(p, rng, 0.0, 0.0, rings, "leaf", 0, seg=9, rough=0.14)
    # Two or three lumps on the flanks, so the flame is not a turned spindle.
    for _ in range(rng.randint(2, 3)):
        a = rng.uniform(0, 2 * math.pi)
        y = H * rng.uniform(0.3, 0.7)
        blob(p, rng, math.cos(a) * w * 0.7, y, math.sin(a) * w * 0.7, w * 0.55, H * 0.12, w * 0.55, "leaf", 0, sub=0)
    return p


def olive(rng: random.Random) -> Tree:
    p = Tree()
    H = scale_for(6) * rng.uniform(0.95, 1.1)
    # A gnarled trunk: two or three thick stems that twist apart from a swollen base.
    limb(p, (0.0, 0.0, 0.0), (0.0, 0.18, 0.0), 0.16, 0.12, "granite", 1, seg=7)
    ends = []
    for a, r in _ring_points(rng, rng.randint(2, 3), 0.32, 0.5):
        mid = (math.cos(a + 0.8) * r * 0.5, H * 0.32, math.sin(a + 0.8) * r * 0.5)
        end = (math.cos(a) * r, H * 0.55, math.sin(a) * r)
        limb(p, (0.0, 0.15, 0.0), mid, 0.085, 0.07, "granite", 1, seg=6)
        limb(p, mid, end, 0.07, 0.04, "granite", 1, seg=6)
        ends.append(end)
    # A wide, open, silver-green crown.
    for e in ends:
        blob(p, rng, e[0], e[1] + 0.2, e[2], 0.4, 0.24, 0.4, "moss", 4, rough=0.2)
    blob(p, rng, _j(rng, 0.08), H * 0.84, _j(rng, 0.08), 0.48, 0.24, 0.48, "moss", 4, rough=0.2)
    blob(p, rng, _j(rng, 0.2), H * 0.95, _j(rng, 0.2), 0.26, 0.14, 0.26, "moss", 4, sub=0)
    return p


def acacia(rng: random.Random) -> Tree:
    p = Tree()
    H = scale_for(9) * rng.uniform(0.94, 1.08)
    fork = H * 0.42
    top = trunk(p, rng, fork, 0.06, 0.05, "bark", 2, flare=False)
    crown = H * 0.82
    for a, r in _ring_points(rng, rng.randint(3, 4), 0.48, 0.4):
        end = (math.cos(a) * r, crown, math.sin(a) * r)
        limb(p, top, end, 0.04, 0.02, "bark", 2, seg=5)
    # The flat umbrella: wide, thin leaf layers with a flat top.
    blob(p, rng, 0.0, crown + 0.1, 0.0, 0.78, 0.12, 0.78, "moss", 2, rough=0.12)
    for a, r in _ring_points(rng, 4, 0.48, 0.4):
        blob(p, rng, math.cos(a) * r, crown + 0.06 + _j(rng, 0.03), math.sin(a) * r, 0.36, 0.09, 0.36, "leaf", 1,
             rough=0.15)
    return p


def drago(rng: random.Random) -> Tree:
    p = Tree()
    H = scale_for(9) * rng.uniform(0.94, 1.06)
    fork = H * 0.45
    top = trunk(p, rng, fork, 0.13, 0.11, "granite", 2)
    # It forks and forks again, thick arms rising outward, each ending in a tuft of stiff sword leaves.
    tips = []
    for a, r in _ring_points(rng, 3, 0.26, 0.3):
        mid = (math.cos(a) * r, fork + H * 0.18, math.sin(a) * r)
        limb(p, top, mid, 0.08, 0.065, "granite", 2, seg=6)
        for k in (-0.5, 0.5):
            end = (math.cos(a + k) * (r + 0.28), H * 0.82 + _j(rng, 0.04), math.sin(a + k) * (r + 0.28))
            limb(p, mid, end, 0.05, 0.04, "granite", 2, seg=5)
            tips.append(end)
    for x, y, z in tips:
        # A tuft: a dense rounded cushion with a few stiff blades standing out of it.
        blob(p, rng, x, y + 0.08, z, 0.2, 0.13, 0.2, "leaf", 1, sub=0, rough=0.1)
        for b in range(3):
            ang = rng.uniform(0, 2 * math.pi)
            tip = (x + math.cos(ang) * 0.2, y + 0.2 + rng.uniform(0, 0.06), z + math.sin(ang) * 0.2)
            with p.smoothing():
                _frustum(p, (x, y + 0.08, z), tip, 0.035, 0.0, "leaf", 2, seg=3)
    return p


def palm(rng: random.Random) -> Tree:
    p = Tree()
    H = scale_for(17) * rng.uniform(0.92, 1.06)
    # A gently curved, ringed trunk: segments that alternate shade, leaning a little more toward the top.
    a = rng.uniform(0, 2 * math.pi)
    bend = rng.uniform(0.12, 0.28)
    n = 7
    prev = (0.0, 0.0, 0.0)
    for i in range(1, n + 1):
        t = i / n
        pt = (math.cos(a) * bend * t * t, H * 0.9 * t, math.sin(a) * bend * t * t)
        r0 = 0.075 - 0.025 * (i - 1) / n
        limb(p, prev, pt, r0 * 1.06, r0 - 0.004, "bark" if i % 2 else "wood_pale", 1 if i % 2 else 0, seg=6)
        prev = pt
    top = prev
    # A few coconuts under the crown, and the crown of drooping fronds.
    for _ in range(rng.randint(2, 4)):
        ang = rng.uniform(0, 2 * math.pi)
        blob(p, rng, top[0] + math.cos(ang) * 0.07, top[1] - 0.05, top[2] + math.sin(ang) * 0.07, 0.05, 0.05, 0.05,
             "bark", 1, sub=0, light=False)
    blob(p, rng, top[0], top[1] + 0.03, top[2], 0.09, 0.08, 0.09, "leaf", 2, sub=0)
    nf = rng.randint(8, 9)
    a0 = rng.uniform(0, 2 * math.pi)
    for i in range(nf):
        ang = a0 + 2 * math.pi * i / nf + _j(rng, 0.15)
        up = i % 3 == 0
        leaf_plate(p, (top[0], top[1] + 0.04, top[2]), ang, rng.uniform(0.62, 0.78), 0.11,
                   rng.uniform(0.18, 0.28) if up else rng.uniform(0.38, 0.55), "leaf", 2)
    return p


def cecropia(rng: random.Random) -> Tree:
    p = Tree()
    H = scale_for(17) * rng.uniform(0.92, 1.06)
    fork = H * 0.55
    top = trunk(p, rng, fork, 0.065, 0.05, "limestone", 2)
    # Sparse candelabra branches curving up, each with a cluster of huge hand-shaped leaves at its end.
    arms = [(top[0], H * 0.95, top[2])]
    limb(p, top, arms[0], 0.05, 0.03, "limestone", 2, seg=6)
    for a, r in _ring_points(rng, rng.randint(3, 4), 0.42, 0.4):
        elbow = (math.cos(a) * r * 0.75, fork + 0.08, math.sin(a) * r * 0.75)
        end = (math.cos(a) * r, H * rng.uniform(0.78, 0.9), math.sin(a) * r)
        limb(p, top, elbow, 0.04, 0.035, "limestone", 2, seg=5)
        limb(p, elbow, end, 0.035, 0.025, "limestone", 2, seg=5)
        arms.append(end)
    for x, y, z in arms:
        # A hand-shaped leaf: seven lobes spread from one point, drooping a little at the tips.
        a0 = rng.uniform(0, 2 * math.pi)
        for k in range(6):
            leaf_plate(p, (x, y + 0.03, z), a0 + 2 * math.pi * k / 6, 0.3, 0.075, 0.1, "leaf", 2, thick=0.01, segs=2)
    return p


def teak(rng: random.Random) -> Tree:
    p = Tree()
    H = scale_for(30) * rng.uniform(0.9, 1.02)
    top = trunk(p, rng, H * 0.6, 0.1, 0.07, "bark", 3)
    limb(p, top, (top[0], H * 0.8, top[2]), 0.07, 0.04, "bark", 3, seg=6)
    # A crown high up: rounded masses, with a few of the huge leaves standing out at its edge.
    blob(p, rng, 0.0, H * 0.83, 0.0, 0.52, 0.34, 0.52, "leaf", 2, rough=0.16)
    for a, r in _ring_points(rng, 4, 0.36, 0.3):
        blob(p, rng, math.cos(a) * r, H * 0.75 + _j(rng, 0.08), math.sin(a) * r, 0.34, 0.26, 0.34, "leaf", 2)
    blob(p, rng, _j(rng, 0.1), H - 0.16, _j(rng, 0.1), 0.3, 0.2, 0.3, "leaf", 3)
    for k in range(rng.randint(5, 6)):
        ang = rng.uniform(0, 2 * math.pi)
        y = H * rng.uniform(0.68, 0.86)
        leaf_plate(p, (math.cos(ang) * 0.45, y, math.sin(ang) * 0.45), ang, 0.26, 0.11, 0.08, "leaf", 2)
    return p


def bamboo(rng: random.Random) -> Tree:
    p = Tree()
    H = scale_for(12) * rng.uniform(0.94, 1.06)
    n = rng.randint(9, 10)
    for i in range(n):
        a = rng.uniform(0, 2 * math.pi)
        r = rng.uniform(0.0, 0.22)
        bx, bz = math.cos(a) * r, math.sin(a) * r
        h = H * rng.uniform(0.7, 1.0)
        lean = rng.uniform(0.05, 0.16)
        tx, tz = bx + math.cos(a) * lean * h, bz + math.sin(a) * lean * h
        rad = rng.uniform(0.022, 0.03)
        segs = 4
        prev = (bx, 0.0, bz)
        for s in range(1, segs + 1):
            t = s / segs
            pt = (bx + (tx - bx) * t * t, h * t, bz + (tz - bz) * t * t)
            # Each stem joint shows as a change of shade: the jointed culm of a giant grass.
            limb(p, prev, pt, rad, rad * 0.92, "leaf", 3 if s % 2 else 2, seg=3)
            prev = pt
        # Feathery sprays: narrow drooping blades off the upper stem, and a small leafy tip.
        for k in range(2):
            t = 0.7 + 0.2 * k
            cx = bx + (tx - bx) * t * t
            cz = bz + (tz - bz) * t * t
            ang = a + rng.uniform(-1.2, 1.2) + k * 2.4
            leaf_plate(p, (cx, h * t, cz), ang, rng.uniform(0.24, 0.32), 0.045, 0.12, "leaf", 2, thick=0.008, segs=2)
        blob(p, rng, tx, h + 0.02, tz, 0.07, 0.09, 0.07, "leaf", 3, sub=0, rough=0.25)
    return p


FAMILIES = {
    "Plant_TreeOak": oak,
    "Plant_TreeMaple": maple,
    "Plant_TreeBirch": birch,
    "Plant_TreeWillow": willow,
    "Plant_TreePine": pine,
    "Plant_TreeSpruce": spruce,
    "Plant_TreeCypress": cypress,
    "Plant_TreeOlive": olive,
    "Plant_TreeAcacia": acacia,
    "Plant_TreeDrago": drago,
    "Plant_TreePalm": palm,
    "Plant_TreeCecropia": cecropia,
    "Plant_TreeTeak": teak,
    "Plant_TreeBamboo": bamboo,
}
