"""Shorts 9:16 ~27 s: ROCKET 3-2-1! — Papa sits in a cardboard box rocket, Barsy & Froggy are mission control.
"Count with us!" 3-2-1... pfft (fizzle). "LOUDER!" 3-2-1... hop & plop (dizzy Papa). "SUPER LOUD!" Froggy BOINGs on the big
red button -> BLAST OFF! Papa floats back down on a parachute, sooty and giggling: "AGAIN!" Viewer counts along. Original idea."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1080, 1920
FLOOR = 1740
RX, RTOP, RBOT = 720, 1090, 1600          # rocket box
PS, KS, FS = 0.8, 0.8, 0.72
KX = 210; CX = 440; CTOP = 1430           # console with the big red button
BPM = 120; BEAT = 60 / BPM
HOOK = 2.2
R1 = 2.4; R2 = R1 + 4.8; R3 = R2 + 4.8
NUMS = {0: (0.6, 1.4, 2.2, 3.0), 1: (0.6, 1.3, 2.0, 2.7), 2: (0.7, 1.3, 1.9, 2.6)}
STARTS = [R1, R2, R3]
LIFT = R3 + 3.1; GONE = R3 + 4.5; CHUTE0 = R3 + 5.2; LAND = R3 + 7.6
ASK = R3 + 8.8; ASK_LEN = 2.3
SUBT = ASK + ASK_LEN; TOTAL = SUBT + 3.8

def rnd_at(t):
    k = None
    for i, a in enumerate(STARTS):
        if t >= a: k = i
    return k

def num_word(n, seed):
    f = [(0, 460), (1, 520)] if n < 3 else [(0, 520), (0.5, 700), (1, 620)]
    vs = [[(0, "i"), (1, "i")], [(0, "u"), (1, "u")], [(0, "a"), (1, "a")], [(0, "o"), (0.5, "a"), (1, "a")]][n]
    return K.word(vs, f, 0.3 if n < 3 else 0.6, 0.5, seed)

def rumble(dur, amp=0.5):
    tt = np.arange(int(dur * 44100)) / 44100; rng = np.random.default_rng(3)
    n = rng.standard_normal(len(tt)); n = np.convolve(n, np.ones(40) / 40, mode="same")
    return amp * 3 * n * np.minimum(1, tt / 0.1) * np.minimum(1, (dur - tt) / 0.4)

def build_audio(path):
    mix = B.Mixer(TOTAL)
    # hook: blast off
    S.hit(mix, 0.0, 0.7); mix.add(0.0, rumble(1.8, 0.55))
    for k in range(3): mix.tone(k * 0.1, [880, 880, 1320][k], 0.08, 0.14, "toy")
    mix.add(0.3, S.whoosh(1.0, 0.7)); mix.kick(0.3, 0.8); mix.add(0.35, K.word([(0, "a"), (1, "a")], [(0, 220), (1, 400)], 0.8, 0.65, 2), 1.0, mouth="papa")
    mix.add(1.25, B.word_wow(), 0.9, mouth="kid"); mix.chime(1.4, (1046.5, 1318.5, 1568.0), 0.08)
    for i, a in enumerate(STARTS):
        n3, n2, n1, bl = NUMS[i]; g = [0.75, 0.9, 1.05][i]
        mix.add(a + 0.05, B.word_hey(), 0.6 + 0.15 * i, mouth="kid")
        for j, nt in enumerate((n3, n2, n1)):
            mix.tone(a + nt, [880, 880, 1320][j], 0.18, 0.12, "toy"); mix.add(a + nt + 0.05, num_word(j, i * 3 + j), g, mouth="kid")
        mix.add(a + bl, num_word(3, 9 + i), g, mouth="kid")
        if i < 2: K.groove(mix, a, a + bl, BEAT, ["C", "G"], "bouncy", 0.6)
        else: mix.riser(a + 0.6, 2.0, 0.2)
    # fizzle
    a = R1 + 3.0
    tt = np.arange(int(0.6 * 44100)) / 44100; mix.add(a + 0.25, 0.3 * np.random.default_rng(1).standard_normal(len(tt)) * np.exp(-tt * 6))
    mix.add(a + 0.5, S.whistle_slide(900, 250, 0.7)); mix.add(a + 1.3, K.word([(0, "o"), (1, "u")], [(0, 230), (1, 170)], 0.5, 0.6, 4), 0.9, mouth="papa")
    # hop & plop
    a = R2 + 2.7
    mix.add(a, rumble(0.4, 0.35)); mix.boing(a + 0.1, 0.4); mix.thud(a + 0.9, 0.6); mix.add(a + 1.0, S.whistle_slide(1300, 1500, 0.4, 0.1))
    mix.add(a + 1.2, K.word([(0, "o"), (0.5, "a"), (1, "u")], [(0, 250), (0.5, 300), (1, 200)], 0.6, 0.6, 6), 0.9, mouth="papa")
    # BLAST OFF
    a = R3
    mix.boing(a + 2.3, 0.5); mix.pop(a + 2.55, 0.6); mix.add(a + 2.6, rumble(2.4, 0.6)); mix.add(LIFT, S.whoosh(1.3, 0.7))
    for k in range(14): mix.kick(a + 2.6 + k * 0.12, 0.5 * (1 - k / 16))
    mix.add(LIFT + 0.2, K.word([(0, "a"), (1, "a")], [(0, 240), (1, 420)], 1.0, 0.6, 7), 1.0, mouth="papa")
    mix.add(GONE + 0.1, B.word_wow(), 0.9, mouth="kid"); mix.chime(GONE + 0.3, (1046.5, 1318.5, 1568.0, 2093.0), 0.08)
    K.groove(mix, CHUTE0 - 0.4, LAND, BEAT, ["F", "C", "G", "C"], "bouncy", 0.6)
    mix.add(CHUTE0, S.whistle_slide(1500, 700, 2.2, 0.12))
    for k in range(8): mix.tone(CHUTE0 + k * BEAT / 2, K.NOTE[["G5", "E5", "C5", "E5", "G5", "C6", "A5", "G5"][k]], BEAT * 0.4, 0.08, "toy")
    mix.pop(LAND, 0.5); mix.add(LAND + 0.2, K.word([(0, "o"), (0.5, "o"), (1, "o")], [(0, 260), (0.5, 220), (1, 250)], 0.6, 0.6, 8), 1.0, mouth="papa")
    mix.add(LAND + 0.9, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); mix.boing(LAND + 1.0, 0.3)
    K.groove(mix, LAND, SUBT, BEAT, ["C", "F", "G", "C"], "bouncy", 0.75)
    mix.add(ASK + 0.3, B.word_yay(), 0.8, mouth="kid")
    K.groove(mix, SUBT, TOTAL, BEAT, ["F", "G", "C"], "bouncy", 0.6); S.short_sub_sfx(mix, SUBT)
    return mix.save(path)

MOUTH = {}

def make_bg():
    img = B.gradient(W, H, (90, 170, 255), (190, 230, 255)); d = ImageDraw.Draw(img)
    K.cloud(d, 200, 300, 0.9); K.cloud(d, 850, 520, 0.7)
    d.rectangle([0, 1330, W, H], fill=(120, 200, 95)); K.grass(d, W, 1330, 0.0)
    d.rounded_rectangle([RX - 250, RBOT - 10, RX + 250, RBOT + 60], 18, fill=(160, 165, 180), outline=OUTL, width=7)   # launch pad
    for k in range(5): d.line([(RX - 220 + k * 110, RBOT + 5), (RX - 180 + k * 110, RBOT + 45)], fill=(250, 200, 40), width=14)
    return img
BG = make_bg()

def console(d, press=0.0):
    d.rounded_rectangle([CX - 120, CTOP, CX + 120, FLOOR], 18, fill=(110, 120, 140), outline=OUTL, width=7)
    for k in range(3): d.ellipse([CX - 90 + k * 60, CTOP + 150, CX - 60 + k * 60, CTOP + 180], fill=[(255, 90, 90), (90, 220, 110), (255, 220, 60)][k], outline=OUTL, width=3)
    y = CTOP + 10 * press
    d.ellipse([CX - 75, y - 50, CX + 75, y + 30], fill=(170, 20, 30), outline=OUTL, width=6)
    d.ellipse([CX - 75, y - 70, CX + 75, y + 10], fill=(232, 52, 52), outline=OUTL, width=6)
    d.ellipse([CX - 40, y - 60, CX - 5, y - 40], fill=(255, 150, 150))

def helmet(d, hx, hy, s):
    d.chord([hx - 190 * s, hy - 300 * s, hx + 190 * s, hy + 30 * s], 180, 360, fill=(200, 205, 215), outline=OUTL, width=6)
    d.rectangle([hx - 200 * s, hy - 150 * s, hx + 200 * s, hy - 115 * s], fill=(232, 52, 52), outline=OUTL, width=4)
    B.star(d, hx, hy - 210 * s, 34 * s, (255, 215, 60))

def soot(d, hx, hy, s):
    for ox, oy, rr in [(-150, 70, 30), (-120, 120, 22), (150, 80, 32), (125, 135, 20), (-30, -150, 26), (40, -165, 20), (0, 175, 18)]:
        d.ellipse([hx + ox * s - rr * s, hy + oy * s - rr * s, hx + ox * s + rr * s, hy + oy * s + rr * s], fill=(105, 105, 115))

def rocket(img, x, top, t, papa_kw, flame=0.0, wob=0.0, chute=False):
    """Papa standing inside an open-top cardboard box rocket; returns head pos."""
    d = ImageDraw.Draw(img)
    bot = top + (RBOT - RTOP)
    if flame > 0:
        for k in range(3):
            fl = (180 + 60 * math.sin(t * 40 + k)) * flame * (1 - 0.25 * k)
            col = [(255, 120, 30), (255, 200, 40), (255, 250, 200)][k]; w = (110 - 30 * k)
            d.polygon([(x - w, bot - 10), (x + w, bot - 10), (x, bot + fl)], fill=col)
    feet = top + 330 * PS
    B.put(img, "papa", PS, x + wob, feet, **papa_kw); d = ImageDraw.Draw(img)
    hx, hy = x + wob, B.head_y(PS, feet)
    # box body
    bx0, bx1 = x - 170 + wob, x + 170 + wob
    d.polygon([(bx0, top + 120), (bx0 - 110, bot + 10), (bx0, bot - 60)], fill=(232, 52, 52), outline=OUTL)
    d.polygon([(bx1, top + 120), (bx1 + 110, bot + 10), (bx1, bot - 60)], fill=(232, 52, 52), outline=OUTL)
    d.rounded_rectangle([bx0, top, bx1, bot], 14, fill=(215, 170, 110), outline=OUTL, width=8)
    d.line([(bx0 + 20, top + 40), (bx1 - 20, top + 40)], fill=(185, 140, 85), width=5)
    d.ellipse([x - 70 + wob, top + 110, x + 70 + wob, top + 250], fill=(120, 200, 255), outline=OUTL, width=7)
    B.big_text(d, (x + wob, top + 340), "PAPA 1", 70, (232, 52, 52))
    d.rectangle([x - 100 + wob, bot - 10, x + 100 + wob, bot + 30], fill=(120, 125, 140), outline=OUTL, width=6)
    return hx, hy

def smoke(d, x, y, k, seed=2, n=10, big=1.0):
    rnd = random.Random(seed)
    for j in range(n):
        ox = rnd.uniform(-1, 1) * 330 * big * (0.4 + k); oy = rnd.uniform(-0.4, 0.3) * 200 * big
        rr = (90 + rnd.uniform(0, 60)) * big * (0.5 + k)
        c = 245 - int(25 * rnd.random())
        d.ellipse([x + ox - rr, y + oy - rr, x + ox + rr, y + oy + rr], fill=(c, c, c + 5), outline=(200, 200, 210), width=3)

def chute(d, x, y, t):
    sw = 8 * math.sin(t * 2.5)
    cx, cy = x + sw, y - 520
    for k in range(6):
        a0 = 180 + k * 30
        d.pieslice([cx - 300, cy - 200, cx + 300, cy + 200], a0, a0 + 30, fill=[(232, 52, 52), (255, 255, 255)][k % 2], outline=OUTL, width=6)
    for k in range(5): d.line([(cx - 300 + k * 150, cy), (x - 60 + k * 30, y - 230)], fill=OUTL, width=4)

def frame(t):
    km = B.mouth_at(MOUTH.get("kid"), t); pm = B.mouth_at(MOUTH.get("papa"), t)
    img = BG.copy(); d = ImageDraw.Draw(img)
    hook = t < HOOK
    tt = (LIFT - 0.3 + t) if hook else t
    ri = rnd_at(tt)
    rt = tt - STARTS[ri] if ri is not None else -1
    bl = STARTS[ri] + NUMS[ri][3] if ri is not None else 1e9
    press = 0.0
    # Froggy: sits on the console, jumps on the button in round 3
    fx, fy, frot = CX, CTOP - 60, 0.0
    if ri == 2 and 2.0 < rt < 2.6:
        k = clamp((rt - 2.0) / 0.55); fy = CTOP - 60 - 380 * math.sin(math.pi * k); frot = 360 * k
    if ri == 2 and 2.55 < rt < 2.9: press = 1.0
    # rocket state
    top, flame, wob = RTOP, 0.0, 0.0
    papa_kw = dict(arm=150, arm_l=-150, mouth=pm, look=(0, -8))
    if ri is not None and rt < NUMS[ri][3]:
        papa_kw.update(arm=170, arm_l=-28)        # thumbs-up wave while counting
    if ri == 0 and tt >= bl:
        u = tt - bl; flame = 0.25 if u < 0.7 else 0; wob = 8 * math.sin(u * 30) * (u < 0.9)
        papa_kw.update(arm=40, arm_l=-40, brows=1 if u > 0.6 else 0, mouth=max(pm, 0))
    if ri == 1 and tt >= bl:
        u = tt - bl; flame = 0.6 if u < 0.6 else 0; top = RTOP - 260 * math.sin(math.pi * clamp(u / 0.9))
        papa_kw.update(arm=160, arm_l=-160, brows=1, mouth=max(pm, 0.8 if u < 0.9 else 0))
    blast = ri == 2 and tt >= bl
    papa_on_rocket = not (ri == 2 and tt >= GONE)
    if blast:
        u = tt - bl; flame = clamp(u / 0.3) * 1.3
        wob = 10 * math.sin(u * 45) if tt < LIFT else 0
        if tt >= LIFT: top = RTOP - 2400 * ((tt - LIFT) / (GONE - LIFT)) ** 2
        papa_kw.update(arm=170, arm_l=-170, mouth=max(pm, 0.9), brows=1)
    # smoke under the pad
    if blast: smoke(d, RX, RBOT + 60, clamp((tt - bl) / 1.2), 2, 12, 1.0 if tt < CHUTE0 + 1.0 else max(0.0, 1 - (tt - CHUTE0 - 1.0) / 1.0))
    if ri == 0 and 0 <= tt - bl < 2.0: smoke(d, RX, RBOT + 20, 0.2 * clamp((tt - bl) / 0.4), 5, 4, 0.5)
    if ri == 1 and 0.85 < tt - bl < 1.8: smoke(d, RX, RBOT + 40, 0.5 * clamp((tt - bl - 0.85) / 0.3), 6, 7, 0.6)
    d = ImageDraw.Draw(img)
    if papa_on_rocket and top > -900:
        hx, hy = rocket(img, RX, top, tt, papa_kw, flame, wob); d = ImageDraw.Draw(img)
        helmet(d, hx, hy, PS)
        if ri == 1 and tt - bl > 0.9 and tt - bl < 2.2:
            for j in range(5): a = tt * 6 + j * 1.26; B.star(d, hx + 150 * math.cos(a), hy - 260 + 26 * math.sin(a), 16, (255, 220, 60))
    # parachute Papa
    if ri == 2 and tt >= CHUTE0:
        k = clamp((tt - CHUTE0) / (LAND - CHUTE0)); x = RX; feet = -100 + (FLOOR - (-100)) * ease(k) if k < 1 else FLOOR
        if k < 1: chute(d, x, feet - 180 * PS, tt)
        landed = k >= 1
        B.put(img, "papa", PS, x, feet, arm=170, arm_l=-170, mouth=pm, laugh=landed and tt > LAND + 0.8 and pm < 0.2, brows=0, look=(-10, 0)); d = ImageDraw.Draw(img)
        hx, hy = x, B.head_y(PS, feet); soot(d, hx, hy, PS); helmet(d, hx, hy, PS)
    if hook: pass
    # mission control
    console(d, press)
    K.frog(img, fx, fy, FS, frot); d = ImageDraw.Draw(img)
    looking_up = blast
    kdy = 40 * abs(math.sin(tt * 7)) if (blast and tt > GONE) or (hook and t > 0.7) or (ri == 2 and tt > LAND + 0.8) else 0
    B.put(img, "kid", KS, KX, FLOOR - kdy, arm=160 if ri is not None and rt < bl - STARTS[ri] else 150, arm_l=-150 if (blast or kdy) else -28, mirror=True,
          mouth=km, laugh=(kdy > 0 or (ri == 1 and tt - bl > 1.2)) and km < 0.2, look=(10, -16) if looking_up else (10, -4)); d = ImageDraw.Draw(img)
    # --- texts ---
    if hook:
        img = S.hook_cam(img, t, RX, 1130, 1.65, 0.35, 0.7, (0.0, 0.3)); d = ImageDraw.Draw(img)
        if t < 0.3: S.stamp(d, (W / 2, 330), "3-2-1...", 170, (232, 52, 52), t)
        else: S.stamp(d, (W / 2, 330), "BLAST OFF!", 160, (255, 140, 30), t - 0.3)
        if t > 1.3: B.bubble(d, W / 2, 560, "Count with us!", (45, 110, 230), pop(t - 1.3, 0.25))
        return img
    if tt < SUBT:
        for j in range(3):
            x = 70 + j * 56; d.ellipse([x - 20, 70, x + 20, 110], fill=(255, 215, 60) if ri is not None and j <= ri else (255, 255, 255), outline=OUTL, width=4)
    if ri is not None and tt < ASK:
        n3, n2, n1, b0 = NUMS[ri]
        head = ["Count with us!", "LOUDER!", "SUPER LOUD!"][ri]
        if rt < b0: B.big_text(d, (W / 2, 210), head, [110, 140, 150][ri], [(45, 110, 230), (255, 140, 30), (232, 52, 52)][ri], pop(rt, 0.25) * (1 + 0.04 * ri * math.sin(t * 12)))
        for j, nt in enumerate((n3, n2, n1)):
            nxt = (n2, n1, b0)[j]
            if nt <= rt < nxt: B.big_text(d, (W / 2, 560), str(3 - j), 380 + 60 * ri, B.RAINBOW[j * 2], pop(rt - nt, 0.2))
        if b0 <= rt < (b0 + 1.0 if ri < 2 else LIFT - R3): B.big_text(d, (W / 2, 420), "BLAST OFF!", 140 + 10 * ri, (255, 140, 30), pop(rt - b0, 0.2))
        if ri == 0 and rt > b0 + 0.6: B.bubble(d, 420, 830, "Pfft...", (110, 110, 120), pop(rt - b0 - 0.6, 0.25) * 0.9)
        if ri == 0 and rt > b0 + 1.3: B.big_text(d, (W / 2, 420), "AGAIN!", 140, (232, 52, 52), pop(rt - b0 - 1.3, 0.2))
        if ri == 1 and rt > b0 + 1.0: B.bubble(d, 420, 830, "Plop!", (232, 52, 52), pop(rt - b0 - 1.0, 0.25) * 0.9)
        if ri == 2 and 2.1 < rt < 2.9: B.bubble(d, CX + 40, CTOP - 420, "BOING!", (70, 160, 60), pop(rt - 2.1, 0.2) * 0.9)
        if ri == 2 and LIFT <= tt < GONE + 0.6: B.big_text(d, (W / 2, 420), "WHOOSH!", 160, (45, 110, 230), pop(tt - LIFT, 0.2))
        if ri == 2 and GONE + 0.3 <= tt < CHUTE0 + 1.2: B.bubble(d, W / 2, 600, "Bye bye, Papa!", (45, 110, 230), pop(tt - GONE - 0.3, 0.25))
        if ri == 2 and tt >= LAND - 0.2: B.big_text(d, (W / 2, 330), "AGAIN!", 160, (232, 52, 52), pop(tt - LAND + 0.2, 0.2) * (1 + 0.05 * math.sin(t * 9)))
        if ri == 2 and tt >= LAND + 0.8: K.confetti(d, W / 2, 500, tt - LAND - 0.8, 40, seed=3, spread=1.4)
    if ASK <= tt < SUBT:
        te = tt - ASK
        B.big_text(d, (W / 2, 300), "Did YOU count?", 112, (45, 110, 230), pop(te, 0.3))
        B.big_text(d, (W / 2, 480), "3-2-1!", 190, (232, 52, 52), pop(te - 0.3, 0.3) * (1 + 0.05 * math.sin(t * 8)))
    if tt >= SUBT:
        S.short_sub_end(img, d, W, H, tt - SUBT)
    return img

# ---------------- cover (1080x1920) ----------------
def thumbnail(path):
    path = os.path.join(os.path.dirname(path), "cover_shorts_rocket_321.jpg")
    img = B.rays(W, H, (30, 70, 190), (70, 150, 255), 24, W / 2, 900); d = ImageDraw.Draw(img)
    rnd = random.Random(2)
    for k in range(40): B.star(d, rnd.uniform(0, W), rnd.uniform(0, 900), rnd.uniform(6, 14), (255, 255, 255))
    smoke(d, W / 2, 1900, 1.0, 4, 14, 1.2); d = ImageDraw.Draw(img)
    L = Image.new("RGBA", (W, 1500), (0, 0, 0, 0))
    hx, hy = rocket(L, W / 2, 520, 0.3, dict(arm=170, arm_l=-170, mouth=1.0, brows=1, look=(0, -10)), 1.4)
    helmet(ImageDraw.Draw(L), hx, hy, PS)
    L = L.resize((int(W * 1.35), int(1500 * 1.35)), Image.LANCZOS).rotate(-12, resample=Image.BICUBIC)
    from PIL import ImageFilter
    a = L.split()[3].filter(ImageFilter.MaxFilter(29)); Wt = Image.new("RGBA", L.size, (255, 255, 255, 0)); Wt.putalpha(a)
    pos = (int(W / 2 - L.width / 2 + 40), 260); img.paste(Wt, pos, Wt); img.paste(L, pos, L)
    S.sticker(img, "kid", 0.85, 200, 1990, 12, laugh=True, arm=160, arm_l=-150, mirror=True)
    S.frog_sticker(img, 940, 1880, 0.8, -14)
    d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 170), "3 - 2 - 1", 210, (255, 215, 60))
    B.big_text(d, (W / 2, 370), "BLAST OFF!", 165, (232, 52, 52))
    B.bubble(d, 880, 1060, "WHOA!", (45, 110, 230), 1.2)
    S.arrow(d, 110, 600, 330, 760, (255, 220, 40), 40)
    img = B.cinematic(img, vignette=0.06); img.save(path, quality=93)
    img.resize((180, 320)).save(path.replace(".jpg", "_small.png"))

if __name__ == "__main__":
    print("TOTAL", TOTAL)
    K.main(sys.modules[__name__], "shorts_rocket_321", (W, H), lufs=-15)
