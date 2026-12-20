"""
Minden alkatrész legenerálása:
  out/step/   – STEP, ÖSSZESZERELT helyzetben (szerkesztéshez / CAD-be)
  out/stl/    – STL, NYOMTATÁSI helyzetben (egyből szeletelőbe)
  out/assembly.step, out/assembly.glb – teljes összeállítás színezve
  out/parts.csv – alkatrészlista
Futtatás:  python build.py            (kb. 2-3 perc)
"""
import csv, math, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cadquery as cq
import sunny as S
from params import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")

# festék-/anyagszín a látványtervhez (RGB 0..1)
C = dict(
    wood=(0.55, 0.34, 0.18), wood_dark=(0.36, 0.22, 0.12), orange=(0.93, 0.52, 0.15),
    mane=(0.85, 0.38, 0.10), yellow=(0.98, 0.80, 0.30), cream=(0.95, 0.91, 0.80),
    parchment=(0.90, 0.82, 0.62), red=(0.78, 0.15, 0.13), white=(0.97, 0.97, 0.95),
    black=(0.08, 0.08, 0.09), sea=(0.12, 0.33, 0.62), sea_light=(0.30, 0.58, 0.85),
    foam=(0.92, 0.96, 1.0), gold=(0.85, 0.66, 0.25), board=(0.16, 0.40, 0.72),
    green=(0.35, 0.62, 0.25), sail=(0.96, 0.93, 0.85),
)

# id, név, függvény, db, szín, nyomtatási helyzet, anyag, megjegyzés
PARTS = [
    ("P01", "Hajótest – orr-fél", lambda: S.hull_half("bow"), 1, "orange", "as_is", "PLA", "3 fal, 15% gyroid; 2 db Ø3 csap a fél-illesztéshez"),
    ("P02", "Hajótest – tat-fél", lambda: S.hull_half("stern"), 1, "orange", "as_is", "PLA", "3 fal, 15% gyroid"),
    ("P03", "Tatkabin", S.stern_cabin, 1, "cream", "as_is", "PLA", ""),
    ("P04", "Árbockosár (megfigyelő)", S.crows_nest, 1, "cream", "as_is", "PLA", "kupola-csíkok piros/sárga festés"),
    ("P05a", "Zászló – fekete alap", lambda: S.flag_parts()[0], 1, "black", "as_is", "PLA (AMS)", "AMS: a P05a–d együtt, egy objektum több részeként"),
    ("P05b", "Zászló – fehér koponya", lambda: S.flag_parts()[1], 1, "white", "as_is", "PLA (AMS)", ""),
    ("P05c", "Zászló – sárga kalap", lambda: S.flag_parts()[2], 1, "yellow", "as_is", "PLA (AMS)", ""),
    ("P05d", "Zászló – piros kalapszalag", lambda: S.flag_parts()[3], 1, "red", "as_is", "PLA (AMS)", ""),
    ("P06", "Árboc-nyereg", S.mast_saddle, 1, "wood_dark", "as_is", "PETG", "a vitorla mögött, nem látszik"),
    ("P07", "Árboc–rúd kereszt (alap)", S.parrel_base, 1, "wood_dark", "as_is", "PETG", "teherviselő"),
    ("P08", "Árboc–rúd kereszt (kötél-X sapka)", S.parrel_cap, 1, "gold", "as_is", "PLA", ""),
    ("P09", "Rúdvég-blokk bal", lambda: S.yard_end_block(YARD_END_BLOCK_X[0]), 1, "wood_dark", "as_is", "PETG", "teherviselő"),
    ("P10", "Rúdvég-blokk jobb", lambda: S.yard_end_block(YARD_END_BLOCK_X[1]), 1, "wood_dark", "as_is", "PETG", "teherviselő"),
    ("P11", "Nagyvitorla (domború)", S.main_sail, 1, "sail", "as_is", "PLA (fehér)", "hátlappal a tálcán, 0,12 mm réteg; Jolly Roger festve sablonnal"),
    ("P12", "Oroszlán – nyak/távtartó", S.lion_neck, 1, "mane", "as_is", "PLA", ""),
    ("P13", "Oroszlán – hátsó sörény", lambda: S.lion_mane("rear"), 1, "mane", "as_is", "PLA (narancs)", ""),
    ("P14", "Oroszlán – első sörény", lambda: S.lion_mane("front"), 1, "orange", "as_is", "PLA (narancs)", ""),
    ("P15", "Oroszlán – arc", S.lion_face, 1, "yellow", "as_is", "PLA (sárga)", "0,12 mm réteg; fa-támasz csak ha a szeletelő jelez"),
    ("P16", "Fülbevaló-vitorla (bal, elővitorla)", lambda: S.earring_panel("jib")[0], 1, "sail", "flip", "PLA (fehér)", "ELŐLAPPAL LEFELÉ a texturált PEI lapon"),
    ("P17", "Fülbevaló-térkép (jobb, Nami térképe)", lambda: S.earring_panel("scroll")[0], 1, "parchment", "flip", "PLA (bézs)", "ELŐLAPPAL LEFELÉ a texturált PEI lapon"),
    ("P18", "Elővitorla-rúd", S.jib_spar, 1, "wood", "lay", "PLA", ""),
    ("P19", "Térkép-tekercs felső", lambda: S.scroll_roll("top"), 1, "parchment", "lay", "PLA", ""),
    ("P20", "Térkép-tekercs alsó", lambda: S.scroll_roll("bottom"), 1, "parchment", "lay", "PLA", ""),
    ("P21", "Hullámsáv bal", lambda: S.wave_tile(0), 1, "sea_light", "as_is", "PLA", "habfodrok fehérre festve"),
    ("P22", "Hullámsáv közép", lambda: S.wave_tile(1), 1, "sea_light", "as_is", "PLA", ""),
    ("P23", "Hullámsáv jobb", lambda: S.wave_tile(2), 1, "sea_light", "as_is", "PLA", ""),
    ("P24", "Gyűrűtartó kúp", lambda: S.ring_cone(RING_CONES_X[0]), 3, "cream", "y_up", "PLA", "alján Ø24 filc-fészek"),
    ("P25", "Karkötő-tálca", S.tray, 1, "wood", "y_up", "PLA", "belül velúr/flock bélés"),
    ("P26", "Kincsesláda – test", S.chest_body, 1, "wood", "y_up", "PLA", ""),
    ("P27", "Kincsesláda – fedél (nyitva rögzítve)", S.chest_lid, 1, "wood", "lid", "PLA", "lapos oldalával lefelé"),
]

# vásárolt / fa elemek – csak a látványhoz és ütközésvizsgálathoz
EXTRA = [
    ("W01", "Hátlap 9 mm nyír rétegelt", S.board, "board"),
    ("W02", "Polc 18 mm tölgy/bükk", S.shelf, "wood"),
    ("W03", "Főárboc Ø14 bükk", S.mast, "wood"),
    ("W04", "Nyaklánc-rúd Ø12 bükk", S.yard, "wood"),
    ("W05", "Zászlórúd Ø3 sárgaréz", S.flag_rod, "gold"),
] + [(f"H0{i+1}", "Nyakláncakasztó", (lambda x=x: S.necklace_hook(x)), "gold") for i, x in enumerate(NECKLACE_HOOKS_X)] \
  + [(f"W06{c}", "Vitorlatartó pálca Ø6", (lambda p=p: S.sail_post(*p)), "wood") for c, p in zip("ab", SAIL_POSTS)]


def orient(shape, mode):
    s = shape
    if mode == "flip":
        s = s.rotate((0, 0, 0), (0, 1, 0), 180)
    elif mode == "y_up":
        s = s.rotate((0, 0, 0), (1, 0, 0), 90)
    elif mode == "lid":
        c = CHEST
        s = s.rotate((0, SHELF_TOP_Y + c["h"], c["z0"]), (1, SHELF_TOP_Y + c["h"], c["z0"]), LID_OPEN_DEG)
        s = s.rotate((0, 0, 0), (1, 0, 0), 90)
        s = s.rotate((0, 0, 0), (1, 0, 0), 180)
    elif mode == "lay":
        bb = s.BoundingBox()
        s = s.cut(cq.Solid.makeBox(bb.xlen + 20, bb.ylen + 20, 0.8).translate(cq.Vector(bb.xmin - 10, bb.ymin - 10, bb.zmin - 0.01)))
    bb = s.BoundingBox()
    return s.translate(cq.Vector(-bb.xmin - bb.xlen / 2, -bb.ymin - bb.ylen / 2, -bb.zmin))


def main():
    os.makedirs(f"{OUT}/step", exist_ok=True)
    os.makedirs(f"{OUT}/stl", exist_ok=True)
    asm = cq.Assembly(name="thousand_sunny_jewelry_holder")
    rows = []
    shapes = {}
    for pid, name, fn, qty, col, mode, mat, note in PARTS:
        t = time.time()
        shp = fn().val()
        if isinstance(shp, cq.Compound) and len(shp.Solids()) == 1:
            shp = shp.Solids()[0]
        shapes[pid] = shp
        fname = f"{pid}_{name.split(' ')[0].lower()}"
        cq.exporters.export(cq.Workplane().add(shp), f"{OUT}/step/{pid}.step")
        pr = orient(shp, mode)
        cq.exporters.export(cq.Workplane().add(pr), f"{OUT}/stl/{pid}.stl", tolerance=0.02, angularTolerance=0.15)
        bb = pr.BoundingBox()
        vol = shp.Volume()
        rows.append(dict(id=pid, nev=name, db=qty, anyag=mat, szin=col,
                         nyomtatasi_meret_mm=f"{bb.xlen:.0f} x {bb.ylen:.0f} x {bb.zlen:.0f}",
                         terfogat_cm3=f"{vol/1000:.1f}", becsult_tomeg_g_15pct=f"{vol/1000*1.24*0.45:.0f}",
                         megjegyzes=note))
        asm.add(shp, name=pid, color=cq.Color(*C[col]))
        if pid == "P24":
            for i, x in enumerate(RING_CONES_X[1:]):
                asm.add(S.ring_cone(x).val(), name=f"P24_{i+2}", color=cq.Color(*C[col]))
        print(f"{pid} {name:40s} {bb.xlen:6.0f}x{bb.ylen:4.0f}x{bb.zlen:4.0f}  {time.time()-t:5.1f}s", flush=True)
    for pid, name, fn, col in EXTRA:
        shp = fn().val()
        shapes[pid] = shp
        asm.add(shp, name=pid, color=cq.Color(*C[col]))
        if pid.startswith("W0") and pid in ("W01", "W02"):
            cq.exporters.export(cq.Workplane().add(shp), f"{OUT}/step/{pid}.step")
    asm.save(f"{OUT}/assembly.step")
    asm.save(f"{OUT}/assembly.glb", tolerance=0.05, angularTolerance=0.2)
    with open(f"{OUT}/parts.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)

    # ---- ütközésvizsgálat (minden pár, befoglaló doboz-szűréssel)
    print("\nÜtközések (>1 mm³):")
    ids = list(shapes)
    bad = 0
    for i in range(len(ids)):
        for j in range(i + 1, len(ids)):
            a, b = shapes[ids[i]], shapes[ids[j]]
            ba, bb_ = a.BoundingBox(), b.BoundingBox()
            if (ba.xmax < bb_.xmin or bb_.xmax < ba.xmin or ba.ymax < bb_.ymin or bb_.ymax < ba.ymin
                    or ba.zmax < bb_.zmin or bb_.zmax < ba.zmin):
                continue
            try:
                v = a.intersect(b).Volume()
            except Exception:
                v = -1
            if abs(v) > 1.0:
                bad += 1
                print(f"  {ids[i]} x {ids[j]}: {v:.0f} mm³")
    print("kész, ütközés:", bad)


if __name__ == "__main__":
    main()
