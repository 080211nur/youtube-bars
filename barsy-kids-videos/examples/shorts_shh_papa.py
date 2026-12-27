"""Shorts 9:16 ~28 s: DON'T WAKE PAPA! — Papa snores on the couch, Barsy tiptoes to the cookie jar.
SQUEAK (rubber duck) -> FREEZE!, ACHOO -> FREEZE!, CLANG -> Papa wakes: recorded 'Barsy, Barsy!' / 'Yes Papa!'
-> twist: Froggy is inside the jar, ate ALL the cookies, BURP! -> ha ha ha. Original."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1080, 1920
FLOOR = 1720
JAR = (900, 1000)
SQUEAK, FREEZE1_END = 7.0, 9.6
ACHOO, FREEZE2_END = 14.0, 16.4
CLANG = 19.0; WAKE = 19.6; YES = 21.0; REVEAL = 22.6; END = 26.0; TOTAL = 29.0

def barsy_x(t):
    if t < 1.8: return 640
    if t < SQUEAK: return 640 + (760 - 640) * (t - 1.8) / (SQUEAK - 1.8)
    if t < FREEZE1_END: return 760
    if t < 12.4: return 760 + (900 - 760) * (t - FREEZE1_END) / (12.4 - FREEZE1_END)
    return 900

def build_audio(path):
    mix = B.Mixer(TOTAL)
    def snore(st):
        n = int(1.4 * K.SR); tt = np.arange(n) / K.SR
        x = np.random.RandomState(int(st * 10)).randn(n); x = np.convolve(x, np.ones(30) / 30, mode="same")
        v = B.kid_voice([(0, "o"), (1, "a")], [(0, 90), (1, 80)], 0.9, 0.35, 5)
        env = np.sin(np.pi * np.clip(tt / 0.9, 0, 1)) * (tt < 0.9)
        mix.add(st, x * 4 * env, 0.25); mix.add(st, v, 0.4)
        mix.sweep(st + 1.0, 0.35, 1200, 1700, 0.04)     # whistle out
    for st in np.arange(0.0, TOTAL, 1.8):
        if st < WAKE - 1.5 and not (SQUEAK - 0.3 < st < FREEZE1_END) and not (ACHOO - 0.3 < st < FREEZE2_END): snore(st)
    # sneaky tiptoe pizzicato
    tip = [392.0, 329.63, 392.0, 329.63, 440.0, 392.0, 349.23, 329.63]
    for k in range(int(WAKE / 0.25)):
        st = k * 0.25
        if (SQUEAK < st < FREEZE1_END) or (ACHOO < st < FREEZE2_END) or st > CLANG: continue
        mix.tone(st, tip[k % 8], 0.18, 0.11, "pluck")
        if k % 2 == 0: mix.tone(st, 98.0 if (k // 8) % 2 == 0 else 110.0, 0.25, 0.2, "bass")
    mix.add(0.3, B.kid_voice([(0, "i"), (1, "i")], [(0, 300), (1, 300)], 0.01, 0.0, 1), 0.0)
    sh = np.random.RandomState(3).randn(int(0.9 * K.SR)); sh = sh - np.convolve(sh, np.ones(4) / 4, mode="same")
    mix.add(0.4, sh * np.hanning(len(sh)) * 0.5, 0.5, mouth="kid")            # "shhhh"
    mix.sweep(SQUEAK, 0.25, 900, 2200, 0.25); mix.sweep(SQUEAK + 0.25, 0.2, 2200, 1200, 0.2)
    mix.scratch(SQUEAK + 0.5, 0.35)
    ach = np.concatenate([B.kid_voice([(0, "a"), (1, "a")], [(0, 500), (1, 560)], 0.25, 0.4, 7),
                          np.random.RandomState(8).randn(int(0.3 * K.SR)) * 0.4 * np.exp(-np.arange(int(0.3 * K.SR)) / K.SR * 8)])
    mix.add(ACHOO, ach, 0.8); mix.scratch(ACHOO + 0.5, 0.35)
    mix.tone(CLANG, 1200, 1.0, 0.15, "bell"); mix.tone(CLANG + 0.15, 900, 1.0, 0.12, "bell"); mix.thud(CLANG, 0.5)
    mix.add(WAKE, B.load_clip("barsy_barsy"), 1.0, mouth="papa")
    mix.add(YES, B.load_clip("yes_papa"), 1.0, mouth="kid")
    for k in range(8): mix.snare(REVEAL - 0.4 + k * 0.05, 0.1)
    mix.add(REVEAL + 0.1, B.kid_voice([(0, "u"), (0.5, "o"), (1, "u")], [(0, 140), (1, 100)], 0.5, 0.6, 9), 0.8)   # BURP
    mix.boing(REVEAL + 0.6, 0.25); mix.add(REVEAL + 1.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    for b in range(int((TOTAL - END) / 0.5) + 6): mix.kick(REVEAL + 1.0 + b * 0.5, 0.4); mix.hat(REVEAL + 1.25 + b * 0.5)
    mix.chime(END, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.1)
    for k in range(6): mix.clap(END + 0.5 + k * 0.2, 0.3)
    return mix.save(path)

MOUTH = {}

def make_bg():
    img = B.gradient(W, H, (255, 236, 200), (250, 220, 180)); d = ImageDraw.Draw(img)
    for x in range(0, W, 120): d.line([(x, 0), (x, FLOOR)], fill=(250, 225, 185), width=40)
    d.rounded_rectangle([140, 300, 520, 700], radius=16, fill=(30, 40, 90), outline=OUTL, width=8)   # night window
    d.line([(330, 300), (330, 700)], fill=OUTL, width=8); d.line([(140, 500), (520, 500)], fill=OUTL, width=8)
    d.ellipse([400, 340, 480, 420], fill=(255, 240, 170))
    for (x, y) in [(200, 360), (260, 600), (440, 620), (300, 420)]: B.star(d, x, y, 10, (255, 250, 200))
    d.rectangle([0, FLOOR, W, H], fill=(180, 120, 80))
    for y in range(FLOOR + 40, H, 60): d.line([(0, y), (W, y)], fill=(160, 105, 70), width=4)
    d.ellipse([60, FLOOR + 40, 1020, FLOOR + 170], fill=(120, 170, 230))
    # shelf
    d.rectangle([740, JAR[1] + 70, 1070, JAR[1] + 96], fill=(150, 100, 60), outline=OUTL, width=5)
    # couch
    d.rounded_rectangle([20, 1330, 520, 1560], radius=50, fill=(110, 170, 120), outline=OUTL, width=8)
    d.rounded_rectangle([20, 1460, 520, 1660], radius=40, fill=(95, 155, 105), outline=OUTL, width=8)
    for x in (60, 480): d.rectangle([x - 14, 1660, x + 14, FLOOR + 10], fill=(110, 75, 50), outline=OUTL, width=4)
    # stool
    d.rounded_rectangle([780, 1560, 1030, 1600], radius=12, fill=(232, 90, 70), outline=OUTL, width=6)
    for x in (810, 1000): d.rectangle([x - 12, 1600, x + 12, FLOOR + 10], fill=(200, 70, 55), outline=OUTL, width=4)
    return img
BG = make_bg()

_PAPA = {}
def papa_lying(closed, mouth):
    k = (closed, round(mouth, 1))
    if k not in _PAPA:
        L = B.char_layer("papa", 0.56, blink=closed, mouth=mouth, arm=90, arm_l=-90)
        _PAPA[k] = L.rotate(90, expand=True, resample=Image.BICUBIC)
    return _PAPA[k]

def jar(d, t, lid_off=0.0, open_=False):
    x, y = JAR
    d.rounded_rectangle([x - 120, y - 120, x + 120, y + 70], radius=50, fill=(210, 235, 255), outline=OUTL, width=7)
    if not open_:
        for (cx, cy) in [(-50, 20), (30, 10), (-10, -40), (60, -60), (-70, -60)]:
            d.ellipse([x + cx - 30, y + cy - 30, x + cx + 30, y + cy + 30], fill=(200, 140, 70), outline=OUTL, width=4)
            for k in range(3): d.ellipse([x + cx - 12 + k * 10, y + cy - 8, x + cx - 6 + k * 10, y + cy - 2], fill=(90, 50, 30))
    d.text((x, y + 40), "COOKIES", font=B.font(34), fill=(232, 52, 52), anchor="mm")
    ly = y - 135 - lid_off
    d.rounded_rectangle([x - 110, ly - 20, x + 110, ly + 20], radius=14, fill=(232, 90, 70), outline=OUTL, width=6)
    d.ellipse([x - 24, ly - 50, x + 24, ly - 10], fill=(232, 90, 70), outline=OUTL, width=5)

def frame(t):
    img = BG.copy(); d = ImageDraw.Draw(img)
    km = B.mouth_at(MOUTH.get("kid"), t); pm = B.mouth_at(MOUTH.get("papa"), t)
    # Papa on the couch
    stir = (SQUEAK < t < FREEZE1_END) or (ACHOO < t < FREEZE2_END)
    awake = t >= WAKE
    if not awake:
        breathe = 6 * math.sin(t * 2 * math.pi / 1.8)
        L = papa_lying(not stir or (t % 0.8) > 0.4, 0.0 if stir else 0.3 + 0.3 * math.sin(t * 3.5))
        img.paste(L, (0, int(1130 - breathe)), L)
        d = ImageDraw.Draw(img)
        if not stir:
            ph = (t % 1.8) / 1.8
            for k in range(3):
                zz = (ph + k / 3) % 1
                d.text((160 + 140 * zz + k * 20, 1120 - 260 * zz), "Z", font=B.font(60 + 50 * zz), fill=(70, 100, 200), stroke_width=4, stroke_fill=(255, 255, 255), anchor="mm")
        else:
            B.bubble(d, 260, 1080, "Hmm?", (45, 110, 230), 0.7)
    else:
        B.put(img, "papa", 0.85, 270, FLOOR + 30, arm=150 if t < YES else 60, arm_l=-28, mouth=pm, brows=1, look=(14, 0),
              laugh=t > REVEAL + 1.0)
        d = ImageDraw.Draw(img)
    # rubber duck on the floor
    dk = 700 + (90 if t > SQUEAK else 0)
    d.ellipse([dk - 50, FLOOR - 20, dk + 50, FLOOR + 40], fill=(250, 205, 30), outline=OUTL, width=5)
    d.ellipse([dk + 10, FLOOR - 70, dk + 70, FLOOR - 10], fill=(250, 205, 30), outline=OUTL, width=5)
    d.polygon([(dk + 66, FLOOR - 42), (dk + 96, FLOOR - 34), (dk + 66, FLOOR - 26)], fill=(250, 140, 30))
    # jar
    lid = 0.0; open_ = t >= REVEAL - 0.4
    if 17.0 < t < CLANG: lid = 40 * ease((t - 17.0) / 1.5)
    if CLANG <= t: lid = -1000   # fell (drawn on the floor)
    jar(d, t, lid if lid > -1 else 0, open_)
    if lid < -1:
        d.rounded_rectangle([560, FLOOR - 25, 740, FLOOR + 10], radius=14, fill=(232, 90, 70), outline=OUTL, width=6)
    if open_:
        tr = t - REVEAL + 0.4; k = ease(clamp(tr / 0.4))
        fb = K.frog(img, JAR[0], JAR[1] + 60 - 150 * k, 0.75 + 0.15 * abs(math.sin(tr * 3)) * (tr > 0.5)); d = ImageDraw.Draw(img)
        for j in range(8):
            a = j * 0.8; d.ellipse([JAR[0] + 80 * math.cos(a) - 8, JAR[1] - 60 + 40 * math.sin(a) - 8 - 150 * k, JAR[0] + 80 * math.cos(a) + 8, JAR[1] - 60 + 40 * math.sin(a) + 8 - 150 * k], fill=(200, 140, 70))
        if tr > 0.4: B.bubble(d, 820, 640, "BURP!", (60, 185, 80), pop(tr - 0.4, 0.25) * 0.95)
    # Barsy
    x = barsy_x(t); frozen = (SQUEAK + 0.5 < t < FREEZE1_END) or (ACHOO + 0.5 < t < FREEZE2_END)
    on_stool = t >= 12.4
    feet = FLOOR + 20 if not on_stool else FLOOR + 20 - 160 * ease(clamp((t - 12.4) / 0.6))
    step = abs(math.sin(t * 6)) * 18 if not (frozen or on_stool or t < 1.8 or t > CLANG) else 0
    if frozen:
        arm, arm_l, tilt = (160, -40, 12) if t < FREEZE1_END else (40, -160, -12)
    elif on_stool and t < CLANG: arm, arm_l, tilt = 150, -40, 0
    elif t >= REVEAL: arm, arm_l, tilt = 150, -150, 0
    else: arm, arm_l, tilt = 70, -70, 0
    B.put(img, "kid", 0.62, x, feet - step, mirror=t < 12.4 or t > REVEAL + 1.5, arm=arm, arm_l=arm_l, tilt=tilt, mouth=km,
          eyes="normal", look=(-12, 0) if (frozen or t > WAKE) else (10, -4), laugh=t > REVEAL + 1.0, brows=1 if (frozen or WAKE < t < REVEAL) else 0)
    d = ImageDraw.Draw(img)
    if t < 1.8:   # finger to the mouth
        hy = B.head_y(0.62, FLOOR + 20); d.rounded_rectangle([x - 10, hy + 40, x + 10, hy + 110], radius=8, fill=(238, 238, 243), outline=OUTL, width=4)
    # texts
    if t < 2.5:
        B.big_text(d, (W / 2, 190), "SHHH!", 170, (232, 52, 52), max(0.92, pop(t, 0.3)))
        B.big_text(d, (W / 2, 370), "Don't wake Papa!", 100, (45, 110, 230), max(0.9, pop(t - 0.2, 0.3)))
    elif SQUEAK <= t < FREEZE1_END:
        B.bubble(d, 700, 1500, "SQUEAK!", (250, 160, 20), pop(t - SQUEAK, 0.2) * 0.9)
        if t > SQUEAK + 0.5: B.big_text(d, (W / 2, 260), "FREEZE!", 170, (45, 110, 230), pop(t - SQUEAK - 0.5, 0.2))
    elif ACHOO <= t < FREEZE2_END:
        B.bubble(d, 820, 760, "ACHOO!", (60, 185, 80), pop(t - ACHOO, 0.2) * 0.9)
        if t > ACHOO + 0.5: B.big_text(d, (W / 2, 260), "FREEZE!", 170, (45, 110, 230), pop(t - ACHOO - 0.5, 0.2))
    elif CLANG <= t < WAKE + 0.2:
        B.big_text(d, (W / 2, 260), "CLANG!", 170, (232, 52, 52), pop(t - CLANG, 0.2))
    elif WAKE <= t < YES:
        B.bubble(d, 300, 860, "Barsy, Barsy!", (45, 110, 230), pop(t - WAKE, 0.25) * 0.85)
    elif YES <= t < REVEAL:
        B.bubble(d, 760, 1170, "Yes, Papa!", (232, 52, 52), pop(t - YES, 0.25) * 0.85)
    elif REVEAL <= t < END:
        B.big_text(d, (W / 2, 260), "FROGGY ate them!", 104, (60, 185, 80), pop(t - REVEAL - 0.6, 0.3))
    if 2.5 <= t < SQUEAK or 9.8 < t < ACHOO or FREEZE2_END < t < CLANG:
        B.big_text(d, (W / 2, 190), "tip... toe...", 90, (150, 75, 200), 0.95)
    if t >= END:
        te = t - END
        B.rainbow_text(d, W / 2, 230, "Ha ha ha!", 150, pop(te, 0.3))
        B.big_text(d, (W / 2, 400), "LIKE if you laughed!", 76, (255, 255, 255), pop(te - 0.4, 0.3))
        B.subscribe_button(d, W / 2, 530, pop(te - 0.9, 0.4))
    return img

if __name__ == "__main__":
    print("TOTAL", TOTAL)
    K.main(sys.modules[__name__], "shorts_dont_wake_papa", (W, H), lufs=-15)
