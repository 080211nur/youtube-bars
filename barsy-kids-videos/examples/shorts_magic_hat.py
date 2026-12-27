"""Shorts 9:16 ~30 s: PAPA'S MAGIC HAT — magician Papa taps his top hat 3 times: out come a rainbow scarf,
flowers, a duck (QUACK, flies away), Froggy (lands on Papa's head)... then Barsy jumps in the hat
himself and pops out: TA-DA! Original."""
import math, os, sys, random
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import farm as F
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1080, 1920
FLOOR = 1760
PX, PS = 250, 1.0
KX, KS = 910, 0.68
HX, BRIM = 660, 1060          # hat x, hat opening y (hat stands upside-down on the table)
TABLE = 1360
ROUNDS = [dict(kind="scarf", a=2.0), dict(kind="flowers", a=6.6), dict(kind="duck", a=11.2), dict(kind="frog", a=15.8), dict(kind="barsy", a=20.4)]
TAP = 1.0                     # taps at a+0, a+0.4, a+0.8 ; reveal at a+TAP+0.3
T_END = 26.4; TOTAL = T_END + 3.6

def reveal(R): return R["a"] + TAP + 0.3

def build_audio(path):
    mix = B.Mixer(TOTAL)
    mix.riser(0.0, 1.2, 0.15); mix.chime(0.2, (1046.5, 1318.5, 1568.0, 2093.0), 0.08); mix.add(0.9, B.word_wow(), 0.8, mouth="kid")
    K.groove(mix, 1.8, T_END, 0.45, ["C", "Am", "F", "G"], "bouncy", 0.55)
    for i, R in enumerate(ROUNDS):
        a = R["a"]
        if R["kind"] == "barsy":
            a += 1.4
            mix.add(R["a"] + 0.1, B.word_hey(), 0.8, mouth="kid"); mix.sweep(R["a"] + 0.7, 0.6, 900, 250, 0.12); mix.boing(R["a"] + 1.2, 0.3)
        for k in range(3): mix.tone(a + k * 0.4, K.NOTE[["C5", "E5", "G5"][k]], 0.3, 0.1, "glock"); mix.pop(a + k * 0.4, 0.2)
        rv = a + TAP + 0.3
        mix.poof(rv, 0.5); mix.chime(rv + 0.05, (1046.5, 1318.5, 1568.0), 0.09)
        if R["kind"] == "scarf":
            mix.sweep(rv, 2.4, 400, 1600, 0.08)
            for k in range(8): mix.tone(rv + k * 0.28, K.NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6"][k]], 0.25, 0.07, "pluck")
        if R["kind"] == "flowers": mix.chime(rv + 0.5, (1318.5, 1568.0, 2093.0), 0.07)
        if R["kind"] == "duck":
            mix.add(rv + 0.4, F.animal_sound("quack", 0.5), 0.9); mix.add(rv + 1.4, F.animal_sound("quack", 0.4), 0.8); mix.sweep(rv + 1.4, 1.2, 600, 1400, 0.07)
        if R["kind"] == "frog": mix.boing(rv + 0.3, 0.35); mix.boing(rv + 1.3, 0.3); mix.add(rv + 2.0, B.load_clip("ha_ha_ha"), 0.9, mouth="kid")
        if R["kind"] == "barsy":
            for k in range(6): mix.clap(rv + 0.6 + k * 0.18, 0.35)
            mix.add(rv + 0.3, B.word_yay(), 1.0, mouth="kid")
        if R["kind"] in ("scarf", "flowers"): mix.add(rv + 1.0, B.word_wow(), 0.7, mouth="kid")
    te = T_END
    for b in range(int((TOTAL - te) / 0.5)): mix.kick(te + b * 0.5, 0.45); mix.hat(te + b * 0.5 + 0.25)
    mix.chime(te + 0.05, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.1)
    return mix.save(path)

MOUTH = {}

def make_bg():
    img = B.gradient(W, H, (70, 30, 90), (140, 60, 120)); d = ImageDraw.Draw(img)
    d.polygon([(HX - 120, 0), (HX + 120, 0), (HX + 480, FLOOR), (HX - 480, FLOOR)], fill=(170, 90, 150))   # spotlight
    for side in (0, 1):   # curtains
        x0 = 0 if side == 0 else W - 170
        d.rectangle([x0, 0, x0 + 170, FLOOR], fill=(200, 30, 50))
        for k in range(4): d.line([(x0 + 20 + k * 40, 0), (x0 + 20 + k * 40, FLOOR)], fill=(150, 20, 40), width=8)
    d.rectangle([0, 0, W, 90], fill=(200, 30, 50));
    for k in range(10): d.ellipse([k * 110 - 10, 50, k * 110 + 110, 150], fill=(200, 30, 50), outline=(150, 20, 40), width=6)
    for k in range(14): d.ellipse([k * 80 + 10, 70, k * 80 + 30, 90], fill=(255, 220, 90))
    d.rectangle([0, FLOOR, W, H], fill=(120, 70, 45)); d.line([(0, FLOOR), (W, FLOOR)], fill=OUTL, width=6)
    # table
    d.rectangle([HX - 40, TABLE, HX + 40, FLOOR], fill=(110, 60, 40), outline=OUTL, width=5)
    d.rectangle([HX - 150, FLOOR - 20, HX + 150, FLOOR + 10], fill=(110, 60, 40), outline=OUTL, width=5)
    d.rounded_rectangle([HX - 230, TABLE - 30, HX + 230, TABLE + 20], radius=12, fill=(232, 52, 52), outline=OUTL, width=6)
    for k in range(6): B.star(d, HX - 190 + k * 76, TABLE + 60, 18, (255, 215, 60))
    return img
BG = make_bg()

def hat_body(d, shake=0.0):
    x = HX + shake
    d.rectangle([x - 150, BRIM, x + 150, TABLE - 30], fill=(35, 35, 50), outline=OUTL, width=7)
    d.rectangle([x - 150, TABLE - 130, x + 150, TABLE - 80], fill=(232, 52, 52), outline=OUTL, width=5)
    d.chord([x - 230, BRIM - 42, x + 230, BRIM + 42], 0, 180, fill=(45, 45, 60), outline=OUTL, width=7)

def hat_hole(d, shake=0.0):
    x = HX + shake
    d.ellipse([x - 230, BRIM - 42, x + 230, BRIM + 42], fill=(45, 45, 60), outline=OUTL, width=7)
    d.ellipse([x - 160, BRIM - 25, x + 160, BRIM + 25], fill=(10, 10, 20))

def sparkles(d, x, y, tt, n=10, seed=1):
    if tt < 0 or tt > 1.0: return
    rnd = random.Random(seed)
    for k in range(n):
        a = rnd.uniform(0, 6.28); r = 60 + 260 * tt * rnd.uniform(0.6, 1.2)
        B.star(d, x + r * math.cos(a), y + r * math.sin(a), 26 * (1 - tt) + 6, B.RAINBOW[k % 6])

def flower(d, x, y, col, s=1.0):
    d.line([(x, y), (x, y + 160 * s)], fill=(60, 150, 60), width=int(10 * s))
    for k in range(6):
        a = k * math.pi / 3; px, py = x + 36 * s * math.cos(a), y + 36 * s * math.sin(a)
        d.ellipse([px - 28 * s, py - 28 * s, px + 28 * s, py + 28 * s], fill=col, outline=OUTL, width=4)
    d.ellipse([x - 24 * s, y - 24 * s, x + 24 * s, y + 24 * s], fill=(255, 215, 60), outline=OUTL, width=4)

def wand_hand():
    return PX + 262 * PS, FLOOR - 385 * PS

def frame(t):
    img = BG.copy(); d = ImageDraw.Draw(img)
    km = B.mouth_at(MOUTH.get("kid"), t)
    R = None
    for r in ROUNDS:
        if r["a"] <= t: R = r
    tapping = False; shake = 0.0
    a = (R["a"] + (1.4 if R and R["kind"] == "barsy" else 0)) if R else 0
    if R is not None and t < T_END:
        rv = a + TAP + 0.3
        tapping = a <= t < a + TAP + 0.2
        if tapping: shake = 8 * math.sin(t * 50)
    papa_arm = 150 if tapping or (t < 2.0) else 60
    if t >= T_END: papa_arm = 150
    frog_on_head = t >= reveal(ROUNDS[3]) + 1.2
    phy = B.head_y(PS, FLOOR + 20)
    B.put(img, "papa", PS, PX, FLOOR + 20, arm=papa_arm, arm_l=-150 if (R and R["kind"] == "scarf" and t > reveal(R) and t < ROUNDS[1]["a"]) else -40,
          laugh=t > T_END or (frog_on_head and t < ROUNDS[4]["a"] + 0.5), look=(14, -6), brows=1 if frog_on_head and t < reveal(ROUNDS[3]) + 1.8 else 0)
    d = ImageDraw.Draw(img)
    # magician top hat on Papa
    hx, hy = PX + 10, phy - 190
    if not frog_on_head or t >= T_END:
        d.rectangle([hx - 80, hy - 150, hx + 80, hy], fill=(35, 35, 50), outline=OUTL, width=6)
        d.rectangle([hx - 80, hy - 50, hx + 80, hy - 20], fill=(232, 52, 52))
        d.rounded_rectangle([hx - 130, hy - 10, hx + 130, hy + 18], radius=10, fill=(35, 35, 50), outline=OUTL, width=6)
    # wand
    wx, wy = wand_hand()
    if papa_arm == 150:
        tap = abs(math.sin((t - a) * math.pi / 0.4)) if tapping else 0
        ex, ey = HX - 80 + 40 * (1 - tap), BRIM - 60 - 200 * (1 - tap) if tapping else BRIM - 330
        if not tapping: ex = wx + 120
        d.line([(wx, wy), (ex, ey)], fill=(30, 30, 40), width=20); d.line([(ex - (ex - wx) * 0.22, ey - (ey - wy) * 0.22), (ex, ey)], fill=(255, 255, 255), width=20)
        if tapping: B.star(d, ex, ey, 30, (255, 215, 60))
    # ---- what comes out of the hat (drawn between hat body and hole) ----
    hat_body(d, shake); hat_hole(d, shake)
    kid_drawn = False
    if R is not None and t < T_END:
        tt = t - (a + TAP + 0.3)
        sparkles(d, HX, BRIM - 40, tt, 12, seed=int(R["a"]))
        k = R["kind"]
        if k == "scarf" and tt >= 0:
            n = min(14, int(tt / 0.15) + 1)
            hand = (PX - 190, phy + 180)
            for i in range(n):
                u = i / 13.0; pull = ease(clamp((tt - 0.6) / 1.6))
                x = HX + (hand[0] - HX) * pull * (1 - u) + 30 * math.sin(t * 6 + i)
                y = BRIM - 40 - 60 * i * (1 - pull) - (hand[1] - BRIM) * 0 + (hand[1] - BRIM) * pull * (1 - u) - 200 * math.sin(math.pi * u) * pull
                d.rectangle([x - 45, y - 32, x + 45, y + 32], fill=B.RAINBOW[i % 6], outline=OUTL, width=4)
        if k == "flowers" and tt >= 0:
            rise = ease(clamp(tt / 0.5))
            for j, col in enumerate([(232, 52, 52), (255, 140, 200), (45, 110, 230), (150, 75, 200), (255, 150, 40)]):
                fx = HX - 120 + j * 60; fy = BRIM - 30 - 260 * rise - 40 * abs(j - 2) * -1 + 30 * abs(j - 2)
                flower(d, fx, fy, col, 0.9)
            hat_body(d, 0); hat_hole(d, 0)
            for j in range(5): d.line([(HX - 120 + j * 60, BRIM - 10), (HX - 120 + j * 60, BRIM + 5)], fill=(60, 150, 60), width=9)
        if k == "duck" and tt >= 0:
            if tt < 1.4: dx, dy = HX, BRIM + 20 - 260 * ease(clamp(tt / 0.4))
            else: u = (tt - 1.4) / 1.6; dx, dy = HX + 700 * u, BRIM - 260 - 900 * u + 60 * math.sin(tt * 14)
            F.animal(d, "duck", dx, dy, 1.0, 0.8 if 0.4 < tt < 0.9 or 1.4 < tt < 1.8 else 0.0, t)
            if tt < 1.4: hat_body(d, 0); hat_hole(d, 0); F.animal(d, "duck", dx, dy, 1.0, 0.8 if 0.4 < tt < 0.9 else 0.0, t) if dy < BRIM - 200 else None
            if 0.4 < tt < 1.4: B.bubble(d, HX + 260, BRIM - 520, "QUACK!", (255, 150, 40), 0.9)
        if k == "frog" and tt >= 0:
            if tt < 1.2:
                fy = BRIM + 30 - 330 * ease(clamp(tt / 0.35)); fx = HX
                if tt > 0.6:   # hop to Papa's head
                    u = clamp((tt - 0.6) / 0.6); fx = HX + (PX + 10 - HX) * u; fy = (BRIM - 300) + (phy - 150 - (BRIM - 300)) * u - 300 * math.sin(math.pi * u)
                K.frog(img, fx, fy, 0.95, 360 * clamp((tt - 0.6) / 0.6)); d = ImageDraw.Draw(img)
                if tt < 0.35: hat_body(d, 0); hat_hole(d, 0)
    if frog_on_head and t < T_END:
        K.frog(img, PX + 10, phy - 150 - abs(math.sin(t * 5)) * 15, 0.95); d = ImageDraw.Draw(img)
    # ---- Barsy ----
    rb = ROUNDS[4]
    if t < rb["a"] or t >= T_END:
        cheer = t >= T_END
        B.put(img, "kid", KS, KX if not cheer else 800, FLOOR + 20 - (abs(math.sin(t * 6)) * 40 if cheer else 0), mirror=True,
              arm=150 if (R and t > reveal(R) and t < reveal(R) + 1.5) or cheer or t < 2 else 40, arm_l=-150 if cheer or t < 2 else -40,
              mouth=km, laugh=cheer or (R is not None and R["kind"] == "frog" and t > reveal(R) + 2.0), look=(-12, -6))
    else:
        tb = t - rb["a"]; rv = reveal(rb) + 1.4 - rb["a"]
        if tb < 1.2:   # runs and jumps into the hat
            u = clamp((tb - 0.6) / 0.6); x = KX + (HX - KX) * u; feet = FLOOR + 20 + (BRIM + 300 - FLOOR - 20) * u - 500 * math.sin(math.pi * u)
            B.put(img, "kid", KS, x, feet, mirror=True, arm=160, arm_l=-160, mouth=km, look=(-12, -6))
            d = ImageDraw.Draw(img)
            if u > 0.75: hat_body(d, 0)
            if tb < 0.8: B.bubble(d, KX - 40, 900, "My turn!", (45, 110, 230), pop(tb, 0.25) * 0.85)
        elif tb >= rv:   # TA-DA!
            u = ease(clamp((tb - rv) / 0.35))
            B.put(img, "kid", KS, HX, BRIM + 330 - 340 * u - 30 * abs(math.sin(tb * 6)) * (tb > rv + 0.5), arm=165, arm_l=-165, mouth=km, laugh=km < 0.2)
            d = ImageDraw.Draw(img); hat_body(d, 0)
            K.confetti(d, HX, BRIM - 200, tb - rv, 40, seed=5, spread=1.3)
    d = ImageDraw.Draw(img)
    # ---- texts ----
    if t < 2.0:
        B.big_text(d, (W / 2, 300), "What's in the HAT?!", 100, (255, 215, 60), max(0.9, pop(t, 0.3)))
        sparkles(d, HX, BRIM - 60, (t * 1.2) % 1, 12)
    elif t < T_END:
        labels = dict(scarf="A rainbow scarf!", flowers="Flowers!", duck="A DUCK?!", frog="FROGGY!", barsy="TA-DA!")
        if tapping: B.big_text(d, (W / 2, 300), ["1...", "2...", "3... MAGIC!"][min(2, int((t - a) / 0.4))], 120, (255, 255, 255), 1.0)
        elif t >= reveal(R) + (1.4 if R["kind"] == "barsy" else 0): B.big_text(d, (W / 2, 300), labels[R["kind"]], 120, B.RAINBOW[ROUNDS.index(R) % 6], pop(t - reveal(R) - (1.4 if R["kind"] == "barsy" else 0), 0.3))
    else:
        te = t - T_END
        B.rainbow_text(d, W / 2, 300, "Magic Show!", 130, pop(te, 0.3)); B.subscribe_button(d, W / 2, 520, pop(te - 0.6, 0.4))
        K.confetti(d, W / 2, 600, te, 40, seed=2, spread=1.5)
    return img

if __name__ == "__main__":
    print("TOTAL", TOTAL)
    K.main(sys.modules[__name__], "shorts_magic_hat", (W, H), lufs=-15)
