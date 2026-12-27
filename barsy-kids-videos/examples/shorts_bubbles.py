"""Shorts 9:16 ~29 s: POP & COUNT — Barsy jumps and pops bubbles 1..9 (big numbers, rising chime scale),
bubble number TEN is a giant one with PAPA floating inside... POP! Papa drops - OOF! - ha ha ha. Original."""
import math, os, sys, random
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1080, 1920
FLOOR = 1760
POP0, GAP = 3.0, 1.75
POPS = [POP0 + i * GAP for i in range(9)]          # bubbles 1..9
BIG_IN, BIG_POP = POPS[-1] + 1.0, POPS[-1] + 3.2  # giant bubble with Papa comes down, then pops
LAND = BIG_POP + 0.75
T_END = LAND + 3.6; TOTAL = T_END + 3.2
SCALE = ["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6", "D6", "E6"]
rnd = random.Random(11)
BUB = [dict(x=rnd.uniform(200, 880), y=rnd.uniform(480, 940), r=rnd.uniform(100, 130), ph=rnd.uniform(0, 6)) for _ in range(9)]
TARGET_Y = 860

def build_audio(path):
    mix = B.Mixer(TOTAL)
    mix.add(0.15, B.word_wow(), 0.9, mouth="kid"); mix.boing(0.9, 0.25); mix.boing(1.5, 0.2)
    K.groove(mix, 2.2, BIG_IN, 0.4375, ["C", "F", "G", "C"], "bouncy", 0.8)
    for i, t in enumerate(POPS):
        mix.sweep(t - 0.35, 0.3, 300, 900, 0.08)            # jump
        mix.pop(t, 0.6); mix.tone(t + 0.02, K.NOTE[SCALE[i]], 0.5, 0.16, "glock")
        if i in (2, 5, 8): mix.add(t + 0.35, B.word_yay(), 0.7, mouth="kid")
    mix.riser(BIG_IN, 2.0, 0.2); mix.tone(BIG_IN, 98.0, 2.0, 0.18, "bass")
    mix.sweep(BIG_POP - 0.35, 0.3, 300, 900, 0.1)
    mix.pop(BIG_POP, 0.9); mix.poof(BIG_POP + 0.02, 0.5); mix.tone(BIG_POP + 0.02, K.NOTE[SCALE[9]], 0.8, 0.2, "glock")
    mix.sweep(BIG_POP + 0.1, 0.6, 1200, 250, 0.15)
    mix.thud(LAND, 0.9); mix.boing(LAND + 0.1, 0.3)
    mix.add(LAND + 0.25, K.word([(0, "u"), (0.5, "u"), (1, "u")], [(0, 220), (1, 150)], 0.45, 0.5, 9), 0.9, mouth="papa")  # "Oof!"
    mix.add(LAND + 1.1, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    te = T_END
    for b in range(int((TOTAL - te) / 0.5)): mix.kick(te + b * 0.5, 0.45); mix.hat(te + b * 0.5 + 0.25)
    mix.chime(te + 0.05, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.1)
    for k in range(6): mix.clap(te + 0.6 + k * 0.2, 0.3)
    return mix.save(path)

MOUTH = {}

def make_bg():
    img = B.gradient(W, H, (120, 200, 255), (210, 240, 255)); d = ImageDraw.Draw(img)
    K.cloud(d, 200, 300, 0.8); K.cloud(d, 860, 200, 0.6)
    d.ellipse([-300, 1500, 700, 2300], fill=(120, 195, 95)); d.ellipse([400, 1540, 1500, 2300], fill=(105, 185, 85))
    d.rectangle([0, FLOOR, W, H], fill=(105, 185, 85))
    K.grass(d, W, FLOOR, 0); K.flowers(d, W, FLOOR + 30, H - 30)
    return img
BG = make_bg()

def soap(img, x, y, r, t, seed=0, alpha=110):
    """translucent soap bubble with a rainbow rim and shine."""
    L = Image.new("RGBA", (int(2 * r + 20), int(2 * r + 20)), (0, 0, 0, 0)); d = ImageDraw.Draw(L); c = r + 10
    d.ellipse([c - r, c - r, c + r, c + r], fill=(200, 235, 255, alpha))
    for k in range(6):
        a0 = (t * 40 + seed * 50 + k * 60) % 360
        d.arc([c - r, c - r, c + r, c + r], a0, a0 + 60, fill=B.RAINBOW[k] + (200,), width=max(4, int(r * 0.07)))
    d.ellipse([c - r * 0.55, c - r * 0.6, c - r * 0.2, c - r * 0.3], fill=(255, 255, 255, 230))
    d.ellipse([c - r * 0.15, c - r * 0.72, c + 0.0 * r, c - r * 0.58], fill=(255, 255, 255, 200))
    img.alpha_composite(L, (int(x - c), int(y - c)))

def splash(d, x, y, tt, r):
    if tt < 0 or tt > 0.5: return
    for k in range(10):
        a = k * math.pi / 5; R = r * (0.6 + 1.6 * tt / 0.5)
        d.ellipse([x + R * math.cos(a) - 9, y + R * math.sin(a) - 9, x + R * math.cos(a) + 9, y + R * math.sin(a) + 9], fill=(170, 220, 255), outline=OUTL, width=3)

def bub_pos(i, t):
    b = BUB[i]; x = b["x"] + 25 * math.sin(t * 1.3 + b["ph"]); y = b["y"] + 30 * math.sin(t * 1.1 + b["ph"] * 2)
    k = clamp((t - (POPS[i] - 1.3)) / 1.0)                 # drift down to Barsy's reach before its pop
    tx = 240 + (i % 5) * 150
    return x + (tx - x) * ease(k), y + (TARGET_Y - y) * ease(k)

def barsy_x(t):
    xs = [bub_pos(i, POPS[i])[0] for i in range(9)] + [540]
    ts = [p for p in POPS] + [BIG_POP]
    if t <= ts[0] - 0.8: return 540 + (xs[0] - 540) * ease(clamp((t - 1.5) / (ts[0] - 2.3)))
    for j in range(len(ts) - 1):
        if t < ts[j + 1] - 0.5: return xs[j] + (xs[j + 1] - xs[j]) * ease(clamp((t - ts[j] - 0.1) / (ts[j + 1] - ts[j] - 0.7)))
    return 540 + (780 - 540) * ease(clamp((t - BIG_POP) / 0.35))

def jump(t):
    for p in POPS + [BIG_POP]:
        u = (t - (p - 0.4)) / 0.8
        if 0 <= u <= 1: return 230 * math.sin(math.pi * u)
    return 0

def papa_bubble_y(t):
    if t < 2.2: return 620 + 20 * math.sin(t * 3)
    if t < 3.0: return 620 - 1100 * ease((t - 2.2) / 0.8)
    if t < BIG_IN: return -600
    if t < BIG_POP: return -600 + (800 + 600) * ease(clamp((t - BIG_IN) / 1.8)) + 15 * math.sin(t * 3)
    return 800

def frame(t):
    img = BG.copy().convert("RGBA"); d = ImageDraw.Draw(img)
    km = B.mouth_at(MOUTH.get("kid"), t); pm = B.mouth_at(MOUTH.get("papa"), t)
    K.sun(d, 930, 380, 70, t)
    # small bubbles
    if t >= 2.2:
        for i in range(9):
            if t < POPS[i]:
                x, y = bub_pos(i, t); sc = pop(t - 2.2 - i * 0.08, 0.3)
                soap(img, x, y, BUB[i]["r"] * sc, t, i)
            else:
                x, y = bub_pos(i, POPS[i]); d = ImageDraw.Draw(img); splash(d, x, y, t - POPS[i], BUB[i]["r"])
    d = ImageDraw.Draw(img)
    # giant bubble with Papa
    if t < BIG_POP:
        py = papa_bubble_y(t)
        if py > -500:
            L = B.char_layer("papa", 0.56, arm=150, arm_l=-150 if t < 3 else -40, mouth=max(pm, 0.4 if t < 2.2 else 0.2), look=(0, 10))
            img.alpha_composite(L, (int(540 - L.width / 2), int(py - L.height / 2 + 10)))
            soap(img, 540, py, 340, t, 9, 90)
    d = ImageDraw.Draw(img)
    # falling / landed Papa
    if BIG_POP <= t < T_END:
        u = clamp((t - BIG_POP) / (LAND - BIG_POP)); feet = 1060 + (FLOOR + 20 - 1060) * u * u
        dizzy = t >= LAND
        B.put(img, "papa", 0.8, 540 - 260 * ease(u), feet + (0 if not dizzy else 10 * abs(math.sin((t - LAND) * 6)) * clamp(1 - (t - LAND))),
              arm=170 if not dizzy else 40, arm_l=-170 if not dizzy else -40, mouth=max(pm, 0.9 if not dizzy else 0), eyes="half" if dizzy and t < LAND + 1.0 else "normal",
              laugh=t > LAND + 1.6, tilt=-8 if dizzy and t < LAND + 1.2 else 0)
        d = ImageDraw.Draw(img)
        if dizzy and t < LAND + 2.2:
            hy = B.head_y(0.8, FLOOR + 20)
            for k in range(3):
                a = (t - LAND) * 6 + k * 2.09; B.star(d, 280 + 140 * math.cos(a), hy - 60 + 25 * math.sin(a), 22, (255, 215, 60))
        if t > LAND + 0.15: B.bubble(d, 300, B.head_y(0.8, FLOOR) - 190, "OOF!", (232, 52, 52), pop(t - LAND - 0.15, 0.25) * 0.85)
    d = ImageDraw.Draw(img)
    # Barsy
    if t < T_END:
        bx = barsy_x(t); jy = jump(t); up = jy > 40
        B.put(img, "kid", 0.8, bx, FLOOR + 20 - jy, arm=165 if up else 30, arm_l=-30 if up else -30, mouth=max(km, 0.8 if t < 2.2 else 0),
              laugh=t > LAND + 1.0, look=(0, -14 if t < LAND else 0), eyes="normal")
        d = ImageDraw.Draw(img)
    # texts
    if t < 2.2:
        B.big_text(d, (W / 2, 200), "PAPA in a", 120, (45, 110, 230), pop(t, 0.3))
        B.big_text(d, (W / 2, 330), "BUBBLE?!", 140, (232, 52, 52), pop(t - 0.25, 0.3))
    elif t < POPS[0]:
        B.big_text(d, (W / 2, 220), "Pop & count!", 110, (255, 140, 30), pop(t - 2.2, 0.3))
    # count row + big number
    if 2.2 <= t < T_END:
        for j in range(10):
            done = t >= (POPS[j] if j < 9 else BIG_POP); x = W / 2 - 4.5 * 92 + j * 92
            d.ellipse([x - 38, 1830 - 38, x + 38, 1830 + 38], fill=B.RAINBOW[j % 6] if done else (255, 255, 255), outline=OUTL, width=5)
            d.text((x, 1830), str(j + 1), font=B.font(44), fill=(255, 255, 255) if done else (180, 180, 190), anchor="mm", stroke_width=2 if done else 0, stroke_fill=OUTL)
        for j, p in enumerate(POPS + [BIG_POP]):
            tt = t - p
            if 0 <= tt < (1.4 if j < 9 else 2.2):
                txt = str(j + 1) if j < 9 else "TEN!"
                K.badge(d, W / 2, 230, txt, B.RAINBOW[j % 6], 110 if j < 9 else 150, pop(tt, 0.25) * clamp(((1.4 if j < 9 else 2.2) - tt) / 0.2))
        if BIG_IN + 0.3 <= t < BIG_POP:
            B.big_text(d, (W / 2, 230), "Number TEN?", 110, (232, 52, 52), pop(t - BIG_IN - 0.3, 0.3))
        if LAND + 1.1 <= t < T_END:
            B.bubble(d, 790, 880, "Ha ha ha!", (45, 110, 230), pop(t - LAND - 1.1, 0.25) * 0.9)
    if t >= T_END:
        te = t - T_END
        for j in range(10):
            a = -math.pi / 2 + j * math.pi / 5 + te * 0.5; x, y = W / 2 + 330 * math.cos(a), 900 + 330 * math.sin(a)
            soap(img, x, y, 85, t, j); d = ImageDraw.Draw(img)
            d.text((x, y), str(j + 1), font=B.font(70), fill=B.RAINBOW[j % 6], anchor="mm", stroke_width=4, stroke_fill=OUTL)
        B.put(img, "kid", 0.5, W / 2, 1200 - abs(math.sin(te * 6)) * 40, arm=150, arm_l=-150, mouth=0.5, laugh=True)
        d = ImageDraw.Draw(img)
        B.rainbow_text(d, W / 2, 330, "Count again?", 120, pop(te, 0.3))
        B.subscribe_button(d, W / 2, 1520, pop(te - 0.6, 0.4))
    return img.convert("RGB")

if __name__ == "__main__":
    print("TOTAL", TOTAL)
    K.main(sys.modules[__name__], "shorts_pop_and_count", (W, H), lufs=-15)
