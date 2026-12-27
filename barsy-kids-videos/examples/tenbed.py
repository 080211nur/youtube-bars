"""Ten in the Bed — 6-minute counting video (public-domain song, original melody/arrangement/visuals).
Sections: hook -> meet & count 1..10 -> song (10 -> 1, every fall is a different gag) -> lonely -> count back 1..10 (your turn)
-> FASTER song -> everyone back in bed -> Twinkle lullaby -> good night."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
EX = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, EX)
import hush as Hh
import farm as F
B = Hh.B
W, H = 1920, 1080
OUTL = B.OUTL
clamp, ease, pop = B.clamp, B.ease, B.pop

ORDER = ["barsy", "frog", "star", "duck", "dog", "goat", "sheep", "pig", "cow", "papa"]   # left -> right in bed
NAME = {"barsy": "Barsy", "frog": "Froggy", "star": "Little Star", "duck": "Duck", "dog": "Rover", "goat": "Goat",
        "sheep": "Sheep", "pig": "Pig", "cow": "Cow", "papa": "Papa"}
WORDS = ["ZERO", "ONE", "TWO", "THREE", "FOUR", "FIVE", "SIX", "SEVEN", "EIGHT", "NINE", "TEN"]
GAG = {"papa": "OOF!", "cow": "MOO!", "pig": "OINK!", "sheep": "BAA!", "goat": "TA-DA!", "dog": "WOOF!", "duck": "QUACK!",
       "star": "Twinkle!", "frog": "BOING!"}

# ---------------- sprites (cached) ----------------
_SP = {}
def _frog(scale, closed=False, mouth=False):
    L = Image.new("RGBA", (int(330 * scale) + 4, int(330 * scale) + 4), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx, cy = L.width / 2, L.height / 2 + 20 * scale; r = 120 * scale; w = max(3, int(7 * scale)); col = (60, 185, 80)
    for ex in (-0.5, 0.5): d.ellipse([cx + ex * r - r * 0.35, cy - r * 1.05, cx + ex * r + r * 0.35, cy - r * 0.35], fill=col, outline=OUTL, width=w)
    d.ellipse([cx - r * 1.1, cy - r * 0.75, cx + r * 1.1, cy + r * 0.85], fill=col, outline=OUTL, width=w)
    for ex in (-0.5, 0.5):
        if closed: d.arc([cx + ex * r - r * 0.22, cy - r * 0.85, cx + ex * r + r * 0.22, cy - r * 0.55], 20, 160, fill=OUTL, width=w)
        else:
            d.ellipse([cx + ex * r - r * 0.24, cy - r * 0.95, cx + ex * r + r * 0.24, cy - r * 0.47], fill=(255, 255, 255), outline=OUTL, width=max(2, w - 3))
            d.ellipse([cx + ex * r - r * 0.1, cy - r * 0.8, cx + ex * r + r * 0.1, cy - r * 0.55], fill=(30, 30, 40))
    if mouth: d.ellipse([cx - r * 0.3, cy - r * 0.2, cx + r * 0.3, cy + r * 0.35], fill=(150, 40, 60), outline=OUTL, width=w)
    else: d.arc([cx - r * 0.6, cy - r * 0.4, cx + r * 0.6, cy + r * 0.35], 20, 160, fill=OUTL, width=w)
    for ex in (-0.75, 0.75): d.ellipse([cx + ex * r - r * 0.18, cy - r * 0.15, cx + ex * r + r * 0.18, cy + r * 0.05], fill=(255, 150, 170))
    d.rounded_rectangle([cx - r * 0.9, cy + r * 0.55, cx + r * 0.9, cy + r * 0.85], radius=int(r * 0.15), fill=(45, 110, 230), outline=OUTL, width=max(2, int(4 * scale)))
    return L, (cx, cy - r * 0.3)

def _star(u, closed=False, mouth=False):
    S = int(200 * u); L = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x = y = S / 2; r = 85 * u
    pts = [(x + (r if i % 2 == 0 else r * 0.5) * math.cos(-math.pi / 2 + i * math.pi / 5), y + (r if i % 2 == 0 else r * 0.5) * math.sin(-math.pi / 2 + i * math.pi / 5)) for i in range(10)]
    d.polygon(pts, fill=(255, 215, 60)); d.line(pts + pts[:1], fill=OUTL, width=max(3, int(6 * u)), joint="curve")
    e = r * 0.24
    for sx in (-1, 1):
        if closed: d.arc([x + sx * e - 12 * u, y - 14 * u, x + sx * e + 12 * u, y + 4 * u], 20, 160, fill=OUTL, width=max(2, int(5 * u)))
        else:
            d.ellipse([x + sx * e - 9 * u, y - 18 * u, x + sx * e + 9 * u, y + 4 * u], fill=OUTL)
            d.ellipse([x + sx * e - 3 * u, y - 14 * u, x + sx * e + 3 * u, y - 8 * u], fill=(255, 255, 255))
    if mouth: d.ellipse([x - 12 * u, y + 6 * u, x + 12 * u, y + 28 * u], fill=(150, 40, 60), outline=OUTL, width=3)
    else: d.arc([x - 18 * u, y, x + 18 * u, y + 24 * u], 20, 160, fill=OUTL, width=max(2, int(5 * u)))
    for sx in (-1, 1): d.ellipse([x + sx * r * 0.42 - 11 * u, y + 6 * u, x + sx * r * 0.42 + 11 * u, y + 18 * u], fill=(255, 150, 150))
    return L, (x, y)

def sprite(name, state="awake", u=1.0):
    """-> (RGBA, (head_x, head_y)). states: awake, sleep, talk, laugh, wow, sound."""
    key = (name, state, round(u, 3))
    if key in _SP: return _SP[key]
    closed = state == "sleep"; snd = state in ("sound", "talk", "wow")
    if name in ("barsy", "papa"):
        kind = "kid" if name == "barsy" else "papa"; s = (0.42 if name == "barsy" else 0.5) * u
        pose = dict(blink=closed, mouth=0.85 if state in ("talk", "sound") else (0.5 if state == "wow" else 0.0), laugh=state == "laugh",
                    arm=140 if state == "wow" else 25, arm_l=-140 if state == "wow" else -28, look=(0, 4) if closed else (0, 0))
        if state == "oof": pose.update(mouth=0.8, brows=1)
        L, _ = B.character(kind, **pose)
        L = Hh.nightcap(L) if kind == "kid" else Hh.nightcap(L, (70, 160, 110), (255, 255, 255))
        L = L.resize((int(B.LW * s), int(B.LH * s)), Image.LANCZOS)
        if name == "barsy": L = L.transpose(Image.FLIP_LEFT_RIGHT)
        res = (L, (L.width / 2, 390 * s))
    elif name == "frog": res = _frog(0.52 * u, closed, snd)
    elif name == "star": res = _star(u, closed, snd)
    elif name in ("cow", "pig", "duck", "sheep"):
        s = 0.5 * u; Wl, Hl = int(470 * s), int(500 * s)
        L = Image.new("RGBA", (Wl, Hl), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
        F.animal(d, name, Wl / 2, Hl - 6, s, mouth=0.8 if snd else 0.0, t=0.3, blink=closed)
        hy = {"cow": -350, "pig": -350, "duck": -330, "sheep": -300}[name]
        res = (L, (Wl / 2, Hl - 6 + hy * s))
    else:   # dog, goat
        s = 0.55 * u; Wl, Hl = int(520 * s), int(500 * s); ox, oy = 240 * s, Hl - 6
        L = Image.new("RGBA", (Wl, Hl), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
        Hh.beast(d, name, ox, oy, s, 0.3, closed=closed, mouth="open" if snd else "smile")
        res = (L, (ox + 155 * s, oy - (260 if name == "dog" else 300) * s))
    _SP[key] = res
    return res

def paste_head(img, name, state, x, y, u=1.0, rot=0.0, scale=1.0, mirror=False):
    L, (ax, ay) = sprite(name, state, u)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT); ax = L.width - ax
    if scale != 1.0:
        L = L.resize((max(2, int(L.width * scale)), max(2, int(L.height * scale)))); ax *= scale; ay *= scale
    if abs(rot) > 0.5:
        cx, cy = L.width / 2, L.height / 2
        L2 = L.rotate(rot, resample=Image.BICUBIC, expand=True)
        a = math.radians(rot); dx, dy = ax - cx, ay - cy
        rx, ry = dx * math.cos(a) + dy * math.sin(a), -dx * math.sin(a) + dy * math.cos(a)
        ax, ay = L2.width / 2 + rx, L2.height / 2 + ry; L = L2
    img.paste(L, (int(x - ax), int(y - ay)), L)

def feet_off(name, u=1.0):
    L, (ax, ay) = sprite(name, "awake", u); return L.height - ay

# ---------------- layout & background ----------------
class Lay:
    def __init__(s, vertical=False):
        s.v = vertical
        if not vertical:
            s.W, s.H, s.u = 1920, 1080, 1.22
            s.bx0, s.bx1, s.headY, s.blanketY, s.bedB, s.floorY = 60, 1560, 610, 668, 870, 1020
            s.landX, s.exitX, s.badge = 1745, 2200, (1770, 300)
        else:
            s.W, s.H, s.u = 1080, 1920, 0.82
            s.bx0, s.bx1, s.headY, s.blanketY, s.bedB, s.floorY = 50, 1030, 960, 1005, 1290, 1690
            s.landX, s.exitX, s.badge = 760, 1300, (880, 560)
    def slots(s, n):
        if n <= 0: return []
        cx = (s.bx0 + s.bx1) / 2; sp = min(150 * s.u if not s.v else 100, (s.bx1 - s.bx0 - 150 * s.u) / max(1, n - 1))
        return [cx + (i - (n - 1) / 2) * sp for i in range(n)]

def make_room(L):
    img = B.gradient(L.W, L.H, (52, 52, 112), (88, 70, 140)); d = ImageDraw.Draw(img)
    rnd = random.Random(2)
    for _ in range(int(L.W * L.H / 9000)):
        x, y = rnd.uniform(0, L.W), rnd.uniform(0, L.floorY - 120)
        Hh.tiny_star(d, x, y, 3, 0.0)
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(110, 100, 170))
    # window with night sky
    wx0, wx1 = (840, 1100) if not L.v else (330, 750); wy0, wy1 = (150, 330) if not L.v else (520, 800)
    sky = B.gradient(int(wx1 - wx0), int(wy1 - wy0), (18, 22, 68), (60, 50, 120)); img.paste(sky, (int(wx0), int(wy0)))
    for k in range(14):
        Hh.tiny_star(d, rnd.uniform(wx0 + 10, wx1 - 10), rnd.uniform(wy0 + 10, wy1 - 10), rnd.uniform(2, 4), 1)
    m = Hh.make_moon(34 if not L.v else 50, False).convert("RGBA")
    img.paste(m, (int(wx1 - 4 * (34 if not L.v else 50) - 5), int(wy0 - 30)), m)
    d.rectangle([wx0, wy0, wx1, wy1], outline=(240, 220, 200), width=14)
    d.line([((wx0 + wx1) / 2, wy0), ((wx0 + wx1) / 2, wy1)], fill=(240, 220, 200), width=10)
    d.line([(wx0, (wy0 + wy1) / 2), (wx1, (wy0 + wy1) / 2)], fill=(240, 220, 200), width=10)
    for side in (-1, 1):   # curtains
        x = wx0 - 30 if side < 0 else wx1 + 30
        d.polygon([(x - 50 * side * -1, wy0 - 30), (x + 40 * -side, wy0 - 30), (x + 25 * -side, wy1 + 40), (x - 60 * side * -1, wy1 + 40)], fill=(220, 110, 140), outline=OUTL)
    # floor
    d.rectangle([0, L.bedB - 30, L.W, L.H], fill=(165, 110, 80))
    for k in range(0, L.H, 46):
        d.line([(0, L.bedB - 30 + k), (L.W, L.bedB - 30 + k)], fill=(140, 92, 68), width=3)
    d.ellipse([L.W * 0.15, L.floorY - 20, L.W * 0.85, L.floorY + 70], fill=(120, 170, 220), outline=OUTL, width=4)
    # headboard
    d.rounded_rectangle([L.bx0 - 25, L.headY - 260 * L.u, L.bx1 + 25, L.blanketY + 40], radius=int(60 * L.u), fill=(205, 140, 90), outline=OUTL, width=7)
    d.rounded_rectangle([L.bx0 + 15, L.headY - 225 * L.u, L.bx1 - 15, L.blanketY], radius=int(45 * L.u), fill=(225, 165, 110))
    for k, x in enumerate(np.linspace(L.bx0 + 80, L.bx1 - 80, 6)):
        B.star(d, x, L.headY - 190 * L.u, 16 * L.u + 4, (255, 220, 90))
    # pillows
    d.rounded_rectangle([L.bx0 + 10, L.headY - 30 * L.u, L.bx1 - 10, L.blanketY + 30], radius=int(40 * L.u), fill=(250, 250, 255), outline=OUTL, width=5)
    return img

def blanket(img, L, t, wave=0.0, bounce=0.0):
    d = ImageDraw.Draw(img)
    top = L.blanketY - 10 * bounce
    pts = [(L.bx0 - 20, L.bedB)]
    for x in range(int(L.bx0 - 20), int(L.bx1 + 21), 20):
        y = top + wave * 22 * math.sin(x / 70 + t * 9) - 6 * math.sin(x / 130)
        pts.append((x, y))
    pts.append((L.bx1 + 20, L.bedB))
    d.polygon(pts, fill=(240, 120, 130), outline=OUTL)
    d.line(pts[1:-1], fill=OUTL, width=6)
    # patchwork squares
    cols = [(255, 200, 110), (120, 180, 230), (160, 210, 140), (250, 150, 170)]
    n = 9; cw = (L.bx1 - L.bx0) / n
    for i in range(n):
        for j in range(2):
            x0 = L.bx0 + i * cw + 8; y0 = top + 60 * L.u + j * 110 * L.u
            if (i + j) % 2 == 0 and y0 + 90 * L.u < L.bedB:
                d.rounded_rectangle([x0, y0 + wave * 10 * math.sin(i + t * 9), x0 + cw - 16, y0 + 90 * L.u + wave * 10 * math.sin(i + t * 9)], radius=12, fill=cols[(i + j) % 4])
    d.line([(L.bx0 - 20, top + 34 * L.u), (L.bx1 + 20, top + 34 * L.u)], fill=(255, 255, 255), width=int(16 * L.u))
    # bed legs & frame
    d.rectangle([L.bx0 - 30, L.bedB - 20, L.bx1 + 30, L.bedB + 20], fill=(180, 120, 75), outline=OUTL, width=5)
    for x in (L.bx0 - 10, L.bx1 + 10): d.rectangle([x - 18, L.bedB + 20, x + 18, L.bedB + 70], fill=(150, 95, 60), outline=OUTL, width=4)

def badge(d, L, n, s):
    if s <= 0.03: return
    x, y = L.badge; r = 95 * s * (1 if not L.v else 1.25)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 220, 60), outline=(255, 255, 255), width=10)
    d.ellipse([x - r, y - r, x + r, y + r], outline=OUTL, width=4)
    d.text((x, y + 4), str(n), font=B.font(110 * s * (1 if not L.v else 1.25)), fill=(232, 52, 52), anchor="mm", stroke_width=4, stroke_fill=(255, 255, 255))

def dust(d, x, y, k, s=1.0):
    if not 0 <= k < 1: return
    for j in range(7):
        a = math.pi + j * math.pi / 6; r = (30 + 110 * k) * s
        rr = (36 - 26 * k) * s
        d.ellipse([x + r * math.cos(a) - rr, y + 0.35 * r * math.sin(a) - rr, x + r * math.cos(a) + rr, y + 0.35 * r * math.sin(a) + rr], fill=(240, 235, 245))

# ---------------- music helpers ----------------
SR = B.SR
NF = {}
for nm, f in [("C", 261.63), ("D", 293.66), ("E", 329.63), ("F", 349.23), ("G", 392.0), ("A", 440.0), ("B", 493.88)]:
    NF[nm + "4"] = f; NF[nm + "5"] = f * 2; NF[nm + "3"] = f / 2
CHF = {"C": [130.81, 164.81, 196.0], "F": [174.61, 220.0, 261.63], "G": [98.0, 123.47, 146.83], "Am": [110.0, 130.81, 164.81]}

def roll_over_voice():
    a = B.kid_voice([(0, "o"), (0.45, "o"), (0.6, "e"), (1, "e")], [(0, 520), (0.4, 600), (1, 500)], 0.42, 0.5, 41)
    b = B.kid_voice([(0, "o"), (0.45, "o"), (0.6, "e"), (1, "e")], [(0, 540), (0.4, 640), (1, 520)], 0.42, 0.5, 42)
    return np.concatenate([a, np.zeros(int(0.06 * SR)), b])
def woof():
    v = B.kid_voice([(0, "u"), (0.3, "a"), (1, "u")], [(0, 260), (0.3, 340), (1, 210)], 0.2, 0.7, 21)
    return v + np.random.RandomState(2).randn(len(v)) * 0.12 * np.exp(-np.arange(len(v)) / SR * 25)
def animal_snd(name):
    if name in ("cow",): return F.animal_sound("moo", 0.8), 0.5
    if name == "pig": return F.animal_sound("oink", 0.4), 0.5
    if name == "duck": return np.concatenate([F.animal_sound("quack", 0.3), np.zeros(int(0.08 * SR)), F.animal_sound("quack", 0.3)]), 0.5
    if name == "sheep": return F.animal_sound("baa", 0.6), 0.5
    if name == "goat": return Hh.baa(0.5), 0.4
    if name == "dog": return np.concatenate([woof(), np.zeros(int(0.1 * SR)), woof()]), 0.5
    return None, 0

# ======================= LONG VIDEO TIMELINE =======================
LAY = Lay(False)
HOOK = 6.0
MEET0 = 6.0; MEET_IN = 4.0; ENTRY = 2.6
MEET_END = MEET0 + MEET_IN + 10 * ENTRY                      # 36
BARS = {
    "A": ([("G4", .5), ("A4", .5), ("C5", 1), ("C5", .5), ("D5", .5), ("E5", 1)], ["There", "were", "#", "in", "the", "bed,"], "C"),
    "B": ([("E5", .5), ("E5", .5), ("D5", .5), ("D5", .5), ("C5", 1), ("G4", 1)], ["and", "the", "lit", "~tle", "one", "said:"], "G"),
    "C": ([("G5", .5), ("G5", .5), ("E5", 1), ("G5", .5), ("G5", .5), ("E5", 1)], ["Roll", "o", "~ver!", "Roll", "o", "~ver!"], "C"),
    "D": ([("F5", .5), ("F5", .5), ("D5", 1), ("E5", .5), ("E5", .5), ("C5", 1)], ["So", "they", "all", "rolled", "o", "~ver,"], "F"),
    "E": ([("D5", .5), ("D5", .5), ("G4", 1), ("C5", 2)], ["and", "one", "fell", "out!"], "G"),
    "F": ([], [], "C"),
    "C1": ([("E5", 1), ("C5", 3)], ["Good", "night!"], "C"),
    "D1": ([], [], "C"),
}
def make_song(t0, beat):
    verses = []; t = t0
    for v in range(10):
        n = 10 - v
        bars = ["A", "B", "C", "D", "E", "F"] if n > 1 else ["A", "B", "C1", "D1"]
        bt = {}
        for i, b in enumerate(bars): bt[b] = t + i * 4 * beat
        verses.append(dict(n=n, t0=t, bars=bars, bt=bt, beat=beat, faller=ORDER[n - 1] if n > 1 else None,
                           t_end=t + len(bars) * 4 * beat))
        t += len(bars) * 4 * beat
    return verses, t
SONG1, S1_END = make_song(MEET_END, 0.5)                    # 36 -> 152
LONELY0 = S1_END; COUNT0 = LONELY0 + 12.0                    # 152, 164
CNT_T = [COUNT0 + 5.0] + [COUNT0 + 8.0 + k * 3.0 for k in range(9)]   # times number k+1 appears
COUNT_END = CNT_T[-1] + 6.0                                  # ~ 203
FAST0 = COUNT_END
SONG2, S2_END = make_song(FAST0 + 2.0, 0.4)
BED0 = S2_END
BED_T = [BED0 + 0.8 + k * 1.0 for k in range(9)]
DIM0 = BED0 + 10.0
TW0 = DIM0 + 4.0; TWB = 0.75
TW_LINES = ["Twin|kle, |twin|kle, |lit|tle |star,", "How |I |won|der |what |you |are!", "Up |a|bove |the |world |so |high,",
            "Like |a |dia|mond |in |the |sky.", "Twin|kle, |twin|kle, |lit|tle |star,", "How |I |won|der |what |you |are!"]
TW_NOTES = {"A": ["C5", "C5", "G5", "G5", "A5", "A5", "G5"], "B": ["F5", "F5", "E5", "E5", "D5", "D5", "C5"], "C": ["G5", "G5", "F5", "F5", "E5", "E5", "D5"]}
TW_ORDER = "ABCCAB"; TW_DUR = [1, 1, 1, 1, 1, 1, 2]
NF["A5"] = 880.0; NF["F5"] = 698.46; NF["G5"] = 783.99
GN0 = TW0 + 6 * 8 * TWB
TOTAL = GN0 + 13.0

def bar_notes(v, b):
    mel, toks, ch = BARS[b]; st = v["bt"][b]; beat = v["beat"]; out = []; tt = st
    for (nt, d), tk in zip(mel, toks):
        if tk == "#": tk = WORDS[v["n"]].lower() if v["n"] > 1 else "one"
        if b == "A" and v["n"] == 1 and tk == "were": tk = "was"
        out.append((tt, nt, d * beat, tk)); tt += d * beat
    return out

# ---------------- audio ----------------
def build_audio(path):
    mix = B.Mixer(TOTAL)
    def groove(t0, t1, beat, ch_seq=("C", "G", "Am", "F"), soft=False):
        k = 0; t = t0
        while t < t1 - 1e-6:
            ch = ch_seq[(k // 4) % len(ch_seq)]
            if not soft:
                (mix.kick if k % 2 == 0 else mix.snare)(t, 0.4 if k % 2 == 0 else 0.15)
                mix.hat(t + beat / 2, 0.05)
            mix.tone(t, CHF[ch][0] if k % 2 == 0 else CHF[ch][2] / 2, beat * 0.9, 0.22 if not soft else 0.14, "bass")
            t += beat; k += 1
    # hook
    groove(0, HOOK, 0.5)
    mix.gong(0.0, 0.15); mix.chime(0.05, amp=0.07)
    mix.add(0.6, roll_over_voice(), 0.9, mouth="kid")
    mix.sweep(1.4, 0.8, 200, 320, 0.08)
    mix.sweep(2.4, 0.6, 1200, 300, 0.1); mix.thud(3.0, 0.6); mix.poof(3.02, 0.3)
    mix.add(3.3, B.load_clip("ha_ha_ha"), 0.9, mouth="kid")
    mix.scratch(4.3, 0.35); mix.sweep(4.4, 0.6, 1500, 400, 0.06); mix.poof(4.6, 0.3)
    # meet & count up
    groove(MEET0, MEET_END, 0.5, soft=True)
    mix.chime(MEET0 + 0.3, amp=0.08)
    scale = [523.25, 587.33, 659.25, 698.46, 783.99, 880.0, 987.77, 1046.5, 1174.66, 1318.51]
    for k, nm in enumerate(ORDER):
        te = MEET0 + MEET_IN + k * ENTRY
        mix.sweep(te, 0.7, 300, 900, 0.07); mix.boing(te + 0.8, 0.15)
        mix.tone(te + 0.85, scale[k], 1.0, 0.12, "bell")
        s_, g = animal_snd(nm)
        if s_ is not None: mix.add(te + 1.2, s_, g)
        elif nm == "barsy": mix.add(te + 1.1, B.load_clip("yes_papa"), 0.8, mouth="kid")
        elif nm == "papa": mix.add(te + 1.1, B.load_clip("barsy_barsy"), 0.8, mouth="papa")
        elif nm == "star": mix.chime(te + 1.1, (1568, 2093, 2637), 0.06)
        elif nm == "frog": mix.boing(te + 1.1, 0.2)
    # songs
    for verses, loud in ((SONG1, 1.0), (SONG2, 1.0)):
        for v in verses:
            beat = v["beat"]
            for b in v["bars"]:
                st = v["bt"][b]; ch = BARS[b][2]
                for k in range(4):
                    t = st + k * beat
                    if b not in ("D1",):
                        (mix.kick if k % 2 == 0 else mix.snare)(t, 0.45 if k % 2 == 0 else 0.18)
                        mix.hat(t + beat / 2, 0.05)
                    mix.tone(t, CHF[ch][0] if k % 2 == 0 else CHF[ch][2] / 2, beat * 0.9, 0.24, "bass")
                    if k % 2 == 1: [mix.tone(t, f * 2, beat * 0.6, 0.03, "pluck") for f in CHF[ch]]
                for (tt, nt, d, tk) in bar_notes(v, b):
                    mix.tone(tt, NF[nt], d + 0.3, 0.2, "toy")
                    if b in ("C", "C1"): mix.tone(tt, NF[nt] * 2, d, 0.05, "glock")
                if b == "C": mix.add(st, roll_over_voice(), 0.8, mouth="kid")
                if b == "D": mix.sweep(st, 4 * beat, 180, 260, 0.06)
                if b == "F":
                    for k in range(4): mix.snare(st + 3 * beat + k * beat / 4, 0.08 + k * 0.04)
            f = v["faller"]
            if f:
                tE = v["bt"]["E"]; land = tE + (5 if f == "sheep" else 3) * beat
                if f == "star":
                    mix.chime(tE + 2 * beat, (1568, 2093, 2637, 3136), 0.06); mix.sweep(tE + 2 * beat, 1.2, 600, 1800, 0.05)
                    continue
                mix.sweep(tE + 2 * beat, land - tE - 2 * beat, 1400, 350, 0.09 if f != "sheep" else 0.06)
                mix.thud(land, 0.55); mix.poof(land + 0.02, 0.25)
                s_, g = animal_snd(f)
                if s_ is not None: mix.add(land + 0.25, s_, g)
                if f == "papa": mix.add(land + 0.35, B.load_clip("ha_ha_ha"), 0.9, mouth="kid")
                if f == "pig":
                    for k in range(3): mix.boing(land + 0.35 + k * 0.38, 0.14)
                if f == "goat":
                    for k, fr in enumerate((523.25, 659.25, 783.99, 1046.5)): mix.tone(land + 0.3 + k * 0.08, fr, 0.8, 0.08, "glock")
                if f == "dog": mix.sweep(land + 0.4, 0.6, 400, 900, 0.05)
                if f == "duck": mix.sweep(land + 0.6, 0.8, 500, 1500, 0.06)
                if f == "frog":
                    mix.sweep(land + 0.25, 0.4, 300, 1500, 0.12); mix.thud(land + 0.65, 0.5)
                    mix.add(land + 1.0, B.load_clip("ha_ha_ha"), 0.9, mouth="kid")
    # lonely
    for k, f in enumerate((392, 370, 349, 330)): mix.tone(LONELY0 + 5 + k * 0.4, f, 0.45 if k < 3 else 1.2, 0.1, "flute")
    groove(LONELY0 + 8, COUNT0, 0.5, ("F", "G", "C", "C"), soft=True)
    mix.chime(LONELY0 + 8, amp=0.06)
    # count back
    groove(COUNT0, COUNT_END, 0.5, ("C", "F", "G", "C"))
    mix.add(COUNT0 + 1.5, B.load_clip("your_turn"), 1.0, mouth="kid")
    for k, tc in enumerate(CNT_T):
        mix.tone(tc, scale[k], 1.2, 0.14, "bell"); mix.tone(tc + 1.2, scale[k] * 2, 0.5, 0.05, "glock")
        if k > 0: mix.sweep(tc - 0.8, 0.7, 300, 900, 0.06); mix.boing(tc, 0.12)
    for k in range(6): mix.clap(CNT_T[-1] + 1.5 + k * 0.25, 0.35)
    mix.add(CNT_T[-1] + 1.4, B.word_yay(), 0.6, mouth="kid")
    # faster banner
    mix.sweep(FAST0, 0.5, 2000, 2600, 0.12); mix.sweep(FAST0 + 0.6, 0.5, 2000, 2600, 0.12); mix.riser(FAST0 + 0.6, 1.3, 0.12)
    # back to bed
    groove(BED0, DIM0, 0.5, soft=True)
    for k, tb in enumerate(BED_T): mix.boing(tb + 0.5, 0.12)
    mix.add(BED0 + 0.3, B.word_wee(), 0.5, mouth="kid")
    mix.tone(DIM0 + 0.2, 1200, 0.05, 0.12, "pluck"); mix.tone(DIM0 + 0.26, 900, 0.05, 0.12, "pluck")   # lamp click
    # twinkle lullaby (music box)
    b0 = TW0
    for li, lt in enumerate(TW_ORDER):
        t = TW0 + li * 8 * TWB
        for j, (nt, d) in enumerate(zip(TW_NOTES[lt], TW_DUR)):
            mix.add(t, Hh.box(NF[nt], d * TWB + 1.2), 0.2); t += d * TWB
        for k, ch in enumerate(["C", "C", "F", "C"] if lt == "A" else (["F", "C", "G", "C"] if lt == "B" else ["C", "F", "C", "G"])):
            for f in CHF[ch]: mix.tone(TW0 + li * 8 * TWB + k * 2 * TWB, f * 2, 2 * TWB + 0.4, 0.035, "pad")
            mix.tone(TW0 + li * 8 * TWB + k * 2 * TWB, CHF[ch][0] / 2, 2 * TWB, 0.15, "bass")
    for k, nt in enumerate(["E5", "D5", "C5"]): mix.add(GN0 + 0.5 + k * 1.4, Hh.box(NF[nt], 3.0), 0.14)
    mix.add(GN0 + 5, Hh.box(NF["C5"], 4) + Hh.box(NF["E5"], 4) * 0.7 + Hh.box(NF["G5"], 4) * 0.6, 0.1)
    return mix.save(path, fade_out=3.0)

# ---------------- scene logic ----------------
def lerp(a, b, k): return a + (b - a) * k

def entry_flyer(L, name, ts, dur, xt, t, state="wow"):
    """character jumps from the floor (right) into its bed slot. -> flyer or None (not started / done)"""
    p = (t - ts) / dur
    if p < 0 or p >= 1: return None
    x0, y0 = L.landX, L.floorY - feet_off(name, L.u)
    x = lerp(x0, xt, ease(p)); y = lerp(y0, L.headY, p) - math.sin(math.pi * p) * 300 * L.u
    return (name, state, x, y, -360 * ease(p) if name in ("frog", "pig", "star") else -15 * math.sin(math.pi * p), 1.0, False)

def fall_flyer(L, name, x0, tE, beat, t):
    """-> (flyer|None, gone(bool), gag_time or None)"""
    land_b = 5 if name == "sheep" else 3
    tl = tE + land_b * beat; tend = tE + 8 * beat
    if t < tE: return None, False, None
    if t >= tend: return None, True, None
    if name == "star":
        p = clamp((t - tE - 1.0 * beat) / (5 * beat))
        x = lerp(x0, 970 if not L.v else 540, ease(p)); y = lerp(L.headY, 240 if not L.v else 660, ease(p)) - 40 * math.sin(math.pi * p)
        sc = lerp(1.0, 0.2, ease(p))
        return (("star", "wow", x, y, 30 * math.sin(t * 6), sc, False) if p < 0.98 else None), False, tE + 2 * beat
    fo = feet_off(name, L.u); edge = L.bx1 - 30
    st = "awake"
    if t < tE + 2 * beat:
        p = (t - tE) / (2 * beat)
        x = lerp(x0, edge, ease(p)); y = L.headY - 80 * L.u * ease(p); rot = -12 * math.sin(math.pi * p); mir = False
        return (name, "wow", x, y, rot, 1.0, mir), False, None
    if t < tl:
        p = (t - tE - 2 * beat) / (tl - tE - 2 * beat)
        x = lerp(edge, L.landX, p); y = lerp(L.headY - 80 * L.u, L.floorY - fo, p * p) - 60 * L.u * math.sin(math.pi * p)
        rot = (-15 * math.sin(t * 5) if name == "sheep" else -360 * p)
        return (name, "wow", x, y, rot, 1.0, False), False, None
    g = t - tl
    x, y, rot, mir, sc = L.landX, L.floorY - fo, 0.0, False, 1.0
    st = "sound" if 0.15 < g < 1.3 else "awake"
    if name == "papa": st = "oof" if g < 1.2 else "awake"
    if name == "cow": rot = 180 + 8 * math.sin(g * 12); y = L.floorY - 0.45 * fo
    if name == "pig": y -= abs(math.sin(g * math.pi * 2.6)) * 140 * L.u * math.exp(-1.1 * g)
    if name == "dog" and g < 1.4: mir = int(g / 0.12) % 2 == 1
    if name == "goat": y -= 40 * L.u * abs(math.sin(min(g, 0.5) * 2 * math.pi))
    if name == "duck" and g > 0.5:
        k = g - 0.5; x += 380 * k * L.u; y -= 520 * k ** 1.2 * L.u; rot = -15
    if name == "frog":
        if 0.35 < g < 0.75: y = lerp(L.floorY - fo, -40, ease((g - 0.35) / 0.4))
        elif g >= 0.75: k = (g - 0.75) / 0.6; y = lerp(-40, L.floorY - fo, min(1, k)); x += 260 * k * L.u
    ex = clamp((t - (tend - 0.55)) / 0.55)
    if ex > 0: x = lerp(x, L.exitX, ease(ex))
    return (name, st, x, y, rot, sc, mir), False, tl

def song_scene(L, verses, t, S):
    """fills scene dict S for a song section."""
    v = None
    for vv in verses:
        if vv["t0"] <= t < vv["t_end"]: v = vv
    if v is None: v = verses[-1]
    n, beat = v["n"], v["beat"]
    S["badge"] = n
    cur = None
    for b in v["bars"]:
        if v["bt"][b] <= t: cur = b
    S["bar"] = cur
    occ = ORDER[:n]; xs = L.slots(n)
    f = v["faller"]
    if f:
        tE = v["bt"]["E"]
        fl, gone, tl = fall_flyer(L, f, xs[n - 1], tE, beat, t)
        if t >= tE:
            occ = ORDER[:n - 1]
            k = ease(clamp((t - tE - 4 * beat) / (3 * beat)))
            xs = [lerp(a, b, k) for a, b in zip(L.slots(n)[:n - 1], L.slots(n - 1))]
            if fl: S["fly"].append(fl)
            if tl and t >= tl:
                S["badge"] = n - 1; S["badge_pop"] = t - tl
                if t - tl < 1.8: S["bubble"] = (GAG[f], t - tl, fl)
                if t - tl < 0.3 and f != "sheep": S["shake"] = 1 - (t - tl) / 0.3
                if f == "papa" and fl and t - tl < 2.2: S["dizzy"] = (fl[2], fl[3] - 110 * L.u)
                if t - tl < 0.6 and f not in ("star",): S["dust"] = (L.landX, L.floorY, (t - tl) / 0.6)
            if f == "frog" and tl and 0.68 < t - tl < 0.95: S["shake"] = 1.0
    wob = 0.0
    if cur == "D": wob = (t - v["bt"]["D"]) / (4 * beat)
    S["wave"] = math.sin(math.pi * clamp(wob)) if cur == "D" else 0.0
    for i, (nm, x) in enumerate(zip(occ, xs)):
        dx = rot = 0.0
        if cur == "D":
            dx = 34 * L.u * math.sin(2 * math.pi * wob * 2 + i * 0.3); rot = -18 * math.sin(2 * math.pi * wob * 2 + i * 0.3)
        st = "awake"
        if nm == "barsy":
            if cur in ("D1",): st = "sleep"
            elif cur == "C1" and t - v["bt"]["C1"] > 2 * beat: st = "sleep"
        if cur == "D1" or (cur == "C1" and t - v["bt"]["C1"] > 2 * beat): st = "sleep"
        S["occ"].append((nm, x + dx, st, rot))
    # karaoke tokens for the current line
    pairs = {"A": ("A", "B"), "B": ("A", "B"), "C": ("C", "D"), "D": ("C", "D"), "E": ("E",), "F": ("E",), "C1": ("C1",), "D1": ("C1",)}
    if cur:
        notes = []
        for b in pairs[cur]: notes += bar_notes(v, b)
        S["kara"] = notes
    if cur == "C" and t - v["bt"]["C"] < 4 * beat: S["roll_bubble"] = t - v["bt"]["C"]
    S["verse"] = v

def scene(t):
    L = LAY
    S = dict(occ=[], fly=[], badge=None, badge_pop=9.0, bubble=None, shake=0.0, wave=0.0, dim=0.0, kara=None, texts=[], dizzy=None, dust=None,
             roll_bubble=None, zzz=False, sparkle=None, confetti=None, rewind=0.0, sub=None)
    if t < HOOK:
        S["texts"].append(("rain", "TEN IN THE BED!", 140, max(0.85, pop(t, 0.4)), 100))
        S["badge"] = 10 if t < 3.0 else 9
        if t >= 3.0: S["badge_pop"] = t - 3.0
        xs = L.slots(10); occ = ORDER[:]
        if 0.6 <= t < 1.6: S["roll_bubble"] = t - 0.6
        wob = clamp((t - 1.4) / 0.8) if 1.4 <= t < 2.2 else 0
        S["wave"] = math.sin(math.pi * wob)
        fl, gone, tl = fall_flyer(L, "papa", xs[9], 2.2, 0.27, t)
        if t >= 2.2: occ = ORDER[:9]
        if fl and t < 4.3: S["fly"].append(fl)
        if tl and t >= tl:
            if t - tl < 0.3: S["shake"] = 1 - (t - tl) / 0.3
            if t - tl < 0.6: S["dust"] = (L.landX, L.floorY, (t - tl) / 0.6)
            if t - tl < 1.2: S["bubble"] = ("OOF!", t - tl, fl)
        vis = 1.0 if t < 4.5 else 0.0
        for i, nm in enumerate(occ):
            st = "talk" if 0.6 <= t < 1.6 and nm == "barsy" else ("laugh" if nm == "barsy" and 3.3 <= t < 4.4 else "awake")
            r = -18 * math.sin(2 * math.pi * wob * 2) if wob else 0
            if vis: S["occ"].append((nm, xs[i] + 30 * math.sin(2 * math.pi * wob * 2) * (wob > 0), st, r))
        if 4.3 <= t < 5.0: S["rewind"] = math.sin(math.pi * (t - 4.3) / 0.7)
        if t >= 5.0: S["texts"].append(("big", "Who's in the bed?", 90, pop(t - 5.0, 0.5), 300))
        return S
    if t < MEET_END:
        tm = t - MEET0
        xs = L.slots(10)
        if tm < MEET_IN:
            S["texts"].append(("rain", "Who's in the bed?", 110, pop(tm, 0.6), 110))
            S["texts"].append(("big", "Let's count!", 80, pop(tm - 1.2, 0.6), 230))
        k_in = 0
        for k, nm in enumerate(ORDER):
            te = MEET0 + MEET_IN + k * ENTRY
            if t >= te + 0.8: k_in = k + 1
            fl = entry_flyer(L, nm, te, 0.8, xs[k], t)
            if fl: S["fly"].append(fl)
        for k in range(k_in):
            nm = ORDER[k]; te = MEET0 + MEET_IN + k * ENTRY
            st = "sound" if 1.1 <= t - te < 2.2 else "awake"
            if nm == "barsy" and st == "sound": st = "talk"
            S["occ"].append((nm, xs[k], st, 0.0))
        if k_in:
            te = MEET0 + MEET_IN + (k_in - 1) * ENTRY
            S["badge"] = k_in; S["badge_pop"] = t - te - 0.8
            S["texts"].append(("count", f"{WORDS[k_in]}  -  {NAME[ORDER[k_in - 1]]}!", 100, pop(t - te - 0.8, 0.5), 105))
            S["wave"] = 0.4 * max(0, 1 - (t - te - 0.8) / 0.4) if t - te >= 0.8 else 0
        return S
    if t < S1_END:
        song_scene(L, SONG1, t, S); return S
    if t < COUNT0:
        tl = t - LONELY0
        st = "sleep" if tl < 3.5 else ("wow" if tl > 8 else "awake")
        S["occ"].append(("barsy", L.slots(1)[0], st, 0.0)); S["badge"] = 1
        if tl < 3.5: S["zzz"] = True
        if 4 <= tl < 8:
            S["texts"].append(("big", "Where are my friends?", 96, pop(tl - 4, 0.6), 110))
            S["question"] = tl
        if tl >= 8: S["texts"].append(("rain", "Come back, friends!", 110, pop(tl - 8, 0.6), 110))
        return S
    if t < COUNT_END:
        tc = t - COUNT0
        if t < CNT_T[0]:
            S["texts"].append(("rain", "Count with me!", 120, pop(tc, 0.6), 110))
            S["occ"].append(("barsy", L.slots(1)[0], "talk" if 1.5 <= tc < 2.5 else "wow", 0.0)); return S
        k_in = 1
        for k in range(1, 10):
            if t >= CNT_T[k]: k_in = k + 1
        # entering friend (arrives exactly when its number appears)
        n_prev = k_in
        for k in range(1, 10):
            ts = CNT_T[k] - 0.8
            if ts <= t < CNT_T[k]:
                fl = entry_flyer(L, ORDER[k], ts, 0.8, L.slots(k + 1)[k], t)
                if fl: S["fly"].append(fl)
        p_lay = 1.0
        xs_new = L.slots(k_in)
        if k_in < 10:
            ts = CNT_T[k_in] - 0.8
            if t >= ts: xs_new = [lerp(a, b, ease((t - ts) / 0.8)) for a, b in zip(L.slots(k_in), L.slots(k_in + 1)[:k_in])]
        for k in range(k_in):
            st = "wow" if t >= CNT_T[-1] + 1.4 else ("sound" if (k == k_in - 1 and 0.2 < t - CNT_T[k] < 1.3 and k > 0) else "awake")
            S["occ"].append((ORDER[k], xs_new[k], st, 0.0))
        tk = CNT_T[k_in - 1]
        S["badge"] = k_in; S["badge_pop"] = t - tk
        S["texts"].append(("count", str(k_in), 150, pop(t - tk, 0.4), 110))
        if t - tk > 1.2: S["texts"].append(("big", WORDS[k_in] + "!", 90, pop(t - tk - 1.2, 0.4), 240))
        if t >= CNT_T[-1] + 1.4: S["confetti"] = t - CNT_T[-1] - 1.4
        return S
    if t < SONG2[0]["t0"]:
        tf = t - FAST0
        for nm, x in zip(ORDER, L.slots(10)): S["occ"].append((nm, x, "wow", 0.0))
        S["badge"] = 10
        S["texts"].append(("rain", "Again... FASTER!", 130, pop(tf - 0.1, 0.4), 120))
        S["shake"] = 0.4 if 0.6 < tf < 1.6 else 0
        return S
    if t < S2_END:
        song_scene(L, SONG2, t, S); S["fast"] = True; return S
    if t < DIM0:
        tb = t - BED0
        k_in = 1
        for k in range(9):
            if t >= BED_T[k] + 0.6: k_in = k + 2
            fl = entry_flyer(L, ORDER[k + 1], BED_T[k], 0.6, L.slots(10)[k + 1], t)
            if fl: S["fly"].append(fl)
        xs = L.slots(10)
        bx = lerp(L.slots(1)[0], xs[0], ease(clamp(tb / 0.8)))
        for k in range(k_in): S["occ"].append((ORDER[k], bx if k == 0 else xs[k], "awake", 0.0))
        S["badge"] = k_in; S["badge_pop"] = t - (BED_T[k_in - 2] + 0.6) if k_in > 1 else 9
        S["texts"].append(("rain", "Everybody back in bed!", 110, pop(tb - 0.2, 0.6), 110))
        return S
    # sleepy time
    xs = L.slots(10)
    asleep = t >= DIM0 + 1.5
    for nm, x in zip(ORDER, xs): S["occ"].append((nm, x, "sleep" if asleep else "awake", 0.0))
    S["dim"] = 0.42 * ease(clamp((t - DIM0) / 1.5)); S["zzz"] = asleep; S["badge"] = None
    if t < TW0: S["texts"].append(("big", "Shhh... sleepy time", 96, pop(t - DIM0, 0.6), 110))
    elif t < GN0:
        li = int((t - TW0) // (8 * TWB)); lt = TW_ORDER[li]; t0 = TW0 + li * 8 * TWB
        toks = TW_LINES[li].split("|"); notes = []; tt = t0
        for tk, d in zip(toks, TW_DUR): notes.append((tt, None, d * TWB, tk.strip())); tt += d * TWB
        S["kara"] = notes; S["kara_night"] = True
    else:
        tg = t - GN0
        S["texts"].append(("big", "Good night!", 140, pop(tg - 0.3, 0.8), 130))
        S["sub"] = pop(tg - 2.0, 0.5)
    return S

# ---------------- rendering ----------------
_ROOM = {}
def room(L):
    if L.v not in _ROOM: _ROOM[L.v] = make_room(L)
    return _ROOM[L.v]

def karaoke(d, L, notes, t, y, night=False):
    words = []
    for k, (tt, nt, dd, tk) in enumerate(notes):
        if tk.startswith("~") and words: words[-1][0] += tk[1:]; words[-1][1].append(k)
        else: words.append([tk, [k]])
    idx = sum(1 for n in notes if n[0] <= t) - 1
    fs = 70 if not L.v else 64
    while True:
        f = B.font(fs); widths = [d.textlength(w[0] + " ", font=f) for w in words]
        if sum(widths) < L.W - 200 or fs < 36: break
        fs -= 2
    tw = sum(widths); x = L.W / 2 - tw / 2
    d.rounded_rectangle([x - 50, y - 55, x + tw + 30, y + 55], radius=55, fill=(30, 30, 72) if night else (255, 255, 255),
                        outline=(255, 230, 120) if night else OUTL, width=6)
    for (wt, ks), ww in zip(words, widths):
        on = max(ks) <= idx
        col = ((255, 220, 60) if on else (255, 255, 255)) if night else ((232, 52, 52) if on else OUTL)
        d.text((x, y), wt, font=f, fill=col, anchor="lm", stroke_width=4 if night else 0, stroke_fill=OUTL)
        if idx in ks:
            n = notes[idx]; ph = clamp((t - n[0]) / max(0.1, n[2]))
            B.star(d, x + d.textlength(wt, font=f) / 2, y - 72 - 26 * math.sin(math.pi * ph), 18, (255, 200, 40))
        x += ww

def draw_scene(S, t, L):
    img = room(L).copy()
    occ = S["occ"]
    for (nm, x, st, rot) in occ:
        paste_head(img, nm, st, x, L.headY + 8 * math.sin(t * 3 + x / 90) * (st != "sleep"), L.u, rot)
    blanket(img, L, t, S["wave"])
    d = ImageDraw.Draw(img)
    if S.get("zzz"):
        for i, (nm, x, st, rot) in enumerate(occ):
            if st != "sleep" or i % 2: continue
            for k in range(2):
                ph = (t * 0.35 + k / 2 + i * 0.13) % 1
                B.big_text(d, (x + 40 + ph * 70, L.headY - 110 * L.u - ph * 150), "Z", int(30 + ph * 40), (200, 220, 255), 1 - ph * 0.7)
    for fl in S["fly"]:
        nm, st, x, y, rot, sc, mir = fl
        if nm == "star":
            for k in range(5):
                a = t * 4 + k * 1.26; Hh.tiny_star(d, x + 90 * sc * math.cos(a), y + 90 * sc * math.sin(a), 7, 1)
        paste_head(img, nm, st, x, y, L.u, rot, sc, mir)
    d = ImageDraw.Draw(img)
    if S["dust"]: dust(d, S["dust"][0], S["dust"][1], S["dust"][2], L.u)
    if S["dizzy"]:
        x, y = S["dizzy"]
        for k in range(3):
            a = t * 6 + k * 2.09; B.star(d, x + 70 * L.u * math.cos(a), y + 20 * L.u * math.sin(a), 16 * L.u, (255, 220, 60))
    if S["bubble"] and S["bubble"][2]:
        txt, g, fl = S["bubble"]
        bx = min(L.W - 190 * L.u, max(190 * L.u, fl[2] - 40)); by = max(170 if not L.v else 420, fl[3] - 200 * L.u)
        col = {"MOO!": (120, 90, 70), "OINK!": (240, 100, 150), "QUACK!": (240, 150, 20), "BAA!": (140, 140, 160), "WOOF!": (160, 100, 50),
               "Twinkle!": (240, 170, 20), "BOING!": (60, 170, 70), "TA-DA!": (150, 75, 200)}.get(txt, (232, 52, 52))
        B.bubble(d, bx, by, txt, col, pop(g, 0.35) * (1 - ease((g - 1.5) / 0.3)) * (0.85 if not L.v else 1.0))
    if S["roll_bubble"] is not None:
        g = S["roll_bubble"]; x0 = occ[0][1] if occ else L.W / 2
        B.bubble(d, x0 + 170 * L.u, L.headY - 250 * L.u, "ROLL OVER!", (232, 52, 52), pop(g, 0.3) * 0.9 * (1 - ease((g - 1.4) / 0.3)))
    if S.get("question") is not None:
        x0 = occ[0][1]
        for k in range(3):
            ph = (t * 0.8 + k / 3) % 1
            B.big_text(d, (x0 + 120 + k * 50, L.headY - 140 - ph * 120), "?", 70, (255, 220, 60), 1 - ph * 0.6)
    if S["confetti"] is not None:
        rnd = random.Random(5)
        for k in range(70):
            x = rnd.uniform(0, L.W); sp = rnd.uniform(250, 500); y = -40 + (S["confetti"] * sp + rnd.uniform(0, 300)) % (L.H + 80)
            c = B.RAINBOW[k % 6]; a = t * 5 + k
            d.polygon([(x + 12 * math.cos(a), y + 6 * math.sin(a)), (x - 12 * math.cos(a), y - 6 * math.sin(a)), (x - 12 * math.cos(a) + 6, y - 6 * math.sin(a) + 10)], fill=c)
    if S["badge"] is not None:
        badge(d, L, S["badge"], max(0.85, pop(S["badge_pop"], 0.45)) if S["badge_pop"] < 2 else 1.0)
    for kind, txt, sz, s, y in S["texts"]:
        if kind == "rain": B.rainbow_text(d, L.W / 2, y, txt, sz, s)
        elif kind == "count": B.big_text(d, (L.W / 2, y), txt, sz, (255, 220, 60), s)
        else: B.big_text(d, (L.W / 2, y), txt, sz, (255, 255, 255), s)
    if S["kara"]: karaoke(d, L, S["kara"], t, 75 if not L.v else 300, S.get("kara_night", False))
    if S.get("fast"):
        B.big_text(d, (L.badge[0], 160), "FAST!", 56, (232, 52, 52), 1.0)
    if S["sub"]: B.subscribe_button(d, L.W / 2, 300, S["sub"])
    if S["dim"] > 0:
        dark = Image.new("RGB", img.size, (12, 12, 45)); img = Image.blend(img, dark, S["dim"])
        if S["kara"]:
            d = ImageDraw.Draw(img); karaoke(d, L, S["kara"], t, 75 if not L.v else 300, True)
    if S["rewind"] > 0:
        d = ImageDraw.Draw(img); r = S["rewind"]; rnd = random.Random(int(t * 30))
        for k in range(18):
            y = rnd.uniform(0, L.H); d.rectangle([0, y, L.W, y + rnd.uniform(3, 12)], fill=(255, 255, 255))
        for k in range(2):
            x = L.W / 2 - 60 + k * 70
            d.polygon([(x + 60, L.H / 2 - 60), (x + 60, L.H / 2 + 60), (x, L.H / 2)], fill=(255, 255, 255), outline=OUTL)
        img = Image.blend(img, Image.new("RGB", img.size, (90, 140, 255)), 0.25 * r)
    if 4.4 < t < 5.0:
        d = ImageDraw.Draw(img); k = (t - 4.4) / 0.6
        for x in L.slots(10): dust(d, x, L.headY + 40, k, L.u)
    if S["shake"] > 0:
        rnd = random.Random(int(t * 60)); dx, dy = rnd.uniform(-1, 1) * 22 * S["shake"], rnd.uniform(-1, 1) * 22 * S["shake"]
        base = Image.new("RGB", img.size, (40, 30, 60)); base.paste(img, (int(dx), int(dy))); img = base
    return img

def frame(t):
    return B.cinematic(draw_scene(scene(t), t, LAY), warm=0.02, vignette=0.12)

def thumbnail(path):
    L = LAY; S = dict(occ=[], fly=[], badge=10, badge_pop=9, bubble=None, shake=0, wave=0.5, dim=0, kara=None, texts=[], dizzy=None, dust=None,
                      roll_bubble=None, zzz=False, confetti=None, rewind=0, sub=None)
    xs = L.slots(10)
    for i, nm in enumerate(ORDER[:9]): S["occ"].append((nm, xs[i], "talk" if nm == "barsy" else "wow", (-12 if i % 2 else 12)))
    S["fly"].append(("papa", "oof", 1640, 640, -35, 1.25, False))
    S["roll_bubble"] = 1.0
    img = draw_scene(S, 0.3, L); d = ImageDraw.Draw(img)
    B.rainbow_text(d, 760, 120, "TEN IN THE BED!", 150)
    B.cinematic(img, vignette=0.1).resize((1280, 720), Image.LANCZOS).save(path, quality=92)

MOUTH = {}
if __name__ == "__main__":
    out, mode = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    print("TOTAL", TOTAL, "S1", MEET_END, S1_END, "COUNT", COUNT0, COUNT_END, "S2", SONG2[0]["t0"], S2_END, "BED", BED0, "TW", TW0, "GN", GN0)
    wav = os.path.join(out, "tenbed_audio.wav")
    if mode == "audio" or not os.path.exists(wav): build_audio(wav)
    if mode == "preview":
        ts = [float(x) for x in sys.argv[3].split(",")]
        ims = [frame(tt).resize((640, 360)) for tt in ts]
        c = Image.new("RGB", (1280, 360 * ((len(ims) + 1) // 2)), "white")
        for i, im in enumerate(ims): c.paste(im, ((i % 2) * 640, (i // 2) * 360))
        c.save(os.path.join(out, "tenbed_prev.jpg")); thumbnail(os.path.join(out, "tenbed_thumb.jpg"))
    elif mode == "full":
        build_audio(wav)
        print(B.render_video(frame, TOTAL, wav, os.path.join(out, "ten_in_the_bed_barsy.mp4"), tmp_dir=os.path.join(out, ".chunks_tenbed")))
        thumbnail(os.path.join(out, "thumbnail_tenbed.jpg"))
