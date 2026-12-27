"""If You're Happy and You Know It — Barsy action song (public-domain song, original visuals & arrangement)."""
import math, random, subprocess, wave, sys, os
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw
import song as S
import kids_colors_en as KC

W, H, FPS = 1920, 1080, 30
HERE = S.HERE; OUTL = S.OUTL
BPM = 104; BEAT = 60 / BPM
NF = {"G4": 392.0, "A4": 440.0, "B4": 493.88, "C5": 523.25, "D5": 587.33, "E5": 659.25, "F5": 698.46, "G5": 783.99, "A5": 880.0}
E8 = 0.5
LINE_NOTES = [
    [("G4", E8), ("G4", E8), ("C5", E8), ("C5", E8), ("C5", E8), ("C5", E8), ("C5", E8), ("C5", E8), ("B4", E8), ("C5", E8), ("D5", 1)],
    [("G4", E8), ("G4", E8), ("D5", E8), ("D5", E8), ("D5", E8), ("D5", E8), ("D5", E8), ("D5", E8), ("C5", E8), ("D5", E8), ("E5", 1)],
    [("E5", E8), ("E5", E8), ("F5", E8), ("F5", E8), ("F5", E8), ("F5", E8), ("A5", E8), ("A5", E8),
     ("A5", E8), ("A5", E8), ("G5", E8), ("G5", E8), ("F5", E8), ("F5", E8), ("E5", E8), ("E5", E8)],
    [("D5", E8), ("D5", E8), ("D5", E8), ("D5", E8), ("C5", E8), ("C5", E8), ("B4", E8), ("B4", E8), ("A4", E8), ("B4", E8), ("C5", 1)],
]
LINE_CHORDS = [["C", "C", "G", "G"], ["G", "G", "C", "C"], ["F", "F", "C", "C"], ["G", "G", "C", "C"]]  # per 2 beats
CH = {"C": [130.81, 164.81, 196.0], "F": [174.61, 220.0, 261.63], "G": [196.0, 246.94, 293.66]}
ACTIONS = [  # key, tokens for the action phrase, bubble text, colour, verse title
    ("clap", ["clap", "your", "hands!"], "CLAP!", (232, 52, 52), "Clap your hands!"),
    ("stomp", ["stomp", "your", "feet!"], "STOMP!", (250, 140, 30), "Stomp your feet!"),
    ("nod", ["nod", "your", "head!"], "NOD!", (60, 185, 80), "Nod your head!"),
    ("jump", ["jump", "up", "high!"], "JUMP!", (45, 110, 230), "Jump up high!"),
    ("hooray", ["shout", "hoo", "~ray!"], "HOORAY!", (150, 75, 200), 'Shout "Hooray!"'),
    ("clap", ["clap", "your", "hands!"], "CLAP!", (232, 52, 52), "Everybody clap!"),
]
HEAD = ["If", "you're", "hap", "~py", "and", "you", "know", "it,"]
L3 = HEAD + ["then", "your", "face", "will", "sure", "~ly", "show", "it!"]
INTRO_BEATS, OUTRO_BEATS, VERSE_BEATS = 8, 16, 32
T_INTRO = INTRO_BEATS * BEAT; T_VERSE = VERSE_BEATS * BEAT
TOTAL = T_INTRO + len(ACTIONS) * T_VERSE + OUTRO_BEATS * BEAT

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(t): t = clamp(t); return t * t * (3 - 2 * t)

# ---------- events ----------
NOTES = []   # (time, freq, dur, verse, line, idx)
ACT = []     # (time, verse, kind, n)
for v in range(len(ACTIONS)):
    for li in range(4):
        t0 = T_INTRO + v * T_VERSE + li * 8 * BEAT; b = 0.0
        for ni, (nt, dl) in enumerate(LINE_NOTES[li]):
            NOTES.append((t0 + b * BEAT, NF[nt], dl * BEAT, v, li, ni)); b += dl
        if li != 2:
            kind = ACTIONS[v][0]
            if kind == "hooray":
                ACT.append((t0 + 6 * BEAT, v, kind, 0))
            else:
                for k in range(2): ACT.append((t0 + (6 + k) * BEAT, v, kind, k))
T_OUT = T_INTRO + len(ACTIONS) * T_VERSE
for k in range(6): ACT.append((T_OUT + 4 * BEAT + k * BEAT, None, "clap", k))
ACT.append((T_OUT + 11 * BEAT, None, "hooray", 0))

def tokens(v, li):
    if li == 2: return L3
    return HEAD + ACTIONS[v][1]

# ---------- audio ----------
SR = 44100
def make_audio(path):
    n = int(TOTAL * SR) + SR; out = np.zeros(n)
    def seg(st, dur):
        i0 = int(st * SR); L = max(0, min(int(dur * SR), n - i0)); return i0, L, np.arange(L) / SR
    def tone(st, f, dur, amp, kind="toy"):
        i0, L, tt = seg(st, dur)
        if L <= 0: return
        if kind == "toy":
            w = np.sin(2 * np.pi * f * tt) + 0.45 * np.sin(4 * np.pi * f * tt) + 0.15 * np.sin(6 * np.pi * f * tt); e = np.minimum(1, tt / 0.005) * np.exp(-tt * 3)
        elif kind == "glock":
            w = np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * f * 2.76 * tt); e = np.exp(-tt * 4)
        elif kind == "pluck":
            w = np.sign(np.sin(2 * np.pi * f * tt)) * 0.3 + np.sin(2 * np.pi * f * tt); e = np.minimum(1, tt / 0.004) * np.exp(-tt * 10)
        else:
            w = np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt); e = np.minimum(1, tt / 0.01) * np.exp(-tt * 4)
        out[i0:i0 + L] += amp * w * e
    def noise(st, dur, amp, dec, lp=0, hp=False):
        i0, L, tt = seg(st, dur)
        if L <= 0: return
        nz = np.random.randn(L)
        if lp: nz = np.convolve(nz, np.ones(lp) / lp, mode="same")
        if hp: nz = nz - np.convolve(nz, np.ones(5) / 5, mode="same")
        out[i0:i0 + L] += amp * nz * np.exp(-tt * dec)
    def chord_at(t):
        if T_INTRO <= t < T_OUT:
            vb = ((t - T_INTRO) % T_VERSE) / BEAT; li = int(vb // 8); k = int((vb % 8) // 2)
            return LINE_CHORDS[li][k]
        return ["C", "F", "G", "C"][int((t % (8 * BEAT)) // (2 * BEAT))]
    b = 0
    while b * BEAT < TOTAL:
        st = b * BEAT; ch = chord_at(st + 0.01)
        if b % 2 == 0:
            i0, L, tt = seg(st, 0.22)
            out[i0:i0 + L] += 0.45 * np.sin(2 * np.pi * np.cumsum(115 * np.exp(-tt * 22) + 45) / SR) * np.exp(-tt * 13)
            tone(st, CH[ch][0] / 2, BEAT * 0.9, 0.33, "bass")
        else:
            noise(st, 0.14, 0.18, 28, hp=True)
            tone(st, CH[ch][2] / 2, BEAT * 0.8, 0.22, "bass")
            for j, f in enumerate(CH[ch]): tone(st + j * 0.008, f * 2, BEAT * 0.45, 0.05, "pluck")
        noise(st + BEAT / 2, 0.04, 0.05, 90, hp=True)
        b += 1
    for (st, f, dl, v, li, ni) in NOTES:
        tone(st, f, dl + 0.3, 0.17, "toy"); tone(st, f * 2, dl, 0.035, "glock")
    # intro & outro melody (line 1 + line 4)
    for base, lines in ((0.0, [0]), (T_OUT, [0, 3])):
        for k, li in enumerate(lines):
            bb = 0.0
            for nt, dl in LINE_NOTES[li]:
                tone(base + (k * 8 + bb) * BEAT, NF[nt], dl * BEAT + 0.3, 0.12, "toy"); bb += dl
    for (st, v, kind, k) in ACT:
        if kind == "clap":
            for j in range(3): noise(st + j * 0.008, 0.06, 0.55, 55, hp=True)
        elif kind == "stomp":
            i0, L, tt = seg(st, 0.3)
            out[i0:i0 + L] += 0.8 * np.sin(2 * np.pi * np.cumsum(90 * np.exp(-tt * 12) + 38) / SR) * np.exp(-tt * 10)
            noise(st, 0.08, 0.25, 40, lp=6)
        elif kind == "nod":
            i0, L, tt = seg(st, 0.18)
            out[i0:i0 + L] += 0.3 * np.sin(2 * np.pi * np.cumsum(900 - 2500 * tt) / SR) * np.exp(-tt * 12)
        elif kind == "jump":
            i0, L, tt = seg(st, 0.45)
            out[i0:i0 + L] += 0.28 * np.sin(2 * np.pi * np.cumsum(200 + 900 * tt + 60 * np.sin(tt * 50)) / SR) * np.exp(-tt * 4)
        elif kind == "hooray":
            i0, L, tt = seg(st, 0.9)   # party horn
            saw = 2 * ((np.cumsum(330 + 120 * np.minimum(1, tt / 0.15)) / SR) % 1) - 1
            out[i0:i0 + L] += 0.18 * saw * np.minimum(1, tt / 0.03) * np.exp(-tt * 1.8)
            i0, L, tt = seg(st, 1.6)   # crowd cheer swell
            nz = np.convolve(np.random.randn(L), np.ones(3) / 3, mode="same")
            out[i0:i0 + L] += 0.16 * nz * np.minimum(1, tt / 0.15) * np.exp(-tt * 1.8)
            for j, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]): tone(st + j * 0.06, f, 1.0, 0.07, "glock")
    out = out[:int(TOTAL * SR)]
    t = np.arange(len(out)) / SR; out *= np.clip((TOTAL - t) / 1.5, 0, 1)
    out = out / np.max(np.abs(out)) * 0.9
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())

# ---------- stage background ----------
def make_stage():
    y = np.linspace(0, 1, H)[:, None, None]
    img = Image.fromarray(((np.array([120, 200, 250]) * (1 - y) + np.array([215, 240, 255]) * y) * np.ones((1, W, 1))).astype(np.uint8))
    d = ImageDraw.Draw(img)
    for i, c in enumerate(S.RAINBOW):
        r = 760 - i * 38
        d.arc([W / 2 - r, 820 - r, W / 2 + r, 820 + r], 180, 360, fill=c, width=38)
    d.ellipse([-300, 620, 900, 1200], fill=(120, 200, 100)); d.ellipse([1000, 600, 2300, 1200], fill=(105, 190, 90))
    for cx, cy, r in [(250, 170, 60), (330, 140, 75), (410, 170, 60), (1550, 140, 60), (1630, 110, 75), (1710, 140, 60)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255))
    # bunting
    pts = [(x, 60 + 60 * math.sin(math.pi * x / W)) for x in range(0, W + 1, 40)]
    d.line(pts, fill=OUTL, width=4)
    for i, x in enumerate(range(20, W, 110)):
        yy = 60 + 60 * math.sin(math.pi * x / W)
        d.polygon([(x - 35, yy), (x + 35, yy), (x, yy + 70)], fill=S.RAINBOW[i % 6], outline=OUTL)
    # stage floor
    d.rounded_rectangle([-50, 830, W + 50, 1150], radius=60, fill=(215, 160, 100), outline=OUTL, width=6)
    for k in range(1, 12): d.line([(k * 175, 836), (k * 175 - 60, H)], fill=(190, 135, 80), width=4)
    d.rectangle([0, 830, W, 852], fill=(240, 90, 110))
    for x in range(30, W, 120):
        d.ellipse([x - 14, 827, x + 14, 855], fill=(255, 230, 110), outline=OUTL, width=3)
    return img
STAGE = make_stage()

# ---------- characters ----------
def recent(t, kinds=None, window=0.6):
    best = None
    for e in ACT:
        if (kinds is None or e[2] in kinds) and 0 <= t - e[0] < window: best = e
    return best

def sing_mouth(t):
    m = 0.0
    for (st, f, dl, v, li, ni) in NOTES:
        if 0 <= t - st < 0.4: m = max(m, 0.7 * math.exp(-(t - st) * 6))
    return m

def pose(t, who="kid"):
    kw = dict(arm=25 + 10 * math.sin(t * 6), arm_l=-28 - 10 * math.sin(t * 6), mouth=sing_mouth(t) if who == "kid" else 0.0)
    jump = abs(math.sin(math.pi * t / BEAT)) * 10; tilt = 3 * math.sin(2 * math.pi * t / (2 * BEAT))
    vi = None
    if T_INTRO <= t < T_OUT: vi = int((t - T_INTRO) // T_VERSE)
    kind = ACTIONS[vi][0] if vi is not None else ("clap" if t >= T_OUT + 3.5 * BEAT else None)
    e = recent(t, (kind,), 1.6 if kind == "hooray" else 0.6) if kind else None
    # pre-pose during the line so the action reads clearly
    if kind == "clap":
        dt = (t - e[0]) if e else 9
        closed = dt < 0.12
        kw.update(arm=-62 if closed else 35, arm_l=62 if closed else -35, left_front=True)
    elif kind == "jump" and e:
        dt = t - e[0]; jump += 190 * math.sin(math.pi * clamp(dt / 0.5)); kw.update(arm=160, arm_l=-160, laugh=dt < 0.5)
    elif kind == "stomp" and e:
        dt = t - e[0]; jump -= 18 * (1 - clamp(dt / 0.15)); tilt = (7 if e[3] % 2 == 0 else -7) * (1 - clamp(dt / 0.3))
    elif kind == "nod" and e:
        dt = t - e[0]; tilt = 12 * math.sin(math.pi * clamp(dt / 0.35)) * (1 if e[3] % 2 == 0 else -1)
        kw.update(blink=dt < 0.2)
    elif kind == "hooray" and e:
        dt = t - e[0]; kw.update(arm=150 + 15 * math.sin(dt * 14), arm_l=-150 - 15 * math.sin(dt * 14), laugh=True); jump += 60 * abs(math.sin(dt * 7))
    if t < T_INTRO:
        kw.update(arm=122 + 18 * math.sin(t * 9))
    return kw, jump, tilt, kind, e

def put(img, kind, s, x, y, mirror=False, tilt=0.0, **kw):
    L, _ = S.character(kind, **kw)
    sz = (int(S.LW * s), int(S.LH * s)); L = L.resize(sz, Image.LANCZOS)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    if abs(tilt) > 0.1: L = L.rotate(tilt, resample=Image.BICUBIC, center=(sz[0] / 2, sz[1] * 0.97))
    img.paste(L, (int(x - sz[0] / 2), int(y - sz[1])), L)

def bubble(d, x, y, text, col, s):
    if s <= 0.03: return
    f = S.font(84 * s); bb = d.textbbox((x, y), text, font=f, anchor="mm")
    rx = (bb[2] - bb[0]) / 2 + 46 * s; ry = (bb[3] - bb[1]) / 2 + 38 * s
    pts = [(x + rx * (1 if i % 2 == 0 else 1.14) * math.cos(i * math.pi / 12), y + ry * (1 if i % 2 == 0 else 1.14) * math.sin(i * math.pi / 12)) for i in range(24)]
    d.polygon(pts, fill=(255, 255, 255)); d.line(pts + pts[:1], fill=OUTL, width=6)
    d.text((x, y), text, font=f, fill=col, anchor="mm")

def karaoke(d, t, v):
    vb = (t - T_INTRO - v * T_VERSE) / BEAT; li = min(3, int(vb // 8))
    toks = tokens(v, li)
    starts = [e[0] for e in NOTES if e[3] == v and e[4] == li]
    idx = sum(1 for s_ in starts if s_ <= t) - 1
    words = [];
    for k, tk in enumerate(toks):
        if tk.startswith("~") and words: words[-1][0] += tk[1:]; words[-1][1].append(k)
        else: words.append([tk, [k]])
    fs = 62
    while True:
        f = S.font(fs); widths = [d.textlength(w_[0] + " ", font=f) for w_ in words]
        if sum(widths) < 1760 or fs <= 36: break
        fs -= 2
    tw = sum(widths); x = W / 2 - tw / 2
    d.rounded_rectangle([x - 50, 965, x + tw + 30, 1065], radius=50, fill=(255, 255, 255), outline=OUTL, width=6)
    for (wtxt, ks), ww in zip(words, widths):
        col = ACTIONS[v][3] if max(ks) <= idx else (70, 62, 90)
        d.text((x, 1015), wtxt, font=f, fill=col, anchor="lm")
        if idx in ks:
            S.star(d, x + d.textlength(wtxt, font=f) / 2, 945 - 16 * abs(math.sin((t - starts[idx]) * 6)), 18, (255, 200, 40))
        x += ww

def frame(t):
    img = STAGE.copy(); d = ImageDraw.Draw(img)
    kw, jump, tilt, kind, e = pose(t)
    shake = 0
    if kind == "stomp" and e and t - e[0] < 0.15: shake = int(10 * math.sin((t - e[0]) * 120))
    # friends: papa (left), frog & star (right)
    pkw = dict(kw); pkw["mouth"] = 0.0; pkw.pop("blink", None)
    put(img, "papa", 0.82, 340 + shake, 900 - jump * 0.6, tilt=-tilt, **pkw)
    fj = jump * 1.2 + (40 if kind in ("jump", "hooray") and e else 0) * abs(math.sin((t - (e[0] if e else 0)) * 6))
    KC.obj(d, "frog", 1500 + shake, 770 - fj, 0.9, (60, 185, 80))
    sx, sy = 1760 + shake, 620 - jump
    rot = (t * 3) if (kind == "hooray" and e) else 0.25 * math.sin(t * 4)
    pts = [(sx + (95 if i % 2 == 0 else 45) * math.cos(-math.pi / 2 + rot + i * math.pi / 5), sy + (95 if i % 2 == 0 else 45) * math.sin(-math.pi / 2 + rot + i * math.pi / 5)) for i in range(10)]
    d.polygon(pts, fill=(255, 215, 60)); d.line(pts + pts[:1], fill=OUTL, width=5)
    for s_ in (-1, 1): d.ellipse([sx + s_ * 20 - 8, sy - 14, sx + s_ * 20 + 8, sy + 4], fill=OUTL)
    d.arc([sx - 20, sy - 2, sx + 20, sy + 24], 20, 160, fill=OUTL, width=4)
    # Barsy (center)
    put(img, "kid", 1.0, W / 2 + shake, 950 - jump, mirror=True, tilt=tilt, **kw)
    d = ImageDraw.Draw(img)
    # dust puffs on stomp
    if kind == "stomp" and e and t - e[0] < 0.35:
        k = (t - e[0]) / 0.35
        for sgn in (-1, 1):
            for j in range(3):
                cx = W / 2 + sgn * (120 + 80 * k + j * 30); cy = 930 - j * 18 - 30 * k; r = 26 * (1 - k) + 6
                d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(245, 235, 220), outline=(200, 190, 170), width=3)
    # confetti on hooray
    if kind == "hooray" and e and t - e[0] < 1.6:
        k = t - e[0]; rnd = random.Random(int(e[0] * 10))
        for j in range(70):
            x0 = rnd.uniform(0, W); vx = rnd.uniform(-120, 120); y0 = rnd.uniform(-300, 0)
            x = x0 + vx * k + 30 * math.sin(k * 6 + j); y = y0 + 520 * k + 80 * k * k
            a = k * 8 + j; c = S.RAINBOW[j % 6]
            d.polygon([(x + 14 * math.cos(a), y + 8 * math.sin(a)), (x - 14 * math.cos(a), y - 8 * math.sin(a)),
                       (x - 14 * math.cos(a) + 6, y - 8 * math.sin(a) + 10), (x + 14 * math.cos(a) + 6, y + 8 * math.sin(a) + 10)], fill=c)
    # action bubble
    if e and kind:
        dt = t - e[0]
        s = S.pop(dt, 0.25) * (1 - ease((dt - 0.45) / 0.15)) if kind != "hooray" else S.pop(dt, 0.3) * (1 - ease((dt - 1.3) / 0.3))
        col = ACTIONS[[a[0] for a in ACTIONS].index(kind)][3]
        txt = ACTIONS[[a[0] for a in ACTIONS].index(kind)][2]
        side = (1 if e[3] % 2 == 0 else -1)
        bubble(d, W / 2 + side * 380, 330, txt, col, s * (1.3 if kind == "hooray" else 1.0))
    # texts
    if t < T_INTRO:
        S.rainbow_text(d, 1400, 230, "If You're Happy", 96, S.pop(t - 0.2, 0.7))
        S.rainbow_text(d, 1400, 350, "and You Know It!", 96, S.pop(t - 0.7, 0.7))
    elif t < T_OUT:
        v = int((t - T_INTRO) // T_VERSE); tl = t - T_INTRO - v * T_VERSE
        karaoke(d, t, v)
        if tl < 2.4:
            S.big_text(d, (1400, 300), ACTIONS[v][4], 92, ACTIONS[v][3], S.pop(tl, 0.5) * (1 - ease((tl - 2.0) / 0.4)))
    else:
        te = t - T_OUT
        S.rainbow_text(d, 1420, 230, "GREAT JOB!", 120, S.pop(te - 0.2, 0.6))
        if te > 4.5:
            S.big_text(d, (1420, 370), "Bye-bye!", 96, (255, 255, 255), S.pop(te - 4.5, 0.5))
        sp = S.pop(te - 5.5, 0.5)
        if sp > 0.05:
            fnt = S.font(64 * sp); txt = "SUBSCRIBE"
            bb = d.textbbox((1420, 500), txt, font=fnt, anchor="mm")
            d.rounded_rectangle([bb[0] - 40, bb[1] - 25, bb[2] + 40, bb[3] + 25], radius=int(36 * sp), fill=(230, 30, 40), outline=(255, 255, 255), width=8)
            d.text((1420, 500), txt, font=fnt, fill=(255, 255, 255), anchor="mm")
    return img

def thumbnail(path):
    img = STAGE.copy(); d = ImageDraw.Draw(img)
    put(img, "papa", 0.82, 340, 900, arm=150, arm_l=-150, laugh=True)
    KC.obj(d, "frog", 1460, 720, 0.9, (60, 185, 80))
    put(img, "kid", 1.05, W / 2, 960, mirror=True, arm=160, arm_l=-160, laugh=True)
    d = ImageDraw.Draw(img)
    rnd = random.Random(5)
    for j in range(60):
        x, y, a = rnd.uniform(0, W), rnd.uniform(0, 700), rnd.uniform(0, 6)
        d.polygon([(x + 14 * math.cos(a), y + 8 * math.sin(a)), (x - 14 * math.cos(a), y - 8 * math.sin(a)), (x - 8, y + 12), (x + 20, y + 12)], fill=S.RAINBOW[j % 6])
    S.rainbow_text(d, W / 2, 180, "CLAP YOUR HANDS!", 150)
    bubble(d, 1560, 420, "CLAP!", (232, 52, 52), 1.3)
    img.resize((1280, 720), Image.LANCZOS).save(path, quality=92)

def render_chunk(args):
    i0, i1, path = args
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)
    for i in range(i0, i1): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait(); return path

if __name__ == "__main__":
    OUT = sys.argv[1]; mode = sys.argv[2]
    if mode == "preview":
        ts = [float(x) for x in sys.argv[3].split(",")]
        ims = [frame(t).resize((640, 360)) for t in ts]
        c = Image.new("RGB", (1280, 360 * ((len(ims) + 1) // 2)), "white")
        for i, im in enumerate(ims): c.paste(im, ((i % 2) * 640, (i // 2) * 360))
        c.save(os.path.join(HERE, "happy_prev.jpg")); thumbnail(os.path.join(HERE, "happy_thumb.jpg")); sys.exit()
    wav = os.path.join(HERE, "happy_audio.wav"); make_audio(wav)
    nf = int(TOTAL * FPS); nproc = 4; step = (nf + nproc - 1) // nproc
    tmp = os.path.join(HERE, "chunks_h"); os.makedirs(tmp, exist_ok=True)
    jobs = [(k * step, min(nf, (k + 1) * step), os.path.join(tmp, f"c{k}.mp4")) for k in range(nproc)]
    with Pool(nproc) as pool: parts = pool.map(render_chunk, jobs)
    lst = os.path.join(tmp, "list.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    mp4 = os.path.join(OUT, "if_youre_happy_barsy.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", wav, "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4], check=True)
    thumbnail(os.path.join(OUT, "thumbnail_happy.jpg"))
    print("done", mp4, TOTAL)
