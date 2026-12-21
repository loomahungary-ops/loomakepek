"""Tálcánként elrendezett 3MF-ek (P1S 256×256) a falapos változathoz. Előtte: python build_fa.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "merry"))
import plates

PLATES = {
    "1_hajotest_panelek_finom_PLA": ["M01", "M02", "M15", "M16",
                                     "M10", "M11", "M12", "M13", "M14", "M04", "M03", "M05", "M06", "M07", "M35", "M36", "M32"],
    "2_polc_targyak_PLA":           ["M22", "M23", "M26", "M27", "M25", "M24", "M24", "M24", "M17", "M18", "M19", "M30", "M31", "M33", "M34"],
    "3_kampok_huvelyek_PETG":       ["H01", "H02", "H03", "H04", "H05", "H06"] + ["S01"] * 40,
}

if __name__ == "__main__":
    plates.main(PLATES, os.path.join(HERE, "out", "stl"), os.path.join(HERE, "out", "talcak"))
