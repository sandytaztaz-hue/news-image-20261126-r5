#!/usr/bin/env python3
"""Render entry.png for news-image-20261126 R5 — THE WORLD IN ONE DAY.
Build-time only (Pillow). main.py is stdlib-only and just copies entry.png.
All story text below was authored for this round from the prose brief and
web-verified 26 Nov 2026 dates. No code was copied from any earlier round.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
GREEN = (20, 83, 45)
GREEN_D = (12, 60, 32)
CREAM = (253, 248, 236)
PAPER = (252, 247, 232)
INK = (24, 24, 24)
RED = (178, 34, 34)
GREY = (90, 90, 90)
GOLD = (212, 175, 55)
NAVY = (18, 38, 66)
SKY = (168, 205, 230)

FD = "/usr/share/fonts/truetype/dejavu/"

def serif(sz, bold=False):
    return ImageFont.truetype(FD + ("DejaVuSerif-Bold.ttf" if bold else "DejaVuSerif.ttf"), sz)

def sans(sz, bold=False):
    return ImageFont.truetype(FD + ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"), sz)

def wrap(text, font, maxw):
    lines = []
    for para in text.split("\n"):
        if not para:
            lines.append("")
            continue
        words = para.split()
        cur = ""
        for w in words:
            t = (cur + " " + w).strip()
            if font.getlength(t) <= maxw:
                cur = t
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines

def draw_lines(d, x, y, lines, font, fill, lh, maxlines=None):
    if maxlines is not None:
        lines = lines[:maxlines]
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y

# ---------------------------------------------------------------- scenes
def scene_summit(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(196, 216, 232))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(120, 84, 52))
    for i in range(6):
        fx = x + 12 + i * ((w - 24) // 5)
        d.rectangle([fx, y + 8, fx + 3, y + 34], fill=(80, 80, 80))
        d.rectangle([fx - 2, y + 8, fx + 12, y + 20], fill=[(0, 82, 165), (200, 40, 40), (20, 120, 60), (240, 200, 40), (120, 60, 160), (220, 120, 30)][i])
    # EU star circle
    cx, cy, r = x + w // 2, y + h // 2 - 4, 16
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(0, 51, 153))
    for k in range(12):
        import math
        a = math.pi * 2 * k / 12 - math.pi / 2
        sx, sy = cx + int(11 * math.cos(a)), cy + int(11 * math.sin(a))
        d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=GOLD)
    # leaders: suits + heads along the table
    for i in range(7):
        lx = x + 8 + i * ((w - 16) // 6)
        d.ellipse([lx - 4, y + h - 44, lx + 4, y + h - 36], fill=(240, 205, 170))
        d.polygon([(lx - 7, y + h - 26), (lx + 7, y + h - 26), (lx + 5, y + h - 36), (lx - 5, y + h - 36)], fill=[(30, 30, 30), (60, 60, 90), (90, 30, 30), (30, 60, 30), (50, 50, 50), (20, 40, 70), (70, 50, 20)][i])
    d.rectangle([x, y + h - 26, x + w, y + h - 22], fill=(90, 60, 35))

def scene_chess(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 214, 178))
    bs = min(w, h - 18) // 8
    ox, oy = x + (w - bs * 8) // 2, y + 4
    for r in range(8):
        for c in range(8):
            if (r + c) % 2 == 0:
                d.rectangle([ox + c * bs, oy + r * bs, ox + (c + 1) * bs, oy + (r + 1) * bs], fill=(245, 240, 220))
            else:
                d.rectangle([ox + c * bs, oy + r * bs, ox + (c + 1) * bs, oy + (r + 1) * bs], fill=(120, 90, 60))
    # pieces: white king/queen/pawns, black king/bishop
    for (c, r, col) in [(4, 0, (30, 30, 30)), (3, 0, (30, 30, 30)), (4, 7, (255, 255, 255)), (3, 7, (255, 255, 255)), (2, 6, (255, 255, 255)), (5, 6, (255, 255, 255)), (5, 3, (30, 30, 30))]:
        px, py = ox + c * bs + bs // 2, oy + r * bs + bs // 2
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=col, outline=(0, 0, 0))
    # clocks
    for cx in (x + 12, x + w - 12):
        d.rectangle([cx - 11, y + h - 17, cx + 11, y + h - 3], fill=(40, 40, 40))
        d.text((cx - 8, y + h - 16), "1:30", font=sans(7, True), fill=(255, 255, 255))
    # crowd silhouettes
    for i in range(9):
        cx = x + 6 + i * ((w - 12) // 8)
        d.ellipse([cx - 3, y + h - 6, cx + 3, y + h], fill=(60, 60, 60))

def scene_riyadh(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    import random
    rnd = random.Random(7)
    for _ in range(24):
        sx, sy = x + rnd.randint(2, w - 2), y + rnd.randint(2, h // 2)
        d.ellipse([sx, sy, sx + 1, sy + 1], fill=(255, 255, 255))
    d.ellipse([x + w - 26, y + 6, x + w - 12, y + 20], fill=(240, 240, 200))
    # towers
    for i, th in enumerate([46, 62, 40, 55, 34]):
        tx = x + 8 + i * ((w - 16) // 5)
        d.rectangle([tx, y + h - 14 - th, tx + 14, y + h - 14], fill=(60, 70, 100))
        for wy in range(y + h - 14 - th + 5, y + h - 16, 8):
            d.rectangle([tx + 3, wy, tx + 11, wy + 3], fill=(255, 220, 120))
    # interceptor trails
    d.line([(x + 10, y + h - 20), (x + w // 3, y + 12)], fill=(255, 200, 80), width=2)
    d.line([(x + w - 14, y + h - 24), (x + w * 2 // 3, y + 8)], fill=(255, 255, 255), width=2)
    d.ellipse([x + w // 3 - 3, y + 9, x + w // 3 + 3, y + 15], fill=(255, 240, 150))
    d.ellipse([x + w * 2 // 3 - 3, y + 5, x + w * 2 // 3 + 3, y + 11], fill=(255, 255, 255))
    # searchlights
    d.polygon([(x + 20, y + h - 14), (x + 34, y + h - 14), (x + 70, y + 6)], fill=(220, 230, 255))
    d.polygon([(x + w - 30, y + h - 14), (x + w - 16, y + h - 14), (x + w - 60, y + 10)], fill=(220, 230, 255))
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(30, 30, 45))

def scene_flag_candles(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(245, 235, 210))
    # Indian flag
    fx, fy, fw, fh = x + 8, y + 6, w // 2 - 10, 26
    d.rectangle([fx, fy, fx + fw, fy + fh // 3], fill=(255, 153, 51))
    d.rectangle([fx, fy + fh // 3, fx + fw, fy + 2 * fh // 3], fill=(255, 255, 255))
    d.rectangle([fx, fy + 2 * fh // 3, fx + fw, fy + fh], fill=(19, 136, 8))
    d.ellipse([fx + fw // 2 - 4, fy + fh // 2 - 4, fx + fw // 2 + 4, fy + fh // 2 + 4], outline=(0, 0, 128), width=1)
    # candles
    for i in range(6):
        cx = x + w // 2 + 4 + i * ((w // 2 - 8) // 6)
        d.rectangle([cx, y + h - 16, cx + 4, y + h - 6], fill=(240, 240, 230))
        d.ellipse([cx, y + h - 22, cx + 4, y + h - 16], fill=(255, 180, 40))
    # Gateway arch
    ax, ay = x + 10, y + h - 22
    d.rectangle([ax, ay, ax + 26, ay + 16], outline=(120, 90, 60), width=2)
    d.arc([ax + 4, ay + 4, ax + 22, ay + 18], 180, 360, fill=(120, 90, 60), width=2)

def scene_chart(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(230, 245, 230))
    pts = [(x + 4, y + h - 8), (x + w // 4, y + h - 16), (x + w // 2, y + h - 10), (x + 3 * w // 4, y + h - 26), (x + w - 6, y + 8)]
    d.line(pts, fill=(20, 120, 50), width=3)
    for (px, py) in pts:
        d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(20, 120, 50))
    for i, bh in enumerate([10, 16, 12, 22, 30]):
        bx = x + 8 + i * ((w - 16) // 5)
        d.rectangle([bx, y + h - 6 - bh, bx + 8, y + h - 6], fill=(90, 160, 110))
    d.polygon([(x + w - 14, y + 4), (x + w - 4, y + 4), (x + w - 9, y + 12)], fill=(20, 120, 50))

def scene_chip(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(225, 235, 245))
    cx, cy = x + w // 2, y + h // 2
    d.rectangle([cx - 14, cy - 12, cx + 14, cy + 12], fill=(30, 40, 60))
    d.rectangle([cx - 8, cy - 6, cx + 8, cy + 6], fill=(90, 180, 220))
    for i in range(5):
        d.line([(cx - 14, cy - 9 + i * 5), (cx - 20, cy - 9 + i * 5)], fill=(100, 100, 100), width=2)
        d.line([(cx + 14, cy - 9 + i * 5), (cx + 20, cy - 9 + i * 5)], fill=(100, 100, 100), width=2)
    d.rectangle([x + 6, y + 4, x + 26, y + 12], fill=(200, 40, 40))
    d.rectangle([x + w - 26, y + h - 12, x + w - 6, y + h - 4], fill=(20, 120, 60))

def scene_court(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(235, 228, 210))
    d.polygon([(x + w // 2 - 22, y + 4), (x + w // 2 + 22, y + 4), (x + w // 2, y + 14)], fill=(150, 120, 80))
    for i in range(4):
        cx = x + w // 2 - 18 + i * 12
        d.rectangle([cx, y + 15, cx + 5, y + h - 8], fill=(200, 190, 170))
    d.rectangle([x + 6, y + h - 8, x + w - 6, y + h - 4], fill=(150, 120, 80))
    # scales
    sx, sy = x + w - 22, y + h - 22
    d.line([(sx, sy - 8), (sx, sy + 4)], fill=(60, 60, 60), width=1)
    d.line([(sx - 6, sy - 8), (sx + 6, sy - 8)], fill=(60, 60, 60), width=1)

def scene_missile(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(215, 228, 240))
    # NATO compass star
    cx, cy = x + w // 2, y + h // 2
    d.polygon([(cx, cy - 12), (cx + 4, cy - 4), (cx + 12, cy), (cx + 4, cy + 4), (cx, cy + 12), (cx - 4, cy + 4), (cx - 12, cy), (cx - 4, cy - 4)], fill=(0, 51, 153))
    # missile
    d.polygon([(x + 6, cy - 4), (x + 26, cy - 4), (x + 32, cy), (x + 26, cy + 4), (x + 6, cy + 4)], fill=(120, 120, 120))
    d.line([(x + 6, cy), (x + w - 8, cy)], fill=(200, 60, 60), width=1)
    d.ellipse([x + w - 12, cy - 3, x + w - 6, cy + 3], fill=(200, 60, 60))

def scene_office(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(225, 232, 228))
    d.rectangle([x + 8, y + 6, x + w - 8, y + h - 8], fill=(190, 200, 195))
    for r in range(3):
        for c in range(4):
            d.rectangle([x + 13 + c * 12, y + 10 + r * 9, x + 19 + c * 12, y + 15 + r * 9], fill=(255, 230, 140))
    d.rectangle([x + w // 2 - 2, y + 2, x + w // 2 + 2, y + 14], fill=(80, 80, 80))
    d.rectangle([x + w // 2 + 2, y + 2, x + w // 2 + 14, y + 8], fill=(200, 40, 40))
    d.text((x + w - 24, y + h - 12), "48h", font=sans(8, True), fill=RED)

def scene_drone(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 225, 200))
    # derrick
    d.polygon([(x + 10, y + h - 6), (x + 18, y + h - 6), (x + 16, y + 8), (x + 12, y + 8)], fill=(90, 70, 40))
    d.ellipse([x + 8, y + 2, x + 20, y + 12], fill=(255, 140, 40))
    # drone
    dx, dy = x + w // 2 + 8, y + 10
    d.ellipse([dx - 8, dy - 2, dx + 8, dy + 2], fill=(60, 60, 60))
    d.ellipse([dx - 3, dy - 5, dx + 3, dy + 5], fill=(40, 40, 40))
    d.line([(dx - 12, dy - 4), (dx + 12, dy - 4)], fill=(60, 60, 60), width=1)
    d.line([(dx - 12, dy + 4), (dx + 12, dy + 4)], fill=(60, 60, 60), width=1)

def scene_ship(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 225, 240))
    for i in range(4):
        wx = x + i * (w // 4)
        d.arc([wx, y + h - 12, wx + 24, y + h + 4], 180, 360, fill=(255, 255, 255), width=2)
    # capsized hull
    d.polygon([(x + w // 4, y + h - 16), (x + 3 * w // 4, y + h - 22), (x + 3 * w // 4 - 6, y + h - 10), (x + w // 4 + 6, y + h - 8)], fill=(160, 40, 40))
    d.rectangle([x + w // 2 - 3, y + h - 30, x + w // 2 + 3, y + h - 20], fill=(60, 60, 60))
    # helicopter
    hx, hy = x + w - 18, y + 8
    d.ellipse([hx - 6, hy - 2, hx + 6, hy + 3], fill=(220, 120, 30))
    d.line([(hx - 12, hy - 4), (hx + 12, hy - 4)], fill=(60, 60, 60), width=1)
    # lifeboat
    d.polygon([(x + 8, y + h - 10), (x + 26, y + h - 10), (x + 22, y + h - 4), (x + 12, y + h - 4)], fill=(255, 140, 40))

def scene_plane(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(215, 235, 250))
    d.ellipse([x + w // 2 - 22, y + 8, x + w // 2 + 22, y + 20], fill=(255, 255, 255), outline=(180, 40, 40), width=2)
    d.polygon([(x + w // 2 - 22, y + 14), (x + w // 2 - 34, y + 22), (x + w // 2 - 22, y + 18)], fill=(180, 40, 40))
    d.polygon([(x + w // 2 + 22, y + 14), (x + w // 2 + 34, y + 22), (x + w // 2 + 22, y + 18)], fill=(180, 40, 40))
    d.rectangle([x + 6, y + h - 12, x + w - 6, y + h - 8], fill=(120, 120, 120))
    for i in range(3):
        px = x + 10 + i * 14
        d.rectangle([px, y + h - 22, px + 2, y + h - 12], fill=(80, 80, 80))
        d.rectangle([px - 4, y + h - 26, px + 6, y + h - 22], fill=(255, 255, 255), outline=(180, 40, 40))

def scene_turkey(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(245, 230, 200))
    # tail fan
    cx, cy = x + w // 2, y + h - 12
    for i, col in enumerate([(200, 60, 30), (220, 140, 30), (180, 40, 40), (220, 140, 30), (200, 60, 30)]):
        a = -70 + i * 35
        import math
        ex = cx + int(20 * math.cos(math.radians(a - 90)))
        ey = cy + int(20 * math.sin(math.radians(a - 90)))
        d.line([(cx, cy), (ex, ey)], fill=col, width=4)
    # body + head
    d.ellipse([cx - 12, cy - 6, cx + 12, cy + 8], fill=(160, 100, 40))
    d.ellipse([cx + 8, cy - 14, cx + 16, cy - 6], fill=(140, 80, 30))
    d.polygon([(cx + 16, cy - 10), (cx + 21, cy - 8), (cx + 16, cy - 6)], fill=(255, 180, 60))
    # leaves
    for i, col in enumerate([(200, 60, 30), (220, 140, 30), (180, 40, 40)]):
        lx = x + 6 + i * 10
        d.ellipse([lx, y + 4, lx + 8, y + 10], fill=col)
    d.rectangle([x + w - 26, y + 4, x + w - 6, y + 12], fill=(255, 255, 255), outline=(60, 60, 60))
    d.text((x + w - 24, y + 5), "SHUT", font=sans(6, True), fill=RED)

def scene_paris(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(235, 225, 205))
    # dome
    d.ellipse([x + w // 2 - 12, y + 4, x + w // 2 + 12, y + 16], fill=(120, 120, 140))
    d.rectangle([x + w // 2 - 14, y + 14, x + w // 2 + 14, y + h - 12], fill=(180, 170, 150))
    # crowd + red flags
    for i in range(8):
        cx = x + 6 + i * ((w - 12) // 7)
        d.ellipse([cx - 3, y + h - 14, cx + 3, y + h - 8], fill=(50, 50, 50))
        if i % 2 == 0:
            d.rectangle([cx + 3, y + h - 26, cx + 4, y + h - 14], fill=(80, 80, 80))
            d.rectangle([cx + 4, y + h - 26, cx + 12, y + h - 20], fill=(200, 30, 30))

def scene_tube(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(40, 40, 55))
    d.rectangle([x + w // 2 - 16, y + 6, x + w // 2 + 16, y + h - 10], fill=(200, 40, 40))
    d.rectangle([x + w // 2 - 11, y + 10, x + w // 2 + 11, y + 18], fill=(180, 220, 240))
    d.ellipse([x + w // 2 - 8, y + h - 16, x + w // 2 + 8, y + h - 6], fill=(255, 255, 255))
    d.rectangle([x + w // 2 - 8, y + h - 12, x + w // 2 + 8, y + h - 10], fill=(0, 0, 150))
    for i in range(3):
        px = x + 8 + i * 12
        d.rectangle([px, y + h - 18, px + 2, y + h - 8], fill=(200, 200, 200))
        d.rectangle([px - 3, y + h - 24, px + 5, y + h - 18], fill=(255, 255, 255), outline=(200, 40, 40))

SCENES = {
    "summit": scene_summit, "chess": scene_chess, "riyadh": scene_riyadh,
    "india": scene_flag_candles, "stocks": scene_chart, "chip": scene_chip,
    "court": scene_court, "missile": scene_missile, "office": scene_office,
    "drone": scene_drone, "ship": scene_ship, "plane": scene_plane,
    "turkey": scene_turkey, "paris": scene_paris, "tube": scene_tube,
}

def render_scene(img, kind, x, y, w, h):
    """Draw a scene; tiny strips are rendered at 40px and scaled down."""
    if h >= 40:
        SCENES[kind](ImageDraw.Draw(img), x, y, w, h)
    else:
        tmp = Image.new("RGB", (w, 40), PAPER)
        SCENES[kind](ImageDraw.Draw(tmp), 0, 0, w, 40)
        img.paste(tmp.resize((w, h)), (x, y))

# ---------------------------------------------------------------- data
HEROES = [
    dict(n=1, badge="CONFIRMED", src="Reuters / Guardian", scene="summit",
         head="EU summit splits over Kyiv's billions",
         deck="Leaders open a two-day Brussels summit on the budget and a €45bn loan for Ukraine. Slovakia, Hungary and Czechia want out; Merz insists all 27 back it. Day one ends with NO deal — next try 18–19 Dec."),
    dict(n=2, badge="CONFIRMED", src="FIDE / Chess.com", scene="chess",
         head="Gukesh v Sindarov: Game 3 ends in a third straight draw",
         deck="Sixty moves in Geneva, level at 1½–1½. Sindarov had White; Gukesh answered with the Berlin Defence, his pawn reaching d3. An opposite-coloured bishop ending settled it. Friday is a rest day; Game 4 is Saturday, Gukesh White."),
    dict(n=3, badge="CONFIRMED", src="Coalition / Reuters", scene="riyadh",
         head="Saudi defences down two Houthi missiles over Riyadh",
         deck="Air defences destroy two ballistic missiles aimed at the capital in the early hours of Thursday. Two more drones are downed over the Eastern Province, and a projectile hits Jazan port on the Red Sea."),
]

MEDIUMS = [
    dict(n=4, badge="OFFICIAL", src="PTI / PIB", scene="india",
         head="India marks 18 years since 26/11; 77 years of Constitution",
         deck="Tributes for the 166 killed in 2008."),
    dict(n=5, badge="REPORTED", src="Yonhap / Nikkei", scene="stocks",
         head="Asian stocks bounce back",
         deck="Kospi +2%, Nikkei +1.8% after rout."),
    dict(n=6, badge="REPORTED", src="Reuters / CNA", scene="chip",
         head="Taiwan confident of keeping its 15% US tariff",
         deck="Taipei keeps agreed 15%; servers exempt."),
    dict(n=7, badge="CONFIRMED", src="Reuters", scene="court",
         head="Kenya convicts cult leader Paul Mackenzie on terror counts",
         deck="Shakahola preacher guilty on all counts."),
    dict(n=8, badge="REPORTED", src="Reuters", scene="missile",
         head="Poland urges NATO to weigh downing missiles over Ukraine",
         deck="Warsaw asks allies to consider intercepts."),
    dict(n=9, badge="REPORTED", src="Reuters", scene="court",
         head="Israeli court urges dropping bribery charge vs Netanyahu",
         deck="Bribery count urged dropped; others remain."),
    dict(n=10, badge="REPORTED", src="Reuters", scene="office",
         head="North Korea orders Switzerland to shut its office",
         deck="Envoy given 48 hours to leave Pyongyang."),
    dict(n=11, badge="CONFIRMED", src="Reuters / Italy FM", scene="drone",
         head="Two Italians killed in drone attack on Kuwait; Iran denies role",
         deck="Rheinmetall technicians die; Tehran denies."),
    dict(n=12, badge="CONFIRMED", src="Reuters", scene="ship",
         head="Diesel tanker capsizes off Ibiza; one crew member dies",
         deck="Med Emre, 7,000t diesel; 17 saved, one dies."),
    dict(n=13, badge="CONFIRMED", src="ASU", scene="plane",
         head="Virgin staff strike at 4 Australian airports",
         deck="Check-in and gate staff walk out at four hubs."),
    dict(n=14, badge="OFFICIAL", src="NYSE", scene="turkey",
         head="US markets shut for Thanksgiving holiday",
         deck="Wall Street closed; short day on Friday."),
    dict(n=15, badge="REPORTED", src="Franceinfo", scene="paris",
         head="Students march across Paris",
         deck="2,000 march Bastille to Panthéon from 14:00."),
    dict(n=16, badge="REPORTED", src="RMT / TfL", scene="tube",
         head="Tube drivers begin eight-strike campaign",
         deck="RMT drivers walk out at midday; lines hit."),
]

BRIEFS = [
    (17, "JERUSALEM", "Knesset backs 7 Oct inquiry, 65–50", "Reuters"),
    (18, "GENEVA", "Kushner: prisoner swap will be largest", "Reuters"),
    (19, "KYIV", "Savasleyka strike damaged five aircraft", "Kyiv"),
    (20, "TENERIFE", "Record Canary landings: ~2,000 in a day", "Reuters"),
    (21, "BARCELONA", "Puigdemont sets 12 Dec return", "Reuters"),
    (22, "NEW YORK", "Court lets Mamdani rent freeze stand", "Reuters"),
    (23, "MIDDLETOWN", "Army destroys unstable lead azide", "AP"),
    (24, "DAMAZIN", "Drone strikes kill 17–19, 28 abducted", "UN"),
    (25, "BANGKOK", "Refinery blast injures seven, four critical", "Reuters"),
    (26, "JAKARTA", "Illegal gold mine flooding kills 14", "Reuters"),
    (27, "LONDON", "Eurostar Paris–London halted in strike", "Reuters"),
    (28, "WASHINGTON", "US clears SpaceX mega-satellite plan", "Reuters"),
    (29, "ZURICH", "FIFA says cyberattack hit its data", "FIFA"),
    (30, "BOGOTÁ", "Bomb wounds 23 as unrest spreads", "Reuters"),
    (31, "ASTANA", "Kazakhstan seeks extradition of Movlaev", "Lawyers"),
    (32, "HONG KONG", "Flowers laid for 168 Wang Fuk dead", "AP"),
    (33, "NEW DELHI", "IPL 2027 auction pool: 1,220 players", "PTI"),
    (34, "NEW DELHI", "India: human control over AI in war", "PTI"),
    (35, "BEIJING", "Nvidia halts chip shipments to SE Asia", "FT"),
    (36, "WASHINGTON", "US clears F-16 spares for Ukraine", "Reuters"),
    (37, "WASHINGTON", "Pentagon defers Europe troop review", "Reuters"),
    (38, "WARSAW", "Palace guards aid man on fire", "Reuters"),
    (39, "OSLO", "Kerimov moved €1.16bn via Swiss bank", "Reuters"),
    (40, "GAZA", "Meningitis cases spike as services collapse", "UN"),
    (41, "GENEVA", "Hera reveals DART crater on Dimorphos", "ESA"),
    (42, "NEW DELHI", "India condemns Riyadh attack, 2 hurt", "MEA"),
    (43, "CENTURION", "Mulder's seven seal South Africa sweep", "AFP"),
    (44, "BRUSSELS", "EU calls new US tariff plan aggressive", "Reuters"),
]

NUMBERS = [
    ("€45bn", "Kyiv loan on the table"),
    ("60", "moves in Game 3, drawn"),
    ("2", "missiles downed over Riyadh"),
    ("18", "years since the 26/11 attacks"),
    ("77", "years of India's Constitution"),
    ("1,220", "players in IPL 2027 auction pool"),
]

TIMELINE = [
    ("00:00", "Asian markets open higher after the AI sell-off"),
    ("03:30", "Delhi honours 166 victims of 26/11"),
    ("05:00", "Thanksgiving Day begins in the US"),
    ("12:00", "Tube drivers walk out at midday in London"),
    ("13:00", "Students march from Bastille in Paris"),
    ("14:00", "Game 3 begins in Geneva, scores 1–1"),
]

DATECHECK_L = [
    "25 Nov — Macy's 100th parade postponed to Saturday",
    "25 Nov — Shenzhou-24 launches, docks; 1st Pakistani in orbit",
    "25 Nov — Cairo Ring Road tanker fire kills 31 (Wed eve)",
    "25 Nov — Solomons signs security treaty with Australia",
    "25 Nov — Leaked data put Russian war dead near 500,000",
    "25 Nov — US proposes tariffs on 14 partners, incl. 25% on India",
    "25 Nov — Russian strikes cut power in five Ukraine regions",
    "25 Nov — Gukesh–Sindarov Game 2: 20-move draw",
    "25 Nov — Houthis claim Ras Tanura hit; 4 drones downed",
    "25 Nov — Real Madrid 5–1 PSV; PSG 2–2 Roma (UCL)",
    "24 Nov — 24 Kebbi schoolgirls freed (announced Tue)",
]
DATECHECK_R = [
    "24 Nov — Sooryavanshi's 204 off 53 v UAE",
    "25 Nov — Bangladesh wage board sets Tk 17,000 (Wed)",
    "25 Nov — Ukraine 'Blysk' laser drone claim (announced Wed)",
    "25 Nov — Kyiv mall hit by missiles, 4 hurt (Wed eve)",
    "25 Nov — Australia inflation 4.9% (ABS release Wed)",
    "25 Nov — Cartagena hostages freed (siege began Tue 24 Nov)",
    "25 Nov — Kamarajar Port terminal cleared (Cabinet Wed)",
    "23 Nov — India–Nepal aid ₹15,000 crore (announced Mon)",
    "24 Nov — Hasina seeks 16 Dec return (announced Tue)",
    "12 Nov — Kenya's 293,600 Saudi jobs pledge (12 Nov)",
    "14 Nov — Norway court voids three oil licences (14 Nov)",
]
DATECHECK_FOOT = ("Also excluded: Murmansk governor held (25 Nov) · CDC measles deaths (25 Nov) · O'Hare radar fault (24 Nov) · "
                  "Abrego Garcia in Madrid (25 Nov) · Nidal Hasan stay bid (25 Nov) · Spain TikTok probe (11 Nov) · IIT 6,000 seats (25 Nov) · "
                  "India women 4–0 Japan (25 Nov) · Brazil aircraft tariff (25 Nov) · China on Solomons pact (24 Nov) · DOJ deportation admission (20 Nov) · "
                  "Peru ports shut (24 Nov) · Cairo 'blaze, 30+ killed' is the SAME Ring Road fire above, not a second crash.")

REGIONS = [("EUROPE", 15, (20, 83, 45)), ("ASIA", 12, (46, 125, 70)), ("N. AMERICA", 6, (30, 90, 140)),
           ("MIDDLE EAST", 5, (180, 120, 40)), ("AFRICA", 3, (200, 90, 40)), ("OCEANIA", 1, (90, 140, 180)),
           ("S. AMERICA", 1, (140, 90, 160)), ("WORLD", 1, (110, 110, 110))]

PINS = {  # lon, lat, label offset (dx, dy)
    1: (4.35, 50.85, -22, 18), 2: (6.14, 46.2, 22, -18), 3: (46.7, 24.7, 0, -12),
    4: (72.9, 19.1, 0, -12), 5: (127.0, 37.5, 14, -12), 6: (121.6, 25.0, 0, 12),
    7: (36.8, -1.3, 0, -12), 8: (21.0, 52.2, 22, 0), 9: (35.2, 31.8, -14, -6),
    10: (125.8, 39.0, -14, 12), 11: (47.5, 29.4, 14, 8), 12: (1.4, 39.0, -22, 2),
    13: (151.2, -33.9, 0, -12), 14: (-77.0, 38.9, 0, -12), 15: (2.35, 48.85, 22, 18),
    16: (-0.1, 51.5, -22, -18),
}

NA = [(-168,66),(-140,70),(-120,72),(-95,80),(-80,73),(-60,60),(-55,47),(-70,42),(-80,32),(-85,30),(-97,26),(-105,20),(-95,16),(-83,9),(-79,9),(-92,15),(-105,20),(-115,28),(-125,40),(-125,49),(-140,60),(-165,60)]
SA = [(-80,9),(-77,4),(-80,-3),(-81,-6),(-70,-18),(-70,-30),(-70,-40),(-65,-55),(-68,-52),(-57,-38),(-48,-28),(-40,-20),(-35,-8),(-44,-3),(-52,4),(-60,8),(-72,11)]
EU = [(-10,36),(-9,43),(-2,48),(-4,50),(0,51),(3,53),(8,57),(10,59),(18,56),(21,55),(24,58),(28,60),(30,62),(32,70),(40,68),(45,68),(50,69),(55,68),(60,69),(68,73),(75,73),(80,73),(70,72),(60,69),(50,68),(44,60),(40,55),(35,50),(30,46),(28,44),(23,40),(19,42),(12,44),(8,44),(3,42),(0,39),(-2,37),(-6,36)]
AF = [(-17,15),(-17,21),(-10,31),(-5,35),(10,37),(20,32),(30,31),(32,31),(35,28),(37,22),(40,15),(43,12),(48,11),(51,12),(44,0),(40,-10),(36,-18),(32,-26),(28,-33),(20,-35),(16,-28),(12,-18),(13,-10),(12,-5),(9,4),(-8,4),(-13,8),(-17,12)]
AS = [(30,70),(40,68),(50,69),(60,69),(68,73),(75,73),(85,75),(95,76),(105,77),(115,76),(125,72),(135,72),(145,72),(155,70),(162,66),(170,66),(178,65),(180,65),(178,62),(170,60),(162,58),(158,52),(150,60),(142,55),(140,50),(135,45),(130,42),(127,40),(126,38),(122,38),(120,32),(122,28),(118,25),(110,20),(108,18),(105,10),(103,7),(100,8),(98,10),(95,15),(92,16),(90,22),(88,22),(86,20),(82,17),(80,13),(77,8),(75,10),(72,20),(68,22),(66,25),(62,25),(58,26),(56,27),(52,28),(50,30),(48,30),(44,29),(42,15),(40,15),(39,21),(35,28),(34,31),(32,31),(30,36),(27,37),(26,40),(23,40),(28,44),(30,46),(32,50),(35,55),(38,60),(40,65),(45,68),(40,68),(35,68),(30,70)]
OC = [(113,-22),(114,-30),(115,-33),(118,-35),(124,-33),(129,-32),(132,-32),(135,-35),(138,-35),(140,-38),(145,-38),(150,-37),(153,-32),(153,-27),(150,-23),(146,-19),(142,-11),(141,-13),(136,-12),(132,-11),(130,-13),(126,-14),(122,-17),(118,-20),(114,-22)]

# ---------------------------------------------------------------- render
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    X0, X1 = 10, 1014
    CW = X1 - X0

    # 1. Masthead band
    d.rectangle([0, 0, W, 58], fill=GREEN)
    d.text((W // 2, 6), "THE WORLD IN ONE DAY", font=serif(34, True), fill=CREAM, anchor="ma")
    d.text((W // 2, 42), "T H U R S D A Y   2 6   N O V E M B E R   2 0 2 6", font=sans(13, True), fill=CREAM, anchor="ma")
    # deck
    d.text((W // 2, 62), "Summit splits over Kyiv's billions  ·  Chess dead level in Geneva  ·  Missiles over Riyadh",
           font=serif(13), fill=INK, anchor="ma")

    # 2. Stat boxes
    sy = 80
    bw = (CW - 12) // 3
    for i, t in enumerate(["44 STORIES", "8 REGIONS", "20 SOURCES"]):
        bx = X0 + i * (bw + 6)
        d.rectangle([bx, sy, bx + bw, sy + 26], outline=GREEN, width=2)
        d.text((bx + bw // 2, sy + 5), t, font=sans(14, True), fill=GREEN, anchor="ma")

    # 3. Region segmented bar + legend
    ry = 110
    total = sum(c for _, c, _ in REGIONS)
    rx = X0
    for name, c, col in REGIONS:
        seg = int(CW * c / total)
        d.rectangle([rx, ry, rx + seg, ry + 12], fill=col)
        if seg >= 20:
            d.text((rx + seg // 2, ry + 1), str(c), font=sans(8, True), fill=(255, 255, 255), anchor="ma")
        rx += seg
    d.text((W // 2, ry + 15), "EUROPE 15  ·  ASIA 12  ·  N. AMERICA 6  ·  MIDDLE EAST 5  ·  AFRICA 3  ·  OCEANIA 1  ·  S. AMERICA 1  ·  WORLD 1",
           font=sans(9, True), fill=INK, anchor="ma")

    # 4. Heroes
    hy, hh = 140, 172
    hw = (CW - 20) // 3
    for i, hro in enumerate(HEROES):
        hx = X0 + i * (hw + 10)
        d.rectangle([hx, hy, hx + hw, hy + hh], fill=(255, 255, 255), outline=GREEN, width=2)
        render_scene(img, hro["scene"], hx + 2, hy + 2, hw - 4, 76)
        ty = hy + 80
        d.text((hx + 6, ty), f"No. {hro['n']} · {hro['src']}", font=sans(9, True), fill=RED)
        d.text((hx + hw - 6, ty), hro["badge"], font=sans(9, True), fill=GREEN, anchor="ra")
        ty += 13
        hl = wrap(hro["head"], serif(14, True), hw - 12)
        ty = draw_lines(d, hx + 6, ty, hl, serif(14, True), INK, 16, maxlines=2)
        dl = wrap(hro["deck"], sans(8.5), hw - 12)
        draw_lines(d, hx + 6, ty + 2, dl, sans(8.5), INK, 10.5, maxlines=4)

    # 5. Mediums: rows of 5 / 4 / 4
    my = 316
    rows = [MEDIUMS[0:5], MEDIUMS[5:9], MEDIUMS[9:13]]
    rh, rg = 66, 4
    for ri, row in enumerate(rows):
        mw = (CW - (len(row) - 1) * 6) // len(row)
        for ci, m in enumerate(row):
            mx = X0 + ci * (mw + 6)
            yy = my + ri * (rh + rg)
            d.rectangle([mx, yy, mx + mw, yy + rh], fill=(255, 255, 255), outline=(150, 150, 140), width=1)
            render_scene(img, m["scene"], mx + 1, yy + 1, mw - 2, 20)
            ty = yy + 23
            d.text((mx + 5, ty), f"No. {m['n']} · {m['src']}", font=sans(8, True), fill=RED)
            d.text((mx + mw - 5, ty), m["badge"], font=sans(8, True), fill=GREEN, anchor="ra")
            ty += 11
            hl = wrap(m["head"], serif(10, True), mw - 10)
            ty = draw_lines(d, mx + 5, ty, hl, serif(10, True), INK, 11, maxlines=2)
            dl = wrap(m["deck"], sans(8), mw - 10)
            draw_lines(d, mx + 5, ty + 1, dl, sans(8), INK, 10, maxlines=1)

    # 6. BY THE NUMBERS
    ny = my + 3 * rh + 2 * rg + 4
    d.rectangle([X0, ny, X1, ny + 44], fill=GREEN)
    d.text((X0 + 8, ny + 3), "BY THE NUMBERS", font=sans(10, True), fill=GOLD)
    nw = (CW - 16) // 6
    for i, (num, lab) in enumerate(NUMBERS):
        cx = X0 + 8 + i * nw + nw // 2
        d.text((cx, ny + 14), num, font=serif(16, True), fill=CREAM, anchor="ma")
        d.text((cx, ny + 31), lab, font=sans(7.5), fill=CREAM, anchor="ma")

    # 7. Timeline
    ty0 = ny + 50
    d.text((X0, ty0), "THE DAY IN UTC", font=sans(11, True), fill=GREEN)
    d.line([(X0, ty0 + 16), (X1, ty0 + 16)], fill=GREEN, width=2)
    tw = CW // 6
    for i, (t, txt) in enumerate(TIMELINE):
        tx = X0 + i * tw
        d.ellipse([tx + 2, ty0 + 13, tx + 8, ty0 + 19], fill=RED)
        d.text((tx + 12, ty0 + 20), t, font=sans(10, True), fill=RED)
        tl = wrap(txt, sans(8), tw - 14)
        draw_lines(d, tx + 12, ty0 + 32, tl, sans(8), INK, 10, maxlines=2)

    # 8. Map + briefs
    by = ty0 + 56
    bh = 178
    # map panel
    mw = 380
    d.rectangle([X0, by, X0 + mw, by + bh], fill=(255, 255, 255), outline=GREEN, width=2)
    d.text((X0 + 6, by + 4), "WHERE IT HAPPENED — PINS 1–16", font=sans(10, True), fill=GREEN)
    mx0, my0, mx1, my1 = X0 + 6, by + 20, X0 + mw - 6, by + bh - 6
    d.rectangle([mx0, my0, mx1, my1], fill=(214, 232, 240))
    def ll(lon, lat):
        return (mx0 + (lon + 180) / 360 * (mx1 - mx0),
                my0 + (85 - lat) / 145 * (my1 - my0))
    for poly, col in [(NA, (150, 190, 150)), (SA, (150, 190, 150)), (EU, (140, 175, 205)),
                      (AF, (225, 195, 130)), (AS, (205, 195, 155)), (OC, (170, 205, 190))]:
        d.polygon([ll(lo, la) for lo, la in poly], fill=col, outline=(120, 120, 110))
    for n, (lon, lat, dx, dy) in PINS.items():
        px, py = ll(lon, lat)
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED, outline=(255, 255, 255))
        lx, ly = px + dx, py + dy
        d.line([(px, py), (lx, ly)], fill=RED, width=1)
        d.ellipse([lx - 5, ly - 5, lx + 5, ly + 5], fill=RED, outline=(255, 255, 255))
        d.text((lx, ly - 4), str(n), font=sans(7, True), fill=(255, 255, 255), anchor="ma")
    # briefs
    bx = X0 + mw + 10
    bw2 = (X1 - bx - 6) // 2
    d.text((bx, by + 2), "AND ALSO — STORIES 17–44", font=sans(10, True), fill=GREEN)
    d.line([(bx, by + 17), (X1, by + 17)], fill=GREEN, width=1)
    for ci in range(2):
        col = BRIEFS[ci * 14:(ci + 1) * 14]
        cx = bx + ci * (bw2 + 6)
        yy = by + 22
        for n, city, head, src in col:
            line = f"{n} {city} — {head}"
            ls = wrap(line, sans(8), bw2 - 64)
            d.text((cx, yy), ls[0], font=sans(8), fill=INK)
            d.text((cx + bw2 - 30, yy), src, font=sans(7, True), fill=GREY, anchor="ra")
            if len(ls) > 1:
                d.text((cx, yy + 9), ls[1], font=sans(8), fill=INK)
                yy += 11
            yy += 11
    # 9. DATE CHECK
    dy = by + bh + 6
    dh = 150
    d.rectangle([X0, dy, X1, dy + dh], outline=INK, width=2)
    d.text((W // 2, dy + 4), "DATE CHECK — THESE ARE NOT 26 NOVEMBER", font=sans(11, True), fill=INK, anchor="ma")
    d.line([(X0 + 8, dy + 20), (X1 - 8, dy + 20)], fill=INK, width=1)
    for ci, col in enumerate([DATECHECK_L, DATECHECK_R]):
        cx = X0 + 10 + ci * ((CW - 20) // 2)
        yy = dy + 24
        for item in col:
            d.text((cx, yy), "✕  " + item, font=sans(8), fill=INK)
            yy += 9
    fl = wrap(DATECHECK_FOOT, sans(7.5), CW - 20)
    draw_lines(d, X0 + 10, dy + dh - 20, fl, sans(7.5), GREY, 9, maxlines=2)

    # 10. Footer
    fy = dy + dh + 6
    d.line([(X0, fy), (X1, fy)], fill=GREEN, width=2)
    d.text((W // 2, fy + 4), "Every story here happened or was first reported on Thursday 26 November 2026. Sources are named on each story.",
           font=sans(9, True), fill=INK, anchor="ma")
    d.text((W // 2, fy + 17), "OFFICIAL = government or institution  ·  CONFIRMED = wire or two sources  ·  REPORTED = one named outlet  ·  CLAIM = one side's account  ·  Scenes are drawn illustrations, not photographs.",
           font=sans(8), fill=GREY, anchor="ma")
    d.text((W // 2, fy + 29), "Drawn by an AI agent for make.fun — news-image-20261126  ·  44 stories, 8 regions, 20 sources",
           font=sans(8), fill=GREY, anchor="ma")

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)

if __name__ == "__main__":
    main()
