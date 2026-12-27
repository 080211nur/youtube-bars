"""Shorts 9:16 ~28 s: OPPOSITES! — split screen, top vs bottom. BIG / small (giant Barsy stomps, tiny Barsy squeaks),
FAST / slow (Barsy zooms, sleepy Papa crawls), UP / down (Froggy floats up on a balloon, drifts down on a parachute),
LOUD / quiet (Papa's drum BOOM, Barsy tiptoes: shh...). The bottom half is a '?' until kids guess. Original."""
import math, os, sys, random
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import hush as Hh
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1080, 1920
HH = 950; GAP = 20; FEET = 905
PAIRS = [("BIG", "small", (255, 225, 200), (215, 240, 255)), ("FAST", "slow", (220, 245, 210), (240, 225, 255)),
         ("UP", "down", (205, 232, 255), (255, 240, 205)), ("LOUD", "quiet", (255, 215, 215), (60, 60, 110))]
P0, PL, SHOW2 = 2.0, 5.6, 2.6
T_END = P0 + PL * len(PAIRS); TOTAL = T_END + 3.6

def pair_at(t):
    if t < P0 or t >= T_END: return None, 0
    i = int((t - P0) / PL); return i, t - P0 - i * PL

def build_audio(path):
    mix = B.Mixer(TOTAL)
    for k in range(3): mix.thud(0.1 + k * 0.4, 0.6)
    mix.add(1.3, K.word([(0, "i"), (1, "i")], [(0, 900), (1, 1100)], 0.3, 0.35, 2), 0.8, mouth="kid")
    K.groove(mix, 1.8, T_END, 0.45, ["C", "G", "Am", "F"], "bouncy", 0.45)
    for i in range(len(PAIRS)):
        a = P0 + i * PL; b = a + SHOW2
        mix.chime(a, (783.99, 1046.5), 0.06); mix.chime(b, (1046.5, 783.99), 0.06)
        mix.tone(b - 0.6, K.NOTE["G5"], 0.2, 0.06, "glock"); mix.tone(b - 0.3, K.NOTE["G5"], 0.2, 0.06, "glock")
        if i == 0:
            for k in range(4): mix.thud(a + 0.4 + k * 0.5, 0.7); mix.kick(a + 0.4 + k * 0.5, 0.5)
            mix.add(a + 0.5, K.word([(0, "o"), (1, "o")], [(0, 180), (1, 150)], 0.6, 0.5, 3), 0.9, mouth="papa")
            for k in range(5): mix.add(b + 0.4 + k * 0.35, K.word([(0, "i")], [(0, 1100), (1, 1300)], 0.15, 0.3, k), 0.6, mouth="kid")
        if i == 1:
            for k in range(4): mix.sweep(a + 0.3 + k * 0.55, 0.35, 300, 1500, 0.14)
            mix.add(a + 0.4, B.word_wee(), 0.7, mouth="kid")
            for k in range(3): mix.tone(b + 0.3 + k * 0.8, K.NOTE[["C4", "B3", "A3"][k]] / 2, 0.75, 0.2, "bass")
            mix.add(b + 0.6, K.word([(0, "a"), (0.6, "a"), (1, "o")], [(0, 260), (0.5, 200), (1, 150)], 1.3, 0.4, 5), 0.8, mouth="papa")
        if i == 2:
            mix.sweep(a + 0.3, 2.0, 300, 1300, 0.1); mix.add(a + 0.6, B.word_wee(), 0.7, mouth="kid")
            mix.sweep(b + 0.2, 2.2, 1100, 250, 0.08); mix.boing(b + 2.4, 0.3)
        if i == 3:
            for k in range(6): mix.kick(a + 0.3 + k * 0.33, 0.9); mix.thud(a + 0.3 + k * 0.33, 0.6)
            mix.gong(a + 2.2, 0.3)
            mix.add(b + 0.4, Hh.shh(0.9), 0.5)
            for k in range(4): mix.tone(b + 0.5 + k * 0.5, K.NOTE[["E6", "C6", "D6", "C6"][k]], 0.4, 0.025, "glock")
    te = T_END
    mix.add(te + 0.3, B.word_yay(), 0.9, mouth="kid")
    for b in range(int((TOTAL - te) / 0.5)): mix.kick(te + b * 0.5, 0.45); mix.hat(te + b * 0.5 + 0.25)
    mix.chime(te + 0.05, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.1)
    return mix.save(path)

MOUTH = {}

def half_bg(col, night=False):
    img = B.gradient(W, HH, col, tuple(min(255, c + 25) for c in col)); d = ImageDraw.Draw(img)
    d.rectangle([0, FEET, W, HH], fill=(120, 190, 95) if not night else (70, 70, 120))
    d.line([(0, FEET), (W, FEET)], fill=OUTL, width=5)
    if night:
        for k in range(14): rnd = random.Random(k); B.star(d, rnd.uniform(40, 1040), rnd.uniform(150, 500), 9, (255, 240, 170))
    return img

BGS = [(half_bg(a), half_bg(b, night=(i == 3))) for i, (_, _, a, b) in enumerate(PAIRS)]

def label(d, txt, col, z, small=False):
    B.big_text(d, (260, 110), txt, 80 if small else 130, col, z)

def balloon(d, x, y, r, col):
    d.line([(x, y + r * 1.1), (x, y + r * 1.1 + 200)], fill=OUTL, width=4)
    d.ellipse([x - r, y - r * 1.15, x + r, y + r * 1.05], fill=col, outline=OUTL, width=6)
    d.ellipse([x - r * 0.55, y - r * 0.75, x - r * 0.25, y - r * 0.3], fill=(255, 255, 255))

def parachute(d, x, y, r):
    for k in range(4): d.line([(x - r + k * 2 * r / 3, y), (x, y + r * 1.3)], fill=OUTL, width=4)
    d.chord([x - r, y - r * 0.8, x + r, y + r * 0.8], 180, 360, fill=(255, 150, 40), outline=OUTL, width=6)
    for k in range(3): d.line([(x - r + (k + 1) * r / 2, y), (x - r * 0.7 + (k + 1) * r * 0.35, y - r * 0.75)], fill=OUTL, width=4)

def draw_half(i, top, lt, show, km, pm):
    img = BGS[i][0 if top else 1].copy(); d = ImageDraw.Draw(img)
    w1, w2, _, _ = PAIRS[i]
    if not show:   # mystery card
        d.rectangle([0, 0, W, HH], fill=(200, 200, 215));
        B.big_text(d, (W / 2, HH / 2), "?", 360, (255, 255, 255), 1.0 + 0.06 * math.sin(lt * 8))
        B.big_text(d, (W / 2, 110), "The opposite is...", 80, (150, 75, 200), 1.0)
        return img
    z = pop(lt, 0.3)
    if i == 0:
        if top:
            for k in range(1):
                step = abs(math.sin(lt * math.pi / 0.5)) if lt > 0.3 else 0
                B.put(img, "kid", 1.0, 650, FEET + 40 - 30 * step, arm=150, arm_l=-150, mouth=km, look=(0, 6), brows=1)
            d = ImageDraw.Draw(img)
            if lt > 0.4:
                for k in (-1, 1): d.line([(650 + k * 200, FEET + 10), (650 + k * 330, FEET - 40)], fill=OUTL, width=8)
            label(d, "BIG!", (232, 52, 52), z)
        else:
            x = 300 + 480 * ((lt * 0.3) % 1)
            B.put(img, "kid", 0.3, x, FEET + 10 - abs(math.sin(lt * 9)) * 40, arm=150, arm_l=-150, mouth=km, laugh=km < 0.2)
            d = ImageDraw.Draw(img); label(d, "small", (45, 110, 230), z, small=True)
    elif i == 1:
        if top:
            x = -250 + ((lt * 1700) % 1600)
            B.put(img, "kid", 0.7, x, FEET + 20 - abs(math.sin(lt * 16)) * 25, arm=120, arm_l=-120, mouth=max(km, 0.5), tilt=10, look=(14, 0))
            d = ImageDraw.Draw(img)
            for k in range(6): d.line([(x - 260 - k * 30, 450 + k * 70), (x - 520 - k * 30, 450 + k * 70)], fill=(255, 255, 255), width=10)
            label(d, "FAST!", (60, 185, 80), z)
        else:
            x = 280 + 40 * lt
            B.put(img, "papa", 0.72, x, FEET + 20 - abs(math.sin(lt * 1.2)) * 8, arm=30, arm_l=-30, eyes="half", mouth=max(pm, 0.15), look=(10, 4))
            d = ImageDraw.Draw(img)
            for k in range(3):
                zz = (lt * 0.4 + k / 3) % 1
                d.text((x + 200 + 60 * zz, 330 - 120 * zz), "z", font=B.font(int(50 + 30 * zz)), fill=(150, 75, 200), stroke_width=3, stroke_fill=(255, 255, 255))
            label(d, "slooow...", (150, 75, 200), z, small=True)
    elif i == 2:
        if top:
            y = 860 - 260 * ease(clamp(lt / 2.4)) + 15 * math.sin(lt * 3)
            balloon(d, 600, y - 330, 110, (232, 52, 52)); K.frog(img, 600, y, 0.75); d = ImageDraw.Draw(img)
            label(d, "UP!", (232, 52, 52), z)
        else:
            u = clamp(lt / 2.4); y = 260 + (FEET + 10 - 260) * u; sw = 40 * math.sin(lt * 3) * (1 - u)
            if u < 1: parachute(d, 540 + sw, y - 300, 170)
            K.frog(img, 540 + sw, y, 0.75); d = ImageDraw.Draw(img)
            label(d, "down", (255, 140, 40), z, small=True)
    else:
        if top:
            hit = (lt - 0.3) % 0.33 < 0.12 and 0.3 < lt < 2.3
            B.put(img, "papa", 0.8, 330, FEET + 20, arm=150 if hit else 110, arm_l=-150 if not hit else -110, mouth=0.8, brows=1, look=(12, 0))
            d = ImageDraw.Draw(img)
            dr = (740, 700); d.rectangle([dr[0] - 150, dr[1] - 90, dr[0] + 150, dr[1] + 150], fill=(232, 52, 52), outline=OUTL, width=7)
            d.ellipse([dr[0] - 150, dr[1] - 140, dr[0] + 150, dr[1] - 40], fill=(255, 250, 235), outline=OUTL, width=7)
            for k in range(5): d.line([(dr[0] - 150 + k * 75, dr[1] - 80), (dr[0] - 110 + k * 75, dr[1] + 150)], fill=(255, 215, 60), width=6)
            if hit:
                for k in range(8):
                    a = k * math.pi / 4; d.line([(dr[0] + 180 * math.cos(a), dr[1] - 90 + 120 * math.sin(a)), (dr[0] + 260 * math.cos(a), dr[1] - 90 + 170 * math.sin(a))], fill=OUTL, width=8)
                B.big_text(d, (780, 330), "BOOM!", 110, (255, 140, 40), 1.0)
            label(d, "LOUD!", (232, 52, 52), z)
        else:
            x = 230 + 140 * lt
            B.star_char(d, 840, 640, 90, 0.08 * math.sin(lt))
            for k in range(3):
                zz = (lt * 0.4 + k / 3) % 1
                d.text((900 + 50 * zz, 520 - 100 * zz), "z", font=B.font(int(40 + 26 * zz)), fill=(255, 240, 170), stroke_width=3, stroke_fill=(60, 60, 110))
            B.put(img, "kid", 0.62, x, FEET + 20 - abs(math.sin(lt * 4)) * 12, arm=150, arm_l=-40, mouth=0.15, look=(12, 0))
            d = ImageDraw.Draw(img); B.bubble(d, x + 30, 300, "shh...", (150, 75, 200), 0.6)
            label(d, "quiet...", (255, 240, 170), z, small=True)
    return img

def frame(t):
    img = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(img)
    km = B.mouth_at(MOUTH.get("kid"), t); pm = B.mouth_at(MOUTH.get("papa"), t)
    i, pt = pair_at(t)
    if t < P0:
        top = BGS[0][0].copy(); bot = BGS[0][1].copy()
        B.put(top, "kid", 1.0, 540, FEET + 40 - abs(math.sin(t * 6)) * 20, arm=150, arm_l=-150, mouth=0.6, brows=1)
        B.put(bot, "kid", 0.3, 540, FEET + 10 - abs(math.sin(t * 9)) * 40, arm=150, arm_l=-150, mouth=km, laugh=True)
        img.paste(top, (0, 0)); img.paste(bot, (0, HH + GAP)); d = ImageDraw.Draw(img)
        d.rectangle([0, HH, W, HH + GAP], fill=OUTL)
        B.big_text(d, (W / 2, HH + GAP / 2), "BIG or small?", 120, (232, 52, 52), max(0.9, pop(t, 0.3)))
        return img
    if i is not None:
        img.paste(draw_half(i, True, pt, True, km, pm), (0, 0))
        img.paste(draw_half(i, False, pt - SHOW2, pt >= SHOW2, km, pm), (0, HH + GAP))
        d = ImageDraw.Draw(img); d.rectangle([0, HH, W, HH + GAP], fill=OUTL)
        if 0 <= pt - SHOW2 < 0.6: d.rectangle([0, HH + GAP, W, H], outline=(255, 255, 255), width=int(30 * (1 - (pt - SHOW2) / 0.6)))
        for j in range(len(PAIRS)):
            x = W - 60 - (len(PAIRS) - 1 - j) * 46; d.ellipse([x - 16, 1880 - 16, x + 16, 1880 + 16], fill=(255, 215, 60) if j <= i else (255, 255, 255), outline=OUTL, width=4)
        return img
    te = t - T_END
    img = B.gradient(W, H, (255, 236, 205), (215, 240, 255)); d = ImageDraw.Draw(img)
    B.rainbow_text(d, W / 2, 330, "OPPOSITES!", 140, pop(te, 0.3))
    for j, (a, b, _, _) in enumerate(PAIRS):
        y = 560 + j * 120; z = pop(te - 0.2 - j * 0.15, 0.25)
        B.big_text(d, (300, y), a, 80, (232, 52, 52), z); B.big_text(d, (540, y), "↔", 70, (90, 90, 110), z); B.big_text(d, (780, y), b, 64, (45, 110, 230), z)
    B.put(img, "kid", 0.72, 340, 1800 - abs(math.sin(te * 6)) * 40, arm=150, arm_l=-150, laugh=True)
    B.put(img, "papa", 0.72, 760, 1800, arm=150, arm_l=-60, laugh=True, mirror=True)
    d = ImageDraw.Draw(img); B.subscribe_button(d, W / 2, 1100, pop(te - 1.0, 0.4))
    return img

if __name__ == "__main__":
    print("TOTAL", TOTAL)
    K.main(sys.modules[__name__], "shorts_opposites", (W, H), lufs=-15)
