"""Itsy Bitsy Spider — 16:9, ~3:20. Six passes: itsy bitsy / BIG fat (slow, low) / teeny tiny (fast, high) /
Froggy's turn (role swap: spider watches with an umbrella) / sing along with Papa / SUPER FAST. PD song, original visuals."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1920, 1080
PIPE_X, PIPE_TOP, PIPE_BOT = 1085, 150, 830
MOUTH_XY = (1215, 868); PUDDLE = (1300, 985)
BARSY_X, FROG_X, GROUND = 300, 1640, 975

VERSES = [  # (kind, bpm, pitch, banner, climber, scale, subject words for line 1 / line 4)
    dict(kind="itsy", bpm=112, pitch=1.0, banner=None, who="spider", s=1.35, a="its ~y bits ~y spi ~der", verb="climbed"),
    dict(kind="big", bpm=88, pitch=0.75, banner="BIG FAT SPIDER!", who="spider", s=2.5, a="BIG fat hai ~ry spi ~der", verb="climbed"),
    dict(kind="tiny", bpm=140, pitch=1.45, banner="TEENY TINY SPIDER!", who="spider", s=0.6, a="tee ~ny ti ~ny spi ~der", verb="climbed"),
    dict(kind="frog", bpm=112, pitch=1.15, banner="FROGGY'S TURN!", who="frog", s=1.0, a="jum ~py jum ~py Frog ~gy", verb="hopped"),
    dict(kind="along", bpm=112, pitch=1.0, banner="SING ALONG!", who="spider", s=1.35, a="its ~y bits ~y spi ~der", verb="climbed"),
    dict(kind="fast", bpm=172, pitch=1.12, banner="SUPER FAST!", who="spider", s=1.35, a="its ~y bits ~y spi ~der", verb="climbed"),
]
M1 = ["G4", "C5", "C5", "C5", "D5", "E5", "E5", "E5", "D5", "C5", "D5", "E5", "C5"]
M2 = ["E5", "E5", "F5", "G5", "G5", "F5", "E5", "F5", "G5", "E5"]
M3 = ["C5", "C5", "D5", "E5", "E5", "D5", "C5", "D5", "E5", "C5"]
M4 = ["G4", "G4", "C5", "C5", "C5", "D5", "E5", "E5", "E5", "D5", "C5", "D5", "E5", "C5"]
CH = [["C", "G", "C"], ["C", "F", "C"], ["F", "G", "C"], ["C", "G", "C"]]

def durs12(n):
    d = K.rhythm(n, [1, 0.5]); d[-1] = 0; d[-1] = 11.5 - sum(d); return d

HOOK = 6.0; MEET = 8.0
LINES = []; VT = []
t = HOOK + MEET
for vi, V in enumerate(VERSES):
    if V["banner"]: t += 4.0
    beat = 60 / V["bpm"]; v0 = t
    who = "poor Frog ~gy" if V["who"] == "frog" else "the spi ~der"
    texts = [f"The {V['a']} {V['verb']} up the wa ~ter spout.", f"Down came the rain and washed {who} out.",
             "Out came the sun and dried up all the rain,", f"And the {V['a']} {V['verb']} up the spout a ~gain!"]
    for li, (tx, mel) in enumerate(zip(texts, [M1, M2, M3, M4])):
        L = K.line(tx, mel, durs12(len(mel)), t, beat, rest=0.5, v=vi, li=li)
        LINES.append(L); t = L["t1"]
    VT.append((v0, t))
OUTRO = t; TOTAL = OUTRO + 10.0

def verse_at(t):
    for vi, (a, b) in enumerate(VT):
        if a - 4.0 <= t < b: return vi
    return None

# ---------------- audio ----------------
def rain_noise(dur):
    n = int(dur * K.SR); x = np.random.RandomState(4).randn(n)
    x = np.convolve(x, np.ones(6) / 6, mode="same"); tt = np.arange(n) / K.SR
    return x * np.minimum(1, tt / 0.4) * np.minimum(1, (dur - tt) / 0.4)

def slide_t(L): return L["starts"][4]          # "and washed ..." -> slide down

def build_audio(path):
    mix = B.Mixer(TOTAL)
    # hook: rain, WHEE slide, splash, sun, yay
    mix.add(0.0, rain_noise(1.6), 0.12)
    mix.add(0.4, B.word_wee(), 1.0, mouth="kid"); mix.sweep(0.4, 0.8, 1200, 300, 0.15)
    mix.poof(1.25, 0.5); mix.boing(1.3, 0.25)
    mix.chime(2.2, (1046.5, 1318.5, 1568.0, 2093.0), 0.08)
    mix.add(3.0, B.word_yay(), 1.0, mouth="kid")
    K.groove(mix, 2.0, HOOK + MEET, 60 / 112, ["C", "G", "F", "G"])
    for k in range(4): mix.pop(HOOK + 1.0 + k * 1.6, 0.25)
    for vi, V in enumerate(VERSES):
        v0, v1 = VT[vi]; beat = 60 / V["bpm"]
        if V["banner"]:
            mix.riser(v0 - 4.0, 1.2, 0.15); mix.chime(v0 - 2.8, (783.99, 1046.5, 1318.5), 0.09)
            if V["kind"] == "big": mix.thud(v0 - 2.7, 0.8); mix.thud(v0 - 2.2, 0.8)
            elif V["kind"] == "tiny": mix.sweep(v0 - 2.7, 0.4, 1500, 3000, 0.08)
            elif V["kind"] == "frog": mix.boing(v0 - 2.7, 0.3)
            elif V["kind"] == "fast": mix.sweep(v0 - 2.7, 0.6, 400, 1800, 0.15)
            K.groove(mix, v0 - 1.6, v0, beat, ["G"], gain=0.6)
        for L in [x for x in LINES if x["v"] == vi]:
            K.groove(mix, L["t0"], L["t1"], beat, CH[L["li"]], "bouncy", 0.9)
            K.sing(mix, L, 0.9, pitch=V["pitch"], inst="toy" if V["kind"] != "big" else "bass", seed=vi * 50 + L["li"] * 10)
            if V["kind"] == "along": K.sing(mix, L, 0.35, pitch=V["pitch"] * 0.5, inst=None, seed=7)
            if L["li"] == 0:
                for k in range(0, len(L["starts"]), 2): mix.tone(L["starts"][k], 2400 if V["kind"] == "tiny" else 1200, 0.06, 0.03, "pluck")
            if L["li"] == 1:
                mix.add(L["t0"], rain_noise(L["t1"] - L["t0"]), 0.1)
                st = slide_t(L); mix.add(st, B.word_wee(), 0.9, mouth="kid"); mix.sweep(st, 0.9, 1200, 300, 0.12)
                mix.poof(st + 0.95, 0.45); mix.boing(st + 1.0, 0.2)
            if L["li"] == 2: mix.chime(L["t0"], (1046.5, 1318.5, 1568.0, 2093.0), 0.07)
            if L["li"] == 3:
                mix.add(L["t1"] - 0.2, B.word_yay(), 0.9, mouth="kid")
                for k in range(4): mix.clap(L["t1"] + k * 0.18, 0.25)
    K.groove(mix, OUTRO, TOTAL, 60 / 112, ["C", "F", "G", "C"])
    mix.add(OUTRO + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.chime(OUTRO + 2.0, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.09)
    return mix.save(path)

MOUTH = {}

# ---------------- drawing ----------------
def make_bg():
    img = B.gradient(W, H, (120, 200, 250), (205, 236, 255)); d = ImageDraw.Draw(img)
    d.ellipse([-300, 760, 900, 1300], fill=(140, 205, 110)); d.ellipse([1200, 780, 2300, 1300], fill=(140, 205, 110))
    d.rectangle([0, 930, W, H], fill=(120, 195, 90))
    # house wall + roof
    d.polygon([(420, 150), (770, -60), (1120, 150)], fill=(232, 90, 80), outline=OUTL, width=7)
    d.rectangle([470, 150, 1070, 960], fill=(255, 236, 190), outline=OUTL, width=7)
    for r in range(12):
        for c in range(6):
            x = 480 + c * 100 + (50 if r % 2 else 0); y = 170 + r * 64
            if x + 80 < 1065: d.rounded_rectangle([x, y, x + 80, y + 46], radius=8, outline=(240, 215, 165), width=4)
    d.rounded_rectangle([560, 300, 860, 560], radius=14, fill=(160, 215, 255), outline=OUTL, width=7)
    d.line([(710, 300), (710, 560)], fill=OUTL, width=6); d.line([(560, 430), (860, 430)], fill=OUTL, width=6)
    d.rectangle([540, 560, 880, 590], fill=(200, 140, 100), outline=OUTL, width=5)
    for x in range(560, 870, 46): d.ellipse([x, 540, x + 34, 574], fill=(255, 120, 150), outline=OUTL, width=3)
    d.rounded_rectangle([600, 700, 760, 960], radius=30, fill=(150, 100, 70), outline=OUTL, width=7)
    d.ellipse([725, 820, 745, 840], fill=(255, 215, 60))
    # gutter + pipe + elbow
    d.rounded_rectangle([430, 138, 1120, 172], radius=12, fill=(150, 170, 200), outline=OUTL, width=6)
    d.rectangle([PIPE_X - 28, 150, PIPE_X + 28, PIPE_BOT], fill=(160, 180, 210), outline=OUTL, width=6)
    for y in range(240, PIPE_BOT, 170): d.rectangle([PIPE_X - 34, y, PIPE_X + 34, y + 18], fill=(130, 150, 185), outline=OUTL, width=4)
    d.pieslice([PIPE_X - 28, PIPE_BOT - 60, PIPE_X + 88, PIPE_BOT + 56], 90, 180, fill=(160, 180, 210), outline=OUTL, width=6)
    d.rectangle([PIPE_X + 28, PIPE_BOT - 2, MOUTH_XY[0], PIPE_BOT + 56], fill=(160, 180, 210), outline=OUTL, width=6)
    d.rectangle([PIPE_X - 22, PIPE_BOT - 6, PIPE_X + 30, PIPE_BOT + 4], fill=(160, 180, 210))
    d.ellipse([MOUTH_XY[0] - 18, PIPE_BOT - 8, MOUTH_XY[0] + 18, PIPE_BOT + 62], fill=(80, 90, 120), outline=OUTL, width=5)
    K.grass(d, W, 940); K.flowers(d, W, 1000, 1070)
    return img
BG = make_bg()

def spider(d, x, y, s, t, mood="smile", legs_up=0.0, flip=False):
    r = 46 * s
    for side in (-1, 1):
        for k in range(4):
            a = math.radians(-50 + k * 33) ; wig = 0.35 * math.sin(t * 14 + k * 1.3 + side)
            kx = x + side * r * 1.5 * math.cos(a * 0.6); ky = y + r * (-0.9 + k * 0.6) - 18 * s * legs_up
            fx = x + side * r * 2.2; fy = y + r * (-1.1 + k * 0.75) + r * 0.35 * wig - 40 * s * legs_up * (k < 2)
            d.line([(x + side * r * 0.6, y + r * (-0.3 + k * 0.22)), (kx, ky - 12 * s), (fx, fy)], fill=OUTL, width=max(3, int(12 * s)), joint="curve")
    d.ellipse([x - r, y - r, x + r, y + r], fill=(150, 90, 205), outline=OUTL, width=max(3, int(6 * s)))
    d.ellipse([x - r * 0.75, y - r * 1.65, x - r * 0.75 + r * 0.55, y - r * 1.15], fill=(255, 140, 180), outline=OUTL, width=max(2, int(3 * s)))  # bow
    d.ellipse([x - r * 0.35, y - r * 1.55, x + r * 0.1, y - r * 1.1], fill=(255, 140, 180), outline=OUTL, width=max(2, int(3 * s)))
    for sx in (-1, 1):
        ex = x + sx * r * 0.38; ey = y - r * 0.2
        d.ellipse([ex - r * 0.3, ey - r * 0.34, ex + r * 0.3, ey + r * 0.34], fill=(255, 255, 255), outline=OUTL, width=max(2, int(4 * s)))
        if mood == "dizzy":
            d.line([(ex - r * 0.15, ey - r * 0.15), (ex + r * 0.15, ey + r * 0.15)], fill=OUTL, width=max(2, int(5 * s)))
            d.line([(ex - r * 0.15, ey + r * 0.15), (ex + r * 0.15, ey - r * 0.15)], fill=OUTL, width=max(2, int(5 * s)))
        else:
            d.ellipse([ex - r * 0.15, ey - r * 0.1, ex + r * 0.15, ey + r * 0.24], fill=OUTL)
            d.ellipse([ex - r * 0.07, ey - r * 0.04, ex + r * 0.03, ey + r * 0.06], fill=(255, 255, 255))
        d.ellipse([x + sx * r * 0.6 - r * 0.16, y + r * 0.22 - r * 0.1, x + sx * r * 0.6 + r * 0.16, y + r * 0.22 + r * 0.1], fill=(255, 150, 170))
    if mood in ("wow", "dizzy"): d.ellipse([x - r * 0.15, y + r * 0.3, x + r * 0.15, y + r * 0.62], fill=OUTL)
    else: d.arc([x - r * 0.3, y + r * 0.1, x + r * 0.3, y + r * 0.6], 20, 160, fill=OUTL, width=max(2, int(5 * s)))

def umbrella(d, x, y, s=1.0):
    d.line([(x, y), (x, y + 150 * s)], fill=OUTL, width=8); d.arc([x - 2, y + 130 * s, x + 30 * s, y + 170 * s], 0, 180, fill=OUTL, width=8)
    d.pieslice([x - 110 * s, y - 70 * s, x + 110 * s, y + 70 * s], 180, 360, fill=(232, 52, 52), outline=OUTL, width=6)
    for k in (-1, 0, 1): d.line([(x, y - 70 * s), (x + k * 70 * s, y)], fill=OUTL, width=4)

def splash(d, x, y, tt):
    if not 0 <= tt < 0.8: return
    for k in range(9):
        a = math.pi + k * math.pi / 8; v = 300 + 60 * (k % 3)
        px = x + math.cos(a) * v * tt; py = y + math.sin(a) * v * tt * 1.4 + 700 * tt * tt
        d.ellipse([px - 14, py - 14, px + 14, py + 14], fill=(110, 175, 255), outline=OUTL, width=3)

def state(t):
    """where is everything right now"""
    S = dict(cloud=0.0, rain=0.0, sun=1.0, gush=0.0, puddle=0.6, cy=PIPE_BOT - 40, cx=PIPE_X, mood="smile", legs=0.0,
             who="spider", s=1.0, splash=None, wave=False, cheer=0.0, worry=0.0, umbrella=False, papa=False, L=None, banner=None, bt=0)
    if t < HOOK:
        S["cloud"] = clamp(1 - t / 1.8); S["rain"] = clamp(1 - t / 1.6)
        u = clamp((t - 0.4) / 0.85); S["sun"] = clamp((t - 1.8) / 0.8)
        if u < 1:
            yy = 260 + (PIPE_BOT - 260) * u * u
            S["cy"] = yy if yy < PIPE_BOT - 20 else PIPE_BOT - 20; S["mood"] = "wow"; S["gush"] = 1 - S["sun"]
        else:
            k = clamp((t - 1.25) / 0.3); S["cx"] = MOUTH_XY[0] + 90 * k; S["cy"] = PUDDLE[1] - 50; S["mood"] = "dizzy" if t < 2.2 else "smile"
            S["splash"] = t - 1.25; S["wave"] = t > 2.6; S["cheer"] = clamp((t - 2.8) / 0.3)
        return S
    if t < HOOK + MEET:
        S["cx"], S["cy"] = PUDDLE[0], PUDDLE[1] - 50; S["wave"] = True; S["cheer"] = 0.6; return S
    vi = verse_at(t)
    if vi is None:
        S["cx"], S["cy"] = PIPE_X, 230; S["wave"] = True; S["cheer"] = 1.0; S["papa"] = True; return S
    V = VERSES[vi]; S["who"] = V["who"]; S["s"] = V["s"]; S["umbrella"] = V["who"] == "frog"; S["papa"] = V["kind"] in ("along", "fast")
    v0 = VT[vi][0]
    if t < v0:
        S["banner"] = V["banner"]; S["bt"] = t - (v0 - 4.0); S["cx"], S["cy"] = PIPE_X, PIPE_BOT - 30; S["wave"] = True; return S
    L = K.line_at([x for x in LINES if x["v"] == vi], t)
    if L is None: L = [x for x in LINES if x["v"] == vi][-1]
    S["L"] = L; u = clamp((t - L["t0"]) / (L["t1"] - L["t0"] - 0.3))
    top, bot = 250, PIPE_BOT - 40
    if L["li"] == 0:
        S["cy"] = bot + (top - bot) * u; S["legs"] = 1.0
    elif L["li"] == 1:
        st = slide_t(L); S["cloud"] = clamp((t - L["t0"]) / 0.6); S["rain"] = S["cloud"]; S["sun"] = 0.0; S["worry"] = 1.0
        if t < st: S["cy"] = top; S["mood"] = "wow"
        elif t < st + 0.9:
            k = (t - st) / 0.9; S["cy"] = top + (bot - top) * k * k; S["mood"] = "wow"; S["gush"] = 1.0
        else:
            k = clamp((t - st - 0.9) / 0.25); S["cx"] = MOUTH_XY[0] + 90 * k; S["cy"] = PUDDLE[1] - 50 * S["s"] ** 0.3
            S["mood"] = "dizzy"; S["splash"] = t - st - 0.95; S["gush"] = 1.0; S["puddle"] = 1.0
    elif L["li"] == 2:
        S["cloud"] = clamp(1 - (t - L["t0"]) / 1.0); S["sun"] = clamp((t - L["t0"]) / 0.8); S["cx"], S["cy"] = PUDDLE[0], PUDDLE[1] - 50 * S["s"] ** 0.3
        S["puddle"] = 1.0 - 0.8 * u; S["cheer"] = 0.6
    else:
        S["cy"] = bot + (top - bot) * u; S["legs"] = 1.0; S["cheer"] = clamp((t - L["t1"] + 0.6) / 0.3); S["wave"] = u >= 1
    return S

def frame(t):
    img = BG.copy(); d = ImageDraw.Draw(img); S = state(t)
    km = B.mouth_at(MOUTH.get("kid"), t)
    # sky things
    if S["sun"] > 0.01: K.sun(d, 1690, 210 + 220 * (1 - S["sun"]), 95, t)
    if S["cloud"] > 0.01:
        cx = 1250 + 900 * (1 - S["cloud"])
        K.cloud(d, cx, 130, 1.4, (150, 160, 185)); K.cloud(d, cx - 350, 90, 1.0, (165, 175, 195))
    if S["rain"] > 0.01: K.rain(d, 0, W, 160, 960, t, int(90 * S["rain"]))
    # puddle
    px, py = PUDDLE; pw = 170 * S["puddle"] + 40
    d.ellipse([px - pw, py - pw * 0.22, px + pw, py + pw * 0.22], fill=(110, 175, 255), outline=OUTL, width=5)
    if S["gush"] > 0:
        for k in range(5):
            yy = MOUTH_XY[1] - 20 + k * 22 + (t * 300) % 22
            d.arc([MOUTH_XY[0] - 20, yy - 30, MOUTH_XY[0] + 120, yy + 90], 270, 360, fill=(110, 175, 255), width=14)
    # Barsy (left) + Papa
    cheer, worry = S["cheer"], S["worry"]
    arm = 150 if cheer > 0.5 else (110 if worry else 60 + 20 * math.sin(t * 4)); arm_l = -150 if cheer > 0.5 else (-110 if worry else -28)
    hop = abs(math.sin(t * 7)) * 30 * cheer
    B.put(img, "kid", 0.78, BARSY_X, GROUND + 5 - hop, mirror=True, arm=arm, arm_l=arm_l, laugh=cheer > 0.5 and km < 0.2,
          mouth=km, look=(10, -10), brows=1 if worry else 0)
    if S["papa"]:
        B.put(img, "papa", 0.72, 1715, GROUND + 15 - abs(math.sin(t * 6)) * 14, arm=150 if cheer > 0.5 else 100 + 40 * math.sin(t * 5), arm_l=-60, look=(-12, -8))
    d = ImageDraw.Draw(img)
    # the climber + the watcher
    if S["who"] == "frog":
        if S["umbrella"]: umbrella(d, FROG_X - 10, 760, 0.9); spider(d, FROG_X, 905, 0.9, t, "smile")
        fx, fy = S["cx"], S["cy"]
        K.frog(img, fx, fy + 45, 0.5, 8 * math.sin(t * 10) if S["legs"] else 0); d = ImageDraw.Draw(img)
    else:
        K.frog(img, FROG_X - (110 if S["papa"] else 0), GROUND + 10 - abs(math.sin(t * 6)) * 20 * cheer, 0.55, 0); d = ImageDraw.Draw(img)
        spider(d, S["cx"], S["cy"], S["s"], t if S["legs"] or S["wave"] else 0, S["mood"], 1.0 if S["wave"] else 0.0)
    if S["splash"] is not None: splash(d, PUDDLE[0] - 40, PUDDLE[1] - 20, S["splash"])
    if S["splash"] is not None and 0 <= S["splash"] < 1.2: B.bubble(d, PUDDLE[0] + 60, 700, "SPLASH!", (45, 110, 230), pop(S["splash"], 0.25) * 0.8)
    if S["L"] is not None and S["L"]["li"] == 1 and S["cy"] < PIPE_BOT - 60 and t > slide_t(S["L"]):
        B.bubble(d, PIPE_X + 230, S["cy"] - 60, "WHEEE!", (150, 75, 200), 0.75)
    # texts
    if t < HOOK:
        B.rainbow_text(d, W / 2 - 120, 110, "ITSY BITSY SPIDER!", 112, max(0.92, pop(t, 0.3)))
        if t < 1.25: B.bubble(d, PIPE_X + 250, max(300, S["cy"]), "WHEEE!", (150, 75, 200), 0.85)
        if t > 2.6: B.bubble(d, PUDDLE[0] + 200, 760, "Hi!", (60, 185, 80), pop(t - 2.6, 0.3) * 0.9)
    elif t < HOOK + MEET:
        tl = t - HOOK
        for k, (nm, x, y, col) in enumerate([("BARSY", BARSY_X, 450, (45, 110, 230)), ("ITSY", PUDDLE[0], 790, (150, 75, 200)), ("FROGGY", FROG_X, 760, (60, 185, 80))]):
            B.big_text(d, (x, y), nm, 78, col, pop(tl - 0.5 - k * 1.6, 0.35))
        B.rainbow_text(d, W / 2 - 120, 110, "ITSY BITSY SPIDER", 100, pop(tl - 5.2, 0.4))
    elif S["banner"]:
        z = pop(S["bt"], 0.35) * (1 if S["bt"] < 3.4 else clamp((4.0 - S["bt"]) / 0.6))
        B.big_text(d, (W / 2 - 100, 470), S["banner"], 150, B.RAINBOW[[0, 4, 3, 5, 1][(VERSES.index(next(v for v in VERSES if v["banner"] == S["banner"])) - 1) % 5]], z)
    if S["L"] is not None: K.karaoke(d, S["L"], t, W, 1030, size=64)
    if t >= OUTRO:
        te = t - OUTRO
        B.rainbow_text(d, W / 2 - 100, 330, "YAY! Great singing!", 120, pop(te, 0.35))
        B.subscribe_button(d, W / 2 - 100, 500, pop(te - 1.2, 0.4))
        K.confetti(d, W / 2, 400, te - 0.2, 40)
    # verse progress dots
    vi = verse_at(t)
    if vi is not None:
        for j in range(len(VERSES)):
            x = 60 + j * 52
            d.ellipse([x - 18, 40, x + 18, 76], fill=(255, 215, 60) if j <= vi else (255, 255, 255), outline=OUTL, width=4)
    return B.cinematic(img, vignette=0.08)

def thumbnail(path):
    img = BG.copy(); d = ImageDraw.Draw(img)
    K.cloud(d, 1300, 120, 1.4, (150, 160, 185)); K.rain(d, 1000, 1700, 160, 900, 0.3, 50)
    spider(d, PIPE_X, 470, 2.6, 0.4, "wow", 1.0)
    B.put(img, "kid", 0.9, 330, 1060, mirror=True, arm=150, arm_l=-150, mouth=0.8, look=(14, -10))
    K.frog(img, 1650, 1040, 0.85, 0); d = ImageDraw.Draw(img)
    B.big_text(d, (1440, 250), "ITSY BITSY", 140, (150, 75, 200)); B.big_text(d, (1500, 420), "SPIDER!", 150, (232, 52, 52))
    B.bubble(d, 1660, 640, "WHEEE!", (45, 110, 230), 1.0)
    B.cinematic(img, vignette=0.1).resize((1280, 720), Image.LANCZOS).save(path, quality=92)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1), "verses", [(round(a, 1), round(b, 1)) for a, b in VT])
    K.main(sys.modules[__name__], "itsy_bitsy_spider", (W, H))
