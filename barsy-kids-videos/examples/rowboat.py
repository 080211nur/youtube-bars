"""Row, Row, Row Your Boat — 16:9, ~3:05. Papa & Barsy row down a scrolling river; every verse they pass a new
friend who answers with its sound (duck, cow, sheep, pig, frog jumps INTO the boat, dog), a SUPER FAST verse,
a 3-voice ROUND, then a slow sunset/night 'life is but a dream' ending. PD song + original extra verses."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import hush as Hh
import farm as F
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1920, 1080
WATER_Y = 640
BOAT_X, BOAT_Y = 860, 800
M = [(["C5", "C5", "C5", "D5", "E5"], [1.5, 1.5, 1, .5, 1.5]),
     (["E5", "D5", "E5", "F5", "G5"], [1, .5, 1, .5, 3]),
     (["C6", "C6", "C6", "G5", "G5", "G5", "E5", "E5", "E5", "C5", "C5", "C5"], [.5] * 12),
     (["G5", "F5", "E5", "D5", "C5"], [1, .5, 1, .5, 3])]
CH = [["C", "C"], ["C", "G"], ["C", "C"], ["G", "C"]]
PD = ["Row, row, row your boat,", "gent ~ly down the stream.", "Mer ~ri ~ly, mer ~ri ~ly, mer ~ri ~ly, mer ~ri ~ly,", "life is but a dream."]
FRIENDS = [  # kind, where (5 tokens), sound word, hello (5 tokens), colour
    ("duck", "past the lit ~tle duck.", "Quack", "hel ~lo, Mis ~ter Duck!", (250, 200, 30)),
    ("cow", "past the farm ~er's cow.", "Moo", "hel ~lo, Mis ~sis Cow!", (120, 90, 70)),
    ("sheep", "past the wool ~ly sheep.", "Baa", "hel ~lo, lit ~tle sheep!", (150, 150, 170)),
    ("pig", "past the pink ~y pig.", "Oink", "hel ~lo, sil ~ly pig!", (240, 120, 150)),
    ("frog", "here comes jum ~py Frog!", "Boing", "Frog ~gy's in the boat!", (60, 185, 80)),
    ("dog", "past the hap ~py dog.", "Woof", "hel ~lo, pup ~py dog!", (200, 130, 70)),
]
HOOK, MEET = 6.0, 7.0
BEAT = 0.5
VERSES = [dict(kind="pd", beat=BEAT)] + [dict(kind=f[0], beat=BEAT, friend=f) for f in FRIENDS] + \
         [dict(kind="fast", beat=0.3, banner="SUPER FAST!"), dict(kind="round", beat=BEAT, banner="Let's sing a ROUND!"),
          dict(kind="dream", beat=0.66, banner=None)]
LINES = []; VT = []
t = HOOK + MEET
for vi, V in enumerate(VERSES):
    t += 2.6 if V.get("friend") else (3.0 if V.get("banner") else 0.6)
    v0 = t; b = V["beat"]
    if V.get("friend"):
        f = V["friend"]; s3 = " ".join([f[2], f[2], f[2] + ","] * 4)
        texts = [PD[0], f[1], s3, f[3]]
    else: texts = PD
    reps = 2 if V["kind"] == "round" else 1
    for r in range(reps):
        for li in range(4):
            L = K.line(texts[li], M[li][0], M[li][1], t, b, rest=0, v=vi, li=li, voice=0)
            LINES.append(L); t = L["t1"]
    if V["kind"] == "round":   # voices 2 and 3 enter 2 and 4 lines later
        for voice, off in ((1, 2), (2, 4)):
            tt = v0 + off * 6 * b
            for r in range(2):
                for li in range(4):
                    L = K.line(PD[li], M[li][0], M[li][1], tt, b, rest=0, v=vi, li=li, voice=voice)
                    LINES.append(L); tt = L["t1"]
        t = tt
    VT.append((v0, t))
OUTRO = t + 0.5; TOTAL = OUTRO + 9.0

def verse_at(t):
    for vi, (a, b) in enumerate(VT):
        pre = 2.6 if VERSES[vi].get("friend") else (3.0 if VERSES[vi].get("banner") else 0.6)
        if a - pre <= t < b + 0.01: return vi
    return None

def main_line(t):
    return K.line_at([L for L in LINES if L["voice"] == 0], t)

# ---------------- audio ----------------
def sound_of(kind, dur=0.35):
    if kind == "duck": return F.animal_sound("quack", dur)
    if kind == "cow": return F.animal_sound("moo", dur)
    if kind == "pig": return F.animal_sound("oink", dur)
    if kind == "sheep": return Hh.baa(dur)
    if kind == "dog": return Hh.woof()
    return None

def water(dur, seed=1):
    n = int(dur * K.SR); x = np.random.RandomState(seed).randn(n)
    for _ in range(3): x = np.convolve(x, np.ones(40) / 40, mode="same")
    return x * 3

def build_audio(path):
    mix = B.Mixer(TOTAL)
    mix.add(0, water(TOTAL), 0.05)
    # hook: splash + quack + "row row row!" fast
    mix.poof(0.1, 0.4); mix.add(0.3, F.animal_sound("quack", 0.3), 0.7); mix.add(0.7, F.animal_sound("quack", 0.3), 0.7)
    for k, n in enumerate(["C5", "C5", "C5", "D5", "E5"]):
        mix.add(1.3 + k * 0.32, B.la(K.NOTE[n], 0.28, k) * 1.6, 0.9, mouth="kid"); mix.tone(1.3 + k * 0.32, K.NOTE[n], 0.3, 0.12, "toy")
    mix.add(3.2, B.word_wee(), 0.9, mouth="kid"); mix.chime(3.4, (1046.5, 1318.5, 1568.0, 2093.0), 0.08)
    K.groove(mix, 3.0, HOOK + MEET, BEAT, ["C", "G"], "waltz")
    for vi, V in enumerate(VERSES):
        v0, v1 = VT[vi]; b = V["beat"]
        if V.get("friend"):
            mix.tone(v0 - 2.4, 1318.5, 0.2, 0.06, "glock"); mix.tone(v0 - 2.2, 1568.0, 0.4, 0.06, "glock")
            snd = sound_of(V["kind"])
            if snd is not None: mix.add(v0 - 1.6, snd, 0.7)
            else: mix.boing(v0 - 1.6, 0.3)
        elif V.get("banner"):
            mix.riser(v0 - 3.0, 1.0, 0.13); mix.chime(v0 - 1.9, (783.99, 1046.5, 1318.5), 0.08)
        style = "soft" if V["kind"] == "dream" else "waltz"
        for L in [x for x in LINES if x["v"] == vi]:
            if L["voice"] == 0: K.groove(mix, L["t0"], L["t1"], b, CH[L["li"]], style, 0.9 if style == "waltz" else 0.7)
            if V.get("friend") and L["li"] == 2:
                kind = V["kind"]
                for k, s_ in enumerate(L["starts"]):
                    snd = sound_of(kind, 0.26)
                    if snd is not None: mix.add(s_, snd, 0.55, mouth="kid" if k % 3 == 0 else None)
                    else: mix.boing(s_, 0.18)
                    mix.tone(s_, K.NOTE[L["notes"][k]], 0.2, 0.08, "toy")
                continue
            if L["voice"] == 0:
                K.sing(mix, L, 0.85 if V["kind"] != "dream" else 0.6, inst="toy" if V["kind"] != "dream" else "glock", seed=vi * 13 + L["li"])
            elif L["voice"] == 1:
                K.sing(mix, L, 0.5, pitch=0.5, inst="bass", seed=200 + L["li"], mouth="papa")
            else:
                for n, s_, d in zip(L["notes"], L["starts"], L["durs"]): mix.add(s_, B.la(K.NOTE[n] * 1.5, d * b * 0.9, 300) * 1.3, 0.5)
                for k, s_ in enumerate(L["starts"]):
                    if k % 2 == 0: mix.boing(s_, 0.05)
        if V["kind"] == "frog": mix.boing(VT[vi][0] + 6 * b * 1.9, 0.3); mix.thud(VT[vi][0] + 6 * b * 2, 0.4); mix.poof(VT[vi][0] + 6 * b * 2, 0.3)
    mix.chime(OUTRO + 0.4, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.07)
    K.groove(mix, OUTRO, TOTAL - 1, 0.66, ["C", "F", "G", "C"], "soft", 0.6)
    K.reverb(mix, 0.6)
    return mix.save(path, fade_out=3.0)

MOUTH = {}

# ---------------- scenery ----------------
TILE = 2400
def make_far():
    L = Image.new("RGBA", (TILE, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for k in range(-1, 7):
        x = k * 400; d.ellipse([x - 200, 150, x + 420, 620], fill=(150, 205, 120))
    rnd = random.Random(3)
    for k in range(14):
        x0 = k * 171 + rnd.randint(-30, 30); h = rnd.randint(110, 170)
        for x in (x0 - TILE, x0, x0 + TILE):
          d.rectangle([x - 14, 380 - h * 0.45, x + 14, 400], fill=(150, 100, 65), outline=OUTL, width=4)
          for (dx, dy, r) in [(0, -h, h * 0.42), (-h * 0.28, -h * 0.75, h * 0.32), (h * 0.28, -h * 0.75, h * 0.32)]:
            d.ellipse([x + dx - r, 390 + dy - r, x + dx + r, 390 + dy + r], fill=(80, 170, 85), outline=OUTL, width=4)
    d.rectangle([0, 395, TILE, 420], fill=(120, 190, 90))
    return L
FAR = make_far()
def make_near():
    L = Image.new("RGBA", (TILE, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rectangle([0, 60, TILE, 160], fill=(120, 195, 90))
    for x in range(0, TILE, 60): d.ellipse([x - 40, 30, x + 60, 100], fill=(120, 195, 90))
    rnd = random.Random(9)
    for _ in range(60):
        x = rnd.uniform(0, TILE); h = rnd.uniform(40, 90)
        d.line([(x, 70), (x + rnd.uniform(-10, 10), 70 - h)], fill=(80, 150, 70), width=7)
        if rnd.random() < 0.3: d.ellipse([x - 9, 70 - h - 26, x + 9, 70 - h + 6], fill=(150, 100, 60), outline=OUTL, width=3)
    K.flowers(d, TILE, 90, 150, seed=11, n=30)
    return L
NEAR = make_near()

def sky(k):
    """k: 0 day -> 1 night"""
    top = tuple(int(a + (b - a) * k) for a, b in zip((110, 195, 250), (22, 26, 72)))
    bot = tuple(int(a + (b - a) * k) for a, b in zip((205, 236, 255), (240, 150, 120) if k < 0.6 else (90, 70, 140)))
    return B.gradient(W, WATER_Y, top, bot)
SKY_CACHE = {}
def sky_c(k):
    q = round(k * 20) / 20
    if q not in SKY_CACHE: SKY_CACHE[q] = sky(q)
    return SKY_CACHE[q]

def paste_scroll(img, L, x_off, y):
    x0 = int(x_off) % L.width
    img.paste(L, (-x0, y), L); img.paste(L, (L.width - x0, y), L)

def night_k(t):
    vi = verse_at(t)
    if t >= OUTRO: return 1.0
    if vi is not None and VERSES[vi]["kind"] == "dream": return clamp((t - (VT[vi][0] - 0.6)) / 6.0)
    return 0.0

def boat(img, t, rock):
    L = Image.new("RGBA", (720, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.polygon([(20, 40), (700, 40), (600, 200), (120, 200)], fill=(232, 90, 70), outline=OUTL, width=8)
    d.rectangle([20, 40, 700, 76], fill=(255, 215, 60), outline=OUTL, width=6)
    for x in range(120, 640, 120): d.ellipse([x - 16, 110, x + 16, 142], fill=(255, 255, 255), outline=OUTL, width=4)
    d.text((360, 160), "BARSY", font=B.font(40), fill=(255, 255, 255), stroke_width=3, stroke_fill=OUTL, anchor="mm")
    L = L.rotate(rock, resample=Image.BICUBIC, center=(360, 120))
    img.paste(L, (BOAT_X - 360, BOAT_Y - 60), L)

def friend_x(vi, t):
    """friend glides in from the right, stops in the centre-right for the verse, then drifts out left."""
    v0, v1 = VT[vi]; a = v0 - 2.6
    if t < a: return None
    if t < v0: return 2200 - (2200 - 1450) * ease((t - a) / 2.0)
    if t < v1 - 1.2: return 1450
    return 1450 - 1700 * ease((t - (v1 - 1.2)) / 2.6)

def frame(t):
    nk = night_k(t)
    img = Image.new("RGB", (W, H)); img.paste(sky_c(nk), (0, 0)); d = ImageDraw.Draw(img)
    vi = verse_at(t); L = main_line(t)
    speed = 240 if (vi is None or VERSES[vi]["kind"] != "fast") else 520
    if vi is not None and VERSES[vi]["kind"] == "dream": speed = 120
    x = t * speed
    if nk > 0.3:
        for (sx, sy, r, ph, sp) in Hh.STARS[:60]:
            a = clamp((nk - 0.3) / 0.5) * (0.5 + 0.5 * math.sin(t * sp + ph))
            if a > 0.1: Hh.tiny_star(d, sx, sy * 0.8, r, a)
        img.paste(Hh.MOON, (1500, -30 + int(200 * (1 - nk))), Hh.MOON)
    else:
        K.sun(d, 1650, 150 + 300 * nk, 80, t)
        K.cloud(d, (300 - x * 0.05) % 2300 - 200, 120, 0.8); K.cloud(d, (1200 - x * 0.05) % 2300 - 200, 90, 1.0)
    paste_scroll(img, FAR, x * 0.35, WATER_Y - 400)
    d = ImageDraw.Draw(img)
    wc = tuple(int(a + (b - a) * nk) for a, b in zip((90, 170, 240), (40, 60, 130)))
    d.rectangle([0, WATER_Y, W, H], fill=wc)
    for row in range(7):
        yy = WATER_Y + 30 + row * 55; off = (x * (0.6 + row * 0.12)) % 160
        for xx in range(-160, W + 160, 160):
            d.arc([xx - off, yy, xx - off + 90, yy + 26], 200, 340, fill=(200, 230, 255), width=5)
    if nk > 0.3: d.ellipse([1480, WATER_Y + 40, 1700, WATER_Y + 90], fill=(255, 240, 180))
    # friend on the far bank / water
    f_on = None
    if vi is not None and VERSES[vi].get("friend"):
        fx = friend_x(vi, t)
        if fx is not None:
            kind = VERSES[vi]["kind"]; f_on = kind
            talking = L is not None and L["li"] == 2 and L["v"] == vi
            mo = 0.9 if talking and (t - L["starts"][K.token_idx(L, t)]) < 0.2 else 0.0
            if kind in ("cow", "pig", "sheep"):
                F.animal(d, kind, fx, WATER_Y + 25, 0.8, mo, t, (t % 3) < 0.12)
            elif kind == "duck":
                F.animal(d, "duck", fx, WATER_Y + 130 + 8 * math.sin(t * 3), 0.75, mo, t, False)
            elif kind == "dog":
                Hh.beast(d, "dog", fx, WATER_Y + 30, 0.85, t * 1.5, mouth="open" if mo else "smile")
            elif kind == "frog":
                v0 = VT[vi][0]; jt = v0 + 6 * VERSES[vi]["beat"] * 1.9
                if t < jt: K.frog(img, fx, WATER_Y + 40 - abs(math.sin(t * 6)) * 40, 0.75); d = ImageDraw.Draw(img)
                elif t < jt + 0.6:
                    k = (t - jt) / 0.6; K.frog(img, fx + (BOAT_X + 250 - fx) * k, WATER_Y + 20 + (BOAT_Y - 30 - WATER_Y - 20) * k - 300 * math.sin(math.pi * k), 0.55, 360 * k)
                    d = ImageDraw.Draw(img)
            if talking:
                B.bubble(d, fx + 200, WATER_Y - 330, VERSES[vi]["friend"][2].upper() + "!", VERSES[vi]["friend"][4], pop(t - L["t0"], 0.25) * 0.85)
    # boat + crew
    rock = 4 * math.sin(t * 2.2); bob = 10 * math.sin(t * 2.2)
    row_ph = t * (2 * math.pi / (12 * VERSES[vi]["beat"] if vi is not None else 6)) * 2
    km = B.mouth_at(MOUTH.get("kid"), t); pm = B.mouth_at(MOUTH.get("papa"), t)
    sleepy = nk > 0.5
    ox = 40 * math.sin(row_ph)
    for side in (-1,):
        d.line([(BOAT_X - 230 + ox, BOAT_Y - 150 + bob), (BOAT_X - 420 + ox * 2, BOAT_Y + 90 + bob)], fill=(150, 100, 60), width=16)
        d.ellipse([BOAT_X - 470 + ox * 2, BOAT_Y + 60 + bob, BOAT_X - 380 + ox * 2, BOAT_Y + 130 + bob], fill=(150, 100, 60), outline=OUTL, width=4)
    B.put(img, "papa", 0.62, BOAT_X - 170, BOAT_Y + 60 + bob, arm=60 + 40 * math.sin(row_ph), arm_l=-60 - 40 * math.sin(row_ph),
          mouth=pm, eyes="half" if sleepy else "normal")
    waving = f_on is not None and L is not None and L["li"] == 3
    B.put(img, "kid", 0.55, BOAT_X + 120, BOAT_Y + 70 + bob, mirror=True, arm=150 if waving else 60 + 40 * math.sin(row_ph), arm_l=-60 - 40 * math.sin(row_ph),
          mouth=km, laugh=(L is not None and L["li"] == 2 and not sleepy), eyes="half" if sleepy else "normal", blink=sleepy and (t % 2) < 0.8)
    frog_in = vi is not None and (vi > 5 or (vi == 5 and t > VT[5][0] + 6 * BEAT * 1.9 + 0.6)) or t >= OUTRO
    if frog_in: K.frog(img, BOAT_X + 290, BOAT_Y - 10 + bob, 0.42, rock)
    boat(img, t, rock)
    d = ImageDraw.Draw(img)
    paste_scroll(img, NEAR, x * 1.4, H - 130)
    d = ImageDraw.Draw(img)
    # texts
    if t < HOOK:
        B.rainbow_text(d, W / 2, 110, "ROW, ROW, ROW YOUR BOAT!", 104, max(0.92, pop(t, 0.3)))
        if t < 1.2: F.animal(d, "duck", 1450, WATER_Y + 120, 0.6, 0.9, t, False); B.bubble(d, 1500, 500, "QUACK!", (250, 170, 30), pop(t, 0.2))
        if t > 3.2: B.bubble(d, BOAT_X + 300, 380, "WHEE!", (45, 110, 230), pop(t - 3.2, 0.25) * 0.85)
    elif t < HOOK + MEET:
        B.rainbow_text(d, W / 2, 110, "Row, Row, Row Your Boat", 100, pop(t - HOOK - 0.5, 0.4))
        B.big_text(d, (W / 2, 260), "with Barsy & Papa", 70, (255, 255, 255), pop(t - HOOK - 1.5, 0.4))
    elif vi is not None and t < VT[vi][0]:
        V = VERSES[vi]; bt = t - VT[vi][0]
        if V.get("banner"):
            z = pop(bt + 3.0, 0.3) * clamp(-bt / 0.4); B.big_text(d, (W / 2, 260), V["banner"], 130, (232, 52, 52), z)
        elif V.get("friend"):
            B.big_text(d, (W / 2, 220), "Who's that?", 100, (255, 255, 255), pop(bt + 2.6, 0.3) * clamp(-bt / 0.3))
    if L is not None:
        K.karaoke(d, L, t, W, 1020, dark=nk > 0.5, size=60)
        if VERSES[L["v"]]["kind"] == "round":
            for j, (nm, col) in enumerate([("Barsy", (45, 110, 230)), ("Papa", (232, 52, 52)), ("Froggy", (60, 185, 80))]):
                LL = K.line_at([x for x in LINES if x["v"] == L["v"] and x["voice"] == j], t)
                on = LL is not None
                d.rounded_rectangle([60, 120 + j * 80, 380, 180 + j * 80], radius=30, fill=col if on else (200, 200, 210), outline=OUTL, width=5)
                d.text((220, 150 + j * 80), nm, font=B.font(40), fill=(255, 255, 255), anchor="mm")
    if t >= OUTRO:
        te = t - OUTRO
        B.big_text(d, (W / 2, 250), "Sweet dreams!", 120, (255, 220, 60), pop(te - 0.3, 0.4))
        B.subscribe_button(d, W / 2, 420, pop(te - 2.0, 0.4))
    if vi is not None:
        for j in range(len(VERSES)):
            xx = 60 + j * 46; d.ellipse([xx - 16, 40, xx + 16, 72], fill=(255, 215, 60) if j <= vi else (255, 255, 255), outline=OUTL, width=4)
    return B.cinematic(img, vignette=0.08)

def thumbnail(path):
    global BOAT_X
    img = Image.new("RGB", (W, H)); img.paste(sky_c(0), (0, 0)); d = ImageDraw.Draw(img)
    K.sun(d, 1700, 140, 80, 0); paste_scroll(img, FAR, 300, WATER_Y - 400); d = ImageDraw.Draw(img)
    d.rectangle([0, WATER_Y, W, H], fill=(90, 170, 240))
    for row in range(7):
        for xx in range(-160, W + 160, 160): d.arc([xx, WATER_Y + 30 + row * 55, xx + 90, WATER_Y + 56 + row * 55], 200, 340, fill=(200, 230, 255), width=5)
    B.put(img, "papa", 0.7, BOAT_X - 180, BOAT_Y + 70, arm=120, arm_l=-60, mouth=0.7)
    B.put(img, "kid", 0.62, BOAT_X + 130, BOAT_Y + 80, mirror=True, arm=150, arm_l=-150, mouth=0.9)
    K.frog(img, BOAT_X + 300, BOAT_Y - 10, 0.5); boat(img, 0, 0); d = ImageDraw.Draw(img)
    F.animal(d, "duck", 1550, WATER_Y + 130, 0.75, 0.9, 0.3, False)
    B.big_text(d, (W / 2, 140), "ROW, ROW,", 140, (232, 52, 52)); B.big_text(d, (W / 2, 300), "ROW YOUR BOAT!", 130, (45, 110, 230))
    B.bubble(d, 1600, 520, "QUACK!", (250, 170, 30), 1.0)
    B.cinematic(img, vignette=0.1).resize((1280, 720), Image.LANCZOS).save(path, quality=92)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1), [(round(a, 1), round(b, 1)) for a, b in VT])
    K.main(sys.modules[__name__], "row_row_row_your_boat", (W, H))
