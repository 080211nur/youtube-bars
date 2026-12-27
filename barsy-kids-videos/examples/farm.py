"""Papa Barsy Had a Farm (Old MacDonald, public domain) — 2-minute animal-sounds video."""
import math, os, random, sys
import numpy as np
from PIL import Image, ImageDraw
SKILL = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts")
sys.path.insert(0, SKILL)
import barsy_lib as B

W, H = 1920, 1080
BPM = 132; BEAT = 60 / BPM; BAR = 4 * BEAT
INTRO = 2 * BAR; VERSE = 16 * BAR; OUTRO = 4 * BAR
ANIMALS = [("cow", "moo", "MOO!", (120, 90, 70)), ("pig", "oink", "OINK!", (240, 120, 150)),
           ("duck", "quack", "QUACK!", (240, 170, 30)), ("sheep", "baa", "BAA!", (140, 140, 160))]
T_OUT = INTRO + len(ANIMALS) * VERSE
TOTAL = T_OUT + OUTRO
NF = {"G4": 392.0, "A4": 440.0, "C5": 523.25, "D5": 587.33, "E5": 659.25}

def lines_for(animal, snd):
    S_ = snd
    A = "an" if snd[0] in "aeiou" else "a"
    return [
        [("C5", 1, "Pa", "s"), ("C5", 1, "~pa", "s"), ("C5", 1, "Bar", "s"), ("G4", 1, "~sy", "s"), ("A4", 1, "had", "s"), ("A4", 1, "a", "s"), ("G4", 2, "farm,", "s")],
        [("E5", 1, "E-", "e"), ("E5", 1, "I-", "e"), ("D5", 1, "E-", "e"), ("D5", 1, "I-", "e"), ("C5", 3, "O!", "e")],
        [("G4", 1, "And", "s"), ("C5", 1, "on", "s"), ("C5", 1, "his", "s"), ("C5", 1, "farm", "s"), ("G4", 1, "he", "s"), ("A4", 1, "had", "s"), ("A4", 1, "a", "s"), ("G4", 2, animal + ",", "r")],
        [("E5", 1, "E-", "e"), ("E5", 1, "I-", "e"), ("D5", 1, "E-", "e"), ("D5", 1, "I-", "e"), ("C5", 3, "O!", "e")],
        [("G4", .5, "With", "s"), ("G4", .5, A, "s"), ("C5", 1, S_, "x"), ("C5", 1, S_, "x"), ("C5", 1, "here,", "s"),
         ("G4", .5, "and", "s"), ("G4", .5, A, "s"), ("C5", 1, S_, "x"), ("C5", 1, S_, "x"), ("C5", 1, "there,", "s")],
        [("C5", .5, "here", "s"), ("C5", .5, A, "s"), ("C5", 1, S_ + ",", "x"), ("C5", .5, "there", "s"), ("C5", .5, A, "s"), ("C5", 1, S_ + ",", "x"),
         ("C5", .5, "ev", "s"), ("C5", .5, "~ery", "s"), ("C5", .5, "~where", "s"), ("C5", .5, A, "s"), ("C5", 1, S_, "x"), ("C5", 1, S_ + "!", "x")],
        [("C5", 1, "Pa", "s"), ("C5", 1, "~pa", "s"), ("C5", 1, "Bar", "s"), ("G4", 1, "~sy", "s"), ("A4", 1, "had", "s"), ("A4", 1, "a", "s"), ("G4", 2, "farm,", "s")],
        [("E5", 1, "E-", "e"), ("E5", 1, "I-", "e"), ("D5", 1, "E-", "e"), ("D5", 1, "I-", "e"), ("C5", 5, "O!", "e")],
    ]

NOTES = []   # dicts: t, f, dur, v, line, idx, tok, kind
LINE_START = {}
for v, (an, snd, _, _) in enumerate(ANIMALS):
    b = 0.0
    for li, line in enumerate(lines_for(an, snd)):
        LINE_START[(v, li)] = INTRO + v * VERSE + b * BEAT
        for ni, (nt, dl, tok, kind) in enumerate(line):
            NOTES.append(dict(t=INTRO + v * VERSE + b * BEAT, f=NF[nt], dur=dl * BEAT, v=v, line=li, idx=ni, tok=tok, kind=kind))
            b += dl
assert abs(b - 64) < 1e-6, b
REVEAL = [next(n["t"] for n in NOTES if n["v"] == v and n["kind"] == "r") for v in range(4)]
SOUNDS = [n for n in NOTES if n["kind"] == "x"]
EIO = [n for n in NOTES if n["kind"] == "e"]
YOURTURN = [LINE_START[(v, 3)] + 5 * BEAT for v in range(4)]   # during the long "O" of line 4

# ---------------- animal sounds (formant synthesis) ----------------
def animal_sound(kind, dur):
    rnd = np.random.RandomState(int(dur * 1000) % 97)
    if kind == "moo":
        return B.kid_voice([(0, "u"), (0.35, "o"), (1, "u")], [(0, 125), (0.3, 140), (1, 95)], max(0.3, dur * 0.95), 0.7, 11)
    if kind == "oink":
        v = B.kid_voice([(0, "e"), (1, "i")], [(0, 320), (1, 260)], 0.18, 0.55, 12)
        g = np.random.RandomState(3).randn(len(v)) * 0.15 * np.exp(-np.arange(len(v)) / B.SR * 30)
        return np.concatenate([v + g, np.zeros(int(0.02 * B.SR)), v * 0.8])[: int(max(dur, 0.4) * B.SR)]
    if kind == "quack":
        v = B.kid_voice([(0, "a"), (0.6, "a"), (1, "o")], [(0, 520), (0.5, 470), (1, 360)], 0.22, 0.6, 13)
        n = len(v); tt = np.arange(n) / B.SR
        return v * (0.7 + 0.3 * np.sign(np.sin(2 * np.pi * 90 * tt)))
    # baa: bleat with tremolo
    v = B.kid_voice([(0, "a"), (0.7, "e"), (1, "e")], [(0, 360), (1, 330)], max(0.4, dur), 0.6, 14)
    tt = np.arange(len(v)) / B.SR
    return v * (0.65 + 0.35 * np.sin(2 * np.pi * 9 * tt))

EIO_VOWELS = {"E-": [(0, "i"), (1, "i")], "I-": [(0, "a"), (0.55, "a"), (1, "i")], "O!": [(0, "o"), (0.7, "o"), (1, "u")]}

def build_audio(path):
    mix = B.Mixer(TOTAL)
    chords = {"C": [130.81, 164.81, 196.0], "F": [174.61, 220.0, 261.63], "G": [196.0, 246.94, 293.66]}
    def chord_at(t):
        if t < INTRO or t >= T_OUT: return ["C", "F", "G", "C"][int(t // BAR) % 4]
        bar = int(((t - INTRO) % VERSE) // BAR)
        return ["C", "C", "G", "C", "C", "C", "G", "C", "C", "C", "C", "G", "C", "C", "G", "C"][bar]
    nb = int(TOTAL / BEAT) + 1
    for b in range(nb):
        st = b * BEAT; ch = chord_at(st + 0.01)
        if b % 2 == 0:
            mix.kick(st, 0.45); mix.tone(st, chords[ch][0] / 2, BEAT * 0.9, 0.32, "bass")
        else:
            mix.snare(st, 0.18); mix.tone(st, chords[ch][2] / 2, BEAT * 0.9, 0.25, "bass")
            for j, f in enumerate(chords[ch]): mix.tone(st + j * 0.012, f * 2, BEAT * 0.5, 0.05, "pluck")   # banjo-ish strum
        mix.hat(st + BEAT / 2, 0.06)
    for n in NOTES:
        mix.tone(n["t"], n["f"], n["dur"] + 0.25, 0.15 if n["kind"] != "x" else 0.08, "toy")
        mix.tone(n["t"], n["f"] * 2, n["dur"], 0.03, "glock")
        if n["kind"] == "e":   # kids sing E-I-E-I-O
            for vv in range(2):
                sig = B.kid_voice(EIO_VOWELS[n["tok"]], [(0, n["f"] * (1 + 0.004 * vv)), (1, n["f"] * (1 + 0.004 * vv))],
                                  max(0.2, min(n["dur"], 1.4) * 0.92), 0.32 if vv == 0 else 0.2, int(n["t"] * 50) + vv)
                mix.add(n["t"] + 0.01 * vv, sig, mouth="kid" if vv == 0 else None)
        if n["kind"] == "x":
            mix.add(n["t"], animal_sound(ANIMALS[n["v"]][1], n["dur"]), 1.0, mouth="animal")
    # intro: knock knock + rattle
    for k in range(4): mix.thud(0.15 + k * 0.32 + (0.15 if k >= 2 else 0), 0.5)
    mix.chime(INTRO - 1.6, amp=0.08)
    for v in range(4):
        # drumroll on "and on his farm he had a..."
        ls = LINE_START[(v, 2)]
        for k in range(int((REVEAL[v] - ls) / 0.06)): mix.snare(ls + k * 0.06, 0.05 + 0.1 * k * 0.06 / (REVEAL[v] - ls))
        mix.thud(REVEAL[v], 0.7); mix.pop(REVEAL[v] + 0.05, 0.4); mix.chime(REVEAL[v] + 0.1, (1046.5, 1318.5, 1568.0, 2093.0), 0.09)
        mix.add(YOURTURN[v], B.load_clip("your_turn"), mouth="barsy")
    # outro: everyone at once, hat flies, frog plop, laugh
    for k, (_, snd, _, _) in enumerate(ANIMALS):
        for j in range(3): mix.add(T_OUT + 0.1 + j * 0.45 + k * 0.11, animal_sound(snd, 0.35), 0.8)
    mix.sweep(T_OUT + BAR, 0.9, 400, 1400, 0.18)
    mix.boing(T_OUT + BAR + 0.9, 0.3); mix.thud(T_OUT + BAR * 1.55, 0.5)
    mix.add(T_OUT + 2 * BAR, B.load_clip("ha_ha_ha"), mouth="barsy")
    for k in range(6): mix.clap(T_OUT + 2 * BAR + 0.3 + k * 0.22, 0.35)
    mix.chime(T_OUT + 3 * BAR, (523.25, 659.25, 783.99, 1046.5), 0.11)
    return mix.save(path)

MOUTH = {}

# ---------------- drawing: farm ----------------
def make_farm():
    img = B.gradient(W, H, (120, 200, 250), (215, 240, 255)); d = ImageDraw.Draw(img)
    d.ellipse([90, 60, 250, 220], fill=(255, 215, 60), outline=(240, 160, 30), width=6)
    for cx, cy, r in [(520, 150, 55), (590, 125, 70), (660, 150, 55), (1550, 110, 50), (1620, 90, 65), (1690, 110, 50)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255))
    d.ellipse([-400, 560, 1100, 1100], fill=(140, 205, 110)); d.ellipse([800, 540, 2400, 1100], fill=(125, 195, 95))
    d.rectangle([0, 860, W, H], fill=(110, 185, 80))
    # fence
    for x in range(0, W, 120):
        d.rectangle([x + 40, 760, x + 62, 880], fill=(235, 220, 190), outline=B.OUTL, width=3)
    d.rectangle([0, 785, W, 800], fill=(235, 220, 190), outline=B.OUTL, width=3); d.rectangle([0, 830, W, 845], fill=(235, 220, 190), outline=B.OUTL, width=3)
    # hay bales
    for hx in (1700, 1820):
        d.rounded_rectangle([hx - 70, 820, hx + 70, 920], radius=18, fill=(240, 205, 100), outline=B.OUTL, width=5)
        for k in range(4): d.line([(hx - 55 + k * 35, 830), (hx - 60 + k * 35, 910)], fill=(210, 170, 70), width=4)
    rnd = random.Random(2)
    for _ in range(90):
        x, y = rnd.randint(0, W), rnd.randint(900, H)
        d.line([(x, y), (x - 6, y - 16)], fill=(90, 160, 60), width=4); d.line([(x, y), (x + 6, y - 14)], fill=(90, 160, 60), width=4)
    for _ in range(18):
        x, y = rnd.randint(0, W), rnd.randint(910, H - 10); c = rnd.choice([(255, 255, 255), (255, 220, 60), (255, 140, 170)])
        for a in range(5):
            ang = a * 1.2566; d.ellipse([x + 10 * math.cos(ang) - 7, y + 10 * math.sin(ang) - 7, x + 10 * math.cos(ang) + 7, y + 10 * math.sin(ang) + 7], fill=c)
    return img
FARM = make_farm()
BX = 1350   # barn centre
def barn(d, t, open_k=0.0, rattle=0.0, eyes=False):
    sx = rattle * 6 * math.sin(t * 60)
    d.polygon([(BX - 330, 470), (BX, 240), (BX + 330, 470)], fill=(170, 40, 40), outline=B.OUTL)
    d.line([(BX - 330, 470), (BX, 240), (BX + 330, 470)], fill=(255, 255, 255), width=14)
    d.rectangle([BX - 300, 460, BX + 300, 900], fill=(200, 50, 50), outline=B.OUTL, width=6)
    d.ellipse([BX - 55, 320, BX + 55, 430], fill=(60, 40, 40) if eyes else (255, 240, 200), outline=(255, 255, 255), width=10)
    if eyes and (t % 1.4) > 0.12:
        for ex in (-20, 20): d.ellipse([BX + ex - 10, 365, BX + ex + 10, 389], fill=(255, 255, 255)); d.ellipse([BX + ex - 4, 372, BX + ex + 4, 384], fill=(20, 20, 20))
    # door opening
    d.rectangle([BX - 150, 560, BX + 150, 900], fill=(60, 40, 40), outline=B.OUTL, width=5)
    w = 150 * (1 - 0.88 * open_k)
    for side in (-1, 1):
        x0 = BX - 150 if side < 0 else BX + 150 - w
        x0 += sx * side
        d.rectangle([x0, 560, x0 + w, 900], fill=(200, 50, 50), outline=(255, 255, 255), width=8)
        if w > 30:
            d.line([(x0 + 8, 568), (x0 + w - 8, 892)], fill=(255, 255, 255), width=8); d.line([(x0 + w - 8, 568), (x0 + 8, 892)], fill=(255, 255, 255), width=8)

def animal(d, kind, cx, feet, s, mouth=0.0, t=0.0, blink=False):
    O = B.OUTL; lw = max(3, int(6 * s))
    def E(x0, y0, x1, y1, **kw): d.ellipse([cx + x0 * s, feet + y0 * s, cx + x1 * s, feet + y1 * s], **kw)
    if kind == "sheep":
        for (x, y, r) in [(-110, -150, 70), (110, -150, 70), (-60, -210, 75), (60, -210, 75), (0, -140, 90), (-120, -90, 55), (120, -90, 55), (0, -80, 80)]:
            E(x - r, y - r, x + r, y + r, fill=(250, 250, 252), outline=O, width=lw)
        for x in (-60, 60): d.rectangle([cx + (x - 16) * s, feet - 40 * s, cx + (x + 16) * s, feet], fill=(70, 70, 80))
        hx, hy, hr = 0, -300, 95
        E(-150, -330, -70, -290, fill=(70, 70, 85), outline=O, width=lw); E(70, -330, 150, -290, fill=(70, 70, 85), outline=O, width=lw)
        E(hx - 75, hy - hr, hx + 75, hy + hr, fill=(85, 85, 100), outline=O, width=lw)
        for (x, y, r) in [(-40, -390, 38), (0, -405, 42), (40, -390, 38)]: E(x - r, y - r, x + r, y + r, fill=(250, 250, 252), outline=O, width=lw)
        face = (255, 255, 255)
    elif kind == "duck":
        E(-130, -260, 130, 0, fill=(255, 215, 60), outline=O, width=lw)
        E(-170, -190, -90, -80, fill=(250, 200, 40), outline=O, width=lw); E(90, -190, 170, -80, fill=(250, 200, 40), outline=O, width=lw)
        for x in (-50, 50): E(x - 45, -20, x + 45, 15, fill=(250, 140, 30), outline=O, width=lw)
        hx, hy, hr = 0, -330, 110
        E(hx - hr, hy - hr, hx + hr, hy + hr, fill=(255, 220, 70), outline=O, width=lw)
        face = (40, 40, 50)
    else:
        body = (250, 250, 250) if kind == "cow" else (250, 180, 195)
        E(-140, -270, 140, 0, fill=body, outline=O, width=lw)
        if kind == "cow":
            E(-120, -200, -30, -110, fill=(60, 50, 50)); E(40, -150, 120, -60, fill=(60, 50, 50))
            E(-20, -50, 20, -20, fill=(255, 210, 60), outline=O, width=3)  # bell
        for x in (-80, 80): E(x - 40, -30, x + 40, 10, fill=(70, 60, 60) if kind == "cow" else (230, 140, 160), outline=O, width=lw)
        hx, hy, hr = 0, -350, 120
        if kind == "cow":
            E(-150, -420, -80, -380, fill=(255, 225, 140), outline=O, width=lw); E(80, -420, 150, -380, fill=(255, 225, 140), outline=O, width=lw)
            E(-200, -390, -110, -350, fill=body, outline=O, width=lw); E(110, -390, 200, -350, fill=body, outline=O, width=lw)
        else:
            d.polygon([(cx - 110 * s, feet - 420 * s), (cx - 40 * s, feet - 450 * s), (cx - 70 * s, feet - 370 * s)], fill=(240, 140, 165), outline=O)
            d.polygon([(cx + 110 * s, feet - 420 * s), (cx + 40 * s, feet - 450 * s), (cx + 70 * s, feet - 370 * s)], fill=(240, 140, 165), outline=O)
        E(hx - hr, hy - hr, hx + hr, hy + hr, fill=body, outline=O, width=lw)
        if kind == "cow": E(-100, -460, -20, -400, fill=(60, 50, 50))
        face = (40, 40, 50)
    # eyes
    ey = hy - 25
    for ex in (-40, 40):
        if blink: d.arc([cx + (ex - 18) * s, feet + (ey - 10) * s, cx + (ex + 18) * s, feet + (ey + 12) * s], 20, 160, fill=O, width=lw)
        else:
            E(ex - 18, ey - 22, ex + 18, ey + 22, fill=(255, 255, 255), outline=O, width=max(2, lw - 2))
            E(ex - 10, ey - 12, ex + 10, ey + 12, fill=(30, 30, 40)); E(ex - 2, ey - 9, ex + 6, ey - 1, fill=(255, 255, 255))
    for ex in (-70, 70): E(ex - 22, ey + 30, ex + 22, ey + 48, fill=(255, 150, 170))
    # mouths
    if kind == "duck":
        op = 30 * mouth
        E(-70, hy + 20 - op * 0.3, 70, hy + 60 - op * 0.3, fill=(250, 140, 30), outline=O, width=lw)
        E(-62, hy + 45 + op * 0.6, 62, hy + 75 + op, fill=(240, 120, 20), outline=O, width=lw)
    elif kind in ("cow", "pig"):
        sc = (255, 190, 200) if kind == "cow" else (245, 150, 175)
        E(-75, hy + 15, 75, hy + 95, fill=sc, outline=O, width=lw)
        for nx in (-28, 28): E(nx - 10, hy + 35, nx + 10, hy + 60, fill=(120, 60, 70))
        if mouth > 0.1: E(-30, hy + 75, 30, hy + 75 + 50 * mouth, fill=(150, 40, 60), outline=O, width=max(2, lw - 2))
    else:
        if mouth > 0.1: E(-28, hy + 30, 28, hy + 30 + 55 * mouth, fill=(150, 40, 60), outline=O, width=max(2, lw - 2))
        else: d.arc([cx - 25 * s, feet + (hy + 20) * s, cx + 25 * s, feet + (hy + 50) * s], 20, 160, fill=(255, 255, 255), width=lw)

def straw_hat(d, x, y, s, rot=0.0):
    L = Image.new("RGBA", (int(460 * s) + 4, int(220 * s) + 4), (0, 0, 0, 0)); hd = ImageDraw.Draw(L)
    w, h = L.size
    hd.ellipse([2, h * 0.55, w - 2, h - 2], fill=(235, 200, 110), outline=B.OUTL, width=max(3, int(6 * s)))
    hd.rounded_rectangle([w * 0.25, 6, w * 0.75, h * 0.8], radius=int(60 * s), fill=(240, 210, 120), outline=B.OUTL, width=max(3, int(6 * s)))
    hd.rectangle([w * 0.25 + 4, h * 0.55, w * 0.75 - 4, h * 0.68], fill=(232, 52, 52))
    if abs(rot) > 0.5: L = L.rotate(rot, resample=Image.BICUBIC, expand=True)
    return L

# ---------------- frame ----------------
PAPA = dict(x=330, feet=960, s=0.95); KID = dict(x=730, feet=968, s=0.78)
SLOTS = [(1760, 905, 0.42), (1885, 905, 0.42), (1640, 915, 0.42)]
EIO_X = [1110, 1230, 1350, 1470, 1590]

def recent(lst, t, win):
    best = None
    for n in lst:
        if 0 <= t - n["t"] < win: best = n
    return best

def frame(t):
    img = FARM.copy(); d = ImageDraw.Draw(img)
    beat_b = abs(math.sin(math.pi * t / BEAT))
    in_song = INTRO <= t < T_OUT
    v = int((t - INTRO) // VERSE) if in_song else (-1 if t < INTRO else 4)
    # barn state
    open_k, rattle, eyes = 0.0, 0.0, False
    if t < INTRO: rattle = 1.0 if (t % 0.64) < 0.3 else 0.0; eyes = True
    elif in_song:
        ls = LINE_START[(v, 2)]; rv = REVEAL[v]
        if ls <= t < rv: rattle = 1.0; eyes = True
        if t >= rv: open_k = clamp01((t - rv) / 0.2) * (1 - clamp01((t - (INTRO + (v + 1) * VERSE - 1.0)) / 0.8))
    barn(d, t, open_k, rattle, eyes)
    star_y = 200 + 15 * math.sin(t * 2.5)
    B.star_char(d, 1810, star_y - 60, 62, 0.2 * math.sin(t * 3))
    # lineup of earlier animals
    upto = v if 0 <= v < 4 else (0 if v < 0 else 4)
    for k in range(min(upto, 3) if v < 4 else 0):
        sx, sy, ss = SLOTS[k]
        x = recent(SOUNDS, t, 0.3)
        animal(d, ANIMALS[k][0], sx, sy - beat_b * 8, ss, blink=(t + k) % 3 < 0.12)
    # current animal
    am = 0.0
    if in_song and t >= REVEAL[v]:
        an = ANIMALS[v][0]
        k = clamp01((t - REVEAL[v]) / 0.5)
        jump = 160 * math.sin(math.pi * k) if k < 1 else 0
        sn = recent(SOUNDS, t, 0.32)
        if sn and sn["v"] == v:
            am = 1.0 - (t - sn["t"]) / 0.32; jump += 40 * am
        end_t = INTRO + (v + 1) * VERSE
        if t > end_t - 1.0 and v < 3:   # walk to its slot
            q = clamp01((t - (end_t - 1.0)) / 0.9); sx, sy, ss = SLOTS[min(v, 2)]
            animal(d, an, BX + (sx - BX) * q, 960 + (sy - 960) * q - beat_b * 10, 1.0 + (ss - 1.0) * q, am, t)
        else:
            animal(d, an, BX, 960 - jump - beat_b * 10, 1.0 * (0.4 + 0.6 * B.pop(t - REVEAL[v], 0.5)) if k < 1 else 1.0, am, t, blink=(t % 3.1) < 0.12)
    # characters
    sing = 0.0
    n = recent(NOTES, t, 0.3)
    if n and n["kind"] in ("s", "e"): sing = 0.55 * math.exp(-(t - n["t"]) * 6)
    kid_m = max(B.mouth_at(MOUTH.get("barsy"), t), B.mouth_at(MOUTH.get("kid"), t) * 0.9, sing)
    papa_m = max(B.mouth_at(MOUTH.get("kid"), t) * 0.7, sing * 0.8)
    pk = dict(arm=25 + 10 * math.sin(t * 6), mouth=papa_m, brows=1)
    kk = dict(arm=25 + 10 * math.sin(t * 6), mouth=kid_m)
    sn = recent(SOUNDS, t, 0.3)
    if sn: pk.update(mouth=0.8); kk.update(mouth=0.8)
    if t < INTRO: kk.update(arm=110, look=(14, -6)); pk.update(arm=110, look=(14, -6))
    if in_song and LINE_START[(v, 2)] <= t < REVEAL[v]: kk.update(look=(16, -4), arm=-62, arm_l=62, left_front=True); pk.update(look=(16, -4))
    if in_song and REVEAL[v] <= t < REVEAL[v] + 0.9: kk.update(arm=160, arm_l=-160, laugh=True); pk.update(arm=150, arm_l=-150, mouth=0.8)
    if in_song and 0 <= t - YOURTURN[v] < 1.6: kk.update(arm=125, look=(0, 0))
    hat_off = False; frog_head = False; laugh_all = False
    if t >= T_OUT:
        te = t - T_OUT
        laugh_all = te > 2 * BAR
        hat_off = te > BAR
        frog_head = te > BAR * 1.55
        kk.update(arm=150 + 12 * math.sin(t * 9), arm_l=-150, laugh=laugh_all or te < BAR); pk.update(arm=150, laugh=laugh_all, mouth=0.9 if BAR < te < 2 * BAR else 0.0, brows=1)
    B.put(img, "papa", PAPA["s"], PAPA["x"], PAPA["feet"] - beat_b * 8, **pk)
    d = ImageDraw.Draw(img)
    head_top = PAPA["feet"] - beat_b * 8 - (900 - 160) * PAPA["s"]
    if not hat_off:
        hl = straw_hat(d, 0, 0, PAPA["s"]); img.paste(hl, (int(PAPA["x"] - hl.width / 2), int(head_top - hl.height * 0.45)), hl)
    else:
        q = clamp01((t - T_OUT - BAR) / 0.9)
        hl = straw_hat(d, 0, 0, PAPA["s"], rot=q * 720)
        hx = PAPA["x"] + 500 * q; hy = head_top - 700 * math.sin(math.pi * q * 0.9) - hl.height * 0.45
        if q < 1: img.paste(hl, (int(hx - hl.width / 2), int(hy)), hl)
    B.put(img, "kid", KID["s"], KID["x"], KID["feet"] - beat_b * 10, mirror=True, **kk)
    d = ImageDraw.Draw(img)
    # frog
    if frog_head:
        fl = B.frog_img(0.75); img.paste(fl, (int(PAPA["x"] - fl.width / 2), int(head_top - fl.height * 0.75)), fl)
    else:
        fj = abs(math.sin(t * 3.3)) * 30
        if t >= T_OUT + 1.0 * BAR:   # super jump toward papa's head
            q = clamp01((t - T_OUT - BAR) / (0.55 * BAR)); x0, y0 = 960, 900
            fx = x0 + (PAPA["x"] - x0) * q; fy = y0 + (head_top - 40 - y0) * q - 500 * math.sin(math.pi * q)
            fl = B.frog_img(0.75, q * 540); img.paste(fl, (int(fx - fl.width / 2), int(fy - fl.height / 2)), fl)
        else:
            fl = B.frog_img(0.62); img.paste(fl, (int(960 - fl.width / 2), int(900 - fj - fl.height / 2)), fl)
    d = ImageDraw.Draw(img)
    # E-I-E-I-O letters
    if in_song:
        en = [n for n in EIO if n["v"] == v and n["t"] <= t]
        if en:
            last = en[-1]; group = [n for n in EIO if n["v"] == v and n["line"] == last["line"]]
            if t < group[-1]["t"] + group[-1]["dur"] - 0.1:
                for i, n in enumerate(group):
                    if n["t"] <= t:
                        s = B.pop(t - n["t"], 0.3)
                        B.big_text(d, (EIO_X[i], 140 - 25 * abs(math.sin((t - n["t"]) * 5)) * (i == len([g for g in group if g["t"] <= t]) - 1)),
                                   n["tok"].strip("-!"), 110, B.RAINBOW[i % 6], s)
        # who's in the barn
        if LINE_START[(v, 2)] <= t < REVEAL[v]:
            B.bubble(d, BX, 170, "Who's in the barn?", (150, 75, 200), 0.85 * B.pop(t - LINE_START[(v, 2)], 0.3))
        if REVEAL[v] <= t < REVEAL[v] + 0.85:
            B.big_text(d, (BX, 160), ANIMALS[v][0].upper() + "!", 150, ANIMALS[v][3], B.pop(t - REVEAL[v], 0.3))
        if 0 <= t - YOURTURN[v] < 1.9:
            B.big_text(d, (600, 80), f"What does the {ANIMALS[v][0]} say?", 62, (232, 52, 52), B.pop(t - YOURTURN[v], 0.3))
            k2 = t - YOURTURN[v]
            for j in range(3):
                filled = k2 > 0.7 + j * 0.35
                d.ellipse([600 - 90 + j * 90 - 22, 150 - 22, 600 - 90 + j * 90 + 22, 150 + 22], fill=(60, 185, 80) if filled else (255, 255, 255), outline=B.OUTL, width=5)
        if sn and sn["v"] == v:
            side = 1 if (SOUNDS.index(sn) % 2 == 0) else -1
            B.bubble(d, BX + side * 280, 380, ANIMALS[v][2], ANIMALS[v][3], B.pop(t - sn["t"], 0.2))
        # karaoke
        li = max(k for k in range(8) if LINE_START[(v, k)] <= t + 0.15)
        notes = [n for n in NOTES if n["v"] == v and n["line"] == li]
        B.karaoke_line(d, W, 1015, [n["tok"] for n in notes], [n["t"] for n in notes], t, hi=ANIMALS[v][3] if li in (4, 5) else (232, 52, 52))
    elif t < INTRO:
        if t < INTRO - 1.5:
            B.big_text(d, (BX, 150), "Who's in the barn?", 100, (150, 75, 200), max(0.85, B.pop(t, 0.3)))
        else:
            B.rainbow_text(d, W / 2, 140, "Papa Barsy's Farm!", 120, B.pop(t - (INTRO - 1.5), 0.4))
    else:
        te = t - T_OUT
        if te < BAR:
            B.rainbow_text(d, W / 2, 150, "ALL TOGETHER!", 130, B.pop(te, 0.3))
            for k, (an, _, txt, col) in enumerate(ANIMALS):
                B.bubble(d, 300 + k * 440, 380 + 40 * (k % 2), txt, col, B.pop(te - k * 0.11, 0.25) * 0.9)
        elif te < 2 * BAR:
            if frog_head: B.big_text(d, (PAPA["x"] + 260, 220), "PLOP!", 130, (60, 185, 80), B.pop(t - T_OUT - BAR * 1.55, 0.2))
            else: B.big_text(d, (W / 2, 150), "Uh-oh!", 120, (232, 52, 52), B.pop(te - BAR, 0.3))
        else:
            B.rainbow_text(d, 1150, 150, "HA HA HA!", 130, B.pop(te - 2 * BAR, 0.4))
            B.subscribe_button(d, 1150, 290, B.pop(te - 3 * BAR, 0.4))
    # all animals in the finale stand in front
    if t >= T_OUT:
        pass
    return img

def clamp01(x): return max(0.0, min(1.0, x))

def finale_animals(img, t):
    d = ImageDraw.Draw(img)
    te = t - T_OUT
    for k, (an, snd, txt, col) in enumerate(ANIMALS):
        j = abs(math.sin(te * 7 + k)) * (50 if te < BAR or te > 2 * BAR else 10)
        animal(d, an, 1050 + k * 230, 975 - j, 0.55, mouth=0.9 if te < BAR and (te * 4 + k) % 1 < 0.5 else 0.0, t=t)

_frame_base = frame
def frame(t):  # noqa: F811 — wrap to add finale animals over everything except text
    img = _frame_base(t)
    if t >= T_OUT:
        # redraw finale lineup (front row) — barn doors closed behind them
        finale_animals(img, t)
    return img

def thumbnail(path):
    img = FARM.copy(); d = ImageDraw.Draw(img)
    barn(d, 0, 1.0)
    animal(d, "cow", BX, 960, 1.05, 0.9, 0)
    B.put(img, "papa", 0.95, 330, 960, arm=150, arm_l=-150, laugh=True)
    head_top = 960 - (900 - 160) * 0.95
    hl = straw_hat(d, 0, 0, 0.95); img.paste(hl, (int(330 - hl.width / 2), int(head_top - hl.height * 0.45)), hl)
    B.put(img, "kid", 0.78, 730, 968, mirror=True, arm=160, arm_l=-160, laugh=True)
    d = ImageDraw.Draw(img)
    B.bubble(d, BX + 300, 330, "MOO!", (120, 90, 70), 1.4)
    B.rainbow_text(d, W / 2, 140, "OLD MACDONALD!", 160)
    img.resize((1280, 720), Image.LANCZOS).save(path, quality=92)

if __name__ == "__main__":
    out, mode = sys.argv[1], sys.argv[2]
    here = os.path.dirname(os.path.abspath(__file__))
    wav = os.path.join(here, "farm_audio.wav")
    if mode != "preview" or not os.path.exists(wav + ".mouth.npz"): build_audio(wav)
    MOUTH.update(B.load_mouth(wav))
    if mode == "preview":
        ts = [float(x) for x in sys.argv[3].split(",")]
        ims = [frame(x).resize((640, 360)) for x in ts]
        c = Image.new("RGB", (1280, 360 * ((len(ims) + 1) // 2)), "white")
        for i, im in enumerate(ims): c.paste(im, ((i % 2) * 640, (i // 2) * 360))
        c.save(os.path.join(here, "farm_prev.jpg")); thumbnail(os.path.join(here, "farm_thumb.jpg"))
    else:
        B.render_video(frame, TOTAL, wav, os.path.join(out, "old_macdonald_barsy.mp4"), size=(W, H))
        thumbnail(os.path.join(out, "thumbnail_farm.jpg"))
        print("done", TOTAL)
