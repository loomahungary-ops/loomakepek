"""
Thousand Sunny ékszertartó – központi méretek (mm).

Koordinátarendszer (minden alkatrész "összeszerelt" helyzetben van modellezve):
  X: balról jobbra a hátlapon (0 … 550)
  Y: alulról felfelé (0 … 450)
  Z: a hátlap ELŐLAPJÁTÓL kifelé, a fal felől a néző felé (Z = 0 a festett felület)

Minden méret itt van: ha valamit át akarsz méretezni, itt kell, a többi
fájl ezekből számol.
"""

# ---------------------------------------------------------------- hátlap
BOARD_W = 550.0
BOARD_H = 450.0
BOARD_T = 9.0            # nyír rétegelt lemez (6 mm hajlamos vetemedni 55 cm-en)

# ------------------------------------------------------------ szerelvények
SCREW_PILOT_D = 2.8       # 3,5 mm-es facsavarhoz előfurat a nyomtatott részben
SCREW_PILOT_DEPTH = 12.0
PIN_D = 3.2               # 3 mm-es illesztőcsap (pl. 3 mm-es fa/fém csap vagy szál)

# --------------------------------------------------------------------- hajótest
HULL_DEPTH = 38.0         # félplasztika mélysége (Z)
HULL_FILLET = 10.0
DECK_Y = 205.0
HULL_SPLIT_X = 300.0      # a két hajótest-fél illesztése: az árboc takarja
BULWARK_TOP = 216.0
BULWARK_DEPTH = 34.0

# ------------------------------------------------------------------- árbocok
MAST_X = 300.0
MAST_D = 14.0             # bükk rúd Ø14
MAST_Z = 16.0             # árboc középvonala a hátlap előtt
MAST_BOTTOM_Y = 190.0     # fedélzeti furat alja
CROW_Y0 = 378.0           # árbockosár alja
CROW_R = 24.0
CROW_CYL_H = 20.0
MAST_TOP_Y = CROW_Y0 + 14.0
MAST_LEN = MAST_TOP_Y - MAST_BOTTOM_Y

YARD_D = 12.0             # bükk rúd Ø12 – a nyaklánc-rúd
YARD_Y = 362.0
YARD_Z = MAST_Z + MAST_D / 2 + YARD_D / 2   # az árboc ELŐTT fut
YARD_X0, YARD_X1 = 145.0, 455.0
YARD_LEN = YARD_X1 - YARD_X0
NECKLACE_HOOKS_X = [176.0, 203.0, 230.0, 370.0, 397.0, 424.0]   # 27 mm osztás, a vitorla és az oroszlán szabadon marad
YARD_END_BLOCK_X = [152.0, 448.0]
MAST_SADDLE_Y = 300.0

FIT = 0.2                 # furat/horony ráhagyás sugárban

# -------------------------------------------------------------------- nagyvitorla
SAIL_X0, SAIL_X1 = 230.0, 370.0
SAIL_Y0, SAIL_Y1 = 232.0, 352.0
SAIL_BACK_Z = YARD_Z + YARD_D / 2 + 2.0      # a rúd előtt 2 mm-rel
SAIL_EDGE_T = 3.0
SAIL_BILLOW = 14.0
SAIL_POSTS = [(255.0, 290.0), (345.0, 290.0)]  # rejtett tartócsapok a hátlapig

# -------------------------------------------------------------------- oroszlán
LION_C = (102.0, 172.0)
LION_NECK_R = 24.0
LION_NECK_Z1 = HULL_DEPTH + 2.0              # a sörény a hajóorr ELŐTT van
LION_MANE_T = 7.0
LION_FACE_R = 33.0

# ------------------------------------------------------- fülbevaló-felületek
PANEL_T = 3.5
PANEL_STANDOFF = 14.0     # ennyi hely marad a bedugós fülbevalók hátuljának
EAR_HOLE_D = 2.0
EAR_PAIR_GAP = 7.0        # egy pár két furata
EAR_PAIR_PITCH = 20.0
EAR_ROW_PITCH = 16.0

JIB = dict(x0=28.0, x1=132.0, y0=238.0, y1=346.0)       # bal: elővitorla
SCROLL = dict(x0=463.0, x1=530.0, y0=274.0, y1=392.0)   # jobb: Nami tengeri térképe

# ------------------------------------------------------------- polc és tárgyai
SHELF_X0, SHELF_X1 = 140.0, 540.0
SHELF_TOP_Y = 40.0
SHELF_T = 18.0
SHELF_DEPTH = 75.0
RING_CONES_X = [300.0, 340.0, 380.0]
RING_CONE_Z = 45.0
TRAY = dict(x0=168.0, x1=270.0, z0=16.0, z1=64.0, h=14.0)
CHEST = dict(x0=472.0, x1=534.0, z0=27.0, z1=65.0, h=34.0)
LID_OPEN_DEG = 72.0       # a fedél nyitott szöge (fixen ragasztva)

# ------------------------------------------------------------------- hullámok
WAVE_Y0 = 46.0
WAVE_SPLITS = [25.0, 195.0, 360.0, 525.0]
