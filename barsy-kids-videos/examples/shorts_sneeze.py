"""Shorts 9:16 ~28 s: PAPA'S BIG SNEEZE! — a feather tickles Papa's nose: "Ah... ah... AAH... ACHOO!" Each sneeze blows
something away: 1 Barsy's hat, 2 the balloons, 3 Froggy (WHEEE - comes back), 4 Papa takes a GIANT breath... and does a tiny
"choo" (twist) - everyone falls over laughing, 5 Froggy sneezes a HUGE ACHOO and blows PAPA away! Original."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1080, 1920
FLOOR = 1540
PX, PS = 760, 0.82
KX, KS = 250, 0.64
FX, FS = 330, 0.58
R0, RL = 2.0, 4.8
AH = (0.3, 0.9, 1.5); SNZ = 2.2
NR = 5; T_END = R0 + NR * RL; TOTAL = T_END + 3.6

def round_at(t):
    if t < R0 or t >= T_END: return None, 0
    i = int((t - R0) / RL); return i, t - R0 - i * RL

def ah(k, papa=True):
    f0 = (230 + 30 * k) if papa else (600 + 80 * k)
    return K.word([(0, "a"), (1, "a")], [(0, f0), (1, f0 * 1.25)], 0.42 + 0.1 * k, 0.45 + 0.05 * k, 3 + k)
def achoo(big=1.0, papa=True):
    f = 1 if papa else 2.6; n = int(0.7 * K.SR); tt = np.arange(n) / K.SR
    burst = np.random.RandomState(4).randn(n) * np.exp(-tt * 7) * 0.9
    voice = K.word([(0, "u"), (1, "u")], [(0, 300 * f), (1, 220 * f)], 0.5, 0.6, 7)
    out = np.zeros(n); out[: len(voice)] += voice[:n]; out += burst * 0.5
    return out * big
def tiny_choo(): return K.word([(0, "u"), (1, "i")], [(0, 700), (1, 900)], 0.18, 0.25, 2)

def build_audio(path):
    mix = B.Mixer(TOTAL)
    mix.add(0.15, ah(2), 0.9, mouth="papa"); mix.add(0.8, achoo(1.2), 1.0, mouth="papa"); mix.add(0.85, S.whoosh(1.0, 0.8))
    mix.add(1.3, S.whistle_slide(400, 1300, 0.6)); mix.add(1.4, B.word_wee(), 0.8, mouth="kid")
    K.groove(mix, 1.9, T_END, 0.5, ["C", "Am", "F", "G"], "soft", 0.7)
    for i in range(NR):
        a = R0 + i * RL; frog = i == 4
        for k, at in enumerate(AH):
            mix.add(a + at, ah(k, not frog) * (1.4 if i == 3 else 1.0), 0.9, mouth="frog" if frog else "papa")
            mix.tone(a + at, K.NOTE[["C5", "E5", "G5"][k]], 0.3, 0.06, "glock")
        s = a + SNZ
        if i == 3:
            mix.riser(a + 1.6, 0.6, 0.15); mix.add(s + 0.1, tiny_choo(), 1.0, mouth="papa"); mix.tone(s + 0.1, 1800, 0.15, 0.05, "bell")
            mix.add(s + 0.9, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); mix.thud(s + 0.7, 0.4)
        else:
            mix.add(s, achoo(1.4 if frog else 1.0, not frog), 1.0, mouth="frog" if frog else "papa"); mix.add(s + 0.05, S.whoosh(1.0, 0.9 if frog else 0.7, seed=i))
            if i == 0: mix.add(s + 0.4, S.whistle_slide(600, 1200, 0.6)); mix.add(s + 0.9, B.word_wow(), 0.8, mouth="kid")
            if i == 1:
                for k in range(3): mix.pop(s + 0.3 + k * 0.15, 0.15)
                mix.add(s + 0.9, B.word_wow(), 0.8, mouth="kid")
            if i == 2: mix.add(s + 0.2, S.whistle_slide(400, 1400, 0.8)); mix.add(s + 0.25, B.word_wee(), 0.9, mouth="frog"); mix.boing(s + 1.9, 0.4)
            if i == 4:
                mix.add(s + 0.2, S.whistle_slide(300, 1400, 1.0)); mix.add(s + 0.3, K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, 3), 1.0, mouth="papa")
                mix.add(s + 1.3, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    te = T_END
    for b in range(int((TOTAL - te) / 0.5)): mix.kick(te + b * 0.5, 0.45); mix.hat(te + b * 0.5 + 0.25)
    mix.chime(te + 0.05, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.1)
    return mix.save(path)

MOUTH = {}

def make_bg():
    img = B.gradient(W, H, (210, 240, 220), (190, 230, 205)); d = ImageDraw.Draw(img)
    for x in range(0, W, 110): d.rectangle([x, 0, x + 55, 1300], fill=(200, 234, 212))
    d.rounded_rectangle([620, 260, 980, 560], radius=14, fill=(255, 250, 230), outline=OUTL, width=7); K.sun(d, 800, 410, 60, 0.2)
    d.rectangle([0, 1300, W, H], fill=(205, 150, 105)); d.line([(0, 1300), (W, 1300)], fill=OUTL, width=6)
    for x in range(0, W, 140): d.line([(x, 1300), (x - 70, H)], fill=(185, 130, 90), width=4)
    return img
BG = make_bg()

def feather(d, x, y, t, n=10, L=230):
    pts = [(x - L * k / n, y + 30 * math.sin(t * 14 + k * 0.7) * k / n) for k in range(n + 1)]
    for k in range(2, n + 1):
        px, py = pts[k]; r = 12 + 26 * math.sin(math.pi * (k - 2) / (n - 2))
        d.ellipse([px - r, py - r * 0.6, px + r, py + r * 0.6], fill=(255, 150, 200), outline=OUTL, width=2)
    d.line(pts, fill=OUTL, width=4)

def wind(d, x, y, u, direction=-1, big=1.0):
    if u < 0 or u > 1.0: return
    for k in range(7):
        yy = y - 150 + k * 50; x0 = x + direction * 60; x1 = x0 + direction * (200 + 1100 * u) * big
        d.line([(x0 + direction * 400 * u, yy), (x1, yy + 10 * math.sin(k))], fill=(255, 255, 255), width=10)
        d.line([(x0 + direction * 400 * u, yy), (x1, yy + 10 * math.sin(k))], fill=(190, 225, 255), width=5)

def kid_hat(d, x, y, rot=0.0):
    c, s_ = math.cos(rot), math.sin(rot)
    def R(px, py): return (x + px * c - py * s_, y + px * s_ + py * c)
    d.polygon([R(-80, 0), R(80, 0), R(60, -40), R(-60, -40)], fill=(232, 52, 52), outline=OUTL)
    d.polygon([R(-55, -40), R(55, -40), R(35, -110), R(-35, -110)], fill=(232, 52, 52), outline=OUTL)
    cx, cy = R(0, -120); d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=(255, 220, 60), outline=OUTL, width=3)

def balloons(d, x, y, t, n=3):
    for k in range(n):
        bx = x - 90 + k * 90 + 10 * math.sin(t * 2 + k); by = y - 260 - 30 * (k % 2)
        d.line([(x, y), (bx, by + 60)], fill=OUTL, width=3)
        d.ellipse([bx - 50, by - 60, bx + 50, by + 55], fill=B.RAINBOW[k * 2], outline=OUTL, width=4)

def frame(t):
    km = B.mouth_at(MOUTH.get("kid"), t); pm = B.mouth_at(MOUTH.get("papa"), t); fm = B.mouth_at(MOUTH.get("frog"), t)
    img = BG.copy(); d = ImageDraw.Draw(img)
    i, rt = round_at(t)
    if t < R0: i_, rt_ = 2, t - 0.8 + SNZ
    else: i_, rt_ = i, rt
    u = rt_ - SNZ
    hat_on = i_ == 0 and u < 0 or (i_ is not None and i_ >= 1 and False)
    # Papa
    px, ptilt, pwow, plaugh, pfly = PX, 0, False, False, 0.0
    inhale = clamp(rt_ / SNZ) if u < 0 else 0
    if i_ in (0, 1, 2) and u >= 0: ptilt = 14 * math.exp(-u * 4) * math.sin(u * 20)
    if i_ == 3:
        if u < 0: inhale = clamp(rt_ / SNZ) * 1.6
        if u > 0.5: plaugh = True
    if i_ == 4 and u >= 0:
        pfly = ease(clamp(u / 0.9)); pwow = u < 1.2; px = PX + 500 * pfly; ptilt = -30 * pfly
    if i_ is not None and u > 0.6 and i_ in (0, 1, 2): plaugh = True
    if t >= T_END: plaugh = True
    py = FLOOR - (400 * math.sin(math.pi * pfly) if i_ == 4 and u >= 0 and u < 0.9 else 0)
    if i_ == 4 and u >= 0.9: px = PX + 500
    B.put(img, "papa", PS, px, py, arm=110 if not plaugh else 150, arm_l=-60 if not plaugh else -150, mouth=max(pm, 0.4 * inhale),
          laugh=plaugh and pm < 0.2, brows=1 if (inhale > 0.3 or pwow) else 0, eyes="half" if inhale > 0.5 and u < 0 else "normal", look=(-10, -8),
          tilt=ptilt + (-8 * inhale if i_ != 3 else -12 * inhale), puff=False); d = ImageDraw.Draw(img)
    hx, hy = px, B.head_y(PS, py)
    if i_ is not None and i_ != 4 and u < 0 and rt_ > 0.1: feather(d, hx - 40, hy + 40, t)
    # balloons tied to a chair
    if i_ == 1 or (i_ == 0):
        if i_ == 1 and u >= 0:
            k2 = clamp(u / 1.2); balloons(d, 900 - 1200 * k2, 1300 - 500 * k2, t)
        elif i_ == 0 or u < 0: balloons(d, 940, 1300, t)
    if i_ is not None and i_ >= 2 and t < T_END: pass
    # sneeze wind
    if i_ in (0, 1, 2) and u >= 0: wind(d, hx - 80, hy + 60, u)
    if i_ == 4 and u >= 0: wind(d, FX + 120, B.head_y(FS * 1.2, FLOOR), u, direction=1, big=1.4)
    # Barsy
    bfall = i_ == 3 and u > 0.6
    btilt = (-70 if bfall else 0) + (10 * math.exp(-u * 4) * math.sin(u * 20) if i_ in (0, 1) and u >= 0 else 0)
    if bfall:
        S.lie(img, "kid", KS, 215, FLOOR - 150 - abs(math.sin(t * 9)) * 14, mirror=False, arm=150, arm_l=-150, mouth=km,
              laugh=km < 0.2)
    else:
        B.put(img, "kid", KS, KX, FLOOR - (abs(math.sin(t * 7)) * 30 if (i_ is not None and u > 1.0) else 0), mirror=True,
              arm=150 if u > 0.5 else 60, arm_l=-150 if u > 0.5 else -40, mouth=km, laugh=(u > 0.5) and km < 0.2,
              brows=1 if (u < 0 and rt_ > 0.8) else 0, tilt=btilt, look=(14, -6))
    d = ImageDraw.Draw(img)
    khx, khy = KX, B.head_y(KS, FLOOR)
    if i_ == 0:
        if u < 0: kid_hat(d, khx, khy - 150)
        else: k2 = clamp(u / 1.0); kid_hat(d, khx - 900 * k2, khy - 150 - 500 * k2 + 900 * k2 * k2 * 0, rot=-k2 * 6)
    # Froggy (on a stool, next to Barsy)
    fx, fy, frot, fs = FX + 60, FLOOR - 10, 0, FS
    if i_ == 2 and u >= 0:
        k2 = u / 1.6
        if k2 < 1: fx = FX + 60 - 1400 * k2; fy = FLOOR - 10 - 600 * math.sin(math.pi * k2); frot = 720 * k2
        elif u < 2.1: k3 = clamp((u - 1.6) / 0.5); fx = W + 200 - (W + 200 - FX - 60) * k3; fy = FLOOR - 10 - 300 * math.sin(math.pi * k3)
    if bfall: frot = 25 * math.sin(t * 9); fx = 575; fy = FLOOR - 10 - abs(math.sin(t * 9)) * 40
    if i_ == 4: fs = FS * (1.2 + 0.15 * (clamp(rt_ / SNZ) if u < 0 else 0))
    K.frog(img, fx, fy, fs, frot); d = ImageDraw.Draw(img)
    # texts
    def ahs(papa_turn=True):
        y = 260
        for k, at in enumerate(AH):
            if rt_ >= at: B.big_text(d, (230 + k * 300, y + k * 20), "Ah..." if k < 2 else "AAH...", 80 + 20 * k, (45, 110, 230), pop(rt_ - at, 0.2))
    if t < R0:
        B.rainbow_text(d, W / 2, 150, "PAPA'S BIG SNEEZE!", 100, max(0.92, pop(t, 0.3)))
        if u >= 0: B.big_text(d, (W / 2, 420), "ACHOO!", 170, (232, 52, 52), pop(u, 0.2))
    elif i is not None:
        for j in range(NR):
            x = 70 + j * 50; d.ellipse([x - 18, 70, x + 18, 106], fill=(255, 215, 60) if j <= i else (255, 255, 255), outline=OUTL, width=4)
        if u < 0: ahs()
        elif i == 3: B.big_text(d, (W / 2, 420), "choo.", 90, (150, 150, 170), pop(u, 0.2)); B.bubble(d, W / 2, 640, "That's IT?!", (232, 52, 52), pop(u - 0.6, 0.25) * 0.9)
        else:
            B.big_text(d, (W / 2, 400), "ACHOO!", 190 if i == 4 else 160, (60, 185, 80) if i == 4 else (232, 52, 52), pop(u, 0.2) * (1 + 0.05 * math.sin(t * 20)))
            if u > 0.9: B.bubble(d, W / 2, 640, ["My hat!", "The balloons!", "WHEEE!", "", "Froggy did it!"][i], (45, 110, 230), pop(u - 0.9, 0.25) * 0.85)
        if i == 4 and u < 0: B.big_text(d, (W / 2, 560), "Froggy's turn!", 80, (60, 185, 80), pop(rt, 0.3))
    else:
        te = t - T_END
        B.rainbow_text(d, W / 2, 200, "Bless you, Papa!", 100, pop(te, 0.3))
        B.subscribe_button(d, W / 2, 400, pop(te - 0.6, 0.4)); K.confetti(d, W / 2, 600, te, 50, seed=7, spread=1.5)
    return img

if __name__ == "__main__":
    print("TOTAL", TOTAL)
    K.main(sys.modules[__name__], "shorts_big_sneeze", (W, H), lufs=-15)
