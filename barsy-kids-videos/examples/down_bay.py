"""Down by the Bay (at the beach) — 16:9, ~6.5 min. Traditional public-domain camp song (call-and-response echoes);
melody here is an ORIGINAL arrangement and every "Did you ever see...?" rhyme is original.
Each verse ends with a silly question and the thing actually happens on the beach:
WHALE with a PAIL on its tail (pours the sea on Papa), CRAB driving a little CAB (BEEP BEEP - pinches Papa's toe), PAPA'S TURN
(Papa on a ducky float - POP! it zooms away like a balloon), FROGGY'S TURN (surfing on a log - lands on Papa's head), BARSY'S TURN
(a sandcastle on Papa's head - a seagull sits on it - crumble), SING ALONG (a seal does a cartwheel - its ball bonks Papa),
SUPER SLOW (Papa naps - gets buried in the sand), SUPER FAST (the crab chases Papa - dizzy), SUPER SUPER FAST (a GIANT WAVE -
everybody SPLASH), SURPRISE (the whale comes back and gives everyone a ride + rainbow spout). Echo lines = "Can you sing it back?".
Subscribe moment after the hello, a BONK reprise mid-video, subscribe outro."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1920, 1080
FL = 925
BX, KS = 380, 0.62
PX, PS = 860, 0.74
FRX, FS = 1700, 0.5          # Froggy on an upside-down bucket
CAX = 1200                   # sandcastle
SEA0, SEA1 = 520, 770        # sea band (horizon .. shoreline)
WHX = 1260                   # whale comes up here (behind the castle)
SAND = (246, 222, 160)

# ---------------- song ----------------
M1 = ("G4 A4 C5 C5", "1 1 1 3"); E1 = ("E5 D5 E5 C5", "1 1 1 3")
M2 = ("C5 C5 D5 E5 D5 C5 D5", "1 1 1 1 1 1 3"); E2 = ("E5 E5 F5 G5 F5 E5 D5", "1 1 1 1 1 1 3")
M3 = ("C5 C5 A4 G4", "1 1 1 3"); M4 = ("E4 F4 G4 C5", "1 1 1 3")
M5 = ("G4 G4 G4 A4 B4 C5 D5 E5 D5", "1 1 1 1 1 1 1 1 3")
M8 = ("G4 A4 B4 C5", "1 1 1 4")
C6 = ["C5", "C5", "D5", "E5", "E5", "D5", "C5", "D5", "E5"]
C7 = ["E5", "E5", "F5", "G5", "G5", "F5", "E5", "D5", "D5"]
def var(text, cont, end, last=3):
    n = len(text.split()); assert n <= 10, text
    return S.mel(text, " ".join(cont[:n - 1] + [end]), " ".join(["1"] * (n - 1) + [str(last)]))

def verse(gag, banner, l6, l7, bpm=172, voice="kid", after=5.0, l5="for if I do, my Pa ~pa will say:"):
    return dict(gag=gag, banner=banner, bpm=bpm, voice=voice, after=after,
                l=[S.mel("Down by the bay,", *M1), S.mel("(down by the bay!)", *E1),
                   S.mel("where the wa ~ter ~mel ~ons grow,", *M2), S.mel("(where the wa ~ter ~mel ~ons grow!)", *E2),
                   S.mel("back to my home", *M3), S.mel("I dare not go,", *M4), S.mel(l5, *M5),
                   var(l6, C6, "G5"), var(l7, C7, "C5", 4), S.mel("Down by the bay!", *M8)])
ECHO = (1, 3)                 # echo lines: everybody (+ "Can you sing it back?")

V = [
    verse("whale", None, "Did you ev ~er see a whale", "with a pail on its tail?"),
    verse("crab", "BEEP BEEP!", "Did you ev ~er see a crab", "driv ~ing a lit ~tle cab?"),
    verse("float", "PAPA'S TURN!", "Did you ev ~er see a Pa ~pa", "on a duck ~y float... POP!", voice="papa", after=5.6),
    verse("surf", "FROGGY'S TURN!", "Did you ev ~er see a frog", "sur ~fing on a log?", voice="frog", after=5.2),
    verse("castle", "BARSY'S TURN!", "Did you ev ~er see a cas ~tle", "on Pa ~pa's head? TA ~DA!", after=5.4 + 3.2),
    verse("seal", "SING ALONG!", "Did you ev ~er see a seal", "do a big cart ~wheel?", voice="all", after=5.0),
    verse("slow", "SUPER SLOW...", "Did you ev ~er see a Pa ~pa", "snor ~ing in the sand?", bpm=118, after=5.4),
    verse("fast", "SUPER FAST!", "Did you ev ~er see a crab", "chase Pa ~pa with a grab?", bpm=236, voice="all", after=5.0),
    verse("wave", "SUPER SUPER FAST!", "Did you ev ~er see a wave", "SO BIG... OH NO! SPLASH!", bpm=280, voice="all", after=5.0),
    verse("twist", "SURPRISE!", "Did you ev ~er see a whale", "give us all a ride? HOO ~RAY!", voice="all", after=6.8),
]
HOOK, MEET = 5.0, 6.5
SUB0 = HOOK + MEET + 0.2
LINES, VT, T_END = S.timeline(V, SUB0 + S.SUB_LEN + 0.3)
OUTRO = T_END + 0.3; TOTAL = OUTRO + 17.0
BONK_VI = 4
BONK0 = VT[BONK_VI][2] - 3.1
BCOL = [B.RAINBOW[(i * 2 + 3) % 6] for i in range(len(V))]
CH = [["C"], ["C"], ["C", "G"], ["G", "C"], ["F"], ["C"], ["G", "G7"], ["C", "F"], ["G", "G7"], ["C"]]

def vinfo(vi):
    ls = S.vlines(LINES, vi); return ls, VT[vi][1] + 0.25

# ---------------- audio ----------------
def papa_ho(n=3):
    return np.concatenate([np.concatenate([K.word([(0, "o"), (1, "o")], [(0, 230), (1, 200)], 0.2, 0.5, 9 + k), np.zeros(int(0.08 * K.SR))]) for k in range(n)])
def whoa(): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, 3)
def ouch(): return K.word([(0, "a"), (0.6, "u"), (1, "u")], [(0, 330), (0.5, 260), (1, 200)], 0.45, 0.65, 12)
def waves(mix, a, b, amp=0.05):
    st = a
    while st < b:
        n = np.random.RandomState(int(st * 10)).randn(int(1.8 * K.SR)); tt = np.arange(len(n)) / K.SR
        env = np.sin(np.pi * tt / 1.8) ** 2; n = np.convolve(n, np.ones(40) / 40, "same")
        mix.add(st, n * env * amp * 6); st += 3.2
def hiss(dur=0.8, amp=0.2):
    n = np.random.RandomState(4).randn(int(dur * K.SR)); return n * amp * np.linspace(1, 0.3, len(n))
def bark(): return K.word([(0, "a"), (1, "u")], [(0, 500), (1, 380)], 0.18, 0.6, 31)

def gag_sfx(mix, g, G):
    if g == "whale":
        mix.add(G, S.splash(0.8, 0.4)); mix.add(G + 0.3, S.whistle_slide(300, 700, 0.5)); mix.add(G + 1.1, S.splash(1.0, 0.8)); mix.add(G + 1.3, whoa(), 0.9, mouth="papa")
        mix.add(G + 2.8, papa_ho(3), 0.7, mouth="papa"); mix.add(G + 3.4, S.splash(0.6, 0.3))
    if g == "crab":
        for k in range(2): mix.add(G + k * 0.35, S.honk(520, 0.25, 0.45))
        mix.add(G + 1.2, S.squeak(0.6)); mix.add(G + 1.35, ouch(), 1.0, mouth="papa")
        for k in range(4): mix.boing(G + 1.6 + k * 0.3, 0.25)
        mix.add(G + 3.2, papa_ho(2), 0.7, mouth="papa")
    if g == "float":
        mix.add(G + 0.6, hiss(0.9, 0.2)); mix.pop(G + 1.5, 0.9); mix.add(G + 1.5, S.whistle_slide(900, 300, 1.4, 0.2)); mix.thud(G + 1.7, 0.6)
        mix.add(G + 1.9, whoa(), 0.9, mouth="papa"); mix.boing(G + 2.9, 0.3); mix.add(G + 3.6, papa_ho(3), 0.8, mouth="papa")
    if g == "surf":
        mix.add(G, S.whoosh(1.2, 0.5)); mix.add(G + 1.0, S.whistle_slide(500, 1500, 0.4)); mix.boing(G + 1.5, 0.45); mix.add(G + 1.6, whoa(), 0.8, mouth="papa"); mix.add(G + 2.0, B.word_hey(), 0.9, mouth="frog")
    if g == "castle":
        for k in range(3): mix.add(G + k * 0.35, S.splat(0.3, seed=k))
        mix.chime(G + 1.1, (783.99, 1046.5, 1318.5), 0.1); mix.add(G + 1.6, K.word([(0, "a"), (1, "a")], [(0, 900), (1, 1100)], 0.25, 0.4, 3), 1.0)
        mix.add(G + 2.6, S.whistle_slide(1200, 300, 0.6)); mix.thud(G + 3.1, 0.5); mix.add(G + 3.2, whoa(), 0.8, mouth="papa")
    if g == "seal":
        mix.add(G, S.splash(0.8, 0.5)); mix.add(G + 0.5, bark(), 0.9); mix.add(G + 0.9, S.whoosh(0.6, 0.5)); mix.chime(G + 1.5, (1046.5, 1318.5, 1568.0), 0.1)
        mix.boing(G + 2.0, 0.5); mix.add(G + 2.1, ouch(), 0.8, mouth="papa"); mix.add(G + 2.6, B.word_yay(), 1.0, mouth="kid")
    if g == "slow":
        mix.add(G + 0.4, S.snore(1.8, 80, 0.5, 2)); mix.add(G + 2.4, S.snore(1.8, 85, 0.45, 3))
        for k in range(4): mix.add(G + 1.0 + k * 0.5, S.splat(0.15, seed=k + 5))
    if g == "fast":
        for k in range(6): mix.tone(G + k * 0.2, 1200 + 100 * (k % 2), 0.05, 0.1, "glock")
        mix.add(G, S.whoosh(1.3, 0.5)); mix.add(G + 1.6, S.whistle_slide(1500, 900, 1.0, 0.12)); mix.add(G + 2.0, papa_ho(2), 0.7, mouth="papa")
    if g == "wave":
        mix.riser(G - 0.4, 0.8, 0.2); mix.add(G + 0.5, S.splash(1.4, 1.0)); mix.thud(G + 0.5, 0.7); mix.add(G + 0.9, whoa(), 0.9, mouth="papa")
    if g == "twist":
        mix.add(G - 0.2, S.splash(1.0, 0.6)); mix.add(G + 0.4, S.whistle_slide(600, 1600, 0.6)); mix.chime(G + 1.0, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.12)
        mix.add(G + 1.4, papa_ho(3), 0.9, mouth="papa"); mix.add(G + 1.8, B.word_yay(), 1.0, mouth="kid"); mix.add(G + 2.6, S.splash(0.8, 0.4))

def build_audio(path):
    mix = B.Mixer(TOTAL)
    S.hit(mix, 0.0); K.groove(mix, 0.0, 1.2, 0.35, ["C"], gain=0.6); gag_sfx(mix, "whale", -1.1); mix.add(3.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    K.groove(mix, 4.0, SUB0, 0.5, ["C", "G"], gain=0.7); mix.add(HOOK + 0.6, B.word_hey(), 0.9, mouth="kid"); mix.add(HOOK + 2.6, papa_ho(3), 0.7, mouth="papa")
    K.groove(mix, SUB0, SUB0 + S.SUB_LEN, 0.5, ["F", "G"], "bouncy", 0.55); S.sub_sfx(mix, SUB0)
    waves(mix, 0.0, TOTAL, 0.03)
    for vi, VV in enumerate(V):
        v0, v1, v2 = VT[vi]; beat = 60 / VV["bpm"]; ls, G = vinfo(vi)
        if VV["banner"]: S.banner_sfx(mix, v0, beat)
        style = "soft" if VV["bpm"] < 140 else "bouncy"
        for L in ls: K.groove(mix, L["t0"], L["t1"], beat, CH[L["li"]], style, 0.8)
        main = [L for L in ls if L["li"] not in ECHO]; echo = [L for L in ls if L["li"] in ECHO]
        S.sing_verse(mix, dict(voice=VV["voice"]), main, seed=vi * 37)
        S.sing_verse(mix, dict(voice="all"), echo, seed=vi * 37 + 3)
        gag_sfx(mix, VV["gag"], G)
        if VV["gag"] not in ("slow", "twist"): mix.add(v1 + 2.3, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
        K.groove(mix, v1, v2 - (3.1 if vi == BONK_VI else 0), beat, ["C", "G"], style, 0.5)
    S.sub_bonk_sfx(mix, BONK0)
    K.groove(mix, OUTRO, TOTAL, 0.5, ["C", "F", "G", "C"])
    mix.add(OUTRO + 0.3, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); mix.add(OUTRO + 0.6, papa_ho(3), 0.8, mouth="papa")
    S.sub_outro_sfx(mix, OUTRO + 3.0)
    return mix.save(path)

MOUTH = {}

# ---------------- drawing ----------------
WHALE = (90, 150, 225); BELLY = (215, 235, 250)
def whale(d, x, y, s=1.0, tail=0.6, pail=None, spout=0.0, t=0.0, mouth=False):
    """whale facing right; (x, y) = body centre; tail = angle (rad) of the tail stalk going up-left; pail = tip angle (deg) or None."""
    L = 250 * s; bx, by = x - 190 * s, y + 10 * s
    tx, ty = bx - L * math.cos(tail), by - L * math.sin(tail)
    d.line([(bx, by), (tx, ty)], fill=OUTL, width=int(92 * s)); d.line([(bx, by), (tx, ty)], fill=WHALE, width=int(78 * s))
    for sg in (-1, 1):
        a = tail + math.pi / 2 * sg; fx, fy = tx + 70 * s * math.cos(a) - 30 * s * math.cos(tail), ty + 70 * s * math.sin(a) - 30 * s * math.sin(tail)
        d.ellipse([fx - 62 * s, fy - 34 * s, fx + 62 * s, fy + 34 * s], fill=WHALE, outline=OUTL, width=max(3, int(6 * s)))
    d.ellipse([x - 240 * s, y - 135 * s, x + 240 * s, y + 125 * s], fill=WHALE, outline=OUTL, width=max(4, int(7 * s)))
    d.chord([x - 200 * s, y - 20 * s, x + 236 * s, y + 120 * s], 0, 180, fill=BELLY)
    for k in range(4): d.line([(x - 120 * s + k * 70 * s, y + 70 * s), (x - 110 * s + k * 70 * s, y + 112 * s)], fill=(170, 200, 230), width=max(2, int(5 * s)))
    d.ellipse([x + 105 * s, y - 60 * s, x + 145 * s, y - 15 * s], fill=(255, 255, 255), outline=OUTL, width=max(2, int(4 * s)))
    d.ellipse([x + 118 * s, y - 50 * s, x + 140 * s, y - 22 * s], fill=OUTL)
    d.ellipse([x + 150 * s, y - 5 * s, x + 195 * s, y + 18 * s], fill=(255, 150, 170))
    if mouth: d.chord([x + 110 * s, y + 5 * s, x + 220 * s, y + 70 * s], 0, 180, fill=(150, 40, 60), outline=OUTL, width=max(2, int(4 * s)))
    else: d.arc([x + 120 * s, y - 10 * s, x + 225 * s, y + 45 * s], 20, 120, fill=OUTL, width=max(3, int(6 * s)))
    if spout > 0:
        sx, sy = x + 40 * s, y - 130 * s; hgt = 260 * s * spout
        for k in range(-2, 3):
            d.line([(sx, sy), (sx + k * 50 * s, sy - hgt + abs(k) * 40 * s)], fill=(150, 210, 255), width=max(6, int(18 * s)))
        for k in range(-3, 4): r = 16 * s; px = sx + k * 45 * s; py = sy - hgt + abs(k) * 35 * s + 8 * math.sin(t * 9 + k); d.ellipse([px - r, py - r, px + r, py + r], fill=(180, 225, 255), outline=OUTL, width=2)
    if pail is not None: bucket(d, tx, ty - 60 * s, pail, 0.9 * s)
    return tx, ty

def bucket(d, x, y, rot=0.0, s=1.0, col=(240, 80, 120)):
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    def R(px, py): return (x + (px * c - py * sn) * s, y + (px * sn + py * c) * s)
    d.polygon([R(-55, -50), R(55, -50), R(42, 55), R(-42, 55)], fill=col, outline=OUTL)
    d.line([R(-55, -50), R(55, -50), R(42, 55), R(-42, 55), R(-55, -50)], fill=OUTL, width=max(3, int(6 * s)))
    d.line([R(-50, -50), R(0, -100), R(50, -50)], fill=OUTL, width=max(3, int(5 * s)), joint="curve")
    d.line([R(-55, -40), R(55, -40)], fill=(255, 255, 255), width=max(2, int(6 * s)))

def crab(d, x, y, s=1.0, t=0.0, pinch=False, walk=True):
    """y = ground."""
    for sg in (-1, 1):
        for k in range(3):
            ph = math.sin(t * 16 + k) * 6 * walk
            d.line([(x + sg * 40 * s, y - 40 * s), (x + sg * (70 + k * 14) * s, y - (20 - k * 4) * s + ph), (x + sg * (80 + k * 14) * s, y)], fill=OUTL, width=max(3, int(6 * s)))
    d.ellipse([x - 70 * s, y - 95 * s, x + 70 * s, y - 20 * s], fill=(232, 70, 55), outline=OUTL, width=max(3, int(6 * s)))
    for sg in (-1, 1):
        cx, cy = x + sg * 105 * s, y - 120 * s + (12 * math.sin(t * 20) * s if pinch else 0)
        d.line([(x + sg * 55 * s, y - 70 * s), (cx, cy + 30 * s)], fill=OUTL, width=max(4, int(10 * s)))
        d.pieslice([cx - 36 * s, cy - 36 * s, cx + 36 * s, cy + 36 * s], 30 if sg > 0 else 210, 330 if sg > 0 else 150, fill=(232, 70, 55), outline=OUTL, width=max(3, int(5 * s)))
        d.line([(x + sg * 22 * s, y - 92 * s), (x + sg * 28 * s, y - 135 * s)], fill=OUTL, width=max(3, int(5 * s)))
        d.ellipse([x + sg * 28 * s - 17 * s, y - 160 * s, x + sg * 28 * s + 17 * s, y - 126 * s], fill=(255, 255, 255), outline=OUTL, width=max(2, int(4 * s)))
        d.ellipse([x + sg * 28 * s - 7 * s, y - 150 * s, x + sg * 28 * s + 7 * s, y - 134 * s], fill=OUTL)
    d.arc([x - 25 * s, y - 70 * s, x + 25 * s, y - 40 * s], 20, 160, fill=OUTL, width=max(3, int(5 * s)))

def cab(d, x, y, s=1.0, t=0.0):
    """little blue toy car with the crab driving; y = ground."""
    crab(d, x + 10 * s, y - 70 * s, 0.6 * s, t, walk=False)
    d.rounded_rectangle([x - 130 * s, y - 110 * s, x + 130 * s, y - 30 * s], radius=int(30 * s), fill=(60, 140, 235), outline=OUTL, width=max(3, int(7 * s)))
    d.rectangle([x - 40 * s, y - 104 * s, x + 40 * s, y - 70 * s], fill=(255, 215, 60), outline=OUTL, width=max(2, int(4 * s)))
    d.text((x, y - 87 * s), "TAXI", font=B.font(int(26 * s)), fill=OUTL, anchor="mm")
    for wx in (-80, 80):
        d.ellipse([x + wx * s - 34 * s, y - 68 * s, x + wx * s + 34 * s, y], fill=(60, 60, 70), outline=OUTL, width=max(3, int(5 * s)))
        a = t * 15; d.line([(x + wx * s - 20 * s * math.cos(a), y - 34 * s - 20 * s * math.sin(a)), (x + wx * s + 20 * s * math.cos(a), y - 34 * s + 20 * s * math.sin(a))], fill=(200, 200, 210), width=max(2, int(5 * s)))

def castle(d, x, y, s=1.0, crumble=0.0, stage=3):
    """sandcastle standing on y."""
    col = (232, 200, 130)
    if crumble > 0:
        d.chord([x - 130 * s, y - 70 * s * (1 - crumble * 0.6), x + 130 * s, y + 70 * s], 180, 360, fill=col, outline=OUTL, width=max(3, int(6 * s))); return
    if stage >= 1: d.rectangle([x - 110 * s, y - 90 * s, x + 110 * s, y], fill=col, outline=OUTL, width=max(3, int(6 * s)))
    if stage >= 2:
        for cx in (-80, 80):
            d.rectangle([x + cx * s - 30 * s, y - 160 * s, x + cx * s + 30 * s, y - 90 * s], fill=col, outline=OUTL, width=max(3, int(6 * s)))
            for k in range(3): d.rectangle([x + cx * s - 30 * s + k * 22 * s, y - 178 * s, x + cx * s - 16 * s + k * 22 * s, y - 160 * s], fill=col, outline=OUTL, width=max(2, int(4 * s)))
    if stage >= 3:
        d.rectangle([x - 36 * s, y - 210 * s, x + 36 * s, y - 90 * s], fill=col, outline=OUTL, width=max(3, int(6 * s)))
        d.polygon([(x - 46 * s, y - 210 * s), (x + 46 * s, y - 210 * s), (x, y - 290 * s)], fill=(240, 80, 80), outline=OUTL)
        d.line([(x, y - 290 * s), (x, y - 340 * s)], fill=OUTL, width=max(2, int(4 * s))); d.polygon([(x, y - 340 * s), (x + 50 * s, y - 325 * s), (x, y - 310 * s)], fill=(255, 215, 60), outline=OUTL)
    d.chord([x - 25 * s, y - 60 * s, x + 25 * s, y + 20 * s], 180, 360, fill=(150, 110, 60))

def gull(d, x, y, s=1.0, t=0.0, fly=False):
    if fly:
        f = 30 * math.sin(t * 12) * s
        d.line([(x - 70 * s, y - f), (x - 30 * s, y - 10 * s), (x, y)], fill=OUTL, width=max(4, int(9 * s)), joint="curve"); d.line([(x, y), (x + 30 * s, y - 10 * s), (x + 70 * s, y - f)], fill=OUTL, width=max(4, int(9 * s)), joint="curve")
    d.ellipse([x - 45 * s, y - 30 * s, x + 45 * s, y + 30 * s], fill=(255, 255, 255), outline=OUTL, width=max(3, int(5 * s)))
    d.ellipse([x + 20 * s, y - 60 * s, x + 66 * s, y - 14 * s], fill=(255, 255, 255), outline=OUTL, width=max(3, int(5 * s)))
    d.polygon([(x + 62 * s, y - 42 * s), (x + 96 * s, y - 34 * s), (x + 62 * s, y - 28 * s)], fill=(255, 180, 40), outline=OUTL)
    d.ellipse([x + 42 * s, y - 48 * s, x + 54 * s, y - 36 * s], fill=OUTL)
    if not fly: d.polygon([(x - 50 * s, y - 10 * s), (x - 15 * s, y - 20 * s), (x - 10 * s, y + 15 * s)], fill=(180, 190, 200), outline=OUTL)

def seal(d, x, y, s=1.0, rot=0.0, ball=None):
    """seal; (x, y) = body centre; rot in degrees (cartwheel)."""
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    def R(px, py): return (x + (px * c - py * sn) * s, y + (px * sn + py * c) * s)
    def E(px, py, rx, ry, **kw):
        p = R(px, py); d.ellipse([p[0] - rx * s, p[1] - ry * s, p[0] + rx * s, p[1] + ry * s], **kw)
    E(0, 40, 80, 110, fill=(150, 160, 175), outline=OUTL, width=max(3, int(6 * s)))
    E(0, -90, 66, 60, fill=(150, 160, 175), outline=OUTL, width=max(3, int(6 * s)))
    for sx in (-22, 22): E(sx, -100, 10, 12, fill=OUTL)
    E(0, -70, 24, 16, fill=(210, 215, 225)); E(0, -80, 10, 7, fill=OUTL)
    for sx in (-1, 1): E(sx * 80, 60, 40, 18, fill=(130, 140, 155), outline=OUTL, width=max(2, int(4 * s)))
    if ball is not None:
        bx, by = ball; r = 46 * s
        d.ellipse([bx - r, by - r, bx + r, by + r], fill=(255, 255, 255), outline=OUTL, width=max(3, int(5 * s)))
        for k, col in enumerate(((232, 52, 52), (45, 110, 230), (255, 215, 60))):
            d.pieslice([bx - r, by - r, bx + r, by + r], k * 120 + 20, k * 120 + 80, fill=col)
        d.ellipse([bx - r, by - r, bx + r, by + r], outline=OUTL, width=max(3, int(5 * s)))

def duck_float(d, x, y, s=1.0, deflate=0.0):
    k = 1 - 0.6 * deflate
    d.ellipse([x - 150 * s * k, y - 50 * s * k, x + 150 * s * k, y + 50 * s * k], fill=(255, 215, 60), outline=OUTL, width=max(3, int(7 * s)))
    d.ellipse([x - 80 * s * k, y - 22 * s * k, x + 80 * s * k, y + 22 * s * k], fill=(255, 235, 140), outline=OUTL, width=max(2, int(4 * s)))
    hx, hy = x + 135 * s * k, y - 70 * s * k
    d.ellipse([hx - 48 * s * k, hy - 48 * s * k, hx + 48 * s * k, hy + 48 * s * k], fill=(255, 215, 60), outline=OUTL, width=max(3, int(6 * s)))
    d.polygon([(hx + 40 * s * k, hy - 5 * s * k), (hx + 85 * s * k, hy + 5 * s * k), (hx + 40 * s * k, hy + 18 * s * k)], fill=(255, 140, 40), outline=OUTL)
    d.ellipse([hx + 4 * s * k, hy - 22 * s * k, hx + 20 * s * k, hy - 6 * s * k], fill=OUTL)

def logboard(d, x, y, s=1.0, rot=0.0):
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    pts = [(-150, -24), (150, -24), (150, 24), (-150, 24)]
    P = [(x + (px * c - py * sn) * s, y + (px * sn + py * c) * s) for px, py in pts]
    d.polygon(P, fill=(160, 105, 60), outline=OUTL); d.line(P + P[:1], fill=OUTL, width=max(3, int(6 * s)))
    e = (x + 150 * c * s, y + 150 * sn * s); d.ellipse([e[0] - 24 * s, e[1] - 24 * s, e[0] + 24 * s, e[1] + 24 * s], fill=(220, 175, 110), outline=OUTL, width=max(2, int(5 * s)))

def big_wave(d, x, h, t):
    """giant wave wall rising from the sea on the right, crest curling to the left; h 0..1."""
    if h <= 0: return
    top = SEA1 - 760 * h
    pts = [(W + 60, SEA1 + 10), (W + 60, top + 40), (x + 300, top - 10), (x - 60, top + 40), (x - 220, top + 170 * h), (x - 90, top + 150 * h),
           (x - 10, top + 210 * h), (x + 10, top + 330 * h), (x - 160, SEA1 - 120 * h), (x - 420, SEA1 + 10)]
    d.polygon(pts, fill=(60, 150, 230), outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=8)
    d.polygon([(x + 80, top + 260 * h), (x + 160, top + 120), (W + 60, top + 160), (W + 60, SEA1 + 10), (x + 120, SEA1 + 10)], fill=(80, 170, 240))
    for k in range(12): px = x - 200 + k * 60; py = top + 20 + (40 if k < 2 else 0) + 16 * math.sin(t * 8 + k); d.ellipse([px - 34, py - 26, px + 34, py + 26], fill=(255, 255, 255), outline=OUTL, width=3)

def sea_front(d, t):
    """the water in front of whales/seals (shoreline band) + small wave lines."""
    d.rectangle([0, 690, W, SEA1], fill=(70, 160, 230))
    for k in range(10):
        x = (k * 230 + t * 60) % (W + 200) - 100
        d.arc([x - 60, 700, x + 60, 740], 200, 340, fill=(255, 255, 255), width=6)
    d.polygon([(0, SEA1), (W, SEA1), (W, SEA1 + 20), (0, SEA1 + 20)], fill=(255, 255, 255))
    for k in range(24): x = k * 84 + 20 * math.sin(t * 2 + k); d.ellipse([x - 40, SEA1 - 4 + 6 * math.sin(t * 3 + k), x + 40, SEA1 + 24], fill=(255, 255, 255))

def make_bg():
    img = B.gradient(W, H, (120, 200, 255), (215, 240, 255)); d = ImageDraw.Draw(img)
    K.cloud(d, 520, 140, 0.8); K.cloud(d, 1360, 110, 0.7)
    d.rectangle([0, SEA0, W, SEA1], fill=(70, 160, 230)); d.line([(0, SEA0), (W, SEA0)], fill=OUTL, width=5)
    d.rectangle([0, SEA0, W, SEA0 + 40], fill=(100, 180, 240))
    d.ellipse([1580, SEA0 - 70, 1900, SEA0 + 40], fill=(110, 190, 110), outline=OUTL, width=5); d.rectangle([1570, SEA0 + 2, 1910, SEA0 + 45], fill=(100, 180, 240))
    d.line([(1740, SEA0 - 60), (1745, SEA0 - 170)], fill=(150, 100, 60), width=14)
    for a in range(5): ang = -math.pi / 2 + (a - 2) * 0.6; d.line([(1745, SEA0 - 170), (1745 + 90 * math.cos(ang + 0.3), SEA0 - 170 + 60 * math.sin(ang) + 40)], fill=(80, 170, 70), width=18)
    d.rectangle([0, SEA1, W, H], fill=SAND)
    rnd = random.Random(3)
    for _ in range(160): x, y = rnd.uniform(0, W), rnd.uniform(SEA1 + 20, H); d.ellipse([x - 3, y - 2, x + 3, y + 2], fill=(225, 195, 130))
    for (x, y) in ((560, 990), (1480, 1000), (1800, 960)):           # shells / starfish
        for k in range(5): a = -math.pi / 2 + k * 2 * math.pi / 5; d.line([(x, y), (x + 26 * math.cos(a), y + 26 * math.sin(a))], fill=(255, 140, 90), width=14)
        d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=(255, 140, 90))
    # beach umbrella (left)
    d.line([(120, 940), (190, 560)], fill=OUTL, width=12)
    for k in range(6):
        a0 = 180 + k * 30; d.pieslice([20, 480, 360, 680], a0, a0 + 30, fill=(232, 52, 52) if k % 2 == 0 else (255, 255, 255), outline=OUTL, width=5)
    return img
BG = make_bg()

def frame(t):
    km = B.mouth_at(MOUTH.get("kid"), t); pm = B.mouth_at(MOUTH.get("papa"), t)
    if t < HOOK: sub = "hook"; vi = 0
    elif t < SUB0 + S.SUB_LEN + 0.3: sub = "meet"; vi = 0
    elif t >= OUTRO: sub = "outro"; vi = len(V) - 1
    else: sub = "verse"; vi = S.verse_near(VT, t)
    VV = V[vi]; g = VV["gag"]; v0, v1, v2 = VT[vi]; ls, G = vinfo(vi)
    if sub == "hook": G = -1.1
    if sub in ("meet", "outro"): g = None
    u = t - G if g else -99
    settle = sub == "verse" and t > v2 - 0.6
    if settle: g = None; u = -99
    L = K.line_at(ls, t) if sub == "verse" else None
    img = BG.copy(); d = ImageDraw.Draw(img)
    K.sun(d, 230, 140, 70, t)
    hy0 = B.head_y(PS, FL)
    # ---------- state ----------
    P = dict(x=PX, dy=0.0, tilt=0.0, arm=40 + 20 * math.sin(t * 2), arm_l=-40, mirror=False, mouth=pm, brows=0, laugh=False, eyes="normal", blink=False,
             look=(10, 6), lie=False, hide=False)
    Kd = dict(x=BX, dy=0.0, tilt=0.0, arm=60, arm_l=-30, laugh=False, mouth=km, look=(14, 6), wet=False)
    F = [FRX, FL - 150, 0.0]
    text = None; Ex = {}
    wh = None; sl = None; cr = None; castle_st = dict(x=CAX, y=FL, s=1.0, crumble=0.0, stage=3, show=True)
    cheer = (sub == "verse" and v1 < t and u > 3.0) or sub == "outro"
    if L is not None and L["li"] in ECHO: Kd.update(arm=150, arm_l=-150); Ex["echo"] = True
    if g and u >= (-1.0 if g in ("whale", "crab", "surf", "wave") else 0.0):
        if g == "whale":
            ku = clamp((u + 0.9) / 0.6)
            if u < -0.9: pass
            elif u < 3.2: wh = dict(x=WHX, y=760 - 190 * ease(ku), s=1.0, tail=0.35 + 0.65 * ease(clamp((u - 0.1) / 0.6)), pail=-150 * ease(clamp((u - 0.7) / 0.4)), spout=0.0)
            else: wh = dict(x=WHX, y=570 + 260 * clamp((u - 3.2) / 0.6), s=1.0, tail=1.0, pail=None, spout=0.0)
            if 0.8 < u < 1.5: Ex["pour"] = u - 0.8
            if u > 1.1: Ex["wet"] = True; P.update(brows=1 if u < 2.6 else 0, mouth=max(pm, 0.8 if u < 2.6 else 0), laugh=u >= 2.6); text = ("SPLASH!", (45, 110, 230), 1.1)
            if u < 1.1 and u > -0.5: P.update(look=(18, -14), brows=1)
        if g == "crab":
            kx = clamp((u + 0.6) / 1.2)
            if u < 1.0: Ex["cab"] = (W + 200 - (W + 200 - (PX + 260)) * ease(kx), FL + 40)
            else: Ex["cab"] = (PX + 260, FL + 40); cr = (PX + 90, FL + 30, u > 1.1 and u < 1.6)
            if u > 1.2:
                hop = u < 3.0; P.update(dy=abs(math.sin((u - 1.2) * 7)) * 90 * hop, x=PX + 60 * math.sin((u - 1.2) * 3.5) * hop, arm=165, arm_l=-165, brows=1 if hop else 0,
                                        mouth=max(pm, 0.9 if hop else 0), laugh=not hop); text = ("OUCH!", (232, 52, 52), 1.2)
            elif u > 0: text = ("BEEP BEEP!", (255, 140, 40), 0.0)
        if g == "float":
            if u < 1.5:
                k2 = ease(clamp(u / 0.5)); P["x"] = PX + (PX + 120 - PX) * k2; P["dy"] = 120 * math.sin(math.pi * k2); Ex["float"] = (PX + 120, FL - 140, clamp((u - 0.6) / 0.9))
                P.update(laugh=u < 0.6, arm=150, arm_l=-150, x=PX + 120)
            else:
                k3 = u - 1.5
                if k3 < 1.5: fx, fy = PX + 120 + 700 * math.sin(k3 * 4) * (k3 / 1.5) * 0.9, FL - 140 - 500 * math.sin(k3 * 2.1) - 80 * math.sin(k3 * 9)
                else: fx, fy = FRX + 10, FL - 260
                Ex["float_fly"] = (fx, fy, k3); P["lie"] = True; Ex["stars"] = k3 < 1.6
                P.update(brows=1 if k3 < 1.8 else 0, mouth=max(pm, 0.8 if k3 < 1.8 else 0), laugh=k3 >= 1.8); text = ("POP!", (232, 52, 52), 1.5)
        if g == "surf":
            k2 = clamp((u + 0.8) / 1.8)
            if u < -0.8: pass
            elif u < 1.0:
                lx = W + 150 - (W + 150 - (PX + 200)) * k2; ly = SEA1 - 10 - 40 * math.sin(t * 5)
                Ex["log"] = (lx, ly, -6 * math.sin(t * 4)); F = [lx, ly - 20, -8 * math.sin(t * 4)]; Ex["surfwave"] = lx
            else:
                k3 = clamp((u - 1.0) / 0.5); hx, hy = PX, hy0 - 170
                F = [PX + 200 + (hx - PX - 200) * k3, SEA1 - 30 + (hy - SEA1 + 30) * k3 - 260 * math.sin(math.pi * k3), 0.0]
                Ex["log"] = (PX + 200 - 300 * (u - 1.0), SEA1 - 10, 0.0)
                if u > 1.5: P.update(brows=1 if u < 3.0 else 0, mouth=max(pm, 0.7 if u < 3.0 else 0), laugh=u >= 3.0, look=(0, -16)); text = ("BOING!", (70, 160, 60), 1.5)
            if 0 < u < 1.0: text = ("SURF'S UP!", (45, 110, 230), 0.0)
        if g == "castle":
            Kd.update(x=PX - 340, arm=150 + 20 * math.sin(u * 14) * (u < 1.1))
            stage = 1 + min(2, int(u / 0.35)) if u >= 0 else 0
            castle_st.update(x=PX, y=hy0 - 175, s=0.75, stage=stage, show=u >= 0)
            if u > 1.1: text = ("TA-DA!", (255, 140, 40), 1.1); P.update(look=(0, -16), brows=1)
            if 1.6 < u: Ex["gull"] = (PX + 900 - 900 * ease(clamp((u - 1.6) / 0.8)), 150 + (hy0 - 100 - 270 - 150) * ease(clamp((u - 1.6) / 0.8)), u < 2.4)
            if u > 3.1: castle_st.update(crumble=1.0); Ex["sandface"] = True; Ex["gull"] = (PX + 900 * (u - 3.1), hy0 - 370 - 300 * (u - 3.1), True)
            if u > 3.1: text = ("OOPS!", (232, 52, 52), 3.1); P.update(mouth=max(pm, 0.7) if u < 4.3 else pm, laugh=u > 4.3)
        if g == "seal":
            k2 = clamp(u / 0.5)
            sx = WHX + 200; sy = 770 - 210 * ease(k2)
            rot = 0 if u < 0.9 else -360 * ease(clamp((u - 0.9) / 0.6))
            if u < 1.5: ball = (sx, sy - 260)
            else:
                kb = clamp((u - 1.5) / 0.5); bx0, by0 = sx, sy - 260; bx1, by1 = PX, hy0 - 230
                ball = (bx0 + (bx1 - bx0) * kb, by0 + (by1 - by0) * kb - 260 * math.sin(math.pi * kb)) if kb < 1 else (PX + 160 * min(1, u - 2.0) * 3, hy0 - 230 - 200 * math.sin(math.pi * clamp((u - 2.0) / 0.6)) + 400 * max(0, u - 2.6))
            sl = (sx, sy, rot, ball if u < 3.2 else None)
            if u > 0.9 and u < 2.0: text = ("WOW!", (255, 140, 40), 0.9)
            if u > 2.0: P.update(brows=1 if u < 2.8 else 0, mouth=max(pm, 0.8 if u < 2.8 else 0), laugh=u >= 2.8, arm=150, arm_l=-150); text = ("BONK!", (232, 52, 52), 2.0)
            Ex["confetti"] = u - 1.5
        if g == "slow":
            kl = clamp(u / 0.6); P["lie"] = kl >= 1; P["blink"] = True; Ex["zzz"] = u > 0.6
            if kl < 1: P["tilt"] = -60 * kl
            Ex["bury"] = clamp((u - 0.9) / 2.5); Kd.update(x=PX - 430, arm=150 + 20 * math.sin(u * 10), laugh=u > 2.0)
            if u > 3.0: castle_st.update(x=PX + 120, y=FL - 150, s=0.45, stage=3)
            if u > 1.2: text = ("Shhh...", (150, 80, 200), 1.2)
        if g == "fast":
            ph = u * 5
            if u < 1.8: P.update(x=PX + 380 * math.sin(ph), mirror=math.cos(ph) < 0, arm=165, arm_l=-165, brows=1, mouth=0.8, dy=abs(math.sin(u * 14)) * 40); cr = (PX + 380 * math.sin(ph - 0.7), FL + 30, True); text = ("RUN, PAPA!", (232, 52, 52), 0.0)
            else: P.update(tilt=12 * math.sin(u * 5), arm=150, arm_l=-150, eyes="half" if u < 3.0 else "normal", laugh=u >= 3.0); Ex["stars"] = u < 3.4; text = ("DIZZY!", (150, 80, 200), 1.8); cr = (PX + 330 + 400 * (u - 1.8), FL + 30, False)
        if g == "wave":
            Ex["wave"] = (WHX, clamp((u + 0.6) / 1.0) * (1 - clamp((u - 0.5) / 0.4)))
            if u < 0.5 and u > -0.6: P.update(arm=165, arm_l=-165, brows=1, mouth=max(pm, 0.9), look=(18, -14)); Kd.update(arm=165, arm_l=-165)
            if u > 0.5:
                Ex["splash"] = u - 0.5; Ex["wet"] = True; Kd["wet"] = True; F = [FRX - 200 * clamp((u - 0.5) / 0.6), FL - 150 - 300 * math.sin(math.pi * clamp((u - 0.5) / 0.6)), 360 * clamp((u - 0.5) / 0.6)]
                if u > 1.1: F = [FRX - 200, FL - 20, 0.0]
                P.update(brows=1 if u < 2.0 else 0, mouth=max(pm, 0.8 if u < 2.0 else 0), laugh=u >= 2.0, arm=150, arm_l=-150); Kd.update(laugh=u > 1.2, arm=150, arm_l=-150)
                text = ("SPLASH!", (45, 110, 230), 0.5); castle_st.update(crumble=1.0)
    # twist: the whale gives everyone a ride
    ride = False
    if (sub == "verse" and VV["gag"] == "twist" and not settle) or sub == "outro":
        if sub == "outro": kk = 1.0
        else: kk = clamp((t - ls[7]["t0"]) / 2.0)
        if kk > 0:
            wy = 800 - 170 * ease(kk); wh = dict(x=1050, y=wy, s=1.4, tail=0.5 + 0.15 * math.sin(t * 2), pail=None, spout=clamp((t - G) / 0.6) if (sub == "outro" or t > G) else 0.0)
        if kk >= 1 and (sub == "outro" or t > ls[8]["t0"] + 0.5):
            ride = True; kr = 1.0 if sub == "outro" else ease(clamp((t - ls[8]["t0"] - 0.5) / 0.6))
            top = wy - 120 * 1.4; bob = 8 * math.sin(t * 3) if kr >= 1 else 0
            P["x"] = PX + (1010 - PX) * kr; P["dy"] = (FL - top) * kr + 200 * math.sin(math.pi * kr) + bob; P["s"] = PS + (0.48 - PS) * kr
            Kd["x"] = BX + (810 - BX) * kr; Kd["dy"] = (FL - top - 6) * kr + 200 * math.sin(math.pi * kr) + bob; Kd["s"] = KS + (0.4 - KS) * kr
            F = [FRX + (1220 - FRX) * kr, F[1] + (top + 20 - F[1]) * kr - 200 * math.sin(math.pi * kr) - bob, 0.0]
            cheer = True
        if sub == "verse" and t > G: Ex["rainbow"] = clamp((t - G) / 1.0); text = ("WHALE RIDE!", (45, 110, 230), 0.3) if t - G > 0.3 else None
    if sub == "outro": Ex["rainbow"] = 1.0
    if cheer: Kd.update(laugh=True, arm=150, arm_l=-150, dy=Kd["dy"] + abs(math.sin(t * 7)) * 30)
    if sub == "outro": P.update(laugh=True, arm=150, arm_l=-150)
    if g == "slow" and u >= 0 and u < 0.9: Kd.update(arm=90, arm_l=-30)
    # ---------- draw ----------
    if Ex.get("rainbow"):
        a = Ex["rainbow"]
        for k, c in enumerate(B.RAINBOW):
            r = 700 - k * 32; cc = tuple(int(220 + (cv - 220) * a) for cv in c)
            d.arc([1050 - r, 760 - r, 1050 + r, 760 + r], 180, 360, fill=cc, width=32)
    if Ex.get("wave"): big_wave(d, Ex["wave"][0], Ex["wave"][1], t)
    if wh: whale(d, wh["x"], wh["y"], wh["s"], wh["tail"], wh["pail"], wh["spout"], t, mouth=(u > 1.0 and g == "whale") or ride)
    if sl: seal(d, sl[0], sl[1], 1.25, sl[2], sl[3])
    sea_front(d, t)
    if Ex.get("surfwave"):
        x = Ex["surfwave"]; d.chord([x - 260, SEA1 - 90, x + 200, SEA1 + 60], 180, 360, fill=(90, 175, 240), outline=OUTL, width=5)
        for k in range(5): d.ellipse([x - 230 + k * 50 - 18, SEA1 - 70 - 14, x - 230 + k * 50 + 18, SEA1 - 70 + 14], fill=(255, 255, 255))
    if Ex.get("log"): logboard(d, Ex["log"][0], Ex["log"][1], 1.0, Ex["log"][2])
    if Ex.get("pour"):
        pu = Ex["pour"]; tx, ty = whale_tail_tip(wh)
        for k in range(26):
            yy = ty - 40 + (pu * 1100 - k * 26)
            if ty - 40 < yy < hy0 + 60: d.ellipse([tx - 30 + 20 * math.sin(k * 1.7) - 18, yy - 22, tx - 30 + 20 * math.sin(k * 1.7) + 18, yy + 22], fill=(110, 190, 255), outline=OUTL, width=2)
    # sandcastle on the beach (or on Papa's head)
    on_head = g == "castle" and u >= 0
    if castle_st["show"] and not on_head and not (g == "slow" and u > 3.0): castle(d, CAX, FL, 1.0, castle_st["crumble"])
    # Froggy's bucket
    bucket(d, FRX, FL - 60, 180, 1.0, (60, 140, 235))
    if not ride: K.frog(img, F[0], F[1] - (abs(math.sin(t * 6)) * 30 if cheer and g not in ("surf", "wave") else 0), FS, F[2]); d = ImageDraw.Draw(img)
    # Papa
    pkw = dict(mouth=P["mouth"], brows=P["brows"], eyes=P["eyes"], blink=P["blink"], look=P["look"], laugh=P["laugh"] and pm < 0.2)
    if P["lie"]:
        S.lie(img, "papa", PS, PX + 220, FL - 120, mirror=True, **pkw); d = ImageDraw.Draw(img); hx, hy = PX + 220, FL - 120
        if Ex.get("bury"):
            kb = Ex["bury"]; d.ellipse([PX - 290, FL - 90 - 160 * kb, PX + 170, FL + 110], fill=SAND, outline=OUTL, width=6)
            rnd = random.Random(2)
            for _ in range(18):
                x = rnd.uniform(PX - 220, PX + 120); y = rnd.uniform(FL - 120 - 100 * kb, FL - 10)
                d.ellipse([x - 4, y - 3, x + 4, y + 3], fill=(225, 195, 130))
            if g == "slow" and u > 3.0: castle(d, PX - 60, FL - 235, 0.45)
    else:
        ps = P.get("s", PS)
        B.put(img, "papa", ps, P["x"], FL - P["dy"], arm=P["arm"], arm_l=P["arm_l"], tilt=P["tilt"], mirror=P["mirror"], **pkw); d = ImageDraw.Draw(img)
        hx, hy = P["x"], B.head_y(ps, FL - P["dy"])
    if Ex.get("float"):
        fx, fy, df = Ex["float"]; duck_float(d, fx, fy, 1.0, df)
        if df > 0: [d.line([(fx - 160 - k * 30, fy - 30 + k * 10), (fx - 200 - k * 30, fy - 34 + k * 10)], fill=(255, 255, 255), width=6) for k in range(3)]
    if Ex.get("float_fly"):
        fx, fy, k3 = Ex["float_fly"]; duck_float(d, fx, fy, 0.5, 0.6 if k3 < 1.5 else 0.8)
    if on_head: castle(d, castle_st["x"], hy - 100, 0.75, castle_st["crumble"], castle_st["stage"])
    if Ex.get("gull"): gull(d, *Ex["gull"][:2], 0.8, t, Ex["gull"][2])
    if Ex.get("sandface"):
        rnd = random.Random(6)
        for k in range(8): x = hx + rnd.uniform(-120, 120); y = hy + rnd.uniform(-160, 60); d.ellipse([x - 18, y - 13, x + 18, y + 13], fill=(232, 200, 130), outline=OUTL, width=3)
    if g == "surf" and u > 1.5 and not P["lie"]: K.frog(img, hx, hy - 170, FS, 6 * math.sin(t * 6)); d = ImageDraw.Draw(img)
    if Ex.get("stars"):
        for j in range(5): aa = t * 6 + j * 1.26; B.star(d, hx + 150 * math.cos(aa), hy - 220 + 26 * math.sin(aa), 18, (255, 220, 60))
    if Ex.get("zzz"): S.zzz(d, hx + 60, hy - 200, t)
    if Ex.get("wet"): S.wet(d, hx, hy - 150, t)
    # Barsy
    B.put(img, "kid", Kd.get("s", KS), Kd["x"], FL - Kd["dy"], mirror=True, arm=Kd["arm"], arm_l=Kd["arm_l"], tilt=Kd["tilt"], mouth=Kd["mouth"], laugh=Kd["laugh"] and km < 0.2, look=Kd["look"]); d = ImageDraw.Draw(img)
    if Kd["wet"]: S.wet(d, Kd["x"], B.head_y(KS, FL - Kd["dy"]) - 120, t + 0.4, 4, 7)
    if ride: K.frog(img, F[0], F[1] - abs(math.sin(t * 6)) * 20, 0.36, F[2]); d = ImageDraw.Draw(img)
    if Ex.get("cab"): cab(d, Ex["cab"][0], Ex["cab"][1], 1.0, t)
    if cr: crab(d, cr[0], cr[1], 0.55, t, pinch=cr[2])
    if Ex.get("splash") is not None: S.drops(d, PX, hy0 - 100, Ex["splash"], 30, spread=1.6)
    if Ex.get("confetti") is not None: K.confetti(d, W / 2, 300, Ex["confetti"], 60, seed=4, spread=2.0)
    # texts
    if text and sub != "hook" and u >= text[2] and sub != "hook" and not (BONK0 - 0.2 <= t < BONK0 + 3.0):
        B.big_text(d, (W / 2, 330 if not ride else 140), text[0], 130 if len(text[0]) < 12 else 110, text[1], pop(u - text[2], 0.2))
    if Ex.get("echo") and L is not None: B.bubble(d, 520, 380, "Sing it back!", (45, 110, 230), pop(t - L["t0"], 0.25) * 0.8)
    if sub == "verse" and VV["gag"] == "seal" and L is not None and L["li"] == 9:
        B.big_text(d, (W / 2, 250), "Say: DOWN BY THE BAY!", 100, (232, 52, 52), 1 + 0.05 * math.sin(t * 8))
    if sub == "hook":
        if t > 2.0: B.rainbow_text(d, W / 2, 110, "DOWN BY THE BAY!", 120, pop(t - 2.0, 0.3))
    elif sub == "meet":
        tl = t - HOOK
        if t < SUB0 - 0.1: B.rainbow_text(d, W / 2, 110, "Down by the Bay!", 120, pop(tl - 0.2, 0.4))
        if 0.5 < tl < 6.2: B.bubble(d, 560, 390, "Beach day!", (45, 110, 230), pop(tl - 0.6, 0.3) * 0.85)
    elif sub == "verse" and t < v0: S.banner(d, W, VV["banner"], t - (v0 - 3.0), BCOL[vi], y=250)
    if L is not None: K.karaoke(d, L, t, W, 1030, size=58)
    if sub == "verse": S.dots(d, len(V), vi)
    if sub == "meet" and t >= SUB0: img = S.sub_moment(img, t - SUB0)
    if sub == "verse" and BONK0 <= t < BONK0 + 3.0: img = S.sub_bonk(img, t - BONK0, PX + 10, B.head_y(PS, FL) - 250)
    if sub == "outro": d = ImageDraw.Draw(img); S.sub_outro(img, d, W, H, t - OUTRO - 3.0) if t - OUTRO > 3.0 else B.rainbow_text(d, W / 2, 200, "Bye bye, beach!", 110, pop(t - OUTRO, 0.35))
    if sub == "hook": img = S.hook_cam(img, t, PX + 60, hy0 - 120, 1.45, 1.0, 0.9, (0.0, 0.2), 26); S.stamp(ImageDraw.Draw(img), (W / 2, 930), "SPLASH!", 150, (45, 110, 230), t + 0.1)
    return B.cinematic(img, vignette=0.08)

def whale_tail_tip(wh):
    s = wh["s"]; L = 250 * s; bx, by = wh["x"] - 190 * s, wh["y"] + 10 * s
    return bx - L * math.cos(wh["tail"]), by - L * math.sin(wh["tail"])

# ---------------- thumbnails ----------------
def thumb_a(path):
    """giant whale tail tipping a pail of water over Papa's shocked face; Barsy laughing."""
    img = S.burst(W, H, (255, 225, 70), (255, 165, 40), 900, 420).convert("RGB"); d = ImageDraw.Draw(img)
    whale(d, 1580, 820, 1.6, 1.05, None, 0.0, 0.3, mouth=True)
    tx, ty = 1580 - 190 * 1.6 - 250 * 1.6 * math.cos(1.05), 820 + 16 - 250 * 1.6 * math.sin(1.05)
    bucket(d, tx - 120, ty - 60, -150, 1.9)
    sx0, sy0 = tx - 230, ty + 60
    d.polygon([(sx0 - 50, sy0), (sx0 + 60, sy0 - 20), (880, 660), (640, 660)], fill=(110, 190, 255), outline=OUTL)
    for k in range(18): x = sx0 + (760 - sx0) * k / 17 + 60 * math.sin(k * 1.7); y = sy0 + (640 - sy0) * k / 17; d.ellipse([x - 32, y - 36, x + 32, y + 36], fill=(140, 205, 255), outline=OUTL, width=3)
    S.sticker(img, "papa", 1.3, 760, 1580, arm=165, arm_l=-165, mouth=1.0, brows=1, look=(18, -16)); d = ImageDraw.Draw(img)
    S.drops(d, 760, 640, 0.3, 30, seed=4, spread=1.4)
    S.sticker(img, "kid", 0.85, 200, 1200, arm=165, arm_l=-165, laugh=True, mirror=True); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["SPLASH!"], 520, 30, [190], [(45, 110, 230)])
    B.bubble(d, 1680, 110, "WHALE?!", (232, 52, 52), 1.3)
    return S.thumb_save(img, path)

def thumb_b(path):
    """GIANT wave towering over Papa, Barsy and Froggy (a split second before it hits)."""
    img = B.gradient(W, H, (255, 200, 90), (255, 150, 60)); d = ImageDraw.Draw(img)
    d.rectangle([0, 900, W, H], fill=SAND)
    top = 40
    pts = [(W + 50, 950), (W - 120, top + 160), (1400, top), (1000, top + 40), (760, top + 230), (980, top + 250), (1060, top + 380), (-50, 950)]
    d.polygon(pts, fill=(60, 150, 230), outline=OUTL); d.line(pts, fill=OUTL, width=12)
    for k in range(12): px = 820 + k * 55; py = top + 30 + 26 * math.sin(k); d.ellipse([px - 40, py - 32, px + 40, py + 32], fill=(255, 255, 255), outline=OUTL, width=4)
    S.sticker(img, "papa", 1.25, 1260, 1560, arm=165, arm_l=-165, mouth=1.0, brows=1, look=(-18, -16)); d = ImageDraw.Draw(img)
    S.sticker(img, "kid", 0.95, 560, 1330, arm=165, arm_l=-165, mouth=1.0, mirror=True, look=(10, -16)); d = ImageDraw.Draw(img)
    S.frog_sticker(img, 1760, 1080, 0.7, 10); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["BIG", "WAVE!"], 330, 120, [150, 170], [(255, 255, 255), (255, 215, 60)])
    B.bubble(d, 1640, 560, "OH NO!", (232, 52, 52), 1.3)
    return S.thumb_save(img, path)

def thumb_c(path):
    """(kept 2026-12-09, user: make covers really eye-catching) BIG whale bursting out of the sea, its spout arcs over and pours right onto Papa (in a duck float); Froggy surfs the spout."""
    img = B.gradient(W, H, (120, 210, 255), (200, 240, 255)); d = ImageDraw.Draw(img)
    img = S.burst(W, H, (130, 215, 255), (90, 185, 250), 700, 300).convert("RGB"); d = ImageDraw.Draw(img)
    SEA = 760
    d.rectangle([0, SEA, W, H], fill=(40, 130, 220)); d.line([(0, SEA), (W, SEA)], fill=OUTL, width=8)
    # whale left, facing right
    wx, wy, ws = 560, 760, 2.05
    whale(d, wx, wy, ws, 0.55, None, 0.0, 0.3, mouth=True)
    # spout arc to Papa's head
    px, pfeet, ps = 1470, 1400, 1.45
    phx, phy = px, B.head_y(ps, pfeet) - 250
    sx, sy = wx + 40 * ws, wy - 130 * ws
    apx, apy = (sx + phx) / 2 - 40, 60
    pts = []
    for i in range(46):
        u = i / 45; x = (1 - u) ** 2 * sx + 2 * u * (1 - u) * apx + u * u * phx; y = (1 - u) ** 2 * sy + 2 * u * (1 - u) * apy + u * u * phy; pts.append((x, y))
    for pas in (0, 1):
        for i, (x, y) in enumerate(pts):
            r = 54 + 22 * math.sin(i * 0.9) + 26 * (i / 45)
            if pas == 0: d.ellipse([x - r - 7, y - r - 7, x + r + 7, y + r + 7], fill=OUTL)
            else:
                d.ellipse([x - r, y - r, x + r, y + r], fill=(95, 185, 255)); d.ellipse([x - r * 0.55, y - r * 0.65, x - r * 0.05, y - r * 0.15], fill=(225, 245, 255))
    # Papa soaked in a duck float
    S.sticker(img, "papa", ps, px, pfeet, 16, arm=170, arm_l=-170, mouth=1.0, brows=1, look=(-16, -22)); d = ImageDraw.Draw(img)
    # splash crown on top of his head + drops flying off to the sides
    for k in range(-4, 5):
        x = phx + k * 52; h = 120 - abs(k) * 18
        d.polygon([(x - 34, phy + 10), (x + k * 14, phy + 10 - h), (x + 34, phy + 10)], fill=(110, 195, 255), outline=OUTL)
    d.ellipse([phx - 230, phy - 20, phx + 230, phy + 50], fill=(110, 195, 255), outline=OUTL, width=7)
    rnd = random.Random(5)
    for _ in range(26):
        sg = rnd.choice((-1, 1)); x = phx + sg * rnd.uniform(270, 420); y = phy + rnd.uniform(0, 420); r = rnd.uniform(12, 26)
        d.ellipse([x - r, y - r * 1.3, x + r, y + r * 1.3], fill=(110, 195, 255), outline=OUTL, width=3)
    duck_float(d, px - 30, 1030, 1.9)
    for k in range(9): x = k * 230 - 40; d.chord([x, 960, x + 260, 1120], 180, 360, fill=(70, 160, 235), outline=OUTL, width=7)
    d.rectangle([0, 1040, W, H], fill=(70, 160, 235))
    # Froggy surfing the spout
    fx, fy = pts[18]
    S.frog_sticker(img, fx, fy - 30, 0.75, -14); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["WHALE", "SPLASH!"], 330, 120, [130, 170], [(255, 225, 50), (232, 52, 52)])
    return S.thumb_save(img, path)

def thumbnail(path):
    return thumb_c(path)          # C (whale spout arcs onto Papa in a duck float, Froggy surfs it) replaced A after user feedback

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1), [(round(a, 1), round(c, 1)) for a, b, c in VT])
    K.main(sys.modules[__name__], "down_by_the_bay", (W, H))
