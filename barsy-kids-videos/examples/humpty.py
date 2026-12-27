"""Humpty Dumpty — 16:9, ~3 min. A cute egg on a garden wall. Classic verse: he falls, CRACK (cartoon crack, dizzy),
King Papa on a horse tries sticky tape (fails) -> REWIND! Then original rescue verses: Barsy's pillow (BOING back up),
Froggy's trampoline (up to the stars!), Papa's hat (caught!), sing-along, SUPER FAST, and a sweet finale:
Humpty sits in a nest... crack crack crack... a baby chick says PEEP! PD rhyme, original verses/visuals."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import hush as Hh
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1920, 1080
GROUND = 990
WALL = (760, 1160, 610)          # x0, x1, top
HX = 960                         # Humpty's seat
BARSY_X, FROG_X = 330, 1560

A = "Hum ~pty Dum ~pty sat on a wall,"
Bf = "Hum ~pty Dum ~pty had a great fall."
VERSES = [
    dict(kind="classic", bpm=96, banner=None, l=[A, Bf, "All the king's hors ~es and all the king's men", "could ~n't put Hum ~pty to ~geth ~er a ~gain!"]),
    dict(kind="pillow", bpm=96, banner="BARSY TO THE RESCUE!", l=[A, Bf, "Bar ~sy came run ~ning with a big soft pil ~low,", "BOING! Hum ~pty bounced back up on the wall!"]),
    dict(kind="tramp", bpm=96, banner="FROGGY'S TRAMPOLINE!", l=[A, Bf, "Frog ~gy came hop ~ping with a tram ~po ~line,", "BOING BOING! Hum ~pty bounced up to the stars!"]),
    dict(kind="hat", bpm=96, banner="PAPA'S BIG HAT!", l=[A, Bf, "Pa ~pa came run ~ning and he caught him in his hat,", "Hum ~pty said thank you, and that was that!"]),
    dict(kind="pillow", bpm=96, banner="SING ALONG!", l=[A, Bf, "Bar ~sy came run ~ning with a big soft pil ~low,", "BOING! Hum ~pty bounced back up on the wall!"]),
    dict(kind="hat", bpm=96, banner="SING WITH PAPA!", l=[A, Bf, "Pa ~pa came run ~ning and he caught him in his hat,", "Hum ~pty said thank you, and that was that!"]),
    dict(kind="tramp", bpm=72, banner="SUPER SLOW...", l=[A, Bf, "Frog ~gy came hop ~ping with a tram ~po ~line,", "BOING BOING! Hum ~pty bounced up to the stars!"]),
    dict(kind="pillow", bpm=96, banner="ONE MORE TIME!", l=[A, Bf, "Bar ~sy and Frog ~gy held a big soft pil ~low,", "BOING! Hum ~pty did a flip back on the wall!"]),
    dict(kind="tramp", bpm=96, banner="EVERYBODY SING!", l=[A, Bf, "Frog ~gy came hop ~ping with a tram ~po ~line,", "BOING BOING! Hum ~pty bounced up to the stars!"]),
    dict(kind="tramp", bpm=150, banner="SUPER FAST!", l=[A, Bf, "Frog ~gy came hop ~ping with a tram ~po ~line,", "BOING BOING! Hum ~pty bounced up to the stars!"]),
    dict(kind="hat", bpm=180, banner="SUPER SUPER FAST!", l=[A, Bf, "Pa ~pa came run ~ning and he caught him in his hat,", "Hum ~pty said thank you, and that was that!"]),
    dict(kind="nest", bpm=88, banner="SHHH... A NEST!", l=["Hum ~pty Dum ~pty sat in a nest,", "Hum ~pty Dum ~pty took a lit ~tle rest.", "Then crack, crack, crack! What could it be?", "A ba ~by chick said PEEP to me!"]),
]
CONT = [["C5", "C5", "E5", "E5", "G5", "G5", "E5", "C5"], ["D5", "D5", "F5", "F5", "A5", "G5", "F5", "D5"],
        ["E5", "E5", "G5", "G5", "A5", "G5", "F5", "E5", "D5", "E5"], ["G4", "C5", "D5", "E5", "D5", "C5", "D5", "C5"]]
CH = [["C", "F"], ["G", "C"], ["F", "C"], ["G", "C"]]

def fit(cont, n):
    return [cont[min(len(cont) - 1, round(i * (len(cont) - 1) / max(1, n - 1)))] for i in range(n)]

def durs(n):
    d = [1.0 if i % 3 == 2 else 0.5 for i in range(n)]; d[-1] = 0; d[-1] = max(1.5, 8 - sum(d)); return d

HOOK, MEET = 5.0, 6.0
LINES = []; VT = []
t = HOOK + MEET
REW = None
for vi, V in enumerate(VERSES):
    if V["banner"]: t += 3.0
    beat = 60 / V["bpm"]; v0 = t
    for li, tx in enumerate(V["l"]):
        n = len(tx.split()); L = K.line(tx, fit(CONT[li], n), durs(n), t, beat, rest=0.3, v=vi, li=li)
        LINES.append(L); t = L["t1"]
    VT.append((v0, t))
    if V["kind"] == "classic": REW = t; t += 3.5
OUTRO = t + 0.5; TOTAL = OUTRO + 10.0

def verse_at(t):
    for vi, (a, b) in enumerate(VT):
        if a - 3.0 <= t < b: return vi
    return None

def vline(vi, li): return next(x for x in LINES if x["v"] == vi and x["li"] == li)
def tok_t(L, word):
    for s, tk in zip(L["starts"], L["tokens"]):
        if tk.strip(",.!").upper().startswith(word.upper()): return s
    return L["t0"]

# ---------------- audio ----------------
def crack_snd():
    n = int(0.25 * K.SR); x = np.random.RandomState(5).randn(n) * np.exp(-np.arange(n) / K.SR * 30)
    return np.concatenate([x, np.zeros(int(0.05 * K.SR)), x * 0.7, np.zeros(int(0.04 * K.SR)), x * 0.5])

def build_audio(path):
    mix = B.Mixer(TOTAL)
    mix.sweep(0.3, 0.8, 1200, 300, 0.15); mix.add(0.35, B.word_wee(), 0.8, mouth="kid")
    mix.add(1.15, crack_snd(), 0.6); mix.boing(1.2, 0.3); mix.add(2.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    K.groove(mix, 2.0, HOOK + MEET, 60 / 96, ["C", "G", "F", "G"], gain=0.8)
    for vi, V in enumerate(VERSES):
        v0, v1 = VT[vi]; beat = 60 / V["bpm"]
        if V["banner"]:
            mix.riser(v0 - 3.0, 1.0, 0.13); mix.chime(v0 - 2.0, (783.99, 1046.5, 1318.5), 0.09)
            K.groove(mix, v0 - 1.4, v0, beat, ["G"], gain=0.5)
        style = "soft" if V["kind"] == "nest" else "bouncy"
        for L in [x for x in LINES if x["v"] == vi]:
            K.groove(mix, L["t0"], L["t1"], beat, CH[L["li"]], style, 0.85)
            K.sing(mix, L, 0.9, inst="toy" if V["kind"] != "nest" else "glock", seed=vi * 30 + L["li"] * 5)
            if V["banner"] in ("SING ALONG!", "SING WITH PAPA!", "EVERYBODY SING!"): K.sing(mix, L, 0.35 if V["banner"] != "SING WITH PAPA!" else 0.6, pitch=0.5, inst=None, seed=77, mouth="papa")
        L1, L2, L3 = vline(vi, 1), vline(vi, 2), vline(vi, 3)
        if V["kind"] == "nest":
            for w in range(3):
                st = L2["starts"][1 + w]; mix.add(st, crack_snd()[: int(0.12 * K.SR)], 0.5)
            mix.pop(tok_t(L3, "PEEP"), 0.5); mix.add(tok_t(L3, "PEEP"), K.word([(0, "i"), (1, "i")], [(0, 1500), (1, 1250)], 0.22, 0.4, 4), 0.8)
            mix.chime(tok_t(L3, "PEEP") + 0.3, (1046.5, 1318.5, 1568.0, 2093.0), 0.08)
            continue
        slip = tok_t(L1, "great"); mix.sweep(slip, 0.4, 900, 400, 0.08); mix.add(slip + 0.2, B.word_wow(), 0.6, mouth="kid")
        if V["kind"] == "classic":
            mix.sweep(L2["t0"], 0.6, 1100, 250, 0.14); mix.add(L2["t0"] + 0.6, crack_snd(), 0.7); mix.thud(L2["t0"] + 0.6, 0.5)
            for k in range(6): mix.tone(L2["t0"] + 1.5 + k * 0.3, [392, 330][k % 2], 0.12, 0.05, "pluck")   # hooves
            mix.add(L3["t0"] + 1.0, crack_snd()[: int(0.1 * K.SR)], 0.4); mix.add(L3["t1"] - 1.2, crack_snd(), 0.5)
        else:
            mix.sweep(L3["t0"], 0.5, 1100, 300, 0.12); mix.boing(L3["t0"] + 0.5, 0.35)
            if V["kind"] == "tramp": mix.sweep(L3["t0"] + 0.6, 1.0, 400, 1800, 0.1); mix.chime(L3["t0"] + 1.5, (1568.0, 2093.0, 2637.0), 0.06)
            if V["kind"] == "hat": mix.pop(L3["t0"] + 0.5, 0.4); mix.add(tok_t(L3, "thank"), B.word_yay(), 0.6, mouth="kid")
            mix.add(v1 - 0.3, B.word_yay(), 0.8, mouth="kid")
    for k in range(10): mix.scratch(REW + k * 0.3, 0.06)
    mix.sweep(REW, 3.0, 1600, 300, 0.06)
    K.groove(mix, OUTRO, TOTAL, 0.6, ["C", "F", "G", "C"])
    mix.add(OUTRO + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.chime(OUTRO + 2.0, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.09)
    return mix.save(path)

MOUTH = {}

# ---------------- drawing ----------------
def make_bg(night=False):
    img = B.gradient(W, H, (125, 200, 250), (215, 240, 255)); d = ImageDraw.Draw(img)
    K.cloud(d, 260, 130, 0.9); K.cloud(d, 1500, 100, 0.7)
    # far castle (king!)
    cx = 1640; d.rectangle([cx - 160, 360, cx + 160, 640], fill=(200, 195, 220), outline=OUTL, width=5)
    for x in (cx - 190, cx + 130):
        d.rectangle([x, 300, x + 60, 640], fill=(185, 180, 210), outline=OUTL, width=5)
        d.polygon([(x - 10, 300), (x + 30, 220), (x + 70, 300)], fill=(150, 90, 200), outline=OUTL)
    d.rounded_rectangle([cx - 40, 540, cx + 40, 640], radius=30, fill=(120, 90, 70), outline=OUTL, width=4)
    d.ellipse([-300, 560, 1000, 1000], fill=(150, 210, 120)); d.ellipse([900, 590, 2300, 1000], fill=(140, 200, 110))
    d.rectangle([0, 900, W, H], fill=(125, 195, 90))
    K.grass(d, W, 905); K.flowers(d, W, 940, 1070, seed=4, n=30)
    # wall
    x0, x1, y = WALL
    d.rectangle([x0, y, x1, GROUND], fill=(200, 110, 80), outline=OUTL, width=7)
    for r in range(8):
        yy = y + r * 48
        for c in range(7):
            xx = x0 + c * 80 - (40 if r % 2 else 0); xa, xb = max(x0 + 4, xx + 4), min(x1 - 4, xx + 76)
            if xb - xa > 10: d.rectangle([xa, yy + 4, xb, yy + 44], outline=(170, 85, 60), width=4)
    d.rectangle([x0 - 20, y - 24, x1 + 20, y + 8], fill=(180, 180, 190), outline=OUTL, width=6)
    return img
BG = make_bg()

def humpty(img, x, base, s, t, mood="smile", crack=0.0, kick=0.0, rot=0.0, arms_up=False, tape=0.0):
    """cute egg, `base` = bottom of the shell (legs hang below)."""
    S = int(420 * s); L = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(L); c = S / 2
    w, h = 150 * s, 190 * s; cy = c - 10 * s
    lw = max(3, int(6 * s))
    for sx in (-1, 1):   # legs
        a = 0.5 * math.sin(t * 9 + sx) * kick
        lx = c + sx * 45 * s; ly = cy + h * 0.85
        fx = lx + 30 * s * math.sin(a) * sx; fy = ly + 70 * s * math.cos(a)
        d.line([(lx, ly), (fx, fy)], fill=OUTL, width=max(3, int(12 * s)))
        d.ellipse([fx - 30 * s + sx * 10 * s, fy - 12 * s, fx + 30 * s + sx * 10 * s, fy + 14 * s], fill=(232, 52, 52), outline=OUTL, width=lw)
    for sx in (-1, 1):   # arms
        ang = (-140 if arms_up else -20) + 20 * math.sin(t * 6 + sx)
        ax = c + sx * w * 0.9; ay = cy + 10 * s
        hx = ax + sx * 70 * s * math.cos(math.radians(ang)); hy = ay + 70 * s * math.sin(math.radians(ang)) * -1 * (1 if arms_up else -1)
        d.line([(ax, ay), (hx, hy)], fill=OUTL, width=max(3, int(10 * s)))
        d.ellipse([hx - 16 * s, hy - 16 * s, hx + 16 * s, hy + 16 * s], fill=(255, 255, 255), outline=OUTL, width=lw)
    d.ellipse([c - w, cy - h, c + w, cy + h], fill=(255, 250, 235), outline=OUTL, width=lw)
    d.chord([c - w, cy - h * 0.1, c + w, cy + h], 0, 180, fill=(120, 170, 240))            # pants
    d.ellipse([c - w, cy - h, c + w, cy + h], outline=OUTL, width=lw)
    d.line([(c - w * 0.97, cy + h * 0.2), (c + w * 0.97, cy + h * 0.2)], fill=OUTL, width=lw)
    d.polygon([(c, cy + h * 0.2), (c - 34 * s, cy + h * 0.08), (c - 34 * s, cy + h * 0.32)], fill=(232, 52, 52), outline=OUTL)  # bow tie
    d.polygon([(c, cy + h * 0.2), (c + 34 * s, cy + h * 0.08), (c + 34 * s, cy + h * 0.32)], fill=(232, 52, 52), outline=OUTL)
    ey = cy - h * 0.3
    for sx in (-1, 1):
        ex = c + sx * 42 * s
        if mood == "dizzy":
            d.line([(ex - 14 * s, ey - 14 * s), (ex + 14 * s, ey + 14 * s)], fill=OUTL, width=lw); d.line([(ex - 14 * s, ey + 14 * s), (ex + 14 * s, ey - 14 * s)], fill=OUTL, width=lw)
        elif mood == "sleep":
            d.arc([ex - 16 * s, ey - 10 * s, ex + 16 * s, ey + 14 * s], 200, 340, fill=OUTL, width=lw)
        else:
            d.ellipse([ex - 18 * s, ey - 24 * s, ex + 18 * s, ey + 24 * s], fill=(255, 255, 255), outline=OUTL, width=lw)
            d.ellipse([ex - 9 * s, ey - 10 * s, ex + 9 * s, ey + 14 * s], fill=OUTL)
        d.ellipse([c + sx * 75 * s - 18 * s, cy - h * 0.08 - 10 * s, c + sx * 75 * s + 18 * s, cy - h * 0.08 + 10 * s], fill=(255, 160, 170))
    my = cy - h * 0.05
    if mood in ("wow", "dizzy"): d.ellipse([c - 16 * s, my - 6 * s, c + 16 * s, my + 26 * s], fill=OUTL)
    elif mood == "sleep": d.arc([c - 18 * s, my, c + 18 * s, my + 16 * s], 20, 160, fill=OUTL, width=lw)
    else: d.chord([c - 34 * s, my - 14 * s, c + 34 * s, my + 30 * s], 0, 180, fill=OUTL)
    if crack > 0:   # zig-zag crack (cartoon, nothing breaks off)
        pts = []; n = 8
        for k in range(n + 1):
            xx = c - w * 0.95 + 2 * w * 0.95 * k / n * crack; pts.append((xx, cy - h * 0.55 + (22 * s if k % 2 else -10 * s)))
        d.line(pts, fill=OUTL, width=max(3, int(7 * s)))
    if tape > 0:
        for k, (dx, dy, a) in enumerate([(-40, -60, 30), (30, -40, -25), (0, 40, 10)]):
            if tape > k / 3:
                T = Image.new("RGBA", (int(130 * s), int(34 * s)), (255, 240, 150, 220)); T = T.rotate(a, expand=True)
                L.alpha_composite(T, (int(c + dx * s - T.width / 2), int(cy + dy * s - T.height / 2)))
    if rot: L = L.rotate(rot, resample=Image.BICUBIC)
    img.paste(L, (int(x - c), int(base - (cy + h - c) - c)), L)

def chick(d, x, base, s, t):
    r = 70 * s; cy = base - r
    d.ellipse([x - r, cy - r, x + r, cy + r], fill=(255, 225, 70), outline=OUTL, width=5)
    for sx in (-1, 1):
        a = 0.4 * math.sin(t * 14) * sx
        d.ellipse([x + sx * r * 0.8 - 26 * s, cy - 10 * s - 30 * s * a, x + sx * r * 0.8 + 26 * s, cy + 40 * s - 30 * s * a], fill=(250, 200, 40), outline=OUTL, width=4)
        d.ellipse([x + sx * 26 * s - 10 * s, cy - 30 * s, x + sx * 26 * s + 10 * s, cy - 6 * s], fill=OUTL)
    d.polygon([(x - 18 * s, cy + 2 * s), (x + 18 * s, cy + 2 * s), (x, cy + 24 * s)], fill=(250, 140, 30), outline=OUTL)
    d.polygon([(x - r * 0.7, cy - r * 0.55), (x - r * 0.35, cy - r * 1.15), (x, cy - r * 0.6), (x + r * 0.35, cy - r * 1.15), (x + r * 0.7, cy - r * 0.55)],
              fill=(255, 250, 235), outline=OUTL)   # shell cap

def nest(d, x, y):
    d.ellipse([x - 170, y - 50, x + 170, y + 40], fill=(160, 110, 60), outline=OUTL, width=6)
    for k in range(14):
        a = k * 0.45; d.arc([x - 165 + k * 22 - 40, y - 45, x - 165 + k * 22 + 40, y + 10], 180 + a * 10, 330, fill=(120, 80, 40), width=5)

def pillow(d, x, y, sq=0.0):
    w, h = 190 * (1 + 0.25 * sq), 70 * (1 - 0.35 * sq)
    d.rounded_rectangle([x - w, y - h, x + w, y + h], radius=60, fill=(170, 200, 255), outline=OUTL, width=6)
    for sx in (-1, 1):
        for sy in (-1, 1): d.ellipse([x + sx * w - 20, y + sy * h - 20, x + sx * w + 20, y + sy * h + 20], fill=(170, 200, 255), outline=OUTL, width=4)

def trampoline(d, x, y, sq=0.0):
    for sx in (-1, 1): d.line([(x + sx * 170, y), (x + sx * 200, y + 90)], fill=OUTL, width=10)
    d.ellipse([x - 200, y - 30 + 30 * sq, x + 200, y + 30 + 30 * sq], fill=(60, 60, 80), outline=(232, 52, 52), width=14)

def crown(d, x, y, s):
    w = 70 * s
    d.polygon([(x - w, y), (x - w, y - 60 * s), (x - w / 2, y - 25 * s), (x, y - 70 * s), (x + w / 2, y - 25 * s), (x + w, y - 60 * s), (x + w, y)],
              fill=(255, 205, 50), outline=OUTL)
    for k in (-1, 0, 1): d.ellipse([x + k * w * 0.6 - 8 * s, y - 22 * s, x + k * w * 0.6 + 8 * s, y - 6 * s], fill=(232, 52, 52))

def top_hat(d, x, y, s):
    d.rectangle([x - 90 * s, y - 150 * s, x + 90 * s, y], fill=(50, 50, 70), outline=OUTL, width=5)
    d.rectangle([x - 90 * s, y - 40 * s, x + 90 * s, y - 15 * s], fill=(232, 52, 52))
    d.ellipse([x - 140 * s, y - 20 * s, x + 140 * s, y + 20 * s], fill=(50, 50, 70), outline=OUTL, width=5)

SEAT = WALL[2] + 30   # Humpty base when sitting on the wall

def state(t):
    S = dict(hx=HX, hb=SEAT, mood="smile", crack=0.0, kick=0.6, rot=0.0, up=False, tape=0.0, show=True,
             res=None, rx=None, sq=0.0, horse=None, chick=None, nest=False, L=None, banner=None, bt=0, cheer=0.0, papa=None, rew=None)
    if t < HOOK:
        u = clamp((t - 0.3) / 0.85)
        S["hb"] = SEAT + (GROUND + 10 - SEAT) * u * u; S["rot"] = -30 * u; S["mood"] = "wow" if u < 1 else "dizzy"
        S["crack"] = clamp((t - 1.15) / 0.2); S["cheer"] = clamp((t - 2.2) / 0.3); return S
    if t < HOOK + MEET: S["cheer"] = 0.4; return S
    if REW <= t < REW + 3.5:
        u = ease(clamp((t - REW - 0.3) / 2.4))
        S["hb"] = GROUND + 10 + (SEAT - GROUND - 10) * u; S["crack"] = 1 - u; S["mood"] = "dizzy" if u < 0.5 else "wow"; S["rot"] = -30 * (1 - u)
        S["rew"] = t - REW; return S
    vi = verse_at(t)
    if vi is None:
        S["cheer"] = 1.0 if t >= OUTRO else 0.0; S["chick"] = 0.0 if t >= OUTRO else None; S["nest"] = t >= OUTRO; S["show"] = t < OUTRO
        S["papa"] = 1500 if t >= OUTRO else None; return S
    V = VERSES[vi]; v0, v1 = VT[vi]
    if t < v0:
        S["banner"] = V["banner"]; S["bt"] = t - (v0 - 3.0); S["nest"] = V["kind"] == "nest"; S["cheer"] = 0.5
        if V["kind"] == "nest": S["mood"] = "sleep"
        return S
    L = K.line_at([x for x in LINES if x["v"] == vi], t) or vline(vi, 3); S["L"] = L
    L1, L2, L3 = vline(vi, 1), vline(vi, 2), vline(vi, 3)
    if V["kind"] == "nest":
        S["nest"] = True; S["mood"] = "sleep"; S["kick"] = 0.0
        if t >= L2["t0"]: S["crack"] = clamp((t - L2["starts"][1]) / (L2["starts"][4] - L2["starts"][1])); S["mood"] = "wow"
        pt = tok_t(L3, "PEEP") - 0.6
        if t >= pt: S["show"] = False; S["chick"] = t - pt; S["cheer"] = 1.0
        return S
    slip = tok_t(L1, "great")
    if slip <= t < L2["t0"]:   # slipped: hanging from the edge
        S["hb"] = SEAT + 150; S["up"] = True; S["mood"] = "wow"; S["kick"] = 1.6; S["hx"] = HX + 60
    if V["kind"] == "classic":
        if t >= L2["t0"]:
            u = clamp((t - L2["t0"]) / 0.6); S["hx"] = HX + 60; S["hb"] = SEAT + 150 + (GROUND + 10 - SEAT - 150) * u * u
            S["mood"] = "wow" if u < 1 else "dizzy"; S["crack"] = clamp((t - L2["t0"] - 0.6) / 0.15); S["rot"] = -25 * u; S["kick"] = 0.3
            k = ease(clamp((t - L2["t0"] - 1.4) / 2.5)); S["horse"] = -400 + (720 + 400) * k; S["papa"] = "king"
        if t >= L3["t0"]:
            S["tape"] = clamp((t - L3["t0"] - 0.6) / 1.5)
            if t > L3["t1"] - 1.2: S["tape"] = 0.0; S["crack"] = 1.0
        return S
    # rescue verses
    kind = V["kind"]; land = L3["t0"]
    if t >= L2["t0"]:
        k = ease(clamp((t - L2["t0"]) / 1.6))
        S["res"] = kind
        if kind == "pillow": S["rx"] = -300 + (HX + 60 + 300) * k
        elif kind == "tramp": S["rx"] = FROG_X + 200 - (FROG_X + 200 - HX - 60) * k
        else: S["rx"] = W + 200 - (W + 200 - HX - 360) * k
        if t < land: S["hb"] = SEAT + 150; S["up"] = True; S["mood"] = "wow"; S["kick"] = 1.6; S["hx"] = HX + 60
    if t >= land:
        tt = t - land; S["hx"] = HX + 60
        if kind == "pillow":
            if tt < 0.5: S["hb"] = SEAT + 150 + (GROUND - 80 - SEAT - 150) * (tt / 0.5) ** 2; S["mood"] = "wow"
            elif tt < 1.6:
                u = (tt - 0.5) / 1.1; S["sq"] = clamp(1 - u * 4); S["hb"] = (GROUND - 80) + (SEAT - GROUND + 80) * u - 260 * math.sin(math.pi * u)
                S["hx"] = HX + 60 - 60 * u; S["mood"] = "smile"; S["up"] = True
            else: S["hx"] = HX; S["hb"] = SEAT; S["up"] = True; S["cheer"] = 1.0
        elif kind == "tramp":
            if tt < 0.5: S["hb"] = SEAT + 150 + (GROUND - 90 - SEAT - 150) * (tt / 0.5) ** 2; S["mood"] = "wow"
            elif tt < 2.0:
                u = (tt - 0.5) / 1.5; S["sq"] = clamp(1 - u * 5); S["hb"] = (GROUND - 90) - 1400 * ease(u); S["up"] = True; S["rot"] = 360 * u
            elif t < L3["t1"] - 1.2: S["hb"] = -300; S["cheer"] = 1.0
            else:
                u = clamp((t - (L3["t1"] - 1.2)) / 1.0); S["hx"] = HX; S["hb"] = -300 + (SEAT + 300) * ease(u); S["up"] = True; S["cheer"] = 1.0
        elif kind == "hat":
            if tt < 0.5: S["hb"] = SEAT + 150 + (GROUND - 300 - SEAT - 150) * (tt / 0.5) ** 2; S["mood"] = "wow"; S["hx"] = HX + 60 + 140 * (tt / 0.5)
            elif t < L3["t1"] - 1.0: S["hx"] = HX + 200; S["hb"] = GROUND - 330; S["mood"] = "smile"; S["up"] = True; S["cheer"] = 1.0; S["inhat"] = True
            else:
                u = clamp((t - (L3["t1"] - 1.0)) / 0.8); S["hx"] = HX + 200 - 200 * u; S["hb"] = GROUND - 330 + (SEAT - GROUND + 330) * ease(u); S["up"] = True; S["cheer"] = 1.0
    if kind == "hat" and t >= L2["t0"]: S["papa"] = "hat"
    return S

def frame(t):
    img = BG.copy(); d = ImageDraw.Draw(img); S = state(t)
    km = B.mouth_at(MOUTH.get("kid"), t); pm = B.mouth_at(MOUTH.get("papa"), t)
    K.sun(d, 1780, 150, 75, t, closed=S["nest"])
    vi = verse_at(t); V = VERSES[vi] if vi is not None else None
    stars = (V is not None and V["kind"] == "tramp" and S["L"] is not None and S["L"]["li"] == 3)
    if stars:
        for k in range(14):
            rnd = random.Random(k); B.star(d, rnd.uniform(100, 1800), rnd.uniform(40, 300), 16 + 6 * math.sin(t * 5 + k), (255, 220, 60))
    if S["nest"]: nest(d, HX, SEAT - 10)
    # rescue props under the wall
    if S["res"] == "pillow": pillow(d, S["rx"], GROUND - 40, S["sq"])
    if S["res"] == "tramp": trampoline(d, S["rx"], GROUND - 100, S["sq"])
    cheer = S["cheer"]
    # Barsy
    run = S["res"] == "pillow"; bx = S["rx"] - 230 if run else BARSY_X
    if not run or bx < BARSY_X: bx = BARSY_X if not run else bx
    B.put(img, "kid", 0.74, bx, GROUND + 5 - abs(math.sin(t * 7)) * 26 * cheer, mirror=True,
          arm=150 if cheer > 0.5 or S["up"] else 60 + 25 * math.sin(t * 4), arm_l=-150 if cheer > 0.5 or S["up"] else -30,
          mouth=km, laugh=cheer > 0.5 and km < 0.2, look=(12, -10), brows=1 if S["up"] and cheer < 0.5 else 0)
    # Froggy
    fx = S["rx"] + 230 if S["res"] == "tramp" else FROG_X
    K.frog(img, fx, GROUND + 5 - abs(math.sin(t * 6)) * 24 * (cheer + (1 if S["res"] == "tramp" else 0)), 0.55)
    d = ImageDraw.Draw(img)
    # King Papa on a horse / Papa with the hat / outro Papa
    if S["horse"] is not None:
        hxp = S["horse"]; Hh.beast(d, "horse", hxp, GROUND + 5, 0.75, t * (1 if hxp < 700 else 0))
        hy = GROUND + 5 - 300 * 0.75
        B.put(img, "papa", 0.5, hxp - 40, hy + 30, arm=100, arm_l=-60, mouth=pm, look=(14, 0)); d = ImageDraw.Draw(img)
        crown(d, hxp - 40, B.head_y(0.5, hy + 30) - 120, 0.9)
    if S["papa"] == "hat":
        px = S["rx"] if S["rx"] is not None else HX + 360
        B.put(img, "papa", 0.72, px, GROUND + 15, arm=165, arm_l=-165, mouth=pm, look=(-14, -14)); d = ImageDraw.Draw(img)
        if not S.get("inhat"): top_hat(d, px - 160, GROUND - 330 + 90, 1.0)
    if S["papa"] == 1500:
        B.put(img, "papa", 0.7, 1300, GROUND + 15, arm=150, arm_l=-150, laugh=True); d = ImageDraw.Draw(img)
    # Humpty
    if S["show"]:
        humpty(img, S["hx"], S["hb"], 0.8, t, S["mood"], S["crack"], S["kick"], S["rot"], S["up"], S["tape"]); d = ImageDraw.Draw(img)
        if S.get("inhat"): top_hat(d, S["hx"], GROUND - 330 + 90, 1.0)
        if S["up"] and S["mood"] == "wow" and S["hb"] > SEAT + 100 and S["hb"] < SEAT + 200:
            for sx in (-1, 1): d.ellipse([S["hx"] + sx * 60 - 16, SEAT - 30 - 16, S["hx"] + sx * 60 + 16, SEAT - 30 + 16], fill=(255, 255, 255), outline=OUTL, width=4)
            B.bubble(d, S["hx"] + 260, SEAT - 120, "Uh-oh!", (232, 52, 52), 0.7)
        if S["mood"] == "dizzy":
            for k in range(3):
                a = t * 6 + k * 2.09; B.star(d, S["hx"] + 110 * math.cos(a), S["hb"] - 330 + 22 * math.sin(a), 18, (255, 215, 60))
        if S["mood"] == "sleep" and S["L"] is not None and S["L"]["li"] < 2:
            for k in range(3):
                zz = ((t * 0.5 + k / 3) % 1); d.text((S["hx"] + 120 + 50 * zz, S["hb"] - 330 - 160 * zz), "z", font=B.font(int(44 + 30 * zz)), fill=(90, 120, 220), stroke_width=3, stroke_fill=(255, 255, 255))
    if S["chick"] is not None:
        tc = S["chick"]; nest_y = SEAT - 10
        if S["show"] is False and tc < 0.4:
            for k in range(8):
                a = k * 0.785; r = 80 + 400 * tc; d.polygon([(HX + r * math.cos(a), nest_y - 120 + r * math.sin(a)), (HX + r * math.cos(a) + 30, nest_y - 110 + r * math.sin(a)), (HX + r * math.cos(a) + 10, nest_y - 90 + r * math.sin(a))], fill=(255, 250, 235), outline=OUTL)
        chick(d, HX, nest_y - 10 - abs(math.sin(t * 5)) * 30, 1.2, t)
        if 0.6 < tc < 3.0 and t < OUTRO: B.bubble(d, HX + 230, nest_y - 260, "PEEP!", (250, 140, 30), pop(tc - 0.6, 0.25) * 0.9 if t < OUTRO else 0.8)
    # texts
    if t < HOOK:
        B.rainbow_text(d, W / 2, 110, "HUMPTY DUMPTY!", 130, max(0.92, pop(t, 0.3)))
        if t > 1.2: B.bubble(d, HX + 260, 700, "CRACK!", (232, 52, 52), pop(t - 1.2, 0.25) * 0.9)
    elif t < HOOK + MEET:
        tl = t - HOOK; B.rainbow_text(d, W / 2, 110, "Humpty Dumpty", 120, pop(tl - 0.2, 0.4))
        B.bubble(d, HX + 250, SEAT - 300, "Hi! I'm Humpty!", (45, 110, 230), pop(tl - 1.2, 0.3) * 0.8)
    elif S["banner"]:
        z = pop(S["bt"], 0.35) * (1 if S["bt"] < 2.5 else clamp((3.0 - S["bt"]) / 0.5))
        B.big_text(d, (W / 2, 260), S["banner"], 130, B.RAINBOW[(vi * 2) % 6], z)
    elif S["rew"] is not None:
        rw = S["rew"]
        for y in range(0, H, 90): d.line([(0, y + (rw * 400) % 90), (W, y + (rw * 400) % 90)], fill=(255, 255, 255), width=3)
        B.big_text(d, (W / 2, 220), "REWIND!", 170, (45, 110, 230), pop(rw, 0.25))
        B.bubble(d, 420, 520, "Let's try again!", (60, 185, 80), pop(rw - 0.6, 0.3) * 0.85)
    if S["L"] is not None: K.karaoke(d, S["L"], t, W, 1030, size=60)
    if t >= OUTRO:
        te = t - OUTRO
        B.rainbow_text(d, W / 2, 230, "Peep peep! Great singing!", 106, pop(te, 0.35))
        B.subscribe_button(d, W / 2, 400, pop(te - 1.2, 0.4)); K.confetti(d, W / 2, 300, te - 0.2, 40)
    if vi is not None:
        for j in range(len(VERSES)):
            x = 60 + j * 52; d.ellipse([x - 18, 40, x + 18, 76], fill=(255, 215, 60) if j <= vi else (255, 255, 255), outline=OUTL, width=4)
    return B.cinematic(img, vignette=0.08)

def thumbnail(path):
    img = BG.copy(); d = ImageDraw.Draw(img)
    humpty(img, HX + 80, SEAT + 200, 1.15, 0.3, "wow", 0.6, 1.6, -12, True); d = ImageDraw.Draw(img)
    B.put(img, "kid", 0.9, 300, 1080, mirror=True, arm=150, arm_l=-150, mouth=0.8, look=(14, -8)); d = ImageDraw.Draw(img)
    pillow(d, HX + 80, GROUND - 30)
    B.big_text(d, (W / 2 + 80, 140), "HUMPTY", 160, (232, 52, 52)); B.big_text(d, (W / 2 + 80, 300), "DUMPTY!", 160, (45, 110, 230))
    B.bubble(d, 1560, 560, "Uh-oh!", (232, 52, 52), 1.1)
    B.cinematic(img, vignette=0.1).resize((1280, 720), Image.LANCZOS).save(path, quality=92)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1), [(round(a, 1), round(b, 1)) for a, b in VT], "REW", round(REW, 1))
    K.main(sys.modules[__name__], "humpty_dumpty", (W, H))
