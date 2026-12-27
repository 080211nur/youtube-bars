"""barsy_lib — reusable toolkit for "Barsy & Friends" kids videos.

Pure Python: Pillow + numpy + ffmpeg. Everything is drawn and synthesized in code,
so there are no copyright problems with characters, music or sound effects.
See SKILL.md for the workflow; see examples/ for complete scripts.
"""
import math, random, subprocess, wave, os
from functools import lru_cache
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
VOICE_DIR = os.path.join(os.path.dirname(HERE), "assets", "voices")
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"          # fallback: has Cyrillic
KID_FONT = os.path.join(os.path.dirname(HERE), "assets", "fonts", "Baloo2-ExtraBold.woff")   # rounded kids font (Latin only, SIL OFL)
ALT_KID_FONT = os.path.join(os.path.dirname(HERE), "assets", "fonts", "Fredoka-Bold.woff")

@lru_cache(maxsize=1024)
def _font(path, sz): return ImageFont.truetype(path, max(8, int(sz)))

def font(sz, text=None):
    """Baloo 2 for English text (what the channel uses); DejaVu when the text has Cyrillic etc."""
    if text is not None and any(ord(c) > 0x24F and not (0x2000 <= ord(c) <= 0x206F) for c in text):
        return _font(FONT, sz)
    return _font(KID_FONT if os.path.exists(KID_FONT) else FONT, sz)

# ---- palette ----
OUTL = (70, 62, 90); FUR = (238, 238, 243); CREAM = (252, 247, 236); SPOT = (95, 95, 112); PINK = (255, 160, 180)
RAINBOW = [(232, 52, 52), (250, 140, 30), (250, 200, 30), (60, 185, 80), (45, 110, 230), (150, 75, 200)]
LW, LH, K = 700, 900, 2          # character local canvas (700x900) drawn at 2x supersampling

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(t): t = clamp(t); return t * t * (3 - 2 * t)


# ======================= animation helpers =======================

def pop(t, dur=0.6):
    t = t / dur
    if t <= 0: return 0.0
    if t >= 1: return 1.0
    return 1 - math.exp(-5 * t) * math.cos(9 * t)


# ======================= props =======================

def sugar_cube(d, x, y, s, ang=0.0):
    pts = []
    for k in range(4):
        a = ang + math.pi / 4 + k * math.pi / 2
        pts.append((x + s * 0.72 * math.cos(a), y + s * 0.72 * math.sin(a)))
    d.polygon(pts, fill=(255, 255, 255))
    d.line(pts + pts[:1], fill=(95, 90, 125), width=max(2, int(s / 11)), joint="curve")
    d.line([pts[0], pts[1]], fill=(200, 205, 225), width=max(1, int(s / 8)))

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

def pine(d, x, base, h, snow=True):
    d.rectangle([x - h * 0.06, base - h * 0.15, x + h * 0.06, base], fill=(110, 80, 60))
    for k in range(4):
        w_ = h * (0.42 - k * 0.08); top = base - h * (0.25 + k * 0.2) - h * 0.25; bot = base - h * (0.12 + k * 0.2)
        d.polygon([(x - w_, bot), (x, top), (x + w_, bot)], fill=(40, 105, 80), outline=(30, 80, 60))
        if snow:
            d.polygon([(x - w_ * 0.55, top + (bot - top) * 0.55), (x, top), (x + w_ * 0.55, top + (bot - top) * 0.55),
                       (x + w_ * 0.2, top + (bot - top) * 0.45), (x, top + (bot - top) * 0.6), (x - w_ * 0.25, top + (bot - top) * 0.47)], fill=(250, 252, 255))

def star_char(d, x, y, r, rot=0.0):
    pts = [(x + (r if i % 2 == 0 else r * 0.47) * math.cos(-math.pi / 2 + rot + i * math.pi / 5), y + (r if i % 2 == 0 else r * 0.47) * math.sin(-math.pi / 2 + rot + i * math.pi / 5)) for i in range(10)]
    d.polygon(pts, fill=(255, 215, 60)); d.line(pts + pts[:1], fill=OUTL, width=max(2, int(r / 18)))
    e = r * 0.2
    for sx in (-1, 1): d.ellipse([x + sx * e - r * 0.08, y - r * 0.15, x + sx * e + r * 0.08, y + r * 0.03], fill=OUTL)
    d.arc([x - r * 0.2, y - r * 0.02, x + r * 0.2, y + r * 0.25], 20, 160, fill=OUTL, width=max(2, int(r / 20)))


# ======================= characters =======================

def character(kind, arm=25, arm_l=-28, blink=False, eyes="normal", look=(0, 0), mouth=0.0, laugh=False,
              brows=0, puff=False, sugar_mouth=False, hold_sugar=False, hide_sugar=False, left_front=False):
    L = Image.new("RGBA", (LW * K, LH * K), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    papa = kind == "papa"
    def E(x0, y0, x1, y1, **kw):
        if "width" in kw: kw["width"] = int(kw["width"] * K)
        d.ellipse([x0 * K, y0 * K, x1 * K, y1 * K], **kw)
    def C(x, y, r, **kw): E(x - r, y - r, x + r, y + r, **kw)
    def capsule(p, q, w, col):
        d.line([p[0] * K, p[1] * K, q[0] * K, q[1] * K], fill=OUTL, width=int((w + 12) * K))
        for (x, y) in (p, q): C(x, y, (w + 12) / 2, fill=OUTL)
        d.line([p[0] * K, p[1] * K, q[0] * K, q[1] * K], fill=col, width=int(w * K))
        for (x, y) in (p, q): C(x, y, w / 2, fill=col)
    sleeve = (120, 170, 230) if papa else FUR
    # tail
    for i in range(22):
        s = i / 21
        x = 455 + 170 * s; y = 780 - 260 * s * s
        C(x, y, 40, fill=OUTL)
    for i in range(22):
        s = i / 21
        x = 455 + 170 * s; y = 780 - 260 * s * s
        C(x, y, 34, fill=SPOT if i % 5 == 4 else FUR)
    if hide_sugar:
        dd = ImageDraw.Draw(L)
        sugar_cube(dd, 500 * K, 735 * K, 46 * K, 0.3)
    # left arm
    def draw_left():
        sh = (245, 625); a = math.radians(arm_l)
        hl = (sh[0] + 130 * math.sin(a), sh[1] + 130 * math.cos(a))
        capsule(sh, hl, 62, sleeve); C(hl[0], hl[1], 36, fill=FUR, outline=OUTL, width=6)
    if not left_front: draw_left()
    # body
    if papa:
        E(205, 555, 495, 875, fill=(120, 170, 230), outline=OUTL, width=6)
        d.polygon([(300 * K, 575 * K), (350 * K, 640 * K), (400 * K, 575 * K)], fill=(255, 255, 255), outline=OUTL, width=4 * K)
        for yb in (680, 740, 800):
            C(350, yb, 9, fill=(255, 255, 255), outline=OUTL, width=3)
        d.polygon([(305 * K, 590 * K), (350 * K, 612 * K), (305 * K, 634 * K)], fill=(232, 52, 52), outline=OUTL, width=3 * K)
        d.polygon([(395 * K, 590 * K), (350 * K, 612 * K), (395 * K, 634 * K)], fill=(232, 52, 52), outline=OUTL, width=3 * K)
        C(350, 612, 11, fill=(200, 40, 40), outline=OUTL, width=3)
    else:
        E(215, 560, 485, 870, fill=FUR, outline=OUTL, width=6)
        E(272, 640, 428, 855, fill=CREAM)
        for (x, y) in [(240, 640), (455, 690), (250, 760), (450, 790)]:
            E(x - 18, y - 14, x + 18, y + 14, outline=SPOT, width=6)
    E(225, 815, 335, 890, fill=FUR, outline=OUTL, width=6)
    E(365, 815, 475, 890, fill=FUR, outline=OUTL, width=6)
    for fx in (250, 280, 310, 390, 420, 450): C(fx, 868, 7, fill=PINK)
    if left_front: draw_left()
    # right arm
    hand = None
    def draw_arm():
        nonlocal hand
        sh = (455, 625); a = math.radians(arm)
        hand = (sh[0] + 140 * math.sin(a), sh[1] + 140 * math.cos(a))
        capsule(sh, hand, 62, sleeve)
        C(hand[0], hand[1], 40, fill=FUR, outline=OUTL, width=6)
        if hold_sugar:
            sugar_cube(d, hand[0] * K, (hand[1] - 55) * K, 50 * K, 0.2)
    if arm is not None and arm <= 90: draw_arm()
    # ears + head
    for ex in (195, 505):
        C(ex, 215, 62, fill=FUR, outline=OUTL, width=6); C(ex, 222, 32, fill=PINK)
    C(350, 390, 212, fill=FUR, outline=OUTL, width=6)
    for (x, y, r) in [(220, 300, 20), (480, 300, 20), (175, 400, 16), (525, 400, 16), (250, 245, 14), (450, 245, 14), (205, 480, 13), (495, 480, 13), (350, 215, 16)]:
        E(x - r, y - r * 0.8, x + r, y + r * 0.8, outline=SPOT, width=6)
    if puff:
        E(228, 425, 472, 560, fill=CREAM)
        E(222, 470, 300, 540, fill=(255, 180, 195)); E(400, 470, 478, 540, fill=(255, 180, 195))
    else:
        E(262, 415, 438, 545, fill=CREAM)
    # eyes
    lx, ly = look
    for ex in (282, 418):
        if laugh or eyes == "laugh":
            d.arc([(ex - 38) * K, (355) * K, (ex + 38) * K, (410) * K], 200, 340, fill=OUTL, width=9 * K)
        elif blink:
            d.arc([(ex - 38) * K, 340 * K, (ex + 38) * K, 390 * K], 20, 160, fill=OUTL, width=8 * K)
        else:
            E(ex - 40, 318, ex + 40, 418, fill=(255, 255, 255), outline=OUTL, width=5)
            E(ex - 30 + lx, 335 + ly, ex + 30 + lx, 412 + ly, fill=(110, 185, 200) if not papa else (120, 160, 110))
            E(ex - 18 + lx, 352 + ly, ex + 18 + lx, 405 + ly, fill=(35, 40, 55))
            C(ex + 9 + lx, 360 + ly, 10, fill=(255, 255, 255)); C(ex - 10 + lx, 392 + ly, 5, fill=(255, 255, 255))
            if eyes == "half":
                d.pieslice([(ex - 42) * K, 316 * K, (ex + 42) * K, 420 * K], 180, 360, fill=FUR)
                d.line([(ex - 42) * K, 368 * K, (ex + 42) * K, 368 * K], fill=OUTL, width=6 * K)
    if brows or papa:
        lift = 22 if brows else 0
        for ex, sgn in ((282, 1), (418, -1)):
            d.arc([(ex - 40) * K, (290 - lift) * K, (ex + 40) * K, (330 - lift) * K], 200, 340, fill=(80, 80, 95), width=10 * K)
    # blush
    bl = Image.new("RGBA", L.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(bl)
    for bx in (215, 485):
        bd.ellipse([(bx - 38) * K, 440 * K, (bx + 38) * K, 480 * K], fill=(255, 140, 160, 110))
    L.alpha_composite(bl); d = ImageDraw.Draw(L)
    # nose
    d.polygon([(325 * K, 440 * K), (375 * K, 440 * K), (350 * K, 468 * K)], fill=(240, 120, 145), outline=OUTL)
    # mouth
    if laugh:
        d.chord([300 * K, 455 * K, 400 * K, 560 * K], 0, 180, fill=(150, 40, 60), outline=OUTL, width=5 * K)
        E(322, 515, 378, 552, fill=(255, 130, 150))
        if sugar_mouth:
            for k, (sx, sy) in enumerate([(330, 492), (365, 498)]):
                sugar_cube(d, sx * K, sy * K, 26 * K, 0.3 * k)
    elif mouth > 0.08:
        h = 14 + 44 * mouth
        E(322, 474, 378, 474 + h, fill=(150, 40, 60), outline=OUTL, width=5)
        E(332, 474 + h * 0.5, 368, 474 + h - 3, fill=(255, 130, 150))
    elif puff:
        E(335, 478, 365, 492, fill=(150, 40, 60), outline=OUTL, width=4)
    else:
        d.arc([300 * K, 455 * K, 352 * K, 500 * K], 10, 170, fill=OUTL, width=6 * K)
        d.arc([348 * K, 455 * K, 400 * K, 500 * K], 10, 170, fill=OUTL, width=6 * K)
    if papa:  # mustache
        for sx in (-1, 1):
            E(350 + sx * 30 - 34, 458, 350 + sx * 30 + 34, 482, fill=(115, 110, 128), outline=OUTL, width=3)
    for (x, y) in [(295, 470), (285, 488), (405, 470), (415, 488)]:
        C(x, y, 5, fill=SPOT)
    if arm is not None and arm > 90: draw_arm()
    return L, hand

HAT = {"kid": ((232, 52, 52), (255, 255, 255)), "papa": ((60, 160, 90), (255, 230, 120))}

def winterize(L, kind):
    K = K; d = ImageDraw.Draw(L); c1, c2 = HAT[kind]
    def R(*a): return [v * K for v in a]
    # scarf
    d.rounded_rectangle(R(225, 566, 475, 626), radius=26 * K, fill=c1, outline=OUTL, width=5 * K)
    for x in range(250, 470, 40): d.line(R(x, 570, x - 12, 622), fill=c2, width=8 * K)
    d.rounded_rectangle(R(395, 600, 450, 735), radius=16 * K, fill=c1, outline=OUTL, width=5 * K)
    for y in range(640, 730, 30): d.line(R(398, y, 447, y), fill=c2, width=8 * K)
    # knit hat
    d.pieslice(R(150, 165, 550, 470), 180, 360, fill=c1, outline=OUTL, width=5 * K)
    for k in range(1, 4):
        d.arc(R(150 + k * 30, 165 + k * 22, 550 - k * 30, 470 - k * 10), 200, 340, fill=c2, width=7 * K)
    d.rounded_rectangle(R(140, 290, 560, 345), radius=24 * K, fill=c2, outline=OUTL, width=5 * K)
    for x in range(160, 545, 22): d.line(R(x, 296, x, 339), fill=c1, width=4 * K)
    d.ellipse(R(310, 125, 390, 205), fill=(255, 255, 255), outline=OUTL, width=5 * K)
    return L

def antlers(L):
    K = K; d = ImageDraw.Draw(L)
    for s in (-1, 1):
        bx = 350 + s * 110
        pts = [(bx, 200), (bx + s * 60, 110), (bx + s * 90, 40)]
        d.line([(x * K, y * K) for x, y in pts], fill=OUTL, width=30 * K); d.line([(x * K, y * K) for x, y in pts], fill=(160, 110, 70), width=20 * K)
        for (tx, ty, ex, ey) in [(bx + s * 40, 140, bx + s * 0, 80), (bx + s * 70, 80, bx + s * 130, 60)]:
            d.line([(tx * K, ty * K), (ex * K, ey * K)], fill=OUTL, width=26 * K); d.line([(tx * K, ty * K), (ex * K, ey * K)], fill=(160, 110, 70), width=16 * K)
    return L

def frog_img(scale, rot=0.0):
    L = Image.new("RGBA", (int(330 * scale) + 4, int(330 * scale) + 4), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx, cy = L.width / 2, L.height / 2 + 20 * scale
    obj(d, "frog", cx, cy, scale, (60, 185, 80))
    r = 120 * scale  # little blue scarf
    d.rounded_rectangle([cx - r * 0.9, cy + r * 0.55, cx + r * 0.9, cy + r * 0.85], radius=int(r * 0.15), fill=(45, 110, 230), outline=OUTL, width=max(2, int(4 * scale)))
    if SOFT3D: L = soft3d(L)
    return L.rotate(rot, resample=Image.BICUBIC) if abs(rot) > 0.5 else L


# ======================= text & effects =======================

def big_text(d, xy, txt, sz, fill, s=1.0):
    if s <= 0.02: return
    f = font(sz * s, txt)
    d.text(xy, txt, font=f, fill=OUTL, stroke_width=max(2, int(sz * 0.14 * s)), stroke_fill=OUTL, anchor="mm")
    d.text(xy, txt, font=f, fill=fill, stroke_width=max(1, int(sz * 0.065 * s)), stroke_fill=(255, 255, 255), anchor="mm")

def rainbow_text(d, cx, cy, txt, sz, s=1.0):
    if s <= 0.02: return
    f = font(sz * s, txt)
    widths = [d.textlength(ch, font=f) for ch in txt]
    x = cx - sum(widths) / 2; j = 0
    for ch, w in zip(txt, widths):
        if ch != " ":
            d.text((x + w / 2, cy), ch, font=f, fill=RAINBOW[j % 6], stroke_width=max(2, int(sz * 0.09 * s)), stroke_fill=(255, 255, 255), anchor="mm")
            j += 1
        x += w

def star(d, x, y, r, col):
    pts = [(x + (r if i % 2 == 0 else r * 0.45) * math.cos(-math.pi / 2 + i * math.pi / 5),
            y + (r if i % 2 == 0 else r * 0.45) * math.sin(-math.pi / 2 + i * math.pi / 5)) for i in range(10)]
    d.polygon(pts, fill=col, outline=OUTL)

def heart(d, x, y, r, col):
    d.ellipse([x - r, y - r * 0.7, x, y + r * 0.3], fill=col); d.ellipse([x, y - r * 0.7, x + r, y + r * 0.3], fill=col)
    d.polygon([(x - r * 0.97, y - 0.1 * r), (x + r * 0.97, y - 0.1 * r), (x, y + r)], fill=col)

def bubble(d, x, y, text, col, s):
    if s <= 0.03: return
    f = font(84 * s, text); bb = d.textbbox((x, y), text, font=f, anchor="mm")
    rx = (bb[2] - bb[0]) / 2 + 46 * s; ry = (bb[3] - bb[1]) / 2 + 38 * s
    pts = [(x + rx * (1 if i % 2 == 0 else 1.14) * math.cos(i * math.pi / 12), y + ry * (1 if i % 2 == 0 else 1.14) * math.sin(i * math.pi / 12)) for i in range(24)]
    d.polygon(pts, fill=(255, 255, 255)); d.line(pts + pts[:1], fill=OUTL, width=6)
    d.text((x, y), text, font=f, fill=col, anchor="mm")


# ======================= synthesized kid voice =======================

SR = 44100

VOW = {"a": (1000, 1450, 3300), "e": (620, 2400, 3400), "i": (420, 2900, 3800), "o": (650, 1100, 3200), "u": (430, 1150, 3200), "l": (380, 1250, 3000)}

def kid_voice(path_vowels, f0_curve, dur, amp=0.3, seed=0):
    """path_vowels: list of (time_frac, vowel); f0_curve: list of (time_frac, hz)"""
    n = int(dur * SR); tt = np.arange(n) / SR; fr = tt / dur
    rnd = np.random.RandomState(seed)
    f0 = np.interp(fr, [p for p, _ in f0_curve], [h for _, h in f0_curve])
    f0 = f0 * (1 + 0.012 * np.sin(2 * np.pi * 5.8 * tt) + 0.004 * np.convolve(rnd.randn(n), np.ones(400) / 400, mode="same"))
    F = [np.interp(fr, [p for p, _ in path_vowels], [VOW[v][k] for _, v in path_vowels]) for k in range(3)]
    BW = [110, 160, 250]
    phase = 2 * np.pi * np.cumsum(f0) / SR
    out = np.zeros(n)
    for h in range(1, 16):
        fh = f0 * h
        g = sum(1.0 / (1 + ((fh - F[k]) / BW[k]) ** 2) * [1, 0.7, 0.3][k] for k in range(3))
        out += g * (h ** -0.9) * np.sin(h * phase) * (fh < 7000)
    env = np.minimum(1, tt / 0.03) * np.minimum(1, (dur - tt) / 0.08)
    return amp * out * env / (np.max(np.abs(out)) + 1e-9)

def word_yay(): return kid_voice([(0, "i"), (0.25, "e"), (0.75, "e"), (1, "i")], [(0, 480), (0.4, 640), (1, 520)], 0.55, 0.45, 1)

def word_wee(): return kid_voice([(0, "u"), (0.2, "i"), (1, "i")], [(0, 450), (0.6, 780), (1, 700)], 0.7, 0.45, 2)

def word_hey():
    v = kid_voice([(0, "e"), (0.7, "e"), (1, "i")], [(0, 560), (1, 500)], 0.35, 0.5, 3)
    h = np.random.RandomState(4).randn(int(0.06 * SR)) * 0.12 * np.linspace(1, 0.3, int(0.06 * SR))
    return np.concatenate([h, v])

def word_wow(): return kid_voice([(0, "u"), (0.3, "a"), (0.8, "o"), (1, "u")], [(0, 420), (0.5, 560), (1, 440)], 0.6, 0.4, 5)

def la(f, dur, seed):
    return kid_voice([(0, "l"), (0.12, "a"), (1, "a")], [(0, f * 0.97), (0.1, f), (1, f)], dur, 0.2, seed)


# ======================= placing characters =======================
def char_layer(kind, s, mirror=False, tilt=0.0, winter=False, antler=False, **kw):
    """Render 'kid' (Barsy) or 'papa' at scale s (1.0 = 700x900 px). kw go to character():
    arm / arm_l (degrees; >90 raises), mouth 0..1, laugh, blink, eyes='normal'|'half', look=(dx,dy),
    brows, puff (stuffed cheeks), left_front (both arms in front, for clapping: arm=-62, arm_l=62),
    hold_sugar, hide_sugar, sugar_mouth."""
    L, _ = character(kind, **kw)
    if winter: L = winterize(L, kind)
    if antler: L = antlers(L)
    sz = (max(2, int(LW * s)), max(2, int(LH * s)))
    L = L.resize(sz, Image.LANCZOS)
    if SOFT3D: L = soft3d(L)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)   # mirror Barsy so his tail points away from Papa
    if abs(tilt) > 0.1: L = L.rotate(tilt, resample=Image.BICUBIC, center=(sz[0] / 2, sz[1] * 0.97))
    return L

def put(img, kind, s, x, y, **kw):
    """Paste a character with its FEET at (x, y)."""
    L = char_layer(kind, s, **kw)
    img.paste(L, (int(x - L.width / 2), int(y - L.height)), L)
    return L

def head_y(s, feet_y):
    """Screen y of the head centre for a character of scale s standing at feet_y."""
    return feet_y - (LH - 390) * s

def paste_center(img, L, x, y): img.paste(L, (int(x - L.width / 2), int(y - L.height / 2)), L)

def gradient(w, h, top, bottom):
    y = np.linspace(0, 1, h)[:, None, None]
    return Image.fromarray(((np.array(top) * (1 - y) + np.array(bottom) * y) * np.ones((1, w, 1))).astype(np.uint8))

def rays(w, h, c0, c1, n=22, cx=None, cy=None):
    cx = w / 2 if cx is None else cx; cy = h / 2 if cy is None else cy
    img = Image.new("RGB", (w, h), c0); d = ImageDraw.Draw(img); R = 2 * max(w, h)
    for i in range(n):
        a0 = i * 2 * math.pi / n; a1 = a0 + math.pi / n
        d.polygon([(cx, cy), (cx + R * math.cos(a0), cy + R * math.sin(a0)), (cx + R * math.cos(a1), cy + R * math.sin(a1))], fill=c1)
    return img

def zoom(img, z, cx=None, cy=None):
    """Punch-in camera: crop around (cx,cy) by factor z and scale back up."""
    if z <= 1.001: return img
    W, H = img.size; cx = W / 2 if cx is None else cx; cy = H / 2 if cy is None else cy
    nw, nh = W / z, H / z; x0 = clamp(cx - nw / 2, 0, W - nw); y0 = clamp(cy - nh / 2, 0, H - nh)
    return img.crop((int(x0), int(y0), int(x0 + nw), int(y0 + nh))).resize((W, H), Image.BILINEAR)

def flash(img, k): return img if k <= 0 else Image.blend(img, Image.new("RGB", img.size, (255, 255, 255)), clamp(k))

def subscribe_button(d, x, y, s=1.0):
    if s <= 0.05: return
    f = font(70 * s); txt = "SUBSCRIBE"
    bb = d.textbbox((x, y), txt, font=f, anchor="mm")
    d.rounded_rectangle([bb[0] - 40, bb[1] - 26, bb[2] + 40, bb[3] + 26], radius=int(40 * s), fill=(230, 30, 40), outline=(255, 255, 255), width=8)
    d.text((x, y), txt, font=f, fill=(255, 255, 255), anchor="mm")

def karaoke_line(d, W, y, tokens, note_starts, t, hi=(232, 52, 52), size=66, max_w=None):
    """tokens: one per sung note; a token starting with '~' continues the previous word ('hap','~py').
    note_starts: start time of each token's note. Highlights sung words and bounces a star."""
    words = []
    for k, tk in enumerate(tokens):
        if tk.startswith("~") and words: words[-1][0] += tk[1:]; words[-1][1].append(k)
        else: words.append([tk, [k]])
    idx = sum(1 for s_ in note_starts if s_ <= t) - 1
    max_w = max_w or W - 160; fs = size
    while True:
        f = font(fs); widths = [d.textlength(w_[0] + " ", font=f) for w_ in words]
        if sum(widths) < max_w or fs <= 34: break
        fs -= 2
    tw = sum(widths); x = W / 2 - tw / 2
    d.rounded_rectangle([x - 50, y - 50, x + tw + 30, y + 50], radius=50, fill=(255, 255, 255), outline=OUTL, width=6)
    for (wt, ks), ww in zip(words, widths):
        d.text((x, y), wt, font=f, fill=hi if max(ks) <= idx else OUTL, anchor="lm")
        if idx in ks and idx >= 0:
            star(d, x + d.textlength(wt, font=f) / 2, y - 70 - 16 * abs(math.sin((t - note_starts[idx]) * 6)), 18, (255, 200, 40))
        x += ww


# ======================= recorded voices (ElevenLabs, already paid for) =======================
# (file, start_s, end_s). kid = "Teddy Twinkle" cartoon boy, papa = "Henry" young dad.
VOICE_CLIPS = {
    "yes_papa":       ("kid", 0.00, 0.95),
    "no_papa":        ("kid", 1.20, 2.06),
    "no_papa_2":      ("kid", 2.41, 3.20),
    "ha_ha_ha":       ("kid", 3.47, 4.60),
    "your_turn":      ("yourturn", 0.0, 0.93),
    "barsy_barsy":    ("papa", 0.00, 0.92),
    "eating_sugar":   ("papa", 1.04, 1.86),
    "telling_lies":   ("papa", 2.13, 3.33),
    "open_your_mouth":("papa", 3.38, 4.25),
}
VOICE_GAIN = {"kid": 3.3, "yourturn": 3.0, "papa": 1.6}   # kid takes are quieter; these gains balance them

def load_clip(name):
    f, a, b = VOICE_CLIPS[name]
    with wave.open(os.path.join(VOICE_DIR, f + ".wav")) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64) / 32768
    return x[int(a * SR):int(b * SR)] * VOICE_GAIN[f]


# ======================= audio mixer =======================
class Mixer:
    """Tiny synth + mixer. Build the soundtrack in seconds, then .save(path).
    mouth envelopes (per video frame) are collected for lip-sync: mix.mouth['kid'][frame]."""
    def __init__(self, total, fps=30):
        self.total = total; self.fps = fps; self.n = int(total * SR) + SR; self.out = np.zeros(self.n)
        self.mouth = {}
    def _seg(self, st, dur):
        if st < 0:                                    # negative start (hook lead-in): keep only the part after 0 s
            off = int(-st * SR); L = max(0, min(int(dur * SR) - off, self.n)); return 0, L, (np.arange(L) + off) / SR
        i0 = int(st * SR); L = max(0, min(int(dur * SR), self.n - i0)); return i0, L, np.arange(L) / SR
    def add(self, st, sig, gain=1.0, mouth=None):
        if st < 0:                                   # sounds that start before 0 s (hook lead-ins): keep only the audible tail
            cut = int(-st * SR)
            if cut >= len(sig): return
            sig = sig[cut:]; st = 0.0
        i0 = int(st * SR); L = min(len(sig), self.n - i0)
        if L <= 0: return
        s = sig[:L] * gain; fd = min(L // 2, int(0.01 * SR))
        if fd > 0: s[:fd] *= np.linspace(0, 1, fd); s[-fd:] *= np.linspace(1, 0, fd)
        self.out[i0:i0 + L] += s
        if mouth:
            env = self.mouth.setdefault(mouth, np.zeros(int(self.total * self.fps) + 10)); hop = SR // self.fps
            for fi in range(L // hop):
                idx = int(st * self.fps) + fi
                if idx < len(env): env[idx] = max(env[idx], np.sqrt(np.mean(s[fi * hop:(fi + 1) * hop] ** 2)))
    def tone(self, st, f, dur, amp, kind="toy"):
        """kind: toy (toy piano), glock, bell, pluck, bass, flute, pad"""
        i0, L, tt = self._seg(st, dur)
        if L <= 0: return
        if kind == "toy": w = np.sin(2*np.pi*f*tt) + 0.45*np.sin(4*np.pi*f*tt) + 0.15*np.sin(6*np.pi*f*tt); e = np.minimum(1, tt/0.005) * np.exp(-tt*2.8)
        elif kind == "glock": w = np.sin(2*np.pi*f*tt) + 0.35*np.sin(2*np.pi*f*2.76*tt); e = np.exp(-tt*3.5)
        elif kind == "bell": w = np.sin(2*np.pi*f*tt) + 0.5*np.sin(2*np.pi*f*2.76*tt) + 0.25*np.sin(2*np.pi*f*5.4*tt); e = np.exp(-tt*2.5)
        elif kind == "pluck": w = np.sign(np.sin(2*np.pi*f*tt))*0.3 + np.sin(2*np.pi*f*tt); e = np.minimum(1, tt/0.004) * np.exp(-tt*9)
        elif kind == "bass": w = np.sin(2*np.pi*f*tt) + 0.3*np.sin(4*np.pi*f*tt); e = np.minimum(1, tt/0.01) * np.exp(-tt*3.5)
        elif kind == "flute":
            ph = 2*np.pi*np.cumsum(f*(1 + 0.006*np.sin(2*np.pi*5.5*tt)))/SR; w = np.sin(ph) + 0.25*np.sin(2*ph)
            e = np.minimum(1, tt/0.08) * np.minimum(1, (dur-tt)/0.12)
        else:  # pad
            w = sum(np.sin(2*np.pi*f*dt*tt) for dt in (0.997, 1.0, 1.003)) / 3; e = np.minimum(1, tt/0.6) * np.minimum(1, (dur-tt)/0.6)
        self.out[i0:i0+L] += amp * w * e
    def kick(self, st, amp=0.6):
        i0, L, tt = self._seg(st, 0.28); self.out[i0:i0+L] += amp*np.sin(2*np.pi*np.cumsum(120*np.exp(-tt*24)+45)/SR)*np.exp(-tt*12)
    def snare(self, st, amp=0.25):
        i0, L, tt = self._seg(st, 0.16); self.out[i0:i0+L] += amp*np.random.randn(L)*np.exp(-tt*24)
    def hat(self, st, amp=0.07):
        i0, L, tt = self._seg(st, 0.05); self.out[i0:i0+L] += amp*np.diff(np.random.randn(L+1))*np.exp(-tt*80)
    def clap(self, st, amp=0.5):
        for j in range(3):
            i0, L, tt = self._seg(st + j*0.008, 0.06); nz = np.random.randn(L); nz -= (np.convolve(nz, np.ones(5)/5, mode="same") if L else 0)
            self.out[i0:i0+L] += amp*nz*np.exp(-tt*55)
    def sleigh(self, st, amp=0.1):
        i0, L, tt = self._seg(st, 0.14); nz = np.random.randn(L); nz -= (np.convolve(nz, np.ones(3)/3, mode="same") if L else 0)
        self.out[i0:i0+L] += amp*(0.6*nz + sum(np.sin(2*np.pi*f*tt) for f in (5200, 6300, 7400))/3)*np.exp(-tt*28)
    def sweep(self, st, dur, f0, f1, amp=0.2):
        """slide whistle / boing / whoosh-up (f0->f1)."""
        i0, L, tt = self._seg(st, dur); self.out[i0:i0+L] += amp*np.sin(2*np.pi*np.cumsum(f0+(f1-f0)*tt/dur)/SR)*np.exp(-tt*3)
    def boing(self, st, amp=0.2):
        i0, L, tt = self._seg(st, 0.35); self.out[i0:i0+L] += amp*np.sin(2*np.pi*(220+60*np.sin(tt*40))*tt)*np.exp(-tt*8)
    def pop(self, st, amp=0.5):
        i0, L, tt = self._seg(st, 0.15); self.out[i0:i0+L] += amp*np.sin(2*np.pi*(400+2500*tt)*tt)*np.exp(-tt*22)
    def thud(self, st, amp=0.6):
        i0, L, tt = self._seg(st, 0.3); self.out[i0:i0+L] += amp*np.sin(2*np.pi*np.cumsum(90*np.exp(-tt*12)+38)/SR)*np.exp(-tt*10)
    def poof(self, st, amp=0.8):
        i0, L, tt = self._seg(st, 0.5)
        if L <= 0: return
        self.out[i0:i0+L] += amp*4*np.convolve(np.random.randn(L), np.ones(25)/25, mode="same")*np.exp(-tt*7)
    def gong(self, st, amp=0.35):
        i0, L, tt = self._seg(st, 3.0)
        self.out[i0:i0+L] += amp*sum(np.sin(2*np.pi*f*tt)*a for f, a in [(98, 1), (147.3, .6), (211, .5), (289, .35)])*np.exp(-tt*1.2)
    def scratch(self, st, amp=0.35):
        i0, L, tt = self._seg(st, 0.35); self.out[i0:i0+L] *= 0.15
        self.out[i0:i0+L] += amp*np.sin(2*np.pi*np.cumsum(300+900*np.sin(np.pi*tt/0.35)**2)/SR)*np.exp(-tt*3)
    def riser(self, st, dur=1.0, amp=0.22):
        i0, L, tt = self._seg(st, dur); self.out[i0:i0+L] += amp*np.random.randn(L)*(tt/dur)**2
    def chime(self, st, freqs=(1046.5, 1318.5, 1568.0), amp=0.1, gap=0.07):
        for k, f in enumerate(freqs): self.tone(st + k*gap, f, 1.4, amp, "bell")
    def save(self, path, fade_out=1.5):
        out = self.out[:int(self.total * SR)]
        t = np.arange(len(out)) / SR; out = out * np.clip((self.total - t) / fade_out, 0, 1)
        out = out / (np.max(np.abs(out)) + 1e-9) * 0.9
        with wave.open(path, "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
        envs = {}
        for k, e in self.mouth.items():
            e = np.convolve(e, [0.25, 0.5, 0.25], mode="same"); nz = e[e > 0]
            envs[k] = np.clip(e / (np.percentile(nz, 85) + 1e-9), 0, 1) if len(nz) else e
        np.savez(path + ".mouth.npz", **envs)
        return path

def load_mouth(wav_path):
    z = np.load(wav_path + ".mouth.npz"); return {k: z[k] for k in z.files}

def mouth_at(env, t, fps=30):
    i = int(t * fps); return 0.0 if env is None or i >= len(env) else float(env[i])


# ======================= rendering =======================
def _render_chunk(args):
    frame_fn, i0, i1, path, size, fps = args
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{size[0]}x{size[1]}", "-r", str(fps),
                          "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)
    for i in range(i0, i1): p.stdin.write(frame_fn(i / fps).convert("RGB").tobytes())
    p.stdin.close(); p.wait(); return path

def render_video(frame_fn, total, wav_path, out_mp4, size=(1920, 1080), fps=30, nproc=4, tmp_dir=None):
    """frame_fn(t) -> PIL image. Must be a module-level function (multiprocessing pickles it).
    Renders in parallel chunks, then muxes the wav. 1080x1920 for Shorts, 1920x1080 for long videos."""
    nf = int(total * fps); step = (nf + nproc - 1) // nproc
    tmp_dir = tmp_dir or os.path.join(os.path.dirname(os.path.abspath(out_mp4)), ".chunks")
    os.makedirs(tmp_dir, exist_ok=True)
    jobs = [(frame_fn, k * step, min(nf, (k + 1) * step), os.path.join(tmp_dir, f"c{k}.mp4"), size, fps) for k in range(nproc)]
    with Pool(nproc) as pool: parts = pool.map(_render_chunk, jobs)
    lst = os.path.join(tmp_dir, "list.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", wav_path, "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out_mp4], check=True)
    for p in parts: os.remove(p)
    return out_mp4

def contact_sheet(frame_fn, times, out_path, thumb_w=270):
    """Render a few frames side by side to LOOK at before the full render (catches overlaps cheaply)."""
    ims = [frame_fn(t) for t in times]
    w0, h0 = ims[0].size; th = int(thumb_w * h0 / w0)
    c = Image.new("RGB", (thumb_w * len(ims), th), "white")
    for i, im in enumerate(ims): c.paste(im.resize((thumb_w, th)), (i * thumb_w, 0))
    c.save(out_path); return out_path


# ======================= user recordings -> clean clips =======================
def prepare_recording(src, dst_wav, kid=True, pitch=1.45, trim=True):
    """Turn a phone recording (m4a/mp4/ogg/wav...) into a clean 44.1k mono wav.
    kid=True raises pitch + formants (rubberband) so an adult voice sounds like a cartoon child.
    trim removes leading/trailing silence; loudness is normalized."""
    af = []
    if trim: af += ["silenceremove=start_periods=1:start_threshold=-40dB:start_silence=0.05",
                    "areverse", "silenceremove=start_periods=1:start_threshold=-40dB:start_silence=0.05", "areverse"]
    af += ["highpass=f=90", "afftdn=nf=-25"]
    if kid: af += [f"rubberband=pitch={pitch}:formant=shifted"]
    af += ["loudnorm=I=-16:TP=-1.5"]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-ac", "1", "-ar", str(SR), "-af", ",".join(af), dst_wav], check=True)
    return dst_wav

def split_by_silence(wav_path, min_gap=0.15, thresh_db=-35):
    """Find spoken segments in one recording that holds several lines separated by pauses -> [(start,end)]."""
    r = subprocess.run(["ffmpeg", "-i", wav_path, "-af", f"silencedetect=noise={thresh_db}dB:d={min_gap}", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    import re
    st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", r)]; en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", r)]
    with wave.open(wav_path) as w: dur = w.getnframes() / w.getframerate()
    segs, cur = [], 0.0
    for a, b in zip(st, en + [dur]):
        if a - cur > 0.08: segs.append((cur, a))
        cur = b
    if dur - cur > 0.08: segs.append((cur, dur))
    return segs

def load_wav(path, a=None, b=None, gain=1.0):
    with wave.open(path) as w:
        sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64) / 32768
    if a is not None: x = x[int(a * sr):int(b * sr)]
    return x * gain


# ======================= "soft 3D" look =======================
SOFT3D = False          # set True to give every character (and frog) volume shading automatically

def soft3d(L, r=None, light=0.36, amb=0.3, gloss=0.13):
    """Fake 3D shading for a flat RGBA sprite: ambient occlusion at the edges, light from the top-left,
    shade toward the bottom-right, and a soft glossy highlight. Works per blob using only the alpha channel."""
    w, h = L.size
    a = L.split()[3]
    r = r or max(4, int(min(w, h) * 0.045))
    blur = np.asarray(a.filter(ImageFilter.GaussianBlur(r)), np.float32) / 255.0
    inner = np.clip(blur * 1.7 - 0.45, 0, 1)
    o = max(2, int(r * 0.9))
    fwd = np.zeros_like(blur); bwd = np.zeros_like(blur)
    fwd[:-o, :-o] = blur[o:, o:]; bwd[o:, o:] = blur[:-o, :-o]
    g = fwd - bwd                                   # >0 near the top-left rim, <0 near the bottom-right rim
    rgb = np.asarray(L.convert("RGB"), np.float32)
    shade = (1 - amb) + amb * inner
    shade = shade * (1 + light * np.clip(g * 2.2, -1, 1))
    out = rgb * shade[..., None]
    hl = np.clip(g * 3 - 0.35, 0, 1) * inner      # glossy highlight on the lit side
    out = out + gloss * 255 * hl[..., None]
    out = np.clip(out, 0, 255).astype(np.uint8)
    res = Image.fromarray(out, "RGB").convert("RGBA"); res.putalpha(a)
    return res

def contact_shadow(img, x, y, w, h=None, strength=90):
    """Soft oval shadow on the floor under a character's feet."""
    h = h or w * 0.18
    S_ = Image.new("L", (int(w * 2), int(h * 4)), 0)
    ImageDraw.Draw(S_).ellipse([w * 0.5, h * 1.5, w * 1.5, h * 2.5], fill=strength)
    S_ = S_.filter(ImageFilter.GaussianBlur(h * 0.5))
    img.paste((40, 30, 50), (int(x - w), int(y - h * 2)), S_)

def cinematic(img, blur=0.0, warm=0.025, vignette=0.14):
    """Camera look: optional background blur, a slight warm grade and a vignette."""
    if blur > 0: img = img.filter(ImageFilter.GaussianBlur(blur))
    a = np.asarray(img.convert("RGB"), np.float32)
    h, w = a.shape[:2]
    a = a * np.array([1 + warm, 1 + warm * 0.4, 1 - warm * 0.6], np.float32)
    yy, xx = np.mgrid[0:h, 0:w]
    d = ((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2
    a = a * (1 - vignette * np.clip(d - 0.35, 0, 1))[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
