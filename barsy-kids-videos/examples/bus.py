"""The Wheels on the Bus — Barsy version (public-domain song, original visuals & arrangement)."""
import math, random, subprocess, wave, sys, os
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import song as S
import kids_colors_en as KC

W, H, FPS = 1920, 1080, 30
HERE = S.HERE; OUTL = S.OUTL
BPM = 112; BEAT = 60 / BPM

# ---------------- song structure ----------------
P_A = [("C4", .5), ("F4", 1), ("F4", .5), ("F4", .5), ("F4", 1), ("A4", 1), ("C5", 1), ("A4", 1), ("F4", 2)]
P_B = [("G4", 1), ("E4", 1), ("C4", 2)]
P_C = [("C5", 1), ("A4", 1), ("F4", 2)]
P_E = [("G4", 1), ("C4", 1), ("C4", 1), ("F4", 3)]
PHRASES = [P_A, P_B, P_C, P_A, P_E]
PH_CHORD = ["F", "C", "F", "F", None]
VERSE_BEATS = 32
VERSES = [
    ("wheels", "The wheels on the bus go round and round,", "round and round,", "round and round."),
    ("wipers", "The wipers on the bus go swish, swish, swish,", "swish, swish, swish,", "swish, swish, swish."),
    ("horn", "The horn on the bus goes beep, beep, beep,", "beep, beep, beep,", "beep, beep, beep."),
    ("doors", "The doors on the bus go open and shut,", "open and shut,", "open and shut."),
    ("frog", "The frog on the bus says ribbit, ribbit, ribbit,", "ribbit, ribbit, ribbit,", "ribbit, ribbit, ribbit."),
    ("friends", "The friends on the bus go up and down,", "up and down,", "up and down."),
]
INTRO_B, OUTRO_B = 16, 16
T_INTRO = INTRO_B * BEAT; T_VERSE = VERSE_BEATS * BEAT
TOTAL = T_INTRO + len(VERSES) * T_VERSE + OUTRO_B * BEAT
NF = {"C4": 261.63, "D4": 293.66, "E4": 329.63, "F4": 349.23, "G4": 392.0, "A4": 440.0, "Bb4": 466.16, "C5": 523.25}
CH = {"F": [174.61, 220.0, 261.63], "C": [130.81, 164.81, 196.0], "Bb": [116.54, 146.83, 174.61]}

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(t): t = clamp(t); return t * t * (3 - 2 * t)

def verse_phrases(v):
    kind, l1, l2, l3 = VERSES[v]
    tail = "all through the town!"
    return [l1, l2, l3, l1, tail]

# note events: (time, freq, dur, verse, phrase, note_idx, action)
EVENTS = []
for v in range(len(VERSES)):
    b = 0.0
    for pi, ph in enumerate(PHRASES):
        for ni, (nt, dl) in enumerate(ph):
            action = (pi in (1, 2)) or (pi in (0, 3) and ni >= 6)
            word_i = ni if pi in (1, 2) else ni - 6
            EVENTS.append((T_INTRO + v * T_VERSE + b * BEAT, NF[nt], dl * BEAT, v, pi, ni, action, word_i))
            b += dl
PH_START = []  # (verse, phrase) -> (start_time, [note start times])
for v in range(len(VERSES)):
    row = []
    for pi in range(5):
        ts = [e[0] for e in EVENTS if e[3] == v and e[4] == pi]
        row.append(ts)
    PH_START.append(row)

def action_type(v, word_i):
    k = VERSES[v][0]
    if k == "doors": return ["open", None, "shut"][word_i]
    if k == "friends": return ["up", None, "down"][word_i]
    return k

ACTIONS = [(e[0], e[3], action_type(e[3], e[7])) for e in EVENTS if e[6] and action_type(e[3], e[7])]

# ---------------- audio ----------------
SR = 44100
def make_audio(path):
    n = int(TOTAL * SR) + SR; out = np.zeros(n)
    def seg(st, dur):
        i0 = int(st * SR); L = min(int(dur * SR), n - i0)
        return (i0, L, np.arange(max(L, 0)) / SR)
    def tone(st, f, dur, amp, kind="toy"):
        i0, L, tt = seg(st, dur)
        if L <= 0: return
        if kind == "toy":
            w = np.sin(2 * np.pi * f * tt) + 0.45 * np.sin(4 * np.pi * f * tt) + 0.15 * np.sin(6 * np.pi * f * tt)
            e = np.minimum(1, tt / 0.005) * np.exp(-tt * 2.8)
        elif kind == "glock":
            w = np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * f * 2.76 * tt); e = np.exp(-tt * 4)
        elif kind == "pluck":
            w = np.sign(np.sin(2 * np.pi * f * tt)) * 0.3 + np.sin(2 * np.pi * f * tt); e = np.minimum(1, tt / 0.004) * np.exp(-tt * 10)
        elif kind == "bass":
            w = np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt); e = np.minimum(1, tt / 0.01) * np.exp(-tt * 4)
        out[i0:i0 + L] += amp * w * e
    def noise(st, dur, amp, dec, smooth=0):
        i0, L, tt = seg(st, dur)
        if L <= 0: return
        nz = np.random.randn(L)
        if smooth: nz = np.convolve(nz, np.ones(smooth) / smooth, mode="same")
        out[i0:i0 + L] += amp * nz * np.exp(-tt * dec)
    def chord_at(tb):
        # tb: time; returns chord name
        if tb < T_INTRO or tb >= T_INTRO + len(VERSES) * T_VERSE:
            return ["F", "F", "C", "F"][int((tb % (16 * BEAT)) // (4 * BEAT))]
        vb = ((tb - T_INTRO) % T_VERSE) / BEAT
        bounds = [0, 8.5, 12.5, 16.5, 25]
        if vb < 8.5: return "F"
        if vb < 12.5: return "C"
        if vb < 25: return "F"
        if vb < 27: return "C"
        return "F"
    nb = int(TOTAL / BEAT) + 1
    for b in range(nb):
        st = b * BEAT; ch = chord_at(st + 0.01)
        if b % 2 == 0:
            i0, L, tt = seg(st, 0.22)
            if L > 0: out[i0:i0 + L] += 0.45 * np.sin(2 * np.pi * np.cumsum(115 * np.exp(-tt * 22) + 45) / SR) * np.exp(-tt * 13)
            tone(st, CH[ch][0] / 2 if b % 4 == 0 else CH[ch][2] / 2, BEAT * 0.9, 0.35, "bass")
        else:
            noise(st, 0.12, 0.16, 32)
            for j, f in enumerate(CH[ch]): tone(st + j * 0.01, f * 2, BEAT * 0.5, 0.05, "pluck")
        noise(st + BEAT / 2, 0.04, 0.05, 90)
    # engine hum (very soft) whole song
    t = np.arange(n) / SR
    out += 0.025 * np.sin(2 * np.pi * 55 * t) * (0.6 + 0.4 * np.sin(2 * np.pi * 7 * t))
    # melody
    for (st, f, dl, v, pi, ni, act, wi) in EVENTS:
        tone(st, f * 2, dl + 0.3, 0.17, "toy"); tone(st, f * 4, dl, 0.035, "glock")
    # intro / outro melody (first phrase + tail)
    for base in (0.0, T_INTRO + len(VERSES) * T_VERSE):
        b = 0
        for nt, dl in P_A + [("G4", 1), ("C4", 1), ("C4", 1), ("F4", 3)]:
            tone(base + 1.0 + b * BEAT, NF[nt] * 2, dl * BEAT + 0.3, 0.12, "toy"); b += dl
    # bus horn at intro start
    for k in range(2):
        st = 0.3 + k * 0.3; i0, L, tt = seg(st, 0.2)
        out[i0:i0 + L] += 0.18 * (np.sign(np.sin(2 * np.pi * 392 * tt)) + np.sign(np.sin(2 * np.pi * 494 * tt))) * np.minimum(1, tt / 0.01) * np.minimum(1, (0.2 - tt) / 0.02)
    # action sfx
    for (st, v, a) in ACTIONS:
        if a == "wheels":
            i0, L, tt = seg(st, 0.45)
            out[i0:i0 + L] += 0.25 * np.sin(2 * np.pi * np.cumsum(90 + 140 * tt) / SR) * np.exp(-tt * 4) * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 30 * tt)))
        elif a == "wipers":
            i0, L, tt = seg(st, 0.35); nz = np.random.randn(L); nz = np.convolve(nz, np.ones(4) / 4, mode="same")
            out[i0:i0 + L] += 0.35 * nz * np.sin(np.pi * tt / 0.35) ** 2
        elif a == "horn":
            i0, L, tt = seg(st, 0.25)
            out[i0:i0 + L] += 0.16 * (np.sign(np.sin(2 * np.pi * 415 * tt)) + np.sign(np.sin(2 * np.pi * 523 * tt))) * np.minimum(1, tt / 0.01) * np.minimum(1, (0.25 - tt) / 0.03)
        elif a == "open":
            i0, L, tt = seg(st, 0.4); nz = np.convolve(np.random.randn(L), np.ones(10) / 10, mode="same")
            out[i0:i0 + L] += 0.5 * nz * np.sin(np.pi * tt / 0.4) * (0.5 + tt)
        elif a == "shut":
            i0, L, tt = seg(st, 0.25)
            out[i0:i0 + L] += 0.5 * np.sin(2 * np.pi * np.cumsum(140 * np.exp(-tt * 15) + 50) / SR) * np.exp(-tt * 18)
            noise(st, 0.05, 0.3, 80)
        elif a == "frog":
            for k in range(2):
                i0, L, tt = seg(st + k * 0.16, 0.13)
                saw = 2 * ((120 * tt) % 1) - 1
                out[i0:i0 + L] += 0.35 * saw * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 28 * tt))) * np.sin(np.pi * tt / 0.13)
        elif a in ("up", "down"):
            i0, L, tt = seg(st, 0.3)
            f = 250 + (500 if a == "up" else -150) * tt / 0.3
            out[i0:i0 + L] += 0.22 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 5)
    # rain bed in verse 2
    v0 = T_INTRO + 1 * T_VERSE; i0, L, tt = seg(v0, T_VERSE)
    rn = np.random.randn(L); rn = rn - np.convolve(rn, np.ones(3) / 3, mode="same")
    out[i0:i0 + L] += 0.05 * rn * np.minimum(1, tt / 1.0) * np.minimum(1, (T_VERSE - tt) / 1.0)
    out = out[:int(TOTAL * SR)]
    t = np.arange(len(out)) / SR
    out *= np.clip((TOTAL - t) / 1.5, 0, 1)
    out = out / np.max(np.abs(out)) * 0.9
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())

# ---------------- world layers ----------------
SKY = Image.new("RGB", (W, H))
_y = np.linspace(0, 1, H)[:, None, None]
SKY = Image.fromarray(((np.array([110, 195, 250]) * (1 - _y) + np.array([210, 240, 255]) * _y) * np.ones((1, W, 1))).astype(np.uint8))
def strip(draw_fn, width=3840):
    L = Image.new("RGBA", (width, H), (0, 0, 0, 0)); draw_fn(ImageDraw.Draw(L), width); return L
def far(d, w):
    for k in range(0, w, 480):
        d.ellipse([k - 200, 560, k + 520, 1000], fill=(140, 205, 120))
    rnd = random.Random(1)
    for _ in range(10):
        x = rnd.randint(0, w); cy = 120 + rnd.randint(0, 120)
        for ox, r in ((-60, 45), (0, 60), (60, 45)): d.ellipse([x + ox - r, cy - r, x + ox + r, cy + r * 0.8], fill=(255, 255, 255, 235))
def near(d, w):
    rnd = random.Random(2)
    x = 100
    while x < w - 300:
        if rnd.random() < 0.45:
            col = rnd.choice([(250, 160, 160), (160, 200, 250), (250, 220, 140), (190, 160, 240)])
            d.rectangle([x, 640, x + 220, 860], fill=col, outline=OUTL, width=5)
            d.polygon([(x - 25, 645), (x + 110, 540), (x + 245, 645)], fill=(200, 80, 80), outline=OUTL)
            d.rectangle([x + 30, 690, x + 90, 750], fill=(255, 245, 200), outline=OUTL, width=4)
            d.rectangle([x + 130, 760, x + 190, 860], fill=(150, 100, 70), outline=OUTL, width=4)
            x += 340
        else:
            r = rnd.randint(70, 100)
            d.rectangle([x + r - 14, 760, x + r + 14, 870], fill=(140, 95, 60), outline=OUTL, width=4)
            d.ellipse([x, 760 - 2.1 * r, x + 2 * r, 790], fill=(80, 175, 80), outline=OUTL, width=5)
            for _ in range(3):
                ax, ay = x + rnd.randint(30, 2 * r - 30), rnd.randint(int(600 - r), 740)
                d.ellipse([ax - 10, ay - 10, ax + 10, ay + 10], fill=(235, 60, 60), outline=OUTL, width=2)
            x += 2 * r + 120
def road(d, w):
    d.rectangle([0, 860, w, 900], fill=(200, 200, 210)); d.line([(0, 860), (w, 860)], fill=OUTL, width=4)
    d.rectangle([0, 900, w, H], fill=(90, 95, 110))
    for x in range(0, w, 240): d.rounded_rectangle([x, 1000, x + 130, 1016], radius=8, fill=(255, 220, 60))
FAR = strip(far); NEAR = strip(near); ROAD = strip(road)

def paste_wrap(img, layer, off):
    w = layer.width; o = int(off) % w
    img.paste(layer.crop((o, 0, min(w, o + W), H)), (0, 0), layer.crop((o, 0, min(w, o + W), H)))
    if o + W > w:
        rest = layer.crop((0, 0, o + W - w, H)); img.paste(rest, (w - o, 0), rest)

# ---------------- bus ----------------
BX0 = 330
WINS = [(400 + i * 205, 450, 400 + i * 205 + 170, 610) for i in range(4)]
WSH = (1290, 430, 1505, 640)
DOOR = (1175, 450, 1270, 835)
def make_body():
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle([330, 390, 1530, 850], radius=60, fill=(255, 200, 40), outline=OUTL, width=7)
    d.rectangle([336, 690, 1524, 725], fill=(232, 52, 52))
    d.text((925, 785), "BARSY BUS", font=S.font(64), fill=(255, 255, 255), stroke_width=6, stroke_fill=OUTL, anchor="mm")
    d.rounded_rectangle([1505, 700, 1560, 770], radius=14, fill=(255, 245, 170), outline=OUTL, width=5)
    d.rounded_rectangle([1490, 805, 1575, 840], radius=10, fill=(170, 170, 185), outline=OUTL, width=5)
    d.rounded_rectangle([300, 805, 350, 840], radius=10, fill=(170, 170, 185), outline=OUTL, width=5)
    for (x0, y0, x1, y1) in WINS + [WSH]:
        d.rounded_rectangle([x0, y0, x1, y1], radius=22, fill=(0, 0, 0, 0), outline=OUTL, width=6)
    d.rectangle([DOOR[0], DOOR[1], DOOR[2], DOOR[3]], fill=(0, 0, 0, 0), outline=OUTL, width=6)
    for cx in (520, 1330):
        d.pieslice([cx - 125, 840 - 125, cx + 125, 840 + 125], 180, 360, fill=(60, 60, 75))
    # punch holes
    a = np.array(L)
    for (x0, y0, x1, y1) in WINS + [WSH]:
        a[y0 + 4:y1 - 4, x0 + 4:x1 - 4, 3] = 0
    a[DOOR[1] + 4:DOOR[3] - 4, DOOR[0] + 4:DOOR[2] - 4, 3] = 0
    return Image.fromarray(a)
BODY = make_body()

def head(kind, **kw):
    L, _ = S.character(kind, **kw)
    K = S.K
    return L.crop((120 * K, 140 * K, 580 * K, 620 * K))
HEADS = {}
def get_head(kind, s, mouth_open=False, laugh=False, mirror=False):
    key = (kind, s, mouth_open, laugh, mirror)
    if key not in HEADS:
        hd = head(kind, mouth=0.7 if mouth_open else 0.0, laugh=laugh, look=(10, 0))
        hd = hd.resize((int(hd.width * s / S.K), int(hd.height * s / S.K)), Image.LANCZOS)
        if mirror: hd = hd.transpose(Image.FLIP_LEFT_RIGHT)
        HEADS[key] = hd
    return HEADS[key]

def wheel(d, cx, cy, ang):
    d.ellipse([cx - 100, cy - 100, cx + 100, cy + 100], fill=(50, 50, 60), outline=OUTL, width=6)
    d.ellipse([cx - 55, cy - 55, cx + 55, cy + 55], fill=(200, 200, 215), outline=OUTL, width=5)
    for k in range(5):
        a = ang + k * 2 * math.pi / 5
        d.line([(cx, cy), (cx + 50 * math.cos(a), cy + 50 * math.sin(a))], fill=(120, 120, 140), width=8)
    d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=(255, 200, 40), outline=OUTL, width=4)

def bubble(d, x, y, text, col, s):
    if s <= 0.03: return
    f = S.font(70 * s); bb = d.textbbox((x, y), text, font=f, anchor="mm")
    pts = []
    cx, cy = x, y; rx = (bb[2] - bb[0]) / 2 + 40 * s; ry = (bb[3] - bb[1]) / 2 + 34 * s
    for i in range(24):
        a = i * 2 * math.pi / 24; rr = 1.0 if i % 2 == 0 else 1.13
        pts.append((cx + rx * rr * math.cos(a), cy + ry * rr * math.sin(a)))
    d.polygon(pts, fill=(255, 255, 255), outline=OUTL)
    d.line(pts + pts[:1], fill=OUTL, width=5)
    d.text((x, y), text, font=f, fill=col, anchor="mm")

# ---------------- motion precompute ----------------
NFR = int(TOTAL * FPS) + 2
def speed(t):
    v4s = T_INTRO + 3 * T_VERSE; v4e = v4s + T_VERSE
    base = 320.0
    if v4s <= t < v4e:
        tl = t - v4s
        return base * (1 - ease(tl / 1.6)) if tl < T_VERSE - 1.6 else base * ease((tl - (T_VERSE - 1.6)) / 1.6)
    return base
OFF = np.cumsum([speed(i / FPS) / FPS for i in range(NFR)])

def bus_x(t):
    if t < T_INTRO: return -1500 * (1 - ease(t / (T_INTRO * 0.55)))
    tout = T_INTRO + len(VERSES) * T_VERSE
    if t > tout + 4 * BEAT: return 1700 * ease((t - tout - 4 * BEAT) / (OUTRO_B * BEAT * 0.5))
    return 0.0

def locate(t):
    tv = t - T_INTRO
    if tv < 0 or tv >= len(VERSES) * T_VERSE: return None
    return int(tv // T_VERSE)

def recent(t, kinds, window):
    best = None
    for (st, v, a) in ACTIONS:
        if a in kinds and 0 <= t - st < window: best = (st, a)
    return best

# ---------------- frame ----------------
def karaoke(d, t, v):
    phr = verse_phrases(v)
    cur = None
    for pi in range(5):
        ts = PH_START[v][pi]
        if ts[0] - 0.15 <= t: cur = pi
    if cur is None: cur = 0
    words = phr[cur].split(" "); ts = PH_START[v][cur]
    idx = sum(1 for x in ts if x <= t) - 1
    f = S.font(66)
    widths = [d.textlength(w_ + " ", font=f) for w_ in words]
    tw = sum(widths); x = W / 2 - tw / 2
    d.rounded_rectangle([x - 50, 950, x + tw + 30, 1060], radius=50, fill=(255, 255, 255), outline=OUTL, width=6)
    for i, (w_, ww) in enumerate(zip(words, widths)):
        col = (232, 52, 52) if i <= idx else (70, 62, 90)
        d.text((x, 1005), w_, font=f, fill=col, anchor="lm")
        if i == idx and idx >= 0:
            S.star(d, x + d.textlength(w_, font=f) / 2, 930 - 18 * abs(math.sin((t - ts[idx]) * 6)), 18, (255, 200, 40))
        x += ww

def frame(t):
    fi = min(int(t * FPS), NFR - 1); off = OFF[fi]
    v = locate(t); kind = VERSES[v][0] if v is not None else None
    img = SKY.copy()
    if kind == "wipers":
        tl = t - (T_INTRO + v * T_VERSE); dk = ease(tl / 1.2) * (1 - ease((tl - T_VERSE + 1.2) / 1.2))
        img = Image.blend(img, Image.new("RGB", (W, H), (120, 130, 150)), 0.45 * dk)
    d = ImageDraw.Draw(img)
    d.ellipse([1640, 60, 1800, 220], fill=(255, 215, 60), outline=(240, 160, 30), width=6)
    paste_wrap(img, FAR, off * 0.25); paste_wrap(img, NEAR, off * 0.7); paste_wrap(img, ROAD, off)
    d = ImageDraw.Draw(img)
    bx = bus_x(t)
    # bounce
    bob = 4 * math.sin(t * 18)
    up = recent(t, ("up", "down"), 0.5)
    if up:
        k = (t - up[0]) / 0.5; bob += (-45 if up[1] == "up" else 25) * math.sin(math.pi * k)
    by = bob
    # bus stop sign during doors verse
    if kind == "doors":
        tl = t - (T_INTRO + v * T_VERSE); s = S.pop(tl - 1.2, 0.5) * (1 - ease((tl - T_VERSE + 1.5) / 0.5))
        if s > 0.05:
            d.line([(1700, 880), (1700, 880 - 330 * s)], fill=(120, 120, 130), width=12)
            d.ellipse([1700 - 70 * s, 880 - 400 * s, 1700 + 70 * s, 880 - 260 * s], fill=(45, 110, 230), outline=OUTL, width=5)
            d.text((1700, 880 - 330 * s), "BUS", font=S.font(max(8, int(40 * s))), fill=(255, 255, 255), anchor="mm")
    # window backgrounds
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
    for (x0, y0, x1, y1) in WINS + [WSH]:
        ld.rectangle([x0, y0, x1, y1], fill=(205, 238, 255))
    sing = any(0 <= t - e[0] < 0.25 for e in EVENTS)
    pb = 0.0
    if up: pb = (-30 if up[1] == "up" else 20) * math.sin(math.pi * (t - up[0]) / 0.5)
    # passengers
    hp = get_head("papa", 0.36, mouth_open=sing); layer.paste(hp, (int(WINS[0][0] + 85 - hp.width / 2), int(470 + pb)), hp)
    fr = recent(t, ("frog",), 0.3); fj = -40 * math.sin(math.pi * (t - fr[0]) / 0.3) if fr else 0
    KC.obj(ld, "frog", WINS[1][0] + 85, 560 + fj + pb, 0.55, (60, 185, 80))
    S.star(ld, WINS[2][0] + 85, 540 + pb, 62, (255, 215, 60))
    ld.ellipse([WINS[2][0] + 70, 528 + pb, WINS[2][0] + 78, 540 + pb], fill=OUTL); ld.ellipse([WINS[2][0] + 92, 528 + pb, WINS[2][0] + 100, 540 + pb], fill=OUTL)
    ld.arc([WINS[2][0] + 72, 536 + pb, WINS[2][0] + 98, 556 + pb], 20, 160, fill=OUTL, width=3)
    KC.obj(ld, "fish", WINS[3][0] + 80, 545 + pb, 0.45, (45, 110, 230))
    hk = get_head("kid", 0.4, mouth_open=sing, laugh=(kind == "frog" and fr is not None))
    layer.paste(hk, (int(WSH[0] + 100 - hk.width / 2), int(455 + pb)), hk)
    # door interior (behind panels)
    ld.rectangle([DOOR[0], DOOR[1], DOOR[2], DOOR[3]], fill=(90, 70, 70))
    # door panels
    do = 0.0
    if kind == "doors":
        r = recent(t, ("open", "shut"), 10)
        if r:
            k = clamp((t - r[0]) / 0.25)
            do = k if r[1] == "open" else 1 - k
    dw = (DOOR[2] - DOOR[0]) / 2 * (1 - 0.85 * do)
    for sx, x0 in ((1, DOOR[0]), (-1, DOOR[2])):
        xa, xb = (x0, x0 + dw) if sx == 1 else (x0 - dw, x0)
        ld.rectangle([xa, DOOR[1], xb, DOOR[3]], fill=(255, 215, 90), outline=OUTL, width=4)
        if xb - xa > 24:
            ld.rectangle([xa + 10, DOOR[1] + 20, xb - 10, DOOR[1] + 170], fill=(205, 238, 255), outline=OUTL, width=3)
    layer.paste(BODY, (0, 0), BODY)
    ld = ImageDraw.Draw(layer)
    # wiper
    if kind == "wipers":
        a = math.radians(-20 - 70 * (0.5 + 0.5 * math.sin(t * 2 * math.pi / (BEAT * 2))))
        px, py = WSH[0] + 30, WSH[3] - 20
        ld.line([(px, py), (px + 190 * math.cos(a), py + 190 * math.sin(a))], fill=OUTL, width=10)
        ld.ellipse([px - 12, py - 12, px + 12, py + 12], fill=OUTL)
    # wheels
    spin = off / 100 * (2.5 if (kind == "wheels" and recent(t, ("wheels",), 0.4)) else 1)
    for cx in (520, 1330): wheel(ld, cx, 840, spin)
    if kind == "wheels" and recent(t, ("wheels",), 0.4):
        for cx in (520, 1330):
            ld.arc([cx - 140, 700, cx + 140, 980], 200, 320, fill=(255, 255, 255), width=8)
    img.paste(layer, (int(bx), int(by)), layer)
    d = ImageDraw.Draw(img)
    # rain
    if kind == "wipers":
        rnd = random.Random(int(t * 30))
        for _ in range(140):
            x = rnd.randint(0, W); y = rnd.randint(0, H)
            d.line([(x, y), (x - 12, y + 40)], fill=(220, 235, 255), width=3)
    # action bubbles
    r = recent(t, ("wheels", "wipers", "horn", "open", "shut", "frog", "up", "down"), 0.55)
    if r:
        s = S.pop(t - r[0], 0.3) * (1 - ease((t - r[0] - 0.4) / 0.15))
        a = r[1]
        pos = {"wheels": (920, 640, "ROUND!", (232, 52, 52)), "wipers": (1640, 380, "SWISH!", (45, 110, 230)), "horn": (1720, 600, "BEEP!", (232, 52, 52)),
               "open": (1225, 330, "OPEN!", (60, 185, 80)), "shut": (1225, 330, "SHUT!", (232, 52, 52)), "frog": (WINS[1][0] + 85 + bx, 340, "RIBBIT!", (60, 185, 80)),
               "up": (960, 300, "UP!", (150, 75, 200)), "down": (960, 300, "DOWN!", (250, 140, 30))}[a]
        bubble(d, pos[0] + (bx if a not in ("frog",) else 0), pos[1], pos[2], pos[3], s)
    # texts
    if t < T_INTRO:
        S.rainbow_text(d, W / 2, 130, "The Wheels on the Bus", 110, S.pop(t - 0.4, 0.8))
        S.big_text(d, (W / 2, 260), "with Barsy!", 80, (255, 255, 255), S.pop(t - 1.4, 0.7))
    elif v is not None:
        karaoke(d, t, v)
        tl = t - (T_INTRO + v * T_VERSE)
        if tl < 2.2:
            lab = ["Wheels!", "Wipers!", "Horn!", "Doors!", "Frog!", "Friends!"][v]
            S.big_text(d, (W / 2, 150), lab, 120, (255, 220, 60), S.pop(tl, 0.5) * (1 - ease((tl - 1.8) / 0.4)))
    else:
        te = t - T_INTRO - len(VERSES) * T_VERSE
        S.big_text(d, (W / 2, 160), "Bye-bye!", 130, (255, 220, 60), S.pop(te - 0.2, 0.7))
        sp = S.pop(te - 1.2, 0.6)
        if sp > 0.05:
            fnt = S.font(70 * sp); txt = "SUBSCRIBE"
            bb = d.textbbox((W / 2, 330), txt, font=fnt, anchor="mm")
            d.rounded_rectangle([bb[0] - 40, bb[1] - 25, bb[2] + 40, bb[3] + 25], radius=int(40 * sp), fill=(230, 30, 40), outline=(255, 255, 255), width=8)
            d.text((W / 2, 330), txt, font=fnt, fill=(255, 255, 255), anchor="mm")
    return img

def thumbnail(path):
    img = frame(T_INTRO + 2 * T_VERSE + 7.0 * BEAT)
    img = img.copy(); d = ImageDraw.Draw(img)
    S.rainbow_text(d, W / 2, 140, "WHEELS ON THE BUS", 150)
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
        c.save(os.path.join(HERE, "bus_prev.jpg")); thumbnail(os.path.join(HERE, "bus_thumb.jpg")); sys.exit()
    wav = os.path.join(HERE, "bus_audio.wav"); make_audio(wav)
    nf = int(TOTAL * FPS); nproc = 4; step = (nf + nproc - 1) // nproc
    tmp = os.path.join(HERE, "chunks_b"); os.makedirs(tmp, exist_ok=True)
    jobs = [(k * step, min(nf, (k + 1) * step), os.path.join(tmp, f"c{k}.mp4")) for k in range(nproc)]
    with Pool(nproc) as pool: parts = pool.map(render_chunk, jobs)
    lst = os.path.join(tmp, "list.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    mp4 = os.path.join(OUT, "wheels_on_the_bus_barsy.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", wav, "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4], check=True)
    thumbnail(os.path.join(OUT, "thumbnail_bus.jpg"))
    print("done", mp4, TOTAL)
