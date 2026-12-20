"""Könnyített GLB + JSON a 3D látványterv-nézegetőhöz (docs/viewer)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, trimesh
import cadquery as cq
import sunny as S
import build as B
from params import *

def mesh_of(shape, tol=0.08):
    vs, ts = shape.tessellate(tol, 0.25)
    return trimesh.Trimesh(np.array([(v.x, v.y, v.z) for v in vs]), np.array(ts), process=False)

def main(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    scene = trimesh.Scene()
    items = [(p[0], p[2]) for p in B.PARTS] + [(e[0], e[2]) for e in B.EXTRA]
    items += [(f"P24_{i+2}", (lambda x=x: S.ring_cone(x))) for i, x in enumerate(RING_CONES_X[1:])]
    for pid, fn in items:
        m = mesh_of(fn().val())
        scene.add_geometry(m, node_name=pid, geom_name=pid)
        print(pid, len(m.faces), flush=True)
    scene.export(os.path.join(out_dir, "sunny.glb"))
    meta = dict(
        outline=[[round(c[0], 1), round(c[1], 1)] for c in S.board_outline().simplify(0.2).exterior.coords],
        hooks=NECKLACE_HOOKS_X, bulwark_top=BULWARK_TOP, bulwark_depth=BULWARK_DEPTH, yard=[YARD_Y, YARD_Z + YARD_D / 2], deck=DECK_Y, hull_depth=HULL_DEPTH,
        sail=dict(x0=SAIL_X0, x1=SAIL_X1, y0=SAIL_Y0, y1=SAIL_Y1, back=SAIL_BACK_Z, t=SAIL_EDGE_T, billow=SAIL_BILLOW),
        lion=LION_C, face_z=LION_NECK_Z1 + 2 * LION_MANE_T,
        jib_holes=S.earring_holes(**JIB), scroll_holes=S.earring_holes(**SCROLL), panel_z=PANEL_STANDOFF + PANEL_T,
        jib=JIB, scroll=SCROLL, cones=RING_CONES_X, cone_z=RING_CONE_Z, shelf_top=SHELF_TOP_Y,
        tray=TRAY, chest=CHEST, mast=[MAST_X, MAST_Z], crow=[CROW_Y0, CROW_CYL_H, CROW_R],
        colors={k: v for k, v in B.C.items()}, part_colors={p[0]: p[4] for p in B.PARTS},
        extra_colors={e[0]: e[3] for e in B.EXTRA},
        names={**{p[0]: p[1] for p in B.PARTS}, **{e[0]: e[1] for e in B.EXTRA}},
    )
    json.dump(meta, open(os.path.join(out_dir, "meta.json"), "w"))

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "../docs/viewer/data")
