"""Hey Diddle Diddle — 16:9, ~3:00, night. Barsy (a big cat!) plays the fiddle, the cow keeps TRYING to jump over the moon:
tiny hop (Oops!), trampoline, balloons (POP!), finally YES!; then Pig lands ON the moon, Froggy flips over it, everyone jumps,
and a sleepy last verse. The little dog laughs, the dish & spoon run away a different way each verse.
PD lyrics, original melody & visuals."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import hush as Hh
import farm as F
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1920, 1080
GROUND = 900
MOON_C, MOON_R = (1010, 330), 135
COW_X, DOG_X, BARSY_X = 640, 1640, 300
M1 = ["E5", "G5", "G5", "G5", "G5", "E5", "C5", "D5", "E5", "D5", "C5"]
M2 = ["G4", "C5", "E5", "G5", "A5", "G5", "E5"]
M3 = ["E5", "F5", "F5", "D5", "D5", "F5", "E5", "D5", "C5"]
M4 = ["G4", "C5", "D5", "E5", "F5", "E5", "D5", "B4", "C5"]
CH = [["C", "C", "G"], ["C", "F", "C"], ["F", "G", "C"], ["C", "G", "C"]]
TRIES = [("hop", "cow", None), ("tramp", "cow", "Let's try a TRAMPOLINE!"), ("balloon", "cow", "Let's try BALLOONS!"),
         ("yes", "cow", "One more time!"), ("stuck", "pig", "Pig's turn!"), ("flip", "frog", "Froggy's turn!"),
         ("all", "all", "EVERYBODY!"), ("sleep", "cow", "Shhh... bedtime")]
WHO = {"cow": "the cow", "pig": "the pig", "frog": "the frog", "all": "and ALL"}

def fill(n, total):
    d = K.rhythm(n, [1, 0.5]); d[-1] = 0; d[-1] = total - sum(d); return d

HOOK, MEET = 6.0, 7.0
LINES = []; VT = []
t = HOOK + MEET
for vi, (kind, who, banner) in enumerate(TRIES):
    if banner: t += 2.6
    beat = 60 / (132 if kind != "sleep" else 96); v0 = t
    texts = ["Hey did ~dle did ~dle, the cat and the fid ~dle,", f"{WHO[who]} jumped o ~ver the moon.",
             "The lit ~tle dog laughed to see such sport,", "and the dish ran a ~way with the spoon!"]
    if who == "all": texts[1] = "and ALL jumped o ~ver the moon."
    for li, (tx, mel, tot) in enumerate(zip(texts, [M1, M2, M3, M4], [9, 9, 9, 9])):
        L = K.line(tx, mel, fill(len(mel), tot - 0.5), t, beat, rest=0.5, v=vi, li=li)
        LINES.append(L); t = L["t1"]
    VT.append((v0, t))
OUTRO = t; TOTAL = OUTRO + 9.0

def verse_at(t):
    for vi, (a, b) in enumerate(VT):
        if a - (2.6 if TRIES[vi][2] else 0) <= t < b: return vi
    return None

def jump_t(L): return L["starts"][2]          # "jumped"

# ---------------- audio ----------------
def fiddle(mix, st, f, dur, amp=0.08):
    i0, n = int(st * K.SR), int(dur * K.SR); tt = np.arange(n) / K.SR
    ph = 2 * np.pi * np.cumsum(f * (1 + 0.008 * np.sin(2 * np.pi * 5.5 * tt))) / K.SR
    saw = sum(np.sin(k * ph) / k for k in range(1, 8))
    mix.add(st, amp * saw * np.minimum(1, tt / 0.05) * np.minimum(1, (dur - tt) / 0.06))

def build_audio(path):
    mix = B.Mixer(TOTAL)
    # hook: fiddle run, boing, MOO + whoosh over the moon, yay
    for k, n in enumerate(["C5", "E5", "G5", "C6", "G5", "E5"]): fiddle(mix, 0.1 + k * 0.16, K.NOTE[n], 0.18, 0.09)
    mix.add(1.0, F.animal_sound("moo", 0.6), 0.7); mix.boing(1.2, 0.3); mix.sweep(1.3, 1.4, 300, 1400, 0.12)
    mix.chime(2.7, (1046.5, 1318.5, 1568.0, 2093.0), 0.09); mix.add(3.0, B.word_yay(), 0.9, mouth="kid")
    K.groove(mix, 3.2, HOOK + MEET, 60 / 132, ["C", "G"], "waltz")
    for vi, (kind, who, banner) in enumerate(TRIES):
        v0, v1 = VT[vi]; beat = 60 / (132 if kind != "sleep" else 96)
        if banner: mix.riser(v0 - 2.6, 0.9, 0.12); mix.chime(v0 - 1.6, (783.99, 1046.5, 1318.5), 0.08)
        for L in [x for x in LINES if x["v"] == vi]:
            K.groove(mix, L["t0"], L["t1"], beat, CH[L["li"]], "waltz" if kind != "sleep" else "soft", 0.9)
            K.sing(mix, L, 0.85 if kind != "sleep" else 0.55, inst="toy" if kind != "sleep" else "glock", seed=vi * 17 + L["li"])
            if L["li"] == 0 and kind != "sleep":
                for n, s_, d in zip(L["notes"], L["starts"], L["durs"]): fiddle(mix, s_, K.NOTE[n], d * beat * 0.95, 0.05)
            if L["li"] == 1:
                jt = jump_t(L)
                snd = F.animal_sound("oink" if who == "pig" else "moo", 0.5) if who in ("cow", "pig", "all") else None
                if kind == "sleep": mix.add(jt, B.kid_voice([(0, "u"), (1, "u")], [(0, 300), (1, 240)], 0.8, 0.2, 9), 0.4); continue
                if snd is not None: mix.add(jt - 0.4, snd, 0.6)
                if kind == "hop": mix.boing(jt, 0.25); mix.thud(jt + 0.7, 0.6); mix.tone(jt + 0.9, 392, 0.3, 0.1, "pluck"); mix.tone(jt + 1.2, 370, 0.6, 0.1, "pluck")
                elif kind == "tramp":
                    for k in range(3): mix.boing(jt + k * 0.55, 0.25 + k * 0.05)
                    mix.sweep(jt + 1.65, 0.8, 900, 200, 0.1); mix.thud(jt + 2.4, 0.6)
                elif kind == "balloon": mix.sweep(jt, 1.6, 300, 900, 0.07); mix.pop(jt + 1.8, 0.8); mix.sweep(jt + 1.9, 0.6, 900, 200, 0.12); mix.thud(jt + 2.5, 0.6)
                elif kind == "stuck": mix.sweep(jt, 1.0, 300, 1200, 0.12); mix.thud(jt + 1.1, 0.5); mix.boing(jt + 1.2, 0.2)
                else:
                    mix.sweep(jt, 1.6, 300, 1500, 0.13); mix.chime(jt + 1.6, (1046.5, 1318.5, 1568.0, 2093.0), 0.08)
                    mix.add(jt + 1.8, B.word_yay(), 0.9, mouth="kid")
                    for k in range(5): mix.clap(jt + 2.2 + k * 0.18, 0.25)
                    if kind == "flip": mix.boing(jt, 0.3)
            if L["li"] == 2 and kind != "sleep":
                mix.add(L["starts"][3] + 0.1, B.load_clip("ha_ha_ha") if vi % 2 == 0 else Hh.woof(), 0.7, mouth="kid" if vi % 2 == 0 else None)
            if L["li"] == 3 and kind != "sleep":
                for k in range(8): mix.tone(L["starts"][2] + k * 0.14, 1400 if k % 2 else 1100, 0.07, 0.05, "pluck")   # tip-tap feet
    mix.chime(OUTRO + 0.3, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.07)
    K.groove(mix, OUTRO, TOTAL - 1, 60 / 96, ["C", "F", "G", "C"], "soft", 0.6)
    K.reverb(mix, 0.5)
    return mix.save(path, fade_out=3.0)

MOUTH = {}

# ---------------- drawing ----------------
def make_bg():
    img = Hh.SKY.copy(); d = ImageDraw.Draw(img)
    for (x, y, r, ph, sp) in Hh.STARS: Hh.tiny_star(d, x, y, r * 0.9, 0.8)
    d.ellipse([-300, 700, 1000, 1300], fill=(60, 110, 90)); d.ellipse([800, 720, 2300, 1300], fill=(55, 100, 85))
    d.rectangle([0, GROUND, W, H], fill=(70, 125, 95)); K.grass(d, W, GROUND + 6, col=(55, 105, 80), seed=4)
    # haystack (soft landing)
    for (x, y, r) in [(900, 905, 95), (980, 890, 110), (1060, 905, 95)]:
        d.ellipse([x - r, y - r * 0.8, x + r, y + r * 0.6], fill=(235, 195, 90), outline=OUTL, width=6)
    return img
BG = make_bg()

def moon(asleep=False):
    r = MOON_R; L = Image.new("RGBA", (2 * r + 80, 2 * r + 80), (0, 0, 0, 0)); d = ImageDraw.Draw(L); c = r + 40
    for k in range(6, 0, -1): d.ellipse([c - r - k * 6, c - r - k * 6, c + r + k * 6, c + r + k * 6], fill=(255, 240, 170, 14))
    d.ellipse([c - r, c - r, c + r, c + r], fill=(255, 238, 160), outline=OUTL, width=7)
    for (dx, dy, rr) in [(-60, -55, 22), (55, 60, 18), (70, -40, 12)]: d.ellipse([c + dx - rr, c + dy - rr, c + dx + rr, c + dy + rr], fill=(240, 215, 130))
    for s in (-1, 1):
        if asleep: d.arc([c + s * 45 - 20, c - 25, c + s * 45 + 20, c + 5], 20, 160, fill=OUTL, width=7)
        else: d.ellipse([c + s * 45 - 12, c - 30, c + s * 45 + 12, c + 2], fill=OUTL)
        d.ellipse([c + s * 75 - 20, c + 10, c + s * 75 + 20, c + 32], fill=(255, 175, 150))
    d.arc([c - 40, c + 5, c + 40, c + 55], 20, 160, fill=OUTL, width=7)
    return L
MOON_IMG, MOON_ZZ = moon(), moon(True)

_AL = {}
def animal_layer(kind, s, mouth=0.0, t=0.0):
    key = (kind, round(s, 2), mouth > 0.4, int(t * 4) % 2 if kind == "dog" else 0)
    if key not in _AL:
        L = Image.new("RGBA", (700, 640), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
        if kind == "dog": Hh.beast(d, "dog", 350, 600, s, t * 1.5, mouth="open" if mouth > 0.4 else "smile")
        elif kind == "frog": f = B.frog_img(s * 0.9); L.paste(f, (int(350 - f.width / 2), int(600 - f.height + 20)), f)
        else: F.animal(d, kind, 350, 600, s, 0.9 if mouth > 0.4 else 0.0, 0.3, False)
        _AL[key] = L
    return _AL[key]

def put_animal(img, kind, x, feet, s, rot=0.0, mouth=0.0, t=0.0):
    L = animal_layer(kind, s, mouth, t)
    if abs(rot) > 0.5: L = L.rotate(rot, resample=Image.BICUBIC, center=(350, 400))
    img.paste(L, (int(x - 350), int(feet - 600)), L)

def fiddle_draw(d, x, y, t, playing):
    d.ellipse([x - 55, y - 30, x + 55, y + 30], fill=(190, 110, 50), outline=OUTL, width=5)
    d.ellipse([x - 20, y - 10, x + 20, y + 10], fill=(90, 50, 20))
    d.line([(x + 50, y - 8), (x + 150, y - 40)], fill=(120, 70, 30), width=12)
    a = 0.6 * math.sin(t * 9) if playing else 0
    d.line([(x - 60 + 30 * a, y - 90), (x + 80 + 30 * a, y + 50)], fill=(240, 220, 180), width=6)

def dish_spoon(d, x, y, t, mode="run"):
    hop = abs(math.sin(t * 12)) * 18 if mode == "run" else 0
    d.ellipse([x - 70, y - 70 - hop, x + 70, y + 70 - hop], fill=(250, 250, 255), outline=OUTL, width=6)
    d.ellipse([x - 48, y - 48 - hop, x + 48, y + 48 - hop], outline=(120, 170, 230), width=5)
    Hh.face(d, x, y - 10 - hop, 1.6, closed=mode == "sleep")
    sx = x + 120; d.ellipse([sx - 34, y - 110 + hop, sx + 34, y - 20 + hop], fill=(210, 215, 230), outline=OUTL, width=6)
    d.rounded_rectangle([sx - 9, y - 30 + hop, sx + 9, y + 70 + hop], radius=8, fill=(210, 215, 230), outline=OUTL, width=5)
    Hh.face(d, sx, y - 70 + hop, 1.0, closed=mode == "sleep")
    for k, lx in enumerate((x - 30, x + 30, sx - 12, sx + 12)):
        ph = math.sin(t * 16 + k * 2) * 14 if mode == "run" else 0
        d.line([(lx, y + 60 - (hop if k < 2 else -hop)), (lx + ph, y + 115)], fill=OUTL, width=7)

def jumper_path(kind, u):
    """u 0..1 along the jump -> (x, feet_y, rot, extra)"""
    x0, x1 = COW_X, 1420
    if kind == "hop":
        h = 160 * math.sin(math.pi * clamp(u / 0.5)); return COW_X, GROUND - h, 0, None
    if kind == "tramp":
        k = min(2, int(u * 3.3)); w = (u * 3.3) % 1 if k < 2 else clamp((u * 3.3 - 2) / 1.3)
        h = [180, 330, 520][k] * math.sin(math.pi * w); return COW_X, GROUND - 50 - h, 0, "tramp"
    if kind == "balloon":
        if u < 0.6: return COW_X + 60 * u, GROUND - 580 * ease(u / 0.6), 6 * math.sin(u * 20), "balloons"
        k = clamp((u - 0.6) / 0.25); return COW_X + 36 + (980 - COW_X - 36) * k, GROUND - 580 + (580 - 40) * k * k, 90 * k, "popped"
    if kind == "stuck":
        if u < 0.35: k = u / 0.35; return x0 + (MOON_C[0] - x0) * k, GROUND - (GROUND - (MOON_C[1] - MOON_R + 10)) * math.sin(math.pi / 2 * k), 0, None
        if u < 0.85: return MOON_C[0], MOON_C[1] - MOON_R + 45 + 4 * math.sin(u * 40), 0, "stuck"
        k = (u - 0.85) / 0.15; return MOON_C[0] + 400 * k, MOON_C[1] - MOON_R + 10 + (GROUND - MOON_C[1] + MOON_R) * k * k, 0, None
    # yes / flip / all : big arc over the moon
    k = clamp(u / 0.75); x = x0 + (x1 - x0) * k
    y = GROUND - (GROUND - (MOON_C[1] - MOON_R - 120)) * math.sin(math.pi * k)
    return x, y, (360 * k if kind == "flip" else -10 * math.sin(math.pi * k)), None

def frame(t):
    img = BG.copy(); d = ImageDraw.Draw(img)
    vi = verse_at(t); L = K.line_at(LINES, t); km = B.mouth_at(MOUTH.get("kid"), t)
    kind = TRIES[vi][0] if vi is not None else ("sleep" if t >= OUTRO else "yes")
    sleepy = kind == "sleep" or t >= OUTRO
    for (x, y, r, ph, sp) in Hh.STARS[::3]:
        a = 0.5 + 0.5 * math.sin(t * sp + ph)
        if a > 0.85: B.star(d, x, y, r * 1.3, (255, 250, 200))
    stuck_on = False
    mi = MOON_ZZ if (sleepy and t > (VT[7][0] + 3 if t < OUTRO else 0)) else MOON_IMG
    img.paste(mi, (MOON_C[0] - mi.width // 2, MOON_C[1] - mi.height // 2 + int(6 * math.sin(t))), mi)
    d = ImageDraw.Draw(img)
    # jumpers
    jumpers = []
    jl = None
    if L is not None and vi is not None and L["li"] == 1: jl = L
    if jl is not None and kind != "sleep":
        jt = jump_t(jl); u = clamp((t - jt) / max(0.5, jl["t1"] - jt + 1.0))
        who = TRIES[vi][1]
        if who == "all":
            for j, (wk, s) in enumerate([("cow", 0.55), ("pig", 0.55), ("frog", 0.6)]):
                uu = clamp(u * 1.3 - j * 0.15); x, y, r, ex = jumper_path("yes", uu); jumpers.append((wk, x, y, r, ex, s))
        else:
            x, y, r, ex = jumper_path(kind, u); jumpers.append((who, x, y, r, ex, (0.45 if kind == "stuck" else 0.6) if who != "frog" else 0.7))
    if not jumpers:
        # resting positions
        jumpers.append(("cow", COW_X, GROUND, 0, None, 0.6))
        if vi is not None and vi >= 4: jumpers.append(("pig", COW_X + 230, GROUND + 10, 0, None, 0.5))
    for (wk, x, y, r, ex, s) in jumpers:
        if ex == "tramp" or kind == "tramp":
            d.rectangle([COW_X - 170, GROUND - 40, COW_X + 170, GROUND - 25], fill=(45, 110, 230), outline=OUTL, width=5)
            for lx in (COW_X - 150, COW_X + 150): d.line([(lx, GROUND - 30), (lx, GROUND + 10)], fill=OUTL, width=8)
        if ex == "balloons":
            for j, (bx, col) in enumerate([(-70, (232, 52, 52)), (0, (250, 200, 30)), (70, (45, 110, 230))]):
                d.line([(x, y - 330), (x + bx, y - 520)], fill=OUTL, width=3)
                d.ellipse([x + bx - 50, y - 640, x + bx + 50, y - 510], fill=col, outline=OUTL, width=5)
        put_animal(img, wk, x, y, s, r, 0.9 if (ex in ("stuck", "popped") or r) else 0.0); d = ImageDraw.Draw(img)
        if ex == "stuck": stuck_on = True
    if kind == "sleep" and vi is not None:
        put_animal(img, "pig", COW_X + 230, GROUND + 10, 0.5); d = ImageDraw.Draw(img)
        for k in range(3): d.text((COW_X + 60 + k * 30, 520 - k * 50 - (t * 30) % 40), "z", font=B.font(50 + k * 10), fill=(255, 255, 255), anchor="mm")
    # Barsy with the fiddle
    playing = L is not None and L["li"] == 0
    feet = GROUND + 20; hy = B.head_y(0.7, feet)
    B.put(img, "kid", 0.7, BARSY_X, feet - (abs(math.sin(t * 5)) * 14 if playing else 0), mirror=True,
          arm=120 if playing else (150 if (L is not None and L["li"] == 1 and kind not in ("hop", "sleep")) else 40), arm_l=-120 if playing else -40,
          mouth=km, eyes="half" if sleepy else "normal", blink=sleepy and (t % 2.4) < 1.2)
    d = ImageDraw.Draw(img)
    if not sleepy: fiddle_draw(d, BARSY_X + 70, hy + 150, t, playing)
    # the little dog
    laughing = L is not None and L["li"] == 2 and not sleepy
    put_animal(img, "dog", DOG_X, GROUND + 20 - (abs(math.sin(t * 9)) * 20 if laughing else 0), 0.8, 8 * math.sin(t * 12) if laughing else 0,
               0.9 if laughing else 0.0, t); d = ImageDraw.Draw(img)
    if laughing: B.bubble(d, DOG_X + 40, 540, "HA HA!", (232, 52, 52), pop(t - L["t0"], 0.25) * 0.8)
    if sleepy: d.text((DOG_X + 120, 600 - (t * 25) % 40), "z", font=B.font(60), fill=(255, 255, 255), anchor="mm")
    # dish & spoon
    if L is not None and L["li"] == 3 and not sleepy:
        u = clamp((t - L["starts"][2]) / (L["t1"] - L["starts"][2]))
        if vi is not None and vi % 2 == 0: x = W + 150 - (W + 400) * u
        else: x = -250 + (W + 400) * u
        dish_spoon(d, x, GROUND - 40, t)
    elif sleepy: dish_spoon(d, 1300, GROUND - 40, t, "sleep")
    # bubbles for the try results
    if jl is not None and kind != "sleep":
        jt = jump_t(jl); tt = t - jt
        msg = {"hop": ("Oops!", 0.7), "tramp": ("BOING!", 0.0), "balloon": ("POP!", 1.8), "stuck": ("Uh-oh!", 1.1),
               "yes": ("YAY!", 1.5), "flip": ("WOW!", 1.2), "all": ("YAY!", 1.6)}[kind]
        if tt > msg[1]: B.bubble(d, 1460, 470, msg[0], (232, 52, 52), pop(tt - msg[1], 0.25) * 0.95)
        if kind in ("yes", "flip", "all"): K.confetti(d, 1420, 600, tt - 1.5, 36)
    # texts
    if t < HOOK:
        x, y, r, ex = jumper_path("yes", clamp((t - 1.0) / 2.2)); put_animal(img, "cow", x, y, 0.6, r, 0.9); d = ImageDraw.Draw(img)
        B.rainbow_text(d, W / 2, 80, "HEY DIDDLE DIDDLE!", 112, max(0.92, pop(t, 0.3)))
        if t > 2.7: B.bubble(d, 1470, 470, "YAY!", (232, 52, 52), pop(t - 2.7, 0.25))
    elif t < HOOK + MEET:
        tl = t - HOOK
        for k, (nm, x, y) in enumerate([("BARSY", BARSY_X, 380), ("COW", COW_X, 560), ("DOG", DOG_X, 560), ("MOON", MOON_C[0], 460)]):
            B.big_text(d, (x, y), nm, 70, B.RAINBOW[k + 1], pop(tl - 0.4 - k * 1.2, 0.35))
        B.rainbow_text(d, W / 2, 80, "Hey Diddle Diddle", 100, pop(tl - 5.0, 0.4))
    elif vi is not None and t < VT[vi][0] and TRIES[vi][2]:
        bt = t - VT[vi][0]; B.big_text(d, (W / 2, 560), TRIES[vi][2], 110, (255, 220, 60), pop(bt + 2.6, 0.3) * clamp(-bt / 0.4))
    if L is not None: K.karaoke(d, L, t, W, 1020, dark=True, size=60)
    if t >= OUTRO:
        te = t - OUTRO
        B.big_text(d, (W / 2, 520), "Good night!", 120, (255, 220, 60), pop(te - 0.3, 0.4))
        B.subscribe_button(d, W / 2, 680, pop(te - 2.0, 0.4))
    if vi is not None:
        for j in range(len(TRIES)):
            xx = 60 + j * 46; d.ellipse([xx - 16, 40, xx + 16, 72], fill=(255, 215, 60) if j <= vi else (255, 255, 255), outline=OUTL, width=4)
    return B.cinematic(img, vignette=0.12)

def thumbnail(path):
    img = BG.copy(); img.paste(MOON_IMG, (MOON_C[0] - MOON_IMG.width // 2, MOON_C[1] - MOON_IMG.height // 2 + 80), MOON_IMG)
    put_animal(img, "cow", 1000, 300, 0.9, -12, 0.9)
    B.put(img, "kid", 0.85, 330, GROUND + 140, mirror=True, arm=120, arm_l=-120, mouth=0.8)
    d = ImageDraw.Draw(img); fiddle_draw(d, 410, B.head_y(0.85, GROUND + 140) + 180, 0.2, True)
    put_animal(img, "dog", 1650, GROUND + 120, 1.0, 0, 0.9, 0.0); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 120), "HEY DIDDLE DIDDLE!", 130, (255, 220, 60))
    B.bubble(d, 1540, 520, "WOW!", (232, 52, 52), 1.1)
    B.cinematic(img, vignette=0.1).resize((1280, 720), Image.LANCZOS).save(path, quality=92)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1), [(round(a, 1), round(b, 1)) for a, b in VT])
    K.main(sys.modules[__name__], "hey_diddle_diddle", (W, H))
