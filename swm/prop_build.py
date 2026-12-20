"""Runs inside Blender (background) or with the `bpy` module: builds per-face-painted prop families.

    python swm/prop_build.py props/era_props.toml <out dir> [Family ...]     # with bpy as a module
    blender -b --python swm/prop_build.py -- props/era_props.toml <out dir>

A prop family is a defName family (or an era look of one, `Bed_SticksAndStones`), authored in Unity's
axes with the kit Builder (recipes/kit_house.py) and painted per face by palette swatch and shade, like
the house kit. Unlike a kit piece it follows the Host's model contract: four variants `<Family>_a..d`,
each from its own seed, the footprint centred on the origin and resting on the ground, a convex
`UCX_<Name>_01` collision child, and the visual plus collision triangles inside the family's budget.

Writes <out>/<Family>_<v>.fbx and <out>/props.report.json, and fails when a variant is over budget.
"""

import importlib
import json
import random
import sys
import tomllib
from pathlib import Path

import bpy  # noqa: I001  (bpy first: as a module it provides bmesh)
import bmesh

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from swm.blender_build import export_fbx  # noqa: E402
from swm.kit_build import SHADE_COUNT, U, load_palette  # noqa: E402

VARIANTS = "abcd"
PIECE_LETTERS = "abcdefgh"


def ground(built) -> None:
    """Footprint centre to the origin, lowest point to y = 0 (the Host's Sandstone_a convention). A recipe that
    authors a multi-cell building on its exact footprint sets `centred`, so a porch or a ladder reaching out at
    the front does not shift the building off its cells; only its lowest point is set on the ground."""
    xs = [p[0] for p in built.verts]
    zs = [p[2] for p in built.verts]
    low = min(p[1] for p in built.verts)
    cx, cz = (min(xs) + max(xs)) / 2, (min(zs) + max(zs)) / 2
    if getattr(built, "centred", False):
        cx = cz = 0.0
    built.verts = [(x - cx, y - low, z - cz) for x, y, z in built.verts]


def mesh_object(name: str, built, palette: dict) -> bpy.types.Object:
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata([U(*p) for p in built.verts], [], [f for f, _, _ in built.faces])
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(bpy.data.materials.new(f"M_{name}_PBR"))
    uv = mesh.uv_layers.new(name="UVMap")
    for poly, (_, swatch, shade) in zip(mesh.polygons, built.faces):
        if swatch not in palette:
            raise KeyError(f"{name}: no palette swatch {swatch!r}")
        u, v = palette[swatch]["uvs"][max(0, min(SHADE_COUNT - 1, shade))]
        for li in poly.loop_indices:
            uv.data[li].uv = (u, v)
    # A recipe may mark faces smooth-shaded (a tree's leaf masses and limbs); the rest stay flat.
    for i in getattr(built, "smooth", ()):
        mesh.polygons[i].use_smooth = True
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(mesh)
    bm.free()
    mesh.update()
    return obj


def collision(name: str, obj: bpy.types.Object) -> bpy.types.Object:
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    hull = bmesh.ops.convex_hull(bm, input=bm.verts)
    bmesh.ops.delete(bm, geom=hull["geom_interior"] + hull["geom_unused"], context="VERTS")
    bmesh.ops.triangulate(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new(f"UCX_{name}_01")
    bm.to_mesh(mesh)
    bm.free()
    ucx = bpy.data.objects.new(f"UCX_{name}_01", mesh)
    bpy.context.collection.objects.link(ucx)
    return ucx


def triangles(obj: bpy.types.Object) -> int:
    return sum(len(p.vertices) - 2 for p in obj.data.polygons)


def main(argv: list[str]) -> int:
    spec_path, out_dir = Path(argv[0]), Path(argv[1])
    only = set(argv[2:])
    spec = tomllib.loads(spec_path.read_text(encoding="utf-8"))
    recipe = importlib.import_module(f"recipes.{spec['recipe']}")
    palette = load_palette()
    out_dir.mkdir(parents=True, exist_ok=True)
    report, over = {}, []
    for fi, (family, budget) in enumerate(spec["families"].items()):
        if only and family not in only:
            continue
        make = recipe.FAMILIES[family]
        # A family of joining pieces may have more than four (a channel's crossing, `_e`); every other family has
        # the Host's four variants.
        letters = PIECE_LETTERS[: getattr(make, "pieces", len(VARIANTS))]
        for vi, letter in enumerate(letters):
            name = f"{family}_{letter}"
            bpy.ops.wm.read_factory_settings(use_empty=True)
            rng = random.Random(spec["seed"] * 1000 + fi * 10 + vi)
            # A family whose variants are different pieces (a fence's end, straight, corner and tee) takes the
            # variant's index too; every other family's variants are the same piece from another seed.
            built = make(rng, vi) if getattr(make, "per_variant", False) else make(rng)
            ground(built)
            obj = mesh_object(name, built, palette)
            ucx = collision(name, obj)
            tris = triangles(obj) + triangles(ucx)
            report[name] = {"triangles": tris, "visual": triangles(obj), "collision": triangles(ucx), "budget": budget}
            if tris > budget:
                over.append(name)
            export_fbx([obj, ucx], out_dir / f"{name}.fbx")
            print(f"{name}: {tris} triangles (budget {budget})")
    (out_dir / "props.report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    if over:
        print(f"over budget: {', '.join(over)}")
        return 1
    return 0


if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    sys.exit(main(args))
