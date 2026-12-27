"""London Bridge — "Build it up with...!" 16:9, ~5.5 min. PD tune, original verses.
Barsy & Froggy build a bridge over a river, then Papa tests it: wooden blocks (SPLASH!), jelly (WOBBLE - BOING back
to the bank, dizzy), ice cream (melts - YUMMY Papa, ice cream on his nose), balloons (UP goes Papa... POP! SPLASH!),
spaghetti (sags - noodles on his head), pillows (BOING BOING - lands on the far side), SUPER FAST blocks,
stones (strong - HOORAY!) and a twist: Froggy cannonballs into the river and splashes everyone."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1920, 1080
BANK = 700                 # top of both banks (feet)
R0, R1 = 600, 1320         # river / bridge span
WATER = 905                # water surface
PC = 80                    # piece size
PS, KS, FS = 0.62, 0.6, 0.48
PAPA0, BARSY_X, FROG_X = 250, 1650, 1830

def m1(x7): return S.mel(x7, "G5 A5 G5 F5 E5 F5 G5", "1.5 .5 1 1 1 1 2")
def m2(x3): return S.mel(f"{x3} {x3}", "D5 E5 F5 E5 F5 G5", "1 1 2 1 1 2")
def m4(x4): return S.mel(x4, "D5 G5 E5 C5", "2 2 1 3")
FALL = m1("Lon ~don Bridge is fall ~ing down,")
def verse(kind, banner, build7, rep3, end4, bpm=120, after=3.8, voice="kid", chorus=None):
    ch = chorus or [FALL, m2("fall ~ing down,"), FALL, m4(end4)]
    return dict(kind=kind, banner=banner, bpm=bpm, after=after, voice=voice,
                l=[m1(build7), m2(rep3), m1(build7), m4("Test it, Pa ~pa!")] + ch)

V = [
    verse("blocks", None, "Build it up with wood ~en blocks,", "wood ~en blocks,", "SPLASH goes Pa ~pa!"),
    verse("jelly", "WOBBLY JELLY!", "Build it up with jel ~ly cubes,", "jel ~ly cubes,", "WOB ~BLE WOB ~BLE!"),
    verse("icecream", "ICE CREAM BRIDGE!", "Build it up with ice cream cones,", "ice cream cones,", "YUM ~MY, Pa ~pa!"),
    verse("balloons", "PAPA'S TURN!", "Build it up with big bal ~loons,", "big bal ~loons,", "UP goes Pa ~pa!", voice="papa", after=4.4),
    verse("spaghetti", "FROGGY'S TURN!", "Build it up with spa ~ghet ~ti,", "spa ~ghet ~ti,", "Nood ~ly Pa ~pa!", voice="frog"),
    verse("pillows", "SUPER SLOW...", "Build it up with soft pil ~lows,", "soft pil ~lows,", "BOING goes Pa ~pa!", bpm=88, after=4.2),
    verse("blocks", "SUPER FAST!", "Build it up with wood ~en blocks,", "wood ~en blocks,", "SPLASH goes Pa ~pa!", bpm=190, voice="all"),
    verse("icecream", "PAPA'S ICE CREAM!", "Build it up with ice cream cones,", "ice cream cones,", "YUM ~MY, Pa ~pa!", bpm=128, voice="papa"),
    verse("jelly", "SUPER SUPER FAST!", "Build it up with jel ~ly cubes,", "jel ~ly cubes,", "WOB ~BLE WOB ~BLE!", bpm=220, voice="all"),
    verse("stones", "SING ALONG!", "Build it up with stones so strong,", "stones so strong,", "HOO ~RAY, Pa ~pa!", voice="all", after=7.0,
          chorus=[m1("Lon ~don Bridge is strong and tall,"), m2("strong and tall,"), m1("Lon ~don Bridge is strong and tall,"), m4("HOO ~RAY, Pa ~pa!")]),
]
CH = ["C", "G", "C", "G", "C", "G", "C", "G"]
HOOK, MEET = 5.0, 6.5
LINES, VT, T_END = S.timeline(V, HOOK + MEET)
OUTRO = T_END + 0.3; TOTAL = OUTRO + 10.0
BCOL = [B.RAINBOW[(i * 2 + 4) % 6] for i in range(len(V))]

# bridge pieces: deck (9) + two pillars (2 each)
DECK = [(R0 + PC / 2 + i * PC, BANK + PC / 2) for i in range(9)]
PIL = [(760, BANK + PC * 1.5), (1160, BANK + PC * 1.5), (760, BANK + PC * 2.5), (1160, BANK + PC * 2.5)]
PIECES = PIL[2:] + PIL[:2] + DECK          # build order: bottom up, then the deck left -> right

def vinfo(vi):
    ls = S.vlines(LINES, vi); return ls, ls[0]["t0"], ls[2]["t1"], ls[3], ls[4]["t0"], ls[6]["t1"], ls[7]

# ---------------- audio ----------------
def papa_ho(n=3):
    return np.concatenate([np.concatenate([K.word([(0, "o"), (1, "o")], [(0, 230), (1, 200)], 0.2, 0.5, 9 + k), np.zeros(int(0.08 * K.SR))]) for k in range(n)])
def whoa(): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, 3)

def build_audio(path):
    mix = B.Mixer(TOTAL)
    # hook
    for k in range(4): mix.thud(0.3 + k * 0.12, 0.35)
    mix.add(0.6, whoa(), 1.0, mouth="papa"); mix.add(1.2, S.splash(1.0, 0.75)); mix.add(2.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    K.groove(mix, 2.4, HOOK + MEET, 0.5, ["C", "G", "C", "G"], gain=0.7)
    mix.add(HOOK + 2.5, B.word_hey(), 0.8, mouth="kid")
    for vi, VV in enumerate(V):
        v0, v1, v2 = VT[vi]; beat = 60 / VV["bpm"]; ls, b0, b1, L4, w0, w1, L8 = vinfo(vi); g = VV["kind"]; G = L8["t0"]; A = v1 + 0.15
        if VV["banner"]: S.banner_sfx(mix, v0, beat)
        for L in ls: K.groove(mix, L["t0"], L["t1"], beat, [CH[L["li"]], "F" if L["li"] % 2 == 0 else "C"], "soft" if VV["bpm"] < 100 else "bouncy", 0.8)
        S.sing_verse(mix, VV, ls, seed=vi * 37)
        for i in range(len(PIECES)):
            st = b0 + (b1 - b0) * i / len(PIECES); mix.pop(st, 0.25); mix.tone(st, K.NOTE[["C6", "D6", "E6", "G6"][i % 4]], 0.12, 0.04, "glock")
        if g == "blocks":
            for k in range(6): mix.thud(G + k * 0.1, 0.3)
            mix.add(G + 0.1, whoa(), 0.9, mouth="papa"); mix.add(G + 0.55, S.splash(1.0, 0.7)); mix.add(A + 0.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
            mix.add(A + 1.4, papa_ho(2), 0.7, mouth="papa"); mix.boing(A + 1.2, 0.3)
        if g == "jelly":
            for k in range(4): mix.boing(G + k * 0.45, 0.3)
            mix.add(A, S.whistle_slide(300, 1100, 0.7)); mix.boing(A + 1.0, 0.45); mix.add(A + 1.3, B.word_wow(), 0.8, mouth="kid")
        if g == "icecream":
            mix.add(G - 1.0, S.whistle_slide(900, 300, 1.0, 0.18)); mix.add(G + 0.4, papa_ho(2), 0.7, mouth="papa")
            mix.add(A + 0.4, K.word([(0, "u"), (1, "u")], [(0, 300), (1, 260)], 0.5, 0.5, 2), 0.8, mouth="papa"); mix.add(A + 1.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
        if g == "balloons":
            mix.add(G, S.whistle_slide(300, 1300, 1.6)); mix.add(G + 0.5, whoa(), 0.9, mouth="papa")
            mix.pop(A + 1.0, 0.8); mix.pop(A + 1.1, 0.6); mix.pop(A + 1.2, 0.7); mix.add(A + 1.25, S.whistle_slide(1300, 250, 0.6))
            mix.add(A + 1.85, S.splash(1.0, 0.75)); mix.add(A + 2.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
        if g == "spaghetti":
            mix.add(G - 0.6, S.whistle_slide(700, 200, 1.4, 0.2)); mix.add(G + 0.9, S.splash(0.8, 0.6)); mix.add(A + 0.6, B.word_wow(), 0.8, mouth="kid")
            mix.add(A + 1.6, papa_ho(2), 0.7, mouth="papa")
        if g == "pillows":
            for k in range(3): mix.boing(G + k * 0.7, 0.35 + 0.1 * k)
            mix.add(A, S.whistle_slide(400, 1200, 0.9)); mix.thud(A + 1.2, 0.4); mix.add(A + 1.4, B.word_yay(), 0.9, mouth="kid")
        if g == "stones":
            mix.add(G, B.word_yay(), 0.9, mouth="kid"); mix.chime(G + 0.3, (1046.5, 1318.5, 1568.0, 2093.0), 0.09)
            for k in range(4): mix.boing(A + 1.0 + k * 0.35, 0.25)
            mix.add(A + 2.6, S.whistle_slide(1000, 300, 0.7)); mix.add(A + 3.3, S.splash(1.3, 0.85))
            mix.add(A + 3.6, whoa(), 0.8, mouth="papa"); mix.add(A + 4.1, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    K.groove(mix, OUTRO, TOTAL, 0.5, ["C", "F", "G", "C"])
    mix.add(OUTRO + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); mix.add(OUTRO + 0.7, papa_ho(3), 0.8, mouth="papa")
    mix.chime(OUTRO + 2.0, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.09)
    return mix.save(path)

MOUTH = {}

# ---------------- drawing ----------------
def make_bg():
    img = B.gradient(W, H, (120, 195, 250), (210, 238, 255)); d = ImageDraw.Draw(img)
    K.cloud(d, 300, 120, 0.8); K.cloud(d, 1250, 90, 0.6); K.sun(d, 1780, 130, 70, 0.2)
    d.ellipse([-200, 500, 900, 900], fill=(150, 210, 120)); d.ellipse([1000, 520, 2200, 900], fill=(140, 200, 110))
    # river
    d.rectangle([R0 - 40, WATER - 10, R1 + 40, H], fill=(70, 160, 235))
    # banks (cliffs)
    for x0, x1 in ((0, R0), (R1, W)):
        d.rectangle([x0, BANK, x1, H], fill=(170, 120, 80), outline=OUTL, width=6)
        d.rectangle([x0, BANK - 14, x1, BANK + 22], fill=(110, 190, 80), outline=OUTL, width=5)
        rnd = random.Random(x0)
        for k in range(14): x, y = rnd.uniform(x0 + 30, x1 - 30), rnd.uniform(BANK + 70, H - 30); d.ellipse([x - 22, y - 14, x + 22, y + 14], fill=(150, 100, 65))
    K.grass(d, R0, BANK - 10, seed=3, n=50)
    return img
BG = make_bg()

def water_front(d, t):
    pts = [(R0 - 6, H)] + [(x, WATER + 8 * math.sin(x * 0.03 + t * 3)) for x in range(R0 - 6, R1 + 10, 20)] + [(R1 + 6, H)]
    d.polygon(pts, fill=(70, 160, 235)); d.line(pts[1:-1], fill=(255, 255, 255), width=5)
    for k in range(5):
        x = R0 + 80 + ((k * 150 + t * 40) % (R1 - R0 - 160)); d.arc([x - 30, WATER + 60 + k * 20, x + 30, WATER + 80 + k * 20], 200, 340, fill=(200, 235, 255), width=4)

def piece(img, d, kind, x, y, i, sq=0.0, rot=0.0, t=0.0, melt=0.0):
    h = PC * (1 - sq); w = PC * (1 + sq * 0.6)
    col = B.RAINBOW[i % 6]
    if kind == "blocks" or kind == "stones":
        L = Image.new("RGBA", (130, 130), (0, 0, 0, 0)); dl = ImageDraw.Draw(L)
        c = (150, 150, 160) if kind == "stones" else col
        dl.rounded_rectangle([25, 25, 105, 105], radius=10 if kind == "blocks" else 22, fill=c, outline=OUTL, width=5)
        if kind == "blocks": dl.text((65, 65), "ABCDEFGHIJKLMNO"[i], font=B.font(52), fill=(255, 255, 255), stroke_width=3, stroke_fill=OUTL, anchor="mm")
        else: dl.ellipse([40, 40, 60, 55], fill=(120, 120, 130)); dl.ellipse([70, 70, 92, 86], fill=(120, 120, 130))
        if rot: L = L.rotate(rot, resample=Image.BICUBIC)
        img.paste(L, (int(x - 65), int(y - 65)), L)
    elif kind == "jelly":
        jc = [(120, 220, 90), (240, 80, 120), (255, 170, 40)][i % 3]
        d.rounded_rectangle([x - w / 2, y + PC / 2 - h, x + w / 2, y + PC / 2], radius=22, fill=jc, outline=OUTL, width=5)
        d.ellipse([x - w / 2 + 12, y + PC / 2 - h + 10, x - w / 2 + 30, y + PC / 2 - h + 34], fill=(255, 255, 255))
    elif kind == "icecream":
        if y > BANK + PC:   # pillars are cones
            d.polygon([(x - 38, y - 40), (x + 38, y - 40), (x, y + 40)], fill=(230, 170, 90), outline=OUTL)
            for k in range(3): d.line([(x - 30 + k * 20, y - 40), (x - 4 + k * 10, y + 20)], fill=(200, 130, 60), width=3)
        else:
            sc = [(255, 170, 200), (170, 230, 200), (255, 245, 220)][i % 3]; hh = PC * (1 - 0.55 * melt)
            d.ellipse([x - 46 - 10 * melt, y + PC / 2 - hh, x + 46 + 10 * melt, y + PC / 2 + 4], fill=sc, outline=OUTL, width=4)
            if melt > 0.2:
                for k in range(2):
                    dy = 30 + 50 * melt * (1 + k) + 10 * math.sin(t * 3 + i)
                    d.ellipse([x - 20 + k * 30 - 8, y + PC / 2 + dy - 12, x - 20 + k * 30 + 8, y + PC / 2 + dy + 8], fill=sc, outline=OUTL, width=2)
    elif kind == "balloons":
        bc = B.RAINBOW[i % 6]; yy = y - 6 * math.sin(t * 3 + i)
        d.line([(x, yy + 40), (x + 6 * math.sin(t * 2 + i), yy + 75)], fill=OUTL, width=3)
        d.ellipse([x - 40, yy - 44, x + 40, yy + 40], fill=bc, outline=OUTL, width=4); d.ellipse([x - 22, yy - 30, x - 8, yy - 12], fill=(255, 255, 255))
    elif kind == "pillows":
        pc = [(190, 170, 255), (255, 190, 220), (170, 220, 255)][i % 3]
        d.rounded_rectangle([x - w / 2 - 4, y + PC / 2 - h, x + w / 2 + 4, y + PC / 2], radius=30, fill=pc, outline=OUTL, width=5)

def spaghetti(d, sag, t, droop_y=0):
    """deck of wavy noodles hanging between the banks, sag = 0..1"""
    for k in range(7):
        pts = []
        for j in range(37):
            u = j / 36; x = R0 + (R1 - R0) * u
            y = BANK + 14 + k * 9 + sag * 330 * math.sin(math.pi * u) + 4 * math.sin(u * 40 + k + t * 2)
            pts.append((x, y))
        d.line(pts, fill=OUTL, width=11); d.line(pts, fill=(255, 215, 90), width=6)
    for px in (760, 1160):   # noodle pillars
        if sag < 0.4:
            for k in range(4): d.line([(px - 20 + k * 13 + 6 * math.sin(yy * 0.1), yy) for yy in range(BANK + 70, WATER + 20, 10)], fill=(255, 215, 90), width=6)

def noodles_on(d, x, y):
    for k in range(5):
        d.line([(x - 80 + k * 30 + 12 * math.sin(j), y - 10 + j * 14) for j in range(8)], fill=(255, 215, 90), width=7)

def balloon_bunch(d, x, y, t, n=6):
    for k in range(n):
        a = -math.pi / 2 + (k - (n - 1) / 2) * 0.45; bx = x + 130 * math.cos(a) + 6 * math.sin(t * 3 + k); by = y + 60 * math.sin(a) - 10
        d.line([(x, y + 150), (bx, by + 40)], fill=OUTL, width=3)
        d.ellipse([bx - 44, by - 50, bx + 44, by + 44], fill=B.RAINBOW[k % 6], outline=OUTL, width=4)

def splash_col(d, x, y, tt, big=1.0):
    if tt < 0 or tt > 1.2: return
    h = 260 * big * math.sin(math.pi * clamp(tt / 1.0))
    d.polygon([(x - 120 * big, y), (x - 60 * big, y - h), (x - 20, y - h * 0.6), (x + 20, y - h), (x + 60 * big, y - h * 0.7), (x + 120 * big, y)],
              fill=(150, 210, 255), outline=OUTL)
    S.drops(d, x, y - h * 0.6, tt, 18, spread=big)

# --------- state ---------
def papa_state(t):
    """returns dict(x, y(feet), in_water, laugh, arms, extra...) and piece mode."""
    P = dict(x=PAPA0, y=BANK + 10, water=False, laugh=False, up=False, wow=False, dizzy=False, tilt=0, nose=False, noodles=False,
             balloons=None, behind_deck=False, wet=False)
    return P

def state(t):
    s = dict(vi=None, L=None, banner=None, bt=0, n_built=0, kind="blocks", fall=None, wob=0.0, melt=0.0, sag=0.0, splash=None,
             cheer=0.0, bubble=None, pieces=True, frog=(FROG_X, BANK + 10), P=papa_state(t))
    P = s["P"]
    if t < HOOK:
        s["n_built"] = len(PIECES); P["x"] = 960; P["y"] = BANK + 10; s["wob"] = 1.0
        if t > 0.3: s["fall"] = t - 0.3
        if t > 0.3:
            u = clamp((t - 0.3) / 0.6); P["y"] = BANK + 10 + (WATER + 290 - BANK - 10) * u * u; P["wow"] = True
        if t > 0.85: s["splash"] = (960, t - 0.85)
        if t > 2.0: P["laugh"] = True; P["wow"] = False; P["wet"] = True; s["cheer"] = 1.0
        return s
    if t < HOOK + MEET:
        s["n_built"] = 0; tl = t - HOOK
        if tl > 2.3: s["bubble"] = ("Let's build a bridge!", tl - 2.3)
        return s
    if t >= OUTRO:
        s["kind"] = "stones"; s["n_built"] = len(PIECES); P["x"] = 1400; P["laugh"] = True; P["wet"] = True; s["cheer"] = 1.0; P["y"] = BANK + 10; return s
    vi = S.verse_at(VT, t); s["vi"] = vi
    if vi is None: return s
    VV = V[vi]; g = VV["kind"]; s["kind"] = g; v0, v1, v2 = VT[vi]
    ls, b0, b1, L4, w0, w1, L8 = vinfo(vi); G = L8["t0"]; A = v1 + 0.15
    s["L"] = K.line_at(ls, t)
    if t < v0: s["banner"] = VV["banner"]; s["bt"] = t - (v0 - 3.0); s["n_built"] = 0; return s
    s["n_built"] = int(clamp((t - b0) / (b1 - b0)) * len(PIECES) + 0.999) if t < b1 else len(PIECES)
    if t >= b1 and t < w0: s["cheer"] = 0.6
    # Papa walks across during the chorus
    if t >= w0:
        u = clamp((t - w0) / (w1 - w0 - 0.2)); P["x"] = PAPA0 + (960 - PAPA0) * ease(u)
        if g != "stones": s["wob"] = clamp((t - w0) / (G - w0)) ** 2
    if g == "stones" and t >= w0:
        u = clamp((t - w0) / (G + 1.0 - w0)); P["x"] = PAPA0 + (1400 - PAPA0) * ease(u)
    if g == "icecream" and t >= w0: s["melt"] = clamp((t - w0) / (G - w0 + 1.5))
    if g == "spaghetti" and t >= w0: s["sag"] = 0.25 * clamp((t - w0) / (G - w0))
    if t < G: P["y"] = BANK + 10 + (s["sag"] * 330 * math.sin(math.pi * (P["x"] - R0) / (R1 - R0)) if R0 < P["x"] < R1 else 0); return s
    u = t - G
    if g == "blocks":
        s["fall"] = u; k = clamp(u / 0.55); P["y"] = BANK + 10 + (WATER + 290 - BANK - 10) * k * k; P["wow"] = t < A
        if u > 0.55: s["splash"] = (960, u - 0.55)
        if t >= A: P["wet"] = True; P["laugh"] = t > A + 1.3; P["block"] = t > A + 1.2; s["cheer"] = 1.0
    elif g == "jelly":
        s["wob"] = 1.0; P["y"] = BANK + 10 - abs(math.sin(u * 7)) * 110 if t < A else P["y"]; P["wow"] = True
        if t >= A:
            k = clamp((t - A) / 1.0); P["x"] = 960 + (PAPA0 - 960) * k; P["y"] = BANK + 10 - 240 * math.sin(math.pi * k)
            P["tilt"] = 30 * math.sin(k * 6.28); P["dizzy"] = k >= 1; P["wow"] = k < 1; s["cheer"] = 1.0 if k >= 1 else 0
    elif g == "icecream":
        s["melt"] = 1.0; P["y"] = BANK + 10 + 70 * clamp(u / 1.0); P["behind_deck"] = True; P["laugh"] = True
        if t >= A: P["nose"] = True; s["cheer"] = 1.0; P["laugh"] = t > A + 1.2
    elif g == "balloons":
        k = ease(clamp(u / 2.0)); P["y"] = BANK + 10 - 130 * k; P["balloons"] = True; P["wow"] = True; s["lift"] = k
        if t >= A + 1.0: P["balloons"] = False; s["popped"] = t - A - 1.0
        if t >= A + 1.25:
            k2 = clamp((t - A - 1.25) / 0.6); P["y"] = BANK + 10 - 130 + (WATER + 290 - BANK + 120) * k2 * k2
            if k2 >= 1: s["splash"] = (960, t - A - 1.85); P["wet"] = True; P["laugh"] = t > A + 2.6; P["wow"] = t <= A + 2.6; s["cheer"] = 1.0 if t > A + 2.4 else 0
    elif g == "spaghetti":
        s["sag"] = 0.25 + 0.75 * ease(clamp(u / 0.9)); P["y"] = BANK + 10 + s["sag"] * 330; P["wow"] = True
        if u > 0.9: k = clamp((u - 0.9) / 0.4); P["y"] = BANK + 340 + (WATER + 290 - BANK - 340) * k
        if u > 0.9: s["splash"] = (960, u - 0.9)
        if t >= A: P["noodles"] = True; P["wet"] = True; P["wow"] = False; P["laugh"] = t > A + 1.5; s["cheer"] = 1.0
    elif g == "pillows":
        s["wob"] = 0.3; ph = (u % 0.7) / 0.7; hgt = [120, 180, 240][min(2, int(u / 0.7))] if t < A else 0
        P["y"] = BANK + 10 - hgt * math.sin(math.pi * ph); P["up"] = True; s["squash"] = 1 - ph if ph < 0.25 else 0
        if t >= A:
            k = clamp((t - A) / 1.2); P["x"] = 960 + (1400 - 960) * k; P["y"] = BANK + 10 - 230 * math.sin(math.pi * k); P["tilt"] = -30 * math.sin(k * 6.28)
            P["laugh"] = k >= 1; s["cheer"] = 1.0 if k >= 1 else 0
    elif g == "stones":
        s["cheer"] = 1.0; P["laugh"] = True; P["x"] = 1400
        if t >= A:
            tt = t - A
            if tt < 2.6:   # Froggy hops onto the bridge
                k = clamp((tt - 1.0) / 1.4); hop = abs(math.sin(math.pi * k * 4)) * 70
                s["frog"] = (FROG_X + (960 - FROG_X) * k, BANK + 10 - hop)
            else:
                k = clamp((tt - 2.6) / 0.7); s["frog"] = (960, BANK + 10 - 300 * math.sin(math.pi * min(k, 0.5) * 2) * (k < 0.5) + (WATER + 120 - BANK) * clamp((k - 0.5) * 2))
                if tt > 3.3: s["splash"] = (960, (tt - 3.3) * 0.8); s["bigsplash"] = tt - 3.3; P["wet"] = True; s["frog"] = (960, WATER + 60 - 10 * math.sin(tt * 4))
                if tt > 4.6: s["bubble"] = ("Froggy LOVES water!", tt - 4.6)
    return s

def frame(t):
    img = BG.copy(); d = ImageDraw.Draw(img); s = state(t); P = s["P"]
    km = B.mouth_at(MOUTH.get("kid"), t); pm = B.mouth_at(MOUTH.get("papa"), t); fm = B.mouth_at(MOUTH.get("frog"), t)
    vi = s["vi"]; kind = s["kind"]; cheer = s["cheer"]
    # --- the bridge ---
    def draw_pieces():
        dd = ImageDraw.Draw(img)
        if kind == "spaghetti":
            if s["n_built"] > 0: spaghetti(dd, s["sag"], t)
            return
        for i, (x, y) in enumerate(PIECES[: s["n_built"]]):
            z = 1.0; rot = 0; yy = y; xx = x
            if s["fall"] is not None and kind in ("blocks",):
                rnd = random.Random(i); dl = rnd.uniform(0, 0.25); u = max(0, s["fall"] - dl)
                yy = y + 900 * u * u; xx = x + rnd.uniform(-80, 80) * u; rot = rnd.uniform(-300, 300) * u
            elif s["wob"] > 0 and kind in ("blocks", "jelly", "pillows"):
                xx = x + s["wob"] * 8 * math.sin(t * 30 + i); rot = s["wob"] * 6 * math.sin(t * 25 + i * 2)
            sq = 0.0
            if kind == "jelly": sq = s["wob"] * 0.25 * math.sin(t * 16 + i)
            if kind == "pillows" and y == BANK + PC / 2 and abs(x - P["x"]) < 200: sq = 0.35 * s.get("squash", 0)
            if kind == "balloons" and y == BANK + PC / 2 and s.get("lift", 0) > 0 and abs(x - 960) < 250: continue
            if kind == "balloons" and s.get("popped") is not None and y == BANK + PC / 2: continue
            if yy > WATER + 120: continue
            piece(img, dd, kind, xx, yy, i, sq=sq, rot=rot, t=t, melt=s["melt"])
            if t >= HOOK and i == s["n_built"] - 1 and s["L"] is not None and s["L"]["li"] < 3:
                B.star(dd, x + 40, y - 50, 16 + 8 * math.sin(t * 12), (255, 230, 80))
    draw_papa_first = P["behind_deck"]
    def draw_papa():
        dd = ImageDraw.Draw(img)
        if P["balloons"]: balloon_bunch(dd, P["x"], B.head_y(PS, P["y"]) - 150, t)
        mouth = max(pm, 0.95 if P["wow"] else 0.0)
        B.put(img, "papa", PS, P["x"], P["y"], arm=150 if (P["wow"] or P["up"] or P["balloons"] or P["laugh"]) else 50 + 25 * math.sin(t * 5),
              arm_l=-150 if (P["wow"] or P["up"] or P["balloons"] or P["laugh"]) else -40, mouth=mouth, laugh=P["laugh"] and pm < 0.2,
              brows=1 if P["wow"] else 0, tilt=P["tilt"], look=(10, 0)); dd = ImageDraw.Draw(img)
        hx, hy = P["x"], B.head_y(PS, P["y"])
        if P["nose"]: dd.ellipse([hx - 34, hy + 30, hx + 34, hy + 80], fill=(255, 170, 200), outline=OUTL, width=4)
        if P["noodles"]: noodles_on(dd, hx, hy - 150)
        if P.get("block"): piece(img, dd, "blocks", hx, hy - 210, 0); dd = ImageDraw.Draw(img)
        if P["dizzy"]:
            for k in range(3): a = t * 6 + k * 2.09; B.star(dd, hx + 120 * math.cos(a), hy - 170 + 24 * math.sin(a), 18, (255, 215, 60))
        if P["wet"] and P["y"] < WATER: S.wet(dd, hx, hy - 180, t)
    if draw_papa_first: draw_papa(); draw_pieces()
    else: draw_pieces(); draw_papa()
    d = ImageDraw.Draw(img)
    # --- Froggy & Barsy on the right bank ---
    fx, fy = s["frog"]
    K.frog(img, fx, fy - (abs(math.sin(t * 6)) * 30 * cheer if fx == FROG_X else 0), FS); d = ImageDraw.Draw(img)
    bjy = abs(math.sin(t * 7)) * 28 * cheer
    point = s["L"] is not None and s["L"]["li"] < 3 and s["n_built"] < len(PIECES)
    B.put(img, "kid", KS, BARSY_X, BANK + 10 - bjy, arm=150 if cheer > 0.5 else (100 if point else 40), arm_l=-150 if cheer > 0.5 else -30,
          mouth=km, laugh=cheer > 0.5 and km < 0.2, look=(-12, -4)); d = ImageDraw.Draw(img)
    # --- water on top ---
    water_front(d, t)
    if s["splash"]:
        x, tt = s["splash"]; splash_col(d, x, WATER, tt, 1.6 if s.get("bigsplash") is not None else 1.0)
        if s.get("bigsplash") is not None and s["bigsplash"] < 1.6:
            S.drops(d, PAPA0 + 1050, 400, s["bigsplash"], 26, seed=4, spread=1.4); S.drops(d, BARSY_X, 400, s["bigsplash"], 20, seed=6)
    # texts
    if s["bubble"]:
        txt, bt = s["bubble"]; B.bubble(d, 960, 300, txt, (45, 110, 230), pop(bt, 0.3) * 0.9)
    if t < HOOK:
        B.rainbow_text(d, W / 2, 110, "LONDON BRIDGE!", 140, max(0.92, pop(t, 0.3)))
        if t > 0.9: B.bubble(d, 1250, 560, "SPLASH!", (45, 110, 230), pop(t - 0.9, 0.25))
    elif t < HOOK + MEET:
        B.rainbow_text(d, W / 2, 110, "London Bridge Is Falling Down", 104, pop(t - HOOK - 0.2, 0.4))
    elif s["banner"]: S.banner(d, W, s["banner"], s["bt"], BCOL[vi], y=250)
    if vi is not None and t < OUTRO:
        VV = V[vi]; ls, b0, b1, L4, w0, w1, L8 = vinfo(vi)
        if L8["t0"] <= t < L8["t1"] + 1.0:
            word = {"blocks": "SPLASH!", "jelly": "WOBBLE!", "icecream": "YUMMY!", "balloons": "UP, UP!", "spaghetti": "NOODLY!", "pillows": "BOING!",
                    "stones": "HOORAY!"}[VV["kind"]]
            B.bubble(d, 1300 if VV["kind"] != "pillows" else 700, 330, word, B.RAINBOW[vi % 6], pop(t - L8["t0"], 0.25) * 0.95)
        if s.get("popped") is not None and s["popped"] < 1.2: B.bubble(d, 960, 180, "POP!", (232, 52, 52), pop(s["popped"], 0.2))
    if s["L"] is not None: K.karaoke(d, s["L"], t, W, 1030, size=60)
    if t >= OUTRO: S.outro(img, d, W, t - OUTRO, "Great building! Great singing!")
    if vi is not None and t < OUTRO: S.dots(d, len(V), vi)
    return B.cinematic(img, vignette=0.08)

def thumbnail(path):
    img = S.burst(W, H, (120, 200, 255), (60, 150, 240), 1100, 600).convert("RGB"); d = ImageDraw.Draw(img)
    for i in range(6):   # blocks flying
        rnd = random.Random(i + 3); piece(img, d, "blocks", rnd.uniform(650, 1750), rnd.uniform(180, 560), i, rot=rnd.uniform(-40, 40)); d = ImageDraw.Draw(img)
    splash_col(d, 1250, 905, 0.5, 3.2)
    B.put(img, "papa", 1.2, 1250, 1300, arm=150, arm_l=-150, mouth=1.0, brows=1, tilt=-8); d = ImageDraw.Draw(img)
    pts = [(0, H)] + [(x, 900 + 18 * math.sin(x * 0.02)) for x in range(0, W + 20, 30)] + [(W, H)]
    d.polygon(pts, fill=(60, 150, 235)); d.line(pts[1:-1], fill=(255, 255, 255), width=8)
    S.drops(d, 1250, 820, 0.35, 30, seed=2, spread=1.6)
    B.put(img, "kid", 0.95, 330, 1130, mirror=True, arm=150, arm_l=-150, laugh=True); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["BRIDGE", "FALLS!"], 560, 20, [180, 180], [(255, 255, 255), (250, 200, 30)])
    B.bubble(d, 1650, 140, "SPLASH!", (45, 110, 230), 1.4)
    return S.thumb_save(img, path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1), [(round(a, 1), round(c, 1)) for a, b, c in VT])
    K.main(sys.modules[__name__], "london_bridge", (W, H))
