"""
Going Merry ékszertartó – FALAPOS változat: minden nyomtatott alkatrész legenerálása.
  out/stl/      – STL nyomtatási helyzetben
  out/step/     – STEP összeszerelt helyzetben (git-ben: out/step_osszes.zip)
  out/parts.csv – alkatrészlista, out/screws.json – csavarpontok a falapon
Futtatás: python build_fa.py
"""
import csv, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cadquery as cq
import fa
import params_fa as P

OUT = os.path.join(HERE, "out")
V = cq.Vector

C = dict(
    wood=(0.62, 0.42, 0.24), wood_dark=(0.36, 0.22, 0.12), hull=(0.80, 0.56, 0.32), cream=(0.95, 0.91, 0.80),
    white=(0.97, 0.97, 0.95), horn=(0.93, 0.80, 0.45), parchment=(0.90, 0.82, 0.62), red=(0.78, 0.15, 0.13),
    yellow=(0.98, 0.80, 0.30), black=(0.08, 0.08, 0.09), sail=(0.96, 0.93, 0.85), tree=(0.30, 0.55, 0.22),
    orange=(0.98, 0.55, 0.12), petg_black=(0.06, 0.06, 0.07), gold=(0.85, 0.66, 0.25),
)
PLA, PETG = "PLA Matte fehér (festve)", "PETG Matte fekete (festés nélkül)"

SHIP_INFO = {  # id: (nyomtatási helyzet, megjegyzés)
    "M01": ("as_is", "hátoldallal lefelé; 0,2 mm, 3 fal, 15% gyroid"),
    "M02": ("as_is", "mint fent; Ø3 illesztőcsappal + ragasztva az M01-hez"),
    "M03": ("as_is", "0,12 mm"), "M04": ("y_up", "állítva (a cső függőleges); feketére festve, koponya stencillel"),
    "M05": ("as_is", ""), "M06": ("as_is", "4 fal"), "M07": ("as_is", ""),
    "M10": ("as_is", "hátoldallal lefelé, 0,12 mm; Jolly Roger stencillel"),
    "M11": ("as_is", ""), "M12": ("as_is", "0,12 mm; fa-támasz a pofa alá"), "M13": ("as_is", "0,12 mm"), "M14": ("as_is", "0,12 mm"),
    "M30": ("lay", "a hátoldalán 0,6 mm-es síkkal fekszik a lapon"), "M31": ("lay", "mint fent"),
    "M32": ("lay", "100% kitöltés"), "M33": ("as_is", "állítva, 100% kitöltés"), "M34": ("as_is", "állítva, 100% kitöltés"),
    "M35": ("as_is", "hátoldallal lefelé; zöld + narancs festés"), "M36": ("as_is", "mint fent"),
}


def orient(shape, mode):
    s = shape
    if mode == "flip":
        s = s.rotate((0, 0, 0), (0, 1, 0), 180)
    elif mode == "y_up":
        s = s.rotate((0, 0, 0), (1, 0, 0), 90)
    elif mode == "flagflat":
        s = s.rotate((0, 0, 0), (1, 0, 0), 0)
    elif mode == "side":
        s = s.rotate((0, 0, 0), (0, 1, 0), 90)
    elif mode == "lid":
        c, y0 = P.CHEST, P.SHELF_TOP_Y + P.CHEST["h"]
        s = s.rotate((0, y0, c["z0"]), (1, y0, c["z0"]), P.LID_OPEN_DEG)
        s = s.rotate((0, 0, 0), (1, 0, 0), -90)
    elif mode == "lay":
        bb = s.BoundingBox()
        s = s.cut(cq.Solid.makeBox(bb.xlen + 20, bb.ylen + 20, 0.6).translate(V(bb.xmin - 10, bb.ymin - 10, bb.zmin - 0.01)))
    bb = s.BoundingBox()
    return s.translate(V(-bb.xmin - bb.xlen / 2, -bb.ymin - bb.ylen / 2, -bb.zmin))


def part_list():
    """(id, név, alakfüggvény, db, szín, helyzet, anyag, megjegyzés)"""
    L = []
    olds = fa.ship_parts_old()
    for k, (f, col, name) in olds.items():
        mode, note = SHIP_INFO[k]
        L.append((k, name, (lambda k=k: fa.ship_shapes()[k]), 1, col, mode, PLA, note))
    L += [
        ("M15", "Fülbevaló-vitorla (bal)", lambda: fa.earring_panel("jib"), 1, "sail", "flip", PLA, "előlappal lefelé texturált PEI-n"),
        ("M16", "Fülbevaló-térkép (jobb)", lambda: fa.earring_panel("scroll"), 1, "parchment", "flip", PLA, "előlappal lefelé texturált PEI-n"),
        ("M17", "Vitorlarúd (bal panel)", fa.jib_spar, 1, "wood", "lay", PLA, ""),
        ("M18", "Térkép-tekercs felső", lambda: fa.scroll_roll("top"), 1, "parchment", "lay", PLA, ""),
        ("M19", "Térkép-tekercs alsó", lambda: fa.scroll_roll("bottom"), 1, "parchment", "lay", PLA, ""),
        ("M22", "Polc bal fél", lambda: fa.shelf_half("L"), 1, "wood", "as_is", PLA, "a falapra fekvő hátoldallal lefelé; 4 fal, 20%"),
        ("M23", "Polc jobb fél", lambda: fa.shelf_half("R"), 1, "wood", "as_is", PLA, "mint fent; 3 db Ø3×16 csap + ragasztó a két fél között"),
        ("M24", "Gyűrűkúp", lambda: fa.ring_cone(P.RING_CONES_X[0]), 3, "cream", "y_up", PLA, "alján Ø21 szilikon-pötty fészek"),
        ("M25", "Tálca", fa.tray, 1, "cream", "y_up", PLA, ""),
        ("M26", "Kincsesláda – test", fa.chest_body, 1, "wood", "y_up", PLA, ""),
        ("M27", "Kincsesláda – fedél", fa.chest_lid, 1, "wood", "lid", PLA, "lapos oldalán"),
    ]
    L += [("S01", "Illesztőhüvely Ø5×5", fa.sleeve, 0, "petg_black", "as_is", PETG, "állítva; a darabszám a rögzítési pontok száma")]
    L += [(f"H0{i+1}", "Nyakláncakasztó", (lambda x=x: fa.hook(x)), 1, "petg_black", "side", PETG,
           "oldalán fekve; 4 fal, 40%") for i, x in enumerate(P.HOOKS_X)]
    return L


def main():
    os.makedirs(f"{OUT}/stl", exist_ok=True); os.makedirs(f"{OUT}/step", exist_ok=True)
    shapes, colors, rows = {}, {}, []
    for pid, name, fn, qty, col, mode, mat, note in part_list():
        shp = fa.solid_of(fn())
        assert shp.isValid(), pid
        if pid != "S01":
            shapes[pid] = shp; colors[pid] = col
        cq.exporters.export(cq.Workplane().add(shp), f"{OUT}/step/{pid}.step")
        pr = orient(shp, mode)
        cq.exporters.export(cq.Workplane().add(pr), f"{OUT}/stl/{pid}.stl", tolerance=0.02, angularTolerance=0.15)
        bb = pr.BoundingBox(); vol = shp.Volume()
        rows.append(dict(id=pid, nev=name, db=qty, anyag=mat, szin=col,
                         nyomtatasi_meret_mm=f"{bb.xlen:.0f} x {bb.ylen:.0f} x {bb.zlen:.0f}",
                         terfogat_cm3=f"{vol/1000:.1f}", becsult_tomeg_g=f"{vol/1000*1.24*0.55:.0f}", megjegyzes=note))
        print(f"{pid:4s} {name:32s} {bb.xlen:5.0f}x{bb.ylen:4.0f}x{bb.zlen:4.0f}", flush=True)
    for i, x in enumerate(P.RING_CONES_X[1:]):
        shapes[f"M24_{i+2}"] = fa.solid_of(fa.ring_cone(x)); colors[f"M24_{i+2}"] = "cream"
    posts = [[round(v, 1) for v in fa.to_new(*p)] for p in fa.M.SAIL_POSTS]
    json.dump(dict(points={k: [[round(x, 1), round(y, 1), s] for (x, y, s) in v] for k, v in fa.POINTS.items()}, posts=posts),
              open(f"{OUT}/screws.json", "w"), indent=1)
    n_pts = sum(len(v) for v in fa.POINTS.values()); n_scr = sum(s for v in fa.POINTS.values() for (_, _, s) in v)
    for r in rows:
        if r["id"] == "S01":
            r["db"] = n_pts + 4; r["megjegyzes"] += " (+4 tartalék)"
    print(f"rögzítési pontok: {n_pts} (hüvely), ebből csavaros: {n_scr}")
    with open(f"{OUT}/parts.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)


    print("\nÜtközések (>1 mm³):")
    ids = list(shapes); bad = 0
    for i in range(len(ids)):
        for j in range(i + 1, len(ids)):
            a, b = shapes[ids[i]], shapes[ids[j]]
            ba, bb_ = a.BoundingBox(), b.BoundingBox()
            if (ba.xmax < bb_.xmin or bb_.xmax < ba.xmin or ba.ymax < bb_.ymin or bb_.ymax < ba.ymin
                    or ba.zmax < bb_.zmin or bb_.zmax < ba.zmin):
                continue
            v = a.intersect(b).Volume()
            if v > 1:
                print(f"  {ids[i]} x {ids[j]}: {v:.0f} mm³"); bad += 1
    print("ütközés:", bad)
    out = 0
    R = P.BOARD_R
    for k, s in shapes.items():
        b = s.BoundingBox()
        if b.xmin < 2 or b.xmax > P.BOARD_W - 2 or b.ymin < 2 or b.ymax > P.BOARD_H - 2 or (b.zmin < -0.01 and k not in ("M33", "M34")):
            print("  kilóg / falapba ér:", k, [round(v) for v in (b.xmin, b.xmax, b.ymin, b.ymax, b.zmin)]); out += 1
    print("kilógó alkatrész:", out)
    return shapes, colors


if __name__ == "__main__":
    main()
