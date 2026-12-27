"""Shorts 9:16 ~30 s: SINK OR FLOAT? — Barsy drops things into a big glass tank. Kids guess (3-2-1 ticks),
then: rubber duck FLOATS, rock SINKS (glub glub), apple FLOATS, key SINKS... and Froggy? He SWIMS! Original."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1080, 1920
FLOOR = 1780
TX0, TX1, SURF, BOT = 80, 730, 1070, 1700        # tank inner box + water surface
KX, KS, STOOL = 925, 0.7, 1330
HAND = (KX - 175, 860)
ITEMS = [("duck", "FLOAT"), ("rock", "SINK"), ("apple", "FLOAT"), ("key", "SINK"), ("frog", "SWIM")]
R0, RL = 2.0, 5.0
DROP, ENTER = 1.8, 2.2                             # offsets inside a round
T_END = R0 + RL * len(ITEMS); TOTAL = T_END + 3.4
DX = 420                                           # x where items fall

def round_at(t):
    if t < R0 or t >= T_END: return None, 0
    i = int((t - R0) / RL); return i, t - R0 - i * RL

def splash_noise(dur=0.5):
    n = int(dur * K.SR); x = np.random.RandomState(8).randn(n); x = np.convolve(x, np.ones(7) / 7, mode="same")
    return x * np.exp(-np.arange(n) / K.SR * 7) * 1.3

def glub(f=150):
    n = int(0.25 * K.SR); tt = np.arange(n) / K.SR
    return np.sin(2 * np.pi * (f + 260 * tt / 0.25) * tt) * np.exp(-tt * 12) * 0.8

def build_audio(path):
    mix = B.Mixer(TOTAL)
    for k in range(3): mix.tone(0.15 + k * 0.45, K.NOTE[["G5", "G5", "C6"][k]], 0.2, 0.09, "glock")
    mix.riser(0.2, 1.4, 0.12); mix.add(1.0, B.word_wow(), 0.7, mouth="kid")
    K.groove(mix, 1.8, T_END, 0.45, ["C", "Am", "F", "G"], "bouncy", 0.5)
    for i, (kind, ans) in enumerate(ITEMS):
        a = R0 + i * RL
        mix.chime(a + 0.05, (783.99, 1046.5), 0.06)
        for k in range(3): mix.tone(a + 0.5 + k * 0.4, K.NOTE["E6"] if k < 2 else K.NOTE["G6"], 0.12, 0.07, "glock")
        mix.sweep(a + DROP, 0.4, 1200, 400, 0.1); mix.add(a + ENTER, splash_noise(), 0.6)
        if ans == "FLOAT":
            mix.boing(a + ENTER + 0.4, 0.25); mix.chime(a + ENTER + 0.6, (1046.5, 1318.5, 1568.0), 0.08)
            mix.add(a + ENTER + 0.8, B.word_yay(), 0.8, mouth="kid")
        elif ans == "SINK":
            for k in range(4): mix.add(a + ENTER + 0.2 + k * 0.28, glub(130 + 30 * k), 0.4)
            mix.thud(a + ENTER + 1.3, 0.5); mix.add(a + ENTER + 1.6, B.word_wow(), 0.7, mouth="kid")
        else:
            mix.add(a + ENTER + 0.3, B.word_wee(), 0.8, mouth="kid")
            for k in range(6): mix.add(a + ENTER + 0.5 + k * 0.3, glub(300 + 40 * k), 0.25)
            mix.boing(a + 4.2, 0.3); mix.add(a + 4.3, B.load_clip("ha_ha_ha"), 0.9, mouth="kid")
    te = T_END
    for b in range(int((TOTAL - te) / 0.5)): mix.kick(te + b * 0.5, 0.45); mix.hat(te + b * 0.5 + 0.25)
    mix.chime(te + 0.05, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.1)
    return mix.save(path)

MOUTH = {}

def make_bg():
    img = B.gradient(W, H, (255, 236, 205), (255, 246, 228)); d = ImageDraw.Draw(img)
    for x in range(0, W, 90): d.line([(x, 0), (x, FLOOR)], fill=(255, 228, 195), width=30)
    d.rectangle([0, FLOOR, W, H], fill=(150, 200, 230)); d.line([(0, FLOOR), (W, FLOOR)], fill=OUTL, width=6)
    # stool
    d.rounded_rectangle([KX - 150, STOOL - 10, KX + 150, STOOL + 40], radius=14, fill=(232, 52, 52), outline=OUTL, width=6)
    for x in (KX - 110, KX + 90): d.rectangle([x, STOOL + 40, x + 25, FLOOR], fill=(200, 40, 40), outline=OUTL, width=5)
    # tank base + back glass
    d.rounded_rectangle([TX0 - 30, BOT, TX1 + 30, FLOOR], radius=10, fill=(120, 80, 60), outline=OUTL, width=6)
    d.rectangle([TX0, 900, TX1, BOT], fill=(235, 248, 255))
    for k in range(5):   # sand + pebbles
        x = TX0 + 60 + k * 140; d.ellipse([x - 40, BOT - 40, x + 40, BOT + 10], fill=(210, 190, 150))
    d.rectangle([TX0, BOT - 22, TX1, BOT], fill=(225, 205, 160))
    return img
BG = make_bg()

def water_layer(t):
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    pts = [(TX0, BOT)] + [(x, SURF + 8 * math.sin(x / 60 + t * 3)) for x in range(TX0, TX1 + 1, 20)] + [(TX1, BOT)]
    d.polygon(pts, fill=(70, 160, 240, 110))
    d.line(pts[1:-1], fill=(255, 255, 255, 220), width=8)
    return L

def glass(d):
    d.rectangle([TX0 - 12, 900, TX1 + 12, BOT + 4], outline=OUTL, width=10)
    d.line([(TX0 + 30, 940), (TX0 + 30, 1200)], fill=(255, 255, 255), width=12); d.line([(TX0 + 60, 940), (TX0 + 60, 1040)], fill=(255, 255, 255), width=8)

def draw_item(img, d, kind, x, y, s=1.0, rot=0.0):
    if kind == "duck":
        d.ellipse([x - 90 * s, y - 40 * s, x + 90 * s, y + 55 * s], fill=(255, 215, 40), outline=OUTL, width=6)
        d.ellipse([x - 15 * s, y - 120 * s, x + 75 * s, y - 30 * s], fill=(255, 215, 40), outline=OUTL, width=6)
        d.polygon([(x + 70 * s, y - 80 * s), (x + 120 * s, y - 70 * s), (x + 70 * s, y - 58 * s)], fill=(255, 140, 40), outline=OUTL)
        d.ellipse([x + 35 * s, y - 95 * s, x + 50 * s, y - 80 * s], fill=OUTL)
        d.chord([x - 70 * s, y - 20 * s, x + 10 * s, y + 30 * s], 0, 180, fill=(255, 190, 30), outline=OUTL, width=4)
    elif kind == "rock":
        pts = [(x + r * s * math.cos(a + rot), y + r * s * 0.8 * math.sin(a + rot)) for a, r in zip([k * 0.9 for k in range(7)], [80, 95, 75, 90, 85, 70, 92])]
        d.polygon(pts, fill=(140, 140, 150), outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=6)
        d.ellipse([x - 40 * s, y - 40 * s, x - 10 * s, y - 15 * s], fill=(180, 180, 190))
    elif kind == "apple": B.obj(d, "apple", x, y, 0.62 * s, (232, 52, 52))
    elif kind == "key":
        d.ellipse([x - 90 * s, y - 45 * s, x, y + 45 * s], fill=(255, 200, 40), outline=OUTL, width=6)
        d.ellipse([x - 60 * s, y - 15 * s, x - 30 * s, y + 15 * s], fill=(235, 248, 255), outline=OUTL, width=4)
        d.rectangle([x - 5 * s, y - 14 * s, x + 110 * s, y + 14 * s], fill=(255, 200, 40), outline=OUTL, width=5)
        for k in (60, 90): d.rectangle([x + k * s, y + 10 * s, x + (k + 18) * s, y + 40 * s], fill=(255, 200, 40), outline=OUTL, width=4)
    elif kind == "frog":
        K.frog(img, x, y + 50 * s, 0.6 * s, rot)

def item_pos(kind, ans, rt, t):
    """position of the item inside its round (rt = time in round)"""
    if rt < DROP:
        return HAND[0] - 40, HAND[1] - 70 + 8 * math.sin(t * 5), 0.0
    if rt < ENTER:
        u = (rt - DROP) / (ENTER - DROP); x = HAND[0] - 40 + (DX - HAND[0] + 40) * u
        return x, HAND[1] - 70 + (SURF - HAND[1] + 70) * u * u - 120 * math.sin(math.pi * u), 0.0
    e = rt - ENTER
    if ans == "FLOAT":
        dip = 70 * math.sin(math.pi * clamp(e / 0.6)) if e < 0.6 else 0
        return DX, SURF - (20 if kind == "duck" else 10) + dip + 10 * math.sin(t * 4), 6 * math.sin(t * 3)
    if ans == "SINK":
        u = ease(clamp(e / 1.3)); return DX + 30 * math.sin(e * 6) * (1 - u), SURF + 40 + (BOT - 90 - SURF - 40) * u, 20 * u
    # frog swims
    if e < 0.5: return DX, SURF + 220 * ease(e / 0.5), 0.0
    if e < 2.0:
        a = (e - 0.5) * 4; return 400 + 210 * math.sin(a), SURF + 220 + 120 * math.sin(a * 2), -15 * math.cos(a)
    u = ease(clamp((e - 2.0) / 0.4)); x0, y0 = 400 + 210 * math.sin(6), SURF + 220 + 120 * math.sin(12)
    return x0 + (DX - x0) * u, y0 + (SURF - 30 - y0) * u + 8 * math.sin(t * 4) * u, 0.0

def bubbles(d, x, e, n=8, seed=1):
    rnd = random.Random(seed)
    for k in range(n):
        st = rnd.uniform(0, 1.2); r = rnd.uniform(8, 20)
        if e < st: continue
        yy = BOT - 120 - (e - st) * 380 + 0; xx = x + rnd.uniform(-60, 60) + 15 * math.sin((e - st) * 6)
        if yy < SURF + 10: continue
        d.ellipse([xx - r, yy - r, xx + r, yy + r], outline=(255, 255, 255), width=4)

def answer_buttons(d, rt, ans, z=1.0):
    show = rt >= ENTER + 0.5
    for j, (lab, col, x) in enumerate((("SINK", (232, 52, 52), 280), ("FLOAT", (60, 185, 80), 800))):
        right = show and lab == ans; wrong = show and lab != ans and ans != "SWIM"
        s = z * (1.25 if right else (0.7 if wrong else 1.0))
        if ans == "SWIM" and show: s = z * 0.7
        w, h = 210 * s, 80 * s; y = 520
        d.rounded_rectangle([x - w, y - h, x + w, y + h], radius=int(40 * s), fill=(200, 200, 200) if wrong or (ans == "SWIM" and show) else col, outline=OUTL, width=7)
        arrow = "↓" if lab == "SINK" else "↑"
        d.text((x, y), lab, font=B.font(int(84 * s)), fill=(255, 255, 255), anchor="mm", stroke_width=5, stroke_fill=OUTL)
        if right: B.star(d, x + w - 10, y - h + 10, 34, (255, 215, 60))

def frame(t):
    img = BG.copy().convert("RGBA"); d = ImageDraw.Draw(img)
    km = B.mouth_at(MOUTH.get("kid"), t)
    i, rt = round_at(t)
    holding = i is not None and rt < DROP
    happy = i is not None and rt > ENTER + 0.8
    B.put(img, "kid", KS, KX, STOOL, mirror=True, arm=40, arm_l=-160 if holding or t < R0 else -40, mouth=km,
          laugh=(happy and km < 0.2) or t >= T_END, look=(-14, 14 if (i is not None and rt > DROP) else -6),
          brows=1 if (i is not None and 0.4 < rt < DROP) else 0)
    d = ImageDraw.Draw(img)
    # items already in the tank from earlier rounds stay there (sinkers at the bottom, floaters drift)
    for j in range(len(ITEMS)):
        kind, ans = ITEMS[j]
        if i is not None and j < i and ans != "SWIM":
            if ans == "SINK": draw_item(img, d, kind, 160 + j * 110, BOT - 80, 0.7, 20)
            else: draw_item(img, d, kind, 170 + (j * 180 + t * 30) % 460, SURF - 10 + 8 * math.sin(t * 4 + j), 0.6)
        d = ImageDraw.Draw(img)
    hook = t < R0
    if hook:
        draw_item(img, d, "rock", DX, 860 + 10 * math.sin(t * 6), 1.0)
    elif i is not None:
        kind, ans = ITEMS[i]
        x, y, rot = item_pos(kind, ans, rt, t)
        if rt < DROP: draw_item(img, d, kind, x, y, 1.0, rot)
        elif rt >= ENTER or kind != "frog": draw_item(img, d, kind, x, y, 1.0 if rt < ENTER + 0.1 or ans != "SINK" else 0.9, rot)
        else: draw_item(img, d, kind, x, y, 1.0, rot)
        d = ImageDraw.Draw(img)
        if ans in ("SINK", "SWIM") and rt > ENTER: bubbles(d, DX if ans == "SINK" else x, rt - ENTER, 10, seed=i)
    img.alpha_composite(water_layer(t)); d = ImageDraw.Draw(img); glass(d)
    if i is not None and ENTER <= rt < ENTER + 0.5:   # splash drops
        e = rt - ENTER
        for k in range(10):
            a = math.pi + k * math.pi / 9; r = 40 + 260 * e
            d.ellipse([DX + r * math.cos(a) - 14, SURF + r * math.sin(a) * 0.9 + 400 * e * e - 14, DX + r * math.cos(a) + 14, SURF + r * math.sin(a) * 0.9 + 400 * e * e + 14], fill=(120, 190, 250), outline=OUTL, width=3)
    # texts + buttons
    if hook:
        B.big_text(d, (W / 2, 280), "SINK or FLOAT?", 120, (45, 110, 230), max(0.9, pop(t, 0.3)))
        answer_buttons(d, 0, "", 1.0 + 0.05 * math.sin(t * 8))
    elif i is not None:
        kind, ans = ITEMS[i]
        names = dict(duck="Rubber duck", rock="A rock", apple="An apple", key="A key", frog="Froggy")
        if rt < ENTER + 0.5:
            B.big_text(d, (W / 2, 280), names[kind] + "?", 120, (45, 110, 230), pop(rt, 0.3))
            if 0.5 <= rt < DROP:
                n = 3 - int((rt - 0.5) / 0.4)
                if n > 0: B.big_text(d, (W / 2, 700), str(n), 150, (255, 150, 40), pop((rt - 0.5) % 0.4, 0.15))
        else:
            word = {"FLOAT": "It FLOATS!", "SINK": "It SINKS!", "SWIM": "He SWIMS!"}[ans]
            B.big_text(d, (W / 2, 280), word, 140, (60, 185, 80) if ans == "FLOAT" else ((232, 52, 52) if ans == "SINK" else (150, 75, 200)), pop(rt - ENTER - 0.5, 0.3))
        answer_buttons(d, rt, ans)
        if ans == "SWIM" and rt > 4.2: B.bubble(d, DX + 170, SURF - 230, "I can swim!", (60, 185, 80), pop(rt - 4.2, 0.25) * 0.85)
    else:
        te = t - T_END
        B.rainbow_text(d, W / 2, 280, "You got them all!", 100, pop(te, 0.3)); B.subscribe_button(d, W / 2, 500, pop(te - 0.6, 0.4))
        K.confetti(d, W / 2, 700, te, 40, seed=4, spread=1.4)
    return img.convert("RGB")

if __name__ == "__main__":
    print("TOTAL", TOTAL)
    K.main(sys.modules[__name__], "shorts_sink_or_float", (W, H), lufs=-15)
