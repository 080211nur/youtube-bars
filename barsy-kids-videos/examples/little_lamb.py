"""Barsy Had a Little Lamb (Mary Had a Little Lamb tune) — 16:9, ~3:10. A fluffy lamb follows Barsy everywhere:
the park (down the slide, WHEE), to school (pops up at the next desk - BAA! - Teacher Papa: 'No lambs at school!',
then everyone laughs and plays), into the bath (SPLASH, bubbly mess), sing-along, SUPER FAST, and a soft bedtime
ending where both fall asleep. PD tune/lyric adapted with original new verses + visuals."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import hush as Hh
import farm as F
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1920, 1080
FLOOR = 985

def fit(cont, n): return [cont[min(len(cont) - 1, round(i * (len(cont) - 1) / max(1, n - 1)))] for i in range(n)]
MA = ["E5", "D5", "C5", "D5", "E5", "E5", "E5"]; MB = ["D5", "D5", "D5", "E5", "G5", "G5"]; MD = ["E5", "D5", "D5", "E5", "D5", "C5"]
def dA(n): return [1, 1, 1, 1, 1, 1, 2] if n == 7 else [.5, .5, 1, 1, 1, 1, 1, 2]
def mA(n): return MA if n == 7 else ["E5", "E5", "D5", "C5", "D5", "E5", "E5", "E5"]
DB = [1, 1, 2, 1, 1, 2]; DD = [1, 1, 1, 1, 1, 3]
CH = [["C"], ["G", "C"], ["C"], ["G", "C"]]

VV = [dict(scene="park", act="walk", banner=None, bpm=104, l=["Bar ~sy had a lit ~tle lamb,", "lit ~tle lamb, lit ~tle lamb,", "Bar ~sy had a lit ~tle lamb,", "its fleece was white as snow."]),
      dict(scene="park", act="slide", banner="EVERYWHERE!", bpm=104, l=["And ev ~ery ~where that Bar ~sy went,", "Bar ~sy went, Bar ~sy went,", "ev ~ery ~where that Bar ~sy went,", "the lamb was sure to go!"]),
      dict(scene="school", act="school", banner="TO SCHOOL!", bpm=104, l=["It fol ~lowed him to school one day,", "school one day, school one day,", "It fol ~lowed him to school one day,", "which was a ~gainst the rules!"]),
      dict(scene="school", act="laugh", banner="HA HA HA!", bpm=104, l=["It made the chil ~dren laugh and play,", "laugh and play, laugh and play,", "It made the chil ~dren laugh and play,", "to see a lamb at school!"]),
      dict(scene="bath", act="bath", banner="BATH TIME!", bpm=104, l=["It fol ~lowed him in ~to the bath,", "splash splash splash, splash splash splash,", "It fol ~lowed him in ~to the bath,", "and made a bub ~bly mess!"]),
      dict(scene="park", act="slide", banner="ONE MORE SLIDE!", bpm=104, l=["Down the slide went Bar ~sy, WHEE!", "whee whee whee, whee whee whee,", "Down the slide went Bar ~sy, WHEE!", "the lamb went WHEE ~ee too!"]),
      dict(scene="park", act="walk", banner="PAPA'S TURN!", bpm=104, l=["Pa ~pa had a lit ~tle lamb,", "lit ~tle lamb, lit ~tle lamb,", "Pa ~pa had a lit ~tle lamb,", "and it said BAA to him!"]),
      dict(scene="park", act="walk", banner="FROGGY'S TURN!", bpm=104, l=["Frog ~gy had a lit ~tle lamb,", "lit ~tle lamb, lit ~tle lamb,", "Frog ~gy had a lit ~tle lamb,", "they hopped a ~round all day!"]),
      dict(scene="park", act="walk", banner="SING ALONG!", bpm=104, l=["Bar ~sy had a lit ~tle lamb,", "lit ~tle lamb, lit ~tle lamb,", "Bar ~sy had a lit ~tle lamb,", "its fleece was white as snow."]),
      dict(scene="park", act="walk", banner="SUPER SLOW...", bpm=72, l=["Bar ~sy had a lit ~tle lamb,", "lit ~tle lamb, lit ~tle lamb,", "Bar ~sy had a lit ~tle lamb,", "its fleece was white as snow."]),
      dict(scene="park", act="fast", banner="SUPER FAST!", bpm=160, l=["Bar ~sy had a lit ~tle lamb,", "lit ~tle lamb, lit ~tle lamb,", "Bar ~sy had a lit ~tle lamb,", "its fleece was white as snow."]),
      dict(scene="bed", act="bed", banner="GOOD NIGHT...", bpm=84, l=["It fol ~lowed him to bed at night,", "bed at night, bed at night,", "It fol ~lowed him to bed at night,", "and both fell fast a ~sleep."])]

HOOK, MEET = 5.0, 8.0
LINES = []; VT = []
t = HOOK + MEET
for vi, v in enumerate(VV):
    if v["banner"]: t += 3.0
    beat = 60 / v["bpm"]; v0 = t
    for li, tx in enumerate(v["l"]):
        n = len(tx.split())
        mel, dd = [(mA(n), dA(n)), (fit(MB, n), DB if n == 6 else [.5] * (n - 1) + [8 - .5 * (n - 1)]), (mA(n), dA(n)), (fit(MD, n), DD)][li]
        L = K.line(tx, mel, dd, t, beat, rest=0.25 if li % 2 == 0 else 0.4, v=vi, li=li); LINES.append(L); t = L["t1"]
    VT.append((v0, t))
OUTRO = t + 0.4; TOTAL = OUTRO + 11.0

def verse_at(t):
    for vi, (a, b) in enumerate(VT):
        if a - 3.0 <= t < b: return vi
    return None
def vline(vi, li): return next(x for x in LINES if x["v"] == vi and x["li"] == li)

# ---------------- audio ----------------
def splash_noise(dur=0.6):
    n = int(dur * K.SR); x = np.random.RandomState(8).randn(n); x = np.convolve(x, np.ones(9) / 9, mode="same")
    return x * np.exp(-np.arange(n) / K.SR * 6) * 1.4

def build_audio(path):
    mix = B.Mixer(TOTAL)
    mix.add(0.3, Hh.baa(0.6), 0.9); mix.sweep(0.9, 0.8, 1200, 300, 0.12); mix.add(1.0, B.word_wee(), 0.8, mouth="kid")
    mix.boing(1.8, 0.3); mix.add(2.3, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    K.groove(mix, 2.0, HOOK + MEET, 60 / 104, ["C", "G", "C", "G"], gain=0.8)
    mix.add(HOOK + 2.0, Hh.baa(0.5), 0.8); mix.add(HOOK + 5.0, Hh.baa(0.5), 0.8)
    for vi, v in enumerate(VV):
        v0, v1 = VT[vi]; beat = 60 / v["bpm"]
        if v["banner"]:
            mix.riser(v0 - 3.0, 1.0, 0.12); mix.chime(v0 - 2.0, (783.99, 1046.5, 1318.5), 0.08)
            K.groove(mix, v0 - 1.4, v0, beat, ["G"], gain=0.5)
        style = "soft" if v["scene"] == "bed" else "bouncy"
        for L in [x for x in LINES if x["v"] == vi]:
            K.groove(mix, L["t0"], L["t1"], beat, CH[L["li"]], style, 0.85)
            if v["banner"] == "PAPA'S TURN!": K.sing(mix, L, 0.9, pitch=0.5, inst="toy", seed=vi * 23 + L["li"] * 5, mouth="papa")
            elif v["banner"] == "FROGGY'S TURN!": K.sing(mix, L, 0.8, pitch=1.3, inst="glock", seed=vi * 23 + L["li"] * 5, mouth=None)
            else: K.sing(mix, L, 0.9 if v["scene"] != "bed" else 0.7, inst="toy" if v["scene"] != "bed" else "glock", seed=vi * 23 + L["li"] * 5)
            if v["banner"] == "SING ALONG!": K.sing(mix, L, 0.35, pitch=0.5, inst=None, seed=91, mouth="papa")
        L1, L3 = vline(vi, 1), vline(vi, 3)
        if v["act"] != "bed": mix.add(L1["t1"] - 0.3, Hh.baa(0.5), 0.6)
        if v["act"] == "slide": mix.sweep(L3["t0"], 1.0, 1300, 300, 0.12); mix.add(L3["t0"], B.word_wee(), 0.8, mouth="kid"); mix.boing(L3["t0"] + 1.6, 0.25)
        if v["act"] == "school": mix.add(vline(vi, 0)["t1"] - 0.4, Hh.baa(0.6), 0.9); mix.boing(vline(vi, 0)["t1"] - 0.4, 0.25)
        if v["act"] == "laugh": mix.add(L3["t0"], B.load_clip("ha_ha_ha"), 0.8, mouth="kid")
        if v["act"] == "bath":
            for k in range(6): mix.add(L1["starts"][k], splash_noise(0.3), 0.3)
            mix.add(vline(vi, 0)["t1"] - 0.3, splash_noise(), 0.5)
            for k in range(8): mix.pop(L3["t0"] + k * 0.25, 0.15)
        if v["act"] != "bed": mix.add(v1 - 0.5, B.word_yay(), 0.6, mouth="kid")
    for k in range(8): mix.tone(OUTRO - 6 + k * 0.6, K.NOTE[["C6", "G5", "E5", "C5"][k % 4]], 0.8, 0.04, "bell")
    K.groove(mix, OUTRO, TOTAL, 60 / 84, ["C", "F", "G", "C"], "soft")
    mix.chime(OUTRO + 1.0, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.07)
    return mix.save(path)

MOUTH = {}

# ---------------- backgrounds ----------------
def bg_park():
    img = B.gradient(W, H, (130, 205, 250), (220, 242, 255)); d = ImageDraw.Draw(img)
    K.cloud(d, 330, 130, 0.9); K.cloud(d, 1150, 100, 0.7)
    d.ellipse([-300, 560, 1100, 1000], fill=(150, 210, 120)); d.ellipse([800, 580, 2300, 1000], fill=(140, 200, 110))
    d.rectangle([0, 860, W, H], fill=(125, 195, 90))
    d.rectangle([220, 420, 270, 880], fill=(140, 95, 60), outline=OUTL, width=5)
    for (x, y, r) in [(245, 380, 150), (150, 450, 100), (340, 450, 100)]: d.ellipse([x - r, y - r, x + r, y + r], fill=(90, 170, 80), outline=OUTL, width=5)
    # slide
    d.rectangle([1300, 570, 1330, FLOOR], fill=(232, 52, 52), outline=OUTL, width=4); d.rectangle([1440, 570, 1470, FLOOR], fill=(232, 52, 52), outline=OUTL, width=4)
    for y in range(640, FLOOR, 85): d.line([(1315, y), (1455, y)], fill=OUTL, width=7)
    d.rectangle([1290, 560, 1480, 590], fill=(250, 200, 40), outline=OUTL, width=5)
    d.polygon([(1470, 570), (1520, 570), (1760, 930), (1760, 985), (1710, 985)], fill=(45, 110, 230), outline=OUTL)
    K.grass(d, W, 870); K.flowers(d, W, 900, 1070, seed=5, n=30)
    return img

def bg_school():
    img = B.gradient(W, H, (255, 240, 210), (255, 248, 230)); d = ImageDraw.Draw(img)
    d.rectangle([0, 800, W, H], fill=(200, 160, 120)); d.line([(0, 800), (W, 800)], fill=OUTL, width=5)
    d.rounded_rectangle([560, 110, 1360, 500], radius=16, fill=(60, 110, 80), outline=(160, 110, 70), width=16)
    d.text((960, 300), "A B C  1 2 3", font=B.font(110), fill=(255, 255, 255), anchor="mm")
    d.rounded_rectangle([90, 140, 400, 420], radius=16, fill=(170, 220, 255), outline=OUTL, width=6)
    d.line([(245, 140), (245, 420)], fill=OUTL, width=5); d.line([(90, 280), (400, 280)], fill=OUTL, width=5)
    for k, x in enumerate(range(1500, 1860, 70)): d.rectangle([x, 160, x + 50, 230], fill=B.RAINBOW[k % 6], outline=OUTL, width=3)
    return img

def bg_bath():
    img = Image.new("RGB", (W, H), (200, 235, 245)); d = ImageDraw.Draw(img)
    for x in range(0, W, 120):
        for y in range(0, 820, 120): d.rectangle([x + 3, y + 3, x + 117, y + 117], fill=(215, 242, 250), outline=(180, 220, 235), width=3)
    d.rectangle([0, 820, W, H], fill=(150, 200, 230))
    d.ellipse([1500, 150, 1750, 420], fill=(230, 245, 255), outline=OUTL, width=6)   # mirror
    for k in range(3): d.ellipse([1580 + k * 40, 600, 1610 + k * 40, 630], fill=(255, 200, 220), outline=OUTL, width=3)
    d.rectangle([1540, 630, 1720, 650], fill=(255, 255, 255), outline=OUTL, width=4)
    return img

def bg_bed():
    img = B.gradient(W, H, (40, 40, 90), (80, 70, 130)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([1380, 120, 1780, 480], radius=20, fill=(20, 30, 70), outline=OUTL, width=8)
    d.line([(1580, 120), (1580, 480)], fill=OUTL, width=6); d.line([(1380, 300), (1780, 300)], fill=OUTL, width=6)
    d.ellipse([1640, 160, 1730, 250], fill=(255, 240, 170))
    for k in range(10): rnd = random.Random(k); B.star(d, rnd.uniform(1400, 1760), rnd.uniform(140, 460), 8, (255, 240, 170))
    d.rectangle([0, 820, W, H], fill=(90, 70, 110))
    return img

BGS = dict(park=bg_park(), school=bg_school(), bath=bg_bath(), bed=bg_bed())

_LAMB = {}
def lamb(img, x, feet, s=0.5, mouth=0.0, blink=False, rot=0.0, foam=False):
    key = (round(mouth, 1), blink, int(rot) // 10 * 10, foam)
    if key not in _LAMB:
        L = Image.new("RGBA", (700, 700), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
        F.animal(d, "sheep", 350, 680, 1.0, mouth, 0.3, blink)
        if foam:
            for k in range(12):
                rnd = random.Random(k); cx, cy = rnd.uniform(160, 540), rnd.uniform(160, 420); r = rnd.uniform(30, 60)
                d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(235, 245, 255), outline=(160, 200, 230), width=4)
        if key[2]: L = L.rotate(key[2], resample=Image.BICUBIC, center=(350, 680))
        _LAMB[key] = L
    L = _LAMB[key]; Ls = L.resize((int(700 * s), int(700 * s)))
    img.paste(Ls, (int(x - Ls.width / 2), int(feet - Ls.height + 15 * s)), Ls)

def bubbles(d, t, n=20, y0=700, y1=980, seed=1):
    rnd = random.Random(seed)
    for k in range(n):
        x = rnd.uniform(500, 1500); sp = rnd.uniform(80, 200); ph = rnd.uniform(0, 1); r = rnd.uniform(14, 34)
        y = y1 - ((t * sp / (y1 - y0 + 300)) + ph) % 1 * (y1 - y0 + 300)
        d.ellipse([x - r, y - r, x + r, y + r], outline=(150, 200, 240), width=4); d.ellipse([x - r * 0.4, y - r * 0.5, x - r * 0.1, y - r * 0.2], fill=(255, 255, 255))

def frame(t):
    vi = verse_at(t)
    if t < HOOK + MEET: scene, v = "park", None
    elif vi is None: scene, v = "bed", None
    else: v = VV[vi]; scene = v["scene"]
    img = BGS[scene].copy(); d = ImageDraw.Draw(img)
    km = B.mouth_at(MOUTH.get("kid"), t); pm = B.mouth_at(MOUTH.get("papa"), t)
    L = None; v0 = VT[vi][0] if vi is not None else 0
    if vi is not None and t >= v0: L = K.line_at([x for x in LINES if x["v"] == vi], t)
    act = v["act"] if v is not None else ("hook" if t < HOOK else ("meet" if t < HOOK + MEET else "end"))
    cheer = 1.0 if (vi is not None and t > VT[vi][1] - 0.6) else 0.0
    baa = 0.0
    if vi is not None and t >= v0:
        L1 = vline(vi, 1)
        if L1["t1"] - 0.3 <= t < L1["t1"] + 0.3: baa = 0.8
    if scene == "park":
        K.sun(d, 1780, 150, 75, t)
        if act in ("walk", "fast", "meet"):
            sp = 1.6 if act == "fast" else 0.9; ph = (t - (v0 if vi is not None else HOOK)) * sp * 0.25
            u = (math.sin(ph * math.pi * 2 - math.pi / 2) + 1) / 2; bx = 400 + 480 * u; fwd = math.cos(ph * math.pi * 2 - math.pi / 2) >= 0
            step = abs(math.sin(t * 8 * sp)) * 18
            lx = bx - 270 if fwd else bx + 270
            lamb(img, lx, FLOOR + 10 - abs(math.sin(t * 8 * sp + 1)) * 30, 0.72, baa, rot=0)
            B.put(img, "kid", 0.76, bx, FLOOR + 5 - step, mirror=not fwd, arm=60 + 30 * math.sin(t * 8 * sp), arm_l=-60 - 30 * math.sin(t * 8 * sp),
                  mouth=km, laugh=cheer > 0.5 and km < 0.2, look=(12 if fwd else -12, 0))
            if v is not None and v["banner"] in ("SING ALONG!", "PAPA'S TURN!"):
                B.put(img, "papa", 0.7, 1650, FLOOR + 15 - abs(math.sin(t * 5)) * 14, arm=150, arm_l=-60, mouth=pm, look=(-14, 0))
            K.frog(img, 1330 if act != "meet" else 1500, FLOOR + 10 - abs(math.sin(t * 6)) * 22, 0.5)
        elif act == "slide" or act == "hook":
            if act == "hook": tt = t; sl0 = 0.9
            else:
                L3 = vline(vi, 3); tt = t - v0; sl0 = L3["t0"] - v0
            # climb up (before), slide down together at sl0
            if tt < sl0 - 1.5:
                u = clamp(tt / max(0.1, sl0 - 1.5)); bx = 900 + 485 * ease(clamp(u * 2)); by = FLOOR - 420 * ease(clamp((u - 0.5) * 2))
                lamb(img, bx - 200 * (1 - ease(clamp((u - 0.5) * 2))), min(FLOOR + 10, by + 200), 0.55, baa)
                B.put(img, "kid", 0.62, bx, by + 5, mirror=True, arm=150, arm_l=-40, mouth=km, look=(12, -10))
            elif tt < sl0:
                bx, by = 1385, FLOOR - 420
                lamb(img, bx - 150, by + 10, 0.55, baa); B.put(img, "kid", 0.62, bx, by + 5, mirror=True, arm=150, arm_l=-150, mouth=km, look=(12, 0))
            else:
                u = clamp((tt - sl0) / 1.0); bx = 1495 + (1690 - 1495) * u; by = 565 + (950 - 565) * u
                if u >= 1: bx, by = 1690, FLOOR
                lamb(img, bx - 230 + 20 * u, by + 30 - (abs(math.sin(t * 7)) * 30 if u >= 1 else 0), 0.55, 0.8 if u < 1 else baa, rot=-30 if u < 1 else 0)
                B.put(img, "kid", 0.62, bx, by + 5 - (abs(math.sin(t * 7)) * 30 if u >= 1 else 0), mirror=True, arm=160, arm_l=-160, mouth=max(km, 0.6 if u < 1 else 0),
                      laugh=u >= 1, look=(12, 0), tilt=-8 if u < 1 else 0)
                d = ImageDraw.Draw(img)
                if u < 1: B.bubble(d, bx - 230, by - 300, "WHEE!", (150, 75, 200), 0.8)
            K.frog(img, 700, FLOOR + 10 - abs(math.sin(t * 6)) * 22, 0.5)
    elif scene == "school":
        laughing = act == "laugh"
        # Teacher Papa at the board
        L3 = vline(vi, 3) if vi is not None else None
        wag = act == "school" and L3 is not None and t >= L3["t0"]
        B.put(img, "papa", 0.66, 1500, FLOOR + 10, arm=150 if wag or laughing else 60, arm_l=-40, mouth=pm if not wag else 0.6, laugh=laughing and t > v0 + 2,
              look=(-14, 0), brows=1 if wag else 0)
        # desks: Barsy, lamb, Froggy, Star
        desks = [(470, "kid"), (800, "lamb"), (1130, "frog")]
        for k, (x, who) in enumerate(desks):
            pop_up = 1.0
            if who == "lamb" and act == "school": pop_up = clamp((t - (vline(vi, 0)["t1"] - 0.5)) / 0.3) if t >= v0 else 0.0
            hop = abs(math.sin(t * 7 + k)) * 30 if laughing and t > v0 + 1 else 0
            if who == "kid": B.put(img, "kid", 0.6, x, 920 - hop, mirror=True, arm=150 if laughing else 60, arm_l=-150 if laughing else -30, mouth=km, laugh=laughing and km < 0.2, look=(10, -6))
            elif who == "lamb" and pop_up > 0:
                dance = act == "laugh"
                lamb(img, x, 960 - 150 * pop_up - hop - (50 if dance else 0), 0.62, max(baa, 0.7 if pop_up < 1 else 0), rot=12 * math.sin(t * 6) if dance else 0)
            elif who == "frog": K.frog(img, x, 860 - hop, 0.5)
            d = ImageDraw.Draw(img)
            d.rounded_rectangle([x - 140, 770, x + 140, 830], radius=10, fill=(210, 150, 90), outline=OUTL, width=6)
            d.rectangle([x - 120, 830, x + 120, 960], fill=(190, 130, 80), outline=OUTL, width=5)
        d = ImageDraw.Draw(img)
        if wag: B.bubble(d, 1130, 610, "No lambs at school!", (232, 52, 52), 0.62)
        if act == "school" and vi is not None and vline(vi, 0)["t1"] - 0.5 <= t < vline(vi, 1)["t1"]: B.bubble(d, 920, 520, "BAA!", (150, 75, 200), 0.8)
        B.star_char(d, 1760, 640 + 15 * math.sin(t * 2), 70, 0.1 * math.sin(t * 2))
    elif scene == "bath":
        tub_y = 760
        jump = vline(vi, 0)["t1"] - 0.6 if vi is not None else 0
        B.put(img, "kid", 0.66, 820, 1000, mirror=True, arm=150, arm_l=-150 if t > jump else -40, mouth=km, laugh=t > jump + 0.5 and km < 0.2, look=(10, -8))
        inside = t >= jump and clamp((t - jump) / 0.6) >= 0.5
        def draw_lamb():
            if t < jump:
                u = clamp((t - v0) / max(0.1, jump - v0)); lamb(img, 1680 - 120 * u, FLOOR + 20, 0.62, baa)
            else:
                u = clamp((t - jump) / 0.6)
                lx = 1560 + (1130 - 1560) * u; ly = FLOOR + 20 + (850 - FLOOR - 20) * u - 320 * math.sin(math.pi * u)
                lamb(img, lx, ly - (abs(math.sin(t * 5)) * 20 if u >= 1 else 0), 0.62, max(baa, 0.6 if u < 1 else 0), foam=u >= 1)
        if inside: draw_lamb()
        d = ImageDraw.Draw(img)
        d.rounded_rectangle([480, tub_y, 1440, 1000], radius=80, fill=(255, 255, 255), outline=OUTL, width=8)
        for k in range(4): d.rectangle([560 + k * 260, 1000, 600 + k * 260, 1050], fill=(240, 200, 80), outline=OUTL, width=4)
        for k in range(16): rnd = random.Random(k); x = 520 + k * 58; r = rnd.uniform(30, 50); d.ellipse([x - r, tub_y - r * 0.8, x + r, tub_y + r * 0.8], fill=(235, 245, 255), outline=(160, 200, 230), width=4)
        if t >= jump: bubbles(d, t, 26 if t > jump + 0.6 else 6, 300, 760)
        if jump <= t < jump + 1.2: B.bubble(d, 1250, 420, "SPLASH!", (45, 110, 230), pop(t - jump - 0.5, 0.2) * 0.85)
        if not inside: draw_lamb()
        K.frog(img, 1820, FLOOR + 10, 0.5); d = ImageDraw.Draw(img)
    else:  # bed
        d.rounded_rectangle([360, 640, 1500, 900], radius=30, fill=(150, 110, 190), outline=OUTL, width=7)
        d.rounded_rectangle([330, 520, 420, 940], radius=20, fill=(120, 90, 60), outline=OUTL, width=6)
        d.rounded_rectangle([1440, 600, 1530, 940], radius=20, fill=(120, 90, 60), outline=OUTL, width=6)
        sleepy = vi is None or t > vline(vi, 3)["t0"]
        Lh = Hh.nightcap if False else None
        B.put(img, "kid", 0.6, 650, 860, mirror=True, arm=40, arm_l=-40, blink=sleepy, mouth=0 if sleepy else km, look=(10, 0))
        lamb(img, 1150, 800, 0.58, 0, blink=sleepy)
        d = ImageDraw.Draw(img)
        d.rounded_rectangle([420, 700, 1440, 880], radius=40, fill=(90, 140, 230), outline=OUTL, width=7)
        for k in range(6): d.ellipse([480 + k * 160, 760, 520 + k * 160, 800], fill=(255, 230, 120))
        if sleepy:
            for k in range(3):
                zz = ((t * 0.4 + k / 3) % 1)
                for (zx, zy) in ((760, 420), (1230, 560)):
                    d.text((zx + 60 * zz, zy - 160 * zz), "z", font=B.font(int(40 + 30 * zz)), fill=(255, 240, 170), stroke_width=3, stroke_fill=(60, 60, 110))
    d = ImageDraw.Draw(img)
    # texts
    if t < HOOK:
        B.rainbow_text(d, 640, 120, "BARSY HAD A LITTLE LAMB!", 86, max(0.92, pop(t, 0.3)))
        if t > 0.2 and t < 0.9: B.bubble(d, 1000, 450, "BAA!", (150, 75, 200), 0.8)
    elif t < HOOK + MEET:
        tl = t - HOOK; B.rainbow_text(d, W / 2, 120, "Barsy Had a Little Lamb", 100, pop(tl - 0.2, 0.4))
        if 1.8 < tl < 5.5: B.bubble(d, 960, 450, "Baa! Hello!", (150, 75, 200), pop(tl - 1.8, 0.3) * 0.8)
    elif vi is not None and t < v0 and v["banner"]:
        bt = t - (v0 - 3.0); z = pop(bt, 0.35) * (1 if bt < 2.5 else clamp((3.0 - bt) / 0.5))
        B.big_text(d, (W / 2, 120 if scene != "school" else 590), v["banner"], 130, B.RAINBOW[(vi * 2) % 6] if scene != "bed" else (255, 240, 170), z)
    if L is not None: K.karaoke(d, L, t, W, 1030, dark=scene == "bed", size=60)
    if t >= OUTRO:
        te = t - OUTRO
        B.big_text(d, (W / 2, 140), "Good night, little lamb!", 100, (255, 240, 170), pop(te, 0.35))
        B.subscribe_button(d, W / 2, 290, pop(te - 1.5, 0.4))
    if vi is not None:
        for j in range(len(VV)):
            x = 60 + j * 52; d.ellipse([x - 18, 40, x + 18, 76], fill=(255, 215, 60) if j <= vi else (255, 255, 255), outline=OUTL, width=4)
    return B.cinematic(img, vignette=0.08)

def thumbnail(path):
    img = BGS["park"].copy(); d = ImageDraw.Draw(img); K.sun(d, 1780, 150, 75, 0)
    lamb(img, 1180, FLOOR + 40, 0.75, 0.8)
    B.put(img, "kid", 0.92, 600, 1080, mirror=True, arm=150, arm_l=-150, mouth=0.8, look=(14, -8)); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2 + 60, 140), "BARSY HAD A", 130, (45, 110, 230)); B.big_text(d, (W / 2 + 60, 300), "LITTLE LAMB!", 150, (232, 52, 52))
    B.bubble(d, 1500, 520, "BAA!", (150, 75, 200), 1.2)
    B.cinematic(img, vignette=0.1).resize((1280, 720), Image.LANCZOS).save(path, quality=92)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1), [(round(a, 1), round(b, 1)) for a, b in VT])
    K.main(sys.modules[__name__], "barsy_had_a_little_lamb", (W, H))
