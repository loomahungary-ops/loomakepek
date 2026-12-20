"""Ellenőrzi, hogy minden alkatrész a hátlap kontúrján belül van-e (szemből nézve)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shapely.geometry import MultiPoint, Point
import sunny as S, build as B
o = S.board_outline().buffer(0.5)
items = [(p[0], p[2]) for p in B.PARTS if p[0] not in ("P21", "P22", "P23")] + [(e[0], e[2]) for e in B.EXTRA if e[0] != "W01"]
bad = 0
for pid, fn in items:
    vs, _ = fn().val().tessellate(1.0, 0.5)
    out = [(round(v.x), round(v.y)) for v in vs if not o.contains(Point(v.x, v.y))]
    if out:
        bad += 1
        xs = [p[0] for p in out]; ys = [p[1] for p in out]
        print(f"{pid}: {len(out)} csúcs kilóg, x {min(xs)}..{max(xs)}, y {min(ys)}..{max(ys)}")
print("kilógó alkatrész:", bad)
