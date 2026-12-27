"""Papa Barsy, Turn Around! — 16:9, ~6.5 min. An ORIGINAL action song in the style of the old "Teddy bear, turn around"
playground rhyme (original melody + original lyrics). Papa does the moves, Barsy and Froggy copy him (and so do the kids at home).
Every verse ends with a gag: BOOP (Froggy boops Papa's nose), DIZZY (too much spinning), BIG JUMPS (Papa jumps into the sky
and comes back with a cloud hat), PAPA'S TURN (stuck touching his toes - Froggy BOING pops him up), FROGGY'S TURN (a fly lands
on Papa's nose - SLURP), TICKLE TIME, SING ALONG ("YOUR TURN!"), DANCE PARTY (Papa ends upside down), SUPER SLOW (Papa falls
asleep), SUPER FAST (tornado Papa), SUPER SUPER FAST (everybody in a pile), SURPRISE (lights out... HAPPY PAPA DAY party!).
Subscribe moment after the hello, a BONK reprise mid-video and a subscribe outro."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1920, 1080
FL = 1000
BX, KS = 560, 0.62
PX, PS = 980, 0.74
SX, SY = 1440, FL - 70            # stump (Froggy sits on it)
FS = 0.5

PRE = {0: ("E5 E5 G5 G5 E5 E5 G5 G5"), 1: ("F5 F5 A5 A5 F5 F5 A5 A5"), 2: ("C5 C5 E5 E5 G5 G5 E5 E5")}
END = {0: {3: "A5 G5 E5", 4: "A5 A5 G5 E5", 5: "A5 A5 A5 G5 E5"},
       1: {3: "G5 F5 D5", 4: "G5 G5 F5 D5", 5: "G5 G5 G5 F5 D5"},
       2: {3: "D5 E5 C5", 4: "D5 D5 E5 C5", 5: "D5 D5 D5 E5 C5"}}
EDUR = {3: ".5 .5 2", 4: ".5 .5 .5 1.5", 5: ".5 .5 .5 .5 1"}

def pline(end, li):
    n = len(end.split()); kind = 2 if li == 5 else li % 2
    return S.mel("Pa ~pa Bar ~sy, Pa ~pa Bar ~sy, " + end, PRE[kind] + " " + END[kind][n], ".5 .5 .5 .5 .5 .5 .5 .5 " + EDUR[n])

def verse(gag, banner, ends, bpm=126, voice="kid", after=4.6):
    return dict(gag=gag, banner=banner, bpm=bpm, voice=voice, after=after, l=[pline(e, i) for i, e in enumerate(ends)])

V = [
    verse("boop", None, ["turn a ~round!", "touch the ground!", "jump up high!", "touch the sky!", "wig ~gle your toes!", "touch your nose!"]),
    verse("dizzy", "SPIN SPIN SPIN!", ["turn a ~round!", "spin a ~gain!", "turn a ~round!", "spin some more!", "round and round!", "now sit down!"], after=5.0),
    verse("sky", "BIG JUMPS!", ["jump up high!", "jump some more!", "jump up high!", "touch the sky!", "jump so high!", "jump to the sky!"], voice="all", after=5.0),
    verse("stuck", "PAPA'S TURN!", ["touch the ground!", "touch your toes!", "touch the ground!", "touch your knees!", "bend way down!", "touch your toes!"], voice="papa", after=5.0),
    verse("fly", "FROGGY'S TURN!", ["hop hop hop!", "hop a ~round!", "hop hop hop!", "catch a fly!", "hop up high!", "catch that fly!"], voice="frog"),
    verse("tickle", "TICKLE TIME!", ["wig ~gle wig ~gle!", "shake shake shake!", "wig ~gle your toes!", "clap clap clap!", "wig ~gle wig ~gle!", "tick ~le tick ~le!"], after=4.6 + 3.2),
    verse("call", "SING ALONG!", ["turn a ~round!", "touch the ground!", "clap clap clap!", "touch the sky!", "jump up high!", "now say HI!"], voice="all", after=4.2),
    verse("upside", "DANCE PARTY!", ["dance dance dance!", "turn a ~round!", "shake shake shake!", "clap clap clap!", "dance dance dance!", "spin on your head!"], voice="all", after=5.0),
    verse("slow", "SUPER SLOW...", ["stretch up high,", "yawn yawn yawn,", "touch the ground,", "rub your eyes,", "nod your head,", "time for bed..."], bpm=84, after=4.8),
    verse("fast", "SUPER FAST!", ["turn a ~round!", "touch the ground!", "jump up high!", "touch the sky!", "turn a ~round!", "spin spin spin!"], bpm=184, voice="all", after=4.6),
    verse("ssfast", "SUPER SUPER FAST!", ["turn a ~round!", "touch the ground!", "jump up high!", "touch the sky!", "turn a ~round!", "ev ~ery ~bod ~y spin!"], bpm=220, voice="all", after=4.8),
    verse("twist", "SURPRISE!", ["turn a ~round!", "touch the ground!", "close your eyes!", "count to three!", "one, two, three!", "now turn a ~round!"], voice="all", after=6.0),
]
HOOK, MEET = 5.0, 6.5
SUB0 = HOOK + MEET + 0.2
LINES, VT, T_END = S.timeline(V, SUB0 + S.SUB_LEN + 0.3)
OUTRO = T_END + 0.3; TOTAL = OUTRO + 17.0
BONK_VI = 5
BONK0 = VT[BONK_VI][2] - 3.1
BCOL = [B.RAINBOW[(i * 2 + 1) % 6] for i in range(len(V))]
CH = [["C", "G"], ["F", "C"], ["C", "Am"], ["F", "G"], ["C", "F"], ["G", "C"]]

def vinfo(vi):
    ls = S.vlines(LINES, vi); return ls, ls[5]["starts"][-1]          # gag starts on the last sung word

ACT = {"turn": "spin", "spin": "spin", "around": "spin", "round": "spin", "head": "spin", "ground": "bow", "toes": "bow", "knees": "bow",
       "down": "bow", "high": "jump", "jump": "jump", "sky": "reach", "stretch": "reach", "yawn": "reach", "bed": "reach", "nose": "nose",
       "eyes": "nose", "rub": "nose", "close": "nose", "wiggle": "wiggle", "shake": "wiggle", "dance": "wiggle", "tickle": "wiggle", "nod": "wiggle",
       "clap": "clap", "count": "clap", "three": "clap", "one": "clap", "hop": "hop", "catch": "hop", "hi": "wave", "everybody": "spin"}
def action_of(L):
    words = " ".join(L["tokens"][8:]).replace(" ~", "").replace("~", "").lower()
    for w in words.split():
        w = w.strip(",.!?")
        if w in ACT: return ACT[w]
    return "wave"

# ---------------- audio ----------------
def papa_ho(n=3):
    return np.concatenate([np.concatenate([K.word([(0, "o"), (1, "o")], [(0, 230), (1, 200)], 0.2, 0.5, 9 + k), np.zeros(int(0.08 * K.SR))]) for k in range(n)])
def whoa(): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, 3)
def hee(n=4): return np.concatenate([np.concatenate([K.word([(0, "i"), (1, "i")], [(0, 300), (1, 270)], 0.16, 0.5, 20 + k), np.zeros(int(0.06 * K.SR))]) for k in range(n)])

def gag_sfx(mix, g, G):
    if g == "boop": mix.boing(G + 0.2, 0.35); mix.tone(G + 0.8, 1568, 0.12, 0.2, "toy"); mix.tone(G + 0.86, 2093, 0.12, 0.15, "toy"); mix.add(G + 1.0, whoa(), 0.8, mouth="papa"); mix.boing(G + 2.0, 0.3)
    if g == "dizzy":
        mix.add(G, S.whoosh(1.2, 0.5)); mix.add(G + 1.3, S.whistle_slide(1500, 900, 1.2, 0.12)); mix.thud(G + 3.0, 0.6); mix.add(G + 3.2, papa_ho(2), 0.8, mouth="papa")
    if g == "sky":
        mix.boing(G + 0.05, 0.5); mix.add(G + 0.1, S.whistle_slide(400, 1600, 0.6)); mix.add(G + 1.0, B.word_wow(), 0.8, mouth="kid")
        mix.add(G + 1.6, S.whistle_slide(1600, 400, 0.5)); mix.thud(G + 2.1, 0.6); mix.boing(G + 2.15, 0.3); mix.add(G + 2.5, papa_ho(3), 0.8, mouth="papa")
    if g == "stuck":
        mix.add(G + 0.6, S.squeak(0.5)); mix.add(G + 0.8, K.word([(0, "u"), (1, "u")], [(0, 200), (1, 230)], 0.8, 0.5, 4), 0.8, mouth="papa")
        mix.boing(G + 2.0, 0.5); mix.pop(G + 2.2, 0.6); mix.add(G + 2.3, whoa(), 0.9, mouth="papa")
    if g == "fly":
        mix.add(G, S.buzz(1.6, 0.2)); mix.add(G + 1.7, S.whistle_slide(800, 1400, 0.2)); mix.pop(G + 2.0, 0.5)
        mix.add(G + 2.2, whoa(), 0.8, mouth="papa"); mix.add(G + 2.6, B.word_hey(), 0.8, mouth="frog")
    if g == "tickle":
        for k in range(3): mix.add(G + 0.6 + k * 0.9, hee(4), 0.9, mouth="papa")
        mix.add(G + 0.3, S.whoosh(0.4, 0.3))
    if g == "call": mix.chime(G + 0.3, (1046.5, 1318.5, 1568.0, 2093.0), 0.1); mix.add(G + 0.4, B.word_yay(), 1.0, mouth="kid")
    if g == "upside": mix.add(G, S.whoosh(1.0, 0.5)); mix.thud(G + 1.0, 0.5); mix.add(G + 1.2, S.whistle_slide(400, 1200, 0.4)); mix.boing(G + 3.0, 0.4); mix.add(G + 3.2, papa_ho(2), 0.8, mouth="papa")
    if g == "slow": mix.add(G + 0.5, S.snore(1.6, 80, 0.5, 2)); mix.boing(G + 2.2, 0.5); mix.add(G + 2.4, whoa(), 0.9, mouth="papa")
    if g == "fast": mix.add(G, S.whoosh(1.5, 0.6)); mix.add(G + 0.3, S.whoosh(1.0, 0.4, False)); mix.add(G + 1.5, S.whistle_slide(1500, 900, 1.0, 0.12)); mix.add(G + 1.8, papa_ho(2), 0.7, mouth="papa")
    if g == "ssfast":
        mix.add(G, S.whoosh(1.0, 0.6)); mix.thud(G + 1.0, 0.8); mix.thud(G + 1.15, 0.6); mix.boing(G + 1.3, 0.4); mix.gong(G + 1.05, 0.2)
        mix.add(G + 1.6, whoa(), 0.8, mouth="papa")
    if g == "twist":
        mix.add(G + 0.2, S.whistle_slide(900, 300, 0.4, 0.15)); mix.pop(G + 1.0, 0.9); mix.pop(G + 1.08, 0.7)
        mix.chime(G + 1.1, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.12); mix.add(G + 1.2, whoa(), 1.0, mouth="papa")
        mix.add(G + 1.6, B.word_yay(), 1.0, mouth="kid"); mix.add(G + 2.6, papa_ho(3), 0.9, mouth="papa")

def build_audio(path):
    mix = B.Mixer(TOTAL)
    # hook: Papa jumps into the sky, comes back with a cloud hat
    K.groove(mix, 0.0, 1.0, 0.5, ["C"], gain=0.6)
    gag_sfx(mix, "sky", 0.4); mix.add(3.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    K.groove(mix, 4.0, SUB0, 0.5, ["C", "G"], gain=0.7); mix.add(HOOK + 0.6, B.word_hey(), 0.9, mouth="kid"); mix.add(HOOK + 2.6, papa_ho(3), 0.7, mouth="papa")
    K.groove(mix, SUB0, SUB0 + S.SUB_LEN, 0.5, ["F", "G"], "bouncy", 0.55); S.sub_sfx(mix, SUB0)
    for vi, VV in enumerate(V):
        v0, v1, v2 = VT[vi]; beat = 60 / VV["bpm"]; ls, G = vinfo(vi)
        if VV["banner"]: S.banner_sfx(mix, v0, beat)
        style = "soft" if VV["bpm"] < 100 else "bouncy"
        for L in ls:
            K.groove(mix, L["t0"], L["t1"], beat, CH[L["li"]], style, 0.8)
            a = action_of(L); st = L["starts"][8]
            if L["li"] < 5 or VV["gag"] in ("call",):
                if a == "jump": mix.boing(st, 0.25)
                if a == "spin": mix.add(st, S.whoosh(0.5, 0.25))
                if a == "clap":
                    for k in range(3): mix.clap(st + k * beat, 0.35)
                if a == "hop":
                    for k in range(3): mix.boing(st + k * beat, 0.18)
        S.sing_verse(mix, dict(voice=VV["voice"]), ls, seed=vi * 41)
        gag_sfx(mix, VV["gag"], G)
        if VV["gag"] not in ("slow", "twist", "tickle"): mix.add(v1 + 1.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
        K.groove(mix, v1, v2 - (3.1 if vi == BONK_VI else 0), beat, ["C", "G"], style, 0.5)
    S.sub_bonk_sfx(mix, BONK0)
    K.groove(mix, OUTRO, TOTAL, 0.5, ["C", "F", "G", "C"])
    mix.add(OUTRO + 0.3, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); mix.add(OUTRO + 0.6, papa_ho(3), 0.8, mouth="papa")
    S.sub_outro_sfx(mix, OUTRO + 3.0)
    return mix.save(path)

MOUTH = {}

# ---------------- drawing ----------------
def make_bg():
    img = B.gradient(W, H, (120, 200, 255), (200, 235, 255)); d = ImageDraw.Draw(img)
    K.cloud(d, 520, 150, 0.9); K.cloud(d, 1250, 110, 0.7)
    # house (left)
    d.rectangle([-20, 260, 330, 760], fill=(240, 120, 110), outline=OUTL, width=7)
    d.polygon([(-40, 270), (155, 120), (350, 270)], fill=(150, 90, 80), outline=OUTL); d.line([(-40, 270), (155, 120), (350, 270)], fill=OUTL, width=7)
    d.rectangle([70, 360, 240, 520], fill=(170, 220, 255), outline=OUTL, width=7); d.line([(155, 360), (155, 520)], fill=OUTL, width=5); d.line([(70, 440), (240, 440)], fill=OUTL, width=5)
    # picket fence
    for x in range(330, W + 60, 70):
        d.polygon([(x, 640), (x + 25, 610), (x + 50, 640), (x + 50, 790), (x, 790)], fill=(255, 255, 255), outline=OUTL)
        d.line([(x, 640), (x + 25, 610), (x + 50, 640), (x + 50, 790), (x, 790), (x, 640)], fill=OUTL, width=4)
    d.rectangle([330, 680, W, 700], fill=(255, 255, 255), outline=OUTL, width=4); d.rectangle([330, 740, W, 760], fill=(255, 255, 255), outline=OUTL, width=4)
    # tree (right)
    d.rectangle([1700, 380, 1780, 800], fill=(150, 100, 60), outline=OUTL, width=7)
    for (cx, cy, r) in ((1740, 300, 170), (1610, 360, 120), (1870, 360, 130), (1740, 420, 140)):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(95, 175, 80), outline=OUTL, width=6)
    for (cx, cy, r) in ((1740, 300, 170), (1610, 360, 120), (1870, 360, 130), (1740, 420, 140)):
        d.ellipse([cx - r + 8, cy - r + 8, cx + r - 8, cy + r - 8], fill=(95, 175, 80))
    for k in range(6): d.ellipse([1600 + k * 50, 300 + (k % 3) * 60, 1626 + k * 50, 326 + (k % 3) * 60], fill=(232, 52, 52), outline=OUTL, width=3)
    d.rectangle([0, 790, W, H], fill=(120, 200, 95)); K.grass(d, W, 790, 0.0)
    K.flowers(d, W, 830, 900, seed=5, n=20)
    # stump
    d.rectangle([SX - 90, SY, SX + 90, FL], fill=(170, 115, 70), outline=OUTL, width=7)
    d.ellipse([SX - 90, SY - 30, SX + 90, SY + 30], fill=(230, 190, 130), outline=OUTL, width=7)
    d.ellipse([SX - 50, SY - 15, SX + 50, SY + 15], outline=(190, 140, 90), width=4)
    return img
BG = make_bg()

def disco(img, t):
    L = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for k in range(7):
        x = (W / 2 + 800 * math.sin(t * 1.3 + k * 0.9)); y = 600 + 300 * math.sin(t * 0.9 + k * 1.7); r = 130
        d.ellipse([x - r, y - r, x + r, y + r], fill=B.RAINBOW[k % 6] + (70,))
    img = img.convert("RGBA"); img.alpha_composite(L); img = img.convert("RGB"); d = ImageDraw.Draw(img)
    d.line([(W / 2, 0), (W / 2, 70)], fill=(200, 200, 210), width=6)
    d.ellipse([W / 2 - 70, 70, W / 2 + 70, 210], fill=(210, 215, 230), outline=OUTL, width=6)
    for k in range(8):
        a = k * 0.78 + t * 2; d.ellipse([W / 2 + 45 * math.cos(a) - 12, 140 + 45 * math.sin(a) - 12, W / 2 + 45 * math.cos(a) + 12, 140 + 45 * math.sin(a) + 12], fill=(255, 255, 255))
    return img

def paw(d, x, y, s=1.0):
    d.ellipse([x - 40 * s, y - 34 * s, x + 40 * s, y + 34 * s], fill=(250, 250, 252), outline=OUTL, width=5)
    for j in range(3): d.ellipse([x - 28 * s + j * 19 * s, y - 5 * s, x - 14 * s + j * 19 * s, y + 10 * s], fill=(255, 170, 190))

def cloud_hat(d, x, y, s=1.0):
    for (cx, cy, r) in ((-60, 0, 60), (0, -30, 75), (60, 0, 60), (0, 20, 60)):
        d.ellipse([x + (cx - r) * s, y + (cy - r) * s, x + (cx + r) * s, y + (cy + r) * s], fill=(255, 255, 255), outline=OUTL, width=5)
    for (cx, cy, r) in ((-60, 0, 60), (0, -30, 75), (60, 0, 60), (0, 20, 60)):
        d.ellipse([x + (cx - r + 6) * s, y + (cy - r + 6) * s, x + (cx + r - 6) * s, y + (cy + r - 6) * s], fill=(255, 255, 255))

def fly(d, x, y, t):
    d.ellipse([x - 14, y - 10, x + 14, y + 10], fill=(40, 40, 50))
    wy = 8 * math.sin(t * 60)
    d.ellipse([x - 22, y - 26 - wy, x - 2, y - 6], fill=(210, 235, 255), outline=OUTL, width=2)
    d.ellipse([x + 2, y - 26 - wy, x + 22, y - 6], fill=(210, 235, 255), outline=OUTL, width=2)

def balloon(d, x, y, col, t, k):
    y += 10 * math.sin(t * 2 + k)
    d.line([(x, y + 70), (x + 10 * math.sin(t + k), y + 230)], fill=OUTL, width=3)
    d.ellipse([x - 55, y - 70, x + 55, y + 70], fill=col, outline=OUTL, width=5); d.ellipse([x - 30, y - 45, x - 10, y - 20], fill=(255, 255, 255))

def cake(d, x, y):
    d.rectangle([x - 130, y - 110, x + 130, y], fill=(255, 190, 215), outline=OUTL, width=6)
    d.rectangle([x - 100, y - 190, x + 100, y - 110], fill=(255, 235, 245), outline=OUTL, width=6)
    for k in range(3):
        cx = x - 60 + k * 60; d.rectangle([cx - 8, y - 250, cx + 8, y - 190], fill=B.RAINBOW[k * 2], outline=OUTL, width=3)
        d.ellipse([cx - 10, y - 285, cx + 10, y - 250], fill=(255, 200, 40))
    d.rectangle([x - 160, y, x + 160, y + 20], fill=(200, 205, 220), outline=OUTL, width=5)

def pose(a, u, k, beat):
    """action pose -> dict(dy, tilt, arm, arm_l, flip, nose, clap)"""
    p = dict(dy=0.0, tilt=0.0, arm=40, arm_l=-40, flip=False, nose=False, clap=False)
    if u < 0: p["tilt"] = 4 * math.sin(k); return p
    b = beat
    if a == "spin": ph = clamp(u / (4 * b)); p["flip"] = int(ph * 6) % 2 == 1; p["dy"] = 40 * math.sin(math.pi * ph); p["arm"], p["arm_l"] = 120, -120
    if a == "bow": k2 = ease(clamp(u / (1.5 * b))); p["tilt"] = -20 * k2; p["dy"] = -25 * k2; p["arm"], p["arm_l"] = -10, 10
    if a == "jump": ph = (u % (2 * b)) / (2 * b); p["dy"] = 170 * math.sin(math.pi * ph); p["arm"], p["arm_l"] = 150, -150
    if a == "reach": k2 = ease(clamp(u / (1.5 * b))); p["dy"] = 30 * k2; p["arm"], p["arm_l"] = 40 + 135 * k2, -40 - 135 * k2
    if a == "nose": p["nose"] = u > 0.5 * b; p["arm"] = 150
    if a == "wiggle": p["tilt"] = 14 * math.sin(u * 2 * math.pi / b + k); p["dy"] = 15 * abs(math.sin(u * 2 * math.pi / b)); p["arm"], p["arm_l"] = 100 + 40 * math.sin(u * 8), -100 - 40 * math.sin(u * 8)
    if a == "clap": p["clap"] = (u / b) % 1 < 0.5
    if a == "hop": ph = (u % b) / b; p["dy"] = 70 * math.sin(math.pi * ph); p["arm"], p["arm_l"] = 120, -120
    if a == "wave": p["arm"] = 120 + 40 * math.sin(u * 10)
    return p

def put_char(img, kind, s, x, feet, p, mirror, **kw):
    if p["clap"]: kw.update(left_front=True, arm=-62, arm_l=62)
    else: kw.update(arm=p["arm"], arm_l=p["arm_l"])
    if p.get("upside"):
        L = B.char_layer(kind, s, mirror=mirror, **kw).rotate(180 + p["tilt"], resample=Image.BICUBIC)
        img.paste(L, (int(x - L.width / 2), int(feet - L.height + 190 * s)), L); return x, feet - 200 * s
    B.put(img, kind, s, x, feet - p["dy"], tilt=p["tilt"], mirror=mirror != p["flip"], **kw)
    return x, B.head_y(s, feet - p["dy"])

def gag(g, u, t):
    """returns overrides: P (papa pose), Kd (kid), F (frog x,y,rot,hide), extras"""
    o = dict(P={}, Kp={}, F=None, papa=dict(), kid=dict(), text=None, extra={})
    P, Kp, E = o["P"], o["Kp"], o["extra"]
    if g == "boop":
        if u < 0.8: k = ease(clamp(u / 0.8)); o["F"] = (SX + (PX + 60 - SX) * k, SY - 20 + (B.head_y(PS, FL) + 120 - SY + 20) * k - 260 * math.sin(math.pi * k), -20 * k)
        elif u < 2.0: o["F"] = (PX + 60, B.head_y(PS, FL) + 120, -20); o["papa"] = dict(brows=1, mouth=0.8, look=(14, 6)); o["text"] = ("BOOP!", (232, 52, 52), 0.8)
        elif u < 2.6: k = ease(clamp((u - 2.0) / 0.6)); o["F"] = (PX + 60 + (SX - PX - 60) * k, B.head_y(PS, FL) + 120 + (SY - 20 - B.head_y(PS, FL) - 120) * k - 200 * math.sin(math.pi * k), 0)
        if u >= 2.0: o["papa"] = dict(laugh=True); o["text"] = ("BOOP!", (232, 52, 52), 0.8)
    if g == "dizzy":
        if u < 1.3: P.update(flip=int(u * 10) % 2 == 1, arm=120, arm_l=-120)
        elif u < 3.0: P.update(tilt=16 * math.sin(u * 5), arm=150, arm_l=-150); E["stars"] = True; o["papa"] = dict(eyes="half", mouth=0.6); o["text"] = ("DIZZY!", (150, 80, 200), 1.3)
        else: P.update(dy=-70, tilt=0, arm=150, arm_l=-150); o["papa"] = dict(laugh=True); E["stars"] = u < 3.8; o["text"] = ("PLOP!", (232, 52, 52), 3.0)
    if g == "sky":
        if u < 0.6: P.update(dy=1200 * ease(clamp(u / 0.6)), arm=170, arm_l=-170)
        elif u < 1.6: P.update(dy=2000); o["kid"] = dict(look=(10, -20), mouth=0.8); o["text"] = ("PAPA?!", (45, 110, 230), 0.8)
        elif u < 2.1: P.update(dy=1200 * (1 - ease(clamp((u - 1.6) / 0.5))), arm=170, arm_l=-170); E["cloud"] = True
        else: P.update(dy=-25 * math.exp(-(u - 2.1) * 6) * math.cos((u - 2.1) * 25), arm=150, arm_l=-150); E["cloud"] = True; o["papa"] = dict(laugh=u > 2.6, brows=1 if u < 2.6 else 0, mouth=0.8 if u < 2.6 else 0); o["text"] = ("CLOUD HAT!", (45, 110, 230), 2.2)
    if g == "stuck":
        if u < 2.1: P.update(tilt=-26 * ease(clamp(u / 0.5)) + (3 * math.sin(u * 30) if u > 0.6 else 0), dy=-35, arm=-10, arm_l=10); o["papa"] = dict(brows=1, mouth=0.6)
        if u > 0.7 and u < 2.1: o["text"] = ("STUCK!", (232, 52, 52), 0.7)
        if 1.2 < u < 2.1:
            k = clamp((u - 1.2) / 0.8); o["F"] = (SX + (PX + 60 - SX) * k, SY - 20 + (FL - 330 - SY + 20) * k - 300 * math.sin(math.pi * k), 0)
        if u >= 2.1:
            P.update(tilt=-26 * math.exp(-(u - 2.1) * 5) * math.cos((u - 2.1) * 14), arm=160, arm_l=-160); o["papa"] = dict(laugh=u > 2.7, mouth=0.8 if u < 2.7 else 0)
            k = clamp((u - 2.1) / 0.6); o["F"] = (PX + 60 + (SX - PX - 60) * k, FL - 330 + (SY - 20 - FL + 330) * k - 250 * math.sin(math.pi * k), 360 * k); o["text"] = ("POP!", (255, 140, 40), 2.1)
    if g == "fly":
        hx, hy = PX, B.head_y(PS, FL)
        if u < 1.5: E["fly"] = (hx + 200 * math.cos(u * 5), hy - 60 + 120 * math.sin(u * 7)); o["papa"] = dict(look=(int(14 * math.cos(u * 5)), int(-10 * math.sin(u * 7))))
        elif u < 1.9: E["fly"] = (hx + 8, hy + 60); o["papa"] = dict(look=(0, 10), brows=1)
        if 1.7 < u < 2.1: E["tongue"] = clamp((u - 1.7) / 0.15) * (1 - clamp((u - 1.95) / 0.15))
        if u >= 2.0: o["papa"] = dict(brows=1 if u < 2.6 else 0, mouth=0.8 if u < 2.6 else 0, laugh=u >= 2.6); E["lick"] = True; o["text"] = ("SLURP!", (70, 160, 60), 2.0)
    if g == "tickle":
        k = ease(clamp(u / 0.5)) * (1 - ease(clamp((u - 3.8) / 0.6)))
        o["kid"] = dict(x=BX + (PX - 240 - BX) * k, laugh=True); o["F"] = (SX + (PX + 210 - SX) * k, SY - 20 + (FL - SY + 20) * k - 30 * abs(math.sin(u * 10)), 0)
        if 0.5 < u < 3.8:
            P.update(tilt=10 * math.sin(u * 30), arm=160, arm_l=-160); o["papa"] = dict(laugh=True); o["text"] = ("HEE HEE HEE!", (232, 52, 52), 0.6)
            Kp.update(arm=60 + 40 * math.sin(u * 25), arm_l=-40)
    if g == "call":
        P.update(arm=160, arm_l=-160); o["papa"] = dict(laugh=True); E["confetti"] = u; o["text"] = ("HI!!", (232, 52, 52), 0.2)
    if g == "upside":
        if u < 1.0: P.update(flip=int(u * 12) % 2 == 1, dy=200 * math.sin(math.pi * u), arm=150, arm_l=-150)
        elif u < 3.0: P.update(upside=True, tilt=10 * math.sin(u * 8), arm=-30, arm_l=30); o["papa"] = dict(laugh=u > 1.6); o["text"] = ("UPSIDE DOWN!", (200, 80, 200), 1.1)
        else: P.update(dy=150 * math.sin(math.pi * clamp((u - 3.0) / 0.5)), arm=160, arm_l=-160); o["papa"] = dict(laugh=True); o["text"] = ("TA-DA!", (255, 140, 40), 3.0)
    if g == "slow":
        if u < 2.2: P.update(tilt=4 * math.sin(u * 2), arm=30, arm_l=-30); o["papa"] = dict(blink=u > 0.4, mouth=0.3 if u > 0.4 else 0); E["zzz"] = u > 0.5
        if 1.4 < u < 2.3: k = clamp((u - 1.4) / 0.8); o["F"] = (SX + (PX - SX) * k, SY - 20 + (B.head_y(PS, FL) - 170 - SY + 20) * k - 260 * math.sin(math.pi * k), 0)
        if u >= 2.2:
            P.update(dy=160 * math.sin(math.pi * clamp((u - 2.2) / 0.5)), arm=170, arm_l=-170); o["papa"] = dict(brows=1 if u < 3.0 else 0, mouth=0.9 if u < 3.0 else 0, laugh=u >= 3.0)
            k = clamp((u - 2.4) / 0.6); o["F"] = (PX + (SX - PX) * k, B.head_y(PS, FL) - 170 + (SY - 20 - B.head_y(PS, FL) + 170) * k - 200 * math.sin(math.pi * k), 0)
            o["text"] = ("WAKE UP, PAPA!", (45, 110, 230), 2.2)
    if g == "fast":
        if u < 1.5: P.update(flip=int(u * 20) % 2 == 1, arm=150, arm_l=-150, tilt=6 * math.sin(u * 40)); E["tornado"] = u
        else: P.update(tilt=12 * math.sin(u * 5), arm=150, arm_l=-150); E["stars"] = u < 3.2; E["messy"] = True; o["papa"] = dict(eyes="half" if u < 2.4 else "normal", laugh=u > 2.4); o["text"] = ("TORNADO PAPA!", (45, 110, 230), 1.5)
    if g == "ssfast":
        if u < 1.0:
            P.update(flip=int(u * 20) % 2 == 1, arm=150, arm_l=-150); Kp.update(flip=int(u * 20) % 2 == 0, arm=150, arm_l=-150)
            k = ease(clamp(u / 1.0)); o["kid"] = dict(x=BX + (PX - 200 - BX) * k); o["F"] = (SX + (PX + 180 - SX) * k, SY - 20 + (FL - SY + 20) * k - 120 * math.sin(math.pi * k), 720 * k)
        else: E["pile"] = u - 1.0; o["text"] = ("OOPS! A PILE!", (232, 52, 52), 1.1)
    if g == "twist":
        E["dark"] = clamp(u / 0.3) * (1 - clamp((u - 0.9) / 0.15))
        if u > 0.95:
            E["party"] = u - 0.95
            P.update(dy=180 * math.sin(math.pi * clamp((u - 1.0) / 0.5)), arm=170, arm_l=-170)
            o["papa"] = dict(brows=1 if u < 1.8 else 0, mouth=0.9 if u < 1.8 else 0, laugh=u >= 1.8)
            o["text"] = ("SURPRISE!", (232, 52, 52), 1.0)
    return o

def frame(t):
    km = B.mouth_at(MOUTH.get("kid"), t); pm = B.mouth_at(MOUTH.get("papa"), t); fm = B.mouth_at(MOUTH.get("frog"), t)
    if t < HOOK: sub = "hook"; vi = 2
    elif t < SUB0 + S.SUB_LEN + 0.3: sub = "meet"; vi = 0
    elif t >= OUTRO: sub = "outro"; vi = len(V) - 1
    else: sub = "verse"; vi = S.verse_near(VT, t)
    VV = V[vi]; g = VV["gag"]; v0, v1, v2 = VT[vi]; ls, G = vinfo(vi); beat = 60 / VV["bpm"]
    if sub == "hook": g = "sky"; u = t - 0.4
    elif sub == "verse": u = t - G
    else: u = -1
    o = gag(g, u, t) if u >= 0 else gag("none", -1, t)
    if sub == "verse" and u >= 0 and t > v2 - 0.6 and g not in ("twist",): o = gag("none", -1, t)   # settle before the next banner
    E = o["extra"]
    L = K.line_at(ls, t) if sub == "verse" else None
    img = BG.copy()
    if sub == "verse" and g == "upside" and t > v0 - 3.0: img = disco(img, t)
    if sub == "outro" or (sub == "verse" and g == "twist" and E.get("party") is not None): E.setdefault("party", 5.0)
    d = ImageDraw.Draw(img)
    # party decorations
    if E.get("party") is not None:
        pu = E["party"]
        for k in range(10):
            x0 = 200 + k * 160; d.polygon([(x0, 40), (x0 + 120, 40), (x0 + 60, 40 + 110 * pop(pu - k * 0.04, 0.3))], fill=B.RAINBOW[k % 6], outline=OUTL)
        d.line([(150, 40), (1800, 40)], fill=OUTL, width=5)
        for k, (x, y) in enumerate([(130, 420), (290, 330), (1610, 340), (1800, 430)]):
            if pu > 0.1 * k: balloon(d, x, y + 300 * (1 - pop(pu - 0.1 * k, 0.4)), B.RAINBOW[(k * 2 + 1) % 6], t, k)
        cake(d, 1660, FL - 10)
    # action of the current line
    a = action_of(L) if L is not None else None
    au = (t - L["starts"][8]) if L is not None else -1
    in_gag = sub == "verse" and u >= 0 and t >= G
    def base(k):
        if sub in ("meet", "outro") or (sub == "verse" and v1 < t): return pose("wave" if sub != "outro" else "jump", t % 2.0, k, 0.5)
        if sub == "verse" and L is not None and L["li"] == 5 and in_gag: return pose(None, -1, k, beat)
        return pose(a, au - 0.08 * k, k, beat) if a else pose(None, -1, k, beat)
    Pp = base(0); Pp.update(o["P"])
    Kp = base(1); Kp.update(o["Kp"])
    Fp = base(2)
    # Froggy
    fx, fy, frot = SX, SY - 20 - Fp["dy"] * 0.8, Fp["tilt"] * 1.5 + (360 * clamp(au / (4 * beat)) if a == "spin" and au >= 0 and not in_gag and sub == "verse" else 0)
    if o["F"] is not None: fx, fy, frot = o["F"]
    pile = E.get("pile")
    # Papa
    pk = dict(mouth=pm, look=(-12, 0)); pk.update({k_: v_ for k_, v_ in o["papa"].items() if k_ not in ("mouth",)})
    if "mouth" in o["papa"]: pk["mouth"] = max(pm, o["papa"]["mouth"])
    if pk.get("laugh"): pk["laugh"] = pm < 0.2
    if sub == "outro": pk.update(laugh=pm < 0.2)
    hx = hy = None
    if pile is None:
        if Pp["dy"] < 1500:
            hx, hy = put_char(img, "papa", PS, PX, FL, Pp, False, **pk); d = ImageDraw.Draw(img)
            if Pp["nose"] and not Pp.get("upside"): paw(d, hx - 4, hy + 74, 0.95)
            if E.get("cloud"): cloud_hat(d, hx, hy - 190, 1.0)
            if E.get("stars"):
                for j in range(5): aa = t * 6 + j * 1.26; B.star(d, hx + 150 * math.cos(aa), hy - 200 + 26 * math.sin(aa), 18, (255, 220, 60))
            if E.get("zzz"): S.zzz(d, hx + 140, hy - 200, t)
            if E.get("lick"): S.wet(d, hx, hy - 120, t)
            if E.get("messy"):
                for j in range(7): aa = math.pi + j * math.pi / 6; d.line([(hx + 150 * math.cos(aa), hy - 30 + 150 * math.sin(aa)), (hx + 210 * math.cos(aa), hy - 30 + 210 * math.sin(aa))], fill=(235, 235, 240), width=18)
            if E.get("tornado") is not None:
                tu = E["tornado"]
                for j in range(9):
                    yy = FL - 60 - j * 70; rr = 120 + j * 22; ph = t * 25 + j
                    d.arc([PX - rr, yy - 30, PX + rr, yy + 30], math.degrees(ph) % 360, (math.degrees(ph) + 220) % 360, fill=(140, 170, 220), width=10)
    else:
        pu = pile
        S.lie(img, "papa", PS, PX - 230, FL - 135, mouth=pm, laugh=pu > 1.2 and pm < 0.2, brows=1 if pu < 1.2 else 0)
        S.lie(img, "kid", KS, PX - 150, FL - 300, mirror=True, mouth=km, laugh=pu > 1.0 and km < 0.2)
        d = ImageDraw.Draw(img)
        fx, fy, frot = PX + 60, FL - 380 - 40 * abs(math.sin(t * 6)) * (pu > 1.2), 0
        for j in range(5): aa = t * 6 + j * 1.26; B.star(d, PX + 160 * math.cos(aa), FL - 520 + 26 * math.sin(aa), 16, (255, 220, 60))
    # Barsy
    if pile is None:
        kk = dict(mouth=km, look=(12, -4)); kk.update({k_: v_ for k_, v_ in o["kid"].items() if k_ not in ("x", "mouth")})
        if "mouth" in o["kid"]: kk["mouth"] = max(km, o["kid"]["mouth"])
        cheer = (sub == "verse" and v1 < t) or sub == "outro"
        if cheer and "laugh" not in kk: kk["laugh"] = True
        if kk.get("laugh"): kk["laugh"] = km < 0.2
        put_char(img, "kid", KS, o["kid"].get("x", BX), FL, Kp, True, **kk); d = ImageDraw.Draw(img)
        if Kp["nose"]: paw(d, o["kid"].get("x", BX) + 4, B.head_y(KS, FL - Kp["dy"]) + 62, 0.8)
    K.frog(img, fx, fy, FS, frot); d = ImageDraw.Draw(img)
    if E.get("fly"): fly(d, E["fly"][0], E["fly"][1], t)
    if E.get("tongue"):
        tk = E["tongue"]; tx0, ty0 = fx - 30, fy - 60; tx1, ty1 = PX + 8, B.head_y(PS, FL) + 60
        d.line([(tx0, ty0), (tx0 + (tx1 - tx0) * tk, ty0 + (ty1 - ty0) * tk)], fill=(255, 110, 140), width=16)
        d.ellipse([tx0 + (tx1 - tx0) * tk - 16, ty0 + (ty1 - ty0) * tk - 16, tx0 + (tx1 - tx0) * tk + 16, ty0 + (ty1 - ty0) * tk + 16], fill=(255, 110, 140))
    if E.get("confetti") is not None: K.confetti(d, W / 2, 300, E["confetti"], 60, seed=4, spread=2.0)
    if E.get("party") is not None and E["party"] < 4.0: K.confetti(d, W / 2, 200, E["party"], 70, seed=6, spread=2.2)
    if E.get("dark"): img = Image.blend(img, Image.new("RGB", img.size, (15, 15, 35)), 0.75 * E["dark"]); d = ImageDraw.Draw(img)
    # texts
    if o["text"] and u >= 0 and (sub != "verse" or t < v2 - 0.6) and not (BONK0 - 0.2 <= t < BONK0 + 3.0):
        tx, col, t0 = o["text"]
        if u >= t0: B.big_text(d, (W / 2, 330), tx, 130, col, pop(u - t0, 0.2))
    if sub == "verse" and g == "twist" and E.get("party") is not None and E["party"] > 0.8:
        B.rainbow_text(d, W / 2, 190, "HAPPY PAPA DAY!", 120, pop(E["party"] - 0.8, 0.3))
    if sub == "verse" and g == "call" and L is not None:
        B.big_text(d, (W / 2, 240), "YOUR TURN!", 110, (232, 52, 52), 1 + 0.05 * math.sin(t * 8))
    if sub == "hook":
        B.rainbow_text(d, W / 2, 110, "SUPER JUMP!", 130, max(0.92, pop(t, 0.3)))
    elif sub == "meet":
        tl = t - HOOK
        if t < SUB0 - 0.1: B.rainbow_text(d, W / 2, 110, "Papa Barsy, Turn Around!", 110, pop(tl - 0.2, 0.4))
        if 0.5 < tl < 6.2: B.bubble(d, 560, 380, "Copy Papa's moves!", (45, 110, 230), pop(tl - 0.6, 0.3) * 0.85)
    elif sub == "verse" and t < v0: S.banner(d, W, VV["banner"], t - (v0 - 3.0), BCOL[vi], y=250)
    if L is not None: K.karaoke(d, L, t, W, 1030, size=60)
    if sub == "verse": S.dots(d, len(V), vi)
    if sub == "meet" and t >= SUB0: img = S.sub_moment(img, t - SUB0)
    if sub == "verse" and BONK0 <= t < BONK0 + 3.0: img = S.sub_bonk(img, t - BONK0, PX + 10, B.head_y(PS, FL) - 250)
    if sub == "outro": d = ImageDraw.Draw(img); S.sub_outro(img, d, W, H, t - OUTRO - 3.0) if t - OUTRO > 3.0 else B.rainbow_text(d, W / 2, 200, "Great moves!", 120, pop(t - OUTRO, 0.35))
    return B.cinematic(img, vignette=0.08)

# ---------------- thumbnails (2 versions; the better one is kept) ----------------
def thumb_a(path):
    """Papa UPSIDE DOWN on his head at a disco party, Barsy laughing, arrow."""
    img = S.burst(W, H, (200, 80, 230), (120, 50, 200), 1100, 520).convert("RGB")
    img = disco(img, 1.3); d = ImageDraw.Draw(img)
    s = 1.15; L = B.char_layer("papa", s, arm=-30, arm_l=30, mouth=1.0, laugh=False, brows=1).rotate(172, resample=Image.BICUBIC)
    from PIL import ImageFilter
    m = L.split()[3].filter(ImageFilter.MaxFilter(29)); Wt = Image.new("RGBA", L.size, (255, 255, 255, 0)); Wt.putalpha(m)
    pos = (int(1250 - L.width / 2), int(1010 - L.height + 190 * s)); img.paste(Wt, pos, Wt); img.paste(L, pos, L); d = ImageDraw.Draw(img)
    for k in range(6): B.star(d, 1250 + 330 * math.cos(k * 1.05), 820 + 60 * math.sin(k * 1.05), 26, B.RAINBOW[k])
    S.sticker(img, "kid", 1.0, 360, 1300, mirror=True, arm=160, arm_l=-160, laugh=True); d = ImageDraw.Draw(img)
    S.frog_sticker(img, 1760, 1060, 0.75, 20); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["UPSIDE", "DOWN!"], 560, 40, [170, 170], [(255, 255, 255), (255, 215, 60)])
    B.bubble(d, 1580, 120, "WHOA!", (232, 52, 52), 1.4)
    S.arrow(d, 900, 380, 1080, 600)
    return S.thumb_save(img, path)

def thumb_b(path):
    """Papa flying SUPER HIGH into the sky with a cloud hat, Barsy and Froggy looking up amazed."""
    img = S.burst(W, H, (90, 190, 255), (40, 130, 240), 1200, 380).convert("RGB"); d = ImageDraw.Draw(img)
    K.cloud(d, 300, 200, 1.4); K.cloud(d, 1700, 650, 1.2)
    S.sticker(img, "papa", 1.05, 1220, 1020, arm=175, arm_l=-175, mouth=1.0, brows=1, look=(0, -10)); d = ImageDraw.Draw(img)
    hx, hy = 1220, B.head_y(1.05, 1020); cloud_hat(d, hx, hy - 270, 1.6)
    for k in range(5): d.line([(1100 + k * 60, 1030), (1080 + k * 60, 1120)], fill=(255, 255, 255), width=14)
    S.sticker(img, "kid", 0.95, 330, 1250, mirror=True, arm=160, arm_l=-160, mouth=1.0, look=(18, -20)); d = ImageDraw.Draw(img)
    S.frog_sticker(img, 640, 1080, 0.7, -10); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["SUPER", "JUMP!"], 480, 40, [160, 180], [(255, 255, 255), (255, 215, 60)])
    S.ring(d, hx, hy - 120, 330)
    return S.thumb_save(img, path)

def thumbnail(path):
    thumb_a(path.replace(".jpg", "_A.jpg")); thumb_b(path.replace(".jpg", "_B.jpg"))
    return thumb_a(path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1), [(round(a, 1), round(c, 1)) for a, b, c in VT])
    K.main(sys.modules[__name__], "papa_barsy_turn_around", (W, H))
