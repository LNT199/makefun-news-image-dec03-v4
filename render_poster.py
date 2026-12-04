#!/usr/bin/env python3
"""Draws a 1024x1024 newspaper front page: Thursday 3 December 2026 world news.
Deterministic: no timestamps, no randomness, no network, no current-date calls.
PIL/Pillow only.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
_HERE = os.path.dirname(os.path.abspath(__file__))
_OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or ("/output" if os.path.isdir("/output") else _HERE)
OUT = os.path.join(_OUT_DIR, "entry.png")

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

RED = (178, 34, 34)
DARKRED = (140, 20, 20)
BLACK = (20, 20, 20)
GREY = (110, 110, 110)
LGREY = (150, 150, 150)
LIGHT = (245, 245, 240)
MUTED_BG = (238, 238, 232)
YELLOW_BG = (255, 248, 220)
BLUE_BG = (214, 230, 244)
WHITE = (255, 255, 255)


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.load_default()


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def scene(draw, kind, x, y, w, h, badge=None):
    """Flat geometric scene inside rect (x,y,w,h)."""
    sky = (176, 208, 232)
    draw.rectangle([x, y, x + w, y + h], fill=sky)
    if kind == "mall":
        draw.rectangle([x, y + h * 0.45, x + w, y + h], fill=(120, 120, 125))
        draw.rectangle([x + w * 0.15, y + h * 0.25, x + w * 0.85, y + h * 0.45], fill=(90, 90, 100))
        for i in range(5):
            wx = x + w * (0.2 + i * 0.14)
            draw.rectangle([wx, y + h * 0.55, wx + w * 0.08, y + h * 0.8], fill=(240, 220, 130))
        draw.polygon([(x + w * 0.42, y + h * 0.12), (x + w * 0.58, y + h * 0.12),
                      (x + w * 0.5, y + h * 0.02)], fill=(200, 60, 50))
    elif kind == "flood":
        draw.rectangle([x, y + h * 0.55, x + w, y + h], fill=(60, 110, 170))
        for i, yy in enumerate((0.62, 0.72, 0.84)):
            draw.arc([x - 10 + i * 8, y + h * yy, x + w * 0.5 + i * 8, y + h * (yy + 0.18)],
                     0, 180, fill=(255, 255, 255), width=2)
        draw.rectangle([x + w * 0.6, y + h * 0.2, x + w * 0.9, y + h * 0.55], fill=(150, 110, 70))
        draw.polygon([(x + w * 0.6, y + h * 0.2), (x + w * 0.9, y + h * 0.2),
                      (x + w * 0.75, y + h * 0.05)], fill=(120, 60, 40))
    elif kind == "parliament":
        draw.rectangle([x, y + h * 0.5, x + w, y + h], fill=(200, 190, 160))
        draw.rectangle([x + w * 0.3, y + h * 0.28, x + w * 0.7, y + h * 0.5], fill=(170, 150, 110))
        draw.polygon([(x + w * 0.25, y + h * 0.28), (x + w * 0.75, y + h * 0.28),
                      (x + w * 0.5, y + h * 0.1)], fill=(140, 110, 70))
        for i in range(4):
            cx = x + w * (0.35 + i * 0.1)
            draw.rectangle([cx, y + h * 0.55, cx + w * 0.04, y + h * 0.95], fill=(255, 255, 255))
    elif kind == "court":
        draw.rectangle([x, y + h * 0.6, x + w, y + h], fill=(90, 90, 95))
        for i in range(4):
            cx = x + w * (0.2 + i * 0.2)
            draw.rectangle([cx, y + h * 0.25, cx + w * 0.07, y + h * 0.6], fill=(230, 225, 210))
        draw.rectangle([x + w * 0.1, y + h * 0.15, x + w * 0.9, y + h * 0.25], fill=(160, 140, 100))
        draw.ellipse([x + w * 0.44, y + h * 0.02, x + w * 0.56, y + h * 0.15], fill=(220, 180, 60))
    elif kind == "space":
        draw.rectangle([x, y, x + w, y + h], fill=(15, 20, 45))
        for sx, sy in ((0.15, 0.2), (0.7, 0.15), (0.85, 0.5), (0.3, 0.7), (0.55, 0.85)):
            draw.ellipse([x + w * sx, y + h * sy, x + w * sx + 2, y + h * sy + 2], fill=WHITE)
        draw.ellipse([x + w * 0.55, y + h * 0.55, x + w, y + h * 1.1], fill=(70, 120, 180))
        draw.ellipse([x + w * 0.2, y + h * 0.3, x + w * 0.42, y + h * 0.55], fill=(200, 200, 200))
        draw.line([x + w * 0.42, y + h * 0.42, x + w * 0.6, y + h * 0.6], fill=(255, 200, 80), width=2)
    elif kind == "missile":
        draw.rectangle([x, y + h * 0.5, x + w, y + h], fill=(100, 100, 110))
        draw.rectangle([x + w * 0.2, y + h * 0.15, x + w * 0.35, y + h * 0.5], fill=(70, 70, 80))
        draw.rectangle([x + w * 0.6, y + h * 0.3, x + w * 0.75, y + h * 0.5], fill=(90, 90, 100))
        draw.polygon([(x + w * 0.55, y + h * 0.15), (x + w * 0.75, y + h * 0.3),
                      (x + w * 0.85, y + h * 0.15)], fill=(230, 120, 40))
        draw.ellipse([x + w * 0.78, y + h * 0.08, x + w * 0.88, y + h * 0.18], fill=(255, 200, 60))
    elif kind == "senate":
        draw.rectangle([x, y + h * 0.55, x + w, y + h], fill=(140, 40, 40))
        draw.rectangle([x + w * 0.1, y + h * 0.35, x + w * 0.9, y + h * 0.55], fill=(220, 220, 215))
        draw.rectangle([x + w * 0.35, y + h * 0.1, x + w * 0.65, y + h * 0.35], fill=(40, 90, 50))
        draw.text((x + w * 0.42, y + h * 0.16), "$", font=font(SANS_B, 14), fill=WHITE)
        for i in range(3):
            cx = x + w * (0.3 + i * 0.2)
            draw.rectangle([cx, y + h * 0.6, cx + w * 0.08, y + h * 0.9], fill=(255, 255, 255))
    elif kind == "funeral":
        draw.rectangle([x, y + h * 0.5, x + w, y + h], fill=(90, 85, 80))
        draw.rectangle([x + w * 0.25, y + h * 0.2, x + w * 0.75, y + h * 0.5], fill=(60, 60, 65))
        draw.polygon([(x + w * 0.2, y + h * 0.2), (x + w * 0.8, y + h * 0.2),
                      (x + w * 0.5, y + h * 0.05)], fill=(50, 50, 55))
        draw.ellipse([x + w * 0.45, y + h * 0.55, x + w * 0.55, y + h * 0.7], fill=(240, 230, 200))
        draw.ellipse([x + w * 0.3, y + h * 0.6, x + w * 0.38, y + h * 0.72], fill=(200, 200, 190))
        draw.ellipse([x + w * 0.62, y + h * 0.6, x + w * 0.7, y + h * 0.72], fill=(200, 200, 190))
    elif kind == "amazon":
        draw.rectangle([x, y + h * 0.7, x + w, y + h], fill=(90, 140, 60))
        for tx, th in ((0.15, 0.5), (0.35, 0.65), (0.55, 0.45), (0.75, 0.6), (0.9, 0.4)):
            draw.polygon([(x + w * tx - 12, y + h * 0.7), (x + w * tx + 12, y + h * 0.7),
                          (x + w * tx, y + h * (0.7 - th))], fill=(30, 110, 40))
        draw.ellipse([x + w * 0.7, y + h * 0.08, x + w * 0.88, y + h * 0.26], fill=(255, 220, 90))
    elif kind == "bitcoin":
        draw.rectangle([x, y, x + w, y + h], fill=(250, 240, 220))
        pts = [(0.05, 0.3), (0.25, 0.25), (0.45, 0.5), (0.65, 0.45), (0.8, 0.75), (0.95, 0.85)]
        for (a, b) in zip(pts, pts[1:]):
            draw.line([x + w * a[0], y + h * a[1], x + w * b[0], y + h * b[1]],
                      fill=(200, 40, 40), width=3)
        draw.line([x, y + h * 0.85, x + w, y + h * 0.85], fill=(120, 120, 120), width=1)
        draw.ellipse([x + w * 0.4, y + h * 0.1, x + w * 0.6, y + h * 0.3], fill=(240, 170, 40))
        draw.text((x + w * 0.47, y + h * 0.14), "B", font=font(SANS_B, 12), fill=WHITE)
    elif kind == "navy":
        draw.rectangle([x, y + h * 0.6, x + w, y + h], fill=(50, 100, 160))
        draw.polygon([(x + w * 0.15, y + h * 0.55), (x + w * 0.85, y + h * 0.55),
                      (x + w * 0.75, y + h * 0.75), (x + w * 0.25, y + h * 0.75)], fill=(70, 70, 80))
        draw.rectangle([x + w * 0.4, y + h * 0.3, x + w * 0.6, y + h * 0.55], fill=(100, 100, 110))
        draw.line([x + w * 0.5, y + h * 0.05, x + w * 0.5, y + h * 0.3], fill=(60, 60, 60), width=2)
        draw.polygon([(x + w * 0.5, y + h * 0.05), (x + w * 0.68, y + h * 0.12),
                      (x + w * 0.5, y + h * 0.19)], fill=(200, 40, 40))
    elif kind == "nobel":
        draw.rectangle([x, y, x + w, y + h], fill=(30, 40, 80))
        draw.ellipse([x + w * 0.32, y + h * 0.15, x + w * 0.68, y + h * 0.75], fill=(230, 190, 60))
        draw.ellipse([x + w * 0.4, y + h * 0.28, x + w * 0.6, y + h * 0.62], fill=(200, 160, 40))
        draw.polygon([(x + w * 0.35, y + h * 0.75), (x + w * 0.65, y + h * 0.75),
                      (x + w * 0.5, y + h * 0.95)], fill=(200, 40, 40))
    elif kind == "golf":
        draw.rectangle([x, y + h * 0.65, x + w, y + h], fill=(80, 160, 70))
        draw.line([x + w * 0.6, y + h * 0.1, x + w * 0.6, y + h * 0.65], fill=(255, 255, 255), width=2)
        draw.polygon([(x + w * 0.6, y + h * 0.1), (x + w * 0.85, y + h * 0.2),
                      (x + w * 0.6, y + h * 0.3)], fill=(200, 40, 40))
        draw.ellipse([x + w * 0.15, y + h * 0.55, x + w * 0.23, y + h * 0.63], fill=WHITE)
        draw.ellipse([x + w * 0.1, y + h * 0.08, x + w * 0.28, y + h * 0.26], fill=(255, 220, 90))
    if badge is not None:
        r = 11
        draw.ellipse([x + 4, y + 4, x + 4 + 2 * r, y + 4 + 2 * r], fill=RED)
        bf = font(SANS_B, 13)
        tw = draw.textlength(str(badge), font=bf)
        draw.text((x + 4 + r - tw / 2, y + 4 + r - 7), str(badge), font=bf, fill=WHITE)


# ---------------- data ----------------
LEADS = [
    ("mall", "UKRAINE · KYIV", "Russian strike hits Kyiv mall; four killed",
     "A Russian strike (Zelenskyy: drone) hits the Oasis mall in Obolon before 9 a.m., "
     "with no air-raid siren — 4 killed, 26 injured at the mall; 5 dead across Kyiv.",
     "GUARDIAN / KYIV POLICE"),
    ("flood", "NEPAL · FLOODS", "Nepal declares 3,915 missing dead",
     "The Aug 26 Nepal–Tibet flood toll jumps to 5,366 — about 3.7 times the recovered "
     "bodies — clearing compensation for families.", "AP"),
    ("parliament", "ETHIOPIA · AFRICA", "Ethiopia adopts presidential system",
     "Parliament amends the 1995 constitution: Abiy Ahmed set for a 6-year presidential "
     "term from April 2027; land rules eased; 5 working languages.", "AP"),
]

SCENES = [
    ("court", "SOUTH KOREA · SEOUL", "Kim Keon Hee's 5-year term upheld",
     "South Korea's Supreme Court finalises the bribery verdict against the ex-first lady; "
     "her total sentence reaches 9 years.", "YONHAP"),
    ("space", "SPACE · EARTH", "Clipper flies by Earth tonight",
     "NASA's Jupiter-bound probe skims about 3,200 km past Earth at 20:14 UTC for a gravity assist.",
     "NASA"),
    ("missile", "SAUDI ARABIA · RIYADH", "Houthi missile debris injures 4 in Riyadh",
     "Debris from an intercepted cruise missile hits an office tower; two Saudis and two Egyptians hurt.",
     "AL JAZEERA"),
    ("senate", "USA · WASHINGTON", "Senate grills Nvidia chief over China chips",
     "Huang admits Nvidia chips reached China as senators press him on smuggling.", "AP"),
    ("funeral", "SOUTH AFRICA · CAPE TOWN", "122 bodies found in funeral-home probe",
     "Police reveal 112 bodies in storage and 10 in communal graves; 30 identified so far.", "AP"),
    ("amazon", "BRAZIL · AMAZON", "Gangs now in 423 Amazon towns",
     "Factions operate in 423 of 773 Amazon municipalities, up from 178 in 2023.", "GUARDIAN"),
    ("bitcoin", "MARKETS · GLOBAL", "Bitcoin plunges 13.7% to about $51,500",
     "Near a two-year low after the NSA and Big Tech urge stronger encryption standards.", "REUTERS"),
    ("navy", "SAUDI ARABIA · NAVY", "Syrian officers die in Saudi drill",
     "Damascus confirms a fatal accident at a Saudi naval exercise; four officers reported killed.",
     "AL JAZEERA"),
    ("nobel", "NORWAY · OSLO", "Norway ousts Nobel Peace Prize chair",
     "Ruling Labour declines to renominate Jorgen Watne Frydnes in an unprecedented move.", "GUARDIAN"),
    ("golf", "SPORT · BAHAMAS", "Tiger Woods returns with a 77",
     "Shoots 5-over in the Bahamas Hero World Challenge — his first official round since July 2024.",
     "AP"),
]

ALSO = [
    ("N. AMERICA", "Cognition hits $78bn valuation: AI coding firm raises $3bn+; annualised revenue tops $1.4bn.", "TECHCRUNCH"),
    ("SOUTH ASIA", "Anthropic plans India AI lab: applied AI hub for public services to open by early 2027.", "REUTERS"),
    ("N. AMERICA", "Trump signs BAAJA permitting law: sweeping bipartisan overhaul of US environmental review and energy rules.", "AP"),
    ("N. AMERICA", "Trump grants 63 pardons, commutations: clemency list includes drug offences and Clean Air Act violations.", "AP"),
    ("OCEANIA", "Australia approves VC for David Hore: Victoria Cross announced for SAS veteran over a 2010 Afghanistan rescue; investiture 2027.", "ABC"),
    ("EAST ASIA", "Kim wraps China state visit: tours Tianjin port and dairy plant, leaves by train Dec 3; met Xi in Beijing Dec 1–2.", "KCNA"),
    ("US / EUROPE", "Moscow demands reporter's release: protests US detention in Virginia of a Channel One journalist (arrested Dec 2).", "GUARDIAN"),
    ("EAST ASIA", "China central bank backs AI funding: PBOC governor pledges broader financing for AI firms.", "XINHUA"),
    ("MIDDLE EAST", "IRGC claims Hormuz mine hits; unverified: Guards add to a week's tanker-mine claims without naming vessels; UKMTO issues no alerts.", "REUTERS"),
    ("MIDDLE EAST", "Saudi clears Jazan, Najran alerts: Civil Defense lifts danger warnings in two southern provinces amid Houthi fire.", "ANADOLU"),
    ("N. AMERICA", "Trump denies firing Hegseth: calls reports 'false' as the Pentagon chief faces scrutiny.", "AL JAZEERA"),
    ("MIDDLE EAST", "Israel coalition talks draw protests: demonstrators rally against Eisenkot's talks ahead of a Dec 6 deadline.", "TIMES OF ISRAEL"),
    ("EUROPE", "80 UK MPs back Gaza aid motion: cross-party signatories urge winter aid access and sanctions on officials blocking deliveries.", "AL JAZEERA"),
    ("SOUTH ASIA", "Bangladesh targets textile tech hub: PM Tarique Rahman outlines a push toward high-value, green textile manufacturing.", "DAILY STAR"),
]

EARLIER = [
    ("DEC 1–2", "AFRICA", "Mauritania shipwreck: 224 missing, feared dead: boat from Senegal capsized Dec 1; 395 aboard, 171 saved; IOM said 100+ feared dead.", "BBC"),
    ("DEC 2", "CLIMATE", "Nov prelim average hits +2.05C: preliminary Copernicus daily data shows the first month above 2C vs pre-industrial.", "GUARDIAN"),
    ("DEC 2", "EUROPE", "Ukraine: 24 killed in Wed strikes: Russian barrage kills 24 nationwide (10 in Kyiv), wounds 90+, before Thursday's mall hit.", "AP"),
    ("DEC 2", "N. AMERICA", "US Senate passes Epstein files bill: unanimous vote (House Dec 1) sends the disclosure bill to Trump, who hedges on signing.", "GUARDIAN"),
    ("DEC 2", "N. AMERICA", "Ford recalls 704,152 US SUVs: Escape and Bronco Sport recalled over exhaust cracks and carbon monoxide risk; 2 linked deaths.", "NHTSA"),
]

NUMBERS = [
    ("5,366", "Nepal flood toll after 3,915 missing declared dead"),
    ("423", "Amazon municipalities with criminal factions"),
    ("122", "bodies found in South Africa funeral-home probe"),
    ("13.7%", "Bitcoin's fall to about $51,500"),
    ("$78bn", "Cognition valuation after $3bn+ raise"),
    ("63", "Trump pardons and commutations"),
]

PINS = [
    ("Kyiv", 30.5, 50.4), ("Nepal", 85.3, 27.7), ("Addis Ababa", 38.7, 9.0),
    ("Seoul", 127, 37.5), ("Riyadh", 46.7, 24.7), ("Washington", -77, 38.9),
    ("Cape Town", 18.4, -33.9), ("Amazon", -60, -3), ("Saudi naval base", 39, 21),
    ("Oslo", 10.7, 59.9), ("Bahamas", -77, 25),
]

REGIONS = [
    ("Western Europe", 2), ("Eastern Europe", 2), ("Middle East", 5), ("East Asia", 3),
    ("South Asia", 3), ("Africa", 3), ("Latin America", 1), ("North America", 9),
    ("Oceania", 1), ("Climate", 1), ("Space", 1), ("Markets", 1),
]

# rough continent polygons in (lon, lat)
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 71), (-95, 69), (-80, 73), (-60, 62), (-55, 47),
     (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16), (-105, 20), (-117, 33),
     (-125, 40), (-125, 49), (-150, 60), (-168, 66)],
    [(-80, 10), (-60, 8), (-50, 0), (-35, -8), (-40, -20), (-48, -28), (-58, -35),
     (-65, -41), (-70, -52), (-73, -37), (-77, -20), (-80, -5), (-80, 10)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (43, 12), (51, 11),
     (48, -1), (40, -10), (36, -18), (32, -29), (26, -34), (18, -35), (15, -27),
     (12, -18), (9, -1), (-8, 4), (-17, 15)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59), (18, 56),
     (21, 55), (24, 59), (28, 71), (40, 68), (50, 69), (60, 69), (70, 72), (80, 73),
     (100, 76), (110, 74), (130, 72), (150, 70), (170, 66), (180, 65), (162, 60),
     (158, 52), (142, 50), (140, 40), (130, 33), (122, 30), (120, 22), (108, 18),
     (105, 9), (100, 6), (97, 16), (92, 21), (89, 22), (85, 19), (80, 13), (76, 8),
     (73, 16), (66, 25), (60, 25), (52, 26), (48, 30), (44, 29), (35, 28), (26, 36),
     (22, 36), (18, 40), (12, 44), (8, 44), (3, 43), (-2, 37), (-9, 37), (-10, 36)],
    [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32), (136, -35), (140, -38),
     (147, -39), (150, -37), (153, -27), (146, -19), (142, -11), (136, -12), (132, -11),
     (126, -14), (122, -17), (117, -20), (113, -22)],
]


def point_in_poly(lon, lat, poly):
    inside = False
    n = len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > lat) != (yj > lat)) and (lon < (xj - xi) * (lat - yi) / (yj - yi) + xi):
            inside = not inside
        j = i
    return inside


def section_head(draw, x, y, text):
    f = font(SANS_B, 12)
    draw.text((x, y), text, font=f, fill=BLACK)
    draw.line([x, y + 15, x + W - 2 * 20, y + 15], fill=BLACK, width=1)
    return y + 19


def render():
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)
    M = 20  # margin
    y = 8

    # masthead line
    f_small = font(SANS_B, 9)
    d.text((M, y), "THE WORLD ON ONE PAGE", font=f_small, fill=RED)
    right = "THURSDAY 3 DECEMBER 2026 · ALL TIMES UTC"
    d.text((W - M - d.textlength(right, font=f_small), y), right, font=f_small, fill=BLACK)
    y += 16
    d.line([M, y, W - M, y], fill=BLACK, width=2)
    y += 8

    # title
    f_title = font(SERIF_B, 30)
    title = "Thursday 3 December 2026"
    d.text(((W - d.textlength(title, font=f_title)) / 2, y), title, font=f_title, fill=BLACK)
    y += 38
    f_sub = font(SANS_B, 10)
    sub = "THE DAY'S WORLD NEWS — WHAT HAPPENED, WHERE, AND WHY IT MATTERS"
    d.text(((W - d.textlength(sub, font=f_sub)) / 2, y), sub, font=f_sub, fill=BLACK)
    y += 16

    # counts strip
    strip_h = 20
    d.rectangle([M, y, W - M, y + strip_h], fill=BLACK)
    f_strip = font(SANS_B, 11)
    strip = "32 DATED STORIES · 12 REGIONS · 13 DRAWN SCENES · EVERY DATE CHECKED"
    d.text(((W - d.textlength(strip, font=f_strip)) / 2, y + 4), strip, font=f_strip, fill=WHITE)
    y += strip_h + 4

    # numbers — single row of 6
    y = section_head(d, M, y, "THE DAY IN NUMBERS")
    f_num = font(SANS_B, 18)
    f_lab = font(SANS, 9)
    col_w = (W - 2 * M) // 6
    for c, (num, lab) in enumerate(NUMBERS):
        cx = M + c * col_w
        d.text((cx, y), num, font=f_num, fill=RED)
        lab_lines = wrap(d, lab, f_lab, col_w - 8)
        draw_lines(d, lab_lines, cx, y + 20, f_lab, BLACK, 11)
    y += 40

    # top stories
    y = section_head(d, M, y, "TOP STORIES")
    card_w = (W - 2 * M - 2 * 10) // 3
    card_h = 148
    f_kick = font(SANS_B, 9)
    f_hl = font(SERIF_B, 20)
    f_body = font(SANS, 9)
    f_src = font(SANS_B, 8)
    for i, (kind, kick, hl, body, src) in enumerate(LEADS):
        cx = M + i * (card_w + 10)
        d.rectangle([cx, y, cx + card_w, y + card_h], outline=(200, 200, 200), width=1)
        scene(d, kind, cx + 1, y + 1, card_w - 2, 40, badge=i + 1)
        ty = y + 44
        d.text((cx + 8, ty), kick, font=f_kick, fill=RED)
        ty += 12
        hl_lines = wrap(d, hl, f_hl, card_w - 16)
        ty = draw_lines(d, hl_lines, cx + 8, ty, f_hl, BLACK, 21)
        ty += 1
        body_lines = wrap(d, body, f_body, card_w - 16)
        ty = draw_lines(d, body_lines, cx + 8, ty, f_body, BLACK, 11)
        d.text((cx + 8, y + card_h - 13), src, font=f_src, fill=GREY)
    y += card_h + 6

    # more of the day
    y = section_head(d, M, y, "MORE OF THE DAY")
    sc_w = (W - 2 * M - 4 * 8) // 5
    sc_h = 116
    f_k2 = font(SANS_B, 8)
    f_h2 = font(SERIF_B, 14)
    f_b2 = font(SANS, 8)
    f_s2 = font(SANS_B, 7)
    for row in range(2):
        for col in range(5):
            idx = row * 5 + col
            kind, kick, hl, body, src = SCENES[idx]
            cx = M + col * (sc_w + 8)
            cy = y + row * (sc_h + 6)
            d.rectangle([cx, cy, cx + sc_w, cy + sc_h], outline=(200, 200, 200), width=1)
            scene(d, kind, cx + 1, cy + 1, sc_w - 2, 28, badge=idx + 4)
            ty = cy + 31
            d.text((cx + 6, ty), kick, font=f_k2, fill=RED)
            ty += 10
            hl_lines = wrap(d, hl, f_h2, sc_w - 12)
            ty = draw_lines(d, hl_lines, cx + 6, ty, f_h2, BLACK, 15)
            body_lines = wrap(d, body, f_b2, sc_w - 12)
            ty = draw_lines(d, body_lines, cx + 6, ty + 1, f_b2, BLACK, 10)
            d.text((cx + 6, cy + sc_h - 10), src, font=f_s2, fill=GREY)
    y += 2 * sc_h + 6 + 6

    # where it happened
    y = section_head(d, M, y, "WHERE IT HAPPENED")
    map_x, map_y = M, y
    map_w, map_h = 600, 80
    d.rectangle([map_x, map_y, map_x + map_w, map_y + map_h], fill=BLUE_BG)
    # dotted landmasses
    step = 3
    for gx in range(map_x + 2, map_x + map_w - 2, step):
        for gy in range(map_y + 2, map_y + map_h - 2, step):
            lon = (gx - map_x) / map_w * 360 - 180
            lat = 90 - (gy - map_y) / map_h * 180
            for poly in CONTINENTS:
                if point_in_poly(lon, lat, poly):
                    d.ellipse([gx, gy, gx + 2, gy + 2], fill=(120, 150, 110))
                    break
    f_pin = font(SANS_B, 8)
    # visual offsets so clustered pins (Riyadh / Saudi base / Addis Ababa) do not overlap
    PIN_OFF = {3: (0, 13), 5: (12, -8), 9: (-14, 11)}
    for i, (name, lon, lat) in enumerate(PINS):
        px = map_x + (lon + 180) / 360 * map_w
        py = map_y + (90 - lat) / 180 * map_h
        ox, oy = PIN_OFF.get(i + 1, (0, 0))
        cx, cy = px + ox, py + oy
        if (ox, oy) != (0, 0):
            d.line([px, py, cx, cy], fill=RED, width=1)
            d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=RED)
        r = 8
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=WHITE, width=1)
        tw = d.textlength(str(i + 1), font=f_pin)
        d.text((cx - tw / 2, cy - 5), str(i + 1), font=f_pin, fill=WHITE)
    # regions list beside map
    rx = map_x + map_w + 14
    f_rh = font(SANS_B, 9)
    d.text((rx, map_y), "12 REGIONS — 32 STORIES", font=f_rh, fill=BLACK)
    f_r = font(SANS, 8)
    f_rb = font(SANS_B, 8)
    for i, (name, cnt) in enumerate(REGIONS):
        ry = map_y + 14 + (i % 6) * 8
        rx2 = rx if i < 6 else rx + 175
        d.text((rx2, ry), name, font=f_r, fill=BLACK)
        ctext = str(cnt)
        d.text((rx2 + 118 - d.textlength(ctext, font=f_rb), ry), ctext, font=f_rb, fill=RED)
    # pin legend under regions
    ly = map_y + 14 + 6 * 8 + 2
    d.text((rx, ly), "Pins: 1 Kyiv · 2 Nepal · 3 Addis Ababa · 4 Seoul · 5 Riyadh", font=f_r, fill=GREY)
    d.text((rx, ly + 9), "6 Washington · 7 Cape Town · 8 Amazon · 9 Saudi base · 10 Oslo · 11 Bahamas", font=f_r, fill=GREY)
    y = map_y + map_h + 6

    # also on thursday
    y = section_head(d, M, y, "ALSO ON THURSDAY")
    f_a = font(SANS, 9)
    f_ab = font(SANS_B, 9)
    f_as = font(SANS_B, 8)
    col2_w = (W - 2 * M - 16) // 2
    row_h = 22
    for i, (region, text, src) in enumerate(ALSO):
        col = 0 if i < 7 else 1
        row = i % 7
        ax = M + col * (col2_w + 16)
        ay = y + row * row_h
        tag = region + " — "
        d.text((ax, ay), tag, font=f_ab, fill=RED)
        tx = ax + d.textlength(tag, font=f_ab)
        body = text + " (" + src + ")"
        lines = wrap(d, body, f_a, col2_w - (tx - ax))
        draw_lines(d, lines, tx, ay, f_a, BLACK, 11)
    y += 7 * row_h + 2

    # earlier context
    band_y = y
    band_h = 72
    d.rectangle([M, band_y, W - M, band_y + band_h], fill=MUTED_BG)
    f_eh = font(SANS_B, 11)
    d.text((M + 8, band_y + 4), "EARLIER CONTEXT — DECEMBER 1–2", font=f_eh, fill=BLACK)
    f_pill = font(SANS_B, 8)
    f_e = font(SANS, 8)
    for i, (date, region, text, src) in enumerate(EARLIER):
        ey = band_y + 20 + i * 11
        pill = " " + date + " "
        pw = d.textlength(pill, font=f_pill)
        d.rectangle([M + 8, ey, M + 8 + pw, ey + 10], fill=(200, 200, 195))
        d.text((M + 8, ey), pill, font=f_pill, fill=BLACK)
        ex = M + 8 + pw + 6
        line = region + " — " + text + " (" + src + ")"
        lines = wrap(d, line, f_e, (W - M - 8) - ex)
        draw_lines(d, lines, ex, ey, f_e, (70, 70, 70), 10)
    y = band_y + band_h + 4

    # date check box
    box_h = 48
    d.rectangle([M, y, W - M, y + box_h], fill=YELLOW_BG, outline=RED, width=2)
    f_dh = font(SANS_B, 11)
    f_dl = font(SANS, 10)
    d.text((M + 10, y + 4), "DATE CHECK — NOT 3 DECEMBER, SO NOT IN THE COUNT", font=f_dh, fill=DARKRED)
    l1 = ("China Shiyan-33 space-weapon test (late Oct, reported Dec 1) · West Bank church arson "
          "(early Dec 1) · UN Horn of Africa famine alert (Dec 2).")
    l2 = ("Not yet known on Thursday: whether Trump signs the Epstein bill · Gambia's marble vote "
          "(Sat 5 Dec) · full Clipper science data.")
    d.text((M + 10, y + 20), l1, font=f_dl, fill=BLACK)
    d.text((M + 10, y + 33), l2, font=f_dl, fill=BLACK)
    y += box_h + 4

    # footer
    f_f = font(SANS, 8)
    foot = ("Sources: AP, Reuters, AFP, BBC, Yonhap, Al Jazeera, NASA, UN, Copernicus · Original "
            "drawings · All figures as reported 3 Dec 2026; where counts differ, both are shown.")
    d.text(((W - d.textlength(foot, font=f_f)) / 2, y), foot, font=f_f, fill=GREY)
    y += 11

    img.save(OUT)
    print("saved", OUT, "bottom y =", y)


if __name__ == "__main__":
    render()
