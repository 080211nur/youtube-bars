"""Shared drawing kit for the tooth-brushing videos: bathroom, big open mouth with teeth, sugar bugs, toothbrush."""
import math, os, random, sys
import numpy as np
from PIL import Image, ImageDraw
SKILL = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts")
if not os.path.exists(SKILL):
    SKILL = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts")
sys.path.insert(0, SKILL)
import barsy_lib as B
O = B.OUTL

def bathroom(w, h, mirror_box=None):
    img = B.gradient(w, h, (205, 235, 250), (225, 245, 255)); d = ImageDraw.Draw(img)
    tile = 96
    for y in range(0, int(h * 0.72), tile):
        for x in range(0, w, tile):
            d.rectangle([x, y, x + tile, y + tile], outline=(180, 215, 235), width=3)
    d.rectangle([0, int(h * 0.72), w, h], fill=(150, 200, 225)); d.line([(0, int(h * 0.72)), (w, int(h * 0.72))], fill=O, width=5)
    for x in range(0, w, 120): d.line([(x, int(h * 0.72)), (x - 40, h)], fill=(135, 185, 210), width=3)
    if mirror_box:
        x0, y0, x1, y1 = mirror_box
        d.rounded_rectangle([x0 - 22, y0 - 22, x1 + 22, y1 + 22], radius=50, fill=(250, 210, 120), outline=O, width=6)
        d.rounded_rectangle([x0, y0, x1, y1], radius=36, fill=(220, 240, 250), outline=O, width=4)
        d.line([(x0 + 40, y0 + 60), (x0 + 120, y0 + 20)], fill=(255, 255, 255), width=12)
        d.line([(x0 + 40, y0 + 110), (x0 + 170, y0 + 40)], fill=(255, 255, 255), width=8)
    return img

def sink(d, cx, top, w=520):
    d.rounded_rectangle([cx - w / 2, top, cx + w / 2, top + 70], radius=30, fill=(255, 255, 255), outline=O, width=6)
    d.rounded_rectangle([cx - w / 2 + 60, top + 60, cx + w / 2 - 60, top + 260], radius=40, fill=(245, 245, 250), outline=O, width=6)
    d.rectangle([cx - 20, top - 70, cx + 20, top], fill=(190, 195, 210), outline=O, width=4)
    d.rounded_rectangle([cx - 20, top - 80, cx + 90, top - 50], radius=14, fill=(190, 195, 210), outline=O, width=4)
    # cup with brushes
    x = cx + w / 2 - 110
    for k, c in enumerate([(232, 52, 52), (45, 110, 230)]):
        d.line([(x - 10 + k * 26, top - 70), (x - 30 + k * 60, top - 190)], fill=c, width=14)
        d.rounded_rectangle([x - 48 + k * 60, top - 220, x - 18 + k * 60, top - 185], radius=6, fill=(255, 255, 255), outline=O, width=3)
    d.rounded_rectangle([x - 45, top - 90, x + 45, top], radius=14, fill=(120, 210, 190), outline=O, width=5)
    # toothpaste tube
    tx = cx - w / 2 + 80
    d.rounded_rectangle([tx - 30, top - 40, tx + 110, top - 2], radius=16, fill=(255, 255, 255), outline=O, width=4)
    d.rectangle([tx + 50, top - 40, tx + 110, top - 2], fill=(60, 185, 80))
    d.rounded_rectangle([tx - 60, top - 32, tx - 30, top - 10], radius=6, fill=(232, 52, 52), outline=O, width=3)

# ---------------- teeth / mouth close-up ----------------
def teeth_layout(s):
    up, lo = [], []
    for i in range(6):
        x = (-275 + i * 110) * s; k = (abs(x) / (275 * s)) ** 2
        up.append((x, (-205 + 40 * k) * s)); lo.append((x, (205 - 40 * k) * s))
    return up, lo

def bug_positions(s):
    up, lo = teeth_layout(s); pos = []
    for (x, y) in up: pos.append((x, y + 70 * s, "top"))
    for (x, y) in lo: pos.append((x, y - 70 * s, "bottom"))
    for (x, y) in up[::2]: pos.append((x + 35 * s, y + 25 * s, "top"))
    for (x, y) in lo[1::2]: pos.append((x - 35 * s, y - 25 * s, "bottom"))
    return pos   # 18 bugs

BUG_COLS = [(150, 75, 200), (60, 185, 80), (250, 140, 30), (232, 52, 52), (45, 110, 230)]
def bug(d, x, y, s, t, k, scared=False):
    c = BUG_COLS[k % 5]; r = 34 * s; wob = math.sin(t * 8 + k) * 4 * s
    d.ellipse([x - r, y - r * 0.9 + wob, x + r, y + r * 0.9 + wob], fill=c, outline=O, width=max(2, int(4 * s)))
    for sx in (-1, 1):
        d.line([(x + sx * r * 0.3, y - r * 0.8 + wob), (x + sx * r * 0.6, y - r * 1.4 + wob)], fill=O, width=max(2, int(3 * s)))
        d.ellipse([x + sx * r * 0.6 - 5 * s, y - r * 1.4 - 5 * s + wob, x + sx * r * 0.6 + 5 * s, y - r * 1.4 + 5 * s + wob], fill=c)
        d.ellipse([x + sx * r * 0.35 - 9 * s, y - r * 0.35 - 9 * s + wob, x + sx * r * 0.35 + 9 * s, y - r * 0.35 + 9 * s + wob], fill=(255, 255, 255))
        d.ellipse([x + sx * r * 0.35 - 4 * s, y - r * 0.35 - 4 * s + wob, x + sx * r * 0.35 + 4 * s, y - r * 0.35 + 4 * s + wob], fill=(20, 20, 30))
    if scared: d.ellipse([x - 8 * s, y + 8 * s + wob, x + 8 * s, y + 22 * s + wob], fill=(80, 20, 40))
    else: d.arc([x - 14 * s, y - 2 * s + wob, x + 14 * s, y + 20 * s + wob], 20, 160, fill=O, width=max(2, int(3 * s)))

def pop_fx(d, x, y, s, k):
    """k in 0..1 since the bug popped"""
    for j in range(8):
        a = j * math.pi / 4; r = (20 + 80 * k) * s
        B.star(d, x + r * math.cos(a), y + r * math.sin(a), 12 * s * (1 - k) + 2, (255, 230, 120))

def foam(d, cx, cy, s, amount, t, seed=0):
    rnd = random.Random(seed)
    for j in range(int(14 * amount)):
        a = rnd.uniform(0, 6.28); rr = rnd.uniform(10, 120) * s
        x = cx + rr * math.cos(a) + 6 * math.sin(t * 5 + j); y = cy + rr * math.sin(a) * 0.6
        r = rnd.uniform(10, 26) * s
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255), outline=(190, 215, 235), width=2)

def toothbrush(img, x, y, s, ang, color=(232, 52, 52), paste=True):
    w = int(520 * s) + 20; h = int(120 * s) + 20
    L = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cy = h / 2
    d.rounded_rectangle([10 + 130 * s, cy - 18 * s, 10 + 510 * s, cy + 18 * s], radius=int(18 * s), fill=color, outline=O, width=max(2, int(4 * s)))
    d.rounded_rectangle([10, cy - 22 * s, 10 + 150 * s, cy + 14 * s], radius=int(10 * s), fill=(255, 255, 255), outline=O, width=max(2, int(4 * s)))
    for k in range(8):
        bx = 18 * s + 10 + k * 17 * s
        d.line([(bx, cy - 22 * s), (bx, cy - 60 * s)], fill=(120, 200, 240), width=max(2, int(7 * s)))
    if paste:
        d.ellipse([10 + 10 * s, cy - 85 * s, 10 + 140 * s, cy - 45 * s], fill=(255, 255, 255), outline=(150, 220, 190), width=max(2, int(4 * s)))
    L = L.rotate(ang, resample=Image.BICUBIC, expand=True)
    img.paste(L, (int(x - L.width / 2), int(y - L.height / 2)), L)

def mouth_closeup(img, cx, cy, s, t, bugs_alive, bug_pop_t=None, open_k=1.0, sparkle=0.0, tongue_clean=False, teeth_img=None):
    """Barsy's face close-up with the mouth wide open. bugs_alive: list of 18 bools; bug_pop_t: list of pop times or None."""
    d = ImageDraw.Draw(img)
    # face (cream muzzle + fur)
    d.ellipse([cx - 560 * s, cy - 560 * s, cx + 560 * s, cy + 520 * s], fill=B.FUR, outline=O, width=int(8 * s))
    for (x, y, r) in [(-430, -260, 40), (430, -260, 40), (-470, 60, 32), (470, 60, 32), (-380, 300, 30), (380, 300, 30)]:
        d.ellipse([cx + (x - r) * s, cy + (y - r * 0.8) * s, cx + (x + r) * s, cy + (y + r * 0.8) * s], outline=B.SPOT, width=int(8 * s))
    d.ellipse([cx - 470 * s, cy - 380 * s, cx + 470 * s, cy + 470 * s], fill=B.CREAM)
    for sx in (-1, 1): d.ellipse([cx + sx * 400 * s - 70 * s, cy - 150 * s, cx + sx * 400 * s + 70 * s, cy - 60 * s], fill=(255, 190, 200))
    # nose
    d.polygon([(cx - 70 * s, cy - 470 * s), (cx + 70 * s, cy - 470 * s), (cx, cy - 400 * s)], fill=(240, 120, 145), outline=O)
    # mouth hole
    mh = 330 * open_k
    d.ellipse([cx - 360 * s, cy - mh * s, cx + 360 * s, cy + mh * s], fill=(120, 30, 50), outline=O, width=int(9 * s))
    d.ellipse([cx - 230 * s, cy + (mh - 170) * s, cx + 230 * s, cy + (mh + 10) * s], fill=(255, 140, 160) if not tongue_clean else (255, 165, 180))
    up, lo = teeth_layout(s)
    # gums
    d.chord([cx - 340 * s, cy - mh * s, cx + 340 * s, cy + (-mh + 200) * s], 180, 360, fill=(240, 110, 130))
    d.chord([cx - 340 * s, cy + (mh - 200) * s, cx + 340 * s, cy + mh * s], 0, 180, fill=(240, 110, 130))
    dt_ = ImageDraw.Draw(teeth_img) if teeth_img is not None else d
    for (x, y) in up:
        dt_.rounded_rectangle([cx + x - 48 * s, cy + y * open_k, cx + x + 48 * s, cy + y * open_k + 120 * s], radius=int(26 * s), fill=(255, 255, 255), outline=O, width=int(5 * s))
    for (x, y) in lo:
        dt_.rounded_rectangle([cx + x - 48 * s, cy + y * open_k - 120 * s, cx + x + 48 * s, cy + y * open_k], radius=int(26 * s), fill=(255, 255, 255), outline=O, width=int(5 * s))
    # bugs
    for k, (x, y, _) in enumerate(bug_positions(s)):
        if k >= len(bugs_alive): break
        bx, by = cx + x, cy + y * open_k
        if bugs_alive[k]: bug(d, bx, by, s, t, k, scared=False)
        elif bug_pop_t and bug_pop_t[k] is not None and 0 <= t - bug_pop_t[k] < 0.5: pop_fx(d, bx, by, s, (t - bug_pop_t[k]) / 0.5)
    if sparkle > 0:
        for j, (x, y) in enumerate(up[1:5:2] + lo[2:6:2]):
            ph = (t * 2 + j * 0.3) % 1
            B.star(dt_ if teeth_img is not None else d, cx + x + 30 * s, cy + y * open_k + (40 if y < 0 else -40) * s, (20 + 30 * math.sin(math.pi * ph)) * s * sparkle, (255, 255, 255))

def put_with_hand(img, kind, s, x, feet, mirror=False, **kw):
    """Paste a character and return the screen position of its raised right hand."""
    L, hand = B.character(kind, **kw)
    sz = (int(B.LW * s), int(B.LH * s)); L = L.resize(sz, Image.LANCZOS)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    px, py = int(x - sz[0] / 2), int(feet - sz[1]); img.paste(L, (px, py), L)
    if hand is None: return None
    hx = (B.LW - hand[0]) if mirror else hand[0]
    return (px + hx * s, py + hand[1] * s)

def sugar_bowl(d, x, y, s=1.0):
    d.chord([x - 110 * s, y - 70 * s, x + 110 * s, y + 90 * s], 0, 180, fill=(120, 210, 190), outline=O, width=int(6 * s))
    for k in range(5): B.sugar_cube(d, x - 70 * s + k * 35 * s, y - 5 * s - (k % 2) * 20 * s, 34 * s, 0.2 * k)
    B.big_text(d, (x, y + 45 * s), "SUGAR", 30 * s, (255, 255, 255))
