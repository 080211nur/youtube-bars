"""Five Little Speckled Frogs — 16:9, ~4 min. Five Froggies on a log over a pond, catch bugs (yum yum!),
one jumps in each verse (boing + SPLASH + glub glub), Barsy counts on the bank. 'No frogs?' -> SURPRISE, all pop up,
hop back counting 1-5, then a SUPER FAST round. Traditional PD song, original melody arrangement + visuals."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1920, 1080
WATER = 690
LOG = (560, 1600, 600)          # x0, x1, top y
SPOTS = [690, 890, 1090, 1290, 1480]
SWIM = [(1500, 860), (1680, 800), (1350, 930), (1780, 940), (1580, 990)]
NUM = ["Five", "Four", "Three", "Two", "One"]
NEXT = ["four", "three", "two", "one", "no"]

def durs(n, total=8.0, pat=(1, 0.5)):
    d = K.rhythm(n, list(pat)); d[-1] = 0; d[-1] = max(1.0, total - sum(d)); return d

M = [["G4", "G4", "C5", "C5", "D5", "E5"], ["E5", "D5", "C5", "D5", "E5", "C5"],
     ["C5", "C5", "D5", "E5", "E5", "D5", "C5", "D5", "G5", "G5"],
     ["G4", "C5", "C5", "C5", "D5", "E5"], ["E5", "D5", "C5", "D5", "E5", "C5"],
     ["G4", "G4", "C5", "C5", "D5", "D5", "E5", "D5", "C5", "C5"]]
CH = [["C"], ["G"], ["F", "C"], ["C"], ["G"], ["G", "C"]]

HOOK, MEET = 5.0, 7.0
LINES = []; VT = []
t = HOOK + MEET

def add_round(t, bpm, rnd):
    beat = 60 / bpm
    for vi in range(5):
        v0 = t
        n = NUM[vi]; nx = NEXT[vi]
        texts = [f"{n} lit ~tle speck ~led frogs", "sat on a speck ~led log,", "eat ~ing some most de ~li ~cious bugs, yum yum!",
                 "One jumped in ~to the pool,", "where it was nice and cool,", f"then there were {nx} green speck ~led frogs, glub glub!"]
        for li, (tx, mel) in enumerate(zip(texts, M)):
            L = K.line(tx, mel, durs(len(mel)), t, beat, rest=0.0, v=vi, li=li, rnd=rnd)
            LINES.append(L); t = L["t1"]
        VT.append((v0, t, rnd, vi)); t += 0.6 if rnd == 0 else 0.2
    return t

BPM = {0: 120, 2: 180, 1: 210}          # 0 = first round, 2 = SING ALONG round, 1 = SUPER FAST round
t = add_round(t, BPM[0], 0)
SURPRISE = t; COUNTUP = SURPRISE + 5.0; SING_BANNER = COUNTUP + 7.5
t = add_round(SING_BANNER + 3.0, BPM[2], 2)
FAST_BANNER = t + 0.4
t = add_round(FAST_BANNER + 3.0, BPM[1], 1)
OUTRO = t + 0.4; TOTAL = OUTRO + 10.0

def verse_at(t):
    for (a, b, r, vi) in VT:
        if a <= t < b + (0.6 if r == 0 else 0.2): return (a, b, r, vi)
    return None

def jump_t(vi, rnd):
    L = next(x for x in LINES if x["v"] == vi and x["rnd"] == rnd and x["li"] == 3); return L["t0"]

def yum_t(vi, rnd):
    L = next(x for x in LINES if x["v"] == vi and x["rnd"] == rnd and x["li"] == 2); return L["starts"][-2]

def glub_t(vi, rnd):
    L = next(x for x in LINES if x["v"] == vi and x["rnd"] == rnd and x["li"] == 5); return L["starts"][-2]

# ---------------- audio ----------------
def splash_noise(dur=0.6):
    n = int(dur * K.SR); x = np.random.RandomState(8).randn(n); x = np.convolve(x, np.ones(9) / 9, mode="same")
    return x * np.exp(-np.arange(n) / K.SR * 6) * 1.4

def build_audio(path):
    mix = B.Mixer(TOTAL)
    # hook: frog jumps, splash, glub glub, yay
    mix.boing(0.3, 0.35); mix.sweep(0.3, 0.6, 400, 1200, 0.1); mix.add(0.95, splash_noise(), 0.5); mix.poof(0.95, 0.4)
    mix.pop(1.6, 0.4); mix.pop(1.85, 0.4); mix.add(2.3, B.word_yay(), 0.9, mouth="kid")
    K.groove(mix, 2.0, HOOK + MEET, 0.5, ["C", "G", "F", "G"], gain=0.8)
    for k in range(5): mix.tone(HOOK + 1.0 + k * 0.9, K.NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.4, 0.12, "glock")
    for (v0, v1, rnd, vi) in VT:
        bpm = BPM[rnd]; beat = 60 / bpm
        for L in [x for x in LINES if x["v"] == vi and x["rnd"] == rnd]:
            K.groove(mix, L["t0"], L["t1"], beat, CH[L["li"]], "bouncy", 0.85)
            K.sing(mix, L, 0.9, seed=vi * 40 + L["li"] * 7 + rnd * 300)
        yt = yum_t(vi, rnd); mix.sweep(yt - 0.25, 0.2, 500, 1500, 0.08); mix.pop(yt, 0.3)
        jt = jump_t(vi, rnd); mix.boing(jt + 0.05, 0.3); mix.add(jt + 0.6, splash_noise(), 0.45); mix.poof(jt + 0.6, 0.35)
        gt = glub_t(vi, rnd); mix.pop(gt, 0.35); mix.pop(gt + beat, 0.35)
        if vi == 4: mix.add(v1 + 0.1, B.word_wow(), 0.7, mouth="kid")
    # surprise + count up
    for k in range(10): mix.pop(SURPRISE + 1.0 + k * 0.12, 0.15)
    mix.riser(SURPRISE + 0.5, 1.6, 0.18); mix.add(SURPRISE + 2.2, splash_noise(0.9), 0.6); mix.chime(SURPRISE + 2.25, (1046.5, 1318.5, 1568.0, 2093.0), 0.1)
    mix.add(SURPRISE + 2.9, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    K.groove(mix, COUNTUP, SING_BANNER, 0.5, ["C", "G", "F", "C"], gain=0.7)
    for k in range(5):
        tt = COUNTUP + 0.6 + k * 1.2; mix.boing(tt, 0.25); mix.tone(tt + 0.3, K.NOTE[["C5", "D5", "E5", "F5", "G5"][k]], 0.5, 0.15, "bell")
    mix.add(COUNTUP + 6.6, B.word_yay(), 0.9, mouth="kid")
    mix.riser(SING_BANNER, 1.2, 0.15); mix.chime(SING_BANNER + 1.0, (783.99, 1046.5, 1318.5), 0.08)
    K.groove(mix, SING_BANNER + 1.6, SING_BANNER + 3.0, 60 / BPM[2], ["G"], gain=0.6)
    mix.riser(FAST_BANNER, 1.2, 0.15); mix.sweep(FAST_BANNER + 1.2, 0.6, 400, 1800, 0.15)
    K.groove(mix, FAST_BANNER + 1.6, FAST_BANNER + 3.0, 60 / BPM[1], ["G"], gain=0.6)
    K.groove(mix, OUTRO, TOTAL, 0.5, ["C", "F", "G", "C"])
    mix.add(OUTRO + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.chime(OUTRO + 2.0, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.09)
    return mix.save(path)

MOUTH = {}

# ---------------- drawing ----------------
def make_bg():
    img = B.gradient(W, H, (130, 205, 250), (215, 240, 255)); d = ImageDraw.Draw(img)
    K.cloud(d, 300, 140, 1.0); K.cloud(d, 1250, 110, 0.8)
    d.ellipse([-200, 380, 900, 820], fill=(150, 210, 120)); d.ellipse([1100, 400, 2200, 820], fill=(140, 200, 110))
    for x in range(-40, W + 80, 150):  # far reeds/bushes
        d.ellipse([x, 560, x + 190, 700], fill=(95, 165, 85), outline=OUTL, width=4)
    d.rectangle([0, WATER, W, H], fill=(90, 170, 235))
    for k in range(14):
        y = WATER + 40 + k * 28; x0 = (k * 173) % 1700
        d.line([(x0, y), (x0 + 140, y)], fill=(160, 215, 255), width=5)
    # left bank
    d.polygon([(0, 640), (380, 660), (520, 760), (470, 1080), (0, 1080)], fill=(120, 195, 90), outline=OUTL)
    d.rectangle([0, 960, 470, H], fill=(120, 195, 90))
    K.grass(d, 480, 650, seed=3, n=50); K.flowers(d, 420, 700, 1000, seed=2, n=12)
    # lily pads
    for (x, y, r) in [(1650, 760, 60), (1180, 1010, 70), (820, 930, 55), (1820, 1030, 65)]:
        d.pieslice([x - r, y - r * 0.4, x + r, y + r * 0.4], 30, 350, fill=(70, 160, 80), outline=OUTL, width=4)
    return img
BG = make_bg()

def draw_log(d):
    x0, x1, y = LOG
    d.rounded_rectangle([x0, y, x1, y + 110], radius=55, fill=(150, 100, 60), outline=OUTL, width=7)
    for k in range(8):
        xx = x0 + 120 + k * 105; d.arc([xx - 30, y + 20, xx + 30, y + 90], 200, 340, fill=(115, 75, 45), width=5)
    for k in range(14):  # speckles
        oy = random.Random(k).randint(0, 50); d.ellipse([x0 + 60 + k * 62, y + 25 + oy, x0 + 74 + k * 62, y + 39 + oy], fill=(120, 80, 50))
    d.ellipse([x1 - 70, y, x1 + 40, y + 110], fill=(205, 160, 110), outline=OUTL, width=7)
    d.ellipse([x1 - 45, y + 25, x1 + 15, y + 85], outline=(160, 115, 70), width=5)

_FR = {}
def frog_at(img, x, base, s=0.56, rot=0.0):
    key = (round(s, 2), int(rot) // 6 * 6)
    if key not in _FR: _FR[key] = B.frog_img(key[0], key[1])
    L = _FR[key]; img.paste(L, (int(x - L.width / 2), int(base - L.height + 30 * s)), L)

def bug(d, x, y, t, k):
    d.ellipse([x - 14, y - 10, x + 14, y + 10], fill=(60, 60, 80), outline=OUTL, width=3)
    fl = 10 * abs(math.sin(t * 30 + k))
    d.ellipse([x - 18, y - 22 - fl, x - 2, y - 6], fill=(220, 240, 255), outline=OUTL, width=2)
    d.ellipse([x + 2, y - 22 - fl, x + 18, y - 6], fill=(220, 240, 255), outline=OUTL, width=2)

def splash(d, x, y, tt, big=1.0):
    if not 0 <= tt < 0.9: return
    for k in range(11):
        a = math.pi + k * math.pi / 10; v = (320 + 80 * (k % 3)) * big
        px = x + math.cos(a) * v * tt; py = y + math.sin(a) * v * tt * 1.5 + 900 * tt * tt
        d.ellipse([px - 15, py - 15, px + 15, py + 15], fill=(150, 210, 255), outline=OUTL, width=3)
    r = 60 + 260 * tt; d.ellipse([x - r, y - r * 0.25, x + r, y + r * 0.25], outline=(200, 235, 255), width=6)

def swimmer(d, x, y, t, k):
    bob = 6 * math.sin(t * 3 + k); S = 1.35
    d.ellipse([x - 60 * S, y - 14 + bob, x + 60 * S, y + 18 + bob], outline=(200, 235, 255), width=5)
    for sx in (-1, 1):
        cx = x + sx * 26 * S; cy = y - 25 * S + bob
        d.ellipse([cx - 22 * S, cy - 21 * S, cx + 22 * S, cy + 21 * S], fill=(80, 190, 90), outline=OUTL, width=4)
        d.ellipse([cx - 11 * S, cy - 11 * S, cx + 11 * S, cy + 11 * S], fill=(255, 255, 255))
        d.ellipse([cx - 5 * S, cy - 5 * S, cx + 6 * S, cy + 6 * S], fill=OUTL)

def state(t):
    """frogs on log (count), jumper progress, swimmers count, hidden (surprise)"""
    S = dict(on=5, jump=None, swim=0, hidden=False, L=None, tongue=None, rise=None, cheer=0.0, count=5)
    if t < HOOK:
        u = (t - 0.3) / 0.65
        S["on"] = 4 if t >= 0.3 else 5; S["jump"] = (4, u) if 0 <= u < 1 else None; S["swim"] = 1 if t >= 0.95 else 0
        S["count"] = 4 if t > 1.0 else 5; S["cheer"] = clamp((t - 2.2) / 0.3); return S
    if t < HOOK + MEET: return S
    v = verse_at(t)
    if v is not None:
        a, b, rnd, vi = v; S["on"] = 5 - vi; S["swim"] = vi; S["count"] = 5 - vi
        L = K.line_at([x for x in LINES if x["v"] == vi and x["rnd"] == rnd], t); S["L"] = L
        jt = jump_t(vi, rnd); dur = 0.6 if rnd == 0 else 0.45
        if t >= jt:
            S["on"] = 4 - vi; u = (t - jt) / dur
            if u < 1: S["jump"] = (4 - vi, u)
            else: S["swim"] = vi + 1
        if t >= glub_t(vi, rnd): S["count"] = 4 - vi
        yt = yum_t(vi, rnd)
        if yt - 0.35 <= t < yt + 0.3: S["tongue"] = (vi % max(1, 5 - vi), clamp(1 - abs(t - yt) / 0.35))
        S["cheer"] = 1.0 if L is not None and L["li"] == 5 and t > glub_t(vi, rnd) else 0.0
        return S
    if SURPRISE <= t < COUNTUP:
        tl = t - SURPRISE; S["on"] = 0; S["swim"] = 5 if tl < 1.0 else 0; S["count"] = 0
        if tl >= 2.2: S["rise"] = tl - 2.2; S["cheer"] = 1.0
        return S
    if COUNTUP <= t < SING_BANNER:
        tl = t - COUNTUP; n = sum(1 for k in range(5) if tl >= 0.6 + k * 1.2 + 0.3)
        S["on"] = n; S["count"] = n; S["swim"] = 5 - n; S["cheer"] = 1.0
        for k in range(5):
            u = (tl - 0.6 - k * 1.2) / 0.3
            if 0 <= u < 1: S["jump"] = (k, -u); S["on"] = k
        return S
    if FAST_BANNER <= t < FAST_BANNER + 3.0 or SING_BANNER <= t < SING_BANNER + 3.0: S["cheer"] = 1.0; return S
    if t >= OUTRO: S["cheer"] = 1.0
    return S

def frame(t):
    img = BG.copy(); d = ImageDraw.Draw(img); S = state(t)
    km = B.mouth_at(MOUTH.get("kid"), t)
    K.sun(d, 1780, 150, 80, t)
    # bugs
    for k in range(4):
        bx = 900 + 380 * math.sin(t * 0.7 + k * 1.7); by = 330 + 70 * math.sin(t * 1.3 + k)
        bug(d, bx, by, t, k)
    draw_log(d)
    # swimmers
    for k in range(S["swim"]): swimmer(d, *SWIM[k], t, k)
    # frogs on the log
    hop = abs(math.sin(t * 6)) * 14 * S["cheer"]
    for k in range(S["on"]):
        frog_at(img, SPOTS[k], LOG[2] + 8 - hop * ((k % 2) * 2 - 1 if hop else 0))
    d = ImageDraw.Draw(img)
    if S["tongue"] is not None:
        k, z = S["tongue"]; fx = SPOTS[min(k, S["on"] - 1)] if S["on"] else SPOTS[0]
        d.line([(fx, LOG[2] - 60), (fx + 60 * z, LOG[2] - 60 - 230 * z)], fill=(240, 90, 120), width=12)
        bug(d, fx + 60 * z, LOG[2] - 60 - 230 * z, t, 9)
        if z > 0.8: B.bubble(d, fx + 150, LOG[2] - 330, "YUM!", (232, 52, 52), 0.6)
    if S["jump"] is not None:
        k, u = S["jump"]
        if u >= 0:   # log -> water
            sx, sy = SPOTS[k], LOG[2] + 8; ex, ey = SWIM[4 - k if S["swim"] < 5 else 0][0], SWIM[min(4, 4 - k)][1]
            ex, ey = SWIM[min(S["swim"], 4)]
            x = sx + (ex - sx) * u; y = sy + (ey + 40 - sy) * u - 320 * math.sin(math.pi * u)
            frog_at(img, x, y, rot=-360 * u)
        else:        # water -> log
            u = -u; ex, ey = SPOTS[k], LOG[2] + 8; sx, sy = SWIM[min(4 - k, 4)]
            x = sx + (ex - sx) * u; y = sy + (ey - sy) * u - 300 * math.sin(math.pi * u)
            frog_at(img, x, y)
        d = ImageDraw.Draw(img)
    # splash after each jump
    v = verse_at(t)
    if v is not None:
        a, b, rnd, vi = v; jt = jump_t(vi, rnd) + (0.6 if rnd == 0 else 0.45)
        ex, ey = SWIM[min(vi, 4)]; splash(d, ex, ey + 20, t - jt)
        if 0 <= t - jt < 1.0: B.bubble(d, ex - 40, ey - 230, "SPLASH!", (45, 110, 230), pop(t - jt, 0.2) * 0.7)
        gt = glub_t(vi, rnd)
        if 0 <= t - gt < 1.2:
            for j in range(3):
                r = 12 + j * 6; yy = ey - 60 - (t - gt) * 160 - j * 40; d.ellipse([ex + 70 - r, yy - r, ex + 70 + r, yy + r], outline=(230, 245, 255), width=4)
            B.bubble(d, ex + 150, ey - 200, "glub glub!", (60, 185, 80), pop(t - gt, 0.2) * 0.6)
    if t < HOOK:
        splash(d, SWIM[0][0], SWIM[0][1] + 20, t - 0.95)
    if S["rise"] is not None:
        tr = S["rise"]
        for k in range(5):
            x, y = SWIM[k]; up = 160 * math.sin(math.pi * clamp(tr / 0.7)) if tr < 0.7 else 0
            frog_at(img, x, y + 30 - up)
        d = ImageDraw.Draw(img); splash(d, 1600, 900, tr, 1.5)
    # Barsy on the bank (+ Papa in the fast round / outro)
    cheer = S["cheer"]
    arm = 150 if cheer > 0.5 else 60 + 25 * math.sin(t * 4); arm_l = -150 if cheer > 0.5 else -30
    B.put(img, "kid", 0.74, 250, 1000 - abs(math.sin(t * 7)) * 26 * cheer, mirror=True, arm=arm, arm_l=arm_l, mouth=km,
          laugh=cheer > 0.5 and km < 0.2, look=(14, -6))
    d = ImageDraw.Draw(img)
    # counter badge
    if t >= HOOK:
        K.badge(d, 1780, 360, str(S["count"]), (60, 185, 80), 62, 1.0)
        for k in range(5):
            d.ellipse([1692 + k * 44 - 16, 440, 1692 + k * 44 + 16, 472], fill=(80, 190, 90) if k < S["count"] else (255, 255, 255), outline=OUTL, width=3)
    # texts
    if t < HOOK:
        B.rainbow_text(d, W / 2, 120, "FIVE LITTLE FROGS!", 120, max(0.92, pop(t, 0.3)))
        if t > 1.0: B.bubble(d, 1500, 640, "SPLASH!", (45, 110, 230), pop(t - 1.0, 0.25) * 0.85)
    elif t < HOOK + MEET:
        tl = t - HOOK
        for k in range(5):
            if tl > 1.0 + k * 0.9: K.badge(d, SPOTS[k], LOG[2] - 200, str(k + 1), B.RAINBOW[k], 46, pop(tl - 1.0 - k * 0.9, 0.25))
        B.rainbow_text(d, W / 2, 120, "Five Little Speckled Frogs", 100, pop(tl - 0.2, 0.4))
    elif SURPRISE <= t < COUNTUP:
        tl = t - SURPRISE
        if tl < 2.2: B.big_text(d, (W / 2, 200), "No more frogs?", 110, (45, 110, 230), pop(tl - 0.2, 0.3))
        else: B.rainbow_text(d, W / 2, 200, "SURPRISE!", 160, pop(tl - 2.2, 0.3))
    elif COUNTUP <= t < SING_BANNER:
        tl = t - COUNTUP
        B.big_text(d, (W / 2, 160), "Hop back! Let's count!", 96, (255, 140, 30), pop(tl, 0.3))
        for k in range(5):
            tt = tl - 0.9 - k * 1.2
            if tt > 0: K.badge(d, SPOTS[k], LOG[2] - 200, str(k + 1), B.RAINBOW[k], 46, pop(tt, 0.25))
    elif SING_BANNER <= t < SING_BANNER + 3.0:
        B.rainbow_text(d, W / 2, 330, "SING ALONG!", 170, pop(t - SING_BANNER, 0.3))
    elif FAST_BANNER <= t < FAST_BANNER + 3.0:
        B.big_text(d, (W / 2, 330), "SUPER FAST!", 170, (232, 52, 52), pop(t - FAST_BANNER, 0.3))
    if S["L"] is not None: K.karaoke(d, S["L"], t, W, 1030, size=60)
    if t >= OUTRO:
        te = t - OUTRO
        B.rainbow_text(d, W / 2, 230, "Ribbit! Great singing!", 110, pop(te, 0.35))
        B.subscribe_button(d, W / 2, 400, pop(te - 1.2, 0.4)); K.confetti(d, W / 2, 300, te - 0.2, 40)
    return B.cinematic(img, vignette=0.08)

def thumbnail(path):
    img = BG.copy(); d = ImageDraw.Draw(img); draw_log(d)
    for k in range(4): frog_at(img, SPOTS[k], LOG[2] + 8, 0.62)
    frog_at(img, 1500, 520, 0.6, -30); d = ImageDraw.Draw(img); splash(d, 1600, 860, 0.35, 1.3)
    B.put(img, "kid", 0.9, 250, 1080, mirror=True, arm=150, arm_l=-150, mouth=0.8, look=(14, -8)); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2 + 80, 150), "5 LITTLE", 150, (60, 185, 80)); B.big_text(d, (W / 2 + 80, 320), "FROGS!", 170, (232, 52, 52))
    B.bubble(d, 1620, 600, "SPLASH!", (45, 110, 230), 1.0)
    B.cinematic(img, vignette=0.1).resize((1280, 720), Image.LANCZOS).save(path, quality=92)

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "five_little_speckled_frogs", (W, H))
