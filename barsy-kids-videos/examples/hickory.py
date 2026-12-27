"""Hickory Dickory Dock — 16:9, ~3 min. A big grandfather clock in a cozy room, a tiny grey mouse runs up,
the clock DONGs 1..6 (hands move, number badges), and each hour the mouse does something new: runs down, says BOO
(Papa jumps!), slides WHEE, wants MORE cheese (Barsy shares), dives into Papa's teacup (splash!), does tricks,
then a SUPER FAST verse. TICK-TOCK dance break in every verse. PD rhyme + new verses, original visuals."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1920, 1080
FLOOR = 985
CX, FACE_Y, FACE_R = 960, 455, 150       # clock face
CL = (790, 1130)                          # clock body x-range
TOP_Y = 300                               # top of the clock
BARSY_X, PAPA_X, TABLE_X = 330, 1650, 1400
CUP = (TABLE_X, 760)

VV = [(1, "one", "the mouse ran down,", "down", None), (2, "two", "the mouse said BOO!", "boo", "HOUR TWO!"),
      (3, "three", "the mouse said WHEE!", "whee", "HOUR THREE!"), (4, "four", "he wants some more!", "more", "HOUR FOUR!"),
      (5, "five", "the mouse did a dive!", "dive", "HOUR FIVE!"), (6, "six", "he did some tricks!", "tricks", "HOUR SIX!"),
      (7, "seven", "the mouse said WHEE!", "whee", "HOUR SEVEN!"), (8, "eight", "the mouse said BOO!", "boo", "HOUR EIGHT!"),
      (9, "nine", "he wants some more!", "more", "HOUR NINE!"), (10, "ten", "the mouse did a dive!", "dive", "HOUR TEN!"),
      (1, "one", "the mouse ran down,", "down", "SUPER FAST!")]
FASTV = len(VV) - 1
def fit(cont, n): return [cont[min(len(cont) - 1, round(i * (len(cont) - 1) / max(1, n - 1)))] for i in range(n)]
M0 = ["C5", "E5", "G5", "C5", "E5", "G5", "C6"]; D0 = [1, .5, 1, .5, 1, .5, 1.5]
M1 = ["A5", "G5", "F5", "E5", "D5", "C5"]; D1 = [.5, .5, 1, .5, 1, 2.5]
M2 = ["G5", "G5", "G5", "E5"]; M3 = ["F5", "E5", "D5", "C5"]
CH = [["C"], ["F", "C"], ["G"], ["G", "C"], ["C"]]

HOOK, MEET = 5.0, 10.0
LINES = []; VT = []; DONG = []; TICK = []
t = HOOK + MEET
for vi, (n, word, l3, act, banner) in enumerate(VV):
    if banner: t += 3.0
    beat = 0.5 if vi < FASTV else 0.34; v0 = t
    L = K.line("Hick ~o ~ry dick ~o ~ry dock,", M0, D0, t, beat, rest=0.2, v=vi, li=0); LINES.append(L); t = L["t1"]
    L = K.line("the mouse ran up the clock.", M1, D1, t, beat, rest=0.2, v=vi, li=1); LINES.append(L); t = L["t1"]
    L = K.line(f"The clock struck {word},", M2, [1, .5, 1.5, 3], t, beat, rest=0.0, v=vi, li=2); LINES.append(L); t = L["t1"]
    DONG.append((t, n)); t += n * 0.55 + 0.3
    k3 = len(l3.split()); L = K.line(l3, fit(M3, k3), [1, .5, 1.5, 3] if k3 == 4 else [1, .5, 1, .5, 3], t, beat, rest=0.2, v=vi, li=3); LINES.append(L); t = L["t1"]
    L = K.line("hick ~o ~ry dick ~o ~ry dock!", M0, D0, t, beat, rest=0.2, v=vi, li=4); LINES.append(L); t = L["t1"]
    TICK.append(t); t += 4.0 if vi < FASTV else 0.6
    VT.append((v0, t))
OUTRO = t + 0.2; TOTAL = OUTRO + 12.0

def verse_at(t):
    for vi, (a, b) in enumerate(VT):
        if a - 3.0 <= t < b: return vi
    return None
def vline(vi, li): return next(x for x in LINES if x["v"] == vi and x["li"] == li)

# ---------------- audio ----------------
def dong(mix, st, amp=0.25):
    for f, a in ((196.0, 1.0), (392.0, 0.5), (588.0, 0.25), (784.0, 0.15)): mix.tone(st, f, 1.4, amp * a, "bell")

def build_audio(path):
    mix = B.Mixer(TOTAL)
    for k in range(4): mix.tone(0.1 + k * 0.18, 1200 + 300 * k, 0.08, 0.05, "pluck")      # scurry up
    dong(mix, 0.9, 0.3); mix.add(1.3, K.word([(0, "i"), (1, "i")], [(0, 1300), (1, 900)], 0.3, 0.4, 3), 0.8)   # squeak
    mix.sweep(1.6, 0.6, 1400, 300, 0.1); mix.add(2.3, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    K.groove(mix, 2.0, HOOK + MEET, 0.5, ["C", "G", "F", "G"], gain=0.8)
    for k in range(int(MEET / 0.5)): mix.tone(HOOK + k * 0.5, 1500 if k % 2 == 0 else 1100, 0.05, 0.05, "pluck")
    for vi, (n, word, l3, act, banner) in enumerate(VV):
        v0, v1 = VT[vi]; beat = 0.5 if vi < FASTV else 0.34
        if banner:
            mix.riser(v0 - 3.0, 1.0, 0.13); mix.chime(v0 - 2.0, (783.99, 1046.5, 1318.5), 0.09)
            K.groove(mix, v0 - 1.4, v0, beat, ["G"], gain=0.5)
        for L in [x for x in LINES if x["v"] == vi]:
            K.groove(mix, L["t0"], L["t1"], beat, CH[L["li"]], "bouncy", 0.85)
            K.sing(mix, L, 0.9, seed=vi * 21 + L["li"] * 3)
            if L["li"] == 1:
                for k in range(8): mix.tone(L["t0"] + k * (L["t1"] - L["t0"]) / 8, 1300 + 120 * k, 0.06, 0.04, "pluck")
        dt, dn = DONG[vi]
        for k in range(dn): dong(mix, dt + k * 0.55)
        L3 = vline(vi, 3); a3 = L3["t0"]
        if act == "boo": mix.add(L3["starts"][3], K.word([(0, "u"), (1, "u")], [(0, 700), (1, 500)], 0.35, 0.5, 6), 0.9); mix.boing(L3["starts"][3] + 0.2, 0.35); mix.sweep(L3["starts"][3] + 0.2, 0.4, 600, 1500, 0.1)
        if act == "whee": mix.add(L3["starts"][3], B.word_wee(), 0.8, mouth="kid"); mix.sweep(a3 + 0.8, 1.0, 1400, 300, 0.12)
        if act == "more": mix.add(L3["starts"][3] + 0.4, K.word([(0, "o"), (1, "o")], [(0, 1000), (1, 1300)], 0.3, 0.4, 7), 0.8); mix.pop(L3["t1"], 0.3)
        if act == "dive": mix.sweep(L3["starts"][3], 0.6, 1200, 300, 0.12); mix.poof(L3["starts"][3] + 0.6, 0.45); mix.pop(L3["starts"][3] + 0.7, 0.3)
        if act == "tricks":
            for k in range(3): mix.boing(a3 + 0.4 + k * 0.5, 0.2)
            mix.chime(L3["t1"] - 0.3, (1318.5, 1568.0, 2093.0), 0.08)
        if act == "down":
            for k in range(8): mix.tone(a3 + k * 0.15, 2000 - 120 * k, 0.06, 0.04, "pluck")
        tk = TICK[vi]
        for k in range(int((v1 - tk) / 0.3)): mix.tone(tk + k * 0.3, 1500 if k % 2 == 0 else 1100, 0.05, 0.07, "pluck")
        if vi < FASTV: mix.add(tk + 0.2, B.word_yay(), 0.6, mouth="kid")
    K.groove(mix, OUTRO, TOTAL, 0.5, ["C", "F", "G", "C"])
    mix.add(OUTRO + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.chime(OUTRO + 2.0, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.09)
    return mix.save(path)

MOUTH = {}

# ---------------- drawing ----------------
def make_bg():
    img = B.gradient(W, H, (255, 228, 190), (255, 240, 215)); d = ImageDraw.Draw(img)
    for x in range(0, W, 120): d.rectangle([x, 0, x + 60, 760], fill=(255, 220, 178))
    d.rectangle([0, 760, W, 800], fill=(190, 130, 90), outline=OUTL, width=4)
    d.rectangle([0, 800, W, H], fill=(170, 115, 80))
    for x in range(0, W, 160): d.line([(x, 800), (x - 60, H)], fill=(150, 100, 70), width=4)
    d.ellipse([-200, 900, 900, 1120], fill=(120, 170, 230), outline=OUTL, width=5)          # rug
    # window (night->day doesn't matter: hours)
    d.rounded_rectangle([90, 140, 420, 470], radius=20, fill=(170, 220, 255), outline=OUTL, width=7)
    d.line([(255, 140), (255, 470)], fill=OUTL, width=6); d.line([(90, 305), (420, 305)], fill=OUTL, width=6)
    # picture frame
    d.rectangle([1480, 170, 1780, 400], fill=(255, 255, 255), outline=(170, 115, 80), width=14)
    d.polygon([(1510, 380), (1600, 250), (1690, 380)], fill=(120, 190, 110)); d.ellipse([1690, 200, 1740, 250], fill=(255, 210, 60))
    # the clock
    x0, x1 = CL
    d.rounded_rectangle([x0 + 40, FACE_Y + 120, x1 - 40, FLOOR], radius=16, fill=(160, 95, 55), outline=OUTL, width=7)
    d.rounded_rectangle([CX - 90, FACE_Y + 230, CX + 90, FLOOR - 120], radius=60, fill=(110, 60, 35), outline=OUTL, width=6)
    d.rectangle([x0 + 20, FLOOR - 60, x1 - 20, FLOOR], fill=(140, 80, 45), outline=OUTL, width=6)
    d.rounded_rectangle([x0, TOP_Y, x1, FACE_Y + 190], radius=40, fill=(175, 105, 60), outline=OUTL, width=7)
    d.polygon([(x0 - 10, TOP_Y + 20), (CX, TOP_Y - 70), (x1 + 10, TOP_Y + 20)], fill=(140, 80, 45), outline=OUTL)
    # table + teacup
    d.rectangle([TABLE_X - 130, 800, TABLE_X + 130, 830], fill=(200, 140, 90), outline=OUTL, width=5)
    for x in (TABLE_X - 110, TABLE_X + 95): d.rectangle([x, 830, x + 15, FLOOR], fill=(200, 140, 90), outline=OUTL, width=4)
    return img
BG = make_bg()

def clock_face(d, hour, t, swing=1.0):
    d.ellipse([CX - FACE_R, FACE_Y - FACE_R, CX + FACE_R, FACE_Y + FACE_R], fill=(255, 250, 235), outline=OUTL, width=8)
    for k in range(12):
        a = -math.pi / 2 + k * math.pi / 6; r = FACE_R - 32
        d.text((CX + r * math.cos(a), FACE_Y + r * math.sin(a)), str(12 if k == 0 else k), font=B.font(34), fill=OUTL, anchor="mm")
    ha = -math.pi / 2 + (hour % 12) * math.pi / 6; ma = -math.pi / 2 + t * 0.6
    d.line([(CX, FACE_Y), (CX + 70 * math.cos(ha), FACE_Y + 70 * math.sin(ha))], fill=OUTL, width=12)
    d.line([(CX, FACE_Y), (CX + 110 * math.cos(ma), FACE_Y + 110 * math.sin(ma))], fill=(232, 52, 52), width=7)
    d.ellipse([CX - 14, FACE_Y - 14, CX + 14, FACE_Y + 14], fill=OUTL)
    # pendulum
    a = 0.35 * math.sin(t * math.pi) * swing; px, py = CX + 140 * math.sin(a), FACE_Y + 240 + 140 * math.cos(a)
    d.line([(CX, FACE_Y + 240), (px, py)], fill=(230, 190, 80), width=8); d.ellipse([px - 40, py - 40, px + 40, py + 40], fill=(250, 200, 60), outline=OUTL, width=5)

def mouse(d, x, y, s, t, run=0.0, flip=False, mood="smile", rot=0.0):
    """y = feet."""
    f = -1 if flip else 1; by = y - 45 * s
    tail = [(x - f * 60 * s, by + 10 * s), (x - f * 110 * s, by - 10 * s + 15 * s * math.sin(t * 6)), (x - f * 150 * s, by - 50 * s)]
    d.line(tail, fill=(235, 150, 170), width=max(3, int(7 * s)), joint="curve")
    for k in (-1, 1):
        lx = x + k * 25 * s + 14 * s * math.sin(t * 22 + k) * run
        d.ellipse([lx - 14 * s, y - 12 * s, lx + 14 * s, y + 4 * s], fill=(235, 150, 170), outline=OUTL, width=3)
    d.ellipse([x - 65 * s, by - 45 * s, x + 65 * s, by + 40 * s], fill=(175, 175, 190), outline=OUTL, width=max(3, int(5 * s)))
    hx, hy = x + f * 55 * s, by - 45 * s
    for k in (-1, 1):
        ex = hx + k * 40 * s; d.ellipse([ex - 34 * s, hy - 72 * s, ex + 34 * s, hy - 4 * s], fill=(175, 175, 190), outline=OUTL, width=4)
        d.ellipse([ex - 20 * s, hy - 58 * s, ex + 20 * s, hy - 18 * s], fill=(255, 170, 190))
    d.ellipse([hx - 50 * s, hy - 40 * s, hx + 50 * s, hy + 40 * s], fill=(185, 185, 200), outline=OUTL, width=max(3, int(5 * s)))
    for k in (-1, 1):
        ex = hx + k * 20 * s
        if mood == "wow": d.ellipse([ex - 9 * s, hy - 18 * s, ex + 9 * s, hy + 4 * s], fill=OUTL)
        else: d.ellipse([ex - 8 * s, hy - 14 * s, ex + 8 * s, hy + 4 * s], fill=OUTL)
    d.ellipse([hx + f * 40 * s - 11 * s, hy + 4 * s, hx + f * 40 * s + 11 * s, hy + 22 * s], fill=(240, 110, 140), outline=OUTL, width=2)
    for k in (-1, 1): d.line([(hx + f * 36 * s, hy + 14 * s), (hx + f * 75 * s, hy + 6 * s + k * 14 * s)], fill=OUTL, width=2)
    if mood == "wow": d.ellipse([hx + f * 6 * s - 8 * s, hy + 18 * s, hx + f * 6 * s + 8 * s, hy + 32 * s], fill=OUTL)
    else: d.arc([hx - 12 * s + f * 6 * s, hy + 10 * s, hx + 12 * s + f * 6 * s, hy + 28 * s], 20, 160, fill=OUTL, width=3)

def cheese(d, x, y, s=1.0):
    d.polygon([(x - 50 * s, y + 25 * s), (x + 50 * s, y + 25 * s), (x + 50 * s, y - 25 * s)], fill=(255, 210, 60), outline=OUTL)
    for (a, b, r) in [(10, 5, 8), (30, 15, 6), (25, -8, 5)]: d.ellipse([x + a * s - r * s, y + b * s - r * s, x + a * s + r * s, y + b * s + r * s], fill=(235, 180, 40))

def teacup(d, x, y):
    d.ellipse([x - 80, y + 30, x + 80, y + 50], fill=(255, 255, 255), outline=OUTL, width=4)
    d.chord([x - 60, y - 40, x + 60, y + 45], 0, 180, fill=(255, 255, 255), outline=OUTL, width=5)
    d.ellipse([x - 60, y - 8, x + 60, y + 8], fill=(190, 120, 70), outline=OUTL, width=4)
    d.arc([x + 45, y - 5, x + 95, y + 35], 270, 90, fill=OUTL, width=6)
    for k in range(3): d.ellipse([x - 40 + k * 30, y + 14, x - 28 + k * 30, y + 26], fill=(255, 150, 170))

RIGHT_UP = [(1180, FLOOR), (1150, 760), (1150, 560), (1100, TOP_Y - 20), (CX + 40, TOP_Y - 60)]
def path(pts, u):
    u = clamp(u); n = len(pts) - 1; k = min(n - 1, int(u * n)); f = u * n - k
    return pts[k][0] + (pts[k + 1][0] - pts[k][0]) * f, pts[k][1] + (pts[k + 1][1] - pts[k][1]) * f

def state(t):
    S = dict(mx=1300, my=FLOOR, run=0.0, flip=True, mood="smile", rot=0.0, hour=12, swing=1.0, L=None, banner=None, bt=0,
             papa_jump=0.0, cheese=None, splash=None, cheer=0.0, dong=None, bub=None, show=True)
    if t < HOOK:
        u = clamp(t / 0.85); S["mx"], S["my"] = path(RIGHT_UP, u); S["run"] = 1.0
        if t >= 0.9: S["mood"] = "wow"; S["mx"], S["my"] = CX + 40, TOP_Y - 60 - 60 * math.sin(math.pi * clamp((t - 0.9) / 0.5)); S["hour"] = 1; S["dong"] = (t - 0.9, 1)
        if t >= 1.6:
            u = clamp((t - 1.6) / 0.6); S["mx"], S["my"] = path(list(reversed(RIGHT_UP)), u); S["flip"] = False; S["run"] = 1.0
        S["cheer"] = clamp((t - 2.3) / 0.3); return S
    if t < HOOK + MEET:
        tl = t - HOOK; S["mx"] = 1300 - 900 * ease(clamp((tl - 1.5) / 2.0)) + 900 * ease(clamp((tl - 5.0) / 2.0)); S["run"] = 1.0 if 1.5 < tl < 7.0 else 0.0
        S["flip"] = tl < 5.0; return S
    vi = verse_at(t)
    if vi is None: S["cheer"] = 1.0; S["mx"] = 1250; return S
    n, word, l3, act, banner = VV[vi]; v0, v1 = VT[vi]; S["hour"] = n - 1 if n > 1 else 12
    if t < v0: S["banner"] = banner; S["bt"] = t - (v0 - 3.0); return S
    S["L"] = K.line_at([x for x in LINES if x["v"] == vi], t)
    L1, L3, L4 = vline(vi, 1), vline(vi, 3), vline(vi, 4); dt, dn = DONG[vi]
    if t < L1["t0"]: S["mx"], S["my"] = RIGHT_UP[0]; return S
    if t < L1["t1"]: S["mx"], S["my"] = path(RIGHT_UP, (t - L1["t0"]) / (L1["t1"] - L1["t0"] - 0.2)); S["run"] = 1.0; return S
    top = (CX + 40, TOP_Y - 60)
    S["mx"], S["my"] = top
    if t >= dt - 0.3: S["hour"] = n
    if dt <= t < L3["t0"]:
        S["dong"] = (t - dt, dn); S["mood"] = "wow"; S["my"] = top[1] - 40 * abs(math.sin((t - dt) / 0.55 * math.pi)); return S
    if t < L3["t0"]: return S
    tt = t - L3["t0"]; d3 = L3["t1"] - L3["t0"]; u = clamp(tt / (d3 * 0.7))
    if act == "down":
        S["mx"], S["my"] = path(list(reversed(RIGHT_UP)), u); S["flip"] = False; S["run"] = 1.0 if u < 1 else 0.0
    elif act == "boo":
        bt = L3["starts"][3]
        if t >= bt: S["bub"] = ("BOO!", (232, 52, 52), t - bt); S["papa_jump"] = math.sin(math.pi * clamp((t - bt - 0.2) / 0.6)); S["mood"] = "wow"
    elif act == "whee":
        sl = [top, (1150, TOP_Y + 60), (1240, 560), (1330, 800), (1420, FLOOR)]
        S["mx"], S["my"] = path(sl, u); S["flip"] = True; S["rot"] = 0
        if u > 0: S["bub"] = ("WHEE!", (150, 75, 200), tt)
    elif act == "more":
        lp = [top, (760, TOP_Y - 20), (740, 560), (640, 800), (BARSY_X + 220, FLOOR)]
        S["mx"], S["my"] = path(lp, u); S["flip"] = False; S["run"] = 1.0 if u < 1 else 0.0
        S["cheese"] = max(0.0, 1 - clamp((tt - d3 * 0.7) / 1.2))
        if u >= 1: S["bub"] = ("MORE!", (250, 140, 30), tt - d3 * 0.7)
    elif act == "dive":
        st = L3["starts"][3] - L3["t0"]
        if tt >= st:
            v = clamp((tt - st) / 0.6); S["mx"] = top[0] + (CUP[0] - top[0]) * v; S["my"] = top[1] + (CUP[1] - top[1]) * v - 260 * math.sin(math.pi * v); S["rot"] = 0
            if v >= 1: S["show"] = False; S["splash"] = tt - st - 0.6
    elif act == "tricks":
        S["rot"] = (360 * (tt / 0.5)) % 360 if tt < 1.5 else 0; S["my"] = top[1] - 120 * abs(math.sin(math.pi * tt / 0.5)) if tt < 1.5 else top[1]
        if tt >= 1.5: S["bub"] = ("TA-DA!", (60, 185, 80), tt - 1.5)
    if t >= L4["t0"]:
        if act in ("boo", "tricks"):
            u = clamp((t - L4["t0"]) / (L4["t1"] - L4["t0"] - 0.3)); S["mx"], S["my"] = path(list(reversed(RIGHT_UP)), u); S["flip"] = False; S["run"] = 1.0 if u < 1 else 0
            S["bub"] = None
        elif act == "dive":
            S["show"] = True; S["mx"], S["my"] = CUP[0], CUP[1] - 70 - 40 * abs(math.sin(t * 4)); S["splash"] = None
        if act == "more": S["cheese"] = 0.0
    if t >= TICK[vi]: S["cheer"] = 1.0; S["run"] = 0.0
    return S

def frame(t):
    img = BG.copy(); d = ImageDraw.Draw(img); S = state(t)
    km = B.mouth_at(MOUTH.get("kid"), t)
    clock_face(d, S["hour"], t, 1.0)
    if S["dong"] is not None:
        tt, dn = S["dong"]; k = int(tt / 0.55)
        if k < dn:
            z = 1 - (tt % 0.55) / 0.55; d.arc([CX - FACE_R - 40 * z - 20, FACE_Y - FACE_R - 40 * z - 20, CX + FACE_R + 40 * z + 20, FACE_Y + FACE_R + 40 * z + 20], 200, 340, fill=(255, 200, 60), width=8)
            B.big_text(d, (CX + 360, FACE_Y - 60), "DONG!", 120, (150, 75, 200), z)
        for j in range(min(k + 1, dn)): K.badge(d, CX - 80 * (dn - 1) / 2 + j * 80, FACE_Y + 210, str(j + 1), B.RAINBOW[j % 6], 36, 1.0)
    teacup(d, *CUP)
    cheer = S["cheer"]
    # Papa (jumps on BOO)
    pj = S["papa_jump"]
    B.put(img, "papa", 0.74, PAPA_X, FLOOR + 15 - 160 * pj, arm=170 if pj > 0.1 or cheer > 0.5 else 70, arm_l=-170 if pj > 0.1 or cheer > 0.5 else -40,
          mouth=0.9 if pj > 0.1 else 0, laugh=cheer > 0.5, look=(-14, -10), brows=1 if pj > 0.1 else 0)
    d = ImageDraw.Draw(img)
    if pj > 0.1: B.bubble(d, PAPA_X - 200, 380, "AAH!", (232, 52, 52), 0.8)
    # Barsy (+cheese)
    B.put(img, "kid", 0.76, BARSY_X, FLOOR + 5 - abs(math.sin(t * 7)) * 26 * cheer, mirror=True, arm=150 if cheer > 0.5 or S["cheese"] is not None else 60 + 25 * math.sin(t * 4),
          arm_l=-150 if cheer > 0.5 else -30, mouth=km, laugh=cheer > 0.5 and km < 0.2, look=(14, -10))
    d = ImageDraw.Draw(img)
    if S["cheese"] is not None and S["cheese"] > 0: cheese(d, BARSY_X + 150, 600, 1.2 * S["cheese"])
    K.frog(img, 640, FLOOR + 20 - abs(math.sin(t * 6)) * 24 * cheer, 0.5); d = ImageDraw.Draw(img)
    # mouse
    if S["show"]:
        if S["rot"]:
            Lm = Image.new("RGBA", (400, 400), (0, 0, 0, 0)); mouse(ImageDraw.Draw(Lm), 200, 260, 1.3, t, S["run"], S["flip"], S["mood"])
            Lm = Lm.rotate(S["rot"], resample=Image.BICUBIC, center=(200, 200)); img.paste(Lm, (int(S["mx"] - 200), int(S["my"] - 260)), Lm); d = ImageDraw.Draw(img)
        else: mouse(d, S["mx"], S["my"], 1.3, t, S["run"], S["flip"], S["mood"])
    if S["splash"] is not None and S["splash"] < 0.8:
        tt = S["splash"]
        for k in range(10):
            a = math.pi + k * math.pi / 9; v = 300 + 60 * (k % 3)
            px = CUP[0] + math.cos(a) * v * tt; py = CUP[1] - 10 + math.sin(a) * v * tt * 1.4 + 900 * tt * tt
            d.ellipse([px - 12, py - 12, px + 12, py + 12], fill=(190, 120, 70), outline=OUTL, width=3)
        B.bubble(d, CUP[0], CUP[1] - 230, "SPLASH!", (190, 120, 70), pop(tt, 0.2) * 0.8)
    if S["bub"] is not None:
        txt, col, tt = S["bub"]; B.bubble(d, S["mx"] + (200 if S["mx"] < 1300 else -200), S["my"] - 190, txt, col, pop(tt, 0.25) * 0.8)
    # texts
    if t < HOOK:
        B.rainbow_text(d, W / 2, 100, "HICKORY DICKORY DOCK!", 104, max(0.92, pop(t, 0.3)))
    elif t < HOOK + MEET:
        tl = t - HOOK; B.rainbow_text(d, W / 2, 100, "Hickory Dickory Dock", 104, pop(tl - 0.2, 0.4))
        B.big_text(d, (S["mx"], S["my"] - 230), "Squeak! I'm Mousey!", 60, (150, 75, 200), pop(tl - 2.0, 0.3) * (1 if tl < 7 else 0))
        B.big_text(d, (BARSY_X, 330), "TICK TOCK!", 70, (45, 110, 230), pop(tl - 4.0, 0.3))
    elif S["banner"]:
        z = pop(S["bt"], 0.35) * (1 if S["bt"] < 2.5 else clamp((3.0 - S["bt"]) / 0.5))
        B.big_text(d, (W / 2, 110), S["banner"], 130, B.RAINBOW[(verse_at(t) * 2) % 6], z)
    vi = verse_at(t)
    if vi is not None and S["L"] is None and t >= TICK[vi]:
        B.big_text(d, (W / 2, 110), "TICK TOCK! DANCE!", 110, (232, 52, 52), pop(t - TICK[vi], 0.3))
    if S["L"] is not None: K.karaoke(d, S["L"], t, W, 1030, size=60)
    if t >= OUTRO:
        te = t - OUTRO
        B.rainbow_text(d, W / 2, 100, "Squeak! Great singing!", 110, pop(te, 0.35))
        B.subscribe_button(d, W / 2, 1010, pop(te - 1.2, 0.4)); K.confetti(d, W / 2, 300, te - 0.2, 40)
    if vi is not None:
        for j in range(len(VV)):
            x = 60 + j * 52; d.ellipse([x - 18, 40, x + 18, 76], fill=(255, 215, 60) if j <= vi else (255, 255, 255), outline=OUTL, width=4)
    return B.cinematic(img, vignette=0.08)

def thumbnail(path):
    img = BG.copy(); d = ImageDraw.Draw(img); clock_face(d, 1, 0.3)
    Lm = Image.new("RGBA", (400, 400), (0, 0, 0, 0)); mouse(ImageDraw.Draw(Lm), 200, 300, 1.7, 0.2, 0, True, "wow")
    img.paste(Lm, (CX - 160, TOP_Y - 330), Lm); d = ImageDraw.Draw(img)
    B.big_text(d, (CX + 360, FACE_Y - 40), "DONG!", 130, (150, 75, 200))
    B.put(img, "kid", 0.9, 330, 1080, mirror=True, arm=150, arm_l=-150, mouth=0.8, look=(14, -10)); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 720), "HICKORY DICKORY", 120, (232, 52, 52)); B.big_text(d, (W / 2, 870), "DOCK!", 150, (45, 110, 230))
    B.cinematic(img, vignette=0.1).resize((1280, 720), Image.LANCZOS).save(path, quality=92)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1), [(round(a, 1), round(b, 1)) for a, b in VT])
    K.main(sys.modules[__name__], "hickory_dickory_dock", (W, H))
