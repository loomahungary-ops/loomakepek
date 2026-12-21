"""
Going Merry ékszertartó – központi méretek (mm).

Koordináták (összeszerelt helyzet):
  X balról jobbra (0 … 496), Y alulról felfelé (0 … 248),
  Z a hátlap ELŐLAPJÁTÓL kifelé (Z = 0 a látható felület, a hátlap Z −12 … 0).

A hátlap NYOMTATOTT, két félből (bal / jobb), mindkettő ≤ 248 × 248 → 1-1 P1S tálca.
A két fél illesztése X = 248-nál van, pont az árboc mögött.
"""

# ---------------------------------------------------------------- hátlap
BOARD_W = 496.0
BOARD_H = 248.0
SEAM_X = 248.0
PLATE_T = 4.0            # előlap-lemez vastagsága
BOARD_DEPTH = 12.0       # bordákkal együtt (falnál 12 mm árnyékrés)
RIB_W = 2.4
RIB_PITCH = 62.0
RIM_W = 3.0
INLAY_T = 0.6            # AMS-színes előlap-rétegek vastagsága (3 réteg)
HORIZON_Y = 78.0
KEYHOLES = [(124.0, 196.0), (372.0, 196.0)]
# ragasztópárnák a hátoldalon (kétoldalú ragasztóhoz csempére): tömör, sík
# felületek a hátsó síkban (Z = -BOARD_DEPTH); fél tábla, a jobb fél tükrözve
TAPE_PAD = 44.0
TAPE_PADS_L = [(62.0, 190.0), (186.0, 190.0), (124.0, 124.0), (62.0, 62.0), (186.0, 62.0)]
TAPE_PADS = TAPE_PADS_L + [(496.0 - x, y) for (x, y) in TAPE_PADS_L]

# ------------------------------------------------------------ szerelvények
SCREW_D = 3.0
SCREW_HOLE_D = 3.4        # átmenő furat a hátlapban (3 mm-es facsavar / lemezcsavar)
SCREW_PILOT_D = 2.5       # előfurat a nyomtatott alkatrészben
SCREW_PILOT_DEPTH = 9.0
PIN_D = 3.2
FIT = 0.2

# --------------------------------------------------------------- hajótest
HULL_DEPTH = 30.0
HULL_FILLET = 8.0
DECK_Y = 104.0
BULWARK_TOP = 111.0
BULWARK_DEPTH = 26.0
CASTLE_TOP_Y = 146.0
HULL_SPLIT_X = SEAM_X

# ------------------------------------------------------------------ árboc
MAST_X = SEAM_X
MAST_D = 12.0
MAST_Z = 13.0
MAST_BOTTOM_Y = 88.0
CROW_Y0 = 206.0
CROW_R = 15.0
CROW_H = 14.0
MAST_TOP_Y = CROW_Y0 + 10.0
MAST_LEN = MAST_TOP_Y - MAST_BOTTOM_Y

YARD_D = 10.0
YARD_Y = 192.0
YARD_Z = MAST_Z + MAST_D / 2 + YARD_D / 2
YARD_X0, YARD_X1 = 104.0, 392.0
YARD_LEN = YARD_X1 - YARD_X0
YARD_END_BLOCK_X = [112.0, 384.0]
NECKLACE_HOOKS_X = [134.0, 159.0, 184.0, 312.0, 337.0, 362.0]
MAST_SADDLE_Y = 150.0

# ------------------------------------------------------------------ vitorla
SAIL_X0, SAIL_X1 = 188.0, 308.0
SAIL_Y0, SAIL_Y1 = 118.0, 184.0
SAIL_BACK_Z = YARD_Z + YARD_D / 2 + 2.0
SAIL_EDGE_T = 2.5
SAIL_BILLOW = 10.0
SAIL_POSTS = [(210.0, 150.0), (286.0, 150.0)]
SAIL_POST_D = 5.0

# ------------------------------------------------------- kos-orrfigura
SHEEP_C = (92.0, 124.0)
SHEEP_NECK_R = 13.0
SHEEP_Z0 = HULL_DEPTH         # a fej a hajóorr ELŐTT
SHEEP_HEAD_R = 19.0

# ------------------------------------------------------ fülbevaló-felületek
PANEL_T = 3.0
PANEL_STANDOFF = 12.0
EAR_HOLE_D = 2.0
EAR_PAIR_GAP = 7.0
EAR_PAIR_PITCH = 19.0
EAR_ROW_PITCH = 15.0
JIB = dict(x0=14.0, x1=96.0, y0=146.0, y1=226.0)
SCROLL = dict(x0=402.0, x1=480.0, y0=150.0, y1=222.0)

# ------------------------------------------------------- polcok és tárgyaik
SHELF_T = 8.0
SHELF_TOP_Y = 14.0
SHELF_DEPTH = 55.0
SHELF_L = (8.0, 118.0)
SHELF_R = (378.0, 488.0)
FLANGE_H = 26.0
RING_CONES_X = [30.0, 63.0, 96.0]
RING_CONE_Z = 32.0
TRAY = dict(x0=384.0, x1=430.0, z0=12.0, z1=48.0, h=12.0)
CHEST = dict(x0=436.0, x1=486.0, z0=24.0, z1=54.0, h=28.0)
LID_OPEN_DEG = 72.0

# --------------------------------------------------------------- hullámok
WAVE_Y0 = 0.0
WAVE_SPLITS = [0.0, SEAM_X, BOARD_W]
