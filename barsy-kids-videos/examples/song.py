"""Barsy Barsy Yes Papa — original 2D cartoon version of a public-domain nursery rhyme."""
import math, random, subprocess, wave, sys, os
from functools import lru_cache
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1920, 1080, 30
HERE = os.path.dirname(os.path.abspath(__file__))
VOICE = os.path.join(os.path.dirname(HERE), "assets", "voices")
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

@lru_cache(maxsize=512)
def font(sz): return ImageFont.truetype(FONT, max(8, int(sz)))

OUTL = (70, 62, 90); FUR = (238, 238, 243); CREAM = (252, 247, 236); SPOT = (95, 95, 112); PINK = (255, 160, 180)
RAINBOW = [(232, 52, 52), (250, 140, 30), (250, 200, 30), (60, 185, 80), (45, 110, 230), (150, 75, 200)]

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(t): t = clamp(t); return t * t * (3 - 2 * t)
def pop(t, dur=0.6):
    t = t / dur
    if t <= 0: return 0.0
    if t >= 1: return 1.0
    return 1 - math.exp(-5 * t) * math.cos(9 * t)

# ---------------- timing (3/4 at 120 bpm: 1 bar = 1.5 s) ----------------
BPM = 120; BEAT = 60 / BPM; BAR = 3 * BEAT
INTRO_BARS, VERSE_BARS, OUTRO_BARS, PASSES = 4, 10, 4, 3
T_INTRO = INTRO_BARS * BAR; T_VERSE = VERSE_BARS * BAR; T_OUTRO = OUTRO_BARS * BAR
TOTAL = T_INTRO + PASSES * T_VERSE + T_OUTRO

LINES = [  # (speaker, text, voice file, (start,end) seconds in file)
    ("papa", "Barsy, Barsy!", "papa", (0.00, 0.92)),
    ("kid", "Yes, Papa?", "kid", (0.00, 0.95)),
    ("papa", "Eating sugar?", "papa", (1.04, 1.86)),
    ("kid", "No, Papa!", "kid", (1.20, 2.06)),
    ("papa", "Telling lies?", "papa", (2.13, 3.33)),
    ("kid", "No, Papa!", "kid", (2.41, 3.20)),
    ("papa", "Open your mouth!", "papa", (3.38, 4.25)),
    ("kid", "Ha ha ha!", "kid", (3.47, 4.60)),
]
VOICE_OFF = 0.05

def verse_index(t):
    """returns (pass, t_in_verse) or None"""
    tv = t - T_INTRO
    if tv < 0 or tv >= PASSES * T_VERSE: return None
    p = int(tv // T_VERSE)
    return p, tv - p * T_VERSE

# ---------------- audio ----------------
SR = 44100
def load_wav(name):
    with wave.open(os.path.join(VOICE, name + ".wav")) as w:
        return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64) / 32768

NOTE = {"C4": 261.63, "D4": 293.66, "E4": 329.63, "F4": 349.23, "G4": 392.0, "A4": 440.0, "B4": 493.88, "C5": 523.25, "D5": 587.33, "E5": 659.25, "G5": 783.99}
MELODY = [  # per line bar: (note, start beat, dur beats)
    [("G4", 0, .5), ("E4", .5, .5), ("G4", 1, .5), ("E4", 1.5, 1)],
    [("G4", 0, 1), ("G4", 1, .5), ("A4", 1.5, 1.5)],
    [("A4", 0, .5), ("A4", .5, .5), ("G4", 1, .5), ("G4", 1.5, 1)],
    [("E4", 0, 1), ("D4", 1, .5), ("C4", 1.5, 1.5)],
    [("G4", 0, .5), ("E4", .5, .5), ("G4", 1, 1.5)],
    [("E4", 0, 1), ("D4", 1, .5), ("C4", 1.5, 1.5)],
    [("C5", 0, .5), ("A4", .5, .5), ("G4", 1, 2)],
    [("E4", 0, .5), ("G4", .5, .5), ("C5", 1, 2)],
    [("E5", 0, .5), ("D5", .5, .5), ("C5", 1, .5), ("G4", 1.5, .5), ("E4", 2, .5), ("G4", 2.5, .5)],
    [("C5", 0, 3)],
]
CHORDS = {"C": [130.81, 164.81, 196.0], "F": [174.61, 220.0, 261.63], "G": [196.0, 246.94, 293.66]}
VERSE_CH = ["C", "C", "F", "C", "G", "G", "F", "C", "G", "C"]
INTRO_CH = ["C", "F", "G", "C"]; OUTRO_CH = ["C", "F", "G", "C"]

def make_audio(path):
    n = int(TOTAL * SR) + SR; out = np.zeros(n)
    env_papa = np.zeros(int(TOTAL * FPS) + FPS); env_kid = np.zeros_like(env_papa)
    def tone(start, f, dur, amp, kind):
        i0 = int(start * SR); L = min(int(dur * SR), n - i0)
        if L <= 0: return
        tt = np.arange(L) / SR
        if kind == "toy":
            w = np.sin(2 * np.pi * f * tt) + 0.45 * np.sin(4 * np.pi * f * tt) + 0.2 * np.sin(6 * np.pi * f * tt)
            e = np.minimum(1, tt / 0.005) * np.exp(-tt * 3.0)
        elif kind == "pluck":
            w = np.sign(np.sin(2 * np.pi * f * tt)) * 0.3 + np.sin(2 * np.pi * f * tt)
            e = np.minimum(1, tt / 0.004) * np.exp(-tt * 9)
        elif kind == "bass":
            w = np.sin(2 * np.pi * f * tt) + 0.25 * np.sin(4 * np.pi * f * tt)
            e = np.minimum(1, tt / 0.01) * np.exp(-tt * 3.5)
        else:  # bell
            w = np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(2 * np.pi * f * 2.76 * tt) + 0.25 * np.sin(2 * np.pi * f * 5.4 * tt)
            e = np.exp(-tt * 2.5)
        out[i0:i0 + L] += amp * w * e
    def backing(t0, chords):
        for b, ch in enumerate(chords):
            bt = t0 + b * BAR
            tone(bt, CHORDS[ch][0] / 2, BEAT * 1.2, 0.42, "bass")
            for k in (1, 2):
                for f in CHORDS[ch]:
                    tone(bt + k * BEAT, f * 2, BEAT * 0.5, 0.06, "pluck")
            # kick on 1, shaker eighths
            i0 = int(bt * SR); L = int(0.25 * SR); tt = np.arange(L) / SR
            fk = 110 * np.exp(-tt * 20) + 45
            out[i0:i0 + L] += 0.5 * np.sin(2 * np.pi * np.cumsum(fk) / SR) * np.exp(-tt * 12)
            for e8 in range(6):
                i1 = int((bt + e8 * BEAT / 2) * SR); L2 = int(0.05 * SR)
                nz = np.diff(np.random.randn(L2 + 1))
                out[i1:i1 + L2] += (0.06 if e8 % 2 else 0.035) * nz * np.exp(-np.arange(L2) / SR * 70)
    backing(0, INTRO_CH)
    for p in range(PASSES):
        t0 = T_INTRO + p * T_VERSE
        backing(t0, VERSE_CH)
        mel_amp = 0.06 if p < 2 else 0.26
        for b, phrase in enumerate(MELODY):
            for note, sb, db in phrase:
                tone(t0 + b * BAR + sb * BEAT, NOTE[note], db * BEAT * 1.3, mel_amp if b < 8 else 0.16, "toy")
        clips = {k: load_wav(k) for k in ("papa", "kid")}
        for li, (spk, _, src, (a, b)) in enumerate(LINES):
            st = t0 + li * BAR + VOICE_OFF
            seg = clips[src][int(a * SR):int(b * SR)].copy()
            fade = min(len(seg), int(0.02 * SR))
            seg[:fade] *= np.linspace(0, 1, fade); seg[-fade:] *= np.linspace(1, 0, fade)
            i0 = int(st * SR)
            if p < 2:
                out[i0:i0 + len(seg)] += seg * (1.6 if spk == "papa" else 3.3)
            # mouth envelope (also in pass 3: characters mouth the words)
            env = env_papa if spk == "papa" else env_kid
            hop = SR // FPS
            for fi in range(len(seg) // hop):
                r = np.sqrt(np.mean(seg[fi * hop:(fi + 1) * hop] ** 2))
                idx = int(st * FPS) + fi
                if idx < len(env): env[idx] = max(env[idx], r)
        # sugar burst sfx (pop + sparkle) at "Ha ha ha"
        sb_t = t0 + 7 * BAR + 0.25
        i0 = int(sb_t * SR); L = int(0.15 * SR); tt = np.arange(L) / SR
        out[i0:i0 + L] += 0.5 * np.sin(2 * np.pi * (500 + 2500 * tt) * tt) * np.exp(-tt * 25)
        for k, f in enumerate([1568, 2093, 2637]):
            tone(sb_t + 0.05 + k * 0.07, f, 1.0, 0.08, "bell")
        # boing for head shakes
        for li in (3, 5):
            st = t0 + li * BAR + 1.0
            i0 = int(st * SR); L = int(0.35 * SR); tt = np.arange(L) / SR
            out[i0:i0 + L] += 0.18 * np.sin(2 * np.pi * (220 + 60 * np.sin(tt * 40)) * tt) * np.exp(-tt * 8)
    t_out = T_INTRO + PASSES * T_VERSE
    backing(t_out, OUTRO_CH)
    for k, f in enumerate([523.25, 659.25, 783.99, 1046.5]):
        tone(t_out + 0.3 + k * 0.12, f, 2.0, 0.12, "bell")
    for k, f in enumerate([523.25, 659.25, 783.99, 1046.5]):
        tone(0.2 + k * 0.12, f, 2.0, 0.10, "bell")
    out = out[:int(TOTAL * SR)]
    t = np.arange(len(out)) / SR
    out *= np.clip((TOTAL - t) / 1.5, 0, 1)
    out = out / np.max(np.abs(out)) * 0.9
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
    def norm(e):
        e = np.convolve(e, [0.25, 0.5, 0.25], mode="same")
        return np.clip(e / (np.percentile(e[e > 0], 90) + 1e-9), 0, 1)
    np.save(path + ".env.npy", np.stack([norm(env_papa), norm(env_kid)]))

# ---------------- room background ----------------
def make_room():
    img = Image.new("RGB", (W, H), (255, 226, 190)); d = ImageDraw.Draw(img)
    for x in range(0, W, 80):
        d.rectangle([x, 0, x + 38, 860], fill=(255, 233, 202))
    # window
    d.rounded_rectangle([110, 140, 560, 560], radius=18, fill=(250, 250, 250), outline=OUTL, width=6)
    d.rectangle([135, 165, 535, 535], fill=(140, 205, 250))
    for cx, cy, r in [(250, 260, 45), (300, 240, 55), (350, 265, 42)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255))
    d.ellipse([420, 190, 500, 270], fill=(255, 215, 60))
    d.rectangle([135, 420, 535, 535], fill=(120, 200, 95))
    d.line([(335, 165), (335, 535)], fill=(250, 250, 250), width=12); d.line([(135, 350), (535, 350)], fill=(250, 250, 250), width=12)
    for x0 in (80, 500):
        d.polygon([(x0, 120), (x0 + 90, 120), (x0 + 70, 600), (x0 + 10, 600)], fill=(240, 110, 120), outline=OUTL)
    d.rounded_rectangle([60, 105, 610, 130], radius=10, fill=(150, 100, 60), outline=OUTL, width=4)
    # picture frame (rainbow)
    d.rounded_rectangle([820, 160, 1100, 380], radius=12, fill=(255, 255, 255), outline=(170, 110, 60), width=14)
    for i, c in enumerate(RAINBOW):
        r = 120 - i * 14
        d.arc([960 - r, 360 - r, 960 + r, 360 + r], 180, 360, fill=c, width=14)
    # baseboard + floor
    d.rectangle([0, 840, W, 870], fill=(250, 250, 250), outline=OUTL, width=3)
    d.rectangle([0, 870, W, H], fill=(205, 150, 95))
    for y in range(870, H, 52):
        d.line([(0, y), (W, y)], fill=(180, 125, 75), width=3)
        off = (y // 52) % 2 * 160
        for x in range(off, W, 320):
            d.line([(x, y), (x, y + 52)], fill=(180, 125, 75), width=3)
    d.ellipse([350, 930, 1600, 1100], fill=(120, 170, 230), outline=OUTL, width=5)
    d.ellipse([430, 955, 1520, 1075], outline=(255, 255, 255), width=6)
    # kitchen counter (right)
    d.rectangle([1560, 560, 1920, 870], fill=(250, 250, 250), outline=OUTL, width=5)
    d.rectangle([1545, 540, 1920, 575], fill=(120, 200, 190), outline=OUTL, width=5)
    for y0 in (600, 735):
        d.rounded_rectangle([1590, y0, 1740, y0 + 115], radius=8, outline=OUTL, width=4)
        d.rounded_rectangle([1760, y0, 1910, y0 + 115], radius=8, outline=OUTL, width=4)
        d.ellipse([1720, y0 + 50, 1734, y0 + 64], fill=OUTL); d.ellipse([1766, y0 + 50, 1780, y0 + 64], fill=OUTL)
    # plant
    d.polygon([(1430, 860), (1460, 760), (1560, 760), (1590, 860)], fill=(230, 120, 70), outline=OUTL)
    for a in range(-60, 70, 20):
        x = 1510 + 120 * math.sin(math.radians(a)); y = 760 - 150 * math.cos(math.radians(a))
        d.ellipse([x - 32, y - 18, x + 32, y + 18], fill=(70, 170, 80), outline=OUTL, width=3)
        d.line([(1510, 760), (x, y)], fill=(60, 140, 60), width=6)
    return img

def sugar_cube(d, x, y, s, ang=0.0):
    pts = []
    for k in range(4):
        a = ang + math.pi / 4 + k * math.pi / 2
        pts.append((x + s * 0.72 * math.cos(a), y + s * 0.72 * math.sin(a)))
    d.polygon(pts, fill=(255, 255, 255))
    d.line(pts + pts[:1], fill=(95, 90, 125), width=max(2, int(s / 11)), joint="curve")
    d.line([pts[0], pts[1]], fill=(200, 205, 225), width=max(1, int(s / 8)))

def sugar_jar(d, cx, by, lid_open):
    d.rounded_rectangle([cx - 85, by - 190, cx + 85, by], radius=30, fill=(215, 240, 250), outline=OUTL, width=5)
    rnd = random.Random(2)
    for i in range(16):
        sugar_cube(d, cx - 55 + (i % 4) * 36 + rnd.randint(-4, 4), by - 30 - (i // 4) * 32, 30, rnd.uniform(-0.2, 0.2))
    d.rounded_rectangle([cx - 70, by - 120, cx + 70, by - 70], radius=8, fill=(232, 52, 52), outline=OUTL, width=3)
    d.text((cx, by - 95), "SUGAR", font=font(34), fill=(255, 255, 255), anchor="mm")
    if lid_open:
        d.rounded_rectangle([cx + 40, by - 260, cx + 190, by - 225], radius=12, fill=(240, 120, 150), outline=OUTL, width=5)
    else:
        d.rounded_rectangle([cx - 95, by - 225, cx + 95, by - 185], radius=12, fill=(240, 120, 150), outline=OUTL, width=5)
        d.ellipse([cx - 20, by - 250, cx + 20, by - 215], fill=(240, 120, 150), outline=OUTL, width=4)

ROOM = make_room()

# ---------------- characters ----------------
LW, LH, K = 700, 900, 2
def character(kind, arm=25, arm_l=-28, blink=False, eyes="normal", look=(0, 0), mouth=0.0, laugh=False,
              brows=0, puff=False, sugar_mouth=False, hold_sugar=False, hide_sugar=False, left_front=False):
    L = Image.new("RGBA", (LW * K, LH * K), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    papa = kind == "papa"
    def E(x0, y0, x1, y1, **kw):
        if "width" in kw: kw["width"] = int(kw["width"] * K)
        d.ellipse([x0 * K, y0 * K, x1 * K, y1 * K], **kw)
    def C(x, y, r, **kw): E(x - r, y - r, x + r, y + r, **kw)
    def capsule(p, q, w, col):
        d.line([p[0] * K, p[1] * K, q[0] * K, q[1] * K], fill=OUTL, width=int((w + 12) * K))
        for (x, y) in (p, q): C(x, y, (w + 12) / 2, fill=OUTL)
        d.line([p[0] * K, p[1] * K, q[0] * K, q[1] * K], fill=col, width=int(w * K))
        for (x, y) in (p, q): C(x, y, w / 2, fill=col)
    sleeve = (120, 170, 230) if papa else FUR
    # tail
    for i in range(22):
        s = i / 21
        x = 455 + 170 * s; y = 780 - 260 * s * s
        C(x, y, 40, fill=OUTL)
    for i in range(22):
        s = i / 21
        x = 455 + 170 * s; y = 780 - 260 * s * s
        C(x, y, 34, fill=SPOT if i % 5 == 4 else FUR)
    if hide_sugar:
        dd = ImageDraw.Draw(L)
        sugar_cube(dd, 500 * K, 735 * K, 46 * K, 0.3)
    # left arm
    def draw_left():
        sh = (245, 625); a = math.radians(arm_l)
        hl = (sh[0] + 130 * math.sin(a), sh[1] + 130 * math.cos(a))
        capsule(sh, hl, 62, sleeve); C(hl[0], hl[1], 36, fill=FUR, outline=OUTL, width=6)
    if not left_front: draw_left()
    # body
    if papa:
        E(205, 555, 495, 875, fill=(120, 170, 230), outline=OUTL, width=6)
        d.polygon([(300 * K, 575 * K), (350 * K, 640 * K), (400 * K, 575 * K)], fill=(255, 255, 255), outline=OUTL, width=4 * K)
        for yb in (680, 740, 800):
            C(350, yb, 9, fill=(255, 255, 255), outline=OUTL, width=3)
        d.polygon([(305 * K, 590 * K), (350 * K, 612 * K), (305 * K, 634 * K)], fill=(232, 52, 52), outline=OUTL, width=3 * K)
        d.polygon([(395 * K, 590 * K), (350 * K, 612 * K), (395 * K, 634 * K)], fill=(232, 52, 52), outline=OUTL, width=3 * K)
        C(350, 612, 11, fill=(200, 40, 40), outline=OUTL, width=3)
    else:
        E(215, 560, 485, 870, fill=FUR, outline=OUTL, width=6)
        E(272, 640, 428, 855, fill=CREAM)
        for (x, y) in [(240, 640), (455, 690), (250, 760), (450, 790)]:
            E(x - 18, y - 14, x + 18, y + 14, outline=SPOT, width=6)
    E(225, 815, 335, 890, fill=FUR, outline=OUTL, width=6)
    E(365, 815, 475, 890, fill=FUR, outline=OUTL, width=6)
    for fx in (250, 280, 310, 390, 420, 450): C(fx, 868, 7, fill=PINK)
    if left_front: draw_left()
    # right arm
    hand = None
    def draw_arm():
        nonlocal hand
        sh = (455, 625); a = math.radians(arm)
        hand = (sh[0] + 140 * math.sin(a), sh[1] + 140 * math.cos(a))
        capsule(sh, hand, 62, sleeve)
        C(hand[0], hand[1], 40, fill=FUR, outline=OUTL, width=6)
        if hold_sugar:
            sugar_cube(d, hand[0] * K, (hand[1] - 55) * K, 50 * K, 0.2)
    if arm is not None and arm <= 90: draw_arm()
    # ears + head
    for ex in (195, 505):
        C(ex, 215, 62, fill=FUR, outline=OUTL, width=6); C(ex, 222, 32, fill=PINK)
    C(350, 390, 212, fill=FUR, outline=OUTL, width=6)
    for (x, y, r) in [(220, 300, 20), (480, 300, 20), (175, 400, 16), (525, 400, 16), (250, 245, 14), (450, 245, 14), (205, 480, 13), (495, 480, 13), (350, 215, 16)]:
        E(x - r, y - r * 0.8, x + r, y + r * 0.8, outline=SPOT, width=6)
    if puff:
        E(228, 425, 472, 560, fill=CREAM)
        E(222, 470, 300, 540, fill=(255, 180, 195)); E(400, 470, 478, 540, fill=(255, 180, 195))
    else:
        E(262, 415, 438, 545, fill=CREAM)
    # eyes
    lx, ly = look
    for ex in (282, 418):
        if laugh or eyes == "laugh":
            d.arc([(ex - 38) * K, (355) * K, (ex + 38) * K, (410) * K], 200, 340, fill=OUTL, width=9 * K)
        elif blink:
            d.arc([(ex - 38) * K, 340 * K, (ex + 38) * K, 390 * K], 20, 160, fill=OUTL, width=8 * K)
        else:
            E(ex - 40, 318, ex + 40, 418, fill=(255, 255, 255), outline=OUTL, width=5)
            E(ex - 30 + lx, 335 + ly, ex + 30 + lx, 412 + ly, fill=(110, 185, 200) if not papa else (120, 160, 110))
            E(ex - 18 + lx, 352 + ly, ex + 18 + lx, 405 + ly, fill=(35, 40, 55))
            C(ex + 9 + lx, 360 + ly, 10, fill=(255, 255, 255)); C(ex - 10 + lx, 392 + ly, 5, fill=(255, 255, 255))
            if eyes == "half":
                d.pieslice([(ex - 42) * K, 316 * K, (ex + 42) * K, 420 * K], 180, 360, fill=FUR)
                d.line([(ex - 42) * K, 368 * K, (ex + 42) * K, 368 * K], fill=OUTL, width=6 * K)
    if brows or papa:
        lift = 22 if brows else 0
        for ex, sgn in ((282, 1), (418, -1)):
            d.arc([(ex - 40) * K, (290 - lift) * K, (ex + 40) * K, (330 - lift) * K], 200, 340, fill=(80, 80, 95), width=10 * K)
    # blush
    bl = Image.new("RGBA", L.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(bl)
    for bx in (215, 485):
        bd.ellipse([(bx - 38) * K, 440 * K, (bx + 38) * K, 480 * K], fill=(255, 140, 160, 110))
    L.alpha_composite(bl); d = ImageDraw.Draw(L)
    # nose
    d.polygon([(325 * K, 440 * K), (375 * K, 440 * K), (350 * K, 468 * K)], fill=(240, 120, 145), outline=OUTL)
    # mouth
    if laugh:
        d.chord([300 * K, 455 * K, 400 * K, 560 * K], 0, 180, fill=(150, 40, 60), outline=OUTL, width=5 * K)
        E(322, 515, 378, 552, fill=(255, 130, 150))
        if sugar_mouth:
            for k, (sx, sy) in enumerate([(330, 492), (365, 498)]):
                sugar_cube(d, sx * K, sy * K, 26 * K, 0.3 * k)
    elif mouth > 0.08:
        h = 14 + 44 * mouth
        E(322, 474, 378, 474 + h, fill=(150, 40, 60), outline=OUTL, width=5)
        E(332, 474 + h * 0.5, 368, 474 + h - 3, fill=(255, 130, 150))
    elif puff:
        E(335, 478, 365, 492, fill=(150, 40, 60), outline=OUTL, width=4)
    else:
        d.arc([300 * K, 455 * K, 352 * K, 500 * K], 10, 170, fill=OUTL, width=6 * K)
        d.arc([348 * K, 455 * K, 400 * K, 500 * K], 10, 170, fill=OUTL, width=6 * K)
    if papa:  # mustache
        for sx in (-1, 1):
            E(350 + sx * 30 - 34, 458, 350 + sx * 30 + 34, 482, fill=(115, 110, 128), outline=OUTL, width=3)
    for (x, y) in [(295, 470), (285, 488), (405, 470), (415, 488)]:
        C(x, y, 5, fill=SPOT)
    if arm is not None and arm > 90: draw_arm()
    return L, hand

KID = dict(x=700, y=1010, s=0.82)
PAPA = dict(x=1230, y=1040, s=1.06)

def place(img, layer, hand, cfg, mirror=False, bounce=0.0, tilt=0.0):
    sz = (int(LW * cfg["s"]), int(LH * cfg["s"]))
    L = layer.resize(sz, Image.LANCZOS)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    if abs(tilt) > 0.1:
        L = L.rotate(tilt, resample=Image.BICUBIC, center=(sz[0] / 2, sz[1] * 0.97))
    px = int(cfg["x"] - sz[0] / 2); py = int(cfg["y"] - sz[1] - bounce)
    img.paste(L, (px, py), L)
    if hand is None: return None
    hx = (LW - hand[0]) if mirror else hand[0]
    return (px + hx * cfg["s"], py + hand[1] * cfg["s"])

def head_pos(cfg):
    return (cfg["x"], cfg["y"] - (LH - 390) * cfg["s"])

# ---------------- text ----------------
def big_text(d, xy, txt, sz, fill, s=1.0):
    if s <= 0.02: return
    f = font(sz * s)
    d.text(xy, txt, font=f, fill=OUTL, stroke_width=max(2, int(sz * 0.14 * s)), stroke_fill=OUTL, anchor="mm")
    d.text(xy, txt, font=f, fill=fill, stroke_width=max(1, int(sz * 0.065 * s)), stroke_fill=(255, 255, 255), anchor="mm")

def rainbow_text(d, cx, cy, txt, sz, s=1.0):
    if s <= 0.02: return
    f = font(sz * s)
    widths = [d.textlength(ch, font=f) for ch in txt]
    x = cx - sum(widths) / 2; j = 0
    for ch, w in zip(txt, widths):
        if ch != " ":
            d.text((x + w / 2, cy), ch, font=f, fill=RAINBOW[j % 6], stroke_width=max(2, int(sz * 0.09 * s)), stroke_fill=(255, 255, 255), anchor="mm")
            j += 1
        x += w

def star(d, x, y, r, col):
    pts = [(x + (r if i % 2 == 0 else r * 0.45) * math.cos(-math.pi / 2 + i * math.pi / 5),
            y + (r if i % 2 == 0 else r * 0.45) * math.sin(-math.pi / 2 + i * math.pi / 5)) for i in range(10)]
    d.polygon(pts, fill=col, outline=OUTL)

def heart(d, x, y, r, col):
    d.ellipse([x - r, y - r * 0.7, x, y + r * 0.3], fill=col); d.ellipse([x, y - r * 0.7, x + r, y + r * 0.3], fill=col)
    d.polygon([(x - r * 0.97, y - 0.1 * r), (x + r * 0.97, y - 0.1 * r), (x, y + r)], fill=col)

# ---------------- frame ----------------
ENV = None
def env_at(t):
    i = int(t * FPS)
    if ENV is None or i >= ENV.shape[1]: return 0.0, 0.0
    return float(ENV[0, i]), float(ENV[1, i])

def camera(img, zoom, focus):
    if zoom <= 1.001: return img
    nw, nh = W / zoom, H / zoom
    x0 = clamp(focus[0] - nw / 2, 0, W - nw); y0 = clamp(focus[1] - nh / 2, 0, H - nh)
    return img.crop((int(x0), int(y0), int(x0 + nw), int(y0 + nh))).resize((W, H), Image.BICUBIC)

def cam_target(t):
    """returns (zoom, focus) target for time t"""
    vi = verse_index(t)
    wide = (1.0, (W / 2, H / 2))
    if vi is None: return wide
    p, tv = vi
    bar = int(tv // BAR)
    if p == 2 or bar >= 7: return wide
    z = 1.6 if p == 0 else 1.3
    cfg = PAPA if LINES[bar][0] == "papa" else KID
    hx, hy = head_pos(cfg)
    return z, (hx, hy + 120)

def smooth_cam(t):
    # blend from previous bar target to current over 0.35 s
    z1, f1 = cam_target(t)
    tb = t - ((t - T_INTRO) % BAR if t >= T_INTRO else t)
    z0, f0 = cam_target(tb - 0.01)
    k = ease((t - tb) / 0.35)
    return z0 + (z1 - z0) * k, (f0[0] + (f1[0] - f0[0]) * k, f0[1] + (f1[1] - f0[1]) * k)

def frame(t):
    img = ROOM.copy(); d = ImageDraw.Draw(img)
    ep, ek = env_at(t)
    vi = verse_index(t)
    bounce = abs(math.sin(math.pi * t / BEAT)) * 10
    blink_k = (t % 3.1) < 0.12; blink_p = ((t + 1.3) % 3.7) < 0.12
    kid = dict(arm=25, mouth=ek, blink=blink_k); papa = dict(arm=25, mouth=ep, blink=blink_p)
    kid_tilt = 0.0; jar_open = False; particles = None; kid_jump = 0.0; overlay = []
    lyric = None
    if t < T_INTRO:
        kid["arm"] = 122 + 22 * math.sin(t * 10); papa["arm"] = 122 + 22 * math.sin(t * 10 + 1)
        kid["mouth"] = papa["mouth"] = 0.0
    elif vi is not None:
        p, tv = vi; bar = int(tv // BAR); tb = tv - bar * BAR
        jar_open = True
        if bar < 8:
            lyric = LINES[bar]
        kid.update(arm=None, hide_sugar=True)
        if bar == 0:
            papa.update(arm=20, brows=1)
        elif bar == 1:
            kid.update(look=(0, -10))
        elif bar == 2:
            papa.update(arm_l=-100, brows=1)
            kid.update(puff=True, look=(-10, 0))
        elif bar == 3:
            kid.update(puff=tb > 0.9, look=(0, 0)); kid_tilt = 9 * math.sin(tb * 14) if tb > 0.9 else 0
        elif bar == 4:
            papa.update(arm_l=-100, eyes="half", brows=1)
            kid.update(puff=True, look=(14, -4))
        elif bar == 5:
            kid.update(look=(-16, 0), puff=tb > 0.9); kid_tilt = 9 * math.sin(tb * 14) if tb > 0.9 else 0
        elif bar == 6:
            papa.update(arm_l=-135 - 10 * math.sin(tb * 8), brows=1)
            kid.update(puff=True, eyes="half")
        elif bar >= 7:
            tl = tv - 7 * BAR
            kid.update(laugh=True, sugar_mouth=tl < 0.25, arm=135 + 15 * math.sin(tl * 9), hold_sugar=True, hide_sugar=False)
            kid_jump = abs(math.sin(tl * 6)) * 40
            if tl > 0.5:
                papa.update(laugh=True, arm=25)
            particles = tl
    else:
        te = t - T_INTRO - PASSES * T_VERSE
        kid["arm"] = 122 + 22 * math.sin(te * 10); papa["arm"] = 122 + 22 * math.sin(te * 10 + 1)
        kid["mouth"] = papa["mouth"] = 0.8 if te < 0.9 else 0.0
    sugar_jar(d, 1750, 540, jar_open)
    pl, ph = character("papa", **papa)
    place(img, pl, ph, PAPA, bounce=bounce * 0.6)
    kl, kh = character("kid", **kid)
    place(img, kl, kh, KID, mirror=True, bounce=bounce + kid_jump, tilt=kid_tilt)
    if particles is not None:
        tl = particles; hx, hy = head_pos(KID); my = hy + 110 * KID["s"]
        rnd = random.Random(int(t // T_VERSE))
        for j in range(16):
            ang = rnd.uniform(-2.6, -0.5); sp = rnd.uniform(400, 850)
            st = 0.25 + j * 0.03
            k = tl - st
            if 0 < k < 2.2:
                x = hx + math.cos(ang) * sp * k; y = my - kid_jump + math.sin(ang) * sp * k + 650 * k * k
                if y < H: sugar_cube(d, x, y, 46, k * 6 + j)
        for j in range(10):
            k = tl - 0.6
            if k > 0:
                a = j * 0.628 + k * 0.8
                hx2 = (KID["x"] + PAPA["x"]) / 2 + 420 * math.cos(a); hy2 = 420 + 200 * math.sin(a) - k * 30
                heart(d, hx2, hy2, 26 + 6 * math.sin(k * 6 + j), (255, 90, 130)) if j % 2 else star(d, hx2, hy2, 28, RAINBOW[j % 6])
    z, f = smooth_cam(t)
    img = camera(img, z, f); d = ImageDraw.Draw(img)
    # overlays (not zoomed)
    if t < T_INTRO:
        rainbow_text(d, W / 2 - 230, 95, "Barsy Barsy", 115, pop(t - 0.2, 0.8))
        big_text(d, (W / 2 + 480, 95), "Yes Papa!", 105, (255, 220, 60), pop(t - 1.2, 0.7))
    elif vi is not None:
        p, tv = vi; bar = int(tv // BAR); tb = tv - bar * BAR
        if p == 2 and bar == 0:
            big_text(d, (W / 2, 140), "Your turn! Sing along!", 100, (255, 220, 60), pop(tb, 0.6))
        if p == 1 and bar == 0:
            big_text(d, (W / 2, 140), "Sing with us!", 100, (255, 220, 60), pop(tb, 0.6))
        if lyric is not None:
            spk, text = lyric[0], lyric[1]
            col = (45, 110, 230) if spk == "papa" else (250, 140, 30)
            s = pop(tb, 0.35)
            bw = 1100
            d.rounded_rectangle([W / 2 - bw / 2, 935, W / 2 + bw / 2, 1055], radius=60, fill=(255, 255, 255), outline=OUTL, width=6)
            big_text(d, (W / 2, 995), text, 82, col, s)
            if p >= 1:  # karaoke progress
                prog = clamp(tb / 1.2)
                d.rounded_rectangle([W / 2 - 400, 1062, W / 2 - 400 + 800 * prog, 1074], radius=6, fill=col)
            # little speaker icon
            icon = "PAPA" if spk == "papa" else "BARSY"
            d.rounded_rectangle([W / 2 - bw / 2 + 25, 905, W / 2 - bw / 2 + 205, 955], radius=22, fill=col, outline=OUTL, width=4)
            d.text((W / 2 - bw / 2 + 115, 930), icon, font=font(32), fill=(255, 255, 255), anchor="mm")
    else:
        te = t - T_INTRO - PASSES * T_VERSE
        big_text(d, (W / 2 - 330, 95), "Bye-bye!", 115, (255, 220, 60), pop(te - 0.2, 0.7))
        sp = pop(te - 1.4, 0.6)
        if sp > 0.05:
            fnt = font(70 * sp); txt = "SUBSCRIBE"
            bb = d.textbbox((W / 2 + 420, 95), txt, font=fnt, anchor="mm")
            d.rounded_rectangle([bb[0] - 40, bb[1] - 25, bb[2] + 40, bb[3] + 25], radius=int(40 * sp), fill=(230, 30, 40), outline=(255, 255, 255), width=8)
            d.text((W / 2 + 420, 95), txt, font=fnt, fill=(255, 255, 255), anchor="mm")
        for k in range(8):
            a = te * 1.5 + k * 0.785
            star(d, W / 2 + 820 * math.cos(a), 300 + 160 * math.sin(a), 24, RAINBOW[k % 6])
    return img

def thumbnail(path):
    global ENV
    img = ROOM.copy(); d = ImageDraw.Draw(img)
    sugar_jar(d, 1750, 540, True)
    pl, ph = character("papa", arm_l=-100, brows=1, eyes="half")
    place(img, pl, ph, PAPA)
    kl, kh = character("kid", arm=135, laugh=True, sugar_mouth=True, hold_sugar=True)
    place(img, kl, kh, KID, mirror=True)
    for j, (x, y, a) in enumerate([(520, 420, 0.3), (760, 380, 1.0), (880, 470, 0.6), (430, 520, 1.3)]):
        sugar_cube(d, x, y, 60, a)
    d = ImageDraw.Draw(img)
    rainbow_text(d, W / 2, 140, "Barsy Barsy", 170)
    big_text(d, (W / 2, 330), "YES PAPA!", 150, (255, 220, 60))
    img.resize((1280, 720), Image.LANCZOS).save(path, quality=92)

def render_chunk(args):
    i0, i1, path, envp = args
    global ENV
    ENV = np.load(envp)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)
    for i in range(i0, i1):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    return path

if __name__ == "__main__":
    OUT = sys.argv[1]; mode = sys.argv[2] if len(sys.argv) > 2 else "full"
    wav = os.path.join(HERE, "song_audio.wav"); make_audio(wav)
    ENV = np.load(wav + ".env.npy")
    if mode == "preview":
        ts = [float(x) for x in sys.argv[3].split(",")]
        ims = [frame(t).resize((640, 360)) for t in ts]
        c = Image.new("RGB", (1280, 360 * ((len(ims) + 1) // 2)), "white")
        for i, im in enumerate(ims): c.paste(im, ((i % 2) * 640, (i // 2) * 360))
        c.save(os.path.join(HERE, "song_prev.jpg")); thumbnail(os.path.join(HERE, "song_thumb.jpg"))
        sys.exit()
    nf = int(TOTAL * FPS); nproc = 4; step = (nf + nproc - 1) // nproc
    tmp = os.path.join(HERE, "chunks"); os.makedirs(tmp, exist_ok=True)
    jobs = [(k * step, min(nf, (k + 1) * step), os.path.join(tmp, f"c{k}.mp4"), wav + ".env.npy") for k in range(nproc)]
    with Pool(nproc) as pool:
        parts = pool.map(render_chunk, jobs)
    lst = os.path.join(tmp, "list.txt")
    open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    mp4 = os.path.join(OUT, "barsy_yes_papa.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", wav, "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4], check=True)
    thumbnail(os.path.join(OUT, "thumbnail_yes_papa.jpg"))
    print("done", mp4, TOTAL)
