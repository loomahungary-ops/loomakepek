"""
Going Merry ékszertartó – parametrikus alkatrészek (CadQuery).
Minden függvény az alkatrészt ÖSSZESZERELT helyzetben adja vissza (params.py).
"""
import functools, math
import numpy as np
import cadquery as cq
from shapely.geometry import Point, box, Polygon
from shapely.ops import unary_union
from shapely import affinity

from params import *

V = cq.Vector
SCREWS = {}          # alkatrész -> [(x, y)] – ide kerül a hátlapon átmenő csavar


# =========================================================== segédfüggvények
def _clean_ring(coords):
    out = []
    for c in coords:
        if not out or math.hypot(c[0] - out[-1][0], c[1] - out[-1][1]) > 0.05:
            out.append(c)
    if len(out) > 1 and math.hypot(out[0][0] - out[-1][0], out[0][1] - out[-1][1]) < 0.05:
        out.pop()
    return out


def poly_to_wp(poly, z0, z1):
    poly = poly.simplify(0.02, preserve_topology=True)
    wp = cq.Workplane("XY").workplane(offset=z0).polyline(_clean_ring(poly.exterior.coords)).close().extrude(z1 - z0)
    for hole in poly.interiors:
        h = cq.Workplane("XY").workplane(offset=z0 - 1).polyline(_clean_ring(hole.coords)).close().extrude(z1 - z0 + 2)
        wp = wp.cut(h)
    return wp


def _unused_poly_to_wp(poly, z0, z1):
    wp = cq.Workplane("XY").workplane(offset=z0).polyline(list(poly.exterior.coords)[:-1]).close().extrude(z1 - z0)
    for hole in poly.interiors:
        h = cq.Workplane("XY").workplane(offset=z0 - 1).polyline(list(hole.coords)[:-1]).close().extrude(z1 - z0 + 2)
        wp = wp.cut(h)
    return wp


def geom_to_wp(g, z0, z1, min_area=0.5):
    out = None
    for gg in getattr(g, "geoms", [g]):
        if gg.is_empty or gg.area < min_area:
            continue
        p = poly_to_wp(gg, z0, z1)
        out = p if out is None else out.union(p)
    return out


def cyl_z(x, y, r, z0, z1):
    return cq.Workplane("XY").workplane(offset=z0).center(x, y).circle(r).extrude(z1 - z0)


def cyl_y(x, z, r, y0, y1):
    return cq.Workplane("XZ", origin=(0, y1, 0)).center(x, z).circle(r).extrude(y1 - y0)


def cyl_x(y, z, r, x0, x1):
    return cq.Workplane("YZ", origin=(x0, 0, 0)).center(y, z).circle(r).extrude(x1 - x0)


def boxp(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))


def sph(x, y, z, r):
    return cq.Workplane("XY").sphere(r).translate((x, y, z))


def try_fillet(wp, selector, r):
    for rr in (r, r * 0.7, r * 0.5, r * 0.3):
        try:
            res = wp.edges(selector).fillet(rr)
            if res.val().isValid():
                return res
        except Exception:
            pass
    return wp


def back_pilots(part, key, pts, depth=SCREW_PILOT_DEPTH, z0=0.0):
    """Előfurat hátulról + feljegyzés: a hátlapban itt lesz átmenő csavarfurat."""
    SCREWS[key] = list(pts)
    for (x, y) in pts:
        part = part.cut(cyl_z(x, y, SCREW_PILOT_D / 2, z0 - 1, z0 + depth))
    return part


# ================================================================== hátlap
@functools.lru_cache(None)
def board_outline():
    """Lekerekített téglalap, a szabad szakaszokon felhős "harapásokkal" (a két tálcás
    méretkorlát miatt a hasznos felületet nem vágjuk le)."""
    W, H = BOARD_W, BOARD_H
    base = box(12, 12, W - 12, H - 12).buffer(12, 32)
    bites = []
    for x, r in ((128, 13), (162, 10), (200, 14), (306, 12), (340, 14), (374, 10)):   # felül
        bites.append(Point(x, H + r - 7).buffer(r, 48))
    for x, r in ((150, 13), (196, 11), (300, 12), (346, 13)):                         # alul
        bites.append(Point(x, -r + 7).buffer(r, 48))
    bites += [Point(-r + 8, y).buffer(r, 48) for y, r in ((70, 12), (106, 14))]         # bal
    bites += [Point(W + r - 8, y).buffer(r, 48) for y, r in ((96, 12), (126, 11))]      # jobb
    return base.difference(unary_union(bites)).buffer(-2).buffer(2)


def _clouds():
    g = []
    for (cx, cy, s) in [(160, 224, 1.0), (340, 228, 0.9), (440, 104, 0.8), (36, 112, 0.7), (150, 150, 0.6), (350, 162, 0.55)]:
        puffs = [(0, 0, 11), (12, 3, 9), (-12, 2, 8), (6, 8, 8), (-5, 7, 7), (20, -1, 6), (-20, -1, 5.5)]
        c = unary_union([Point(cx + dx * s, cy + dy * s).buffer(r * s, 40) for dx, dy, r in puffs])
        c = c.union(box(cx - 26 * s, cy - 3 * s, cx + 26 * s, cy + 1 * s))
        g.append(c)
    return unary_union(g)


def _sea_highlights():
    lines = []
    for y in (54, 62, 70):
        pts = [(x, y + 1.6 * math.sin(x / 9 + y)) for x in np.linspace(0, BOARD_W, 200)]
        from shapely.geometry import LineString
        lines.append(LineString(pts).buffer(0.9))
    from shapely.geometry import LineString
    lines.append(LineString([(0, HORIZON_Y), (BOARD_W, HORIZON_Y)]).buffer(0.7))
    return unary_union(lines)


@functools.lru_cache(None)
def board_color_regions():
    """Szín → shapely terület az előlapon (AMS: az első 3 réteg)."""
    o = board_outline().buffer(-0.01)
    sky = o.intersection(box(0, HORIZON_Y, BOARD_W, BOARD_H))
    white = o.intersection(_clouds())
    light = o.intersection(_sea_highlights())
    sky = sky.difference(white).difference(light)
    return dict(sky=sky, white=white, light=light)


def board_screw_points():
    pts = []
    for k, v in SCREWS.items():
        pts += v
    return pts


def _board_half_solid(side):
    x0, x1 = (0, SEAM_X) if side == "L" else (SEAM_X, BOARD_W)
    half = board_outline().intersection(box(x0, 0, x1, BOARD_H))
    plate = poly_to_wp(half, -PLATE_T, 0)
    # perem + bordák a hátoldalon
    ribs = []
    inner = half.buffer(-RIM_W)
    rim = half.difference(inner)
    grid = []
    for gx in np.arange(x0 + 31, x1, RIB_PITCH):
        grid.append(box(gx - RIB_W / 2, 0, gx + RIB_W / 2, BOARD_H))
    for gy in np.arange(31, BOARD_H, RIB_PITCH):
        grid.append(box(x0, gy - RIB_W / 2, x1, gy + RIB_W / 2))
    seam = box(SEAM_X - 7, 0, SEAM_X, BOARD_H) if side == "L" else box(SEAM_X, 0, SEAM_X + 7, BOARD_H)
    back = unary_union([rim, seam.intersection(half)] + [g.intersection(half) for g in grid])
    # kulcslyuk-tömbök
    for (kx, ky) in KEYHOLES:
        if x0 <= kx < x1:
            back = back.union(box(kx - 10, ky - 14, kx + 10, ky + 14))
    # ragasztópárnák (a peremen belül, a kontúrra vágva)
    for (px, py) in TAPE_PADS:
        if x0 <= px < x1:
            h = TAPE_PAD / 2
            back = back.union(box(px - h, py - h, px + h, py + h).intersection(half.buffer(-1)))
    # a csavarfejek körül szabad hely
    clear = unary_union([Point(x, y).buffer(4.6) for (x, y) in board_screw_points() if x0 - 5 < x < x1 + 5])
    back_body = geom_to_wp(back.difference(clear), -BOARD_DEPTH, -PLATE_T + 0.01)
    body = plate.union(back_body)
    # kulcslyukak (hátulról)
    for (kx, ky) in KEYHOLES:
        if x0 <= kx < x1:
            z_back = -BOARD_DEPTH
            body = body.cut(cyl_z(kx, ky, 4.6, z_back - 1, z_back + 7))
            body = body.cut(boxp(kx - 4.6, kx + 4.6, ky, ky + 10, z_back + 3, z_back + 7))
            body = body.cut(cyl_z(kx, ky + 10, 4.6, z_back + 3, z_back + 7))
            body = body.cut(boxp(kx - 2.3, kx + 2.3, ky, ky + 10, z_back - 1, z_back + 3.01))
            body = body.cut(cyl_z(kx, ky + 10, 2.3, z_back - 1, z_back + 3.01))
    # illesztőcsapok a varrat-bordában (Ø3, 4 helyen)
    for py in (40, 100, 160, 215):
        if half.buffer(-8).contains(Point(SEAM_X - 1 if side == "L" else SEAM_X + 1, py)):
            body = body.cut(cyl_x(py, -8.0, PIN_D / 2, SEAM_X - 9, SEAM_X + 9))
    return body, half


def board_half(side):
    """Visszaadja: {szín: test}. A 'main' a tengerkék alaptest."""
    body, half = _board_half_solid(side)
    regions = board_color_regions()
    out = {}
    cut_holes = []
    for (x, y) in board_screw_points():
        if half.buffer(1).contains(Point(x, y)):
            cut_holes.append((x, y))
    sail_holes = [p for p in SAIL_POSTS if half.contains(Point(*p))]
    solo = body
    for (x, y) in cut_holes:
        solo = solo.cut(cyl_z(x, y, SCREW_HOLE_D / 2, -BOARD_DEPTH - 1, 1))
    for (x, y) in sail_holes:
        solo = solo.cut(cyl_z(x, y, SAIL_POST_D / 2 + 0.1, -BOARD_DEPTH - 1, 1))
    inl = {}
    for k, g in regions.items():
        gg = g.intersection(half)
        if gg.is_empty:
            continue
        w = geom_to_wp(gg, -INLAY_T, 0)
        if w is not None:
            inl[k] = w
            body = body.cut(w)
    out["main"] = body
    out.update(inl)
    for k in list(out):
        for (x, y) in cut_holes:
            out[k] = out[k].cut(cyl_z(x, y, SCREW_HOLE_D / 2, -BOARD_DEPTH - 1, 1))
        for (x, y) in sail_holes:
            out[k] = out[k].cut(cyl_z(x, y, SAIL_POST_D / 2 + 0.1, -BOARD_DEPTH - 1, 1))
    out["solo"] = solo     # egyszínű változat: egy test, inlay-mélyedések nélkül
    return out


def splice_plate(y):
    """Hátoldali toldólemez a két fél közé (ragasztva + 4 csavar)."""
    z1 = -PLATE_T
    p = boxp(SEAM_X - 22, SEAM_X + 22, y - 12, y + 12, z1 - 3, z1)
    return p


# =================================================================== hajótest
def hull_profile_wp(depth=HULL_DEPTH):
    bottom = [(122, 120), (125, 96), (138, 68), (162, 47), (200, 38), (248, 37), (300, 38),
              (344, 44), (371, 57), (384, 80)]
    castle = [(386, CASTLE_TOP_Y), (366, CASTLE_TOP_Y + 1), (346, CASTLE_TOP_Y), (332, CASTLE_TOP_Y - 3)]
    bow = [(150, DECK_Y), (134, 109), (122, 120)]
    w = (cq.Workplane("XY").moveTo(*bottom[0]).spline(bottom[1:], includeCurrent=True)
         .lineTo(*castle[0]).spline(castle[1:], includeCurrent=True)
         .lineTo(328, DECK_Y).lineTo(*bow[0]).spline(bow[1:], includeCurrent=True).close())
    return w.extrude(depth)


@functools.lru_cache(None)
def hull_full_shape():
    h = hull_profile_wp()
    h = try_fillet(h, ">Z", HULL_FILLET)
    # deszkázat: vízszintes hornyok az előlapon
    for y in np.arange(46, 98, 7.5):
        h = h.cut(boxp(110, 400, y, y + 0.9, HULL_DEPTH - 0.7, HULL_DEPTH + 5))
    # fehér díszléc (párkány) a fedélzet alatt
    wale = (cq.Workplane("XY").workplane(offset=HULL_DEPTH - 3)
            .moveTo(130, 98).spline([(200, 93), (260, 92), (330, 94), (384, 100)], includeCurrent=True)
            .lineTo(384, 106).spline([(330, 100), (260, 98), (200, 99), (128, 104)], includeCurrent=True)
            .close().extrude(5))
    h = h.union(wale.intersect(hull_profile_wp(HULL_DEPTH + 3)))
    # korlát
    rail = boxp(140, 330, DECK_Y - 2, BULWARK_TOP, 0, BULWARK_DEPTH)
    rail = try_fillet(rail, ">Z", 2)
    for x in np.arange(146, 324, 8):
        rail = rail.cut(boxp(x, x + 4, DECK_Y + 2, BULWARK_TOP - 2.5, -1, BULWARK_DEPTH + 1))
    h = h.union(rail)
    # tatbástya: boltíves ablakok + korlát a tetején
    for x in (344, 358, 372):
        win = boxp(x - 4, x + 4, 118, 132, HULL_DEPTH - 2.5, HULL_DEPTH + 3).union(cyl_z(x, 132, 4, HULL_DEPTH - 2.5, HULL_DEPTH + 3))
        h = h.cut(win)
    crail = boxp(334, 386, CASTLE_TOP_Y - 1, CASTLE_TOP_Y + 6, 0, BULWARK_DEPTH - 4)
    for x in np.arange(338, 382, 7):
        crail = crail.cut(boxp(x, x + 3.5, CASTLE_TOP_Y + 1, CASTLE_TOP_Y + 4.5, -1, BULWARK_DEPTH))
    h = h.union(crail)
    # ágyúnyílások
    for x in (196, 300):
        h = h.union(cyl_z(x, 72, 6.5, HULL_DEPTH - 5, HULL_DEPTH + 1.5))
        h = h.cut(cyl_z(x, 72, 4.2, HULL_DEPTH - 1, HULL_DEPTH + 3))
    # árbocfészek
    h = h.cut(cyl_y(MAST_X, MAST_Z, MAST_D / 2 + FIT, MAST_BOTTOM_Y, DECK_Y + 20))
    return h.val()


def hull_half(which):
    h = cq.Workplane("XY").add(hull_full_shape())
    if which == "bow":
        h = h.intersect(boxp(100, HULL_SPLIT_X, 0, 200, -5, 60))
        pilots = [(176, 70), (226, 90)]
    else:
        h = h.intersect(boxp(HULL_SPLIT_X, 420, 0, 200, -5, 60))
        pilots = [(276, 70), (356, 110)]
    for (y, z) in ((62, 10), (92, 10)):
        h = h.cut(cyl_x(y, z, PIN_D / 2, HULL_SPLIT_X - 7, HULL_SPLIT_X + 7))
    return back_pilots(h, "hull_" + which, pilots)


# ============================================================== árbocszerelvények
def crows_nest():
    y0, y1 = CROW_Y0, CROW_Y0 + CROW_H
    n = cyl_y(MAST_X, MAST_Z, CROW_R, y0, y1)
    n = n.union(cyl_y(MAST_X, MAST_Z, CROW_R + 1.8, y1 - 2.5, y1))
    n = n.union(cyl_y(MAST_X, MAST_Z, CROW_R + 1.2, y0, y0 + 2))
    n = n.cut(cyl_y(MAST_X, MAST_Z, CROW_R - 2.0, y1 - 4, y1 + 1))          # nyitott kosár
    for a in range(-80, 81, 20):                                             # dongák
        r = math.radians(a)
        x = MAST_X + math.sin(r) * CROW_R; z = MAST_Z + math.cos(r) * CROW_R
        n = n.cut(cq.Workplane("XY").box(0.8, CROW_H - 5, 1.2).rotate((0, 0, 0), (0, 1, 0), a).translate((x, y0 + CROW_H / 2, z)))
    n = n.cut(cyl_y(MAST_X, MAST_Z, MAST_D / 2 + FIT, y0 - 1, MAST_TOP_Y))
    n = n.union(cyl_y(MAST_X, MAST_Z, 3.0, y1 - 4, y1 + 3)).cut(cyl_y(MAST_X, MAST_Z, 1.6, y1 - 6, y1 + 4))
    return n.intersect(boxp(MAST_X - 30, MAST_X + 30, y0 - 1, y1 + 10, 0, 60))


def jolly_roger(cx, cy, s):
    def P(x, y):
        return (cx + x * s, cy + y * s)
    def disc(x, y, r):
        return Point(*P(x, y)).buffer(r * s, 48)
    bones = []
    for ang in (35, -35):
        bar = box(-27 * s, -3.2 * s, 27 * s, 3.2 * s)
        knobs = [Point(e * 27 * s, d * 3.4 * s).buffer(4.2 * s, 32) for e in (-1, 1) for d in (-1, 1)]
        b = affinity.rotate(unary_union([bar] + knobs), ang, origin=(0, 0))
        bones.append(affinity.translate(b, cx, cy - 2 * s))
    skull = unary_union([disc(0, 1, 15), box(*P(-9, -14), *P(9, -4))])
    eyes = unary_union([disc(-6, 0, 4.2), disc(6, 0, 4.2), Point(*P(0, -6)).buffer(1.8 * s, 24)])
    teeth = unary_union([box(*P(x - 0.6, -14), *P(x + 0.6, -8)) for x in (-5, -1.7, 1.7, 5)])
    hat_brim = affinity.scale(Point(*P(0, 11)).buffer(1, 64), 25 * s, 4.5 * s)
    hat_crown = affinity.scale(Point(*P(0, 14)).buffer(1, 64), 13 * s, 8.5 * s).intersection(box(*P(-20, 11), *P(20, 30)))
    hat = unary_union([hat_brim, hat_crown])
    band = hat_crown.intersection(box(*P(-20, 12.2), *P(20, 15.8)))
    white = unary_union(bones + [skull]).difference(eyes).difference(teeth).difference(hat)
    return dict(white=white, yellow=hat.difference(band), red=band)


@functools.lru_cache(None)
def flag_parts():
    w, h, t = 30.0, 18.0, 1.6
    y_top = CROW_Y0 + CROW_H + 26
    fx0 = MAST_X + 2.0
    zc = MAST_Z
    black = boxp(fx0, fx0 + w, y_top - h, y_top, zc - t / 2, zc + t / 2)
    black = black.union(cyl_y(MAST_X, zc, 2.4, y_top - h, y_top).cut(cyl_y(MAST_X, zc, 1.6, y_top - h - 1, y_top + 1)))
    jr = jolly_roger(fx0 + w / 2 + 1, y_top - h / 2, 0.46)
    cols = {}
    for k, g in jr.items():
        b = geom_to_wp(g, zc + t / 2 - 0.4, zc + t / 2, 0.05)
        if b is not None:
            cols[k] = b
            black = black.cut(b)
    return black.val(), cols["white"].val(), cols["yellow"].val(), cols["red"].val(), y_top


def mast_saddle():
    x, y = MAST_X, MAST_SADDLE_Y
    b = boxp(x - 11, x + 11, y - 8, y + 8, 0, MAST_Z + 2.5)
    b = b.cut(cyl_y(x, MAST_Z, MAST_D / 2 + FIT, y - 20, y + 20))
    b = try_fillet(b, "|Y", 1.2)
    return back_pilots(b, "saddle", [(x - 8, y), (x + 8, y)], depth=7)


def parrel_base():
    x, y = MAST_X, YARD_Y
    b = boxp(x - 14, x + 14, y - 12, y + 12, 0, YARD_Z)
    b = b.cut(cyl_y(x, MAST_Z, MAST_D / 2 + FIT, y - 30, y + 30))
    b = b.cut(cyl_x(y, YARD_Z, YARD_D / 2 + FIT, x - 30, x + 30))
    b = try_fillet(b, "|Z", 2.5)
    return back_pilots(b, "parrel", [(x - 10.5, y - 8), (x + 10.5, y + 8)], depth=9)


def parrel_cap():
    x, y = MAST_X, YARD_Y
    z0, z1 = YARD_Z, YARD_Z + YARD_D / 2 + 3.5
    c = boxp(x - 11, x + 11, y - 8, y + 8, z0, z1)
    c = c.cut(cyl_x(y, YARD_Z, YARD_D / 2 + FIT, x - 30, x + 30))
    c = try_fillet(c, ">Z", 1.8)
    for ang in (40, -40):
        rope = (cq.Workplane("XY").box(26, 2.8, 2.0).edges("|X").fillet(0.9)
                .rotate((0, 0, 0), (0, 0, 1), ang).translate((x, y, z1 + 0.5)))
        c = c.union(rope.intersect(boxp(x - 11, x + 11, y - 8, y + 8, z1 - 1, z1 + 3)))
    return c


def yard_end_block(x):
    y = YARD_Y
    b = boxp(x - 8, x + 8, y - 14, y + 10, 0, YARD_Z + 2)
    b = b.union(cyl_z(x, y - 14, 8, 0, YARD_Z + 2))
    b = b.cut(cyl_x(y, YARD_Z, YARD_D / 2 + FIT, x - 20, x + 20))
    b = b.cut(cyl_z(x, y - 14, 3.0, YARD_Z - 2, YARD_Z + 3))
    b = try_fillet(b, ">Z", 1.8)
    return back_pilots(b, f"yardend_{int(x)}", [(x, y - 14), (x, y + 5)], depth=9)


# ===================================================================== vitorla
def sail_front_z(u, v):
    return SAIL_BACK_Z + SAIL_EDGE_T + SAIL_BILLOW * math.sin(math.pi * u) * (0.55 + 0.45 * math.sin(math.pi * min(1, v * 1.15)))


def main_sail():
    ys = [SAIL_Y0 - 6 + i * (SAIL_Y1 - SAIL_Y0 + 12) / 6 for i in range(7)]
    wires = []
    for y in ys:
        v = min(1.0, max(0.0, (y - SAIL_Y0) / (SAIL_Y1 - SAIL_Y0)))
        n = 14
        front = [V(SAIL_X0 - 5 + (SAIL_X1 - SAIL_X0 + 10) * i / n, y, sail_front_z(min(1, max(0, i / n)), v)) for i in range(n + 1)]
        e = cq.Edge.makeSpline(front)
        a, b = front[0], front[-1]
        wires.append(cq.Wire.assembleEdges([e, cq.Edge.makeLine(b, V(b.x, y, SAIL_BACK_Z)),
                                            cq.Edge.makeLine(V(b.x, y, SAIL_BACK_Z), V(a.x, y, SAIL_BACK_Z)),
                                            cq.Edge.makeLine(V(a.x, y, SAIL_BACK_Z), a)]))
    body = cq.Workplane("XY").add(cq.Solid.makeLoft(wires, False))
    xm, ym = (SAIL_X0 + SAIL_X1) / 2, (SAIL_Y0 + SAIL_Y1) / 2
    outline = (cq.Workplane("XY").workplane(offset=SAIL_BACK_Z - 1)
               .moveTo(SAIL_X0, SAIL_Y1).lineTo(SAIL_X1, SAIL_Y1)
               .spline([(SAIL_X1 + 3, ym), (SAIL_X1 + 1, SAIL_Y0)], includeCurrent=True)
               .spline([(xm, SAIL_Y0 + 7), (SAIL_X0 - 1, SAIL_Y0)], includeCurrent=True)
               .spline([(SAIL_X0 - 3, ym), (SAIL_X0, SAIL_Y1)], includeCurrent=True)
               .close().extrude(30))
    s = body.intersect(outline)
    for (x, y) in SAIL_POSTS:
        s = s.cut(cyl_z(x, y, SAIL_POST_D / 2 + 0.1, SAIL_BACK_Z - 1, SAIL_BACK_Z + 4.5))
    return s


def sail_post(x, y):
    return cyl_z(x, y, SAIL_POST_D / 2, -PLATE_T, SAIL_BACK_Z + 4.5)


# =============================================================== kos-orrfigura
def sheep_neck():
    cx, cy = SHEEP_C
    n = cyl_z(cx, cy - 4, SHEEP_NECK_R, 0, SHEEP_Z0 + 2)
    n = try_fillet(n, ">Z", 1.5)
    return back_pilots(n, "sheep_neck", [(cx - 7, cy - 4), (cx + 7, cy - 4)], depth=12)


def sheep_head():
    """A Going Merry fehér bárány/kos-feje: kerek fej, előreálló pofa, kis fülek."""
    cx, cy = SHEEP_C
    z0 = SHEEP_Z0 + 2
    R = SHEEP_HEAD_R
    zc = z0 + R * 0.45
    head = sph(cx, cy, zc, R)
    snout = sph(cx, cy - 9, zc + 10, 11.5)
    h = head.union(snout)
    for sx in (-1, 1):                                   # fülek (lefelé álló kis lapok)
        ear = cq.Workplane("XY").ellipse(8, 3.6).extrude(3.2).edges().fillet(1.4)
        ear = ear.rotate((0, 0, 0), (0, 0, 1), sx * -35).translate((cx + sx * 21, cy - 2, zc - 2))
        h = h.union(ear)
    for sx in (-1, 1):                                   # szem-mélyedések
        h = h.cut(sph(cx + sx * 8, cy + 6, zc + R * 0.93, 2.8))
        h = h.cut(sph(cx + sx * 4.2, cy - 12.5, zc + 20.4, 1.6))   # orrlyukak
    return h.intersect(boxp(cx - 40, cx + 40, cy - 40, cy + 40, z0, z0 + 60))


def sheep_horn(sx):
    """Csigába csavarodó kos-szarv a fej oldalán (sx = -1 bal, +1 jobb)."""
    cx, cy = SHEEP_C
    zc = SHEEP_Z0 + 2 + SHEEP_HEAD_R * 0.45
    C = (cx + sx * 20, cy + 1)
    turns = 1.6 * math.pi
    path = []
    for i in range(40):
        t = i / 39 * turns
        r = 10.0 * (1 - 0.62 * t / turns)
        a = math.pi / 2 - sx * t
        path.append(V(C[0] + r * math.cos(a), C[1] + r * math.sin(a), zc + 3.0 - 2.0 * i / 39))
    # golyósor a csigavonal mentén (sűrűn, hogy sima legyen)
    pts = []
    for i in range(len(path) - 1):
        for k in range(3):
            pts.append((path[i] + (path[i + 1] - path[i]) * (k / 3), (i + k / 3) / (len(path) - 1)))
    horn = None
    for p, u in pts:
        b = sph(p.x, p.y, p.z, 4.6 * (1 - 0.5 * u))
        horn = b if horn is None else horn.union(b, clean=False)
    horn = horn.clean()
    return horn.intersect(boxp(cx - 60, cx + 60, cy - 60, cy + 60, SHEEP_Z0 + 2, SHEEP_Z0 + 40))


# ========================================================== fülbevaló-felületek
def earring_holes(x0, x1, y0, y1, margin=9.0):
    pts = []
    usable_w = (x1 - x0) - 2 * margin
    n_pairs = int((usable_w - EAR_PAIR_GAP) // EAR_PAIR_PITCH) + 1
    span = (n_pairs - 1) * EAR_PAIR_PITCH + EAR_PAIR_GAP
    xs = x0 + ((x1 - x0) - span) / 2
    n_rows = int(((y1 - y0) - 2 * margin) // EAR_ROW_PITCH) + 1
    for r in range(n_rows):
        y = y1 - margin - 2 - r * EAR_ROW_PITCH
        for p in range(n_pairs):
            xa = xs + p * EAR_PAIR_PITCH
            pts += [(xa, y), (xa + EAR_PAIR_GAP, y)]
    return pts


def earring_panel(kind):
    d = JIB if kind == "jib" else SCROLL
    x0, x1, y0, y1 = d["x0"], d["x1"], d["y0"], d["y1"]
    zf = PANEL_STANDOFF + PANEL_T
    def prof(z):
        wp = cq.Workplane("XY").workplane(offset=z)
        if kind == "jib":
            return (wp.moveTo(x0 + 3, y1).lineTo(x1 - 2, y1)
                    .spline([(x1 + 2, (y0 + y1) / 2 + 6), (x1 - 4, y0)], includeCurrent=True)
                    .spline([((x0 + x1) / 2 + 4, y0 + 6), (x0, y0 + 3)], includeCurrent=True)
                    .spline([(x0 - 1.5, (y0 + y1) / 2), (x0 + 3, y1)], includeCurrent=True).close())
        return (wp.moveTo(x0, y1).lineTo(x1, y1)
                .spline([(x1 - 2, (y0 + y1) / 2 + 16), (x1 + 1.5, (y0 + y1) / 2 - 16), (x1, y0)], includeCurrent=True)
                .lineTo(x0, y0)
                .spline([(x0 + 1.5, (y0 + y1) / 2 - 16), (x0 - 2, (y0 + y1) / 2 + 16), (x0, y1)], includeCurrent=True).close())
    p = prof(PANEL_STANDOFF).extrude(PANEL_T)
    p = p.union(prof(PANEL_STANDOFF).extrude(-2.0).cut(prof(PANEL_STANDOFF).offset2D(-3.5).extrude(-2.5)))
    legs = [(x0 + 9, y1 - 7), (x1 - 9, y1 - 7), (x0 + 10, y0 + 9), (x1 - 12, y0 + 9)]
    for (lx, ly) in legs:
        p = p.union(cyl_z(lx, ly, 4.2, 0, PANEL_STANDOFF))
    p = back_pilots(p, "panel_" + kind, legs, depth=PANEL_STANDOFF - 1)
    for (x, y) in earring_holes(x0, x1, y0, y1):
        p = p.cut(cyl_z(x, y, EAR_HOLE_D / 2, PANEL_STANDOFF - 4, zf + 1))
    return p


def spar(x0, x1, y, z, d):
    return try_fillet(cyl_x(y, z, d / 2, x0, x1), "%CIRCLE", d * 0.2)


def jib_spar():
    d = JIB
    return spar(d["x0"] - 5, d["x1"] + 5, d["y1"] + 4.5, PANEL_STANDOFF + PANEL_T - 1, 8)


def scroll_roll(where):
    d = SCROLL
    y = d["y1"] + 5.5 if where == "top" else d["y0"] - 5.5
    return spar(d["x0"] - 3, d["x1"] + 3, y, PANEL_STANDOFF + PANEL_T - 1, 10)


# =================================================================== hullámok
def hull_shadow():
    sec = cq.Workplane("XY").add(hull_profile_wp().val()).section(1.0)
    face = max(sec.faces().vals(), key=lambda f: f.Area())
    pts = []
    for e in face.outerWire().Edges():
        for t in np.linspace(0, 1, 30):
            p = e.positionAt(t); pts.append((p.x, p.y))
    return Polygon(pts).buffer(0)


def shelf_shadow(x0, x1):
    return box(x0, -1, x1, SHELF_TOP_Y + FLANGE_H)


def _peaky(x, per, ph):
    return ((1 + np.cos(2 * np.pi * (x / per + ph))) / 2) ** 2.5


@functools.lru_cache(None)
def wave_band_full():
    outline = board_outline().buffer(-2)
    excl = unary_union([hull_shadow().buffer(0.6), shelf_shadow(*SHELF_L).buffer(0.4), shelf_shadow(*SHELF_R).buffer(0.4)])
    xs = np.linspace(0, BOARD_W, 400)
    specs = [(0.0, 3.5, 40, 12, 66, 0.00), (3.5, 7.0, 28, 11, 54, 0.35), (7.0, 10.0, 16, 9, 45, 0.70)]
    out = None
    for (z0, z1, base, amp, per, ph) in specs:
        crest = lambda x: base + amp * _peaky(x, per, ph)
        poly = Polygon([(0, -5)] + [(x, crest(x)) for x in xs] + [(BOARD_W, -5)]).intersection(outline).difference(excl)
        for g in getattr(poly, "geoms", [poly]):
            if g.area < 15:
                continue
            w = poly_to_wp(g, z0, z1)
            out = w if out is None else out.union(w)
        k0 = math.ceil(-ph)
        for k in range(k0, k0 + int(BOARD_W / per) + 2):
            px = (k - ph) * per
            if px < 8 or px > BOARD_W - 8:
                continue
            cy = crest(px) - 6.5
            ring = Point(px + 2, cy).buffer(6.5, 40).difference(Point(px + 3, cy - 0.6).buffer(3.4, 40))
            ring = ring.difference(Polygon([(px + 2, cy), (px + 2, cy - 9), (px - 7, cy - 9)]))
            lip = Polygon([(x, crest(x) - 2.0) for x in np.linspace(px - per * 0.33, px, 30)] +
                          [(x, crest(x) + 0.01) for x in np.linspace(px, px - per * 0.33, 30)]).buffer(0.01)
            foam = unary_union([ring, lip]).intersection(outline).difference(excl)
            for g in getattr(foam, "geoms", [foam]):
                if g.area > 3:
                    out = out.union(poly_to_wp(g, z1, z1 + 2.0))
    return out.val()


def wave_tile(i):
    x0, x1 = WAVE_SPLITS[i], WAVE_SPLITS[i + 1]
    t = cq.Workplane("XY").add(wave_band_full()).intersect(boxp(x0, x1, -10, 200, -1, 40))
    pts = [(x0 + 70, 12), (x1 - 70, 12)] if i == 0 else [(x0 + 50, 12), (x1 - 110, 18)]
    return back_pilots(t, f"wave_{i}", pts, depth=3.0)


# =============================================================== polcok, tárgyak
def shelf(side):
    x0, x1 = SHELF_L if side == "L" else SHELF_R
    y1 = SHELF_TOP_Y
    s = boxp(x0, x1, y1 - SHELF_T, y1, 0, SHELF_DEPTH)
    s = s.edges("|Y and >Z").fillet(18)
    s = try_fillet(s, ">Y", 2.5)
    fl = boxp(x0 + 4, x1 - 4, y1 - 1, y1 + FLANGE_H, 0, 5)
    s = s.union(fl)
    for gx in (x0 + 18, x1 - 18):                           # merevítő bordák a polc alatt
        g = (cq.Workplane("YZ", origin=(gx - 1.5, 0, 0))
             .polyline([(y1 - SHELF_T, 5), (y1 - SHELF_T, 30), (y1 - SHELF_T - 0.01, 30), (y1 - SHELF_T - 6, 5)]).close().extrude(3))
        s = s.union(g)
    pts = [(x0 + 25, y1 + 14), (x1 - 25, y1 + 14)]
    return back_pilots(s, "shelf_" + side, pts, depth=4.6)


def ring_cone(x):
    z, y0 = RING_CONE_Z, SHELF_TOP_Y
    base = try_fillet(cyl_y(x, z, 13, y0, y0 + 3.5), ">Y", 1.2)
    cone = (cq.Workplane("XZ", origin=(0, y0 + 3.5, 0)).center(x, z).circle(9.5)
            .workplane(offset=-40).circle(2.8).loft())
    c = base.union(cone).union(sph(x, y0 + 43.5, z, 2.8))
    return c.cut(cyl_y(x, z, 10.5, y0 - 1, y0 + 0.8))


def tray():
    t = TRAY; y0 = SHELF_TOP_Y
    xm, zm = (t["x0"] + t["x1"]) / 2, (t["z0"] + t["z1"]) / 2
    outer = cq.Workplane("XZ", origin=(0, y0, 0)).center(xm, zm).rect(t["x1"] - t["x0"], t["z1"] - t["z0"]).extrude(-t["h"]).edges("|Y").fillet(8)
    inner = (cq.Workplane("XZ", origin=(0, y0 + 2, 0)).center(xm, zm)
             .rect(t["x1"] - t["x0"] - 4.4, t["z1"] - t["z0"] - 4.4).extrude(-t["h"]).edges("|Y").fillet(6.5))
    return try_fillet(outer.cut(inner), ">Y", 0.9)


def chest_body():
    c = CHEST; y0 = SHELF_TOP_Y
    xm = (c["x0"] + c["x1"]) / 2
    b = boxp(c["x0"], c["x1"], y0, y0 + c["h"], c["z0"], c["z1"])
    b = b.cut(boxp(c["x0"] + 2.6, c["x1"] - 2.6, y0 + 2.6, y0 + c["h"] + 1, c["z0"] + 2.6, c["z1"] - 2.6))
    for x in (c["x0"] + 7, c["x1"] - 7):
        b = b.union(boxp(x - 2.5, x + 2.5, y0, y0 + c["h"], c["z1"], c["z1"] + 1.0))
    b = b.union(boxp(c["x0"], c["x1"], y0 + c["h"] - 4, y0 + c["h"], c["z1"], c["z1"] + 1.0))
    lock = boxp(xm - 5, xm + 5, y0 + c["h"] - 13, y0 + c["h"] - 2, c["z1"], c["z1"] + 2.0)
    lock = lock.cut(cyl_z(xm, y0 + c["h"] - 6.5, 1.3, c["z1"], c["z1"] + 3)).cut(boxp(xm - 0.6, xm + 0.6, y0 + c["h"] - 10.5, y0 + c["h"] - 6.5, c["z1"], c["z1"] + 3))
    return b.union(lock)


def chest_lid():
    c = CHEST
    y0 = SHELF_TOP_Y + c["h"]
    r = (c["z1"] - c["z0"]) / 2
    lid = cyl_x(0, 0, r, c["x0"], c["x1"]).intersect(boxp(c["x0"] - 1, c["x1"] + 1, 0, r + 1, -r - 1, r + 1))
    for x in (c["x0"] + 7, c["x1"] - 7):
        band = cyl_x(0, 0, r + 1.0, x - 2.5, x + 2.5).intersect(boxp(x - 4, x + 4, 0, r + 3, -r - 3, r + 3))
        lid = lid.union(band)
    lid = lid.translate((0, y0, (c["z0"] + c["z1"]) / 2))
    return lid.rotate((0, y0, c["z0"]), (1, y0, c["z0"]), -LID_OPEN_DEG)


# ============================================================ vásárolt / fa elemek
def mast():
    return cyl_y(MAST_X, MAST_Z, MAST_D / 2, MAST_BOTTOM_Y, MAST_TOP_Y)


def yard():
    return cyl_x(YARD_Y, YARD_Z, YARD_D / 2, YARD_X0, YARD_X1)


def flag_rod():
    y_top = flag_parts()[4]
    return cyl_y(MAST_X, MAST_Z, 1.5, MAST_TOP_Y + 0.2, y_top + 1)


def necklace_hook(x):
    zf = YARD_Z + YARD_D / 2
    return cyl_z(x, YARD_Y, 0.9, zf - 5, zf + 8).union(cyl_y(x, zf + 8, 0.9, YARD_Y, YARD_Y + 7))
