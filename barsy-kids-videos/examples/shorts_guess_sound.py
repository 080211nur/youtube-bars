"""Shorts 9:16 ~31 s: GUESS THE SOUND! — a little theater with a red curtain and a big "?". A mystery sound plays twice,
3-2-1 countdown, the curtain opens: 1 MOO cow, 2 QUACK duck, 3 OINK pig (Barsy guesses "A DOG?" - wrong!), 4 BAA sheep,
5 a big SNORE... the curtain opens: it's PAPA asleep! Froggy jumps on his belly - BOING - "WHA?!". Original game."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import farm
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1080, 1920
SX0, SX1, STOP, SFLOOR = 100, 980, 600, 1300      # stage
CX = (SX0 + SX1) / 2
FLOOR = 1850
KX, KS = 250, 0.7
FX, FS = 840, 0.82
R0 = 2.0
RLEN = [5.0, 5.0, 5.0, 5.0, 6.2]
RST = [R0 + sum(RLEN[:i]) for i in range(5)]
T_END = RST[-1] + RLEN[-1]; TOTAL = T_END + 3.2
ROUNDS = [("cow", "moo", "A COW!", "MOO!"), ("duck", "quack", "A DUCK!", "QUACK!"), ("pig", "oink", "A PIG!", "OINK!"),
          ("sheep", "baa", "A SHEEP!", "BAA!"), ("papa", "snore", "It's PAPA!", "ZZZ...")]
REV = 3.4     # curtain opens (round time)
BPM = 116; BEAT = 60 / BPM
P_HEAD = (CX - 120, SFLOOR - 150)   # sleeping papa head

def round_at(t):
    for i in range(5):
        if RST[i] <= t < RST[i] + RLEN[i]: return i, t - RST[i]
    return None, 0

def sound(kind, dur=0.55):
    if kind == "snore": return S.snore(1.5, amp=0.6)
    return farm.animal_sound(kind, dur)

def build_audio(path):
    mix = B.Mixer(TOTAL)
    # hook: cow pokes its head out of the curtain: MOO!
    K.groove(mix, 0.0, R0, BEAT, ["C"], "bouncy", 0.6)
    mix.pop(0.5, 0.4); mix.add(0.6, sound("moo", 0.7), 0.9, mouth="ani"); mix.add(1.35, B.word_wow(), 0.9, mouth="kid")
    for i, (ani, snd, _, _) in enumerate(ROUNDS):
        a = RST[i]
        mix.chime(a + 0.05, (784.0, 1046.5), 0.06)
        if snd == "snore": mix.add(a + 0.4, sound("snore"), 1.0)
        else:
            mix.add(a + 0.4, sound(snd), 0.9); mix.add(a + 1.2, sound(snd), 0.9)
        for k, f in enumerate(("G5", "A5", "B5")): mix.tone(a + 2.0 + k * 0.5, K.NOTE[f], 0.15, 0.16, "toy"); mix.kick(a + 2.0 + k * 0.5, 0.35)
        for k in range(10): mix.snare(a + 2.9 + k * 0.05, 0.08 + k * 0.01)
        if i == 2: mix.add(a + 1.9, K.word([(0, "a"), (0.5, "o"), (1, "o")], [(0, 330), (1, 420)], 0.45, 0.5, 7), 0.8, mouth="kid")
        mix.sweep(a + REV, 0.35, 300, 1200, 0.12); mix.chime(a + REV + 0.1, (1046.5, 1318.5, 1568.0, 2093.0), 0.1)
        K.groove(mix, a + REV, a + RLEN[i], BEAT, ["C", "F", "G", "C"][i % 4:i % 4 + 1] + ["G"], "bouncy", 0.8)
        if snd == "snore":
            mix.add(a + REV + 0.2, S.snore(1.0, amp=0.5, seed=3), 0.9, mouth="papa")
            mix.add(a + REV + 1.0, S.whistle_slide(400, 1300, 0.45), 0.9)
            mix.boing(a + REV + 1.5, 0.45)
            mix.add(a + REV + 1.6, K.word([(0, "a"), (0.6, "a"), (1, "a")], [(0, 200), (0.6, 320), (1, 280)], 0.45, 0.6, 3), 1.0, mouth="papa")
            mix.add(a + REV + 2.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
        else:
            mix.add(a + REV + 0.45, sound(snd), 1.0, mouth="ani")
            mix.add(a + REV + 1.1, B.word_yay(), 0.9, mouth="kid")
    mix.add(T_END + 0.4, B.word_yay(), 1.0, mouth="kid"); mix.chime(T_END + 0.2, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.1)
    K.groove(mix, T_END, TOTAL, BEAT, ["C", "F", "G", "C"], "bouncy", 0.8)
    return mix.save(path)

MOUTH = {}

def make_bg():
    img = B.gradient(W, H, (70, 40, 120), (120, 60, 150)); d = ImageDraw.Draw(img)
    rnd = random.Random(2)
    for k in range(26): B.star(d, rnd.uniform(0, W), rnd.uniform(0, 500), rnd.uniform(5, 11), (255, 240, 180))
    # stage back wall + floor
    d.rectangle([SX0, STOP, SX1, SFLOOR], fill=(255, 236, 190), outline=OUTL, width=8)
    for k in range(6): d.line([(SX0 + 20, STOP + 110 * k + 60), (SX1 - 20, STOP + 110 * k + 60)], fill=(245, 222, 170), width=4)
    d.polygon([(SX0 - 40, SFLOOR), (SX1 + 40, SFLOOR), (SX1 + 70, SFLOOR + 90), (SX0 - 70, SFLOOR + 90)], fill=(200, 130, 70), outline=OUTL)
    for k in range(9): x = SX0 - 40 + k * 120; d.line([(x, SFLOOR), (x - 10, SFLOOR + 90)], fill=(170, 105, 55), width=4)
    d.rectangle([0, SFLOOR + 90, W, H], fill=(150, 40, 60))
    for k in range(12): x = k * 100; d.line([(x, SFLOOR + 90), (x - 60, H)], fill=(135, 32, 52), width=6)
    # side columns
    for x in (SX0 - 60, SX1 + 10):
        d.rectangle([x, STOP - 80, x + 50, SFLOOR], fill=(250, 200, 60), outline=OUTL, width=6)
    return img
BG = make_bg()

def curtain(d, k, wob=0.0, t=0.0):
    """two red panels; k=0 closed, 1 open."""
    half = (SX1 - SX0) / 2
    wl = half * (1 - 0.82 * ease(clamp(k)))
    red, dark = (220, 40, 50), (175, 25, 40)
    for side in (0, 1):
        if side == 0: x0, x1 = SX0, SX0 + wl
        else: x0, x1 = SX1 - wl, SX1
        sw = wob * math.sin(t * 25 + side) * 12
        pts = [(x0, STOP), (x1, STOP), (x1 + sw, SFLOOR), (x0, SFLOOR)] if side == 0 else [(x0, STOP), (x1, STOP), (x1, SFLOOR), (x0 + sw, SFLOOR)]
        d.polygon(pts, fill=red, outline=OUTL)
        n = max(2, int((x1 - x0) / 55))
        for j in range(1, n):
            fx = x0 + (x1 - x0) * j / n
            d.line([(fx, STOP + 10), (fx + sw * 0.6, SFLOOR - 6)], fill=dark, width=8)
        d.line(pts + [pts[0]], fill=OUTL, width=6)
        if k > 0.3:   # tie-back
            ty = (STOP + SFLOOR) / 2 + 60; tx = x1 - 20 if side == 0 else x0 + 20
            d.ellipse([tx - 26, ty - 18, tx + 26, ty + 18], fill=(250, 200, 60), outline=OUTL, width=4)
    # valance
    d.rectangle([SX0 - 70, STOP - 90, SX1 + 70, STOP + 10], fill=red, outline=OUTL, width=6)
    for j in range(10):
        x = SX0 - 70 + j * (SX1 - SX0 + 140) / 10
        d.chord([x, STOP - 30, x + (SX1 - SX0 + 140) / 10, STOP + 50], 0, 180, fill=red, outline=OUTL, width=5)
    d.rectangle([SX0 - 70, STOP - 90, SX1 + 70, STOP - 70], fill=(250, 200, 60), outline=OUTL, width=4)

def waves(d, x, y, tt):
    if tt < 0 or tt > 0.75: return
    for j in range(3):
        r = 70 + (tt * 380 + j * 70)
        if r > 380: continue
        a = int(255 * (1 - r / 380))
        for sgn in (-1, 1):
            ang0 = -40 if sgn > 0 else 140
            d.arc([x - r, y - r, x + r, y + r], ang0, ang0 + 80, fill=(255, 255, 255), width=12)

def frame(t):
    km = B.mouth_at(MOUTH.get("kid"), t); pm = B.mouth_at(MOUTH.get("papa"), t); am = B.mouth_at(MOUTH.get("ani"), t)
    img = BG.copy(); d = ImageDraw.Draw(img)
    i, rt = round_at(t)
    ck, wob = 0.0, 0.0
    show = None
    if t < R0:
        ck = 0.45 * pop(t - 0.45, 0.2) if t < 1.7 else 0.45 * (1 - clamp((t - 1.7) / 0.2)); show = "cow"
    elif i is not None:
        ck = clamp((rt - REV) / 0.35); show = ROUNDS[i][0]
        if rt < REV and any(0 <= rt - s0 < 0.6 for s0 in ((0.4, 1.2) if i < 4 else (0.4, 0.9, 1.4))): wob = 1.0
    elif t >= T_END: ck = 1.0; show = "end"
    # what's behind the curtain
    if show in ("cow", "duck", "pig", "sheep") and ck > 0.02:
        bounce = abs(math.sin(t * 6)) * 20 if ck >= 1 else 0
        farm.animal(d, show, CX, SFLOOR - 10 - bounce, 1.0, mouth=am, t=t)
        if i is not None and rt > REV + 0.45 and am > 0.05:
            B.big_text(d, (CX + 210, SFLOOR - 560), ROUNDS[i][3], 90, (255, 120, 40), 1 + 0.15 * am)
    belly_t = None
    if show == "papa" and ck > 0.02:
        u = rt - REV
        awake = u > 1.55
        d.ellipse([P_HEAD[0] - 130, P_HEAD[1] + 10, P_HEAD[0] + 70, P_HEAD[1] + 120], fill=(240, 245, 255), outline=OUTL, width=6)   # pillow
        breath = 0.5 + 0.5 * math.sin(t * 3)
        jolt = 50 * math.exp(-(u - 1.5) * 6) if u > 1.5 else 0
        S.lie(img, "papa", 0.62, P_HEAD[0], P_HEAD[1] - jolt, blink=not awake, mouth=(0.25 + 0.2 * breath) if not awake else max(pm, 0.5),
              brows=1 if awake and u < 2.3 else 0, laugh=awake and u > 2.3 and pm < 0.2); d = ImageDraw.Draw(img)
        if not awake: S.zzz(d, P_HEAD[0] + 40, P_HEAD[1] - 90, t)
        else: B.bubble(d, P_HEAD[0] + 40, P_HEAD[1] - 260, "WHA?!", (232, 52, 52), pop(u - 1.6, 0.2) * 0.85) if u < 2.6 else None
        belly_t = u
    if show == "end":
        farm.animal(d, "cow", SX0 + 180, SFLOOR - 10 - abs(math.sin(t * 6)) * 20, 0.62, mouth=0.4 * abs(math.sin(t * 5)), t=t)
        farm.animal(d, "sheep", SX1 - 180, SFLOOR - 10 - abs(math.sin(t * 6 + 1)) * 20, 0.62, t=t)
        farm.animal(d, "pig", CX - 130, SFLOOR - 10 - abs(math.sin(t * 6 + 2)) * 20, 0.55, t=t)
        farm.animal(d, "duck", CX + 140, SFLOOR - 10 - abs(math.sin(t * 6 + 3)) * 20, 0.55, t=t)
    curtain(d, ck, wob, t)
    if ck < 0.25 and show != "end":
        qs = (1 + 0.08 * math.sin(t * 6)) * (1 - ck * 4) * (1.2 if wob else 1.0)
        if qs > 0.1: B.big_text(d, (CX, 940 + wob * 8 * math.sin(t * 40)), "?", 300, (255, 215, 60), qs)
    if i is not None and rt < REV:
        for s0 in ((0.4, 1.2) if i < 4 else (0.4, 0.8, 1.2)): waves(d, CX, 940, rt - s0)
    # audience: Barsy + Froggy
    jump = 0.0; bfront = False
    if t < R0: jump = 80 * abs(math.sin(math.pi * clamp((t - 1.3) / 0.5)))
    elif i is not None:
        if rt > REV + 0.9: jump = abs(math.sin((rt - REV) * 7)) * 60
        if i == 4 and rt > REV + 2.0: jump = 0
    elif t >= T_END: jump = abs(math.sin(t * 7)) * 50
    listen = i is not None and rt < 1.9
    guess = i == 2 and 1.9 <= rt < REV
    happy = (i is not None and rt > REV + 0.8) or t >= T_END or (t < R0 and t > 1.3)
    B.put(img, "kid", KS, KX, FLOOR - jump, mirror=True, arm=150 if happy else (100 if guess else 60), arm_l=-150 if happy else (-60 if listen else -40),
          mouth=km, laugh=happy and km < 0.2, brows=1 if guess else 0, look=(12, -12) if listen else (8, -6)); d = ImageDraw.Draw(img)
    # froggy
    fx, fy, frot = FX, FLOOR - (abs(math.sin(t * 6.5)) * 40 if happy and not (i == 4) else 0), 0
    if belly_t is not None and belly_t > 1.0:
        tx, ty = P_HEAD[0] + 300, P_HEAD[1] - 50
        k2 = clamp((belly_t - 1.0) / 0.5)
        if k2 < 1:
            fx = FX + (tx - FX) * k2; fy = FLOOR + (ty - FLOOR) * k2 - 420 * math.sin(math.pi * k2); frot = 30 * math.sin(k2 * 6)
        else:
            fx, fy = tx, ty - abs(math.sin((belly_t - 1.5) * 9)) * 90 * math.exp(-(belly_t - 1.5) * 1.5)
    K.frog(img, fx, fy, FS, frot); d = ImageDraw.Draw(img)
    if belly_t is not None and 1.5 < belly_t < 2.1: B.big_text(d, (fx, fy - 230), "BOING!", 90, (60, 190, 80), pop(belly_t - 1.5, 0.15))
    # texts
    if t < R0:
        B.rainbow_text(d, W / 2, 150, "GUESS THE SOUND!", 110, max(0.92, pop(t, 0.3)))
        if t > 0.6 and t < 1.8: B.big_text(d, (CX, 430), "MOO!", 130, (255, 120, 40), pop(t - 0.6, 0.2))
    elif i is not None:
        for j in range(5):
            x = 70 + j * 50; d.ellipse([x - 18, 70, x + 18, 106], fill=(255, 215, 60) if j <= i else (255, 255, 255), outline=OUTL, width=4)
        if rt < 1.9: B.big_text(d, (W / 2, 260), "What's that sound?", 84, (255, 255, 255), pop(rt, 0.25))
        elif rt < REV:
            n = 3 - int((rt - 2.0) / 0.5) if rt >= 2.0 else 3
            n = max(1, n); nt = (rt - 2.0) % 0.5 if rt >= 2.0 else 0
            B.big_text(d, (W / 2, 330), str(n), 220, B.RAINBOW[n % 6], pop(nt, 0.15))
            if guess and rt > 2.0: B.bubble(d, KX + 120, 1180, "A DOG?", (45, 110, 230), pop(rt - 2.0, 0.2) * 0.9)
        else:
            u = rt - REV
            ans = ROUNDS[i][2] if not (i == 2) else "No! A PIG!"
            B.big_text(d, (W / 2, 330), ans, 130 if i != 4 else 120, (255, 215, 60) if i != 4 else (255, 120, 200), pop(u - 0.1, 0.25))
            if i < 4: K.confetti(d, W / 2, 400, u - 0.1, 36, seed=i + 2, spread=1.4)
    else:
        te = t - T_END
        B.rainbow_text(d, W / 2, 200, "Did YOU guess?", 104, pop(te, 0.3))
        B.subscribe_button(d, W / 2, 400, pop(te - 0.6, 0.4)); K.confetti(d, W / 2, 480, te, 50, seed=5, spread=1.5)
    return img

if __name__ == "__main__":
    print("TOTAL", TOTAL)
    K.main(sys.modules[__name__], "shorts_guess_the_sound", (W, H), lufs=-15)
