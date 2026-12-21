"""Going Merry ékszertartó – FALAPOS változat (45×30 cm festett rétegelt lemez + 3D nyomtatott elemek).
Koordináták: X jobbra, Y fel, Z a falap elejétől kifelé (Z=0 a festett előlap), mm."""
BOARD_W, BOARD_H, BOARD_T, BOARD_R = 400.0, 300.0, 6.0, 15.0

# a hajó: a merry/ modell (496×248-as tervből) kicsinyítve és áthelyezve
SHIP_SCALE = 0.73
SHIP_CENTER_X = 200.0
SHIP_BOTTOM_Y = 104.0          # a hajótest alja
SHIP_YARD_X = (172.0, 324.0)   # a vitorlarúd hossza a RÉGI koordinátákban (rövidített, dísz)
TREES_OLD = [(345.0, 152.4), (374.0, 152.4)]   # mandarinfák a taton (régi koordináták)

# fülbevaló-panelek (nem kicsinyítve)
JIB = dict(x0=8.0, x1=74.0, y0=128.0, y1=228.0)
SCROLL = dict(x0=326.0, x1=392.0, y0=128.0, y1=222.0)

# nyakláncakasztók: fekete PETG Matte, festés nélkül
HOOKS_X = [18.0, 41.0, 64.0, 336.0, 359.0, 382.0]
HOOK_Y = 262.0                 # a talp közepe
HOOK = dict(w=10.0, base_h=26.0, base_t=8.0, reach=30.0, lip=12.0, bar=5.0)   # 30 mm: a láncok a fülbevalók előtt lógnak

# polc (két félből, középen csapozva)
SHELF_X = (15.0, 385.0)
SHELF_SPLIT_X = 200.0
SHELF_TOP_Y = 44.0
SHELF_T = 8.0
SHELF_DEPTH = 60.0
SHELF_BACK_T = 8.0             # a falapra fekvő hátléc vastagsága (csavarhoz)
SHELF_BACK_UP = 18.0           # hátléc a polc fölött
BRACKET_X = [38.0, 181.0, 219.0, 362.0]
BRACKET = dict(t=6.0, drop=34.0, reach=46.0, plate_w=22.0)

# tárgyak a polcon
CHEST = dict(x0=30.0, x1=86.0, z0=22.0, z1=54.0, h=30.0)
RING_CONES_X = [158.0, 198.0, 238.0]
RING_CONE_Z = 34.0
TRAY = dict(x0=280.0, x1=360.0, z0=16.0, z1=52.0, h=12.0)
LID_OPEN_DEG = 72.0

SCREW = "3,0×12 mm süllyesztett fejű A2 rozsdamentes facsavar"
PILOT_D = 2.5

# ---- könnyű összeszerelés: illesztőhüvelyek ----------------------------------------
# A falapban minden rögzítési pontnál: elölről Ø6 × 3 mm mély fészek + Ø3,5 átmenő furat,
# hátul süllyesztve. A nyomtatott hüvely (Ø5,9 × 5) 3 mm-t ül a falapban, 2 mm-t az alkatrészben.
SLEEVE = dict(od=5.9, id=3.3, L=5.0, in_board=3.0)     # fal 1,3 mm
SLEEVE_RECESS_D = 6.3          # fészek az alkatrész hátoldalán
SLEEVE_RECESS_DEPTH = 2.2
POST_PEG = 3.0                 # a vitorlatartó pálcák ennyivel lógnak a falapba (Ø4 vakfurat)
