"""POP! Goes the Froggy — 16:9, ~5.3 min. "Pop Goes the Weasel" tune (PD), original lyrics.
Each verse: (A) Papa chases Froggy round and round a thing, Froggy hides inside... POP! (B) "Where, oh where is Froggy
now?" Papa searches, 3-2-1 "Say POP!" ... POP! from a new surprise place. Garden (flower pot / Papa's hat), birthday cake
(SPLAT on Papa's face! / present), teapot (Papa's turn; tea cup splash), Papa's big chair (Froggy launches Papa / lamp),
bubble bath (Froggy's turn), snowman (SUPER SLOW; snow on Papa), toy box (sing along; BOO behind Barsy), SUPER FAST cake,
twist: Froggy chases Papa - POP goes the PAPA! - and POP goes the BARSY!"""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1920, 1080
FL = 960                     # floor (feet)
OX, RX, RY = 1000, 380, 55   # chase ellipse around the thing
BX, X2 = 230, 1700           # Barsy, second hiding place
PS, KS, FS = 0.6, 0.62, 0.46

def m8(x): return S.mel(x, "C5 C5 D5 D5 E5 G5 E5 C5", "1 .5 1 .5 .5 .5 .5 1.5")
def m7(x): return S.mel(x, "G4 C5 C5 D5 D5 E5 C5", "1 .5 1 .5 1 .5 1.5")
def m7b(x): return S.mel(x, "C5 C5 D5 D5 E5 G5 C5", "1 .5 1 .5 1 .5 1.5")
def mpop(x): return S.mel(x, "A5 D5 F5 E5 C5", "1.5 1 .5 1 2")

def verse(scene, banner, place, a_gag, b_mode, bpm=120, voice="kid", after=3.4, who="Frog ~gy", chaser="Pa ~pa", end=None):
    w1, w2 = who.replace(" ~", "").strip(), None
    l = [m8(f"All a ~round the {place},"), m7(f"the {chaser} chased the {who}."), m8(f"The {chaser} thought 'twas all in fun,"),
         mpop(f"POP! goes the {who}!"),
         m7b(f"Where, oh where, is {who} now?"), m7("Is he up or is he down?"), m7b("Wait ~ing, wait ~ing, one, two, three..."),
         mpop(f"POP! goes the {end or who}!")]
    return dict(scene=scene, banner=banner, a_gag=a_gag, b_mode=b_mode, bpm=bpm, voice=voice, after=after, l=l)

V = [
    verse("garden", None, "flow ~er gar ~den", "pot", "head"),
    verse("party", "BIRTHDAY CAKE!", "birth ~day par ~ty", "splat", "present"),
    verse("kitchen", "PAPA'S TURN!", "kitch ~en ta ~ble", "teapot", "cup", voice="papa"),
    verse("living", "PAPA'S BIG CHAIR!", "Pa ~pa's big chair", "launch", "lamp"),
    verse("bath", "FROGGY'S TURN!", "bub ~ble bath ~tub", "bubbles", "face", voice="frog"),
    verse("snow", "SUPER SLOW...", "snow ~y snow ~man", "snowman", "snow", bpm=84),
    verse("toys", "SING ALONG!", "big toy box ~es", "toybox", "boo", voice="all"),
    verse("party", "SUPER FAST!", "birth ~day par ~ty", "splat", "present", bpm=180, voice="all"),
    verse("bath", "PAPA'S BATH TIME!", "bub ~ble bath ~tub", "bubbles", "face", bpm=112, voice="papa"),
    verse("snow", "FROGGY'S SNOWMAN!", "snow ~y snow ~man", "snowman", "snow", bpm=128, voice="frog"),
    verse("living", "SUPER SUPER FAST!", "Pa ~pa's big chair", "launch", "lamp", bpm=210, voice="all", after=3.6),
    verse("party", "SURPRISE!", "birth ~day pre ~sent", "papa", "barsy", voice="all", after=5.0, who="Pa ~pa", chaser="Frog ~gy", end="Bar ~sy"),
]
# fix the twist verse: "Where oh where is Barsy now?"
V[-1]["l"][4] = m7b("Where, oh where, is Bar ~sy now?")
HOOK, MEET = 5.0, 6.5
LINES, VT, T_END = S.timeline(V, HOOK + MEET)
OUTRO = T_END + 0.3; TOTAL = OUTRO + 10.0
BCOL = [B.RAINBOW[(i * 2 + 2) % 6] for i in range(len(V))]
CH = [["C"], ["G", "C"], ["C"], ["G", "C"], ["C"], ["G", "C"], ["F", "G"], ["G", "C"]]

def vinfo(vi):
    ls = S.vlines(LINES, vi); return ls, S.tok_t(ls[3], "POP"), S.tok_t(ls[7], "POP")

# ---------------- audio ----------------
def papa_ho(n=3):
    return np.concatenate([np.concatenate([K.word([(0, "o"), (1, "o")], [(0, 230), (1, 200)], 0.2, 0.5, 9 + k), np.zeros(int(0.08 * K.SR))]) for k in range(n)])
def whoa(): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, 3)
def crank(mix, a, b):
    t = a
    while t < b: mix.tone(t, 2600, 0.03, 0.03, "pluck"); t += 0.12

def build_audio(path):
    mix = B.Mixer(TOTAL)
    crank(mix, 0.1, 1.0); mix.pop(1.05, 0.9); mix.add(1.05, S.whistle_slide(400, 1500, 0.3)); mix.boing(1.2, 0.4)
    mix.add(1.4, S.splat(0.7)); mix.add(1.6, whoa(), 0.9, mouth="papa"); mix.add(2.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    K.groove(mix, 2.6, HOOK + MEET, 0.5, ["C", "G"], gain=0.7)
    mix.add(HOOK + 3.2, B.word_hey(), 0.8, mouth="kid")
    for vi, VV in enumerate(V):
        v0, v1, v2 = VT[vi]; beat = 60 / VV["bpm"]; ls, pa, pb = vinfo(vi)
        if VV["banner"]: S.banner_sfx(mix, v0, beat)
        for L in ls: K.groove(mix, L["t0"], L["t1"], beat, CH[L["li"]], "soft" if VV["bpm"] < 100 else "bouncy", 0.8)
        S.sing_verse(mix, VV, ls, seed=vi * 41)
        crank(mix, ls[2]["t0"], pa - 0.05); crank(mix, ls[6]["t0"], pb - 0.05)
        for k in range(3): mix.tone(ls[6]["starts"][4 + k], K.NOTE["E6"] if k < 2 else K.NOTE["G6"], 0.12, 0.08, "glock")
        for p in (pa, pb): mix.pop(p, 0.9); mix.add(p, S.whistle_slide(400, 1500, 0.3)); mix.boing(p + 0.15, 0.35)
        g = VV["a_gag"]; m = VV["b_mode"]
        if g == "splat": mix.add(pa + 0.25, S.splat(0.7)); mix.add(pa + 0.4, whoa(), 0.9, mouth="papa")
        if g == "launch": mix.add(pa + 0.1, S.whistle_slide(300, 1200, 0.6)); mix.add(pa + 0.15, whoa(), 0.9, mouth="papa"); mix.thud(pa + 1.0, 0.5)
        if g in ("bubbles",): mix.add(pa, S.splash(0.6, 0.4))
        if g == "papa": mix.add(pa + 0.2, papa_ho(3), 0.9, mouth="papa")
        if m in ("cup", "face"): mix.add(pb + 0.1, S.splash(0.8, 0.6)); mix.add(pb + 0.3, whoa(), 0.8, mouth="papa")
        if m == "snow": mix.add(pb + 0.1, S.poof if False else S.splat(0.4)); mix.add(pb + 0.3, whoa(), 0.8, mouth="papa")
        if m == "boo": mix.add(pb + 0.1, B.word_wow(), 0.9, mouth="kid"); mix.add(pb + 0.2, whoa(), 0.7, mouth="papa")
        if m == "head": mix.add(pb + 0.3, B.word_wow(), 0.7, mouth="kid")
        if m == "barsy": mix.add(pb + 0.2, B.word_yay(), 0.9, mouth="kid")
        mix.add(v1 + 0.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
        if m in ("cup", "face", "snow") or g == "splat": mix.add(v1 + 1.4, papa_ho(2), 0.7, mouth="papa")
    K.groove(mix, OUTRO, TOTAL, 0.5, ["C", "F", "G", "C"])
    mix.add(OUTRO + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); mix.add(OUTRO + 0.7, papa_ho(3), 0.8, mouth="papa")
    mix.chime(OUTRO + 2.0, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.09)
    return mix.save(path)

MOUTH = {}

# ---------------- scenes ----------------
def make_scene(kind):
    if kind in ("garden", "snow"):
        img = B.gradient(W, H, (120, 195, 250) if kind == "garden" else (170, 200, 235), (215, 240, 255) if kind == "garden" else (235, 240, 255)); d = ImageDraw.Draw(img)
        K.cloud(d, 300, 130, 0.8); K.cloud(d, 1450, 100, 0.6)
        if kind == "garden":
            K.sun(d, 1780, 130, 70, 0.3)
            d.rectangle([0, 640, W, 760], fill=(250, 250, 255)); [d.rectangle([x, 600, x + 40, 760], fill=(255, 255, 255), outline=OUTL, width=4) for x in range(10, W, 70)]
            d.rectangle([0, 760, W, H], fill=(120, 195, 90)); K.grass(d, W, 765); K.flowers(d, W, 790, 900, seed=2, n=30)
        else:
            rnd = random.Random(2)
            for k in range(70): x, y = rnd.uniform(0, W), rnd.uniform(0, 760); d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=(255, 255, 255))
            d.ellipse([-300, 620, 900, 900], fill=(250, 252, 255), outline=(200, 210, 230), width=4); d.ellipse([900, 640, 2300, 900], fill=(245, 250, 255), outline=(200, 210, 230), width=4)
            d.rectangle([0, 780, W, H], fill=(248, 250, 255)); d.line([(0, 780), (W, 780)], fill=(200, 210, 230), width=4)
            for x in (180, 1780): B.pine(d, x, 780, 330)
        return img
    wall = {"party": (255, 215, 235), "kitchen": (255, 245, 205), "living": (215, 235, 210), "bath": (200, 235, 250), "toys": (230, 220, 255)}[kind]
    img = Image.new("RGB", (W, H), wall); d = ImageDraw.Draw(img)
    if kind == "bath":
        for x in range(0, W, 90):
            for y in range(0, 780, 90): d.rectangle([x, y, x + 88, y + 88], outline=(170, 215, 235), width=3)
    elif kind == "kitchen":
        for x in range(0, W, 80): d.rectangle([x, 360, x + 78, 560], outline=(240, 220, 160), width=3)
        d.rectangle([0, 560, W, 600], fill=(200, 140, 90), outline=OUTL, width=4)
    else:
        for x in range(0, W, 110): d.rectangle([x, 0, x + 55, 780], fill=tuple(min(255, c + 12) for c in wall))
    if kind == "party":
        for k in range(2):
            pts = [(x, 60 + k * 70 + 40 * math.sin(x / W * math.pi * 3)) for x in range(0, W + 1, 40)]
            d.line(pts, fill=OUTL, width=4)
            for j in range(0, len(pts) - 1, 2):
                x, y = pts[j]; d.polygon([(x, y), (x + 40, y), (x + 20, y + 50)], fill=B.RAINBOW[(j // 2 + k) % 6], outline=OUTL)
    if kind == "toys":
        for k in range(8): B.star(d, 120 + k * 240, 120 + 50 * (k % 2), 30, B.RAINBOW[k % 6])
    if kind == "living":
        d.rounded_rectangle([1350, 150, 1650, 400], radius=14, fill=(255, 250, 230), outline=OUTL, width=7); K.sun(d, 1500, 270, 50, 0.1)
    d.rectangle([0, 780, W, H], fill={"party": (210, 160, 120), "kitchen": (230, 200, 160), "living": (190, 140, 100), "bath": (235, 245, 250), "toys": (180, 210, 240)}[kind])
    d.line([(0, 780), (W, 780)], fill=OUTL, width=6)
    if kind == "bath":
        for x in range(0, W, 100): d.line([(x, 780), (x - 40, H)], fill=(200, 220, 230), width=3)
    else:
        for x in range(0, W, 160): d.line([(x, 780), (x - 60, H)], fill=tuple(max(0, c - 25) for c in img.getpixel((5, 900))), width=4)
    return img
SCENES = {k: make_scene(k) for k in ("garden", "party", "kitchen", "living", "bath", "snow", "toys")}

# ---------------- things ----------------
TOP = {"pot": FL - 250, "splat": FL - 330, "teapot": FL - 300, "launch": FL - 260, "bubbles": FL - 210, "snowman": FL - 470, "toybox": FL - 250, "papa": FL - 330}

def thing(d, g, t, lid=0.0):
    x = OX
    if g == "pot":
        d.polygon([(x - 130, FL - 220), (x + 130, FL - 220), (x + 100, FL - 10), (x - 100, FL - 10)], fill=(215, 110, 70), outline=OUTL)
        d.rectangle([x - 150, FL - 250, x + 150, FL - 200], fill=(230, 130, 85), outline=OUTL, width=6)
        for k in range(3):
            fx = x - 90 + k * 90; d.line([(fx, FL - 250), (fx + 10 * math.sin(t * 2 + k), FL - 400)], fill=(80, 160, 70), width=10)
            for a in range(6): ang = a * 1.047 + t; d.ellipse([fx + 34 * math.cos(ang) - 26, FL - 400 + 34 * math.sin(ang) - 26, fx + 34 * math.cos(ang) + 26, FL - 400 + 34 * math.sin(ang) + 26], fill=B.RAINBOW[(k * 2) % 6], outline=OUTL, width=3)
            d.ellipse([fx - 20, FL - 420, fx + 20, FL - 380], fill=(255, 220, 60), outline=OUTL, width=3)
    elif g == "splat" or g == "papa":
        if g == "papa":   # GIANT present
            d.rectangle([x - 210, FL - 330, x + 210, FL - 10], fill=(232, 52, 52), outline=OUTL, width=7)
            d.rectangle([x - 30, FL - 330, x + 30, FL - 10], fill=(255, 220, 60), outline=OUTL, width=4)
            ly = FL - 330 - 260 * lid
            d.rectangle([x - 230, ly - 50, x + 230, ly], fill=(240, 80, 80), outline=OUTL, width=7)
            for sx in (-1, 1): d.ellipse([x + sx * 70 - 60, ly - 110, x + sx * 70 + 60, ly - 40], fill=(255, 220, 60), outline=OUTL, width=5)
            return
        for k, (w, h, c) in enumerate([(250, 120, (255, 180, 200)), (190, 100, (255, 245, 230)), (130, 90, (180, 140, 240))]):
            y1 = FL - 10 - sum([120, 100, 90][:k]); d.rounded_rectangle([x - w, y1 - h, x + w, y1], radius=24, fill=c, outline=OUTL, width=6)
            for j in range(int(w / 30)): d.ellipse([x - w + 10 + j * 60, y1 - h - 10, x - w + 50 + j * 60, y1 - h + 24], fill=(255, 255, 255), outline=OUTL, width=3)
        for k in range(5):
            cx = x - 100 + k * 50; d.rectangle([cx - 8, FL - 380, cx + 8, FL - 320], fill=B.RAINBOW[k], outline=OUTL, width=3)
            fl = 8 * math.sin(t * 14 + k); d.ellipse([cx - 9, FL - 410 + fl, cx + 9, FL - 380], fill=(255, 200, 40))
    elif g == "teapot":
        d.ellipse([x - 200, FL - 280, x + 200, FL - 10], fill=(90, 170, 230), outline=OUTL, width=7)
        d.polygon([(x + 180, FL - 160), (x + 320, FL - 260), (x + 340, FL - 240), (x + 200, FL - 110)], fill=(90, 170, 230), outline=OUTL)
        d.arc([x - 320, FL - 230, x - 140, FL - 70], 90, 270, fill=OUTL, width=26); d.arc([x - 320, FL - 230, x - 140, FL - 70], 90, 270, fill=(90, 170, 230), width=16)
        for k in range(4): B.heart(d, x - 90 + k * 60, FL - 150, 18, (255, 255, 255))
        ly = FL - 270 - 200 * lid
        d.ellipse([x - 110, ly - 30, x + 110, ly + 20], fill=(70, 150, 210), outline=OUTL, width=6); d.ellipse([x - 22, ly - 60, x + 22, ly - 20], fill=(255, 220, 60), outline=OUTL, width=4)
        for k in range(3):
            st = (t * 0.6 + k / 3) % 1; d.ellipse([x + 330 + 30 * st - 20, FL - 290 - 120 * st - 20, x + 330 + 30 * st + 20, FL - 290 - 120 * st + 20], outline=(255, 255, 255), width=5)
    elif g == "launch":
        d.rounded_rectangle([x - 200, FL - 470, x + 200, FL - 150], radius=60, fill=(200, 80, 90), outline=OUTL, width=7)
    elif g == "bubbles":
        d.rounded_rectangle([x - 300, FL - 200, x + 300, FL - 20], radius=70, fill=(255, 255, 255), outline=OUTL, width=7)
        for sx in (-1, 1): d.ellipse([x + sx * 230 - 25, FL - 40, x + sx * 230 + 25, FL + 10], fill=(255, 205, 60), outline=OUTL, width=4)
        rnd = random.Random(1)
        for k in range(26):
            bx = x - 270 + rnd.uniform(0, 540); by = FL - 200 - rnd.uniform(0, 70) - 6 * math.sin(t * 2 + k); r = rnd.uniform(22, 44)
            d.ellipse([bx - r, by - r, bx + r, by + r], fill=(235, 245, 255), outline=(150, 190, 230), width=3)
    elif g == "snowman":
        for k, r in enumerate((150, 110, 80)):
            cy = FL - 10 - [150, 400, 570][k] + ([0, 0, 0][k]); cy = FL - [150, 380, 545][k]
            d.ellipse([x - r, cy - r, x + r, cy + r], fill=(255, 255, 255), outline=OUTL, width=6)
        for sx in (-1, 1): d.ellipse([x + sx * 28 - 10, FL - 575, x + sx * 28 + 10, FL - 555], fill=OUTL)
        d.polygon([(x, FL - 545), (x + 90, FL - 535), (x, FL - 525)], fill=(250, 140, 30), outline=OUTL)
        d.arc([x - 40, FL - 545, x + 40, FL - 495], 20, 160, fill=OUTL, width=6)
        ly = FL - 610 - 200 * lid
        d.rectangle([x - 60, ly - 120, x + 60, ly], fill=(50, 50, 70), outline=OUTL, width=5); d.rectangle([x - 95, ly - 12, x + 95, ly + 8], fill=(50, 50, 70), outline=OUTL, width=5)
        d.rectangle([x - 60, ly - 40, x + 60, ly - 20], fill=(232, 52, 52))
        d.rounded_rectangle([x - 115, FL - 470, x + 115, FL - 430], radius=16, fill=(232, 52, 52), outline=OUTL, width=4)
    elif g == "toybox":
        d.rectangle([x - 190, FL - 240, x + 190, FL - 10], fill=(60, 185, 80), outline=OUTL, width=7)
        for k, ch in enumerate("ABC"): d.text((x - 110 + k * 110, FL - 120), ch, font=B.font(90), fill=B.RAINBOW[k * 2], stroke_width=5, stroke_fill=OUTL, anchor="mm")
        ly = FL - 240 - 120 * lid
        d.rectangle([x - 205, ly - 40, x + 205, ly], fill=(80, 205, 100), outline=OUTL, width=7)

def chair_front(d):
    x = OX
    d.rounded_rectangle([x - 230, FL - 260, x + 230, FL - 90], radius=40, fill=(220, 100, 110), outline=OUTL, width=7)   # seat
    for sx in (-1, 1): d.rounded_rectangle([x + sx * 230 - 60, FL - 330, x + sx * 230 + 60, FL - 60], radius=40, fill=(200, 80, 90), outline=OUTL, width=7)
    for sx in (-1, 1): d.rectangle([x + sx * 200 - 18, FL - 60, x + sx * 200 + 18, FL], fill=(120, 70, 40), outline=OUTL, width=4)

def spring(d, x, y0, y1, w=40):
    n = 10; pts = [(x + (w if k % 2 else -w) * (0 < k < n), y0 + (y1 - y0) * k / n) for k in range(n + 1)]
    d.line(pts, fill=OUTL, width=12); d.line(pts, fill=(200, 200, 210), width=6)

def present(d, x, y, s=1.0, lid=0.0, col=(45, 110, 230)):
    d.rectangle([x - 90 * s, y - 150 * s, x + 90 * s, y], fill=col, outline=OUTL, width=6)
    d.rectangle([x - 15 * s, y - 150 * s, x + 15 * s, y], fill=(255, 220, 60))
    ly = y - 150 * s - 150 * lid
    d.rectangle([x - 100 * s, ly - 30 * s, x + 100 * s, ly], fill=col, outline=OUTL, width=6)
    for sx in (-1, 1): d.ellipse([x + sx * 35 * s - 32 * s, ly - 70 * s, x + sx * 35 * s + 32 * s, ly - 26 * s], fill=(255, 220, 60), outline=OUTL, width=4)

def teacup(d, x, y):
    d.rectangle([x - 110, y, x + 110, y + 20], fill=(200, 140, 90), outline=OUTL, width=4); d.rectangle([x - 15, y + 20, x + 15, FL], fill=(170, 110, 70), outline=OUTL, width=4)
    d.chord([x - 80, y - 120, x + 80, y + 40], 0, 180, fill=(255, 255, 255), outline=OUTL, width=5); d.rectangle([x - 80, y - 45, x + 80, y - 38], fill=(160, 100, 60))
    d.arc([x + 60, y - 90, x + 120, y - 30], 270, 90, fill=OUTL, width=10)

def lamp(d, x):
    d.rectangle([x - 12, FL - 380, x + 12, FL - 20], fill=(200, 170, 80), outline=OUTL, width=4); d.ellipse([x - 70, FL - 40, x + 70, FL], fill=(200, 170, 80), outline=OUTL, width=4)
    d.polygon([(x - 80, FL - 380), (x + 80, FL - 380), (x + 50, FL - 520), (x - 50, FL - 520)], fill=(255, 230, 130), outline=OUTL)

def snowpile(d, x):
    d.chord([x - 170, FL - 200, x + 170, FL + 40], 180, 360, fill=(255, 255, 255), outline=OUTL, width=6)

def cream(d, x, y, s=1.0):
    """cake cream splatted on TOP of the head (y = head centre), drips down the sides, face stays visible"""
    top = y - 150 * s
    for k in range(5):
        dx = (-110 + k * 55) * s; d.rounded_rectangle([x + dx - 16 * s, top, x + dx + 16 * s, top + (70 + 45 * (k % 2)) * s], radius=int(16 * s), fill=(255, 250, 245), outline=OUTL, width=3)
    for k, (dx, dy, r) in enumerate([(-80, 0, 60), (0, -25, 75), (80, 0, 60), (-40, -50, 50), (40, -50, 50)]):
        d.ellipse([x + (dx - r) * s, top + (dy - r) * s, x + (dx + r) * s, top + (dy + r) * s], fill=(255, 250, 245), outline=OUTL, width=4)
    for k, (dx, dy, r) in enumerate([(-80, 0, 60), (0, -25, 75), (80, 0, 60), (-40, -50, 50), (40, -50, 50)]):
        d.ellipse([x + (dx - r + 6) * s, top + (dy - r + 6) * s, x + (dx + r - 6) * s, top + (dy + r - 6) * s], fill=(255, 250, 245))
    d.ellipse([x - 22 * s, top - 120 * s, x + 22 * s, top - 76 * s], fill=(232, 52, 52), outline=OUTL, width=3)
    d.line([(x, top - 120 * s), (x + 10 * s, top - 150 * s)], fill=(60, 140, 60), width=max(2, int(5 * s)))

def sunhat(d, x, y):
    d.ellipse([x - 170, y - 25, x + 170, y + 25], fill=(250, 220, 120), outline=OUTL, width=5)
    d.chord([x - 95, y - 110, x + 95, y + 60], 180, 360, fill=(250, 220, 120), outline=OUTL, width=5); d.rectangle([x - 92, y - 30, x + 92, y - 10], fill=(232, 52, 52))

def partyhat(d, x, y, col=(45, 110, 230)):
    d.polygon([(x - 55, y), (x + 55, y), (x, y - 150)], fill=col, outline=OUTL); d.ellipse([x - 18, y - 168, x + 18, y - 132], fill=(255, 220, 60), outline=OUTL, width=3)

# ---------------- state + frame ----------------
def frame(t):
    km = B.mouth_at(MOUTH.get("kid"), t); pm = B.mouth_at(MOUTH.get("papa"), t)
    if t < HOOK: vi = 1; sub = "hook"
    elif t < HOOK + MEET: vi = 0; sub = "meet"
    elif t >= OUTRO: vi = 8; sub = "outro"
    else: vi = S.verse_near(VT, t); sub = "verse"
    VV = V[vi]; g, m = VV["a_gag"], VV["b_mode"]
    img = SCENES[VV["scene"]].copy(); d = ImageDraw.Draw(img)
    ls, pa, pb = vinfo(vi); v0, v1, v2 = VT[vi]
    L = K.line_at(ls, t) if sub == "verse" else None
    if sub == "hook": pa = 1.05; v0 = -20; ls = None
    # --- phase ---
    fx, fy, fvis, fspring = OX, FL - 10, True, None
    px, py, ptilt, pwow, plaugh, plook = OX + 300, FL + 10, 0, False, False, (0, 0)
    cheer = 0.0; lid = 0.0; splat = False; wet = False; snowhead = False; launched = 0.0; papa_vis = True; barsy_vis = True; barsy_pop = None
    chase = False; front_f = True; front_p = True
    twist = g == "papa"
    if sub == "verse" and t >= v0:
        A0 = ls[0]["t0"]; A3 = ls[2]["t1"]; B0 = ls[4]["t0"]
        if t < A3 - 0.6:   # chase
            chase = True; th = 1.2 + (t - A0) * (2 * math.pi / 4.0) * VV["bpm"] / 120
            fx, fy = OX + RX * math.cos(th), FL - 40 + RY * math.sin(th); front_f = math.sin(th) > 0
            tp = th - 1.3; px, py = OX + RX * math.cos(tp), FL - 30 + RY * math.sin(tp); front_p = math.sin(tp) > 0
            fy -= abs(math.sin(t * 9)) * 50; py -= abs(math.sin(t * 7)) * 20
        elif t < pa:       # jump in and hide
            u = clamp((t - (A3 - 0.6)) / 0.5); fvis = u < 1
            th = 1.2 + (A3 - 0.6 - A0) * (2 * math.pi / 4.0) * VV["bpm"] / 120
            sx, sy = OX + RX * math.cos(th), FL - 40 + RY * math.sin(th)
            fx, fy = sx + (OX - sx) * u, sy + (TOP[g] - sy) * u - 200 * math.sin(math.pi * u)
            px, py = OX + 330, FL + 10; plook = (-12, 0)
            if g == "launch": px, py = OX, FL - 120
            if twist: fvis = True; fx, fy = OX + 340, FL - 10; papa_vis = u < 1; px, py = sx + (OX - sx) * u, sy + (TOP[g] + 300 - sy) * u
        elif t < B0:       # POP A
            u = t - pa; h = 230 * (1 - math.exp(-u * 8) * math.cos(u * 18)); fspring = (OX, TOP[g], h); fx, fy = OX, TOP[g] - h
            lid = clamp(u / 0.15); cheer = 1.0; px, py = OX + 330, FL + 10; plaugh = True
            if g == "splat": splat = u > 0.25; plaugh = u > 1.5; pwow = not plaugh
            if g == "launch":
                fspring = (OX, FL - 260, h); fx, fy = OX, FL - 260 - h; px = OX
                k = clamp(u / 1.0); py = FL - 120 - 520 * math.sin(math.pi * k) if k < 1 else FL - 120; pwow = k < 1; plaugh = k >= 1
            if g in ("bubbles",): px, py = OX + 330, FL + 10
            if twist:
                papa_vis = True; px, py = OX, TOP[g] + 300 - h * 1.1; fspring = (OX, TOP[g], h * 1.1); fx, fy = OX + 340, FL - 10; plaugh = True
        else:              # B: search, then POP B
            k = t - B0; fvis = False; lid = 1.0 if g in ("pot",) else 0.0
            px, py = OX + 380 + 120 * math.sin(k * 1.3), FL + 10; plook = (14 if math.sin(k * 1.3 + 1.5) > 0 else -14, -4)
            if g == "splat": splat = True
            if twist:
                px, py = OX + 400, FL + 10; papa_vis = True; plaugh = True; fvis = True; fx, fy = OX + 640, FL - 10; barsy_vis = t < ls[6]["t0"]
            if t >= pb:
                u = t - pb; h = 230 * (1 - math.exp(-u * 8) * math.cos(u * 18)); cheer = 1.0; fvis = True
                if m == "head":
                    hy = B.head_y(PS, py) - 50; fx, fy = px, hy - min(h, 90); pwow = u < 1.2; plaugh = u >= 1.2
                elif m == "present": fspring = (X2, FL - 150, h * 0.8); fx, fy = X2, FL - 150 - h * 0.8; plaugh = True
                elif m == "cup": fx, fy = X2, FL - 330 - h * 0.6; wet = u > 0.15; pwow = u < 1.2; plaugh = u >= 1.2
                elif m == "lamp": fx, fy = X2, FL - 520 - h * 0.5; plaugh = True
                elif m == "face": fx, fy = px - 150, FL - 230 - h * 0.6; wet = True; pwow = u < 1.2; plaugh = u >= 1.2
                elif m == "snow": fspring = (X2, FL - 150, h * 0.7); fx, fy = X2, FL - 150 - h * 0.7; snowhead = u > 0.15; pwow = u < 1.2; plaugh = u >= 1.2
                elif m == "boo": fx, fy = BX + 20, FL - 380 - h * 0.6; pwow = u < 1.0; plaugh = u >= 1.0
                elif m == "barsy": barsy_pop = h; fvis = True; fx, fy = OX + 640, FL - 10; plaugh = True
    if sub == "verse" and t < v0: cheer = 0.3; fx, fy = OX - 300, FL - 10; px, py = OX + 330, FL + 10
    if sub == "hook":
        u = t - pa
        if t < pa: fvis = False; px, py = OX + 330, FL + 10; plook = (-12, 0)
        else:
            h = 230 * (1 - math.exp(-u * 8) * math.cos(u * 18)); fspring = (OX, TOP["splat"], h); fx, fy = OX, TOP["splat"] - h; splat = u > 0.35
            pwow = u < 1.3; plaugh = u >= 1.3; cheer = 1.0 if u > 1.3 else 0.0; px, py = OX + 330, FL + 10
    if sub == "meet": fx, fy = OX - 300, FL - 10; px, py = OX + 330, FL + 10; cheer = 0.3
    if sub == "outro": fx, fy = OX + 640, FL - 10 - abs(math.sin(t * 6)) * 40; px, py = OX + 380, FL + 10; plaugh = True; cheer = 1.0; papa_vis = True; barsy_vis = True
    if sub in ("meet", "outro") or (sub == "verse" and t < v0): lid = 0.0 if sub != "outro" else 1.0
    # --- draw ---
    def draw_frog():
        nonlocal d
        if fspring: spring(d, fspring[0], fspring[1], fspring[1] - fspring[2])
        if fvis: K.frog(img, fx, fy, FS); d = ImageDraw.Draw(img)
    def draw_papa():
        nonlocal d
        if not papa_vis: return
        B.put(img, "papa", PS, px, py, arm=150 if (pwow or plaugh or cheer > 0.5) else 60 + 30 * math.sin(t * 6), arm_l=-150 if (pwow or plaugh) else -40,
              mouth=max(pm, 0.95 if pwow else 0), laugh=plaugh and pm < 0.2, brows=1 if pwow else 0, look=plook); d = ImageDraw.Draw(img)
        hx, hy = px, B.head_y(PS, py)
        if VV["scene"] == "garden" and not (sub == "verse" and t >= pb and m == "head"): sunhat(d, hx, hy - 150)
        if splat: cream(d, hx, hy, PS / 0.6)
        if wet: S.wet(d, hx, hy - 170, t)
        if snowhead: snowpile(d, hx) if False else d.chord([hx - 140, hy - 260, hx + 140, hy - 90], 180, 360, fill=(255, 255, 255), outline=OUTL, width=5)
        if twist and (t >= pa or sub == "outro"): partyhat(d, hx, hy - 160, (232, 52, 52))
    # second place (behind)
    if VV["scene"] == "party" and not twist: present(d, X2, FL - 10, 1.0, lid=clamp((t - pb) / 0.15) if sub == "verse" and t >= pb else 0)
    if m == "cup": teacup(d, X2, FL - 330)
    if m == "lamp": lamp(d, X2)
    if m == "snow": snowpile(d, X2)
    back_items = []
    if chase:
        if not front_p: draw_papa()
        if not front_f: draw_frog()
    if g == "launch" and not chase: thing(d, g, t); draw_papa(); draw_frog(); chair_front(d)
    elif twist and not chase:
        thing(d, g, t, lid if t < pb or sub != "verse" else 1.0)
        if fspring: spring(d, fspring[0], fspring[1], fspring[1] - fspring[2])
        draw_papa(); fsp = fspring; fspring = None; draw_frog(); fspring = fsp
        if not (papa_vis and py < TOP[g] + 300 and t >= pa) and t < pa: pass
    else:
        thing(d, g, t, lid)
        if g == "launch": chair_front(d)
        if chase:
            if front_p: draw_papa()
            if front_f: draw_frog()
        elif sub == "verse" and m == "head" and t >= pb:
            draw_papa(); draw_frog(); sunhat(d, fx, fy - 125)
        else: draw_frog(); draw_papa()
    if twist and sub == "verse" and t < pa and not chase and papa_vis is False: pass
    # Barsy
    if barsy_vis or barsy_pop is not None:
        if barsy_pop is not None:
            spring(d, OX, TOP["papa"], TOP["papa"] - barsy_pop); B.put(img, "kid", KS, OX, TOP["papa"] + 150 - barsy_pop, arm=150, arm_l=-150, laugh=km < 0.2, mouth=km)
            d = ImageDraw.Draw(img); partyhat(d, OX, B.head_y(KS, TOP["papa"] + 150 - barsy_pop) - 160)
        else:
            jy = abs(math.sin(t * 7)) * 28 * cheer
            B.put(img, "kid", KS, BX, FL - jy, mirror=True, arm=150 if cheer > 0.5 else 70 + 40 * math.sin(t * 6), arm_l=-150 if cheer > 0.5 else -30,
                  mouth=km, laugh=cheer > 0.5 and km < 0.2, look=(12, -4)); d = ImageDraw.Draw(img)
    # pops & texts
    for p, (x_, y_) in ((pa, (OX, TOP[g] - 260)), (pb, (X2 if m in ("present", "cup", "lamp", "snow") else (px if m in ("head", "face") else (BX + 60 if m == "boo" else OX)), 330))):
        if sub in ("verse", "hook") and 0 <= t - p < 1.4:
            B.bubble(d, x_, max(200, min(y_, 330)), "POP!", (232, 52, 52), pop(t - p, 0.2) * 1.1); K.confetti(d, x_, y_ + 60, t - p, 30, seed=int(p))
    if sub == "verse" and L is not None and L["li"] == 6 and t >= L["starts"][4]:
        k = K.token_idx(L, t); n = {4: 1, 5: 2, 6: 3}.get(k, 3)
        B.big_text(d, (W / 2, 230), str(n), 190, (250, 140, 30), pop(t - L["starts"][min(k, 6)], 0.15))
        B.big_text(d, (W / 2, 380), "Say POP!", 90, (45, 110, 230), 1.0)
    if sub == "verse" and L is not None and L["li"] in (4, 5): B.big_text(d, (W / 2, 260), "Where's Froggy?" if not twist else "Where's Barsy?", 100, (60, 185, 80), pop(t - ls[4]["t0"], 0.3))
    if sub == "hook": B.rainbow_text(d, W / 2, 110, "POP! GOES THE FROGGY!", 120, max(0.92, pop(t, 0.3)))
    elif sub == "meet":
        tl = t - HOOK; B.rainbow_text(d, W / 2, 110, "Pop! Goes the Froggy", 120, pop(tl - 0.2, 0.4))
        if tl > 3.0: B.bubble(d, 560, 420, "Hide and seek!", (45, 110, 230), pop(tl - 3.0, 0.3) * 0.85)
    elif sub == "verse" and t < v0: S.banner(d, W, VV["banner"], t - (v0 - 3.0), BCOL[vi], y=250)
    if L is not None: K.karaoke(d, L, t, W, 1030, size=60)
    if sub == "outro": S.outro(img, d, W, t - OUTRO, "POP! Great singing!")
    if sub == "verse": S.dots(d, len(V), vi)
    return B.cinematic(img, vignette=0.08)

def thumbnail(path):
    img = S.burst(W, H, (255, 120, 170), (255, 70, 130), 1000, 600).convert("RGB"); d = ImageDraw.Draw(img)
    thing(d, "splat", 0.3)
    spring(d, OX, TOP["splat"], TOP["splat"] - 260); K.frog(img, OX, TOP["splat"] - 230, 0.95); d = ImageDraw.Draw(img)
    B.put(img, "papa", 1.05, 1560, 1300, arm=150, arm_l=-150, mouth=1.0, brows=1, look=(-12, -6)); d = ImageDraw.Draw(img)
    cream(d, 1560, B.head_y(1.05, 1300), 1.6)
    B.put(img, "kid", 0.95, 300, 1150, mirror=True, arm=150, arm_l=-150, laugh=True); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["POP!"], 360, 10, [230], [(255, 230, 60)])
    B.bubble(d, 1500, 170, "SURPRISE!", (232, 52, 52), 1.25)
    return S.thumb_save(img, path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1), [(round(a, 1), round(c, 1)) for a, b, c in VT])
    K.main(sys.modules[__name__], "pop_goes_the_froggy", (W, H))
