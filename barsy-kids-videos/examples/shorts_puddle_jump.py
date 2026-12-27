"""Shorts 9:16 ~31 s: PUDDLE JUMP! — after the rain, the puddles get BIGGER each round: "Ready... JUMP!"
1 small - easy!, 2 medium - phew (wobble), 3 Froggy's turn - he jumps INTO the puddle on purpose: SPLASH, Barsy is soaked,
4 "Can you say JUMP?" - SUPER JUMP: Barsy flies off the top of the screen and comes back, 5 Papa's turn - a GIANT puddle,
Papa lands right in the middle: MEGA SPLASH, everyone is soaked and laughing. "Can YOU jump?" Original."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1080, 1920
FLOOR = 1700            # foreground (Barsy)
BACK = 1320             # back row (Papa + Froggy)
PCX, PCY = 540, 1640    # puddle centre
KS, PS, FS = 0.85, 0.72, 0.7
KX0, KX1 = 210, 870
PBX, FBX = 500, 790
FROGY = BACK - 150     # back-row x
R0 = 2.0
RLEN = [4.4, 4.4, 4.8, 5.0, 6.4]
RST = [R0 + sum(RLEN[:i]) for i in range(5)]
T_END = RST[-1] + RLEN[-1]; TOTAL = T_END + 3.2
PW = [260, 430, 600, 620, 1000]   # puddle width per round
JUMP = 1.6; AIR = 0.8             # take-off time + flight
BPM = 124; BEAT = 60 / BPM

def round_at(t):
    if t < R0: return 4, 1.3 + t * 0.95        # hook = Papa's giant splash
    for i in range(5):
        if RST[i] <= t < RST[i] + RLEN[i]: return i, t - RST[i]
    return None, 0

def build_audio(path):
    mix = B.Mixer(TOTAL)
    # hook
    mix.add(0.2, S.whistle_slide(300, 900, 0.35), 0.8); mix.add(1.0, S.whistle_slide(900, 250, 0.35), 0.8)
    mix.add(1.3, S.splash(1.0, 0.9), 1.0); mix.thud(1.3, 0.5)
    mix.add(1.5, B.load_clip("ha_ha_ha"), 0.9, mouth="papa")
    for i in range(5):
        a = RST[i]
        mix.pop(a + 0.05, 0.4); mix.add(a + 0.1, S.splat(0.3, seed=i), 0.6)
        K.groove(mix, a, a + RLEN[i], BEAT, [["C", "G"], ["F", "C"], ["Am", "G"], ["C", "F"], ["G", "C"]][i], "bouncy", 0.75)
        if i < 4:
            for k, f in enumerate(("E5", "G5")): mix.tone(a + 0.5 + k * 0.45, K.NOTE[f], 0.3, 0.12, "toy")
            mix.add(a + JUMP - 0.15, B.word_hey(), 0.9, mouth="kid"); mix.kick(a + JUMP - 0.15, 0.5)
        if i in (0, 1):
            mix.add(a + JUMP, S.whistle_slide(300, 900, 0.35), 0.7); mix.thud(a + JUMP + AIR, 0.45)
            mix.add(a + JUMP + AIR + 0.25, B.word_yay(), 0.9, mouth="kid")
            if i == 1: mix.add(a + JUMP + AIR + 0.05, S.whistle_slide(800, 600, 0.5, 0.06), 0.8)
        if i == 2:
            mix.add(a + JUMP + 0.1, S.whistle_slide(400, 1100, 0.4), 0.8); mix.boing(a + JUMP + 0.1, 0.3)
            mix.add(a + JUMP + 0.6, S.splash(0.9, 0.8), 1.0)
            mix.add(a + JUMP + 1.0, K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 420), (1, 520)], 0.45, 0.5, 6), 0.9, mouth="kid")
            mix.add(a + JUMP + 1.7, B.load_clip("ha_ha_ha"), 0.9, mouth="kid")
        if i == 3:
            for k in range(3): mix.clap(a + 0.3 + k * 0.3, 0.35)
            mix.riser(a + 1.3, 0.6, 0.18)
            mix.add(a + JUMP + 0.1, S.whistle_slide(300, 1600, 0.6), 0.8); mix.add(a + JUMP + 0.3, B.word_wee(), 0.9, mouth="kid")
            mix.add(a + JUMP + 1.4, S.whistle_slide(1600, 300, 0.8), 0.8); mix.thud(a + JUMP + 2.2, 0.6)
            mix.add(a + JUMP + 2.4, B.word_wow(), 0.9, mouth="kid")
        if i == 4:
            mix.add(a + 0.4, K.word([(0, "a"), (0.5, "o"), (1, "a")], [(0, 220), (1, 260)], 0.5, 0.5, 3), 0.8, mouth="papa")
            mix.add(a + 1.5, S.whistle_slide(250, 800, 0.4), 0.8); mix.add(a + 2.0, S.whistle_slide(800, 220, 0.3), 0.8)
            mix.add(a + 2.3, S.splash(1.2, 1.0), 1.0); mix.add(a + 2.35, S.splash(0.9, 0.6, seed=5), 0.8); mix.thud(a + 2.3, 0.6)
            mix.add(a + 2.8, B.word_wow(), 0.8, mouth="kid")
            mix.add(a + 3.4, B.load_clip("ha_ha_ha"), 1.0, mouth="papa"); mix.add(a + 3.8, B.load_clip("ha_ha_ha"), 0.8, mouth="kid")
    mix.add(T_END + 0.4, B.word_yay(), 1.0, mouth="kid"); mix.chime(T_END + 0.2, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.1)
    K.groove(mix, T_END, TOTAL, BEAT, ["C", "F", "G", "C"], "bouncy", 0.8)
    return mix.save(path)

MOUTH = {}

def make_bg():
    img = B.gradient(W, H, (120, 190, 245), (200, 232, 255)); d = ImageDraw.Draw(img)
    K.cloud(d, 200, 420, 1.0); K.cloud(d, 860, 560, 0.8); K.cloud(d, 600, 330, 0.6)
    d.rectangle([0, 1000, W, H], fill=(120, 195, 90))
    d.ellipse([-300, 880, 700, 1160], fill=(110, 185, 80)); d.ellipse([400, 900, 1400, 1180], fill=(100, 178, 72))
    K.grass(d, W, 1010, col=(90, 165, 65), seed=3, n=90)
    K.flowers(d, W, 1060, 1200, seed=4, n=16)
    d.rectangle([0, 1300, W, H], fill=(140, 205, 100))
    return img
BG = make_bg()

def puddle(d, w, t, front=False):
    """muddy-blue puddle centred at (PCX, PCY); front=True draws only the near half (over feet)."""
    h = w * 0.22
    box = [PCX - w / 2, PCY - h / 2, PCX + w / 2, PCY + h / 2]
    if front:
        d.chord(box, 0, 180, fill=(90, 160, 235), outline=OUTL, width=6); return
    d.ellipse([box[0] - 14, box[1] - 8, box[2] + 14, box[3] + 10], fill=(150, 120, 90))
    d.ellipse(box, fill=(90, 160, 235), outline=OUTL, width=6)
    d.ellipse([PCX - w * 0.3, PCY - h * 0.3, PCX - w * 0.05, PCY - h * 0.1], fill=(170, 215, 255))
    for k in range(2):
        r = ((t * 0.6 + k / 2) % 1)
        d.ellipse([PCX + w * 0.1 - 60 * r - 10, PCY - 10 * r, PCX + w * 0.1 + 60 * r + 10, PCY + 14 * r], outline=(200, 230, 255), width=3)

def wave_up(d, x, y, tt, w=1.0):
    """big water column of a splash."""
    if tt < 0 or tt > 0.7: return
    k = tt / 0.7; hgt = 420 * w * math.sin(math.pi * min(1, k * 1.3))
    for j in range(-3, 4):
        xx = x + j * 50 * w * (1 + k)
        d.line([(xx, y), (xx + j * 30 * k * w, y - hgt * (1 - abs(j) * 0.18))], fill=(110, 180, 250), width=int(26 * w))

def frame(t):
    km = B.mouth_at(MOUTH.get("kid"), t); pm = B.mouth_at(MOUTH.get("papa"), t)
    img = BG.copy(); d = ImageDraw.Draw(img)
    K.sun(d, 900, 200, 90, t)
    i, rt = round_at(t)
    ending = i is None
    if ending: i, rt = 4, 6.4
    pw = PW[i] * pop(rt - 0.05, 0.3)
    puddle(d, pw, t)
    if ending:
        for k, col in enumerate(B.RAINBOW):   # rainbow
            r = 480 - k * 26; d.arc([W / 2 - r, 1120 - r, W / 2 + r, 1120 + r], 180, 360, fill=col, width=26)
    u = rt - JUMP
    # ---- back row: Papa and Froggy (or their stunts)
    soakB = False; soakF = False
    papa_pose = dict(x=PBX, y=BACK, s=PS, tilt=0)
    if i == 4:
        if rt < 1.5: papa_pose["y"] = BACK - abs(math.sin(rt * 8)) * 30 * clamp(rt - 0.8)
        else:
            k = clamp((rt - 1.5) / 0.8)
            papa_pose.update(x=PBX + (PCX - PBX) * k, y=BACK + (PCY + 40 - BACK) * k - 520 * math.sin(math.pi * k), s=PS + (0.92 - PS) * k,
                             tilt=-12 * math.sin(math.pi * k))
            soakB = soakF = rt > 2.35
    in_water = i == 4 and rt >= 2.3
    happy_p = (i == 4 and rt > 3.2) or ending
    # froggy
    fx, fy, frot, fs = FBX, FROGY, 0, FS
    d.rectangle([FBX - 70, FROGY - 20, FBX + 70, BACK], fill=(150, 100, 60), outline=OUTL, width=6)
    d.ellipse([FBX - 70, FROGY - 45, FBX + 70, FROGY + 5], fill=(215, 170, 110), outline=OUTL, width=6)
    if i == 2 and u > 0:
        k = clamp(u / 0.6)
        fx = FBX + (PCX - FBX) * k; fy = FROGY + (PCY + 20 - FROGY) * k - 380 * math.sin(math.pi * k); frot = 360 * k * 0 + 20 * math.sin(k * 6); fs = FS + 0.15 * k
        if u > 0.6: fx, fy = PCX, PCY + 20 - abs(math.sin((u - 0.6) * 6)) * 60 * math.exp(-(u - 0.6))
    if not (i == 2 and u > 0.6):
        K.frog(img, fx, fy - (abs(math.sin(t * 7)) * 30 if (happy_p or (i < 4 and rt > JUMP + AIR)) else 0), fs, frot); d = ImageDraw.Draw(img)
    if not (i == 4 and rt >= 1.5):
        B.put(img, "papa", PS, PBX, papa_pose["y"], arm=150 if (rt > JUMP + AIR or i == 4) else 100, arm_l=-150 if rt > JUMP + AIR else -60,
              mouth=pm, laugh=pm < 0.2 and rt > JUMP + AIR, look=(-10, 4)); d = ImageDraw.Draw(img)
    # ---- splash water (behind foreground characters)
    if i == 2: wave_up(d, PCX, PCY, u - 0.6, 0.9)
    if i == 4: wave_up(d, PCX, PCY, rt - 2.3, 1.5)
    # ---- Froggy sitting in the puddle (round 3)
    if i == 2 and u > 0.6:
        K.frog(img, fx, fy, fs, 0); d = ImageDraw.Draw(img); puddle(d, pw, t, front=True)
    # ---- Papa flying / in the water
    if i == 4 and rt >= 1.5:
        s = papa_pose["s"]
        B.put(img, "papa", s, papa_pose["x"], papa_pose["y"], arm=160, arm_l=-160, tilt=papa_pose["tilt"],
              mouth=max(pm, 0.8 if not in_water else 0), laugh=happy_p and pm < 0.2, brows=1 if (in_water and not happy_p) else 0); d = ImageDraw.Draw(img)
        if in_water:
            puddle(d, pw, t, front=True)
            S.wet(d, PCX, B.head_y(0.92, PCY + 40) - 180, t, n=8)
    # ---- Barsy (foreground)
    kx, ky, ktilt, kmirror = KX0, FLOOR, 0, True
    if i in (0, 1, 3) and u > 0:
        air = AIR if i != 3 else 2.2
        k = clamp(u / air)
        hgt = 420 if i != 3 else 2600
        kx = KX0 + (KX1 - KX0) * k; ky = FLOOR - hgt * math.sin(math.pi * k); ktilt = -10 * math.sin(math.pi * k)
        if i == 1 and u > AIR: ktilt = 16 * math.sin((u - AIR) * 14) * math.exp(-(u - AIR) * 2.5)
    landed = i in (0, 1, 3) and u > (AIR if i != 3 else 2.2)
    soakK = (i == 2 and u > 0.75) or (i == 4 and rt > 2.4) or ending
    happyK = landed or (i == 2 and u > 1.6) or (i == 4 and rt > 3.0) or ending
    B.put(img, "kid", KS, kx, ky - (abs(math.sin(t * 7)) * 40 if happyK and not landed else 0), mirror=kmirror,
          arm=160 if (u > 0 and not soakK) or happyK else (90 if u > -0.8 else 60), arm_l=-160 if (u > 0 or happyK) else -40,
          mouth=km if not (soakK and not happyK) else max(km, 0.7), laugh=happyK and km < 0.2, brows=1 if soakK and not happyK else 0,
          tilt=ktilt, look=(10, -4)); d = ImageDraw.Draw(img)
    if soakK: S.wet(d, kx, B.head_y(KS, ky) - 200, t, n=7)
    if i == 2: S.drops(d, PCX, PCY - 40, u - 0.6, 30, spread=1.5)
    if i == 4: S.drops(d, PCX, PCY - 40, rt - 2.3, 44, spread=2.2); S.drops(d, PCX, PCY - 40, rt - 2.45, 30, seed=3, spread=1.8)
    if (i == 0 or i == 1) and u > AIR: S.drops(d, KX1, FLOOR, -1, 1)
    # ---- texts
    if t < R0:
        B.rainbow_text(d, W / 2, 150, "PUDDLE JUMP!", 130, max(0.92, pop(t, 0.3)))
        if rt > 2.35: B.big_text(d, (W / 2, 620), "SPLASH!", 170, (40, 130, 240), pop(rt - 2.35, 0.2) * (1 + 0.05 * math.sin(t * 14)))
        return img
    if ending:
        te = t - T_END
        B.rainbow_text(d, W / 2, 220, "Can YOU jump?", 110, pop(te, 0.3))
        B.subscribe_button(d, W / 2, 420, pop(te - 0.6, 0.4)); K.confetti(d, W / 2, 500, te, 50, seed=5, spread=1.5)
        return img
    for j in range(5):
        x = 70 + j * 50; d.ellipse([x - 18, 70, x + 18, 106], fill=(60, 150, 240) if j <= i else (255, 255, 255), outline=OUTL, width=4)
    head = ["Small puddle!", "BIGGER puddle!", "Froggy's turn!", "Can you say JUMP?", "Papa's turn!"][i]
    hc = [(45, 110, 230), (45, 110, 230), (60, 170, 70), (232, 52, 52), (150, 70, 200)][i]
    if rt < JUMP - 0.2: B.big_text(d, (W / 2, 230), head, 96 if i != 3 else 84, hc, pop(rt - 0.1, 0.25))
    if i < 4 and 0.4 < rt < JUMP - 0.2 and i != 2: B.bubble(d, W / 2, 400, "Ready...", (45, 110, 230), pop(rt - 0.4, 0.2) * 0.9)
    if i == 3 and 0.3 < rt < 1.3: B.bubble(d, W / 2, 400, "1, 2, 3...", (232, 52, 52), pop(rt - 0.3, 0.2) * 0.9)
    if JUMP - 0.2 <= rt < JUMP + 0.9 and i != 4:
        B.big_text(d, (W / 2, 300), "JUMP!" if i != 3 else "SUPER JUMP!", 160 if i != 3 else 130, B.RAINBOW[int(t * 6) % 6], pop(rt - JUMP + 0.2, 0.15))
    after = rt - (JUMP + AIR)
    if i in (0, 1) and after > 0.1:
        B.bubble(d, KX1 - 140, 760, "Easy!" if i == 0 else "Phew!", (45, 110, 230), pop(after - 0.1, 0.2) * 0.95)
    if i == 2 and u > 0.75: B.big_text(d, (W / 2, 640), "SPLASH!", 150, (40, 130, 240), pop(u - 0.75, 0.2))
    if i == 2 and u > 1.1: B.bubble(d, KX0 + 160, 820, "FROGGY!", (60, 170, 70), pop(u - 1.1, 0.2) * 0.9)
    if i == 3 and 0.5 < u < 1.7: B.big_text(d, (W / 2, 520), "WHEEE!", 130, (255, 140, 40), pop(u - 0.5, 0.2))
    if i == 3 and u > 2.3: B.bubble(d, KX1 - 160, 760, "So HIGH!", (232, 52, 52), pop(u - 2.3, 0.2) * 0.9)
    if i == 4:
        if 0.4 < rt < 1.5: B.bubble(d, PBX - 60, 600, "Watch this!", (150, 70, 200), pop(rt - 0.4, 0.2) * 0.9)
        if rt > 2.35: B.big_text(d, (W / 2, 640), "SPLASH!", 180, (40, 130, 240), pop(rt - 2.35, 0.2) * (1 + 0.05 * math.sin(t * 14)))
    return img

if __name__ == "__main__":
    print("TOTAL", TOTAL)
    K.main(sys.modules[__name__], "shorts_puddle_jump", (W, H), lufs=-15)
