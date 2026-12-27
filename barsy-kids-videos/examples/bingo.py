"""BINGO — 16:9, ~3:10. Farm yard, Papa the farmer sings, Bingo the dog in the middle, five giant letter blocks.
Every verse one more block flips to CLAP (kids clap along), then a SUPER FAST verse with all claps -> all letters back.
PD song, original visuals."""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import hush as Hh
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1920, 1080
GROUND = 960
LET = "BINGO"; LCOL = [(232, 52, 52), (250, 140, 30), (60, 185, 80), (45, 110, 230), (150, 75, 200)]
BX = [600 + i * 180 for i in range(5)]; BY = 250; BS = 150
M1 = ["G4", "C5", "C5", "G4", "G4", "A4", "A4", "G4", "G4", "C5", "C5", "D5", "D5", "E5", "C5"]
MB = [["E5", "E5", "F5", "F5", "F5"], ["D5", "D5", "E5", "E5", "E5"], ["C5", "C5", "D5", "D5", "D5"]]
M5 = ["C5", "B4", "G4", "A4", "B4", "C5", "C5"]
CH1 = ["C", "F", "G", "C"]; CHB = [["C", "C"], ["G", "G"], ["F", "F"]]; CH5 = ["G", "C"]

HOOK, MEET = 6.0, 7.0
VERSES = [dict(claps=c, bpm=118, banner=None if c == 0 else f"CLAP for {LET[c - 1]}!") for c in range(6)]
VERSES.append(dict(claps=0, bpm=168, banner="SUPER FAST!"))
LINES = []; VT = []
t = HOOK + MEET
for vi, V in enumerate(VERSES):
    if V["banner"]: t += 3.0
    beat = 60 / V["bpm"]; v0 = t; c = V["claps"]
    L = K.line("There was a far ~mer had a dog and Bin ~go was his name ~-o.", M1, [1] * 14 + [2], t, beat, rest=0, v=vi, li=0)
    LINES.append(L); t = L["t1"]
    for r in range(3):
        toks = " ".join("clap!" if i < c else LET[i] for i in range(5))
        L = K.line(toks, MB[r], [1, 1, 1, 1, 2], t, beat, rest=2, v=vi, li=1 + r, claps=c)
        LINES.append(L); t = L["t1"]
    L = K.line("And Bin ~go was his name ~-o!", M5, [1, 1, 1, 1, 1, 1, 2], t, beat, rest=0, v=vi, li=4)
    LINES.append(L); t = L["t1"]
    VT.append((v0, t))
OUTRO = t; TOTAL = OUTRO + 9.0

def verse_at(t):
    for vi, (a, b) in enumerate(VT):
        if a - (3.0 if VERSES[vi]["banner"] else 0) <= t < b: return vi
    return None

# ---------------- audio ----------------
def build_audio(path):
    mix = B.Mixer(TOTAL)
    mix.add(0.05, Hh.woof(), 0.9); mix.add(0.35, Hh.woof(), 0.9)
    for i in range(5):
        mix.pop(0.9 + i * 0.45, 0.35); mix.tone(0.9 + i * 0.45, K.NOTE[["C5", "D5", "E5", "F5", "G5"][i]], 0.3, 0.12, "toy")
        mix.add(0.9 + i * 0.45, B.la(K.NOTE[["C5", "D5", "E5", "F5", "G5"][i]] * 1.0, 0.3, 90 + i) * 1.6, 0.8, mouth="kid")
    mix.chime(3.3, (1046.5, 1318.5, 1568.0, 2093.0), 0.09); mix.add(3.6, B.word_yay(), 0.9, mouth="kid")
    K.groove(mix, 3.4, HOOK + MEET, 60 / 118, ["C", "F", "G", "C"])
    mix.add(HOOK + 1.5, Hh.woof(), 0.8); mix.add(HOOK + 1.8, Hh.woof(), 0.8)
    for vi, V in enumerate(VERSES):
        v0, v1 = VT[vi]; beat = 60 / V["bpm"]
        if V["banner"]:
            mix.riser(v0 - 3.0, 1.0, 0.14); mix.sweep(v0 - 2.0, 0.3, 500, 1500, 0.1); mix.pop(v0 - 1.8, 0.3)
            if V["claps"]: mix.clap(v0 - 1.5, 0.45); mix.clap(v0 - 1.2, 0.45)
            K.groove(mix, v0 - 1.0, v0, beat, ["G"], gain=0.5)
        for L in [x for x in LINES if x["v"] == vi]:
            ch = CH1 if L["li"] == 0 else (CH5 if L["li"] == 4 else CHB[L["li"] - 1])
            K.groove(mix, L["t0"], L["t1"], beat, ch, "bouncy", 0.9)
            if 1 <= L["li"] <= 3:
                c = L["claps"]
                for i, (n, s, d) in enumerate(zip(L["notes"], L["starts"], L["durs"])):
                    if i < c: mix.clap(s, 0.6); mix.clap(s + 0.02, 0.3)
                    else:
                        mix.add(s, B.la(K.NOTE[n], max(0.2, d * beat * 0.9), vi * 7 + i) * 1.6, 0.9, mouth="kid")
                        mix.tone(s, K.NOTE[n], d * beat, 0.12, "toy")
            else:
                K.sing(mix, L, 0.9, inst="toy", seed=vi * 20 + L["li"], mouth="papa")
        mix.add(v1 - 0.1, Hh.woof(), 0.7)
    K.groove(mix, OUTRO, TOTAL, 60 / 118, ["C", "F", "G", "C"])
    mix.add(OUTRO + 0.2, Hh.woof(), 0.8); mix.add(OUTRO + 0.5, Hh.woof(), 0.8)
    mix.add(OUTRO + 1.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.chime(OUTRO + 2.5, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.09)
    for k in range(8): mix.clap(OUTRO + 3 + k * 0.25, 0.3)
    return mix.save(path)

MOUTH = {}

# ---------------- drawing ----------------
def make_bg():
    img = B.gradient(W, H, (110, 195, 250), (210, 238, 255)); d = ImageDraw.Draw(img)
    K.cloud(d, 300, 140, 0.9); K.cloud(d, 1780, 130, 0.9)
    d.ellipse([-400, 640, 1000, 1200], fill=(150, 210, 110)); d.ellipse([900, 620, 2400, 1200], fill=(140, 205, 105))
    # barn (left back)
    d.polygon([(-40, 430), (170, 260), (380, 430)], fill=(200, 60, 55), outline=OUTL, width=7)
    d.rectangle([-20, 430, 360, 860], fill=(215, 70, 60), outline=OUTL, width=7)
    d.rectangle([90, 600, 250, 860], fill=(245, 240, 230), outline=OUTL, width=6)
    d.line([(90, 600), (250, 860)], fill=OUTL, width=6); d.line([(250, 600), (90, 860)], fill=OUTL, width=6)
    d.rectangle([130, 470, 210, 540], fill=(255, 230, 140), outline=OUTL, width=5)
    # fence
    d.rectangle([0, 740, W, 765], fill=(230, 200, 150), outline=OUTL, width=4); d.rectangle([0, 810, W, 835], fill=(230, 200, 150), outline=OUTL, width=4)
    for x in range(380, W, 130): d.rounded_rectangle([x, 700, x + 34, 880], radius=10, fill=(240, 215, 165), outline=OUTL, width=5)
    d.rectangle([0, 860, W, H], fill=(125, 195, 90)); K.grass(d, W, 870, seed=3); K.flowers(d, W, 900, 1060, n=20)
    # shelf for the blocks
    d.rounded_rectangle([BX[0] - 110, BY + BS / 2 + 8, BX[-1] + 110, BY + BS / 2 + 38], radius=10, fill=(190, 130, 80), outline=OUTL, width=5)
    return img
BG = make_bg()

def paw_clap(d, x, y, s, t):
    k = abs(math.sin(t * 9)) * 18 * s
    for sx in (-1, 1):
        cx = x + sx * (26 * s + k)
        d.ellipse([cx - 34 * s, y - 40 * s, cx + 34 * s, y + 40 * s], fill=(255, 230, 190), outline=OUTL, width=5)
        for j in range(3): d.ellipse([cx - 24 * s + j * 16 * s, y - 50 * s, cx - 12 * s + j * 16 * s, y - 32 * s], fill=(255, 230, 190), outline=OUTL, width=3)
    for a in (-0.6, 0, 0.6):
        d.line([(x + 70 * s * math.sin(a), y - 60 * s), (x + 95 * s * math.sin(a), y - 85 * s)], fill=(255, 180, 40), width=6)

def block(img, i, t, clapped, flip_k, hot, bounce):
    sz = int(BS); L = Image.new("RGBA", (sz + 20, sz + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    show_clap = clapped if flip_k >= 0.5 else (not clapped if flip_k > 0 else clapped)
    col = (255, 215, 60) if show_clap else LCOL[i]
    d.rounded_rectangle([10, 10, sz + 10, sz + 10], radius=26, fill=col, outline=OUTL, width=8)
    d.rounded_rectangle([22, 18, sz - 2, 40], radius=10, fill=tuple(min(255, c + 60) for c in col))
    if show_clap:
        d.text((sz / 2 + 10, sz / 2 + 12), "CLAP", font=B.font(46), fill=(232, 52, 52), stroke_width=4, stroke_fill=(255, 255, 255), anchor="mm")
        for a in (-0.7, 0, 0.7): d.line([(sz / 2 + 10 + 60 * math.sin(a), 46), (sz / 2 + 10 + 74 * math.sin(a), 30)], fill=OUTL, width=5)
    else: d.text((sz / 2 + 10, sz / 2 + 14), LET[i], font=B.font(118), fill=(255, 255, 255), stroke_width=6, stroke_fill=OUTL, anchor="mm")
    wx = max(0.06, abs(math.cos(math.pi * flip_k))) if 0 < flip_k < 1 else 1.0
    sc = 1.0 + (0.22 if hot else 0)
    L = L.resize((max(2, int(L.width * wx * sc)), int(L.height * sc)), Image.LANCZOS)
    img.paste(L, (int(BX[i] - L.width / 2), int(BY - L.height / 2 - bounce)), L)

def straw_hat(d, x, y, s):
    d.ellipse([x - 150 * s, y - 20 * s, x + 150 * s, y + 30 * s], fill=(240, 200, 100), outline=OUTL, width=6)
    d.rounded_rectangle([x - 85 * s, y - 95 * s, x + 85 * s, y + 10 * s], radius=int(30 * s), fill=(245, 210, 110), outline=OUTL, width=6)
    d.rectangle([x - 85 * s, y - 25 * s, x + 85 * s, y - 5 * s], fill=(232, 52, 52))

def frame(t):
    img = BG.copy(); d = ImageDraw.Draw(img)
    km = B.mouth_at(MOUTH.get("kid"), t); pm = B.mouth_at(MOUTH.get("papa"), t)
    vi = verse_at(t); L = K.line_at(LINES, t)
    claps = VERSES[vi]["claps"] if vi is not None else 0
    hot = -1; clap_now = False
    if L is not None and 1 <= L["li"] <= 3:
        idx = K.token_idx(L, t)
        if 0 <= idx < 5 and t - L["starts"][idx] < L["durs"][idx] * L["beat"]: hot = idx; clap_now = idx < L["claps"] and t - L["starts"][idx] < 0.2
    # blocks
    for i in range(5):
        appear = pop(t - 0.9 - i * 0.45, 0.3) if t < HOOK else 1.0
        if appear <= 0.02: continue
        flip_k = 0.0; clapped = i < claps
        if vi is not None and VERSES[vi]["banner"] and VERSES[vi]["claps"] and i == claps - 1:
            ft = t - (VT[vi][0] - 2.0); flip_k = clamp(ft / 0.6) if ft < 0.6 else 0.0
            if ft < 0: clapped = False
        if vi is not None and VERSES[vi]["claps"] == 0 and vi == len(VERSES) - 1:
            ft = t - (VT[vi][0] - 2.0)
            if ft < 0: clapped = True
            elif ft < 0.6: clapped, flip_k = False, ft / 0.6
        bounce = 30 * abs(math.sin(math.pi * (t - L["starts"][i]) / max(0.2, L["durs"][i] * L["beat"]))) if hot == i else 0
        if t < HOOK: bounce = 40 * (1 - appear) if appear < 1 else 0
        block(img, i, t, clapped, flip_k, hot == i, bounce)
    d = ImageDraw.Draw(img)
    # Papa farmer (right), sings line 1 + 5
    sing_p = L is not None and L["li"] in (0, 4)
    B.put(img, "papa", 0.74, 1470, GROUND + 20 - abs(math.sin(t * 4.2)) * 10, arm=150 if clap_now else 60 + 30 * math.sin(t * 4), arm_l=-28,
          mouth=pm, look=(-14, 0), laugh=t >= OUTRO)
    hy = B.head_y(0.74, GROUND + 20 - abs(math.sin(t * 4.2)) * 10); d = ImageDraw.Draw(img); straw_hat(d, 1470, hy - 132, 0.74)
    # Barsy claps (left)
    clapping = clap_now or (t >= OUTRO + 3)
    B.put(img, "kid", 0.66, 520, GROUND + 30 - (abs(math.sin(t * 6)) * 24 if clap_now or t >= OUTRO else 0), mirror=True,
          left_front=clapping, arm=-62 if clapping else 150 if hot >= 0 else 40, arm_l=62 if clapping else -40, mouth=km, laugh=t >= OUTRO)
    # Froggy on the fence post
    K.frog(img, 1770, GROUND + 30 - (abs(math.sin(t * 7)) * 50 if clap_now else 0), 0.6, 0)
    d = ImageDraw.Draw(img)
    # Bingo the dog (centre)
    wag = t * (1.8 if hot >= 0 else 1)
    jump = 12 * abs(math.sin(t * 6)) if (t < 1.0 or t >= OUTRO or (L is not None and L["li"] == 4)) else 0
    Hh.beast(d, "dog", 1000, GROUND + 40 - jump, 1.05, wag, mouth="open" if (t < 0.6 or (t > OUTRO and t < OUTRO + 0.8)) else "smile")
    if clap_now:
        B.big_text(d, (BX[hot], BY + 170), "CLAP!", 70, (255, 200, 40), pop(t - L["starts"][hot], 0.15))
        for k in range(6):
            a = k * 1.047 + t * 3; B.star(d, BX[hot] + 120 * math.cos(a), BY + 110 * math.sin(a), 16, B.RAINBOW[k])
    # texts
    if t < HOOK:
        if t < 0.8: B.bubble(d, 1250, 640, "WOOF!", (232, 52, 52), pop(t, 0.2))
        B.rainbow_text(d, W / 2, 75, "B-I-N-G-O!", 120, max(0.9, pop(t, 0.3)))
    elif t < HOOK + MEET:
        tl = t - HOOK
        B.big_text(d, (1000, 540), "This is BINGO!", 86, (232, 52, 52), pop(tl - 0.3, 0.35))
        if tl > 1.4: B.bubble(d, 1250, 640, "WOOF!", (232, 52, 52), pop(tl - 1.4, 0.2) * 0.8)
        B.rainbow_text(d, W / 2, 75, "BINGO", 110, pop(tl - 3.5, 0.4))
    elif vi is not None and t < VT[vi][0]:
        V = VERSES[vi]; bt = t - (VT[vi][0] - 3.0)
        z = pop(bt, 0.3) * (1 if bt < 2.5 else clamp((3.0 - bt) / 0.5))
        B.big_text(d, (W / 2, 520), V["banner"], 140, (232, 52, 52) if V["claps"] == 0 else LCOL[V["claps"] - 1], z)
    if L is not None: K.karaoke(d, L, t, W, 1025, size=64 if L["li"] in (0, 4) else 84)
    if t >= OUTRO:
        te = t - OUTRO
        B.rainbow_text(d, W / 2, 520, "Good dog, BINGO!", 120, pop(te - 0.3, 0.35))
        for k in range(5): B.heart(d, 1020 + 260 * math.cos(k * 1.256 + te * 1.5), 650 + 120 * math.sin(k * 1.256 + te * 1.5), 26, (255, 110, 150))
        B.subscribe_button(d, W / 2, 400, pop(te - 2.0, 0.4))
    if vi is not None:
        for j in range(len(VERSES)):
            x = 60 + j * 50; d.ellipse([x - 17, 40, x + 17, 74], fill=(255, 215, 60) if j <= vi else (255, 255, 255), outline=OUTL, width=4)
    return B.cinematic(img, vignette=0.08)

def thumbnail(path):
    img = BG.copy()
    for i in range(5): block(img, i, 0.3, i == 2, 0, i == 2, 0)
    d = ImageDraw.Draw(img)
    Hh.beast(d, "dog", 1000, GROUND + 60, 1.6, 0.3, mouth="open")
    B.put(img, "kid", 0.9, 450, GROUND + 60, mirror=True, left_front=True, arm=-62, arm_l=62, mouth=0.8)
    B.put(img, "papa", 1.0, 1640, GROUND + 60, arm=150, mouth=0.6, look=(-14, 0)); d = ImageDraw.Draw(img)
    straw_hat(d, 1640, B.head_y(1.0, GROUND + 60) - 178, 1.0)
    B.bubble(d, 1280, 560, "WOOF!", (232, 52, 52), 1.1)
    B.big_text(d, (W / 2, 470), "CLAP!", 110, (255, 200, 40))
    B.cinematic(img, vignette=0.1).resize((1280, 720), Image.LANCZOS).save(path, quality=92)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1), [(round(a, 1), round(b, 1)) for a, b in VT])
    K.main(sys.modules[__name__], "bingo_dog_song", (W, H))
