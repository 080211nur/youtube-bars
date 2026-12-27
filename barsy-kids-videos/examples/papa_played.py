"""Papa Played ONE! — counting 1-10 song, 16:9, ~6.3 min. "This Old Man" tune (PD), ORIGINAL lyrics.
Each number Papa plays tap-tap on something new, everyone claps, Papa dances round the room... then a surprise:
1 drum (BOOM - Papa jumps), 2 shoe (it hops away!), 3 apple tree (BONK BONK), 4 door (Froggy BOO!), 5 beehive (Papa's turn;
buzzy bees chase Papa), 6 xylophone (the stick boinks Papa), 7 oven (DING - cupcake on his head), 8 gate (Froggy's turn;
a duck chases Papa), 9 washing line (socks on his ears), 10 hen (BAWK - egg on his head - a chick says PEEP!),
COUNT WITH ME 1-10, SUPER SLOW, SUPER FAST."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import farm as F
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1920, 1080
FL = 960
BX, FX, PX, OBX = 260, 470, 820, 1420
PS, KS, FS = 0.68, 0.6, 0.48
NUM = ["ONE", "TWO", "THREE", "FOUR", "FIVE", "SIX", "SEVEN", "EIGHT", "NINE", "TEN"]

def l1(n): return S.mel(f"Pa ~pa played, he played {n}!", "G5 E5 G5 G5 E5 G5", "1 1 2 1 1 2") if n not in ("SEV ~EN",) else \
    S.mel(f"Pa ~pa played, he played {n}!", "G5 E5 G5 G5 E5 G5 G5", "1 1 2 1 1 1 1")
def l2(x):
    n = len(x.split())
    return S.mel(x, "A5 G5 F5 E5 D5 E5 F5" if n == 7 else "A5 G5 F5 E5 D5 E5 F5 F5", "1 1 1 1 1 1 2" if n == 7 else "1 1 1 1 1 1 1 1")
L3 = S.mel("With a clap, clap, clap and a tap, tap, tap,", "E5 F5 G5 C5 C5 C5 C5 D5 E5 F5", ".5 .5 1 .5 .5 1 .5 .5 1 2")
L4 = S.mel("Pa ~pa Bar ~sy danc ~es round the room!", "G5 D5 D5 F5 E5 D5 C5 C5 C5", ".5 .5 1 .5 .5 1 1 1 2")
SPOT = ["drum", "shoe", "tree", "door", "hive", "xylo", "oven", "gate", "line", "hen"]
TAP = ["he played tap ~tap on his drum,", "he played tap ~tap on his shoe,", "he played tap ~tap on a tree,", "he played tap ~tap on the door,",
       "he played tap ~tap on a hive,", "he played tap ~tap with some sticks,", "he played tap ~tap on the ov ~en,", "he played tap ~tap on the gate,",
       "he played tap ~tap on the line,", "he played tap ~tap on a hen,"]
V = []
for i in range(10):
    nm = NUM[i] if NUM[i] != "SEVEN" else "SEV ~EN"
    ban = f"{i + 1}!" + {4: "  PAPA'S TURN!", 7: "  FROGGY'S TURN!"}.get(i, "")
    V.append(dict(n=i, spot=SPOT[i], banner=ban, bpm=118, voice={4: "papa", 7: "frog"}.get(i, "kid"), after=3.8 if i < 9 else 16.0,
                  l=[l1(nm), l2(TAP[i]), L3, L4]))
V.append(dict(n=0, spot="drum", banner="SUPER SLOW...", bpm=80, voice="all", after=3.8, l=[l1("ONE"), l2(TAP[0]), L3, L4]))
V.append(dict(n=9, spot="hen", banner="SUPER FAST!", bpm=190, voice="all", after=4.0, l=[l1("TEN"), l2(TAP[9]), L3, L4]))
V.append(dict(n=2, spot="tree", banner="FROGGY SINGS!", bpm=128, voice="frog", after=3.8, l=[l1("THREE"), l2(TAP[2]), L3, L4]))
V.append(dict(n=7, spot="gate", banner="SING ALONG!", bpm=118, voice="all", after=4.2, l=[l1("EIGHT"), l2(TAP[7]), L3, L4]))
V.append(dict(n=5, spot="xylo", banner="SUPER SUPER FAST!", bpm=220, voice="all", after=3.8, l=[l1("SIX"), l2(TAP[5]), L3, L4]))
HOOK, MEET = 5.0, 6.5
LINES, VT, T_END = S.timeline(V, HOOK + MEET)
OUTRO = T_END + 0.3; TOTAL = OUTRO + 10.0
CH = [["C", "G"], ["F", "G"], ["C", "F"], ["G", "C"]]

def vinfo(vi): return S.vlines(LINES, vi)

# ---------------- audio ----------------
def papa_ho(n=3):
    return np.concatenate([np.concatenate([K.word([(0, "o"), (1, "o")], [(0, 230), (1, 200)], 0.2, 0.5, 9 + k), np.zeros(int(0.08 * K.SR))]) for k in range(n)])
def whoa(): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, 3)
def tap_snd(mix, st, spot, k):
    if spot == "drum": S.drum(mix, st, 0.4)
    elif spot == "xylo": mix.tone(st, K.NOTE[["C6", "E6", "G6", "C6"][k % 4]], 0.4, 0.12, "glock")
    elif spot == "hen": mix.add(st, S.cluck(0.25))
    elif spot == "hive": mix.add(st, S.buzz(0.25, 0.15))
    elif spot == "shoe": mix.add(st, S.squeak(0.3))
    elif spot == "oven": mix.tone(st, 1800, 0.15, 0.06, "bell")
    else: mix.thud(st, 0.25); mix.tone(st, 900, 0.05, 0.05, "pluck")

def gag_sfx(mix, spot, A, n):
    if spot == "drum": S.drum(mix, A + 0.3, 0.8); mix.add(A + 0.4, S.whistle_slide(400, 1300, 0.6)); mix.add(A + 0.45, whoa(), 0.9, mouth="papa"); mix.thud(A + 1.3, 0.5)
    if spot == "shoe":
        for k in range(6): mix.add(A + 0.4 + k * 0.4, S.squeak(0.3)); mix.boing(A + 0.4 + k * 0.4, 0.15)
        mix.add(A + 1.0, whoa(), 0.8, mouth="papa")
    if spot == "tree":
        for k in range(3): mix.add(A + 0.5 + k * 0.4, S.whistle_slide(1200, 500, 0.3, 0.12)); mix.thud(A + 0.8 + k * 0.4, 0.45); mix.boing(A + 0.85 + k * 0.4, 0.2)
        mix.add(A + 2.2, papa_ho(2), 0.7, mouth="papa")
    if spot == "door": mix.add(A + 0.3, S.squeak(0.3)); mix.add(A + 0.6, B.word_hey(), 1.0, mouth="frog"); mix.add(A + 0.75, whoa(), 0.9, mouth="papa"); mix.thud(A + 1.3, 0.5)
    if spot == "hive": mix.add(A + 0.2, S.buzz(3.2, 0.2)); mix.add(A + 0.6, whoa(), 0.8, mouth="papa")
    if spot == "xylo":
        for k in range(8): mix.tone(A + 0.2 + k * 0.08, K.NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6"][k]], 0.4, 0.1, "glock")
        mix.add(A + 1.1, S.whistle_slide(1500, 600, 0.5, 0.15)); mix.boing(A + 1.6, 0.4); mix.add(A + 1.7, B.word_wow(), 0.7, mouth="kid")
    if spot == "oven": mix.chime(A + 0.3, (2093.0,), 0.15); mix.pop(A + 0.6, 0.7); mix.add(A + 0.6, S.whistle_slide(500, 1300, 0.5)); mix.add(A + 1.3, S.splat(0.5)); mix.add(A + 1.6, papa_ho(2), 0.8, mouth="papa")
    if spot == "gate":
        mix.add(A + 0.3, S.squeak(0.4))
        for k in range(5): mix.add(A + 0.7 + k * 0.5, F.animal_sound("quack", 0.3), 0.5)
        mix.add(A + 0.9, whoa(), 0.8, mouth="papa")
    if spot == "line":
        for k in range(4): mix.add(A + 0.4 + k * 0.2, S.whoosh(0.25, 0.3, seed=k))
        mix.add(A + 1.6, papa_ho(2), 0.7, mouth="papa")
    if spot == "hen":
        mix.add(A + 0.3, S.cluck(0.6)); mix.pop(A + 0.7, 0.6); mix.add(A + 0.7, S.whistle_slide(500, 1400, 0.5)); mix.add(A + 1.3, S.splat(0.5))
        mix.add(A + 1.5, whoa(), 0.8, mouth="papa")
        mix.add(A + 2.6, K.word([(0, "i"), (1, "i")], [(0, 1500), (1, 1250)], 0.22, 0.4, 4), 0.8); mix.chime(A + 2.8, (1568.0, 2093.0), 0.08)
    mix.add(A + 1.8 + (0.6 if spot in ("hen", "hive") else 0), B.load_clip("ha_ha_ha"), 1.0, mouth="kid")

def build_audio(path):
    mix = B.Mixer(TOTAL)
    mix.add(0.1, S.cluck(0.6)); mix.pop(0.5, 0.6); mix.add(0.5, S.whistle_slide(500, 1400, 0.5)); mix.add(1.1, S.splat(0.6))
    mix.add(1.3, whoa(), 0.9, mouth="papa"); mix.add(2.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    K.groove(mix, 2.5, HOOK + MEET, 60 / 118, ["C", "G"], gain=0.7); mix.add(HOOK + 3.2, B.word_hey(), 0.8, mouth="kid")
    for vi, VV in enumerate(V):
        v0, v1, v2 = VT[vi]; beat = 60 / VV["bpm"]; ls = vinfo(vi); A = v1 + 0.15
        if VV["banner"]: S.banner_sfx(mix, v0, beat)
        for L in ls: K.groove(mix, L["t0"], L["t1"], beat, CH[L["li"]], "soft" if VV["bpm"] < 100 else "bouncy", 0.8)
        S.sing_verse(mix, VV, ls, seed=vi * 47)
        for k in (3, 4): tap_snd(mix, ls[1]["starts"][k], VV["spot"], k)
        for k in (2, 3, 4): mix.clap(ls[2]["starts"][k], 0.35)
        for k in (7, 8, 9): tap_snd(mix, ls[2]["starts"][k], VV["spot"], k)
        gag_sfx(mix, VV["spot"], A, VV["n"])
        if vi == 9:   # count with me 1..10
            for k in range(10): mix.tone(A + 5.0 + k * 1.0, K.NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6", "D6", "E6"][k]], 0.5, 0.12, "glock"); mix.pop(A + 5.0 + k * 1.0, 0.3)
            mix.add(A + 15.0, B.word_yay(), 1.0, mouth="kid"); mix.chime(A + 15.0, (1046.5, 1318.5, 1568.0, 2093.0), 0.09)
    K.groove(mix, OUTRO, TOTAL, 60 / 118, ["C", "F", "G", "C"])
    mix.add(OUTRO + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); mix.add(OUTRO + 0.7, papa_ho(3), 0.8, mouth="papa")
    mix.chime(OUTRO + 2.0, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.09)
    return mix.save(path)

MOUTH = {}

# ---------------- drawing ----------------
def make_bg():
    img = B.gradient(W, H, (120, 195, 250), (215, 240, 255)); d = ImageDraw.Draw(img)
    K.cloud(d, 330, 150, 0.8); K.cloud(d, 1250, 120, 0.6); K.sun(d, 1790, 150, 70, 0.3)
    d.ellipse([-300, 560, 1000, 900], fill=(150, 210, 120)); d.ellipse([900, 580, 2300, 900], fill=(140, 200, 110))
    d.rectangle([0, 760, W, H], fill=(120, 195, 90)); K.grass(d, W, 765); K.flowers(d, W, 800, 1060, seed=9, n=28)
    return img
BG = make_bg()

def drum(d, x, hit=0.0, s=1.0):
    y = FL - 10; w = 150 * s; h = 220 * s
    d.rectangle([x - w, y - h, x + w, y], fill=(232, 52, 52), outline=OUTL, width=7)
    for k in range(7): d.line([(x - w + k * w / 3, y - h), (x - w + (k + 0.5) * w / 3, y)], fill=(255, 255, 255), width=6)
    d.ellipse([x - w, y - h - 45 * s + 10 * hit, x + w, y - h + 45 * s + 10 * hit], fill=(255, 245, 225), outline=OUTL, width=7)

def shoe(d, x, y, s=1.0, rot=0.0):
    d.chord([x - 150 * s, y - 120 * s, x + 150 * s, y + 40 * s], 180, 360, fill=(60, 140, 240), outline=OUTL, width=6)
    d.rectangle([x - 150 * s, y - 40 * s, x + 150 * s, y], fill=(255, 255, 255), outline=OUTL, width=6)
    for k in range(3): d.line([(x - 50 * s + k * 30 * s, y - 100 * s), (x - 20 * s + k * 30 * s, y - 60 * s)], fill=(255, 255, 255), width=5)

def tree(d, x, apples):
    d.rectangle([x - 40, FL - 380, x + 40, FL], fill=(130, 90, 60), outline=OUTL, width=6)
    for (dx, dy, r) in [(-120, -430, 130), (120, -430, 130), (0, -540, 150)]: d.ellipse([x + dx - r, FL + dy - r, x + dx + r, FL + dy + r], fill=(80, 170, 80), outline=OUTL, width=6)
    for (ax, ay) in apples: d.ellipse([ax - 26, ay - 26, ax + 26, ay + 26], fill=(232, 52, 52), outline=OUTL, width=4); d.line([(ax, ay - 26), (ax + 6, ay - 40)], fill=(100, 70, 40), width=4)

def door(d, x, op=0.0):
    d.rectangle([x - 140, FL - 470, x + 140, FL], fill=(60, 40, 40), outline=OUTL, width=8)
    w = 280 * (1 - 0.85 * op)
    d.rectangle([x - 140, FL - 470, x - 140 + w, FL], fill=(170, 110, 70), outline=OUTL, width=7)
    if w > 80: d.ellipse([x - 140 + w - 50, FL - 250, x - 140 + w - 26, FL - 226], fill=(255, 205, 60), outline=OUTL, width=3)

def hive(d, x):
    d.line([(x - 300, FL - 610), (x + 250, FL - 640)], fill=(130, 90, 60), width=26); d.line([(x, FL - 625), (x, FL - 580)], fill=OUTL, width=6)
    for k in range(5): w = 70 + 22 * min(k, 4 - k) * 1.6; y = FL - 580 + k * 46; d.ellipse([x - w, y, x + w, y + 56], fill=(255, 200, 60), outline=OUTL, width=5)
    d.ellipse([x - 22, FL - 400, x + 22, FL - 370], fill=OUTL)
    d.rectangle([x + 320, FL - 300, x + 340, FL], fill=(130, 90, 60))

def bee(d, x, y, t, k):
    d.ellipse([x - 22, y - 14, x + 22, y + 14], fill=(255, 210, 50), outline=OUTL, width=3)
    d.line([(x - 4, y - 14), (x - 4, y + 14)], fill=OUTL, width=5); d.line([(x + 8, y - 12), (x + 8, y + 12)], fill=OUTL, width=5)
    wy = 6 * math.sin(t * 50 + k); d.ellipse([x - 12, y - 32 + wy, x + 6, y - 12], fill=(230, 245, 255), outline=OUTL, width=2)

def xylo(d, x, glow=-1):
    for k in range(8):
        h = 230 - k * 18; bx = x - 260 + k * 70
        d.rounded_rectangle([bx - 28, FL - 120 - h / 2, bx + 28, FL - 120 + h / 2], radius=10, fill=B.RAINBOW[k % 6] if k != glow else (255, 255, 255), outline=OUTL, width=5)
    d.line([(x - 300, FL - 120), (x + 300, FL - 120)], fill=OUTL, width=6)
    for sx in (-1, 1): d.line([(x + sx * 280, FL - 110), (x + sx * 290, FL)], fill=(130, 90, 60), width=12)

def oven(d, x, op=0.0):
    d.rounded_rectangle([x - 190, FL - 420, x + 190, FL], radius=20, fill=(240, 240, 245), outline=OUTL, width=7)
    for k in range(3): d.ellipse([x - 140 + k * 100, FL - 400, x - 100 + k * 100, FL - 360], fill=(80, 80, 90), outline=OUTL, width=3)
    d.rounded_rectangle([x - 150, FL - 330 - 60 * op, x + 150, FL - 60], radius=14, fill=(60, 60, 80) if op < 0.5 else (40, 30, 30), outline=OUTL, width=6)
    d.rounded_rectangle([x - 120, FL - 300, x + 120, FL - 120], radius=10, fill=(255, 170, 60) if op < 0.5 else (255, 120, 40))

def cupcake(d, x, y, s=1.0):
    d.polygon([(x - 50 * s, y - 50 * s), (x + 50 * s, y - 50 * s), (x + 36 * s, y + 20 * s), (x - 36 * s, y + 20 * s)], fill=(250, 150, 190), outline=OUTL)
    d.ellipse([x - 60 * s, y - 110 * s, x + 60 * s, y - 30 * s], fill=(255, 245, 230), outline=OUTL, width=4)
    d.ellipse([x - 14 * s, y - 135 * s, x + 14 * s, y - 107 * s], fill=(232, 52, 52), outline=OUTL, width=3)

def gate(d, x, op=0.0):
    for px in (x - 330, x + 230): d.rectangle([px, FL - 330, px + 40, FL], fill=(255, 255, 255), outline=OUTL, width=5)
    w = 520 * (1 - 0.8 * op)
    for k in range(6):
        bx = x - 290 + k * w / 6; d.rectangle([bx, FL - 280, bx + 30, FL - 20], fill=(250, 250, 250), outline=OUTL, width=4)
    d.rectangle([x - 290, FL - 230, x - 290 + w, FL - 200], fill=(250, 250, 250), outline=OUTL, width=4); d.rectangle([x - 290, FL - 100, x - 290 + w, FL - 70], fill=(250, 250, 250), outline=OUTL, width=4)

def wline(d, x, gone=0, t=0.0):
    d.line([(x - 340, FL - 420), (x + 340, FL - 420)], fill=OUTL, width=5)
    for px in (x - 360, x + 360): d.rectangle([px - 12, FL - 440, px + 12, FL], fill=(130, 90, 60), outline=OUTL, width=4)
    for k in range(gone, 6):
        sx = x - 280 + k * 112; sock(d, sx, FL - 420, B.RAINBOW[k], 4 * math.sin(t * 3 + k))

def sock(d, x, y, col, rot=0.0):
    d.rounded_rectangle([x - 22, y, x + 22, y + 110], radius=14, fill=col, outline=OUTL, width=4)
    d.rounded_rectangle([x - 22, y + 70, x + 52, y + 112], radius=18, fill=col, outline=OUTL, width=4)
    d.rectangle([x - 22, y, x + 22, y + 20], fill=(255, 255, 255), outline=OUTL, width=3)

def hen(d, x, feet, t, mouth=0.0, egg=0.0):
    d.ellipse([x - 230, feet - 70, x + 230, feet + 20], fill=(200, 150, 80), outline=OUTL, width=6)   # nest
    d.ellipse([x - 150, feet - 260, x + 150, feet - 20], fill=(255, 255, 255), outline=OUTL, width=6)
    d.ellipse([x + 60, feet - 330, x + 190, feet - 190], fill=(255, 255, 255), outline=OUTL, width=6)
    for k in range(3): d.ellipse([x + 90 + k * 28, feet - 360, x + 120 + k * 28, feet - 316], fill=(232, 52, 52), outline=OUTL, width=3)
    d.polygon([(x + 185, feet - 270), (x + 235 + 10 * mouth, feet - 255), (x + 185, feet - 238)], fill=(250, 170, 30), outline=OUTL)
    d.ellipse([x + 130, feet - 290, x + 150, feet - 268], fill=OUTL)
    d.polygon([(x - 150, feet - 160), (x - 230, feet - 250), (x - 200, feet - 130)], fill=(255, 255, 255), outline=OUTL)
    d.ellipse([x - 60, feet - 180, x + 60, feet - 90], fill=(240, 240, 240), outline=OUTL, width=4)

def egg_on_head(d, x, y, crack):
    d.ellipse([x - 60, y - 90, x + 60, y + 50], fill=(255, 250, 235), outline=OUTL, width=5)
    if crack:
        d.line([(x - 60, y - 20), (x - 30, y - 40), (x, y - 15), (x + 30, y - 40), (x + 60, y - 20)], fill=OUTL, width=5)

def chick(d, x, y, t):
    r = 46; d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 225, 70), outline=OUTL, width=4)
    for sx in (-1, 1): d.ellipse([x + sx * 17 - 7, y - 20, x + sx * 17 + 7, y - 4], fill=OUTL)
    d.polygon([(x - 12, y + 2), (x + 12, y + 2), (x, y + 18)], fill=(250, 140, 30), outline=OUTL)

def spot_draw(img, d, spot, t, u, papa_xy):
    """u = seconds since the gag started (None before). Returns extra papa flags."""
    fl = {}; x = OBX
    if spot == "drum":
        hit = 1.0 if u is not None and 0.3 < u < 0.5 else 0.0; drum(d, x, hit)
        if u is not None and 0.3 < u < 1.3: fl["jump"] = 380 * math.sin(math.pi * clamp((u - 0.4) / 0.9)); fl["wow"] = True
        if u is not None and u > 1.3: fl["dizzy"] = True
    elif spot == "shoe":
        if u is None or u < 0.4: shoe(d, x, FL - 10)
        else:
            k = clamp((u - 0.4) / 2.6); sx = x - (x + 300) * k; sy = FL - 10 - abs(math.sin(k * math.pi * 6)) * 160
            shoe(d, sx, sy); fl["chase"] = sx + 260; fl["wow"] = True
    elif spot == "tree":
        apples = [(x - 150, FL - 450), (x + 140, FL - 460), (x, FL - 580), (x - 60, FL - 380), (x + 80, FL - 360)]
        if u is not None:
            px, py = papa_xy; hy = B.head_y(PS, py) - 170
            for k in range(3):
                a0 = 0.5 + k * 0.4; v = u - a0
                if v > 0:
                    ax, ay = apples[k]
                    if v < 0.3: apples[k] = (ax + (px - ax) * v / 0.3, ay + (hy - ay) * (v / 0.3) ** 2)
                    else:
                        w_ = v - 0.3; apples[k] = (px + (60 + 40 * k) * w_ * (1 if k % 2 else -1) * 3, hy - 200 * math.sin(math.pi * clamp(w_ / 0.6)) + 900 * max(0, w_ - 0.6) ** 2)
                    fl["dizzy"] = u > 1.4; fl["bonk"] = True
        tree(d, x, apples)
    elif spot == "door":
        op = clamp((u - 0.3) / 0.3) if u is not None else 0.0
        door(d, x, op)
        if op > 0.5:
            K.frog(img, x, FL - 10 - 40 * pop(u - 0.5, 0.25), 0.62); d = ImageDraw.Draw(img)
            if u < 2.0: B.bubble(d, x + 30, FL - 600, "BOO!", (60, 185, 80), pop(u - 0.6, 0.2) * 1.1)
            fl["wow"] = u < 1.4; fl["jump"] = 200 * math.sin(math.pi * clamp((u - 0.7) / 0.6)); fl["sit"] = u > 1.3
    elif spot == "hive":
        hive(d, x)
        if u is not None:
            px, py = papa_xy; k = clamp((u - 0.4) / 3.0); fl["run"] = PX + 600 * math.sin(k * math.pi * 2) * -1 if k < 1 else None; fl["wow"] = k < 1
            for j in range(7):
                bxp = (fl["run"] if fl["run"] is not None else px) + 120 + 60 * math.cos(t * 7 + j); byp = B.head_y(PS, py) - 120 + 40 * math.sin(t * 9 + j * 2)
                if u < 0.4: bxp, byp = x + 40 * math.cos(t * 7 + j), FL - 420 + 30 * math.sin(t * 9 + j)
                if k >= 1: bxp, byp = x + 50 * math.cos(t * 7 + j), FL - 400 + 30 * math.sin(t * 9 + j)
                bee(d, bxp, byp, t, j)
        else:
            for j in range(3): bee(d, x + 60 * math.cos(t * 3 + j * 2), FL - 400 + 30 * math.sin(t * 4 + j), t, j)
    elif spot == "xylo":
        glow = int((u - 0.2) / 0.08) if u is not None and 0.2 < u < 0.9 else -1
        xylo(d, x, glow)
        if u is not None and 0.2 < u < 1.6:
            for k in range(6):
                nx = x - 200 + k * 80 + 40 * math.sin(t * 4 + k); ny = FL - 350 - (u - 0.2) * 260 - 30 * k
                d.text((nx, ny), "♪", font=B.font(70), fill=B.RAINBOW[k], stroke_width=3, stroke_fill=OUTL, anchor="mm")
        if u is not None and 1.1 < u:
            px, py = papa_xy; v = clamp((u - 1.1) / 0.5); hx, hy = px, B.head_y(PS, py) - 170
            sx_, sy_ = x + (hx - x) * v, FL - 200 + (hy - FL + 200) * v - 300 * math.sin(math.pi * v)
            if u < 2.2: d.line([(sx_ - 50, sy_ - 50), (sx_ + 50, sy_ + 50)], fill=(130, 90, 60), width=12); d.ellipse([sx_ + 34, sy_ + 34, sx_ + 66, sy_ + 66], fill=(232, 52, 52), outline=OUTL, width=3)
            fl["dizzy"] = u > 1.6
    elif spot == "oven":
        op = 1.0 if u is not None and u > 0.5 else 0.0; oven(d, x, op)
        if u is not None and u > 0.6:
            px, py = papa_xy; v = clamp((u - 0.6) / 0.7); hx, hy = px, B.head_y(PS, py) - 150
            cx, cy = x + (hx - x) * v, FL - 200 + (hy - FL + 200) * v - 300 * math.sin(math.pi * v)
            fl["cupcake"] = (cx, cy); fl["wow"] = u < 1.6
        if u is not None and 0.3 < u < 1.5: B.bubble(d, x, FL - 560, "DING!", (250, 140, 30), pop(u - 0.3, 0.2) * 0.9)
    elif spot == "gate":
        op = clamp((u - 0.3) / 0.4) if u is not None else 0.0; gate(d, x, op)
        if u is not None and u > 0.6:
            k = clamp((u - 0.6) / 2.6); dx = x - (x + 400) * k; fl["duck"] = (dx, u)
            fl["chase"] = dx - 260; fl["wow"] = True
    elif spot == "line":
        gone = 0 if u is None else min(6, int(clamp((u - 0.4) / 0.8) * 6 + 0.001))
        wline(d, x, gone, t)
        fl["socks"] = gone
    elif spot == "hen":
        hen(d, x, FL - 10, t, mouth=1.0 if u is not None and u < 0.8 else 0.0)
        if u is not None and u > 0.7:
            px, py = papa_xy; v = clamp((u - 0.7) / 0.6); hx, hy = px, B.head_y(PS, py) - 170
            ex, ey = x + (hx - x) * v, FL - 150 + (hy - FL + 150) * v - 350 * math.sin(math.pi * v)
            fl["egg"] = (ex, ey, u > 1.3, u > 2.6); fl["wow"] = 1.3 < u < 2.4
        if u is not None and u < 1.2: B.bubble(d, x + 200, FL - 520, "BAWK!", (232, 52, 52), pop(u - 0.2, 0.2) * 0.9)
    return fl

def frame(t):
    km = B.mouth_at(MOUTH.get("kid"), t); pm = B.mouth_at(MOUTH.get("papa"), t); fm = B.mouth_at(MOUTH.get("frog"), t)
    if t < HOOK: vi, sub = 9, "hook"
    elif t < HOOK + MEET: vi, sub = 0, "meet"
    elif t >= OUTRO: vi, sub = 9, "outro"
    else: vi, sub = S.verse_near(VT, t), "verse"
    VV = V[vi]; spot = VV["spot"]; v0, v1, v2 = VT[vi]; A = v1 + 0.15; ls = vinfo(vi)
    L = K.line_at(ls, t) if sub == "verse" else None
    img = BG.copy(); d = ImageDraw.Draw(img)
    # Papa position
    px, py = PX, FL + 10; arm, arm_l = 60 + 30 * math.sin(t * 5), -40; cheer = 0.3
    u = None
    if sub == "hook": u = t - 0.0 if t < 3.2 else 3.2; px = OBX - 330
    if sub == "outro": u = None
    if sub == "verse" and t >= v0:
        if L is not None and L["li"] == 0: arm = 150
        if L is not None and L["li"] == 1: px = OBX - 330; k = K.token_idx(L, t); arm = 100 + 40 * abs(math.sin(t * 12)) if k in (3, 4) else 90
        if L is not None and L["li"] == 2: cheer = 0.8
        if L is not None and L["li"] == 3:
            k2 = clamp((t - L["t0"]) / (L["t1"] - L["t0"])); px = PX + (OBX - 330 - PX) * k2 + 160 * math.sin(k2 * math.pi * 3); py = FL + 10 - abs(math.sin(t * 8)) * 50; arm, arm_l = 150, -150
        if t >= v1: px = OBX - 330; u = t - A if t >= A else None
    fl = spot_draw(img, d, spot, t, u if (u is None or u >= 0) else None, (px, py)); d = ImageDraw.Draw(img)
    if fl.get("chase") is not None: px = max(-200, fl["chase"])
    if fl.get("run") is not None: px = fl["run"]
    jy = fl.get("jump", 0)
    wow = fl.get("wow", False); laugh = (not wow) and (u is not None and u > 1.6 or sub == "outro")
    if wow: arm, arm_l = 150, -150
    # Barsy + Froggy audience (left)
    cl = (L is not None and L["li"] == 2) or (u is not None and u > 1.6) or sub == "outro"
    bj = abs(math.sin(t * 7)) * 26 * (1 if cl else 0.2)
    B.put(img, "kid", KS, BX, FL - bj, mirror=True, arm=-62 if (L is not None and L["li"] == 2) else (150 if cl else 60), arm_l=62 if (L is not None and L["li"] == 2) else (-150 if cl else -30),
          left_front=L is not None and L["li"] == 2 and int(t * 4) % 2 == 0, mouth=km, laugh=cl and km < 0.2, look=(12, -4)); d = ImageDraw.Draw(img)
    if not (spot == "door" and u is not None and u > 0.5):
        K.frog(img, FX, FL - 10 - abs(math.sin(t * 6)) * 30 * (1 if cl else 0.2), FS); d = ImageDraw.Draw(img)
    # Papa
    if fl.get("sit"): py = FL + 60
    B.put(img, "papa", PS, px, py - jy, arm=arm, arm_l=arm_l, mouth=max(pm, 0.95 if wow else 0), laugh=laugh and pm < 0.2, brows=1 if wow else 0,
          look=(10, -4), tilt=8 * math.sin(t * 10) if fl.get("dizzy") else 0); d = ImageDraw.Draw(img)
    hx, hy = px, B.head_y(PS, py - jy)
    if fl.get("duck"):
        dx, du = fl["duck"]; F.animal(d, "duck", dx, FL - abs(math.sin(du * 12)) * 20, 0.55, mouth=abs(math.sin(du * 8)), t=t)
        if du < 2.6: B.bubble(d, dx + 120, FL - 330, "QUACK!", (250, 140, 30), 0.7)
    if fl.get("dizzy"):
        for j in range(3): a = t * 6 + j * 2.09; B.star(d, hx + 110 * math.cos(a), hy - 180 + 20 * math.sin(a), 18, (255, 215, 60))
    if fl.get("cupcake"): cupcake(d, *fl["cupcake"], 1.0)
    if fl.get("socks"):
        for k in range(fl["socks"]):
            sock(d, hx - 150 + k * 60, hy - 200 + (k % 2) * 40, B.RAINBOW[k])
    if fl.get("egg"):
        ex, ey, landed, chick_out = fl["egg"]
        if chick_out: chick(d, hx, hy - 210 - abs(math.sin(t * 5)) * 20, t); B.bubble(d, hx + 200, hy - 360, "PEEP!", (250, 140, 30), 0.8)
        else: egg_on_head(d, ex if not landed else hx, ey if not landed else hy - 190, landed)
    # number board (progress 1..10)
    if sub == "verse" or sub == "outro":
        cur = VV["n"] if sub == "verse" else 9
        for k in range(10):
            x = 560 + k * 82; on = k <= cur if vi < 10 else True
            d.rounded_rectangle([x - 34, 26, x + 34, 94], radius=16, fill=B.RAINBOW[k % 6] if on else (255, 255, 255), outline=OUTL, width=4)
            d.text((x, 60), str(k + 1), font=B.font(44), fill=(255, 255, 255) if on else (180, 180, 190), stroke_width=3, stroke_fill=OUTL, anchor="mm")
    # big number while singing line 1
    if L is not None and L["li"] == 0:
        n = VV["n"] + 1; B.big_text(d, (PX + 330, 330), str(n), 240, B.RAINBOW[VV["n"] % 6], pop(t - L["t0"], 0.3) * (1 + 0.05 * math.sin(t * 9)))
        for k in range(n):   # n dots = counting objects
            B.star(d, 1180 + (k % 5) * 70, 230 + (k // 5) * 70, 26, (255, 215, 60))
    # COUNT WITH ME (after verse 10)
    if sub == "verse" and vi == 9 and u is not None and u > 4.7:
        cu = u - 5.0; B.big_text(d, (W / 2, 250), "COUNT WITH ME!", 110, (45, 110, 230), pop(u - 4.7, 0.3))
        for k in range(10):
            if cu >= k: B.big_text(d, (300 + k * 146, 430), str(k + 1), 120, B.RAINBOW[k % 6], pop(cu - k, 0.2))
        if cu > 10: K.confetti(d, W / 2, 400, cu - 10, 50)
    if sub == "hook": B.rainbow_text(d, W / 2, 140, "PAPA PLAYED TEN!", 130, max(0.92, pop(t, 0.3)))
    elif sub == "meet":
        B.rainbow_text(d, W / 2, 150, "Papa Played One! Count 1 to 10", 104, pop(t - HOOK - 0.2, 0.4))
        if t - HOOK > 2.8: B.bubble(d, 600, 420, "Let's count!", (45, 110, 230), pop(t - HOOK - 2.8, 0.3) * 0.85)
    elif sub == "verse" and t < v0:
        S.banner(d, W, VV["banner"], t - (v0 - 3.0), B.RAINBOW[VV["n"] % 6] if vi < 10 else (232, 52, 52), y=300, size=150 if len(VV["banner"]) < 6 else 120)
    if L is not None: K.karaoke(d, L, t, W, 1030, size=60)
    if sub == "outro": S.outro(img, d, W, t - OUTRO, "1 to 10! Great counting!", y=260)
    return B.cinematic(img, vignette=0.08)

def thumbnail(path):
    img = S.burst(W, H, (140, 220, 120), (80, 180, 90), 1300, 560).convert("RGB"); d = ImageDraw.Draw(img)
    hen(d, 1650, 1080, 0.0, 1.0)
    B.put(img, "papa", 1.15, 1100, 1350, arm=150, arm_l=-150, mouth=1.0, brows=1, look=(8, -10)); d = ImageDraw.Draw(img)
    hy = B.head_y(1.15, 1350); egg_on_head(d, 1100, hy - 290, True)
    d.ellipse([1100 - 100, hy - 410, 1100 + 100, hy - 260], fill=(255, 250, 235), outline=OUTL, width=6)
    d.line([(1000, hy - 330), (1040, hy - 360), (1080, hy - 320), (1120, hy - 360), (1160, hy - 320), (1200, hy - 340)], fill=OUTL, width=7)
    B.put(img, "kid", 0.9, 300, 1150, mirror=True, arm=150, arm_l=-150, laugh=True); d = ImageDraw.Draw(img)
    for k in range(10):
        x = 120 + (k % 5) * 110; y = 90 + (k // 5) * 120
        d.rounded_rectangle([x - 48, y - 50, x + 48, y + 50], radius=20, fill=B.RAINBOW[k % 6], outline=OUTL, width=6)
        d.text((x, y), str(k + 1), font=B.font(70), fill=(255, 255, 255), stroke_width=4, stroke_fill=OUTL, anchor="mm")
    S.thumb_words(d, ["COUNT", "1 TO 10!"], 1450, 20, [150, 150], [(255, 255, 255), (250, 200, 30)])
    B.bubble(d, 1640, 470, "BAWK!", (232, 52, 52), 1.15)
    return S.thumb_save(img, path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1), [(round(a, 1), round(c, 1)) for a, b, c in VT])
    K.main(sys.modules[__name__], "papa_played_one", (W, H))
