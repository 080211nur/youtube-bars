"""Shoo Fly, Don't Bother Me! — 16:9, ~6.3 min. The "Shoo fly" refrain is a public-domain folk song; melody here is
ORIGINAL and so are all the verses. Picnic in the park: a cheeky little fly keeps landing on things and Papa keeps swatting...
himself: OUCH nose, SQUISH sandwich (ketchup face), hat squashed over his eyes, PAPA'S TURN (the lemonade cup lands on his head),
FROGGY'S TURN (tongue sticks to Papa's ear), BARSY'S TURN (giant fan - the blanket flies onto Papa), SING ALONG ("SHOO FLY!"),
BIG NET (Papa catches... Froggy), SUPER SLOW (Papa and the fly nap together), SUPER FAST (dizzy Papa), SUPER SUPER FAST
(everybody SPLATS into the cake), SURPRISE (the fly brings ALL its friends - they make a heart in the sky).
Subscribe moment after the hello, a BONK reprise mid-video and a subscribe outro."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1920, 1080
FL = 985
BX, KS = 450, 0.62
PX, PS = 960, 0.74
BAX, BAY = 1640, FL - 10                # basket (Froggy sits on it)
FS = 0.5
SANDX, CUPX, CAKEX, ITEMY = 700, 1200, 1400, 1010

A_ = ("E5 C5 E5 G5 E5 C5", "1 1 .5 .5 1 2")
B_ = ("D5 B4 D5 F5 D5 B4", "1 1 .5 .5 1 2")
C_ = ("G5 G5 G5 E5 F5 G5 A5 G5", ".5 .5 1 .5 .5 .5 .5 2")
D_ = ("G5 G5 G5 E5 F5 G5 F5 D5", ".5 .5 1 .5 .5 .5 .5 2")
CONT = ["C5", "D5", "E5", "E5", "F5", "G5", "G5", "A5", "G5", "F5"]
def var(text, end):
    n = len(text.split()); assert n <= 10, text
    return S.mel(text, " ".join(CONT[:n - 1] + [end]), " ".join([".5"] * (n - 1) + [str(6 - 0.5 * (n - 1))]))

def verse(gag, banner, l3, l6, l7, bpm=132, voice="kid", after=4.6):
    return dict(gag=gag, banner=banner, bpm=bpm, voice=voice, after=after,
                l=[S.mel("Shoo fly, don't both ~er me!", *A_), S.mel("Shoo fly, don't both ~er me!", *B_), var(l3, "C5"),
                   S.mel("Buzz buzz buzz goes the lit ~tle fly,", *C_), S.mel("buzz buzz buzz goes the lit ~tle fly,", *D_),
                   var(l6, "D5"), var(l7, "C5")])

V = [
    verse("nose", None, "said Pa ~pa at the pic ~nic!", "it's look ~ing for a place to land,", "and it lands on Pa ~pa's nose!"),
    verse("sandwich", "YUMMY SANDWICH!", "said Pa ~pa with his sand ~wich!", "it smells a yum ~my lunch,", "and it lands on Pa ~pa's bread!"),
    verse("hat", "SUN HAT!", "said Pa ~pa in his sun hat!", "it buzz ~es round his head,", "and it lands up ~on his hat!", after=5.0),
    verse("lemon", "PAPA'S TURN!", "I'm drink ~ing lem ~on ~ade!", "it wants a lit ~tle sip,", "and it lands up ~on my cup!", voice="papa", after=5.0),
    verse("tongue", "FROGGY'S TURN!", "said Frog ~gy with a grin!", "I'll catch it with my tongue!", "SLURP... oh no, it's Pa ~pa's ear!", voice="frog", after=5.0),
    verse("fan", "BARSY'S TURN!", "said Bar ~sy with a fan!", "I'll blow it far a ~way!", "WHOOSH! the blan ~ket's on his head!", after=4.6 + 3.2),
    verse("call", "SING ALONG!", "now ev ~ery ~bod ~y sing!", "now YOU say SHOO FLY too!", "SHOO FLY! SHOO FLY! SHOO!", voice="all", after=4.4),
    verse("net", "BIG NET!", "said Pa ~pa with a net!", "he swings it left and right,", "and he caught... a FROG ~GY?!", after=5.0),
    verse("slow", "SUPER SLOW...", "said Pa ~pa with a yawn...", "a sleep ~y lit ~tle fly,", "they're sleep ~ing in the sun...", bpm=86, after=4.8),
    verse("fast", "SUPER FAST!", "said Pa ~pa, run run run!", "it zooms a ~round and round!", "and Pa ~pa's spin ~ning too!", bpm=184, voice="all", after=4.8),
    verse("ssfast", "SUPER SUPER FAST!", "said ev ~ery ~bod ~y, GO!", "we chase it all a ~round!", "and SPLAT! right in the cake!", bpm=220, voice="all", after=5.0),
    verse("twist", "SURPRISE!", "said Pa ~pa, now it's gone!", "but wait, what's that big sound?", "it brought ALL its friends!", voice="all", after=6.4),
]
HOOK, MEET = 5.0, 6.5
SUB0 = HOOK + MEET + 0.2
LINES, VT, T_END = S.timeline(V, SUB0 + S.SUB_LEN + 0.3)
OUTRO = T_END + 0.3; TOTAL = OUTRO + 17.0
BONK_VI = 5
BONK0 = VT[BONK_VI][2] - 3.1
BCOL = [B.RAINBOW[(i * 2 + 2) % 6] for i in range(len(V))]
CH = [["C", "G"], ["G", "C"], ["F", "C"], ["C", "F"], ["C", "G"], ["F", "G"], ["G", "C"]]

def vinfo(vi):
    ls = S.vlines(LINES, vi); return ls, ls[6]["t0"], ls[6]["starts"][-1]     # lines, landing start, gag time

# ---------------- audio ----------------
def papa_ho(n=3):
    return np.concatenate([np.concatenate([K.word([(0, "o"), (1, "o")], [(0, 230), (1, 200)], 0.2, 0.5, 9 + k), np.zeros(int(0.08 * K.SR))]) for k in range(n)])
def whoa(): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, 3)
def ouch(): return K.word([(0, "a"), (0.6, "u"), (1, "u")], [(0, 330), (0.5, 260), (1, 200)], 0.45, 0.65, 12)
def bzz(dur=1.0, amp=0.12):
    tt = np.arange(int(dur * K.SR)) / K.SR; f = 380 + 60 * np.sin(tt * 23) + 30 * np.sin(tt * 7)
    w = 2 * ((np.cumsum(f) / K.SR) % 1) - 1
    return amp * w * np.minimum(1, tt / 0.05) * np.minimum(1, (dur - tt) / 0.1) * (0.7 + 0.3 * np.sin(tt * 9))

def gag_sfx(mix, g, G):
    if g == "nose": mix.add(G + 0.3, S.whoosh(0.3, 0.4)); mix.thud(G + 0.5, 0.6); mix.add(G + 0.6, ouch(), 0.9, mouth="papa"); mix.add(G + 2.2, papa_ho(2), 0.7, mouth="papa")
    if g == "sandwich": mix.add(G + 0.3, S.whoosh(0.3, 0.4)); mix.add(G + 0.55, S.splat(0.7)); mix.add(G + 0.75, S.whistle_slide(500, 1000, 0.3)); mix.add(G + 1.0, whoa(), 0.9, mouth="papa")
    if g == "hat":
        mix.thud(G + 0.4, 0.5); mix.add(G + 0.6, whoa(), 0.8, mouth="papa")
        for k in range(3): mix.tone(G + 0.9 + k * 0.3, [400, 350, 300][k], 0.15, 0.1, "toy")
        mix.thud(G + 1.8, 0.6); mix.add(G + 1.9, S.whistle_slide(1300, 1500, 0.4, 0.1))
    if g == "lemon":
        mix.add(G + 0.3, S.whoosh(0.4, 0.4)); mix.add(G + 0.45, S.whistle_slide(400, 1400, 0.5)); mix.pop(G + 1.1, 0.6); mix.add(G + 1.15, S.splash(0.8, 0.6))
        mix.add(G + 1.4, whoa(), 0.9, mouth="papa")
    if g == "tongue": mix.add(G, S.whistle_slide(700, 1500, 0.25)); mix.pop(G + 0.3, 0.6); mix.add(G + 0.6, whoa(), 0.9, mouth="papa"); mix.add(G + 2.0, S.whistle_slide(1500, 600, 0.3)); mix.boing(G + 2.3, 0.3)
    if g == "fan": mix.add(G, S.whoosh(1.6, 0.6)); mix.add(G + 0.6, S.whoosh(0.8, 0.4, False)); mix.thud(G + 0.9, 0.4); mix.add(G + 1.2, K.word([(0, "u"), (1, "o")], [(0, 220), (1, 260)], 0.5, 0.5, 5), 0.8, mouth="papa")
    if g == "call": mix.add(G + 0.2, S.whoosh(0.8, 0.6)); mix.chime(G + 0.4, (1046.5, 1318.5, 1568.0, 2093.0), 0.1); mix.add(G + 0.5, B.word_yay(), 1.0, mouth="kid")
    if g == "net": mix.add(G, S.whoosh(0.5, 0.5)); mix.thud(G + 0.4, 0.4); mix.add(G + 0.9, B.word_hey(), 0.9, mouth="frog"); mix.add(G + 1.4, whoa(), 0.8, mouth="papa")
    if g == "slow": mix.add(G + 0.4, S.snore(1.8, 80, 0.5, 2)); mix.add(G + 2.4, S.snore(1.4, 120, 0.25, 3))
    if g == "fast": mix.add(G, S.whoosh(1.3, 0.5)); mix.add(G + 1.4, S.whistle_slide(1500, 900, 1.0, 0.12)); mix.add(G + 1.8, papa_ho(2), 0.7, mouth="papa")
    if g == "ssfast": mix.add(G, S.whoosh(0.6, 0.6)); mix.add(G + 0.6, S.splat(0.9)); mix.add(G + 0.65, S.splat(0.6)); mix.thud(G + 0.6, 0.6); mix.add(G + 1.0, whoa(), 0.9, mouth="papa")
    if g == "twist":
        mix.add(G - 0.3, bzz(3.0, 0.22)); mix.add(G + 0.4, K.word([(0, "a"), (1, "a")], [(0, 300), (1, 420)], 0.9, 0.6, 7), 1.0, mouth="papa")
        mix.add(G + 2.0, S.whistle_slide(600, 1600, 0.6)); mix.chime(G + 2.3, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.12)
        mix.add(G + 2.9, papa_ho(3), 0.9, mouth="papa"); mix.add(G + 3.3, B.word_yay(), 1.0, mouth="kid")

def build_audio(path):
    mix = B.Mixer(TOTAL)
    K.groove(mix, 0.0, 1.0, 0.5, ["C"], gain=0.6); mix.add(0.0, bzz(1.0)); gag_sfx(mix, "lemon", 0.8); mix.add(3.3, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    K.groove(mix, 4.0, SUB0, 0.5, ["C", "G"], gain=0.7); mix.add(HOOK + 0.6, B.word_hey(), 0.9, mouth="kid"); mix.add(HOOK + 2.6, papa_ho(3), 0.7, mouth="papa")
    K.groove(mix, SUB0, SUB0 + S.SUB_LEN, 0.5, ["F", "G"], "bouncy", 0.55); S.sub_sfx(mix, SUB0)
    for vi, VV in enumerate(V):
        v0, v1, v2 = VT[vi]; beat = 60 / VV["bpm"]; ls, LAND, G = vinfo(vi)
        if VV["banner"]: S.banner_sfx(mix, v0, beat)
        style = "soft" if VV["bpm"] < 100 else "bouncy"
        for L in ls: K.groove(mix, L["t0"], L["t1"], beat, CH[L["li"]], style, 0.8)
        for L in ls[3:5]: mix.add(L["t0"], bzz(min(1.2, L["t1"] - L["t0"]), 0.08))
        S.sing_verse(mix, dict(voice=VV["voice"]), ls, seed=vi * 43)
        gag_sfx(mix, VV["gag"], G)
        if VV["gag"] not in ("slow", "twist"): mix.add(v1 + 1.5, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
        K.groove(mix, v1, v2 - (3.1 if vi == BONK_VI else 0), beat, ["C", "G"], style, 0.5)
    S.sub_bonk_sfx(mix, BONK0)
    K.groove(mix, OUTRO, TOTAL, 0.5, ["C", "F", "G", "C"])
    mix.add(OUTRO + 0.3, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); mix.add(OUTRO + 0.6, papa_ho(3), 0.8, mouth="papa")
    S.sub_outro_sfx(mix, OUTRO + 3.0)
    return mix.save(path)

MOUTH = {}

# ---------------- drawing ----------------
def make_bg():
    img = B.gradient(W, H, (110, 195, 255), (205, 238, 255)); d = ImageDraw.Draw(img)
    K.cloud(d, 380, 140, 0.9); K.cloud(d, 1500, 120, 0.8)
    for (x, s) in ((150, 1.0), (1820, 1.1)):
        d.rectangle([x - 35 * s, 420, x + 35 * s, 780], fill=(150, 100, 60), outline=OUTL, width=6)
        for (cx, cy, r) in ((0, -60, 150), (-110, 0, 110), (110, 0, 110)):
            d.ellipse([x + cx * s - r * s, 360 + cy * s - r * s, x + cx * s + r * s, 360 + cy * s + r * s], fill=(90, 170, 75), outline=OUTL, width=6)
        for (cx, cy, r) in ((0, -60, 150), (-110, 0, 110), (110, 0, 110)):
            d.ellipse([x + cx * s - r * s + 7, 360 + cy * s - r * s + 7, x + cx * s + r * s - 7, 360 + cy * s + r * s - 7], fill=(90, 170, 75))
    d.polygon([(0, 700), (500, 620), (1100, 660), (1500, 600), (W, 680), (W, 800), (0, 800)], fill=(150, 215, 110))
    d.rectangle([0, 760, W, H], fill=(120, 200, 95)); K.grass(d, W, 760, 0.0)
    K.flowers(d, W, 790, 860, seed=9, n=22)
    return img
BG = make_bg()

def blanket(d, lift=0.0):
    if lift >= 1: return
    pts = [(560, 940), (1560, 940), (1640, 1075), (480, 1075)]
    d.polygon(pts, fill=(232, 70, 70), outline=OUTL)
    for k in range(9):
        x0 = 560 + k * 111; d.line([(x0, 940), (480 + k * 129, 1075)], fill=(255, 255, 255), width=10)
    for y in (975, 1015, 1055):
        f = (y - 940) / 135; d.line([(560 - 80 * f, y), (1560 + 80 * f, y)], fill=(255, 255, 255), width=10)
    d.line(pts + pts[:1], fill=OUTL, width=6)

def basket(d):
    d.rounded_rectangle([BAX - 110, BAY - 120, BAX + 110, BAY], 16, fill=(205, 150, 80), outline=OUTL, width=6)
    for k in range(4): d.line([(BAX - 100, BAY - 100 + k * 26), (BAX + 100, BAY - 100 + k * 26)], fill=(170, 115, 55), width=5)
    d.arc([BAX - 90, BAY - 220, BAX + 90, BAY - 40], 180, 360, fill=OUTL, width=10)

def sandwich(d, x, y, squish=0.0):
    d.ellipse([x - 90, y - 18, x + 90, y + 18], fill=(255, 255, 255), outline=OUTL, width=5)
    h = 1 - 0.6 * squish
    d.rounded_rectangle([x - 70, y - 40 * h - 10, x + 70, y - 10], 10, fill=(240, 200, 130), outline=OUTL, width=4)
    d.rectangle([x - 72, y - 40 * h - 4, x + 72, y - 40 * h + 6], fill=(110, 200, 80))
    d.rounded_rectangle([x - 70, y - 80 * h - 10, x + 70, y - 40 * h - 4], 14, fill=(245, 210, 140), outline=OUTL, width=4)
    if squish > 0:
        for k in range(5): d.ellipse([x - 90 + k * 40, y - 30, x - 70 + k * 40, y - 10], fill=(225, 40, 40))

def cup(d, x, y, rot=0.0, s=1.0):
    a = math.radians(rot); c, s_ = math.cos(a), math.sin(a)
    def R(px, py): return (x + (px * c - py * s_) * s, y + (px * s_ + py * c) * s)
    body = [R(-40, -110), R(40, -110), R(30, 0), R(-30, 0)]
    d.polygon(body, fill=(255, 240, 120), outline=OUTL); d.line(body + body[:1], fill=OUTL, width=5)
    d.line([R(-36, -80), R(36, -80)], fill=(255, 255, 255), width=6)
    d.line([R(10, -110), R(30, -160)], fill=(232, 52, 52), width=8)
    d.ellipse([R(30, -60)[0] - 14 * s, R(30, -60)[1] - 14 * s, R(30, -60)[0] + 14 * s, R(30, -60)[1] + 14 * s], fill=(250, 230, 80), outline=OUTL, width=3)

def cake(d, x, y, squash=0.0):
    hh = 1 - 0.55 * squash
    d.rectangle([x - 110, y - 100 * hh, x + 110, y], fill=(255, 190, 215), outline=OUTL, width=6)
    d.rectangle([x - 110, y - 120 * hh, x + 110, y - 95 * hh], fill=(255, 250, 250), outline=OUTL, width=4)
    if squash < 0.5:
        for k in range(3): d.ellipse([x - 70 + k * 60, y - 150 * hh, x - 46 + k * 60, y - 126 * hh], fill=(225, 30, 60), outline=OUTL, width=3)
    else:
        for k in range(6): d.ellipse([x - 160 + k * 60, y - 60, x - 110 + k * 60, y - 20], fill=(255, 210, 230), outline=OUTL, width=3)

def straw_hat(d, x, y, s=1.0, squash=0.0, off=None):
    if off is not None: x, y = off
    yy = y + 120 * squash * s
    d.ellipse([x - 190 * s, yy - 30 * s, x + 190 * s, yy + 30 * s], fill=(245, 205, 110), outline=OUTL, width=5)
    d.chord([x - 110 * s, yy - 140 * s * (1 - 0.6 * squash), x + 110 * s, yy + 60 * s], 180, 360, fill=(245, 205, 110), outline=OUTL, width=5)
    d.rectangle([x - 108 * s, yy - 35 * s, x + 108 * s, yy - 12 * s], fill=(232, 52, 52))

def fly(d, x, y, t, s=1.0, sleep=False):
    wy = 0 if sleep else 7 * math.sin(t * 70)
    d.ellipse([x - 26 * s, y - 34 * s - wy, x - 2 * s, y - 6 * s], fill=(215, 240, 255), outline=OUTL, width=3)
    d.ellipse([x + 2 * s, y - 34 * s - wy, x + 26 * s, y - 6 * s], fill=(215, 240, 255), outline=OUTL, width=3)
    d.ellipse([x - 20 * s, y - 16 * s, x + 20 * s, y + 16 * s], fill=(60, 70, 90), outline=OUTL, width=3)
    for ex in (-8, 8):
        d.ellipse([x + (ex - 7) * s, y - 10 * s, x + (ex + 7) * s, y + 4 * s], fill=(255, 255, 255))
        if not sleep: d.ellipse([x + (ex - 3) * s, y - 6 * s, x + (ex + 3) * s, y], fill=OUTL)
        else: d.line([(x + (ex - 5) * s, y - 3 * s), (x + (ex + 5) * s, y - 3 * s)], fill=OUTL, width=2)
    d.arc([x - 7 * s, y, x + 7 * s, y + 10 * s], 10, 170, fill=(255, 160, 180), width=max(2, int(3 * s)))

def paw(d, x, y, s=1.0):
    d.ellipse([x - 40 * s, y - 34 * s, x + 40 * s, y + 34 * s], fill=(250, 250, 252), outline=OUTL, width=5)
    for j in range(3): d.ellipse([x - 28 * s + j * 19 * s, y - 5 * s, x - 14 * s + j * 19 * s, y + 10 * s], fill=(255, 170, 190))

def blobs(d, x, y, col, n=6, seed=3, s=1.0):
    rnd = random.Random(seed)
    for k in range(n):
        bx, by, r = x + rnd.uniform(-80, 80) * s, y + rnd.uniform(-60, 60) * s, rnd.uniform(18, 34) * s
        d.ellipse([bx - r, by - r, bx + r, by + r], fill=col)

def net(d, x, y, ang):
    a = math.radians(ang); ex, ey = x + 330 * math.cos(a), y + 330 * math.sin(a)
    d.line([(x, y), (ex, ey)], fill=(170, 120, 70), width=14)
    d.ellipse([ex - 80, ey - 80, ex + 80, ey + 80], outline=OUTL, width=8)
    for k in range(-2, 3): d.line([(ex + k * 30, ey - 75 + abs(k) * 8), (ex + k * 30, ey + 75 - abs(k) * 8)], fill=(200, 200, 210), width=3)
    return ex, ey

def heart_pts(n):
    pts = []
    for k in range(n):
        a = 2 * math.pi * k / n; x = 16 * math.sin(a) ** 3; y = -(13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))
        pts.append((W / 2 + x * 17, 330 + y * 17))
    return pts
HEART = heart_pts(40)

def fly_free(t):
    return (PX + 260 * math.cos(t * 1.7) + 90 * math.sin(t * 3.1), 430 + 110 * math.sin(t * 2.3))

def frame(t):
    km = B.mouth_at(MOUTH.get("kid"), t); pm = B.mouth_at(MOUTH.get("papa"), t)
    if t < HOOK: sub = "hook"; vi = 3
    elif t < SUB0 + S.SUB_LEN + 0.3: sub = "meet"; vi = 0
    elif t >= OUTRO: sub = "outro"; vi = len(V) - 1
    else: sub = "verse"; vi = S.verse_near(VT, t)
    VV = V[vi]; g = VV["gag"]; v0, v1, v2 = VT[vi]; ls, LAND, G = vinfo(vi)
    if sub == "hook": g = "lemon"; LAND, G = 0.0, 0.8
    if sub in ("meet", "outro"): g = None
    u = t - G if g else -99
    settle = sub == "verse" and t > v2 - 0.6
    if settle: g = None; u = -99
    L = K.line_at(ls, t) if sub == "verse" else None
    img = BG.copy(); d = ImageDraw.Draw(img)
    hy0 = B.head_y(PS, FL)
    # ---------- state ----------
    P = dict(x=PX, dy=0.0, tilt=0.0, arm=40 + 20 * math.sin(t * 2), arm_l=-40, mirror=False, mouth=pm, brows=0, laugh=False, eyes="normal", blink=False, look=(-12, -6), hide=False, lie=False)
    Kd = dict(x=BX, dy=0.0, tilt=0.0, arm=60, arm_l=-30, laugh=False, mouth=km, look=(12, -6))
    F = [BAX, BAY - 110, 0.0]; Fhide = False
    hat = dict(squash=0.0, off=None, hide=False)
    face = None; text = None; Ex = {}
    fxy = fly_free(t); fsleep = False; fhide = False
    sq = 0.0; cupst = None; cakesq = 0.0; blanket_lift = 0.0
    # watching the fly during the buzz lines
    if L is not None and L["li"] in (3, 4): P["look"] = (int(14 * math.cos(t * 1.7)), int(-10 + 6 * math.sin(t * 2.3)))
    cheer = (sub == "verse" and v1 < t and u > 2.5) or sub == "outro"
    tgt = None
    if g == "nose": tgt = (PX + 4, hy0 + 70)
    if g == "sandwich": tgt = (SANDX, ITEMY - 100)
    if g == "hat": tgt = (PX + 10, hy0 - 240)
    if g == "lemon": tgt = (CUPX + 10, ITEMY - 130)
    if g == "tongue": tgt = (PX + 170, hy0 - 120)
    if g in ("nose", "sandwich", "hat", "lemon", "tongue") and t >= LAND:
        k = ease(clamp((t - LAND) / max(0.3, G - LAND)))
        f0 = fly_free(LAND); fxy = (f0[0] + (tgt[0] - f0[0]) * k, f0[1] + (tgt[1] - f0[1]) * k - 60 * math.sin(math.pi * k))
    if u >= 0 and g:
        if g == "nose":
            if u > 0.25: fxy = (tgt[0] + 400 * (u - 0.25), tgt[1] - 300 * (u - 0.25) + 30 * math.sin(u * 20))
            if 0.25 < u < 1.6: Ex["paw"] = (PX - 4, hy0 + 74); P["arm"] = 150
            if u > 0.5: P.update(brows=1 if u < 2.2 else 0, mouth=max(pm, 0.9 if u < 2.2 else 0), laugh=u >= 2.2); Ex["stars"] = u < 2.2; text = ("OUCH!", (232, 52, 52), 0.5)
        if g == "sandwich":
            if u > 0.3: fxy = (tgt[0] + 500 * (u - 0.3), tgt[1] - 300 * (u - 0.3) + 30 * math.sin(u * 20))
            if 0.2 < u < 0.9: Ex["paw"] = (SANDX, ITEMY - 120 + 60 * clamp((u - 0.2) / 0.3)); P["arm"] = 0
            if u > 0.5: sq = 1.0
            if 0.55 < u < 1.0: kq = (u - 0.55) / 0.45; Ex["ketchup"] = (SANDX + (PX - SANDX) * kq, ITEMY - 100 + (hy0 + 60 - ITEMY + 100) * kq - 200 * math.sin(math.pi * kq))
            if u >= 1.0: face = ((225, 40, 40), 5); P.update(brows=1 if u < 2.4 else 0, mouth=max(pm, 0.8 if u < 2.4 else 0), laugh=u >= 2.4); text = ("SQUISH!", (232, 52, 52), 0.6)
        if g == "hat":
            if u > 0.3: fxy = (tgt[0] - 400 * (u - 0.3), tgt[1] - 200 * (u - 0.3) + 30 * math.sin(u * 20))
            if u > 0.35: hat["squash"] = 1.0; P["arm"] = 150 if u < 0.8 else 90; P["arm_l"] = -90
            if 0.8 < u < 2.6: P["x"] = PX + 90 * math.sin((u - 0.8) * 3.5); P["tilt"] = 6 * math.sin((u - 0.8) * 7)
            if 1.8 < u < 3.0: Ex["stars"] = True
            if u > 0.5: text = ("OOPS!", (255, 140, 40), 0.5)
            if u > 3.0: hat["squash"] = 1 - clamp((u - 3.0) / 0.3); P["laugh"] = True
        if g == "lemon":
            if u > 0.3: fxy = (tgt[0] + 300 * (u - 0.3), tgt[1] - 400 * (u - 0.3) + 30 * math.sin(u * 20))
            if 0.2 < u < 0.5: Ex["paw"] = (CUPX - 40, ITEMY - 120); P["arm"] = 0
            if u > 0.45:
                kq = clamp((u - 0.45) / 0.65)
                if kq < 1: cupst = (CUPX + (PX - CUPX) * kq, ITEMY + (hy0 - 375 - ITEMY) * kq - 320 * math.sin(math.pi * kq), 180 * kq, 1.0)
                else: cupst = (PX, hy0 - 375, 180, 1.8); hat["hide"] = True; Ex["wet"] = True
            if u > 1.1: P.update(brows=1 if u < 2.6 else 0, mouth=max(pm, 0.8 if u < 2.6 else 0), laugh=u >= 2.6); text = ("SPLASH!", (45, 110, 230), 1.1)
        if g == "tongue":
            if u < 2.3:
                tk = clamp(u / 0.2) * (1 - clamp((u - 2.0) / 0.25)); Ex["tongue"] = tk
            if u > 0.15: fxy = (tgt[0] + 200 * (u - 0.15), tgt[1] - 300 * (u - 0.15) + 30 * math.sin(u * 20))
            if u > 0.3: P.update(brows=1 if u < 2.4 else 0, mouth=max(pm, 0.8 if u < 2.4 else 0), laugh=u >= 2.4, look=(20, -4)); text = ("OOPS!", (70, 160, 60), 0.4)
            if u > 2.3: Ex["wet_ear"] = True
        if g == "fan":
            if u > 0: fxy = (fxy[0] + 1500 * u, fxy[1] - 200 * u)
            Ex["wind"] = u
            if u > 0.3:
                kb = clamp((u - 0.3) / 0.6); blanket_lift = 1.0
                Ex["cloth"] = (900 + (PX - 900) * kb, ITEMY - 20 + (hy0 - 60 - ITEMY + 20) * kb - 200 * math.sin(math.pi * kb), kb)
                hat["off"] = (PX + 900 * clamp((u - 0.1) / 1.0), hy0 - 240 - 300 * clamp((u - 0.1) / 1.0)); hat["hide"] = u > 1.2
            if u > 1.0: text = ("WHOOSH!", (45, 110, 230), 0.4); P["arm"], P["arm_l"] = 150, -150
            if u > 2.4: P["laugh"] = True
        if g == "call":
            fxy = (fxy[0] + 1800 * u, fxy[1] - 400 * u); P.update(arm=160, arm_l=-160, laugh=True); Ex["confetti"] = u; text = ("SHOO FLY!", (232, 52, 52), 0.1)
        if g == "net":
            Ex["net"] = -40 + 110 * ease(clamp(u / 0.4)) if u < 3.6 else 70
            if u > 0.4: Fhide = True; Ex["frog_net"] = True; text = ("A FROGGY?!", (70, 160, 60), 0.7)
            if u > 0.5: fxy = (PX + 4, hy0 + 70); P.update(look=(0, 10), mouth=max(pm, 0.6) if u < 2.2 else pm, laugh=u > 2.2)
        if g == "slow":
            kl = clamp(u / 0.6); P["lie"] = kl >= 1; P["blink"] = True; Ex["zzz"] = u > 0.6
            if kl < 1: P["tilt"] = -60 * kl; P["dy"] = -60 * kl
            fxy = (PX + 205, FL - 205) if kl >= 1 else fxy; fsleep = kl >= 1
            if u > 1.0: text = ("Shhh...", (150, 80, 200), 1.0)
        if g == "fast":
            fxy = (PX + 330 * math.sin(t * 9), 450 + 150 * math.sin(t * 18))
            if u < 1.5: P.update(mirror=int(u * 16) % 2 == 1, arm=150, arm_l=-150, tilt=6 * math.sin(u * 40))
            else: P.update(tilt=12 * math.sin(u * 5), arm=150, arm_l=-150, eyes="half" if u < 2.6 else "normal", laugh=u >= 2.6); Ex["stars"] = u < 3.2; text = ("DIZZY!", (150, 80, 200), 1.5)
        if g == "ssfast":
            kc = ease(clamp(u / 0.6))
            P["x"] = PX + (CAKEX - 140 - PX) * kc; P["dy"] = 160 * math.sin(math.pi * kc); Kd["x"] = BX + (CAKEX - 420 - BX) * kc; Kd["dy"] = 120 * math.sin(math.pi * kc)
            F = [BAX + (CAKEX - BAX) * kc, BAY - 110 + (ITEMY - 150 - BAY + 110) * kc - 250 * math.sin(math.pi * kc), 0.0]
            if u > 0.6:
                cakesq = 1.0; face = ((255, 200, 225), 6); Ex["kid_face"] = True; Ex["frog_cream"] = True
                P.update(brows=1 if u < 2.0 else 0, mouth=max(pm, 0.8 if u < 2.0 else 0), laugh=u >= 2.0, arm=150, arm_l=-150); Kd.update(laugh=u > 1.2, arm=150, arm_l=-150)
                text = ("SPLAT!", (232, 52, 52), 0.6)
            fxy = (CAKEX + 300 + 200 * math.sin(t * 3), 380 + 60 * math.sin(t * 5))
        if g == "twist":
            Ex["swarm"] = u
            if 0.3 < u < 2.6: k2 = clamp((u - 0.3) / 0.9); P["x"] = PX - 1400 * ease(k2); P["mirror"] = True; P.update(arm=170, arm_l=-170, mouth=max(pm, 0.9), brows=1)
            if u >= 2.6: k2 = ease(clamp((u - 2.6) / 0.8)); P["x"] = PX - 1400 + 1400 * k2; P.update(laugh=u > 3.4)
            if u > 2.0: text = ("THE FLIES SAY HI!", (232, 52, 52), 2.0)
            fhide = True
    if cheer: Kd.update(laugh=True, arm=150, arm_l=-150, dy=abs(math.sin(t * 7)) * 30)
    if sub == "outro": P.update(laugh=True, arm=150, arm_l=-150); fxy = (W / 2 + 260 * math.cos(t * 2), 420 + 60 * math.sin(t * 4))
    if g == "slow" and u >= 0: Kd.update(arm=90, arm_l=-30)
    if g == "call" and L is not None: P.update(arm=150, arm_l=-60)
    # ---------- draw ----------
    if g == "fan" and u >= 0:
        for k in range(8):
            y = 300 + k * 80; x0 = BX + 150 + ((u * 1600 + k * 230) % 1500); d.line([(x0, y), (x0 + 160, y)], fill=(255, 255, 255), width=10)
    blanket(d, blanket_lift)
    basket(d)
    # Papa
    pkw = dict(mouth=P["mouth"], brows=P["brows"], eyes=P["eyes"], blink=P["blink"], look=P["look"], laugh=P["laugh"] and pm < 0.2)
    if P["lie"]:
        S.lie(img, "papa", PS, PX + 200, FL - 120, mirror=True, **pkw); d = ImageDraw.Draw(img); hx, hy = PX + 200, FL - 120
    else:
        B.put(img, "papa", PS, P["x"], FL - P["dy"], arm=P["arm"], arm_l=P["arm_l"], tilt=P["tilt"], mirror=P["mirror"], **pkw); d = ImageDraw.Draw(img)
        hx, hy = P["x"], B.head_y(PS, FL - P["dy"])
        if not hat["hide"] and hat["off"] is None: straw_hat(d, hx + 5, hy - 165, 1.0, hat["squash"])
    if hat["off"] is not None and not hat["hide"]: straw_hat(d, 0, 0, 1.0, 0, hat["off"])
    if face: blobs(d, hx + 10, hy + 40, face[0], 7, face[1], 1.0)
    if Ex.get("stars"):
        for j in range(5): aa = t * 6 + j * 1.26; B.star(d, hx + 150 * math.cos(aa), hy - 220 + 26 * math.sin(aa), 18, (255, 220, 60))
    if Ex.get("zzz"): S.zzz(d, hx + 60, hy - 200, t)
    if Ex.get("wet"): S.wet(d, hx, hy - 150, t, col=None) if False else S.wet(d, hx, hy - 150, t)
    if Ex.get("wet_ear"): S.wet(d, hx + 150, hy - 120, t, 3)
    if Ex.get("paw"): paw(d, *Ex["paw"], 0.95)
    if Ex.get("ketchup"): d.ellipse([Ex["ketchup"][0] - 26, Ex["ketchup"][1] - 26, Ex["ketchup"][0] + 26, Ex["ketchup"][1] + 26], fill=(225, 40, 40), outline=OUTL, width=4)
    if Ex.get("cloth"):
        cx, cy, kb = Ex["cloth"]; w = 120 + 120 * kb
        pts = [(cx - w, cy - 80), (cx + w, cy - 100), (cx + w * 0.9, cy + 120), (cx - w * 0.9, cy + 110)]
        d.polygon(pts, fill=(232, 70, 70), outline=OUTL)
        for k in range(1, 4): d.line([(cx - w + k * w / 2, cy - 90), (cx - w * 0.9 + k * w * 0.45, cy + 115)], fill=(255, 255, 255), width=8)
        d.line(pts + pts[:1], fill=OUTL, width=6)
    if cupst: cup(d, cupst[0], cupst[1], cupst[2], cupst[3])
    elif not (g == "lemon" and u > 0.45): cup(d, CUPX, ITEMY)
    if not (g == "fan" and u > 0.3): sandwich(d, SANDX, ITEMY, sq)
    cake(d, CAKEX, ITEMY, cakesq)
    # net
    if Ex.get("net") is not None:
        ex, ey = net(d, hx + 160, hy + 160, Ex["net"])
        if Ex.get("frog_net"): K.frog(img, ex, ey + 60, 0.42, 10 * math.sin(t * 6)); d = ImageDraw.Draw(img)
    # Barsy
    B.put(img, "kid", KS, Kd["x"], FL - Kd["dy"], mirror=True, arm=Kd["arm"], arm_l=Kd["arm_l"], tilt=Kd["tilt"], mouth=Kd["mouth"], laugh=Kd["laugh"] and km < 0.2, look=Kd["look"]); d = ImageDraw.Draw(img)
    if Ex.get("kid_face"): blobs(d, Kd["x"], B.head_y(KS, FL - Kd["dy"]) + 40, (255, 200, 225), 5, 4, 0.85)
    if g == "fan" and u > -2.0 and sub == "verse":
        fx_, fy_ = Kd["x"] + 170, B.head_y(KS, FL) + 60
        for k in range(4):
            a = t * 30 + k * math.pi / 2
            d.polygon([(fx_, fy_), (fx_ + 110 * math.cos(a - 0.3), fy_ + 110 * math.sin(a - 0.3)), (fx_ + 110 * math.cos(a + 0.3), fy_ + 110 * math.sin(a + 0.3))], fill=B.RAINBOW[k], outline=OUTL)
        d.ellipse([fx_ - 18, fy_ - 18, fx_ + 18, fy_ + 18], fill=(255, 255, 255), outline=OUTL, width=4)
    # Froggy
    if not Fhide:
        K.frog(img, F[0], F[1] - (abs(math.sin(t * 6)) * 30 if cheer else 0), FS, F[2]); d = ImageDraw.Draw(img)
        if Ex.get("frog_cream"): blobs(d, F[0], F[1] - 60, (255, 200, 225), 3, 6, 0.6)
    if Ex.get("tongue"):
        tk = Ex["tongue"]; tx0, ty0 = F[0] - 30, F[1] - 50; tx1, ty1 = PX + 165, hy0 - 110
        x_, y_ = tx0 + (tx1 - tx0) * tk, ty0 + (ty1 - ty0) * tk
        d.line([(tx0, ty0), (x_, y_)], fill=(255, 110, 140), width=16); d.ellipse([x_ - 18, y_ - 18, x_ + 18, y_ + 18], fill=(255, 110, 140))
    # the fly
    if not fhide and -100 < fxy[0] < W + 100:
        fly(d, fxy[0], fxy[1], t, 1.6, fsleep)
        if fsleep: S.zzz(d, fxy[0] + 30, fxy[1] - 50, t + 0.7, 0.5)
    # swarm
    if Ex.get("swarm") is not None:
        su = Ex["swarm"]; rnd = random.Random(11)
        for k, (hxp, hyp) in enumerate(HEART):
            sx0, sy0 = W + 100 + rnd.uniform(0, 600), rnd.uniform(150, 900)
            if su < 2.0:
                kk = clamp(su / 1.4); x = sx0 + (P["x"] + rnd.uniform(-250, 250) - sx0) * kk; y = sy0 + (hy0 + rnd.uniform(-200, 200) - sy0) * kk
                x += 40 * math.sin(t * 9 + k); y += 30 * math.cos(t * 11 + k)
            else:
                kk = ease(clamp((su - 2.0) / 0.8)); x0, y0 = P["x"] - 1400 * 0 + rnd.uniform(-250, 250), hy0 + rnd.uniform(-200, 200)
                x = x0 + (hxp - x0) * kk + 6 * math.sin(t * 9 + k); y = y0 + (hyp - y0) * kk + 6 * math.cos(t * 11 + k)
            fly(d, x, y, t + k, 0.9)
    if Ex.get("confetti") is not None: K.confetti(d, W / 2, 300, Ex["confetti"], 60, seed=4, spread=2.0)
    if g == "twist" and u > 2.6: K.confetti(d, W / 2, 330, u - 2.6, 60, seed=7, spread=2.0)
    # texts
    if text and u >= text[2] and not (BONK0 - 0.2 <= t < BONK0 + 3.0):
        B.big_text(d, (W / 2, 330 if g != "twist" else 105), text[0], 130 if g != "twist" else 110, text[1], pop(u - text[2], 0.2))
    if sub == "verse" and VV["gag"] == "call" and L is not None and L["li"] >= 5:
        B.big_text(d, (W / 2, 250), "Say: SHOO FLY!", 110, (232, 52, 52), 1 + 0.05 * math.sin(t * 8))
    if sub == "hook":
        B.rainbow_text(d, W / 2, 110, "SHOO FLY!", 130, max(0.92, pop(t, 0.3)))
    elif sub == "meet":
        tl = t - HOOK
        if t < SUB0 - 0.1: B.rainbow_text(d, W / 2, 110, "Shoo Fly, Don't Bother Me!", 110, pop(tl - 0.2, 0.4))
        if 0.5 < tl < 6.2: B.bubble(d, 520, 380, "Picnic time!", (45, 110, 230), pop(tl - 0.6, 0.3) * 0.85)
    elif sub == "verse" and t < v0: S.banner(d, W, VV["banner"], t - (v0 - 3.0), BCOL[vi], y=250)
    if L is not None: K.karaoke(d, L, t, W, 1030, size=60)
    if sub == "verse": S.dots(d, len(V), vi)
    if sub == "meet" and t >= SUB0: img = S.sub_moment(img, t - SUB0)
    if sub == "verse" and BONK0 <= t < BONK0 + 3.0: img = S.sub_bonk(img, t - BONK0, PX + 10, B.head_y(PS, FL) - 250)
    if sub == "outro": d = ImageDraw.Draw(img); S.sub_outro(img, d, W, H, t - OUTRO - 3.0) if t - OUTRO > 3.0 else B.rainbow_text(d, W / 2, 200, "Bye bye, little fly!", 110, pop(t - OUTRO, 0.35))
    return B.cinematic(img, vignette=0.08)

# ---------------- thumbnails ----------------
def thumb_a(path):
    """Papa with the lemonade cup upside-down on his head, dripping; the cheeky fly huge in front; arrow to the fly."""
    img = S.burst(W, H, (255, 220, 60), (255, 170, 40), 1150, 500).convert("RGB"); d = ImageDraw.Draw(img)
    s = 1.25; feet = 1500; hx, hy = 1250, B.head_y(s, feet)
    S.sticker(img, "papa", s, hx, feet, arm=160, arm_l=-160, mouth=1.0, brows=1, look=(-18, -10)); d = ImageDraw.Draw(img)
    cup(d, hx, hy - 500, 180, 2.4)
    rnd = random.Random(3)
    for k in range(9): x = hx + rnd.uniform(-220, 220); y = hy - 220 + rnd.uniform(0, 300); d.ellipse([x - 16, y - 24, x + 16, y + 16], fill=(250, 230, 80), outline=OUTL, width=3)
    fly(d, 700, 520, 0.3, 5.0)
    S.thumb_words(d, ["SHOO", "FLY!"], 330, 40, [190, 190], [(255, 255, 255), (232, 52, 52)])
    B.bubble(d, 1650, 120, "OOPS!", (45, 110, 230), 1.4)
    S.arrow(d, 290, 760, 560, 600)
    return S.thumb_save(img, path)

def thumb_b(path):
    """a swarm of cute flies making a HEART over Papa's shocked face: '100 FLIES?!'"""
    img = S.burst(W, H, (130, 210, 255), (60, 150, 240), 960, 380).convert("RGB"); d = ImageDraw.Draw(img)
    for k, (x, y) in enumerate(heart_pts(30)): fly(d, 1250 + (x - W / 2) * 0.8, 400 + (y - 330) * 0.8, k * 0.3, 1.6)
    S.sticker(img, "papa", 1.2, 560, 1480, arm=170, arm_l=-170, mouth=1.0, brows=1, look=(20, -12)); d = ImageDraw.Draw(img)
    straw_hat(d, 565, B.head_y(1.2, 1480) - 270, 1.6)
    S.thumb_words(d, ["100 FLIES?!"], 1250, 760, [150], [(255, 255, 255), (255, 215, 60)])
    S.ring(d, 1250, 420, 290)
    S.frog_sticker(img, 1760, 1060, 0.7, -12); d = ImageDraw.Draw(img)
    return S.thumb_save(img, path)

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
def frog_mouth_tongue(d, a, b, w=26):
    # curvy tongue from frog mouth to near the fly
    pts = []
    for i in range(41):
        u = i / 40; x = a[0] + (b[0] - a[0]) * u; y = a[1] + (b[1] - a[1]) * u - math.sin(u * math.pi) * 120
        pts.append((x, y))
    d.line(pts, fill=OUTL, width=w + 12, joint="curve"); d.line(pts, fill=(255, 110, 140), width=w, joint="curve"); q = pts[0]; d.ellipse([q[0] - w / 2, q[1] - w / 2, q[0] + w / 2, q[1] + w / 2], fill=(255, 110, 140))
    for p in (pts[-1],): d.ellipse([p[0] - (w + 12) / 2, p[1] - (w + 12) / 2, p[0] + (w + 12) / 2, p[1] + (w + 12) / 2], fill=OUTL)
    p = pts[-1]; d.ellipse([p[0] - 24, p[1] - 24, p[0] + 24, p[1] + 24], fill=(255, 110, 140), outline=OUTL, width=5)
def thumb_c(path):
    """(kept 2026-12-08) CLOSE-UP: Papa cross-eyed at the fly sitting ON his nose, Froggy's tongue about to catch it, blue burst."""
    img = S.burst(W, H, (120, 205, 255), (60, 150, 240), 1230, 560).convert("RGB"); d = ImageDraw.Draw(img)
    d.polygon([(0, 900), (600, 860), (1300, 900), (W, 850), (W, H), (0, H)], fill=(120, 200, 95), outline=OUTL)
    K.flowers(d, W, 930, 1060, seed=5, n=14)
    s = 1.75; x0 = 1230; feet = 620 + (B.LH - 390) * s
    S.sticker(img, "papa", s, x0, feet, outline=16, arm=165, arm_l=-165, mouth=1.0, brows=1); d = ImageDraw.Draw(img)
    cross_eyes(d, x0, feet, s)
    nx, ny = L2C(x0, feet, s, 350, 446)
    # buzz trail looping around Papa's head
    trail = [(1780 - 520 * u + 260 * math.sin(u * 7), 180 + 230 * u + 120 * math.cos(u * 7)) for u in [i / 60 for i in range(61)]]
    # two more cheeky flies buzzing in with speed lines
    for (fx, fy, fs) in ((1690, 330, 1.7), (1810, 520, 1.3)):
        for k in range(3): d.line([(fx + 40 * fs + k * 4, fy - 20 + k * 20), (fx + 110 * fs, fy - 20 + k * 20)], fill=(255, 255, 255), width=8)
        fly(d, fx, fy, fx * 0.01, fs)
    fly(d, nx, ny + 14, 0.31, 3.0)
    # Froggy about to catch it
    FX, FB = 360, 1075
    S.frog_sticker(img, FX, FB, 0.85, 0); d = ImageDraw.Draw(img)
    mx, my = FX - 8, FB - 92
    d.ellipse([mx - 46, my - 22, mx + 46, my + 30], fill=(150, 40, 60), outline=OUTL, width=5)
    frog_mouth_tongue(d, (mx + 10, my), (nx - 80, ny + 25))
    S.thumb_words(d, ["SHOO", "FLY!"], 400, 30, [230, 250], [(255, 255, 255), (232, 52, 52)], gap=0)
    B.bubble(d, 1700, 110, "BZZZ!", (45, 110, 230), 1.3)
    B.bubble(d, 1690, 930, "OH NO!", (232, 52, 52), 1.45)
    return S.thumb_save(img, path)

def thumbnail(path):
    return thumb_c(path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1), [(round(a, 1), round(c, 1)) for a, b, c in VT])
    K.main(sys.modules[__name__], "shoo_fly_dont_bother_me", (W, H))
