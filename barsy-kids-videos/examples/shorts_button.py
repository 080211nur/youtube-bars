"""Shorts 9:16 ~29 s: DON'T PRESS THE RED BUTTON! — a big red button on a stand. Barsy can't resist: BOOP!
1 confetti party, 2 a spring cream pie SPLAT on Papa's face, 3 Froggy pops OUT of the button, 4 lights out... glowing
eyes... BOO! (Papa with a flashlight), 5 Papa says DON'T... and presses it himself: a giant balloon inflates... POP!
"Would YOU press it?" Original."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1080, 1920
FLOOR = 1530
KX, KS = 210, 0.62
PX, PS = 880, 0.7
BTX, BTY = 545, 1120          # button top centre
R0, RL = 2.0, 4.9
PRESS = 1.2                    # press moment inside a round
NR = 5; T_END = R0 + NR * RL; TOTAL = T_END + 3.6

def round_at(t):
    if t < R0 or t >= T_END: return None, 0
    i = int((t - R0) / RL); return i, t - R0 - i * RL

def whoa(): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, 3)
def papa_ho(n=3):
    return np.concatenate([np.concatenate([K.word([(0, "o"), (1, "o")], [(0, 230), (1, 200)], 0.2, 0.5, 9 + k), np.zeros(int(0.08 * K.SR))]) for k in range(n)])
def boop(): tt = np.arange(int(0.18 * K.SR)) / K.SR; return 0.5 * np.sin(2 * np.pi * (700 - 900 * tt) * tt) * np.exp(-tt * 12)

def build_audio(path):
    mix = B.Mixer(TOTAL)
    mix.add(0.3, boop()); mix.add(0.5, S.whistle_slide(500, 1400, 0.3)); mix.add(0.8, S.splat(0.7)); mix.add(1.0, whoa(), 0.9, mouth="papa")
    K.groove(mix, 1.6, T_END, 0.45, ["C", "Am", "F", "G"], "bouncy", 0.5)
    for i in range(NR):
        a = R0 + i * RL; p = a + PRESS
        for k in range(3): mix.tone(a + 0.1 + k * 0.25, K.NOTE[["G5", "A5", "B5"][k]], 0.15, 0.06, "glock")
        mix.add(p, boop()); mix.pop(p, 0.3)
        if i == 0:
            mix.add(p + 0.2, S.honk(700, 0.4, 0.3)); mix.chime(p + 0.25, (1046.5, 1318.5, 1568.0, 2093.0), 0.09); mix.add(p + 0.6, B.word_yay(), 1.0, mouth="kid")
        if i == 1:
            mix.add(p + 0.15, S.whistle_slide(400, 1400, 0.4)); mix.add(p + 0.55, S.splat(0.8)); mix.add(p + 0.7, whoa(), 1.0, mouth="papa")
            mix.add(p + 1.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
        if i == 2:
            mix.pop(p + 0.25, 0.8); mix.boing(p + 0.35, 0.4); mix.add(p + 0.9, B.word_hey(), 0.9, mouth="frog"); mix.add(p + 1.8, B.word_wow(), 0.8, mouth="kid")
        if i == 3:
            mix.thud(p + 0.2, 0.3); mix.add(p + 0.6, S.whistle_slide(300, 200, 1.0, 0.1))
            mix.add(p + 1.6, K.word([(0, "u"), (1, "u")], [(0, 260), (1, 200)], 0.5, 0.6, 5), 1.0, mouth="papa")
            mix.add(p + 2.0, B.word_wow(), 0.9, mouth="kid"); mix.add(p + 2.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
        if i == 4:
            mix.add(a + 0.2, K.word([(0, "o"), (1, "o")], [(0, 260), (1, 230)], 0.4, 0.5, 2), 0.9, mouth="papa")
            mix.add(p + 0.1, S.whistle_slide(200, 900, 2.0, 0.18)); mix.pop(p + 2.2, 1.0); mix.poof(p + 2.2, 0.6)
            mix.add(p + 2.4, whoa(), 0.9, mouth="papa"); mix.add(p + 2.9, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    te = T_END
    for b in range(int((TOTAL - te) / 0.5)): mix.kick(te + b * 0.5, 0.45); mix.hat(te + b * 0.5 + 0.25)
    mix.chime(te + 0.05, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.1)
    return mix.save(path)

MOUTH = {}

def make_bg():
    img = B.gradient(W, H, (255, 236, 200), (255, 214, 170)); d = ImageDraw.Draw(img)
    for x in range(0, W, 100): d.rectangle([x, 0, x + 50, 1350], fill=(255, 226, 185))
    d.rectangle([0, 1260, W, H], fill=(120, 170, 230)); d.line([(0, 1260), (W, 1260)], fill=OUTL, width=6)
    for x in range(0, W, 120): d.line([(x, 1260), (x - 70, H)], fill=(100, 150, 210), width=4)
    # warning sign
    d.rounded_rectangle([170, 330, 910, 540], radius=30, fill=(255, 220, 60), outline=OUTL, width=8)
    for k in range(9): d.polygon([(190 + k * 80, 520), (230 + k * 80, 520), (250 + k * 80, 540), (210 + k * 80, 540)], fill=OUTL)
    return img
BG = make_bg()

def button(d, down=0.0, glow=0.0):
    x, y = BTX, BTY
    d.polygon([(x - 150, FLOOR), (x + 150, FLOOR), (x + 110, y + 70), (x - 110, y + 70)], fill=(160, 160, 180), outline=OUTL)
    d.rounded_rectangle([x - 170, y + 30, x + 170, y + 90], radius=20, fill=(120, 120, 140), outline=OUTL, width=6)
    h = 60 * (1 - down)
    if glow: d.ellipse([x - 190, y - 90 - glow * 20, x + 190, y + 70], fill=(255, 150, 150))
    d.rectangle([x - 130, y + 30 - h, x + 130, y + 40], fill=(200, 30, 40), outline=OUTL, width=6)
    d.ellipse([x - 130, y + 5 - h, x + 130, y + 55 - h], fill=(240, 50, 60), outline=OUTL, width=6)
    d.ellipse([x - 80, y + 14 - h, x - 30, y + 30 - h], fill=(255, 170, 170))

def cream(d, x, y, s=1.2):
    """cream splat on the TOP of the head (y = head centre); drips down, face stays visible"""
    top = y - 150 * s
    for k in range(5):
        dx = (-110 + k * 55) * s; d.rounded_rectangle([x + dx - 16 * s, top, x + dx + 16 * s, top + (70 + 45 * (k % 2)) * s], radius=int(16 * s), fill=(255, 250, 245), outline=OUTL, width=3)
    P = [(-80, 0, 60), (0, -25, 75), (80, 0, 60), (-40, -50, 50), (40, -50, 50)]
    for (dx, dy, r) in P: d.ellipse([x + (dx - r) * s, top + (dy - r) * s, x + (dx + r) * s, top + (dy + r) * s], fill=(255, 250, 245), outline=OUTL, width=4)
    for (dx, dy, r) in P: d.ellipse([x + (dx - r + 6) * s, top + (dy - r + 6) * s, x + (dx + r - 6) * s, top + (dy + r - 6) * s], fill=(255, 250, 245))
    d.ellipse([x - 22 * s, top - 120 * s, x + 22 * s, top - 76 * s], fill=(232, 52, 52), outline=OUTL, width=3)

def pie_arm(d, x0, y0, x1, y1, u):
    n = 12; pts = [(x0 + (x1 - x0) * u * k / n + (18 if k % 2 else -18), y0 + (y1 - y0) * u * k / n) for k in range(n + 1)]
    d.line(pts, fill=OUTL, width=12); d.line(pts, fill=(200, 200, 210), width=6)
    ex, ey = pts[-1]; d.ellipse([ex - 70, ey - 40, ex + 70, ey + 40], fill=(230, 180, 110), outline=OUTL, width=5); d.ellipse([ex - 60, ey - 50, ex + 60, ey + 10], fill=(255, 250, 245), outline=OUTL, width=4)

def balloon_big(d, x, y, r):
    d.line([(x, y + r), (x, y + r + 160)], fill=OUTL, width=4)
    d.ellipse([x - r, y - r * 1.1, x + r, y + r], fill=(232, 52, 52), outline=OUTL, width=7); d.ellipse([x - r * 0.55, y - r * 0.8, x - r * 0.2, y - r * 0.4], fill=(255, 170, 170))

def frame(t):
    km = B.mouth_at(MOUTH.get("kid"), t); pm = B.mouth_at(MOUTH.get("papa"), t)
    img = BG.copy(); d = ImageDraw.Draw(img)
    B.big_text(d, (540, 435), "DON'T PRESS!", 96, (232, 52, 52))
    i, rt = round_at(t)
    if t < R0: i_, rt_ = 1, t - 0.3 + PRESS
    else: i_, rt_ = i, rt
    u = rt_ - PRESS if i_ is not None else 99
    down = 1.0 if 0 <= u < 0.4 else 0.0
    reach = clamp((rt_ - 0.5) / 0.6) if i_ is not None and u < 0.4 else 0
    dark = i_ == 3 and 0.2 < u < 2.0
    kx = KX + 120 * reach
    papa_press = i_ == 4
    cheer = i_ is not None and u > 0.5 and not dark
    # Papa
    pwow = (i_ == 1 and 0.55 < u < 1.6) or (i_ == 4 and 2.2 < u < 3.0) or (i_ == 3 and 1.9 < u < 2.4 and False)
    plaugh = cheer and not pwow
    px = PX - (200 * clamp((rt_ - 0.3) / 0.6) if papa_press and u < 0.4 else 0)
    if papa_press and u >= 0.4: px = PX - 120
    button(d, down, glow=0.5 + 0.5 * math.sin(t * 6) if (i_ is not None and u < 0) else 0)
    if i_ == 2 and u > 0.2:   # Froggy pops out of the button
        h = 260 * (1 - math.exp(-(u - 0.2) * 8) * math.cos((u - 0.2) * 18))
        S_spring = [(BTX + (18 if k % 2 else -18) * (0 < k < 10), BTY + 10 - h * k / 10) for k in range(11)]
        d.line(S_spring, fill=OUTL, width=12); d.line(S_spring, fill=(200, 200, 210), width=6)
        K.frog(img, BTX, BTY + 20 - h, 0.7); d = ImageDraw.Draw(img)
    B.put(img, "papa", PS, px, FLOOR, arm=150 if (pwow or plaugh) else (100 if papa_press and u < 0.4 else 40), arm_l=-150 if (pwow or plaugh) else -40,
          mouth=max(pm, 0.95 if pwow else 0), laugh=plaugh and pm < 0.2, brows=1 if pwow else 0, look=(-12, 0)); d = ImageDraw.Draw(img)
    hx, hy = px, B.head_y(PS, FLOOR)
    if i_ == 1 and u > 0.15:
        uu = clamp((u - 0.15) / 0.4)
        if u < 1.2: pie_arm(d, BTX + 60, BTY - 40, hx - 10, hy - 150, uu)
        if u > 0.55: cream(d, hx, hy, PS / 0.6)
    B.put(img, "kid", KS, kx, FLOOR - (abs(math.sin(t * 7)) * 30 if cheer else 0), mirror=True, arm=150 if cheer else 60, arm_l=-150 if cheer else (-60 - 40 * reach),
          mouth=km, laugh=cheer and km < 0.2, look=(14, -2), brows=1 if (i_ is not None and u < 0 and rt_ > 0.3) else 0); d = ImageDraw.Draw(img)
    if i_ == 0 and u > 0.1: K.confetti(d, BTX, BTY - 100, u - 0.1, 60, seed=2, spread=1.6)
    if i_ == 4 and u > 0.1:
        if u < 2.2: balloon_big(d, BTX, BTY - 260 - 200 * clamp((u - 0.1) / 2.0), 60 + 260 * clamp((u - 0.1) / 2.1))
        elif u < 2.8:
            for k in range(14):
                a = k * 0.45; r = 200 + 900 * (u - 2.2); d.polygon([(BTX + r * math.cos(a), 700 + r * math.sin(a)), (BTX + r * math.cos(a) + 40, 710 + r * math.sin(a)), (BTX + r * math.cos(a) + 10, 750 + r * math.sin(a))], fill=(232, 52, 52), outline=OUTL)
    if dark:
        L = Image.new("RGBA", img.size, (10, 10, 30, 235))
        if u > 1.5: ImageDraw.Draw(L).ellipse([hx - 230, hy - 260, hx + 230, hy + 200], fill=(255, 240, 150, 40))
        img = img.convert("RGBA"); img.alpha_composite(L); img = img.convert("RGB"); d = ImageDraw.Draw(img)
        if u > 0.6:
            for (ex, ey) in ((180, 1080), (240, 1080), (850, 1010), (910, 1010)): d.ellipse([ex - 18, ey - 24, ex + 18, ey + 24], fill=(255, 255, 140))
        if u > 1.5:
            d.text((hx - 60, hy - 330), "BOO!", font=B.font(140), fill=(255, 230, 80), stroke_width=7, stroke_fill=OUTL, anchor="mm")
    # texts
    if t < R0:
        B.rainbow_text(d, W / 2, 150, "DON'T PRESS IT!", 110, max(0.92, pop(t, 0.3)))
        if t > 0.8: B.bubble(d, 700, 760, "SPLAT!", (232, 52, 52), pop(t - 0.8, 0.2))
    elif i is not None:
        for j in range(NR):
            x = 70 + j * 50; d.ellipse([x - 18, 70, x + 18, 106], fill=(255, 215, 60) if j <= i else (255, 255, 255), outline=OUTL, width=4)
        if u < 0:
            if rt < 0.9: B.big_text(d, (W / 2, 200), ["Don't press it...", "Don't press it!", "DON'T!!", "Don't... press...", "Papa! DON'T!"][i], 80, (45, 110, 230), pop(rt, 0.25))
        if u >= 0:
            B.bubble(d, BTX, 760 if i != 2 else 640, "BOOP!" if u < 0.5 else ["PARTY!", "SPLAT!", "FROGGY?!", "BOO!", "POP!"][i], (232, 52, 52), pop(u, 0.2) * 0.95) if not (i == 3 and u < 1.6) and not (i == 4 and 0.5 <= u < 2.2) else None
    else:
        te = t - T_END
        B.rainbow_text(d, W / 2, 200, "Would YOU press it?", 92, pop(te, 0.3))
        B.subscribe_button(d, W / 2, 680, pop(te - 0.6, 0.4)); K.confetti(d, W / 2, 800, te, 50, seed=6, spread=1.6)
    return img

if __name__ == "__main__":
    print("TOTAL", TOTAL)
    K.main(sys.modules[__name__], "shorts_red_button", (W, H), lufs=-15)
