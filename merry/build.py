"""
Going Merry ékszertartó – minden alkatrész legenerálása.
  out/stl/      – STL nyomtatási helyzetben (a hátlap-felek AMS-színenként külön testben)
  out/step/     – STEP összeszerelt helyzetben (git-ben: out/step_osszes.zip)
  out/parts.csv – alkatrészlista
Futtatás: python build.py   (kb. 6-8 perc – a hátlap a leglassabb)
"""
import csv, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cadquery as cq
from shapely.geometry import Point
import merry as M
from params import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")

C = dict(
    wood=(0.62, 0.42, 0.24), wood_dark=(0.36, 0.22, 0.12), hull=(0.80, 0.56, 0.32), cream=(0.95, 0.91, 0.80),
    white=(0.97, 0.97, 0.95), horn=(0.93, 0.80, 0.45), parchment=(0.90, 0.82, 0.62), red=(0.78, 0.15, 0.13),
    yellow=(0.98, 0.80, 0.30), black=(0.08, 0.08, 0.09), sea=(0.10, 0.30, 0.60), sky=(0.38, 0.67, 0.90),
    light=(0.62, 0.82, 0.97), sea_light=(0.30, 0.58, 0.85), gold=(0.85, 0.66, 0.25), sail=(0.96, 0.93, 0.85), foam=(0.92, 0.96, 1.0),
)

# id, név, függvény, db, szín, nyomtatási helyzet, anyag, megjegyzés
PARTS = [
    ("M01", "Hajótest – orr-fél", lambda: M.hull_half("bow"), 1, "hull", "as_is", "PLA (barna/fa)", "hátlappal lefelé; 0,2 mm, 2 fal, 10% gyroid"),
    ("M02", "Hajótest – tat-fél", lambda: M.hull_half("stern"), 1, "hull", "as_is", "PLA (barna/fa)", "mint fent"),
    ("M03", "Árbockosár", M.crows_nest, 1, "wood", "as_is", "PLA", "0,12 mm"),
    ("M04a", "Zászló – fekete", lambda: cq.Workplane().add(M.flag_parts()[0]), 1, "black", "as_is", "PLA (AMS)", "M04a–d egy objektum 4 részként"),
    ("M04b", "Zászló – fehér", lambda: cq.Workplane().add(M.flag_parts()[1]), 1, "white", "as_is", "PLA (AMS)", ""),
    ("M04c", "Zászló – sárga", lambda: cq.Workplane().add(M.flag_parts()[2]), 1, "yellow", "as_is", "PLA (AMS)", ""),
    ("M04d", "Zászló – piros", lambda: cq.Workplane().add(M.flag_parts()[3]), 1, "red", "as_is", "PLA (AMS)", ""),
    ("M05", "Árboc-nyereg", M.mast_saddle, 1, "wood_dark", "as_is", "PETG", "a vitorla mögött"),
    ("M06", "Árboc–rúd kereszt (alap)", M.parrel_base, 1, "wood_dark", "as_is", "PETG", "teherviselő: 4 fal, 40%"),
    ("M07", "Kötél-X sapka", M.parrel_cap, 1, "horn", "as_is", "PLA", ""),
    ("M08", "Rúdvég-blokk bal", lambda: M.yard_end_block(YARD_END_BLOCK_X[0]), 1, "wood_dark", "as_is", "PETG", "teherviselő: 4 fal, 40%"),
    ("M09", "Rúdvég-blokk jobb", lambda: M.yard_end_block(YARD_END_BLOCK_X[1]), 1, "wood_dark", "as_is", "PETG", "teherviselő: 4 fal, 40%"),
    ("M10", "Nagyvitorla", M.main_sail, 1, "sail", "as_is", "PLA (fehér)", "hátlappal lefelé, 0,12 mm; Jolly Roger stencillel festve"),
    ("M11", "Kos – nyak/távtartó", M.sheep_neck, 1, "white", "as_is", "PLA (fehér)", ""),
    ("M12", "Kos – fej", M.sheep_head, 1, "white", "as_is", "PLA (fehér)", "0,12 mm; fa-támasz a pofa alá ha kell"),
    ("M13", "Kos – bal szarv", lambda: M.sheep_horn(-1), 1, "horn", "as_is", "PLA (sárgásbarna)", ""),
    ("M14", "Kos – jobb szarv", lambda: M.sheep_horn(1), 1, "horn", "as_is", "PLA (sárgásbarna)", ""),
    ("M15", "Fülbevaló-vitorla (bal)", lambda: M.earring_panel("jib"), 1, "sail", "flip", "PLA (fehér)", "előlappal lefelé texturált PEI-n"),
    ("M16", "Fülbevaló-térkép (jobb)", lambda: M.earring_panel("scroll"), 1, "parchment", "flip", "PLA (bézs)", "előlappal lefelé texturált PEI-n"),
    ("M17", "Vitorlarúd (bal panel)", M.jib_spar, 1, "wood", "lay", "PLA", ""),
    ("M18", "Térkép-tekercs felső", lambda: M.scroll_roll("top"), 1, "parchment", "lay", "PLA", ""),
    ("M19", "Térkép-tekercs alsó", lambda: M.scroll_roll("bottom"), 1, "parchment", "lay", "PLA", ""),
    ("M20", "Hullámsáv bal", lambda: M.wave_tile(0), 1, "sea_light", "as_is", "PLA (kék)", "habfodrok fehérre festve"),
    ("M21", "Hullámsáv jobb", lambda: M.wave_tile(1), 1, "sea_light", "as_is", "PLA (kék)", ""),
    ("M22", "Polc bal", lambda: M.shelf("L"), 1, "wood", "y_down", "PLA/PETG (fa)", "polclappal lefelé"),
    ("M23", "Polc jobb", lambda: M.shelf("R"), 1, "wood", "y_down", "PLA/PETG (fa)", "polclappal lefelé"),
    ("M24", "Gyűrűkúp", lambda: M.ring_cone(RING_CONES_X[0]), 3, "cream", "y_up", "PLA", "alján Ø21 filc-fészek"),
    ("M25", "Tálca", M.tray, 1, "wood", "y_up", "PLA", "belül velúr"),
    ("M26", "Kincsesláda – test", M.chest_body, 1, "wood", "y_up", "PLA", ""),
    ("M27", "Kincsesláda – fedél", M.chest_lid, 1, "wood", "lid", "PLA", "lapos oldalán"),
]
EXTRA = [
    ("W01", "Főárboc Ø12 bükk", M.mast, "wood"),
    ("W02", "Nyaklánc-rúd Ø10 bükk", M.yard, "wood"),
    ("W03", "Zászlórúd Ø3 sárgaréz", M.flag_rod, "gold"),
] + [(f"H0{i+1}", "Nyakláncakasztó", (lambda x=x: M.necklace_hook(x)), "gold") for i, x in enumerate(NECKLACE_HOOKS_X)] \
  + [(f"W04{c}", "Vitorlatartó pálca Ø5", (lambda p=p: M.sail_post(*p)), "wood") for c, p in zip("ab", SAIL_POSTS)]
BOARD_COLORS = dict(main="sea", sky="sky", white="white", light="light")


def orient(shape, mode):
    s = shape
    if mode == "flip":
        s = s.rotate((0, 0, 0), (0, 1, 0), 180)
    elif mode == "y_up":
        s = s.rotate((0, 0, 0), (1, 0, 0), 90)
    elif mode == "y_down":
        s = s.rotate((0, 0, 0), (1, 0, 0), -90)
    elif mode == "lid":
        c = CHEST
        s = s.rotate((0, SHELF_TOP_Y + c["h"], c["z0"]), (1, SHELF_TOP_Y + c["h"], c["z0"]), LID_OPEN_DEG)
        s = s.rotate((0, 0, 0), (1, 0, 0), -90)
    elif mode == "lay":
        bb = s.BoundingBox()
        s = s.cut(cq.Solid.makeBox(bb.xlen + 20, bb.ylen + 20, 0.6).translate(cq.Vector(bb.xmin - 10, bb.ymin - 10, bb.zmin - 0.01)))
    bb = s.BoundingBox()
    return s.translate(cq.Vector(-bb.xmin - bb.xlen / 2, -bb.ymin - bb.ylen / 2, -bb.zmin))


def solid_of(w):
    v = w.val() if hasattr(w, "val") else w
    if isinstance(v, cq.Compound) and len(v.Solids()) == 1:
        v = v.Solids()[0]
    return v


def main():
    os.makedirs(f"{OUT}/step", exist_ok=True)
    os.makedirs(f"{OUT}/stl", exist_ok=True)
    rows, shapes, colors = [], {}, {}
    def add_row(pid, name, qty, mat, col, shp, pr, note):
        bb = pr.BoundingBox(); vol = shp.Volume()
        rows.append(dict(id=pid, nev=name, db=qty, anyag=mat, szin=col,
                         nyomtatasi_meret_mm=f"{bb.xlen:.0f} x {bb.ylen:.0f} x {bb.zlen:.0f}",
                         terfogat_cm3=f"{vol/1000:.1f}", becsult_tomeg_g=f"{vol/1000*1.24*0.5:.0f}", megjegyzes=note))
        print(f"{pid:6s} {name:34s} {bb.xlen:5.0f}x{bb.ylen:4.0f}x{bb.zlen:4.0f}", flush=True)

    for pid, name, fn, qty, col, mode, mat, note in PARTS:
        shp = solid_of(fn())
        shapes[pid] = shp; colors[pid] = col
        cq.exporters.export(cq.Workplane().add(shp), f"{OUT}/step/{pid}.step")
        pr = orient(shp, mode)
        cq.exporters.export(cq.Workplane().add(pr), f"{OUT}/stl/{pid}.stl", tolerance=0.02, angularTolerance=0.15)
        add_row(pid, name, qty, mat, col, shp, pr, note)
    for i, x in enumerate(RING_CONES_X[1:]):
        shapes[f"M24_{i+2}"] = solid_of(M.ring_cone(x)); colors[f"M24_{i+2}"] = "cream"
    for pid, name, fn, col in EXTRA:
        shapes[pid] = solid_of(fn()); colors[pid] = col

    # ---- hátlap-felek (a csavarfuratok a fenti alkatrészekből jönnek!)
    for side in "LR":
        parts = M.board_half(side)
        main_s = solid_of(parts["main"])
        flip = main_s.rotate((0, 0, 0), (0, 1, 0), 180)
        bb = flip.BoundingBox()
        tr = cq.Vector(-bb.xmin - bb.xlen / 2, -bb.ymin - bb.ylen / 2, -bb.zmin)
        solo = solid_of(parts.pop("solo"))
        pid = f"B{side}_egyszinu"
        pr = solo.rotate((0, 0, 0), (0, 1, 0), 180).translate(tr)
        cq.exporters.export(cq.Workplane().add(pr), f"{OUT}/stl/{pid}.stl", tolerance=0.05, angularTolerance=0.2)
        add_row(pid, f"Hátlap {'bal' if side == 'L' else 'jobb'} fél – EGYSZÍNŰ (festéshez)", 1, "PLA Matte", "sea", solo, pr,
                "ELŐLAPPAL LEFELÉ; hátoldalon 5 ragasztópárna – vasalás (ironing) be a sík hátlapért")
        for k, w in parts.items():
            s = solid_of(w)
            pid = f"B{side}_{k}"
            shapes[pid] = s; colors[pid] = BOARD_COLORS[k]
            cq.exporters.export(cq.Workplane().add(s), f"{OUT}/step/{pid}.step")
            pr = s.rotate((0, 0, 0), (0, 1, 0), 180).translate(tr)
            cq.exporters.export(cq.Workplane().add(pr), f"{OUT}/stl/{pid}.stl", tolerance=0.05, angularTolerance=0.2)
            nm = f"Hátlap {'bal' if side == 'L' else 'jobb'} fél – {dict(main='alaptest (tengerkék)', sky='ég (AMS)', white='felhők/hab (AMS)', light='világoskék csíkok (AMS)')[k]}"
            add_row(pid, nm, 1, "PLA (AMS)" if k != "main" else "PLA (sötétkék)", BOARD_COLORS[k], s, pr,
                    "ELŐLAPPAL LEFELÉ texturált PEI-n; a 4 STL egy objektum részeként" if k == "main" else "")
    with open(f"{OUT}/parts.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

    # ---- ütközésvizsgálat
    print("\nÜtközések (>1 mm³):")
    ids = list(shapes); bad = 0
    for i in range(len(ids)):
        for j in range(i + 1, len(ids)):
            a, b = shapes[ids[i]], shapes[ids[j]]
            if ids[i].startswith("B") and ids[j].startswith("B"):
                continue
            ba, bb_ = a.BoundingBox(), b.BoundingBox()
            if (ba.xmax < bb_.xmin or bb_.xmax < ba.xmin or ba.ymax < bb_.ymin or bb_.ymax < ba.ymin
                    or ba.zmax < bb_.zmin or bb_.zmax < ba.zmin):
                continue
            try:
                v = a.intersect(b).Volume()
            except Exception:
                v = -1
            if abs(v) > 1.0:
                bad += 1; print(f"  {ids[i]} x {ids[j]}: {v:.0f} mm³")
    print("ütközés:", bad)

    # ---- kontúr: minden a hátlapon belül?
    o = M.board_outline().buffer(0.5); out = 0
    for pid, s in shapes.items():
        if pid.startswith("B"):
            continue
        vs, _ = s.tessellate(1.0, 0.5)
        n = sum(1 for v in vs if not o.contains(Point(v.x, v.y)))
        if n:
            out += 1; print(f"  kilóg: {pid} ({n} csúcs)")
    print("kilógó alkatrész:", out)

    import pickle
    pickle.dump({k: (colors[k],) for k in shapes}, open(f"{OUT}/colors.pkl", "wb"))
    return shapes, colors


if __name__ == "__main__":
    main()
