"""1:1 sablonok a falapos változathoz (nyomtatás: TÉNYLEGES MÉRET / 100%!):
  sablon_falap_1to1.pdf     – 450×300 falap: kontúr, alkatrész-helyek, csavarfuratok, festési vázlat (A4-re csempézve)
  sablon_vitorla_stencil.pdf – szalmakalapos Jolly Roger a (kicsinyített) nagyvitorlához
Előtte: python build_fa.py (az out/step/*.step és out/screws.json kell hozzá)."""
import os, sys, json, glob
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import cadquery as cq
from shapely.geometry import box
import params_fa as P
import fa, merry as M
from matplotlib.backends.backend_pdf import PdfPages
from shapely.geometry import Polygon
from shapely.ops import unary_union

A4 = (210, 297)
MARGIN = 10


def shadow(shape, tol=0.8):
    vs, ts = shape.tessellate(tol, 0.5)
    tris = []
    for t in ts:
        p = Polygon([(vs[i].x, vs[i].y) for i in t])
        if p.area > 1e-3:
            tris.append(p.buffer(0.05))
    return unary_union(tris).buffer(0)


def draw_poly(ax, g, **kw):
    for gg in getattr(g, "geoms", [g]):
        x, y = gg.exterior.xy
        ax.plot(x, y, **kw)


def tiled(pdf_path, draw, x0, y0, x1, y1, title):
    pw, ph = A4[0] - 2 * MARGIN, A4[1] - 2 * MARGIN
    ov = 10  # átfedés a ragasztáshoz
    nx = int((x1 - x0 - ov) // (pw - ov)) + 1
    ny = int((y1 - y0 - ov) // (ph - ov)) + 1
    with PdfPages(pdf_path) as pdf:
        for j in range(ny):
            for i in range(nx):
                fig = plt.figure(figsize=(A4[0] / 25.4, A4[1] / 25.4))
                ax = fig.add_axes([MARGIN / A4[0], MARGIN / A4[1], pw / A4[0], ph / A4[1]])
                vx0 = x0 + i * (pw - ov); vy0 = y1 - (j + 1) * ph + j * ov
                ax.set_xlim(vx0, vx0 + pw); ax.set_ylim(vy0, vy0 + ph)
                ax.set_aspect("equal"); ax.axis("off")
                draw(ax)
                # 100 mm-es ellenőrző vonalzó
                ax.plot([vx0 + 5, vx0 + 105], [vy0 + 4, vy0 + 4], color="k", lw=1.2)
                for k in range(0, 101, 10):
                    ax.plot([vx0 + 5 + k, vx0 + 5 + k], [vy0 + 4, vy0 + (7 if k % 50 == 0 else 5.5)], color="k", lw=0.6)
                ax.text(vx0 + 108, vy0 + 3, "100 mm – mérd le!", fontsize=6)
                fig.text(0.5, 0.985, f"{title} – lap {j+1}/{ny} sor, {i+1}/{nx} oszlop  (átfedés {ov} mm)", ha="center", va="top", fontsize=7)
                pdf.savefig(fig); plt.close(fig)
    print(pdf_path, nx * ny, "lap")



OUT = os.path.join(HERE, "out")
NAMES = {"M01": "hajótest", "M02": "hajótest", "M11": "kos", "M12": "", "M15": "fülbevaló-vitorla", "M16": "térkép",
         "M22": "polc", "M23": "polc", "M05": "", "M06": "", "M35": "", "M36": ""}


def falap():
    outline = box(0, 0, P.BOARD_W, P.BOARD_H).buffer(0)
    from shapely.geometry import Polygon
    r = P.BOARD_R
    outline = box(r, r, P.BOARD_W - r, P.BOARD_H - r).buffer(r, 32)
    items = []
    for f in sorted(glob.glob(f"{OUT}/step/*.step")):
        pid = os.path.basename(f)[:-5]
        s = cq.importers.importStep(f).val()
        items.append((pid, shadow(s, 1.0)))
    js = json.load(open(f"{OUT}/screws.json"))
    pts = [(pid, x, y, scr) for pid, v in js["points"].items() for (x, y, scr) in v]
    posts = js["posts"]
    n_s = sum(1 for p in pts if p[3])

    def draw(ax):
        draw_poly(ax, outline, color="k", lw=1.4)
        ax.plot([0, P.BOARD_W], [122, 122], color="#888", lw=0.5, ls=":")
        ax.text(4, 124, "horizont (ég / tenger határa – festés)", fontsize=5, color="#666")
        for pid, g in items:
            draw_poly(ax, g, color="#1f5fae", lw=0.45, ls="--")
            c = g.representative_point()
            ax.text(c.x, c.y, pid, fontsize=5.5, color="#1f5fae", ha="center", va="center", alpha=0.7)
        for (pid, x, y, scr) in pts:
            if scr:
                ax.add_patch(plt.Circle((x, y), 2.5, fill=False, color="#c00", lw=0.9))
                ax.plot(x, y, "+", color="#c00", ms=9, mew=0.9)
            else:
                ax.add_patch(plt.Circle((x, y), 2.5, fill=False, color="#06c", lw=0.9))
                ax.plot(x, y, ".", color="#06c", ms=2)
            ax.text(x + 3.2, y + 2.6, pid, fontsize=5, color="#c00" if scr else "#06c", fontweight="bold")
        for (x, y) in posts:
            ax.add_patch(plt.Circle((x, y), 2.0, fill=False, color="#90c", lw=0.9))
            ax.text(x + 3, y + 2.5, "pálca", fontsize=5, color="#90c")
        ax.text(20, 296, "GOING MERRY – FALAP 400×300 (1:1, ELÖLNÉZET)\n"
                f"PIROS ⊕ ({n_s} db) = csavar + hüvely: Ø3,5 ÁTMENŐ furat, elölről Ø5 × 3 mm mély fészek, hátul süllyesztve\n"
                f"KÉK ○ ({len(pts) - n_s} db) = csak hüvely: Ø5 × 3 mm mély fészek elölről (NEM megy át!)\n"
                "LILA ○ (2 db) = vitorlatartó pálca: Ø4 × 3 mm mély · a címke = melyik alkatrész ül rajta\n"
                "Fúrószárra ragassz szigetelőszalag-zászlót 3 mm-nél – ez a mélységütköző.",
                fontsize=5.5, va="top")
    tiled(os.path.join(HERE, "sablon_falap_1to1.pdf"), draw, 0, 0, P.BOARD_W, P.BOARD_H, "Going Merry – falap sablon")
    return f"{len(pts)} pont, {n_s} csavar"


def stencil():
    out = os.path.join(HERE, "sablon_vitorla_stencil.pdf")
    s, tx, ty = fa.ship_transform()
    fig = plt.figure(figsize=(210 / 25.4, 297 / 25.4))
    ax = fig.add_axes([10 / 210, 10 / 297, 190 / 210, 277 / 297])
    cx, cy = (M.SAIL_X0 + M.SAIL_X1) / 2, (M.SAIL_Y0 + M.SAIL_Y1) / 2 + 1
    T = lambda xs, ys: ([x * s for x in xs], [y * s for y in ys])
    ax.set_xlim(cx * s - 95, cx * s + 95); ax.set_ylim(cy * s - 180, cy * s + 97); ax.set_aspect("equal"); ax.axis("off")
    ax.plot(*T(*box(M.SAIL_X0, M.SAIL_Y0, M.SAIL_X1, M.SAIL_Y1).exterior.xy), color="#999", ls="--", lw=0.6)
    for k, c in (("white", "k"), ("yellow", "#b8860b"), ("red", "#c00")):
        g = M.jolly_roger(cx, cy, 0.97)[k]
        for gg in getattr(g, "geoms", [g]):
            if gg.area < 0.3:
                continue
            ax.plot(*T(*gg.exterior.xy), color=c, lw=0.7)
            for h in gg.interiors:
                ax.plot(*T(*h.xy), color=c, lw=0.7)
    x0, y0 = cx * s - 80, cy * s - 150
    ax.plot([x0, x0 + 100], [y0, y0], "k", lw=1.2)
    for k in range(0, 101, 10):
        ax.plot([x0 + k, x0 + k], [y0, y0 + (5 if k % 50 == 0 else 3)], "k", lw=0.6)
    ax.text(x0, y0 - 10, "100 mm – mérd le! (nyomtatás: tényleges méret / 100%)", fontsize=7)
    ax.text(cx * s - 90, cy * s + 90, "Going Merry (falapos) – nagyvitorla Jolly Roger stencil (1:1). Szürke szaggatott: a vitorla befoglalója.", fontsize=7)
    fig.savefig(out); print(out)


if __name__ == "__main__":
    print("csavarok:", falap())
    stencil()
