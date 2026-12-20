"""
Thousand Sunny ékszertartó – parametrikus alkatrészek (CadQuery).

Minden függvény az alkatrészt ÖSSZESZERELT helyzetben adja vissza
(params.py koordinátarendszere). A build.py fordítja nyomtatási helyzetbe.
"""
import math
import cadquery as cq
from shapely.geometry import Point, box, Polygon
from shapely.ops import unary_union

from params import *

V = cq.Vector


# =========================================================== segédfüggvények
def board_outline(offset=0.0):
    """Felhős kontúr shapely poligonként (mm): változó sugarú "puffok" a szélek mentén."""
    W, H = BOARD_W, BOARD_H
    inner = box(52, 40, W - 52, H - 52).buffer(26)
    radii = [34, 46, 28, 40, 52, 30, 38, 48, 26, 42, 36, 50, 32, 44]
    # kerület mentén haladunk (óramutatóval ellentétesen), a pufok érintik a befoglaló téglalapot
    per = 2 * (W + H)
    blobs, s, i = [], 30.0, 0
    while s < per - 20:
        r = radii[i % len(radii)]
        if s < W:                      x, y, nx, ny = s, 0, 0, 1
        elif s < W + H:                x, y, nx, ny = W, s - W, -1, 0
        elif s < 2 * W + H:            x, y, nx, ny = W - (s - W - H), H, 0, -1
        else:                          x, y, nx, ny = 0, H - (s - 2 * W - H), 1, 0
        x = min(max(x, r), W - r) + nx * r
        y = min(max(y, r), H - r) + ny * r
        blobs.append(Point(x, y).buffer(r, 72))
        s += 0.78 * (r + radii[(i + 1) % len(radii)])
        i += 1
    blobs.append(Point(MAST_X + 18, H - 40).buffer(40, 72))   # a zászló felett
    blobs += [Point(500, 275).buffer(48, 72), Point(500, 380).buffer(48, 72), Point(508, 328).buffer(42, 72)]   # a térkép mögött
    blobs += [Point(510, 80).buffer(42, 72), Point(516, 40).buffer(34, 72)]               # a láda mögött
    blobs.append(Point(48, 300).buffer(46, 72))                 # az elővitorla mögött
    poly = unary_union([inner] + blobs).intersection(box(0, 0, W, H))
    poly = poly.buffer(-5).buffer(5)       # a belső csúcsok legömbölyítése (fűrészelhető)
    if offset:
        poly = poly.buffer(offset)
    return poly


def poly_to_wp(poly, z0, z1):
    pts = list(poly.exterior.coords)[:-1]
    wp = cq.Workplane("XY").workplane(offset=z0).polyline(pts).close().extrude(z1 - z0)
    for hole in poly.interiors:
        h = cq.Workplane("XY").workplane(offset=z0 - 1).polyline(list(hole.coords)[:-1]).close().extrude(z1 - z0 + 2)
        wp = wp.cut(h)
    return wp


def cyl_z(x, y, r, z0, z1):
    return cq.Workplane("XY").workplane(offset=z0).center(x, y).circle(r).extrude(z1 - z0)


def cyl_y(x, z, r, y0, y1):
    """Függőleges (Y irányú) henger."""
    return cq.Workplane("XZ", origin=(0, y1, 0)).center(x, z).circle(r).extrude(y1 - y0)


def cyl_x(y, z, r, x0, x1):
    return cq.Workplane("YZ", origin=(x0, 0, 0)).center(y, z).circle(r).extrude(x1 - x0)


def boxp(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))


def back_pilots(part, pts, depth=SCREW_PILOT_DEPTH, z0=0.0):
    """Csavar-előfuratok hátulról (a hátlapon át csavarozva)."""
    for (x, y) in pts:
        part = part.cut(cyl_z(x, y, SCREW_PILOT_D / 2, z0 - 1, z0 + depth))
    return part


def try_fillet(wp, selector, r):
    for rr in (r, r * 0.7, r * 0.5, r * 0.3):
        try:
            res = wp.edges(selector).fillet(rr)
            if res.val().isValid():
                return res
        except Exception:
            pass
    return wp


# =================================================================== hajótest
def hull_profile_wp(depth=HULL_DEPTH, grow=0.0):
    bottom = [(148, 228), (156, 190), (172, 150), (200, 120), (240, 106), (300, 104),
              (380, 105), (430, 112), (458, 132), (470, 165)]
    stern_deck = [(470, 258), (452, 256), (432, 248), (414, 228), (400, DECK_Y)]
    bow_rise = [(185, DECK_Y), (168, 211), (148, 228)]
    w = (cq.Workplane("XY")
         .moveTo(*bottom[0])
         .spline(bottom[1:], includeCurrent=True)
         .lineTo(*stern_deck[0])
         .spline(stern_deck[1:], includeCurrent=True)
         .lineTo(*bow_rise[0])
         .spline(bow_rise[1:], includeCurrent=True)
         .close())
    return w.extrude(depth)


def hull_full():
    h = hull_profile_wp()
    h = try_fillet(h, ">Z", HULL_FILLET)
    # mellvéd (korlát) a fedélzet elején – teljes mélységű fal, így nyomtatható
    rail = boxp(176, 412, DECK_Y - 2, BULWARK_TOP, 0, BULWARK_DEPTH)
    rail = try_fillet(rail, ">Z", 2.5)
    for x in range(182, 406, 9):
        rail = rail.cut(boxp(x, x + 4.5, DECK_Y + 2.5, BULWARK_TOP - 3, -1, BULWARK_DEPTH + 1))
    h = h.union(rail)
    # díszsáv (festéshez kiemelt csík)
    band = (cq.Workplane("XY").workplane(offset=HULL_DEPTH - 3)
            .moveTo(178, 176).spline([(240, 172), (300, 171), (360, 172), (440, 178)], includeCurrent=True)
            .lineTo(446, 190).spline([(360, 184), (300, 183), (240, 184), (172, 188)], includeCurrent=True)
            .close().extrude(5.0))
    h = h.union(band.intersect(hull_profile_wp(HULL_DEPTH + 3)))
    # kerek ablakok (hajóablak-perem + mélyedés)
    for x in (232, 266, 334, 368, 420):
        y = 142 if x != 420 else 150
        h = h.union(cyl_z(x, y, 8.0, HULL_DEPTH - 6, HULL_DEPTH + 2.0))
        h = h.cut(cyl_z(x, y, 5.2, HULL_DEPTH - 1.0, HULL_DEPTH + 3))
    # nagy "Sunny"-medál a far felé (festhető kör)
    h = h.union(cyl_z(440, 205, 14, HULL_DEPTH - 12, HULL_DEPTH - 1).intersect(hull_profile_wp(HULL_DEPTH)))
    # árboc-fészek a fedélzetben
    h = h.cut(cyl_y(MAST_X, MAST_Z, MAST_D / 2 + FIT, MAST_BOTTOM_Y, DECK_Y + 20))
    return h


def hull_half(which):
    h = hull_full()
    if which == "bow":
        h = h.intersect(boxp(100, HULL_SPLIT_X, 0, 400, -5, 80))
        pilots = [(212, 150), (262, 180)]
    else:
        h = h.intersect(boxp(HULL_SPLIT_X, 520, 0, 400, -5, 80))
        pilots = [(338, 150), (430, 190)]
    # illesztőcsapok a vágási felületen
    for (y, z) in ((140, 12), (185, 12)):
        h = h.cut(cyl_x(y, z, PIN_D / 2, HULL_SPLIT_X - 8, HULL_SPLIT_X + 8))
    return back_pilots(h, pilots)


def stern_cabin():
    x0, x1, y0, y1 = 322, 402, BULWARK_TOP, 252
    c = boxp(x0, x1, y0, y1, 0, 26)
    # boltíves tető
    roof = cyl_z((x0 + x1) / 2, y1 - 40, math.hypot((x1 - x0) / 2, 40) , 0, 26)
    c = c.union(roof.intersect(boxp(x0 - 4, x1 + 4, y1 - 1, y1 + 30, 0, 26)))
    c = try_fillet(c, ">Z", 3)
    for i, x in enumerate((336, 352, 372, 388)):
        c = c.cut(boxp(x - 5, x + 5, 228, 244, 22, 30))
    c = c.cut(boxp(357, 367, y0 - 1, 240, 23, 30))  # ajtó-mélyedés (festéshez)
    return back_pilots(c, [(342, 232), (382, 232)], depth=10)


# ============================================================ árboc szerelvények
def crows_nest():
    yc0, yc1 = CROW_Y0, CROW_Y0 + CROW_CYL_H
    body = cyl_y(MAST_X, MAST_Z, CROW_R, yc0, yc1)
    dome = (cq.Workplane("XY").sphere(CROW_R).translate((MAST_X, yc1, MAST_Z))
            .intersect(boxp(MAST_X - 40, MAST_X + 40, yc1, yc1 + 40, -40, 80)))
    lip = cyl_y(MAST_X, MAST_Z, CROW_R + 2.5, yc1 - 3, yc1)
    base = cyl_y(MAST_X, MAST_Z, CROW_R + 1.5, yc0, yc0 + 3)
    n = body.union(dome).union(lip).union(base)
    # ablaksor
    for a in (-55, -27, 0, 27, 55):
        r = math.radians(a)
        x = MAST_X + math.sin(r) * CROW_R
        z = MAST_Z + math.cos(r) * CROW_R
        w = (cq.Workplane("XY").box(7, 9, 6).rotate((0, 0, 0), (0, 1, 0), a)
             .translate((x, yc0 + 11.5, z)))
        n = n.cut(w)
    # árboc- és zászlórúd-fészek
    n = n.cut(cyl_y(MAST_X, MAST_Z, MAST_D / 2 + FIT, yc0 - 1, MAST_TOP_Y))
    n = n.cut(cyl_y(MAST_X, MAST_Z, 1.6, yc1 + CROW_R - 12, yc1 + CROW_R + 1))
    # hátul lapos (falra ragasztható) felület
    return n.intersect(boxp(MAST_X - 40, MAST_X + 40, yc0 - 1, yc1 + 40, 0, 80))


import functools


@functools.lru_cache(None)
def flag_parts():
    """Szalmakalapos Jolly Roger zászló, AMS többszínű nyomtatáshoz (lapos)."""
    fx0 = MAST_X + 2.0
    w, h, t = 36.0, 20.0, 1.6
    y_top = CROW_Y0 + CROW_CYL_H + CROW_R + 20
    zc = MAST_Z
    plate = boxp(fx0, fx0 + w, y_top - h, y_top, zc - t / 2, zc + t / 2)
    sleeve = cyl_y(MAST_X, zc, 2.6, y_top - h, y_top).cut(cyl_y(MAST_X, zc, 1.65, y_top - h - 1, y_top + 1))
    black = plate.union(sleeve)
    cx, cy = fx0 + w / 2 + 1, y_top - h / 2
    s = 0.55
    white, yellow, red = jolly_roger_2d(cx, cy, s, zc + t / 2 - 0.4, zc + t / 2)
    black = black.cut(white).cut(yellow).cut(red)
    return black, white, yellow, red, (MAST_X, y_top)


def jolly_roger_2d(cx, cy, s, z0, z1):
    """Egyszerűsített szalmakalapos koponya: fehér (koponya+csontok),
    sárga (kalap), piros (kalapszalag). s = méretarány (1.0 ~ 60 mm széles)."""
    def P(x, y):
        return (cx + x * s, cy + y * s)
    def disc(x, y, r):
        return Point(*P(x, y)).buffer(r * s, 48)
    from shapely import affinity
    bones = []
    for ang in (35, -35):
        bar = box(-27 * s, -3.2 * s, 27 * s, 3.2 * s)
        knobs = [Point(e * 27 * s, d * 3.4 * s).buffer(4.2 * s, 32) for e in (-1, 1) for d in (-1, 1)]
        b = unary_union([bar] + knobs)
        b = affinity.rotate(b, ang, origin=(0, 0))
        bones.append(affinity.translate(b, cx, cy - 2 * s))
    skull = unary_union([disc(0, 1, 15), box(*P(-9, -14), *P(9, -4))])
    eyes = unary_union([disc(-6, 0, 4.2), disc(6, 0, 4.2), Point(*P(0, -6)).buffer(1.8 * s, 24)])
    teeth = unary_union([box(*P(x - 0.6, -14), *P(x + 0.6, -8)) for x in (-5, -1.7, 1.7, 5)])
    white = unary_union(bones + [skull]).difference(eyes).difference(teeth)
    hat_brim = affinity.scale(Point(*P(0, 11)).buffer(1, 64), 25 * s, 4.5 * s)
    hat_crown = affinity.scale(Point(*P(0, 14)).buffer(1, 64), 13 * s, 8.5 * s).intersection(box(*P(-20, 11), *P(20, 30)))
    hat = unary_union([hat_brim, hat_crown])
    band = hat_crown.intersection(box(*P(-20, 12.2), *P(20, 15.8)))
    yellow = hat.difference(band)
    white = white.difference(hat)
    def to_wp(g):
        geoms = getattr(g, "geoms", [g])
        out = None
        for gg in geoms:
            if gg.area < 0.05:
                continue
            p = poly_to_wp(gg, z0, z1)
            out = p if out is None else out.union(p)
        return out
    return to_wp(white), to_wp(yellow), to_wp(band)


def jolly_roger_shapes(cx, cy, s):
    """Ugyanaz 2D-ben (shapely) – a sablonhoz / látványtervhez."""
    from shapely import affinity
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
    white = unary_union(bones + [skull]).difference(hat)
    return dict(white=white, black=unary_union([eyes, teeth]).intersection(white.buffer(0.01).convex_hull), hat=hat.difference(band), band=band)


def mast_saddle():
    x, y = MAST_X, MAST_SADDLE_Y
    b = boxp(x - 13, x + 13, y - 9, y + 9, 0, MAST_Z + 3)
    b = b.cut(cyl_y(x, MAST_Z, MAST_D / 2 + FIT, y - 20, y + 20))
    b = try_fillet(b, "|Y", 1.5)
    return back_pilots(b, [(x - 8.5, y), (x + 8.5, y)], depth=8)


def parrel_base():
    """Árboc + nyaklánc-rúd kereszteződése (a rúd itt fekszik be)."""
    x, y = MAST_X, YARD_Y
    b = boxp(x - 16, x + 16, y - 14, y + 14, 0, YARD_Z)
    b = b.cut(cyl_y(x, MAST_Z, MAST_D / 2 + FIT, y - 30, y + 30))
    b = b.cut(cyl_x(y, YARD_Z, YARD_D / 2 + FIT, x - 30, x + 30))
    b = try_fillet(b, "|Z", 3)
    return back_pilots(b, [(x - 11.5, y - 9), (x + 11.5, y + 9)], depth=10)


def parrel_cap():
    """Elülső sapka kötél-X díszítéssel – a rúd behelyezése után ragasztandó."""
    x, y = MAST_X, YARD_Y
    z0, z1 = YARD_Z, YARD_Z + YARD_D / 2 + 4
    c = boxp(x - 13, x + 13, y - 9, y + 9, z0, z1)
    c = c.cut(cyl_x(y, YARD_Z, YARD_D / 2 + FIT, x - 30, x + 30))
    c = try_fillet(c, ">Z", 2)
    for ang in (40, -40):
        rope = (cq.Workplane("XY").box(30, 3.2, 2.2).edges("|X").fillet(1.0)
                .rotate((0, 0, 0), (0, 0, 1), ang).translate((x, y, z1 + 0.6)))
        c = c.union(rope.intersect(boxp(x - 13, x + 13, y - 9, y + 9, z1 - 1, z1 + 3)))
    return c


def yard_end_block(x):
    y = YARD_Y
    b = boxp(x - 9, x + 9, y - 16, y + 12, 0, YARD_Z + 2)
    b = b.union(cyl_z(x, y - 16, 9, 0, YARD_Z + 2))           # csiga-blokk alak
    b = b.cut(cyl_x(y, YARD_Z, YARD_D / 2 + FIT, x - 20, x + 20))
    b = b.cut(cyl_z(x, y - 16, 3.5, YARD_Z - 2, YARD_Z + 3))   # "csigakerék" mélyedés
    b = try_fillet(b, ">Z", 2)
    return back_pilots(b, [(x, y - 16), (x, y + 6)], depth=10)


# ================================================================ nagyvitorla
def sail_front_z(u, v):
    """u, v: 0..1 – a vitorla domborulata."""
    return SAIL_BACK_Z + SAIL_EDGE_T + SAIL_BILLOW * math.sin(math.pi * u) * (0.55 + 0.45 * math.sin(math.pi * min(1, v * 1.15)))


def main_sail():
    ys = [SAIL_Y0 - 8 + i * (SAIL_Y1 - SAIL_Y0 + 16) / 6 for i in range(7)]
    wires = []
    for y in ys:
        v = min(1.0, max(0.0, (y - SAIL_Y0) / (SAIL_Y1 - SAIL_Y0)))
        n = 14
        front = [V(SAIL_X0 - 6 + (SAIL_X1 - SAIL_X0 + 12) * i / n, y,
                   sail_front_z(min(1, max(0, i / n)), v)) for i in range(n + 1)]
        e_front = cq.Edge.makeSpline(front)
        p_end = front[-1]
        p_start = front[0]
        e1 = cq.Edge.makeLine(p_end, V(p_end.x, y, SAIL_BACK_Z))
        e2 = cq.Edge.makeLine(V(p_end.x, y, SAIL_BACK_Z), V(p_start.x, y, SAIL_BACK_Z))
        e3 = cq.Edge.makeLine(V(p_start.x, y, SAIL_BACK_Z), p_start)
        wires.append(cq.Wire.assembleEdges([e_front, e1, e2, e3]))
    body = cq.Workplane("XY").add(cq.Solid.makeLoft(wires, False))
    # vitorla körvonal: egyenes felső él (a rúd alatt), ívelt alsó él
    outline = (cq.Workplane("XY").workplane(offset=SAIL_BACK_Z - 1)
               .moveTo(SAIL_X0, SAIL_Y1)
               .lineTo(SAIL_X1, SAIL_Y1)
               .spline([(SAIL_X1 + 4, (SAIL_Y0 + SAIL_Y1) / 2), (SAIL_X1 + 2, SAIL_Y0)], includeCurrent=True)
               .spline([((SAIL_X0 + SAIL_X1) / 2, SAIL_Y0 + 10), (SAIL_X0 - 2, SAIL_Y0)], includeCurrent=True)
               .spline([(SAIL_X0 - 4, (SAIL_Y0 + SAIL_Y1) / 2), (SAIL_X0, SAIL_Y1)], includeCurrent=True)
               .close().extrude(40))
    s = body.intersect(outline)
    # rejtett tartócsapok: Ø6 bükk pálca, a vitorla hátába 6 mm mélyen ragasztva,
    # a hátlapba 5 mm mély Ø6 furatba
    for (x, y) in SAIL_POSTS:
        s = s.cut(cyl_z(x, y, 3.0 + 0.1, SAIL_BACK_Z - 1, SAIL_BACK_Z + 6))
    return s


def sail_post(x, y):
    return cyl_z(x, y, 3.0, -5.0, SAIL_BACK_Z + 6)


# ==================================================================== oroszlán
def petal(r0, r1, w, ang_deg, z0, z1):
    cx, cy = LION_C
    pts = [(r0, -w / 2), (r0 + (r1 - r0) * 0.55, -w * 0.42), (r1, 0), (r0 + (r1 - r0) * 0.55, w * 0.42), (r0, w / 2)]
    p = (cq.Workplane("XY").workplane(offset=z0).moveTo(*pts[0])
         .spline(pts[1:3], includeCurrent=True).spline(pts[3:], includeCurrent=True).close()
         .extrude(z1 - z0))
    p = try_fillet(p, ">Z", min(2.0, (z1 - z0) * 0.4))
    return p.rotate((0, 0, 0), (0, 0, 1), ang_deg).translate((cx, cy, 0))


def lion_neck():
    cx, cy = LION_C
    n = cyl_z(cx, cy, LION_NECK_R, 0, LION_NECK_Z1)
    n = try_fillet(n, ">Z", 2)
    return back_pilots(n, [(cx - 10, cy), (cx + 10, cy)], depth=15)


def lion_mane(layer):
    cx, cy = LION_C
    if layer == "rear":
        z0, z1, r0, r1, w, off = LION_NECK_Z1, LION_NECK_Z1 + LION_MANE_T, 26, 66, 27, 0
    else:
        z0, z1, r0, r1, w, off = LION_NECK_Z1 + LION_MANE_T, LION_NECK_Z1 + 2 * LION_MANE_T, 26, 55, 24, 15
    m = cyl_z(cx, cy, 36, z0, z1)
    for i in range(12):
        m = m.union(petal(r0, r1, w, off + i * 30, z0, z1))
    return m


def lion_face():
    cx, cy = LION_C
    z0 = LION_NECK_Z1 + 2 * LION_MANE_T
    a, h = LION_FACE_R, 18.0
    R = (a * a + h * h) / (2 * h)
    dome = (cq.Workplane("XY").sphere(R).translate((cx, cy, z0 + 3 + h - R))
            .intersect(cyl_z(cx, cy, a, z0 + 3, z0 + 3 + h + 1)))
    f = cyl_z(cx, cy, a, z0, z0 + 3).union(dome)
    def sph(x, y, z, r):
        return cq.Workplane("XY").sphere(r).translate((cx + x, cy + y, z0 + z))
    # fülek
    for sx in (-1, 1):
        f = f.union(sph(sx * 24, 24, 7, 9).intersect(boxp(cx - 60, cx + 60, cy - 60, cy + 60, z0, z0 + 40)))
    # pofa + orr
    f = f.union(sph(-8, -9, 17, 11)).union(sph(8, -9, 17, 11))
    f = f.union(sph(0, -2, 26, 5.5))
    # szem-mélyedések (festéshez)
    for sx in (-1, 1):
        f = f.cut(sph(sx * 12, 7, 22.5, 5.2))
    return f.intersect(boxp(cx - 60, cx + 60, cy - 60, cy + 60, z0, z0 + 60))


# ======================================================== fülbevaló-felületek
def earring_holes(x0, x1, y0, y1, margin=11.0):
    """Párokba rendezett furatok, soronként eltolva (sakktábla-jelleg)."""
    pts = []
    usable_w = (x1 - x0) - 2 * margin
    n_pairs = int((usable_w - EAR_PAIR_GAP) // EAR_PAIR_PITCH) + 1
    span = (n_pairs - 1) * EAR_PAIR_PITCH + EAR_PAIR_GAP
    xs = x0 + ((x1 - x0) - span) / 2
    n_rows = int(((y1 - y0) - 2 * margin) // EAR_ROW_PITCH) + 1
    ys = y1 - margin - 2
    for r in range(n_rows):
        y = ys - r * EAR_ROW_PITCH
        for p in range(n_pairs):
            xa = xs + p * EAR_PAIR_PITCH
            pts.append((xa, y))
            pts.append((xa + EAR_PAIR_GAP, y))
    return pts


def earring_panel(kind):
    d = JIB if kind == "jib" else SCROLL
    x0, x1, y0, y1 = d["x0"], d["x1"], d["y0"], d["y1"]
    zf = PANEL_STANDOFF + PANEL_T
    def prof(z):
        wp = cq.Workplane("XY").workplane(offset=z)
        if kind == "jib":
            return (wp.moveTo(x0 + 4, y1).lineTo(x1 - 2, y1)
                    .spline([(x1 + 3, (y0 + y1) / 2 + 10), (x1 - 6, y0)], includeCurrent=True)
                    .spline([((x0 + x1) / 2 + 6, y0 + 9), (x0, y0 + 4)], includeCurrent=True)
                    .spline([(x0 - 2, (y0 + y1) / 2), (x0 + 4, y1)], includeCurrent=True)
                    .close())
        return (wp.moveTo(x0, y1).lineTo(x1, y1)
                .spline([(x1 - 3, (y0 + y1) / 2 + 30), (x1 + 2, (y0 + y1) / 2 - 30), (x1, y0)], includeCurrent=True)
                .lineTo(x0, y0)
                .spline([(x0 + 2, (y0 + y1) / 2 - 30), (x0 - 3, (y0 + y1) / 2 + 30), (x0, y1)], includeCurrent=True)
                .close())
    p = prof(PANEL_STANDOFF).extrude(PANEL_T)
    # hátsó merevítő perem: a látható előlap sík marad -> textúrázott PEI lapra fordítva nyomtatható
    outer = prof(PANEL_STANDOFF).extrude(-2.5)
    inner = prof(PANEL_STANDOFF).offset2D(-4.0).extrude(-3.0)
    p = p.union(outer.cut(inner))
    # furatok
    for (x, y) in earring_holes(x0, x1, y0, y1):
        p = p.cut(cyl_z(x, y, EAR_HOLE_D / 2, PANEL_STANDOFF - 5, zf + 1))
    # távtartó lábak (hátlaphoz), csavar-előfurattal
    if kind == "jib":
        legs = [(x0 + 12, y1 - 10), (x1 - 14, y1 - 10), (x0 + 14, y0 + 16), (x1 - 18, y0 + 14)]
    else:
        legs = [(x0 + 10, y1 - 10), (x1 - 10, y1 - 10), (x0 + 10, y0 + 10), (x1 - 10, y0 + 10)]
    hp = earring_holes(x0, x1, y0, y1)
    for (lx, ly) in legs:
        # a láb ne takarjon furatot
        p = p.union(cyl_z(lx, ly, 5.0, 0, PANEL_STANDOFF))
    p = back_pilots(p, legs, depth=PANEL_STANDOFF - 1)
    for (x, y) in hp:
        p = p.cut(cyl_z(x, y, EAR_HOLE_D / 2, PANEL_STANDOFF - 5, zf + 1))
    return p, legs


def spar(x0, x1, y, z, d):
    """Vízszintes rúd (elővitorla-rúd / térkép-tekercs), egyik oldalán 0,8 mm-es
    lapolással, hogy oldalt fektetve tapadjon a tálcán."""
    r = cyl_x(y, z, d / 2, x0, x1)
    r = try_fillet(r, "%CIRCLE", d * 0.2)
    return r


def jib_spar():
    d = JIB
    return spar(d["x0"] - 6, d["x1"] + 6, d["y1"] + 5, PANEL_STANDOFF + PANEL_T - 1, 10)


def scroll_roll(where):
    d = SCROLL
    y = d["y1"] + 6.5 if where == "top" else d["y0"] - 6.5
    return spar(d["x0"] - 3, d["x1"] + 3, y, PANEL_STANDOFF + PANEL_T - 1, 12)


# ==================================================================== hullámok
_WAVE_CACHE = {}


def _peaky(x, per, ph):
    import numpy as np
    return ((1 + np.cos(2 * np.pi * (x / per + ph))) / 2) ** 2.5


def wave_band_full():
    """Három egymásra rétegzett, csúcsos ("Hokusai") hullámréteg + habfodrok."""
    if 'w' in _WAVE_CACHE:
        return _WAVE_CACHE['w']
    import numpy as np
    outline = board_outline(-3)
    hull2d = hull_shadow().buffer(0.6)
    xs = np.linspace(0, BOARD_W, 420)
    #        z0,  z1, alap, amplitúdó, periódus, fázis
    specs = [(0.0, 4.0, 112, 18, 92, 0.00),
             (4.0, 8.0, 92, 16, 74, 0.35),
             (8.0, 12.0, 70, 13, 61, 0.70)]
    out = None
    for (z0, z1, base, amp, per, ph) in specs:
        crest = lambda x: base + amp * _peaky(x, per, ph)
        top = [(x, crest(x)) for x in xs]
        poly = Polygon([(0, WAVE_Y0)] + top + [(BOARD_W, WAVE_Y0)]).intersection(outline).difference(hull2d)
        for g in getattr(poly, "geoms", [poly]):
            if g.area < 20:
                continue
            w = try_fillet(poly_to_wp(g, z0, z1), ">Z", 1.2)
            out = w if out is None else out.union(w)
        # hab: kunkorodó fodor minden hullámhegyen + vékony habcsík a gerincen
        k0 = math.ceil(-ph)
        for k in range(k0, k0 + int(BOARD_W / per) + 2):
            px = (k - ph) * per
            if px < 10 or px > BOARD_W - 10:
                continue
            cy = crest(px) - 8.5
            ring = Point(px + 3, cy).buffer(8.5, 48).difference(Point(px + 4.2, cy - 0.8).buffer(4.6, 48))
            ring = ring.difference(Polygon([(px + 3, cy), (px + 3, cy - 12), (px - 9, cy - 12)]))
            lip = Polygon([(x, crest(x) - 2.4) for x in np.linspace(px - per * 0.33, px, 40)] +
                          [(x, crest(x) + 0.01) for x in np.linspace(px, px - per * 0.33, 40)]).buffer(0.01)
            foam = unary_union([ring, lip]).intersection(outline).difference(hull2d)
            for g in getattr(foam, "geoms", [foam]):
                if g.area > 4:
                    out = out.union(poly_to_wp(g, z1, z1 + 2.2))
    _WAVE_CACHE['w'] = out
    return out


def hull_shadow():
    """A hajótest XY-vetülete shapely poligonként (a hullámsávba vágott zseb)."""
    import numpy as np
    solid = hull_profile_wp().val()
    sec = cq.Workplane("XY").add(solid).section(1.0)
    pts = []
    w = sec.val().outerWire() if hasattr(sec.val(), "outerWire") else sec.wires().val()
    for e in w.Edges():
        for t in np.linspace(0, 1, 30):
            p = e.positionAt(t)
            pts.append((p.x, p.y))
    return Polygon(pts).buffer(0)


def wave_tile(i):
    full = wave_band_full()
    x0, x1 = WAVE_SPLITS[i], WAVE_SPLITS[i + 1]
    t = full.intersect(boxp(x0, x1, 0, 300, -1, 40))
    cx = (x0 + x1) / 2
    return back_pilots(t, [(cx, WAVE_Y0 + 14)], depth=4.0)


# ================================================================ polc tárgyai
def ring_cone(x):
    z = RING_CONE_Z
    y0 = SHELF_TOP_Y
    base = cyl_y(x, z, 15, y0, y0 + 4)
    base = try_fillet(base, ">Y", 1.5)
    cone = (cq.Workplane("XZ", origin=(0, y0 + 4, 0)).center(x, z).circle(11)
            .workplane(offset=-46).circle(3.2).loft())
    tip = cq.Workplane("XY").sphere(3.2).translate((x, y0 + 50, z))
    c = base.union(cone).union(tip)
    c = c.cut(cyl_y(x, z, 12, y0 - 1, y0 + 1.0))  # filc-alátét fészek
    return c


def tray():
    t = TRAY
    y0 = SHELF_TOP_Y
    w = cq.Workplane("XZ", origin=(0, y0, 0)).center((t["x0"] + t["x1"]) / 2, (t["z0"] + t["z1"]) / 2)
    outer = w.rect(t["x1"] - t["x0"], t["z1"] - t["z0"]).extrude(-t["h"]).edges("|Y").fillet(9)
    inner = (cq.Workplane("XZ", origin=(0, y0 + 2.2, 0)).center((t["x0"] + t["x1"]) / 2, (t["z0"] + t["z1"]) / 2)
             .rect(t["x1"] - t["x0"] - 5, t["z1"] - t["z0"] - 5).extrude(-t["h"]).edges("|Y").fillet(7.5))
    tr = outer.cut(inner)
    tr = try_fillet(tr, ">Y", 1.0)
    return tr


def chest_body():
    c = CHEST
    y0 = SHELF_TOP_Y
    xm = (c["x0"] + c["x1"]) / 2
    b = boxp(c["x0"], c["x1"], y0, y0 + c["h"], c["z0"], c["z1"])
    b = b.cut(boxp(c["x0"] + 3, c["x1"] - 3, y0 + 3, y0 + c["h"] + 1, c["z0"] + 3, c["z1"] - 3))
    # vasalások (festéshez kiemelt pántok)
    for x in (c["x0"] + 8, c["x1"] - 8):
        b = b.union(boxp(x - 3, x + 3, y0, y0 + c["h"], c["z1"], c["z1"] + 1.2))
    b = b.union(boxp(c["x0"], c["x1"], y0 + c["h"] - 5, y0 + c["h"], c["z1"], c["z1"] + 1.2))
    # zárlemez kulcslyukkal
    lock = boxp(xm - 6, xm + 6, y0 + c["h"] - 16, y0 + c["h"] - 2, c["z1"], c["z1"] + 2.2)
    lock = lock.cut(cyl_z(xm, y0 + c["h"] - 8, 1.6, c["z1"], c["z1"] + 3)).cut(
        boxp(xm - 0.8, xm + 0.8, y0 + c["h"] - 13, y0 + c["h"] - 8, c["z1"], c["z1"] + 3))
    return b.union(lock)


def chest_lid():
    """Hordótetős fedél, nyitott (kb. 105°) helyzetben a hátsó él mentén."""
    c = CHEST
    y0 = SHELF_TOP_Y + c["h"]
    d = c["z1"] - c["z0"]
    r = d / 2
    # tömör fedél: alátámasztás nélkül nyomtatható (lapos oldalával lefelé)
    lid = cyl_x(0, 0, r, c["x0"], c["x1"]).intersect(boxp(c["x0"] - 1, c["x1"] + 1, 0, r + 1, -r - 1, r + 1))
    for x in (c["x0"] + 8, c["x1"] - 8):
        band = cyl_x(0, 0, r + 1.2, x - 3, x + 3).cut(cyl_x(0, 0, r - 0.1, x - 4, x + 4)).intersect(
            boxp(x - 4, x + 4, 0, r + 3, -r - 3, r + 3))
        lid = lid.union(band)
    # zárt helyzet: középpont (y0, zm). Forgatás a hátsó él körül.
    zm = (c["z0"] + c["z1"]) / 2
    lid = lid.translate((0, y0, zm))
    return lid.rotate((0, y0, c["z0"]), (1, y0, c["z0"]), -LID_OPEN_DEG)


# ============================================================ fa / vásárolt elemek
def board():
    return poly_to_wp(board_outline(), -BOARD_T, 0)


def shelf():
    s = boxp(SHELF_X0, SHELF_X1, SHELF_TOP_Y - SHELF_T, SHELF_TOP_Y, 0, SHELF_DEPTH)
    s = s.edges("|Y and >Z").fillet(28)
    s = try_fillet(s, ">Y", 4)
    return s


def mast():
    return cyl_y(MAST_X, MAST_Z, MAST_D / 2, MAST_BOTTOM_Y, MAST_TOP_Y)


def yard():
    return cyl_x(YARD_Y, YARD_Z, YARD_D / 2, YARD_X0, YARD_X1)


def flag_rod():
    _, _, _, _, (x, ytop) = flag_parts()
    return cyl_y(x, MAST_Z, 1.5, CROW_Y0 + CROW_CYL_H + CROW_R - 12, ytop + 1)


def necklace_hook(x):
    """Ø~1,6 mm sárgaréz csavaros kampó (vásárolt), csak a látványhoz."""
    zf = YARD_Z + YARD_D / 2
    shank = cyl_z(x, YARD_Y, 0.9, zf - 6, zf + 9)
    up = cyl_y(x, zf + 9, 0.9, YARD_Y, YARD_Y + 8)
    return shank.union(up)
