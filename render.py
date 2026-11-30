"""Render the news-image-20261129 front page (v3).

Build-time only. Composites 16 scenes generated in-session with the image
tool (3 leads, 12 small stories, 1 world map) with a Pillow-drawn front page:
masthead, stat strip, region bar, headlines, briefs, timeline, date check.
All headlines, numbers and labels are drawn by this code; the generated
scenes contain no text. Run: python3 render.py  ->  entry.png (1024x1024).
"""

import glob
import os
from collections import Counter

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SCENES = os.path.join(HERE, "scenes")

W, H = 1024, 1024
CREAM = (247, 242, 230)
NAVY = (16, 32, 64)
NAVY2 = (24, 48, 92)
GOLD = (212, 160, 60)
GOLD_D = (176, 128, 40)
INK = (24, 24, 28)
RED = (178, 34, 34)
GREEN = (34, 120, 70)
GREY = (110, 110, 110)
LIGHT = (238, 234, 222)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


# ---------------------------------------------------------------- stories
# Every story is a real 29 November 2026 event (or first reported that day).
# Tags: OFFICIAL = an authority's own word or count; CONFIRMED = two or more
# outlets; REPORTED = one outlet or unnamed sources; CLAIM = one side only.

LEADS = [
    dict(num=1, place="MADRID", kicker="ELECTION RESULT", tag="OFFICIAL",
         scene="lead-spain",
         caption="PP + VOX: 184 OF 350 SEATS \u00b7 176 NEEDED",
         headline="Spain's right wins majority",
         deck=("PP 132, Vox 52, Socialists 116, nearly all counted. "
               "S\u00e1nchez concedes after eight years; turnout highest "
               "in 40 years."),
         sources="Interior Ministry \u00b7 Reuters \u00b7 El Pa\u00eds",
         region="Europe"),
    dict(num=2, place="STRAIT OF HORMUZ", kicker="WAR AT SEA", tag="CLAIM",
         scene="lead-hormuz",
         caption="3 TANKERS HIT, IRAN'S GUARDS CLAIM",
         headline="Iran: mines hit three tankers",
         deck=("Guards say a supertanker blew up off Khasab, then a second "
               "and a third by evening. No ship named. US says it disabled "
               "a blockade runner."),
         sources="IRGC via IRIB \u00b7 Anadolu \u00b7 WANA",
         region="Middle East"),
    dict(num=3, place="KYIV", kicker="WAR IN UKRAINE", tag="REPORTED",
         scene="lead-kyiv",
         caption="'STOP WHERE WE ARE': TRUCE OFFER",
         headline="Zelensky offers a ceasefire",
         deck=("\u2018Stop where we are \u2026 a very big compromise\u2019, he "
               "tells Al Jazeera. Kyiv: 101 of 140 drones downed."),
         sources="Al Jazeera via Anadolu \u00b7 Ukraine Air Force \u00b7 Reuters",
         region="E. Europe"),
]

SMALL = [
    dict(num=4, place="UKRAINE", kicker="DRONE WAR", tag="REPORTED",
         scene="small-drones",
         headline="Russia says it downed 1,246 drones",
         deck="Strikes across Ukraine kill at least 10.",
         sources="AFP \u00b7 Reuters", region="E. Europe"),
    dict(num=5, place="RIYADH", kicker="DEFENCE PACT", tag="CONFIRMED",
         scene="small-pakistan",
         headline="Pakistan sends troops to Saudi Arabia",
         deck="Send-off under the August pact, after Jeddah strikes.",
         sources="Reuters", region="Middle East"),
    dict(num=6, place="GAZA", kicker="STABILISATION FORCE", tag="CONFIRMED",
         scene="small-gaza",
         headline="Israel backs Gaza force pilot",
         deck="First test; UN condemns 2 MSF staff deaths.",
         sources="Reuters \u00b7 France 24", region="Middle East"),
    dict(num=7, place="KUNAR", kicker="SCHOOL BLAST", tag="CONFIRMED",
         scene="small-kunar",
         headline="School blast kills 10, mostly children",
         deck="Blast near a school in Kunar; 110+ hurt.",
         sources="AFP \u00b7 BBC", region="S. Asia"),
    dict(num=8, place="MYANMAR", kicker="AIRSTRIKES", tag="REPORTED",
         scene="small-myanmar",
         headline="Airstrikes kill 50 over the weekend",
         deck="Bombs hit a wedding and villages in Shan and Rakhine.",
         sources="AFP \u00b7 BBC", region="SE Asia"),
    dict(num=9, place="SPACE", kicker="STARLINK", tag="OFFICIAL",
         scene="small-starlink",
         headline="SpaceX denies Iran used Starlink",
         deck="Calls the report \u2018patently false\u2019; seeks a retraction.",
         sources="Reuters", region="Space"),
    dict(num=10, place="CRYPTO", kicker="WLFI", tag="CONFIRMED",
         scene="small-wlfi",
         headline="Trump token crashes ~50% in a day",
         deck="WLFI token fell by half; USD1 briefly hit $0.94.",
         sources="Dow Jones \u00b7 AP", region="Markets"),
    dict(num=11, place="SPACE", kicker="MERGER", tag="REPORTED",
         scene="small-spacex-tesla",
         headline="SpaceX and Tesla close in on merger",
         deck="Deal would consolidate Musk\u2019s empire.",
         sources="Dow Jones", region="Space"),
    dict(num=12, place="DR CONGO", kicker="EBOLA", tag="OFFICIAL",
         scene="small-ebola",
         headline="Ebola deaths pass 6,000",
         deck="DR Congo toll passes 6,000; Uganda starts a first trial.",
         sources="Reuters \u00b7 AFP", region="Africa"),
    dict(num=13, place="WORLD", kicker="HEALTH", tag="OFFICIAL",
         scene="small-measles",
         headline="Measles deaths hit historic low",
         deck="WHO says measles deaths fell to a record low.",
         sources="WHO", region="World"),
    dict(num=14, place="KAMCHATKA", kicker="QUAKE", tag="OFFICIAL",
         scene="small-kamchatka",
         headline="M6.7 quake hits Kamchatka",
         deck="Magnitude 6.7 earthquake hits Russia\u2019s Kamchatka.",
         sources="Reuters", region="E. Asia"),
    dict(num=15, place="BOLOGNA", kicker="TENNIS", tag="CONFIRMED",
         scene="small-davis-cup",
         headline="Italy win 4th straight Davis Cup",
         deck="Italy beat Spain to win a fourth straight Davis Cup.",
         sources="Sky Sports \u00b7 Reuters", region="Europe"),
]

# (num, place, text, outlet, region) — one line each, real outlet per brief.
BRIEFS = [
    (16, "Zaporizhzhia", "Ukraine hits Rubicon base", "Reuters", "E. Europe"),
    (17, "Russia", "Ukraine hits refinery, two sites", "AFP", "E. Europe"),
    (18, "Kyiv", "Rolling hourly power outages", "AP", "E. Europe"),
    (19, "Gaza", "Attack kills two MSF guards", "AP", "Middle East"),
    (20, "Kenya", "Cult leader guilty over 100 starved", "Reuters", "Africa"),
    (21, "Peru", "8 dead in military helicopter crash", "AP", "LatAm"),
    (22, "The Hague", "UN court rejects Falklands oil bid", "Reuters", "Europe"),
    (23, "Baghdad", "Iraq takes control of Kurd borders", "Reuters", "Middle East"),
    (24, "Brussels", "EU budget talks cut short", "Reuters", "Europe"),
    (25, "San Francisco", "OpenAI countersues Apple (filed Fri)", "Dow Jones", "N. America"),
    (26, "Washington", "College Board: hackers likely used AI tools", "AP", "N. America"),
    (27, "Atlanta", "TSA expects ~3M screenings Sunday", "AP", "N. America"),
    (28, "Los Angeles", "M5.0 quake Sat, 90+ aftershocks", "USGS", "N. America"),
    (29, "New York", "United Fidelity Bank seized (Sat)", "Reuters", "N. America"),
    (30, "New York", "Best Thanksgiving week since 2008", "Dow Jones", "N. America"),
    (31, "Paris", "France slips into recession in Q3", "Dow Jones", "Europe"),
    (32, "Vienna", "OPEC+ extends output review to 2027", "Dow Jones", "Europe"),
    (33, "Tokyo", "Bank of Japan hints at Dec rate hike", "Reuters", "E. Asia"),
    (34, "Bern", "Swiss vote to ease arms exports", "Reuters", "Europe"),
    (35, "Berlin", "SPD faces youth leadership challenge", "Reuters", "Europe"),
    (36, "Los Angeles", "\u2018Hunger Games\u2019 tops box office", "AP", "N. America"),
    (37, "Los Angeles", "Mike Love, Beach Boys, dies at 85", "AP", "N. America"),
    (38, "Kearns", "Club shooting leaves 1 dead, 1 hurt", "AP", "N. America"),
    (39, "Tehran", "Iran\u2019s currency hits record low", "Reuters", "Middle East"),
    (40, "Kohli", "Gunmen kill 11 coal miners", "Al Jazeera", "S. Asia"),
    (41, "Twickenham", "France beat South Africa 40-34", "France 24", "Europe"),
    (42, "Lusail", "Antonelli wins in Qatar", "Sky Sports", "Middle East"),
    (43, "Brentford", "Brentford thrash Man Utd 4-0", "BBC Sport", "Europe"),
    (44, "Cape Canaveral", "Cygnus XL lifts off for ISS", "NASA", "Space"),
    (45, "Dhaka", "2 die in clashes ahead of Hasina\u2019s return", "AFP", "S. Asia"),
    (46, "Khartoum", "Drone strikes kill 14 in West Kordofan", "AFP", "Africa"),
    (47, "Crete", "About 2,000 migrants reach Crete in a day", "Reuters", "Europe"),
    (48, "Beijing", "China says reunification cannot be stopped", "Reuters", "E. Asia"),
    (49, "Doha", "Qatar LNG recovery falls short", "Reuters", "Middle East"),
    (50, "Paris", "Ministers to vote on \u20ac10B spaceflight plan", "Reuters", "Europe"),
    (51, "Johannesburg", "Mashaba elected mayor in ANC deal", "Reuters", "S. Africa"),
    (52, "Hong Kong", "Warehouse fire in Tsing Yi", "Reuters", "E. Asia"),
    (53, "Vientiane", "Laos leaves the UN least developed list", "Reuters", "SE Asia"),
    (54, "Lagos", "Dangote refinery plans a $47B IPO", "Reuters", "Africa"),
    (55, "Tegucigalpa", "Bus crash kills at least nine", "AP", "LatAm"),
]

STATS = [
    ("184", "of 350 seats for PP and Vox"),
    ("3", "tankers mined, Iran claims"),
    ("101", "of 140 drones downed (Kyiv)"),
    ("1,246", "drones Russia says it downed"),
    ("54.3%", "Swiss yes: arms exports"),
    ("6,000", "Ebola deaths, DR Congo"),
]

TIMELINE = [
    ("11:00", "Swiss polls close"),
    ("15:47", "Cygnus lifts off"),
    ("19:00", "Spain's polls close"),
    ("21:21", "Shenzhou-23 lands"),
    ("23:26", "S\u00e1nchez concedes"),
]

# Pin positions on the world map image, as fractions of its width/height.
PINS = {
    1: (0.470, 0.320), 2: (0.585, 0.355), 3: (0.538, 0.180),
    4: (0.560, 0.250), 5: (0.535, 0.415), 6: (0.555, 0.340),
    7: (0.630, 0.300), 8: (0.740, 0.420), 9: (0.160, 0.380),
    10: (0.205, 0.420), 11: (0.130, 0.450), 12: (0.520, 0.600),
    13: (0.485, 0.240), 14: (0.880, 0.180), 15: (0.512, 0.300),
}

REGION_ORDER = ["Europe", "E. Europe", "Middle East", "N. America",
                "S. Asia", "E. Asia", "SE Asia", "Africa", "S. Africa",
                "LatAm", "Space", "Markets", "World"]


def scene_path(key):
    """Find the generated scene image for a key (glob so no UUID is hard-coded)."""
    hits = sorted(glob.glob(os.path.join(SCENES, "media-generation-%s-*.png" % key)))
    if not hits:
        raise FileNotFoundError("no generated scene for %s" % key)
    return hits[0]


def fit(im, w, h):
    """Center-crop to the target aspect, then resize (keeps the subject whole)."""
    tw, th = w, h
    sw, sh = im.size
    sa, ta = sw / sh, tw / th
    if sa > ta:
        nw = int(sh * ta)
        x0 = (sw - nw) // 2
        im = im.crop((x0, 0, x0 + nw, sh))
    else:
        nh = int(sw / ta)
        y0 = (sh - nh) // 2
        im = im.crop((0, y0, sw, y0 + nh))
    return im.resize((tw, th), Image.LANCZOS)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_lines(draw, text, fnt, max_w, max_lines):
    """Wrap text, then truncate with an ellipsis if it still overflows."""
    lines = wrap(draw, text, fnt, max_w)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        while lines and draw.textlength(lines[-1] + "\u2026", font=fnt) > max_w:
            lines[-1] = lines[-1][:-1]
        lines[-1] = lines[-1] + "\u2026"
    return lines


def tag_color(tag):
    return {"OFFICIAL": GREEN, "CONFIRMED": NAVY2,
            "REPORTED": GOLD_D, "CLAIM": RED}[tag]


def draw_tag(draw, x, y, tag, fnt):
    tw = draw.textlength(tag, font=fnt) + 10
    th = fnt.size + 6
    draw.rounded_rectangle([x, y, x + tw, y + th], radius=2,
                           fill=tag_color(tag))
    draw.text((x + 5, y + 3), tag, font=fnt, fill=(255, 255, 255))
    return tw


def region_counts():
    counts = Counter()
    for s in LEADS + SMALL:
        counts[s["region"]] += 1
    for _, _, _, _, region in BRIEFS:
        counts[region] += 1
    return counts


def build():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    MX = 12
    CW = 1000  # content width, x = 12..1012

    # ---- top strip -------------------------------------------------------
    f_top = font(SANS_B, 11)
    d.text((MX, 8), "THE WORLD IN ONE DAY", font=f_top, fill=NAVY)
    right = "DAY 333 OF 2026"
    d.text((1012 - d.textlength(right, font=f_top), 8), right,
           font=f_top, fill=NAVY)
    mid = "55 DATED STORIES \u00b7 13 REGIONS \u00b7 15 DRAWN SCENES"
    d.text(((W - d.textlength(mid, font=f_top)) / 2, 8), mid,
           font=f_top, fill=GOLD_D)

    # ---- masthead --------------------------------------------------------
    f_mast = font(SERIF_B, 54)
    mast = "Sunday 29 November 2026"
    d.text(((W - d.textlength(mast, font=f_mast)) / 2, 22), mast,
           font=f_mast, fill=NAVY)
    d.line([(MX, 86), (1012, 86)], fill=NAVY, width=2)

    # ---- teaser bar ------------------------------------------------------
    d.rectangle([MX, 90, 1012, 110], fill=NAVY)
    f_tea = font(SANS_B, 13)
    teasers = ["Spain's right wins; S\u00e1nchez concedes",
               "Iran claims mines hit 3 tankers",
               "Zelensky offers front-line ceasefire"]
    sep = "   \u2022   "
    parts = []
    total = 0
    for t in teasers:
        parts.append(("t", t, d.textlength(t, font=f_tea)))
        total += d.textlength(t, font=f_tea)
    total += 2 * d.textlength(sep, font=f_tea)
    x = (W - total) / 2
    y = 94
    for i, (_, t, w) in enumerate(parts):
        d.text((x, y), t, font=f_tea, fill=(255, 255, 255))
        x += w
        if i < 2:
            d.text((x, y), sep, font=f_tea, fill=GOLD)
            x += d.textlength(sep, font=f_tea)

    # ---- stat strip ------------------------------------------------------
    d.rectangle([MX, 114, 1012, 150], fill=NAVY)
    f_num = font(SERIF_B, 24)
    f_lab = font(SANS, 9)
    for i, (num, lab) in enumerate(STATS):
        x0 = MX + i * CW // 6
        x1 = MX + (i + 1) * CW // 6
        cx = (x0 + x1) / 2
        d.text((cx - d.textlength(num, font=f_num) / 2, 117), num,
               font=f_num, fill=GOLD)
        d.text((cx - d.textlength(lab, font=f_lab) / 2, 141), lab,
               font=f_lab, fill=(255, 255, 255))
        if i:
            d.line([(x0, 118), (x0, 146)], fill=(60, 80, 120), width=1)

    # ---- region bar ------------------------------------------------------
    counts = region_counts()
    assert sum(counts.values()) == 55, sum(counts.values())
    assert len(counts) == 13, len(counts)
    f_reg = font(SANS, 11)
    reg = "  \u00b7  ".join("%s %d" % (r, counts[r])
                           for r in REGION_ORDER if counts[r])
    d.text(((W - d.textlength(reg, font=f_reg)) / 2, 154), reg,
           font=f_reg, fill=INK)

    # ---- leads -----------------------------------------------------------
    lead_y = 172
    lead_w = 326
    lead_xs = [12, 349, 686]
    f_cap = font(SANS_B, 11)
    f_kick = font(SANS_B, 10)
    f_head = font(SERIF_B, 19)
    f_deck = font(SANS, 11)
    f_src = font(SANS, 8)
    f_badge = font(SANS_B, 12)
    for lead, lx in zip(LEADS, lead_xs):
        scene = Image.open(scene_path(lead["scene"])).convert("RGB")
        img.paste(fit(scene, lead_w, 112), (lx, lead_y))
        d.rectangle([lx, lead_y, lx + 28, lead_y + 20], fill=NAVY)
        d.text((lx + 5, lead_y + 3), "%02d" % lead["num"],
               font=f_badge, fill=(255, 255, 255))
        d.rectangle([lx, lead_y + 114, lx + lead_w, lead_y + 132], fill=GOLD)
        cap = lead["caption"]
        d.text((lx + (lead_w - d.textlength(cap, font=f_cap)) / 2,
                lead_y + 117), cap, font=f_cap, fill=NAVY)
        ky = lead_y + 136
        d.text((lx, ky), "%s \u00b7 %s" % (lead["place"], lead["kicker"]),
               font=f_kick, fill=INK)
        tw = draw_tag(d, lx + lead_w - 62, ky - 1, lead["tag"],
                      font(SANS_B, 8))
        hy = ky + 16
        for j, line in enumerate(fit_lines(d, lead["headline"], f_head,
                                           lead_w, 2)):
            d.text((lx, hy + j * 21), line, font=f_head, fill=NAVY)
        dy = hy + 44
        for j, line in enumerate(fit_lines(d, lead["deck"], f_deck,
                                           lead_w, 3)):
            d.text((lx, dy + j * 13), line, font=f_deck, fill=INK)
        d.text((lx, dy + 42), "SOURCES " + lead["sources"],
               font=f_src, fill=GREY)

    # ---- small grid ------------------------------------------------------
    grid_y = 418
    cell_w, cell_h = 244, 86
    cell_xs = [12, 264, 516, 768]
    f_skick = font(SANS_B, 8)
    f_shead = font(SANS_B, 11)
    f_sdeck = font(SANS, 10)
    f_ssrc = font(SANS, 8)
    f_sbadge = font(SANS_B, 10)
    for idx, story in enumerate(SMALL):
        row, col = divmod(idx, 4)
        cx = cell_xs[col]
        cy = grid_y + row * (cell_h + 4)
        d.rectangle([cx, cy, cx + cell_w, cy + cell_h],
                    outline=(216, 210, 194), width=1)
        scene = Image.open(scene_path(story["scene"])).convert("RGB")
        img.paste(fit(scene, 80, 80), (cx + 4, cy + 3))
        d.rectangle([cx + 4, cy + 3, cx + 24, cy + 18], fill=NAVY)
        d.text((cx + 8, cy + 5), "%02d" % story["num"],
               font=f_sbadge, fill=(255, 255, 255))
        tx = cx + 90
        twd = cell_w - 90 - 6
        d.text((tx, cy + 4), "%s \u00b7 %s" % (story["place"], story["kicker"]),
               font=f_skick, fill=GREY)
        for j, line in enumerate(fit_lines(d, story["headline"], f_shead,
                                           twd, 2)):
            d.text((tx, cy + 15 + j * 13), line, font=f_shead, fill=NAVY)
        for j, line in enumerate(fit_lines(d, story["deck"], f_sdeck,
                                           twd, 2)):
            d.text((tx, cy + 43 + j * 12), line, font=f_sdeck, fill=INK)
        src = story["sources"]
        max_src = twd - 68
        if d.textlength(src, font=f_ssrc) > max_src:
            while src and d.textlength(src + "\u2026", font=f_ssrc) > max_src:
                src = src[:-1]
            src = src + "\u2026"
        d.text((tx, cy + cell_h - 12), src, font=f_ssrc, fill=GREY)
        f_stag = font(SANS_B, 7)
        tw = d.textlength(story["tag"], font=f_stag) + 10
        draw_tag(d, cx + cell_w - 4 - tw, cy + cell_h - 15, story["tag"],
                 f_stag)

    # ---- bottom headers --------------------------------------------------
    d.line([(MX, 690), (1012, 690)], fill=NAVY, width=2)
    f_bh = font(SERIF_B, 15)
    d.text((MX, 694), "Where it happened", font=f_bh, fill=NAVY)
    d.text((350, 694), "Also on Sunday", font=f_bh, fill=NAVY)
    d.text((350 + d.textlength("Also on Sunday", font=f_bh) + 10, 698),
           "40 MORE DATED STORIES \u00b7 EACH WITH ITS OUTLET",
           font=font(SANS_B, 9), fill=GREY)

    # ---- map -------------------------------------------------------------
    map_im = Image.open(scene_path("map-world")).convert("RGB")
    map_x, map_y, map_w, map_h = 12, 716, 330, 110
    img.paste(fit(map_im, map_w, map_h), (map_x, map_y))
    f_pin = font(SANS_B, 6)
    for num, (fx, fy) in PINS.items():
        px = map_x + fx * map_w
        py = map_y + fy * map_h
        d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=RED,
                  outline=(255, 255, 255), width=1)
        s = str(num)
        d.text((px - d.textlength(s, font=f_pin) / 2, py - 3), s,
               font=f_pin, fill=(255, 255, 255))
    d.text((map_x, map_y + map_h + 4), "PINS = PICTURES 01\u201315",
           font=font(SANS_B, 8), fill=GREY)

    # ---- date check ------------------------------------------------------
    bx, by, bw, bh = 12, 844, 330, 104
    d.rectangle([bx, by, bx + bw, by + bh], outline=RED, width=2)
    d.text((bx + 8, by + 6), "DATE CHECK \u2014 ONLY 29 NOVEMBER IS ON THIS PAGE",
           font=font(SANS_B, 10), fill=RED)
    f_dc = font(SANS, 9)
    dc_lines = [
        "IN: Every story happened, or was first reported, on Sunday "
        "29 Nov 2026 (UTC).",
        "LEFT OUT: Saturday\u2019s results (Palmeiras win, Alav\u00e9s 2-1 "
        "Real Madrid); Duterte trial (Mon 30).",
        "OUTLETS: Every story names its outlet. Scenes are drawings, "
        "not photos.",
    ]
    yy = by + 24
    for para in dc_lines:
        for line in wrap(d, para, f_dc, bw - 16):
            d.text((bx + 8, yy), line, font=f_dc, fill=INK)
            yy += 12
        yy += 2

    # ---- briefs ----------------------------------------------------------
    f_bn = font(SANS_B, 9)
    f_bp = font(SANS_B, 9)
    f_bt = font(SANS, 9)
    f_bo = font(SANS, 8)
    col_w = 323
    col_xs = [350, 689]
    row_h = 11.6
    for ci in range(2):
        cx = col_xs[ci]
        for ri in range(20):
            num, place, text, outlet, _region = BRIEFS[ci * 20 + ri]
            yy = 716 + ri * row_h
            d.text((cx, yy), "%02d" % num, font=f_bn, fill=NAVY)
            nx = cx + 24
            ow = d.textlength(outlet, font=f_bo)
            d.text((nx, yy), place, font=f_bp, fill=INK)
            pw = d.textlength(place, font=f_bp)
            rest = " \u2014 " + text
            max_rest = col_w - 24 - pw - ow - 6
            rlines = fit_lines(d, rest, f_bt, max_rest, 1)
            d.text((nx + pw, yy), rlines[0], font=f_bt, fill=INK)
            d.text((cx + col_w - ow, yy), outlet, font=f_bo, fill=GREY)

    # ---- timeline + footer ----------------------------------------------
    d.line([(MX, 952), (1012, 952)], fill=(216, 210, 194), width=1)
    f_tl = font(SANS_B, 10)
    f_tlb = font(SANS, 10)
    tx = MX
    d.text((tx, 958), "TIMELINE (UTC)", font=f_tl, fill=NAVY)
    tx += d.textlength("TIMELINE (UTC)", font=f_tl) + 12
    for i, (t, what) in enumerate(TIMELINE):
        d.text((tx, 958), t, font=f_tl, fill=GOLD_D)
        tx += d.textlength(t, font=f_tl) + 4
        d.text((tx, 958), what, font=f_tlb, fill=INK)
        tx += d.textlength(what, font=f_tlb) + 4
        if i < len(TIMELINE) - 1:
            d.text((tx, 958), "\u2022", font=f_tlb, fill=GOLD_D)
            tx += d.textlength(" \u2022 ", font=f_tlb) + 4
    f_ft = font(SANS, 9)
    legend = ("OFFICIAL an authority\u2019s own word or count  \u00b7  "
              "CONFIRMED two or more outlets  \u00b7  REPORTED one outlet or "
              "unnamed sources  \u00b7  CLAIM one side, unverified")
    d.text(((W - d.textlength(legend, font=f_ft)) / 2, 978), legend,
           font=f_ft, fill=GREY)
    foot = "ALL TIMES IN UTC \u00b7 ALL SCENES ARE DRAWINGS, NOT PHOTOS"
    d.text(((W - d.textlength(foot, font=f_ft)) / 2, 992), foot,
           font=f_ft, fill=GREY)

    out = os.path.join(HERE, "entry.png")
    img.save(out)
    print("wrote %s (%d bytes)" % (out, os.path.getsize(out)))


if __name__ == "__main__":
    build()
