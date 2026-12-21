"""Jolly Roger stencil a nagyvitorlához, 1:1 (A4). Nyomtatás 100%-on!"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from shapely.geometry import box
import merry as M
from params import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sablon_vitorla_stencil.pdf")
fig = plt.figure(figsize=(210 / 25.4, 297 / 25.4))
ax = fig.add_axes([10 / 210, 10 / 297, 190 / 210, 277 / 297])
cx, cy = (SAIL_X0 + SAIL_X1) / 2, (SAIL_Y0 + SAIL_Y1) / 2 + 1
ax.set_xlim(cx - 95, cx + 95); ax.set_ylim(cy - 180, cy + 97); ax.set_aspect("equal"); ax.axis("off")
x, y = box(SAIL_X0, SAIL_Y0, SAIL_X1, SAIL_Y1).exterior.xy
ax.plot(x, y, color="#999", ls="--", lw=0.6)
for k, c in (("white", "k"), ("yellow", "#b8860b"), ("red", "#c00")):
    g = M.jolly_roger(cx, cy, 0.97)[k]
    for gg in getattr(g, "geoms", [g]):
        if gg.area < 0.3:
            continue
        ax.plot(*gg.exterior.xy, color=c, lw=0.7)
        for h in gg.interiors:
            ax.plot(*h.xy, color=c, lw=0.7)
ax.plot([cx - 80, cx + 20], [cy - 150, cy - 150], "k", lw=1.2)
for k in range(0, 101, 10):
    ax.plot([cx - 80 + k, cx - 80 + k], [cy - 150, cy - 147 if k % 50 else cy - 145], "k", lw=0.6)
ax.text(cx - 80, cy - 160, "100 mm – mérd le! (nyomtatás: tényleges méret / 100%)", fontsize=7)
ax.text(cx - 90, cy + 90, "Going Merry – nagyvitorla Jolly Roger stencil (1:1). Szürke szaggatott: a vitorla befoglalója.", fontsize=7)
fig.savefig(OUT); print(OUT)
