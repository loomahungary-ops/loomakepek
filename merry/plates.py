"""Tálcánként elrendezett 3MF-ek a Bambu Studióhoz (egyszínű PLA Matte + PETG tálca)."""
import trimesh, numpy as np, os
D = os.path.dirname(os.path.abspath(__file__))
STL = f"{D}/out/stl"; OUT = f"{D}/out/talcak"
BED, MARGIN, GAP = 256.0, 4.0, 6.0
PLATES = {
    "1_hatlap_bal":        ["BL_egyszinu"],
    "2_hatlap_jobb":       ["BR_egyszinu"],
    "3_hajotest_hullamok": ["M01", "M02", "M20", "M21"],
    "4_polcok_lada_kupok": ["M22", "M23", "M26", "M27", "M25", "M24", "M24", "M24", "M18", "M19", "M17", "M03"],
    "5_finom_012mm":       ["M10", "M15", "M16", "M11", "M12", "M13", "M14", "M04", "M07"],
    "6_PETG_teherviselok": ["M05", "M06", "M08", "M09"],
}

def load(pid, STL=STL):
    if pid == "M04" and not os.path.exists(f"{STL}/M04.stl"):
        m = trimesh.util.concatenate([trimesh.load(f"{STL}/M04{c}.stl") for c in "abcd"])
    else:
        m = trimesh.load(f"{STL}/{pid}.stl")
    m.apply_translation(-m.bounds[0])
    return m

def pack(meshes):
    import itertools
    keys = [lambda m: -m.extents[0] * m.extents[1], lambda m: -max(m.extents[:2]),
            lambda m: -min(m.extents[:2]), lambda m: -m.extents[0]]
    for k in keys:
        try:
            return _pack(meshes, k)
        except RuntimeError:
            pass
    if len(meshes) <= 6:
        for perm in itertools.permutations(range(len(meshes))):
            try:
                return _pack(meshes, None, list(perm))
            except RuntimeError:
                pass
    raise SystemExit("nem fér el")


def _pack(meshes, key, order=None):
    """Bal-alsó kitöltés 1 mm-es rácson, 0/90° forgatással, terület szerint csökkenő sorrendben."""
    use = int(BED - 2 * MARGIN)
    occ = np.zeros((use, use), bool)
    if order is None:
        order = sorted(range(len(meshes)), key=lambda i: key(meshes[i]))
    res = [None] * len(meshes)
    for i in order:
        m = meshes[i]
        best = None
        for rot in (0, 1):
            w, h = (m.extents[0], m.extents[1]) if rot == 0 else (m.extents[1], m.extents[0])
            W, H = int(np.ceil(w + GAP)), int(np.ceil(h + GAP))
            if W - GAP > use or H - GAP > use:
                continue
            Wc, Hc = min(W, use), min(H, use)
            found = None
            for y in range(0, use - int(np.ceil(h)) + 1, 2):
                for x in range(0, use - int(np.ceil(w)) + 1, 2):
                    if not occ[y:y + Hc, x:x + Wc].any():
                        found = (x, y); break
                if found: break
            if found and (best is None or (found[1], found[0]) < (best[1][1], best[1][0])):
                best = (rot, found, Wc, Hc)
        if best is None:
            raise RuntimeError
        rot, (x, y), Wc, Hc = best
        occ[y:y + Hc, x:x + Wc] = True
        mm = m.copy()
        if rot:
            mm.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [0, 0, 1]))
            mm.apply_translation(-mm.bounds[0])
        mm.apply_translation([x + MARGIN, y + MARGIN, 0])
        res[i] = mm
    out = res
    allb = np.vstack([m.bounds for m in out])
    lo, hi = allb.min(0), allb.max(0)
    sh = [(BED - (hi[0] - lo[0])) / 2 - lo[0], (BED - (hi[1] - lo[1])) / 2 - lo[1], 0]
    for m in out:
        m.apply_translation(sh)
    return out

def main(PLATES=PLATES, STL=STL, OUT=OUT):
  os.makedirs(OUT, exist_ok=True)
  for name, ids in PLATES.items():
      meshes = [load(i, STL) for i in ids]
      placed = pack(meshes)
      sc = trimesh.Scene()
      for k, (pid, m) in enumerate(zip(ids, placed)):
          sc.add_geometry(m, node_name=f"{pid}_{k}", geom_name=f"{pid}_{k}")
      sc.export(f"{OUT}/{name}.3mf")
      b = np.vstack([m.bounds for m in placed])
      print(f"{name:24s} {len(ids):2d} db  {b.min(0)[:2].round(0)} – {b.max(0).round(0)}")


if __name__ == "__main__":
    main()
