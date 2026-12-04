#!/usr/bin/env python3
"""Draw 'The World in One Day' - Friday 4 December 2026.
Original design for vocaine's make.fun news-image-20261204 entry.
Everything drawn in code with PIL + DejaVu system fonts. No photos.
40 verified stories, 9 regions. All events happened or were first
reported on Friday 4 December 2026 (any timezone).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (247, 243, 234)      # warm paper
INK = (18, 38, 63)        # deep navy
NAVY = (18, 38, 63)
GOLD = (198, 142, 38)
RED = (178, 44, 36)
TEAL = (15, 118, 110)
BLUE = (37, 99, 235)
GREEN = (22, 125, 63)
PURPLE = (109, 64, 170)
ORANGE = (194, 94, 10)
SLATE = (71, 85, 105)
LIGHT = (255, 255, 255)
CARD = (255, 255, 255)
LINE = (214, 205, 190)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(size, bold=False):
    return ImageFont.truetype(FB if bold else FR, size)


def wrap(d, text, f, width):
    """Greedy word wrap, returns list of lines fitting width."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


# ---------------- data ----------------
# (num, region, field, colour, headline, subline, source, confidence)
LEADS = [
    (1, "UKRAINE", "CONFLICT", RED,
     "Kyiv mourns 13 killed in Russian strikes",
     "Opera singer Melnyk among the dead.",
     "BBC / Reuters", "HIGH"),
    (2, "INDIA", "ECONOMY", GREEN,
     "Central bank surprises with a +50bp rate hike to 6%",
     "Inflation tops 6%; growth forecast raised.",
     "Reuters", "HIGH"),
    (3, "VENEZUELA", "POLITICS", BLUE,
     "Exiled opposition leader Gonzalez returns home",
     "Crowds chant \u201celections now\u201d in Caracas.",
     "BBC", "HIGH"),
    (4, "N. KOREA", "POLITICS", PURPLE,
     "Kim returns home by dawn train after China visit",
     "KCNA: ties raised to a \u201cnew higher stage\u201d.",
     "KCNA / Reuters", "HIGH"),
    (5, "USA", "TECH", TEAL,
     "Nvidia chief tells Senate its chips are smuggled to China",
     "Panel authorises a subpoena of Lutnick.",
     "Senate Banking", "HIGH"),
    (6, "GAZA", "CONFLICT", RED,
     "500-strong international force could deploy in 60 days",
     "US general outlines the stabilisation force.",
     "Al Jazeera", "MEDIUM"),
    (7, "USA", "POLITICS", BLUE,
     "Trump signs permitting overhaul, touts Keystone XL",
     "Bipartisan bill signed in Washington.",
     "Dow Jones", "HIGH"),
    (8, "GULF", "ENERGY", ORANGE,
     "Attacks surge on tankers near the Strait of Hormuz",
     "Gulf loadings stay above 80% of pre-war levels.",
     "Reuters", "MEDIUM"),
    (9, "EUROPE", "POLITICS", BLUE,
     "EU states cut asylum relocation pledges for 2027",
     "Pool set at 30,000 relocations or \u20ac600m.",
     "Euronews", "HIGH"),
    (10, "SERBIA", "POLITICS", PURPLE,
     "Ruling party boycotts the presidential election",
     "Student-list professor now the favourite.",
     "Euronews", "HIGH"),
    (11, "GERMANY", "DIPLOMACY", TEAL,
     "Berlin summons Russian envoy, pledges more missiles",
     "More IRIS-T air defence pledged for Ukraine.",
     "Euronews", "HIGH"),
    (12, "MARKETS", "ECONOMY", GREEN,
     "Bitcoin suffers its sharpest daily sell-off in four years",
     "Gold and cybersecurity stocks climb instead.",
     "Dow Jones", "MEDIUM"),
    (13, "PHILIPPINES", "POLITICS", BLUE,
     "VP Sara Duterte takes the stand at her impeachment trial",
     "Trial nears its close; she denies the claims.",
     "Reuters", "HIGH"),
]

BRIEFS = [
    "US jobs report due 13:30 UTC \u2014 about 90,000 hires expected, jobless rate 4.1%",
    "France records its hottest year ever in 2026 \u2014 M\u00e9t\u00e9o-France",
    "Gaia telescope unveils its most detailed map of the Milky Way yet",
    "Extreme summer weather cost the EU \u20ac112bn \u2014 double last year",
    "Russia calls leaked Macron\u2013Burnham recording authentic",
    "Poland intercepts a Russian spy plane for the second time in two days",
    "Russia summons the French and British ambassadors over the leak",
    "Estonia to bar Russian and Belarusian property purchases from 2027",
    "Mercosur summit opens in Montevideo; Milei takes the chair",
    "Italy hit by a 24-hour general strike; trains stop nationwide",
    "Nikkei tops 62,000, then turns lower in choppy trade",
    "Kospi touches a bull market, then slips back",
    "Anthropic fast-tracked into the Nasdaq-100 weeks after listing",
    "Big Tech warns AI could break encryption; urges a post-quantum upgrade",
    "Tiger Woods shoots 77 on his return at the Hero World Challenge",
    "Spurs 1\u20131 Fulham: Bergvall rescues a point for Tottenham",
    "Man Utd lose 2\u20131 at Newcastle; Neville slams the \u201cmad\u201d high line",
    "Hakimi named African Player of the Year for a second year \u2014 CAF",
    "John Bolton due to be sentenced in Maryland",
    "Chess: Sindarov leads 5\u20133 in the Geneva world title, Game 9",
    "Manchester\u2019s Co-op Live evacuated over a suspected CS spray",
    "Gambia\u2019s Barrow pledges a two-term limit if re-elected",
    "Ethiopia\u2019s Abiy to become president after constitutional changes",
    "UN: 19 million people in Sudan face famine \u2014 Guterres",
    "DR Congo rebels advance on Uvira; authorities urge calm",
    "UAE quits the Sudan mediation Quad with immediate effect",
    "Sydney\u2019s first big heatwave: 40\u00b0C in the west, total fire bans",
]

REGIONS = [("N. AMERICA", 8), ("S. AMERICA", 2), ("EUROPE", 16),
           ("AFRICA", 5), ("MIDDLE EAST", 3), ("S. ASIA", 1),
           ("E. ASIA", 3), ("SE ASIA", 1), ("OCEANIA", 1)]

TIMELINE = [
    ("01:30", "Brent steadies near $93 after a 2.5% slide"),
    ("04:30", "India hikes rates by 50bp to 6%"),
    ("06:30", "Gonz\u00e1lez lands in Caracas; Kim home at dawn"),
    ("13:30", "US jobs report due \u2014 ~90,000 hires expected"),
    ("15:00", "Mercosur summit opens in Montevideo"),
    ("18:00", "EU deal, Serbia boycott, Berlin envoy reported"),
]

# simplified continent polygons (lon, lat) - rough, recognisable
CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 69), (-85, 66),
     (-80, 62), (-75, 58), (-65, 60), (-60, 52), (-55, 47), (-60, 44),
     (-70, 42), (-75, 35), (-80, 32), (-81, 26), (-84, 30), (-90, 21),
     (-95, 19), (-97, 16), (-92, 15), (-86, 13), (-83, 9), (-80, 8),
     (-95, 16), (-105, 20), (-110, 23), (-115, 29), (-120, 34), (-125, 40),
     (-125, 49), (-130, 55), (-140, 60), (-155, 58), (-165, 60)],
    # South America
    [(-80, 8), (-77, 4), (-79, -3), (-81, -6), (-77, -12), (-72, -18),
     (-70, -23), (-70, -30), (-72, -37), (-73, -44), (-70, -50), (-66, -55),
     (-65, -45), (-62, -39), (-58, -34), (-52, -32), (-48, -28), (-41, -23),
     (-38, -15), (-35, -8), (-40, -3), (-44, -2), (-50, 0), (-52, 4),
     (-58, 6), (-62, 9), (-72, 11), (-77, 8)],
    # Africa
    [(-17, 15), (-17, 21), (-15, 27), (-10, 31), (-5, 35), (0, 36),
     (10, 37), (11, 34), (19, 32), (25, 32), (30, 31), (32, 31),
     (34, 28), (37, 22), (39, 18), (43, 12), (48, 11), (51, 11),
     (51, 2), (47, -2), (41, -4), (40, -10), (39, -15), (35, -20),
     (33, -26), (28, -33), (20, -35), (17, -32), (15, -27), (13, -18),
     (12, -8), (9, -1), (9, 4), (-8, 5), (-13, 8), (-17, 12)],
    # Eurasia
    [(-10, 36), (-9, 43), (-2, 48), (-4, 50), (0, 51), (3, 53),
     (8, 55), (8, 57), (12, 56), (18, 56), (21, 55), (24, 58),
     (28, 60), (30, 62), (32, 68), (40, 68), (45, 68), (55, 69),
     (65, 69), (75, 72), (90, 75), (105, 77), (120, 73), (140, 72),
     (160, 70), (178, 66), (170, 60), (162, 56), (158, 52), (142, 50),
     (140, 42), (135, 43), (128, 38), (122, 31), (120, 25), (112, 22),
     (109, 18), (105, 10), (103, 2), (100, 6), (97, 10), (92, 16),
     (89, 22), (85, 19), (80, 15), (76, 8), (73, 16), (70, 20),
     (66, 25), (62, 25), (57, 26), (52, 26), (50, 29), (48, 30),
     (44, 29), (39, 21), (35, 28), (33, 31), (30, 36), (26, 38),
     (23, 36), (19, 42), (15, 44), (12, 44), (8, 44), (3, 43),
     (0, 40), (-2, 37), (-6, 36)],
    # Australia
    [(114, -22), (114, -30), (115, -35), (119, -34), (124, -33), (129, -32),
     (132, -32), (136, -35), (140, -38), (145, -38), (150, -37), (153, -32),
     (153, -27), (150, -23), (146, -19), (142, -15), (142, -11), (137, -12),
     (136, -15), (132, -12), (130, -13), (126, -14), (122, -17), (118, -20)],
]

# lon/lat of the 13 lead pins
PINS = {1: (31, 50), 2: (77, 28), 3: (-67, 10), 4: (126, 39), 5: (-77, 39),
        6: (34, 31), 7: (-100, 41), 8: (56, 26), 9: (4, 51), 10: (20, 45),
        11: (13, 52), 12: (-74, 41), 13: (121, 15)}

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# ---------- header ----------
d.rectangle([0, 0, W, 100], fill=NAVY)
d.rectangle([0, 100, W, 104], fill=GOLD)
d.text((18, 12), "THE WORLD IN ONE DAY", font=font(19, True), fill=(232, 196, 110))
d.text((18, 36), "FRIDAY 4 DECEMBER 2026", font=font(40, True), fill=LIGHT)
d.text((18, 80), "Every story below happened, or was first reported, on this one day.",
       font=font(13), fill=(196, 210, 224))
# count badge, top right
d.rounded_rectangle([700, 16, 1006, 88], radius=10, fill=(255, 255, 255))
d.text((853, 24), "40 VERIFIED STORIES", font=font(17, True), fill=NAVY, anchor="mt")
d.text((853, 48), "9 REGIONS  \u00b7  8 FIELDS", font=font(14, True), fill=RED, anchor="mt")
d.text((853, 68), "13 LEAD STORIES + 27 BRIEFS", font=font(12), fill=SLATE, anchor="mt")

# ---------- region bar ----------
y = 112
d.text((18, y), "REGIONS:", font=font(13, True), fill=INK)
x = 96
for name, n in REGIONS:
    label = f"{name} {n}"
    w = d.textlength(label, font=font(12, True)) + 18
    d.rounded_rectangle([x, y - 2, x + w, y + 22], radius=11, fill=NAVY)
    d.text((x + 9, y + 2), label, font=font(12, True), fill=(255, 255, 255))
    x += w + 7

# ---------- map + timeline row ----------
MAP_X0, MAP_Y0, MAP_X1, MAP_Y1 = 14, 146, 344, 300
d.rounded_rectangle([MAP_X0, MAP_Y0, MAP_X1, MAP_Y1], radius=8, fill=(226, 234, 242),
                    outline=LINE)
d.text((MAP_X0 + 10, MAP_Y0 + 6), "WHERE IT HAPPENED \u2014 13 LEAD STORIES PINNED",
       font=font(11, True), fill=INK)
mw, mh = MAP_X1 - MAP_X0 - 16, MAP_Y1 - MAP_Y0 - 30


def project(lon, lat):
    px = MAP_X0 + 8 + (lon + 180) / 360.0 * mw
    py = MAP_Y0 + 26 + (90 - lat) / 180.0 * mh
    return px, py


for poly in CONTINENTS:
    pts = [project(lon, lat) for lon, lat in poly]
    d.polygon(pts, fill=(163, 190, 211))
for num, (lon, lat) in PINS.items():
    px, py = project(lon, lat)
    d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED, outline=(255, 255, 255), width=2)
    d.text((px, py - 1), str(num), font=font(10, True), fill=(255, 255, 255), anchor="mm")

# timeline
TL_X0, TL_Y0 = 356, 146
d.rounded_rectangle([TL_X0, TL_Y0, 1010, 300], radius=8, fill=CARD, outline=LINE)
d.text((TL_X0 + 12, TL_Y0 + 6), "THE DAY IN UTC \u2014 WHEN THE STORIES LANDED",
       font=font(11, True), fill=INK)
d.line([TL_X0 + 24, TL_Y0 + 52, 998, TL_Y0 + 52], fill=GOLD, width=3)
slot_w = (998 - TL_X0 - 24) / 6
for i, (t, txt) in enumerate(TIMELINE):
    cx = TL_X0 + 24 + slot_w * i + slot_w / 2
    d.ellipse([cx - 6, TL_Y0 + 46, cx + 6, TL_Y0 + 58], fill=NAVY)
    d.text((cx, TL_Y0 + 66), t, font=font(13, True), fill=RED, anchor="mt")
    lines = wrap(d, txt, font(11), slot_w - 8)
    yy = TL_Y0 + 86
    for ln in lines[:4]:
        d.text((cx, yy), ln, font=font(11), fill=INK, anchor="mt")
        yy += 14

# ---------- lead cards ----------
GX, GY = 14, 312
CW, CH, GAP = 320, 80, 8
for i, (num, region, field, col, head, sub, src, conf) in enumerate(LEADS):
    r, c = divmod(i, 3)
    x0 = GX + c * (CW + GAP)
    y0 = GY + r * (CH + GAP)
    d.rounded_rectangle([x0, y0, x0 + CW, y0 + CH], radius=7, fill=CARD, outline=LINE)
    d.rounded_rectangle([x0, y0, x0 + 6, y0 + CH], radius=3, fill=col)
    d.ellipse([x0 + 14, y0 + 9, x0 + 38, y0 + 33], fill=col)
    d.text((x0 + 26, y0 + 20), str(num), font=font(13, True), fill=(255, 255, 255), anchor="mm")
    d.text((x0 + 44, y0 + 8), f"{region}  \u00b7  {field}", font=font(10, True), fill=col)
    lines = wrap(d, head, font(13, True), CW - 54)
    yy = y0 + 22
    for ln in lines[:2]:
        d.text((x0 + 44, yy), ln, font=font(13, True), fill=INK)
        yy += 15
    sub_lines = wrap(d, sub, font(10), CW - 54)
    if sub_lines:
        d.text((x0 + 44, y0 + 53), sub_lines[0], font=font(10), fill=SLATE)
    badge = "HIGH" if conf == "HIGH" else "MEDIUM"
    bw = d.textlength(badge, font=font(9, True)) + 12
    d.rounded_rectangle([x0 + CW - bw - 8, y0 + 6, x0 + CW - 8, y0 + 22], radius=8,
                        fill=GREEN if conf == "HIGH" else ORANGE)
    d.text((x0 + CW - bw - 8 + bw / 2, y0 + 8), badge, font=font(9, True),
           fill=(255, 255, 255), anchor="mt")
    d.text((x0 + 44, y0 + CH - 14), f"Source: {src}", font=font(9), fill=(120, 120, 120))

# ---------- DATE CHECK box (last row, spans 2 columns) ----------
r, c = divmod(13, 3)  # row 4, col 1 -> spans cols 1-2
x0 = GX + 1 * (CW + GAP)
y0 = GY + 4 * (CH + GAP)
x1 = x0 + 2 * CW + GAP
d.rounded_rectangle([x0, y0, x1, y0 + CH], radius=7, fill=(255, 248, 220), outline=GOLD, width=2)
d.text((x0 + 12, y0 + 7), "DATE CHECK \u2014 LEFT OUT ON PURPOSE", font=font(11, True), fill=RED)
d.text((x0 + 12, y0 + 24),
       "Spain election (30 Nov) \u00b7 S\u00e1nchez resigns (1 Dec) \u00b7 Kim\u2013Xi summit (2 Dec)",
       font=font(11), fill=INK)
d.text((x0 + 12, y0 + 40),
       "Kyiv strike kills 6 (2 Dec) \u00b7 Ecuador floods kill 34 (30 Nov)",
       font=font(11), fill=INK)
d.text((x0 + 12, y0 + 57), "Everything above happened, or was first reported, on 4 Dec 2026.",
       font=font(10, True), fill=SLATE)

# ---------- briefs ----------
BY = GY + 5 * (CH + GAP) + 10  # 312 + 420 + 10 = 742
d.text((18, BY), "THE REST OF THE DAY \u2014 27 MORE STORIES, NUMBERED 14\u201340",
       font=font(12, True), fill=INK)
d.line([18, BY + 20, 1006, BY + 20], fill=GOLD, width=2)
col_w = 488
y = BY + 28
half = (len(BRIEFS) + 1) // 2
for col_i, chunk in enumerate([BRIEFS[:half], BRIEFS[half:]]):
    x0 = 18 + col_i * (col_w + 12)
    yy = y
    for j, b in enumerate(chunk):
        num = 14 + (j if col_i == 0 else half + j)
        d.text((x0, yy), f"{num}.", font=font(11, True), fill=RED)
        lines = wrap(d, b, font(11), col_w - 26)
        d.text((x0 + 26, yy), lines[0], font=font(11), fill=INK)
        yy += 15
        if len(lines) > 1:
            d.text((x0 + 26, yy), lines[1], font=font(11), fill=INK)
            yy += 15

# ---------- footer ----------
d.line([18, 1006, 1006, 1006], fill=LINE)
d.text((18, 1011), "Sources: Reuters \u00b7 BBC \u00b7 Euronews \u00b7 Al Jazeera \u00b7 KCNA \u00b7 Dow Jones \u00b7 BLS \u00b7 ESA \u2014 all dated 4 Dec 2026",
       font=font(9), fill=SLATE)
d.text((1006, 1011), "vocaine \u00b7 make.fun", font=font(9, True), fill=SLATE, anchor="rt")

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, "PNG", optimize=True)
print("saved", out, os.path.getsize(out), "bytes")
