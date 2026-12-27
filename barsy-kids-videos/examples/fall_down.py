"""We All Fall DOWN! — ring-dance song, 16:9, ~6.4 min. Ring-around-the-rosie style tune (PD), ORIGINAL lyrics.
Barsy, Papa, Froggy and Little Star dance in a ring and ALL FALL DOWN... each time somewhere new: garden (Papa falls
AGAIN!), muddy puddle (SPLASH, muddy faces), leaf pile (Papa's turn; leaves on his head), snow (SUPER SLOW; snow angels,
snowball!), bouncy castle (Froggy's turn; BOING, Papa bounces sky-high), ball pit (SUPER FAST; PEEKABOO Papa),
sing-along with "Can you fall down? 1-2-3 DOWN!", SUPER SUPER FAST (so dizzy!), twist: balloons - "We all fall... UP!"."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1920, 1080
CX, GY, RX, RY = 960, 930, 450, 60
SC = {"kid": 0.64, "papa": 0.7, "frog": 0.52, "star": 85}

D6 = "1 .5 1 .5 1 2"
def la(x): return S.mel(x, "G5 G5 E5 A5 G5 E5", D6)
def lb(x): return S.mel(x, "F5 G5 E5 A5 G5 E5", D6)
def lc(x): return S.mel(x, "E5 G5 E5 G5", "1.5 1.5 1.5 1.5")
def ld(x): return S.mel(x, "E5 G5 G5 C5", "1 1 1 3")

def verse(place, banner, l1, l4, bpm=110, voice="kid", after=3.6, l8="We all jump UP!", l5="Up, up, ev ~ery ~bod ~y,"):
    return dict(place=place, banner=banner, bpm=bpm, voice=voice, after=after,
                l=[la(l1), lb("ev ~ery ~bod ~y's grin ~ning,"), lc("Rea ~dy, stea ~dy..."), ld(l4),
                   la(l5), lb("jump up, shake it, sil ~ly!"), lc("Shake, shake, shake, shake,"), ld(l8)])

V = [
    verse("garden", None, "Round and round the gar ~den,", "We all fall DOWN!"),
    verse("puddle", "MUDDY PUDDLE!", "Round and round the pud ~dle,", "We all fall SPLASH!"),
    verse("leaves", "PAPA'S TURN!", "Round and round the leaf pile,", "We all fall CRUNCH!", voice="papa"),
    verse("snow", "SUPER SLOW...", "Round and round the snow ~man,", "We all fall FLUMP!", bpm=80),
    verse("bouncy", "FROGGY'S TURN!", "Round the bounc ~y cas ~tle,", "We all go BOING!", voice="frog", after=4.2),
    verse("ballpit", "SUPER FAST!", "Round and round the ball pit,", "We all fall PLOP!", bpm=165, voice="all", after=4.0),
    verse("garden", "SING ALONG!", "Round and round the gar ~den,", "We all fall DOWN!", voice="all", after=6.6),
    verse("garden", "SUPER SUPER FAST!", "Round and round the gar ~den,", "We all fall DOWN!", bpm=200, voice="all", after=3.6),
    verse("puddle", "PAPA'S BIG SPLASH!", "Round and round the pud ~dle,", "We all fall SPLASH!", bpm=125, voice="papa"),
    verse("bouncy", "EVERYBODY BOUNCE!", "Round the bounc ~y cas ~tle,", "We all go BOING!", bpm=140, voice="all", after=4.2),
    verse("balloons", "SURPRISE!", "Round and round with bal ~loons,", "We all fall... UP!", voice="all", after=5.0, l8="We all come DOWN!", l5="Up, up, in the sky ~y,"),
]
HOOK, MEET = 5.0, 6.5
LINES, VT, T_END = S.timeline(V, HOOK + MEET)
OUTRO = T_END + 0.3; TOTAL = OUTRO + 10.0
BCOL = [B.RAINBOW[(i * 2 + 3) % 6] for i in range(len(V))]
CH = [["C"], ["G", "C"], ["F"], ["G", "C"], ["C"], ["G", "C"], ["F"], ["G", "C"]]
PCOL = {"garden": (255, 160, 200), "puddle": (140, 95, 60), "leaves": (240, 130, 40), "snow": (255, 255, 255), "bouncy": (255, 220, 60),
        "ballpit": (45, 110, 230), "balloons": (232, 52, 52)}
WORD = {"garden": "DOWN!", "puddle": "SPLASH!", "leaves": "CRUNCH!", "snow": "FLUMP!", "bouncy": "BOING!", "ballpit": "PLOP!", "balloons": "UP?!"}

def vinfo(vi):
    ls = S.vlines(LINES, vi); L4 = ls[3]; L8 = ls[7]
    return ls, L4["starts"][3], ls[4]["t0"] + 0.2, L8["starts"][3]

# ---------------- audio ----------------
def papa_ho(n=3):
    return np.concatenate([np.concatenate([K.word([(0, "o"), (1, "o")], [(0, 230), (1, 200)], 0.2, 0.5, 9 + k), np.zeros(int(0.08 * K.SR))]) for k in range(n)])
def whoa(): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, 3)
def crunch(amp=0.5):
    rs = np.random.RandomState(4); out = np.zeros(int(0.6 * K.SR))
    for k in range(14):
        i = int(rs.uniform(0, 0.5) * K.SR); n = int(0.03 * K.SR); out[i:i + n] += rs.randn(n) * np.exp(-np.arange(n) / K.SR * 90)
    return amp * out

def fall_sfx(mix, place, D):
    mix.add(D - 0.35, S.whistle_slide(900, 250, 0.4, 0.2))
    if place in ("garden",): mix.thud(D, 0.6); mix.thud(D + 0.08, 0.4)
    if place == "puddle": mix.add(D, S.splash(1.0, 0.7))
    if place == "leaves": mix.add(D, crunch(0.6)); mix.thud(D, 0.4)
    if place == "snow": mix.poof(D, 0.7)
    if place == "bouncy":
        for k in range(3): mix.boing(D + k * 0.4, 0.4 - 0.08 * k)
    if place == "ballpit":
        for k in range(8): mix.pop(D + k * 0.05, 0.25)
    if place == "balloons": mix.add(D, S.whistle_slide(300, 1300, 1.2))
    mix.add(D + 0.3, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")

def build_audio(path):
    mix = B.Mixer(TOTAL)
    K.groove(mix, 0.1, 1.2, 60 / 110, ["C"], gain=0.6)
    mix.add(1.2, S.whistle_slide(900, 250, 0.4)); mix.add(1.55, S.splash(1.0, 0.75)); mix.add(1.7, whoa(), 0.9, mouth="papa")
    mix.add(2.3, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); K.groove(mix, 2.8, HOOK + MEET, 60 / 110, ["C", "G"], gain=0.7)
    mix.add(HOOK + 3.0, B.word_hey(), 0.8, mouth="kid")
    for vi, VV in enumerate(V):
        v0, v1, v2 = VT[vi]; beat = 60 / VV["bpm"]; ls, D, U, J = vinfo(vi); p = VV["place"]; A = v1 + 0.15
        if VV["banner"]: S.banner_sfx(mix, v0, beat)
        for L in ls: K.groove(mix, L["t0"], L["t1"], beat, CH[L["li"]], "soft" if VV["bpm"] < 100 else "bouncy", 0.8)
        S.sing_verse(mix, VV, ls, seed=vi * 43)
        fall_sfx(mix, p, D)
        for k in range(4): mix.add(ls[6]["starts"][k], S.whistle_slide(500 + 100 * k, 700 + 100 * k, 0.15, 0.08))
        if p == "balloons": mix.add(J - 0.3, S.whistle_slide(1200, 400, 1.0)); mix.thud(J + 0.6, 0.4)
        else: mix.add(J, S.whistle_slide(300, 1000, 0.4)); mix.boing(J + 0.4, 0.3)
        mix.add(J + 0.5, B.word_yay(), 0.8, mouth="kid")
        if p == "garden" and vi == 0: mix.add(A + 0.8, S.whistle_slide(800, 250, 0.4)); mix.thud(A + 1.2, 0.6); mix.add(A + 1.0, whoa(), 0.9, mouth="papa"); mix.add(A + 1.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
        if p == "puddle":
            for k in range(6): mix.add(A + 0.6 + k * 0.12, S.splash(0.25, 0.25, k))
            mix.add(A + 1.6, papa_ho(3), 0.8, mouth="papa")
        if p == "leaves": mix.add(A + 0.6, crunch(0.5)); mix.add(A + 1.2, papa_ho(2), 0.8, mouth="papa")
        if p == "snow": mix.add(A + 0.5, S.whoosh(0.4, 0.4)); mix.add(A + 0.95, S.splat(0.6)); mix.add(A + 1.1, whoa(), 0.9, mouth="papa"); mix.add(A + 1.9, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
        if p == "bouncy":
            mix.boing(A + 0.3, 0.5); mix.add(A + 0.4, S.whistle_slide(400, 1600, 0.9)); mix.add(A + 0.5, whoa(), 0.9, mouth="papa")
            mix.add(A + 1.6, S.whistle_slide(1600, 300, 0.8)); mix.thud(A + 2.4, 0.7); mix.add(A + 2.6, B.word_wow(), 0.8, mouth="kid")
        if p == "ballpit":
            for k in range(5): mix.pop(A + 0.4 + k * 0.06, 0.2)
            mix.pop(A + 2.0, 0.7); mix.add(A + 2.1, papa_ho(2), 0.8, mouth="papa"); mix.add(A + 2.3, B.word_wow(), 0.7, mouth="kid")
        if p == "garden" and vi == 6:
            for k in range(3): mix.tone(A + 2.0 + k * 0.6, K.NOTE["E6"] if k < 2 else K.NOTE["G6"], 0.15, 0.09, "glock")
            mix.add(A + 3.8, S.whistle_slide(900, 250, 0.4)); mix.thud(A + 4.2, 0.6); mix.add(A + 4.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
        if p == "garden" and vi == 7:
            for k in range(6): mix.tone(A + 0.3 + k * 0.25, K.NOTE[["C6", "G5", "E5", "C5", "G4", "C5"][k]], 0.2, 0.06, "glock")
            mix.add(A + 1.0, B.word_wow(), 0.8, mouth="kid")
        if p == "balloons": mix.pop(A + 1.0, 0.9); mix.add(A + 1.05, S.whistle_slide(1000, 250, 0.5)); mix.thud(A + 1.55, 0.6); mix.add(A + 1.7, whoa(), 0.8, mouth="papa"); mix.add(A + 2.3, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    K.groove(mix, OUTRO, TOTAL, 60 / 110, ["C", "F", "G", "C"])
    mix.add(OUTRO + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); mix.add(OUTRO + 0.7, papa_ho(3), 0.8, mouth="papa")
    mix.chime(OUTRO + 2.0, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.09)
    return mix.save(path)

MOUTH = {}

# ---------------- scenes ----------------
def make_bg(place):
    snow = place == "snow"; autumn = place == "leaves"
    img = B.gradient(W, H, (170, 200, 235) if snow else (120, 195, 250), (235, 240, 255) if snow else (215, 240, 255)); d = ImageDraw.Draw(img)
    K.cloud(d, 300, 120, 0.8); K.cloud(d, 1400, 90, 0.6)
    if not snow: K.sun(d, 1780, 130, 70, 0.3)
    hill = (250, 252, 255) if snow else ((220, 180, 90) if autumn else (150, 210, 120))
    d.ellipse([-300, 520, 1000, 900], fill=hill); d.ellipse([900, 540, 2300, 900], fill=tuple(max(0, c - 10) for c in hill))
    ground = (248, 250, 255) if snow else ((200, 170, 80) if autumn else (120, 195, 90))
    if place == "bouncy": ground = (120, 195, 90)
    d.rectangle([0, 720, W, H], fill=ground)
    if not snow: K.grass(d, W, 725, col=(170, 140, 60) if autumn else (95, 175, 75))
    if place in ("garden", "balloons"): K.flowers(d, W, 760, 1060, seed=3, n=34)
    for x in (170, 1750):
        if snow: B.pine(d, x, 760, 360)
        else:
            d.rectangle([x - 22, 520, x + 22, 760], fill=(130, 90, 60), outline=OUTL, width=5)
            col = [(240, 120, 40), (250, 190, 40), (220, 80, 50)] if autumn else [(90, 180, 80), (70, 160, 70), (110, 195, 90)]
            for k, (dx, dy, r) in enumerate([(-70, -10, 90), (70, -10, 90), (0, -90, 110)]): d.ellipse([x + dx - r, 520 + dy - r, x + dx + r, 520 + dy + r], fill=col[k], outline=OUTL, width=5)
    if place == "bouncy":   # inflatable castle behind the ring
        d.rounded_rectangle([420, 380, 1500, 900], radius=40, fill=(255, 120, 160), outline=OUTL, width=8)
        for k in range(5):
            x = 470 + k * 245; d.rounded_rectangle([x - 70, 250, x + 70, 420], radius=40, fill=[(255, 220, 60), (60, 185, 80), (45, 110, 230)][k % 3], outline=OUTL, width=7)
            d.polygon([(x - 70, 260), (x, 170), (x + 70, 260)], fill=(232, 52, 52), outline=OUTL)
        d.rounded_rectangle([380, 780, 1540, 1000], radius=50, fill=(80, 150, 240), outline=OUTL, width=8)
    if place == "puddle":
        d.ellipse([CX - 520, GY - 110, CX + 520, GY + 120], fill=(140, 95, 60), outline=OUTL, width=6)
        d.ellipse([CX - 460, GY - 80, CX + 460, GY + 90], fill=(160, 115, 75))
    if place == "leaves":
        rnd = random.Random(5)
        for k in range(260):
            x = CX + rnd.uniform(-560, 560); y = GY + rnd.uniform(-60, 130) - 40 * math.cos((x - CX) / 560 * 1.5)
            c = rnd.choice([(240, 120, 40), (250, 190, 40), (220, 80, 50), (200, 120, 50)]); r = rnd.uniform(14, 24)
            d.ellipse([x - r, y - r * 0.6, x + r, y + r * 0.6], fill=c, outline=OUTL, width=2)
    if place == "snow":
        d.ellipse([CX - 560, GY - 90, CX + 560, GY + 120], fill=(255, 255, 255), outline=(200, 210, 235), width=5)
    if place == "ballpit":
        d.rounded_rectangle([CX - 600, GY - 140, CX + 600, GY + 150], radius=30, fill=(90, 170, 240), outline=OUTL, width=8)
    return img
BGS = {p: make_bg(p) for p in ("garden", "puddle", "leaves", "snow", "bouncy", "ballpit", "balloons")}

def balls(d, front=True, t=0.0, top=GY - 80):
    rnd = random.Random(8 if front else 9)
    if front:
        d.rounded_rectangle([CX - 620, GY + 10, CX + 620, GY + 170], radius=30, fill=(255, 205, 60), outline=OUTL, width=8)
    for k in range(120 if front else 0):
        x = CX + rnd.uniform(-580, 580); y = rnd.uniform(top, GY + 20); r = 26
        d.ellipse([x - r, y - r, x + r, y + r], fill=B.RAINBOW[k % 6], outline=OUTL, width=3)

def flakes(d, t):
    rnd = random.Random(3)
    for k in range(60):
        x = (rnd.uniform(0, W) + 20 * math.sin(t + k)) % W; y = (rnd.uniform(0, H) + t * 60) % H
        d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=(255, 255, 255))

def mud(d, x, y, n=5, seed=1, s=1.0):
    rnd = random.Random(seed)
    for k in range(n):
        dx, dy, r = rnd.uniform(-60, 60) * s, rnd.uniform(-50, 50) * s, rnd.uniform(10, 22) * s
        d.ellipse([x + dx - r, y + dy - r, x + dx + r, y + dy + r], fill=(130, 85, 50))

def leafhat(d, x, y):
    rnd = random.Random(2)
    for k in range(30):
        a = rnd.uniform(math.pi, 2 * math.pi); r = rnd.uniform(0, 130)
        px, py = x + r * math.cos(a), y + r * 0.6 * math.sin(a); c = rnd.choice([(240, 120, 40), (250, 190, 40), (220, 80, 50)])
        d.ellipse([px - 22, py - 13, px + 22, py + 13], fill=c, outline=OUTL, width=2)

def balloon(d, x, y, col, t, k=0):
    bx, by = x + 8 * math.sin(t * 2 + k), y - 230
    d.line([(x, y - 20), (bx, by + 50)], fill=OUTL, width=3)
    d.ellipse([bx - 50, by - 60, bx + 50, by + 50], fill=col, outline=OUTL, width=4); d.ellipse([bx - 28, by - 42, bx - 10, by - 20], fill=(255, 255, 255))

# ---------------- dancers ----------------
KINDS = ["kid", "papa", "frog", "star"]

def ring_theta(t, vi):
    VV = V[vi]; ls, D, U, J = vinfo(vi); v0 = VT[vi][0]; w = 2 * math.pi / 7.0 * VV["bpm"] / 110
    t_stop = ls[2]["t0"] + 0.8 * (ls[2]["t1"] - ls[2]["t0"])
    tt = min(t, t_stop) - v0; th = w * max(0, tt)
    if t >= ls[4]["t0"]: th += w * clamp((min(t, ls[6]["t0"]) - ls[4]["t0"])) * 0.0
    return th

def draw_dancer(img, kind, x, y, s, t, mode, fall=0.0, side=1, km=0.0, pm=0.0, fm=0.0, extra=None):
    """mode: stand | fallen. fall 0..1 while tipping over."""
    extra = extra or {}
    if kind == "star":
        d = ImageDraw.Draw(img); r = s
        if mode == "fallen": B.star_char(d, x + side * 40, y - r * 0.6, r, side * 1.5); return (x + side * 40, y - r * 0.6)
        yy = y - r - 40 - 15 * math.sin(t * 4)
        B.star_char(d, x, yy, r, side * 1.3 * fall + 0.15 * math.sin(t * 5)); return (x, yy)
    if kind == "frog":
        if mode == "fallen": K.frog(img, x + side * 30, y + 10, s, side * 90); return (x + side * 60, y - 60)
        K.frog(img, x, y - extra.get("hop", 0), s, -side * 70 * fall); return (x, y - 120 * s / 0.42)
    mouth = km if kind == "kid" else pm
    if mode == "fallen":
        hx = x + side * (510 * s * 0.55); hy = y - 120 * s
        S.lie(img, kind, s, hx, hy, mirror=side < 0, laugh=extra.get("laugh", True) and mouth < 0.2, mouth=mouth,
              arm=extra.get("arm", 150), arm_l=extra.get("arm_l", -150), blink=False)
        return (hx, hy)
    arms = extra.get("arms", 150)
    B.put(img, kind, s, x, y, arm=arms, arm_l=-arms, mouth=max(mouth, 0.9 if extra.get("wow") else 0), laugh=extra.get("laugh", False) and mouth < 0.2,
          tilt=-side * 70 * fall + extra.get("tilt", 0), mirror=kind == "kid", brows=1 if extra.get("wow") else 0)
    return (x, B.head_y(s, y))

def frame(t):
    km = B.mouth_at(MOUTH.get("kid"), t); pm = B.mouth_at(MOUTH.get("papa"), t); fm = B.mouth_at(MOUTH.get("frog"), t)
    if t < HOOK: vi, sub = 1, "hook"
    elif t < HOOK + MEET: vi, sub = 0, "meet"
    elif t >= OUTRO: vi, sub = 8, "outro"
    else: vi, sub = S.verse_near(VT, t), "verse"
    VV = V[vi]; place = VV["place"]
    img = BGS[place].copy(); d = ImageDraw.Draw(img)
    ls, D, U, J = vinfo(vi); v0, v1, v2 = VT[vi]; A = v1 + 0.15
    L = K.line_at(ls, t) if sub == "verse" else None
    th = 0.0; fallen = False; fall = 0.0; jump = 0.0; shake = 0.0; float_up = 0.0; bounce = 0.0
    if sub == "hook":
        th = t * 1.6; D = 1.2; U = 99; J = 99
        place = "puddle"
    elif sub == "meet": th = (t - HOOK) * 0.5; D = U = J = 999
    elif sub == "outro": th = (t - OUTRO) * 0.6; D = U = J = 999
    elif t < v0: th = 0.0; D = U = J = 999
    else: th = ring_theta(t, vi)
    if t >= D:
        fall = clamp((t - D + 0.3) / 0.3)
        fallen = fall >= 1 and t < U
        if place == "bouncy" and t < U: u = t - D; bounce = 230 * math.exp(-2.2 * u) * abs(math.sin(u * 6.5))
    elif t >= D - 0.3: fall = clamp((t - D + 0.3) / 0.3)
    if t >= U: fall = 0.0; fallen = False
    if place == "balloons" and sub == "verse":
        fall = 0.0; fallen = False; bounce = 0
        float_up = ease(clamp((t - D + 0.2) / 1.2)) * (1 - ease(clamp((t - J + 0.4) / 1.0))) * 300
    if L is not None and L["li"] == 6: shake = 1.0
    if t >= J: jump = 220 * math.sin(math.pi * clamp((t - J) / 0.7)) if place != "balloons" else 0
    if L is not None and L["li"] == 2: shake = 0.4
    # after-gags
    gag = None
    if sub == "verse" and t >= A: gag = (place if not (place == "garden") else ("again" if vi == 0 else ("call" if vi == 6 else "dizzy")), t - A)
    # dancers: compute positions, sort by depth
    items = []
    for k, kind in enumerate(KINDS):
        a = th + k * math.pi / 2 + 0.5
        x, y = CX + RX * math.cos(a), GY + RY * math.sin(a)
        dep = 0.88 + 0.12 * math.sin(a)
        s = SC[kind] * dep
        side = 1 if math.cos(a) >= 0 else -1
        items.append((y, kind, x, s, side, k))
    items.sort()
    heads = {}
    if place == "ballpit": balls(d, front=False)
    for y, kind, x, s, side, k in items:
        extra = {}
        yy = y - jump - bounce - float_up + (abs(math.sin(t * 8 + k)) * 18 if (sub != "verse" or (L is not None and L["li"] in (0, 1, 4, 5))) and not fallen else 0)
        extra["tilt"] = 10 * math.sin(t * 14 + k) * shake
        extra["laugh"] = True
        extra["arms"] = 150 if (jump > 0 or float_up > 0 or shake) else 110
        mode = "fallen" if fallen else "stand"
        if place == "snow" and fallen: extra["arm"] = 100 + 50 * math.sin(t * 6); extra["arm_l"] = -100 - 50 * math.sin(t * 6)
        if place == "ballpit" and fallen: yy += 90
        # Papa-specific gags
        if kind == "papa" and gag:
            g, u = gag
            if g == "again" and u > 0.8: mode = "fallen"; extra["laugh"] = u > 1.6
            if g == "bouncy":
                k2 = clamp((u - 0.3) / 2.1); yy -= 1100 * math.sin(math.pi * k2); extra["wow"] = 0 < k2 < 1
                if k2 >= 1: extra["dizzy"] = True
            if g == "ballpit":
                if u < 2.0: mode = "hidden"
                else: yy += 120 * (1 - ease(clamp((u - 2.0) / 0.3))); extra["ball"] = True
            if g == "snow" and u > 0.95: extra["snowface"] = True; extra["wow"] = u < 1.8; extra["laugh"] = u >= 1.8
            if g == "balloons":
                k2 = clamp((u - 1.05) / 0.5); yy += 0; extra["dizzy"] = u > 1.6
        if gag and gag[0] == "dizzy": extra["tilt"] = 14 * math.sin(t * 5 + k); extra["dizzy"] = True
        if gag and gag[0] == "call" and gag[1] > 3.8 and gag[1] < 6.0: mode = "fallen"
        if place == "balloons" and float_up > 1: balloon(d, x, yy - (SC[kind] * 520 if kind in ("kid", "papa") else 60), B.RAINBOW[k * 2 % 6], t, k)
        if place == "balloons" and sub == "verse" and gag and kind != "papa" and gag[1] < 1.0 and False: pass
        if mode == "hidden": heads[kind] = (x, yy); continue
        hx, hy = draw_dancer(img, kind, x, yy, s, t, mode, fall if mode == "stand" else 1.0, side, km, pm, fm, extra); d = ImageDraw.Draw(img)
        heads[kind] = (hx, hy)
        if kind == "papa":
            if extra.get("snowface"): d.ellipse([hx - 70, hy - 40, hx + 70, hy + 70], fill=(255, 255, 255), outline=OUTL, width=4)
            if extra.get("ball"): d.ellipse([hx - 40, hy - 230, hx + 40, hy - 150], fill=(232, 52, 52), outline=OUTL, width=4)
            if gag and gag[0] == "leaves" and gag[1] > 0.6: leafhat(d, hx, hy - 110)
        if extra.get("dizzy") and kind in ("papa", "kid"):
            for j in range(3): a = t * 6 + j * 2.09; B.star(d, hx + 100 * math.cos(a), hy - 170 + 20 * math.sin(a), 16, (255, 215, 60))
        if (place == "puddle" and (t >= D or sub == "outro")) or sub == "hook" and t > 1.6:
            if kind in ("kid", "papa"): mud(d, hx, hy, 6, seed=k, s=s / 0.55)
    if place == "ballpit": balls(d, front=True, t=t)
    # papa balloon at the twist: his balloon pops
    if place == "balloons" and gag and gag[1] < 1.0 and "papa" in heads:
        hx, hy = heads["papa"]; balloon(d, hx, hy - 60, (232, 52, 52), t, 9)
    # fall particles
    if 0 <= t - D < 1.6:
        col = PCOL[place]; S.drops(d, CX, GY - 40, t - D, 40, seed=vi, spread=1.6, col=col)
    if place == "snow": flakes(d, t)
    # texts
    if 0 <= t - D < 1.8 and sub in ("verse", "hook"):
        B.bubble(d, W / 2, 330, WORD[place], PCOL[place] if place not in ("snow", "bouncy") else (45, 110, 230), pop(t - D, 0.25) * 1.1)
    if gag:
        g, u = gag
        txt = {"again": "Oops! Papa fell AGAIN!", "puddle": "Muddy Papa!", "leaves": "Leafy Papa!", "snow": "SNOWBALL!", "bouncy": "Papa! Come back!",
               "ballpit": "PEEKABOO!", "dizzy": "So dizzy!", "balloons": "POP! Ha ha!"}.get(g)
        st = {"again": 1.3, "snow": 1.0, "bouncy": 0.6, "ballpit": 2.0, "balloons": 1.0}.get(g, 0.6)
        if txt and u > st: B.bubble(d, W / 2, 330, txt, (45, 110, 230), pop(u - st, 0.3) * 0.9)
        if g == "snow" and 0.5 < u < 0.95:
            fx, fy = heads.get("frog", (CX, GY)); px_, py_ = heads.get("papa", (CX, GY)); k2 = (u - 0.5) / 0.45
            bx, by = fx + (px_ - fx) * k2, fy + (py_ - fy) * k2 - 200 * math.sin(math.pi * k2); d.ellipse([bx - 30, by - 30, bx + 30, by + 30], fill=(255, 255, 255), outline=OUTL, width=4)
        if g == "call":
            if u < 1.8: B.big_text(d, (W / 2, 260), "Can YOU fall down?", 110, (45, 110, 230), pop(u, 0.3))
            elif u < 3.8:
                n = 3 - int((u - 2.0) / 0.6) if u >= 2.0 else 3; B.big_text(d, (W / 2, 260), str(max(1, n)), 200, (250, 140, 30), 1.0)
            else: B.big_text(d, (W / 2, 260), "DOWN!", 170, (232, 52, 52), pop(u - 3.8, 0.25))
    if sub == "hook": B.rainbow_text(d, W / 2, 110, "WE ALL FALL DOWN!", 130, max(0.92, pop(t, 0.3)))
    elif sub == "meet":
        B.rainbow_text(d, W / 2, 110, "We All Fall Down!", 120, pop(t - HOOK - 0.2, 0.4))
        if t - HOOK > 2.8: B.bubble(d, W / 2, 300, "Hold hands! Let's dance!", (45, 110, 230), pop(t - HOOK - 2.8, 0.3) * 0.85)
    elif sub == "verse" and t < v0: S.banner(d, W, VV["banner"], t - (v0 - 3.0), BCOL[vi], y=250)
    if L is not None: K.karaoke(d, L, t, W, 1030, size=60)
    if sub == "outro": S.outro(img, d, W, t - OUTRO, "Great dancing! Great singing!")
    if sub == "verse": S.dots(d, len(V), vi)
    return B.cinematic(img, vignette=0.08)

def thumbnail(path):
    img = S.burst(W, H, (255, 220, 90), (255, 170, 60), 960, 620).convert("RGB"); d = ImageDraw.Draw(img)
    d.ellipse([200, 820, 1720, 1200], fill=(140, 95, 60), outline=OUTL, width=8)
    S.drops(d, 960, 860, 0.35, 50, seed=5, spread=2.0, col=(140, 95, 60))
    B.put(img, "papa", 1.05, 1350, 1150, arm=150, arm_l=-150, mouth=1.0, brows=1, tilt=18); d = ImageDraw.Draw(img)
    mud(d, 1350, B.head_y(1.05, 1150) - 40, 8, 3, 2.0)
    B.put(img, "kid", 1.0, 560, 1130, mirror=True, arm=150, arm_l=-150, laugh=True, tilt=-16); d = ImageDraw.Draw(img)
    mud(d, 560, B.head_y(1.0, 1130) - 60, 6, 5, 1.8)
    K.frog(img, 960, 980, 0.8, 25); d = ImageDraw.Draw(img)
    S.thumb_words(d, ["WE ALL", "FALL DOWN!"], 960, 10, [150, 170], [(255, 255, 255), (232, 52, 52)])
    B.bubble(d, 1680, 470, "SPLASH!", (140, 95, 60), 1.15)
    return S.thumb_save(img, path)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1), [(round(a, 1), round(c, 1)) for a, b, c in VT])
    K.main(sys.modules[__name__], "we_all_fall_down", (W, H))
