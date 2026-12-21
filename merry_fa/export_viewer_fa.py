"""Lefuttatja a build-et, majd GLB + meta.json a 3D látványtervhez.
Használat: python export_viewer_fa.py <kimeneti_mappa>"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np, trimesh
import build_fa as B, fa, params_fa as P
import merry as M


def flag_meta():
    import cadquery as cq
    bb = cq.Compound.makeCompound(list(M.flag_parts()[:4])).BoundingBox()
    return [(bb.xmin + bb.xmax) / 2, (bb.ymin + bb.ymax) / 2, bb.zmax]


def main(out_dir):
    shapes, colors = B.main()
    os.makedirs(out_dir, exist_ok=True)
    scene = trimesh.Scene()
    for pid, s in shapes.items():
        vs, ts = s.tessellate(0.08, 0.25)
        m = trimesh.Trimesh(np.array([(v.x, v.y, v.z) for v in vs]), np.array(ts), process=False)
        scene.add_geometry(m, node_name=pid, geom_name=pid)
    scene.export(os.path.join(out_dir, "fa.glb"))
    names = {p[0]: p[1] for p in B.part_list()}
    s, tx, ty = fa.ship_transform()
    h = P.HOOK
    meta = dict(
        ship=dict(s=s, tx=tx, ty=ty), trees=P.TREES_OLD,
        deck=M.DECK_Y, hull_depth=M.HULL_DEPTH, bulwark_top=M.BULWARK_TOP, bulwark_depth=M.BULWARK_DEPTH,
        castle_top=M.CASTLE_TOP_Y,
        sail=dict(x0=M.SAIL_X0, x1=M.SAIL_X1, y0=M.SAIL_Y0, y1=M.SAIL_Y1, back=M.SAIL_BACK_Z, t=M.SAIL_EDGE_T, billow=M.SAIL_BILLOW),
        sheep=M.SHEEP_C, sheep_z0=M.SHEEP_Z0 + 2, sheep_r=M.SHEEP_HEAD_R, mast=[M.MAST_X, M.MAST_Z],
        crow=[M.CROW_Y0, M.CROW_H, M.CROW_R], yard=[M.YARD_Y, M.YARD_Z, M.YARD_X0, M.YARD_X1],
        hooks=P.HOOKS_X, hook_y=P.HOOK_Y - h["base_h"] / 2 + 1 + h["bar"], hook_z=h["reach"] - h["bar"] / 2,
        jib_holes=M.earring_holes(**P.JIB), scroll_holes=M.earring_holes(**P.SCROLL), panel_z=M.PANEL_STANDOFF + M.PANEL_T,
        jib=P.JIB, scroll=P.SCROLL, cones=P.RING_CONES_X, cone_z=P.RING_CONE_Z, shelf_top=P.SHELF_TOP_Y,
        tray=P.TRAY, chest=P.CHEST, board=[P.BOARD_W, P.BOARD_H, P.BOARD_T, P.BOARD_R],
        flag=flag_meta(),
        colors=B.C, part_colors=colors, names=names,
    )
    json.dump(meta, open(os.path.join(out_dir, "meta.json"), "w"))


if __name__ == "__main__":
    main(sys.argv[1])
