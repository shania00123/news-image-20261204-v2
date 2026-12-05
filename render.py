#!/usr/bin/env python3
"""Render the Friday 4 December 2026 front page, revision 2 (1024x1024 PNG).

Offline drawing script. The submitted program (main.py) copies the
pre-rendered poster.png to /output/entry.png using only the standard
library, so grading needs no Pillow.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
NAVY = (18, 30, 58)
NAVY2 = (27, 44, 82)
CREAM = (248, 243, 231)
CARD = (255, 253, 247)
INK = (28, 28, 28)
MUTED = (96, 96, 96)
GOLD = (176, 128, 10)
GOLD_BG = (250, 240, 210)
RED = (185, 28, 28)
GREEN = (21, 101, 52)
LINE = (205, 195, 175)
WHITE = (255, 255, 255)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, text, fnt, fill, max_w, leading=3, max_lines=4):
    x, y = xy
    for line in wrap(draw, text, fnt, max_w)[:max_lines]:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + leading
    return y


def badge(draw, x, y, label):
    fnt = font(SANS_B, 10)
    w = int(draw.textlength(label, font=fnt)) + 12
    colors = {"CONFIRMED": GREEN, "OFFICIAL": NAVY2,
              "REPORTED": (138, 90, 0), "CLAIM": RED}
    draw.rounded_rectangle([x, y, x + w, y + 17], radius=4,
                           fill=colors.get(label, NAVY2))
    draw.text((x + 6, y + 3), label, font=fnt, fill=WHITE)
    return w


def number_dot(draw, x, y, n, size=24):
    draw.ellipse([x, y, x + size, y + size], fill=RED)
    fnt = font(SANS_B, 12)
    t = str(n)
    tw = draw.textlength(t, font=fnt)
    draw.text((x + (size - tw) / 2, y + (size - 12) / 2), t,
              font=fnt, fill=WHITE)


# ---- hero scenes -------------------------------------------------------

def scene_kyiv(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(34, 44, 72))
    draw.line([x0 + 34, y0 + 10, x0 + 34, y1 - 10], fill=(225, 225, 225),
              width=3)
    draw.rectangle([x0 + 34, y0 + 30, x0 + 78, y0 + 43], fill=(66, 124, 204))
    draw.rectangle([x0 + 34, y0 + 43, x0 + 78, y0 + 56], fill=(242, 202, 44))
    for i in range(7):
        cx = x0 + 104 + i * 16
        draw.rectangle([cx, y1 - 26, cx + 6, y1 - 9], fill=(246, 241, 222))
        draw.ellipse([cx, y1 - 37, cx + 6, y1 - 25], fill=(255, 172, 42))
    draw.text((x0 + 88, y0 + 8), "HALF-MAST · 13",
              font=font(SANS_B, 10), fill=WHITE)


def scene_india(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(250, 244, 222))
    # bank columns
    bx = x0 + 10
    draw.polygon([(bx, y0 + 24), (bx + 35, y0 + 8), (bx + 70, y0 + 24)],
                 fill=GREEN)
    for i in range(4):
        cx = bx + 6 + i * 17
        draw.rectangle([cx, y0 + 28, cx + 8, y1 - 12], fill=GREEN)
    draw.rectangle([bx, y1 - 10, bx + 70, y1 - 5], fill=GREEN)
    draw.text((x0 + 92, y0 + 4), "6.00%", font=font(SERIF_B, 34), fill=NAVY)
    draw.text((x0 + 94, y0 + 44), "was 5.50% · +50 bp", font=font(SANS_B, 11),
              fill=RED)


def scene_hormuz(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(214, 230, 242))
    draw.rectangle([x0, y1 - 30, x1, y1], fill=(42, 92, 142))
    # tanker hull and superstructure, clear of the label
    draw.rectangle([x0 + 24, y1 - 48, x0 + 150, y1 - 28], fill=(58, 58, 58))
    draw.rectangle([x0 + 126, y1 - 58, x0 + 148, y1 - 48], fill=(92, 92, 92))
    draw.polygon([(x0 + 24, y1 - 48), (x0 + 10, y1 - 37), (x0 + 24, y1 - 28)],
                 fill=(58, 58, 58))
    # mine
    mx, my = x0 + 176, y1 - 36
    draw.ellipse([mx, my, mx + 20, my + 20], fill=(28, 28, 28))
    for dx, dy in [(-7, 3), (20, 3), (7, -8), (7, 20)]:
        draw.line([mx + 10, my + 10, mx + 10 + dx, my + 10 + dy],
                  fill=(28, 28, 28), width=3)
    tag = "UNVERIFIED CLAIM"
    fnt = font(SANS_B, 10)
    tw = int(draw.textlength(tag, font=fnt)) + 10
    draw.rectangle([x1 - tw - 8, y0 + 6, x1 - 8, y0 + 24], fill=RED)
    draw.text((x1 - tw - 3, y0 + 9), tag, font=fnt, fill=WHITE)


def scene_gaza(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(216, 228, 236))
    for hx in (x0 + 20, x0 + 82, x0 + 144):
        draw.rectangle([hx, y0 + 26, hx + 44, y1 - 22], fill=(158, 148, 132))
        draw.polygon([(hx - 5, y0 + 27), (hx + 22, y0 + 12),
                      (hx + 49, y0 + 27)], fill=(122, 106, 90))
    for r in range(3):
        wy = y1 - 18 + r * 7
        pts = [(x0 + 8 + i * 18, wy + (3 if i % 2 else -3)) for i in range(12)]
        draw.line(pts, fill=(50, 110, 170), width=3)
    draw.text((x0 + 12, y0 + 6), "WINTER FLOODS", font=font(SANS_B, 11),
              fill=NAVY)


HEROES = [
    (1, "UKRAINE · WAR", "Kyiv holds a day of mourning for 13 killed",
     "City officials: flags half-mast Friday, after strikes on 2–3 Dec "
     "hit homes and a shopping centre.",
     "WHY IT MATTERS: 13 civilians killed in two days.", "CONFIRMED",
     scene_kyiv),
    (2, "INDIA · ECONOMY", "India surprises with a half-point rate hike",
     "Reserve Bank: repo rate lifted to 6.00% Friday; inflation tops "
     "its 6% ceiling.",
     "WHY IT MATTERS: loans cost more for 1.4bn people.", "OFFICIAL",
     scene_india),
    (3, "IRAN · HORMUZ", "Iran says 3 tankers hit mines in Hormuz",
     "Guard Navy says three tankers caught fire on mines; no ship "
     "named, unverified.",
     "WHY IT MATTERS: a fifth of world oil sails here.", "CLAIM",
     scene_hormuz),
    (4, "GAZA · FLOODS", "Winter floods worsen Gaza's shelter crisis",
     "Reports Friday: heavy rain floods tents and shelters, deepening "
     "the emergency.",
     "WHY IT MATTERS: displaced families face cold and disease.",
     "REPORTED", scene_gaza),
]


# ---- card scenes -------------------------------------------------------

def sc_train(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(232, 238, 226))
    draw.rectangle([x0 + 10, y0 + 8, x0 + 120, y1 - 8], fill=(52, 110, 70))
    for i in range(3):
        wx = x0 + 18 + i * 34
        draw.rectangle([wx, y0 + 13, wx + 24, y0 + 22], fill=(240, 240, 200))
    draw.line([x0 + 6, y1 - 5, x1 - 6, y1 - 5], fill=(90, 90, 90), width=2)


def sc_court(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(240, 234, 220))
    bx = x0 + 14
    draw.polygon([(bx, y0 + 10), (bx + 34, y0 + 3), (bx + 68, y0 + 10)],
                 fill=(120, 100, 70))
    for i in range(3):
        cx = bx + 8 + i * 22
        draw.rectangle([cx, y0 + 12, cx + 9, y1 - 5], fill=(120, 100, 70))
    draw.line([x0 + 110, y0 + 6, x0 + 128, y0 + 18], fill=(90, 60, 30),
              width=4)
    draw.rectangle([x0 + 124, y0 + 14, x0 + 138, y0 + 22], fill=(90, 60, 30))


def sc_atom(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(38, 44, 66))
    cx, cy = x0 + 40, (y0 + y1) // 2
    draw.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(255, 200, 60))
    for ang in (0, 60, 120):
        import math
        pts = []
        for t in range(0, 360, 12):
            r = math.radians(t)
            ex, ey = 26 * math.cos(r), 10 * math.sin(r)
            a = math.radians(ang)
            pts.append((cx + ex * math.cos(a) - ey * math.sin(a),
                        cy + ex * math.sin(a) + ey * math.cos(a)))
        draw.line(pts + [pts[0]], fill=(160, 190, 230), width=2)
    draw.text((x0 + 82, y0 + 7), "RADIATION: NORMAL", font=font(SANS_B, 10),
              fill=WHITE)


def sc_heat(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(252, 238, 210))
    draw.ellipse([x0 + 12, y0 + 3, x0 + 30, y0 + 21], fill=(245, 170, 30))
    tx = x0 + 58
    draw.rectangle([tx, y0 + 4, tx + 8, y1 - 10], fill=RED)
    draw.ellipse([tx - 4, y1 - 16, tx + 12, y1], fill=RED)
    draw.text((x0 + 84, y0 + 6), "41.7°C", font=font(SERIF_B, 17), fill=RED)


def sc_bars_down(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(238, 240, 246))
    heights = [18, 22, 15, 10]
    for i, hgt in enumerate(heights):
        bx = x0 + 14 + i * 26
        draw.rectangle([bx, y1 - 6 - hgt, bx + 17, y1 - 6], fill=NAVY2)
    draw.text((x0 + 126, y0 + 6), "−6K", font=font(SERIF_B, 16), fill=RED)


def sc_strike(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(246, 230, 224))
    draw.rectangle([x0 + 10, y0 + 9, x0 + 110, y1 - 9], fill=(150, 60, 50))
    for i in range(3):
        wx = x0 + 18 + i * 30
        draw.rectangle([wx, y0 + 14, wx + 20, y0 + 21], fill=(245, 240, 220))
    cx, cy = x0 + 140, (y0 + y1) // 2
    draw.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], outline=RED, width=4)
    draw.line([cx - 8, cy, cx + 8, cy], fill=RED, width=4)


def sc_island(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(220, 236, 240))
    draw.polygon([(x0 + 16, y1 - 6), (x0 + 60, y0 + 8), (x0 + 104, y1 - 6)],
                 fill=(70, 120, 80))
    draw.text((x0 + 116, y0 + 6), "62 DEAD", font=font(SANS_B, 12), fill=RED)


def sc_chip(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(36, 38, 52))
    draw.rectangle([x0 + 14, y0 + 6, x0 + 44, y1 - 6], fill=(20, 20, 28),
                   outline=(150, 170, 210))
    draw.text((x0 + 20, y0 + 9), "AI", font=font(SANS_B, 12), fill=WHITE)
    pts = [(x0 + 58, y0 + 8), (x0 + 92, y0 + 14), (x0 + 122, y1 - 8)]
    draw.line(pts, fill=(255, 110, 90), width=3)
    draw.polygon([(x0 + 122, y1 - 4), (x0 + 130, y1 - 14), (x0 + 114, y1 - 13)],
                 fill=(255, 110, 90))


def sc_chart(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(238, 244, 238))
    pts = [(x0 + 10, y1 - 8), (x0 + 60, y0 + 8), (x0 + 105, y0 + 14),
           (x0 + 150, y1 - 10)]
    draw.line(pts, fill=(40, 110, 160), width=3)
    draw.text((x0 + 52, y0 + 8), "+21%", font=font(SANS_B, 10), fill=GREEN)
    draw.text((x0 + 128, y1 - 22), "−5%", font=font(SANS_B, 10), fill=RED)


def sc_flags(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(238, 240, 230))
    cols = [(110, 180, 220), (90, 170, 90), (230, 200, 60), (200, 80, 70)]
    for i, c in enumerate(cols):
        fx = x0 + 16 + i * 38
        draw.line([fx, y0 + 4, fx, y1 - 4], fill=(100, 100, 100), width=2)
        draw.rectangle([fx, y0 + 5, fx + 24, y0 + 16], fill=c)


def sc_candles(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(44, 38, 60))
    for i in range(5):
        cx = x0 + 86 + i * 24
        draw.rectangle([cx, y1 - 13, cx + 7, y1 - 4], fill=(246, 241, 222))
        draw.ellipse([cx, y1 - 21, cx + 7, y1 - 12], fill=(255, 172, 42))
    draw.text((x0 + 12, y0 + 5), "FAREWELL", font=font(SANS_B, 10),
              fill=(230, 220, 255))


def sc_flood(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(222, 232, 238))
    draw.rectangle([x0 + 16, y0 + 8, x0 + 44, y1 - 12], fill=(150, 140, 125))
    draw.polygon([(x0 + 12, y0 + 9), (x0 + 30, y0 + 2), (x0 + 48, y0 + 9)],
                 fill=(120, 105, 90))
    for r in range(2):
        wy = y1 - 12 + r * 7
        pts = [(x0 + 8 + i * 16, wy + (3 if i % 2 else -3)) for i in range(10)]
        draw.line(pts, fill=(50, 110, 170), width=3)


def sc_wef(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(234, 238, 246))
    cx, cy = x0 + 34, (y0 + y1) // 2
    draw.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], outline=(40, 110, 160),
                 width=3)
    draw.line([cx - 13, cy, cx + 13, cy], fill=(40, 110, 160), width=2)
    draw.line([cx, cy - 13, cx, cy + 13], fill=(40, 110, 160), width=2)
    draw.text((x0 + 58, y0 + 7), "DAVOS FORUM", font=font(SANS_B, 11),
              fill=NAVY)


def sc_congo(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(226, 232, 214))
    draw.polygon([(x0 + 10, y1 - 5), (x0 + 48, y0 + 7), (x0 + 86, y1 - 5)],
                 fill=(84, 124, 84))
    draw.polygon([(x0 + 66, y1 - 5), (x0 + 102, y0 + 11), (x0 + 138, y1 - 5)],
                 fill=(66, 104, 70))
    draw.ellipse([x0 + 150, y0 + 8, x0 + 162, y0 + 20], fill=RED)


CARDS = [
    (5, "N. KOREA · CHINA", "Kim home by train",
     "Back from China state visit", "OFFICIAL", sc_train),
    (6, "PHILIPPINES · POLITICS", "Duterte takes the stand",
     "VP testifies at trial", "CONFIRMED", sc_court),
    (7, "RUSSIA · NUCLEAR", "5 dead at Sarov centre",
     "Radiation levels normal", "OFFICIAL", sc_atom),
    (8, "AUSTRALIA · WEATHER", "Sydney heatwave 41.7°C",
     "Total fire bans citywide", "CONFIRMED", sc_heat),
    (9, "UNITED STATES · JOBS", "US payrolls fall 6,000",
     "Forecast +90k; jobless 4%", "OFFICIAL", sc_bars_down),
    (10, "ITALY · LABOUR", "Italy general strike",
     "Walkout disrupts travel", "CONFIRMED", sc_strike),
    (11, "PAPUA · UNREST", "Papua toll rises to 62",
     "Police update on Friday", "OFFICIAL", sc_island),
    (12, "UNITED STATES · TECH", "AI stocks slide",
     "Revenue ~20% below goal", "REPORTED", sc_chip),
    (13, "S. KOREA · MARKETS", "Kospi soars, then falls",
     "Up 21%, closes down 5%", "CONFIRMED", sc_chart),
    (14, "URUGUAY · MERCOSUR", "Mercosur summit opens",
     "Milei, Lula due to meet", "CONFIRMED", sc_flags),
    (15, "UGANDA · CULTURE", "Kampala farewell",
     "Requiem mass, tribute gig", "CONFIRMED", sc_candles),
    (16, "CONGO · CONFLICT", "Congo violence persists",
     "Rebels fight on, a year on", "REPORTED", sc_congo),
]

ALSO = [
    "17 SPACE Falcon 9 CHORUS launch 12:55 UTC",
    "18 SPORT Chess Game 9; Sindarov leads 5–3",
    "19 OCEANIA Court: Woolworths misled buyers",
    "20 US John Bolton faces sentencing",
    "21 FAITH Hanukkah first candle at sundown",
    "22 CLIMATE IMO carbon talks: no deal",
    "23 EUROPE Polish chief warns on air defence",
    "24 EUROPE Shadow-fleet clampdown vowed",
    "25 AMERICAS Indigenous remains head home",
    "26 AFRICA Somalia cholera at 2026 high",
    "27 ASIA Vietnam flood emergency declared",
    "28 MEDIA NYT shuts down its APIs (Reuters)",
    "29 US Navy receives 10,000th Tomahawk",
    "30 ASIA Nepal declares flood missing dead",
    "31 ECONOMY OECD lifts growth forecast 3.2%",
    "32 YEMEN Houthi missile downed: claim",
    "33 EUROPE OSCE ends without chair deal",
    "34 JAPAN Births rise first in a decade",
    "35 AFRICA Nigeria 90,000 km fibre build",
    "36 EUROPE Russia summons UK, France envoys",
    "37 SECURITY NATO flank build-up reported",
    "38 ECONOMY Lagarde picked to lead WEF",
    "39 AMERICAS El Salvador economy takes off",
    "40 TECH Turkiye unveils $30bn AI plan",
]


# ---- map ---------------------------------------------------------------

CONTINENTS = [
    # North America
    [(0.05, 0.34), (0.09, 0.22), (0.16, 0.15), (0.24, 0.16), (0.29, 0.24),
     (0.28, 0.33), (0.25, 0.42), (0.21, 0.47), (0.17, 0.44), (0.13, 0.48),
     (0.10, 0.42), (0.06, 0.40)],
    # South America
    [(0.22, 0.53), (0.28, 0.51), (0.33, 0.58), (0.33, 0.68), (0.29, 0.82),
     (0.26, 0.88), (0.24, 0.74), (0.22, 0.62)],
    # Europe
    [(0.44, 0.30), (0.46, 0.20), (0.51, 0.15), (0.57, 0.17), (0.58, 0.26),
     (0.55, 0.33), (0.50, 0.35), (0.46, 0.34)],
    # Africa
    [(0.45, 0.42), (0.52, 0.39), (0.59, 0.42), (0.61, 0.52), (0.57, 0.68),
     (0.52, 0.76), (0.48, 0.66), (0.45, 0.54)],
    # Asia
    [(0.58, 0.18), (0.68, 0.12), (0.80, 0.14), (0.89, 0.22), (0.88, 0.33),
     (0.82, 0.42), (0.76, 0.50), (0.70, 0.44), (0.64, 0.48), (0.60, 0.38),
     (0.57, 0.28)],
    # Oceania
    [(0.79, 0.62), (0.88, 0.60), (0.92, 0.68), (0.89, 0.76), (0.81, 0.74),
     (0.78, 0.68)],
]

PINS = {1: (0.545, 0.25), 2: (0.685, 0.40), 3: (0.625, 0.37),
        4: (0.565, 0.40), 5: (0.79, 0.31), 6: (0.825, 0.44),
        7: (0.60, 0.19), 8: (0.875, 0.70), 9: (0.185, 0.32),
        10: (0.50, 0.34), 11: (0.855, 0.54), 12: (0.145, 0.36),
        13: (0.805, 0.34), 14: (0.295, 0.66), 15: (0.555, 0.545),
        16: (0.52, 0.52)}


def draw_map(draw, box):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=8, fill=(233, 239, 246), outline=LINE)
    draw.text((x0 + 10, y0 + 7), "WHERE IT HAPPENED · PINS 1–16",
              font=font(SANS_B, 12), fill=NAVY)
    top = y0 + 26
    hgt = y1 - top - 6

    def pt(px, py):
        return (x0 + px * (x1 - x0), top + py * hgt)

    for pts in CONTINENTS:
        draw.polygon([pt(px, py) for px, py in pts], fill=(198, 214, 198),
                     outline=(148, 172, 148))
    labels = [("N AMERICA", 0.17, 0.17), ("S AMERICA", 0.27, 0.545),
              ("EUROPE", 0.50, 0.135), ("AFRICA", 0.52, 0.64),
              ("ASIA", 0.74, 0.20), ("OCEANIA", 0.845, 0.60)]
    for name, px, py in labels:
        fnt = font(SANS_B, 9)
        cx, cy = pt(px, py)
        draw.text((cx - draw.textlength(name, font=fnt) / 2, cy), name,
                  font=fnt, fill=(92, 112, 92))
    for n, (px, py) in PINS.items():
        cx, cy = pt(px, py)
        draw.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED)
        fnt = font(SANS_B, 9)
        t = str(n)
        draw.text((cx - draw.textlength(t, font=fnt) / 2, cy - 6), t,
                  font=fnt, fill=WHITE)


# ---- page --------------------------------------------------------------

def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 124], fill=NAVY)
    d.text((28, 12), "THE WORLD IN ONE DAY", font=font(SANS_B, 14), fill=GOLD)
    rt = "40 DATED STORIES · 6 CONTINENTS · TIMES UTC"
    fnt = font(SANS_B, 13)
    d.text((996 - d.textlength(rt, font=fnt), 12), rt, font=fnt, fill=WHITE)
    d.text((26, 32), "Friday 4 December 2026", font=font(SERIF_B, 56),
           fill=WHITE)
    d.text((28, 98), "Kyiv mourns its dead · India's surprise rate hike · "
           "Iran's mine claim · Gaza floods · Congo violence — each "
           "dated 4 Dec",
           font=font(SANS_B, 13.5), fill=(205, 216, 238))

    # numbers strip
    d.rounded_rectangle([28, 132, 996, 188], radius=8, fill=CARD,
                        outline=LINE)
    d.text((38, 140), "FRIDAY\nIN NUMBERS", font=font(SANS_B, 11), fill=RED)
    nums = [("13", "civilians mourned in Kyiv"), ("6.00%", "India repo, +50 bp"),
            ("3", "tankers, Hormuz claim"), ("41.7°C", "Sydney Airport heat"),
            ("−6,000", "US payrolls"), ("62", "Papua death toll")]
    x = 132
    for big, small in nums:
        d.text((x, 140), big, font=font(SERIF_B, 23), fill=NAVY)
        d.text((x, 168), small, font=font(SANS, 10.5), fill=MUTED)
        x += 146
    d.text((28, 194), "THE DAY IN UTC:  12:55 Falcon 9 CHORUS  ·  13:30 US "
           "jobs −6,000  ·  sundown Hanukkah's first candle  ·  every "
           "counted story dated Fri 4 Dec",
           font=font(SANS_B, 12), fill=NAVY)

    # heroes: four across
    hx, hy, hw, hh = 28, 216, 238, 250
    for i, (n, cat, head, body, why, status, scene) in enumerate(HEROES):
        x0 = hx + i * (hw + 5)
        d.rounded_rectangle([x0, hy, x0 + hw, hy + hh], radius=8, fill=CARD,
                            outline=LINE)
        scene(d, [x0 + 8, hy + 8, x0 + hw - 8, hy + 72])
        number_dot(d, x0 + 10, hy + 80, n, size=20)
        d.text((x0 + 36, hy + 84), cat, font=font(SANS_B, 10), fill=GOLD)
        badge(d, x0 + hw - 100, hy + 81, status)
        y = text_block(d, (x0 + 10, hy + 106), head, font(SERIF_B, 17),
                       INK, hw - 20, leading=2, max_lines=3)
        y = text_block(d, (x0 + 10, y + 2), body, font(SANS, 11.5), INK,
                       hw - 20, leading=2, max_lines=3)
        d.rounded_rectangle([x0 + 8, hy + hh - 42, x0 + hw - 8, hy + hh - 10],
                            radius=4, fill=GOLD_BG)
        text_block(d, (x0 + 14, hy + hh - 38), why, font(SANS_B, 10.5),
                   NAVY, hw - 28, leading=1, max_lines=2)

    # cards 5-16, 4 x 3
    cx0, cy0, cw, ch = 28, 472, 238, 88
    for i, (n, cat, head, body, status, scene) in enumerate(CARDS):
        col, row = i % 4, i // 4
        x0 = cx0 + col * (cw + 5)
        y0 = cy0 + row * (ch + 5)
        d.rounded_rectangle([x0, y0, x0 + cw, y0 + ch], radius=6, fill=CARD,
                            outline=LINE)
        scene(d, [x0 + 6, y0 + 4, x0 + cw - 6, y0 + 32])
        number_dot(d, x0 + 8, y0 + 35, n, size=16)
        d.text((x0 + 29, y0 + 38), cat, font=font(SANS_B, 9), fill=GOLD)
        d.text((x0 + 8, y0 + 54), head, font=font(SERIF_B, 14.5), fill=INK)
        bw = int(d.textlength(status, font=font(SANS_B, 10))) + 12
        text_block(d, (x0 + 8, y0 + 71), body, font(SANS, 10.5), MUTED,
                   cw - bw - 20, leading=0, max_lines=1)
        badge(d, x0 + cw - bw - 6, y0 + ch - 20, status)

    # bottom: map + also list
    draw_map(d, [28, 752, 470, 908])
    d.rounded_rectangle([478, 752, 996, 908], radius=8, fill=CARD,
                        outline=LINE)
    d.text((490, 759), "ALSO ON FRIDAY 4 DECEMBER · 17–40",
           font=font(SANS_B, 13), fill=NAVY)
    col_w = 252
    for i, item in enumerate(ALSO):
        col, row = i % 2, i // 2
        text_block(d, (490 + col * col_w, 782 + row * 10.4), item,
                   font(SANS, 10.5), INK, col_w - 6, leading=0, max_lines=1)

    # footer
    d.rounded_rectangle([28, 914, 996, 1012], radius=8, fill=NAVY)
    text_block(d, (40, 920), "DATE CHECK — not 4 December, so left out: "
               "Kyiv strikes 2–3 Dec (Friday mourning counted) · chess "
               "Game 8 draw 3 Dec · González lands Thu 3 Dec · Huang "
               "hearing Thu · Houthi Saudi-base strike Thu · Canada "
               "climate plan Thu",
               font(SANS_B, 11.5), WHITE, 944, leading=2, max_lines=2)
    text_block(d, (40, 952), "Counted = happened or first reported Fri 4 "
               "Dec 2026. CONFIRMED checked · OFFICIAL official source · "
               "REPORTED reported, not confirmed · CLAIM one side, "
               "unverified. Drawings are illustrations, not photos.",
               font(SANS, 11.5), (214, 222, 242), 944, leading=2, max_lines=2)
    d.text((40, 988), "40 stories · pins 1–16 on map · heroes carry WHY IT "
           "MATTERS", font=font(SANS_B, 11.5), fill=GOLD)

    img.save("poster.png", optimize=True)
    print("poster.png written")


if __name__ == "__main__":
    main()
