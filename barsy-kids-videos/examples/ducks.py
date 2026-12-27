"""Five Little Ducks (public domain) — soft-3D style counting song with Barsy, Papa, Mama Duck and a Froggy twist."""
import math, os, random, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
import barsy_lib as B

B.SOFT3D = True
B.OUTL = (118, 104, 135)
O = B.OUTL
W, H = 1920, 1080
BPM = 108; BEAT = 60 / BPM; VLEN = 32 * BEAT
INTRO = 5.0; NV = 6; T_OUT = INTRO + NV * VLEN; TOTAL = T_OUT + 8.0
NUM = ["five", "four", "three", "two", "one", "none"]
NF = {"C4": 261.63, "D4": 293.66, "E4": 329.63, "F4": 349.23, "G4": 392.0, "A4": 440.0, "B4": 493.88, "C5": 523.25}

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(t): return B.ease(t)

# ---------------- song ----------------
def verse_lines(v):
    if v < 5:
        n = 5 - v; w = NUM[v].capitalize(); ducks = "ducks" if n > 1 else "duck"
        l1 = [(w, "G4", 1), ("lit", "E4", .5), ("~tle", "E4", .5), (ducks, "F4", 1), ("went", "D4", 1), ("out", "D4", 1), ("one", "C4", 1), ("day,", "E4", 2)]
        if v < 4:
            back = NUM[v + 1]; bd = "ducks" if 5 - v - 1 > 1 else "duck"
            l4 = [("But", "G4", .5), ("on", "A4", .5), ("~ly", "G4", 1), (back, "F4", 1), ("lit", "E4", 1), ("~tle", "D4", .5), (bd, "C4", .5), ("came", "D4", 1), ("back.", "C4", 2)]
        else:
            l4 = [("But", "G4", .5), ("none", "A4", .5), ("of", "G4", .5), ("the", "G4", .5), ("five", "F4", 1), ("lit", "E4", .5), ("~tle", "D4", .5), ("ducks", "C4", 1), ("came", "D4", 1), ("back.", "C4", 2)]
        q = "quack,"
    else:
        l1 = [("Sad", "G4", 1), ("mo", "E4", .5), ("~ther", "E4", .5), ("duck", "F4", 1), ("went", "D4", 1), ("out", "D4", 1), ("one", "C4", 1), ("day,", "E4", 2)]
        l4 = [("And", "G4", .5), ("all", "A4", .5), ("of", "G4", .5), ("the", "G4", .5), ("five", "F4", 1), ("lit", "E4", .5), ("~tle", "D4", .5), ("ducks", "C4", 1), ("came", "D4", 1), ("back!", "C5", 2)]
        q = "QUACK!"
    l2 = [("O", "C4", 1), ("~ver", "E4", .5), ("the", "G4", .5), ("hill", "C5", 2), ("and", "A4", 1), ("far", "G4", .5), ("a", "F4", .5), ("~way.", "E4", 2)]
    l3 = [("Mo", "F4", 1), ("~ther", "F4", .5), ("duck", "A4", .5), ("said", "A4", 1), (q, "G4", 1), (q, "G4", 1), (q, "G4", 1), (q.rstrip(",") + ("," if v < 5 else ""), "G4", 2)]
    return [l1, l2, l3, l4]

NOTES = []
for v in range(NV):
    t0 = INTRO + v * VLEN; b = 0.0
    for li, line in enumerate(verse_lines(v)):
        for i, (tok, nt, dl) in enumerate(line):
            NOTES.append(dict(t=t0 + b * BEAT, f=NF[nt], dur=dl * BEAT, tok=tok, line=li, v=v, quack=li == 2 and i >= 4)); b += dl
    assert abs(b - 32) < 1e-6, (v, b)

def vt(t):
    if INTRO <= t < T_OUT:
        v = int((t - INTRO) // VLEN); return v, (t - INTRO - v * VLEN) / BEAT
    return None, None

# ---------------- audio ----------------
def quack(loud=False, seed=0):
    v = B.kid_voice([(0, "a"), (0.6, "a"), (1, "o")], [(0, 520 if not loud else 470), (0.5, 470), (1, 360)], 0.24 if not loud else 0.5, 0.7, 13 + seed)
    tt = np.arange(len(v)) / B.SR
    return v * (0.7 + 0.3 * np.sign(np.sin(2 * np.pi * 90 * tt)))
def peep(seed):
    return B.kid_voice([(0, "i"), (1, "i")], [(0, 1300 + 60 * (seed % 4)), (1, 1500)], 0.08, 0.3, 80 + seed)

def build_audio(path):
    mix = B.Mixer(TOTAL)
    CH = {"C": [130.81, 164.81, 196.0], "F": [174.61, 220.0, 261.63], "G": [196.0, 246.94, 293.66], "Am": [110.0, 130.81, 164.81]}
    prog = ["C", "C", "F", "C", "F", "C", "G", "C"]
    nb = int(TOTAL / BEAT)
    for b in range(nb):
        st = b * BEAT; bar = int(st // (4 * BEAT)) % 8
        v, _ = vt(st + 0.01)
        sad = v == 4 or (v == 5 and st < INTRO + 5 * VLEN + 16 * BEAT)
        ch = CH["Am" if sad and bar % 2 == 0 else prog[bar]]
        if b % 2 == 0: mix.tone(st, ch[0] / 2, BEAT * 0.9, 0.3, "bass"); mix.kick(st, 0.35 if not sad else 0.2)
        else:
            mix.tone(st, ch[2] / 2, BEAT * 0.9, 0.2, "bass")
            for j, f in enumerate(ch): mix.tone(st + j * 0.012, f * 2, BEAT * 0.5, 0.045, "pluck")
            if not sad: mix.snare(st, 0.1)
        mix.hat(st + BEAT / 2, 0.04)
    for n in NOTES:
        mix.tone(n["t"], n["f"] * 2, n["dur"] + 0.25, 0.14, "toy"); mix.tone(n["t"], n["f"] * 4, n["dur"], 0.025, "glock")
        mix.add(n["t"], B.la(n["f"] * 2, max(0.14, n["dur"] * 0.9), int(n["t"] * 91)), 0.4, mouth="sing")
        if n["quack"]:
            loud = n["v"] == 5
            mix.add(n["t"], quack(loud, int(n["t"])), 1.3 if loud else 0.9, mouth="mama")
            if loud: mix.thud(n["t"], 0.5)
    for v in range(NV):
        t0 = INTRO + v * VLEN
        for k in range(8): mix.add(t0 + 0.3 + k * 0.45, peep(k + v), 0.6)                 # ducklings peeping as they leave
        if v < 5: mix.add(t0 + 24 * BEAT - 1.4, B.load_clip("your_turn"), mouth="kid") if v in (0, 2) else None
        nback = 4 - v if v < 5 else 5
        for k in range(max(0, nback)):
            st = t0 + (24 + 1.2 * k) * BEAT
            mix.pop(st, 0.25); mix.tone(st, [523.25, 659.25, 783.99, 1046.5, 1318.5][k], 0.4, 0.08, "bell")
        if v == 4:
            mix.sweep(t0 + 30 * BEAT, 1.2, 600, 300, 0.12)                                 # sad slide
    tf = INTRO + 5 * VLEN + 29.5 * BEAT                                                     # Froggy surprise
    for j in range(2):
        st = tf + j * 0.4; n = int(0.14 * B.SR); tt = np.arange(n) / B.SR
        sig = (2 * ((120 * tt) % 1) - 1) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 28 * tt))) * np.sin(np.pi * tt / 0.14) * 0.4
        mix.add(st, np.concatenate([sig, np.zeros(int(0.03 * B.SR)), sig]))
    mix.scratch(tf - 0.1, 0.25)
    mix.add(T_OUT + 0.5, B.load_clip("ha_ha_ha"), mouth="kid")
    mix.chime(T_OUT + 0.2, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.11)
    for k in range(8): mix.clap(T_OUT + 1.5 + k * 0.2, 0.25)
    for b in range(int(8 / BEAT)):
        st = T_OUT + b * BEAT
        if st < TOTAL - 0.4: mix.kick(st, 0.4); mix.hat(st + BEAT / 2, 0.05)
    mix.chime(0.1, (783.99, 987.77, 1174.66), 0.09)
    for k in range(5): mix.add(1.0 + k * 0.35, peep(k), 0.7)
    return mix.save(path)

MOUTH = {}

# ---------------- world ----------------
HILL_C = (1300, 1130); HILL_R = (640, 560)
def hill_y(x):
    u = (x - HILL_C[0]) / HILL_R[0]
    return HILL_C[1] - HILL_R[1] * math.sqrt(max(0.0, 1 - u * u))

def make_bg():
    img = B.gradient(W, H, (120, 195, 245), (215, 238, 252)); d = ImageDraw.Draw(img)
    for cx, cy, r in [(300, 160, 60), (380, 140, 75), (460, 165, 60), (1400, 120, 55), (1480, 100, 70), (1560, 125, 55)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255))
    d.ellipse([1650, 60, 1810, 220], fill=(255, 220, 90))
    d.ellipse([-300, 620, 900, 1200], fill=(150, 205, 120)); d.ellipse([1500, 600, 2500, 1200], fill=(140, 198, 110))
    for x in range(0, W, 170):
        d.ellipse([x - 60, 600 + 20 * math.sin(x), x + 60, 700 + 20 * math.sin(x)], fill=(110, 175, 95))
    d.rectangle([0, 820, W, H], fill=(125, 195, 95))
    img = img.filter(ImageFilter.GaussianBlur(3))
    d = ImageDraw.Draw(img)
    # pond
    pond = Image.new("RGBA", (W, H), (0, 0, 0, 0)); pd = ImageDraw.Draw(pond)
    pd.ellipse([80, 820, 960, 1060], fill=(90, 170, 230), outline=O, width=6)
    pd.ellipse([140, 840, 900, 1030], fill=(110, 190, 240))
    for (x, y) in [(220, 950), (760, 1000), (840, 900)]:
        pd.pieslice([x - 60, y - 26, x + 60, y + 26], 30, 330, fill=(70, 160, 80), outline=O, width=4)
    pond = B.soft3d(pond, r=30, gloss=0.25); img.paste(pond, (0, 0), pond)
    d = ImageDraw.Draw(img)
    for x in (60, 100, 990, 1020):
        for k in range(3): d.line([(x + k * 12, 950), (x + k * 12 - 10, 820 - k * 25)], fill=(80, 140, 70), width=8)
        d.rounded_rectangle([x - 4, 790, x + 22, 840], radius=10, fill=(140, 95, 60))
    return img

def make_hill():
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx, cy = HILL_C; rx, ry = HILL_R
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(110, 190, 85), outline=O, width=6)
    rnd = random.Random(3)
    for _ in range(26):
        x = rnd.uniform(cx - rx * 0.8, cx + rx * 0.8); y = rnd.uniform(hill_y(x) + 40, H - 10)
        for a in range(5):
            ang = a * 1.2566; d.ellipse([x + 10 * math.cos(ang) - 7, y + 10 * math.sin(ang) - 7, x + 10 * math.cos(ang) + 7, y + 10 * math.sin(ang) + 7], fill=rnd.choice([(255, 255, 255), (255, 220, 60), (255, 150, 180)]))
    # a little tree on the hilltop
    tx = cx + 220; ty = hill_y(tx) + 10
    d.rectangle([tx - 14, ty - 120, tx + 14, ty], fill=(140, 95, 60), outline=O, width=4)
    for (x, y, r) in [(-50, -150, 60), (50, -150, 60), (0, -200, 70)]: d.ellipse([tx + x - r, ty + y - r, tx + x + r, ty + y + r], fill=(80, 170, 80), outline=O, width=4)
    return B.soft3d(L, r=60, light=0.35, amb=0.25, gloss=0.12)

BG = make_bg(); HILL = make_hill()
B.contact_shadow(BG, 1700, 1045, 200); B.contact_shadow(BG, 1520, 1050, 240)

# ---------------- duck sprite ----------------
DUCK_CACHE = {}
def duck_sprite(mama, facing, step, mouth, sad=False, blink=False):
    key = (mama, facing, step, round(mouth, 1), sad, blink)
    if key in DUCK_CACHE: return DUCK_CACHE[key]
    s = 1.35 if mama else 0.72; w, h = int(260 * s), int(240 * s)
    L = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx, by = w / 2, h - 20 * s
    body = (255, 248, 232) if mama else (255, 220, 70); lw = max(3, int(5 * s))
    # feet
    for k, off in enumerate((-22, 18)):
        lift = (step if k == 0 else 1 - step) * 10 * s
        d.ellipse([cx + off * s - 22 * s, by - 10 * s - lift, cx + off * s + 22 * s, by + 6 * s - lift], fill=(250, 140, 30), outline=O, width=lw - 1)
    # body + tail
    d.polygon([(cx - 85 * s, by - 90 * s), (cx - 120 * s, by - 120 * s), (cx - 70 * s, by - 55 * s)], fill=body, outline=O)
    d.ellipse([cx - 95 * s, by - 120 * s, cx + 75 * s, by - 6 * s], fill=body, outline=O, width=lw)
    d.ellipse([cx - 55 * s, by - 95 * s, cx + 25 * s, by - 40 * s], fill=(238, 228, 210) if mama else (250, 200, 50), outline=O, width=max(2, lw - 2))  # wing
    # head
    hx, hy = cx + 45 * s, by - 140 * s
    d.ellipse([hx - 42 * s, hy - 42 * s, hx + 42 * s, hy + 42 * s], fill=body, outline=O, width=lw)
    op = 14 * s * mouth
    d.ellipse([hx + 26 * s, hy - 6 * s - op * 0.3, hx + 82 * s, hy + 12 * s - op * 0.3], fill=(250, 140, 30), outline=O, width=lw - 1)
    d.ellipse([hx + 26 * s, hy + 6 * s + op * 0.5, hx + 76 * s, hy + 20 * s + op], fill=(240, 120, 20), outline=O, width=lw - 1)
    if blink: d.arc([hx + 2 * s, hy - 18 * s, hx + 22 * s, hy - 2 * s], 20, 160, fill=O, width=lw)
    else:
        d.ellipse([hx + 4 * s, hy - 22 * s, hx + 22 * s, hy - 2 * s], fill=(30, 30, 40)); d.ellipse([hx + 12 * s, hy - 19 * s, hx + 18 * s, hy - 13 * s], fill=(255, 255, 255))
    d.ellipse([hx - 18 * s, hy + 4 * s, hx + 4 * s, hy + 16 * s], fill=(255, 160, 180))
    if mama:   # bonnet
        d.chord([hx - 48 * s, hy - 50 * s, hx + 40 * s, hy + 20 * s], 180, 360, fill=(255, 150, 190), outline=O, width=lw)
        d.ellipse([hx - 60 * s, hy - 20 * s, hx - 30 * s, hy + 6 * s], fill=(255, 150, 190), outline=O, width=lw - 1)
    else:
        d.polygon([(hx - 6 * s, hy - 40 * s), (hx + 4 * s, hy - 62 * s), (hx + 12 * s, hy - 40 * s)], fill=body)   # tuft
    if sad:
        d.ellipse([hx + 4 * s, hy + 2 * s, hx + 16 * s, hy + 22 * s], fill=(120, 190, 255), outline=O, width=2)
    L = B.soft3d(L, r=int(14 * s), light=0.4, amb=0.28, gloss=0.22)
    if facing < 0: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    DUCK_CACHE[key] = L
    return L

def put_duck(img, x, feet, mama=False, facing=1, t=0.0, mouth=0.0, sad=False, walking=True, seed=0):
    step = (0.5 + 0.5 * math.sin(t * 9 + seed)) if walking else 0.0
    step = round(step * 4) / 4
    blink = ((t + seed * 0.7) % 3.3) < 0.12
    L = duck_sprite(mama, facing, step, mouth, sad, blink)
    tilt = (5 * math.sin(t * 9 + seed)) if walking else 0
    if abs(tilt) > 0.5: L = L.rotate(tilt, resample=Image.BICUBIC, center=(L.width / 2, L.height))
    img.paste(L, (int(x - L.width / 2), int(feet - L.height + 20 * (1.35 if mama else 0.72))), L)

# ducklings path: pond -> up the hill -> over the top -> behind (hidden)
POND_X = [360, 470, 580, 690, 800]; POND_Y = 935
def path_out(i, k):
    """k in 0..1 along the walk out; returns (x, y, behind, facing)"""
    sx = POND_X[i]; top = HILL_C[0] + 40
    if k < 0.25:
        q = k / 0.25; x = sx + (760 - sx) * q; y = POND_Y + (hill_y(760) - POND_Y) * q if hill_y(760) < POND_Y else POND_Y
        return x, y, False, 1
    q = (k - 0.25) / 0.75; x = 760 + (top + 260 - 760) * q
    return x, hill_y(x) + 6, x > top + 40, 1

def duck_state(i, t):
    """position of duckling i at time t (or None if away / not existing)."""
    v, b = vt(t)
    if t < INTRO: return (POND_X[i], POND_Y, False, 1, False)
    if t >= T_OUT: return (POND_X[i], POND_Y, False, 1, False)
    n = 5 - v if v < 5 else 0                      # ducks at the pond at verse start
    if v < 5:
        if i >= n: return None
        if b < 1: return (POND_X[i], POND_Y, False, 1, False)
        if b < 16:
            k = clamp((b - 1 - i * 0.5) / 13.0)
            x, y, behind, f = path_out(i, k)
            if behind and k >= 1: return None
            return (x, y, behind, f, True)
        if b < 24: return None
        nb = n - 1
        if i >= nb: return None
        k = clamp((b - 24 - i * 1.2) / 3.0)
        x, y, behind, f = path_out(i, 1 - k)
        return (x, y, behind, -1, k < 1)
    # mama verse: all 5 come back in the last line
    if b < 24: return None
    k = clamp((b - 24 - i * 1.0) / 3.0)
    x, y, behind, f = path_out(i, 1 - k)
    return (x, y, behind, -1, k < 1)

def mama_state(t):
    v, b = vt(t)
    if v == 5 and 0 <= b < 24:
        if b < 16:
            k = clamp(b / 15.0); x = 210 + (HILL_C[0] + 60 - 210) * k
            return x, (hill_y(x) + 6 if x > 760 else POND_Y), True, 1, False
        x = HILL_C[0] + 60; return x, hill_y(x) + 6, False, 1, False
    if v == 5 and b >= 24:
        k = clamp((b - 24) / 5.0); x = HILL_C[0] + 60 + (210 - HILL_C[0] - 60) * k
        return x, (hill_y(x) + 6 if x > 760 else POND_Y), k < 1, -1, False
    sad = v == 4 and b >= 28
    return 210, POND_Y + 10, False, 1, sad

def frame(t):
    img = BG.copy()
    v, b = vt(t)
    shake = 0
    for n in NOTES:
        if n["v"] == 5 and n["quack"] and 0 <= t - n["t"] < 0.25: shake = int(14 * math.sin((t - n["t"]) * 90))
    # ducks behind the hill first
    states = [(i, duck_state(i, t)) for i in range(5)]
    for i, st in states:
        if st and st[2]: put_duck(img, st[0], st[1], facing=st[3], t=t, walking=st[4], seed=i)
    mx, my, m_walk, m_face, m_sad = mama_state(t)
    mm = B.mouth_at(MOUTH.get("mama"), t)
    img.paste(HILL, (0, 0), HILL)
    for i, st in states:
        if st and not st[2]: put_duck(img, st[0], st[1], facing=st[3], t=t, walking=st[4], seed=i, mouth=0.4 if (t * 3 + i) % 1 < 0.2 else 0)
    put_duck(img, mx, my, mama=True, facing=m_face, t=t, mouth=mm, sad=m_sad, walking=m_walk, seed=9)
    # Froggy sneaks in behind the five in the last line of the mama verse
    tf = INTRO + 5 * VLEN + 29.5 * BEAT
    frog_on = tf - 1.2 <= t
    if frog_on:
        k = clamp((t - (tf - 1.2)) / 1.4) if t < T_OUT else 1.0
        fx = (HILL_C[0] + 40) + (720 - HILL_C[0] - 40) * k if t < T_OUT else 720 + 0
        fy = (hill_y(fx) if fx > 760 else POND_Y) - 40 - abs(math.sin(t * 7)) * 50
        fl = B.frog_img(0.6); img.paste(fl, (int(fx - fl.width / 2), int(fy - fl.height / 2)), fl)
    # Barsy & Papa watching on the right
    km = B.mouth_at(MOUTH.get("kid"), t); sing = B.mouth_at(MOUTH.get("sing"), t)
    loud = v == 5 and 16 <= b < 24
    pk = dict(arm=25, mouth=sing * 0.6, brows=1); kk = dict(arm=25, mouth=max(km, sing * 0.7))
    if loud: pk.update(arm=165, arm_l=-165, mouth=0.8); kk.update(arm=165, arm_l=-165, mouth=0.8, eyes="half")
    if v is not None and v < 5 and 24 <= b < 28: kk.update(arm=120, look=(-12, -4))
    if v == 4 and b >= 28: kk.update(mouth=0.0, eyes="half", look=(-10, 6)); pk.update(eyes="half")
    if t >= T_OUT or (v == 5 and b >= 30): kk.update(laugh=True, arm=160, arm_l=-160); pk.update(laugh=True, arm=150, arm_l=-150)
    if t < INTRO: kk.update(arm=122 + 18 * math.sin(t * 9)); pk.update(arm=122 + 18 * math.sin(t * 9 + 1))
    B.put(img, "papa", 0.66, 1700, 1045, **pk)
    B.put(img, "kid", 0.56, 1520, 1050 - abs(math.sin(t * 5)) * 6, mirror=True, **kk)
    d = ImageDraw.Draw(img)
    # quack bubbles
    for n in NOTES:
        if n["quack"] and 0 <= t - n["t"] < 0.45:
            big = n["v"] == 5
            B.bubble(d, mx + 40 + (0 if big else (n["t"] * 7 % 3 - 1) * 60), my - (330 if big else 260), "QUACK!", (250, 140, 30), B.pop(t - n["t"], 0.2) * (1.6 if big else 0.8))
    # number card + duckling icons
    card = Image.new("RGBA", (W, H), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
    cd.rounded_rectangle([40, 30, 330, 250], radius=40, fill=(255, 255, 255), outline=O, width=6)
    card = B.soft3d(card, r=16, gloss=0.25); img.paste(card, (0, 0), card); d = ImageDraw.Draw(img)
    shown = None
    if v is not None:
        if b < 16: shown = 5 - v if v < 5 else 0
        elif b < 24: shown = 0 if v == 5 else None
        else:
            shown = sum(1 for i in range(5) if duck_state(i, t) and not duck_state(i, t)[4]) if v < 5 else sum(1 for i in range(5) if duck_state(i, t) and not duck_state(i, t)[4])
    elif t < INTRO: shown = 5
    else: shown = 5
    if shown is None:
        d.text((185, 120), "?", font=B.font(150), fill=(150, 75, 200), anchor="mm")
    else:
        d.text((185, 115), str(shown), font=B.font(150), fill=B.RAINBOW[shown % 6] if shown else (150, 150, 170), anchor="mm")
        for k in range(5):
            cx_ = 80 + k * 52; col = (255, 215, 60) if k < shown else (220, 220, 230)
            d.ellipse([cx_ - 18, 210 - 18, cx_ + 18, 210 + 18], fill=col, outline=O, width=3)
    # prompts
    if v is not None and v < 5 and 23 <= b < 25.5:
        B.big_text(d, (960, 150), "How many will come back?", 84, (150, 75, 200), B.pop((b - 23) * BEAT, 0.3))
    if v == 4 and b >= 28: B.big_text(d, (960, 150), "Oh no... none!", 100, (45, 110, 230), B.pop((b - 28) * BEAT, 0.3))
    if v == 5 and 16 <= b < 24: B.big_text(d, (960, 150), "LOUDER!", 150, (232, 52, 52), B.pop((b - 16) * BEAT, 0.3))
    if frog_on and t < T_OUT and t > tf - 0.2:
        B.big_text(d, (960, 150), "Wait... SIX?! FROGGY!", 100, (60, 185, 80), B.pop(t - tf + 0.2, 0.3))
    if t < INTRO:
        B.rainbow_text(d, 960, 150, "Five Little Ducks", 130, B.pop(t - 0.2, 0.6))
        B.big_text(d, (960, 290), "Count with Barsy!", 76, (255, 255, 255), B.pop(t - 1.0, 0.5))
    if t >= T_OUT:
        te = t - T_OUT
        B.rainbow_text(d, 960, 150, "All the ducks came back!", 100, B.pop(te, 0.4))
        if te > 1.4: B.big_text(d, (960, 290), "...and Froggy too! Ha ha!", 72, (60, 185, 80), B.pop(te - 1.4, 0.3))
        B.subscribe_button(d, 960, 420, B.pop(te - 3.0, 0.4))
    # karaoke
    if v is not None:
        line_notes = [n for n in NOTES if n["v"] == v]
        started = [n for n in line_notes if n["t"] <= t + 0.1]
        li = started[-1]["line"] if started else 0
        ln = [n for n in line_notes if n["line"] == li]
        B.karaoke_line(d, W, 1025, [n["tok"] for n in ln], [n["t"] for n in ln], t, hi=(250, 140, 30) if li == 2 else (45, 110, 230), size=60)
    img = B.cinematic(img)
    if shake:
        out = Image.new("RGB", (W, H), (200, 230, 250)); out.paste(img, (shake, shake // 2)); img = out
    return img

def thumbnail(path):
    img = BG.copy(); img.paste(HILL, (0, 0), HILL)
    for i in range(5): put_duck(img, POND_X[i], POND_Y + (i % 2) * 10, t=0.3 * i, walking=False, seed=i, mouth=0.4)
    put_duck(img, 210, POND_Y + 10, mama=True, facing=1, mouth=0.8)
    B.put(img, "kid", 0.56, 1520, 1050, mirror=True, arm=160, arm_l=-160, laugh=True)
    B.put(img, "papa", 0.66, 1700, 1045, arm=150, laugh=True)
    d = ImageDraw.Draw(img)
    B.rainbow_text(d, 960, 160, "FIVE LITTLE DUCKS", 140)
    B.bubble(d, 330, 560, "QUACK!", (250, 140, 30), 1.2)
    for k in range(5): d.text((POND_X[k], 780), str(k + 1), font=B.font(70), fill=B.RAINBOW[k], stroke_width=6, stroke_fill=(255, 255, 255), anchor="mm")
    B.cinematic(img).resize((1280, 720), Image.LANCZOS).save(path, quality=92)

if __name__ == "__main__":
    out, mode = sys.argv[1], sys.argv[2]
    here = os.path.dirname(os.path.abspath(__file__))
    wav = os.path.join(here, "ducks_audio.wav")
    if mode != "preview" or not os.path.exists(wav + ".mouth.npz"): build_audio(wav)
    MOUTH.update(B.load_mouth(wav))
    if mode == "preview":
        ts = [float(x) for x in sys.argv[3].split(",")]
        ims = [frame(x).resize((640, 360)) for x in ts]
        c = Image.new("RGB", (1280, 360 * ((len(ims) + 1) // 2)), "white")
        for i, im in enumerate(ims): c.paste(im, ((i % 2) * 640, (i // 2) * 360))
        c.save(os.path.join(here, "ducks_prev.jpg")); thumbnail(os.path.join(here, "ducks_thumb.jpg")); print("TOTAL", TOTAL)
    else:
        B.render_video(frame, TOTAL, wav, os.path.join(out, "five_little_ducks_barsy.mp4"), size=(W, H), tmp_dir=os.path.join(here, ".chunks_ducks"))
        thumbnail(os.path.join(out, "thumbnail_ducks.jpg")); print("done", TOTAL)
