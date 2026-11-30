#!/usr/bin/env python3
"""The World Ledger — Sunday 29 November 2026 (news-image-20261129 v4).

Draws one 1024x1024 PNG summing up the day's world news as a single
spreadsheet window, in the Lemo-Opuscar Spreadsheet Film style:
cells are the pixels, the formula bar speaks the lead, one selected
hero cell holds the day's result, and every story is a ledger row.

Python 3.13, standard library only. No network, no clock, no RNG:
the same bytes come out of every run.
"""
import os
import struct
import zlib

W = H = 1024

# --- palette (STYLE.md SS3: five working hues + ink + shell greys) ---
INK = (23, 18, 10)
WHITE = (255, 255, 255)
GRID = (218, 217, 211)        # light grey lines on white cells
DARKLINE = (90, 84, 70)       # thin dark lines on painted cells
SHELL = (220, 219, 213)       # shell warm grey
SHELL_LT = (241, 240, 235)    # shell light
SKY = (188, 214, 242)         # sea step / PP reference hue
AMBER = (255, 217, 138)       # land step / VOX reference hue
LIME = (184, 242, 90)         # a total that came in good
RED = (232, 56, 45)           # the lead / a toll
INDIGO = (42, 47, 108)        # story marker cells
PALE = {                      # thread steps for the ledger
    "GULF": (220, 235, 251), "CONFLICT": (246, 210, 207),
    "VOTES": (226, 244, 200), "WORLD": (216, 218, 242),
    "MONEY": (255, 237, 190), "TECH": (221, 227, 234),
    "HEALTH": (213, 239, 220), "SPORT": (238, 231, 218),
}

# --- canvas -------------------------------------------------------
_px = bytearray(W * H * 3)


def set_px(x, y, rgb):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        _px[i:i + 3] = bytes(rgb)


def fill_rect(x, y, w, h, rgb):
    if w <= 0 or h <= 0:
        return
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0:
        return
    row = bytes(rgb) * (x1 - x0)
    for yy in range(y0, y1):
        i = (yy * W + x0) * 3
        _px[i:i + len(row)] = row


def border_rect(x, y, w, h, rgb, t=1):
    fill_rect(x, y, w, t, rgb)
    fill_rect(x, y + h - t, w, t, rgb)
    fill_rect(x, y, t, h, rgb)
    fill_rect(x + w - t, y, t, h, rgb)


def dashed_border(x, y, w, h, rgb, dash=5, t=2):
    # marching ants: dashes along each edge, offset so corners meet
    for xx in range(x, x + w):
        if (xx - x) % (dash * 2) < dash:
            fill_rect(xx, y, 1, t, rgb)
            fill_rect(xx, y + h - t, 1, t, rgb)
    for yy in range(y, y + h):
        if (yy - y) % (dash * 2) < dash:
            fill_rect(x, yy, t, 1, rgb)
            fill_rect(x + w - t, yy, t, 1, rgb)


def save_png(path):
    raw = bytearray()
    stride = W * 3
    for yy in range(H):
        raw.append(0)
        raw += _px[yy * stride:(yy + 1) * stride]

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)
    return len(png)


# --- one hand-built 5x7 grotesque (rows are 5-bit patterns) -------
FONT = {
    "A": (14, 17, 17, 31, 17, 17, 17), "B": (30, 17, 17, 30, 17, 17, 30),
    "C": (14, 17, 16, 16, 16, 17, 14), "D": (28, 18, 17, 17, 17, 18, 28),
    "E": (31, 16, 16, 30, 16, 16, 31), "F": (31, 16, 16, 30, 16, 16, 16),
    "G": (14, 17, 16, 23, 17, 17, 15), "H": (17, 17, 17, 31, 17, 17, 17),
    "I": (14, 4, 4, 4, 4, 4, 14),      "J": (7, 2, 2, 2, 2, 18, 12),
    "K": (17, 18, 20, 24, 20, 18, 17), "L": (16, 16, 16, 16, 16, 16, 31),
    "M": (17, 27, 21, 21, 17, 17, 17), "N": (17, 25, 21, 19, 17, 17, 17),
    "O": (14, 17, 17, 17, 17, 17, 14), "P": (30, 17, 17, 30, 16, 16, 16),
    "Q": (14, 17, 17, 17, 21, 18, 13), "R": (30, 17, 17, 30, 20, 18, 17),
    "S": (15, 16, 16, 14, 1, 1, 30),   "T": (31, 4, 4, 4, 4, 4, 4),
    "U": (17, 17, 17, 17, 17, 17, 14), "V": (17, 17, 17, 17, 17, 10, 4),
    "W": (17, 17, 17, 21, 21, 21, 10), "X": (17, 10, 4, 4, 4, 10, 17),
    "Y": (17, 10, 4, 4, 4, 4, 4),      "Z": (31, 1, 2, 4, 8, 16, 31),
    "0": (14, 17, 19, 21, 25, 17, 14), "1": (4, 12, 4, 4, 4, 4, 14),
    "2": (14, 17, 1, 6, 8, 16, 31),    "3": (30, 1, 1, 14, 1, 1, 30),
    "4": (2, 6, 10, 18, 31, 2, 2),     "5": (31, 16, 30, 1, 1, 17, 14),
    "6": (6, 8, 16, 30, 17, 17, 14),   "7": (31, 1, 2, 4, 8, 8, 8),
    "8": (14, 17, 17, 14, 17, 17, 14), "9": (14, 17, 17, 15, 1, 2, 12),
    " ": (0, 0, 0, 0, 0, 0, 0),        ".": (0, 0, 0, 0, 0, 12, 12),
    ",": (0, 0, 0, 0, 12, 4, 8),       ":": (0, 12, 12, 0, 12, 12, 0),
    ";": (0, 12, 12, 0, 12, 4, 8),     "-": (0, 0, 0, 31, 0, 0, 0),
    "'": (4, 4, 8, 0, 0, 0, 0),        '"': (10, 10, 10, 0, 0, 0, 0),
    "(": (2, 4, 8, 8, 8, 4, 2),        ")": (8, 4, 2, 2, 2, 4, 8),
    "/": (1, 1, 2, 4, 8, 16, 16),      "+": (0, 4, 4, 31, 4, 4, 0),
    "%": (24, 25, 2, 4, 8, 19, 3),     "$": (4, 15, 20, 14, 5, 30, 4),
    "&": (12, 18, 20, 8, 21, 18, 13),  "*": (0, 4, 21, 14, 21, 4, 0),
    "=": (0, 0, 31, 0, 31, 0, 0),      "#": (10, 10, 31, 10, 31, 10, 10),
    "_": (0, 0, 0, 0, 0, 0, 31),       "?": (14, 17, 1, 2, 4, 0, 4),
    "!": (4, 4, 4, 4, 4, 0, 4),        ">": (8, 4, 2, 0, 2, 4, 8),
    "<": (2, 4, 8, 0, 8, 4, 2),
}


def clean(s):
    return (s.replace("—", "-").replace("–", "-").replace("·", ".")
             .replace("’", "'").replace("“", '"').replace("”", '"')
             .upper())


def text_w(s, scale):
    return len(s) * 6 * scale - scale


def draw_text(x, y, s, scale, rgb):
    s = clean(s)
    cx = x
    for ch in s:
        glyph = FONT.get(ch, FONT[" "])
        for r in range(7):
            bits = glyph[r]
            for c in range(5):
                if bits & (16 >> c):
                    fill_rect(cx + c * scale, y + r * scale, scale, scale, rgb)
        cx += 6 * scale
    return cx


def draw_text_r(x_right, y, s, scale, rgb):
    return draw_text(x_right - text_w(s, scale), y, s, scale, rgb)


def draw_text_c(x_centre, y, s, scale, rgb):
    return draw_text(x_centre - text_w(s, scale) // 2, y, s, scale, rgb)


# --- the world as cells: coarse coasts, lon/lat, no borders -------
# Each landmass is one string of "lon,lat" vertices, in the order a
# coastline walk visits them. The map samples each cell's centre
# against these polygons: inside = land step, outside = sea step.
_COASTS = [
    "-168,66 -140,70 -125,72 -110,68 -95,69 -85,66 -80,73 -75,62 "
    "-65,60 -55,52 -65,50 -70,44 -74,40 -76,35 -80,32 -80,26 -84,30 "
    "-90,21 -97,16 -105,20 -110,23 -114,29 -120,34 -124,40 -124,47 "
    "-130,55 -150,60 -165,60",
    "-45,60 -30,68 -22,70 -20,76 -30,82 -50,80 -55,70 -53,64",
    "-78,7 -70,11 -62,10 -50,0 -44,-3 -35,-8 -40,-20 -48,-26 "
    "-55,-33 -58,-39 -62,-41 -65,-45 -67,-50 -68,-54 -71,-54 "
    "-73,-46 -73,-37 -70,-30 -70,-20 -75,-15 -79,-8 -80,-4 -78,2",
    "-17,15 -10,29 -6,35 3,37 10,37 20,32 30,31 35,28 38,22 43,12 "
    "48,11 51,12 45,5 40,-5 40,-15 36,-22 33,-26 28,-33 20,-35 "
    "17,-32 15,-27 13,-18 12,-6 9,-1 9,4 -8,5 -13,8 -17,12",
    "-9,37 -9,43 -2,44 -1,46 -5,48 -2,50 1,51 5,53 8,55 7,57 "
    "10,58 18,56 20,54 24,58 28,60 24,65 22,70 32,70 45,68 60,69 "
    "75,72 90,75 105,77 120,73 135,72 150,70 165,70 178,66 178,62 "
    "170,60 162,58 156,51 150,45 143,42 141,40 137,35 129,33 "
    "126,34 122,30 121,25 114,22 108,16 107,12 103,6 100,7 98,10 "
    "97,15 93,20 88,22 80,21 72,20 69,22 66,25 61,25 57,26 52,29 "
    "48,30 44,29 40,31 36,36 33,36 30,36 27,37 22,37 19,40 15,38 "
    "12,44 10,44 5,43 0,39 -2,37",
    "35,29 38,22 43,12 45,12 52,15 56,18 59,22 57,24 54,26 51,29 "
    "48,30 44,29 39,31 36,32",
    "71,21 88,22 80,13 78,8 75,12 71,18",
    "-5,50 -3,53 -5,55 -3,57 -2,58 -5,58 -7,55 -8,52 -6,50",
    "130,31 133,34 137,35 140,36 141,40 142,44 140,45 138,38 "
    "135,34 131,32",
    "95,5 100,0 105,-5 106,-6 102,0 97,4",
    "109,1 113,3 117,5 119,2 116,-2 112,-3 109,-1",
    "106,-6 110,-7 114,-8 114,-9 107,-8",
    "131,-1 136,-2 141,-3 146,-6 150,-9 147,-9 141,-8 136,-4 "
    "132,-3",
    "113,-22 114,-28 115,-34 118,-35 124,-33 129,-32 132,-32 "
    "135,-35 138,-36 140,-38 145,-38 147,-38 150,-37 153,-31 "
    "153,-27 151,-24 146,-19 142,-11 142,-14 140,-18 136,-15 "
    "135,-12 132,-11 130,-13 126,-14 122,-17 118,-20 114,-22",
    "167,-45 171,-42 173,-39 176,-38 174,-41 171,-44 168,-46",
    "44,-16 47,-15 50,-16 49,-20 47,-24 45,-25 44,-22 43,-18",
    "-59,-51 -57,-51 -57,-52 -59,-52",
]


def _decode(s):
    pts = []
    for pair in s.split():
        lon, lat = pair.split(",")
        pts.append((float(lon), float(lat)))
    return pts


LANDS = [_decode(s) for s in _COASTS]


def _inside(lon, lat, poly):
    inside = False
    j = len(poly) - 1
    for i in range(len(poly)):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if (yi > lat) != (yj > lat):
            x_at = (xj - xi) * (lat - yi) / (yj - yi) + xi
            if lon < x_at:
                inside = not inside
        j = i
    return inside


def is_land(lon, lat):
    return any(_inside(lon, lat, p) for p in LANDS)


# story cells on the map: (number, lon, lat); 20 is the lead (red)
MARKERS = [
    ("01", 58, 24.5), ("02", 46.7, 24.6), ("04", 48, 29.3),
    ("08", 67, 25), ("09", 71, 34.5), ("10", 97.5, 21),
    ("13", 36.8, 46.8), ("15", 20, 32.1), ("16", 34.3, 31.4),
    ("19", 37.5, 0.5), ("20", -3, 40), ("22", 121, 23.7),
    ("29", 145, -37.8), ("31", 4.3, 52.1), ("33", -79, -1),
    ("34", 44.8, 41.7), ("36", -118.2, 34), ("37", 158.7, 53),
    ("38", -88.5, 14.8), ("40", -58, -51.7), ("55", 32.5, 0.3),
]

# --- the ledger: (thread, [(no, headline, figure), ...]) ---------
THREADS = [
    ("GULF", [
        ("01", "US DISABLES A PALAU-FLAGGED BULK CARRIER IN THE GULF OF OMAN FOR RUNNING THE IRAN BLOCKADE", "CENTCOM"),
        ("02", "COALITION INTERCEPTS MORE HOUTHI BALLISTIC MISSILES AIMED AT RIYADH AND THE EASTERN PROVINCE", "RIYADH"),
        ("03", "TWO TANKERS STRIKE MINES NEAR KHASAB, ONE AFIRE; US DENIES IRAN CLAIM OF RECAPTURED TANKERS", "HORMUZ"),
        ("04", "TWO ITALIAN TECHNICIANS KILLED BY DEBRIS FROM INTERCEPTED DRONES OVER KUWAIT", "2 DEAD"),
        ("05", "TEHRAN VOWS TO BREAK THE US BLOCKADE; THE STRAIT OF HORMUZ STAYS SHUT", "HORMUZ SHUT"),
        ("06", "WASHINGTON POST: IRAN USED STARLINK IN ATTACKS ON US FORCES; MUSK REPORTEDLY ENRAGED", "STARLINK"),
        ("07", "SAUDI DANGER ALERTS ISSUED FOR JAZAN AND KHAMIS MUSHAIT AS MISSILE FIRE CONTINUES", "JAZAN"),
        ("08", "PAKISTAN DEPLOYS TROOPS TO SAUDI ARABIA UNDER THE MUTUAL DEFENCE PACT", "PACT"),
    ]),
    ("CONFLICT", [
        ("09", "AL JAZEERA: TOLL RISES TO 22 DEAD, 147 HURT IN THE KUNAR SCHOOL BLAST; OFFICIAL TOLL 10 DEAD", "22 DEAD*"),
        ("10", "MYANMAR: FOUR AIRSTRIKES IN THREE DAYS KILL 60+, INCLUDING A WEDDING PARTY AND A MARKET", "60+ DEAD"),
        ("11", "RUSSIAN STRIKES KILL AT LEAST 10 ACROSS UKRAINE; MOSCOW CLAIMS 1,246 DRONES DOWNED", "10 DEAD"),
        ("12", "ZELENSKYY: UKRAINE WOULD HALT ALONG THE FRONT LINE TO OPEN TALKS; REJECTS A US PAY-UP DEAL", "TALKS"),
        ("13", "UKRAINE STRIKES THE RUSSIAN DRONE TRAINING BASE IN OCCUPIED BERDIANSK", "BERDIANSK"),
        ("14", "UKRAINE PROPOSES A BLACK SEA CEASEFIRE AND AWAITS RUSSIA'S RESPONSE", "BLACK SEA"),
        ("15", "UKRAINIAN DRONES SINK A RUSSIAN WARSHIP AT BENGHAZI; THE FLOTILLA TURNS BACK; ITALY WARNS KYIV", "BENGHAZI"),
        ("16", "TWO MSF STAFF KILLED BY A STRIKE OUTSIDE A GAZA CITY CLINIC; GUTERRES CONDEMNS; CLINIC SHUT", "GAZA"),
        ("17", "SOLDIERS KILL A MAN IN A MADAMA RAID; SETTLERS BURN 30 CARS IN SURIF, ASSAULT A JOURNALIST", "WEST BANK"),
        ("18", "HAMAS SAYS ISRAEL TRIED TO KILL IZZ AL-DIN AL-HAYYA IN GAZA CITY; HE SURVIVED", "AL-HAYYA"),
        ("19", "KENYA CULT LEADER PAUL MACKENZIE CONVICTED OVER THE SHAKAHOLA STARVATION MASSACRE", "190 DEAD"),
    ]),
    ("VOTES", [
        ("20", "SPAIN RESULT: PP FIRST ON 132 SEATS, PSOE 116, VOX 52 - THE RIGHT PASSES 176 AND CAN GOVERN", "184 OF 350"),
        ("21", "SANCHEZ CONCEDES DEFEAT, ENDING EIGHT YEARS IN POWER; PRESSURE TO QUIT AS PSOE LEADER", "CONCEDES"),
        ("22", "TAIWAN: DPP NEARLY DOUBLES THE CONSTITUENCIES IT CONTROLS; CHIANG WAN-AN KEEPS TAIPEI", "DPP GAINS"),
        ("23", "REFERENDUM ENDS THE NUCLEAR PHASE-OUT: 62% VOTE YES ON 7,434,677 BALLOTS", "62% YES"),
        ("24", "TAIPEI'S MAINLAND AFFAIRS COUNCIL CALLS FOR DIALOGUE WITHOUT PRECONDITIONS", "TAIPEI"),
        ("25", "BEIJING: REUNIFICATION CANNOT BE STOPPED; URGES A PRAGMATIC APPROACH AFTER THE DPP GAINS", "BEIJING"),
        ("26", "NETANYAHU AND EISENKOT MEET ON THE ROTATION OFFER; GOVERNMENT DEADLINE ABOUT A WEEK AWAY", "ISRAEL"),
        ("27", "FRANCE, THE UK, CANADA AND FIVE OTHERS CALL ON THE PA TO HOLD ELECTIONS IN Q1 2027", "Q1 2027"),
        ("28", "DENMARK'S PARLIAMENT VOTES 109-0 TO GRANT THE US EXPANDED MILITARY ACCESS IN GREENLAND", "109-0"),
        ("29", "VICTORIA: COALITION WINS THE STATE ELECTION, ENDING 12 YEARS OF LABOR RULE", "VICTORIA"),
        ("30", "SWISS VOTERS DECIDE ON EASING ARMS EXPORTS TO 36 WESTERN COUNTRIES - A TEST OF NEUTRALITY", "SWISS VOTE"),
    ]),
    ("WORLD", [
        ("31", "DUTERTE, 81, FACES HIS ICC TRIAL AT THE HAGUE OVER DRUG-WAR CRIMES AGAINST HUMANITY", "THE HAGUE"),
        ("32", "COP31 ENDS AT ANTALYA: THE FINAL TEXT NEVER MENTIONS FOSSIL FUELS; EU AND 30+ REJECT IT", "COP31"),
        ("33", "EL NINO RIVERS OVERFLOW ACROSS NORTHERN PERU AND ECUADOR; AT LEAST 34 DEAD IN ECUADOR", "34 DEAD"),
        ("34", "TENS OF THOUSANDS MARCH IN TBILISI AGAINST THE GOVERNMENT'S TURN TOWARD RUSSIA", "TBILISI"),
        ("35", "STUDENT-LED PROTESTS IN TIRANA TURN VIOLENT: TEAR GAS, WATER CANNON, 30+ INJURED", "TIRANA"),
        ("36", "M5.0 QUAKE OFF THE LOS ANGELES COAST; 40+ AFTERSHOCKS; A LANDING ABORTED; NO SERIOUS HURT", "M5.0"),
        ("37", "M6.7 EARTHQUAKE STRIKES NEAR YELIZOVO ON THE KAMCHATKA PENINSULA", "M6.7"),
        ("38", "BUS CRASH IN COMAYAGUA, HONDURAS: 9 DEAD, 28 HURT", "9 DEAD"),
        ("39", "UN RAPPORTEUR ALBANESE, BARRED BY COSTA RICA AND HELD AT THE AIRPORT, ARRIVES IN MEXICO", "ALBANESE"),
        ("40", "SEA-LAW TRIBUNAL VOTES 18-3 AGAINST ARGENTINA'S BID TO HALT DRILLING NEAR THE FALKLANDS", "18-3"),
    ]),
    ("MONEY", [
        ("41", "BLACK FRIDAY: US ONLINE SPEND HITS A RECORD $13.1BN, UP 11% ON LAST YEAR", "$13.1BN"),
        ("42", "ABOUT $6.3BN TAKEN FROM BINANCE IN MINUTES; NORTH KOREA NAMED AS THE SUSPECT", "$6.3BN"),
        ("43", "THE TRUMP-BACKED WORLD LIBERTY TOKEN FALLS ABOUT 50%", "-50%"),
        ("44", "FRANCE: GDP -0.2% IN Q3; S&P CUTS THE A+ OUTLOOK TO NEGATIVE", "GDP -0.2%"),
        ("45", "EU BUDGET TALKS FAIL AGAIN WITH NO DEAL AMONG THE 27", "NO DEAL"),
        ("46", "GAZPROM AND BOTAS EXTEND THEIR GAS DEAL BY THREE YEARS", "GAS DEAL"),
        ("47", "AMAZON WORKERS STRIKE WORLDWIDE IN A COORDINATED ACTION", "STRIKE"),
        ("48", "UNITED FIDELITY BANK OF INDIANA CLOSED: $5.9BN ASSETS, LARGEST US FAILURE SINCE 2024", "$5.9BN"),
    ]),
    ("TECH", [
        ("49", "UK DWP CONFIRMS A DELIBERATE CYBER ATTACK; SYSTEMS OFFLINE; PAYMENTS CONTINUED", "DWP"),
        ("50", "HACKERS BREACH THE US AIR FORCE'S CLOUD ONE PLATFORM", "CLOUD ONE"),
        ("51", "BEIJING BUILDS A NATIONAL REAL-TIME MARKET FOR SOLAR AND WIND POWER", "ENERGY MKT"),
        ("52", "OPENAI COUNTERSUES APPLE, ACCUSING IT OF TAKING TRADE SECRETS VIA A FORMER EMPLOYEE", "OPENAI"),
        ("53", "ANTHROPIC DENIES CLAUDE IS TRAINED TO SABOTAGE WORK", "ANTHROPIC"),
        ("54", "SAMSUNG PLANS TO SHOW ITS FIRST HUMANOID ROBOT AT CES", "CES"),
    ]),
    ("HEALTH", [
        ("55", "UGANDA BEGINS AFRICA'S FIRST TRIAL OF AN MRNA VACCINE AGAINST BUNDIBUGYO EBOLA", "EBOLA TRIAL"),
        ("56", "MEASLES DEATHS AT A RECORD LOW; VACCINATION HAS SAVED 60M+ LIVES SINCE 2000, WHO WARNS", "RECORD LOW"),
    ]),
]

SPORT = [
    ("QATAR GP: ANTONELLI WINS FOR MERCEDES - HIS 10TH WIN OF THE SEASON; RUSSELL 2ND, PIASTRI 3RD", "ANTONELLI"),
    ("DAVIS CUP: SPAIN BEAT BRITAIN 2-0 IN THE BOLOGNA SEMI-FINAL", "SPAIN 2-0"),
    ("LIBERTADORES: PALMEIRAS BEAT ESTUDIANTES 1-0 TO TAKE A FOURTH TITLE", "PALMEIRAS"),
    ("PREMIER LEAGUE: BRENTFORD BEAT MANCHESTER UNITED 4-0", "4-0"),
]

# hours-row events: (utc hour, label, fill)
HOURS = [(5, "KUNAR", RED), (8, "POLLS OPEN", INDIGO),
         (19, "POLLS CLOSE", INDIGO), (20, "FIRST RESULTS", INDIGO),
         (23, "CONCEDES", RED)]

# region names on open ground: (text, lon, lat)
REGIONS = [
    ("NORTH AMERICA", -102, 47), ("SOUTH AMERICA", -60, -22),
    ("AFRICA", 20, 6), ("EUROPE", 16, 49), ("ASIA", 92, 52),
    ("OCEANIA", 134, -27), ("THE PACIFIC", -152, 8),
    ("THE ATLANTIC", -32, -12), ("INDIAN OCEAN", 82, -18),
]

# --- geometry -------------------------------------------------------
SX = 26                      # sheet left edge (after row numbers)
SR = 1010                    # sheet right edge
MAP_Y, MAP_COLS, MAP_ROWS = 80, 41, 20
CELL_W, CELL_H = 24, 12
TOT_Y = 324                  # totals row
HRS_Y = 368                  # hours band
LED_Y = 428                  # first ledger line
PITCH = 8                    # ledger line pitch
NO_X, TH_X, HD_X, FG_X = 26, 62, 158, 842

LINE_SKY = (90, 140, 200)    # PP reference line (sky, darkened)
LINE_AMBER = (190, 140, 30)  # VOX reference line (amber, darkened)
MAPLINE = (160, 170, 180)    # grid lines over painted map cells


def draw_shell():
    fill_rect(0, 0, W, H, SHELL)
    # title bar (the date, named a first time)
    fill_rect(4, 5, 10, 10, INK)
    draw_text(20, 7, "WORLD_LEDGER - SUNDAY 29 NOVEMBER 2026", 1, INK)
    for i in range(3):  # window squares
        border_rect(972 + i * 16, 5, 12, 10, INK)
    # toolbar: drawn tool squares, one pressed (the grid tool)
    fill_rect(0, 20, W, 20, SHELL_LT)
    for i in range(20):
        x = 30 + i * 22
        if i == 3:
            fill_rect(x, 23, 14, 14, GRID)
            border_rect(x, 23, 14, 14, INK)
        else:
            border_rect(x, 23, 14, 14, DARKLINE)
    draw_text_r(1006, 27, "THE DAY, AS A SHEET", 1, INK)
    # formula row: name box + the formula bar speaking the lead
    fill_rect(0, 40, W, 24, WHITE)
    border_rect(SX, 44, 60, 16, DARKLINE)
    draw_text_c(SX + 30, 48, "N184", 1, INK)
    draw_text(94, 48, "FX", 1, DARKLINE)
    fx = 116
    draw_text(fx, 45, '=SEATS("PP")+SEATS("VOX")', 2, INK)
    fill_rect(fx + 8 * 12, 61, 24, 2, LINE_SKY)     # under PP
    fill_rect(fx + 20 * 12, 61, 36, 2, LINE_AMBER)  # under VOX
    # column letters over the map columns
    fill_rect(0, 64, W, 16, SHELL)
    for c in range(MAP_COLS):
        name = chr(65 + c) if c < 26 else "A" + chr(65 + c - 26)
        draw_text_c(SX + c * CELL_W + 12, 68, name, 1, INK)
    # sheet tabs
    fill_rect(0, 968, W, 22, SHELL)
    draw_text(SX + 8, 975, "LEDGER", 1, INK)
    fill_rect(SX, 968, 70, 22, WHITE)
    border_rect(SX, 968, 70, 22, DARKLINE)
    draw_text(SX + 8, 975, "LEDGER", 1, INK)
    for i, tab in enumerate(("MAP", "HOURS")):
        x = SX + 78 + i * 66
        border_rect(x, 968, 60, 22, DARKLINE)
        draw_text(x + 8, 975, tab, 1, INK)
    # status bar (the date, named a third time)
    fill_rect(0, 990, W, 22, SHELL)
    draw_text(8, 997, "READY", 1, INK)
    draw_text_c(512, 997,
                "SOURCES: REUTERS - EFE - XINHUA - AL JAZEERA - ADOBE - CENTCOM - WHO",
                1, INK)
    draw_text_r(1016, 997, "SUM = THE DAY - SUNDAY 29 NOVEMBER 2026", 1, INK)
    fill_rect(0, 1012, W, 12, SHELL)


def _cell_of(lon, lat):
    col = int((lon + 180) * MAP_COLS / 360)
    row = int((84 - lat) * MAP_ROWS / 142)
    return min(max(col, 0), MAP_COLS - 1), min(max(row, 0), MAP_ROWS - 1)


def draw_map():
    for r in range(MAP_ROWS):
        lat = 84 - (r + 0.5) * 142 / MAP_ROWS
        draw_text_r(22, MAP_Y + r * CELL_H + 2, str(r + 1), 1, INK)
        for c in range(MAP_COLS):
            lon = -180 + (c + 0.5) * 360 / MAP_COLS
            fill_rect(SX + c * CELL_W, MAP_Y + r * CELL_H, CELL_W, CELL_H,
                      AMBER if is_land(lon, lat) else SKY)
    for c in range(MAP_COLS + 1):
        fill_rect(SX + c * CELL_W, MAP_Y, 1, MAP_ROWS * CELL_H, MAPLINE)
    for r in range(MAP_ROWS + 1):
        fill_rect(SX, MAP_Y + r * CELL_H, MAP_COLS * CELL_W, 1, MAPLINE)
    for label, lon, lat in REGIONS:
        x = SX + int((lon + 180) * MAP_COLS * CELL_W / 360)
        y = MAP_Y + int((84 - lat) * MAP_ROWS * CELL_H / 142)
        draw_text(x - text_w(label, 1) // 2, y, label, 1, INK)
    for num, lon, lat in MARKERS:
        c, r = _cell_of(lon, lat)
        x, y = SX + c * CELL_W, MAP_Y + r * CELL_H
        fill_rect(x + 1, y + 1, CELL_W - 1, CELL_H - 1,
                  RED if num == "20" else INDIGO)
        draw_text(x + (CELL_W - text_w(num, 1)) // 2, y + 3, num, 1, WHITE)


def draw_totals():
    cells = [
        ("SPAIN RESULT", "184", "NEAR-FINAL - PP+VOX+UPN OF 350"),
        ("BLACK FRIDAY ONLINE", "$13.1BN", "+11% ON LAST YEAR - ADOBE"),
        ("KUNAR AS REPORTED", "22 DEAD", "147 HURT - OFFICIAL 10/110"),
        ("BINANCE HACK", "$6.3BN", "N. KOREA NAMED SUSPECT"),
        ("STORIES =COUNT(LEDGER)", "56", "PLUS 4 SPORT NOTES"),
    ]
    widths = (260, 181, 181, 181, 181)
    x = SX
    for (label, value, sub), w in zip(cells, widths):
        fill_rect(x, TOT_Y, w, 40, WHITE)
        border_rect(x, TOT_Y, w, 40, DARKLINE)
        draw_text(x + 6, TOT_Y + 4, label, 1, INK)
        draw_text(x + 6, TOT_Y + 14, value, 2, INK)
        draw_text(x + 6, TOT_Y + 31, sub, 1, INK)
        x += w
    # hero: the selected cell — reference chips, thick border, ants,
    # fill handle; its value set one scale larger than the others
    hx, hw = SX, widths[0]
    fill_rect(hx + 6, TOT_Y + 12, 60, 16, WHITE)
    draw_text(hx + 6, TOT_Y + 11, "184", 3, RED)
    for i, (chip, fill) in enumerate((("PP", SKY), ("VOX", AMBER))):
        cx = hx + hw - 82 + i * 38
        fill_rect(cx, TOT_Y + 4, 34, 12, fill)
        border_rect(cx, TOT_Y + 4, 34, 12, DARKLINE)
        draw_text_c(cx + 17, TOT_Y + 6, chip, 1, INK)
    border_rect(hx - 1, TOT_Y - 1, hw + 2, 42, INK, 2)
    dashed_border(hx - 3, TOT_Y - 3, hw + 6, 46, INK)
    fill_rect(hx + hw - 3, TOT_Y + 37, 7, 7, INK)


def draw_hours():
    fill_rect(SX, HRS_Y, 224, 42, SHELL_LT)
    border_rect(SX, HRS_Y, 224, 42, DARKLINE)
    draw_text(SX + 6, HRS_Y + 6, "THE DAY IN UTC", 1, INK)
    draw_text(SX + 6, HRS_Y + 16, "SUNDAY 29 NOVEMBER 2026", 1, INK)
    draw_text(SX + 6, HRS_Y + 28, "ONE CELL PER HOUR", 1, DARKLINE)
    events = {h: (lab, fill) for h, lab, fill in HOURS}
    x0, cw = 258, 30
    for h in range(24):
        x = x0 + h * cw
        if h in events:
            fill_rect(x, HRS_Y + 4, cw - 2, 16, events[h][1])
            draw_text_c(x + (cw - 2) // 2, HRS_Y + 8, "%02d" % h, 1, WHITE)
        else:
            fill_rect(x, HRS_Y + 4, cw - 2, 16, WHITE)
            border_rect(x, HRS_Y + 4, cw - 2, 16, GRID)
        if h % 6 == 0:
            draw_text_c(x + (cw - 2) // 2, HRS_Y + 23, "%02d" % h, 1, INK)
    fill_rect(x0 + 24 * cw, HRS_Y + 4, SR - (x0 + 24 * cw), 16, SHELL_LT)
    border_rect(x0 + 24 * cw, HRS_Y + 4, SR - (x0 + 24 * cw), 16, DARKLINE)
    draw_text_c((x0 + 24 * cw + SR) // 2, HRS_Y + 8, "UTC", 1, INK)
    legend = " - ".join("%02d %s" % (h, lab) for h, lab, _ in HOURS)
    draw_text(x0, HRS_Y + 33, legend, 1, INK)


def _fit(s, max_px, scale=1):
    s = clean(s)
    while text_w(s, scale) > max_px and len(s) > 1:
        s = s[:-1]
    return s


def draw_ledger():
    # header: merged shell cells
    fill_rect(SX, LED_Y - 14, SR - SX, 14, SHELL)
    for x0, x1, lab in ((NO_X, TH_X, "NO."), (TH_X, HD_X, "THREAD"),
                        (HD_X, FG_X, "HEADLINE"), (FG_X, SR, "FIGURE")):
        border_rect(x0, LED_Y - 14, x1 - x0, 14, DARKLINE)
        if lab == "FIGURE":
            draw_text_r(x1 - 4, LED_Y - 10, lab, 1, INK)
        else:
            draw_text(x0 + 4, LED_Y - 10, lab, 1, INK)
    lines = []
    for name, rows in THREADS:
        lines.append(("HEAD", name, len(rows)))
        for no, head, fig in rows:
            lines.append(("ROW", name, no, head, fig))
    lines.append(("HEAD", "SPORT", len(SPORT)))
    for head, fig in SPORT:
        lines.append(("ROW", "SPORT", "--", head, fig))
    for i, line in enumerate(lines):
        y = LED_Y + i * PITCH
        draw_text_r(22, y, str(21 + i), 1, INK)
        if line[0] == "HEAD":
            fill_rect(SX, y, SR - SX, PITCH, INK)
            draw_text(SX + 6, y, "%s - %d" % (line[1], line[2]), 1, WHITE)
            continue
        _, thread, no, head, fig = line
        fill_rect(TH_X, y, HD_X - TH_X, PITCH, PALE[thread])
        draw_text_r(NO_X + 30, y, no, 1, INK)
        draw_text(TH_X + 4, y, thread, 1, INK)
        draw_text(HD_X + 4, y, _fit(head, FG_X - HD_X - 8), 1, INK)
        draw_text_r(SR - 4, y, fig, 1, INK)
        fill_rect(SX, y + PITCH - 1, SR - SX, 1, GRID)
    for x in (NO_X, TH_X, HD_X, FG_X, SR):
        fill_rect(x, LED_Y - 14, 1, len(lines) * PITCH + 14, GRID)


def main():
    draw_shell()
    draw_map()
    draw_totals()
    draw_hours()
    draw_ledger()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    size = save_png(path)
    print("wrote %s (%d bytes)" % (path, size))


if __name__ == "__main__":
    main()
