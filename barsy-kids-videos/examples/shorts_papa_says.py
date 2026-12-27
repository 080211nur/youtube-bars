"""Shorts 9:16 ~28 s: PAPA SAYS! — an original "Simon says" style game. Papa gives the orders:
HANDS UP! JUMP! SPIN! WIGGLE! ... then the trick: "TOUCH YOUR NOSE!" (no "Papa says") — Barsy and Froggy don't move,
but PAPA touches his own nose -> "PAPA, YOU'RE OUT!" (buzzer, blush, giggles). "Did YOU touch your nose?" + subscribe end."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1080, 1920
FLOOR = 1740
PX, KX, FX = 560, 240, 860
PS, KS, FS = 0.92, 0.82, 0.82
BPM = 120; BEAT = 60 / BPM
R0 = 2.4; RL = 3.6
CMDS = [("HANDS UP!", "up", True), ("JUMP!", "jump", True), ("SPIN AROUND!", "spin", True), ("WIGGLE WIGGLE!", "wiggle", True),
        ("TOUCH YOUR NOSE!", "nose", False)]
TRICK_LEN = 5.2
T_ROUNDS = R0 + 4 * RL + TRICK_LEN
ASK = T_ROUNDS; ASK_LEN = 2.6
SUBT = ASK + ASK_LEN; TOTAL = SUBT + 3.8

def round_at(t):
    if t < R0 or t >= T_ROUNDS: return None, 0
    i = int((t - R0) / RL)
    if i >= 4: return 4, t - R0 - 4 * RL
    return i, t - R0 - i * RL

def papa_talk(n, seed):
    vs = ["a", "o", "e", "a", "u", "a", "i", "o"]
    return K.word([(k / (n - 1), vs[(k + seed) % 8]) for k in range(n)], [(0, 200), (0.5, 250), (1, 215)], 0.22 * n, 0.55, seed)

def build_audio(path):
    mix = B.Mixer(TOTAL)
    # hook: the nose trick -> buzzer + giggles
    S.hit(mix, 0.0); mix.add(0.0, S.honk(170, 0.6, 0.5)); mix.gong(0.02, 0.22)
    mix.add(0.35, K.word([(0, "o"), (0.5, "o"), (1, "u")], [(0, 260), (0.5, 200), (1, 170)], 0.55, 0.6, 9), 0.95, mouth="papa")
    K.groove(mix, 0.8, R0, BEAT, ["C", "G"], gain=0.7)
    mix.add(0.95, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); mix.boing(1.1, 0.3); mix.boing(1.45, 0.3)
    mix.chime(R0 - 0.5, (523.25, 659.25, 783.99), 0.08)
    for i in range(4):
        a = R0 + i * RL
        K.groove(mix, a, a + RL, BEAT, [["C", "G"], ["F", "C"], ["G", "Am"], ["F", "G"]][i], "bouncy", 0.85)
        mix.add(a + 0.1, papa_talk(5, i), 0.95, mouth="papa")           # "Papa says: ...!"
        mix.add(a + 1.25, papa_talk(3, i + 3), 0.95, mouth="papa")
        b = a + 1.9; kind = CMDS[i][1]
        if kind == "up": mix.pop(b, 0.5); mix.add(b + 0.1, B.word_yay(), 0.9, mouth="kid"); mix.chime(b + 0.3)
        if kind == "jump":
            for k in range(3): mix.boing(b + k * 0.5, 0.35)
            mix.add(b + 0.2, B.word_wee(), 0.8, mouth="kid")
        if kind == "spin": mix.add(b, S.whoosh(0.7, 0.5)); mix.add(b + 0.7, S.whoosh(0.6, 0.4, False)); mix.add(b + 0.4, B.word_wee(), 0.8, mouth="kid")
        if kind == "wiggle": mix.add(b, S.whistle_slide(500, 1300, 0.4)); mix.add(b + 0.45, S.whistle_slide(1300, 500, 0.4)); mix.add(b + 0.9, B.word_hey(), 0.9, mouth="kid")
    a = R0 + 4 * RL
    K.groove(mix, a, a + 1.6, BEAT, ["C", "G"], "bouncy", 0.85)
    mix.add(a + 0.15, papa_talk(4, 7), 1.0, mouth="papa")             # "TOUCH YOUR NOSE!"
    mix.riser(a + 1.0, 0.9); mix.add(a + 1.0, S.whistle_slide(1600, 1700, 0.3, 0.06))
    mix.add(a + 2.0, S.honk(170, 0.7, 0.5)); mix.gong(a + 2.05, 0.25)
    mix.add(a + 2.4, K.word([(0, "o"), (0.5, "o"), (1, "u")], [(0, 260), (0.5, 200), (1, 170)], 0.6, 0.6, 9), 0.95, mouth="papa")   # "oh-oh!"
    mix.add(a + 3.1, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); mix.boing(a + 3.2, 0.3); mix.boing(a + 3.6, 0.3)
    K.groove(mix, a + 2.9, SUBT, BEAT, ["C", "F", "G", "C"], "bouncy", 0.75)
    mix.add(ASK + 0.3, B.word_hey(), 0.8, mouth="kid")
    K.groove(mix, SUBT, TOTAL, BEAT, ["F", "G", "C"], "bouncy", 0.6); S.short_sub_sfx(mix, SUBT)
    return mix.save(path)

MOUTH = {}

def make_bg():
    img = B.gradient(W, H, (120, 205, 255), (200, 240, 255)); d = ImageDraw.Draw(img)
    K.sun(d, 900, 200, 80, 0.0)
    K.cloud(d, 220, 260, 1.0); K.cloud(d, 620, 380, 0.7)
    d.rectangle([0, 1180, W, H], fill=(120, 200, 95)); K.grass(d, W, 1180, 0.0)
    K.flowers(d, W, 1230, 1400, seed=3, n=14)
    # game-show podium for Papa
    d.rounded_rectangle([PX - 230, PFEET, PX + 230, FLOOR + 20], 24, fill=(255, 190, 70), outline=OUTL, width=8)
    d.rectangle([PX - 230, PFEET, PX + 230, PFEET + 40], fill=(232, 52, 52), outline=OUTL, width=6)
    for k in range(7): B.star(d, PX - 195 + k * 65, PFEET + 20, 14, (255, 240, 120))
    B.big_text(d, (PX, PFEET + 150), "PAPA", 96, (232, 52, 52)); B.big_text(d, (PX, PFEET + 260), "SAYS", 96, (45, 110, 230))
    return img
PFEET = 1310
BG = make_bg()

def pose(kind, cmd, u, t, k):
    """returns dy, arm, arm_l, tilt, mirror, frog_rot for an action that started at u=0"""
    dy, arm, arm_l, tilt, mir, rot = 0, 25, -28, 0, kind == "kid", 0
    if u < 0: return dy, arm, arm_l, tilt, mir, rot
    if cmd == "up": arm, arm_l = 165, -165; dy = 20 * abs(math.sin(u * 6))
    if cmd == "jump":
        ph = (u + k * 0.12) % 0.5; dy = 230 * math.sin(math.pi * ph / 0.5) if u < 1.5 else 0
        arm, arm_l = 140, -140; rot = 0
    if cmd == "spin":
        ph = clamp(u / 1.3); mir = (int(ph * 6) % 2 == 0) != (kind == "kid"); dy = 60 * math.sin(math.pi * ph)
        tilt = 10 * math.sin(ph * 12); rot = 360 * ease(ph); arm, arm_l = 120, -120
    if cmd == "wiggle": tilt = 16 * math.sin(u * 16 + k); arm, arm_l = 90 + 40 * math.sin(u * 16), -90 - 40 * math.sin(u * 16); dy = 15 * abs(math.sin(u * 8))
    return dy, arm, arm_l, tilt, mir, rot

def paw(d, x, y, s=1.0):
    """a clear PAW: big pad + 4 toe beans above it (reads as a paw, not a snout)."""
    d.ellipse([x - 62 * s, y - 50 * s, x + 62 * s, y + 56 * s], fill=(250, 250, 252), outline=OUTL, width=6)
    d.ellipse([x - 30 * s, y - 2 * s, x + 30 * s, y + 38 * s], fill=(255, 160, 185))
    for j, (ox, oy) in enumerate([(-42, -22), (-15, -36), (15, -36), (42, -22)]):
        d.ellipse([x + (ox - 12) * s, y + (oy - 12) * s, x + (ox + 12) * s, y + (oy + 12) * s], fill=(255, 160, 185))

def draw_scene(img, t, ri, rt, hook=False):
    km = B.mouth_at(MOUTH.get("kid"), t); pm = B.mouth_at(MOUTH.get("papa"), t)
    d = ImageDraw.Draw(img)
    trick = ri == 4
    out = trick and rt > 2.0
    act_u = rt - 1.9 if (ri is not None and not trick) else -1
    cmd = CMDS[ri][1] if ri is not None and not trick else None
    # Papa (leader) - does the moves too
    if trick:
        nose = clamp((rt - 1.0) / 0.35)
        pdy = 0
        B.put(img, "papa", PS, PX, PFEET, arm=25 + 125 * nose, arm_l=-28, mouth=max(pm, 0.9 if 2.0 < rt < 2.4 else 0), laugh=rt > 3.4 and pm < 0.2,
              brows=1 if 2.0 < rt < 3.4 else 0, look=(0, 14) if 1.2 < rt < 3.4 else (14, 0)); d = ImageDraw.Draw(img)
        hx, hy = PX, B.head_y(PS, PFEET)
        if nose > 0.05: paw(d, hx + 18 + 200 * (1 - nose), hy + 50 + 120 * (1 - nose), 0.85)
        if out:
            for j, (bx, by) in enumerate([(-95, 60), (110, 60)]): d.ellipse([hx + bx - 40, hy + by - 22, hx + bx + 40, hy + by + 22], fill=(255, 120, 140))
            if rt < 3.4:
                for j in range(5): a = t * 6 + j * 1.26; B.star(d, hx + 150 * math.cos(a), hy - 200 + 30 * math.sin(a), 18, (255, 220, 60))
    else:
        dy, arm, arm_l, tilt, mir, rot = pose("papa", cmd, act_u, t, 0)
        if ri is not None and rt < 1.9: arm, arm_l = 150, -40     # pointing up while giving the order
        B.put(img, "papa", PS, PX, PFEET - dy, arm=arm, arm_l=arm_l, tilt=tilt, mirror=False, mouth=pm, laugh=act_u > 0.3 and pm < 0.2, look=(14, 0))
        d = ImageDraw.Draw(img)
    # Barsy + Froggy
    for k, (kind, x, s) in enumerate([("kid", KX, KS), ("frog", FX, FS)]):
        if trick:
            dy = 0; arm, arm_l, tilt, mir, rot = 25, -28, 0, kind == "kid", 0
            if rt > 3.0: dy = 40 * abs(math.sin((rt - 3.0) * 7 + k)); arm, arm_l = 150, -150
        else:
            dy, arm, arm_l, tilt, mir, rot = pose(kind, cmd, act_u - 0.15 * (k + 1), t, k + 1)
        if kind == "frog":
            K.frog(img, x, FLOOR - dy, s, rot if not trick else 8 * math.sin(t * 5) * (rt > 3.0)); d = ImageDraw.Draw(img); continue
        frozen = trick and 1.0 < rt < 3.0
        B.put(img, "kid", s, x, FLOOR - dy, arm=arm, arm_l=arm_l, tilt=tilt, mirror=mir, mouth=km, puff=frozen,
              laugh=(act_u > 0.2 or rt > 3.0) and km < 0.2, look=(-14, 0) if trick else (0, 0)); d = ImageDraw.Draw(img)
    return img, d

def frame(t):
    img = BG.copy()
    ri, rt = round_at(t)
    if t < R0:
        # hook: the trick ending, sped up
        img, d = draw_scene(img, t, 4, 2.05 + t)
        img = S.hook_cam(img, t, PX, B.head_y(PS, PFEET) + 60, 2.0, 0.75, 0.6); d = ImageDraw.Draw(img)
        S.stamp(d, (W / 2, 300), "YOU'RE OUT!", 135, (232, 52, 52), t + 0.1)
        if t > 1.0: B.rainbow_text(d, W / 2, 130, "PAPA SAYS!", 120, pop(t - 1.0, 0.3))
        if t > 1.35: B.bubble(d, W / 2, 500, "Can YOU beat Papa?", (45, 110, 230), pop(t - 1.35, 0.25))
        return img
    if ri is not None:
        img, d = draw_scene(img, t, ri, rt)
        for j in range(5):
            x = 70 + j * 56; d.ellipse([x - 20, 70, x + 20, 110], fill=(255, 215, 60) if j <= ri else (255, 255, 255), outline=OUTL, width=4)
        if ri < 4:
            txt, _, ps = CMDS[ri]
            if rt < 3.3:
                B.big_text(d, (W / 2, 250), "Papa says:", 96, (45, 110, 230), pop(rt, 0.25))
                if rt > 0.9: B.big_text(d, (W / 2, 400), txt, 132 if len(txt) < 11 else 112, B.RAINBOW[(ri * 2) % 6], pop(rt - 0.9, 0.25) * (1 + 0.05 * math.sin(t * 10)))
            if rt > 2.3: B.bubble(d, 800, 620, ["Up up up!", "Boing boing!", "Wheee!", "Wiggle!"][ri], (232, 52, 52), pop(rt - 2.3, 0.25) * 0.8)
        else:
            if rt < 2.0:
                sh = 6 * math.sin(t * 40) if rt > 0.6 else 0
                B.big_text(d, (W / 2 + sh, 330), "TOUCH YOUR NOSE!", 112, (232, 52, 52), pop(rt, 0.25))
            if 1.1 < rt < 2.0: B.bubble(d, 780, 560, "He didn't say", (45, 110, 230), pop(rt - 1.1, 0.25) * 0.75); B.bubble(d, 780, 690, "PAPA SAYS!", (232, 52, 52), pop(rt - 1.3, 0.25) * 0.8)
            if rt > 2.0:
                B.big_text(d, (W / 2, 300), "PAPA,", 130, (232, 52, 52), pop(rt - 2.0, 0.2))
                B.big_text(d, (W / 2, 450), "YOU'RE OUT!", 140, (232, 52, 52), pop(rt - 2.15, 0.2) * (1 + 0.05 * math.sin(t * 9)))
            if rt > 3.0: K.confetti(d, W / 2, 600, rt - 3.0, 40, seed=6, spread=1.4)
        return img
    if t < SUBT:
        img, d = draw_scene(img, t, None, 0)
        te = t - ASK
        B.big_text(d, (W / 2, 300), "Did YOU touch", 112, (45, 110, 230), pop(te, 0.3))
        B.big_text(d, (W / 2, 440), "your nose?", 120, (232, 52, 52), pop(te - 0.2, 0.3) * (1 + 0.05 * math.sin(t * 8)))
        return img
    img, d = draw_scene(img, t, None, 0)
    S.short_sub_end(img, d, W, H, t - SUBT)
    return img

# ---------------- cover (1080x1920) ----------------
def thumbnail(path):
    path = os.path.join(os.path.dirname(path), "cover_shorts_papa_says.jpg")
    img = S.burst(W, H, (120, 220, 90), (200, 250, 140), W / 2, 1050, 24); d = ImageDraw.Draw(img)
    # Papa huge, touching nose, blushing
    s = 1.55; feet = 1950; hx = W / 2 - 40; hy = B.head_y(s, feet)
    S.sticker(img, "papa", s, hx, feet, 16, arm=150, arm_l=-28, mouth=0.9, brows=1, look=(10, -4)); d = ImageDraw.Draw(img)
    paw(d, hx + 14, hy + 130, 1.6)
    for bx in (-170, 190): d.ellipse([bx + hx - 66, hy + 110 - 36, bx + hx + 66, hy + 110 + 36], fill=(255, 120, 140))
    for j in range(6): a = j * 1.05; B.star(d, hx + 330 * math.cos(a), hy - 380 + 50 * math.sin(a), 30, B.RAINBOW[j])
    S.ring(d, hx + 14, hy + 130, 150, (232, 52, 52), 18)
    # Barsy laughing, bottom-right corner + Froggy
    S.sticker(img, "kid", 0.95, 880, 1990, 12, laugh=True, arm=160, arm_l=-150, mirror=True)
    S.frog_sticker(img, 150, 1900, 0.75, -12)
    d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 190), "PAPA SAYS...", 150, (255, 255, 255))
    B.big_text(d, (W / 2, 370), "YOU'RE OUT!", 165, (232, 52, 52))
    B.bubble(d, 820, 640, "OOPS!", (232, 52, 52), 1.25)
    S.arrow(d, 70, 820, hx - 165, hy + 120, (255, 220, 40), 40)
    img = B.cinematic(img, vignette=0.06); img.save(path, quality=93)
    img.resize((180, 320)).save(path.replace(".jpg", "_small.png"))

if __name__ == "__main__":
    print("TOTAL", TOTAL)
    K.main(sys.modules[__name__], "shorts_papa_says", (W, H), lufs=-15)
