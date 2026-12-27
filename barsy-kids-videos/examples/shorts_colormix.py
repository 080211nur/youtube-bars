"""Shorts 9:16 ~31 s: MAGIC COLOR MIXING — wizard Barsy pours two colours into a glass bowl: RED+YELLOW=ORANGE (an orange
pops out), BLUE+YELLOW=GREEN (Froggy pops out!), RED+BLUE=PURPLE (grapes), then ALL COLOURS -> rainbow POOF that paints
Barsy's face with dots (Oops! ha ha). Original."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1080, 1920
COL = {"RED": (232, 52, 52), "YELLOW": (250, 205, 30), "BLUE": (45, 110, 230), "ORANGE": (250, 140, 30), "GREEN": (60, 185, 80), "PURPLE": (150, 75, 200)}
ROUNDS = [("RED", "YELLOW", "ORANGE", "orange"), ("BLUE", "YELLOW", "GREEN", "frog"), ("RED", "BLUE", "PURPLE", "grapes"), ("ALL", "", "RAINBOW", "rainbow")]
RL = 7.2
R = [dict(a=a, b=b, mix=m, item=it, start=i * RL) for i, (a, b, m, it) in enumerate(ROUNDS)]
for r in R:
    r["pour_a"] = r["start"] + 0.5; r["pour_b"] = r["start"] + 1.7; r["stir"] = r["start"] + 3.0; r["poof"] = r["start"] + 4.6
R[3]["poof"] = R[3]["start"] + 4.0
T_END = R[-1]["start"] + RL; TOTAL = T_END + 3.0
BOWL = (640, 1240, 280)       # cx, cy (liquid top), radius
TABLE_Y = 1420

def build_audio(path):
    mix = B.Mixer(TOTAL)
    beat = 0.42
    for k in range(int(TOTAL / beat)):
        st = k * beat
        if k % 4 == 0: mix.tone(st, [130.81, 174.61, 146.83, 196.0][(k // 8) % 4], beat * 3.5, 0.18, "bass")
        mix.tone(st, [523.25, 659.25, 783.99, 659.25, 880.0, 783.99, 659.25, 587.33][k % 8], 0.2, 0.05, "glock")
        if k % 2 == 1: mix.hat(st, 0.05)
    for r in R:
        mix.chime(r["start"] + 0.05, (1046.5, 1318.5, 1568.0), 0.06)
        for p in (r["pour_a"], r["pour_b"]):
            for k in range(8): mix.tone(p + k * 0.12, 220 - k * 8, 0.12, 0.12, "pluck")   # glug glug
        mix.sweep(r["stir"], 1.2, 400, 900, 0.06); mix.sweep(r["stir"] + 0.6, 0.8, 900, 400, 0.06)
        for k in range(6): mix.tone(r["poof"] - 0.9 + k * 0.15, 1046.5 * 2 ** (k / 6), 0.3, 0.05, "bell")
        mix.poof(r["poof"], 0.7); mix.chime(r["poof"] + 0.1, (1046.5, 1318.5, 1568.0, 2093.0), 0.1)
        if r["item"] == "frog": mix.boing(r["poof"] + 0.15, 0.35); mix.add(r["poof"] + 0.5, B.load_clip("ha_ha_ha"), 0.9, mouth="kid")
        elif r["item"] == "rainbow":
            mix.add(r["poof"] + 0.3, B.word_wow(), 0.9, mouth="kid")
            for k in range(8): mix.pop(r["poof"] + 0.8 + k * 0.1, 0.25)
            mix.add(r["poof"] + 1.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
        else: mix.add(r["poof"] + 0.4, B.word_wow() if r["item"] == "orange" else B.word_yay(), 0.9, mouth="kid")
    for k in range(6): mix.clap(T_END + 0.5 + k * 0.2, 0.3)
    return mix.save(path)

MOUTH = {}

def make_bg():
    img = B.gradient(W, H, (70, 40, 130), (160, 90, 190)); d = ImageDraw.Draw(img)
    rnd = random.Random(4)
    for _ in range(70):
        x, y, r = rnd.uniform(0, W), rnd.uniform(0, 1300), rnd.uniform(4, 10)
        B.star(d, x, y, r, (255, 240, 180))
    # shelves with potions
    for y in (560, 860):
        d.rectangle([30, y, 250, y + 22], fill=(150, 100, 60), outline=OUTL, width=4)
        for k, c in enumerate([(232, 52, 52), (60, 185, 80), (45, 110, 230)]):
            x = 60 + k * 70; d.rounded_rectangle([x, y - 70, x + 46, y], radius=14, fill=c, outline=OUTL, width=4)
            d.rectangle([x + 14, y - 92, x + 32, y - 70], fill=(200, 160, 110), outline=OUTL, width=3)
    d.rectangle([0, TABLE_Y, W, H], fill=(140, 90, 60)); d.rectangle([0, TABLE_Y, W, TABLE_Y + 40], fill=(170, 115, 75), outline=OUTL, width=6)
    return img
BG = make_bg()

def wizard_hat(d, x, y, s=1.0):
    d.polygon([(x - 150 * s, y), (x + 20 * s, y - 330 * s), (x + 150 * s, y)], fill=(90, 60, 190), outline=OUTL, width=7)
    d.ellipse([x - 190 * s, y - 30 * s, x + 190 * s, y + 30 * s], fill=(90, 60, 190), outline=OUTL, width=7)
    for (dx, dy, r) in [(-40, -80, 22), (40, -170, 18), (-10, -250, 14)]: B.star(d, x + dx * s, y + dy * s, r * s, (255, 220, 60))

def bottle(d, x, y, col, tilt):
    L = Image.new("RGBA", (260, 360), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
    ld.rounded_rectangle([60, 120, 200, 330], radius=40, fill=col, outline=OUTL, width=7)
    ld.rectangle([105, 50, 155, 125], fill=(220, 235, 255), outline=OUTL, width=6)
    ld.line([(85, 160), (85, 290)], fill=(255, 255, 255), width=10)
    return L.rotate(tilt, resample=Image.BICUBIC, center=(130, 200))

def bowl(img, col, level, t, swirl=0.0, rainbow=False):
    cx, cy, r = BOWL; d = ImageDraw.Draw(img)
    d.chord([cx - r, cy - r, cx + r, cy + r], 0, 180, fill=(220, 240, 255), outline=OUTL, width=8)
    if level > 0.02:
        rr = r - 10; top = cy + rr * (1 - level)
        a0 = math.asin(clamp((top - cy) / rr, -1, 1)); hw = rr * math.cos(a0)
        pts = [(cx + rr * math.cos(a0 + (math.pi - 2 * a0) * k / 40), cy + rr * math.sin(a0 + (math.pi - 2 * a0) * k / 40)) for k in range(41)]
        d.polygon(pts, fill=col)
        if rainbow:
            for k in range(5):
                yy = top + (cy + rr - top) * (k + 1) / 6 + 8 * math.sin(t * 5 + k)
                ww = math.sqrt(max(0, rr * rr - (yy - cy) ** 2))
                d.line([(cx - ww + 6, yy), (cx + ww - 6, yy)], fill=B.RAINBOW[(k + int(t * 4)) % 6], width=22)
        d.ellipse([cx - hw + 4, top - 20, cx + hw - 4, top + 20], fill=tuple(min(255, c + 40) for c in col), outline=OUTL, width=4)
        if swirl > 0:
            for k in range(3):
                a = t * 8 + k * 2.1; d.arc([cx - 120 + 30 * math.cos(a), top - 14, cx + 120 + 30 * math.cos(a), top + 14], 0, 180, fill=(255, 255, 255), width=5)
    d.rounded_rectangle([cx - r - 30, cy - 18, cx + r + 30, cy + 18], radius=16, fill=(200, 230, 255), outline=OUTL, width=7)
    d.line([(cx - r + 50, cy + 60), (cx - r + 80, cy + 160)], fill=(255, 255, 255), width=12)

def blend(a, b, k): return tuple(int(x + (y - x) * k) for x, y in zip(a, b))

def frame(t):
    img = BG.copy(); d = ImageDraw.Draw(img)
    km = B.mouth_at(MOUTH.get("kid"), t)
    r = next((x for x in R if x["start"] <= t < x["start"] + RL), None)
    painted = t >= R[3]["poof"] + 0.9
    if r is None:
        te = t - T_END
        B.put(img, "kid", 0.95, 540, TABLE_Y + 120 - abs(math.sin(te * 6)) * 30, mirror=True, arm=150, arm_l=-150, laugh=True)
        d = ImageDraw.Draw(img); wizard_hat(d, 540, B.head_y(0.95, TABLE_Y + 120 - abs(math.sin(te * 6)) * 30) - 170, 0.95)
        spots(d, 540, B.head_y(0.95, TABLE_Y + 120 - abs(math.sin(te * 6)) * 30))
        B.rainbow_text(d, W / 2, 260, "Which color", 120, pop(te, 0.3)); B.rainbow_text(d, W / 2, 400, "do you like?", 120, pop(te - 0.2, 0.3))
        B.subscribe_button(d, W / 2, 560, pop(te - 0.8, 0.4))
        return img
    tl = t - r["start"]
    # Barsy the wizard (left, behind table)
    stirring = r["stir"] <= t < r["poof"]
    wow = t >= r["poof"]
    feet = TABLE_Y + 300; s = 0.9
    B.put(img, "kid", s, 250, feet - (abs(math.sin(t * 7)) * 25 if wow else 0), mirror=True, arm=150 if wow else (100 + 25 * math.sin(t * 9) if stirring else 60),
          arm_l=-150 if wow else -40, mouth=km, laugh=wow and r["item"] in ("frog",) and t - r["poof"] > 0.5)
    d = ImageDraw.Draw(img); hy = B.head_y(s, feet - (abs(math.sin(t * 7)) * 25 if wow else 0))
    wizard_hat(d, 250, hy - 160, 0.9)
    if painted: spots(d, 250, hy, 0.9)
    # wand
    wx, wy = 420 + 40 * math.sin(t * 9) * stirring, hy + 120
    d.line([(wx - 70, wy + 90), (wx + 60, wy - 80)], fill=OUTL, width=14); B.star(d, wx + 66, wy - 88, 30, (255, 220, 60))
    if stirring:
        for k in range(5):
            a = t * 6 + k * 1.26; B.star(d, BOWL[0] + 200 * math.cos(a), BOWL[1] - 80 + 60 * math.sin(a), 16, B.RAINBOW[k])
    # liquid
    level = 0.0; col = (200, 200, 200)
    if r["item"] == "rainbow":
        level = clamp((t - r["pour_a"]) / 2.5) * 0.85
        col = B.RAINBOW[int(t * 6) % 6]
    else:
        ca, cb, cm = COL[r["a"]], COL[r["b"]], COL[r["mix"]]
        la = clamp((t - r["pour_a"]) / 1.0) * 0.4; lb = clamp((t - r["pour_b"]) / 1.0) * 0.4
        level = la + lb; col = ca if lb < 0.05 else blend(ca, cm, clamp((t - r["pour_b"]) / 2.2))
    if t >= r["poof"]: level = max(0.15, level * (1 - clamp((t - r["poof"]) / 0.4)))
    bowl(img, col, level, t, 1.0 if stirring else 0.0, rainbow=r["item"] == "rainbow" and t > r["pour_a"] + 0.5)
    d = ImageDraw.Draw(img)
    # bottles pouring
    if r["item"] != "rainbow":
        for (name, p, bx) in ((r["a"], r["pour_a"], 470), (r["b"], r["pour_b"], 790)):
            if p - 0.4 < t < p + 1.3:
                k = clamp((t - p + 0.4) / 0.35) * (1 - clamp((t - p - 1.0) / 0.3))
                tilt = -100 * k if bx > 600 else 100 * k
                L = bottle(d, bx, 700, COL[name], tilt); img.paste(L, (int(bx - 130), 620), L); d = ImageDraw.Draw(img)
                if k > 0.8:
                    sx = bx + (-120 if bx > 600 else 120); d.line([(sx, 760), (BOWL[0] + (sx - BOWL[0]) * 0.3, BOWL[1] - 20)], fill=COL[name], width=26)
    else:
        if r["pour_a"] - 0.3 < t < r["pour_a"] + 2.6:
            for k, name in enumerate(["RED", "YELLOW", "BLUE"]):
                bx = 400 + k * 230; L = bottle(d, bx, 700, COL[name], 90 * math.sin(t * 3 + k)); img.paste(L, (int(bx - 130), 560 + 40 * k % 80), L)
            d = ImageDraw.Draw(img)
    # POOF + item
    if t >= r["poof"]:
        tp = t - r["poof"]
        if tp < 0.6:
            for k in range(8):
                a = k * 0.785; rr = 80 + 300 * tp
                d.ellipse([BOWL[0] + rr * math.cos(a) - 90, BOWL[1] - 150 + rr * math.sin(a) * 0.6 - 90, BOWL[0] + rr * math.cos(a) + 90, BOWL[1] - 150 + rr * math.sin(a) * 0.6 + 90],
                          fill=(255, 255, 255) if r["item"] != "rainbow" else B.RAINBOW[k % 6])
        k = ease(clamp(tp / 0.4)); y = BOWL[1] - 120 - 380 * k + 15 * math.sin(tp * 6) * (tp > 0.4)
        if r["item"] == "frog": K.frog(img, BOWL[0], y + 130, 0.95, 15 * math.sin(tp * 8)); d = ImageDraw.Draw(img)
        elif r["item"] in ("orange", "grapes"): B.obj(d, r["item"], BOWL[0], y, 1.25 * (0.4 + 0.6 * k), COL[r["mix"]])
        elif r["item"] == "rainbow":
            for j in range(6): d.arc([BOWL[0] - 420 + j * 26, y - 300 + j * 26, BOWL[0] + 420 - j * 26, y + 500 - j * 26], 180, 360, fill=B.RAINBOW[j], width=28)
            if tp > 0.8:
                for j in range(24):
                    a = j * 0.9; rr = 300 * clamp((tp - 0.8) / 0.4)
                    d.ellipse([250 + rr * math.cos(a) * 0.2 - 14, hy + rr * math.sin(a) * 0.2 - 14, 250 + rr * math.cos(a) * 0.2 + 14, hy + rr * math.sin(a) * 0.2 + 14], fill=B.RAINBOW[j % 6]) if tp < 1.0 else None
        if r["item"] != "rainbow": K.confetti(d, BOWL[0], 900, tp, 30, seed=r["start"] and 3 or 1)
    # equation text (top)
    yy = 230
    if r["item"] == "rainbow":
        B.rainbow_text(d, W / 2, yy, "ALL COLORS!", 130, max(0.0, pop(tl, 0.3)))
        if t >= r["poof"]: B.big_text(d, (W / 2, yy + 160), "= RAINBOW!", 110, (255, 255, 255), pop(t - r["poof"], 0.3))
        if painted: B.bubble(d, 560, 640, "Oops!", (232, 52, 52), pop(t - R[3]["poof"] - 0.9, 0.25) * 0.9)
    else:
        f = B.font(100); parts = [(r["a"], COL[r["a"]]), (" + ", (255, 255, 255)), (r["b"], COL[r["b"]])]
        tw = sum(d.textlength(p, font=f) for p, _ in parts); x = W / 2 - tw / 2
        z = max(0.92 if r is R[0] else 0, pop(tl, 0.3))
        if z > 0.5:
            for p, c in parts:
                d.text((x, yy), p, font=f, fill=c, stroke_width=8, stroke_fill=(255, 255, 255), anchor="lm"); x += d.textlength(p, font=f)
        if t < r["poof"]: B.big_text(d, (W / 2, yy + 160), "= ?", 120, (255, 255, 255), pop(tl - 1.0, 0.3))
        else: B.big_text(d, (W / 2, yy + 160), "= " + r["mix"] + "!", 120, COL[r["mix"]], pop(t - r["poof"], 0.3))
    for j in range(4):
        done = t >= R[j]["poof"]; x = W / 2 - 105 + j * 70
        d.ellipse([x - 20, 100 - 20, x + 20, 100 + 20], fill=COL[["ORANGE", "GREEN", "PURPLE", "RED"][j]] if done else (255, 255, 255), outline=OUTL, width=4)
    return img

def spots(d, x, hy, s=0.95):
    rnd = random.Random(3)
    for j in range(14):
        a = rnd.uniform(0, 6.28); rr = rnd.uniform(30, 170) * s
        d.ellipse([x + rr * math.cos(a) - 20 * s, hy + rr * math.sin(a) * 0.8 - 20 * s, x + rr * math.cos(a) + 20 * s, hy + rr * math.sin(a) * 0.8 + 20 * s], fill=B.RAINBOW[j % 6])

if __name__ == "__main__":
    print("TOTAL", TOTAL)
    K.main(sys.modules[__name__], "shorts_color_magic", (W, H), lufs=-15)
