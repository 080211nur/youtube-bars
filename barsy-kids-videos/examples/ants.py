"""The Ants Go Marching (Papa Barsy's garden) — 16:9, ~6.5 min. Public-domain folk song (tune of "When Johnny Comes
Marching Home", 1863); melody here is an ORIGINAL arrangement and the gags/verses are original.
A line of cute red ants (1, 2, 3 ... 10) marches across Papa's garden into the anthill "to get out of the rain - BOOM BOOM BOOM!".
Each verse the LITTLE ONE stops and makes trouble: DRUM (BOOM - Papa jumps, the ice cream lands on his head like a unicorn horn),
SHOE (ties Papa's laces - he trips), TREE (climbs Papa up to his nose - cross-eyed - ACHOO!), PAPA'S TURN (Papa marches along and
gets STUCK head-first in the anthill, legs kicking), FROGGY'S TURN (dive into the bird bath - Papa soaked), BARSY'S TURN (magnifying
glass shows a GIANT ant face "HI!"), SING ALONG ("Say BOOM BOOM BOOM!"), SUPER SLOW (Papa naps, the ants carry his ice cream away),
SUPER FAST (dizzy Papa), SUPER SUPER FAST (everyone lands in the bird bath), SURPRISE (rain! the ants bring a GIANT leaf umbrella
for everybody + rainbow). Subscribe moment after the hello, a BONK reprise mid-video, subscribe outro."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1920, 1080
FL = 905                    # characters' feet
AY = 968                    # ants' feet (front lawn)
BX, KS = 380, 0.62
PX, PS = 860, 0.74
FRX = 130                   # Froggy on a stump
TBX = 1120                  # little table with the ice cream
BBX = 1370                  # bird bath
AHX = 1690                  # anthill (hole at its front-left)
HOLE = AHX - 70
FS = 0.5
NUM = ["one", "two", "three", "four", "five", "six", "sev ~en", "eight", "nine", "ten"]

# ---------------- song ----------------
U1 = ("E4 A4 A4 A4 A4 B4 C5 B4 C5 D5 C5 B4", "1 2 1 2 1 2 1 3 1 2 1 4")
U2 = ("E4 A4 A4 A4 A4 B4 C5 B4 C5 E5 C5 E5", "1 2 1 2 1 2 1 3 1 2 1 4")
U3 = ("E5 E5 E5 E5 D5 C5 D5 E5", "1 2 1 2 1 2 1 3")
U5 = ("C5 C5 C5 B4 C5 D5 E5 D5 C5 B4", "1 1 1 1 2 1 2 1 1 3")
U6 = ("A4 A4 B4 C5 B4 A4 E4 E4 A4", "1 1 1 1 1 3 2 2 4")
CONT = ["D5", "D5", "C5", "C5", "B4", "B4", "A4", "A4", "B4", "C5"]
def var(text, end="B4"):
    n = len(text.split()); assert n <= 11, text
    return S.mel(text, " ".join(CONT[:n - 1] + [end]), " ".join(["1"] * (n - 1) + [str(max(3, 13 - (n - 1)))]))

def nb(num):
    tt = num.split(); return tt + ["by"] + tt                      # "sev ~en by sev ~en"
def verse(gag, banner, n, l4, bpm=232, voice="kid", after=4.8, l1=None, l5=None, l6=None, ants=None):
    num = NUM[n - 1] if n <= 10 else "all"
    two = len(num.split()) == 2
    def L1(m):
        if l1: return S.mel(l1, *m)
        # "The ants go march ~ing N by N, hur ~rah, hur ~rah!" (two-syllable numbers borrow a note)
        if not two: return S.mel(f"The ants go march ~ing {num} by {num}, hur ~rah, hur ~rah!", *m)
        nt, du = m[0].split(), m[1].split()
        nt = nt[:5] + [nt[5], nt[5], nt[6], nt[7], nt[7]] + nt[8:]; du = du[:5] + ["1", "1", "1", "1", "2"] + du[8:]
        return S.mel(f"The ants go march ~ing {num} by {num}, hur ~rah, hur ~rah!", " ".join(nt), " ".join(du))
    if not two: l3 = S.mel(f"The ants go march ~ing {num} by {num},", *U3)
    else:
        nt, du = U3[0].split(), U3[1].split(); nt = nt[:5] + [nt[5], nt[5], nt[6], nt[7], nt[7]]; du = du[:5] + ["1", "1", "1", "1", "2"]
        l3 = S.mel(f"The ants go march ~ing {num} by {num},", " ".join(nt), " ".join(du))
    return dict(gag=gag, banner=banner, n=n, bpm=bpm, voice=voice, after=after, ants=ants if ants is not None else n,
                l=[L1(U1), L1(U2), l3, var(l4), S.mel(l5 or "and they all go march ~ing down to the ground", *U5),
                   S.mel(l6 or "to get out of the rain. BOOM! BOOM! BOOM!", *U6)])

V = [
    verse("drum", None, 1, "the lit ~tle one stops to beat the drum,"),
    verse("shoe", "TIE A SHOE!", 2, "the lit ~tle one stops to tie a shoe,"),
    verse("tree", "CLIMB A TREE!", 3, "the lit ~tle one climbs Pa ~pa like a tree!", after=5.4),
    verse("papa", "PAPA'S TURN!", 4, "and Pa ~pa wants to march some more!", voice="papa", after=5.6),
    verse("frog", "FROGGY'S TURN!", 5, "and Frog ~gy wants to take a dive!", voice="frog", after=5.0),
    verse("glass", "BARSY'S TURN!", 6, "and Bar ~sy looks with a big glass... WOW!", after=5.0 + 3.2),
    verse("call", "SAY BOOM BOOM BOOM!", 7, "now ev ~ery ~bod ~y march with us!", voice="all", after=4.2,
          l6="and now YOU say it too! BOOM! BOOM! BOOM!"),
    verse("slow", "SUPER SLOW...", 8, "the lit ~tle one stops to sleep in late...", bpm=172, after=5.0),
    verse("fast", "SUPER FAST!", 9, "the lit ~tle one stops to dance in line!", bpm=300, voice="all", after=4.8),
    verse("ssfast", "SUPER SUPER FAST!", 10, "the lit ~tle one says GO GO GO!", bpm=340, voice="all", after=5.0),
    verse("twist", "SURPRISE!", 11, "but the rain comes down... oh no, oh no!", voice="all", after=6.6, ants=0,
          l5="and they all come march ~ing up from the ground", l6="to keep us out of the rain! HOO ~RAY!"),
]
HOOK, MEET = 5.0, 6.5
SUB0 = HOOK + MEET + 0.2
LINES, VT, T_END = S.timeline(V, SUB0 + S.SUB_LEN + 0.3)
OUTRO = T_END + 0.3; TOTAL = OUTRO + 17.0
BONK_VI = 5
BONK0 = VT[BONK_VI][2] - 3.1
BCOL = [B.RAINBOW[(i * 2 + 1) % 6] for i in range(len(V))]
CH = [["Am", "Em"], ["Am", "Em"], ["C", "G"], ["F", "Em"], ["C", "G"], ["Am", "Em"]]

def vinfo(vi):
    ls = S.vlines(LINES, vi); return ls, VT[vi][1] + 0.25           # lines, gag time (right after "BOOM BOOM BOOM")
def booms(vi):
    L = S.vlines(LINES, vi)[5]
    return [s for s, tk in zip(L["starts"], L["tokens"]) if tk.upper().startswith(("BOOM", "HOO", "~RAY"))]

# ---------------- audio ----------------
def papa_ho(n=3):
    return np.concatenate([np.concatenate([K.word([(0, "o"), (1, "o")], [(0, 230), (1, 200)], 0.2, 0.5, 9 + k), np.zeros(int(0.08 * K.SR))]) for k in range(n)])
def whoa(): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, 3)
def ouch(): return K.word([(0, "a"), (0.6, "u"), (1, "u")], [(0, 330), (0.5, 260), (1, 200)], 0.45, 0.65, 12)
def achoo(): return np.concatenate([K.word([(0, "a"), (1, "a")], [(0, 250), (1, 300)], 0.35, 0.4, 2), np.zeros(int(0.1 * K.SR)),
                                    K.word([(0, "a"), (1, "a")], [(0, 300), (1, 350)], 0.35, 0.45, 3), np.zeros(int(0.15 * K.SR)),
                                    K.word([(0, "a"), (0.3, "u"), (1, "u")], [(0, 420), (1, 260)], 0.4, 0.8, 4)])
def tiny_hi(): return K.word([(0, "a"), (1, "i")], [(0, 700), (1, 820)], 0.35, 0.5, 21)
def ant_steps(mix, a, b, beat, amp=0.05):
    k = 0; st = a
    while st < b: mix.tone(st, 1800 if k % 2 else 2200, 0.04, amp, "glock"); st += beat * 2; k += 1

def gag_sfx(mix, g, G):
    if g == "drum":
        for k in range(3): S.drum(mix, G + k * 0.28, 0.75)
        mix.add(G + 0.85, whoa(), 0.9, mouth="papa"); mix.add(G + 0.9, S.whistle_slide(600, 1400, 0.5)); mix.pop(G + 1.5, 0.6); mix.add(G + 1.55, S.splat(0.5))
        mix.add(G + 2.6, papa_ho(3), 0.7, mouth="papa")
    if g == "shoe":
        for k in range(4): mix.tone(G + k * 0.15, 900 + k * 120, 0.1, 0.08, "pluck")
        mix.add(G + 0.9, whoa(), 0.8, mouth="papa"); mix.add(G + 1.1, S.whistle_slide(900, 300, 0.4)); mix.thud(G + 1.5, 0.8); mix.boing(G + 1.6, 0.3)
        mix.add(G + 3.0, papa_ho(2), 0.7, mouth="papa")
    if g == "tree":
        for k in range(6): mix.tone(G + k * 0.18, 600 + k * 90, 0.08, 0.08, "glock")
        mix.add(G + 1.6, achoo(), 1.0, mouth="papa"); mix.add(G + 2.75, S.whoosh(0.5, 0.5)); mix.add(G + 3.1, S.whistle_slide(1400, 700, 0.6)); mix.boing(G + 3.8, 0.35)
        mix.add(G + 4.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    if g == "papa":
        mix.add(G, S.whoosh(0.5, 0.5)); mix.thud(G + 0.55, 0.7); mix.add(G + 0.7, K.word([(0, "u"), (1, "o")], [(0, 200), (1, 240)], 0.6, 0.5, 5), 0.8, mouth="papa")
        for k in range(5): mix.tone(G + 1.0 + k * 0.25, 300 + 40 * (k % 2), 0.12, 0.1, "toy")
        mix.pop(G + 3.6, 0.8); mix.add(G + 3.65, S.whistle_slide(400, 1300, 0.4)); mix.add(G + 4.2, papa_ho(3), 0.8, mouth="papa")
    if g == "frog":
        mix.add(G, S.whistle_slide(500, 1500, 0.5)); mix.add(G + 0.7, S.splash(0.9, 0.7)); mix.add(G + 1.0, whoa(), 0.9, mouth="papa"); mix.add(G + 1.6, B.word_hey(), 0.9, mouth="frog")
    if g == "glass":
        mix.add(G + 0.2, S.whistle_slide(500, 900, 0.5, 0.15)); mix.add(G + 0.9, tiny_hi(), 1.0); mix.chime(G + 0.9, (783.99, 1046.5), 0.08)
        mix.add(G + 1.5, whoa(), 0.9, mouth="papa"); mix.add(G + 1.6, S.whistle_slide(400, 1500, 0.3)); mix.boing(G + 2.0, 0.35)
    if g == "call": mix.chime(G + 0.2, (1046.5, 1318.5, 1568.0, 2093.0), 0.1); mix.add(G + 0.3, B.word_yay(), 1.0, mouth="kid")
    if g == "slow": mix.add(G + 0.4, S.snore(1.8, 80, 0.5, 2)); mix.add(G + 2.4, S.snore(1.6, 85, 0.45, 3))
    if g == "fast": mix.add(G, S.whoosh(1.3, 0.5)); mix.add(G + 1.4, S.whistle_slide(1500, 900, 1.0, 0.12)); mix.add(G + 1.8, papa_ho(2), 0.7, mouth="papa")
    if g == "ssfast": mix.add(G, S.whoosh(0.6, 0.6)); mix.add(G + 0.6, S.splash(1.0, 0.8)); mix.thud(G + 0.6, 0.6); mix.add(G + 1.0, whoa(), 0.9, mouth="papa")
    if g == "twist":
        mix.add(G - 0.4, S.whistle_slide(600, 1600, 0.6)); mix.chime(G + 0.2, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.12)
        mix.add(G + 1.2, papa_ho(3), 0.9, mouth="papa"); mix.add(G + 1.6, B.word_yay(), 1.0, mouth="kid")

def build_audio(path):
    mix = B.Mixer(TOTAL)
    K.groove(mix, 0.0, 1.2, 0.3, ["Am"], gain=0.6); S.hit(mix, 0.0); gag_sfx(mix, "drum", 0.0); mix.add(3.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    K.groove(mix, 4.0, SUB0, 0.5, ["C", "G"], gain=0.7); mix.add(HOOK + 0.6, B.word_hey(), 0.9, mouth="kid"); mix.add(HOOK + 2.6, papa_ho(3), 0.7, mouth="papa")
    K.groove(mix, SUB0, SUB0 + S.SUB_LEN, 0.5, ["F", "G"], "bouncy", 0.55); S.sub_sfx(mix, SUB0)
    for vi, VV in enumerate(V):
        v0, v1, v2 = VT[vi]; beat = 60 / VV["bpm"]; ls, G = vinfo(vi)
        if VV["banner"]: S.banner_sfx(mix, v0, beat * 2)
        style = "soft" if VV["bpm"] < 170 else "bouncy"
        for L in ls: K.groove(mix, L["t0"], L["t1"], beat * 2, CH[L["li"]], style, 0.8)
        if VV["gag"] != "twist": ant_steps(mix, v0, v1, beat)
        S.sing_verse(mix, dict(voice=VV["voice"]), ls, seed=vi * 41)
        if VV["gag"] == "call": S.sing_verse(mix, dict(voice="papa"), ls[5:], seed=vi * 41 + 5)
        for st in booms(vi): S.drum(mix, st, 0.7)
        gag_sfx(mix, VV["gag"], G)
        if VV["gag"] not in ("slow", "twist", "tree"): mix.add(v1 + 2.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
        K.groove(mix, v1, v2 - (3.1 if vi == BONK_VI else 0), beat * 2, ["Am", "Em"], style, 0.5)
    S.sub_bonk_sfx(mix, BONK0)
    K.groove(mix, OUTRO, TOTAL, 0.5, ["C", "F", "G", "C"])
    mix.add(OUTRO + 0.3, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); mix.add(OUTRO + 0.6, papa_ho(3), 0.8, mouth="papa")
    S.sub_outro_sfx(mix, OUTRO + 3.0)
    return mix.save(path)

MOUTH = {}

# ---------------- drawing ----------------
ANT = (214, 72, 52); ANT2 = (180, 52, 40)
def ant(d, x, y, s=1.0, t=0.0, walk=True, face=1, cap=False, wave=False, mouth="smile", cross=False):
    """cute red ant standing on y (feet), facing right (face=1) or left (-1)."""
    f = face
    def X(v): return x + f * v * s
    ph = t * 14 if walk else 0.0
    for k, lx in enumerate((-14, -2, 10)):          # legs
        sw = 9 * math.sin(ph + k * 2.1) * (1 if walk else 0)
        d.line([(X(lx), y - 30 * s), (X(lx - 10 + sw), y - 14 * s), (X(lx - 4 + sw * 1.4), y)], fill=OUTL, width=max(3, int(5 * s)))
    d.ellipse([X(-62) if f > 0 else X(-14), y - 54 * s, X(-14) if f > 0 else X(-62), y - 12 * s], fill=ANT, outline=OUTL, width=max(2, int(4 * s)))   # abdomen
    a0, a1 = sorted((X(-22), X(4))); d.ellipse([a0, y - 44 * s, a1, y - 22 * s], fill=ANT2, outline=OUTL, width=max(2, int(4 * s)))           # thorax
    h0, h1 = sorted((X(-2), X(44))); d.ellipse([h0, y - 74 * s, h1, y - 28 * s], fill=ANT, outline=OUTL, width=max(2, int(4 * s)))           # head
    for (ax, bx) in ((10, 6), (26, 34)):           # antennae
        d.line([(X(ax), y - 70 * s), (X(bx), y - 98 * s)], fill=OUTL, width=max(2, int(4 * s)))
        d.ellipse([X(bx) - 6 * s, y - 104 * s, X(bx) + 6 * s, y - 92 * s], fill=OUTL)
    for ex in (12, 28):                              # eyes
        d.ellipse([X(ex) - 8 * s, y - 64 * s, X(ex) + 8 * s, y - 44 * s], fill=(255, 255, 255), outline=OUTL, width=max(1, int(2 * s)))
        px = (-3 if ex == 28 else 3) if cross else 3
        d.ellipse([X(ex + px) - 4 * s, y - 58 * s, X(ex + px) + 4 * s, y - 48 * s], fill=OUTL)
    if mouth == "open": d.ellipse([X(24) - 7 * s, y - 42 * s, X(24) + 7 * s, y - 32 * s], fill=(150, 40, 60), outline=OUTL)
    else: d.arc([X(24) - 9 * s, y - 46 * s, X(24) + 9 * s, y - 34 * s], 20, 160, fill=OUTL, width=max(2, int(3 * s)))
    d.ellipse([X(38) - 6 * s, y - 46 * s, X(38) + 6 * s, y - 38 * s], fill=(255, 150, 160))
    if cap:                                          # the little one wears a tiny yellow cap
        c0, c1 = sorted((X(0), X(44))); d.chord([c0, y - 84 * s, c1, y - 56 * s], 180, 360, fill=(255, 210, 50), outline=OUTL, width=max(2, int(3 * s)))
        b0, b1 = sorted((X(30), X(58))); d.rectangle([b0, y - 72 * s, b1, y - 66 * s], fill=(255, 210, 50), outline=OUTL)
    if wave:
        d.line([(X(6), y - 36 * s), (X(26), y - 60 * s - 10 * s * math.sin(t * 12))], fill=OUTL, width=max(3, int(5 * s)))

def anthill(d):
    d.chord([AHX - 260, AY - 210, AHX + 260, AY + 170], 180, 360, fill=(196, 140, 85), outline=OUTL, width=6)
    rnd = random.Random(4)
    for _ in range(26):
        x = rnd.uniform(AHX - 220, AHX + 220); y = rnd.uniform(AY - 170, AY - 30)
        if (x - AHX) ** 2 / 240 ** 2 + (y - AY + 20) ** 2 / 180 ** 2 < 1: d.ellipse([x - 5, y - 4, x + 5, y + 4], fill=(160, 110, 60))
    d.ellipse([HOLE - 46, AY - 52, HOLE + 46, AY - 6], fill=(70, 45, 35), outline=OUTL, width=5)
    d.ellipse([AHX + 50, AY - 190, AHX + 110, AY - 164], fill=(70, 45, 35), outline=OUTL, width=4)

def table(d):
    d.rectangle([TBX - 12, FL - 200, TBX + 12, FL], fill=(150, 100, 60), outline=OUTL, width=4)
    d.rectangle([TBX - 60, FL - 10, TBX + 60, FL + 4], fill=(150, 100, 60), outline=OUTL, width=4)
    d.ellipse([TBX - 110, FL - 224, TBX + 110, FL - 188], fill=(255, 255, 255), outline=OUTL, width=5)
def cone(d, x, y, rot=0.0, s=1.0, bites=0):
    """ice cream cone: (x, y) = centre of the scoop; rot degrees (180 = upside down on a head)."""
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    def R(px, py): return (x + (px * c - py * sn) * s, y + (px * sn + py * c) * s)
    d.polygon([R(-34, 10), R(34, 10), R(0, 110)], fill=(230, 170, 90), outline=OUTL)
    for k in range(3): d.line([R(-26 + k * 18, 16), R(-2 + k * 10, 80)], fill=(190, 130, 60), width=max(2, int(3 * s)))
    d.line([R(-34, 10), R(34, 10), R(0, 110), R(-34, 10)], fill=OUTL, width=max(3, int(5 * s)))
    p = R(0, -14); r = 44 * s; d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=(255, 170, 200), outline=OUTL, width=max(3, int(5 * s)))
    p = R(0, -54); r = 34 * s; d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=(250, 245, 230), outline=OUTL, width=max(3, int(5 * s)))
    p = R(4, -88); r = 10 * s; d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=(225, 40, 50), outline=OUTL, width=2)
def birdbath(d, water=1.0):
    d.polygon([(BBX - 28, FL - 170), (BBX + 28, FL - 170), (BBX + 44, FL), (BBX - 44, FL)], fill=(205, 210, 220), outline=OUTL)
    d.chord([BBX - 140, FL - 250, BBX + 140, FL - 130], 0, 180, fill=(205, 210, 220), outline=OUTL, width=6)
    if water > 0: d.ellipse([BBX - 120, FL - 206, BBX + 120, FL - 176], fill=(110, 190, 255), outline=OUTL, width=3)
def stump(d):
    d.rectangle([FRX - 70, FL - 90, FRX + 70, FL], fill=(150, 100, 60), outline=OUTL, width=6)
    d.ellipse([FRX - 70, FL - 112, FRX + 70, FL - 68], fill=(225, 190, 130), outline=OUTL, width=6)
    d.ellipse([FRX - 40, FL - 100, FRX + 40, FL - 80], outline=(190, 150, 100), width=4)
def leaf(d, x, y, w, col=(80, 180, 70)):
    d.chord([x - w, y - w * 0.55, x + w, y + w * 0.55], 180, 360, fill=col, outline=OUTL, width=7)
    d.line([(x, y), (x, y - w * 0.5)], fill=(50, 130, 50), width=6)
    for k in range(-3, 4): d.line([(x, y - w * 0.45), (x + k * w * 0.27, y - w * 0.12)], fill=(60, 150, 55), width=4)
    d.line([(x, y), (x, y + 140)], fill=(60, 120, 50), width=12)
def glass(d, x, y, r, inside=None):
    d.line([(x + r * 0.7, y + r * 0.7), (x + r * 1.5, y + r * 1.5)], fill=(150, 90, 50), width=30)
    d.ellipse([x - r - 10, y - r - 10, x + r + 10, y + r + 10], fill=(60, 60, 75), outline=OUTL, width=4)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(215, 240, 255))
    if inside: inside(d, x, y, r)
    d.arc([x - r * 0.75, y - r * 0.75, x + r * 0.3, y + r * 0.3], 190, 250, fill=(255, 255, 255), width=10)
def giant_ant_face(d, x, y, r):
    d.ellipse([x - r * 0.85, y - r * 0.7, x + r * 0.85, y + r * 0.9], fill=ANT, outline=OUTL, width=6)
    for sx in (-1, 1):
        d.line([(x + sx * r * 0.3, y - r * 0.55), (x + sx * r * 0.55, y - r * 0.95)], fill=OUTL, width=8)
        d.ellipse([x + sx * r * 0.32 - 34, y - r * 0.2 - 40, x + sx * r * 0.32 + 34, y - r * 0.2 + 40], fill=(255, 255, 255), outline=OUTL, width=5)
        d.ellipse([x + sx * r * 0.32 - 15, y - r * 0.2 - 18, x + sx * r * 0.32 + 15, y - r * 0.2 + 18], fill=OUTL)
        d.ellipse([x + sx * r * 0.32 - 4, y - r * 0.2 - 14, x + sx * r * 0.32 + 8, y - r * 0.2 - 2], fill=(255, 255, 255))
        d.ellipse([x + sx * r * 0.6 - 22, y + r * 0.2 - 12, x + sx * r * 0.6 + 22, y + r * 0.2 + 12], fill=(255, 140, 160))
    d.chord([x - r * 0.3, y + r * 0.05, x + r * 0.3, y + r * 0.55], 0, 180, fill=(150, 40, 60), outline=OUTL, width=5)

def make_bg():
    img = B.gradient(W, H, (110, 195, 255), (205, 238, 255)); d = ImageDraw.Draw(img)
    K.cloud(d, 480, 150, 0.8); K.cloud(d, 1250, 110, 0.7)
    d.ellipse([-300, 560, 900, 1000], fill=(140, 205, 105), outline=OUTL, width=6)
    d.ellipse([700, 590, 2300, 1060], fill=(125, 195, 95), outline=OUTL, width=6)
    for x in range(-20, W + 40, 64):                # white picket fence
        d.polygon([(x, 760), (x + 40, 760), (x + 40, 640), (x + 20, 610), (x, 640)], fill=(255, 255, 255), outline=OUTL)
    d.rectangle([0, 668, W, 690], fill=(255, 255, 255), outline=OUTL, width=4); d.rectangle([0, 730, W, 752], fill=(255, 255, 255), outline=OUTL, width=4)
    for (x, s) in ((1540, 1.0),):
        d.rectangle([x - 32 * s, 420, x + 32 * s, 770], fill=(150, 100, 60), outline=OUTL, width=6)
        for (cx, cy, r) in ((0, -60, 150), (-110, 0, 110), (110, 0, 110)):
            d.ellipse([x + cx * s - r * s, 360 + cy * s - r * s, x + cx * s + r * s, 360 + cy * s + r * s], fill=(90, 170, 75), outline=OUTL, width=6)
        for (cx, cy, r) in ((0, -60, 150), (-110, 0, 110), (110, 0, 110)):
            d.ellipse([x + cx * s - r * s + 7, 360 + cy * s - r * s + 7, x + cx * s + r * s - 7, 360 + cy * s + r * s - 7], fill=(90, 170, 75))
        for (ax, ay) in ((-80, 330), (60, 290), (120, 380), (-20, 400)): d.ellipse([x + ax - 16, ay - 16, x + ax + 16, ay + 16], fill=(232, 52, 52), outline=OUTL, width=4)
    d.rectangle([0, 760, W, H], fill=(120, 200, 95)); K.grass(d, W, 760, 0.0)
    d.rectangle([0, AY - 40, W, H], fill=(135, 210, 105))
    K.flowers(d, W, 780, 860, seed=9, n=26)
    return img
BG = make_bg()

def L2C(x0, feet, s, lx, ly): return x0 - B.LW * s / 2 + lx * s, feet - B.LH * s + ly * s
def cross_eyes(d, x0, feet, s, off=18):
    for ex, sg in ((282, 1), (418, -1)):
        def E(a, b, c, e, **kw):
            p = L2C(x0, feet, s, a, b); q = L2C(x0, feet, s, c, e)
            if "width" in kw: kw["width"] = max(2, int(kw["width"] * s))
            d.ellipse([p[0], p[1], q[0], q[1]], **kw)
        E(ex - 40, 318, ex + 40, 418, fill=(255, 255, 255), outline=OUTL, width=5)
        lx, ly = sg * off, 8
        E(ex - 26 + lx, 340 + ly, ex + 26 + lx, 404 + ly, fill=(120, 160, 110))
        E(ex - 16 + lx, 354 + ly, ex + 16 + lx, 400 + ly, fill=(35, 40, 55))
        E(ex + 2 + lx, 356 + ly, ex + 18 + lx, 372 + ly, fill=(255, 255, 255))

def march_x(vi, t, i):
    """x of ant i (0 = leader) in verse vi; they reach the hole at the BOOMs."""
    v0, v1, v2 = VT[vi]; ls = S.vlines(LINES, vi); arrive = ls[5]["t0"] + 0.6 * (ls[5]["t1"] - ls[5]["t0"])
    n = V[vi]["ants"]; span = (HOLE + 60) - (-90) + 115 * (n - 1)
    return -90 + span * clamp((t - (v0 - 2.0)) / (arrive - (v0 - 2.0))) - 115 * i

XSTOP = {"drum": PX + 170, "shoe": PX + 60, "tree": PX + 60, "papa": HOLE - 260, "frog": FRX + 170, "glass": BX + 260, "call": PX + 260,
         "slow": TBX - 40, "fast": PX + 250, "ssfast": PX + 250}

def frame(t):
    km = B.mouth_at(MOUTH.get("kid"), t); pm = B.mouth_at(MOUTH.get("papa"), t); fm = B.mouth_at(MOUTH.get("frog"), t)
    if t < HOOK: sub = "hook"; vi = 0
    elif t < SUB0 + S.SUB_LEN + 0.3: sub = "meet"; vi = 0
    elif t >= OUTRO: sub = "outro"; vi = len(V) - 1
    else: sub = "verse"; vi = S.verse_near(VT, t)
    VV = V[vi]; g = VV["gag"]; v0, v1, v2 = VT[vi]; ls, G = vinfo(vi)
    if sub == "hook": G = 0.0
    if sub in ("meet", "outro"): g = None
    u = t - G if g else -99
    settle = sub == "verse" and t > v2 - 0.6
    if settle: g = None; u = -99
    L = K.line_at(ls, t) if sub == "verse" else None
    img = BG.copy(); d = ImageDraw.Draw(img)
    K.sun(d, 230, 150, 70, t)
    hy0 = B.head_y(PS, FL)
    # ---------- state ----------
    P = dict(x=PX, dy=0.0, tilt=0.0, arm=40 + 20 * math.sin(t * 2), arm_l=-40, mirror=False, mouth=pm, brows=0, laugh=False, eyes="normal", blink=False,
             look=(-10, 8), lie=False, stuck=False, cross=False, hide=False)
    Kd = dict(x=BX, dy=0.0, tilt=0.0, arm=60, arm_l=-30, laugh=False, mouth=km, look=(12, 8))
    F = [FRX, FL - 100, 0.0]
    face = None; text = None; Ex = {}
    ice = dict(where="table", x=TBX, y=FL - 290, rot=0.0)
    water = 1.0; rain = None; little = None
    cheer = (sub == "verse" and v1 < t and u > 2.8) or sub == "outro"
    # ants marching (watch them)
    n_ants = VV["ants"] if sub in ("verse", "hook") else 0
    if sub == "verse" and L is not None: P["look"] = (int(-14 + 28 * clamp((march_x(vi, t, 0) - 200) / 1400)), 12)
    lit = None                                              # the little one: (x, y, kw)
    if sub == "verse" and n_ants > 0:
        xl = march_x(vi, t, n_ants - 1); xs = XSTOP.get(VV["gag"], PX + 200)
        stopped = t >= ls[3]["t0"] and xl >= xs
        if t >= ls[3]["t0"] and xl > xs: xl = xs
        if t >= ls[3]["t0"] and xl < xs and march_x(vi, ls[3]["t0"], n_ants - 1) < xs: xl = min(xs, xl)
        lit = [xl, AY, dict(wave=stopped and u < 0, walk=not stopped)]
    if sub == "hook": lit = [XSTOP["drum"], AY, dict(walk=False)]
    tgt = None
    if u >= 0 and g:
        if g == "drum":
            Ex["drum"] = (lit[0] + 50, AY - 10) if lit else None
            k = [abs(u - k * 0.28) < 0.12 for k in range(3)]
            if any(k): Ex["drum_hit"] = True
            if u < 0.9: text = ("BOOM!", (232, 52, 52), 0.0)
            if 0.8 < u < 1.5: P["dy"] = 140 * math.sin(math.pi * (u - 0.8) / 0.7); P.update(arm=165, arm_l=-165, brows=1, mouth=max(pm, 0.9))
            if 0.85 < u:
                kq = clamp((u - 0.85) / 0.65); hx, hy = PX, B.head_y(PS, FL - P["dy"]) - 245
                if kq < 1: ice.update(where="air", x=TBX + (hx - TBX) * kq, y=FL - 290 + (hy - FL + 290) * kq - 380 * math.sin(math.pi * kq), rot=180 * kq)
                else: ice.update(where="head")
            if u > 1.5: P.update(brows=1 if u < 2.6 else 0, mouth=max(pm, 0.8 if u < 2.6 else 0), laugh=u >= 2.6); text = ("OOPS!", (255, 140, 40), 1.5)
        if g == "shoe":
            Ex["laces"] = True
            if 0.8 < u < 1.5: P["x"] = PX + 60 * (u - 0.8); P["tilt"] = -30 * clamp((u - 0.9) / 0.5); P.update(arm=150, arm_l=-150, brows=1, mouth=0.9)
            if u >= 1.5: P["lie"] = True; P.update(brows=1 if u < 3.0 else 0, mouth=max(pm, 0.7 if u < 3.0 else 0), laugh=u >= 3.0); Ex["stars"] = u < 3.0; text = ("OOPS!", (232, 52, 52), 1.5)
        if g == "tree":
            path = [(PX + 60, AY), (PX + 110, FL - 120), (PX + 150, FL - 320), (PX + 70, hy0 + 140), (PX + 4, hy0 + 64)]
            kc = clamp(u / 1.1) * (len(path) - 1); i0 = min(len(path) - 2, int(kc)); fr = kc - i0
            if u < 2.75: lit = [path[i0][0] + (path[i0 + 1][0] - path[i0][0]) * fr, path[i0][1] + (path[i0 + 1][1] - path[i0][1]) * fr, dict(walk=u < 1.1, s=0.8)]
            if 1.1 <= u < 2.75: P["cross"] = True; P.update(brows=1, mouth=0.25 + 0.6 * clamp((u - 1.6) / 1.0))
            if 2.75 <= u:
                k2 = clamp((u - 2.75) / 1.0)
                if k2 < 1: lit = [PX + (FRX - PX) * k2, hy0 + 64 + (FL - 210 - hy0 - 64) * k2 - 420 * math.sin(math.pi * k2), dict(walk=False, s=0.8)]
                else: lit = [FRX + 10, FL - 205, dict(walk=False, s=0.8, wave=True)]
                P.update(tilt=-8 * math.exp(-(u - 2.75) * 4), laugh=u > 3.4, mouth=0.9 if u < 3.0 else pm); text = ("ACHOO!", (45, 110, 230), 2.75)
            if 2.6 < u < 3.6: Ex["sneeze"] = u - 2.75
        if g == "papa":
            if u < 0.55:
                k2 = ease(clamp(u / 0.55)); P["x"] = PX + (AHX - 30 - PX) * k2; P["dy"] = 150 * math.sin(math.pi * k2); P["tilt"] = -90 * k2; P.update(arm=165, arm_l=-165)
            elif u < 3.6: P["stuck"] = True; text = ("STUCK!", (232, 52, 52), 0.6)
            else:
                k2 = clamp((u - 3.6) / 0.6); P["x"] = AHX - 30 + (PX - AHX + 30) * ease(k2); P["dy"] = 260 * math.sin(math.pi * k2); P.update(arm=165, arm_l=-165, laugh=u > 4.0); face = ((196, 140, 85), 3)
                if u > 3.7: text = ("POP!", (255, 140, 40), 3.7)
        if g == "frog":
            k2 = clamp(u / 0.7)
            if k2 < 1: F = [FRX + (BBX - FRX) * ease(k2), FL - 100 + (FL - 220 - FL + 100) * k2 - 420 * math.sin(math.pi * k2), 360 * k2]
            else: F = [BBX, FL - 185, 0.0]
            if u > 0.7: water = 0.0; Ex["splash"] = u - 0.7; Ex["wet"] = True; P.update(brows=1 if u < 2.6 else 0, mouth=max(pm, 0.8 if u < 2.6 else 0), laugh=u >= 2.6); text = ("SPLASH!", (45, 110, 230), 0.7)
        if g == "glass":
            Ex["glass"] = ease(clamp(u / 0.4)); Kd.update(arm=120, look=(18, 14))
            if 0.9 < u: Ex["giant"] = True; text = ("HI!", (232, 52, 52), 0.9)
            if 1.5 < u < 3.2: P.update(x=PX + 120 * math.sin((u - 1.5) * 3), dy=120 * abs(math.sin((u - 1.5) * 4)) * (u < 2.3), arm=165, arm_l=-165, brows=1, mouth=0.9)
            if u > 3.2: P["laugh"] = True
        if g == "call": P.update(arm=160, arm_l=-160, laugh=True); Ex["confetti"] = u; text = ("BOOM BOOM BOOM!", (232, 52, 52), 0.1)
        if g == "slow":
            kl = clamp(u / 0.6); P["lie"] = kl >= 1; P["blink"] = True; Ex["zzz"] = u > 0.6
            if kl < 1: P["tilt"] = -60 * kl
            kc = clamp((u - 1.0) / 3.5)
            if u > 1.0: ice.update(where="ants", x=TBX + (HOLE - TBX) * kc, y=AY - 150); Ex["carry"] = kc
            if u > 1.2: text = ("Shhh...", (150, 80, 200), 1.2)
        if g == "fast":
            if u < 1.5: P.update(mirror=int(u * 16) % 2 == 1, arm=150, arm_l=-150, tilt=6 * math.sin(u * 40))
            else: P.update(tilt=12 * math.sin(u * 5), arm=150, arm_l=-150, eyes="half" if u < 2.6 else "normal", laugh=u >= 2.6); Ex["stars"] = u < 3.2; text = ("DIZZY!", (150, 80, 200), 1.5)
        if g == "ssfast":
            kc = ease(clamp(u / 0.6))
            P["x"] = PX + (BBX - 60 - PX) * kc; P["dy"] = 180 * math.sin(math.pi * kc); Kd["x"] = BX + (BBX - 330 - BX) * kc; Kd["dy"] = 140 * math.sin(math.pi * kc)
            F = [FRX + (BBX + 120 - FRX) * kc, FL - 100 + (FL - 230 - FL + 100) * kc - 300 * math.sin(math.pi * kc), 0.0]
            if u > 0.6:
                water = 0.0; Ex["splash"] = u - 0.6; Ex["wet"] = True; Ex["kid_wet"] = True
                P.update(brows=1 if u < 2.0 else 0, mouth=max(pm, 0.8 if u < 2.0 else 0), laugh=u >= 2.0, arm=150, arm_l=-150); Kd.update(laugh=u > 1.2, arm=150, arm_l=-150)
                text = ("SPLASH!", (45, 110, 230), 0.6)
        if g == "twist": pass
    # twist: rain during the last verse, giant leaf from the anthill
    if sub == "verse" and VV["gag"] == "twist" and not settle:
        r0 = ls[3]["t0"]
        if t > r0: rain = clamp((t - r0) / 0.8) * (1 - clamp((t - (G + 1.0)) / 0.8))
        if t > ls[4]["t0"]:
            kk = clamp((t - ls[4]["t0"]) / (ls[5]["t1"] - ls[4]["t0"]))
            Ex["umbrella"] = kk
        if t > ls[3]["t0"] and t < G + 1.2: P.update(arm=165, arm_l=-165, brows=1, mouth=max(pm, 0.5)); Kd.update(arm=165, arm_l=-165)
        if t > G: Ex["rainbow"] = clamp((t - G) / 1.0); cheer = True; text = ("THANK YOU, ANTS!", (232, 52, 52), 0.3) if t - G > 0.3 else None
    if sub == "outro": Ex["umbrella"] = 0.0; Ex["rainbow"] = 1.0
    if cheer: Kd.update(laugh=True, arm=150, arm_l=-150, dy=abs(math.sin(t * 7)) * 30)
    if sub == "outro": P.update(laugh=True, arm=150, arm_l=-150)
    if g == "slow" and u >= 0: Kd.update(arm=90, arm_l=-30)
    # ---------- draw ----------
    if Ex.get("rainbow"):
        a = Ex["rainbow"]
        for k, c in enumerate(B.RAINBOW):
            r = 760 - k * 34; cc = tuple(int(255 + (cv - 255) * a) for cv in c)
            d.arc([W / 2 - r, 820 - r, W / 2 + r, 820 + r], 180, 360, fill=cc, width=34)
    if rain: d2 = d; [K.cloud(d2, x, 120, 1.0, (150, 160, 180)) for x in (300, 800, 1300, 1750)]
    stump(d); table(d); birdbath(d, water)
    if ice["where"] == "table": cone(d, TBX, FL - 290)
    # Froggy (behind the ants, in front of the stump)
    K.frog(img, F[0], F[1] - (abs(math.sin(t * 6)) * 30 if cheer and not (g == "frog" and u > 0.7) else 0), FS, F[2]); d = ImageDraw.Draw(img)
    # Papa
    pkw = dict(mouth=P["mouth"], brows=P["brows"], eyes=P["eyes"], blink=P["blink"], look=P["look"], laugh=P["laugh"] and pm < 0.2)
    if P["stuck"]:
        Lp = B.char_layer("papa", PS, arm=-20 + 25 * math.sin(t * 14), arm_l=20 - 25 * math.sin(t * 14), **pkw).rotate(180 + 8 * math.sin(t * 12), center=(B.LW * PS / 2, B.LH * PS / 2))
        top = AY - 70 - (B.LH - 390) * PS     # head (now at the bottom) sits inside the anthill
        img.paste(Lp, (int(AHX - 30 - Lp.width / 2), int(top)), Lp); d = ImageDraw.Draw(img); hx, hy = AHX - 30, AY - 70
    elif P["lie"]:
        S.lie(img, "papa", PS, PX + 220, FL - 120, mirror=True, **pkw); d = ImageDraw.Draw(img); hx, hy = PX + 220, FL - 120
    else:
        B.put(img, "papa", PS, P["x"], FL - P["dy"], arm=P["arm"], arm_l=P["arm_l"], tilt=P["tilt"], mirror=P["mirror"], **pkw); d = ImageDraw.Draw(img)
        hx, hy = P["x"], B.head_y(PS, FL - P["dy"])
        if P["cross"]: cross_eyes(d, P["x"], FL - P["dy"], PS)
    if ice["where"] == "head":
        if P["lie"]: cone(d, hx + 230, hy, -90, 0.9)
        elif not P["stuck"]: cone(d, hx, hy - 245, 180, 0.9)
    if ice["where"] == "air": cone(d, ice["x"], ice["y"], ice["rot"], 0.9)
    if face:
        rnd = random.Random(face[1])
        for k in range(7): x = hx + rnd.uniform(-110, 110); y = hy + rnd.uniform(-60, 120); d.ellipse([x - 16, y - 12, x + 16, y + 12], fill=face[0], outline=OUTL, width=3)
    if Ex.get("stars"):
        for j in range(5): aa = t * 6 + j * 1.26; B.star(d, hx + 150 * math.cos(aa), hy - 220 + 26 * math.sin(aa), 18, (255, 220, 60))
    if Ex.get("zzz"): S.zzz(d, hx + 60, hy - 200, t)
    if Ex.get("wet"): S.wet(d, hx, hy - 150, t)
    if Ex.get("laces"): d.line([(PX - 60, FL - 10), (PX - 20, FL + 6), (PX + 20, FL - 6), (PX + 60, FL - 10)], fill=(255, 255, 255), width=8)
    if Ex.get("sneeze") is not None and Ex["sneeze"] >= 0:
        sk = Ex["sneeze"]
        for k in range(6): r = 40 + 400 * sk + k * 30; d.arc([hx - 40 - r, hy + 70 - r * 0.4, hx - 40 + r, hy + 70 + r * 0.4], 150, 210, fill=(255, 255, 255), width=8)
    # Barsy
    B.put(img, "kid", KS, Kd["x"], FL - Kd["dy"], mirror=True, arm=Kd["arm"], arm_l=Kd["arm_l"], tilt=Kd["tilt"], mouth=Kd["mouth"], laugh=Kd["laugh"] and km < 0.2, look=Kd["look"]); d = ImageDraw.Draw(img)
    if Ex.get("kid_wet"): S.wet(d, Kd["x"], B.head_y(KS, FL - Kd["dy"]) - 120, t + 0.4, 4, 7)
    # anthill + ants (front lawn)
    if P["stuck"]: d.rectangle([HOLE - 300, AY - 24, HOLE + 300, H], fill=(135, 210, 105))
    anthill(d)
    if n_ants > 0 and sub == "verse":
        for i in range(n_ants - 1):
            x = march_x(vi, t, i)
            if -80 < x < HOLE: ant(d, x, AY, 1.1, t + i * 0.37)
    if lit is not None:
        kw = dict(lit[2]); s_ = kw.pop("s", 0.9)
        ant(d, lit[0], lit[1], s_, t, cap=True, mouth="open" if (u > 0 and g in ("drum", "tree", "glass")) else "smile", **kw)
    if Ex.get("drum"):
        x, y = Ex["drum"]; x += 20; d.ellipse([x - 26, y - 46, x + 26, y - 30], fill=(255, 255, 255), outline=OUTL, width=3)
        d.rectangle([x - 26, y - 38, x + 26, y], fill=(232, 52, 52), outline=OUTL, width=3); d.ellipse([x - 26, y - 8, x + 26, y + 8], fill=(232, 52, 52), outline=OUTL, width=3)
        if Ex.get("drum_hit"):
            for k in range(6): a = k * math.pi / 3; d.line([(x + 40 * math.cos(a), y - 40 + 40 * math.sin(a)), (x + 70 * math.cos(a), y - 40 + 70 * math.sin(a))], fill=(255, 200, 40), width=6)
    if Ex.get("carry") is not None:
        for i in range(4): ant(d, ice["x"] - 90 + i * 60, AY, 0.55, t * 0.5 + i, mouth="open")
        cone(d, ice["x"], ice["y"], -20, 0.7)
    if Ex.get("glass"):
        gk = Ex["glass"]; gx, gy = BX + 210, FL - 330
        glass(d, gx, gy, 120 * gk, giant_ant_face if Ex.get("giant") else None)
    if Ex.get("splash") is not None: S.drops(d, BBX, FL - 200, Ex["splash"], 22, spread=1.2)
    if Ex.get("umbrella") is not None:
        kk = Ex["umbrella"]; n = 14
        for i in range(n):
            x = AHX - 120 - (AHX - 200) * kk + i * 95
            if x < AHX - 80: ant(d, x, AY, 0.6, t + i * 0.3, face=-1, mouth="open")
        lx = AHX - 120 - (AHX - 200) * kk + 6 * 95
        if kk > 0.05: leaf(d, lx if sub != "outro" else W / 2, 330 if sub == "outro" else 360 + 300 * (1 - kk), 520 if sub == "outro" else 180 + 340 * kk)
    if rain: K.rain(d, 0, W, 180, FL, t, n=int(110 * rain), seed=5)
    if Ex.get("confetti") is not None: K.confetti(d, W / 2, 300, Ex["confetti"], 60, seed=4, spread=2.0)
    # BOOM text on the booms
    if sub == "verse" and not settle:
        for k, st in enumerate(booms(vi)):
            if 0 <= t - st < 0.45 and VV["gag"] != "twist": B.big_text(d, (1200 + 230 * (k % 3), 560), "BOOM!", 90, (232, 52, 52), pop(t - st, 0.12))
    # texts
    if sub == "hook" and text and text[0] == "BOOM!": S.stamp(d, (W / 2, 330), "BOOM!", 150, (232, 52, 52), t + 0.1)
    elif text and u >= text[2] and not (BONK0 - 0.2 <= t < BONK0 + 3.0):
        B.big_text(d, (W / 2, 330), text[0], 130 if len(text[0]) < 12 else 110, text[1], pop(u - text[2], 0.2))
    if sub == "verse" and VV["gag"] == "call" and L is not None and L["li"] == 5:
        B.big_text(d, (W / 2, 250), "Say: BOOM! BOOM! BOOM!", 100, (232, 52, 52), 1 + 0.05 * math.sin(t * 8))
    if sub == "hook":
        B.rainbow_text(d, W / 2, 110, "THE ANTS GO MARCHING!", 110, max(0.92, pop(t, 0.3)))
    elif sub == "meet":
        tl = t - HOOK
        if t < SUB0 - 0.1: B.rainbow_text(d, W / 2, 110, "The Ants Go Marching!", 110, pop(tl - 0.2, 0.4))
        if 0.5 < tl < 6.2: B.bubble(d, 560, 390, "Hello, ants!", (45, 110, 230), pop(tl - 0.6, 0.3) * 0.85)
        for i in range(5): ant(d, 200 + i * 150 + 60 * tl, AY, 1.1, t + i * 0.4)
    elif sub == "verse" and t < v0: S.banner(d, W, VV["banner"], t - (v0 - 3.0), BCOL[vi], y=250)
    if L is not None: K.karaoke(d, L, t, W, 1030, size=58)
    if sub == "verse": S.dots(d, len(V), vi)
    if sub == "meet" and t >= SUB0: img = S.sub_moment(img, t - SUB0)
    if sub == "verse" and BONK0 <= t < BONK0 + 3.0: img = S.sub_bonk(img, t - BONK0, PX + 10, B.head_y(PS, FL) - 250)
    if sub == "outro": d = ImageDraw.Draw(img); S.sub_outro(img, d, W, H, t - OUTRO - 3.0) if t - OUTRO > 3.0 else B.rainbow_text(d, W / 2, 200, "Bye bye, little ants!", 110, pop(t - OUTRO, 0.35))
    # camera: hook punch-in; little shake on every BOOM
    if sub == "hook": img = S.hook_cam(img, t, PX + 130, FL - 170, 1.55, 0.9, 0.9, (0.0, 0.28, 0.56, 1.5), 26)
    elif sub == "verse" and VV["gag"] != "twist":
        for st in booms(vi):
            if 0 <= t - st < 0.3: img = S.hook_cam(img, t - st, W / 2, H / 2, 1.0, 0, 0.1, (0.0,), 12); break
    return B.cinematic(img, vignette=0.08)

# ---------------- thumbnails ----------------
def thumb_a(path):
    """Papa STUCK head-first in the anthill, legs kicking; ants cheering; Barsy laughing huge."""
    img = S.burst(W, H, (255, 220, 60), (255, 160, 40), 1150, 560).convert("RGB"); d = ImageDraw.Draw(img)
    hx, hy = 1250, 930
    Lp = B.char_layer("papa", 1.4, arm=-30, arm_l=30, mouth=1.0, brows=1).rotate(186, center=(B.LW * 1.4 / 2, B.LH * 1.4 / 2))
    from PIL import ImageFilter
    m = Image.fromarray(np.array(Lp)[:, :, 3]).filter(ImageFilter.MaxFilter(29)); Wl = Image.new("RGBA", Lp.size, (255, 255, 255, 0)); Wl.putalpha(m)
    top = hy - (B.LH - 390) * 1.4; img.paste(Wl, (int(hx - Lp.width / 2), int(top)), Wl); img.paste(Lp, (int(hx - Lp.width / 2), int(top)), Lp); d = ImageDraw.Draw(img)
    d.ellipse([hx - 560, hy - 260, hx + 560, hy + 900], fill=(196, 140, 85), outline=OUTL, width=10)
    rnd = random.Random(2)
    for _ in range(30):
        x = rnd.uniform(hx - 420, hx + 420); y = rnd.uniform(hy - 220, H)
        if (x - hx) ** 2 / 480 ** 2 + (y - hy - 60) ** 2 / 340 ** 2 < 1: d.ellipse([x - 9, y - 7, x + 9, y + 7], fill=(160, 110, 60))
    for i, (x, s) in enumerate(((1660, 1.9), (1820, 1.6), (820, 1.7))): ant(d, x, 1060, s, 0.3 * i, walk=False, face=-1 if x > hx else 1, mouth="open", wave=True)
    S.sticker(img, "kid", 1.05, 330, 1200, arm=165, arm_l=-165, laugh=True, mirror=True); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["PAPA", "STUCK!"], 1240, 30, [170, 190], [(255, 255, 255), (232, 52, 52)])
    B.bubble(d, 1700, 520, "HELP!", (45, 110, 230), 1.25)
    S.arrow(d, 720, 300, 980, 420)
    return S.thumb_save(img, path)

def thumb_b(path):
    """giant ant face in Barsy's magnifying glass; Papa huge and shocked."""
    img = S.burst(W, H, (120, 220, 120), (60, 170, 80), 1350, 470).convert("RGB"); d = ImageDraw.Draw(img)
    S.sticker(img, "papa", 1.35, 470, 1470, arm=165, arm_l=-165, mouth=1.0, brows=1, look=(22, -6)); d = ImageDraw.Draw(img)
    glass(d, 1330, 470, 330, giant_ant_face)
    B.big_text(d, (1330, 940), "GIANT ANT?!", 150, (232, 52, 52))
    B.bubble(d, 1760, 110, "HI!", (232, 52, 52), 1.4)
    S.frog_sticker(img, 1830, 1080, 0.62, -10); d = ImageDraw.Draw(img)
    return S.thumb_save(img, path)

def thumb_c(path):
    """(kept 2026-12-09, user: make the cover really eye-catching) BIG Papa face looking up at a drummer ant ON his head; ants marching across his cheek; blue burst."""
    img = S.burst(W, H, (110, 205, 255), (40, 140, 235), 1250, 560).convert("RGB"); d = ImageDraw.Draw(img)
    x0, s = 1300, 1.85; feet = 1674
    S.sticker(img, "papa", s, x0, feet, 18, mouth=1.0, brows=1, arm=30, arm_l=-30, look=(0, -26)); d = ImageDraw.Draw(img)
    hx, hy = L2C(x0, feet, s, 350, 390)
    top = hy - 196 * s
    # drummer ant standing on top of the head, drum in front, stick up
    ax = x0 - 120
    ant(d, ax, top + 25, 2.8, 0.0, walk=False, face=1, mouth="open", cap=True)
    dx, dy = ax + 190, top - 20
    d.rectangle([dx - 95, dy - 40, dx + 95, dy + 50], fill=(232, 52, 52), outline=OUTL, width=8)
    d.ellipse([dx - 95, dy + 10, dx + 95, dy + 80], fill=(232, 52, 52), outline=OUTL, width=8)
    d.rectangle([dx - 91, dy - 10, dx + 91, dy + 46], fill=(232, 52, 52))
    for k in range(5): d.line([(dx - 80 + k * 40, dy - 30), (dx - 60 + k * 40, dy + 60)], fill=(255, 220, 60), width=8)
    d.ellipse([dx - 95, dy - 75, dx + 95, dy - 5], fill=(255, 245, 215), outline=OUTL, width=8)
    d.line([(ax + 60, top - 120), (dx + 10, dy - 150)], fill=OUTL, width=14); d.ellipse([dx - 8, dy - 168, dx + 30, dy - 130], fill=(250, 245, 230), outline=OUTL, width=5)
    for k in range(3): d.arc([dx - 60 - k * 40, dy - 210 - k * 30, dx + 80 + k * 40, dy - 70 + k * 10], 220, 320, fill=(255, 255, 255), width=10)
    # ants marching from bottom-left toward Papa's cheek
    for i, (x, y) in enumerate(((120, 1075), (360, 1035), (600, 995), (830, 955))): ant(d, x, y, 1.95, 0.5 * i, walk=True, face=1, mouth="open" if i % 2 else "smile")
    cx0, cy0 = L2C(x0, feet, s, 150, 580)
    for i in range(3): ant(d, cx0 + i * 120, cy0 - i * 8, 1.3, 0.5 * i + 0.2, walk=True, face=1)
    for (x, y, r) in ((1730, 470, 30), (1770, 580, 24)):
        d.polygon([(x, y - r * 2.2), (x - r, y), (x + r, y)], fill=(130, 210, 255)); d.ellipse([x - r, y - r, x + r, y + r], fill=(130, 210, 255), outline=OUTL, width=5)
        d.line([(x, y - r * 2.2), (x - r, y - 4)], fill=OUTL, width=5); d.line([(x, y - r * 2.2), (x + r, y - 4)], fill=OUTL, width=5)
    S.thumb_words(d, ["ANTS ON", "PAPA!"], 420, 70, [160, 220], [(255, 225, 50), (232, 52, 52)])
    B.bubble(d, 1700, 150, "BOOM!", (232, 52, 52), 1.3)
    return S.thumb_save(img, path)

def thumbnail(path):
    return thumb_c(path)          # C (drummer ant ON Papa's head, ant parade, blue burst) replaced B after user feedback

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1), [(round(a, 1), round(c, 1)) for a, b, c in VT])
    K.main(sys.modules[__name__], "the_ants_go_marching", (W, H))
