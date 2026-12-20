"""1:1 méretarányú, A4-re csempézett PDF sablonok:
  ../docs/sablon_hatlap_1to1.pdf  – hátlap-kontúr (dekopír/szúrófűrész), alkatrész-helyek, furatok
  ../docs/sablon_vitorla_stencil.pdf – Jolly Roger stencil a nagyvitorlához (1:1)
Nyomtatás: "Tényleges méret / 100%", NEM "oldalhoz igazítás"! Ellenőrizd a 100 mm-es vonalzót."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from shapely.geometry import Polygon
from shapely.ops import unary_union
import sunny as S, build as B
from params import *

DOCS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs")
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


def board_template():
    outline = S.board_outline()
    items = []
    for pid, name, fn, qty, col, mode, mat, note in B.PARTS:
        if pid in ("P05b", "P05c", "P05d"):
            continue
        items.append((pid, shadow(fn().val())))
    for pid, name, fn, col in B.EXTRA:
        if pid in ("W02", "W03", "W04"):
            items.append((pid, shadow(fn().val())))
    # hátulról csavarozandó pontok (a hátlapon átfúrva Ø4, hátul süllyesztve)
    screw_pts = []
    screw_pts += [(212, 150), (262, 180), (338, 150), (430, 190)]                # hajótest
    screw_pts += [(342, 232), (382, 232)]                                        # kabin
    screw_pts += [(MAST_X - 8.5, MAST_SADDLE_Y), (MAST_X + 8.5, MAST_SADDLE_Y)]  # nyereg
    screw_pts += [(MAST_X - 11.5, YARD_Y - 9), (MAST_X + 11.5, YARD_Y + 9)]      # kereszt
    for x in YARD_END_BLOCK_X:
        screw_pts += [(x, YARD_Y - 16), (x, YARD_Y + 6)]
    screw_pts += [(LION_C[0] - 10, LION_C[1]), (LION_C[0] + 10, LION_C[1])]
    screw_pts += S.earring_panel("jib")[1] + S.earring_panel("scroll")[1]
    screw_pts += [((WAVE_SPLITS[i] + WAVE_SPLITS[i + 1]) / 2, WAVE_Y0 + 14) for i in range(3)]
    shelf_screws = [(SHELF_X0 + 40, SHELF_TOP_Y - SHELF_T / 2), ((SHELF_X0 + SHELF_X1) / 2, SHELF_TOP_Y - SHELF_T / 2), (SHELF_X1 - 40, SHELF_TOP_Y - SHELF_T / 2)]

    def draw(ax):
        draw_poly(ax, outline, color="k", lw=1.4)
        for pid, g in items:
            draw_poly(ax, g, color="#1f5fae", lw=0.5, ls="--")
            c = g.representative_point()
            ax.text(c.x, c.y, pid, fontsize=6, color="#1f5fae", ha="center", va="center")
        for (x, y) in screw_pts:
            ax.plot(x, y, "+", color="#c00", ms=7, mew=0.8)
            ax.add_patch(plt.Circle((x, y), 2.0, fill=False, color="#c00", lw=0.6))
        for (x, y) in shelf_screws:
            ax.plot(x, y, "x", color="#080", ms=7, mew=1)
        for (x, y) in SAIL_POSTS:
            ax.add_patch(plt.Circle((x, y), 3.0, fill=False, color="#a0f", lw=0.9))
            ax.text(x + 4, y + 4, "Ø6 vak, 5 mély", fontsize=5, color="#a0f")
        for x in NECKLACE_HOOKS_X:
            ax.plot([x, x], [YARD_Y + 10, YARD_Y + 18], color="#b80", lw=0.8)
        ax.plot([0, BOARD_W], [140, 140], color="#888", lw=0.4, ls=":")
        ax.text(5, 142, "horizont (festés)", fontsize=5, color="#666")
        ax.text(20, 435, "HÁTLAP – ELÖLNÉZET (1:1)\nfekete: vágási kontúr  ·  kék szaggatott: alkatrész-helyek\n"
                "piros +: Ø4 átmenő furat, hátul süllyesztve (3,5×… csavar az alkatrész előfuratába)\n"
                "zöld x: polc-csavar (4×40) · lila: vitorlatartó pálca Ø6 · narancs: nyakláncakasztó helye a rúdon",
                fontsize=5.5, va="top")
    tiled(os.path.join(DOCS, "sablon_hatlap_1to1.pdf"), draw, 0, 0, BOARD_W, BOARD_H, "Thousand Sunny – hátlap sablon")


def sail_stencil():
    cx, cy = 0, 0
    sh = S.jolly_roger_shapes(cx, cy, 1.6)
    from shapely.geometry import box
    sail = box(SAIL_X0, SAIL_Y0, SAIL_X1, SAIL_Y1)
    off = ((SAIL_X0 + SAIL_X1) / 2, (SAIL_Y0 + SAIL_Y1) / 2 + 2)
    from shapely import affinity
    def T(g):
        return affinity.translate(g, *off)

    def draw(ax):
        draw_poly(ax, sail, color="#999", lw=0.6, ls="--")
        for k, c in (("white", "#000"), ("hat", "#b8860b"), ("band", "#c00"), ("black", "#000")):
            g = T(sh[k])
            for gg in getattr(g, "geoms", [g]):
                if gg.area < 0.5:
                    continue
                x, y = gg.exterior.xy
                ax.fill(x, y, facecolor="none", edgecolor=c, lw=0.8)
                for h in gg.interiors:
                    hx, hy = h.xy
                    ax.plot(hx, hy, color=c, lw=0.8)
        ax.text(SAIL_X0, SAIL_Y1 + 6, "Nagyvitorla Jolly Roger – 1:1 körvonal. Szürke: vitorla befoglalója.\n"
                "Átrajzolás: grafitos hátoldal / indigó, vagy vágd ki vinil-maszkfóliából.", fontsize=6)
    tiled(os.path.join(DOCS, "sablon_vitorla_stencil.pdf"), draw, SAIL_X0 - 15, SAIL_Y0 - 15, SAIL_X0 - 15 + 190, SAIL_Y1 + 25, "Vitorla stencil")




def board_cut_files():
    """Hátlap-kontúr DXF/SVG – lézer/CNC vágáshoz (mm)."""
    import ezdxf
    o = S.board_outline()
    pts = list(o.exterior.coords)
    doc = ezdxf.new(units=4)
    doc.modelspace().add_lwpolyline(pts, close=True)
    doc.saveas(os.path.join(DOCS, "hatlap_kontur.dxf"))
    path = " ".join(f"{'M' if i == 0 else 'L'}{x:.2f},{BOARD_H - y:.2f}" for i, (x, y) in enumerate(pts)) + " Z"
    open(os.path.join(DOCS, "hatlap_kontur.svg"), "w").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{BOARD_W}mm" height="{BOARD_H}mm" viewBox="0 0 {BOARD_W} {BOARD_H}">'
        f'<path d="{path}" fill="none" stroke="black" stroke-width="0.3"/></svg>')
    print("hatlap_kontur.dxf/.svg")


if __name__ == "__main__":
    board_template()
    sail_stencil()
    board_cut_files()
