"""Shorts 9:16 ~28 s: WHICH ONE IS DIFFERENT? — 4 cards, one is the odd one out. Kids look, 3-2-1 ticks, reveal with a
wiggle + circle: apples vs an orange, frogs vs a fish, stars vs a heart... and three Barsys vs PAPA (he pops out: Hi!). Original."""
import math, os, sys, random
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1080, 1920
CELLS = [(290, 690), (790, 690), (290, 1160), (790, 1160)]
CW = 215
ROUNDS = [dict(same="apple", odd="orange", at=2, name="The orange!"), dict(same="frog", odd="fish", at=1, name="The fish!"),
          dict(same="star", odd="heart", at=3, name="The heart!"), dict(same="barsy", odd="papa", at=0, name="It's PAPA!")]
R0, RL = 2.0, 5.6
TICK, REVEAL = 1.3, 3.2
T_END = R0 + RL * len(ROUNDS); TOTAL = T_END + 3.6

def round_at(t):
    if t < R0 or t >= T_END: return None, 0
    i = int((t - R0) / RL); return i, t - R0 - i * RL

def build_audio(path):
    mix = B.Mixer(TOTAL)
    for k in range(4): mix.pop(0.1 + k * 0.15, 0.3); mix.tone(0.1 + k * 0.15, K.NOTE[["C5", "E5", "G5", "C6"][k]], 0.2, 0.07, "glock")
    mix.add(0.9, K.word([(0, "u"), (0.5, "i"), (1, "i")], [(0, 450), (0.5, 600), (1, 700)], 0.5, 0.4, 2), 0.8, mouth="kid")  # hmm?
    K.groove(mix, 1.8, T_END, 0.45, ["F", "G", "C", "Am"], "bouncy", 0.45)
    for i, R in enumerate(ROUNDS):
        a = R0 + i * RL
        for k in range(4): mix.pop(a + 0.1 + k * 0.15, 0.3); mix.tone(a + 0.1 + k * 0.15, K.NOTE[["C5", "E5", "G5", "C6"][k]], 0.2, 0.07, "glock")
        for k in range(3): mix.tone(a + TICK + k * 0.6, K.NOTE["E6"] if k < 2 else K.NOTE["G6"], 0.12, 0.08, "glock"); mix.hat(a + TICK + k * 0.6 + 0.3, 0.1)
        mix.chime(a + REVEAL, (1046.5, 1318.5, 1568.0, 2093.0), 0.1); mix.boing(a + REVEAL + 0.1, 0.3)
        if R["odd"] == "papa":
            mix.add(a + REVEAL + 0.5, K.word([(0, "a"), (1, "i")], [(0, 260), (1, 320)], 0.45, 0.5, 6), 1.0, mouth="papa")
            mix.add(a + REVEAL + 1.2, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
        else:
            mix.add(a + REVEAL + 0.6, B.word_yay(), 0.8, mouth="kid")
    te = T_END
    for b in range(int((TOTAL - te) / 0.5)): mix.kick(te + b * 0.5, 0.45); mix.hat(te + b * 0.5 + 0.25)
    mix.chime(te + 0.05, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.1)
    return mix.save(path)

MOUTH = {}

def make_bg():
    img = B.gradient(W, H, (200, 230, 255), (255, 235, 245)); d = ImageDraw.Draw(img)
    rnd = random.Random(3)
    for k in range(26):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H); B.star(d, x, y, rnd.uniform(8, 18), (255, 255, 255))
    d.rectangle([0, 1790, W, H], fill=(120, 190, 95)); d.line([(0, 1790), (W, 1790)], fill=OUTL, width=5)
    return img
BG = make_bg()

def thing(img, d, kind, x, y, t, wig=0.0):
    if kind in ("apple", "orange"): B.obj(d, kind, x, y + 20, 1.05, (232, 52, 52) if kind == "apple" else (255, 150, 40))
    elif kind == "frog": B.obj(d, "frog", x, y + 40, 1.0, (90, 190, 80))
    elif kind == "fish": B.obj(d, "fish", x - 20, y + 10, 1.0, (60, 160, 230))
    elif kind == "star": B.star(d, x, y + 10, 150, (255, 205, 40))
    elif kind == "heart": B.heart(d, x, y - 10, 140, (240, 70, 110))
    elif kind == "barsy": B.put(img, "kid", 0.46, x, y + CW - 10, arm=40, arm_l=-40, look=(0, 4), mouth=0.0)
    elif kind == "papa": B.put(img, "papa", 0.42, x, y + CW - 10, arm=40, arm_l=-40, look=(0, 4))

def card(img, x, y, z, col=(255, 255, 255), border=OUTL, bw=8):
    if z <= 0.02: return
    d = ImageDraw.Draw(img); w = CW * z
    d.rounded_rectangle([x - w + 10, y - w + 14, x + w + 10, y + w + 14], radius=int(40 * z), fill=(150, 160, 200))
    d.rounded_rectangle([x - w, y - w, x + w, y + w], radius=int(40 * z), fill=col, outline=border, width=bw)

def dim(img, x, y):
    L = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle([x - CW, y - CW, x + CW, y + CW], radius=40, fill=(255, 255, 255, 150))
    img.alpha_composite(L)

def frame(t):
    img = BG.copy().convert("RGBA"); d = ImageDraw.Draw(img)
    km = B.mouth_at(MOUTH.get("kid"), t); pm = B.mouth_at(MOUTH.get("papa"), t)
    i, rt = round_at(t)
    if t < R0:
        R = ROUNDS[0]
        for c, (x, y) in enumerate(CELLS):
            z = pop(t - c * 0.15, 0.3); card(img, x, y, z); d = ImageDraw.Draw(img)
            if z > 0.5: thing(img, d, R["odd"] if c == R["at"] else R["same"], x, y, t)
        d = ImageDraw.Draw(img)
        B.big_text(d, (W / 2, 250), "Which one is", 100, (45, 110, 230), max(0.9, pop(t, 0.3)))
        B.big_text(d, (W / 2, 370), "DIFFERENT?", 130, (232, 52, 52), max(0.9, pop(t - 0.2, 0.3)) * (1 + 0.05 * math.sin(t * 10)))
        B.put(img, "kid", 0.58, W / 2, 1830, arm=150, arm_l=-40, mouth=km, look=(0, -14), brows=1)
        return img.convert("RGB")
    if i is not None:
        R = ROUNDS[i]; rev = rt >= REVEAL
        for c, (x, y) in enumerate(CELLS):
            odd = c == R["at"]
            wig = 6 * math.sin(rt * 25) * clamp((REVEAL + 0.8 - rt) / 0.8) if odd and rev else 0
            z = pop(rt - c * 0.15, 0.3) * (1.08 if odd and rev else 1.0)
            card(img, x + wig, y, z, (255, 250, 210) if odd and rev else (255, 255, 255), (232, 52, 52) if odd and rev else OUTL, 12 if odd and rev else 8)
            d = ImageDraw.Draw(img)
            if z > 0.5:
                if odd and rev and R["odd"] == "papa":
                    u = ease(clamp((rt - REVEAL - 0.3) / 0.4))
                    B.put(img, "papa", 0.42 + 0.14 * u, x + wig, y + CW - 10 + 40 * u, arm=150 if u > 0.5 else 40, arm_l=-40,
                          mouth=pm, laugh=rt > REVEAL + 1.2, look=(6, 4))
                else: thing(img, d, R["odd"] if odd else R["same"], x + wig, y, t)
                d = ImageDraw.Draw(img)
            if rev and not odd: dim(img, x, y); d = ImageDraw.Draw(img)
            if odd and rev:
                u = clamp((rt - REVEAL) / 0.4); r = CW + 30
                d.arc([x - r, y - r, x + r, y + r], -90, -90 + 360 * u, fill=(232, 52, 52), width=16)
                if R["odd"] == "papa" and rt > REVEAL + 0.5: B.bubble(d, x + 120, y - CW - 40, "Hi!", (45, 110, 230), pop(rt - REVEAL - 0.5, 0.25) * 0.9)
        d = ImageDraw.Draw(img)
        if not rev:
            B.big_text(d, (W / 2, 270), "Which one is different?", 78, (45, 110, 230), pop(rt, 0.3))
            if rt >= TICK:
                n = 3 - int((rt - TICK) / 0.6)
                if n > 0: B.big_text(d, (W / 2, 400), str(n), 130, (255, 150, 40), pop((rt - TICK) % 0.6, 0.15))
        else:
            B.big_text(d, (W / 2, 300), R["name"], 120, (232, 52, 52), pop(rt - REVEAL, 0.3))
        cheer = rev and rt > REVEAL + 0.5
        B.put(img, "kid", 0.58, W / 2, 1830 - (abs(math.sin(rt * 7)) * 25 if cheer else 0), arm=150 if cheer or (not rev and rt > TICK) else 40,
              arm_l=-150 if cheer else -40, mouth=km, laugh=cheer and km < 0.2, look=(0, -14), brows=1 if (not rev and rt > TICK) else 0)
        for j in range(len(ROUNDS)):
            x = 70 + j * 50; d = ImageDraw.Draw(img); d.ellipse([x - 18, 90 - 18, x + 18, 90 + 18], fill=(255, 215, 60) if j <= i else (255, 255, 255), outline=OUTL, width=4)
        return img.convert("RGB")
    te = t - T_END
    B.rainbow_text(d, W / 2, 330, "You found them all!", 96, pop(te, 0.3))
    B.subscribe_button(d, W / 2, 560, pop(te - 0.6, 0.4))
    K.confetti(d, W / 2, 800, te, 50, seed=6, spread=1.6)
    B.put(img, "kid", 0.75, 360, 1800 - abs(math.sin(te * 6)) * 40, arm=150, arm_l=-150, laugh=True)
    B.put(img, "papa", 0.75, 760, 1800, arm=150, arm_l=-60, laugh=True, mirror=True)
    K.frog(img, 560, 1800, 0.55)
    return img.convert("RGB")

if __name__ == "__main__":
    print("TOTAL", TOTAL)
    K.main(sys.modules[__name__], "shorts_odd_one_out", (W, H), lufs=-15)
