"""NEWS-29 b6: draw entry.png 1024x1024 (PIL, build-time only).
Angle: dark navy masthead, map LEFT + wide Spain hero RIGHT, KPI strip
below hero, cards 2-13 in 3 rows of 4 (Swiss 2, Hormuz 3, Zelensky 4).
Canon: 43 stories = 13 drawn cards + 30 briefs, 12 regions, all facts from
news-29-canon-43.md. Deterministic: fixed fonts, no randomness, no network.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

NAVY = (17, 34, 58)
NAVY2 = (24, 48, 78)
GOLD = (212, 175, 105)
CREAM = (250, 246, 236)
PAPER = (255, 253, 247)
INK = (26, 26, 26)
MUTED = (90, 88, 82)
RED = (176, 32, 32)
CRIMSON = (200, 40, 40)
LINE = (190, 182, 168)
SKY = (207, 227, 238)
LAND = (217, 201, 168)
LANDLINE = (176, 154, 106)

BADGE = {"OFFICIAL": (31, 78, 121), "CONFIRMED": (21, 110, 88),
         "REPORTED": (176, 120, 20), "CLAIM": (176, 32, 32)}

FDIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FDIR, name), size)


F_TITLE = font("DejaVuSans-Bold.ttf", 46)
F_DECK = font("DejaVuSans.ttf", 16)
F_UTIL = font("DejaVuSans-Bold.ttf", 11)
F_UTIL2 = font("DejaVuSans.ttf", 11)
F_SMALL = font("DejaVuSans-Bold.ttf", 10)
F_UTC = font("DejaVuSans.ttf", 11)
F_UTCB = font("DejaVuSans-Bold.ttf", 11)
F_HERO_K = font("DejaVuSans-Bold.ttf", 11)
F_HERO_H = font("DejaVuSans-Bold.ttf", 23)
F_HERO_B = font("DejaVuSans.ttf", 12)
F_HERO_S = font("DejaVuSans.ttf", 10)
F_KPI_N = font("DejaVuSans-Bold.ttf", 22)
F_KPI_L = font("DejaVuSans-Bold.ttf", 9)
F_PILL = font("DejaVuSans.ttf", 9)
F_KICK = font("DejaVuSans-Bold.ttf", 9)
F_BADGE = font("DejaVuSans-Bold.ttf", 9)
F_HEAD = font("DejaVuSans-Bold.ttf", 13)
F_BODY = font("DejaVuSans.ttf", 10)
F_SRC = font("DejaVuSans.ttf", 8)
F_CALLOUT = font("DejaVuSans-Bold.ttf", 9)
F_ALSO_H = font("DejaVuSans-Bold.ttf", 11)
F_ALSO = font("DejaVuSans.ttf", 10)
F_DATE = font("DejaVuSans.ttf", 10)
F_DATEB = font("DejaVuSans-Bold.ttf", 10)
F_FOOT = font("DejaVuSans.ttf", 9)
F_MAPT = font("DejaVuSans-Bold.ttf", 10)
F_PIN = font("DejaVuSans-Bold.ttf", 9)
F_MAPL = font("DejaVuSans.ttf", 8)


def wrap(d, text, fnt, maxw):
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=fnt) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def text_lines(d, x, y, lines, fnt, fill, leading):
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


# (num, place, region, topic, badge, headline, body, source, callout, scene)
CARDS = [
    (2, "Bern", "EUROPE", "REFERENDUM", "OFFICIAL",
     "Swiss voters ease limits on arms exports",
     "54.3% yes in the national referendum. 11:00 UTC polls close.",
     "swissinfo · AFP", "54.3% YES", "ballot"),
    (3, "Strait of Hormuz", "MIDDLE EAST", "CONFLICT", "CLAIM",
     "Iran's Guards say 3 tankers hit mines in Hormuz",
     "Not verified: US says main lanes are clear. Sun 29 Nov.",
     "Tasnim · Al Jazeera · CENTCOM", "3 TANKERS", "tanker"),
    (4, "Kyiv", "EASTERN EUROPE", "DIPLOMACY", "CONFIRMED",
     "Zelensky offers a ceasefire on the current front line",
     "\u201cA very careful compromise,\u201d he says. About 08:00 UTC report.",
     "Al Jazeera · Kyiv Post", "CEASEFIRE OFFER", "dove"),
    (5, "Inner Mongolia", "ASIA-PACIFIC", "SPACE", "OFFICIAL",
     "Shenzhou-23 lands with Pakistan's first astronaut",
     "189 days in orbit for two of the three crew. 21:21 UTC landing.",
     "Xinhua · CMSA · RTHK", "LANDED 21:21 UTC", "rocket"),
    (6, "Jerusalem", "MIDDLE EAST", "SECURITY", "OFFICIAL",
     "Israel backs pilot deployment of Gaza stabilisation force",
     "Its task: disarm Hamas. Ben-Gvir votes no. Sun 29 Nov.",
     "France 24 · CNBC · Arab News", "PILOT APPROVED", "shield"),
    (7, "Kohlu, Pakistan", "SOUTH ASIA", "ATTACK", "CONFIRMED",
     "Gunmen kill 11 coal miners in Balochistan",
     "11 dead, taken from two trucks, police say. Sun 29 Nov.",
     "Reuters · Dawn · Arab News", "11 MINERS KILLED", "mine"),
    (8, "West Kordofan, Sudan", "AFRICA", "CONFLICT", "REPORTED",
     "Drone strikes kill 14 civilians in Sudan",
     "14 dead: 8 in a car, 6 in a restaurant. Sun 29 Nov.",
     "AFP · Sudan Tribune", "14 KILLED", "drone"),
    (9, "Crete, Greece", "EUROPE", "MIGRATION", "OFFICIAL",
     "Crete sees 2,027 migrant arrivals in one day",
     "2,027 in 24 h, most this year, minister says. Sun 29 Nov.",
     "Kathimerini · AA · Greek Herald", "2,027 ARRIVALS", "boat"),
    (10, "Shariatpur, Bangladesh", "SOUTH ASIA", "UNREST", "CONFIRMED",
     "Lockdown clashes kill 2 in Bangladesh",
     "2 dead as Awami League lockdown begins. Sun 29 Nov.",
     "Dhaka Tribune · TBS · ANI", "2 KILLED", "crowd"),
    (11, "Bologna, Italy", "EUROPE", "SPORT", "OFFICIAL",
     "Italy beat Spain to win a 4th straight Davis Cup",
     "Italy 2-1 Spain, their 4th title in a row. About 22:00 UTC title won.",
     "ITF · Tennis Majors", "ITALY 2-1 SPAIN", "tennis"),
    (12, "Quito, Ecuador", "LATIN AMERICA", "ELECTION", "CONFIRMED",
     "Ecuador votes early for mayors; Quito mayor Mu\u00f1oz leads",
     "39.9% for Mu\u00f1oz; 79% of tallies counted. 22:00 UTC polls close.",
     "Primicias · Vistazo · Extra", "PARTIAL COUNT", "vote"),
    (13, "Cape Canaveral, USA", "NORTH AMERICA", "SPACE", "OFFICIAL",
     "SpaceX launches Cygnus XL cargo ship to the ISS",
     "About 11,000 lb of cargo; due at ISS 1 Dec. 15:47 UTC launch.",
     "NASA · SpaceX · Space.com", "LAUNCHED 15:47 UTC", "launch"),
]

BRIEFS = [
    (14, "Kyiv: 101 of 140 Russian drones downed", "Air Force"),
    (15, "Ukraine: Russian strikes kill at least 3", "AP"),
    (16, "Moscow: says it downed 1,017 drones — CLAIM", "MoD"),
    (17, "Russia: drones hit a rubber factory", "Kyiv Independent"),
    (18, "Albania: second day of street clashes", "Euronews"),
    (19, "Moldova: Gagauzia elects a governor", "Moldova 1"),
    (20, "Vatican: Pope Leo XIV opens Advent", "Vatican News"),
    (21, "Football: Arsenal 2-2 Man City", "Premier League"),
    (22, "Rugby: France beat South Africa 40-34", "AP"),
    (23, "MotoGP: Fernandez wins in Valencia", "MotoGP"),
    (24, "Chess: Sindarov leads Gukesh 3-2 in Geneva", "FIDE"),
    (25, "Israel: Netanyahu-Eisenkot talks fail", "Reuters"),
    (26, "Riyadh: says it downed 3 missiles — CLAIM", "Coalition"),
    (27, "Pakistan: to send troops to Saudi Arabia", "AP"),
    (28, "Gulf: US says it hit Iran mine boat — CLAIM", "CENTCOM"),
    (29, "Iran: says US drone hit a fishing boat — CLAIM", "Xinhua"),
    (30, "Jordan: church attack toll rises to 10", "Petra"),
    (31, "OPEC+: puts off 2027 quotas until June", "OPEC"),
    (32, "Formula 1: Antonelli wins Qatar Grand Prix", "F1"),
    (33, "Kazakhstan: council elections, 58.6% turnout", "CEC"),
    (34, "Libya: recalls its ambassador to Ukraine", "AA"),
    (35, "Algeria: FLN leads local election results", "ANIE"),
    (36, "DR Congo: Ebola deaths pass 6,000", "AFP"),
    (37, "Karachi: building collapse toll rises to 16", "Dawn"),
    (38, "India: highway crash kills 13 pilgrims", "Police"),
    (39, "Seoul: Kim-Xi summit not confirmed", "Korea Times"),
    (40, "China: rocket puts 4 satellites in orbit", "Xinhua"),
    (41, "Cricket: NZ lead India by 243 runs", "Cricinfo"),
    (42, "United States: storms delay over 5,000 flights", "AP"),
    (43, "Skiing: Shiffrin's 100th slalom podium", "AP"),
]

PILLS = [("Europe", 11), ("Middle East", 9), ("Eastern Europe", 5),
         ("South Asia", 4), ("Africa", 4), ("North America", 3),
         ("East Asia", 2), ("Asia-Pacific", 1), ("Latin America", 1),
         ("Central Asia", 1), ("Global", 1), ("Oceania", 1)]

KPIS = [("186", "SEATS · SPAIN RIGHT"), ("3", "TANKERS · HORMUZ"),
        ("1,246", "DRONES CLAIMED"), ("2,027", "ARRIVALS · CRETE"),
        ("54.3%", "SWISS YES VOTE"), ("6,000", "EBOLA DEATHS")]

UTC_ITEMS = [("08:00", "Zelensky ceasefire offer"),
             ("11:00", "Swiss polls shut"),
             ("15:47", "Cygnus launch"),
             ("19:00", "Spain polls shut"),
             ("21:21", "Shenzhou lands"),
             ("22:00", "Italy win Davis Cup")]

PINS = [(1, -3.7, 40.4, "Madrid"), (2, 56.5, 26.5, "Hormuz"),
        (3, 30.5, 50.4, "Kyiv"), (4, 111.0, 41.0, "Inner Mongolia"),
        (5, 7.4, 46.9, "Bern"), (6, 35.2, 31.8, "Jerusalem"),
        (7, 69.5, 29.9, "Kohlu"), (8, 28.0, 12.0, "W. Kordofan"),
        (9, 25.0, 35.3, "Crete"), (10, 90.4, 23.2, "Shariatpur"),
        (11, 11.3, 44.5, "Bologna"), (12, -78.5, -0.2, "Quito"),
        (13, -80.6, 28.4, "Cape Canaveral")]

# ---------- mini scenes (drawn, one per card) ----------

def scene(d, x0, y0, w, h, kind):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=SKY)
    cx, cy = x0 + w // 2, y0 + h // 2
    if kind == "ballot":
        d.rectangle([x0 + 14, y0 + 8, x0 + w - 14, y0 + h - 4], fill=(240, 235, 220),
                    outline=(120, 110, 90))
        d.rectangle([x0 + w // 2 - 16, y0 + 2, x0 + w // 2 + 16, y0 + 9], fill=(240, 235, 220),
                    outline=(120, 110, 90))
        d.line([x0 + w // 2 - 8, y0 + 5, x0 + w // 2 - 2, y0 + 11, x0 + w // 2 + 9, y0 - 1],
               fill=(21, 110, 88), width=2)
        d.ellipse([x0 + 8, y0 + h - 12, x0 + 18, y0 + h - 2], fill=RED)
        d.ellipse([x0 + w - 18, y0 + h - 12, x0 + w - 8, y0 + h - 2], fill=(31, 78, 121))
    elif kind == "tanker":
        d.rectangle([x0, y0 + h - 10, x0 + w, y0 + h], fill=(46, 90, 130))
        d.rectangle([x0 + 18, y0 + 12, x0 + w - 18, y0 + 24], fill=(90, 40, 40))
        d.rectangle([x0 + 30, y0 + 5, x0 + 44, y0 + 12], fill=(120, 120, 120))
        d.rectangle([x0 + w - 46, y0 + 5, x0 + w - 32, y0 + 12], fill=(120, 120, 120))
        d.ellipse([x0 + w // 2 - 4, y0 + 26, x0 + w // 2 + 4, y0 + 34], fill=(30, 30, 30))
        d.ellipse([x0 + w // 2 - 8, y0 + 27, x0 + w // 2 + 8, y0 + 30], fill=(30, 30, 30))
    elif kind == "dove":
        d.ellipse([x0 + w // 2 - 6, y0 + 14, x0 + w // 2 + 14, y0 + 26], fill=(225, 232, 240),
                  outline=(90, 110, 130), width=1)
        d.polygon([(x0 + w // 2 + 12, y0 + 16), (x0 + w - 16, y0 + 6),
                   (x0 + w - 12, y0 + 20)], fill=(225, 232, 240))
        d.polygon([(x0 + w // 2 - 10, y0 + 16), (x0 + 16, y0 + 4),
                   (x0 + 22, y0 + 20)], fill=(205, 215, 228))
        d.line([x0 + w // 2 + 14, y0 + 18, x0 + w // 2 + 22, y0 + 24], fill=(21, 110, 88), width=2)
        d.ellipse([x0 + w // 2 + 18, y0 + 22, x0 + w // 2 + 24, y0 + 28], fill=(21, 110, 88))
        d.ellipse([x0 + w // 2 + 10, y0 + 17, x0 + w // 2 + 12, y0 + 19], fill=(30, 30, 30))
    elif kind in ("rocket", "launch"):
        d.polygon([(cx, y0 + 2), (cx - 7, y0 + 18), (cx + 7, y0 + 18)], fill=RED)
        d.rectangle([cx - 7, y0 + 16, cx + 7, y0 + 30], fill=(240, 240, 240),
                    outline=(120, 120, 120))
        d.ellipse([cx - 3, y0 + 20, cx + 3, y0 + 26], fill=SKY)
        d.polygon([(cx - 7, y0 + 26), (cx - 13, y0 + 33), (cx - 7, y0 + 31)], fill=RED)
        d.polygon([(cx + 7, y0 + 26), (cx + 13, y0 + 33), (cx + 7, y0 + 31)], fill=RED)
        d.polygon([(cx - 3, y0 + 30), (cx + 3, y0 + 30), (cx, y0 + h - 2)], fill=(230, 140, 40))
    elif kind == "shield":
        d.polygon([(cx, y0 + 3), (cx + 13, y0 + 8), (cx + 13, y0 + 20),
                   (cx, y0 + h - 3), (cx - 13, y0 + 20), (cx - 13, y0 + 8)],
                  fill=(31, 78, 121), outline=(255, 255, 255))
        d.line([cx - 6, y0 + 16, cx - 1, y0 + 22, cx + 7, y0 + 11], fill=(255, 255, 255), width=2)
    elif kind == "mine":
        d.polygon([(x0 + 8, y0 + h - 4), (x0 + w // 2, y0 + 6), (x0 + w - 8, y0 + h - 4)],
                  fill=(110, 95, 70))
        d.rectangle([x0 + w // 2 - 12, y0 + h - 14, x0 + w // 2 + 12, y0 + h - 4],
                    fill=(60, 50, 40))
        d.ellipse([x0 + w - 26, y0 + 4, x0 + w - 12, y0 + 18], fill=(230, 180, 60))
    elif kind == "drone":
        d.ellipse([cx - 10, y0 + 12, cx + 10, y0 + 22], fill=(70, 70, 70))
        d.ellipse([cx - 3, y0 + 15, cx + 3, y0 + 19], fill=RED)
        d.line([cx - 22, y0 + 10, cx - 10, y0 + 14], fill=(70, 70, 70), width=2)
        d.line([cx + 10, y0 + 14, cx + 22, y0 + 10], fill=(70, 70, 70), width=2)
        d.ellipse([cx - 28, y0 + 6, cx - 16, y0 + 12], outline=(70, 70, 70))
        d.ellipse([cx + 16, y0 + 6, cx + 28, y0 + 12], outline=(70, 70, 70))
        d.line([cx - 4, y0 + 22, cx - 8, y0 + h - 4], fill=(176, 32, 32), width=2)
        d.line([cx + 4, y0 + 22, cx + 8, y0 + h - 4], fill=(176, 32, 32), width=2)
    elif kind == "boat":
        d.rectangle([x0, y0 + h - 10, x0 + w, y0 + h], fill=(46, 90, 130))
        d.polygon([(x0 + 20, y0 + h - 10), (x0 + w - 20, y0 + h - 10),
                   (x0 + w - 32, y0 + h - 20), (x0 + 32, y0 + h - 20)], fill=(120, 70, 40))
        d.line([cx, y0 + 4, cx, y0 + h - 20], fill=(60, 60, 60), width=2)
        d.polygon([(cx, y0 + 4), (cx, y0 + 16), (cx + 14, y0 + 16)], fill=(255, 255, 255))
        for i in range(5):
            d.ellipse([x0 + 26 + i * 8, y0 + h - 19, x0 + 31 + i * 8, y0 + h - 14],
                      fill=(30, 30, 30))
    elif kind == "crowd":
        for i, xx in enumerate(range(x0 + 12, x0 + w - 12, 14)):
            d.ellipse([xx, y0 + 8 + (i % 2) * 4, xx + 9, y0 + 17 + (i % 2) * 4],
                      fill=(31, 78, 121) if i % 2 else RED)
            d.rectangle([xx - 1, y0 + 18 + (i % 2) * 4, xx + 10, y0 + h - 4],
                        fill=(31, 78, 121) if i % 2 else RED)
    elif kind == "tennis":
        d.ellipse([cx - 12, y0 + 6, cx + 12, y0 + 30], fill=(190, 220, 60),
                  outline=(255, 255, 255))
        d.arc([cx - 12, y0 + 6, cx + 12, y0 + 30], 300, 60, fill=(255, 255, 255), width=2)
        d.arc([cx - 12, y0 + 6, cx + 12, y0 + 30], 120, 240, fill=(255, 255, 255), width=2)
        d.line([x0 + 6, y0 + h - 6, x0 + w - 6, y0 + h - 6], fill=(255, 255, 255), width=2)
    elif kind == "vote":
        d.rectangle([x0 + w // 2 - 14, y0 + 10, x0 + w // 2 + 14, y0 + h - 6],
                    fill=(150, 110, 60), outline=(90, 65, 30))
        d.rectangle([x0 + w // 2 - 8, y0 + 6, x0 + w // 2 + 8, y0 + 11], fill=(90, 65, 30))
        d.line([x0 + w // 2 - 5, y0 + 20, x0 + w // 2, y0 + 26, x0 + w // 2 + 8, y0 + 14],
               fill=(255, 255, 255), width=2)
        d.ellipse([x0 + 10, y0 + h - 12, x0 + 20, y0 + h - 2], fill=(21, 110, 88))
        d.ellipse([x0 + w - 20, y0 + h - 12, x0 + w - 10, y0 + h - 2], fill=RED)


# ---------- world map (left of hero) ----------

CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-75, 62),
     (-65, 60), (-55, 47), (-70, 42), (-80, 32), (-90, 21), (-97, 16),
     (-105, 20), (-115, 28), (-125, 40), (-125, 49), (-150, 60)],
    [(-80, 10), (-60, 8), (-50, 0), (-35, -8), (-40, -22), (-48, -28),
     (-58, -35), (-70, -40), (-73, -50), (-70, -55), (-75, -30), (-80, -15)],
    [(-10, 36), (-9, 43), (0, 46), (-2, 49), (5, 53), (8, 57), (18, 56),
     (21, 55), (28, 60), (30, 70), (40, 68), (45, 60), (40, 52), (30, 46),
     (28, 44), (23, 40), (18, 40), (12, 44), (8, 44), (3, 42), (-2, 37)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28),
     (43, 12), (51, 11), (48, 0), (40, -10), (35, -18), (30, -26),
     (20, -35), (15, -30), (12, -18), (9, -1), (9, 4), (-8, 5)],
    [(40, 68), (60, 70), (75, 73), (100, 77), (130, 72), (160, 70),
     (178, 65), (170, 60), (162, 55), (158, 50), (142, 45), (140, 40),
     (130, 42), (127, 35), (122, 30), (120, 25), (110, 20), (105, 10),
     (100, 8), (95, 15), (90, 22), (85, 20), (80, 15), (75, 10),
     (70, 20), (60, 25), (55, 28), (50, 30), (48, 38), (42, 42), (40, 50)],
    [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32), (137, -35),
     (142, -38), (147, -39), (150, -37), (153, -27), (146, -19), (142, -11),
     (135, -12), (130, -13), (122, -14), (114, -20)],
]


def lonlat(x0, y0, w, h, lon, lat):
    return (x0 + (lon + 180.0) / 360.0 * w, y0 + (75.0 - lat) / 130.0 * h)


def draw_map(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=SKY)
    for poly in CONTINENTS:
        pts = [lonlat(x0, y0, w, h, lo, la) for lo, la in poly]
        d.polygon(pts, fill=LAND, outline=LANDLINE)
    for num, lon, lat, _name in PINS:
        px, py = lonlat(x0, y0, w, h, lon, lat)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=(255, 255, 255), width=1)
        t = str(num)
        tw = d.textlength(t, font=F_PIN)
        d.text((px - tw / 2, py - 6), t, font=F_PIN, fill=(255, 255, 255))

# ---------- layout ----------

def badge(d, x, y, label):
    w_ = d.textlength(label, font=F_BADGE) + 10
    d.rectangle([x, y, x + w_, y + 13], fill=BADGE[label])
    d.text((x + 5, y + 2), label, font=F_BADGE, fill=(255, 255, 255))
    return w_


def draw_hero(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=PAPER, outline=LINE)
    # scene panel: parliament + seat semicircle (left third of hero)
    sx, sy, sw, sh = x0 + 8, y0 + 26, 190, 142
    d.rectangle([sx, sy, sx + sw, sy + sh], fill=SKY)
    cx, cy, r = sx + sw // 2, sy + sh - 52, 52
    segs = [("PP + UPN 134", 134, (31, 78, 121)), ("Vox 52", 52, (46, 139, 87)),
            ("PSOE 116", 116, (176, 32, 32)), ("Others 48", 48, (150, 150, 150))]
    ang = 180.0
    for _name, seats, col in segs:
        span = 180.0 * seats / 350.0
        d.pieslice([cx - r, cy - r, cx + r, cy + r], ang, ang + span, fill=col)
        ang += span
    d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=(255, 255, 255))
    d.text((cx - 15, cy - 11), "186", font=font("DejaVuSans-Bold.ttf", 20), fill=NAVY)
    # parliament columns
    base = sy + sh
    d.rectangle([sx + 8, base - 34, sx + sw - 8, base - 30], fill=(120, 110, 90))
    for i in range(5):
        colx = sx + 22 + i * 30
        d.rectangle([colx, base - 28, colx + 10, base - 2], fill=(200, 190, 165))
        d.rectangle([colx - 2, base - 32, colx + 12, base - 28], fill=(200, 190, 165))
    d.rectangle([sx + 8, base - 4, sx + sw - 8, base], fill=(120, 110, 90))
    # turnout callout strip across hero bottom
    d.rectangle([x0, y0 + 170, x0 + w, y0 + h], fill=NAVY)
    d.text((x0 + 8, y0 + 173), "Reports: turnout over 79%, highest since 1982",
           font=F_SRC, fill=(255, 255, 255))
    # text (right of scene)
    tx = sx + sw + 12
    tw = x0 + w - 10 - tx
    d.text((tx, y0 + 6), "MADRID · EUROPE · ELECTION", font=F_HERO_K, fill=RED)
    badge(d, x0 + w - 78, y0 + 5, "OFFICIAL")
    y = y0 + 24
    y = text_lines(d, tx, y, wrap(d, "Spain's right wins 186 of 350 seats; Sánchez concedes",
                                  F_HERO_H, tw), F_HERO_H, INK, 26)
    y += 2
    d.text((tx, y), "SEATS IN CONGRESS · 99.7% COUNTED · INTERIOR MINISTRY",
           font=F_SMALL, fill=MUTED)
    y += 15
    y = text_lines(d, tx, y, wrap(d, "PP 132 + UPN 2  ·  Vox 52  ·  Others 48  ·  PSOE 116",
                                  F_HERO_B, tw), F_HERO_B, INK, 15)
    y = text_lines(d, tx, y, wrap(d, "PP + ally UPN + Vox = 186 of 350 seats, a majority is 176.",
                                  F_HERO_B, tw), F_HERO_B, INK, 15)
    y += 2
    y = text_lines(d, tx, y, wrap(d, "WHY IT MATTERS: Ends Sánchez's 8 years in power. "
                                  "Congress meets 23 Dec. 19:00 UTC polls close.",
                                  F_HERO_B, tw), F_HERO_B, INK, 15)
    d.text((tx, y + 3), "Interior Ministry · RTÉ · CNN · France 24",
           font=F_HERO_S, fill=MUTED)


def draw_card(d, x0, y0, w, h, c):
    num, place, region, topic, bdg, head, body, src, callout, kind = c
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=PAPER, outline=LINE)
    # number chip + scene strip (scene art kept in centre band so the
    # badge (top right) and callout (bottom right) never cover it)
    d.rectangle([x0, y0, x0 + w, y0 + 34], fill=SKY)
    scene(d, x0 + 26, y0 + 1, w - 106, 32, kind)
    d.ellipse([x0 + 3, y0 + 3, x0 + 21, y0 + 21], fill=NAVY, outline=(255, 255, 255), width=1)
    t = str(num)
    tw = d.textlength(t, font=F_PIN)
    d.text((x0 + 12 - tw / 2, y0 + 6), t, font=F_PIN, fill=(255, 255, 255))
    bw = badge(d, x0 + w - 8 - (d.textlength(bdg, font=F_BADGE) + 10), y0 + 4, bdg)
    cw = d.textlength(callout, font=F_CALLOUT) + 8
    d.rectangle([x0 + w - 8 - cw, y0 + 19, x0 + w - 8, y0 + 31], fill=(255, 255, 255))
    d.text((x0 + w - 4 - cw, y0 + 21), callout, font=F_CALLOUT, fill=NAVY)
    y = y0 + 37
    d.text((x0 + 6, y), "%s · %s" % (region, place), font=F_KICK, fill=RED)
    y += 11
    y = text_lines(d, x0 + 6, y, wrap(d, head, F_HEAD, w - 12), F_HEAD, INK, 14)
    y += 1
    y = text_lines(d, x0 + 6, y, wrap(d, body, F_BODY, w - 12), F_BODY, (60, 58, 52), 11)
    d.text((x0 + 6, y0 + h - 10), src, font=F_SRC, fill=MUTED)


def main():
    im = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(im)
    # utility bar
    d.rectangle([0, 0, W, 20], fill=NAVY)
    d.text((8, 4), "THE WORLD IN ONE DAY", font=F_UTIL, fill=GOLD)
    rt = "SUNDAY 29 NOVEMBER 2026 · ALL HAPPENED OR FIRST REPORTED"
    d.text((W - 8 - d.textlength(rt, font=F_UTIL2), 4), rt, font=F_UTIL2, fill=(255, 255, 255))
    # masthead (dark navy block)
    d.rectangle([0, 20, W, 124], fill=NAVY)
    d.rectangle([0, 20, W, 21], fill=GOLD)
    hdr = "43 STORIES · 12 REGIONS · 13 DRAWN SCENES"
    d.text(((W - d.textlength(hdr, font=F_SMALL)) / 2, 26), hdr, font=F_SMALL, fill=GOLD)
    title = "Sunday 29 November 2026"
    d.text(((W - d.textlength(title, font=F_TITLE)) / 2, 40), title, font=F_TITLE,
           fill=(255, 255, 255))
    deck = "Spain swings right, Iran claims 3 tankers hit Hormuz mines, Zelensky offers a front-line ceasefire"
    d.text(((W - d.textlength(deck, font=F_DECK)) / 2, 96), deck, font=F_DECK,
           fill=(255, 200, 200))
    # UTC strip
    d.rectangle([0, 124, W, 146], fill=(255, 255, 255), outline=LINE)
    parts, x = [], 8
    d.text((8, 130), "SUNDAY IN UTC", font=F_UTIL, fill=NAVY)
    x = 8 + d.textlength("SUNDAY IN UTC", font=F_UTIL) + 10
    for tm, label in UTC_ITEMS:
        seg = tm + " " + label
        d.text((x, 130), tm, font=F_UTCB, fill=RED)
        d.text((x + d.textlength(tm + " ", font=F_UTCB), 130), label, font=F_UTC, fill=INK)
        x += d.textlength(seg, font=F_UTC) + 16
    # hero row: map LEFT, Spain RIGHT
    d.text((8, 150), "WHERE IT HAPPENED", font=F_MAPT, fill=NAVY)
    d.text((200, 150), "pins = picture numbers", font=F_MAPL, fill=MUTED)
    draw_map(d, 8, 164, 307, 140)
    # map legend: all 13 pins, two columns x 3 short lines under the map
    leg = [("1 Madrid · 2 Hormuz · 3 Kyiv", "8 W. Kordofan · 9 Crete"),
           ("4 Inner Mongolia · 5 Bern", "10 Shariatpur · 11 Bologna"),
           ("6 Jerusalem · 7 Kohlu", "12 Quito · 13 Canaveral")]
    for i, (lft, rgt) in enumerate(leg):
        d.text((8, 306 + i * 9), lft, font=F_MAPL, fill=INK)
        d.text((162, 306 + i * 9), rgt, font=F_MAPL, fill=INK)
    # hero card
    draw_hero(d, 321, 146, 695, 185)
    # KPI strip
    ky = 331
    d.rectangle([0, ky, W, ky + 50], fill=NAVY2)
    seg_w = W / 6
    for i, (num, label) in enumerate(KPIS):
        cx = seg_w * i + seg_w / 2
        d.text((cx - d.textlength(num, font=F_KPI_N) / 2, ky + 5), num, font=F_KPI_N,
               fill=GOLD)
        d.text((cx - d.textlength(label, font=F_KPI_L) / 2, ky + 30), label, font=F_KPI_L,
               fill=(255, 255, 255))
        if i:
            d.line([seg_w * i, ky + 8, seg_w * i, ky + 42], fill=(90, 110, 140))
    # region pills
    py = 381
    d.rectangle([0, py, W, py + 20], fill=(255, 255, 255))
    x = 8
    for name, n in PILLS:
        seg = "%s %d" % (name, n)
        d.text((x, py + 5), seg, font=F_PILL, fill=NAVY)
        x += d.textlength(seg, font=F_PILL) + 5
        d.text((x, py + 5), "·", font=F_PILL, fill=MUTED)
        x += d.textlength("·", font=F_PILL) + 5
    # cards 2-13: 3 rows x 4
    cw, ch, gap = 247, 112, 6
    x0, y0 = 9, 401
    for i, c in enumerate(CARDS):
        r, col = divmod(i, 4)
        draw_card(d, x0 + col * (cw + gap), y0 + r * (ch + gap), cw, ch, c)
    # ALSO list
    ay = 749
    d.text((8, ay), "ALSO ON SUNDAY 29 NOVEMBER", font=F_ALSO_H, fill=NAVY)
    d.text((8 + d.textlength("ALSO ON SUNDAY 29 NOVEMBER ", font=F_ALSO_H), ay),
           "30 more stories, each with its source", font=F_ALSO, fill=MUTED)
    d.line([8, ay + 15, W - 8, ay + 15], fill=RED, width=1)
    col_w = (W - 16) // 2
    for i, (num, txt, src) in enumerate(BRIEFS):
        col, row = divmod(i, 15)
        bx = 8 + col * col_w
        by = ay + 19 + row * 12
        d.text((bx, by), "%d. %s" % (num, txt), font=F_ALSO, fill=INK)
        d.text((bx + col_w - 8 - d.textlength("(%s)" % src, font=F_ALSO), by),
               "(%s)" % src, font=F_ALSO, fill=MUTED)
    # DATE CHECK
    dy = 953
    d.rectangle([8, dy, W - 8, dy + 34], outline=RED, width=2)
    d.text((14, dy + 4), "DATE CHECK", font=F_DATEB, fill=RED)
    d.text((14 + d.textlength("DATE CHECK  ", font=F_DATEB), dy + 4),
           "Not Sunday's news — Sat 28: Taiwan local elections · Victoria votes · "
           "Kunar blast · Myanmar air strikes · LA quake · Libertadores final · "
           "Falklands ruling.", font=F_DATE, fill=INK)
    d.text((14, dy + 19), "Not yet happened — Mon 30: Duterte ICC trial opens.",
           font=F_DATE, fill=INK)
    # footer
    fy = 991
    d.text((8, fy), "OFFICIAL", font=F_DATEB, fill=BADGE["OFFICIAL"])
    d.text((8 + d.textlength("OFFICIAL ", font=F_DATEB), fy),
           "an authority's word  ·  ", font=F_FOOT, fill=INK)
    x = 8 + d.textlength("OFFICIAL an authority's word  ·  ", font=F_FOOT)
    d.text((x, fy), "CONFIRMED", font=F_DATEB, fill=BADGE["CONFIRMED"])
    x += d.textlength("CONFIRMED ", font=F_DATEB)
    d.text((x, fy), "2+ outlets  ·  ", font=F_FOOT, fill=INK)
    x += d.textlength("2+ outlets  ·  ", font=F_FOOT)
    d.text((x, fy), "REPORTED", font=F_DATEB, fill=BADGE["REPORTED"])
    x += d.textlength("REPORTED ", font=F_DATEB)
    d.text((x, fy), "witnesses or one outlet  ·  ", font=F_FOOT, fill=INK)
    x += d.textlength("witnesses or one outlet  ·  ", font=F_FOOT)
    d.text((x, fy), "CLAIM", font=F_DATEB, fill=BADGE["CLAIM"])
    x += d.textlength("CLAIM ", font=F_DATEB)
    d.text((x, fy), "one side, unverified", font=F_FOOT, fill=INK)
    d.text((8, fy + 14), "Times are UTC. \u2018Sun 29 Nov\u2019 = hour not reported · all scenes are drawn.",
           font=F_FOOT, fill=MUTED)
    im.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, im.size)


if __name__ == "__main__":
    main()
