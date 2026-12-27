"""Baa Baa Black Sheep — 16:9, ~3:15. Barsy asks the farm animals; each answers 'Yes sir, yes sir, three ... full!',
three gifts pop out (1-2-3) and fly: one for Papa (the master), one for Little Star (the dame), one for Barsy by his
little house down the lane. Verses: black sheep (wool), white sheep, brown cow (milk), pink pig (MUD PIES - splat on
Papa!), yellow duck (eggs), spotty dog (bouncy balls - boing on Papa's head), SUPER FAST black sheep. PD rhyme + new verses."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import hush as Hh
import farm as F
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1920, 1080
GROUND = 985
AX = 960                       # the animal
PAPA_X, STAR_XY, BARSY_X = 270, (590, 520), 1640
REC = [(PAPA_X + 175, GROUND - 75), (STAR_XY[0], 730), (BARSY_X - 175, GROUND - 75)]   # where each gift lands

V = [dict(kind="black", who="Baa baa black sheep,", item="bags", gift="wool", banner=None, bpm=96),
     dict(kind="white", who="Baa baa white sheep,", item="bags", gift="wool", banner="WHITE SHEEP!", bpm=96),
     dict(kind="cow", who="Moo moo brown cow,", item="cups", gift="milk", banner="MOO MOO COW!", bpm=96),
     dict(kind="pig", who="Oink oink pink pig,", item="pies", gift="mud", banner="OINK OINK PIG!", bpm=96),
     dict(kind="duck", who="Quack quack yel ~low duck,", item="eggs", gift="eggs", banner="QUACK QUACK DUCK!", bpm=96),
     dict(kind="dog", who="Woof woof spot ~ty dog,", item="balls", gift="balls", banner="WOOF WOOF DOG!", bpm=96),
     dict(kind="black", who="Baa baa black sheep,", item="bags", gift="wool", banner="SING ALONG!", bpm=96),
     dict(kind="pig", who="Oink oink pink pig,", item="pies", gift="mud", banner="OINK OINK AGAIN!", bpm=96),
     dict(kind="dog", who="Woof woof spot ~ty dog,", item="balls", gift="balls", banner="WOOF WOOF AGAIN!", bpm=96),
     dict(kind="white", who="Baa baa white sheep,", item="bags", gift="wool", banner="SUPER SLOW...", bpm=70),
     dict(kind="black", who="Baa baa black sheep,", item="bags", gift="wool", banner="SUPER FAST!", bpm=150),
     dict(kind="cow", who="Moo moo brown cow,", item="cups", gift="milk", banner="SUPER SUPER FAST!", bpm=190)]
MEL = {9: ["C5", "C5", "G5", "G5", "A5", "B5", "C6", "A5", "G5"], 10: ["C5", "C5", "G5", "G5", "A5", "A5", "B5", "C6", "A5", "G5"]}
DUR = {9: [1, 1, 1, 1, .5, .5, .5, .5, 2], 10: [1, 1, .5, .5, 1, .5, .5, .5, .5, 2]}
L2M, L2D = ["F5", "F5", "E5", "E5", "D5", "D5", "C5"], [1, 1, 1, 1, 1, 1, 2]
L3M, L3D = ["G5", "G5", "G5", "F5", "F5", "E5", "E5", "E5", "D5"], [1, .5, .5, 1, 1, 1, .5, .5, 2]
L4M, L4D = ["G5", "G5", "G5", "G5", "F5", "F5", "F5", "E5", "E5", "E5", "D5", "C5"], [.5, .5, .5, .5, 1, .5, .5, 1, .5, .5, .5, 1.5]
CH = [["C", "F", "C"], ["F", "C", "G", "C"], ["C", "F", "C", "G"], ["C", "F", "G", "C"]]

HOOK, MEET = 5.0, 8.0
LINES = []; VT = []
t = HOOK + MEET
for vi, v in enumerate(V):
    if v["banner"]: t += 3.2
    beat = 60 / v["bpm"]; v0 = t
    l1 = f"{v['who']} have you an ~y {v['gift']}?"; n1 = len(l1.split())
    texts = [(l1, MEL[n1], DUR[n1]), (f"Yes sir, yes sir, three {v['item']} full!", L2M, L2D),
             ("One for the mas ~ter, one for the dame,", L3M, L3D), ("and one for the lit ~tle boy who lives down the lane.", L4M, L4D)]
    for li, (tx, m, dd) in enumerate(texts):
        L = K.line(tx, m, dd, t, beat, rest=0.35 if li < 3 else 0.8, v=vi, li=li); LINES.append(L); t = L["t1"]
    VT.append((v0, t))
OUTRO = t + 0.3; TOTAL = OUTRO + 10.0

def verse_at(t):
    for vi, (a, b) in enumerate(VT):
        if a - 3.2 <= t < b: return vi
    return None
def vline(vi, li): return next(x for x in LINES if x["v"] == vi and x["li"] == li)
def throw_t(vi):
    L3, L4 = vline(vi, 2), vline(vi, 3); return [L3["starts"][0], L3["starts"][5], L4["starts"][1]]
def pop_t(vi): L2 = vline(vi, 1); return L2["starts"][4]
FLY = 0.8

# ---------------- audio ----------------
def splat():
    n = int(0.35 * K.SR); x = np.random.RandomState(9).randn(n); x = np.convolve(x, np.ones(25) / 25, mode="same")
    return x * np.exp(-np.arange(n) / K.SR * 10) * 3

def voice(kind):
    if kind in ("black", "white"): return Hh.baa(0.6)
    if kind == "cow": return F.animal_sound("moo", 0.7)
    if kind == "pig": return F.animal_sound("oink", 0.5)
    if kind == "duck": return F.animal_sound("quack", 0.35)
    return Hh.woof()

def build_audio(path):
    mix = B.Mixer(TOTAL)
    for k in range(3): mix.pop(0.3 + k * 0.25, 0.4); mix.tone(0.3 + k * 0.25, K.NOTE[["C5", "E5", "G5"][k]], 0.3, 0.1, "glock")
    mix.sweep(1.2, 0.5, 900, 400, 0.1); mix.add(1.7, splat(), 0.5); mix.add(2.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    K.groove(mix, 2.0, HOOK + MEET, 0.6, ["C", "F", "G", "C"], gain=0.8)
    for k, tt in enumerate([HOOK + 1.5, HOOK + 3.5, HOOK + 5.5]): mix.chime(tt, (1046.5, 1318.5), 0.07)
    for vi, v in enumerate(V):
        v0, v1 = VT[vi]; beat = 60 / v["bpm"]
        if v["banner"]:
            mix.riser(v0 - 3.2, 1.0, 0.13); mix.add(v0 - 2.0, voice(v["kind"]), 0.9)
            K.groove(mix, v0 - 1.4, v0, beat, ["G"], gain=0.5)
        for L in [x for x in LINES if x["v"] == vi]:
            K.groove(mix, L["t0"], L["t1"], beat, CH[L["li"]], "bouncy", 0.85)
            K.sing(mix, L, 0.9, seed=vi * 31 + L["li"] * 7)
            if v["banner"] == "SING ALONG!": K.sing(mix, L, 0.4, pitch=0.5, inst=None, seed=71, mouth="papa")
        mix.add(vline(vi, 0)["t1"] - 0.2, voice(v["kind"]), 0.7)
        p0 = pop_t(vi)
        for k in range(3): mix.pop(p0 + k * beat, 0.35); mix.tone(p0 + k * beat, K.NOTE[["C5", "E5", "G5"][k]], 0.25, 0.1, "glock")
        for k, tt in enumerate(throw_t(vi)):
            mix.sweep(tt, FLY, 500, 1100, 0.06)
            if v["kind"] == "pig" and k == 0: mix.add(tt + FLY, splat(), 0.6); mix.add(tt + FLY + 0.5, B.load_clip("ha_ha_ha"), 0.8, mouth="kid")
            elif v["kind"] == "dog" and k == 0: mix.boing(tt + FLY, 0.35)
            else: mix.chime(tt + FLY, (1318.5, 1568.0), 0.06)
        mix.add(v1 - 0.6, B.word_yay(), 0.7, mouth="kid")
    K.groove(mix, OUTRO, TOTAL, 0.6, ["C", "F", "G", "C"])
    mix.add(OUTRO + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.chime(OUTRO + 2.0, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.09)
    return mix.save(path)

MOUTH = {}

# ---------------- drawing ----------------
def make_bg():
    img = B.gradient(W, H, (130, 205, 250), (220, 242, 255)); d = ImageDraw.Draw(img)
    K.cloud(d, 330, 120, 0.8); K.cloud(d, 1200, 90, 0.7)
    d.ellipse([-300, 520, 1100, 980], fill=(150, 210, 120)); d.ellipse([800, 540, 2300, 980], fill=(140, 200, 110))
    # red barn (back middle)
    bx = 960; d.rectangle([bx - 230, 330, bx + 230, 700], fill=(200, 60, 50), outline=OUTL, width=6)
    d.polygon([(bx - 260, 340), (bx, 190), (bx + 260, 340)], fill=(170, 45, 40), outline=OUTL)
    d.rectangle([bx - 90, 480, bx + 90, 700], fill=(240, 235, 225), outline=OUTL, width=5)
    d.line([(bx - 90, 480), (bx + 90, 700)], fill=OUTL, width=4); d.line([(bx + 90, 480), (bx - 90, 700)], fill=OUTL, width=4)
    # the lane + Barsy's little house (right)
    d.polygon([(1440, 985), (1560, 700), (1640, 700), (1760, 985)], fill=(235, 210, 160))
    hx = 1600; d.rectangle([hx - 120, 470, hx + 120, 700], fill=(255, 230, 150), outline=OUTL, width=5)
    d.polygon([(hx - 150, 480), (hx, 360), (hx + 150, 480)], fill=(90, 140, 230), outline=OUTL)
    d.rounded_rectangle([hx - 35, 590, hx + 35, 700], radius=20, fill=(150, 100, 70), outline=OUTL, width=4)
    d.rectangle([hx + 50, 520, hx + 100, 570], fill=(170, 220, 255), outline=OUTL, width=4)
    # fence + ground
    d.rectangle([0, 820, W, H], fill=(125, 195, 90))
    for x in range(20, W, 120):
        if 1420 < x < 1780: continue
        d.rectangle([x, 720, x + 22, 840], fill=(240, 225, 200), outline=OUTL, width=3)
    d.rectangle([0, 750, 1420, 770], fill=(240, 225, 200), outline=OUTL, width=3); d.rectangle([1780, 750, W, 770], fill=(240, 225, 200), outline=OUTL, width=3)
    K.grass(d, W, 830); K.flowers(d, W, 880, 1070, seed=6, n=28)
    return img
BG = make_bg()

_AN = {}
def animal_layer(kind, mouth, blink):
    key = (kind, round(mouth, 1), blink)
    if key in _AN: return _AN[key]
    L = Image.new("RGBA", (700, 700), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    if kind in ("black", "white", "cow", "pig", "duck"):
        F.animal(d, "sheep" if kind in ("black", "white") else kind, 350, 680, 1.0, mouth, 0.3, blink)
    else:
        Hh.beast(d, "dog", 330, 680, 1.15, 0.3, mouth="open" if mouth > 0.3 else "smile")
    if kind == "black":   # recolour the wool dark, the face light
        a = np.array(L); rgb = a[..., :3].astype(int)
        wool = (np.abs(rgb - [250, 250, 252]).sum(-1) < 12) & (a[..., 3] > 0)
        face = (np.abs(rgb - [85, 85, 100]).sum(-1) < 12) & (a[..., 3] > 0)
        a[wool, :3] = [70, 68, 85]; a[face, :3] = [235, 220, 200]; L = Image.fromarray(a)
    if len(_AN) > 60: _AN.clear()
    _AN[key] = L; return L

def gift(d, item, x, y, s=1.0, k=0):
    if item == "bags":
        col = (70, 68, 85) if k == 99 else (245, 240, 230)
        d.ellipse([x - 55 * s, y - 50 * s, x + 55 * s, y + 55 * s], fill=(200, 160, 110), outline=OUTL, width=5)
        d.polygon([(x - 25 * s, y - 50 * s), (x + 25 * s, y - 50 * s), (x + 10 * s, y - 75 * s), (x - 10 * s, y - 75 * s)], fill=(200, 160, 110), outline=OUTL)
        for j in range(3): d.ellipse([x - 30 * s + j * 22 * s, y - 92 * s, x - 2 * s + j * 22 * s, y - 64 * s], fill=col, outline=OUTL, width=3)
        d.text((x, y + 8 * s), "WOOL", font=B.font(int(26 * s)), fill=OUTL, anchor="mm")
    elif item == "cups":
        d.polygon([(x - 45 * s, y - 50 * s), (x + 45 * s, y - 50 * s), (x + 35 * s, y + 55 * s), (x - 35 * s, y + 55 * s)], fill=(255, 255, 255), outline=OUTL)
        d.rectangle([x - 42 * s, y - 50 * s, x + 42 * s, y - 25 * s], fill=(250, 250, 255)); d.line([(x - 45 * s, y - 50 * s), (x + 45 * s, y - 50 * s)], fill=OUTL, width=4)
        d.arc([x + 25 * s, y - 25 * s, x + 75 * s, y + 25 * s], 270, 90, fill=OUTL, width=6)
        d.text((x, y + 15 * s), "MILK", font=B.font(int(24 * s)), fill=(45, 110, 230), anchor="mm")
    elif item == "pies":
        d.ellipse([x - 60 * s, y - 20 * s, x + 60 * s, y + 35 * s], fill=(230, 225, 220), outline=OUTL, width=4)
        d.ellipse([x - 50 * s, y - 35 * s, x + 50 * s, y + 15 * s], fill=(120, 80, 50), outline=OUTL, width=4)
        for j in range(4): d.ellipse([x - 30 * s + j * 18 * s, y - 28 * s, x - 20 * s + j * 18 * s, y - 18 * s], fill=(90, 60, 35))
    elif item == "eggs":
        d.ellipse([x - 38 * s, y - 50 * s, x + 38 * s, y + 45 * s], fill=(255, 250, 235), outline=OUTL, width=5)
        d.ellipse([x - 22 * s, y - 30 * s, x - 6 * s, y - 10 * s], fill=(255, 255, 255))
    else:  # balls
        d.ellipse([x - 48 * s, y - 48 * s, x + 48 * s, y + 48 * s], fill=B.RAINBOW[k % 6], outline=OUTL, width=5)
        d.arc([x - 48 * s, y - 20 * s, x + 48 * s, y + 70 * s], 200, 340, fill=(255, 255, 255), width=6)

def state(t):
    S = dict(vi=None, kind="black", ax=AX, gifts=[], L=None, banner=None, bt=0, splat=None, bonk=None, cheer=0.0, held=[0, 0, 0], amouth=0.0)
    if t < HOOK:
        S["kind"] = "pig"
        for k in range(3):
            tt = t - 0.3 - k * 0.25
            if tt > 0: S["gifts"].append((k, "pies", min(1, tt / 0.3), None))
        if t > 1.2:
            u = clamp((t - 1.2) / 0.5); S["gifts"] = [g for g in S["gifts"] if g[0] != 0]; S["gifts"].append((0, "pies", 1, u))
        if t > 1.7: S["splat"] = t - 1.7
        S["cheer"] = clamp((t - 2.4) / 0.3); return S
    if t < HOOK + MEET: return S
    vi = verse_at(t)
    if vi is None:
        S["cheer"] = 1.0; S["kind"] = "black"; S["held"] = [1, 1, 1]; return S
    v = V[vi]; S["vi"] = vi; S["kind"] = v["kind"]; v0, v1 = VT[vi]
    if t < v0:
        S["banner"] = v["banner"]; S["bt"] = t - (v0 - 3.2); S["ax"] = AX + 1200 * (1 - ease(clamp(S["bt"] / 1.2))); return S
    S["L"] = K.line_at([x for x in LINES if x["v"] == vi], t) or vline(vi, 3)
    if t > v1 - 0.8: S["ax"] = AX - 1400 * ease(clamp((t - v1 + 0.8) / 0.8)) if vi < len(V) - 1 else AX
    beat = 60 / v["bpm"]; p0 = pop_t(vi); th = throw_t(vi)
    L2 = vline(vi, 1)
    if L2["t0"] <= t < L2["t1"]: S["amouth"] = 0.6 + 0.3 * math.sin(t * 18)
    for k in range(3):
        if t < p0 + k * beat: continue
        if t < th[k]: S["gifts"].append((k, v["item"], min(1, (t - p0 - k * beat) / 0.3), None))
        elif t < th[k] + FLY: S["gifts"].append((k, v["item"], 1, (t - th[k]) / FLY))
        else: S["held"][k] = 1
    if v["kind"] == "pig" and t >= th[0] + FLY: S["splat"] = t - th[0] - FLY
    if v["kind"] == "dog" and t >= th[0] + FLY: S["bonk"] = t - th[0] - FLY
    if t >= th[2] + FLY: S["cheer"] = 1.0
    return S

def frame(t):
    img = BG.copy(); d = ImageDraw.Draw(img); S = state(t)
    km = B.mouth_at(MOUTH.get("kid"), t)
    K.sun(d, 1790, 150, 75, t)
    v = V[S["vi"]] if S["vi"] is not None else V[0]
    item = v["item"] if S["vi"] is not None else ("pies" if t < HOOK else "bags")
    # Papa (the master)
    sp = S["splat"]; bonk = S["bonk"]
    B.put(img, "papa", 0.72, PAPA_X, GROUND + 15, arm=150 if S["held"][0] and sp is None else 70, arm_l=-60 if not S["held"][0] else -150,
          laugh=(sp is not None and sp > 0.6) or (S["cheer"] > 0.5 and sp is None), eyes="half" if bonk is not None and bonk < 1.2 else "normal", look=(14, 0))
    d = ImageDraw.Draw(img); phy = B.head_y(0.72, GROUND + 15)
    if sp is not None:   # mud on Papa's face
        k = clamp(sp / 0.15)
        for j in range(9):
            a = j * 0.7; r = 70 * k + 18 * (j % 3)
            d.ellipse([PAPA_X + r * math.cos(a) - 34, phy - 10 + r * 0.7 * math.sin(a) - 26, PAPA_X + r * math.cos(a) + 34, phy - 10 + r * 0.7 * math.sin(a) + 26], fill=(120, 80, 50))
        if sp < 1.0: B.bubble(d, PAPA_X + 180, phy - 250, "SPLAT!", (120, 80, 50), pop(sp, 0.2) * 0.85)
    if bonk is not None and bonk < 1.6:
        for j in range(3):
            a = t * 6 + j * 2.09; B.star(d, PAPA_X + 120 * math.cos(a), phy - 190 + 24 * math.sin(a), 18, (255, 215, 60))
        if bonk < 1.0: B.bubble(d, PAPA_X + 190, phy - 300, "BOING!", (45, 110, 230), pop(bonk, 0.2) * 0.8)
    # Little Star (the dame) floating
    sx, sy = STAR_XY[0], STAR_XY[1] + 20 * math.sin(t * 2)
    B.star_char(d, sx, sy, 80, 0.15 * math.sin(t * 1.5))
    # Barsy by his house
    cheer = S["cheer"]
    B.put(img, "kid", 0.7, BARSY_X, GROUND + 10 - abs(math.sin(t * 7)) * 24 * cheer, arm=150 if cheer > 0.5 or S["held"][2] else 60 + 25 * math.sin(t * 4),
          arm_l=-150 if cheer > 0.5 else -30, mouth=km, laugh=cheer > 0.5 and km < 0.2, look=(-14, -6))
    d = ImageDraw.Draw(img)
    # held gifts
    for k in range(3):
        if S["held"][k] and not (k == 0 and (sp is not None or bonk is not None)):
            gx, gy = REC[k]; gift(d, item, gx, gy, 1.1, k)
    # the animal
    am = max(S["amouth"], 0.0); blink = (t % 3.7) < 0.12
    if -400 < S["ax"] < W + 400:
        L = animal_layer(S["kind"], am, blink)
        s = 0.92 if S["kind"] != "dog" else 0.85
        Ls = L.resize((int(700 * s), int(700 * s)))
        hop = abs(math.sin(t * 6)) * 18 if S["L"] is not None and S["L"]["li"] == 1 else 0
        img.paste(Ls, (int(S["ax"] - Ls.width / 2), int(GROUND + 5 - Ls.height + 15 * s - hop)), Ls); d = ImageDraw.Draw(img)
        if S["L"] is not None and S["L"]["li"] == 1:
            B.bubble(d, S["ax"] + 300, 520, "Yes sir!", (60, 185, 80), 0.75)
    # flying / popped gifts
    for (k, it, z, fly) in S["gifts"]:
        sx0, sy0 = AX - 170 + k * 170, 430
        if fly is None:
            gift(d, it, sx0, sy0 - 20 * abs(math.sin(t * 5 + k)), 1.2 * pop(z, 1.0) if z < 1 else 1.2, k)
            K.badge(d, sx0, sy0 - 140, str(k + 1), B.RAINBOW[k * 2], 40, pop(z, 1.0) if z < 1 else 1.0)
        else:
            ex, ey = REC[k]
            if k == 0 and it in ("pies", "balls"): ex, ey = PAPA_X, phy - (10 if it == "pies" else 180)
            x = sx0 + (ex - sx0) * fly; y = sy0 + (ey - sy0) * fly - 260 * math.sin(math.pi * fly)
            gift(d, it, x, y, 1.1, k)
    # texts
    if t < HOOK:
        B.rainbow_text(d, W / 2, 110, "BAA BAA BLACK SHEEP!", 112, max(0.92, pop(t, 0.3)))
    elif t < HOOK + MEET:
        tl = t - HOOK
        B.rainbow_text(d, W / 2, 110, "Baa Baa Black Sheep", 110, pop(tl - 0.2, 0.4))
        for k, (nm, x, y, col) in enumerate([("PAPA", PAPA_X, 300, (45, 110, 230)), ("LITTLE STAR", STAR_XY[0], 380, (250, 140, 30)), ("BARSY", BARSY_X, 330, (232, 52, 52))]):
            B.big_text(d, (x, y), nm, 66, col, pop(tl - 1.5 - k * 2.0, 0.35))
    elif S["banner"]:
        z = pop(S["bt"], 0.35) * (1 if S["bt"] < 2.6 else clamp((3.2 - S["bt"]) / 0.6))
        B.big_text(d, (W / 2, 250), S["banner"], 130, B.RAINBOW[(S["vi"] * 2) % 6], z)
    if S["L"] is not None: K.karaoke(d, S["L"], t, W, 1030, size=60)
    if t >= OUTRO:
        te = t - OUTRO
        B.rainbow_text(d, W / 2, 230, "Thank you, friends!", 120, pop(te, 0.35))
        B.subscribe_button(d, W / 2, 400, pop(te - 1.2, 0.4)); K.confetti(d, W / 2, 300, te - 0.2, 40)
    if S["vi"] is not None:
        for j in range(len(V)):
            x = 60 + j * 52; d.ellipse([x - 18, 40, x + 18, 76], fill=(255, 215, 60) if j <= S["vi"] else (255, 255, 255), outline=OUTL, width=4)
    return B.cinematic(img, vignette=0.08)

def thumbnail(path):
    img = BG.copy(); d = ImageDraw.Draw(img)
    L = animal_layer("black", 0.7, False).resize((560, 560)); img.paste(L, (AX - 280, GROUND - 545), L); d = ImageDraw.Draw(img)
    for k in range(3): gift(d, "bags", AX - 170 + k * 170, 400, 1.1, k)
    B.put(img, "kid", 0.85, 1640, 1080, arm=150, arm_l=-150, mouth=0.8, look=(-14, -8))
    B.put(img, "papa", 0.8, 280, 1090, laugh=True, arm=150, arm_l=-60); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 120), "BAA BAA", 160, (70, 68, 85)); B.big_text(d, (W / 2, 270), "BLACK SHEEP!", 130, (232, 52, 52))
    B.cinematic(img, vignette=0.1).resize((1280, 720), Image.LANCZOS).save(path, quality=92)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1), [(round(a, 1), round(b, 1)) for a, b in VT])
    K.main(sys.modules[__name__], "baa_baa_black_sheep", (W, H))
