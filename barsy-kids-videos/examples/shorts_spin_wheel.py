"""Shorts 9:16 ~27 s: SPIN THE WHEEL! — a big prize wheel (DANCE, PIE, JUMP, TICKLE, SING, PIE).
Barsy spins -> DANCE party. Froggy spins -> TICKLE Papa. Papa spins SUPER hard -> it stops on SING... click... PIE?! -> SPLAT!
"What would YOU spin?" + subscribe end. Original game idea."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1080, 1920
FLOOR = 1770
KX, PX, FX = 220, 560, 880
KS, PS, FS = 0.8, 0.86, 0.8
WX, WY, WR = 540, 720, 330
BPM = 124; BEAT = 60 / BPM
SEG = [("DANCE", (232, 52, 52)), ("PIE", (255, 150, 40)), ("JUMP", (250, 200, 40)), ("TICKLE", (70, 185, 80)), ("SING", (45, 130, 230)), ("PIE", (150, 80, 200))]
# spins: (start, spin_dur, theta0, theta1, who, result_len)
HOOK = 2.2
S1 = 2.4; S2 = S1 + 5.4; S3 = S2 + 5.4
SPINS = [(S1, 2.8, 120.0, 1080.0, "kid"), (S2, 2.8, 1080.0, 2340.0, "frog"), (S3, 3.2, 2340.0, 3480.0, "papa")]
TICK0 = S3 + 3.2 + 0.7; TICK_LEN = 0.45            # SING ... click -> PIE
PIE0 = TICK0 + 0.75; SPLAT = PIE0 + 0.45
ASK = S3 + 7.8; ASK_LEN = 2.4
SUBT = ASK + ASK_LEN; TOTAL = SUBT + 3.8

def theta(t):
    if t < S1: return 120.0
    th = 120.0
    for (a, dur, t0, t1, who) in SPINS:
        if t >= a: u = clamp((t - a) / dur); th = t0 + (t1 - t0) * (1 - (1 - u) ** 3)
    if t >= TICK0: th += 60 * ease(clamp((t - TICK0) / TICK_LEN))
    return th

def spin_idx(t):
    k = None
    for i, sp in enumerate(SPINS):
        if t >= sp[0]: k = i
    return k

def papa_word(vs, f0s, dur, seed):
    return K.word(vs, f0s, dur, 0.6, seed)

def build_audio(path):
    mix = B.Mixer(TOTAL)
    # hook: splat
    S.hit(mix, 0.0, 0.6); mix.add(0.0, S.whoosh(0.35, 0.6)); mix.add(0.35, S.splat(0.85)); mix.thud(0.35, 0.6)
    mix.add(0.55, papa_word([(0, "o"), (1, "u")], [(0, 240), (1, 180)], 0.5, 2), 0.95, mouth="papa"); mix.add(1.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.boing(1.1, 0.3); K.groove(mix, 0.9, HOOK, BEAT, ["C"], gain=0.6)
    # ticks of the wheel
    prev = math.floor((theta(S1) - 30) / 60)
    for n in range(int((SUBT - S1) * 200)):
        t = S1 + n / 200; c = math.floor((theta(t) - 30) / 60)
        if c != prev: mix.tone(t, 2200, 0.025, 0.16, "pluck"); prev = c
    for i, (a, dur, t0, t1, who) in enumerate(SPINS):
        mix.add(a + 0.05, S.whoosh(0.6, 0.55)); mix.add(a + 0.1, B.word_wee() if who != "papa" else papa_word([(0, "a"), (1, "a")], [(0, 230), (1, 300)], 0.5, 4), 0.8, mouth=who if who != "frog" else None)
        if who == "frog": mix.boing(a, 0.35)
        mix.riser(a + 0.6, dur - 0.6, 0.12)
        r = a + dur
        if i == 0:
            mix.chime(r, (523.25, 659.25, 783.99, 1046.5), 0.1); mix.add(r + 0.1, B.word_yay(), 0.9, mouth="kid")
            K.groove(mix, r + 0.2, S2, BEAT / 1.0, ["C", "G", "Am", "F"], "bouncy", 1.0)
            for k in range(int((S2 - r - 0.2) / (BEAT / 2))): mix.tone(r + 0.2 + k * BEAT / 2, K.NOTE[["C5", "E5", "G5", "E5", "A5", "G5"][k % 6]], BEAT * 0.4, 0.09, "toy")
        if i == 1:
            mix.chime(r, (523.25, 659.25, 783.99, 1046.5), 0.1)
            for k in range(4): mix.boing(r + 0.2 + k * 0.18, 0.25)
            for k in range(3): mix.add(r + 0.9 + k * 0.45, papa_word([(0, "o"), (1, "o")], [(0, 250), (1, 220)], 0.3, 6 + k), 0.9, mouth="papa")
            mix.add(r + 1.4, B.load_clip("ha_ha_ha"), 0.7, mouth="kid")
            K.groove(mix, r, S3, BEAT, ["F", "C"], "bouncy", 0.7)
        if i == 2:
            mix.chime(r + 0.05, (659.25, 783.99), 0.07)
            mix.add(r + 0.2, papa_word([(0, "a"), (0.5, "a"), (1, "i")], [(0, 260), (0.6, 330), (1, 380)], 0.5, 9), 0.9, mouth="papa")   # "sing?"
    mix.tone(TICK0 + TICK_LEN * 0.6, 1700, 0.04, 0.22, "pluck"); mix.add(TICK0 + 0.5, S.whistle_slide(400, 1100, 0.3))
    mix.add(PIE0 - 0.05, S.whoosh(0.5, 0.6)); mix.add(SPLAT, S.splat(0.75)); mix.thud(SPLAT, 0.4)
    mix.add(SPLAT + 0.35, papa_word([(0, "o"), (0.5, "o"), (1, "u")], [(0, 260), (0.5, 210), (1, 170)], 0.6, 11), 1.0, mouth="papa")
    mix.add(SPLAT + 1.1, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); mix.boing(SPLAT + 1.2, 0.3); mix.boing(SPLAT + 1.6, 0.3)
    K.groove(mix, SPLAT + 0.9, SUBT, BEAT, ["C", "F", "G", "C"], "bouncy", 0.75)
    mix.add(ASK + 0.3, B.word_hey(), 0.8, mouth="kid")
    K.groove(mix, SUBT, TOTAL, BEAT, ["F", "G", "C"], "bouncy", 0.6); S.short_sub_sfx(mix, SUBT)
    return mix.save(path)

MOUTH = {}

def pie(d, x, y, s=1.0, rot=0):
    d.polygon([(x - 120 * s, y - 20 * s), (x + 120 * s, y - 20 * s), (x + 95 * s, y + 40 * s), (x - 95 * s, y + 40 * s)], fill=(200, 205, 215), outline=OUTL)
    d.line([(x - 120 * s, y - 20 * s), (x + 120 * s, y - 20 * s), (x + 95 * s, y + 40 * s), (x - 95 * s, y + 40 * s), (x - 120 * s, y - 20 * s)], fill=OUTL, width=max(3, int(6 * s)))
    for k in range(5): xx = x - 100 * s + k * 50 * s; d.ellipse([xx - 34 * s, y - 70 * s, xx + 34 * s, y - 4 * s], fill=(255, 252, 245), outline=OUTL, width=max(2, int(4 * s)))
    d.ellipse([x - 22 * s, y - 108 * s, x + 22 * s, y - 64 * s], fill=(225, 30, 60), outline=OUTL, width=max(2, int(4 * s)))

def make_wheel(R=WR):
    Z = 2; r = R * Z; L = Image.new("RGBA", (2 * r + 40, 2 * r + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    c = r + 20
    d.ellipse([c - r - 14, c - r - 14, c + r + 14, c + r + 14], fill=(255, 215, 60), outline=OUTL, width=12)
    for k, (txt, col) in enumerate(SEG):
        # PIL angles: 0 = 3 o'clock, clockwise. segment k centred at k*60 clockwise from top (= -90 + k*60)
        a0 = -90 + k * 60 - 30
        d.pieslice([c - r, c - r, c + r, c + r], a0, a0 + 60, fill=col, outline=OUTL, width=8)
    for k in range(12):
        a = math.radians(-90 + k * 30 + (15 if k % 2 else 0)); bx, by = c + (r + 2) * math.cos(a), c + (r + 2) * math.sin(a)
        d.ellipse([bx - 12, by - 12, bx + 12, by + 12], fill=(255, 255, 255), outline=OUTL, width=4)
    for k, (txt, col) in enumerate(SEG):
        T = Image.new("RGBA", (r, 200), (0, 0, 0, 0)); td = ImageDraw.Draw(T)
        B.big_text(td, (r / 2, 100), txt, 104 if len(txt) <= 5 else 88, (255, 255, 255))
        T = T.rotate(90, expand=True)                      # text reads from rim to centre
        T = T.rotate(-k * 60, expand=True, resample=Image.BICUBIC)
        a = math.radians(-90 + k * 60); px, py = c + r * 0.58 * math.cos(a), c + r * 0.58 * math.sin(a)
        L.paste(T, (int(px - T.width / 2), int(py - T.height / 2)), T)
    d.ellipse([c - 70, c - 70, c + 70, c + 70], fill=(255, 255, 255), outline=OUTL, width=10)
    B.star(d, c, c, 48, (255, 215, 60))
    return L.resize((L.width // Z, L.height // Z), Image.LANCZOS)
WHEEL = make_wheel()

def make_bg():
    img = B.rays(W, H, (255, 120, 170), (255, 175, 205), 24, WX, WY); d = ImageDraw.Draw(img)
    d.rectangle([0, 1250, W, H], fill=(120, 70, 160))
    for k in range(9): d.ellipse([k * 130 - 40, 1230, k * 130 + 40, 1270], fill=(255, 230, 90), outline=OUTL, width=4)
    d.rectangle([WX - 30, WY, WX + 30, 1300], fill=(170, 175, 190), outline=OUTL, width=6)
    d.rounded_rectangle([WX - 160, 1270, WX + 160, 1330], 20, fill=(150, 155, 170), outline=OUTL, width=6)
    return img
BG = make_bg()

def draw_wheel(img, d, t, th):
    L = WHEEL.rotate(th, resample=Image.BICUBIC)
    img.paste(L, (int(WX - L.width / 2), int(WY - L.height / 2)), L)
    d = ImageDraw.Draw(img)
    # pointer at top (wiggles when a tick passes)
    ph = ((th - 30) % 60) / 60; flick = -14 * math.exp(-ph * 8) if ph < 0.4 else 0
    tx, ty = WX, WY - WR - 40
    pts = [(tx - 46, ty - 50), (tx + 46, ty - 50), (tx + flick * 0.3, ty + 50)]
    d.polygon(pts, fill=(232, 52, 52), outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=7)
    d.ellipse([tx - 20, ty - 70, tx + 20, ty - 30], fill=(255, 255, 255), outline=OUTL, width=5)
    return d

def cream(d, hx, hy, s, k=1.0):
    rnd = random.Random(3)
    for j in range(9):
        ox, oy = rnd.uniform(-120, 120) * s, rnd.uniform(-60, 140) * s; rr = rnd.uniform(55, 95) * s * k
        d.ellipse([hx + ox - rr, hy + oy - rr, hx + ox + rr, hy + oy + rr], fill=(255, 252, 245), outline=(235, 225, 210), width=3)
    for j in range(4):
        x = hx - 110 * s + j * 75 * s; L_ = (60 + 40 * (j % 2)) * s * k
        d.rounded_rectangle([x - 16 * s, hy + 150 * s, x + 16 * s, hy + 150 * s + L_], 14, fill=(255, 252, 245))
    d.ellipse([hx - 20 * s, hy - 40 * s, hx + 20 * s, hy], fill=(225, 30, 60), outline=OUTL, width=4)

def frame(t):
    km = B.mouth_at(MOUTH.get("kid"), t); pm = B.mouth_at(MOUTH.get("papa"), t)
    img = BG.copy(); d = ImageDraw.Draw(img)
    hook = t < HOOK
    tt = (PIE0 + 0.1 + t) if hook else t        # hook: the pie flies in close-up -> SPLAT at 0.35 s
    th = theta(tt); si = spin_idx(tt)
    d = draw_wheel(img, d, tt, th)
    a, dur, _, _, who = SPINS[si] if si is not None else (0, 0, 0, 0, None)
    u = tt - a if si is not None else -1
    res = u - dur if si is not None else -1            # time since wheel stopped
    splat = tt >= SPLAT; spl_u = tt - SPLAT
    # --- characters ---
    dance = si == 0 and res > 0.2 and tt < S2
    tickle = si == 1 and res > 0.2 and tt < S3
    # Froggy position
    fx, fy, frot = FX, FLOOR, 0.0
    if si == 1:
        if u < 0.5: fy = FLOOR - 300 * math.sin(math.pi * clamp(u / 0.5))
        if res > 0.2:
            k = clamp((res - 0.2) / 0.5); fx = FX + (PX + 240 - FX) * ease(k); fy = FLOOR - 160 * math.sin(math.pi * k)
            if k >= 1: fy = FLOOR - 40 * abs(math.sin(res * 14)); frot = 15 * math.sin(res * 14)
    if si == 2 and u < 0.6: k = ease(clamp(u / 0.6)); fx = PX + 240 + (FX - PX - 240) * k; fy = FLOOR - 120 * math.sin(math.pi * k)
    if splat and spl_u > 1.0: fy = FLOOR - 60 * abs(math.sin(tt * 7))
    if dance: fy = FLOOR - 50 * abs(math.sin(tt * 2 * math.pi / BEAT / 2)); frot = 14 * math.sin(tt * 6)
    # Papa
    pdy, ptilt, parm, parm_l = 0, 0, 25, -28
    if dance: pdy = 40 * abs(math.sin(tt * 2 * math.pi / BEAT / 2 + 1)); ptilt = 10 * math.sin(tt * 6 + 1); parm, parm_l = 150, -150
    if tickle and res > 0.7: ptilt = 8 * math.sin(tt * 30); parm, parm_l = 150, -150
    if si == 2 and u < 0.7: parm = 170 * (1 - ease(clamp((u - 0.3) / 0.4)))   # big spin
    if splat: parm, parm_l = (150, -150) if spl_u > 1.0 else (90, -90)
    plaugh = (tickle and res > 0.7) or (splat and spl_u > 1.6) or dance
    B.put(img, "papa", PS, PX, FLOOR - pdy, arm=parm, arm_l=parm_l, tilt=ptilt, mouth=max(pm, 0.8 if (si is not None and 0 < u < dur and si == 2) else 0),
          laugh=plaugh and pm < 0.2, brows=1 if (tt > TICK0 and not (splat and spl_u > 1.6)) else 0, look=(0, -14) if (si is not None and 0 < res < 0 + 0.1) or (si is not None and u < dur) else (0, 0))
    d = ImageDraw.Draw(img)
    hx, hy = PX, B.head_y(PS, FLOOR - pdy)
    if splat:
        cream(d, hx, hy + 30, PS, pop(spl_u, 0.15))
        if spl_u < 1.0:
            for j in range(8): ang = j * 0.8; r = 150 + 300 * spl_u; d.ellipse([hx + r * math.cos(ang) - 20, hy + r * 0.7 * math.sin(ang) - 20, hx + r * math.cos(ang) + 20, hy + r * 0.7 * math.sin(ang) + 20], fill=(255, 250, 240), outline=OUTL, width=3)
    # pie flying
    if PIE0 <= tt < SPLAT:
        k = (tt - PIE0) / (SPLAT - PIE0); x = 1200 + (hx + 30 - 1200) * k; y = 900 + (hy + 40 - 900) * k - 260 * math.sin(math.pi * k)
        pie(d, x, y, 1.0)
    # Barsy
    kdy, ktilt, karm, karm_l = 0, 0, 25, -28
    if dance: kdy = 60 * abs(math.sin(tt * 2 * math.pi / BEAT / 2)); ktilt = 12 * math.sin(tt * 6); karm, karm_l = 150 + 20 * math.sin(tt * 8), -150
    if si == 0 and u < 0.7: karm = 170
    if splat and spl_u > 1.0: kdy = 30 * abs(math.sin(tt * 8)); karm, karm_l = 160, -160
    klaugh = dance or (tickle and res > 1.0) or (splat and spl_u > 1.0)
    looking = si is not None and u < dur
    B.put(img, "kid", KS, KX, FLOOR - kdy, arm=karm, arm_l=karm_l, tilt=ktilt, mirror=True, mouth=max(km, 0.6 if looking and u > 0.6 else 0), laugh=klaugh and km < 0.2, look=(10, -14) if looking else (10, 0))
    K.frog(img, fx, fy, FS, frot); d = ImageDraw.Draw(img)
    # --- texts ---
    if hook:
        img = S.hook_cam(img, t, PX + 40, B.head_y(PS, FLOOR) - 20, 2.0, 0.9, 0.6, (0.35,)); d = ImageDraw.Draw(img)
        if t < 0.35: S.stamp(d, (W / 2, 330), "PIE?!", 190, (255, 140, 40), t)
        else: S.stamp(d, (W / 2, 330), "SPLAT!", 190, (232, 52, 52), t - 0.35)
        if t > 1.2: B.rainbow_text(d, W / 2, 140, "SPIN THE WHEEL!", 118, pop(t - 1.2, 0.3))
        return img
    if t < SUBT:
        for j in range(3):
            x = 70 + j * 56; d.ellipse([x - 20, 70, x + 20, 110], fill=(255, 215, 60) if si is not None and j <= si else (255, 255, 255), outline=OUTL, width=4)
    if si is not None and t < ASK:
        names = ["Barsy spins!", "Froggy spins!", "Papa spins!"]
        if u < dur: B.big_text(d, (W / 2, 210), names[si], 110, B.RAINBOW[[0, 3, 4][si]], pop(u, 0.25))
        if si == 2 and u < dur and u > 0.6: B.big_text(d, (W / 2, 1180), "SUPER HARD!", 90, (232, 52, 52), pop(u - 0.6, 0.2))
        word = SEG[[0, 3, 4][si]][0] + "!"
        if res > 0 and si < 2: B.big_text(d, (WX, WY), word, 150, (255, 255, 255), pop(res, 0.2) * (1 + 0.05 * math.sin(t * 10)))
        if si == 0 and res > 0.4: B.bubble(d, 830, 1130, "Party time!", (232, 52, 52), pop(res - 0.4, 0.25) * 0.8)
        if si == 1 and res > 1.0: B.bubble(d, 820, 1100, "Tickle tickle!", (70, 160, 60), pop(res - 1.0, 0.25) * 0.8)
        if si == 2 and res > 0 and t < TICK0 + 0.3: B.big_text(d, (WX, WY), "SING?", 140, (255, 255, 255), pop(res, 0.2))
        if t >= TICK0 + 0.3 and t < SPLAT: B.big_text(d, (WX, WY), "PIE?!", 170, (255, 255, 255), pop(t - TICK0 - 0.3, 0.2) * (1 + 0.06 * math.sin(t * 14)))
        if t >= TICK0 + 0.3 and t < SPLAT: B.bubble(d, 300, 1120, "Uh-oh!", (232, 52, 52), pop(t - TICK0 - 0.3, 0.2) * 0.8)
        if splat:
            B.big_text(d, (WX, WY), "SPLAT!", 170, (232, 52, 52), pop(spl_u, 0.2) * (1 + 0.05 * math.sin(t * 10)))
            if spl_u > 1.2: B.bubble(d, 830, 1100, "Yummy!", (45, 110, 230), pop(spl_u - 1.2, 0.25) * 0.85)
            if spl_u > 1.0: K.confetti(d, W / 2, 500, spl_u - 1.0, 40, seed=4, spread=1.4)
    if ASK <= t < SUBT:
        te = t - ASK
        B.big_text(d, (WX, WY - 90), "What would", 110, (45, 110, 230), pop(te, 0.3))
        B.big_text(d, (WX, WY + 60), "YOU spin?", 140, (232, 52, 52), pop(te - 0.2, 0.3) * (1 + 0.05 * math.sin(t * 8)))
    if t >= SUBT:
        L = Image.new("RGBA", img.size, (255, 255, 255, 110)); img = img.convert("RGBA"); img.alpha_composite(L); img = img.convert("RGB"); d = ImageDraw.Draw(img)
        S.short_sub_end(img, d, W, H, t - SUBT)
    return img

# ---------------- cover (1080x1920) ----------------
def thumbnail(path):
    path = os.path.join(os.path.dirname(path), "cover_shorts_spin_the_wheel.jpg")
    img = B.rays(W, H, (150, 60, 210), (210, 130, 255), 24, W / 2, 820); d = ImageDraw.Draw(img)
    L = make_wheel(430).rotate(300, resample=Image.BICUBIC)
    img.paste(L, (int(W / 2 - L.width / 2), int(820 - L.height / 2)), L); d = ImageDraw.Draw(img)
    tx, ty = W / 2, 820 - 430 - 40
    pts = [(tx - 60, ty - 60), (tx + 60, ty - 60), (tx, ty + 70)]; d.polygon(pts, fill=(232, 52, 52), outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=8)
    # Papa sticker, creamy face, bottom
    s = 1.25; feet = 2100
    S.sticker(img, "papa", s, W / 2 + 150, feet, 16, arm=90, arm_l=-90, mouth=0.9, brows=1); d = ImageDraw.Draw(img)
    cream(d, W / 2 + 150, B.head_y(s, feet) + 40, s, 1.0)
    S.sticker(img, "kid", 0.85, 200, 1960, 12, laugh=True, arm=160, arm_l=-150, mirror=True)
    S.frog_sticker(img, 960, 1330, 0.75, -14)
    d = ImageDraw.Draw(img)
    pie(d, W / 2, 610, 1.25)
    B.big_text(d, (W / 2, 140), "SPIN THE", 140, (255, 255, 255))
    B.big_text(d, (W / 2, 290), "WHEEL!", 170, (255, 215, 60))
    B.big_text(d, (W / 2, 820), "PIE?!", 230, (232, 52, 52))
    S.arrow(d, 60, 400, W / 2 - 170, 560, (255, 220, 40), 40)
    img = B.cinematic(img, vignette=0.06); img.save(path, quality=93)
    img.resize((180, 320)).save(path.replace(".jpg", "_small.png"))

if __name__ == "__main__":
    print("TOTAL", TOTAL)
    K.main(sys.modules[__name__], "shorts_spin_the_wheel", (W, H), lufs=-15)
