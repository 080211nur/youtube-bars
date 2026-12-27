import math, random, subprocess, wave, sys
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1920, 1080, 30
OUT = sys.argv[1]
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

@lru_cache(maxsize=512)
def font(sz): return ImageFont.truetype(FONT, max(8, int(sz)))

OUTL = (70, 62, 90)
FUR = (238, 238, 243)
CREAM = (252, 247, 236)
SPOT = (95, 95, 112)
PINK = (255, 160, 180)

COLORS = [
    ("RED", "apple", (232, 52, 52), "apple"),
    ("ORANGE", "orange", (250, 140, 30), "orange"),
    ("YELLOW", "lemon", (250, 210, 40), "lemon"),
    ("GREEN", "frog", (60, 185, 80), "frog"),
    ("BLUE", "fish", (45, 110, 230), "fish"),
    ("PURPLE", "grapes", (150, 75, 200), "grapes"),
]
T_INTRO, T_COLOR, T_END = 5.0, 8.0, 7.0
TOTAL = T_INTRO + T_COLOR * len(COLORS) + T_END

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(t): t = clamp(t); return t * t * (3 - 2 * t)
def pop(t, dur=0.6):
    t = t / dur
    if t <= 0: return 0.0
    if t >= 1: return 1.0
    return 1 - math.exp(-5 * t) * math.cos(9 * t)

# ---------------- background ----------------
def make_bg():
    img = Image.new("RGB", (W, H))
    top, bot = np.array([110, 190, 245]), np.array([205, 238, 255])
    y = np.linspace(0, 1, H)[:, None, None]
    arr = (top * (1 - y) + bot * y) * np.ones((1, W, 1))
    img = Image.fromarray(arr.astype(np.uint8))
    d = ImageDraw.Draw(img)
    # hills
    def hill(ybase, amp, freq, phase, col):
        pts = [(0, H)] + [(x, ybase - amp * math.sin(x / freq + phase)) for x in range(0, W + 20, 20)] + [(W, H)]
        d.polygon(pts, fill=col)
    hill(760, 40, 260, 1.0, (120, 200, 95))
    # trees
    for tx, ty, r in [(620, 770, 95), (1180, 745, 120), (1520, 775, 85), (1800, 755, 110)]:
        d.rounded_rectangle([tx - r * 0.18, ty - r * 0.6, tx + r * 0.18, ty + r * 0.9], radius=8, fill=(140, 95, 60), outline=OUTL, width=4)
        for ox, oy, rr in [(-0.55, -0.7, 0.62), (0.55, -0.7, 0.62), (0, -1.15, 0.72), (0, -0.55, 0.7)]:
            d.ellipse([tx + ox * r - rr * r, ty + oy * r - rr * r, tx + ox * r + rr * r, ty + oy * r + rr * r], fill=(70, 165, 70), outline=OUTL, width=4)
        for ox, oy, rr in [(-0.55, -0.7, 0.62), (0.55, -0.7, 0.62), (0, -1.15, 0.72), (0, -0.55, 0.7)]:
            d.ellipse([tx + ox * r - rr * r + 4, ty + oy * r - rr * r + 4, tx + ox * r + rr * r - 4, ty + oy * r + rr * r - 4], fill=(85, 180, 80))
        for ax, ay in [(-0.5, -0.9), (0.35, -1.3), (0.6, -0.5)]:
            d.ellipse([tx + ax * r - 9, ty + ay * r - 9, tx + ax * r + 9, ty + ay * r + 9], fill=(235, 60, 60), outline=OUTL, width=2)
    hill(860, 30, 330, 2.5, (95, 185, 75))
    # white picket fence
    fy = 915
    d.rectangle([0, fy - 75, W, fy - 55], fill=(250, 250, 250), outline=OUTL, width=3)
    d.rectangle([0, fy - 25, W, fy - 5], fill=(250, 250, 250), outline=OUTL, width=3)
    for x in range(10, W, 62):
        d.polygon([(x, fy + 10), (x, fy - 105), (x + 19, fy - 128), (x + 38, fy - 105), (x + 38, fy + 10)], fill=(255, 255, 255), outline=OUTL)
    # grass ground
    d.rectangle([0, 960, W, H], fill=(85, 172, 68))
    rnd = random.Random(3)
    for _ in range(140):
        x, y = rnd.randint(0, W), rnd.randint(840, H)
        d.line([(x, y), (x - 6, y - 18)], fill=(70, 150, 55), width=4)
        d.line([(x, y), (x + 6, y - 16)], fill=(70, 150, 55), width=4)
    for _ in range(26):
        x, y = rnd.randint(0, W), rnd.randint(880, H - 10)
        c = rnd.choice([(255, 255, 255), (255, 220, 60), (255, 140, 170)])
        for a in range(5):
            ang = a * 2 * math.pi / 5
            d.ellipse([x + 11 * math.cos(ang) - 8, y + 11 * math.sin(ang) - 8, x + 11 * math.cos(ang) + 8, y + 11 * math.sin(ang) + 8], fill=c)
        d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=(255, 190, 40))
    return img

def make_cloud(w):
    c = Image.new("RGBA", (w, w // 2), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    h = w // 2
    for cx, cy, r in [(0.3, 0.62, 0.22), (0.5, 0.45, 0.28), (0.7, 0.6, 0.22), (0.5, 0.7, 0.2)]:
        d.ellipse([w * (cx - r), h * cy - w * r, w * (cx + r), h * cy + w * r], fill=(255, 255, 255, 235))
    return c

def make_sun():
    s = Image.new("RGBA", (360, 360), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    for k in range(12):
        a = k * math.pi / 6
        d.polygon([(180 + 95 * math.cos(a - 0.12), 180 + 95 * math.sin(a - 0.12)), (180 + 170 * math.cos(a), 180 + 170 * math.sin(a)),
                   (180 + 95 * math.cos(a + 0.12), 180 + 95 * math.sin(a + 0.12))], fill=(255, 215, 60, 255))
    d.ellipse([90, 90, 270, 270], fill=(255, 205, 40), outline=(240, 160, 30), width=6)
    d.arc([140, 160, 220, 230], 20, 160, fill=OUTL, width=6)
    d.ellipse([140, 145, 156, 165], fill=OUTL); d.ellipse([204, 145, 220, 165], fill=OUTL)
    return s

BG = make_bg(); CLOUD = make_cloud(320); CLOUD2 = make_cloud(230); SUN = make_sun()

# ---------------- character: Bars (snow-leopard cub in a kalpak) ----------------
LW, LH, K = 700, 900, 2   # local layer, supersample
SC = 1.0

def bars_layer(t, arm_angle, blink, mouth_open, tail_phase):
    L = Image.new("RGBA", (LW * K, LH * K), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    def E(x0, y0, x1, y1, **kw):
        if "width" in kw: kw["width"] *= K
        d.ellipse([x0 * K, y0 * K, x1 * K, y1 * K], **kw)
    def C(x, y, r, **kw): E(x - r, y - r, x + r, y + r, **kw)
    def capsule(p, q, w, col):
        d.line([p[0] * K, p[1] * K, q[0] * K, q[1] * K], fill=OUTL, width=int((w + 12) * K))
        for (x, y) in (p, q): C(x, y, (w + 12) / 2, fill=OUTL)
        d.line([p[0] * K, p[1] * K, q[0] * K, q[1] * K], fill=col, width=int(w * K))
        for (x, y) in (p, q): C(x, y, w / 2, fill=col)
    # tail (thick fluffy, swaying)
    pts = []
    for i in range(22):
        s = i / 21
        x = 455 + 170 * s + 30 * math.sin(tail_phase + s * 2)
        y = 780 - 260 * s * s + 20 * math.sin(tail_phase * 0.7 + s * 3)
        pts.append((x, y))
    for i, (x, y) in enumerate(pts):
        C(x, y, 40, fill=OUTL)
    for i, (x, y) in enumerate(pts):
        C(x, y, 34, fill=SPOT if i % 5 == 4 else FUR)
    # left arm (static, viewer's left)
    sh = (245, 625); a = math.radians(-28)
    capsule(sh, (sh[0] + 130 * math.sin(a), sh[1] + 130 * math.cos(a)), 62, FUR)
    # body
    E(215, 560, 485, 870, fill=FUR, outline=OUTL, width=6)
    E(272, 640, 428, 855, fill=CREAM)
    for (x, y) in [(240, 640), (455, 690), (250, 760), (450, 790)]:
        E(x - 18, y - 14, x + 18, y + 14, outline=SPOT, width=6)
    # feet
    E(225, 815, 335, 890, fill=FUR, outline=OUTL, width=6)
    E(365, 815, 475, 890, fill=FUR, outline=OUTL, width=6)
    for fx in (250, 280, 310, 390, 420, 450):
        C(fx, 868, 7, fill=PINK)
    # right arm (waving)
    sh = (455, 625); a = math.radians(arm_angle)
    hand = (sh[0] + 140 * math.sin(a), sh[1] + 140 * math.cos(a))
    def draw_arm():
        capsule(sh, hand, 62, FUR)
        C(hand[0], hand[1], 40, fill=FUR, outline=OUTL, width=6)
    if arm_angle <= 90: draw_arm()
    # ears
    for ex in (195, 505):
        C(ex, 215, 62, fill=FUR, outline=OUTL, width=6)
        C(ex, 222, 32, fill=PINK)
    # head
    C(350, 390, 212, fill=FUR, outline=OUTL, width=6)
    for (x, y, r) in [(220, 300, 20), (480, 300, 20), (175, 400, 16), (525, 400, 16), (250, 245, 14), (450, 245, 14), (205, 480, 13), (495, 480, 13)]:
        E(x - r, y - r * 0.8, x + r, y + r * 0.8, outline=SPOT, width=6)
    E(262, 415, 438, 545, fill=CREAM)
    # eyes
    for ex in (282, 418):
        if blink:
            d.arc([(ex - 38) * K, (365 - 25) * K, (ex + 38) * K, (365 + 25) * K], 20, 160, fill=OUTL, width=8 * K)
        else:
            E(ex - 40, 318, ex + 40, 418, fill=(255, 255, 255), outline=OUTL, width=5)
            E(ex - 30, 335, ex + 30, 412, fill=(110, 185, 200))
            E(ex - 18, 352, ex + 18, 405, fill=(35, 40, 55))
            C(ex + 9, 360, 10, fill=(255, 255, 255))
            C(ex - 10, 392, 5, fill=(255, 255, 255))
    # blush
    blush = Image.new("RGBA", L.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(blush)
    for bx in (215, 485):
        bd.ellipse([(bx - 38) * K, 440 * K, (bx + 38) * K, 480 * K], fill=(255, 140, 160, 110))
    L.alpha_composite(blush); d = ImageDraw.Draw(L)
    # nose + mouth
    d.polygon([(325 * K, 440 * K), (375 * K, 440 * K), (350 * K, 468 * K)], fill=(240, 120, 145), outline=OUTL)
    if mouth_open > 0.05:
        h = 20 + 38 * mouth_open
        E(320, 478, 380, 478 + h, fill=(150, 40, 60), outline=OUTL, width=5)
        E(330, 478 + h * 0.5, 370, 478 + h - 3, fill=(255, 130, 150))
    else:
        d.arc([300 * K, 455 * K, 352 * K, 500 * K], 10, 170, fill=OUTL, width=6 * K)
        d.arc([348 * K, 455 * K, 400 * K, 500 * K], 10, 170, fill=OUTL, width=6 * K)
    # whiskers dots
    for (x, y) in [(295, 470), (285, 488), (405, 470), (415, 488)]:
        C(x, y, 5, fill=SPOT)
    if arm_angle > 90: draw_arm()
    L = L.resize((int(LW * SC), int(LH * SC)), Image.LANCZOS)
    return L, hand

BX, BY = 370, 1050  # bars feet anchor
def place_bars(img, t, arm_angle=25, mouth=0.0, jump=0.0):
    beat = 60 / 112
    bounce = abs(math.sin(math.pi * t / beat)) * 12 + jump
    blink = (t % 3.3) < 0.12
    L, hand = bars_layer(t, arm_angle, blink, mouth, t * 2.2)
    px = int(BX - L.width / 2); py = int(BY - L.height - bounce)
    img.paste(L, (px, py), L)
    return (px + hand[0] * SC, py + hand[1] * SC)

# ---------------- props ----------------
def balloon(d, cx, cy, col, s=1.0, string_to=None):
    rx, ry = 115 * s, 140 * s
    if string_to is None: string_to = (cx + 10, cy + ry + 260 * s)
    pts = []
    for i in range(11):
        u = i / 10
        pts.append((cx + (string_to[0] - cx) * u + 14 * s * math.sin(u * 9), cy + ry + 15 * s + (string_to[1] - cy - ry - 15 * s) * u))
    d.line(pts, fill=(90, 90, 100), width=max(2, int(4 * s)))
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=col, outline=OUTL, width=max(3, int(6 * s)))
    d.polygon([(cx - 14 * s, cy + ry + 18 * s), (cx + 14 * s, cy + ry + 18 * s), (cx, cy + ry - 4 * s)], fill=col, outline=OUTL)
    d.ellipse([cx - rx * 0.55, cy - ry * 0.62, cx - rx * 0.2, cy - ry * 0.12], fill=tuple(min(255, c + 90) for c in col))

def obj(d, kind, cx, cy, s, col):
    r = 120 * s
    if s <= 0.02: return
    w = max(3, int(7 * s))
    if kind == "apple":
        d.line([(cx, cy - r * 0.8), (cx + r * 0.1, cy - r * 1.25)], fill=(110, 70, 40), width=int(14 * s) + 1)
        d.ellipse([cx - r, cy - r * 0.85, cx + r, cy + r], fill=col, outline=OUTL, width=w)
        d.ellipse([cx + r * 0.1, cy - r * 1.35, cx + r * 0.7, cy - r * 1.0], fill=(70, 180, 70), outline=OUTL, width=max(2, w - 3))
        d.ellipse([cx - r * 0.6, cy - r * 0.5, cx - r * 0.3, cy - r * 0.1], fill=(255, 150, 150))
    elif kind == "orange":
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col, outline=OUTL, width=w)
        rnd = random.Random(5)
        for _ in range(18):
            a, rr = rnd.uniform(0, 6.28), rnd.uniform(0, r * 0.8)
            x, y = cx + rr * math.cos(a), cy + rr * math.sin(a)
            d.ellipse([x - 4 * s, y - 4 * s, x + 4 * s, y + 4 * s], fill=(225, 115, 20))
        d.ellipse([cx - r * 0.15, cy - r * 1.25, cx + r * 0.45, cy - r * 0.9], fill=(70, 180, 70), outline=OUTL, width=max(2, w - 3))
    elif kind == "lemon":
        d.ellipse([cx - r * 1.25, cy - r * 0.15, cx - r * 0.95, cy + r * 0.15], fill=col, outline=OUTL, width=max(2, w - 3))
        d.ellipse([cx + r * 0.95, cy - r * 0.15, cx + r * 1.25, cy + r * 0.15], fill=col, outline=OUTL, width=max(2, w - 3))
        d.ellipse([cx - r * 1.1, cy - r * 0.8, cx + r * 1.1, cy + r * 0.8], fill=col, outline=OUTL, width=w)
        d.ellipse([cx - r * 0.6, cy - r * 0.5, cx - r * 0.1, cy - r * 0.2], fill=(255, 245, 170))
    elif kind == "frog":
        for ex in (-0.5, 0.5):
            d.ellipse([cx + ex * r - r * 0.35, cy - r * 1.05, cx + ex * r + r * 0.35, cy - r * 0.35], fill=col, outline=OUTL, width=w)
        d.ellipse([cx - r * 1.1, cy - r * 0.75, cx + r * 1.1, cy + r * 0.85], fill=col, outline=OUTL, width=w)
        for ex in (-0.5, 0.5):
            d.ellipse([cx + ex * r - r * 0.24, cy - r * 0.95, cx + ex * r + r * 0.24, cy - r * 0.47], fill=(255, 255, 255), outline=OUTL, width=max(2, w - 3))
            d.ellipse([cx + ex * r - r * 0.1, cy - r * 0.8, cx + ex * r + r * 0.1, cy - r * 0.55], fill=(30, 30, 40))
        d.arc([cx - r * 0.6, cy - r * 0.4, cx + r * 0.6, cy + r * 0.35], 20, 160, fill=OUTL, width=w)
        for ex in (-0.75, 0.75):
            d.ellipse([cx + ex * r - r * 0.18, cy - r * 0.15, cx + ex * r + r * 0.18, cy + r * 0.05], fill=(255, 150, 170))
    elif kind == "fish":
        d.polygon([(cx + r * 0.8, cy), (cx + r * 1.45, cy - r * 0.6), (cx + r * 1.45, cy + r * 0.6)], fill=col, outline=OUTL)
        d.ellipse([cx - r * 1.1, cy - r * 0.75, cx + r * 0.95, cy + r * 0.75], fill=col, outline=OUTL, width=w)
        d.polygon([(cx - r * 0.1, cy - r * 0.7), (cx + r * 0.4, cy - r * 1.1), (cx + r * 0.5, cy - r * 0.6)], fill=col, outline=OUTL)
        d.ellipse([cx - r * 0.75, cy - r * 0.35, cx - r * 0.35, cy + r * 0.05], fill=(255, 255, 255), outline=OUTL, width=max(2, w - 3))
        d.ellipse([cx - r * 0.65, cy - r * 0.22, cx - r * 0.47, cy - r * 0.02], fill=(30, 30, 40))
        d.arc([cx - r * 0.9, cy + r * 0.05, cx - r * 0.5, cy + r * 0.4], 20, 140, fill=OUTL, width=max(2, w - 2))
        for k in range(3):
            x = cx + r * (0.0 + 0.25 * k)
            d.arc([x - r * 0.2, cy - r * 0.35, x + r * 0.2, cy + r * 0.35], 300, 60, fill=tuple(max(0, c - 40) for c in col), width=max(2, w - 2))
    elif kind == "grapes":
        d.line([(cx, cy - r * 1.0), (cx + r * 0.1, cy - r * 1.35)], fill=(110, 70, 40), width=int(12 * s) + 1)
        d.ellipse([cx + r * 0.1, cy - r * 1.4, cx + r * 0.7, cy - r * 1.0], fill=(70, 180, 70), outline=OUTL, width=max(2, w - 3))
        rows = [(-0.9, 4), (-0.35, 3), (0.2, 2), (0.75, 1)]
        gr = r * 0.3
        for yy, n in rows:
            for i in range(n):
                x = cx + (i - (n - 1) / 2) * gr * 1.9
                y = cy + yy * r
                d.ellipse([x - gr, y - gr, x + gr, y + gr], fill=col, outline=OUTL, width=max(2, w - 3))
                d.ellipse([x - gr * 0.5, y - gr * 0.55, x - gr * 0.1, y - gr * 0.15], fill=(210, 160, 240))

def big_text(d, xy, txt, sz, fill, s=1.0):
    if s <= 0.02: return
    f = font(sz * s)
    d.text(xy, txt, font=f, fill=OUTL, stroke_width=max(2, int(sz * 0.14 * s)), stroke_fill=OUTL, anchor="mm")
    d.text(xy, txt, font=f, fill=fill, stroke_width=max(1, int(sz * 0.065 * s)), stroke_fill=(255, 255, 255), anchor="mm")

def star(d, x, y, r, col):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    d.polygon(pts, fill=col, outline=OUTL)

def sky(t):
    img = BG.copy()
    s = SUN.rotate(-t * 12, resample=Image.BICUBIC)
    img.paste(s, (60, 30), s)
    for (spd, y, c, off) in [(22, 120, CLOUD, 0), (14, 230, CLOUD2, 900), (30, 60, CLOUD2, 1500)]:
        x = int((off + t * spd) % (W + 400)) - 350
        img.paste(c, (x, y), c)
    return img

def rainbow_text(d, cx, cy, txt, sz, s=1.0):
    f = font(sz * s)
    widths = [d.textlength(ch, font=f) for ch in txt]
    x = cx - sum(widths) / 2
    cols = [c[2] for c in COLORS]
    j = 0
    for ch, w in zip(txt, widths):
        if ch != " ":
            d.text((x + w / 2, cy), ch, font=f, fill=cols[j % 6], stroke_width=max(2, int(12 * s)), stroke_fill=(255, 255, 255), anchor="mm")
            j += 1
        x += w

# ---------------- frames ----------------
BAL = (1060, 430); OBJ = (1530, 600)

def frame(t):
    img = sky(t); d = ImageDraw.Draw(img)
    if t < T_INTRO:
        rnd = random.Random(11)
        for i, (_, _, col, _) in enumerate(COLORS):
            x = 650 + i * 210 + rnd.randint(-30, 30)
            y = 1250 - (t * 260 + i * 60) % 1700
            balloon(d, x, y, col, 0.55)
        s = pop(t - 0.2, 0.8)
        rainbow_text(d, W / 2 + 250, 250, "Barsy & Friends", 130, s)
        s2 = pop(t - 1.8, 0.7)
        big_text(d, (W / 2 + 250, 470), "Let's Learn Colors!", 95, (255, 220, 60), s2)
        wave = 122 + 22 * math.sin(t * 10)
        place_bars(img, t, arm_angle=wave, mouth=0.8 if 1.8 < t < 2.8 else 0)
        return img
    t2 = t - T_INTRO
    if t2 < T_COLOR * len(COLORS):
        i = int(t2 // T_COLOR); ts = t2 - i * T_COLOR
        name, thing, col, kind = COLORS[i]
        # balloon
        if ts < 6.6:
            rise = ease(ts / 1.5)
            bx = BAL[0] + 25 * math.sin(ts * 2.2)
            by = BAL[1] + (1 - rise) * 900 + 10 * math.sin(ts * 3)
            balloon(d, bx, by, col, 1.0)
        else:
            k = (ts - 6.6) / 0.9
            if k < 1:
                rnd = random.Random(i)
                for j in range(26):
                    a = rnd.uniform(0, 2 * math.pi); sp = rnd.uniform(250, 600)
                    x = BAL[0] + math.cos(a) * sp * k
                    y = BAL[1] + math.sin(a) * sp * k + 500 * k * k
                    r = (1 - k) * rnd.uniform(14, 30)
                    if j % 2: star(d, x, y, r * 1.4, col)
                    else: d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=OUTL)
        # object
        so = pop(ts - 2.6, 0.7) * (1 - ease((ts - 7.3) / 0.5))
        oy = OBJ[1] + 10 * math.sin(ts * 4)
        obj(d, kind, OBJ[0], oy, so, col)
        if so > 0.3:
            big_text(d, (OBJ[0], 850), thing, 96, (255, 255, 255), so)
        # word
        sw = pop(ts - 1.5, 0.6) * (1 - ease((ts - 7.4) / 0.5))
        big_text(d, (W / 2 + 80, 120), name, 160, col, sw)
        wave = 122 + 22 * math.sin(ts * 10) if 1.5 < ts < 3.4 else 25
        mouth = 0.9 if 1.5 < ts < 2.4 or 2.8 < ts < 3.5 else 0.0
        place_bars(img, t, arm_angle=wave, mouth=mouth)
        return img
    te = t2 - T_COLOR * len(COLORS)
    # finale: Bars holds all balloons
    L_arm = 128 + 6 * math.sin(te * 3)
    # draw bars first to get hand, then balloons on top
    tmp = img.copy()
    hand = place_bars(tmp, t, arm_angle=L_arm, mouth=0.8 if te < 1.0 else 0.0, jump=0)
    lift = ease(te / 1.2)
    offs = [(-230, -470), (-80, -560), (80, -540), (230, -460), (-150, -340), (130, -330)]
    for k, (_, _, col, _) in enumerate(COLORS):
        ox, oy = offs[k]
        bx = hand[0] + 120 + ox + 15 * math.sin(te * 2 + k)
        by = hand[1] + oy * lift + 600 * (1 - lift)
        balloon(d, bx, by, col, 0.62, string_to=hand)
    hand = place_bars(img, t, arm_angle=L_arm, mouth=0.8 if te < 1.0 else 0.0)
    big_text(d, (1300, 260), "Great Job!", 140, (255, 220, 60), pop(te - 0.6, 0.7))
    big_text(d, (1300, 470), "Bye-bye!", 110, (255, 255, 255), pop(te - 2.2, 0.7))
    sp = pop(te - 3.4, 0.6)
    if sp > 0.05:
        f = font(70 * sp); txt = "SUBSCRIBE"
        bb = d.textbbox((1300, 680), txt, font=f, anchor="mm")
        d.rounded_rectangle([bb[0] - 40, bb[1] - 25, bb[2] + 40, bb[3] + 25], radius=int(40 * sp), fill=(230, 30, 40), outline=(255, 255, 255), width=8)
        d.text((1300, 680), txt, font=f, fill=(255, 255, 255), anchor="mm")
    for k in range(8):
        a = te * 1.5 + k * 0.785
        star(d, 1300 + 520 * math.cos(a), 470 + 300 * math.sin(a), 22 + 8 * math.sin(te * 5 + k), COLORS[k % 6][2])
    return img

# ---------------- music (original melody, synthesized) ----------------
def make_audio(path):
    sr = 44100; n = int(TOTAL * sr); out = np.zeros(n)
    bpm = 112; beat = 60 / bpm
    N = {"C4": 261.63, "D4": 293.66, "E4": 329.63, "F4": 349.23, "G4": 392.0, "A4": 440.0, "B4": 493.88, "C5": 523.25, "D5": 587.33, "E5": 659.25}
    mel = [("C4", 1), ("E4", 1), ("G4", 1), ("E4", 1), ("F4", 1), ("A4", 1), ("G4", 2),
           ("E4", 1), ("G4", 1), ("C5", 1), ("G4", 1), ("F4", 1), ("E4", 1), ("D4", 2),
           ("C4", 1), ("E4", 1), ("G4", 1), ("E4", 1), ("F4", 1), ("A4", 1), ("G4", 1), ("E4", 1),
           ("D4", 1), ("F4", 1), ("E4", 1), ("D4", 1), ("C4", 4)]
    roots = [130.81, 174.61, 130.81, 98.0, 130.81, 174.61, 98.0, 130.81]  # C F C G C F G C (bars of 4)
    def add(start, f, dur, amp, kind="toy"):
        i0 = int(start * sr)
        if i0 >= n: return
        L = min(int(dur * sr), n - i0); tt = np.arange(L) / sr
        if kind == "toy":
            w = np.sin(2 * np.pi * f * tt) + 0.45 * np.sin(4 * np.pi * f * tt) + 0.2 * np.sin(6 * np.pi * f * tt) + 0.15 * np.sin(2 * np.pi * f * 4.2 * tt) * np.exp(-tt * 20)
            env = np.minimum(1, tt / 0.005) * np.exp(-tt * 3.2)
        elif kind == "bass":
            w = np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt)
            env = np.minimum(1, tt / 0.01) * np.exp(-tt * 4)
        else:  # bell
            w = np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(2 * np.pi * f * 2.76 * tt) + 0.3 * np.sin(2 * np.pi * f * 5.4 * tt)
            env = np.exp(-tt * 2.5)
        out[i0:i0 + L] += amp * w * env
    loop_beats = sum(d for _, d in mel)
    t0 = 0.0
    while t0 < TOTAL:
        tb = t0
        for note, dl in mel:
            add(tb, N[note], dl * beat * 1.1, 0.22)
            tb += dl * beat
        for b in range(loop_beats):
            add(t0 + b * beat, roots[(b // 4) % 8], beat * 0.9, 0.35, "bass")
            add(t0 + b * beat + beat / 2, roots[(b // 4) % 8] * 2, beat * 0.4, 0.12, "bass")
        t0 += loop_beats * beat
    # shaker + soft kick
    b = 0
    while b * beat / 2 < TOTAL:
        i0 = int(b * beat / 2 * sr); L = min(int(0.06 * sr), n - i0)
        if L > 0:
            nz = np.diff(np.random.randn(L + 1)); out[i0:i0 + L] += 0.05 * nz * np.exp(-np.arange(L) / sr * 70)
        if b % 2 == 0:
            L = min(int(0.25 * sr), n - i0)
            if L > 0:
                tt = np.arange(L) / sr; f = 110 * np.exp(-tt * 20) + 45
                out[i0:i0 + L] += 0.45 * np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-tt * 12)
        b += 1
    # chimes at each color reveal + pops
    for i in range(len(COLORS)):
        st = T_INTRO + i * T_COLOR
        for k, f in enumerate([1046.5, 1318.5, 1568.0]):
            add(st + 1.5 + k * 0.08, f, 1.5, 0.12, "bell")
        i0 = int((st + 6.6) * sr); L = int(0.12 * sr)
        tt = np.arange(L) / sr
        out[i0:i0 + L] += 0.6 * np.random.randn(L) * np.exp(-tt * 45)
        out[i0:i0 + L] += 0.4 * np.sin(2 * np.pi * (600 - 3000 * tt) * tt) * np.exp(-tt * 30)
    fin = T_INTRO + T_COLOR * len(COLORS)
    for k, f in enumerate([523.25, 659.25, 783.99, 1046.5]):
        add(fin + 0.6 + k * 0.12, f, 2.0, 0.14, "bell")
    t = np.arange(n) / sr
    out *= np.clip((TOTAL - t) / 1.5, 0, 1) * np.clip(t / 0.3, 0, 1)
    out = out / np.max(np.abs(out)) * 0.85
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((out * 32767).astype(np.int16).tobytes())

def thumbnail(path):
    img = sky(1.0); d = ImageDraw.Draw(img)
    hand = place_bars(Image.new("RGB", (W, H)), 1.0, arm_angle=128, mouth=0.8)
    offs = [(-230, -470), (-80, -560), (80, -540), (230, -460), (-150, -340), (130, -330)]
    for k, (_, _, col, _) in enumerate(COLORS):
        balloon(d, hand[0] + 120 + offs[k][0], hand[1] + offs[k][1], col, 0.62, string_to=hand)
    place_bars(img, 1.0, arm_angle=128, mouth=0.8)
    rainbow_text(d, 1330, 330, "LEARN", 200)
    rainbow_text(d, 1330, 600, "COLORS!", 200)
    img.resize((1280, 720), Image.LANCZOS).save(path, quality=92)

if __name__ == "__main__":
    wav = f"{OUT}/kids_music.wav"; make_audio(wav)
    mp4 = f"{OUT}/learn_colors_barsy.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", mp4], stdin=subprocess.PIPE)
    for i in range(int(TOTAL * FPS)):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    thumbnail(f"{OUT}/thumbnail.jpg")
    print("done", mp4, TOTAL)
