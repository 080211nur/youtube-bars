"""Shorts 9:16 ~27 s: CATCH THE FRUIT! — Froggy bounces on a branch of the big fruit tree, fruit drops one by one and
Barsy catches each one in his basket: "Count with us!" 1 apple, 2 pear, 3 orange, 4 banana, 5 cherries... then the shadow
grows... a WATERMELON lands on Papa's head - SPLAT - watermelon helmet! "How many did YOU count?" Original idea.
HOOK (first 2 s): frame 0 = close-up of the watermelon a split second above Papa's head, SPLAT at 0.35 s with shake."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1080, 1920
FLOOR = 1760
PX, PS = 870, 0.78
KS = 0.78
BRX, BRY = 760, 820                       # Froggy's branch end
FS = 0.6
HOOK = 2.3
F0 = 4.4; GAP = 2.2
KINDS = ["apple", "pear", "orange", "banana", "cherry"]
NAMES = ["APPLE!", "PEAR!", "ORANGE!", "BANANA!", "CHERRIES!"]
HANG = [(330, 560), (620, 470), (470, 700), (250, 760), (680, 640)]
CATCHX = [250, 430, 340, 220, 400]
UHOH = F0 + 5 * GAP + 0.3                 # shadow grows
MELON = UHOH + 1.6                         # watermelon lands on Papa
ASK = MELON + 2.6; ASK_LEN = 2.4
SUBT = ASK + ASK_LEN; TOTAL = SUBT + 3.8

def drop_t(i): return F0 + i * GAP + 0.5   # leaves the tree
def catch_t(i): return drop_t(i) + 0.75

# ---------------- audio ----------------
def num_word(n, seed):
    vs = [[(0, "a"), (1, "a")], [(0, "u"), (1, "u")], [(0, "i"), (1, "i")], [(0, "o"), (1, "o")], [(0, "a"), (1, "i")]][n]
    return K.word(vs, [(0, 480 + 20 * n), (1, 540 + 20 * n)], 0.35, 0.5, seed)
def whoa(): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, 3)
def papa_ho(n=3):
    return np.concatenate([np.concatenate([K.word([(0, "o"), (1, "o")], [(0, 230), (1, 200)], 0.2, 0.5, 9 + k), np.zeros(int(0.08 * K.SR))]) for k in range(n)])

def build_audio(path):
    mix = B.Mixer(TOTAL)
    # hook: SPLAT right away
    S.hit(mix, 0.0, 0.8); mix.add(0.0, S.whistle_slide(1400, 500, 0.35, 0.3)); mix.add(0.35, S.splat(0.9)); mix.thud(0.35, 0.8); mix.add(0.5, whoa(), 1.0, mouth="papa")
    mix.add(1.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); K.groove(mix, 0.8, HOOK, 0.5, ["C"], "bouncy", 0.6)
    K.groove(mix, HOOK, UHOH, 0.5, ["C", "F", "G", "C"], "bouncy", 0.7)
    mix.add(HOOK + 0.2, B.word_hey(), 0.8, mouth="kid")
    for i in range(5):
        mix.boing(F0 + i * GAP, 0.35); mix.add(drop_t(i), S.whistle_slide(1300, 700, 0.6, 0.14))
        mix.thud(catch_t(i), 0.35); mix.chime(catch_t(i), [(523.25, 659.25), (587.33, 739.99), (659.25, 783.99), (698.46, 880.0), (783.99, 987.77)][i], 0.1)
        mix.add(catch_t(i) + 0.05, num_word(i, i * 3), 1.0, mouth="kid")
    mix.riser(UHOH, 1.5, 0.25); mix.add(UHOH + 0.3, K.word([(0, "o"), (1, "o")], [(0, 300), (1, 200)], 0.6, 0.5, 8), 0.8, mouth="papa")
    mix.add(MELON - 0.45, S.whistle_slide(1500, 400, 0.45, 0.3)); mix.add(MELON, S.splat(0.9)); mix.thud(MELON, 0.9); mix.add(MELON + 0.2, whoa(), 1.0, mouth="papa")
    mix.add(MELON + 1.0, papa_ho(3), 0.8, mouth="papa"); mix.add(MELON + 1.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    K.groove(mix, MELON + 0.5, SUBT, 0.5, ["F", "G", "C"], "bouncy", 0.6)
    mix.add(ASK + 0.3, B.word_wow(), 0.8, mouth="kid")
    K.groove(mix, SUBT, TOTAL, 0.5, ["F", "G", "C"], "bouncy", 0.6); S.short_sub_sfx(mix, SUBT)
    return mix.save(path)

MOUTH = {}

# ---------------- drawing ----------------
def fruit(d, kind, x, y, s=1.0, rot=0.0):
    if kind == "apple":
        d.ellipse([x - 46 * s, y - 42 * s, x + 46 * s, y + 46 * s], fill=(232, 52, 52), outline=OUTL, width=max(3, int(5 * s)))
        d.line([(x, y - 40 * s), (x + 6 * s, y - 64 * s)], fill=(120, 80, 40), width=max(3, int(7 * s)))
        d.ellipse([x + 6 * s, y - 70 * s, x + 40 * s, y - 50 * s], fill=(90, 180, 70), outline=OUTL, width=max(2, int(3 * s)))
        d.ellipse([x - 28 * s, y - 24 * s, x - 12 * s, y - 6 * s], fill=(255, 150, 150))
    elif kind == "pear":
        d.ellipse([x - 48 * s, y - 10 * s, x + 48 * s, y + 56 * s], fill=(200, 220, 80), outline=OUTL, width=max(3, int(5 * s)))
        d.ellipse([x - 30 * s, y - 52 * s, x + 30 * s, y + 14 * s], fill=(200, 220, 80), outline=OUTL, width=max(3, int(5 * s)))
        d.ellipse([x - 44 * s, y - 6 * s, x + 44 * s, y + 52 * s], fill=(200, 220, 80))
        d.line([(x, y - 50 * s), (x + 4 * s, y - 74 * s)], fill=(120, 80, 40), width=max(3, int(7 * s)))
    elif kind == "orange":
        d.ellipse([x - 48 * s, y - 46 * s, x + 48 * s, y + 50 * s], fill=(255, 150, 30), outline=OUTL, width=max(3, int(5 * s)))
        for k in range(5): d.ellipse([x - 20 * s + k * 9 * s, y - 10 * s + (k % 2) * 14 * s, x - 16 * s + k * 9 * s, y - 6 * s + (k % 2) * 14 * s], fill=(230, 120, 20))
        d.ellipse([x - 12 * s, y - 56 * s, x + 18 * s, y - 40 * s], fill=(90, 180, 70), outline=OUTL, width=2)
    elif kind == "banana":
        d.chord([x - 70 * s, y - 70 * s, x + 70 * s, y + 50 * s], 10, 170, fill=(255, 220, 60), outline=OUTL, width=max(3, int(5 * s)))
        d.chord([x - 60 * s, y - 80 * s, x + 60 * s, y + 20 * s], 10, 170, fill=(255, 236, 200))
        d.line([(x - 66 * s, y - 2 * s), (x - 76 * s, y - 14 * s)], fill=(120, 80, 40), width=max(3, int(8 * s)))
    elif kind == "cherry":
        for sx in (-1, 1):
            d.line([(x + sx * 28 * s, y), (x + 4 * s, y - 70 * s)], fill=(90, 150, 60), width=max(3, int(6 * s)))
            d.ellipse([x + sx * 28 * s - 26 * s, y - 24 * s, x + sx * 28 * s + 26 * s, y + 28 * s], fill=(200, 20, 50), outline=OUTL, width=max(3, int(5 * s)))
            d.ellipse([x + sx * 28 * s - 14 * s, y - 14 * s, x + sx * 28 * s - 4 * s, y - 4 * s], fill=(255, 150, 160))
def melon(d, x, y, s=1.0, helmet=False):
    if not helmet:
        d.ellipse([x - 150 * s, y - 110 * s, x + 150 * s, y + 110 * s], fill=(70, 170, 70), outline=OUTL, width=max(4, int(8 * s)))
        for k in range(-2, 3):
            dx = k * 55 * s; hh = 104 * s * math.sqrt(max(0.0, 1 - (k * 55 / 150) ** 2)); ww = 14 * s * (1 - 0.25 * abs(k))
            d.ellipse([x + dx - ww, y - hh, x + dx + ww, y + hh], fill=(40, 120, 50))
        d.ellipse([x - 90 * s, y - 80 * s, x - 50 * s, y - 50 * s], fill=(150, 220, 140))
        d.line([(x, y - 108 * s), (x + 10 * s, y - 135 * s)], fill=(120, 80, 40), width=max(4, int(10 * s)))
    else:   # half melon upside-down on the head (y = bottom rim)
        d.chord([x - 170 * s, y - 170 * s, x + 170 * s, y + 170 * s], 180, 360, fill=(70, 170, 70), outline=OUTL, width=max(4, int(8 * s)))
        d.rectangle([x - 175 * s, y - 14 * s, x + 175 * s, y + 18 * s], fill=(240, 80, 90), outline=OUTL, width=max(3, int(5 * s)))
        for k in range(6): d.ellipse([x - 130 * s + k * 52 * s, y - 4 * s, x - 118 * s + k * 52 * s, y + 10 * s], fill=OUTL)
        for k in range(-2, 3): d.line([(x + k * 60 * s, y - 165 * s + abs(k) * 25 * s), (x + k * 64 * s, y - 16 * s)], fill=(40, 120, 50), width=max(4, int(14 * s)))
def basket(d, x, y, s=1.0):
    d.polygon([(x - 110 * s, y - 70 * s), (x + 110 * s, y - 70 * s), (x + 80 * s, y + 50 * s), (x - 80 * s, y + 50 * s)], fill=(200, 140, 70), outline=OUTL)
    for k in range(3): d.line([(x - 100 * s + k * 6 * s, y - 40 * s + k * 30 * s), (x + 100 * s - k * 6 * s, y - 40 * s + k * 30 * s)], fill=(160, 100, 50), width=max(3, int(6 * s)))
    d.line([(x - 110 * s, y - 70 * s), (x + 110 * s, y - 70 * s), (x + 80 * s, y + 50 * s), (x - 80 * s, y + 50 * s), (x - 110 * s, y - 70 * s)], fill=OUTL, width=max(3, int(6 * s)))
    d.arc([x - 100 * s, y - 190 * s, x + 100 * s, y - 10 * s], 180, 360, fill=OUTL, width=max(4, int(10 * s)))

def make_bg():
    img = B.gradient(W, H, (120, 200, 255), (210, 240, 255)); d = ImageDraw.Draw(img)
    K.cloud(d, 860, 170, 0.6)
    d.ellipse([-300, 1300, 700, 1760], fill=(140, 205, 105), outline=OUTL, width=6); d.ellipse([400, 1330, 1500, 1800], fill=(125, 195, 95), outline=OUTL, width=6)
    d.rectangle([0, 1560, W, H], fill=(120, 200, 95)); K.grass(d, W, 1560, 0.0, n=90)
    K.flowers(d, W, 1600, 1700, seed=3, n=14)
    # tree trunk
    d.polygon([(400, 1600), (640, 1600), (590, 800), (450, 800)], fill=(150, 100, 60), outline=OUTL)
    d.line([(400, 1600), (450, 800)], fill=OUTL, width=7); d.line([(640, 1600), (590, 800)], fill=OUTL, width=7)
    d.polygon([(560, 900), (BRX + 40, BRY + 20), (BRX + 40, BRY + 60), (575, 960)], fill=(150, 100, 60), outline=OUTL)   # branch for Froggy
    for (cx, cy, r) in ((540, 520, 330), (260, 640, 220), (820, 600, 230), (420, 380, 230), (700, 390, 220)):
        d.ellipse([cx - r - 7, cy - r - 7, cx + r + 7, cy + r + 7], fill=OUTL)
    for (cx, cy, r) in ((540, 520, 330), (260, 640, 220), (820, 600, 230), (420, 380, 230), (700, 390, 220)):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(90, 170, 75))
    return img
BG = make_bg()

def frame(t):
    km = B.mouth_at(MOUTH.get("kid"), t); pm = B.mouth_at(MOUTH.get("papa"), t)
    hook = t < HOOK
    tt = (MELON - 0.35 + t) if hook else t
    img = BG.copy(); d = ImageDraw.Draw(img)
    # fruit still hanging / falling / in the basket
    kx = 250.0
    for i in range(5):
        a = F0 + i * GAP - 0.3
        if tt >= a and i < 5: kx = CATCHX[i - 1] + (CATCHX[i] - CATCHX[i - 1]) * ease(clamp((tt - a) / 0.7)) if i > 0 else 250 + (CATCHX[0] - 250) * ease(clamp((tt - a) / 0.7))
    if tt > UHOH: kx = kx + (240 - kx) * ease(clamp((tt - UHOH) / 0.6))
    caught = sum(1 for i in range(5) if tt >= catch_t(i))
    for i in range(5):
        hx_, hy_ = HANG[i]
        if tt < drop_t(i): fruit(d, KINDS[i], hx_ + 4 * math.sin(tt * 3 + i), hy_ + (8 * math.sin(tt * 30) if F0 + i * GAP <= tt < drop_t(i) else 0), 0.9)
        elif tt < catch_t(i):
            k = clamp((tt - drop_t(i)) / (catch_t(i) - drop_t(i)))
            fruit(d, KINDS[i], hx_ + (CATCHX[i] + 60 - hx_) * k, hy_ + (FLOOR - 420 - hy_) * k * k, 0.9, 0)
    # Froggy bouncing on the branch
    fb = 0.0; frot = 0.0
    for i in range(5):
        u = tt - (F0 + i * GAP)
        if 0 <= u < 0.5: fb = 160 * math.sin(math.pi * u / 0.5)
    if UHOH <= tt < MELON + 0.5: fb = 60 * abs(math.sin(tt * 9))
    br = 10 * math.sin(tt * 30) * (fb > 0)
    K.frog(img, BRX, BRY + 30 - fb + br, FS, frot); d = ImageDraw.Draw(img)
    # Papa
    papa_kw = dict(arm=40 + 20 * math.sin(tt * 2), arm_l=-40, mouth=pm, look=(-14, 0))
    melon_y = None; helmet = False
    if UHOH <= tt < MELON:
        k = clamp((tt - UHOH) / (MELON - UHOH)); papa_kw.update(look=(0, -20), brows=1, mouth=max(pm, 0.5), arm=160, arm_l=-160)
        tgt = B.head_y(PS, FLOOR) - 260
        if hook: melon_y = tgt - 220 * (1 - clamp(t / 0.35))
        elif tt > MELON - 0.55: melon_y = -200 + (tgt + 200) * clamp((tt - (MELON - 0.55)) / 0.55) ** 2
    hdy = 0
    if tt >= MELON:
        u = tt - MELON; helmet = True; hdy = -40 * math.exp(-u * 6) * math.cos(u * 30)
        papa_kw.update(brows=1 if u < 1.0 else 0, mouth=max(pm, 0.8 if u < 1.0 else 0), laugh=u >= 1.0 and pm < 0.2, arm=160, arm_l=-160, look=(0, -18) if u < 1.0 else (0, 0))
    if tt < UHOH and tt > F0: papa_kw.update(look=(-18, -16 if any(drop_t(i) - 0.6 < tt < catch_t(i) for i in range(5)) else 0))
    B.put(img, "papa", PS, PX, FLOOR - hdy, **papa_kw); d = ImageDraw.Draw(img)
    phy = B.head_y(PS, FLOOR - hdy)
    if UHOH <= tt < MELON:   # shadow on the ground & head
        k = clamp((tt - UHOH) / (MELON - UHOH)); r = 40 + 140 * k
        d.ellipse([PX - r, FLOOR - 30 - r * 0.2, PX + r, FLOOR - 30 + r * 0.2], fill=(70, 120, 60))
    if melon_y is not None: melon(d, PX, melon_y, 1.0)
    if helmet:
        melon(d, PX, phy - 110, 0.95, True)
        if tt - MELON < 0.9: S.drops(d, PX, phy - 140, tt - MELON, 22, spread=1.2, col=(240, 80, 90))
        if tt - MELON < 1.2:
            for j in range(5): aa = tt * 6 + j * 1.26; B.star(d, PX + 170 * math.cos(aa), phy - 300 + 26 * math.sin(aa), 18, (255, 220, 60))
    # Barsy with the basket
    kdy = 40 * abs(math.sin(tt * 7)) if (tt >= MELON + 0.6 or any(0 <= tt - catch_t(i) < 0.5 for i in range(5))) else 0
    B.put(img, "kid", KS, kx, FLOOR - kdy, arm=120, arm_l=-120, mirror=True, mouth=km, laugh=kdy > 0 and km < 0.2, look=(6, -18) if tt < UHOH else (18, -6)); d = ImageDraw.Draw(img)
    bky = B.head_y(KS, FLOOR - kdy) + 300
    for j in range(caught): fruit(d, KINDS[j], kx + 60 - 60 + (j - 2) * 34, bky - 70 - (j % 2) * 20, 0.55)
    basket(d, kx + 0, bky, 1.0)
    # --- texts ---
    if hook:
        img = S.hook_cam(img, t, PX - 40, phy - 120, 1.9, 0.75, 0.6, (0.35,), 40); d = ImageDraw.Draw(img)
        if t < 0.35: S.stamp(d, (W / 2, 1600), "WATERMELON?!", 120, (70, 160, 60), t + 0.1)
        else: S.stamp(d, (W / 2, 330), "SPLAT!", 180, (232, 52, 52), t - 0.35 + 0.05)
        if t > 1.3: B.bubble(d, W / 2, 560, "Can YOU count the fruit?", (45, 110, 230), pop(t - 1.3, 0.25) * 0.9)
        return img
    if tt < F0:
        B.big_text(d, (W / 2, 230), "CATCH THE FRUIT!", 112, (232, 52, 52), pop(tt - HOOK, 0.3))
        B.bubble(d, W / 2, 420, "Count with us!", (45, 110, 230), pop(tt - HOOK - 0.4, 0.3))
    for i in range(5):
        u = tt - catch_t(i)
        if 0 <= u < GAP - 0.1 and tt < UHOH:
            B.big_text(d, (W / 2, 260), str(i + 1), 300, B.RAINBOW[i], pop(u, 0.2))
            B.big_text(d, (W / 2, 470), NAMES[i], 110, B.RAINBOW[i], pop(u - 0.1, 0.2))
    if tt < SUBT:
        for j in range(5):
            x = 70 + j * 56; d.ellipse([x - 20, 70, x + 20, 110], fill=(255, 215, 60) if j < caught else (255, 255, 255), outline=OUTL, width=4)
    if UHOH <= tt < MELON: B.big_text(d, (W / 2, 300), "Uh oh...", 140, (150, 80, 200), pop(tt - UHOH, 0.3))
    if MELON <= tt < ASK: B.big_text(d, (W / 2, 300), "SPLAT!", 180, (232, 52, 52), pop(tt - MELON, 0.2)); B.bubble(d, W / 2, 520, "Watermelon hat!", (70, 160, 60), pop(tt - MELON - 0.8, 0.3))
    if ASK <= tt < SUBT:
        te = tt - ASK
        B.big_text(d, (W / 2, 280), "How many did", 100, (45, 110, 230), pop(te, 0.3)); B.big_text(d, (W / 2, 400), "YOU count?", 110, (45, 110, 230), pop(te, 0.3))
        B.big_text(d, (W / 2, 610), "5!", 260, (232, 52, 52), pop(te - 0.6, 0.3) * (1 + 0.05 * math.sin(t * 8)))
    if tt >= SUBT: S.short_sub_end(img, d, W, H, tt - SUBT)
    return img

# ---------------- cover (1080x1920) ----------------
def thumbnail(path):
    path = os.path.join(os.path.dirname(path), "cover_shorts_catch_the_fruit.jpg")
    img = B.rays(W, H, (255, 220, 60), (255, 160, 40), 24, W / 2, 1000); d = ImageDraw.Draw(img)
    for k in range(5): d.line([(330 + k * 105, 470 - 30 * (k % 2)), (330 + k * 105, 390 - 30 * (k % 2))], fill=(255, 255, 255), width=14)
    melon(d, 560, 720, 1.75)
    S.sticker(img, "papa", 1.25, 590, 2080, 16, arm=170, arm_l=-170, mouth=1.0, brows=1, look=(0, -22)); d = ImageDraw.Draw(img)
    S.sticker(img, "kid", 0.8, 170, 2020, 12, laugh=True, arm=160, arm_l=-150, mirror=True); d = ImageDraw.Draw(img)
    for k, kind in enumerate(KINDS[:4]): fruit(d, kind, 120 + k * 270, 1880 - 40 * (k % 2), 1.3)
    d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 140), "WATERMELON", 140, (70, 170, 70))
    B.big_text(d, (W / 2, 300), "INCOMING!", 150, (232, 52, 52))
    B.bubble(d, 850, 1010, "UH OH!", (45, 110, 230), 1.2)
    S.arrow(d, 1010, 620, 850, 700, (232, 52, 52), 40)
    img = B.cinematic(img, vignette=0.06); img.save(path, quality=93)
    img.resize((180, 320)).save(path.replace(".jpg", "_small.png"))

if __name__ == "__main__":
    print("TOTAL", TOTAL)
    K.main(sys.modules[__name__], "shorts_catch_the_fruit", (W, H), lufs=-15)
