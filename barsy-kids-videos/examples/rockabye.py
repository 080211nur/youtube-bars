"""Rock-a-bye Baby — 16:9, ~3:10 night lullaby. Barsy's cradle hangs in a tree top; the wind rocks it; the bough
breaks... and the cradle floats down like a feather straight into Papa's arms. Then Papa rocks it under the tree,
fireflies, an owl, Froggy & Little Star cuddle in; last verse hummed while everyone falls asleep.
PD lyrics, original gentle melody & visuals (same night look as the Twinkle/Hush videos)."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import hush as Hh
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1920, 1080
GROUND = 930
PIV = (1080, 300)            # rope point on the branch
ROPE = 230
CRADLE_GROUND = (1080, GROUND - 10)
M = [(["E5", "G5", "E5", "D5", "C5", "E5", "G5", "A5", "G5"], [1.5, .5, 1, 1.5, .5, 1, 1, 1, 4]),
     (["F5", "A5", "F5", "E5", "D5", "E5", "F5", "E5", "D5"], [1.5, .5, 1, 1.5, .5, 1, 1, 1, 4]),
     (["E5", "G5", "E5", "D5", "C5", "E5", "G5", "A5", "G5"], [1.5, .5, 1, 1.5, .5, 1, 1, 1, 4]),
     (["A5", "G5", "F5", "E5", "D5", "E5", "F5", "E5", "D5", "C5"], [1, 1, 1, 1.5, .5, 1, 1, .5, .5, 4.5])]
CH = [["C", "C", "Am", "C"], ["F", "Dm", "G", "G"], ["C", "C", "Am", "C"], ["F", "G", "G", "C"]]
TXT = ["Rock ~a ~bye, ba ~by, on the tree top,", "when the wind blows, the cra ~dle will rock.",
       "When the bough breaks, the cra ~dle will fall,", "and down will come ba ~by, cra ~dle and all."]
HUM = ["Mm mm mm, mm mm, mm mm mm mm,", "mm mm mm mm, mm mm mm mm mm.", "Mm mm mm mm, mm mm mm mm mm,", "mm mm mm mm mm mm, mm mm mm mm."]
BEAT = 60 / 84
HOOK, MEET = 6.5, 7.5
VERSES = ["tree", "rock", "friends", "hum"]
LINES = []; VT = []
t = HOOK + MEET
for vi, kind in enumerate(VERSES):
    t += 2.0 if vi else 0; v0 = t
    for li in range(4):
        L = K.line((HUM if kind == "hum" else TXT)[li], M[li][0], M[li][1], t, BEAT, rest=0, v=vi, li=li)
        LINES.append(L); t = L["t1"]
    VT.append((v0, t))
OUTRO = t; TOTAL = OUTRO + 12.0
FALL0 = LINES[3]["starts"][0]; FALL1 = LINES[3]["t1"] - 1.0      # cradle floats down during line 4 of verse 1
BREAK = LINES[2]["starts"][2]                                   # "bough breaks"

def verse_at(t):
    for vi, (a, b) in enumerate(VT):
        if a - 2.0 <= t < b: return vi
    return None

# ---------------- audio ----------------
def wind(dur, seed=2):
    n = int(dur * K.SR); x = np.random.RandomState(seed).randn(n)
    for _ in range(2): x = np.convolve(x, np.ones(60) / 60, mode="same")
    tt = np.arange(n) / K.SR; return x * 6 * np.sin(np.pi * tt / dur) ** 2

def hoot():
    a = B.kid_voice([(0, "u"), (1, "u")], [(0, 330), (1, 300)], 0.35, 0.35, 3)
    b = B.kid_voice([(0, "u"), (1, "u")], [(0, 300), (1, 260)], 0.6, 0.35, 4)
    return np.concatenate([a, np.zeros(int(0.12 * K.SR)), b])

def build_audio(path):
    mix = B.Mixer(TOTAL)
    # hook: wind, crack, slide-whistle float, "got you" chime, title music box
    mix.add(0.0, wind(1.6), 0.25); mix.snare(0.9, 0.5); mix.thud(0.95, 0.3)
    mix.sweep(1.2, 1.6, 1400, 500, 0.09); mix.chime(2.9, (1046.5, 1318.5, 1568.0), 0.07)
    mix.add(3.0, B.load_clip("ha_ha_ha"), 0.7, mouth="kid")
    for k, n in enumerate(M[0][0]): mix.add(4.0 + k * 0.4, Hh.box(K.NOTE[n], 1.6), 0.13)
    K.groove(mix, 4.0, HOOK + MEET, BEAT, ["C", "Am", "F", "G"], "waltz", 0.6)
    mix.add(HOOK + 2.0, hoot(), 0.5)
    for vi, kind in enumerate(VERSES):
        v0, v1 = VT[vi]
        if vi: mix.chime(v0 - 1.6, (783.99, 1046.5), 0.05)
        for L in [x for x in LINES if x["v"] == vi]:
            K.groove(mix, L["t0"], L["t1"], BEAT, CH[L["li"]], "waltz", 0.6)
            for n, s_, d in zip(L["notes"], L["starts"], L["durs"]):
                mix.add(s_, Hh.box(K.NOTE[n], d * BEAT + 1.2), 0.17 if kind != "hum" else 0.12)
                mix.add(s_, B.la(K.NOTE[n], max(0.2, d * BEAT * 0.9), int(s_ * 10)) * 1.2, 0.35 if kind != "hum" else 0.2, mouth="kid" if kind != "hum" else None)
                if kind == "hum": mix.tone(s_, K.NOTE[n] / 2, d * BEAT, 0.05, "flute")
            if L["li"] == 1: mix.add(L["t0"], wind(L["t1"] - L["t0"]), 0.12 if vi == 0 else 0.05)
        if vi == 2: mix.add(v0 + 3.0, hoot(), 0.4)
    mix.snare(BREAK, 0.4); mix.tone(BREAK + 0.05, 180, 0.4, 0.15, "bass")
    mix.sweep(FALL0, FALL1 - FALL0, 1500, 500, 0.07)
    mix.chime(FALL1, (1046.5, 1318.5, 1568.0, 2093.0), 0.07)
    mix.add(FALL1 + 0.3, B.word_yay() * 0.6, 0.6, mouth="kid")
    for k, n in enumerate(["G5", "E5", "C5", "G4", "C5"]): mix.add(OUTRO + 0.5 + k * 1.2, Hh.box(K.NOTE[n], 3.0), 0.12)
    K.groove(mix, OUTRO, TOTAL - 2, BEAT, ["C", "F", "C"], "soft", 0.5)
    K.reverb(mix, 0.8)
    return mix.save(path, fade_out=4.0)

MOUTH = {}

# ---------------- drawing ----------------
def make_bg():
    img = Hh.SKY.copy(); d = ImageDraw.Draw(img)
    for (x, y, r, ph, sp) in Hh.STARS: Hh.tiny_star(d, x, y, r * 0.8, 0.7)
    d.ellipse([-400, 760, 1200, 1300], fill=(48, 80, 90)); d.ellipse([900, 780, 2400, 1300], fill=(44, 74, 88))
    d.rectangle([0, GROUND, W, H], fill=(52, 92, 92)); K.grass(d, W, GROUND + 6, col=(40, 78, 80), seed=8)
    # tree trunk + branch
    d.polygon([(560, GROUND + 20), (620, 300), (700, 280), (760, GROUND + 20)], fill=(120, 80, 60), outline=OUTL, width=7)
    d.polygon([(660, 330), (1180, 280), (1190, 310), (680, 380)], fill=(120, 80, 60), outline=OUTL, width=7)
    for (x, y, r) in [(520, 220, 170), (700, 140, 190), (880, 210, 160), (420, 330, 130), (1040, 200, 130), (1210, 230, 110)]:
        d.ellipse([x - r, y - r, x + r, y + r], fill=(40, 95, 75), outline=OUTL, width=6)
    for (x, y, r) in [(520, 220, 140), (700, 140, 160), (880, 210, 130), (420, 330, 100), (1040, 200, 100), (1210, 230, 85)]:
        d.ellipse([x - r, y - r, x + r, y + r], fill=(50, 112, 86))
    img.paste(Hh.MOON, (1560, 20), Hh.MOON)
    return img
BG = make_bg()

_BL = {}
def barsy_head(closed):
    if closed not in _BL:
        L, _ = B.character("kid", blink=closed, arm=150, arm_l=-150); L = Hh.nightcap(L)
        s = 0.42; L = L.resize((int(B.LW * s), int(B.LH * s)), Image.LANCZOS).transpose(Image.FLIP_LEFT_RIGHT)
        _BL[closed] = L
    return _BL[closed]

def cradle_layer(closed, rope=True, wave=False):
    """cradle hanging from (300, 40) of a 600x620 layer"""
    L = Image.new("RGBA", (600, 640), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    top = 40; cy = top + ROPE
    if rope:
        for dx in (-150, 150): d.line([(300, top), (300 + dx, cy + 20)], fill=(230, 210, 170), width=7)
        d.ellipse([288, top - 12, 312, top + 12], fill=(230, 210, 170), outline=OUTL, width=3)
    b = barsy_head(closed); L.paste(b, (int(300 - b.width / 2), int(cy + 150 - b.height + 25)), b)
    d = ImageDraw.Draw(L)
    d.chord([120, cy - 40, 480, cy + 200], 0, 180, fill=(205, 150, 90), outline=OUTL, width=7)
    d.rounded_rectangle([110, cy + 10, 490, cy + 48], radius=18, fill=(255, 190, 210), outline=OUTL, width=6)
    for k in range(5): d.line([(160 + k * 70, cy + 60), (175 + k * 70, cy + 150)], fill=(180, 125, 70), width=6)
    if not rope:
        d.arc([90, cy + 120, 510, cy + 230], 20, 160, fill=(170, 115, 70), width=16)
    return L
CL = {}
def cradle(closed, rope):
    k = (closed, rope)
    if k not in CL: CL[k] = cradle_layer(closed, rope)
    return CL[k]

def owl(d, x, y, t, sleepy):
    d.ellipse([x - 55, y - 70, x + 55, y + 70], fill=(150, 110, 80), outline=OUTL, width=6)
    d.ellipse([x - 38, y - 10, x + 38, y + 60], fill=(220, 190, 150))
    for s in (-1, 1):
        d.polygon([(x + s * 30, y - 62), (x + s * 50, y - 95), (x + s * 54, y - 55)], fill=(150, 110, 80), outline=OUTL, width=4)
        d.ellipse([x + s * 26 - 22, y - 48, x + s * 26 + 22, y - 4], fill=(255, 255, 255), outline=OUTL, width=4)
        if sleepy or (t % 4) < 0.15: d.arc([x + s * 26 - 14, y - 34, x + s * 26 + 14, y - 14], 20, 160, fill=OUTL, width=5)
        else: d.ellipse([x + s * 26 - 9, y - 34, x + s * 26 + 9, y - 16], fill=OUTL)
    d.polygon([(x - 8, y - 6), (x + 8, y - 6), (x, y + 8)], fill=(250, 170, 40), outline=OUTL)

def leaves(d, t, n, strength):
    rnd = random.Random(12)
    for i in range(n):
        ph = rnd.uniform(0, 1); sp = rnd.uniform(0.1, 0.2)
        u = (t * sp + ph) % 1; x = 300 + u * 1700 + 40 * math.sin(t * 2 + i); y = 150 + rnd.uniform(0, 500) + u * 300
        d.ellipse([x - 14, y - 7, x + 14, y + 7], fill=(70, 140, 90), outline=OUTL, width=2)

def frame(t):
    img = BG.copy(); d = ImageDraw.Draw(img)
    vi = verse_at(t); L = K.line_at(LINES, t); km = B.mouth_at(MOUTH.get("kid"), t)
    hum = vi == 3 or t >= OUTRO
    for (x, y, r, ph, sp) in Hh.STARS[::4]:
        if math.sin(t * sp + ph) > 0.7: B.star(d, x, y, r * 1.2, (255, 250, 210))
    windy = (L is not None and L["li"] == 1) or t < 1.0
    if windy: leaves(d, t, 14, 1)
    # fireflies from verse 2
    if t > VT[1][0] - 2 or t < HOOK:
        for (fx, fy, ph, sp) in Hh.FLIES:
            x = fx + 40 * math.sin(t * sp + ph); y = fy - 120 + 30 * math.cos(t * sp * 1.3 + ph)
            a = 0.5 + 0.5 * math.sin(t * 3 + ph)
            d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=(int(200 + 55 * a), int(230 + 25 * a), 120))
    owl(d, 820, 250, t, hum and t > VT[3][0] + 8)
    # cradle: hanging (before the fall), falling, caught, then on the ground
    asleep = (vi == 3 and t > VT[3][0] + 10) or t >= OUTRO
    papa_x, papa_hold = 1420, False
    if t < HOOK:
        if t < 0.9: st = "hang"; ang = 10 * math.sin(t * 4)
        elif t < 2.9: st = "fall"; u = (t - 0.9) / 2.0
        else: st = "held"
        fall_u = (t - 0.9) / 2.0 if st == "fall" else 1.0
    elif t < FALL0:
        st = "hang"; ang = (13 if windy else 6) * math.sin(t * (2.2 if windy else 1.3)); fall_u = 0
    elif t < FALL1:
        st = "fall"; fall_u = (t - FALL0) / (FALL1 - FALL0)
    elif t < VT[1][0] - 1.0 and t >= HOOK:
        st = "held"; fall_u = 1.0
    else:
        st = "ground"; fall_u = 1.0
    if st in ("fall", "held"):
        papa_x = 1400
    papa_feet = GROUND + 20
    hy = B.head_y(0.85, papa_feet)
    if st == "hang":
        Lc = cradle(False, True).rotate(ang, resample=Image.BICUBIC, center=(300, 40))
        img.paste(Lc, (PIV[0] - 300, PIV[1] - 40), Lc)
    if st in ("fall", "held"):
        B.put(img, "papa", 0.85, papa_x, papa_feet, arm=150 if st == "fall" else 110, arm_l=-150 if st == "fall" else -110,
              look=(0, -14) if st == "fall" else (0, 0), mouth=0.6 if st == "fall" else 0, laugh=st == "held")
    if st == "fall":
        u = clamp(fall_u); x = PIV[0] + (papa_x - PIV[0]) * u + 60 * math.sin(u * 9) * (1 - u); y = PIV[1] + (hy - PIV[1]) * ease(u)
        Lc = cradle(False, False).rotate(14 * math.sin(u * 9) * (1 - u), resample=Image.BICUBIC, center=(300, 300))
        img.paste(Lc, (int(x - 300), int(y - 40)), Lc)
        d = ImageDraw.Draw(img); d.chord([x - 160, y - 30, x + 160, y + 150], 180, 360, fill=(70, 150, 95), outline=OUTL, width=6)
        for dx in (-140, 140): d.line([(x + dx, y + 60), (x + dx * 0.9, y + 280)], fill=(230, 210, 170), width=4)
    if st == "held":
        Lc = cradle(False, False); img.paste(Lc, (int(papa_x - 300), int(hy - 40)), Lc)
        d = ImageDraw.Draw(img)
        for k in range(4):
            tt = (t * 0.7 + k * 0.25) % 1; B.heart(d, papa_x - 160 + k * 100, hy - 120 - 160 * tt, 18, (255, 120, 160))
    elif st == "ground" or st == "hang":
        if st == "ground":
            ang = 7 * math.sin(t * 1.4)
            Lc = cradle(asleep, False).rotate(ang, resample=Image.BICUBIC, center=(300, 40 + ROPE + 180))
            img.paste(Lc, (CRADLE_GROUND[0] - 300, CRADLE_GROUND[1] - (40 + ROPE + 200)), Lc)
        pk = 1.0 if st == "ground" else clamp((t - (FALL0 - 3.0)) / 2.0) if t > HOOK else 0
        px = 2150 - (2150 - 1420) * ease(pk)
        B.put(img, "papa", 0.85, px, papa_feet, arm=100 + 20 * math.sin(t * 1.4) if st == "ground" else 40, arm_l=-28,
              eyes="half" if hum else "normal", look=(-12, 0), mouth=0.0)
    d = ImageDraw.Draw(img)
    # friends (verse 3+)
    if vi is not None and vi >= 2 or t >= OUTRO:
        k = clamp((t - (VT[2][0] - 2)) / 2.0)
        K.frog(img, 760 + 40 * (1 - k), GROUND + 15, 0.5); d = ImageDraw.Draw(img)
        B.star_char(d, 1250, 560 - 160 * (1 - ease(k)) + 10 * math.sin(t), 55, 0.1 * math.sin(t * 0.8))
        if asleep:
            for j, (zx, zy) in enumerate([(1120, 620), (820, 840), (1320, 500)]):
                d.text((zx, zy - (t * 25 + j * 13) % 40), "z", font=B.font(46), fill=(255, 255, 255), anchor="mm")
    # texts
    if t < HOOK:
        if 0.9 < t < 2.9: B.bubble(d, 1450, 320, "Uh-oh!", (232, 52, 52), pop(t - 0.9, 0.25) * 0.85)
        if t >= 2.9: B.bubble(d, 1460, 360, "Got you!", (45, 110, 230), pop(t - 2.9, 0.25) * 0.85)
        B.big_text(d, (W / 2, 90), "ROCK-A-BYE BABY", 110, (255, 220, 60), pop(t - 3.6, 0.4))
    elif t < HOOK + MEET:
        B.big_text(d, (W / 2, 90), "Rock-a-bye Baby", 104, (255, 220, 60), 1.0 if t - HOOK > 0 else 0)
        B.big_text(d, (W / 2, 200), "a lullaby with Barsy & Papa", 60, (255, 255, 255), pop(t - HOOK - 1.0, 0.4))
    elif BREAK <= t < BREAK + 1.5:
        B.bubble(d, 1250, 200, "Crack!", (250, 140, 30), pop(t - BREAK, 0.2) * 0.8)
    elif FALL1 <= t < FALL1 + 2.5:
        B.bubble(d, 1460, 360, "Got you!", (45, 110, 230), pop(t - FALL1, 0.25) * 0.85)
    if L is not None: K.karaoke(d, L, t, W, 1022, dark=True, size=60)
    if t >= OUTRO:
        te = t - OUTRO
        B.big_text(d, (W / 2, 120), "Sweet dreams!", 120, (255, 220, 60), pop(te - 0.5, 0.5))
        B.subscribe_button(d, W / 2, 270, pop(te - 3.0, 0.4))
    # gentle darkening at the very end
    if t > TOTAL - 4:
        k = clamp((t - (TOTAL - 4)) / 4) * 0.6; img = Image.blend(img, Image.new("RGB", img.size, (10, 10, 30)), k)
    return B.cinematic(img, vignette=0.14)

def thumbnail(path):
    img = BG.copy()
    Lc = cradle(False, True).rotate(8, resample=Image.BICUBIC, center=(300, 40)); img.paste(Lc, (PIV[0] - 300, PIV[1] - 40), Lc)
    B.put(img, "papa", 0.85, 1500, GROUND + 20, arm=150, arm_l=-150, look=(-14, -12), mouth=0.6)
    d = ImageDraw.Draw(img); owl(d, 820, 250, 1.0, False)
    for (fx, fy, ph, sp) in Hh.FLIES[:10]: d.ellipse([fx - 9, fy - 129, fx + 9, fy - 111], fill=(250, 250, 120))
    B.big_text(d, (W / 2, 840), "ROCK-A-BYE BABY", 140, (255, 220, 60))
    B.cinematic(img, vignette=0.12).resize((1280, 720), Image.LANCZOS).save(path, quality=92)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1), [(round(a, 1), round(b, 1)) for a, b in VT], "fall", round(FALL0, 1), round(FALL1, 1))
    K.main(sys.modules[__name__], "rock_a_bye_baby", (W, H), lufs=-18)
