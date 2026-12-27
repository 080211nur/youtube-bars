"""Are You Sleeping, Papa Barsy? — 16:9, ~5.5 min (Frère Jacques tune, PD; original verses).
Papa snores in bed; Barsy & Froggy try to wake him: bell (snore), drum (snore launches Froggy WHEEE), horn (Papa snores
back a TOOT!), tickle feather (giggles in his sleep), COLD WATER (SPLASH! WHOA!). Then Papa's turn (tickles Barsy awake),
Froggy's turn (BOING on Papa's belly - still asleep!), sing-along + shout "WAKE UP PAPA!", SUPER SLOW (everyone falls
asleep... RRRING!), SUPER FAST, SUPER SUPER FAST, Good Morning pancakes - twist: Papa falls asleep in the pancakes."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1920, 1080
FLOOR = 1010
BED0, BED1, MAT = 760, 1660, 720           # bed box x0, x1, mattress top
HEAD = (965, 640)                           # lying head on the pillow
BX = 430                                    # Barsy
PS = 0.72

L1 = S.mel("Are you sleep ~ing, are you sleep ~ing,", "C5 D5 E5 C5 C5 D5 E5 C5", "1 1 1 1 1 1 1 1")
def name2(p1, p2, q1, q2):   # "Pa ~pa Bar ~sy?" twice
    return S.mel(f"{p1} ~{p2} {q1} ~{q2}? {p1} ~{p2} {q1} ~{q2}?", "E5 F5 G5 G5 E5 F5 G5 G5", "1 1 1 1 1 1 1 1")
def l3(six): return S.mel(f"{six} {six}", "G5 A5 G5 F5 E5 C5 G5 A5 G5 F5 E5 C5", ".5 .5 .5 .5 1 1 .5 .5 .5 .5 1 1")
def l4(three, notes="C5 G4 C5"): return S.mel(f"{three} {three}", f"{notes} {notes}", "1 1 2 1 1 2")
PAPA = name2("Pa", "pa", "Bar", "sy")

V = [
    dict(gag="bell", banner=None, bpm=100, after=3.6, l=[L1, PAPA, l3("Morn ~ing bells are ring ~ing,"), l4("DING DANG DONG!")]),
    dict(gag="drum", banner="BARSY'S BIG DRUM!", bpm=100, after=4.2, l=[L1, PAPA, l3("Bar ~sy's drum is go ~ing,"), l4("BOOM BOOM BOOM!")]),
    dict(gag="horn", banner="FROGGY'S HORN!", bpm=100, after=4.0, l=[L1, PAPA, l3("Frog ~gy's horn is toot ~ing,"), l4("TOOT TOOT TOOT!", "G5 G5 C6")]),
    dict(gag="tickle", banner="TICKLE TIME!", bpm=100, after=3.6, l=[L1, PAPA, l3("Tick ~le, tick ~le, feath ~er,"), l4("HEE HEE HEE!", "E5 G5 C6")]),
    dict(gag="splash", banner="COLD WATER!", bpm=100, after=4.6, l=[L1, PAPA, l3("Here comes the cold wa ~ter!"), l4("SPLASH SPLASH SPLASH!", "C6 G5 C6")]),
    dict(gag="papa", banner="PAPA'S TURN!", bpm=100, after=3.6, voice="papa", l=[L1, name2("Lit", "tle", "Bar", "sy"), l3("Pa ~pa's tick ~les com ~ing,"), l4("HA HA HA!", "C5 E5 G5")]),
    dict(gag="frog", banner="FROGGY'S TURN!", bpm=100, after=4.0, voice="frog", l=[L1, PAPA, l3("Frog ~gy's jump ~ing on you,"), l4("BOING BOING BOING!", "C5 G5 C6")]),
    dict(gag="shout", banner="SING ALONG!", bpm=100, after=6.5, voice="all", l=[L1, PAPA, l3("Morn ~ing bells are ring ~ing,"), l4("DING DANG DONG!")]),
    dict(gag="tickle", banner="FROGGY TICKLES!", bpm=108, after=3.6, voice="frog", l=[L1, PAPA, l3("Tick ~le, tick ~le, feath ~er,"), l4("HEE HEE HEE!", "E5 G5 C6")]),
    dict(gag="splash", banner="SPLASH AGAIN!", bpm=108, after=4.6, voice="all", l=[L1, PAPA, l3("Here comes the cold wa ~ter!"), l4("SPLASH SPLASH SPLASH!", "C6 G5 C6")]),
    dict(gag="slow", banner="SUPER SLOW...", bpm=62, after=5.0, l=[L1, PAPA, l3("Morn ~ing bells are ring ~ing,"), l4("DING DANG DONG!")]),
    dict(gag="fast", banner="SUPER FAST!", bpm=165, after=3.0, voice="all", l=[L1, PAPA, l3("Wake up, wake up, quick ~ly!"), l4("ONE TWO THREE!", "C5 E5 G5")]),
    dict(gag="faster", banner="SUPER SUPER FAST!", bpm=200, after=3.0, voice="all", l=[L1, PAPA, l3("Morn ~ing bells are ring ~ing,"), l4("DING DANG DONG!")]),
    dict(gag="breakfast", banner="GOOD MORNING!", bpm=100, after=6.0, voice="all",
         l=[S.mel("Good morn ~ing, Pa ~pa! Good morn ~ing, Pa ~pa!", "C5 D5 E5 C5 C5 C5 D5 E5 C5 C5", "1 1 1 .5 .5 1 1 1 .5 .5"),
            S.mel("Time for break ~fast! Time for break ~fast!", "E5 F5 G5 G5 E5 F5 G5 G5", "1 1 1 1 1 1 1 1"),
            l3("Pan ~cakes, pan ~cakes, yum ~my!"), l4("YUM YUM YUM!", "C5 E5 G5")]),
]
CH = [["C", "G"], ["C", "G"], ["C", "F"], ["C", "G"]]
HOOK, MEET = 5.0, 7.0
LINES, VT, T_END = S.timeline(V, HOOK + MEET)
OUTRO = T_END + 0.3; TOTAL = OUTRO + 10.0
BCOL = [B.RAINBOW[(i * 2 + 1) % 6] for i in range(len(V))]

def vl(vi, li): return S.vlines(LINES, vi)[li]

# ---------------- audio ----------------
def papa_ho(n=3):
    return np.concatenate([np.concatenate([K.word([(0, "o"), (1, "o")], [(0, 230), (1, 200)], 0.2, 0.5, 9 + k), np.zeros(int(0.08 * K.SR))]) for k in range(n)])

def ring(mix, st, dur=1.6):
    for k in range(int(dur / 0.06)): mix.tone(st + k * 0.06, 2300 if k % 2 else 2500, 0.05, 0.06, "bell")

def build_audio(path):
    mix = B.Mixer(TOTAL)
    # hook: splash + WHOA + laugh
    mix.add(0.2, S.whoosh(0.5, 0.5)); mix.add(0.75, S.splash(1.0, 0.7)); mix.sweep(0.9, 0.5, 300, 700, 0.15)
    mix.add(1.0, K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, 3), 1.0, mouth="papa")
    mix.add(2.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    K.groove(mix, 2.6, HOOK, 0.6, ["C"], gain=0.5)
    # meet: snoring + "shhh"
    for k in range(3): mix.add(HOOK + 0.4 + k * 2.1, S.snore(1.8, 80, 0.45, k))
    for k in range(6): mix.tone(HOOK + 0.3 + k * 1.1, K.NOTE[["C5", "E5", "G5", "E5", "C5", "G4"][k]], 1.0, 0.05, "glock")
    mix.add(HOOK + 4.5, K.word([(0, "e"), (1, "i")], [(0, 500), (1, 650)], 0.5, 0.4, 3), 0.8, mouth="kid")
    for vi, VV in enumerate(V):
        v0, v1, v2 = VT[vi]; beat = 60 / VV["bpm"]; ls = S.vlines(LINES, vi); g = VV["gag"]
        if VV["banner"]: S.banner_sfx(mix, v0, beat)
        for L in ls: K.groove(mix, L["t0"], L["t1"], beat, CH[L["li"]], "soft" if g == "slow" else "bouncy", 0.8)
        S.sing_verse(mix, VV, ls, seed=vi * 31)
        L4 = ls[3]; st4 = L4["starts"]
        if g in ("bell", "shout", "slow", "faster"):
            for s_ in st4: mix.tone(s_, 1568.0, 0.8, 0.09, "bell")
        if g == "drum":
            for s_ in st4: S.drum(mix, s_, 0.5)
        if g == "horn":
            for s_ in st4: mix.add(s_, S.honk(523, 0.3, 0.3))
        if g == "tickle":
            for s_ in st4: mix.add(s_, papa_ho(1), 0.7, mouth="papa")
        if g == "splash":
            mix.add(st4[0] - 0.4, S.whoosh(0.4, 0.4)); mix.add(st4[0], S.splash(1.0, 0.6))
            mix.add(st4[0] + 0.3, K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, 3), 1.0, mouth="papa")
        if g == "papa":
            for s_ in st4: mix.add(s_, B.load_clip("ha_ha_ha")[: int(0.4 * K.SR)], 0.8, mouth="kid")
        if g == "frog":
            for s_ in st4: mix.boing(s_, 0.35)
        if g == "fast":
            mix.add(st4[5], S.whistle_slide(300, 1200, 0.4)); mix.boing(st4[5] + 0.3, 0.4)
        if g == "breakfast":
            for s_ in st4: mix.add(s_, K.word([(0, "u"), (1, "u")], [(0, 520), (1, 480)], 0.2, 0.35, 5), 0.5, mouth="kid")
        # reactions after the verse
        a = v1 + 0.2
        if g in ("bell", "drum", "horn", "tickle", "frog", "shout"):
            mix.add(a, S.snore(1.8, 80, 0.55, vi))
        if g == "drum":
            mix.add(a + 1.0, S.whistle_slide(400, 1400, 0.8)); mix.add(a + 1.1, B.word_wee(), 0.9, mouth="frog"); mix.boing(a + 2.6, 0.4)
        if g == "horn":
            mix.add(a + 2.0, S.honk(196, 0.6, 0.55)); mix.add(a + 2.8, B.word_wow(), 0.8, mouth="kid")
        if g == "tickle": mix.add(a + 2.0, papa_ho(3), 0.7, mouth="papa")
        if g == "splash":
            mix.add(a + 0.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); mix.add(a + 1.6, papa_ho(3), 0.9, mouth="papa")
        if g == "papa": mix.add(a + 0.3, B.word_yay(), 0.9, mouth="kid"); mix.add(a + 1.6, S.snore(1.6, 80, 0.5, 4))
        if g == "frog": mix.add(a + 2.2, B.word_wow(), 0.8, mouth="kid")
        if g == "shout":
            for k in range(3): mix.tone(a + 2.0 + k * 0.6, K.NOTE["E6"] if k < 2 else K.NOTE["G6"], 0.15, 0.09, "glock")
            mix.add(a + 3.8, B.word_hey(), 1.0, mouth="kid"); mix.add(a + 3.8, B.word_hey(), 0.8, mouth="frog"); mix.clap(a + 3.8, 0.5)
            mix.add(a + 4.6, S.snore(1.6, 80, 0.6, 7))
        if g == "slow":
            mix.add(a, K.word([(0, "a"), (1, "u")], [(0, 520), (1, 380)], 1.0, 0.4, 2), 0.7, mouth="kid")
            mix.add(a + 1.2, S.snore(1.5, 80, 0.45, 1)); mix.add(a + 1.4, S.snore(1.3, 160, 0.2, 2)); ring(mix, a + 3.0, 1.6)
        if g == "fast": mix.add(a + 0.2, B.word_yay(), 0.8, mouth="kid")
        if g == "faster": mix.add(a + 0.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
        if g == "breakfast":
            mix.add(a + 1.2, S.whistle_slide(800, 250, 0.9)); mix.add(a + 2.1, S.splat(0.5)); mix.add(a + 2.6, S.snore(1.6, 80, 0.55, 3))
            mix.add(a + 4.0, B.word_wow(), 0.8, mouth="kid")
    K.groove(mix, OUTRO, TOTAL, 0.6, ["C", "F", "G", "C"])
    mix.add(OUTRO + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); mix.add(OUTRO + 0.6, papa_ho(3), 0.8, mouth="papa")
    mix.chime(OUTRO + 2.0, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.09)
    return mix.save(path)

MOUTH = {}

# ---------------- drawing ----------------
def make_bg():
    img = Image.new("RGB", (W, H), (255, 236, 214)); d = ImageDraw.Draw(img)
    for x in range(0, W, 120): d.rectangle([x, 0, x + 60, 820], fill=(255, 226, 200))
    for x in range(30, W, 120):
        for y in range(60, 800, 140): K.B.star(d, x + 30 * ((y // 140) % 2), y, 10, (255, 205, 120))
    d.rectangle([0, 820, W, H], fill=(205, 150, 105)); d.line([(0, 820), (W, 820)], fill=OUTL, width=6)
    for x in range(0, W, 160): d.line([(x, 820), (x - 60, H)], fill=(185, 130, 90), width=4)
    d.ellipse([200, 860, 700, 1000], fill=(120, 190, 240), outline=OUTL, width=5)          # rug
    # window with morning sun
    d.rounded_rectangle([150, 120, 560, 520], radius=20, fill=(150, 215, 255), outline=OUTL, width=8)
    K.sun(d, 430, 260, 70, 0.4)
    K.cloud(d, 280, 420, 0.5)
    d.line([(355, 120), (355, 520)], fill=OUTL, width=8); d.line([(150, 320), (560, 320)], fill=OUTL, width=8)
    for sx in (-1, 1):   # curtains
        x = 150 if sx < 0 else 560
        d.polygon([(x - 40 * sx * -1, 100), (x + 60 * sx * -1 * -1, 100), (x + 40 * -sx, 560), (x - 60 * -sx, 560)], fill=(240, 110, 130), outline=OUTL)
    # picture frame
    d.rounded_rectangle([1180, 180, 1420, 380], radius=12, fill=(255, 250, 230), outline=OUTL, width=7)
    K.frog(img, 1300, 360, 0.42); d = ImageDraw.Draw(img)
    # nightstand
    d.rectangle([1700, 760, 1900, 1005], fill=(170, 110, 70), outline=OUTL, width=6); d.rectangle([1725, 820, 1875, 900], outline=OUTL, width=4)
    # headboard + mattress + pillow
    d.rounded_rectangle([BED0 - 20, 450, BED0 + 60, 1005], radius=30, fill=(120, 170, 230), outline=OUTL, width=7)
    for k in range(3): B.heart(d, BED0 + 20, 520 + k * 70, 18, (255, 160, 190))
    d.rounded_rectangle([BED0 + 40, MAT - 20, BED1, MAT + 40], radius=24, fill=(255, 255, 255), outline=OUTL, width=6)
    d.rounded_rectangle([BED0 + 100, MAT - 80, BED0 + 320, MAT + 10], radius=40, fill=(250, 250, 255), outline=OUTL, width=6)
    return img
BG = make_bg()

def bed_front(img, d, t, breath=0.0, flat=False, bump_x=1150):
    """blanket (with Papa's belly bump) + wooden bed front."""
    pts = [(960, MAT + 40)]
    for x in range(960, BED1 + 1, 20):
        b = 0 if flat else (70 + 22 * breath) * math.exp(-((x - bump_x) / 210) ** 2) + 18 * math.exp(-((x - 1480) / 80) ** 2)
        pts.append((x, MAT - 30 - b))
    pts.append((BED1, MAT + 40))
    d.polygon(pts, fill=(255, 200, 80), outline=OUTL); d.line(pts, fill=OUTL, width=6)
    for x in range(1000, BED1 - 20, 90):
        yy = [p[1] for p in pts if abs(p[0] - x) < 11][0]; d.ellipse([x - 12, yy + 30, x + 12, yy + 54], fill=(255, 150, 60))
    d.rounded_rectangle([BED0 + 40, MAT + 30, BED1 + 20, 960], radius=26, fill=(150, 100, 200), outline=OUTL, width=7)
    for x in (BED0 + 80, BED1 - 20): d.rectangle([x - 22, 950, x + 22, FLOOR], fill=(110, 70, 150), outline=OUTL, width=5)

def bump_top(breath, x=1150): return MAT - 30 - (70 + 22 * breath)

def bell(d, x, y, sw):
    a = math.radians(30 * sw); cx, cy = x + 60 * math.sin(a), y + 60 * math.cos(a)
    d.line([(x, y - 30), (x, y + 10)], fill=(150, 90, 50), width=14)
    d.polygon([(cx - 55, cy + 40), (cx - 35, cy - 30), (cx, cy - 45), (cx + 35, cy - 30), (cx + 55, cy + 40)], fill=(255, 205, 50), outline=OUTL)
    d.ellipse([cx - 14, cy + 34, cx + 14, cy + 60], fill=(200, 140, 30), outline=OUTL, width=4)

def drum_prop(d, x, y, hit):
    d.rectangle([x - 90, y - 40, x + 90, y + 60], fill=(232, 52, 52), outline=OUTL, width=6)
    for k in range(5): d.line([(x - 90 + k * 45, y - 40), (x - 67 + k * 45, y + 60)], fill=(255, 255, 255), width=5)
    d.ellipse([x - 90, y - 70, x + 90, y - 10], fill=(255, 245, 225), outline=OUTL, width=6)
    for sx in (-1, 1):
        a = -0.6 + 0.6 * hit; d.line([(x + sx * 60, y - 40 - 90 * (1 - hit)), (x + sx * 20, y - 40)], fill=(170, 110, 60), width=10)

def horn(d, x, y, z=1.0):
    d.polygon([(x, y - 12), (x + 120 * z, y - 50 * z), (x + 120 * z, y + 50 * z), (x, y + 12)], fill=(255, 200, 50), outline=OUTL)
    d.ellipse([x + 100 * z, y - 52 * z, x + 140 * z, y + 52 * z], fill=(250, 170, 30), outline=OUTL, width=4)

def feather(d, x0, y0, x1, y1, t):
    n = 10; pts = []
    for k in range(n + 1):
        u = k / n; pts.append((x0 + (x1 - x0) * u, y0 + (y1 - y0) * u + 18 * math.sin(t * 16 + u * 6) * u))
    for k in range(3, n + 1):
        px, py = pts[k]; r = 10 + 22 * math.sin(math.pi * (k - 3) / (n - 3))
        d.ellipse([px - r, py - r * 0.6, px + r, py + r * 0.6], fill=(150, 220, 255), outline=OUTL, width=2)
    d.line(pts, fill=OUTL, width=4)

def bucket(d, x, y, tip):
    a = math.radians(-100 * tip); c, s_ = math.cos(a), math.sin(a)
    def R(px, py): return (x + px * c - py * s_, y + px * s_ + py * c)
    d.polygon([R(-60, -70), R(60, -70), R(45, 60), R(-45, 60)], fill=(70, 150, 240), outline=OUTL)
    d.line([R(-60, -70), R(60, -70)], fill=OUTL, width=7)
    if tip < 0.1: d.ellipse([x - 55, y - 82, x + 55, y - 58], fill=(140, 210, 255), outline=OUTL, width=3)
    d.arc([x - 70, y - 140, x + 70, y - 10], 200, 340, fill=OUTL, width=6) if tip < 0.1 else None

def water_arc(d, x0, y0, x1, y1, u):
    """thick water stream from (x0,y0) to (x1,y1), u = 0..1 progress."""
    pts = []
    for k in range(17):
        v = k / 16 * u; pts.append((x0 + (x1 - x0) * v, y0 + (y1 - y0) * v - 260 * math.sin(math.pi * v)))
    if len(pts) > 1:
        d.line(pts, fill=OUTL, width=50); d.line(pts, fill=(90, 180, 255), width=38); d.line(pts, fill=(200, 235, 255), width=10)

def pancakes(d, x, y, n=4):
    d.ellipse([x - 160, y - 10, x + 160, y + 40], fill=(255, 255, 255), outline=OUTL, width=5)
    for k in range(n): d.ellipse([x - 110, y - 30 - k * 26, x + 110, y + 10 - k * 26], fill=(235, 170, 80), outline=OUTL, width=4)
    d.ellipse([x - 40, y - 34 - n * 26, x + 40, y - 10 - n * 26], fill=(255, 240, 150), outline=OUTL, width=3)
    d.polygon([(x - 90, y - 14 - (n - 1) * 26), (x + 80, y - 14 - (n - 1) * 26), (x + 100, y + 6 - (n - 1) * 26)], fill=(200, 110, 40))

def tray(d, x, y): d.rounded_rectangle([x - 230, y - 10, x + 230, y + 30], radius=14, fill=(250, 250, 255), outline=OUTL, width=6)

def alarm(d, x, y, t, ringing):
    j = 8 * math.sin(t * 60) if ringing else 0
    for sx in (-1, 1): d.ellipse([x + sx * 50 - 26 + j, y - 90, x + sx * 50 + 26 + j, y - 50], fill=(255, 205, 50), outline=OUTL, width=5)
    d.ellipse([x - 70 + j, y - 80, x + 70 + j, y + 60], fill=(232, 52, 52), outline=OUTL, width=6)
    d.ellipse([x - 52 + j, y - 62, x + 52 + j, y + 42], fill=(255, 255, 255), outline=OUTL, width=4)
    d.line([(x + j, y - 10), (x + j, y - 50)], fill=OUTL, width=6); d.line([(x + j, y - 10), (x + 30 + j, y - 10)], fill=OUTL, width=6)
    if ringing:
        for k in range(3): d.arc([x - 100 - k * 20, y - 120 - k * 20, x + 100 + k * 20, y + 80 + k * 20], 220, 320, fill=OUTL, width=5)

# --------- state ---------
def state(t):
    s = dict(papa="sleep", wet=0.0, barsy="stand", bx=BX, prop=None, ph=0.0, frog=(1180, None), cheer=0.0, L=None, vi=None,
             banner=None, bt=0.0, bubble=None, papa_laugh=False, barsy_sleepy=False, frog_sleep=False, ring=False, tray=False,
             papa_drop=0.0, snoring=False, papa_x=450)
    if t < HOOK:
        s["prop"] = "bucket"; s["ph"] = t; s["bx"] = 400
        if t > 0.9: s["papa"] = "sit"; s["wet"] = 1.0
        if t > 2.0: s["cheer"] = 1.0; s["papa_laugh"] = True
        return s
    if t < HOOK + MEET:
        s["snoring"] = True; tl = t - HOOK
        if tl > 4.3: s["bubble"] = ("Shhh! Let's wake him up!", tl - 4.3)
        return s
    if t >= OUTRO:
        s["papa"] = "stand"; s["cheer"] = 1.0; s["papa_laugh"] = True; return s
    vi = S.verse_at(VT, t); s["vi"] = vi
    if vi is None: return s
    VV = V[vi]; g = VV["gag"]; v0, v1, v2 = VT[vi]; ls = S.vlines(LINES, vi)
    s["L"] = K.line_at(ls, t)
    if t < v0: s["banner"] = VV["banner"]; s["bt"] = t - (v0 - 3.0)
    L4 = ls[3]; st4 = L4["starts"]; a = v1 + 0.2; ta = t - a
    in4 = t >= L4["t0"] - 0.1
    s["snoring"] = t < v0 or t >= v1
    # props
    if g in ("bell", "shout", "slow", "faster"): s["prop"] = "bell"
    if g == "drum": s["prop"] = "drum"
    if g == "horn": s["prop"] = "horn"
    if g == "tickle": s["prop"] = "feather"; s["bx"] = BX + 250 * ease(clamp((t - v0) / 2.0))
    if g == "splash": s["prop"] = "bucket"; s["bx"] = BX + 130 * ease(clamp((t - v0) / 2.0))
    if g == "slow": s["barsy_sleepy"] = True
    s["ph"] = t
    # papa / barsy positions per gag
    if g == "splash":
        if t >= st4[0]: s["papa"] = "sit"; s["wet"] = 1.0; s["snoring"] = False
        if t >= a: s["cheer"] = 1.0; s["papa_laugh"] = ta > 1.4
    if g == "papa":
        s["papa"] = "stand"; s["barsy"] = "bed"; s["snoring"] = False; s["papa_x"] = 520
        if in4: s["papa_laugh"] = True
        if t >= a:
            s["barsy"] = "stand"; s["cheer"] = 1.0; s["bx"] = 300
            if ta > 1.4: s["papa"] = "sleep"; s["snoring"] = True; s["bubble"] = ("Papa fell asleep AGAIN!", ta - 1.4)
    if g == "frog":
        if in4 and t < v1:
            k = token = K.token_idx(L4, t); ph = (t - L4["starts"][max(0, k)]) / (L4["durs"][max(0, k)] * L4["beat"])
            s["frog"] = (1150, 260 * math.sin(math.pi * clamp(ph)))
        if t >= a: s["bubble"] = ("He's STILL sleeping!", ta - 0.6)
    if g == "drum" and t >= a:
        u = clamp((ta - 1.0) / 1.6)
        if 0 < u < 1: s["frog"] = (1150 + 250 * math.sin(math.pi * u) * 0, 700 * math.sin(math.pi * u)); s["frog_spin"] = 720 * u
    if g == "horn" and t >= a and ta > 2.0: s["bubble"] = ("TOOT?!", ta - 2.0); s["cheer"] = 0.0
    if g == "tickle" and t >= a and ta > 2.0: s["bubble"] = ("Ho ho ho... Zzz", ta - 2.0)
    if g == "shout" and t >= a:
        if ta > 1.4 and ta < 3.8: s["count"] = 3 - int((ta - 2.0) / 0.6) if ta >= 2.0 else None
        if ta >= 3.8: s["shout"] = ta - 3.8; s["cheer"] = 0.6
        if ta < 1.4: s["say"] = ta
    if g == "slow" and t >= a:
        s["barsy_sleepy"] = True; s["frog_sleep"] = ta > 1.0; s["barsy_asleep"] = ta > 1.0
        if ta > 3.0: s["ring"] = True; s["barsy_asleep"] = False; s["frog_sleep"] = False; s["barsy_sleepy"] = False; s["jump"] = ta - 3.0
    if g == "fast":
        if t >= st4[5]: s["papa"] = "stand"; s["snoring"] = False; s["cheer"] = 1.0; s["papa_x"] = 560; s["pjump"] = t - st4[5]
    if g == "faster": s["papa"] = "stand"; s["snoring"] = False; s["cheer"] = 1.0; s["papa_x"] = 560; s["dance"] = True
    if g == "breakfast":
        s["papa"] = "sit"; s["snoring"] = False; s["tray"] = True; s["cheer"] = 0.6; s["papa_laugh"] = t < v1
        if t >= a:
            s["papa_drop"] = ease(clamp((ta - 0.4) / 1.6)); s["snoring"] = ta > 2.4; s["papa_laugh"] = False
            if ta > 3.6: s["bubble"] = ("Oh no, PAPA!", ta - 3.6); s["cheer"] = 1.0
    if t >= v1 and g in ("bell", "drum", "horn", "frog", "shout", "tickle"): pass
    return s

def frame(t):
    img = BG.copy(); d = ImageDraw.Draw(img); s = state(t)
    km = B.mouth_at(MOUTH.get("kid"), t); pm = B.mouth_at(MOUTH.get("papa"), t); fm = B.mouth_at(MOUTH.get("frog"), t)
    breath = math.sin(t * 2.6) if s["snoring"] else 0.3 * math.sin(t * 2)
    vi = s["vi"]; g = V[vi]["gag"] if vi is not None else None
    alarm(d, 1800, 700, t, s["ring"])
    # --- Papa in bed ---
    if s["papa"] == "sleep":
        S.lie(img, "papa", PS, HEAD[0], HEAD[1], blink=True, mouth=0.25 + 0.25 * breath if s["snoring"] else pm,
              laugh=s["papa_laugh"]); d = ImageDraw.Draw(img)
        bed_front(img, d, t, breath)
    elif s["papa"] == "sit":
        tilt = -34 * s["papa_drop"]
        B.put(img, "papa", PS, 930 + 30 * s["papa_drop"], 935, arm=150 if s["wet"] and s["papa_laugh"] else 70, arm_l=-150 if s["wet"] else -40,
              mouth=max(pm, 0.9 if (s["wet"] and not s["papa_laugh"] and t < (VT[4][1] + 1.6 if g == "splash" else 2.0)) else 0),
              laugh=s["papa_laugh"] and pm < 0.2, blink=s["papa_drop"] > 0.6, eyes="normal", brows=1 if s["wet"] and not s["papa_laugh"] else 0,
              tilt=tilt); d = ImageDraw.Draw(img)
        bed_front(img, d, t, 0, flat=True)
        if s["tray"]:
            tray(d, 1180, 760); pancakes(d, 1180, 750, 4)
        if s["wet"]: S.wet(d, 930, B.head_y(PS, 935) - 160, t)
    else:   # Papa out of bed / Barsy in bed
        if s["barsy"] == "bed":
            S.lie(img, "kid", 0.62, HEAD[0] + 10, HEAD[1] + 10, blink=not s["papa_laugh"], laugh=s["papa_laugh"], mouth=km if s["papa_laugh"] else 0.0)
            d = ImageDraw.Draw(img); bed_front(img, d, t, breath * 0.5, bump_x=1080)
            if not s["papa_laugh"]: S.zzz(d, HEAD[0] + 40, HEAD[1] - 120, t)
        else:
            bed_front(img, d, t, 0, flat=True)
    # --- Froggy on the belly / bed ---
    fx, fy = s["frog"]
    if s["papa"] == "sleep" or s["barsy"] == "bed":
        base = bump_top(breath) + 40 if s["papa"] == "sleep" else MAT + 0
        if fy is None: fy = 0
        rot = s.get("frog_spin", 0)
        K.frog(img, fx, base - fy, 0.5, rot % 360); d = ImageDraw.Draw(img)
        if s["frog_sleep"]: S.zzz(d, fx + 60, base - 140, t + 0.5, 0.7)
        if g == "horn" and s["L"] is not None and s["L"]["li"] == 3: horn(d, fx + 50, base - 80, 0.9)
        if g == "horn" and s["L"] is None and t < VT[vi][0]: horn(d, fx + 50, base - 80, 0.9)
        if g == "frog" and fy > 60: S.drops(d, fx, base, 0, 0)
    else:
        fb = FLOOR - 10 - (abs(math.sin(t * 6)) * 40 if s["cheer"] > 0.5 else 0)
        K.frog(img, 1320, fb if s["papa"] != "sit" else MAT - 40 - (abs(math.sin(t * 6)) * 40 if s["cheer"] > 0.5 else 0), 0.5); d = ImageDraw.Draw(img)
    # --- Papa standing ---
    if s["papa"] == "stand":
        jy = 0
        if "pjump" in s: jy = 300 * math.sin(math.pi * clamp(s["pjump"] / 0.8))
        if s.get("dance"): jy = abs(math.sin(t * 8)) * 40
        if t >= OUTRO: jy = abs(math.sin(t * 6)) * 30
        B.put(img, "papa", 0.78 if t < OUTRO else 0.74, s["papa_x"] if t < OUTRO else 1250, FLOOR + 10 - jy, arm=150 if s["cheer"] > 0.5 else 80 + 30 * math.sin(t * 5),
              arm_l=-150 if s["cheer"] > 0.5 or s["papa_laugh"] else -40, mouth=pm, laugh=s["papa_laugh"] and pm < 0.2, look=(10, 0)); d = ImageDraw.Draw(img)
    # --- Barsy ---
    if s["barsy"] == "stand":
        bx = s["bx"] if not (s["papa"] == "stand" and t < OUTRO and g != "papa") else 240
        if t >= OUTRO: bx = 620
        cheer = s["cheer"]; jy = abs(math.sin(t * 7)) * 30 * cheer
        if "jump" in s: jy = 260 * math.sin(math.pi * clamp(s["jump"] / 0.7))
        sleepy = s["barsy_sleepy"]; asleep = s.get("barsy_asleep", False)
        holding = s["prop"] is not None and cheer < 0.9
        armL = -60 if holding else (-150 if cheer > 0.5 else -30)
        B.put(img, "kid", 0.72, bx, FLOOR - jy, mirror=True, arm=150 if cheer > 0.5 else 40, arm_l=armL, mouth=km,
              laugh=cheer > 0.5 and km < 0.2, blink=asleep, eyes="half" if sleepy and not asleep else "normal", look=(12, -6),
              tilt=6 * math.sin(t * 1.5) if asleep else 0); d = ImageDraw.Draw(img)
        hx, hy = bx + 214 * 0.72, FLOOR - jy - 207 * 0.72
        if asleep: S.zzz(d, bx + 60, B.head_y(0.72, FLOOR) - 200, t)
        L = s["L"]
        if s["prop"] == "bell" and holding:
            sw = math.sin(t * 9) if (L is not None and L["li"] == 3) else 0.15 * math.sin(t * 2)
            bell(d, hx, hy - 40, sw)
        if s["prop"] == "drum" and holding:
            hit = 0.0
            if L is not None and L["li"] == 3:
                k = K.token_idx(L, t); hit = clamp((t - L["starts"][max(0, k)]) / 0.12)
            drum_prop(d, bx + 150, FLOOR - 230, hit)
        if s["prop"] == "feather" and holding and g == "tickle": feather(d, hx, hy, HEAD[0] - 10, HEAD[1] + 40, t)
        if s["prop"] == "bucket" and holding:
            if g == "splash" or t < HOOK:
                tsp = (V[4] and (S.vlines(LINES, 4)[3]["starts"][0])) if t >= HOOK else 0.75
                u = clamp((t - (tsp - 0.45)) / 0.4)
                bucket(d, hx + 10, hy, u)
                if 0 < u and t < tsp + 0.25: water_arc(d, hx + 60, hy - 40, 930 if t >= HOOK else 930, 560, clamp(u * 1.2))
                S.drops(d, 950, 560, t - tsp, 22, spread=1.2)
    # --- texts & extras ---
    if s["bubble"]:
        txt, bt = s["bubble"]; B.bubble(d, 1380 if txt != "TOOT?!" else 1000, 330 if txt != "TOOT?!" else 300, txt, (45, 110, 230) if txt != "TOOT?!" else (232, 52, 52), pop(bt, 0.3) * 0.85)
    if s["snoring"] and s["papa"] == "sleep": S.zzz(d, HEAD[0] + 30, HEAD[1] - 130, t, 1.2)
    if g == "horn" and s["bubble"] and s["bubble"][1] > 0:
        pass
    if "say" in s: B.big_text(d, (W / 2, 330), "Let's shout together!", 100, (45, 110, 230), pop(s["say"], 0.3))
    if s.get("count"): B.big_text(d, (W / 2, 330), str(s["count"]), 200, (250, 140, 30), 1.0)
    if "shout" in s:
        B.big_text(d, (W / 2, 300), "WAKE UP, PAPA!", 150, (232, 52, 52), pop(s["shout"], 0.25) * (1 + 0.05 * math.sin(t * 20)))
        if s["shout"] > 0.8: B.bubble(d, 1250, 480, "Zzz...", (90, 120, 220), pop(s["shout"] - 0.8, 0.3) * 0.8)
    if s["ring"] and s.get("jump", 9) < 1.6: B.bubble(d, 1600, 480, "RRRING!", (232, 52, 52), pop(s["jump"], 0.2) * 0.9)
    if t < HOOK:
        B.rainbow_text(d, W / 2, 110, "WAKE UP, PAPA!", 140, max(0.92, pop(t, 0.3)))
        if t > 0.8: B.bubble(d, 1250, 360, "SPLASH!", (45, 110, 230), pop(t - 0.8, 0.25) * 1.0)
    elif t < HOOK + MEET:
        tl = t - HOOK; B.rainbow_text(d, W / 2, 110, "Are You Sleeping, Papa Barsy?", 104, pop(tl - 0.2, 0.4))
    elif s["banner"]:
        S.banner(d, W, s["banner"], s["bt"], BCOL[vi], y=250)
    if s["L"] is not None: K.karaoke(d, s["L"], t, W, 1030, size=60)
    if t >= OUTRO: S.outro(img, d, W, t - OUTRO, "Good morning! Great singing!")
    if vi is not None and t < OUTRO: S.dots(d, len(V), vi)
    if g == "splash" and t >= S.vlines(LINES, 4)[3]["starts"][0]:
        tt = t - S.vlines(LINES, 4)[3]["starts"][0]
        if tt < 2.0: B.bubble(d, 1250, 360, "WHOA!", (232, 52, 52), pop(tt - 0.3, 0.25) * 0.95)
    if g == "breakfast" and s["papa_drop"] > 0.9: S.zzz(d, 1120, 520, t, 1.1)
    return B.cinematic(img, vignette=0.08)

def thumbnail(path):
    img = S.burst(W, H, (255, 220, 90), (255, 160, 60), 1150, 520).convert("RGB"); d = ImageDraw.Draw(img)
    # Papa huge, soaked, mouth wide open
    B.put(img, "papa", 1.35, 1330, 1500, arm=150, arm_l=-150, mouth=1.0, brows=1, look=(-10, -6)); d = ImageDraw.Draw(img)
    water_arc(d, 560, 640, 1290, 520, 1.0)
    S.drops(d, 1320, 480, 0.22, 34, seed=3, spread=1.4)
    S.wet(d, 1330, 560, 0.3, 10, 2)
    B.put(img, "kid", 1.0, 380, 1180, mirror=True, arm=150, arm_l=-60, laugh=True, look=(14, -6)); d = ImageDraw.Draw(img)
    bucket(d, 380 + 214, 1180 - 207, 0.9)
    S.thumb_words(d, ["WAKE UP,", "PAPA!"], 560, 30, [170, 190], [(255, 255, 255), (232, 52, 52)])
    B.bubble(d, 1600, 140, "SPLASH!", (45, 110, 230), 1.45)
    return S.thumb_save(img, path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1), [(round(a, 1), round(c, 1)) for a, b, c in VT])
    K.main(sys.modules[__name__], "are_you_sleeping_papa", (W, H))
