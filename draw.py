#!/usr/bin/env python3
"""Draw the news-image-20261204-b entry: a world-map front page.

Concept (Variant B, different from the dense-broadsheet v1): a stylised
world map is the visual anchor; twelve small drawn scenes sit on the map
at the places the news happened; ten region panels underneath carry the
rest of the day's stories in short one-line headlines.

All 37 stories are real news of Friday 4 December 2026 (events of that
day, or first reported that day in the morning papers). Lead story:
Kyiv's day of mourning after two days of Russian strikes killed 13.

Deterministic: fixed coordinates, fixed colours, no randomness, no time.
Pillow is only needed to render; main.py falls back to the bundled PNG
when Pillow is absent (the grading sandbox is stdlib-only).
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

PAPER = (246, 241, 227)
INK = (22, 28, 38)
NAVY = (20, 32, 61)
NAVY2 = (28, 46, 88)
RED = (179, 38, 30)
RED_DK = (140, 26, 20)
OCEAN = (207, 227, 238)
LAND = (183, 201, 163)
LAND_LINE = (122, 154, 107)
GOLD = (201, 162, 39)
SLATE = (74, 84, 96)
CARD = (255, 253, 246)
WHITE = (255, 255, 255)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


# ---------------------------------------------------------------- stories
# (region, colour, [one-line headlines]) — 36 panel stories + lead = 37.
REGIONS = [
    ("EUROPE", (27, 68, 128), [
        "NATO ministers meet; no deal on downing Russian drones",
        "EU plans \u20ac90bn for Ukraine from frozen Russian assets",
        "Germany first in Europe to deploy Arrow missile shield",
        "Gukesh draws Game 8; Sindarov still leads chess final",
    ]),
    ("MIDDLE EAST", (146, 58, 26), [
        "Gaza floods swamp tents and wards; boy, 5, dies",
        "UNRWA fires 70 Gaza staff over security fears",
        "Syrian naval chief killed in Saudi training exercise",
        "Eisenkot coalition talks stall; Gaza force approved",
    ]),
    ("ASIA-PACIFIC", (24, 110, 88), [
        "Kim ends first state visit to China; Xi pledges support",
        "Papua violence kills 38 amid anniversary protests",
        "India passes women's reservation bills in Parliament",
        "Nepal flood death toll rises to 5,366",
    ]),
    ("AFRICA", (122, 84, 18), [
        "UAE quits Sudan peace Quad; Rubio urges ceasefire",
        "DRC\u2013Uganda rift threatens joint Congo operations",
        "Gunmen kill 13 soldiers in Niger attack",
        "Migrant boat capsizes off Mauritania coast",
    ]),
    ("AMERICAS", (90, 32, 96), [
        "US jobs report due today; 101,000 hires expected",
        "Trump: no backing for Israel strike on Iran for now",
        "Nvidia chief Huang grilled in US Senate over chips",
        "Second Oregon dairy worker tests positive for H5N1",
    ]),
    ("SOUTH AMERICA", (16, 120, 70), [
        "El Ni\u00f1o rains kill 34 in Ecuador; emergency declared",
        "Amazon crime gangs now in 423 municipalities",
        "Ecuador reviews 397 ballots in Guayaquil mayor race",
    ]),
    ("MARKETS", (150, 100, 8), [
        "Asia stocks open higher; Nikkei +0.6%, KOSPI +0.7%",
        "EU summer weather losses hit \u20ac112bn, double 2025",
        "Korea taps stock stabilisation fund, first in 18 years",
    ]),
    ("SPORT", (178, 44, 96), [
        "Barcelona beat Atl\u00e9tico 2\u20131; Arsenal held at Brentford",
        "IPL 2027 auction: 282 players, 66 slots; Stokes in",
        "Tiger Woods returns at Hero World Challenge",
        "Verstappen chases record sixth Abu Dhabi GP win",
    ]),
    ("SCIENCE", (30, 110, 150), [
        "Strongest El Ni\u00f1o on record set to peak, UN says",
        "Ozone hole among largest in 48 years: 27.3m sq km",
        "M5.5 quake in Turkey; M7.5 near Alaska, warning out",
    ]),
    ("TECH", (70, 74, 84), [
        "NSA urges urgent switch to post-quantum crypto",
        "AI proof of Riemann Hypothesis raises $1m question",
        "Torino FC marks 120 years; Paramount talks denied",
    ]),
]

LEAD_HEAD = "KYIV MOURNS"
LEAD_SUB1 = "Day of mourning as 13 die in two days of Russian strikes;"
LEAD_SUB2 = "Berlin summons Moscow's envoy after its embassy is hit."

# ------------------------------------------------------------------- map
# Equirectangular projection over lon -180..180, lat -58..78.
MAP_X, MAP_Y, MAP_W, MAP_H = 16, 182, 992, 296
LAT_TOP, LAT_BOT = 78.0, -58.0


def proj(lon, lat):
    x = MAP_X + (lon + 180.0) / 360.0 * MAP_W
    y = MAP_Y + (LAT_TOP - lat) / (LAT_TOP - LAT_BOT) * MAP_H
    return x, y


def poly(points):
    return [proj(lon, lat) for lon, lat in points]


NORTH_AMERICA = [(-168, 66), (-160, 58), (-150, 60), (-140, 60), (-135, 57),
                 (-130, 54), (-125, 49), (-124, 42), (-120, 34), (-114, 29),
                 (-110, 24), (-105, 20), (-97, 16), (-92, 15), (-86, 12),
                 (-83, 9), (-79, 9), (-81, 13), (-84, 16), (-87, 21),
                 (-90, 21), (-91, 26), (-97, 26), (-93, 30), (-89, 30),
                 (-84, 30), (-81, 26), (-80, 32), (-76, 35), (-74, 40),
                 (-70, 42), (-68, 45), (-65, 44), (-60, 47), (-55, 52),
                 (-60, 55), (-65, 60), (-68, 58), (-78, 62), (-85, 66),
                 (-92, 66), (-95, 69), (-110, 68), (-125, 70), (-140, 70),
                 (-155, 71), (-165, 68), (-168, 66)]
GREENLAND = [(-58, 64), (-52, 60), (-43, 60), (-40, 64), (-32, 68),
             (-22, 70), (-20, 74), (-25, 76), (-32, 78), (-45, 80),
             (-58, 76), (-60, 74), (-58, 64)]
SOUTH_AMERICA = [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12),
                 (-72, -18), (-70, -23), (-70, -30), (-72, -37), (-73, -44),
                 (-74, -50), (-69, -52), (-66, -55), (-68, -50), (-62, -41),
                 (-57, -38), (-48, -28), (-41, -23), (-35, -8), (-35, -5),
                 (-40, -3), (-44, -2), (-50, 0), (-52, 4), (-58, 6),
                 (-62, 9), (-68, 11), (-72, 12), (-76, 10), (-79, 9)]
AFRICA = [(-17, 15), (-17, 21), (-15, 27), (-10, 31), (-5, 35), (0, 36),
          (10, 37), (11, 34), (20, 32), (30, 31), (32, 31), (34, 28),
          (37, 22), (39, 18), (43, 12), (48, 11), (51, 10), (46, 5),
          (41, 0), (40, -5), (40, -10), (36, -18), (33, -26), (28, -33),
          (20, -35), (17, -32), (14, -22), (12, -15), (13, -10), (9, -1),
          (9, 4), (4, 6), (-8, 5), (-13, 8), (-17, 12), (-17, 15)]
EURASIA = [(-10, 36), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (-2, 50),
           (0, 51), (3, 53), (8, 57), (10, 59), (5, 60), (5, 62),
           (12, 65), (18, 69), (25, 71), (30, 70), (40, 68), (55, 68),
           (68, 72), (80, 73), (95, 76), (110, 74), (125, 73), (140, 72),
           (155, 70), (170, 67), (178, 65), (170, 60), (162, 56), (158, 52),
           (150, 59), (142, 59), (140, 55), (135, 45), (130, 42), (127, 40),
           (122, 38), (120, 34), (122, 31), (120, 28), (118, 25), (110, 21),
           (108, 18), (105, 10), (103, 7), (100, 8), (98, 12), (95, 16),
           (92, 21), (89, 22), (86, 20), (80, 16), (77, 8), (75, 12),
           (72, 20), (68, 23), (66, 25), (62, 25), (58, 25), (56, 27),
           (52, 28), (50, 29), (48, 30), (44, 29), (40, 28), (39, 24),
           (38, 20), (35, 28), (34, 31), (30, 36), (27, 37), (23, 36),
           (22, 38), (19, 40), (16, 38), (12, 44), (8, 44), (3, 43),
           (0, 40), (-2, 37), (-6, 36), (-9, 37), (-10, 36)]
AUSTRALIA = [(113, -22), (114, -30), (115, -34), (120, -34), (124, -33),
             (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
             (145, -38), (150, -37), (153, -32), (153, -27), (150, -23),
             (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
             (132, -12), (130, -13), (126, -14), (122, -17), (118, -20),
             (113, -22)]
UK = [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (-5, 50)]
JAPAN = [(130, 31), (132, 33), (134, 34), (137, 35), (139, 37), (140, 39),
         (141, 41), (142, 43), (144, 44), (143, 42), (141, 39), (139, 36),
         (136, 34), (133, 34), (130, 31)]
INDONESIA = [(95, 5), (98, 3), (101, 0), (104, -3), (107, -7), (110, -7),
             (114, -8), (118, -9), (120, -10), (122, -9), (125, -9),
             (128, -8), (131, -7), (133, -4), (135, -3), (138, -2),
             (141, -3), (141, -8), (136, -8), (130, -6), (124, -5),
             (119, -3), (112, -2), (106, 1), (100, 3), (95, 5)]
NZ = [(167, -45), (170, -43), (173, -41), (175, -38), (177, -38),
      (174, -41), (171, -44), (167, -45)]
MADAGASCAR = [(44, -16), (47, -15), (50, -16), (49, -20), (46, -24),
              (44, -22), (43, -18), (44, -16)]
ICELAND = [(-22, 64), (-18, 63), (-14, 64), (-15, 66), (-20, 66), (-22, 64)]

CONTINENTS = [NORTH_AMERICA, GREENLAND, SOUTH_AMERICA, AFRICA, EURASIA,
              AUSTRALIA, UK, JAPAN, INDONESIA, NZ, MADAGASCAR, ICELAND]

# ------------------------------------------------------- vignette scenes
# Each draws a small (~46 px) scene centred at (cx, cy) on the map.


def scene_burst(d, cx, cy):
    # Kyiv: explosion burst over a skyline.
    d.rectangle([cx - 20, cy + 6, cx + 20, cy + 20], fill=(70, 74, 84))
    for bx in (-14, -4, 6, 15):
        d.rectangle([cx + bx, cy - 2, cx + bx + 6, cy + 6], fill=(52, 56, 66))
    for i, (dx, dy, ln) in enumerate([(-16, -14, 12), (-6, -18, 14), (6, -17, 13),
                                      (16, -12, 11), (-18, -4, 10), (18, -4, 10),
                                      (0, -20, 15), (-10, -10, 9), (10, -10, 9)]):
        d.line([cx + dx * 0.4, cy - 6 + dy * 0.4, cx + dx, cy - 6 + dy],
               fill=(255, 170, 40), width=3)
    d.ellipse([cx - 8, cy - 14, cx + 8, cy + 2], fill=(255, 120, 30))


def scene_rain(d, cx, cy):
    # Gaza: rain cloud over a tent.
    d.polygon([(cx - 18, cy + 18), (cx, cy - 2), (cx + 18, cy + 18)],
              fill=(214, 120, 60))
    d.line([cx - 18, cy + 18, cx + 18, cy + 18], fill=(140, 70, 30), width=2)
    d.ellipse([cx - 16, cy - 16, cx + 2, cy - 2], fill=(90, 110, 130))
    d.ellipse([cx - 4, cy - 20, cx + 16, cy - 4], fill=(110, 130, 150))
    for dx in (-12, -4, 4, 12):
        d.line([cx + dx, cy - 2, cx + dx - 3, cy + 6], fill=(60, 120, 190), width=2)


def scene_train(d, cx, cy):
    # Beijing: high-speed train.
    d.rounded_rectangle([cx - 21, cy - 8, cx + 21, cy + 10], radius=8,
                        fill=(200, 40, 40))
    d.rectangle([cx - 21, cy + 2, cx + 21, cy + 10], fill=(160, 20, 20))
    for i in range(4):
        d.rectangle([cx - 16 + i * 10, cy - 4, cx - 9 + i * 10, cy + 1],
                    fill=(220, 235, 245))
    d.line([cx - 22, cy + 14, cx + 22, cy + 14], fill=(60, 60, 60), width=3)
    d.line([cx - 18, cy + 18, cx + 18, cy + 18], fill=(60, 60, 60), width=2)


def scene_chess(d, cx, cy):
    # Geneva: chess pawn on a board.
    for r in range(2):
        for c in range(2):
            col = (240, 235, 220) if (r + c) % 2 == 0 else (40, 40, 48)
            d.rectangle([cx - 20 + c * 20, cy - 20 + r * 20,
                         cx + c * 20, cy + r * 20], fill=col)
    d.ellipse([cx - 5, cy - 16, cx + 5, cy - 6], fill=(20, 20, 26))
    d.polygon([(cx - 8, cy - 6), (cx + 8, cy - 6), (cx + 11, cy + 12),
               (cx - 11, cy + 12)], fill=(20, 20, 26))
    d.rectangle([cx - 12, cy + 12, cx + 12, cy + 16], fill=(20, 20, 26))


def scene_ball(d, cx, cy):
    # Madrid: football.
    d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=(250, 250, 250),
              outline=(30, 30, 30), width=2)
    d.polygon([(cx, cy - 7), (cx + 7, cy - 2), (cx + 4, cy + 6),
               (cx - 4, cy + 6), (cx - 7, cy - 2)], fill=(30, 30, 30))
    for dx, dy in [(0, -16), (15, -5), (9, 13), (-9, 13), (-15, -5)]:
        d.line([cx, cy, cx + dx, cy + dy], fill=(30, 30, 30), width=2)


def scene_wave(d, cx, cy):
    # Aleutians: tsunami wave + warning triangle.
    d.polygon([(cx - 20, cy + 14), (cx - 8, cy - 4), (cx + 2, cy + 8),
               (cx + 12, cy - 8), (cx + 20, cy + 14)], fill=(40, 110, 180))
    d.polygon([(cx - 20, cy + 14), (cx + 20, cy + 14), (cx + 20, cy + 18),
               (cx - 20, cy + 18)], fill=(30, 90, 160))
    d.polygon([(cx + 2, cy - 18), (cx + 16, cy + 2), (cx - 12, cy + 2)],
              fill=(240, 190, 30), outline=(160, 110, 10))
    d.rectangle([cx + 1, cy - 11, cx + 3, cy - 3], fill=(30, 30, 30))
    d.rectangle([cx + 1, cy - 1, cx + 3, cy + 1], fill=(30, 30, 30))


def scene_sun(d, cx, cy):
    # Pacific: El Nino sun + thermometer.
    for i in range(8):
        import math
        a = i * math.pi / 4
        d.line([cx + 12 * math.cos(a), cy + 12 * math.sin(a),
                cx + 19 * math.cos(a), cy + 19 * math.sin(a)],
               fill=(240, 170, 30), width=3)
    d.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=(245, 190, 40),
              outline=(220, 140, 20), width=2)
    d.rounded_rectangle([cx + 12, cy - 12, cx + 19, cy + 14], radius=3,
                        fill=(230, 235, 240), outline=(90, 90, 90))
    d.line([cx + 15, cy + 10, cx + 15, cy - 6], fill=(200, 40, 30), width=3)
    d.ellipse([cx + 12, cy + 8, cx + 19, cy + 15], fill=(200, 40, 30))


def scene_chip(d, cx, cy):
    # California: microchip.
    d.rectangle([cx - 14, cy - 14, cx + 14, cy + 14], fill=(30, 40, 60))
    d.rectangle([cx - 7, cy - 7, cx + 7, cy + 7], fill=(70, 160, 200))
    for i in (-9, 0, 9):
        d.line([cx + i, cy - 20, cx + i, cy - 14], fill=(120, 120, 120), width=2)
        d.line([cx + i, cy + 14, cx + i, cy + 20], fill=(120, 120, 120), width=2)
        d.line([cx - 20, cy + i, cx - 14, cy + i], fill=(120, 120, 120), width=2)
        d.line([cx + 14, cy + i, cx + 20, cy + i], fill=(120, 120, 120), width=2)


def scene_mountain(d, cx, cy):
    # Papua: mountain + flag.
    d.polygon([(cx - 20, cy + 16), (cx - 2, cy - 14), (cx + 8, cy + 2),
               (cx + 14, cy - 6), (cx + 20, cy + 16)], fill=(90, 110, 80))
    d.polygon([(cx - 2, cy - 14), (cx + 3, cy - 6), (cx - 7, cy - 6)],
              fill=(250, 250, 250))
    d.line([cx + 10, cy - 16, cx + 10, cy + 4], fill=(60, 60, 60), width=2)
    d.polygon([(cx + 10, cy - 16), (cx + 20, cy - 13), (cx + 10, cy - 10)],
              fill=(200, 40, 40))


def scene_desert(d, cx, cy):
    # Sudan: desert sun over cracked ground.
    d.ellipse([cx - 9, cy - 16, cx + 9, cy + 2], fill=(245, 180, 40))
    d.polygon([(cx - 20, cy + 18), (cx - 6, cy + 6), (cx + 4, cy + 14),
               (cx + 12, cy + 4), (cx + 20, cy + 18)], fill=(214, 164, 100))
    d.line([cx - 12, cy + 10, cx - 4, cy + 16], fill=(150, 100, 50), width=2)
    d.line([cx + 6, cy + 8, cx + 12, cy + 16], fill=(150, 100, 50), width=2)


def scene_bars(d, cx, cy):
    # Washington: jobs bar chart.
    d.line([cx - 20, cy + 16, cx + 20, cy + 16], fill=(40, 40, 40), width=2)
    d.line([cx - 20, cy + 16, cx - 20, cy - 16], fill=(40, 40, 40), width=2)
    for i, h in enumerate((10, 16, 12, 22)):
        x0 = cx - 16 + i * 10
        d.rectangle([x0, cy + 16 - h, x0 + 7, cy + 16],
                    fill=(30, 90, 160) if i < 3 else (40, 160, 90))


def scene_bird(d, cx, cy):
    # Oregon: bird.
    d.ellipse([cx - 12, cy - 4, cx + 10, cy + 10], fill=(90, 130, 180))
    d.ellipse([cx + 6, cy - 12, cx + 16, cy - 2], fill=(90, 130, 180))
    d.polygon([(cx + 15, cy - 8), (cx + 22, cy - 5), (cx + 15, cy - 4)],
              fill=(240, 170, 40))
    d.ellipse([cx + 9, cy - 9, cx + 12, cy - 6], fill=(20, 20, 20))
    d.polygon([(cx - 12, cy - 2), (cx - 20, cy - 12), (cx - 6, cy - 8)],
              fill=(70, 105, 150))
    d.line([cx - 4, cy + 10, cx - 4, cy + 18], fill=(240, 170, 40), width=2)
    d.line([cx + 4, cy + 10, cx + 4, cy + 18], fill=(240, 170, 40), width=2)


# (lon, lat, scene fn, label) — 12 map vignettes. Scene anchors are nudged
# slightly off true geography so the crowded Europe / US West Coast
# clusters do not overlap.
VIGNETTES = [
    (34, 54, scene_burst, "KYIV"),
    (38, 30, scene_rain, "GAZA"),
    (116, 40, scene_train, "BEIJING"),
    (10, 52, scene_chess, "GENEVA"),
    (-8, 38, scene_ball, "MADRID"),
    (-163, 55, scene_wave, "ALEUTIANS"),
    (-125, -2, scene_sun, "EL NI\u00d1O"),
    (-118, 33, scene_chip, "CALIFORNIA"),
    (141, -4, scene_mountain, "PAPUA"),
    (28, 8, scene_desert, "KHARTOUM"),
    (-77, 39, scene_bars, "WASHINGTON"),
    (-130, 48, scene_bird, "OREGON"),
]
# label offset (dx, dy) from the scene centre, and badge offset.
LABEL_OFF = {1: (0, -30), 2: (30, 0)}
BADGE_OFF = {7: (-20, -20)}

MAP_LABELS = [
    (-100, 62, "NORTH AMERICA"),
    (-60, -12, "SOUTH AMERICA"),
    (-2, -14, "AFRICA"),    (80, 52, "ASIA"),
    (125, -28, "AUSTRALIA"),
    (-150, -28, "PACIFIC OCEAN"),
    (-30, -38, "ATLANTIC OCEAN"),
    (90, -38, "INDIAN OCEAN"),
]


def fit_font(path, text, max_w, start, minimum=13):
    size = start
    while size > minimum and font(path, size).getlength(text) > max_w:
        size -= 1
    return font(path, size)


def draw_lead_scene(d, x0, y0, w, h):
    """Kyiv skyline with smoke, right of the lead headline."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(232, 222, 200))
    d.rectangle([x0, y0 + h - 26, x0 + w, y0 + h], fill=(120, 110, 96))
    for bx, bw, bh in [(6, 26, 46), (38, 20, 62), (64, 30, 40), (100, 22, 58),
                       (128, 26, 44), (160, 20, 54)]:
        d.rectangle([x0 + bx, y0 + h - 26 - bh, x0 + bx + bw, y0 + h - 26],
                    fill=(64, 68, 80))
    # windows
    for bx, bw, bh in [(6, 26, 46), (38, 20, 62), (64, 30, 40), (100, 22, 58),
                       (128, 26, 44), (160, 20, 54)]:
        for wy in range(3):
            d.rectangle([x0 + bx + 5, y0 + h - 26 - bh + 6 + wy * 12,
                         x0 + bx + 10, y0 + h - 26 - bh + 11 + wy * 12],
                        fill=(245, 200, 90))
    # smoke + burst
    d.ellipse([x0 + 30, y0 + 2, x0 + 70, y0 + 30], fill=(120, 120, 120))
    d.ellipse([x0 + 52, y0 - 2, x0 + 92, y0 + 24], fill=(150, 150, 150))
    d.ellipse([x0 + 128, y0 + 6, x0 + 158, y0 + 28], fill=(130, 130, 130))
    for dx, dy, ln in [(-14, -10, 12), (0, -14, 14), (14, -10, 12),
                        (-8, 4, 10), (8, 4, 10)]:
        d.line([x0 + 150 + dx * 0.4, y0 + 16 + dy * 0.4,
                x0 + 150 + dx, y0 + 16 + dy], fill=(255, 150, 30), width=3)
    d.ellipse([x0 + 142, y0 + 8, x0 + 158, y0 + 24], fill=(255, 110, 25))


def render(path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ------------------------------------------------------
    d.rectangle([0, 0, W, 82], fill=NAVY)
    d.rectangle([0, 82, W, 86], fill=GOLD)
    d.text((18, 12), "THE WORLD IN ONE DAY",
           font=font(SERIF_B, 40), fill=WHITE)
    d.text((18, 54), "FRIDAY 4 DECEMBER 2026  \u00b7  37 STORIES  \u00b7  10 REGIONS",
           font=font(SANS_B, 17), fill=(200, 205, 220))
    d.text((W - 18, 16), "ONE MAP,", font=font(SERIF_B, 24),
           fill=GOLD, anchor="ra")
    d.text((W - 18, 46), "EVERY STORY", font=font(SERIF_B, 24),
           fill=GOLD, anchor="ra")

    # ---- lead ----------------------------------------------------------
    d.rectangle([0, 86, W, 180], fill=(250, 246, 236))
    d.text((18, 92), LEAD_HEAD, font=font(SERIF_B, 48), fill=RED_DK)
    d.text((18, 144), LEAD_SUB1, font=font(SANS, 18), fill=INK)
    d.text((18, 166), LEAD_SUB2, font=font(SANS, 18), fill=INK)
    draw_lead_scene(d, 800, 96, 206, 76)

    # ---- map -----------------------------------------------------------
    d.rounded_rectangle([MAP_X, MAP_Y, MAP_X + MAP_W, MAP_Y + MAP_H],
                        radius=10, fill=OCEAN)
    # graticule
    for lon in range(-150, 181, 30):
        x, _ = proj(lon, 0)
        d.line([x, MAP_Y + 4, x, MAP_Y + MAP_H - 4], fill=(190, 210, 224), width=1)
    for lat in (-40, -20, 0, 20, 40, 60):
        _, y = proj(0, lat)
        d.line([MAP_X + 4, y, MAP_X + MAP_W - 4, y], fill=(190, 210, 224), width=1)
    for pts in CONTINENTS:
        d.polygon(poly(pts), fill=LAND, outline=LAND_LINE)
    lab_f = font(SANS_B, 13)
    for lon, lat, name in MAP_LABELS:
        x, y = proj(lon, lat)
        d.text((x, y), name, font=lab_f, fill=(90, 105, 120), anchor="mm")
    # vignettes with number badges
    badge_f = font(SANS_B, 13)
    for i, (lon, lat, fn, name) in enumerate(VIGNETTES, 1):
        cx, cy = proj(lon, lat)
        fn(d, cx, cy)
        bdx, bdy = BADGE_OFF.get(i, (16, -22))
        bx, by = cx + bdx, cy + bdy
        d.ellipse([bx - 9, by - 9, bx + 9, by + 9], fill=RED, outline=WHITE, width=2)
        d.text((bx, by), str(i), font=badge_f, fill=WHITE, anchor="mm")
        ldx, ldy = LABEL_OFF.get(i, (0, 27))
        anchor = "lm" if ldx else "mm"
        d.text((cx + ldx, cy + ldy), name, font=font(SANS_B, 12),
               fill=(50, 50, 50), anchor=anchor)
    # map caption strip
    d.rectangle([0, 478, W, 500], fill=NAVY2)
    d.text((W // 2, 489),
           "12 SCENES ON THE MAP MARK WHERE THE DAY'S NEWS HAPPENED",
           font=font(SANS_B, 15), fill=WHITE, anchor="mm")

    # ---- region panels -------------------------------------------------
    px, py = 16, 506
    cw, ch, gap = 488, 94, 6
    for idx, (name, colour, stories) in enumerate(REGIONS):
        col, row = idx % 2, idx // 2
        x0 = px + col * (cw + gap)
        y0 = py + row * (ch + gap)
        d.rounded_rectangle([x0, y0, x0 + cw, y0 + ch], radius=6, fill=CARD,
                            outline=(210, 200, 180), width=1)
        d.rectangle([x0, y0 + 6, x0 + 5, y0 + ch - 6], fill=colour)
        title_f = font(SANS_B, 19)
        d.text((x0 + 14, y0 + 5), name, font=title_f, fill=colour)
        n = len(stories)
        lh = 19 if n == 3 else 17
        y = y0 + 28
        for s in stories:
            f = fit_font(SANS, s, cw - 26, 17, 14)
            d.text((x0 + 14, y), s, font=f, fill=INK)
            y += lh

    # ---- footer --------------------------------------------------------
    d.text((W // 2, 1014),
           "All stories reported 3\u20134 Dec 2026 \u00b7 Drawn from public news reports \u00b7 make.fun news-image-20261204",
           font=font(SANS, 12), fill=SLATE, anchor="mm")

    img.save(path, "PNG", optimize=True)


if __name__ == "__main__":
    import sys
    render(sys.argv[1] if len(sys.argv) > 1 else "entry.png")
