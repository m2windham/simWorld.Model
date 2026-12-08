"""Runs inside Blender (background) or with the `bpy` module: builds a kit's pieces and exports FBX.

    blender -b --python swm/kit_build.py -- kits/house_kit.toml <out dir>
    python swm/kit_build.py kits/house_kit.toml <out dir>          # with bpy installed as a module

A kit piece is not a defName family (see recipes/kit_house.py): no variants, no collision child,
no origin grounding, because the Host places it in its own kit frame. Writes <out>/<Piece>.fbx and
<out>/kit.report.json (triangles per piece), and fails when a piece is over the kit's cap.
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

SHADE_COUNT = 5


def load_palette() -> dict:
    return json.loads((ROOT / "palette" / "palette.json").read_text(encoding="utf-8"))["swatches"]


def U(x: float, y: float, z: float) -> tuple[float, float, float]:
    """A point in Unity's axes, as Blender must hold it for the exporter (Unity (-bx, bz, -by))."""
    return (-x, -z, y)


def build_piece(name: str, make, seed: int, palette: dict) -> bpy.types.Object:
    built = make(random.Random(seed))
    mesh = bpy.data.meshes.new(name)
    verts = [U(*p) for p in built.verts]
    faces = [f for f, _, _ in built.faces]
    mesh.from_pydata(verts, [], faces)
    mesh.update()

    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    mat = bpy.data.materials.new(f"M_{name}_PBR")
    mesh.materials.append(mat)

    # Colour: every loop of a face at its swatch's shade cell in Palette.png.
    uv = mesh.uv_layers.new(name="UVMap")
    for poly, (_, swatch, shade) in zip(mesh.polygons, built.faces):
        if swatch not in palette:
            raise KeyError(f"{name}: no palette swatch {swatch!r}")
        u, v = palette[swatch]["uvs"][max(0, min(SHADE_COUNT - 1, shade))]
        for li in poly.loop_indices:
            uv.data[li].uv = (u, v)

    # Closed solids, built in any winding: make every normal face outward.
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(mesh)
    bm.free()
    mesh.update()
    return obj


def triangles(obj: bpy.types.Object) -> int:
    return sum(len(p.vertices) - 2 for p in obj.data.polygons)


def main(argv: list[str]) -> int:
    kit_path, out_dir = Path(argv[0]), Path(argv[1])
    kit = tomllib.loads(kit_path.read_text(encoding="utf-8"))
    recipe = importlib.import_module(f"recipes.{kit['recipe']}")
    palette = load_palette()
    out_dir.mkdir(parents=True, exist_ok=True)
    report, over = {}, []
    for i, name in enumerate(kit["pieces"]):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        obj = build_piece(name, recipe.PIECES[name], kit["seed"] * 100 + i, palette)
        tris = triangles(obj)
        report[name] = tris
        if tris > kit["max_triangles"]:
            over.append(name)
        export_fbx([obj], out_dir / f"{name}.fbx")
        print(f"{name}: {tris} triangles")
    (out_dir / "kit.report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    if over:
        print(f"over the {kit['max_triangles']}-triangle cap: {', '.join(over)}")
        return 1
    return 0


if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    sys.exit(main(args))
