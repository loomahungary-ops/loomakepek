"""Lefuttatja a build-et, majd könnyített GLB + meta.json a 3D látványtervhez."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, trimesh
import merry as M, build as B
from params import *


def main(out_dir):
    shapes, colors = B.main()
    os.makedirs(out_dir, exist_ok=True)
    scene = trimesh.Scene()
    for pid, s in shapes.items():
        vs, ts = s.tessellate(0.08 if not pid.startswith("B") else 0.2, 0.25)
        m = trimesh.Trimesh(np.array([(v.x, v.y, v.z) for v in vs]), np.array(ts), process=False)
        scene.add_geometry(m, node_name=pid, geom_name=pid)
    scene.export(os.path.join(out_dir, "merry.glb"))
    names = {p[0]: p[1] for p in B.PARTS}
    names.update({e[0]: e[1] for e in B.EXTRA})
    for side in "LR":
        for k in B.BOARD_COLORS:
            names[f"B{side}_{k}"] = f"Hátlap {'bal' if side == 'L' else 'jobb'} fél (nyomtatott, AMS-színes előlap)"
    meta = dict(
        hooks=NECKLACE_HOOKS_X, yard=[YARD_Y, YARD_Z + YARD_D / 2], deck=DECK_Y, hull_depth=HULL_DEPTH,
        bulwark_top=BULWARK_TOP, bulwark_depth=BULWARK_DEPTH, castle_top=CASTLE_TOP_Y,
        sail=dict(x0=SAIL_X0, x1=SAIL_X1, y0=SAIL_Y0, y1=SAIL_Y1, back=SAIL_BACK_Z, t=SAIL_EDGE_T, billow=SAIL_BILLOW),
        sheep=SHEEP_C, sheep_z0=SHEEP_Z0 + 2, sheep_r=SHEEP_HEAD_R,
        jib_holes=M.earring_holes(**JIB), scroll_holes=M.earring_holes(**SCROLL), panel_z=PANEL_STANDOFF + PANEL_T,
        jib=JIB, scroll=SCROLL, cones=RING_CONES_X, cone_z=RING_CONE_Z, shelf_top=SHELF_TOP_Y,
        tray=TRAY, chest=CHEST, mast=[MAST_X, MAST_Z], crow=[CROW_Y0, CROW_H, CROW_R], board=[BOARD_W, BOARD_H],
        colors=B.C, part_colors={k: v for k, v in colors.items()}, names=names,
    )
    json.dump(meta, open(os.path.join(out_dir, "meta.json"), "w"))


if __name__ == "__main__":
    main(sys.argv[1])
