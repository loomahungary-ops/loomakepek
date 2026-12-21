"""Egyetlen, több tálcás Bambu Studio projekt (3MF) az összes alkatrésszel.
A tálcák a Bambu Studio rácsában (2 oszlop, 256 mm + 20% hézag) helyezkednek el;
az objektumokhoz rétegmagasság, filament-slot és fal/kitöltés beállítás tartozik.
Filament 1 = PLA Matte fehér, filament 2 = PETG Matte fekete.
Előtte: python build_fa.py"""
import os, sys, zipfile, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "merry"))
import numpy as np
import plates as PL
from plates_fa import PLATES

STL = os.path.join(HERE, "out", "stl")
OUT = os.path.join(HERE, "out", "Going_Merry_osszes_talca.3mf")
BED = 256.0
STRIDE = BED * 1.2

# tálcánkénti / alkatrészenkénti beállítások
PLATE_CFG = {
    "1_hajotest_panelek_finom_PLA": dict(layer="0.2", ext="1"),
    "2_polc_targyak_PLA": dict(layer="0.2", ext="1"),
    "3_kampok_huvelyek_PETG": dict(layer="0.2", ext="2"),
}
FINE = {"M10", "M11", "M12", "M13", "M14", "M04", "M03", "M05", "M06", "M07", "M35", "M36", "M32"}   # 0,12 mm
PART_CFG = {
    "M22": dict(wall_loops="4", sparse_infill_density="20%"), "M23": dict(wall_loops="4", sparse_infill_density="20%"),
    "M01": dict(wall_loops="3", sparse_infill_density="15%"), "M02": dict(wall_loops="3", sparse_infill_density="15%"),
    "M32": dict(sparse_infill_density="100%"), "M33": dict(sparse_infill_density="100%"), "M34": dict(sparse_infill_density="100%"),
    "H": dict(wall_loops="4", sparse_infill_density="40%"), "S01": dict(wall_loops="3"),
}


def mesh_xml(m, oid):
    v = "\n".join(f'     <vertex x="{a:.4f}" y="{b:.4f}" z="{c:.4f}"/>' for a, b, c in m.vertices)
    t = "\n".join(f'     <triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in m.faces)
    return f'  <object id="{oid}" type="model">\n   <mesh>\n    <vertices>\n{v}\n    </vertices>\n    <triangles>\n{t}\n    </triangles>\n   </mesh>\n  </object>'


def main():
    objs, items, settings, plates_xml = [], [], [], []
    oid = 0
    cols = math.ceil(math.sqrt(len(PLATES)))
    for pi, (pname, ids) in enumerate(PLATES.items()):
        col, row = pi % cols, pi // cols
        ox, oy = col * STRIDE, -row * STRIDE
        placed = PL.pack([PL.load(i, STL) for i in ids])
        inst = []
        for k, (pid, m) in enumerate(zip(ids, placed)):
            oid += 1
            c = m.bounds.mean(axis=0)
            mm = m.copy(); mm.apply_translation([-c[0], -c[1], -m.bounds[0][2]])
            objs.append(mesh_xml(mm, oid))
            items.append(f'  <item objectid="{oid}" transform="1 0 0 0 1 0 0 0 1 {c[0] + ox:.4f} {c[1] + oy:.4f} 0" printable="1"/>')
            cfg = dict(PLATE_CFG[pname])
            if pid in FINE:
                cfg["layer"] = "0.12"
            extra = PART_CFG.get(pid) or (PART_CFG["H"] if pid.startswith("H") else {})
            md = [f'    <metadata key="name" value="{pid}_{k}"/>',
                  f'    <metadata key="extruder" value="{cfg["ext"]}"/>',
                  f'    <metadata key="layer_height" value="{cfg["layer"]}"/>']
            md += [f'    <metadata key="{a}" value="{b}"/>' for a, b in extra.items()]
            settings.append(f'  <object id="{oid}">\n' + "\n".join(md) +
                            f'\n    <part id="1" subtype="normal_part">\n      <metadata key="name" value="{pid}_{k}"/>\n      <metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/>\n    </part>\n  </object>')
            inst.append(f'    <model_instance>\n      <metadata key="object_id" value="{oid}"/>\n      <metadata key="instance_id" value="0"/>\n      <metadata key="identify_id" value="{1000 + oid}"/>\n    </model_instance>')
        plates_xml.append(f'  <plate>\n    <metadata key="plater_id" value="{pi + 1}"/>\n    <metadata key="plater_name" value="{pname}"/>\n'
                          f'    <metadata key="locked" value="false"/>\n' + "\n".join(inst) + "\n  </plate>")
        print(pname, len(ids), "alkatrész")
    model = ('<?xml version="1.0" encoding="UTF-8"?>\n'
             '<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" '
             'xmlns:BambuStudio="http://schemas.bambulab.com/package/2021">\n'
             ' <metadata name="Application">BambuStudio-02.09.02.62</metadata>\n'
             ' <metadata name="BambuStudio:3mfVersion">1</metadata>\n'
             ' <metadata name="Title">Going Merry ékszertartó – minden tálca</metadata>\n'
             ' <resources>\n' + "\n".join(objs) + '\n </resources>\n <build>\n' + "\n".join(items) + '\n </build>\n</model>\n')
    ms = '<?xml version="1.0" encoding="UTF-8"?>\n<config>\n' + "\n".join(settings) + "\n" + "\n".join(plates_xml) + "\n</config>\n"
    ct = ('<?xml version="1.0" encoding="UTF-8"?>\n<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">\n'
          ' <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>\n'
          ' <Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>\n'
          ' <Default Extension="config" ContentType="text/xml"/>\n</Types>\n')
    rels = ('<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n'
            ' <Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>\n</Relationships>\n')
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", ct)
        z.writestr("_rels/.rels", rels)
        z.writestr("3D/3dmodel.model", model)
        z.writestr("Metadata/model_settings.config", ms)
    print(OUT, os.path.getsize(OUT) // 1024, "KiB")


if __name__ == "__main__":
    main()
