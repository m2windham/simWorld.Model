"""Runs inside Blender (background) or with the `bpy` module: builds a kit's pieces and exports FBX.

    blender -b --python swm/kit_build.py -- kits/house_kit.toml <out dir>
    python swm/kit_build.py kits/house_kit.toml <out dir>          # with bpy installed as a module

A house kit piece is not a defName family (see recipes/kit_house.py): no variants, no collision
child, no origin grounding, because the Host places it in its own kit frame. Writes <out>/<Piece>.fbx
and <out>/kit.report.json (triangles per piece), and fails when a piece is over the kit's cap
(`max_triangles`, or the piece's entry in an optional `[max_triangles_for]` table).

A kit with an `[attach]` table (kits/outfit_kit.toml) is a set of worn shells instead: each piece is
authored in a body's model space, moved so its lowest point is at y = 0 and its x/z origin is the
socket, and given a <Piece>.attach.json sidecar that hangs it back on that socket (the Host's
PawnGear reads it), at the height it was authored. A shell also gets baked cloth shading as vertex
colours (bake_cloth_shading), which is what lets the Host tint it in a faction's colours.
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


def ground_on_socket(built, attach: dict) -> list[float]:
    """Moves a shell authored in body space onto its socket: lowest point to y = 0, x/z origin to the
    socket. Returns the sidecar's offset (where that origin sits in the socket's frame)."""
    low = min(p[1] for p in built.verts)
    sx, sy, sz = attach["socket_position"]
    built.verts = [(x - sx, y - low, z - sz) for x, y, z in built.verts]
    return [0.0, round(low - sy, 5), 0.0]


def write_sidecar(out_dir: Path, name: str, attach: dict, offset: list[float]) -> None:
    sidecar = {"model": name, "space": "model", "socket": attach["socket"], "offset": offset}
    (out_dir / f"{name}.attach.json").write_text(json.dumps(sidecar, indent=2) + "\n", encoding="utf-8")


def bake_cloth_shading(mesh, verts) -> None:
    """Paints a worn shell's vertex colours: cloth hangs darker towards its hem and in the shade under the
    arms, as a real coat does under daylight, so a shell reads as a garment and not a painted box. Value
    runs 0.80 at the lowest point to 1.0 at the highest; alpha (baked occlusion, indirect light only)
    0.85 to 1.0. The colour attribute is also what puts the shell on the Host's vertex-colour material
    (FidelityLit), the one that carries the faction tint (_TunicTint): on the plain palette material a
    raider's coat would stay the player's blue. The tint is applied before the vertex colour multiplies,
    so the darker hem still matches the tunic swatch."""
    ys = [p[1] for p in verts]
    low, high = min(ys), max(ys)
    span = max(high - low, 1e-6)
    col = mesh.color_attributes.new(name="Col", type="BYTE_COLOR", domain="CORNER")
    for poly in mesh.polygons:
        for li in poly.loop_indices:
            t = (ys[mesh.loops[li].vertex_index] - low) / span
            value = 0.80 + 0.20 * t
            col.data[li].color = (value, value, value, 0.85 + 0.15 * t)


def build_piece(name: str, make, seed: int, palette: dict, attach: dict | None = None):
    built = make(random.Random(seed))
    offset = ground_on_socket(built, attach) if attach else None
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

    if attach:
        bake_cloth_shading(mesh, built.verts)

    # Closed solids, built in any winding: make every normal face outward.
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(mesh)
    bm.free()
    mesh.update()
    return obj, offset


def triangles(obj: bpy.types.Object) -> int:
    return sum(len(p.vertices) - 2 for p in obj.data.polygons)


def main(argv: list[str]) -> int:
    kit_path, out_dir = Path(argv[0]), Path(argv[1])
    kit = tomllib.loads(kit_path.read_text(encoding="utf-8"))
    recipe = importlib.import_module(f"recipes.{kit['recipe']}")
    palette = load_palette()
    out_dir.mkdir(parents=True, exist_ok=True)
    report, over = {}, []
    caps = kit.get("max_triangles_for", {})
    for i, name in enumerate(kit["pieces"]):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        attach = kit.get("attach")
        obj, offset = build_piece(name, recipe.PIECES[name], kit["seed"] * 100 + i, palette, attach)
        if attach:
            write_sidecar(out_dir, name, attach, offset)
        tris = triangles(obj)
        report[name] = tris
        cap = caps.get(name, kit["max_triangles"])
        if tris > cap:
            over.append(f"{name} ({tris} > {cap})")
        export_fbx([obj], out_dir / f"{name}.fbx")
        print(f"{name}: {tris} triangles")
    (out_dir / "kit.report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    if over:
        print(f"over the triangle cap: {', '.join(over)}")
        return 1
    return 0


if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    sys.exit(main(args))
