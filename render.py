#!/usr/bin/env python3
"""Render the news-image-20261129 entry: one dense front page summing up
Sunday 29 November 2026. Written fresh for this entry. Pillow is used only
at build time; main.py ships the finished PNG with the standard library."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (246, 241, 227)
INK = (18, 33, 61)
NAVY = (16, 30, 58)
RED = (166, 28, 28)
GOLD = (201, 162, 39)
GREEN = (30, 107, 58)
BLUE = (29, 78, 137)
GRAY = (90, 90, 82)
LIGHT = (233, 227, 210)
SAND = (224, 205, 160)
SEA = (24, 48, 84)

FD = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FD + "DejaVuSerif-Bold.ttf"
SERIF = FD + "DejaVuSerif.ttf"
SANS_B = FD + "DejaVuSans-Bold.ttf"
SANS = FD + "DejaVuSans.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def center(draw, cx, y, text, fnt, fill):
    draw.text((cx - draw.textlength(text, font=fnt) / 2, y), text, font=fnt, fill=fill)

def tag_color(tag):
    return {"OFFICIAL": GREEN, "CONFIRMED": BLUE, "REPORTED": (176, 124, 12),
            "CLAIM": RED}.get(tag, GRAY)

# ---------------------------------------------------------------- data
LEADS = [
    {
        "num": "01", "art": "spain", "kicker": "MADRID  ·  ELECTION RESULT",
        "tag": "OFFICIAL",
        "bar": "PP + VOX: 184 OF 350 SEATS  ·  176 NEEDED",
        "headline": "Spain's right wins a majority",
        "deck": "PP 132, Vox 52, Socialists 116, nearly all counted. Sánchez concedes after eight years.",
        "why": "WHY  Turnout highest in decades; far right nears power.",
        "src": "SOURCES  Interior Ministry count · MercoPress · Guardian · DW",
    },
    {
        "num": "02", "art": "hormuz", "kicker": "STRAIT OF HORMUZ  ·  WAR AT SEA",
        "tag": "CLAIM",
        "bar": "3 TANKERS HIT, IRAN'S GUARDS CLAIM",
        "headline": "Iran: mines hit three tankers",
        "deck": "Guards say a supertanker blew up off Khasab, then a second and a third by evening. No ship named.",
        "why": "WHY  No outside check. The US disabled a blockade runner.",
        "src": "SOURCES  IRGC via IRIB · Anadolu · WANA · CNBC",
    },
    {
        "num": "03", "art": "ukraine", "kicker": "KYIV  ·  WAR IN UKRAINE",
        "tag": "REPORTED",
        "bar": "'STOP WHERE WE ARE': TRUCE OFFER",
        "headline": "Zelensky offers a ceasefire",
        "deck": "'Stop where we are … a very big compromise', he tells Al Jazeera. Kyiv: 101 of 140 drones downed.",
        "why": "WHY  Russia says 1,246 drones downed; strikes kill at least 10.",
        "src": "SOURCES  Al Jazeera via Anadolu · Ukraine Air Force · Reuters",
    },
]

SMALL = [
    {"num": "04", "art": "pakistan", "kicker": "RIYADH · DEFENCE PACT",
     "tag": "CONFIRMED", "headline": "Pakistan sends troops to Saudi Arabia",
     "deck": "First troops under the August pact, after Jeddah strikes.",
     "src": "DW · NPR"},
    {"num": "05", "art": "gaza", "kicker": "GAZA · STABILISATION FORCE",
     "tag": "CONFIRMED", "headline": "Israel backs pilot Gaza force",
     "deck": "Cabinet backs a first test; UN condemns 2 MSF staff deaths.",
     "src": "Reuters · F24 · UN News"},
    {"num": "06", "art": "israel", "kicker": "JERUSALEM · POLITICS",
     "tag": "REPORTED", "headline": "Eisenkot turns down Netanyahu",
     "deck": "Rejects a rotation offer; no more talks. 48 of 120 seats.",
     "src": "AJ · France 24"},
    {"num": "07", "art": "myanmar", "kicker": "SHAN · AIR STRIKES",
     "tag": "REPORTED", "headline": "Airstrikes kill 60 or more",
     "deck": "Bombs hit a wedding and villages in Shan, Rakhine and Magway.",
     "src": "AFP via The Hindu · Radio Dabanga"},
    {"num": "08", "art": "binance", "kicker": "CRYPTO · HACK",
     "tag": "REPORTED", "headline": "Binance hack blamed on North Korea",
     "deck": "About $6.3B taken in minutes. The WLFI token fell by half.",
     "src": "Wire reports"},
    {"num": "09", "art": "taiwan", "kicker": "TAIPEI · VOTE",
     "tag": "OFFICIAL", "headline": "Taiwan voters end nuclear-free rule",
     "deck": "DPP gains; KMT holds Taipei; nuclear-free rule ends.",
     "src": "Wire reports"},
    {"num": "10", "art": "ebola", "kicker": "KINSHASA · EBOLA",
     "tag": "OFFICIAL", "headline": "Ebola deaths pass 6,000",
     "deck": "DR Congo toll passes 6,000; Uganda starts a first mRNA trial.",
     "src": "Reuters · AFP"},
    {"num": "11", "art": "georgia", "kicker": "TBILISI · PROTEST",
     "tag": "REPORTED", "headline": "Tbilisi rallies for the EU path",
     "deck": "Tens of thousands march, two years after the EU bid stalled.",
     "src": "Wire reports"},
    {"num": "12", "art": "swiss", "kicker": "BERN · REFERENDUM",
     "tag": "OFFICIAL", "headline": "Swiss ease arms exports",
     "deck": "54.3% yes on a 48% turnout; loud fireworks curbed too.",
     "src": "DW · AFP · Reuters"},
    {"num": "13", "art": "france", "kicker": "PARIS · CREDIT",
     "tag": "OFFICIAL", "headline": "S&P cuts France's outlook",
     "deck": "Outlook cut to negative; the A+ grade is kept.",
     "src": "Wire reports"},
    {"num": "14", "art": "bank", "kicker": "INDIANA · BANK FAILURE",
     "tag": "OFFICIAL", "headline": "Biggest US bank failure since 2024",
     "deck": "United Fidelity Bank shut down; $5.9B in assets.",
     "src": "Wire reports"},
    {"num": "15", "art": "ecuador", "kicker": "QUITO · FLOODS",
     "tag": "REPORTED", "headline": "El Niño floods hit Ecuador",
     "deck": "34 dead since late August; floods also hit Peru.",
     "src": "Wire reports"},
]

# (number, city, headline, outlet) — every item happened 29 Nov 2026.
BRIEFS = [
    (16, "London", "Measles deaths hit a record low", "WHO"),
    (17, "London", "Welfare systems offline after a hack", "DWP"),
    (18, "Washington", "Nvidia chips at a site tied to Huang", "Wire"),
    (19, "Vienna", "OPEC+ set to hold oil output steady", "Wire"),
    (20, "Doha", "Qatar LNG recovery falls short", "Wire"),
    (21, "Paris", "Ministers to vote on €10B spaceflight plan", "Wire"),
    (22, "Dhaka", "2 die in clashes ahead of Hasina's return", "Wire"),
    (23, "Khartoum", "Drone strikes kill 14 in West Kordofan", "Wire"),
    (24, "Crete", "About 2,000 migrants reach Crete in a day", "Wire"),
    (25, "Beijing", "China says reunification cannot be stopped", "Wire"),
    (26, "Pyongyang", "Kim may visit China in early December", "Wire"),
    (27, "Kohlu", "11 coal miners abducted and killed", "AJ · PTI"),
    (28, "London", "France win first Nations title, 40–34", "Wire"),
    (29, "Bologna", "Italy win Davis Cup, fourth year in a row", "Wire"),
    (30, "Lusail", "Antonelli wins Qatar Grand Prix", "Wire"),
    (31, "Leverkusen", "Leverkusen beat Dortmund 2–1", "Wire"),
    (32, "Barcelona", "Beat Deportivo 5–1; Raphinha treble", "Wire"),
    (33, "Dubai", "Fiji win Dubai Sevens men's title", "Wire"),
    (34, "Sydney", "England win T20 series over Australia, 3–1", "Wire"),
    (35, "Brentford", "Man Utd lose 4–0 at Brentford", "Wire"),
    (36, "Space", "Webb finds a near-pristine galaxy", "Wire"),
    (37, "Benghazi", "Russian flotilla turns back after a hit", "Wire"),
    (38, "Washington", "Hackers reach the Air Force cloud", "Wire"),
    (39, "San Francisco", "OpenAI countersues Apple", "Wire"),
    (40, "Johannesburg", "Mashaba elected mayor in ANC deal", "Wire"),
    (41, "Aden", "Marsa Virgo seized off Yemen, then left", "Wire"),
    (42, "Riyadh", "Saudi Arabia reshapes Vision 2030 spending", "Wire"),
    (43, "Incheon", "Two ships collide off S. Korea", "Wire"),
    (44, "Tegucigalpa", "Bus crash kills at least nine", "Wire"),
    (45, "Hong Kong", "Warehouse fire in Tsing Yi", "Wire"),
    (46, "Vientiane", "Laos leaves the UN least developed list", "Wire"),
    (47, "Jakarta", "Boy, 12, pulled from a 30m borehole", "Wire"),
    (48, "Tokyo", "Births rise for the first time in 11 years", "Wire"),
    (49, "Lagos", "Dangote refinery plans a $47B IPO", "Wire"),
    (50, "Valencia", "Márquez ends MotoGP career in 2nd place", "Wire"),
    (51, "Mexico City", "Albanese in Mexico after entry bar", "Wire"),
    (52, "Brussels", "Google told to halt data centre work", "Wire"),
    (53, "Tehran", "Iran's currency hits 3m rials per dollar, a low", "Wire"),
    (54, "Washington", "US builds 10% of power lines needed", "Wire"),
    (55, "New York", "Protein found that brakes nerve regrowth", "Wire"),
]

STATS = [
    ("184", "of 350 seats\nfor PP and Vox"),
    ("3", "tankers mined,\nIran claims"),
    ("101", "of 140 drones\ndowned (Kyiv)"),
    ("11", "coal miners\nshot dead"),
    ("54.3%", "Swiss yes:\narms exports"),
    ("$6.3B", "Binance hack,\nblamed on N. Korea"),
]

REGIONS = [("Europe", 16), ("E. Eur", 1), ("MidEast", 8), ("S. Asia", 3),
           ("E. Asia", 6), ("SE Asia", 3), ("Oceania", 2), ("LatAm", 3),
           ("N. Am", 6), ("Africa", 4), ("S. Africa", 1), ("Space", 1),
           ("Markets", 1)]

TIMELINE = [("11:00", "Swiss polls close"), ("19:00", "Spain's polls close"),
            ("21:21", "Shenzhou-23 lands"), ("23:26", "Sánchez concedes")]

# map pins: (story number, lon, lat, dx, dy) — dx/dy nudge the label.
PINS = [
    ("01", -3.7, 40.4, -14, 8), ("02", 56.5, 26.5, 4, 8), ("03", 30.5, 50.5, 4, -4),
    ("04", 39.0, 21.0, 4, 6), ("05", 34.5, 31.5, -16, 8), ("06", 35.2, 31.8, 6, 8),
    ("07", 96.0, 21.0, 4, 6), ("09", 121.0, 25.0, 4, 6), ("10", 15.3, -4.3, 4, 6),
    ("11", 44.8, 41.7, 4, -8), ("12", 7.4, 46.9, -12, -10), ("13", 2.3, 48.9, -12, 6),
    ("14", -86.0, 40.0, -14, 6), ("15", -78.5, -0.2, -14, 6),
]

# ---------------------------------------------------------------- scenes
def scene_spain(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(20, 42, 78))
    cx, cy, r = x + w // 2, y + h - 8, 78
    import math
    # hemicycle: PP blue 132, Vox green 52, PSOE red 116, others grey 40, broad 10
    seats = [(31, 90, 180)] * 132 + [(30, 120, 60)] * 52 + [(190, 40, 40)] * 116 \
        + [(120, 120, 120)] * 40 + [(150, 90, 170)] * 10
    n = len(seats)
    for i, c in enumerate(seats):
        ang = math.pi * (1 - (i + 0.5) / n)
        rr = r - 14 if i % 3 else r - 2
        px = cx + rr * math.cos(ang)
        py = cy - rr * math.sin(ang) * 0.72
        d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=c)
    d.text((x + 30, y + 6), "176 = MAJORITY", font=font(SANS_B, 11), fill=(255, 255, 255))
    d.text((x + w - 52, y + 6), "184", font=font(SANS_B, 20), fill=GOLD)

def scene_hormuz(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(12, 24, 44))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(18, 52, 96))
    for i in range(4):
        d.line([x, y + h * 0.66 + i * 6, x + w, y + h * 0.66 + i * 6], fill=(60, 110, 180), width=1)
    # tanker hull
    d.rectangle([x + 30, y + 52, x + w - 30, y + 74], fill=(40, 40, 44))
    d.rectangle([x + w - 96, y + 30, x + w - 44, y + 52], fill=(60, 60, 66))
    d.rectangle([x + 52, y + 38, x + 88, y + 52], fill=(60, 60, 66))
    # flames
    for fx, fh in [(x + 60, 26), (x + 150, 34), (x + 240, 24)]:
        d.polygon([(fx, y + 52), (fx + 12, y + 52 - fh), (fx + 24, y + 52)], fill=(230, 120, 20))
        d.polygon([(fx + 6, y + 52), (fx + 12, y + 52 - fh + 12), (fx + 18, y + 52)], fill=(245, 200, 40))
    # mines
    for mx, my in [(x + 24, y + 82), (x + w - 30, y + 86)]:
        d.ellipse([mx - 5, my - 5, mx + 5, my + 5], fill=(20, 20, 20), outline=(200, 200, 200))
        d.line([mx - 8, my, mx + 8, my], fill=(200, 200, 200), width=1)
        d.line([mx, my - 8, mx, my + 8], fill=(200, 200, 200), width=1)

def scene_ukraine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(10, 16, 34))
    for sx, sy in [(x + 30, y + 12), (x + 90, y + 24), (x + 160, y + 10), (x + 230, y + 20),
                   (x + 280, y + 14), (x + 60, y + 34), (x + 200, y + 30)]:
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(255, 255, 255))
    # skyline
    for bx, bw, bh in [(x + 10, 34, 26), (x + 52, 26, 40), (x + 86, 40, 22), (x + 134, 30, 34),
                       (x + 172, 44, 20), (x + 224, 28, 30), (x + 260, 38, 24)]:
        d.rectangle([bx, y + h - bh, bx + bw, y + h], fill=(30, 38, 60))
        for wy in range(y + h - bh + 5, y + h - 4, 8):
            for wx in range(bx + 5, bx + bw - 4, 9):
                d.rectangle([wx, wy, wx + 3, wy + 4], fill=(245, 200, 60))
    # drones
    for dx, dy in [(x + 70, y + 22), (x + 170, y + 16), (x + 250, y + 30)]:
        d.line([dx - 8, dy, dx + 8, dy], fill=(255, 220, 100), width=2)
        d.line([dx, dy - 5, dx, dy + 5], fill=(255, 220, 100), width=2)
        d.ellipse([dx - 2, dy - 2, dx + 2, dy + 2], fill=(255, 80, 40))

def scene_pakistan(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 186, 130))
    d.rectangle([x, y + h - 22, x + w, y + h], fill=(150, 110, 60))
    d.polygon([(x + 8, y + h - 22), (x + 30, y + 8), (x + 52, y + h - 22)], fill=(120, 90, 50))
    d.polygon([(x + 40, y + h - 22), (x + 58, y + 20), (x + 76, y + h - 22)], fill=(100, 76, 42))
    # flag pole + green flag
    d.line([x + w - 18, y + 8, x + w - 18, y + h - 22], fill=(40, 40, 40), width=2)
    d.polygon([(x + w - 18, y + 8), (x + w - 2, y + 14), (x + w - 18, y + 20)], fill=(20, 90, 50))
    d.ellipse([x + w - 16, y + 12, x + w - 12, y + 16], fill=(255, 255, 255))

def scene_gaza(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(190, 205, 225))
    for bx, bw, bh in [(x + 4, 16, 26), (x + 24, 14, 34), (x + 42, 18, 22)]:
        d.rectangle([bx, y + h - bh, bx + bw, y + h], fill=(120, 125, 135))
    # white flag with blue emblem
    d.line([x + w - 14, y + 6, x + w - 14, y + h - 8], fill=(60, 60, 60), width=2)
    d.rectangle([x + w - 14, y + 6, x + w - 2, y + 22], fill=(255, 255, 255), outline=(40, 80, 160))
    d.ellipse([x + w - 11, y + 10, x + w - 5, y + 16], outline=(40, 80, 160), width=1)
    # helmet
    d.pieslice([x + 8, y + 34, x + 34, y + 56], 180, 360, fill=(40, 80, 160))

def scene_israel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 220, 200))
    d.rectangle([x + 8, y + 26, x + w - 8, y + 32], fill=(90, 90, 84))
    for cx in range(x + 14, x + w - 10, 12):
        d.rectangle([cx, y + 32, cx + 6, y + h - 10], fill=(120, 118, 108))
    d.rectangle([x + 8, y + h - 10, x + w - 8, y + h - 6], fill=(90, 90, 84))
    d.rectangle([x + w - 26, y + 8, x + w - 6, y + 18], fill=(200, 60, 60))
    d.text((x + w - 24, y + 9), "✕", font=font(SANS_B, 10), fill=(255, 255, 255))

def scene_myanmar(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 170, 120))
    d.polygon([(x, y + h), (x + 22, y + 18), (x + 44, y + h)], fill=(110, 80, 50))
    d.polygon([(x + 36, y + h), (x + 56, y + 26), (x + 76, y + h)], fill=(90, 66, 42))
    for hx, hy in [(x + 10, y + 40), (x + 34, y + 48), (x + 52, y + 40)]:
        d.polygon([(hx, hy), (hx + 7, hy - 10), (hx + 14, hy)], fill=(150, 60, 40))
        d.rectangle([hx + 2, hy, hx + 12, hy + 10], fill=(120, 85, 50))
    for sx, sy in [(x + 14, y + 30), (x + 44, y + 34), (x + 60, y + 28)]:
        d.ellipse([sx, sy, sx + 10, sy + 16], fill=(120, 120, 120))

def scene_binance(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 20, 30))
    d.ellipse([x + 12, y + 10, x + 44, y + 42], fill=(240, 185, 11))
    d.text((x + 22, y + 16), "B", font=font(SANS_B, 22), fill=(16, 20, 30))
    d.line([x + 46, y + 14, x + w - 8, y + 40], fill=(220, 50, 40), width=3)
    d.polygon([(x + w - 8, y + 40), (x + w - 18, y + 38), (x + w - 10, y + 48)], fill=(220, 50, 40))
    for i, yy in enumerate(range(y + 48, y + h - 4, 6)):
        d.line([x + 10, yy, x + 10 + (i % 3) * 12 + 8, yy], fill=(60, 120, 90), width=1)

def scene_taiwan(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(210, 225, 235))
    d.rectangle([x + 12, y + 30, x + 52, y + h - 8], fill=(40, 80, 140))
    d.rectangle([x + 24, y + 26, x + 40, y + 30], fill=(20, 20, 20))
    d.rectangle([x + 8, y + 8, x + 30, y + 26], fill=(255, 255, 255), outline=(40, 40, 40))
    d.line([x + 12, y + 20, x + 16, y + 24], fill=(20, 120, 50), width=2)
    d.line([x + 16, y + 24, x + 26, y + 12], fill=(20, 120, 50), width=2)
    d.ellipse([x + 46, y + 8, x + 62, y + 24], fill=(200, 40, 40))
    d.text((x + 50, y + 10), "✓", font=font(SANS_B, 12), fill=(255, 255, 255))

def scene_ebola(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(225, 235, 225))
    d.rectangle([x + 10, y + 14, x + 22, y + h - 10], fill=(200, 220, 240), outline=(60, 60, 60))
    d.rectangle([x + 10, y + 34, x + 22, y + h - 10], fill=(90, 160, 220))
    d.rectangle([x + 13, y + 8, x + 19, y + 14], fill=(60, 60, 60))
    d.rectangle([x + 34, y + 10, x + w - 8, y + 26], fill=(255, 255, 255), outline=(200, 40, 40))
    d.text((x + 38, y + 12), "6,000+", font=font(SANS_B, 11), fill=(200, 40, 40))
    d.line([x + 40, y + 44, x + 58, y + 44], fill=(40, 120, 60), width=2)
    d.line([x + 49, y + 35, x + 49, y + 53], fill=(40, 120, 60), width=2)

def scene_georgia(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 50, 110))
    for i in range(12):
        import math
        ang = math.pi * 2 * i / 12
        sx = x + w // 2 + 20 * math.cos(ang)
        sy = y + 22 + 12 * math.sin(ang)
        d.polygon([(sx, sy - 3), (sx + 1, sy - 1), (sx + 3, sy), (sx + 1, sy + 1),
                   (sx, sy + 3), (sx - 1, sy + 1), (sx - 3, sy), (sx - 1, sy - 1)],
                  fill=(245, 210, 60))
    for i in range(14):
        cx = x + 6 + (i % 7) * 9
        cy = y + h - 16 - (i // 7) * 8
        d.ellipse([cx, cy, cx + 5, cy + 5], fill=(240, 240, 230))

def scene_swiss(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 30, 30))
    d.rectangle([x + w // 2 - 4, y + 10, x + w // 2 + 4, y + 40], fill=(255, 255, 255))
    d.rectangle([x + 12, y + 22, x + w - 12, y + 30], fill=(255, 255, 255))
    d.rectangle([x + 6, y + h - 20, x + w - 6, y + h - 6], fill=(255, 255, 255), outline=(120, 120, 120))
    d.text((x + 10, y + h - 19), "JA  54.3%", font=font(SANS_B, 10), fill=(20, 20, 20))

def scene_france(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(235, 230, 215))
    d.line([x + 8, y + 16, x + 22, y + 26, x + 36, y + 22, x + 52, y + 40, x + w - 8, y + 48],
           fill=(200, 40, 40), width=3)
    for px, py in [(x + 8, y + 16), (x + 22, y + 26), (x + 36, y + 22), (x + 52, y + 40), (x + w - 8, y + 48)]:
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(20, 40, 90))
    d.text((x + 8, y + h - 18), "A+", font=font(SANS_B, 16), fill=(20, 40, 90))
    d.text((x + 34, y + h - 14), "outlook: negative", font=font(SANS, 10), fill=(90, 90, 80))

def scene_bank(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(220, 215, 195))
    d.polygon([(x + 8, y + 18), (x + w // 2, y + 6), (x + w - 8, y + 18)], fill=(90, 90, 84))
    for cx in range(x + 12, x + w - 8, 12):
        d.rectangle([cx, y + 20, cx + 6, y + h - 16], fill=(120, 118, 108))
    d.rectangle([x + 8, y + h - 16, x + w - 8, y + h - 12], fill=(90, 90, 84))
    d.rectangle([x + 12, y + h - 12, x + w - 12, y + h - 2], fill=(200, 40, 40))
    d.text((x + 16, y + h - 11), "CLOSED", font=font(SANS_B, 9), fill=(255, 255, 255))

def scene_ecuador(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(170, 190, 205))
    for i in range(3):
        d.line([x, y + 8 + i * 4, x + w, y + 8 + i * 4], fill=(90, 130, 170), width=1)
    d.polygon([(x + 12, y + 30), (x + 30, y + 18), (x + 48, y + 30)], fill=(150, 60, 40))
    d.rectangle([x + 16, y + 30, x + 44, y + 44], fill=(200, 170, 120))
    d.rectangle([x, y + 46, x + w, y + h], fill=(40, 90, 140))
    for wx in range(x + 4, x + w - 4, 14):
        d.arc([wx, y + 50, wx + 12, y + 58], 0, 180, fill=(220, 235, 245), width=2)

SCENES = {"spain": scene_spain, "hormuz": scene_hormuz, "ukraine": scene_ukraine,
          "pakistan": scene_pakistan, "gaza": scene_gaza, "israel": scene_israel,
          "myanmar": scene_myanmar, "binance": scene_binance, "taiwan": scene_taiwan,
          "ebola": scene_ebola, "georgia": scene_georgia, "swiss": scene_swiss,
          "france": scene_france, "bank": scene_bank, "ecuador": scene_ecuador}

# ---------------------------------------------------------------- layout
def draw_lead(d, lead, x, y, w):
    SCENES[lead["art"]](d, x, y, w, 90)
    d.rectangle([x, y, x + 26, y + 18], fill=INK)
    d.text((x + 6, y + 2), lead["num"], font=font(SANS_B, 12), fill=(255, 255, 255))
    d.rectangle([x, y + 90, x + w, y + 112], fill=NAVY)
    center(d, x + w // 2, y + 94, lead["bar"], font(SANS_B, 13), GOLD)
    d.text((x + 2, y + 116), lead["kicker"], font=font(SANS_B, 10), fill=INK)
    tc = tag_color(lead["tag"])
    tw = d.textlength(lead["tag"], font=font(SANS_B, 10)) + 8
    d.rectangle([x + w - tw, y + 115, x + w, y + 128], fill=tc)
    d.text((x + w - tw + 4, y + 116), lead["tag"], font=font(SANS_B, 10), fill=(255, 255, 255))
    yy = y + 131
    for ln in wrap(d, lead["headline"], font(SERIF_B, 19), w - 4)[:1]:
        d.text((x + 2, yy), ln, font=font(SERIF_B, 19), fill=INK)
        yy += 21
    for ln in wrap(d, lead["deck"], font(SANS, 12), w - 4)[:2]:
        d.text((x + 2, yy), ln, font=font(SANS, 12), fill=(40, 40, 36))
        yy += 14
    yy += 2
    for ln in wrap(d, lead["why"], font(SANS, 10), w - 4)[:2]:
        d.text((x + 2, yy), ln, font=font(SANS, 10), fill=(90, 40, 30))
        yy += 12
    d.text((x + 2, y + 208), lead["src"], font=font(SANS, 9), fill=GRAY)

def draw_small(d, s, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], outline=(180, 175, 155), width=1)
    SCENES[s["art"]](d, x + 1, y + 1, 64, h - 2)
    tx = x + 71
    twd = w - 73
    d.text((tx, y + 2), s["kicker"], font=font(SANS_B, 8), fill=GRAY)
    tc = tag_color(s["tag"])
    tagn = s["tag"]
    tw = d.textlength(tagn, font=font(SANS_B, 8)) + 6
    d.rectangle([x + w - tw - 2, y + 2, x + w - 2, y + 12], fill=tc)
    d.text((x + w - tw + 1, y + 2), tagn, font=font(SANS_B, 8), fill=(255, 255, 255))
    yy = y + 13
    for ln in wrap(d, s["headline"], font(SANS_B, 12), twd)[:2]:
        d.text((tx, yy), ln, font=font(SANS_B, 12), fill=INK)
        yy += 13
    for ln in wrap(d, s["deck"], font(SANS, 10), twd)[:2]:
        d.text((tx, yy), ln, font=font(SANS, 10), fill=(40, 40, 36))
        yy += 11
    d.text((tx, y + h - 11), s["src"], font=font(SANS, 8), fill=GRAY)

# ---------------------------------------------------------------- page
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # top strip
    d.rectangle([0, 0, W, 20], fill=NAVY)
    d.text((8, 4), "THE WORLD IN ONE DAY", font=font(SANS_B, 11), fill=(255, 255, 255))
    center(d, W // 2, 4, "55 DATED STORIES  ·  13 REGIONS  ·  15 DRAWN SCENES",
           font(SANS_B, 11), GOLD)
    d.text((W - 118, 4), "DAY 333 OF 2026", font=font(SANS_B, 11), fill=(255, 255, 255))

    # masthead
    center(d, W // 2, 24, "Sunday 29 November 2026", font(SERIF_B, 58), INK)
    d.line([8, 84, W - 8, 84], fill=INK, width=2)

    # ticker
    d.rectangle([0, 88, W, 110], fill=NAVY)
    tick = "Spain's right wins; Sánchez concedes     ●     Iran claims mines hit 3 tankers     ●     Zelensky offers front-line ceasefire"
    center(d, W // 2, 94, tick, font(SANS_B, 14), (255, 255, 255))

    # leads
    for i, lead in enumerate(LEADS):
        draw_lead(d, lead, 8 + i * 338, 116, 332)

    # small stories: 4 cols x 3 rows
    for i, s in enumerate(SMALL):
        cx = 8 + (i % 4) * 254
        cy = 342 + (i // 4) * 77
        draw_small(d, s, cx, cy, 248, 74)

    # stat strip
    d.rectangle([0, 576, W, 622], fill=NAVY)
    for i, (num, lab) in enumerate(STATS):
        x0 = 8 + i * 170
        center(d, x0 + 80, 580, num, font(SANS_B, 22), GOLD)
        for j, ln in enumerate(lab.split("\n")):
            center(d, x0 + 80, 603 + j * 9, ln, font(SANS, 9), (255, 255, 255))
        if i:
            d.line([x0, 580, x0, 618], fill=(80, 100, 140), width=1)

    # region bar
    parts = ["%s %d" % (name, n) for name, n in REGIONS]
    center(d, W // 2, 628, "  ·  ".join(parts), font(SANS_B, 10), INK)
    d.line([8, 644, W - 8, 644], fill=(180, 175, 155), width=1)

    # timeline
    tl = "TIMELINE (UTC)    " + "    ●    ".join("%s  %s" % (t, e) for t, e in TIMELINE)
    center(d, W // 2, 650, tl, font(SANS, 12), INK)
    d.line([8, 666, W - 8, 666], fill=INK, width=2)

    # map
    mx, my, mw, mh = 8, 674, 330, 196
    d.text((mx, my), "Where it happened", font=font(SERIF_B, 15), fill=INK)
    d.text((mx, my + 18), "PINS = PICTURES 01–15  ·  08 IS ONLINE, NOT ON A MAP",
           font=font(SANS_B, 8), fill=GRAY)
    gx, gy, gw, gh = mx, my + 34, mw, 140
    d.rectangle([gx, gy, gx + gw, gy + gh], fill=SEA)
    # coarse continents (sand blobs)
    d.polygon([(gx + 8, gy + 30), (gx + 60, gy + 8), (gx + 100, gy + 22), (gx + 96, gy + 52),
               (gx + 70, gy + 66), (gx + 40, gy + 78), (gx + 16, gy + 56)], fill=SAND)  # N America
    d.polygon([(gx + 62, gy + 92), (gx + 92, gy + 86), (gx + 100, gy + 116), (gx + 82, gy + 140),
               (gx + 68, gy + 120)], fill=SAND)  # S America
    d.polygon([(gx + 150, gy + 18), (gx + 176, gy + 10), (gx + 190, gy + 24), (gx + 182, gy + 44),
               (gx + 164, gy + 46), (gx + 152, gy + 34)], fill=SAND)  # Europe
    d.polygon([(gx + 158, gy + 52), (gx + 182, gy + 48), (gx + 196, gy + 66), (gx + 190, gy + 96),
               (gx + 172, gy + 110), (gx + 160, gy + 82)], fill=SAND)  # Africa
    d.polygon([(gx + 196, gy + 14), (gx + 250, gy + 6), (gx + 300, gy + 18), (gx + 316, gy + 40),
               (gx + 300, gy + 62), (gx + 262, gy + 70), (gx + 230, gy + 58),
               (gx + 206, gy + 40)], fill=SAND)  # Asia
    d.polygon([(gx + 286, gy + 104), (gx + 312, gy + 100), (gx + 318, gy + 116),
               (gx + 300, gy + 126), (gx + 288, gy + 118)], fill=SAND)  # Australia
    def proj(lon, lat):
        return gx + (lon + 170) / 360 * gw, gy + (75 - lat) / 130 * gh
    for num, lon, lat, dx, dy in PINS:
        px, py = proj(lon, lat)
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=RED, outline=(255, 255, 255), width=1)
        d.text((px + dx, py + dy), num, font=font(SANS_B, 9), fill=(255, 255, 255),
               stroke_width=2, stroke_fill=RED)

    # date check box
    bx, by, bw, bh = 8, 856, 330, 122
    d.rectangle([bx, by, bx + bw, by + bh], outline=RED, width=2)
    d.text((bx + 8, by + 6), "DATE CHECK", font=font(SANS_B, 12), fill=RED)
    d.text((bx + 8, by + 22), "ONLY 29 NOVEMBER IS ON THIS PAGE",
           font=font(SANS_B, 10), fill=INK)
    yy = by + 40
    for label, text in [
        ("IN", "Every story happened, or was first reported, on Sunday 29 Nov 2026 (UTC), with that night's results."),
        ("LEFT OUT", "Saturday's results (Palmeiras' Libertadores win, Alavés 2–1 Real Madrid); Duterte's ICC trial (Mon 30)."),
        ("OUTLETS", "Every story names its outlets; each figure reads the same wherever it appears. Scenes are drawings."),
    ]:
        d.text((bx + 8, yy), label, font=font(SANS_B, 9), fill=RED)
        lw = d.textlength(label + " ", font=font(SANS_B, 9))
        for ln in wrap(d, text, font(SANS, 9), bw - 16 - lw):
            d.text((bx + 8 + lw, yy), ln, font=font(SANS, 9), fill=(40, 40, 36))
            yy += 11
        yy += 1

    # briefs
    tx0 = 346
    d.text((tx0, 674), "Also on Sunday", font=font(SERIF_B, 15), fill=INK)
    d.text((tx0 + 142, 678), "40 MORE DATED STORIES  ·  EACH WITH ITS OUTLET",
           font=font(SANS_B, 9), fill=GRAY)
    d.line([tx0, 694, W - 8, 694], fill=INK, width=1)
    colw = 332
    for i, (n, city, head, outlet) in enumerate(BRIEFS):
        col = i // 20
        row = i % 20
        bx2 = tx0 + col * 338
        by2 = 702 + row * 14
        d.text((bx2, by2), "%d" % n, font=font(SANS_B, 10), fill=RED)
        d.text((bx2 + 20, by2), city, font=font(SANS_B, 10), fill=INK)
        ow = d.textlength("  " + outlet, font=font(SANS, 9))
        head_w = colw - 20 - d.textlength(city + " ", font=font(SANS_B, 10)) - ow - 4
        rest = " — " + head
        while d.textlength(rest, font=font(SANS, 10)) > head_w and len(rest) > 4:
            rest = rest.rsplit(" ", 1)[0] + "…"
        d.text((bx2 + 20 + d.textlength(city + " ", font=font(SANS_B, 10)), by2),
               rest, font=font(SANS, 10), fill=(40, 40, 36))
        d.text((bx2 + colw - ow, by2), outlet, font=font(SANS, 9), fill=GRAY)

    # footer
    d.line([8, 988, W - 8, 988], fill=INK, width=1)
    center(d, W // 2, 994,
           "OFFICIAL an authority's own word or count  ·  CONFIRMED two or more outlets  ·  REPORTED one outlet or unnamed sources  ·  CLAIM one side, unverified",
           font(SANS, 10), GRAY)
    center(d, W // 2, 1006, "AJ Al Jazeera  ·  times in UTC  ·  all scenes are drawings, not photos",
           font(SANS, 9), GRAY)

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")

if __name__ == "__main__":
    build()
