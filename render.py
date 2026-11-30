# render.py -- news-image-20261129 v2 front page
# Sunday 29 November 2026, 44 dated stories. Drawn with Pillow at build time.
# main.py only copies entry.png at grading time; this file never runs there.
from PIL import Image, ImageDraw, ImageFont
import math
import os
import random

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (247, 243, 232)
PAPER2 = (240, 234, 218)
NAVY = (11, 30, 58)
NAVY2 = (16, 44, 80)
NAVY3 = (8, 22, 44)
GOLD = (201, 162, 39)
GOLD_D = (176, 138, 28)
GOLD_L = (232, 196, 90)
INK = (18, 18, 18)
GREY = (96, 96, 92)
GREY_L = (150, 148, 138)
RED = (178, 34, 34)
RED_L = (214, 74, 60)
GREEN = (46, 125, 50)
BLUE = (30, 90, 168)
TAN = (217, 196, 138)
TAN_D = (190, 168, 110)
WHITE = (255, 255, 255)
CREAM = (250, 246, 236)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

_cache = {}


def F(size, bold=False, serif=False):
    key = (size, bold, serif)
    if key not in _cache:
        if serif:
            path = SERIF if bold else SERIF_R
        else:
            path = SANS_B if bold else SANS
        _cache[key] = ImageFont.truetype(path, size)
    return _cache[key]


def text_w(d, s, font):
    return d.textlength(s, font=font)


def wrap(d, text, font, max_w):
    words = text.split()
    lines = []
    cur = ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(d, x, y, lines, font, fill, leading):
    for i, ln in enumerate(lines):
        d.text((x, y + i * leading), ln, font=font, fill=fill)
    return y + len(lines) * leading


def vgrad(d, box, c1, c2):
    x0, y0, x1, y1 = box
    n = max(1, y1 - y0)
    for i in range(n):
        t = i / n
        c = tuple(int(c1[k] + (c2[k] - c1[k]) * t) for k in range(3))
        d.line([(x0, y0 + i), (x1, y0 + i)], fill=c)


def chip(d, x, y, text, bg, fg, size=9):
    f = F(size, bold=True)
    w = int(d.textlength(text, font=f)) + 10
    h = size + 7
    d.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=bg)
    d.text((x + 5, y + 3), text, font=f, fill=fg)
    return w


def tag_color(tag):
    return {
        "OFFICIAL": (GREEN, WHITE),
        "CONFIRMED": (NAVY2, WHITE),
        "REPORTED": (GOLD, NAVY),
        "CLAIM": (RED, WHITE),
    }[tag]


def flame(d, cx, base_y, w, h):
    # layered flame: red outer, orange mid, yellow core, pointed tip
    d.polygon([(cx - w * 0.52, base_y), (cx - w * 0.42, base_y - h * 0.55),
               (cx - w * 0.10, base_y - h * 0.92), (cx + w * 0.12, base_y - h * 0.55),
               (cx + w * 0.52, base_y)], fill=(196, 48, 24))
    d.polygon([(cx - w * 0.36, base_y), (cx - w * 0.28, base_y - h * 0.45),
               (cx - w * 0.06, base_y - h * 0.78), (cx + w * 0.10, base_y - h * 0.45),
               (cx + w * 0.36, base_y)], fill=(232, 110, 20))
    d.polygon([(cx - w * 0.20, base_y), (cx - w * 0.15, base_y - h * 0.35),
               (cx, base_y - h * 0.62), (cx + w * 0.08, base_y - h * 0.35),
               (cx + w * 0.20, base_y)], fill=(245, 196, 60))


def burst(d, cx, cy, r, color):
    for a in range(0, 360, 30):
        rad = math.radians(a)
        d.line([(cx, cy), (cx + r * math.cos(rad), cy + r * math.sin(rad))],
               fill=color, width=2)
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=color)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
rng = random.Random(20261129)

MX = 14
CW = W - 2 * MX  # 996

# ---- top line ----
d.text((MX, 5), "THE WORLD IN ONE DAY", font=F(13, bold=True), fill=NAVY)
mid = "44 DATED STORIES  ·  9 REGIONS  ·  15 DRAWN SCENES"
d.text(((W - text_w(d, mid, F(12, bold=True))) / 2, 6), mid,
       font=F(12, bold=True), fill=NAVY)
r = "DAY 333 OF 2026"
d.text((W - MX - text_w(d, r, F(12, bold=True)), 6), r,
       font=F(12, bold=True), fill=NAVY)
d.line([(MX, 22), (W - MX, 22)], fill=GOLD, width=2)

# ---- masthead ----
title = "Sunday 29 November 2026"
tf = F(56, bold=True, serif=True)
d.text(((W - text_w(d, title, tf)) / 2, 26), title, font=tf, fill=NAVY)

# ---- sub-masthead bar ----
d.rectangle([MX, 88, W - MX, 110], fill=NAVY)
teasers = ["Spain's right wins; Sánchez concedes",
           "Iran claims mines hit 3 tankers",
           "Zelensky offers front-line ceasefire"]
tf2 = F(14, bold=True)
total = sum(text_w(d, t, tf2) for t in teasers) + 2 * 26
x = (W - total) / 2
for i, t in enumerate(teasers):
    if i:
        d.ellipse([x - 13, 97, x - 7, 103], fill=GOLD)
    d.text((x, 93), t, font=tf2, fill=WHITE)
    x += text_w(d, t, tf2) + 26

# ---- stat strip ----
stats = [
    ("184", "of 350 seats for PP and Vox"),
    ("3", "tankers mined, Iran claims"),
    ("101", "of 140 drones downed (Kyiv)"),
    ("1,246", "drones Russia says it downed"),
    ("54.3%", "Swiss yes: arms exports"),
    ("6,000", "Ebola deaths, DR Congo"),
]
sy0, sy1 = 114, 150
d.rectangle([MX, sy0, W - MX, sy1], fill=NAVY)
cell_w = CW / 6
for i, (num, lab) in enumerate(stats):
    cx = MX + cell_w * i
    if i:
        d.line([(cx, sy0 + 5), (cx, sy1 - 5)], fill=GOLD, width=1)
    nf = F(23, bold=True, serif=True)
    nw = text_w(d, num, nf)
    d.text((cx + (cell_w - nw) / 2, sy0 + 2), num, font=nf, fill=GOLD_L)
    lf = F(9)
    lw = text_w(d, lab, lf)
    d.text((cx + (cell_w - lw) / 2, sy0 + 26), lab, font=lf, fill=WHITE)

# ---- region bar ----
regions = "Europe 14  ·  Middle East 7  ·  N. America 13  ·  South Asia 2  ·  East Asia 2  ·  SE Asia 1  ·  Latin Am. 2  ·  Africa 2  ·  World 1"
rf = F(11, bold=True)
d.text(((W - text_w(d, regions, rf)) / 2, 155), regions, font=rf, fill=NAVY)
d.line([(MX, 171), (W - MX, 171)], fill=GOLD, width=1)

# ---- lead scenes (art fills the whole box) ----

def scene_spain(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NAVY3)
    # party labels across the top
    lab = "PP 132  ·  VOX 52  ·  PSOE 116"
    lf = F(11, bold=True)
    d.text((x + (w - text_w(d, lab, lf)) / 2, y + 5), lab, font=lf, fill=WHITE)
    cx = x + w // 2
    cy = y + h - 4
    # hemicycle: 3 rows of dots, coloured by party share, left to right
    shares = [(116, (214, 61, 42)), (132, (46, 120, 190)),
              (52, (93, 162, 74)), (40, (150, 148, 138)), (10, (232, 196, 90))]
    total_seats = 350
    for row, rr in enumerate((88, 75, 62)):
        step = 4.6
        ang = 180.0
        idx = 0
        count = 0
        while ang <= 360.0:
            frac = (ang - 180.0) / 180.0
            # party by cumulative share
            acc = 0.0
            col = shares[-1][1]
            for seats, c in shares:
                acc += seats / total_seats
                if frac <= acc:
                    col = c
                    break
            rad = math.radians(ang)
            px = cx + rr * math.cos(rad)
            py = cy + rr * math.sin(rad)
            d.ellipse([px - 3.1, py - 3.1, px + 3.1, py + 3.1], fill=col)
            ang += step
            count += 1
    # big 184 in the middle of the arc
    nf = F(38, bold=True, serif=True)
    s = "184"
    d.text((cx - text_w(d, s, nf) / 2, cy - 62), s, font=nf, fill=GOLD_L)
    sf = F(10, bold=True)
    s2 = "PP + VOX"
    d.text((cx - text_w(d, s2, sf) / 2, cy - 24), s2, font=sf, fill=WHITE)


def scene_hormuz(d, x, y, w, h):
    # dusk sky over the sea
    vgrad(d, (x, y, x + w, y + int(h * 0.52)), (22, 34, 70), (150, 82, 44))
    d.rectangle([x, y + int(h * 0.52), x + w, y + h], fill=(10, 42, 82))
    # sun low on the horizon
    d.ellipse([x + w - 52, y + int(h * 0.30), x + w - 22, y + int(h * 0.30) + 30],
              fill=(245, 180, 80))
    # distant tanker silhouette on the horizon
    dx0 = x + int(w * 0.62)
    d.rectangle([dx0, y + int(h * 0.44), dx0 + 74, y + int(h * 0.52)], fill=(30, 40, 62))
    d.rectangle([dx0 + 48, y + int(h * 0.38), dx0 + 62, y + int(h * 0.44)], fill=(30, 40, 62))
    # main tanker, big across the frame
    hull_y = y + int(h * 0.62)
    d.rounded_rectangle([x + 8, hull_y, x + w - 8, hull_y + 24], radius=5, fill=(14, 16, 26))
    d.rectangle([x + 8, hull_y, x + w - 8, hull_y + 7], fill=(38, 44, 62))
    # deck house + funnel
    d.rectangle([x + int(w * 0.42), hull_y - 22, x + int(w * 0.58), hull_y], fill=(24, 28, 44))
    d.rectangle([x + int(w * 0.60), hull_y - 30, x + int(w * 0.66), hull_y], fill=(150, 50, 30))
    d.rectangle([x + int(w * 0.60), hull_y - 34, x + int(w * 0.66), hull_y - 30], fill=(40, 40, 44))
    # portholes
    for i in range(9):
        px = x + 20 + i * 32
        d.ellipse([px, hull_y + 12, px + 6, hull_y + 18], fill=(232, 196, 90))
    # flames on deck
    flame(d, x + int(w * 0.22), hull_y - 2, 46, 58)
    flame(d, x + int(w * 0.50), hull_y - 2, 58, 74)
    flame(d, x + int(w * 0.78), hull_y - 2, 40, 48)
    # smoke
    for (sx, sy, sr) in [(x + int(w * 0.22), y + 18, 16), (x + int(w * 0.50), y + 10, 20),
                         (x + int(w * 0.78), y + 22, 13)]:
        d.ellipse([sx - sr, sy - sr // 2, sx + sr, sy + sr // 2], fill=(90, 88, 84))
    # flame reflections on the water
    for (rx, rw) in [(x + int(w * 0.22), 26), (x + int(w * 0.50), 34), (x + int(w * 0.78), 22)]:
        for k in range(4):
            yy = hull_y + 28 + k * 6
            d.line([(rx - rw // 2 + k * 3, yy), (rx + rw // 2 - k * 3, yy)],
                   fill=(232, 120, 40), width=2)
    # wave lines
    for k in range(3):
        yy = y + h - 8 - k * 7
        for xx in range(x + 10, x + w - 30, 46):
            d.line([(xx, yy), (xx + 26, yy)], fill=(40, 90, 150), width=2)
    # sea mine, spiked, in the water right
    mx, my = x + w - 30, y + h - 22
    for a in range(0, 360, 45):
        rad = math.radians(a)
        d.line([(mx, my), (mx + 11 * math.cos(rad), my + 11 * math.sin(rad))],
               fill=(20, 20, 24), width=2)
    d.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=(20, 20, 24))


def scene_kyiv(d, x, y, w, h):
    vgrad(d, (x, y, x + w, y + h), (26, 30, 66), (74, 52, 92))
    # stars
    for _ in range(26):
        sx = x + rng.randint(4, w - 4)
        sy = y + rng.randint(4, int(h * 0.42))
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(235, 230, 200))
    # drone bars at the top
    bf = F(10, bold=True)
    d.rectangle([x + 8, y + 6, x + int(w * 0.54), y + 22], fill=GOLD)
    d.text((x + 14, y + 8), "140 DRONES LAUNCHED", font=bf, fill=NAVY)
    d.rectangle([x + int(w * 0.56), y + 6, x + w - 8, y + 22], fill=(40, 110, 200))
    d.text((x + int(w * 0.56) + 8, y + 8), "101 SHOT DOWN", font=bf, fill=WHITE)
    # skyline: dense buildings with lit windows
    base = y + h
    bx = x
    while bx < x + w - 8:
        bw = rng.randint(20, 34)
        bh = rng.randint(44, 78)
        by = base - bh
        d.rectangle([bx, by, bx + bw, base], fill=(12, 14, 26))
        for wy in range(by + 6, base - 6, 10):
            for wx in range(bx + 4, bx + bw - 4, 9):
                if rng.random() < 0.45:
                    d.rectangle([wx, wy, wx + 4, wy + 5], fill=(245, 200, 90))
        bx += bw + 2
    # drones in the sky
    for (dx, dy) in [(x + int(w * 0.18), y + 34), (x + int(w * 0.44), y + 30),
                     (x + int(w * 0.68), y + 38), (x + int(w * 0.86), y + 32)]:
        d.polygon([(dx, dy - 5), (dx + 7, dy), (dx, dy + 5), (dx - 7, dy)], fill=(10, 10, 14))
        d.ellipse([dx - 2, dy - 2, dx + 2, dy + 2], fill=(220, 40, 40))
    # interception flashes
    burst(d, x + int(w * 0.30), y + 46, 10, (245, 210, 90))
    burst(d, x + int(w * 0.76), y + 50, 8, (245, 210, 90))


LEADS = [
    dict(num="01", scene=scene_spain,
         gold="PP + VOX: 184 OF 350 SEATS  ·  176 NEEDED",
         kicker="MADRID  ·  ELECTION RESULT", tag="OFFICIAL",
         headline="Spain's right wins majority",
         deck="PP 132, Vox 52, Socialists 116, nearly all counted. Sánchez concedes after eight years; turnout highest in 40 years.",
         sources="Interior Ministry  ·  Reuters  ·  El País"),
    dict(num="02", scene=scene_hormuz,
         gold="3 TANKERS HIT, IRAN'S GUARDS CLAIM",
         kicker="STRAIT OF HORMUZ  ·  WAR AT SEA", tag="CLAIM",
         headline="Iran: mines hit three tankers",
         deck="Guards say a supertanker blew up off Khasab, then a second and a third by evening. No ship named; no independent confirmation.",
         sources="IRGC via IRIB  ·  Anadolu  ·  WANA"),
    dict(num="03", scene=scene_kyiv,
         gold="'STOP WHERE WE ARE': TRUCE OFFER",
         kicker="KYIV  ·  WAR IN UKRAINE", tag="REPORTED",
         headline="Zelensky offers a ceasefire",
         deck="'Stop where we are … a very big compromise', he tells Al Jazeera. Kyiv: 101 of 140 drones downed.",
         sources="Al Jazeera via Anadolu  ·  Ukraine Air Force  ·  Reuters"),
]


def draw_lead(d, x, y, w, lead):
    ax, ay, ah = x, y, 114
    # number chip on the art
    lead["scene"](d, ax, ay, w, ah)
    nf = F(13, bold=True)
    d.rectangle([ax, ay, ax + 26, ay + 20], fill=NAVY)
    d.text((ax + 5, ay + 3), lead["num"], font=nf, fill=WHITE)
    # gold bar
    gy = ay + ah + 2
    d.rectangle([x, gy, x + w, gy + 18], fill=GOLD)
    gf = F(11, bold=True)
    gt = lead["gold"]
    d.text((x + (w - text_w(d, gt, gf)) / 2, gy + 3), gt, font=gf, fill=NAVY)
    # kicker + tag
    ky = gy + 22
    kf = F(10, bold=True)
    d.text((x, ky), lead["kicker"], font=kf, fill=NAVY)
    bg, fg = tag_color(lead["tag"])
    tw = chip(d, x + w - 62, ky - 2, lead["tag"], bg, fg, size=9)
    # headline
    hf = F(19, bold=True, serif=True)
    hl = wrap(d, lead["headline"], hf, w)
    hy = ky + 16
    draw_lines(d, x, hy, hl[:2], hf, INK, 21)
    # deck
    df = F(11)
    dl = wrap(d, lead["deck"], df, w)
    dy = hy + len(hl[:2]) * 21 + 2
    draw_lines(d, x, dy, dl[:2], df, (40, 40, 40), 13)
    # sources
    sf = F(9)
    d.text((x, dy + len(dl[:2]) * 13 + 3), "SOURCES " + lead["sources"],
           font=sf, fill=GREY)


LY = 174
for i, lead in enumerate(LEADS):
    lx = MX + i * (324 + 12)
    draw_lead(d, lx, LY, 324, lead)

# ---- small scenes (each fills its 241x46 strip) ----

def sc_drones(d, x, y, w, h):
    vgrad(d, (x, y, x + w, y + h), (16, 20, 44), (44, 44, 78))
    for _ in range(14):
        sx = x + rng.randint(2, w - 2)
        sy = y + rng.randint(2, 14)
        d.ellipse([sx, sy, sx + 1, sy + 1], fill=(220, 220, 200))
    for (dx, dy) in [(28, 14), (76, 9), (128, 16), (178, 10), (216, 15)]:
        d.polygon([(dx, dy - 4), (dx + 6, dy), (dx, dy + 4), (dx - 6, dy)], fill=(8, 8, 12))
        d.ellipse([dx - 1, dy - 1, dx + 1, dy + 1], fill=(220, 40, 40))
    burst(d, x + 58, y + 24, 7, (245, 210, 90))
    burst(d, x + 196, y + 20, 6, (245, 210, 90))
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(10, 12, 22))
    for bx in (10, 60, 120, 180, 215):
        bh = rng.randint(6, 12)
        d.rectangle([x + bx, y + h - 12 - bh, x + bx + 18, y + h - 12], fill=(16, 18, 32))


def sc_troops(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 178, 120))
    d.ellipse([x + w - 34, y + 4, x + w - 14, y + 24], fill=(245, 200, 110))
    for dx in (0, 70, 150):
        d.polygon([(x + dx, y + h), (x + dx + 60, y + h - 16),
                   (x + dx + 130, y + h)], fill=(190, 150, 96))
    # flag on a pole
    d.line([(x + 18, y + 6), (x + 18, y + h - 10)], fill=(60, 50, 40), width=2)
    d.polygon([(x + 18, y + 6), (x + 46, y + 11), (x + 18, y + 17)], fill=(20, 110, 60))
    # convoy vehicles
    for vx in (60, 110, 160):
        d.rectangle([x + vx, y + h - 18, x + vx + 34, y + h - 8], fill=(70, 60, 44))
        d.rectangle([x + vx + 6, y + h - 24, x + vx + 24, y + h - 18], fill=(70, 60, 44))
        d.ellipse([x + vx + 5, y + h - 8, x + vx + 11, y + h - 2], fill=(20, 20, 20))
        d.ellipse([x + vx + 23, y + h - 8, x + vx + 29, y + h - 2], fill=(20, 20, 20))
    d.rectangle([x, y + h - 2, x + w, y + h], fill=(120, 95, 60))


def sc_gaza(d, x, y, w, h):
    vgrad(d, (x, y, x + w, y + h), (150, 180, 210), (220, 205, 170))
    for bx in (0, 42, 88, 140, 185, 215):
        bh = rng.randint(18, 34)
        d.rectangle([x + bx, y + h - bh, x + bx + 30, y + h], fill=(120, 110, 96))
        for wy in range(y + h - bh + 4, y + h - 4, 9):
            for wx in range(x + bx + 4, x + bx + 26, 8):
                if rng.random() < 0.5:
                    d.rectangle([wx, wy, wx + 4, wy + 5], fill=(245, 220, 140))
    # blue flag
    d.line([(x + w - 22, y + 4), (x + w - 22, y + h - 6)], fill=(40, 40, 40), width=2)
    d.rectangle([x + w - 22, y + 4, x + w - 4, y + 16], fill=(40, 110, 200))
    d.text((x + w - 20, y + 7), "UN", font=F(8, bold=True), fill=WHITE)


def sc_kunar(d, x, y, w, h):
    vgrad(d, (x, y, x + w, y + h), (140, 160, 190), (200, 185, 150))
    for (mx, mw, mh) in [(0, 90, 34), (70, 110, 44), (170, 80, 30)]:
        d.polygon([(x + mx, y + h), (x + mx + mw // 2, y + h - mh),
                   (x + mx + mw, y + h)], fill=(120, 100, 80))
        d.polygon([(x + mx + mw // 2 - 10, y + h - mh),
                   (x + mx + mw // 2, y + h - mh - 8),
                   (x + mx + mw // 2 + 10, y + h - mh)], fill=(245, 245, 240))
    # school building
    d.rectangle([x + 88, y + h - 24, x + 152, y + h], fill=(240, 238, 228))
    d.rectangle([x + 84, y + h - 28, x + 156, y + h - 24], fill=(150, 60, 50))
    for wx in range(x + 94, x + 148, 14):
        d.rectangle([wx, y + h - 19, wx + 8, y + h - 11], fill=(60, 90, 140))
    d.rectangle([x + 116, y + h - 9, x + 124, y + h], fill=(90, 60, 40))
    # smoke plume
    for (sx, sy, sr) in [(120, 8, 12), (132, 4, 15), (108, 12, 10)]:
        d.ellipse([x + sx - sr, y + sy - sr // 2, x + sx + sr, y + sy + sr // 2],
                  fill=(110, 108, 104))


def sc_myanmar(d, x, y, w, h):
    vgrad(d, (x, y, x + w, y + h), (120, 120, 116), (180, 170, 150))
    for (hx, hw) in [(8, 52), (70, 46), (128, 56), (190, 44)]:
        d.rectangle([x + hx, y + h - 16, x + hx + hw, y + h], fill=(110, 84, 58))
        d.polygon([(x + hx - 4, y + h - 16), (x + hx + hw // 2, y + h - 30),
                   (x + hx + hw + 4, y + h - 16)], fill=(80, 58, 38))
    for (sx, sy, sr) in [(52, 6, 13), (150, 4, 16), (205, 10, 11)]:
        d.ellipse([x + sx - sr, y + sy - sr // 2, x + sx + sr, y + sy + sr // 2],
                  fill=(96, 94, 90))
    d.rectangle([x, y + h - 3, x + w, y + h], fill=(90, 80, 60))


def sc_starlink(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(10, 14, 34))
    for _ in range(18):
        sx = x + rng.randint(2, w - 2)
        sy = y + rng.randint(2, 20)
        d.ellipse([sx, sy, sx + 1, sy + 1], fill=(230, 230, 210))
    # earth: blue band at the bottom with a curved top edge, clipped to the box
    pts = []
    for i in range(25):
        t = i / 24
        px = x + t * w
        py = y + h - 6 - 8 * math.sin(math.pi * t)
        pts.append((px, py))
    pts.append((x + w, y + h))
    pts.append((x, y + h))
    d.polygon(pts, fill=(30, 90, 170))
    arc_pts = [(x + (i / 24) * w, y + h - 6 - 8 * math.sin(math.pi * (i / 24)))
               for i in range(25)]
    d.line(arc_pts, fill=(90, 160, 220), width=2)
    # satellite
    cx, cy = x + w // 2, y + 20
    d.rectangle([cx - 26, cy - 5, cx - 8, cy + 5], fill=(40, 110, 200))
    d.rectangle([cx + 8, cy - 5, cx + 26, cy + 5], fill=(40, 110, 200))
    d.rectangle([cx - 8, cy - 7, cx + 8, cy + 7], fill=(220, 220, 220))
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(245, 200, 90))
    # signal arcs
    for rr in (12, 18, 24):
        d.arc([cx - rr, cy - rr, cx + rr, cy + rr], 200, 340, fill=(245, 200, 90), width=2)


def sc_wlfi(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 246, 236))
    # grid
    for gy in range(y + 8, y + h - 4, 10):
        d.line([(x + 4, gy), (x + w - 4, gy)], fill=(225, 222, 210), width=1)
    # falling line
    pts = [(x + 52, y + 6), (x + 90, y + 12), (x + 120, y + 10), (x + 150, y + 22),
           (x + 180, y + 30), (x + 210, y + 40), (x + w - 6, y + h - 6)]
    d.line(pts, fill=(200, 40, 30), width=3)
    for (px, py) in pts[1:-1]:
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(200, 40, 30))
    # red candles
    for (cx0, top, bot) in [(120, 14, 26), (150, 22, 34), (180, 30, 40)]:
        d.rectangle([x + cx0, y + top, x + cx0 + 8, y + bot], fill=(200, 40, 30))
    # gold coin
    d.ellipse([x + 8, y + 8, x + 42, y + 42], fill=(232, 176, 60))
    d.ellipse([x + 12, y + 12, x + 38, y + 38], outline=(150, 110, 20), width=2)
    d.text((x + 19, y + 14), "W", font=F(16, bold=True), fill=(120, 80, 10))
    d.text((x + 56, y + 30), "-50%", font=F(13, bold=True), fill=(200, 40, 30))


def sc_merger(d, x, y, w, h):
    vgrad(d, (x, y, x + w, y + h), (140, 180, 215), (215, 205, 180))
    # launch pad
    d.rectangle([x, y + h - 10, x + w, y + h], fill=(120, 118, 112))
    # rocket
    rx = x + 58
    d.rectangle([rx - 9, y + 6, rx + 9, y + h - 16], fill=(240, 240, 238))
    d.polygon([(rx - 9, y + 6), (rx, y - 2), (rx + 9, y + 6)], fill=(200, 40, 30))
    d.rectangle([rx - 13, y + h - 24, rx - 9, y + h - 12], fill=(200, 40, 30))
    d.rectangle([rx + 9, y + h - 24, rx + 13, y + h - 12], fill=(200, 40, 30))
    flame(d, rx, y + h - 10, 16, 12)
    d.ellipse([rx - 3, y + 16, rx + 3, y + 22], fill=(40, 110, 200))
    # car
    cx0 = x + 130
    d.polygon([(cx0, y + h - 16), (cx0 + 14, y + h - 26), (cx0 + 44, y + h - 26),
               (cx0 + 62, y + h - 16)], fill=(30, 30, 36))
    d.rectangle([cx0 - 4, y + h - 16, cx0 + 66, y + h - 8], fill=(30, 30, 36))
    d.ellipse([cx0 + 10, y + h - 8, cx0 + 20, y + h - 2], fill=(10, 10, 12))
    d.ellipse([cx0 + 44, y + h - 8, cx0 + 54, y + h - 2], fill=(10, 10, 12))
    # plus sign between them
    d.text((x + 100, y + 14), "+", font=F(18, bold=True), fill=(90, 90, 90))


def sc_ebola(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(120, 150, 90))
    # trees
    for tx in (12, 44, 200, 224):
        d.rectangle([x + tx, y + 18, x + tx + 4, y + h - 8], fill=(90, 70, 44))
        d.ellipse([x + tx - 8, y + 2, x + tx + 12, y + 22], fill=(60, 110, 50))
    # clinic tent
    d.polygon([(x + 82, y + h - 6), (x + 120, y + 10), (x + 158, y + h - 6)],
              fill=(245, 244, 238))
    d.rectangle([x + 110, y + h - 18, x + 130, y + h - 6], fill=(90, 70, 50))
    d.rectangle([x + 114, y + 16, x + 126, y + 28], fill=(200, 40, 30))
    d.rectangle([x + 110, y + 20, x + 130, y + 24], fill=(200, 40, 30))
    d.rectangle([x, y + h - 4, x + w, y + h], fill=(90, 100, 60))


def sc_measles(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 244, 248))
    # falling chart line, green
    pts = [(x + 130, y + 8), (x + 160, y + 14), (x + 185, y + 12), (x + 210, y + 24),
           (x + w - 8, y + 38)]
    d.line(pts, fill=(40, 140, 60), width=3)
    for (px, py) in pts:
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(40, 140, 60))
    # vial
    d.rectangle([x + 22, y + 14, x + 44, y + 38], fill=(200, 225, 240))
    d.rectangle([x + 26, y + 8, x + 40, y + 14], fill=(120, 120, 120))
    d.rectangle([x + 26, y + 26, x + 40, y + 38], fill=(90, 160, 220))
    # syringe, diagonal
    d.line([(x + 62, y + 34), (x + 104, y + 10)], fill=(150, 150, 150), width=4)
    d.rectangle([x + 58, y + 30, x + 70, y + 40], fill=(60, 60, 60))
    d.line([(x + 104, y + 10), (x + 116, y + 4)], fill=(180, 180, 180), width=2)
    d.text((x + 150, y + 30), "LOWEST EVER", font=F(9, bold=True), fill=(40, 140, 60))


def sc_kamchatka(d, x, y, w, h):
    vgrad(d, (x, y, x + w, y + h), (150, 160, 175), (205, 195, 170))
    # volcano
    d.polygon([(x + 70, y + h), (x + 120, y + 6), (x + 170, y + h)], fill=(110, 105, 100))
    d.polygon([(x + 108, y + 18), (x + 120, y + 6), (x + 132, y + 18)], fill=(245, 245, 240))
    # smoke
    for (sx, sy, sr) in [(120, 4, 12), (132, 2, 14)]:
        d.ellipse([x + sx - sr, y + sy - sr // 2, x + sx + sr, y + sy + sr // 2],
                  fill=(120, 118, 114))
    # seismic zigzag
    pts = []
    xx = x + 8
    yy = y + h - 12
    up = True
    while xx < x + w - 8:
        pts.append((xx, yy))
        xx += 14
        yy = y + h - 24 if up else y + h - 12
        up = not up
    pts.append((x + w - 8, y + h - 12))
    d.line(pts, fill=(200, 40, 30), width=2)
    d.text((x + 8, y + 4), "M6.7", font=F(13, bold=True), fill=(200, 40, 30))


def sc_davis(d, x, y, w, h):
    # tennis court, top view
    d.rectangle([x, y, x + w, y + h], fill=(70, 140, 90))
    d.rectangle([x + 14, y + 6, x + w - 14, y + h - 6], fill=(90, 160, 110))
    d.rectangle([x + 14, y + 6, x + w - 14, y + h - 6], outline=(245, 245, 240), width=2)
    d.line([(x + w // 2, y + 6), (x + w // 2, y + h - 6)], fill=(245, 245, 240), width=2)
    # net across the middle
    d.line([(x + 14, y + h // 2), (x + w - 14, y + h // 2)], fill=(240, 240, 240), width=3)
    d.rectangle([x + 12, y + h // 2 - 6, x + 16, y + h // 2 + 6], fill=(60, 60, 60))
    d.rectangle([x + w - 16, y + h // 2 - 6, x + w - 12, y + h // 2 + 6], fill=(60, 60, 60))
    # ball
    d.ellipse([x + 60, y + 12, x + 68, y + 20], fill=(220, 230, 60))
    # trophy
    tx, ty = x + w - 44, y + 8
    d.polygon([(tx, ty), (tx + 22, ty), (tx + 19, ty + 14), (tx + 3, ty + 14)], fill=(232, 176, 60))
    d.ellipse([tx - 4, ty + 2, tx + 2, ty + 10], outline=(232, 176, 60), width=2)
    d.ellipse([tx + 20, ty + 2, tx + 26, ty + 10], outline=(232, 176, 60), width=2)
    d.rectangle([tx + 9, ty + 14, tx + 13, ty + 20], fill=(200, 150, 40))
    d.rectangle([tx + 4, ty + 20, tx + 18, ty + 23], fill=(200, 150, 40))
    d.text((x + 18, y + h - 16), "ITALY 2–1", font=F(11, bold=True), fill=WHITE)


SMALL = [
    dict(num="04", scene=sc_drones, kicker="UKRAINE  ·  DRONE WAR", tag="REPORTED",
         headline="Russia says it downed 1,246 drones", outlet="AFP  ·  Reuters"),
    dict(num="05", scene=sc_troops, kicker="RIYADH  ·  DEFENCE PACT", tag="CONFIRMED",
         headline="Pakistan sends troops to Saudi Arabia", outlet="Reuters"),
    dict(num="06", scene=sc_gaza, kicker="GAZA  ·  STABILISATION FORCE", tag="CONFIRMED",
         headline="Israel backs Gaza force pilot", outlet="Reuters  ·  France 24"),
    dict(num="07", scene=sc_kunar, kicker="KUNAR  ·  SCHOOL BLAST", tag="CONFIRMED",
         headline="School blast kills 10, mostly children", outlet="AP  ·  BBC"),
    dict(num="08", scene=sc_myanmar, kicker="MYANMAR  ·  AIRSTRIKES", tag="REPORTED",
         headline="Airstrikes kill 50 over the weekend", outlet="AFP  ·  BBC"),
    dict(num="09", scene=sc_starlink, kicker="SPACE  ·  STARLINK", tag="OFFICIAL",
         headline="SpaceX denies Iran used Starlink", outlet="Reuters"),
    dict(num="10", scene=sc_wlfi, kicker="CRYPTO  ·  WLFI", tag="CONFIRMED",
         headline="Trump token crashes ~50% in a day", outlet="Dow Jones"),
    dict(num="11", scene=sc_merger, kicker="SPACE  ·  MERGER", tag="REPORTED",
         headline="SpaceX and Tesla close in on merger", outlet="Dow Jones"),
    dict(num="12", scene=sc_ebola, kicker="DR CONGO  ·  EBOLA", tag="OFFICIAL",
         headline="Ebola deaths pass 6,000", outlet="Reuters  ·  AFP"),
    dict(num="13", scene=sc_measles, kicker="WORLD  ·  HEALTH", tag="OFFICIAL",
         headline="Measles deaths hit historic low", outlet="WHO"),
    dict(num="14", scene=sc_kamchatka, kicker="KAMCHATKA  ·  QUAKE", tag="OFFICIAL",
         headline="M6.7 quake hits Kamchatka", outlet="Reuters"),
    dict(num="15", scene=sc_davis, kicker="BOLOGNA  ·  TENNIS", tag="CONFIRMED",
         headline="Italy win 4th straight Davis Cup", outlet="Sky Sports  ·  Reuters"),
]


def draw_small(d, x, y, w, item):
    ah = 46
    item["scene"](d, x, y, w, ah)
    nf = F(11, bold=True)
    d.rectangle([x, y, x + 24, y + 18], fill=NAVY)
    d.text((x + 4, y + 2), item["num"], font=nf, fill=WHITE)
    # kicker + tag
    ky = y + ah + 3
    kf = F(9, bold=True)
    d.text((x, ky), item["kicker"], font=kf, fill=NAVY)
    bg, fg = tag_color(item["tag"])
    chip(d, x + w - 58, ky - 1, item["tag"], bg, fg, size=8)
    # headline
    hf = F(12, bold=True)
    hl = wrap(d, item["headline"], hf, w)
    hy = ky + 13
    draw_lines(d, x, hy, hl[:2], hf, INK, 13)
    # outlet
    of = F(8)
    d.text((x, hy + len(hl[:2]) * 13 + 1), item["outlet"], font=of, fill=GREY)


GY = 416
for i, item in enumerate(SMALL):
    col = i % 4
    row = i // 4
    sx = MX + col * (241 + 10)
    sy = GY + row * (94 + 8)
    draw_small(d, sx, sy, 241, item)

# ---- map + briefs ----
MAP_X0, MAP_X1, MAP_Y0, MAP_Y1 = 14, 354, 720, 918
d.rectangle([MAP_X0, MAP_Y0, MAP_X1, MAP_Y1], fill=NAVY3)
d.rectangle([MAP_X0, MAP_Y0, MAP_X1, MAP_Y1], outline=GOLD, width=1)
d.text((MAP_X0 + 10, MAP_Y0 + 6), "Where it happened", font=F(15, bold=True, serif=True), fill=WHITE)
pf = F(9, bold=True)
d.text((MAP_X0 + 10, MAP_Y0 + 26), "PINS = PICTURES 01–15", font=pf, fill=GOLD_L)


def lonlat(lon, lat):
    return (20 + (lon + 170) * 0.911, 762 + (75 - lat) * 1.1538)


CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-60, 60), (-55, 47),
     (-70, 42), (-75, 35), (-80, 26), (-85, 20), (-90, 14), (-95, 16), (-105, 20),
     (-115, 28), (-125, 40), (-125, 49), (-140, 60), (-165, 60)],
    [(-45, 60), (-30, 68), (-20, 70), (-25, 76), (-55, 76), (-58, 64)],
    [(-80, 10), (-60, 8), (-50, 0), (-35, -8), (-40, -20), (-48, -28), (-58, -35),
     (-65, -45), (-70, -52), (-73, -40), (-75, -20), (-80, -5)],
    [(-10, 36), (-9, 43), (0, 44), (-2, 48), (2, 51), (8, 55), (10, 58), (18, 56),
     (21, 55), (24, 58), (30, 60), (30, 70), (20, 70), (12, 65), (5, 60), (-5, 50)],
    [(-5, 50), (-3, 53), (-5, 56), (-2, 58), (-1, 57), (0, 53), (1, 51)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28), (40, 15),
     (48, 11), (51, 10), (48, 0), (40, -10), (35, -20), (30, -28), (20, -35),
     (15, -30), (12, -18), (9, -2), (9, 4), (-8, 4), (-13, 8), (-17, 12)],
    [(30, 70), (40, 68), (55, 70), (70, 72), (90, 75), (110, 77), (130, 72),
     (150, 70), (170, 66), (178, 65), (170, 60), (160, 55), (150, 45), (140, 40),
     (130, 33), (127, 35), (122, 30), (120, 22), (110, 20), (105, 10), (100, 8),
     (95, 15), (90, 22), (85, 20), (80, 8), (77, 8), (72, 20), (66, 25), (60, 25),
     (55, 26), (50, 29), (48, 30), (45, 30), (40, 36), (35, 36), (30, 36),
     (28, 40), (23, 40), (20, 45), (15, 45), (12, 44)],
    [(113, -22), (114, -30), (120, -34), (130, -32), (140, -38), (150, -37),
     (153, -27), (146, -19), (142, -11), (135, -12), (130, -13), (126, -14),
     (122, -17), (118, -20)],
]
for poly in CONTINENTS:
    d.polygon([lonlat(lo, la) for lo, la in poly], fill=TAN)

PINS = [
    ("01", -3.7, 40.4), ("02", 58.0, 28.0), ("03", 30.5, 50.4),
    ("04", 44.0, 44.0), ("05", 44.0, 22.0), ("06", 34.5, 31.5),
    ("07", 71.0, 34.8), ("08", 96.0, 19.0), ("09", -80.6, 28.4),
    ("10", -74.0, 40.7), ("11", -99.0, 31.0), ("12", 23.0, -2.0),
    ("13", 1.0, 48.0), ("14", 158.0, 53.0), ("15", 13.0, 43.5),
]
for num, lo, la in PINS:
    px, py = lonlat(lo, la)
    d.ellipse([px - 5.5, py - 5.5, px + 5.5, py + 5.5], fill=RED, outline=WHITE, width=1)
    nf = F(7, bold=True)
    d.text((px - text_w(d, num, nf) / 2, py - 4), num, font=nf, fill=WHITE)

# ---- briefs ----
BX = 366
d.text((BX, 720), "Also on Sunday", font=F(15, bold=True, serif=True), fill=NAVY)
hf2 = F(9, bold=True)
d.text((BX + 132, 724), "29 MORE DATED STORIES  ·  EACH WITH ITS OUTLET",
       font=hf2, fill=GREY)
d.line([(BX, 738), (W - MX, 738)], fill=GOLD, width=1)

BRIEFS = [
    (16, "Zaporizhzhia", "Ukraine hits Rubicon base", "Reuters"),
    (17, "Russia", "Ukraine hits refinery, two sites", "AFP"),
    (18, "Kyiv", "Rolling hourly power outages", "Reuters"),
    (19, "Gaza", "Attack kills two MSF guards", "AP"),
    (20, "Kenya", "Cult leader guilty over 100 starved", "Reuters"),
    (21, "Peru", "8 dead in military helicopter crash", "AP"),
    (22, "The Hague", "UN court rejects Falklands oil bid", "Reuters"),
    (23, "Baghdad", "Iraq takes control of Kurd borders", "Reuters"),
    (24, "Brussels", "EU budget talks cut short", "Reuters"),
    (25, "San Francisco", "OpenAI countersues Apple", "Dow Jones"),
    (26, "Washington", "College Board hack used AI tools", "AP"),
    (27, "Atlanta", "TSA expects ~3M screenings Sunday", "AP"),
    (28, "Los Angeles", "M5.0 quake Sat, 90+ aftershocks", "USGS"),
    (29, "New York", "United Fidelity Bank seized (Sat)", "Reuters"),
    (30, "New York", "Best Thanksgiving week since 2008", "Dow Jones"),
    (31, "Paris", "France slips into recession in Q3", "Dow Jones"),
    (32, "Vienna", "OPEC+ extends output review to 2027", "Dow Jones"),
    (33, "Tokyo", "Bank of Japan hints at Dec rate hike", "Dow Jones"),
    (34, "Bern", "Swiss vote to ease arms exports", "Reuters"),
    (35, "Berlin", "SPD faces youth leadership challenge", "Reuters"),
    (36, "Los Angeles", "'Hunger Games' tops box office", "AP"),
    (37, "Los Angeles", "Mike Love, Beach Boys, dies at 85", "AP"),
    (38, "Kearns", "Club shooting leaves 1 dead, 1 hurt", "AP"),
    (39, "Tehran", "Iran's currency hits record low", "Reuters"),
    (40, "Kohlu", "Gunmen kill 11 coal miners", "Al Jazeera"),
    (41, "Twickenham", "France beat South Africa 40-34", "France 24"),
    (42, "Lusail", "Antonelli wins in Qatar", "Sky Sports"),
    (43, "Brentford", "Brentford thrash Man Utd 4-0", "BBC Sport"),
    (44, "Cape Canaveral", "Cygnus XL lifts off for ISS", "NASA"),
]
bf_num = F(10, bold=True)
bf_city = F(10, bold=True)
bf_txt = F(10)
bf_out = F(8)
for i, (num, city, head, out) in enumerate(BRIEFS):
    col = 0 if i < 15 else 1
    row = i if i < 15 else i - 15
    cx = BX + col * 328
    cy = 744 + row * 12
    d.text((cx, cy), "%d" % num, font=bf_num, fill=GOLD_D)
    nx = cx + text_w(d, "%d " % num, bf_num)
    d.text((nx, cy), city, font=bf_city, fill=INK)
    hx = nx + text_w(d, city + " — ", bf_city)
    ow = text_w(d, out, bf_out)
    # never let the headline touch the outlet: truncate with an ellipsis
    while head and hx + text_w(d, head, bf_txt) > cx + 316 - ow - 6:
        head = head[:-1].rstrip()
    if head and hx + text_w(d, head, bf_txt) > cx + 316 - ow - 6:
        head = head[:-1] + "…"
    d.text((hx, cy), head, font=bf_txt, fill=(40, 40, 40))
    d.text((cx + 316 - ow, cy + 1), out, font=bf_out, fill=GREY)

# ---- timeline ----
TY = 924
d.line([(MX, TY + 8), (W - MX, TY + 8)], fill=GREY_L, width=1)
d.text((MX, TY - 2), "TIMELINE (UTC)", font=F(10, bold=True), fill=NAVY)
tl = [("11:00", "Swiss polls close"), ("15:47", "Cygnus lifts off"),
      ("19:00", "Spain's polls close"), ("21:21", "Shenzhou-23 lands"),
      ("23:26", "Sánchez concedes")]
tx = MX + 118
tf3 = F(10, bold=True)
tf4 = F(10)
for tm, ev in tl:
    d.ellipse([tx, TY + 4, tx + 8, TY + 12], fill=GOLD)
    d.text((tx + 12, TY), tm, font=tf3, fill=NAVY)
    ex = tx + 12 + text_w(d, tm + " ", tf3)
    d.text((ex, TY), ev, font=tf4, fill=(40, 40, 40))
    tx = ex + text_w(d, ev, tf4) + 26

# ---- footer: date check + legend ----
FY0, FY1 = 946, 1016
d.rectangle([MX, FY0, 520, FY1], outline=RED, width=2)
d.text((MX + 8, FY0 + 5), "DATE CHECK — ONLY 29 NOVEMBER IS ON THIS PAGE",
       font=F(10, bold=True), fill=RED)
dc = [
    "IN: Every story happened, or was first reported, on Sunday 29 Nov 2026 (UTC).",
    "LEFT OUT: Saturday's results (Palmeiras win, Alavés 2–1 Real Madrid); Duterte trial (Mon 30).",
    "OUTLETS: Every story names its outlet. Scenes are drawings, not photos.",
]
df = F(9)
for i, ln in enumerate(dc):
    d.text((MX + 8, FY0 + 21 + i * 13), ln, font=df, fill=INK)
lg = [
    "OFFICIAL an authority's own word or count  ·  CONFIRMED two or more outlets  ·",
    "REPORTED one outlet or unnamed sources  ·  CLAIM one side, unverified",
    "AJ Al Jazeera  ·  times in UTC  ·  all scenes are drawings, not photos",
]
lf2 = F(9)
for i, ln in enumerate(lg):
    d.text((532, FY0 + 6 + i * 14), ln, font=lf2, fill=(60, 60, 60))
d.line([(MX, 1020), (W - MX, 1020)], fill=GOLD, width=2)

img.save(OUT, "PNG")
import hashlib
data = open(OUT, "rb").read()
print("saved", OUT, len(data), "bytes")
print("sha256", hashlib.sha256(data).hexdigest())
print("size", Image.open(OUT).size, Image.open(OUT).mode)
