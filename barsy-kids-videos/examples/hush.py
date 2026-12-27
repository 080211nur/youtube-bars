"""Hush, Little Baby — night lullaby: Papa sings to Barsy, a new (silly) gift appears every verse.
Public-domain song, original arrangement & visuals. Same night look as the Twinkle video (the channel's best)."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
SKILL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts")
sys.path.insert(0, SKILL)
import barsy_lib as B

W, H = 1920, 1080
OUTL = B.OUTL
BPM = 80; BEAT = 60 / BPM
INTRO = 8 * BEAT; CPL = 16 * BEAT; NCPL = 9; OUTRO = 10 * BEAT
T_OUT = INTRO + NCPL * CPL; TOTAL = T_OUT + OUTRO
clamp, ease, pop = B.clamp, B.ease, B.pop

# ---------------- lyrics & melody ----------------
def toks(s): return s.split()
COUPLETS = [
    ("Hush, lit ~tle ba ~by, don't say a word,", "Pa ~pa's gon ~na buy you a mock ~ing ~bird."),
    ("And if that mock ~ing ~bird won't sing,", "Pa ~pa's gon ~na buy you a dia ~mond ring."),
    ("And if that dia ~mond ring turns brass,", "Pa ~pa's gon ~na buy you a look ~ing glass."),
    ("And if that look ~ing glass gets broke,", "Pa ~pa's gon ~na buy you a bil ~ly goat."),
    ("And if that bil ~ly goat won't pull,", "Pa ~pa's gon ~na buy you a cart and bull."),
    ("And if that cart and bull turn o ~ver,", "Pa ~pa's gon ~na buy you a dog named Ro ~ver."),
    ("And if that dog named Ro ~ver won't bark,", "Pa ~pa's gon ~na buy you a horse and cart."),
    ("And if that horse and cart fall down,", "You'll still be the sweet ~est lit ~tle ba ~by in town!"),
    ("Hush, lit ~tle ba ~by, don't you cry,", "Pa ~pa's gon ~na sing you a lul ~la ~by."),
]
GIFTS = ["bird", "ring", "mirror", "goat", "bull", "dog", "horse"]
LABEL = {"bird": "MOCKINGBIRD", "ring": "DIAMOND RING", "mirror": "LOOKING GLASS", "goat": "BILLY GOAT",
         "bull": "CART & BULL", "dog": "DOG named ROVER", "horse": "HORSE & CART"}
GAG_IDX = {1: 6, 2: 6, 3: 6, 4: 6, 5: 6, 6: 7, 7: 6}        # couplet -> token index where the gag starts
GAG_TXT = {1: "Zzz...", 2: "Oops!", 3: "CRACK!", 4: "Meh! No!", 5: "BUMP!", 6: "Shhh...", 7: "Uh-oh!"}
N = {"C4": 261.63, "E4": 329.63, "G4": 392.0, "C5": 523.25, "D5": 587.33, "E5": 659.25, "F5": 698.46, "G5": 783.99, "A5": 880.0}
T1 = (["G5", "E5", "E5", "E5", "F5", "E5", "D5", "D5", "D5"], [1, .5, .5, 1, .5, .5, 1, .5, 2.5])
T2 = (["D5", "D5", "D5", "D5", "E5", "D5", "C5", "E5", "D5", "C5"], [.5, .5, .5, .5, 1, .5, .5, 1, .5, 2.5])

def fit(tpl, n):
    notes, durs = tpl; m = len(notes)
    if n == m: return list(notes), list(durs)
    nn = [notes[round(i * (m - 1) / (n - 1))] for i in range(n)]
    halves = [1] * (n - 1); extra = 11 - (n - 1)
    order = [0, (n - 1) // 2, n - 2, 2, n - 4, 1]
    k = 0
    while extra > 0:
        halves[order[k % len(order)]] += 1; extra -= 1; k += 1
    return nn, [h / 2 for h in halves] + [2.5]

LINES = []
for c, (l1, l2) in enumerate(COUPLETS):
    for li, txt in enumerate((l1, l2)):
        tk = toks(txt); notes, durs = fit(T1 if li == 0 else T2, len(tk))
        t0 = INTRO + c * CPL + li * 8 * BEAT
        starts = list(t0 + np.cumsum([0] + durs[:-1]) * BEAT)
        LINES.append(dict(c=c, li=li, t0=t0, tokens=tk, notes=notes, durs=durs, starts=starts))
ALL_STARTS = [s for L in LINES for s in L["starts"]]

def line_at(t):
    if t < INTRO or t >= T_OUT: return None
    k = int((t - INTRO) // (8 * BEAT)); return LINES[min(k, len(LINES) - 1)]

def gift_time(c):   # when the gift of couplet c pops in (line 2, note after "a")
    return LINES[2 * c + 1]["starts"][7]
def gag_time(c): return LINES[2 * c]["starts"][GAG_IDX[c]]
GT = [gift_time(c) for c in range(7)]
GAG = {c: gag_time(c) for c in GAG_IDX}
FINALE = LINES[15]["starts"][0]            # "You'll still be the sweetest..."
SLEEP0 = INTRO + 8 * CPL                   # reprise

# ---------------- audio ----------------
SR = B.SR
def sig(dur): return np.arange(int(dur * SR)) / SR
def box(f, dur):
    tt = sig(dur)
    w = np.sin(2*np.pi*f*tt) + 0.4*np.sin(4*np.pi*f*tt)*np.exp(-tt*4) + 0.25*np.sin(2*np.pi*f*3.01*tt)*np.exp(-tt*7)
    return w * np.minimum(1, tt/0.004) * np.exp(-tt*1.6)
def harp(f, dur):
    tt = sig(dur); return (np.sin(2*np.pi*f*tt) + 0.3*np.sin(4*np.pi*f*tt)) * np.minimum(1, tt/0.006) * np.exp(-tt*3)
def chirp(f0, f1, dur):
    tt = sig(dur); return np.sin(2*np.pi*np.cumsum(f0 + (f1 - f0)*np.sin(np.pi*tt/dur))/SR) * np.sin(np.pi*tt/dur)
def woof():
    v = B.kid_voice([(0, "u"), (0.3, "a"), (1, "u")], [(0, 260), (0.3, 340), (1, 210)], 0.2, 0.7, 21)
    return v + np.random.RandomState(2).randn(len(v)) * 0.12 * np.exp(-np.arange(len(v)) / SR * 25)
def baa(dur=0.6):
    v = B.kid_voice([(0, "a"), (0.7, "e"), (1, "e")], [(0, 360), (1, 330)], dur, 0.6, 14)
    return v * (0.65 + 0.35 * np.sin(2*np.pi*9*sig(dur)[:len(v)]))
def moo():
    return B.kid_voice([(0, "u"), (0.35, "o"), (1, "u")], [(0, 125), (0.3, 140), (1, 95)], 0.9, 0.7, 11)
def neigh():
    d = 0.8; tt = sig(d)
    f = [(0, 600), (0.2, 900), (0.6, 750), (1, 450)]
    v = B.kid_voice([(0, "i"), (0.5, "e"), (1, "i")], f, d, 0.5, 31)
    return v * (0.6 + 0.4 * np.sin(2*np.pi*13*tt[:len(v)]))
def shh(d=0.7):
    n = np.random.RandomState(5).randn(int(d*SR)); n = n - np.convolve(n, np.ones(4)/4, mode="same")
    tt = sig(d)[:len(n)]; return n * np.sin(np.pi*tt/d) * 0.5

CH = {"C": [130.81, 164.81, 196.0], "G": [98.0, 123.47, 146.83], "F": [174.61, 220.0, 261.63]}

def build_audio(path):
    mix = B.Mixer(TOTAL)
    def backing(t0, chords, soft=False):
        for k, ch in enumerate(chords):
            st = t0 + k * 2 * BEAT
            for f in CH[ch]: mix.tone(st, f * 2, 2 * BEAT + 0.4, 0.04, "pad")
            mix.add(st, harp(CH[ch][0] / 2, 2 * BEAT) * 0.0 + box(CH[ch][0], 2 * BEAT) * 0.0)
            mix.tone(st, CH[ch][0] / 2 * (2 if ch == "G" else 1), 2 * BEAT, 0.2, "bass")
            if not soft:
                arp = [CH[ch][0] * 2, CH[ch][1] * 2, CH[ch][2] * 2, CH[ch][1] * 2]
                for j, f in enumerate(arp): mix.add(st + j * BEAT / 2, harp(f, 1.2), 0.045)
    # intro: music box hums line 1 under the hook dialogue
    backing(0, ["C", "C", "G", "G"], soft=True)
    for nt, s_ in zip(*[T1[0], np.cumsum([0] + T1[1][:-1])]): mix.add(s_ * BEAT, box(N[nt], 1.6), 0.12)
    mix.chime(0.05, amp=0.06)
    mix.add(0.35, B.load_clip("barsy_barsy"), 0.9, mouth="papa")
    mix.add(1.55, B.load_clip("yes_papa"), 0.9, mouth="kid")
    for L in LINES:
        c = L["c"]; soft = c == 8
        backing(L["t0"], ["C", "C", "G", "G"] if L["li"] == 0 else ["G", "G", "C", "C"], soft=soft)
        for nt, s_, d_ in zip(L["notes"], L["starts"], L["durs"]):
            mix.add(s_, box(N[nt], d_ * BEAT + 1.2), 0.2 if not soft else 0.14)
            if 4 <= c <= 7: mix.tone(s_, N[nt], d_ * BEAT * 0.95, 0.05, "flute")
            if c in (2, 3, 6): mix.add(s_, harp(N[nt] / 2, d_ * BEAT), 0.05)
    # gift SFX
    for c, g in enumerate(GIFTS):
        t = GT[c]; mix.chime(t - 0.15, amp=0.05); mix.pop(t, 0.25)
        if g == "bird":
            for k in range(3): mix.add(t + 0.3 + k * 0.18, chirp(2600, 3600, 0.12), 0.08)
        elif g == "ring": mix.chime(t + 0.3, (2093, 2637, 3136, 4186), 0.05, 0.06)
        elif g == "mirror": mix.tone(t + 0.3, 1760, 1.5, 0.06, "bell")
        elif g == "goat": mix.add(t + 0.35, baa(), 0.35)
        elif g == "bull": mix.add(t + 0.35, moo(), 0.35)
        elif g == "dog": mix.add(t + 0.35, woof(), 0.45); mix.add(t + 0.65, woof(), 0.45)
        elif g == "horse":
            mix.add(t + 0.35, neigh(), 0.3)
            for k in range(6): mix.tone(t + 1.2 + k * 0.17, 900 if k % 2 else 700, 0.08, 0.06, "pluck")
    # gag SFX
    for c, t in GAG.items():
        if c == 1: mix.add(t, chirp(3000, 2000, 0.2), 0.05); mix.sweep(t + 0.4, 0.9, 300, 180, 0.05)
        elif c == 2:
            for k, f in enumerate((392, 370, 349, 330)): mix.tone(t + k * 0.28, f, 0.35 if k < 3 else 0.8, 0.06, "flute")
        elif c == 3:
            for k in range(7): mix.tone(t + k * 0.04, random.Random(k).choice([2349, 2637, 3136, 3520]), 0.4, 0.04, "glock")
        elif c == 4: mix.add(t + 0.1, baa(0.7), 0.4)
        elif c == 5: mix.boing(t, 0.12); mix.thud(t + 0.35, 0.5); mix.add(t + 0.7, B.load_clip("ha_ha_ha"), 0.8, mouth="kid")
        elif c == 6: mix.add(t + 0.1, shh(), 0.25)
        elif c == 7: mix.sweep(t, 0.6, 900, 300, 0.08); mix.thud(t + 0.6, 0.45); mix.poof(t + 0.62, 0.25)
    # finale: hearts + harp glissando, all friends pop
    for k in range(7): mix.pop(FINALE + 0.4 + k * 0.35, 0.18)
    for k in range(12): mix.add(FINALE + k * 0.05, harp(N["C5"] * 2 ** (k / 6), 1.0), 0.04)
    # reprise lullaby yawn + ending
    mix.add(SLEEP0 + 1.0, B.word_wow() * 0.3, 0.5, mouth="kid")
    for nt, k in zip(["E5", "D5", "C5"], range(3)): mix.add(T_OUT + 1 + k * 1.5, box(N[nt], 3.0), 0.12)
    mix.add(T_OUT + 5.5, box(N["C5"], 3.0) + box(N["E5"], 3.0) * 0.7 + box(N["G5"], 3.0) * 0.6, 0.09)
    # gentle reverb on the whole mix
    out = mix.out; rev = np.zeros_like(out)
    for dl, g in [(0.031, 0.3), (0.047, 0.26), (0.071, 0.22), (0.11, 0.17), (0.16, 0.12), (0.23, 0.08)]:
        k = int(dl * SR); rev[k:] += out[:-k] * g
    mix.out = out + rev
    return mix.save(path, fade_out=3.0)

# ---------------- background ----------------
SKY = B.gradient(W, H, (18, 22, 68), (82, 62, 140))
rnd = random.Random(9)
STARS = [(rnd.uniform(0, W), rnd.uniform(0, 620), rnd.uniform(3, 8), rnd.uniform(0, 6.28), rnd.uniform(1.5, 4)) for _ in range(120)]
FLIES = [(rnd.uniform(0, W), rnd.uniform(650, 900), rnd.uniform(0, 6.28), rnd.uniform(0.3, 0.8)) for _ in range(16)]

def tiny_star(d, x, y, r, a):
    c = (255, 250, 200, int(255 * a))
    d.polygon([(x, y - r * 2), (x + r * 0.45, y - r * 0.45), (x + r * 2, y), (x + r * 0.45, y + r * 0.45), (x, y + r * 2),
               (x - r * 0.45, y + r * 0.45), (x - r * 2, y), (x - r * 0.45, y - r * 0.45)], fill=c)

def make_moon(r, asleep):
    S = int(4 * r); im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    g = Image.new("RGBA", (S, S), (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse([r * 0.6, r * 0.6, r * 3.4, r * 3.4], fill=(255, 240, 180, 60))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(r * 0.3)))
    m = Image.new("L", (int(2 * r), int(2 * r)), 0); md = ImageDraw.Draw(m)
    md.ellipse([0, 0, 2 * r, 2 * r], fill=255); md.ellipse([0.45 * r, -0.15 * r, 2.4 * r, 1.8 * r], fill=0)
    im.paste((255, 232, 140, 255), (int(r), int(r)), m)
    d = ImageDraw.Draw(im); x = y = 2 * r
    if asleep: d.arc([x - 0.62 * r, y - 0.12 * r, x - 0.36 * r, y + 0.1 * r], 20, 160, fill=OUTL, width=4)
    else: d.ellipse([x - 0.55 * r, y - 0.1 * r, x - 0.4 * r, y + 0.05 * r], fill=OUTL)
    d.arc([x - 0.75 * r, y + 0.05 * r, x - 0.35 * r, y + 0.45 * r], 30, 150, fill=OUTL, width=4)
    d.ellipse([x - 0.85 * r, y + 0.12 * r, x - 0.65 * r, y + 0.26 * r], fill=(255, 170, 150))
    return im
MOON = make_moon(85, False); MOON_Z = make_moon(85, True)

def make_fg():
    fg = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(fg)
    def hill(yb, amp, fr, ph, col):
        pts = [(0, H)] + [(x, yb - amp * math.sin(x / fr + ph)) for x in range(0, W + 20, 20)] + [(W, H)]
        d.polygon(pts, fill=col)
    hill(780, 50, 330, 0.9, (40, 70, 110))
    for tx, r in [(1835, 90), (95, 75), (1070, 55)]:
        ty = 790
        d.rectangle([tx - 12, ty - 40, tx + 12, ty + 40], fill=(70, 50, 60))
        d.ellipse([tx - r, ty - 2.4 * r, tx + r, ty - 0.4 * r], fill=(30, 90, 90), outline=OUTL, width=4)
    hill(890, 30, 260, 2.2, (35, 95, 95))
    d.rectangle([0, 950, W, H], fill=(35, 95, 95))
    # patchwork picnic quilt under Papa & Barsy
    qx0, qx1, qy0, qy1 = 200, 1010, 900, 990
    cols = [(240, 120, 130), (255, 200, 110), (120, 180, 230), (160, 210, 140)]
    for i in range(9):
        for j in range(2):
            xa = qx0 + (qx1 - qx0) * i / 9; xb = qx0 + (qx1 - qx0) * (i + 1) / 9
            ya = qy0 + (qy1 - qy0) * j / 2; yb = qy0 + (qy1 - qy0) * (j + 1) / 2
            sk = 30 * (1 - j * 0.5)
            d.polygon([(xa - sk * (1 - i / 4.5) * 0.3, ya), (xb - sk * (1 - (i + 1) / 4.5) * 0.3, ya), (xb, yb), (xa, yb)], fill=cols[(i + j) % 4], outline=OUTL)
    rr = random.Random(4)
    for _ in range(40):
        x, y = rr.randint(0, W), rr.randint(905, H)
        if not (qx0 < x < qx1 and y < qy1 + 10):
            d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(255, 240, 160) if rr.random() < 0.3 else (200, 200, 255))
    return fg
FG = make_fg()
GLOW = Image.new("RGBA", (700, 700), (0, 0, 0, 0))
ImageDraw.Draw(GLOW).ellipse([150, 150, 550, 550], fill=(255, 240, 170, 110)); GLOW = GLOW.filter(ImageFilter.GaussianBlur(60))

def lantern(img, x, y, t):
    g = Image.new("RGBA", (300, 300), (0, 0, 0, 0)); a = int(70 + 15 * math.sin(t * 3))
    ImageDraw.Draw(g).ellipse([60, 60, 240, 240], fill=(255, 200, 100, a)); g = g.filter(ImageFilter.GaussianBlur(35))
    img.paste(g, (x - 150, y - 190), g)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([x - 38, y - 90, x + 38, y], radius=12, fill=(255, 220, 120), outline=OUTL, width=5)
    d.rectangle([x - 44, y - 104, x + 44, y - 88], fill=(120, 80, 70), outline=OUTL, width=4)
    d.arc([x - 25, y - 140, x + 25, y - 90], 180, 360, fill=OUTL, width=5)
    d.ellipse([x - 12, y - 60, x + 12, y - 24], fill=(255, 150, 50))

# ---------------- characters ----------------
def nightcap(L, col=(90, 120, 220), dots=(255, 230, 120)):
    K = B.K; d = ImageDraw.Draw(L)
    pts = [(225, 230), (300, 150), (420, 125), (520, 160), (600, 260), (565, 280), (480, 215), (470, 235)]
    d.polygon([(x * K, y * K) for x, y in pts], fill=col, outline=OUTL, width=5 * K)
    for k in range(4):
        x = 300 + k * 55
        d.ellipse([(x - 10) * K, (175 + k * 3) * K, (x + 10) * K, (195 + k * 3) * K], fill=dots)
    d.rounded_rectangle([210 * K, 205 * K, 490 * K, 250 * K], radius=20 * K, fill=(255, 255, 255), outline=OUTL, width=4 * K)
    d.ellipse([570 * K, 255 * K, 630 * K, 315 * K], fill=(255, 255, 255), outline=OUTL, width=4 * K)
    return L

def put_char(img, kind, s, x, feet, mirror=False, tilt=0.0, cap=True, **kw):
    L, _ = B.character(kind, **kw)
    if cap: L = nightcap(L) if kind == "kid" else nightcap(L, (70, 160, 110), (255, 255, 255))
    sz = (int(B.LW * s), int(B.LH * s)); L = L.resize(sz, Image.LANCZOS)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    if abs(tilt) > 0.1: L = L.rotate(tilt, resample=Image.BICUBIC, center=(sz[0] / 2, sz[1] * 0.97))
    img.paste(L, (int(x - sz[0] / 2), int(feet - sz[1])), L)

# ---------------- gifts (drawn on a 720x620 layer, ground at y=580) ----------------
GW, GH, GX0, GY0 = 720, 620, 360, 580
def lerp(a, b, k): return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))

def face(d, x, y, s, closed=False, mouth="smile", lw=5):
    for ex in (-1, 1):
        if closed: d.arc([x + ex * 26 * s - 14 * s, y - 10 * s, x + ex * 26 * s + 14 * s, y + 10 * s], 20, 160, fill=OUTL, width=lw)
        else:
            d.ellipse([x + ex * 26 * s - 12 * s, y - 16 * s, x + ex * 26 * s + 12 * s, y + 14 * s], fill=(35, 30, 45))
            d.ellipse([x + ex * 26 * s - 5 * s, y - 11 * s, x + ex * 26 * s + 3 * s, y - 3 * s], fill=(255, 255, 255))
    if mouth == "smile": d.arc([x - 16 * s, y + 6 * s, x + 16 * s, y + 30 * s], 20, 160, fill=OUTL, width=lw)
    elif mouth == "o": d.ellipse([x - 9 * s, y + 14 * s, x + 9 * s, y + 34 * s], fill=(150, 40, 60), outline=OUTL, width=3)
    elif mouth == "sad": d.arc([x - 16 * s, y + 18 * s, x + 16 * s, y + 40 * s], 200, 340, fill=OUTL, width=lw)
    for ex in (-1, 1): d.ellipse([x + ex * 46 * s - 10 * s, y + 10 * s, x + ex * 46 * s + 10 * s, y + 22 * s], fill=(255, 150, 160))

def cloud_pad(d, x, y, s=1.0):
    for (dx, dy, r) in [(-110, 0, 55), (-50, -20, 70), (30, -25, 75), (105, 0, 55), (0, 15, 70)]:
        d.ellipse([x + (dx - r) * s, y + (dy - r * 0.7) * s, x + (dx + r) * s, y + (dy + r * 0.7) * s], fill=(235, 235, 255), outline=OUTL, width=4)
    for (dx, dy, r) in [(-110, 0, 52), (-50, -20, 67), (30, -25, 72), (105, 0, 52), (0, 15, 67)]:
        d.ellipse([x + (dx - r) * s, y + (dy - r * 0.7) * s, x + (dx + r) * s, y + (dy + r * 0.7) * s], fill=(235, 235, 255))

def draw_bird(d, t, g):
    # branch
    d.line([(150, 470), (600, 455)], fill=(120, 80, 55), width=22)
    for lx, ly in [(190, 440), (560, 430), (480, 480)]: d.ellipse([lx - 30, ly - 16, lx + 30, ly + 16], fill=(90, 170, 100), outline=OUTL, width=3)
    bob = 0 if g > 0 else 6 * math.sin(t * 6)
    oy = bob + 25 * g
    d.polygon([(250, 360 + oy), (150, 300 + oy), (165, 390 + oy)], fill=(110, 115, 130), outline=OUTL)
    d.ellipse([230, 250 + oy, 450, 450 + oy], fill=(150, 155, 172), outline=OUTL, width=6)
    d.ellipse([280, 330 + oy, 430, 450 + oy], fill=(240, 240, 245))
    d.ellipse([250, 300 + oy, 370, 400 + oy], fill=(115, 120, 138), outline=OUTL, width=5)
    for k in range(2): d.line([(275, 345 + k * 25 + oy), (350, 345 + k * 25 + oy)], fill=(255, 255, 255), width=8)
    hx, hy = 420, 250 + oy + 20 * g
    d.ellipse([hx - 85, hy - 85, hx + 85, hy + 85], fill=(150, 155, 172), outline=OUTL, width=6)
    sing = g == 0 and (t * 2.0) % 1 < 0.5
    d.polygon([(hx + 70, hy - 5), (hx + 125, hy + (2 if not sing else -12)), (hx + 70, hy + 15)], fill=(250, 160, 50), outline=OUTL)
    if sing: d.polygon([(hx + 70, hy + 15), (hx + 118, hy + 28), (hx + 70, hy + 25)], fill=(240, 140, 40), outline=OUTL)
    face(d, hx, hy - 10, 0.85, closed=g > 0.3, mouth="none")
    for lx in (300, 370): d.line([(lx, 445 + oy), (lx, 462)], fill=(250, 160, 50), width=8)
    if g == 0:
        for k in range(2):
            ph = (t * 0.6 + k * 0.5) % 1
            x, y = hx + 120 + ph * 80, hy - 60 - ph * 120
            d.ellipse([x - 14, y - 10, x + 8, y + 10], fill=(255, 230, 120), outline=OUTL, width=3)
            d.line([(x + 6, y), (x + 6, y - 45)], fill=OUTL, width=5)

def draw_ring(d, t, g):
    cloud_pad(d, 360, 520)
    gold = lerp((250, 205, 60), (150, 125, 70), g); dia = lerp((160, 230, 255), (130, 140, 115), g)
    d.ellipse([200, 260, 520, 520], outline=OUTL, width=52); d.ellipse([206, 266, 514, 514], outline=gold, width=40)
    d.arc([222, 282, 498, 498], 200, 260, fill=lerp((255, 245, 200), gold, g), width=8)
    d.polygon([(300, 250), (420, 250), (440, 270), (280, 270)], fill=gold, outline=OUTL)
    x, y, rr = 360, 175, 110
    top = [(x - rr * 0.8, y - rr * 0.35), (x - rr * 0.45, y - rr * 0.75), (x + rr * 0.45, y - rr * 0.75), (x + rr * 0.8, y - rr * 0.35)]
    pts = top + [(x, y + rr)]
    d.polygon(pts, fill=dia, outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=6)
    d.line([top[0], top[3]], fill=OUTL, width=4)
    face(d, x, y - 10, 0.75, mouth="sad" if g > 0.5 else "smile", lw=4)
    if g < 0.5:
        for k in range(5):
            a = t * 1.8 + k * 1.26; r = 8 + 6 * abs(math.sin(t * 4 + k))
            tiny_star(d, x + 190 * math.cos(a), 330 + 170 * math.sin(a), r * (1 - 2 * g), 1)

def draw_mirror(d, t, g):
    d.rounded_rectangle([335, 380, 385, 590], radius=20, fill=(240, 150, 190), outline=OUTL, width=6)
    d.ellipse([195, 60, 525, 420], fill=(240, 150, 190), outline=OUTL, width=7)
    d.ellipse([225, 90, 495, 390], fill=(195, 232, 255), outline=OUTL, width=5)
    sh = (t * 0.5) % 2
    if g < 0.3 and sh < 1:
        x0 = 210 + sh * 300; d.polygon([(x0, 120), (x0 + 40, 120), (x0 - 40, 360), (x0 - 80, 360)], fill=(235, 248, 255))
    for k in range(6): tiny_star(d, 360 + 190 * math.cos(k * 1.05), 240 + 205 * math.sin(k * 1.05), 7, 1)
    face(d, 360, 230, 1.0, closed=False, mouth="o" if g > 0.2 else "smile")
    if g > 0:
        rnd = random.Random(7); cx, cy = 330, 200
        for k in range(7):
            if k / 7 > g * 1.4: break
            a = k * 0.9 + 0.3; x, y = cx, cy; pts = [(x, y)]
            for j in range(4):
                x += 45 * math.cos(a + rnd.uniform(-0.6, 0.6)); y += 45 * math.sin(a + rnd.uniform(-0.6, 0.6)); pts.append((x, y))
            d.line(pts, fill=(80, 90, 120), width=4)

BEAST = {"goat": dict(body=(246, 246, 246), snout=(255, 225, 225), hoof=(130, 120, 120)),
         "bull": dict(body=(150, 95, 62), snout=(240, 175, 165), hoof=(70, 55, 50)),
         "dog": dict(body=(222, 165, 100), snout=(255, 238, 210), hoof=(222, 165, 100)),
         "horse": dict(body=(185, 110, 62), snout=(230, 175, 135), hoof=(60, 50, 45))}

def beast(d, kind, ox, oy, s, t, lie=0.0, closed=False, mouth="smile", shake=0.0):
    P = BEAST[kind]; lw = max(3, int(6 * s))
    def X(x): return ox + x * s
    def Y(y): return oy + y * s
    def E(cx, cy, rx, ry, **kw): d.ellipse([X(cx - rx), Y(cy - ry), X(cx + rx), Y(cy + ry)], **kw)
    by = -185 + 110 * lie
    # tail
    if kind == "dog":
        a = -1.1 + 0.4 * math.sin(t * 10) * (1 - lie)
        d.line([(X(-140), Y(by - 20)), (X(-140 + 90 * math.cos(a)), Y(by - 20 + 90 * math.sin(a)))], fill=OUTL, width=int(26 * s))
        d.line([(X(-140), Y(by - 20)), (X(-140 + 88 * math.cos(a)), Y(by - 20 + 88 * math.sin(a)))], fill=P["body"], width=int(16 * s))
    elif kind == "horse":
        d.polygon([(X(-140), Y(by - 40)), (X(-215), Y(by + 30)), (X(-200), Y(by + 120)), (X(-150), Y(by + 20))], fill=(95, 58, 36), outline=OUTL)
    else:
        d.line([(X(-145), Y(by - 10)), (X(-185), Y(by + 70))], fill=OUTL, width=int(10 * s))
        E(-188, by + 80, 16, 22, fill=(90, 70, 60) if kind == "bull" else (246, 246, 246), outline=OUTL, width=3)
    legs = [(-105, True), (55, True), (-55, False), (105, False)]
    if lie < 0.5:
        lh = 150 * (1 - 2 * lie)
        for lx, back in legs[:2]:
            d.rounded_rectangle([X(lx - 17), Y(-lh), X(lx + 17), Y(0)], radius=int(10 * s), fill=lerp(P["body"], (0, 0, 0), 0.15), outline=OUTL, width=lw)
            d.rectangle([X(lx - 15), Y(-22), X(lx + 15), Y(-2)], fill=P["hoof"])
    E(0, by, 150, 78, fill=P["body"], outline=OUTL, width=lw)
    if kind == "dog": E(-40, by - 25, 45, 30, fill=(140, 90, 55))
    if kind == "bull" or kind == "horse": E(-60, by + 20, 60, 35, fill=lerp(P["body"], (255, 255, 255), 0.15))
    if lie < 0.5:
        for lx, back in legs[2:]:
            d.rounded_rectangle([X(lx - 17), Y(-lh), X(lx + 17), Y(0)], radius=int(10 * s), fill=P["body"], outline=OUTL, width=lw)
            d.rectangle([X(lx - 15), Y(-22), X(lx + 15), Y(-2)], fill=P["hoof"])
    else:
        for lx in (-80, 90): E(lx, -14, 40, 16, fill=P["body"], outline=OUTL, width=lw)
    hx = 150 + shake; hy = -300 + 110 * lie + (40 if kind == "dog" else 0) - (30 if kind == "horse" else 0)
    if kind == "horse":
        d.polygon([(X(60), Y(by - 50)), (X(hx - 40), Y(hy + 10)), (X(hx + 30), Y(hy + 40)), (X(130), Y(by + 10))], fill=P["body"], outline=OUTL)
        d.polygon([(X(hx - 50), Y(hy - 50)), (X(hx - 20), Y(hy - 80)), (X(55), Y(by - 55)), (X(30), Y(by - 30))], fill=(95, 58, 36), outline=OUTL)
    # ears
    if kind == "dog":
        for ex in (-1, 1): E(hx + ex * 80, hy + 20, 26, 55, fill=(120, 75, 45), outline=OUTL, width=lw)
    else:
        for ex in (-1, 1):
            d.polygon([(X(hx + ex * 60), Y(hy - 50)), (X(hx + ex * 125), Y(hy - 65)), (X(hx + ex * 70), Y(hy - 15))],
                      fill=P["body"], outline=OUTL)
    if kind == "goat":
        for ex in (-1, 1):
            d.arc([X(hx + ex * 30 - 45), Y(hy - 140), X(hx + ex * 30 + 45), Y(hy - 50)], 180 if ex < 0 else 270, 360 if ex < 0 else 90, fill=OUTL, width=int(24 * s))
            d.arc([X(hx + ex * 30 - 45), Y(hy - 140), X(hx + ex * 30 + 45), Y(hy - 50)], 180 if ex < 0 else 270, 360 if ex < 0 else 90, fill=(185, 175, 165), width=int(15 * s))
    if kind == "bull":
        for ex in (-1, 1):
            d.polygon([(X(hx + ex * 55), Y(hy - 55)), (X(hx + ex * 120), Y(hy - 120)), (X(hx + ex * 95), Y(hy - 60))], fill=(255, 240, 200), outline=OUTL)
    E(hx, hy, 85, 82, fill=P["body"], outline=OUTL, width=lw)
    if kind == "horse": d.polygon([(X(hx - 14), Y(hy - 70)), (X(hx + 14), Y(hy - 70)), (X(hx + 8), Y(hy + 10)), (X(hx - 8), Y(hy + 10))], fill=(255, 255, 255))
    if kind == "dog": E(hx - 35, hy - 25, 30, 28, fill=(140, 90, 55))
    E(hx + 5, hy + 40, 58, 38, fill=P["snout"], outline=OUTL, width=lw)
    if kind == "dog": E(hx + 5, hy + 22, 20, 14, fill=(40, 35, 40))
    else:
        for nx in (-20, 28): E(hx + nx, hy + 32, 8, 10, fill=(120, 70, 70))
    if kind == "bull": d.arc([X(hx - 22), Y(hy + 40), X(hx + 32), Y(hy + 90)], 0, 180, fill=(250, 205, 60), width=int(9 * s))
    if kind == "goat": d.polygon([(X(hx - 15), Y(hy + 72)), (X(hx + 25), Y(hy + 72)), (X(hx + 5), Y(hy + 130))], fill=(225, 225, 225), outline=OUTL)
    if kind == "dog":
        d.rounded_rectangle([X(hx - 60), Y(hy + 72), X(hx + 60), Y(hy + 92)], radius=int(8 * s), fill=(220, 50, 60), outline=OUTL, width=3)
        E(hx, hy + 104, 14, 14, fill=(255, 215, 60), outline=OUTL, width=3)
    # face
    fy = hy - 25
    for ex in (-30, 30):
        if closed: d.arc([X(hx + ex - 15), Y(fy - 10), X(hx + ex + 15), Y(fy + 12)], 20, 160, fill=OUTL, width=lw)
        else:
            E(hx + ex, fy, 13, 16, fill=(35, 30, 45)); E(hx + ex + 4, fy - 6, 5, 5, fill=(255, 255, 255))
    if mouth == "o": E(hx + 5, hy + 62, 13, 13, fill=(150, 40, 60), outline=OUTL, width=3)
    elif mouth == "open": E(hx + 5, hy + 62, 20, 16, fill=(150, 40, 60), outline=OUTL, width=3)
    elif mouth == "grump": d.arc([X(hx - 15), Y(hy + 58), X(hx + 25), Y(hy + 80)], 200, 340, fill=OUTL, width=lw)
    else: d.arc([X(hx - 15), Y(hy + 45), X(hx + 25), Y(hy + 70)], 20, 160, fill=OUTL, width=lw)
    for ex in (-58, 58): E(hx + ex, fy + 32, 12, 8, fill=(255, 150, 160))
    if closed and kind == "goat":
        for ex in (-1, 1): d.line([(X(hx + ex * 45), Y(fy - 30)), (X(hx + ex * 15), Y(fy - 20))], fill=OUTL, width=lw)

def cart_layer(t, spin, load="hay", tilt=0.0, pivot=(250, 580)):
    L = Image.new("RGBA", (GW, GH), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx, gy = 190, 580
    d.line([(cx + 110, gy - 120), (cx + 230, gy - 150)], fill=(110, 70, 45), width=14)
    if load == "hay":
        d.chord([cx - 115, gy - 270, cx + 115, gy - 150], 180, 360, fill=(250, 210, 90), outline=OUTL, width=4)
        for k in range(7): d.line([(cx - 90 + k * 30, gy - 200), (cx - 80 + k * 30, gy - 230)], fill=(220, 170, 60), width=4)
    else:
        for k, col in enumerate([(230, 60, 70), (240, 120, 160), (250, 200, 60), (230, 60, 70), (120, 190, 240)]):
            d.ellipse([cx - 95 + k * 38, gy - 228, cx - 55 + k * 38, gy - 188], fill=col, outline=OUTL, width=3)
    d.rounded_rectangle([cx - 120, gy - 200, cx + 120, gy - 95], radius=10, fill=(195, 135, 80), outline=OUTL, width=6)
    for k in range(2): d.line([(cx - 115, gy - 165 + k * 35), (cx + 115, gy - 165 + k * 35)], fill=(150, 100, 60), width=4)
    wx, wy, wr = cx, gy - 65, 65
    d.ellipse([wx - wr, wy - wr, wx + wr, wy + wr], fill=(150, 95, 55), outline=OUTL, width=6)
    d.ellipse([wx - wr + 14, wy - wr + 14, wx + wr - 14, wy + wr - 14], fill=(195, 135, 80), outline=OUTL, width=3)
    for k in range(6):
        a = spin + k * math.pi / 3
        d.line([(wx, wy), (wx + (wr - 14) * math.cos(a), wy + (wr - 14) * math.sin(a))], fill=(110, 70, 45), width=7)
    d.ellipse([wx - 14, wy - 14, wx + 14, wy + 14], fill=(110, 70, 45), outline=OUTL, width=3)
    if abs(tilt) > 0.1: L = L.rotate(tilt, resample=Image.BICUBIC, center=pivot)
    return L

def gift_layer(kind, t, g=0.0):
    """g = gag progress 0..1 (the silly thing that happens in the next verse)."""
    L = Image.new("RGBA", (GW, GH), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    if kind == "bird": draw_bird(d, t, g)
    elif kind == "ring": draw_ring(d, t, g)
    elif kind == "mirror": draw_mirror(d, t, g)
    elif kind == "goat":
        beast(d, "goat", 330, 580, 1.0, t, lie=ease(g * 2), closed=g > 0, mouth="grump" if g > 0 else ("open" if (t * 1.3) % 2 < 0.2 else "smile"),
              shake=28 * math.sin(t * 14) if 0.1 < g < 0.85 else 0)
    elif kind in ("bull", "horse"):
        load = "hay" if kind == "bull" else "flowers"
        if kind == "bull":
            tilt = -78 * ease(g * 1.6); spin = t * (2 if g == 0 else 9)
            L.alpha_composite(cart_layer(t, spin, load, tilt, (310, 580)))
            beast(d, "bull", 480, 580, 0.78, t, mouth="o" if g > 0 else "smile")
        else:
            beast(d, "horse", 480, 580, 0.8, t, lie=ease(g * 1.8), closed=g > 0.3, mouth="o" if 0 < g < 0.3 else "smile")
            L.alpha_composite(cart_layer(t, t * 2, load, -18 * ease(g * 1.8), (310, 580)))
    elif kind == "dog":
        bark = g == 0 and (t * 1.1) % 2 < 0.25
        beast(d, "dog", 340, 580, 0.95, t, lie=ease(g * 2), closed=g > 0.25, mouth="open" if bark else "smile")
    return L

_MINI = {}
def mini(kind, s=0.4):
    if kind not in _MINI:
        L = gift_layer(kind, 0.3, 0.0); _MINI[kind] = L.resize((int(GW * s), int(GH * s)), Image.LANCZOS)
    return _MINI[kind]

# ---------------- karaoke ----------------
def karaoke(d, L, t):
    words = []
    for k, tk in enumerate(L["tokens"]):
        if tk.startswith("~") and words: words[-1][0] += tk[1:]; words[-1][1].append(k)
        else: words.append([tk, [k]])
    idx = sum(1 for s_ in L["starts"] if s_ <= t) - 1
    fs = 74
    while True:
        f = B.font(fs); widths = [d.textlength(w[0] + " ", font=f) for w in words]
        if sum(widths) < 1700 or fs < 40: break
        fs -= 2
    tw = sum(widths); x = W / 2 - tw / 2; y = 1000
    d.rounded_rectangle([x - 50, y - 62, x + tw + 30, y + 58], radius=58, fill=(30, 30, 72), outline=(255, 230, 120), width=5)
    for (wt, ks), ww in zip(words, widths):
        d.text((x, y), wt, font=f, fill=(255, 220, 60) if max(ks) <= idx else (255, 255, 255), stroke_width=5, stroke_fill=OUTL, anchor="lm")
        if idx in ks:
            ph = (t - L["starts"][idx]) / (L["durs"][idx] * BEAT)
            B.star(d, x + d.textlength(wt, font=f) / 2, y - 80 - 34 * math.sin(math.pi * clamp(ph)), 20, (255, 220, 60))
        x += ww

def recent(t, t0, win): return 0 <= t - t0 < win

# ---------------- frame ----------------
KX, KF, KS = 360, 960, 0.74
PX, PF, PS = 800, 975, 0.88

def frame(t):
    L = line_at(t)
    c = L["c"] if L else (-1 if t < INTRO else 9)
    sleepy = clamp((t - SLEEP0) / CPL) if t >= SLEEP0 else 0.0
    img = SKY.copy()
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for (x, y, r, ph, sp) in STARS:
        a = 0.55 + 0.45 * math.sin(t * sp + ph)
        tiny_star(od, x, y, r * (0.7 + 0.3 * math.sin(t * sp + ph)), a)
    img.paste(ov, (0, 0), ov)
    mz = MOON_Z if t > SLEEP0 + 8 * BEAT else MOON
    img.paste(mz, (230 - 170, 170 - 170), mz)
    # shooting star in the reprise
    if recent(t, SLEEP0 + 4 * BEAT, 1.2):
        k = (t - SLEEP0 - 4 * BEAT) / 1.2; d = ImageDraw.Draw(img); x0, y0 = 500 + 1000 * k, 90 + 200 * k
        d.line([(x0 - 220, y0 - 45), (x0, y0)], fill=(255, 250, 220), width=6); tiny_star(d, x0, y0, 12, 1)
    img.paste(FG, (0, 0), FG)
    # fireflies
    d = ImageDraw.Draw(img)
    for (x, y, ph, sp) in FLIES:
        fx = (x + 40 * math.sin(t * sp + ph)) % W; fy = y + 25 * math.sin(t * sp * 1.3 + ph * 2)
        a = 0.5 + 0.5 * math.sin(t * 2.5 + ph)
        if a > 0.3: d.ellipse([fx - 6, fy - 6, fx + 6, fy + 6], fill=(255, 245, 150))
    lantern(img, 140, 955, t)
    # ---- the gift ----
    cur = None
    for k in range(7):
        if t >= GT[k] - 0.05: cur = k
    if cur is not None and t < FINALE + 0.3:
        kind = GIFTS[cur]
        g = 0.0
        if cur + 1 in GAG and t >= GAG[cur + 1]: g = clamp((t - GAG[cur + 1]) / 1.6)
        sc = 0.95 * pop(t - GT[cur], 0.7)
        nxt = GT[cur + 1] if cur + 1 < 7 else FINALE
        out = clamp((t - (nxt - 0.45)) / 0.4)
        sc *= (1 - ease(out))
        if t - GT[cur] < 3.0:
            ga = 1 - (t - GT[cur]) / 3.0; G2 = GLOW.copy(); G2.putalpha(G2.getchannel("A").point(lambda v: int(v * ga)))
            img.paste(G2, (1420 - 350, 620 - 350), G2)
        if sc > 0.03:
            Lg = gift_layer(kind, t, g)
            sz = (int(GW * sc), int(GH * sc)); Lg = Lg.resize(sz, Image.LANCZOS)
            img.paste(Lg, (int(1420 - sz[0] / 2), int(905 - sz[1])), Lg)
        d = ImageDraw.Draw(img)
        if out > 0.05:
            for k in range(8):
                a = k * math.pi / 4; r = 60 + 200 * out
                d.ellipse([1420 + r * math.cos(a) - 30, 650 + r * math.sin(a) - 30, 1420 + r * math.cos(a) + 30, 650 + r * math.sin(a) + 30], fill=(240, 240, 255))
        # label from the gift pop until the gag
        lab_end = GAG.get(cur + 1, nxt)
        if GT[cur] + 0.2 <= t < lab_end:
            s_ = pop(t - GT[cur] - 0.2, 0.6) * (1 - ease((t - lab_end + 0.4) / 0.4))
            B.rainbow_text(d, 1420, 200, LABEL[kind], 92, s_)
        if cur + 1 in GAG and recent(t, GAG[cur + 1], 2.4):
            tl = t - GAG[cur + 1]
            B.bubble(d, 1500, 230, GAG_TXT[cur + 1], (232, 52, 52) if cur + 1 not in (1, 6) else (45, 110, 230), pop(tl, 0.4) * (1 - ease((tl - 2.0) / 0.4)))
    # ---- finale: everyone comes back, hearts ----
    d = ImageDraw.Draw(img)
    if t >= FINALE + 0.3:
        fade = 1 - clamp((t - SLEEP0 - 2 * BEAT) / (4 * BEAT))
        if fade > 0.02:
            pos = [(1180, 470), (1400, 400), (1620, 470), (1160, 800), (1400, 820), (1650, 800), (1830, 640)]
            order = [0, 1, 2, 3, 4, 5, 6]
            for k in order:
                s_ = pop(t - FINALE - 0.4 - k * 0.35, 0.5) * fade
                if s_ < 0.05: continue
                M = mini(GIFTS[k]); M2 = M.resize((max(2, int(M.width * s_)), max(2, int(M.height * s_))))
                x, y = pos[k]; y += 8 * math.sin(t * 3 + k)
                img.paste(M2, (int(x - M2.width / 2), int(y - M2.height / 2)), M2)
            d = ImageDraw.Draw(img)
            if t < SLEEP0:
                B.rainbow_text(d, 1430, 180, "Sweetest baby in town!", 84, pop(t - FINALE - 0.3, 0.6))
            for k in range(6):
                ph = (t * 0.4 + k / 6) % 1
                hx = 520 + 300 * math.sin(k * 2.1) + 40 * math.sin(t * 2 + k); hy = 600 - ph * 450
                B.heart(d, hx, hy, 26 * (1 - ph * 0.4) * fade, (240, 80, 120))
    # ---- characters ----
    kid_env = MOUTH.get("kid"); papa_env = MOUTH.get("papa")
    km = B.mouth_at(kid_env, t); pm = B.mouth_at(papa_env, t)
    if L:   # Papa sings every note
        idx = sum(1 for s_ in L["starts"] if s_ <= t) - 1
        if idx >= 0: pm = max(pm, 0.75 * math.exp(-(t - L["starts"][idx]) * 2.3) + (0.25 if idx == len(L["starts"]) - 1 else 0))
    sway = 3 * math.sin(2 * math.pi * t / (4 * BEAT))
    k_arm, k_arml, k_look, k_eyes, k_blink = 30, -30, (-10, -6), "normal", (t % 3.6) < 0.14
    p_arm, p_arml, p_look, p_eyes, p_blink, p_tilt = 25, -28, (-12, 4), "normal", (t % 4.1) < 0.14, 0.0
    if c == -1:
        k_arm, k_arml = 125 + 15 * math.sin(t * 6), -40; k_look = (-12, 0); p_look = (-14, 4)
    if c == 0 and L and L["li"] == 0:     # baby can't sleep: wiggly, wide eyes
        k_arm = 60 + 40 * math.sin(t * 5); k_arml = -60 - 40 * math.sin(t * 5 + 1); k_look = (-12 * math.sin(t * 1.5), -12)
    for k in range(7):
        if recent(t, GT[k] - 0.3, 1.2): p_arm = 145; p_look = (14, -10)
        if recent(t, GT[k], 2.2):
            k_arm, k_arml = 145, -145; km = max(km, 0.7); k_look = (-14, -10)
    for k_, tg in GAG.items():
        if recent(t, tg, 2.2):
            k_look = (-14, -6); p_look = (14, -6)
            if k_ != 5: km = max(km, 0.45)
    laugh_k = recent(t, GAG.get(5, -9) + 0.7, 1.3)
    if FINALE <= t < SLEEP0:
        p_tilt = 6 * ease((t - FINALE) / 1.0); k_arm, k_arml = 140 + 10 * math.sin(t * 4), -140; p_arml = -150
    if sleepy > 0:
        k_arm, k_arml = 25, -25; k_look = (0, 4)
        if recent(t, SLEEP0 + 1.0, 1.2): km = max(km, 1.0); k_blink = True
        elif t < SLEEP0 + 6 * BEAT: k_eyes = "half"
        else: k_blink = True
        if t > SLEEP0 + 10 * BEAT: p_eyes = "half"; p_look = (-12, 8)
    if c == 9:
        k_blink = True; km = 0; p_eyes = "half"; p_look = (-12, 8); k_arm, k_arml = 25, -25
    lie = 4 * sleepy
    put_char(img, "kid", KS, KX, KF + 2 * math.sin(t * 3), mirror=True, tilt=-sway - lie, arm=k_arm, arm_l=k_arml, blink=k_blink,
             eyes=k_eyes, look=k_look, mouth=0 if laugh_k else km, laugh=laugh_k, left_front=False)
    put_char(img, "papa", PS, PX, PF, tilt=sway * 0.6 + p_tilt, arm=p_arm, arm_l=p_arml, blink=p_blink, eyes=p_eyes, look=p_look, mouth=pm)
    d = ImageDraw.Draw(img)
    hx, hy = KX, B.head_y(KS, KF)
    if sleepy > 0.35 or c == 9:
        for k in range(3):
            ph = (t * 0.35 + k / 3) % 1
            B.big_text(d, (hx - 170 - ph * 120 - k * 10, hy - 170 - ph * 200), "Z", int(40 + ph * 50), (200, 220, 255), 1 - ph * 0.7)
    # ---- texts ----
    if t < INTRO:
        B.big_text(d, (1440, 330), "Hush, Little Baby", 112, (255, 220, 60), max(0.9, pop(t, 0.4)))
        B.big_text(d, (1410, 470), "Lullaby with Papa", 66, (200, 220, 255), pop(t - 1.2, 0.6))
        for k in range(4):
            x = 1150 + k * 170
            B.star(d, x, 590 + 14 * math.sin(t * 3 + k), 26 * pop(t - 2.0 - k * 0.2, 0.5) + 0.1, (255, 220, 60))
    elif L:
        karaoke(d, L, t)
        if L["li"] == 0 and c == 8 and t - L["t0"] < 3:
            B.big_text(d, (1420, 330), "Sleepy time...", 96, (200, 220, 255), pop(t - L["t0"], 0.6) * (1 - ease((t - L["t0"] - 2.4) / 0.6)))
    else:
        te = t - T_OUT
        B.big_text(d, (1420, 330), "Good night!", 130, (255, 220, 60), pop(te - 0.3, 0.8))
        B.big_text(d, (1420, 470), "Sweet dreams, Barsy", 66, (200, 220, 255), pop(te - 1.2, 0.6))
        B.subscribe_button(d, 1420, 640, pop(te - 2.2, 0.5))
    return B.cinematic(img, warm=0.02, vignette=0.16)

def thumbnail(path):
    img = SKY.copy(); ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for (x, y, r, ph, sp) in STARS: tiny_star(od, x, y, r, 0.9)
    img.paste(ov, (0, 0), ov); img.paste(MOON, (60, 0), MOON); img.paste(FG, (0, 0), FG)
    for kind, (x, y, s) in zip(["bird", "dog", "ring"], [(1390, 650, 0.6), (1580, 1030, 0.7), (1780, 640, 0.42)]):
        Lg = gift_layer(kind, 0.3); Lg = Lg.resize((int(GW * s), int(GH * s)), Image.LANCZOS)
        img.paste(Lg, (int(x - Lg.width / 2), int(y - Lg.height)), Lg)
    put_char(img, "kid", 0.95, 470, 1070, mirror=True, arm=145, arm_l=-145, look=(-14, -10), mouth=0.7)
    put_char(img, "papa", 1.1, 880, 1090, arm=145, look=(14, -10), mouth=0.6)
    d = ImageDraw.Draw(img)
    B.big_text(d, (1330, 150), "HUSH, LITTLE BABY", 112, (255, 220, 60))
    B.bubble(d, 1690, 330, "WOW!", (232, 52, 52), 1.0)
    B.cinematic(img, vignette=0.12).resize((1280, 720), Image.LANCZOS).save(path, quality=92)

MOUTH = {}
if __name__ == "__main__":
    out, mode = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    wav = os.path.join(out, "hush_audio.wav")
    if mode != "sheet_only" or not os.path.exists(wav): build_audio(wav)
    MOUTH.update(B.load_mouth(wav))
    print("TOTAL", TOTAL, "GT", [round(x, 2) for x in GT], "GAG", {k: round(v, 2) for k, v in GAG.items()}, "FINALE", FINALE, "SLEEP0", SLEEP0)
    if mode in ("preview", "sheet_only"):
        ts = [float(x) for x in sys.argv[3].split(",")]
        ims = [frame(tt).resize((640, 360)) for tt in ts]
        c = Image.new("RGB", (1280, 360 * ((len(ims) + 1) // 2)), "white")
        for i, im in enumerate(ims): c.paste(im, ((i % 2) * 640, (i // 2) * 360))
        c.save(os.path.join(out, "hush_prev.jpg")); thumbnail(os.path.join(out, "hush_thumb.jpg"))
    else:
        print(B.render_video(frame, TOTAL, wav, os.path.join(out, "hush_little_baby_barsy.mp4")))
        thumbnail(os.path.join(out, "thumbnail_hush.jpg"))
