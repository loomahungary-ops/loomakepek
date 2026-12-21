"""Going Merry – falapos változat alkatrészei. A hajót a ../merry modellből veszi át."""
import os, sys, math, functools
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "merry"))
import numpy as np
import cadquery as cq
from shapely.geometry import box, Point
import merry as M
import params_fa as P

V = cq.Vector
SCREWS = {}          # régi kulcsok (belső használat)
POINTS = {}          # alkatrész-id -> [(x, y, csavar?)] rögzítési pontok a falapon (új koordináták)


def mount(w, pid, pts, screws, pilot_depth=7.5):
    """Hüvely-fészek (+ csavar-előfurat, ha kell) a hátoldalon; a pontok feljegyzése."""
    POINTS[pid] = []
    for i, (x, y) in enumerate(pts):
        scr = i in screws
        POINTS[pid].append((float(x), float(y), scr))
        w = w.cut(M.cyl_z(x, y, P.SLEEVE_RECESS_D / 2, -1, P.SLEEVE_RECESS_DEPTH))
        if scr:
            w = w.cut(M.cyl_z(x, y, P.PILOT_D / 2, -1, pilot_depth))
    return w

# --- a régi modell paramétereinek átállítása -----------------------------------------
M.YARD_X0, M.YARD_X1 = P.SHIP_YARD_X
M.YARD_LEN = M.YARD_X1 - M.YARD_X0


def solid_of(w):
    v = w.val() if hasattr(w, "val") else w
    if isinstance(v, cq.Compound) and len(v.Solids()) == 1:
        v = v.Solids()[0]
    return v


def boxp(x0, x1, y0, y1, z0, z1):
    return M.boxp(x0, x1, y0, y1, z0, z1)


# --- hajó: régi koordinátákban készül, aztán kicsinyítés + eltolás ---------------------
def tangerine_tree(x, y):
    """Mandarinfa cserépben a tatfedélzeten (régi koordináták). Hátoldala sík (Z=0)."""
    zc = 10.0
    pot = boxp(x - 5.5, x + 5.5, y, y + 7, 0, 17)
    pot = pot.union(boxp(x - 6.5, x + 6.5, y + 5.5, y + 7.5, 0, 17.5))
    trunk = M.cyl_y(x, zc, 1.6, y + 6, y + 15)
    crown = None
    for (dx, dy, r) in ((0, 22, 9.5), (-6, 18, 6.5), (6, 18.5, 6.5), (-3.5, 27, 6), (4, 26.5, 6)):
        s = M.sph(x + dx, y + dy, zc, r)
        crown = s if crown is None else crown.union(s)
    crown = crown.intersect(boxp(x - 30, x + 30, y - 5, y + 60, 0, 40))
    t = pot.union(trunk).union(crown)
    for (dx, dy) in ((0, 0), (-4.5, 2.5), (4.5, 2), (-2.5, -4.5), (3, -4), (-6, -2), (6.2, -1.5), (1.5, 5.5)):
        d2 = dx * dx + dy * dy
        zs = zc + math.sqrt(9.5 ** 2 - d2)
        t = t.union(M.sph(x + dx, y + 22 + dy, zs - 0.45, 2.0))
    return t   # a tatfedélzetre ragasztva (a hajó-modul része)


def crows_nest():
    """A régi árbockosár, de a hátoldala Z=2-nél levágva (különben a hengerpalást
    érintőlegesen fut ki a Z=0 síkra -> 0,1 mm-es szilánkok)."""
    return M.crows_nest().intersect(boxp(M.MAST_X - 30, M.MAST_X + 30, 0, 400, 2.0, 60))


def flag():
    """Egytömbű zászló 2,6 mm (kicsinyítve 1,9 mm) vastagon, betét-mélyedések nélkül –
    a szalmakalapos koponyát stencillel / Posca-val festjük rá."""
    w, h, t = 30.0, 18.0, 2.6
    y_top = M.flag_parts()[4]
    fx0, zc = M.MAST_X + 2.0, M.MAST_Z
    b = boxp(fx0, fx0 + w, y_top - h, y_top, zc - t / 2, zc + t / 2)
    b = M.try_fillet(b, "|Z and >X", 1.5)
    b = b.union(M.cyl_y(M.MAST_X, zc, 3.2, y_top - h, y_top)).cut(M.cyl_y(M.MAST_X, zc, 1.6, y_top - h - 1, y_top + 1))
    return b


def ship_parts_old():
    """id -> (függvény, szín, név) a régi koordinátákban."""
    d = {
        "M01": (lambda: M.hull_half("bow"), "hull", "Hajótest – orr-fél"),
        "M02": (lambda: M.hull_half("stern"), "hull", "Hajótest – tat-fél"),
        "M03": (crows_nest, "wood", "Árbockosár"),
        "M04": (flag, "black", "Zászló (szalmakalapos koponya)"),
        "M05": (M.mast_saddle, "wood_dark", "Árboc-nyereg"),
        "M06": (M.parrel_base, "wood_dark", "Árboc–rúd kereszt"),
        "M07": (M.parrel_cap, "horn", "Kötél-X sapka"),
        "M10": (M.main_sail, "sail", "Nagyvitorla"),
        "M11": (M.sheep_neck, "white", "Kos – nyak"),
        "M12": (M.sheep_head, "white", "Kos – fej"),
        "M13": (lambda: M.sheep_horn(-1), "horn", "Kos – bal szarv"),
        "M14": (lambda: M.sheep_horn(1), "horn", "Kos – jobb szarv"),
        "M30": (M.mast, "wood", "Főárboc"),
        "M31": (M.yard, "wood", "Vitorlarúd"),
        "M32": (M.flag_rod, "wood_dark", "Zászlórúd"),
        "M33": (lambda: M.sail_post(*M.SAIL_POSTS[0]), "wood", "Vitorlatartó pálca bal"),
        "M34": (lambda: M.sail_post(*M.SAIL_POSTS[1]), "wood", "Vitorlatartó pálca jobb"),
        "M35": (lambda: tangerine_tree(*P.TREES_OLD[0]), "tree", "Mandarinfa 1"),
        "M36": (lambda: tangerine_tree(*P.TREES_OLD[1]), "tree", "Mandarinfa 2"),
    }
    return d


@functools.lru_cache(None)
def ship_old_shapes():
    M.SCREWS.clear()
    out = {k: solid_of(f()) for k, (f, c, n) in ship_parts_old().items()}
    # a régi tervben a pálcák a 4 mm-es hátlapba is belelógtak – itt a falap előtt végződnek
    for k in ("M33", "M34"):        # a pálca POST_PEG mm-rel a falapba lóg (Ø4 vakfurat)
        out[k] = out[k].intersect(cq.Solid.makeBox(1000, 1000, 100, V(-100, -100, -P.POST_PEG / P.SHIP_SCALE)))
    return out, {k: list(v) for k, v in M.SCREWS.items()}


@functools.lru_cache(None)
def ship_transform():
    shapes, _ = ship_old_shapes()
    bb = cq.Compound.makeCompound(list(shapes.values())).BoundingBox()
    s = P.SHIP_SCALE
    hull_bottom = shapes["M01"].BoundingBox().ymin
    tx = P.SHIP_CENTER_X - s * (bb.xmin + bb.xmax) / 2
    ty = P.SHIP_BOTTOM_Y - s * hull_bottom
    return s, tx, ty


def to_new(x, y):
    s, tx, ty = ship_transform()
    return s * x + tx, s * y + ty


@functools.lru_cache(None)
def ship_shapes():
    """Kicsinyített hajóalkatrészek; a csavar-előfuratokat és illesztőcsap-furatokat
    a kicsinyítés után visszafúrja eredeti méretre."""
    shapes, screws = ship_old_shapes()
    s, tx, ty = ship_transform()
    mtx = cq.Matrix([[s, 0, 0, tx], [0, s, 0, ty], [0, 0, s, 0]])
    out = {}
    # a nyereg (M05) és az árboc-kereszt (M06) a hajó-modulba ragasztva, a falaphoz nem rögzítjük
    key_of = {"M01": "hull_bow", "M02": "hull_stern", "M11": "sheep_neck"}
    screw_idx = {"M01": {1}, "M02": {0}, "M11": {0}}
    for k, shp in shapes.items():
        n = shp.scale(s).translate(V(tx, ty, 0))
        w = cq.Workplane().add(n)
        if k in key_of:
            pts = [to_new(*p) for p in screws[key_of[k]]]
            w = mount(w, k, pts, screw_idx[k])
        if k in ("M01", "M02"):                        # illesztőcsapok Ø3 (1,75 filament 2 szála / Ø3 pálca)
            for (y, z) in ((62, 10), (92, 10)):
                xn, yn = to_new(M.HULL_SPLIT_X, y)
                w = w.cut(M.cyl_x(yn, z * s, 1.6, xn - 7, xn + 7))
        out[k] = solid_of(w)
    return out


# --- fülbevaló-panelek (eredeti méret, új helyen) -------------------------------------
def _with_panel_params(fn):
    def g(*a):
        M.JIB, M.SCROLL = P.JIB, P.SCROLL
        return fn(*a)
    return g


def earring_panel(kind):
    M.JIB, M.SCROLL = P.JIB, P.SCROLL
    M.SCREWS.clear()
    p = M.earring_panel(kind)
    legs = M.SCREWS["panel_" + kind]
    return mount(p, "M15" if kind == "jib" else "M16", legs, {0, 3}, pilot_depth=11)
jib_spar = _with_panel_params(M.jib_spar)
scroll_roll = _with_panel_params(M.scroll_roll)


# --- nyakláncakasztó (fekete PETG Matte) ----------------------------------------------
def hook(x):
    h = P.HOOK; y0 = P.HOOK_Y - h["base_h"] / 2
    from shapely.geometry import Polygon
    from shapely.ops import unary_union
    # profil a (Z, Y) síkban, X irányban kihúzva
    base = box(0, y0, h["base_t"], y0 + h["base_h"])
    arm = box(0, y0 + 1, h["reach"], y0 + 1 + h["bar"])
    lip = box(h["reach"] - h["bar"], y0 + 1, h["reach"], y0 + 1 + h["lip"])
    knob = Point(h["reach"] - h["bar"] / 2, y0 + 1 + h["lip"]).buffer(h["bar"] / 2 + 0.6, 32)
    prof = unary_union([base, arm, lip, knob]).buffer(1.4, 24).buffer(-2.8, 24).buffer(1.4, 24)
    prof = prof.intersection(box(0, y0 - 5, 60, y0 + 60))
    pts = list(prof.exterior.coords)[:-1]
    wp = cq.Workplane("YZ", origin=(x - h["w"] / 2, 0, 0)).polyline([(yy, zz) for (zz, yy) in pts]).close().extrude(h["w"])
    try:
        f = wp.faces("<X or >X").edges().fillet(1.0)
        if f.val().isValid():
            wp = f
    except Exception:
        pass
    pts = [(x, y0 + h["base_h"] - 6), (x, y0 + 6)]       # felül csavar, alul csak hüvely
    return mount(wp, f"H0{P.HOOKS_X.index(x) + 1}", pts, {0}, pilot_depth=h["base_t"] - 1.2)


# --- polc két félből ------------------------------------------------------------------
def shelf_half(side):
    x0, x1 = (P.SHELF_X[0], P.SHELF_SPLIT_X) if side == "L" else (P.SHELF_SPLIT_X, P.SHELF_X[1])
    yt, T, D, BT = P.SHELF_TOP_Y, P.SHELF_T, P.SHELF_DEPTH, P.SHELF_BACK_T
    plate = boxp(x0, x1, yt - T, yt, 0, D)
    outer = "<X" if side == "L" else ">X"
    plate = M.try_fillet(plate, f"|Y and >Z and {outer}", 14)
    plate = M.try_fillet(plate, ">Y and >Z", 2.0)
    # deszka-hornyok a polc tetején
    for z in (D / 3, 2 * D / 3):
        plate = plate.cut(boxp(x0 - 1, x1 + 1, yt - 0.6, yt + 1, z - 0.4, z + 0.4))
    # perem elöl (hogy ne guruljon le semmi)
    lip = boxp(x0 + (10 if side == "L" else 0), x1 - (0 if side == "L" else 10), yt - 0.5, yt + 3, D - 3.5, D - 0.5)
    lip = M.try_fillet(lip, ">Y", 1.2)
    s = plate.union(lip)
    back = boxp(x0 + (4 if side == "L" else 0), x1 - (0 if side == "L" else 4), yt - T, yt + P.SHELF_BACK_UP, 0, BT)
    back = M.try_fillet(back, ">Y and >Z", 2.5)
    s = s.union(back)
    b = P.BRACKET
    pilots = []
    for bx in P.BRACKET_X:
        if not (x0 < bx < x1):
            continue
        yb = yt - T
        tri = (cq.Workplane("YZ", origin=(bx - b["t"] / 2, 0, 0))
               .polyline([(yb + 0.5, 0), (yb + 0.5, b["reach"]), (yb - 4, b["reach"]),
                          (yb - b["drop"], 6), (yb - b["drop"], 0)]).close().extrude(b["t"]))
        plt = boxp(bx - b["plate_w"] / 2, bx + b["plate_w"] / 2, yb - b["drop"], yb + 0.5, 0, BT)
        plt = M.try_fillet(plt, "<Y", 3.0)
        s = s.union(tri).union(plt)
        pilots.append((bx, yb - b["drop"] + 8))
    for px in np.linspace(x0 + 30, x1 - 30, 3):
        pilots.append((float(px), yt + P.SHELF_BACK_UP - 8))
    nb = len(pilots) - 3                                   # konzolok + középső hátléc-pont csavaros
    s = mount(s, "M22" if side == "L" else "M23", pilots, set(range(nb)) | {nb + 1}, pilot_depth=BT - 1.2)
    # összekötő csapok a vágásnál (Ø3,2 × 2×8 mm)
    for (py, pz) in ((yt - T / 2, 15), (yt - T / 2, 45), (yt + 8, BT / 2)):
        s = s.cut(M.cyl_x(py, pz, 1.6, P.SHELF_SPLIT_X - 8, P.SHELF_SPLIT_X + 8))
    return s


# --- tárgyak a polcon ------------------------------------------------------------------
def _with_shelf_params(fn):
    def g(*a):
        M.SHELF_TOP_Y, M.CHEST, M.TRAY, M.RING_CONE_Z, M.LID_OPEN_DEG = P.SHELF_TOP_Y, P.CHEST, P.TRAY, P.RING_CONE_Z, P.LID_OPEN_DEG
        return fn(*a)
    return g

ring_cone = _with_shelf_params(M.ring_cone)
tray = _with_shelf_params(M.tray)
chest_body = _with_shelf_params(M.chest_body)
chest_lid = _with_shelf_params(M.chest_lid)


def sleeve():
    """Illesztőhüvely: a falap Ø5 fészkébe nyomva 2 mm-t lóg ki; erre ül az alkatrész fészke."""
    d = P.SLEEVE
    t = M.cyl_z(0, 0, d["od"] / 2, 0, d["L"]).cut(M.cyl_z(0, 0, d["id"] / 2, -1, d["L"] + 1))
    return M.try_fillet(t, ">Z or <Z", 0.4)


def board():
    w = (cq.Workplane("XY").workplane(offset=-P.BOARD_T).center(P.BOARD_W / 2, P.BOARD_H / 2)
         .rect(P.BOARD_W, P.BOARD_H).extrude(P.BOARD_T).edges("|Z").fillet(P.BOARD_R))
    return w
