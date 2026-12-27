"""Shorts 9:16 ~27 s: FREEZE DANCE! — disco floor, everyone dances; the music stops: FREEZE! (frosty ice tint).
Round 1 all freeze, round 2 Froggy freezes upside-down, round 3 Papa CAN'T stop dancing -> PAPA MOVED! -> a bucket of
water: SPLASH!, round 4 everyone freezes in the silliest pose... "Did YOU freeze?" Original game."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1080, 1920
FLOOR = 1600
KX, PX, FX = 250, 610, 920
KS, PS, FS = 0.76, 0.9, 0.7
DANCE, FRZ = 3.0, 2.0
R0 = 2.2; RL = DANCE + FRZ
NR = 4; T_END = R0 + NR * RL + 0.6; TOTAL = T_END + 3.8
BPM = 128; BEAT = 60 / BPM

def round_at(t):
    if t < R0 or t >= R0 + NR * RL: return None, 0
    i = int((t - R0) / RL); return i, t - R0 - i * RL

def build_audio(path):
    mix = B.Mixer(TOTAL)
    # hook: papa dances while everyone froze -> splash
    K.groove(mix, 0.0, 0.8, BEAT, ["C"], gain=0.8); mix.scratch(0.8, 0.4); mix.add(1.2, S.whistle_slide(900, 300, 0.35)); mix.add(1.5, S.splash(0.8, 0.7))
    mix.add(1.7, K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.5, 0.6, 3), 0.9, mouth="papa")
    mel = ["C5", "E5", "G5", "E5", "A5", "G5", "E5", "D5", "C5", "D5", "E5", "G5", "C6", "A5", "G5", "E5"]
    for i in range(NR):
        a = R0 + i * RL; b = a + DANCE
        K.groove(mix, a, b, BEAT, ["C", "Am", "F", "G"][i % 4: i % 4 + 1] + ["G"], "bouncy", 1.0)
        n = int(DANCE / (BEAT / 2))
        for k in range(n): mix.tone(a + k * BEAT / 2, K.NOTE[mel[(k + i * 3) % 16]], BEAT * 0.45, 0.1, "toy")
        mix.scratch(b, 0.4); mix.add(b + 0.05, B.word_hey(), 0.9, mouth="kid")
        mix.add(b + 0.1, S.whistle_slide(2200, 1600, 0.4, 0.08))
        if i == 1: mix.add(b + 0.2, S.whistle_slide(400, 1200, 0.4)); mix.boing(b + 0.6, 0.35)
        if i == 2:
            for k in range(4): mix.tone(b + 0.1 + k * BEAT / 2, K.NOTE[mel[k]], 0.2, 0.08, "toy")
            mix.add(b + 0.9, S.whistle_slide(900, 300, 0.35)); mix.add(b + 1.2, S.splash(0.8, 0.7))
            mix.add(b + 1.35, K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.5, 0.6, 3), 0.9, mouth="papa")
        else: mix.chime(b + 1.2, (1046.5, 1318.5, 1568.0), 0.07)
        if i == 3: mix.add(b + 1.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    te = R0 + NR * RL
    K.groove(mix, te, TOTAL, BEAT, ["C", "F", "G", "C"], "bouncy", 0.8)
    mix.add(te + 0.6, B.word_yay(), 1.0, mouth="kid"); mix.chime(te + 0.3, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.1)
    return mix.save(path)

MOUTH = {}

def make_bg():
    img = B.gradient(W, H, (40, 20, 80), (110, 40, 130)); d = ImageDraw.Draw(img)
    rnd = random.Random(4)
    for k in range(40): x, y = rnd.uniform(0, W), rnd.uniform(0, 1100); B.star(d, x, y, rnd.uniform(5, 12), (255, 255, 255))
    d.rectangle([0, 1180, W, H], fill=(60, 30, 90))
    return img
BG = make_bg()

def floor_tiles(d, t, frozen):
    for r in range(6):
        for c in range(8):
            x0 = -60 + c * 160 + (r % 2) * 80 - r * 20; y0 = 1200 + r * 120
            col = B.RAINBOW[(r + c + int(t * 4)) % 6] if not frozen else (170, 215, 255)
            d.polygon([(x0, y0), (x0 + 150, y0), (x0 + 170, y0 + 110), (x0 + 20, y0 + 110)], fill=col, outline=OUTL)

def disco(d, x, y, t, frozen):
    d.line([(x, 0), (x, y - 90)], fill=(200, 200, 210), width=6)
    d.ellipse([x - 95, y - 95, x + 95, y + 95], fill=(200, 205, 220), outline=OUTL, width=6)
    for k in range(10):
        a = k * 0.63 + (0 if frozen else t * 2)
        d.ellipse([x + 60 * math.cos(a) - 14, y + 60 * math.sin(a) - 14, x + 60 * math.cos(a) + 14, y + 60 * math.sin(a) + 14], fill=(255, 255, 255))
    if not frozen:
        for k in range(5):
            a = math.pi / 2 + 0.6 * math.sin(t * 1.5 + k * 1.3); col = B.RAINBOW[k]
            d.line([(x, y), (x + 800 * math.cos(a) * 0.5, y + 800 * math.sin(a))], fill=col, width=8)

def bucket(d, x, y, tip):
    a = math.radians(140 * tip); c, s_ = math.cos(a), math.sin(a)
    def R(px, py): return (x + px * c - py * s_, y + px * s_ + py * c)
    d.polygon([R(-80, -90), R(80, -90), R(60, 80), R(-60, 80)], fill=(70, 150, 240), outline=OUTL); d.line([R(-80, -90), R(80, -90)], fill=OUTL, width=8)

def pose(kind, t, k):
    """dance pose params from time t"""
    b = abs(math.sin(t * 2 * math.pi / BEAT / 2)) * 40
    return dict(jy=b, tilt=12 * math.sin(t * 2 * math.pi / BEAT / 2 + k), arm=110 + 50 * math.sin(t * 7 + k), arm_l=-110 - 50 * math.cos(t * 7 + k))

def frame(t):
    km = B.mouth_at(MOUTH.get("kid"), t); pm = B.mouth_at(MOUTH.get("papa"), t)
    img = BG.copy(); d = ImageDraw.Draw(img)
    i, rt = round_at(t)
    frozen = False; tf = t; papa_moves = False; splash_t = None; flip = False; silly = False
    if t < R0:
        frozen = t > 0.8; tf = 0.8; papa_moves = True
        if t > 1.2: splash_t = t - 1.2
    elif i is not None:
        if rt >= DANCE:
            frozen = True; tf = R0 + i * RL + DANCE
            if i == 1: flip = True
            if i == 2: papa_moves = True; splash_t = rt - DANCE - 0.9 if rt - DANCE > 0.9 else None
            if i == 3: silly = True
    floor_tiles(d, t, frozen); disco(d, W / 2, 330, t, frozen)
    # characters
    for k, (kind, x, s) in enumerate([("kid", KX, KS), ("papa", PX, PS), ("frog", FX, FS)]):
        tt = t if (kind == "papa" and papa_moves) or not frozen else tf
        P = pose(kind, tt, k)
        wet = kind == "papa" and splash_t is not None and splash_t > 0.15
        if kind == "frog":
            rot = 180 if flip and rt - DANCE > 0.3 else P["tilt"] * 1.5
            fy = FLOOR - P["jy"] - (260 * math.sin(math.pi * clamp((rt - DANCE) / 0.4)) if flip and rt - DANCE < 0.4 else 0) - (120 if flip and rt - DANCE >= 0.4 else 0)
            K.frog(img, x, fy, s, rot); d = ImageDraw.Draw(img); continue
        if silly: P = dict(jy=60 if kind == "kid" else 0, tilt=-14 if kind == "kid" else -15, arm=170, arm_l=-60 if kind == "kid" else -170)
        wow = wet and splash_t < 1.2
        B.put(img, kind, s, x, FLOOR - P["jy"], arm=P["arm"], arm_l=P["arm_l"], tilt=P["tilt"], mirror=kind == "kid",
              mouth=max(km if kind == "kid" else pm, 0.9 if wow else 0), laugh=(not frozen or (wet and not wow) or (silly and k == 0)) and (km if kind == "kid" else pm) < 0.2,
              brows=1 if wow else 0, puff=frozen and not (kind == "papa" and papa_moves) and kind == "kid" and not silly); d = ImageDraw.Draw(img)
        if wet: S.wet(d, x, B.head_y(s, FLOOR) - 200, t)
    # bucket + splash on papa
    if splash_t is not None or (i == 2 and rt - DANCE > 0.4) or (t < R0 and t > 0.9):
        st = splash_t if splash_t is not None else -0.3
        by = 560 if st < 0 else 560
        bucket(d, PX + 60, 560, clamp((st + 0.3) / 0.3))
        if 0 <= st < 0.4:
            for k in range(6): d.line([(PX + 20 + k * 12, 620), (PX - 60 + k * 30, 620 + 420 * st / 0.4)], fill=(90, 175, 255), width=18)
        S.drops(d, PX, B.head_y(PS, FLOOR) - 150, st - 0.3, 26, spread=1.2)
    # frost tint
    if frozen:
        L = Image.new("RGBA", img.size, (170, 220, 255, 60)); img = img.convert("RGBA"); img.alpha_composite(L); img = img.convert("RGB"); d = ImageDraw.Draw(img)
        for k in range(8):
            rnd = random.Random(k); fx_, fy_ = rnd.uniform(60, W - 60), rnd.uniform(500, 1400)
            for a in range(3): ang = a * math.pi / 3; d.line([(fx_ - 26 * math.cos(ang), fy_ - 26 * math.sin(ang)), (fx_ + 26 * math.cos(ang), fy_ + 26 * math.sin(ang))], fill=(255, 255, 255), width=6)
    # texts
    if t < R0:
        B.rainbow_text(d, W / 2, 130, "FREEZE DANCE!", 120, max(0.92, pop(t, 0.3)))
        if t > 0.8: B.big_text(d, (W / 2, 560), "FREEZE!", 150, (60, 160, 255), pop(t - 0.8, 0.2))
        if t > 1.3: B.bubble(d, PX + 200, 820, "SPLASH!", (45, 110, 230), pop(t - 1.3, 0.2) * 0.9)
    elif i is not None:
        for j in range(NR):
            x = 70 + j * 50; d.ellipse([x - 18, 70, x + 18, 106], fill=(255, 215, 60) if j <= i else (255, 255, 255), outline=OUTL, width=4)
        if rt < DANCE:
            B.big_text(d, (W / 2, 190), "DANCE!", 130, B.RAINBOW[int(t * 4) % 6], pop(rt, 0.25) * (1 + 0.06 * math.sin(t * 12)))
        else:
            ft = rt - DANCE; B.big_text(d, (W / 2, 190), "FREEZE!", 150, (60, 160, 255), pop(ft, 0.2))
            msg = ["Good freezing!", "Froggy is upside down!", "PAPA MOVED!", "So silly!"][i]
            if ft > 0.5: B.bubble(d, W / 2, 1720 if i != 2 else 820, msg, (232, 52, 52) if i == 2 else (45, 110, 230), pop(ft - 0.5, 0.25) * 0.8)
    else:
        te = t - T_END + 0.6
        B.rainbow_text(d, W / 2, 200, "Did YOU freeze?", 100, pop(te, 0.3))
        B.subscribe_button(d, W / 2, 400, pop(te - 0.6, 0.4)); K.confetti(d, W / 2, 600, te, 50, seed=5, spread=1.5)
    return img

if __name__ == "__main__":
    print("TOTAL", TOTAL)
    K.main(sys.modules[__name__], "shorts_freeze_dance", (W, H), lufs=-15)
