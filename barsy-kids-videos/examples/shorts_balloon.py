"""Shorts 9:16 ~30 s: BIGGER... BIGGER... POP! — Papa blows balloons. Red one grows and POPS in his face (messy fur),
blue one lifts Barsy up into the sky (Wheee!) until Papa pulls him back, GIANT green one... POP — Froggy was inside! Original."""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1080, 1920
FLOOR = 1760
PX, PS = 300, 0.8                  # Papa
KX, KS = 860, 0.62                 # Barsy
R1 = dict(col=(232, 52, 52), a=2.0, blows=[2.4, 3.5, 4.6, 5.7], pop=7.0, end=9.2)
R2 = dict(col=(45, 110, 230), a=9.2, blows=[9.6, 10.6], give=11.8, lift=12.4, pull=15.8, end=17.6)
R3 = dict(col=(60, 185, 80), a=17.6, blows=[18.0, 18.8, 19.6, 20.4, 21.2], pop=23.4, end=26.6)
T_END = R3["end"]; TOTAL = T_END + 3.2

def build_audio(path):
    mix = B.Mixer(TOTAL)
    for k in range(14): mix.snare(0.1 + k * 0.08, 0.04 + 0.01 * k)
    mix.sweep(0.2, 1.4, 300, 700, 0.1); mix.add(0.5, B.word_wow(), 0.7, mouth="kid")
    K.groove(mix, 1.9, T_END, 0.45, ["C", "G", "Am", "F"], "bouncy", 0.6)
    for R, n0 in ((R1, 0), (R2, 2), (R3, 4)):
        for i, b in enumerate(R["blows"]):
            mix.sweep(b, 0.55, 180 + 60 * (i + n0), 420 + 90 * (i + n0), 0.12)   # inflate
            mix.tone(b + 0.6, K.NOTE[["C5", "E5", "G5", "C6", "E6"][min(i, 4)]], 0.25, 0.08, "pluck")
    mix.add(R1["blows"][1] + 0.6, K.word([(0, "i"), (1, "e")], [(0, 520), (1, 680)], 0.4, 0.45, 3), 0.8, mouth="kid")  # "Bigger!"
    for k in range(8): mix.snare(R1["pop"] - 0.8 + k * 0.1, 0.05 + 0.02 * k)
    mix.pop(R1["pop"], 1.0); mix.poof(R1["pop"] + 0.02, 0.6); mix.boing(R1["pop"] + 0.4, 0.25)
    mix.add(R1["pop"] + 0.9, B.load_clip("ha_ha_ha"), 0.9, mouth="kid")
    mix.chime(R2["give"], (783.99, 1046.5, 1318.5), 0.09)
    mix.sweep(R2["lift"], 2.0, 400, 1400, 0.08); mix.add(R2["lift"] + 0.2, B.word_wee(), 0.9, mouth="kid")
    mix.add(R2["lift"] + 1.6, B.word_wee(), 0.7, mouth="kid")
    mix.sweep(R2["pull"], 0.6, 1200, 300, 0.12); mix.boing(R2["pull"] + 0.7, 0.3); mix.add(R2["pull"] + 0.9, B.word_yay(), 0.8, mouth="kid")
    mix.tone(R3["blows"][-1] + 0.5, 55.0, 1.6, 0.2, "bass")
    for k in range(16): mix.snare(R3["pop"] - 1.6 + k * 0.1, 0.04 + 0.015 * k)
    mix.pop(R3["pop"], 1.0); mix.thud(R3["pop"] + 0.02, 0.5); mix.poof(R3["pop"] + 0.05, 0.7)
    mix.boing(R3["pop"] + 0.5, 0.35); mix.chime(R3["pop"] + 0.6, (1046.5, 1318.5, 1568.0, 2093.0), 0.1)
    mix.add(R3["pop"] + 1.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    te = T_END
    for b in range(int((TOTAL - te) / 0.5)): mix.kick(te + b * 0.5, 0.45); mix.hat(te + b * 0.5 + 0.25)
    mix.chime(te + 0.05, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.1)
    for k in range(6): mix.clap(te + 0.6 + k * 0.2, 0.3)
    return mix.save(path)

MOUTH = {}

def make_bg():
    img = B.gradient(W, H, (255, 200, 225), (255, 240, 220)); d = ImageDraw.Draw(img)
    for k in range(12):   # party bunting
        x = k * 100; d.polygon([(x, 120), (x + 90, 120), (x + 45, 200)], fill=B.RAINBOW[k % 6], outline=OUTL)
    d.line([(0, 120), (W, 120)], fill=OUTL, width=5)
    d.rectangle([0, FLOOR, W, H], fill=(190, 140, 100)); d.line([(0, FLOOR), (W, FLOOR)], fill=OUTL, width=6)
    for x in range(0, W, 120): d.line([(x, FLOOR), (x - 40, H)], fill=(170, 120, 85), width=4)
    return img
BG = make_bg()

def balloon(img, x, y, r, col, ang=0.0, string_to=None, shine=True):
    """balloon centred at (x,y), radius r; rotated by ang deg; knot at its bottom; optional string to a point."""
    if r < 4: return
    S = int(r * 2.6) + 40; L = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(L); c = S / 2
    d.ellipse([c - r, c - r * 1.15, c + r, c + r * 1.05], fill=col, outline=OUTL, width=max(3, int(r * 0.03)))
    d.polygon([(c - r * 0.1, c + r * 1.03), (c + r * 0.1, c + r * 1.03), (c, c + r * 0.92)], fill=col)
    d.polygon([(c - r * 0.12, c + r * 1.16), (c + r * 0.12, c + r * 1.16), (c, c + r * 1.02)], fill=col, outline=OUTL)
    if shine: d.ellipse([c - r * 0.6, c - r * 0.8, c - r * 0.25, c - r * 0.3], fill=(255, 255, 255, 170))
    L = L.rotate(ang, resample=Image.BICUBIC)
    img.alpha_composite(L, (int(x - c), int(y - c)))
    if string_to:
        a = math.radians(-ang); kx, ky = x + math.sin(-a) * -r * 1.16 * -1, y + math.cos(a) * r * 1.16
        d2 = ImageDraw.Draw(img); mx = (kx + string_to[0]) / 2 + 30
        d2.line([(kx, ky), (mx, (ky + string_to[1]) / 2), string_to], fill=OUTL, width=4)

def burst(d, x, y, tt, r, col):
    if tt < 0 or tt > 0.6: return
    k = tt / 0.6
    for i in range(14):
        a = i * math.pi / 7; r0, r1 = r * (0.4 + 0.9 * k), r * (0.7 + 1.1 * k)
        d.line([(x + r0 * math.cos(a), y + r0 * math.sin(a)), (x + r1 * math.cos(a), y + r1 * math.sin(a))], fill=col, width=int(16 * (1 - k)) + 3)
    for i in range(10):
        a = i * 0.63 + 0.3; R = r * (0.5 + 1.5 * k)
        d.polygon([(x + R * math.cos(a), y + R * math.sin(a)), (x + R * math.cos(a) + 30, y + R * math.sin(a) + 10), (x + R * math.cos(a) + 8, y + R * math.sin(a) + 34)], fill=col, outline=OUTL)

def size_after(blows, t, step, r0=30):
    r = r0
    for i, b in enumerate(blows):
        r += step * (i + 1) * ease(clamp((t - b) / 0.55))
    return r

def frame(t):
    img = BG.copy().convert("RGBA"); d = ImageDraw.Draw(img)
    km = B.mouth_at(MOUTH.get("kid"), t)
    phy = B.head_y(PS, FLOOR + 20); mouth = (PX + 10, phy + 95)
    blowing = any(b - 0.05 <= t < b + 0.6 for b in R1["blows"] + R2["blows"] + R3["blows"])
    messy = R1["pop"] <= t < R2["a"] + 1.0
    papa_kw = dict(arm=60, arm_l=-150 if blowing else -40, puff=blowing, eyes="half" if messy else "normal", brows=1 if messy else 0,
                   mouth=0.0 if blowing else (0.7 if messy and t < R1["pop"] + 0.8 else 0), laugh=(R3["pop"] + 1.4 < t))
    kid_feet = FLOOR + 20; kx = KX; kid_kw = dict(arm=40, arm_l=-40, mouth=km)
    over = []   # things drawn after characters
    # ---- hook ----
    if t < R1["a"]:
        r = 300 + 25 * math.sin(t * 9) + 60 * t
        B.put(img, "papa", PS, PX, FLOOR + 20, **dict(papa_kw, puff=True, arm_l=-150)); d = ImageDraw.Draw(img)
        balloon(img, 640, 820, r, (232, 52, 52), -20)
        kid_kw.update(arm=150, arm_l=-150, mouth=max(km, 0.8))
        d = ImageDraw.Draw(img)
        B.big_text(d, (W / 2, 300), "Will it POP?!", 120, (232, 52, 52), pop(t, 0.3))
    # ---- round 1: red balloon pops ----
    elif t < R1["end"]:
        B.put(img, "papa", PS, PX, FLOOR + 20, **papa_kw)
        r = size_after(R1["blows"], t, 26) + (8 * math.sin(t * 14) if t > R1["blows"][-1] + 0.6 else 0)
        if t < R1["pop"]:
            balloon(img, mouth[0] + 60 + r * 0.8, mouth[1] - 40 - r * 0.85, r, R1["col"], -35)
        else:
            d = ImageDraw.Draw(img); burst(d, mouth[0] + 200, mouth[1] - 100, t - R1["pop"], 300, R1["col"])
            K.confetti(d, mouth[0] + 200, mouth[1] - 100, t - R1["pop"], 30, seed=4)
            if t > R1["pop"] + 0.15:   # messy fur tufts
                for k in range(7):
                    a = math.pi + k * math.pi / 6; hx, hy = PX + 150 * math.cos(a), phy - 30 + 150 * math.sin(a)
                    d.line([(hx, hy), (hx + 40 * math.cos(a), hy + 40 * math.sin(a))], fill=(150, 150, 160), width=10)
        d = ImageDraw.Draw(img)
        if t < R1["pop"]:
            if t > R1["blows"][1] + 0.6: kid_kw.update(arm=150, arm_l=-150)
            if t > R1["blows"][1] + 0.6: over.append(lambda d: B.bubble(d, 820, 960, "Bigger!", (232, 52, 52), pop(t - R1["blows"][1] - 0.6, 0.25) * 0.9))
            B.big_text(d, (W / 2, 300), "Bigger... bigger...", 96, (45, 110, 230), pop(t - R1["a"], 0.3))
        else:
            B.big_text(d, (W / 2, 300), "POP!", 200, (232, 52, 52), pop(t - R1["pop"], 0.25))
            if t > R1["pop"] + 0.9: kid_kw.update(laugh=True); over.append(lambda d: B.bubble(d, 820, 960, "Ha ha ha!", (45, 110, 230), pop(t - R1["pop"] - 0.9, 0.25) * 0.9))
    # ---- round 2: blue balloon lifts Barsy ----
    elif t < R2["end"]:
        r = size_after(R2["blows"], t, 45)
        give = ease(clamp((t - R2["give"]) / 0.5))
        if t < R2["lift"]:
            lift = 0
        elif t < R2["pull"]:
            lift = 700 * ease(clamp((t - R2["lift"]) / 2.4))
        else:
            lift = 700 * (1 - ease(clamp((t - R2["pull"]) / 0.8)))
        kid_feet = FLOOR + 20 - lift + (10 * math.sin(t * 5) if lift > 20 else 0)
        kx = KX - 120 * give
        pull = t >= R2["pull"] - 0.4
        papa_kw.update(arm=150 if pull or (R2["give"] <= t < R2["lift"]) else 60, arm_l=-150 if (blowing or pull) else -40)
        B.put(img, "papa", PS, PX + (120 if pull else 0), FLOOR + 20 - (60 * math.sin(math.pi * clamp((t - R2["pull"] + 0.4) / 0.5)) if pull and t < R2["pull"] + 0.1 else 0), **papa_kw)
        kid_kw.update(arm=165 if t >= R2["give"] else 40, mouth=max(km, 0.6 if lift > 50 else 0), laugh=lift > 50)
        if t < R2["give"]:
            balloon(img, mouth[0] + 60 + r * 0.8, mouth[1] - 40 - r * 0.85, r, R2["col"], -35)
        else:
            khy = B.head_y(KS, kid_feet); hand = (kx + 120, khy - 160)
            if t < R2["give"] + 0.5:
                hand = (mouth[0] + 200 + (hand[0] - mouth[0] - 200) * give, mouth[1] - 200 + (hand[1] - mouth[1] + 200) * give)
            over.append(lambda d, hand=hand, r=r: None)
            balloon(img, hand[0] + 20, hand[1] - r * 1.3 - 60 - 10 * math.sin(t * 3), r, R2["col"], 5 * math.sin(t * 2), string_to=hand)
        d = ImageDraw.Draw(img)
        if t >= R2["lift"] and t < R2["pull"]: B.big_text(d, (W / 2, 300), "Wheee!", 150, (45, 110, 230), pop(t - R2["lift"], 0.3))
        elif t >= R2["pull"]: B.big_text(d, (W / 2, 300), "Got you!", 130, (60, 185, 80), pop(t - R2["pull"], 0.3))
        else: B.big_text(d, (W / 2, 300), "A blue one!", 110, (45, 110, 230), pop(t - R2["a"], 0.3))
        if pull and t < R2["end"]:  # Papa's paw on the string
            d.line([(PX + 120 + 150, B.head_y(PS, FLOOR + 20) - 200), (kx + 120, B.head_y(KS, kid_feet) - 160)], fill=OUTL, width=4)
    # ---- round 3: GIANT green balloon - Froggy inside ----
    elif t < R3["end"]:
        r = min(400, size_after(R3["blows"], t, 30)) + (14 * math.sin(t * 18) * clamp((t - R3["blows"][-1] - 0.5)) if t < R3["pop"] else 0)
        B.put(img, "papa", PS, PX, FLOOR + 20, **dict(papa_kw, eyes="normal", brows=0))
        scared = R3["blows"][-1] + 0.6 < t < R3["pop"]
        kid_kw.update(arm=170 if scared else 40, arm_l=-170 if scared else -40, mouth=max(km, 0.5 if scared else 0), brows=1 if scared else 0)
        if t < R3["pop"]:
            cx = min(mouth[0] + 60 + r * 0.8, 540); cy = min(mouth[1] - 40 - r * 0.85, 1000)
            balloon(img, cx, cy, r, R3["col"], -25 if r < 250 else -10)
        else:
            tt = t - R3["pop"]; d = ImageDraw.Draw(img)
            burst(d, 560, 820, tt, 420, R3["col"]); K.confetti(d, 560, 820, tt, 40, seed=9, spread=1.3)
            u = clamp(tt / 1.0); fy = 1000 + (FLOOR + 20 - 1000) * u * u - 260 * math.sin(math.pi * u)
            K.frog(img, 580, fy, 1.2, 360 * u if tt < 1 else 0)
            d = ImageDraw.Draw(img)
            over.append(lambda d: B.bubble(d, 580, 1180, "Hi!", (60, 185, 80), pop(tt - 1.1, 0.25) * 1.0))
            if tt > 1.4: kid_kw.update(laugh=True)
        d = ImageDraw.Draw(img)
        if t < R3["pop"]: B.big_text(d, (W / 2, 300), "BIGGER!!" if t < R3["blows"][-1] + 0.6 else "Uh-oh...", 140, (232, 52, 52), pop(t - R3["a"], 0.3))
        else: B.big_text(d, (W / 2, 300), "Froggy was inside!", 92, (60, 185, 80), pop(t - R3["pop"], 0.3))
    # Barsy
    if t < T_END:
        B.put(img, "kid", KS, kx, kid_feet, **kid_kw)
        d = ImageDraw.Draw(img)
        for f in over: f(d)
    else:
        te = t - T_END
        for j in range(6):
            x = 150 + j * 156; y = 1020 + 30 * math.sin(te * 3 + j) - 40 * te
            balloon(img, x, y, 90, B.RAINBOW[j], 8 * math.sin(te * 2 + j), string_to=(x, y + 250))
        B.put(img, "papa", 0.62, 330, FLOOR + 20, arm=150, arm_l=-150, laugh=True)
        B.put(img, "kid", 0.55, 720, FLOOR + 20 - abs(math.sin(te * 6)) * 40, arm=150, arm_l=-150, laugh=True)
        K.frog(img, 540, FLOOR + 20, 0.5)
        d = ImageDraw.Draw(img)
        B.rainbow_text(d, W / 2, 330, "One more?", 130, pop(te, 0.3))
        B.subscribe_button(d, W / 2, 560, pop(te - 0.6, 0.4))
    return img.convert("RGB")

if __name__ == "__main__":
    print("TOTAL", TOTAL)
    K.main(sys.modules[__name__], "shorts_bigger_bigger_pop", (W, H), lufs=-15)
