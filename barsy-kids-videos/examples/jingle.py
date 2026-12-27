"""Jingle Bells with Barsy — 2-minute sled ride (public-domain song, original visuals & arrangement)."""
import math, random, subprocess, wave, sys, os
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import song as S
import kids_colors_en as KC
import winter as WN

W, H, FPS = 1920, 1080, 30
HERE = S.HERE; OUTL = S.OUTL
BPM = 120; BEAT = 60 / BPM; BAR = 4 * BEAT
T_INTRO = 4 * BAR; T_VERSE = T_INTRO; T_CH1 = T_VERSE + 16 * BAR; T_BRIDGE = T_CH1 + 16 * BAR
T_CH2 = T_BRIDGE + 4 * BAR; T_OUTRO = T_CH2 + 16 * BAR; TOTAL = T_OUTRO + 5 * BAR

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(t): t = clamp(t); return t * t * (3 - 2 * t)

# ---------------- song data ----------------
NF = {"G4": 392.0, "A4": 440.0, "B4": 493.88, "C5": 523.25, "D5": 587.33, "E5": 659.25, "F5": 698.46, "G5": 783.99, "A5": 880.0}
VERSE = [  # (notes [(note, beats)], tokens)
    ([("G4", 1), ("E5", 1), ("D5", 1), ("C5", 1), ("G4", 3), ("G4", .5), ("G4", .5)], ["Dash", "~ing", "through", "the", "snow,", "in", "a"]),
    ([("G4", 1), ("E5", 1), ("D5", 1), ("C5", 1), ("A4", 4)], ["one", "horse", "o", "~pen", "sleigh,"]),
    ([("A4", 1), ("F5", 1), ("E5", 1), ("D5", 1), ("B4", 4)], ["O'er", "the", "fields", "we", "go,"]),
    ([("G5", 1), ("G5", 1), ("F5", 1), ("D5", 1), ("E5", 1), ("REST", 3)], ["laugh", "~ing", "all", "the", "way!"]),
    ([("G4", 1), ("E5", 1), ("D5", 1), ("C5", 1), ("G4", 4)], ["Bells", "on", "bob", "~tail", "ring,"]),
    ([("G4", 1), ("E5", 1), ("D5", 1), ("C5", 1), ("A4", 3), ("A4", 1)], ["mak", "~ing", "spir", "~its", "bright,", "what"]),
    ([("A4", 1), ("F5", 1), ("E5", 1), ("D5", 1), ("G5", 1), ("G5", 1), ("G5", 1), ("G5", 1)], ["fun", "it", "is", "to", "ride", "and", "sing", "a"]),
    ([("A5", 1), ("G5", 1), ("F5", 1), ("D5", 1), ("C5", 4)], ["sleigh", "~ing", "song", "to", "~night!"]),
]
CHORUS = [
    ([("E5", 1), ("E5", 1), ("E5", 2), ("E5", 1), ("E5", 1), ("E5", 2)], ["Jin", "~gle", "bells,", "jin", "~gle", "bells,"]),
    ([("E5", 1), ("G5", 1), ("C5", 1.5), ("D5", .5), ("E5", 4)], ["jin", "~gle", "all", "the", "way."]),
    ([("F5", 1), ("F5", 1), ("F5", 1.5), ("F5", .5), ("F5", 1), ("E5", 1), ("E5", 1), ("E5", .5), ("E5", .5)], ["Oh", "what", "fun", "it", "is", "to", "ride", "in", "a"]),
    ([("E5", 1), ("D5", 1), ("D5", 1), ("E5", 1), ("D5", 2), ("G5", 2)], ["one", "horse", "o", "~pen", "sleigh,", "HEY!"]),
    ([("E5", 1), ("E5", 1), ("E5", 2), ("E5", 1), ("E5", 1), ("E5", 2)], ["Jin", "~gle", "bells,", "jin", "~gle", "bells,"]),
    ([("E5", 1), ("G5", 1), ("C5", 1.5), ("D5", .5), ("E5", 4)], ["jin", "~gle", "all", "the", "way."]),
    ([("F5", 1), ("F5", 1), ("F5", 1.5), ("F5", .5), ("F5", 1), ("E5", 1), ("E5", 1), ("E5", .5), ("E5", .5)], ["Oh", "what", "fun", "it", "is", "to", "ride", "in", "a"]),
    ([("G5", 1), ("G5", 1), ("F5", 1), ("D5", 1), ("C5", 4)], ["one", "horse", "o", "~pen", "sleigh!"]),
]
VERSE_CH = ["C", "C", "C", "F", "F", "G", "G", "C", "C", "C", "C", "F", "F", "G", "G", "C"]
CHORUS_CH = ["C", "C", "C", "C", "F", "C", "G", "G", "C", "C", "C", "C", "F", "C", "G", "C"]
CH = {"C": [130.81, 164.81, 196.0], "F": [174.61, 220.0, 261.63], "G": [196.0, 246.94, 293.66]}

NOTES = []  # (time, freq, dur, section, line, idx)
def build_notes(t0, lines, sec):
    for li, (notes, toks) in enumerate(lines):
        b = 0.0; ni = 0
        for nt, dl in notes:
            if nt != "REST":
                NOTES.append((t0 + li * 2 * BAR + b * BEAT, NF[nt], dl * BEAT, sec, li, ni)); ni += 1
            b += dl
build_notes(T_VERSE, VERSE, "verse"); build_notes(T_CH1, CHORUS, "ch1"); build_notes(T_CH2, CHORUS, "ch2")

HA1 = T_VERSE + 3 * 2 * BAR + 1 * BAR + 0.55      # "laughing all the way!" -> Ha ha ha
HEY_TIMES = [T_CH1 + 3 * 2 * BAR + BAR + 2 * BEAT, T_CH2 + 3 * 2 * BAR + BAR + 2 * BEAT]
T_JUMP = T_BRIDGE + 0.9; T_CRASH = T_BRIDGE + 2.6; HA2 = T_BRIDGE + 4.2; T_YOURTURN = T_BRIDGE + 6.6
T_YAY = T_INTRO - 1.4

# ---------------- synthesized kid voice (formant additive synthesis) ----------------
SR = 44100
VOW = {"a": (1000, 1450, 3300), "e": (620, 2400, 3400), "i": (420, 2900, 3800), "o": (650, 1100, 3200), "u": (430, 1150, 3200), "l": (380, 1250, 3000)}
def kid_voice(path_vowels, f0_curve, dur, amp=0.3, seed=0):
    """path_vowels: list of (time_frac, vowel); f0_curve: list of (time_frac, hz)"""
    n = int(dur * SR); tt = np.arange(n) / SR; fr = tt / dur
    rnd = np.random.RandomState(seed)
    f0 = np.interp(fr, [p for p, _ in f0_curve], [h for _, h in f0_curve])
    f0 = f0 * (1 + 0.012 * np.sin(2 * np.pi * 5.8 * tt) + 0.004 * np.convolve(rnd.randn(n), np.ones(400) / 400, mode="same"))
    F = [np.interp(fr, [p for p, _ in path_vowels], [VOW[v][k] for _, v in path_vowels]) for k in range(3)]
    BW = [110, 160, 250]
    phase = 2 * np.pi * np.cumsum(f0) / SR
    out = np.zeros(n)
    for h in range(1, 16):
        fh = f0 * h
        g = sum(1.0 / (1 + ((fh - F[k]) / BW[k]) ** 2) * [1, 0.7, 0.3][k] for k in range(3))
        out += g * (h ** -0.9) * np.sin(h * phase) * (fh < 7000)
    env = np.minimum(1, tt / 0.03) * np.minimum(1, (dur - tt) / 0.08)
    return amp * out * env / (np.max(np.abs(out)) + 1e-9)

def word_yay(): return kid_voice([(0, "i"), (0.25, "e"), (0.75, "e"), (1, "i")], [(0, 480), (0.4, 640), (1, 520)], 0.55, 0.45, 1)
def word_wee(): return kid_voice([(0, "u"), (0.2, "i"), (1, "i")], [(0, 450), (0.6, 780), (1, 700)], 0.7, 0.45, 2)
def word_hey():
    v = kid_voice([(0, "e"), (0.7, "e"), (1, "i")], [(0, 560), (1, 500)], 0.35, 0.5, 3)
    h = np.random.RandomState(4).randn(int(0.06 * SR)) * 0.12 * np.linspace(1, 0.3, int(0.06 * SR))
    return np.concatenate([h, v])
def word_wow(): return kid_voice([(0, "u"), (0.3, "a"), (0.8, "o"), (1, "u")], [(0, 420), (0.5, 560), (1, 440)], 0.6, 0.4, 5)
def la(f, dur, seed):
    return kid_voice([(0, "l"), (0.12, "a"), (1, "a")], [(0, f * 0.97), (0.1, f), (1, f)], dur, 0.2, seed)

def load_clip(name, a=None, b=None):
    with wave.open(os.path.join(S.VOICE, name + ".wav")) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64) / 32768
    if a is not None: x = x[int(a * SR):int(b * SR)]
    return x

def make_audio(path):
    n = int(TOTAL * SR) + SR; out = np.zeros(n)
    env_kid = np.zeros(int(TOTAL * FPS) + 10)
    def add(st, sig, gain=1.0, mouth=False):
        i0 = int(st * SR); L = min(len(sig), n - i0)
        s = sig[:L] * gain; fd = min(L // 2, int(0.01 * SR))
        if fd > 0: s[:fd] *= np.linspace(0, 1, fd); s[-fd:] *= np.linspace(1, 0, fd)
        out[i0:i0 + L] += s
        if mouth:
            hop = SR // FPS
            for fi in range(L // hop):
                idx = int(st * FPS) + fi
                if idx < len(env_kid): env_kid[idx] = max(env_kid[idx], np.sqrt(np.mean(s[fi * hop:(fi + 1) * hop] ** 2)))
    def seg(st, dur):
        i0 = int(st * SR); L = max(0, min(int(dur * SR), n - i0)); return i0, L, np.arange(L) / SR
    def tone(st, f, dur, amp, kind):
        i0, L, tt = seg(st, dur)
        if L <= 0: return
        if kind == "toy": w = np.sin(2 * np.pi * f * tt) + 0.4 * np.sin(4 * np.pi * f * tt) + 0.12 * np.sin(6 * np.pi * f * tt); e = np.minimum(1, tt / 0.005) * np.exp(-tt * 2.6)
        elif kind == "glock": w = np.sin(2 * np.pi * f * tt) + 0.35 * np.sin(2 * np.pi * f * 2.76 * tt); e = np.exp(-tt * 3.5)
        elif kind == "pluck": w = np.sign(np.sin(2 * np.pi * f * tt)) * 0.25 + np.sin(2 * np.pi * f * tt); e = np.minimum(1, tt / 0.004) * np.exp(-tt * 9)
        else: w = np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt); e = np.minimum(1, tt / 0.01) * np.exp(-tt * 3.5)
        out[i0:i0 + L] += amp * w * e
    def sleigh(st, amp):
        i0, L, tt = seg(st, 0.14)
        nz = np.random.randn(L); nz = nz - np.convolve(nz, np.ones(3) / 3, mode="same")
        out[i0:i0 + L] += amp * (0.6 * nz + sum(np.sin(2 * np.pi * f * tt) for f in (5200, 6300, 7400)) / 3) * np.exp(-tt * 28)
    def kick(st, amp):
        i0, L, tt = seg(st, 0.25); out[i0:i0 + L] += amp * np.sin(2 * np.pi * np.cumsum(120 * np.exp(-tt * 24) + 45) / SR) * np.exp(-tt * 12)
    def snare(st, amp):
        i0, L, tt = seg(st, 0.15); out[i0:i0 + L] += amp * np.random.randn(L) * np.exp(-tt * 24)
    def chord_at(t):
        if T_VERSE <= t < T_CH1: return VERSE_CH[int((t - T_VERSE) // BAR)]
        if T_CH1 <= t < T_BRIDGE: return CHORUS_CH[int((t - T_CH1) // BAR)]
        if T_CH2 <= t < T_OUTRO: return CHORUS_CH[int((t - T_CH2) // BAR)]
        return ["C", "F", "G", "C"][int(t // BAR) % 4]
    nb = int(TOTAL / BEAT) + 1
    for b in range(nb):
        st = b * BEAT; ch = chord_at(st + 0.01)
        crash_quiet = T_CRASH <= st < T_CRASH + 1.6
        if crash_quiet: continue
        tone(st, CH[ch][0] / 2 if b % 2 == 0 else CH[ch][2] / 2, BEAT * 0.9, 0.3, "bass")
        if b % 2 == 1:
            for j, f in enumerate(CH[ch]): tone(st + j * 0.008, f * 2, BEAT * 0.45, 0.05, "pluck")
            snare(st, 0.12)
        else: kick(st, 0.4)
        sleigh(st, 0.11); sleigh(st + BEAT / 2, 0.07)
    # melody (toy piano + glock) and kid "la" choir
    for (st, f, dl, sec, li, ni) in NOTES:
        mel = 0.15 if sec != "ch2" else 0.19
        tone(st, f, dl + 0.3, mel, "toy"); tone(st, f * 2, dl, 0.03, "glock")
        choir = 0.55 if sec == "ch1" else (0.35 if sec == "verse" else 0.3)
        for v in range(2):
            add(st + 0.012 * v, la(f * (1.0 if v == 0 else 0.5 * 2.0 * 1.004), max(0.18, dl * 0.92), int(st * 100) + v), choir * (1 if v == 0 else 0.6))
    # intro melody (chorus first line on bells)
    b = 0.0
    for nt, dl in CHORUS[0][0] + CHORUS[1][0]:
        tone(0.0 + b * BEAT, NF[nt], dl * BEAT + 0.3, 0.13, "toy"); tone(b * BEAT, NF[nt] * 2, dl * BEAT, 0.04, "glock"); b += dl
    # voices
    ha = load_clip("kid", 3.47, 4.60); yt = load_clip("yourturn")
    add(T_YAY, word_yay(), 1.0, mouth=True)
    add(HA1, ha, 3.3, mouth=True)
    for th in HEY_TIMES:
        for v in range(3): add(th + 0.015 * v, word_hey() * [1, 0.7, 0.6][v], 1.0, mouth=(v == 0))
    add(T_JUMP + 0.1, word_wee(), 1.1, mouth=True)
    add(HA2, ha, 3.3, mouth=True)
    add(T_YOURTURN, yt, 3.0, mouth=True)
    add(T_OUTRO + 0.4, word_yay(), 1.0, mouth=True)
    add(T_OUTRO + 2.6, word_wow(), 0.9, mouth=True)
    # bridge FX: ramp whoosh, jump slide-whistle, crash poof
    i0, L, tt = seg(T_JUMP, 1.6); out[i0:i0 + L] += 0.15 * np.sin(2 * np.pi * np.cumsum(500 + 700 * np.sin(np.pi * tt / 1.6)) / SR)
    i0, L, tt = seg(T_CRASH, 0.5)
    out[i0:i0 + L] += 0.9 * np.convolve(np.random.randn(L), np.ones(25) / 25, mode="same") * 4 * np.exp(-tt * 7)
    out[i0:i0 + L] += 0.45 * np.sin(2 * np.pi * np.cumsum(260 * np.exp(-tt * 9) + 55) / SR) * np.exp(-tt * 8)
    for k, f in enumerate([523.25, 659.25, 783.99, 1046.5, 1318.5]): tone(T_OUTRO + 0.2 + k * 0.08, f, 1.8, 0.1, "glock")
    out = out[:int(TOTAL * SR)]
    t = np.arange(len(out)) / SR; out *= np.clip((TOTAL - t) / 2.0, 0, 1)
    out = out / np.max(np.abs(out)) * 0.9
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
    np.save(path + ".env.npy", np.clip(np.convolve(env_kid, [0.25, 0.5, 0.25], mode="same") / (np.percentile(env_kid[env_kid > 0], 85) + 1e-9), 0, 1))

ENV = None
def kid_env(t):
    i = int(t * FPS)
    return 0.0 if ENV is None or i >= len(ENV) else float(ENV[i])

# ---------------- world ----------------
SKY_DAY = Image.fromarray(((np.array([140, 190, 235]) * (1 - np.linspace(0, 1, H)[:, None, None]) + np.array([225, 238, 252]) * np.linspace(0, 1, H)[:, None, None]) * np.ones((1, W, 1))).astype(np.uint8))
def make_night():
    y = np.linspace(0, 1, H)[:, None, None]
    img = Image.fromarray(((np.array([15, 20, 60]) * (1 - y) + np.array([60, 55, 120]) * y) * np.ones((1, W, 1))).astype(np.uint8))
    d = ImageDraw.Draw(img); rnd = random.Random(11)
    for _ in range(160):
        x, yy, r = rnd.uniform(0, W), rnd.uniform(0, 600), rnd.uniform(1.5, 3.5)
        d.ellipse([x - r, yy - r, x + r, yy + r], fill=(255, 250, 220))
    au = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ad = ImageDraw.Draw(au)
    for k, col in enumerate([(80, 255, 170), (120, 220, 255), (190, 120, 255)]):
        pts = [(x, 160 + k * 70 + 60 * math.sin(x / 260 + k)) for x in range(0, W + 20, 20)]
        for w_ in range(10):
            ad.line([(x, y + w_ * 9) for x, y in pts], fill=col + (int(60 - w_ * 5),), width=10)
    au = au.filter(ImageFilter.GaussianBlur(14)); img.paste(au, (0, 0), au)
    return img
SKY_NIGHT = make_night()

def strip(fn, width=3840):
    L = Image.new("RGBA", (width, H), (0, 0, 0, 0)); fn(ImageDraw.Draw(L), width, L); return L
def far(d, w, L):
    rnd = random.Random(3); ph = [rnd.uniform(0, 6) for _ in range(3)]
    def hgt(x): return 260 * (0.55 * abs(math.sin(x * 2 * math.pi / w * 3 + ph[0])) + 0.3 * abs(math.sin(x * 2 * math.pi / w * 7 + ph[1])) + 0.15 * math.sin(x * 2 * math.pi / w * 17 + ph[2]))
    pts = [(0, H)] + [(x, 720 - hgt(x)) for x in range(0, w + 10, 10)] + [(w, H)]
    d.polygon(pts, fill=(140, 160, 200))
    cap = [(x, 720 - hgt(x)) for x in range(0, w + 10, 10)]
    for i in range(len(cap) - 1):
        (x0, y0), (x1, y1) = cap[i], cap[i + 1]
        if y0 < 600: d.polygon([(x0, y0), (x1, y1), (x1, min(720, y1 + 70)), (x0, min(720, y0 + 70))], fill=(245, 248, 255))
    d.rectangle([0, 700, w, H], fill=(215, 228, 245))
def mid(d, w, L):
    rnd = random.Random(5); x = 60
    while x < w - 300:
        r = rnd.random()
        if r < 0.35:
            WN.pine(d, x, 800, rnd.randint(200, 320)); x += 160
        elif r < 0.6:
            col = rnd.choice([(230, 120, 120), (140, 180, 235), (240, 200, 120), (180, 150, 230)])
            d.rectangle([x, 640, x + 230, 800], fill=col, outline=OUTL, width=5)
            d.polygon([(x - 30, 645), (x + 115, 540), (x + 260, 645)], fill=(250, 252, 255), outline=OUTL)
            d.rectangle([x + 140, 700, x + 195, 800], fill=(130, 85, 60), outline=OUTL, width=4)
            x += 330
        elif r < 0.75:
            for rr, dy in [(48, 0), (36, -70), (27, -125)]:
                d.ellipse([x - rr, 790 + dy - rr, x + rr, 790 + dy + rr], fill=(255, 255, 255), outline=OUTL, width=4)
            d.polygon([(x, 668), (x + 30, 673), (x, 678)], fill=(250, 140, 30))
            d.ellipse([x - 12, 655, x - 4, 663], fill=OUTL); d.ellipse([x + 4, 655, x + 12, 663], fill=OUTL)
            d.rectangle([x - 32, 735, x + 32, 748], fill=(60, 160, 90))
            x += 200
        else:
            x += 140
    d.rectangle([0, 790, w, H], fill=(240, 246, 255))
def lights(d, w, L):  # windows + string lights (kept bright at night)
    rnd = random.Random(5); x = 60
    while x < w - 300:
        r = rnd.random()
        if r < 0.35: rnd.randint(200, 320); x += 160
        elif r < 0.6:
            rnd.choice([0, 1, 2, 3])
            d.rectangle([x + 30, 680, x + 100, 740], fill=(255, 225, 120), outline=OUTL, width=4)
            for k in range(9): d.ellipse([x - 10 + k * 30 - 7, 640 + 6 * math.sin(k) - 7, x - 10 + k * 30 + 7, 640 + 6 * math.sin(k) + 7], fill=S.RAINBOW[k % 6])
            x += 330
        elif r < 0.75: x += 200
        else: x += 140
def near(d, w, L):
    rnd = random.Random(8)
    d.rectangle([0, 880, w, H], fill=(250, 252, 255))
    for x in range(0, w, 300):
        d.ellipse([x - 120, 860, x + 200, 930], fill=(255, 255, 255), outline=(215, 225, 240), width=3)
    for x in range(100, w, 480):
        d.rectangle([x, 820, x + 16, 900], fill=(140, 100, 70), outline=OUTL, width=3)
        d.ellipse([x - 6, 810, x + 22, 826], fill=(255, 255, 255))
    for _ in range(80):
        x, y = rnd.uniform(0, w), rnd.uniform(940, H)
        d.ellipse([x - 30, y - 5, x + 30, y + 5], fill=(228, 236, 250))
FAR, MID, LIGHTS, NEAR = strip(far), strip(mid), strip(lights), strip(near)

def paste_wrap(img, layer, off):
    w = layer.width; o = int(off) % w
    a = layer.crop((o, 0, min(w, o + W), H)); img.paste(a, (0, 0), a)
    if o + W > w:
        b = layer.crop((0, 0, o + W - w, H)); img.paste(b, (w - o, 0), b)

FLAKES = [(random.Random(i).uniform(0, W), random.Random(i + 9).uniform(0, H), random.Random(i + 3).uniform(0, 6.28), i % 3) for i in range(150)]
def snowfall(img, t, speed):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for (x0, y0, ph, lay) in FLAKES:
        r = [3, 5, 8][lay]; vy = [60, 100, 160][lay]; vx = -speed * [0.2, 0.45, 0.8][lay]
        y = (y0 + t * vy) % (H + 20) - 10; x = (x0 + t * vx + 25 * math.sin(t + ph)) % W
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 220))
    img.paste(ov, (0, 0), ov)

# ---------------- motion ----------------
def speed(t):
    if t < T_INTRO - 1.0: return 0.0
    if t < T_INTRO: return 380 * ease(t - (T_INTRO - 1.0))
    if T_VERSE + 12 * BAR <= t < T_CH1: return 600
    if T_CRASH <= t < T_CH2 - 0.5: return 0.0
    if T_CH2 - 0.5 <= t < T_CH2: return 380 * ease((t - (T_CH2 - 0.5)) / 0.5)
    if t >= T_OUTRO: return 380 * (1 - ease((t - T_OUTRO) / 3.0))
    return 380
NFR = int(TOTAL * FPS) + 2
OFF = np.cumsum([speed(i / FPS) / FPS for i in range(NFR)])

def night_k(t):
    if t < T_CH2 - 1: return 0.0
    if t < T_CH2 + 2: return ease((t - (T_CH2 - 1)) / 3)
    return 1.0

# ---------------- characters ----------------
def antlers(L):
    K = S.K; d = ImageDraw.Draw(L)
    for s in (-1, 1):
        bx = 350 + s * 110
        pts = [(bx, 200), (bx + s * 60, 110), (bx + s * 90, 40)]
        d.line([(x * K, y * K) for x, y in pts], fill=OUTL, width=30 * K); d.line([(x * K, y * K) for x, y in pts], fill=(160, 110, 70), width=20 * K)
        for (tx, ty, ex, ey) in [(bx + s * 40, 140, bx + s * 0, 80), (bx + s * 70, 80, bx + s * 130, 60)]:
            d.line([(tx * K, ty * K), (ex * K, ey * K)], fill=OUTL, width=26 * K); d.line([(tx * K, ty * K), (ex * K, ey * K)], fill=(160, 110, 70), width=16 * K)
    return L

def char_layer(kind, s, mirror=False, tilt=0.0, antler=False, snowy=False, **kw):
    L, _ = S.character(kind, **kw); L = WN.winterize(L, kind)
    if antler: L = antlers(L)
    if snowy:
        d = ImageDraw.Draw(L); K = S.K
        for (x, y, r) in [(300, 175, 70), (390, 165, 80), (350, 130, 70), (250, 200, 50), (450, 195, 55)]:
            d.ellipse([(x - r) * K, (y - r) * K, (x + r) * K, (y + r) * K], fill=(255, 255, 255), outline=(200, 215, 235), width=4 * K)
    sz = (max(2, int(S.LW * s)), max(2, int(S.LH * s))); L = L.resize(sz, Image.LANCZOS)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    if abs(tilt) > 0.1: L = L.rotate(tilt, resample=Image.BICUBIC, center=(sz[0] / 2, sz[1] * 0.97))
    return L

def paste_feet(img, L, x, y): img.paste(L, (int(x - L.width / 2), int(y - L.height)), L)

def sing_mouth(t):
    m = 0.0
    for (st, f, dl, sec, li, ni) in NOTES:
        if 0 <= t - st < 0.35 and sec != "ch2": m = max(m, 0.5 * math.exp(-(t - st) * 7))
    return m

def sled(d, sx, sy, t):
    d.line([(sx - 330, sy), (sx + 250, sy)], fill=OUTL, width=22); d.line([(sx - 330, sy), (sx + 250, sy)], fill=(150, 40, 40), width=12)
    d.arc([sx + 190, sy - 140, sx + 330, sy + 2], 270, 90, fill=OUTL, width=22); d.arc([sx + 190, sy - 140, sx + 330, sy + 2], 270, 90, fill=(150, 40, 40), width=12)
    for x in (-240, -60, 120): d.rectangle([sx + x, sy - 40, sx + x + 18, sy], fill=(150, 40, 40), outline=OUTL, width=3)
    d.rounded_rectangle([sx - 320, sy - 175, sx + 250, sy - 35], radius=40, fill=(215, 45, 55), outline=OUTL, width=6)
    d.rectangle([sx - 300, sy - 120, sx + 230, sy - 100], fill=(255, 210, 70))
    for k in range(5):
        bx = sx - 250 + k * 110; by = sy - 175 + 6 * math.sin(t * 20 + k)
        d.ellipse([bx - 18, by - 18, bx + 18, by + 18], fill=(255, 205, 50), outline=OUTL, width=4)
        d.line([(bx - 8, by + 6), (bx + 8, by + 6)], fill=OUTL, width=3)
    return (sx + 250, sy - 110)

def pose_for(t):
    """returns dict for kid & papa & flags"""
    kid = dict(arm=25 + 8 * math.sin(t * 6), mouth=max(sing_mouth(t), kid_env(t)))
    papa = dict(arm=25, arm_l=-75 + 6 * math.sin(t * 10), mouth=sing_mouth(t) * 0.8)
    party = False
    for th in HEY_TIMES:
        if 0 <= t - th < 0.9: party = True
    laugh = (0 <= t - HA1 < 1.3) or (0 <= t - HA2 < 1.6)
    if party:
        kid.update(arm=160, arm_l=-160, laugh=True); papa.update(arm=150, laugh=True)
    if laugh:
        kid.update(laugh=True, arm=-62, arm_l=62, left_front=True); papa.update(laugh=True)
    if t < T_INTRO:
        if t < T_INTRO - 1.8: kid.update(arm=122 + 15 * math.sin(t * 9))
        else: kid.update(arm=160, arm_l=-160, mouth=kid_env(t) + 0.2)
    if t >= T_OUTRO: kid.update(arm=150 + 12 * math.sin(t * 9), arm_l=-150, laugh=t > T_OUTRO + 2); papa.update(arm=150, laugh=True)
    if 0 <= t - T_YOURTURN < 1.6: kid.update(arm=100, mouth=kid_env(t))
    return kid, papa, party, laugh

# ---------------- karaoke ----------------
def karaoke(d, t):
    if T_VERSE <= t < T_CH1: sec, lines, t0 = "verse", VERSE, T_VERSE
    elif T_CH1 <= t < T_BRIDGE: sec, lines, t0 = "ch1", CHORUS, T_CH1
    elif T_CH2 <= t < T_OUTRO: sec, lines, t0 = "ch2", CHORUS, T_CH2
    else: return
    li = min(7, int((t - t0) // (2 * BAR)))
    toks = lines[li][1]
    starts = [e[0] for e in NOTES if e[3] == sec and e[4] == li]
    idx = sum(1 for s_ in starts if s_ <= t) - 1
    words = []
    for k, tk in enumerate(toks):
        if tk.startswith("~") and words: words[-1][0] += tk[1:]; words[-1][1].append(k)
        else: words.append([tk, [k]])
    f = S.font(68); widths = [d.textlength(w_[0] + " ", font=f) for w_ in words]
    tw = sum(widths); x = W / 2 - tw / 2
    col_hi = (232, 52, 52) if sec != "ch2" else (60, 185, 80)
    d.rounded_rectangle([x - 50, 965, x + tw + 30, 1065], radius=50, fill=(255, 255, 255), outline=OUTL, width=6)
    for (wt, ks), ww in zip(words, widths):
        d.text((x, 1015), wt, font=f, fill=col_hi if max(ks) <= idx else (70, 62, 90), anchor="lm")
        if idx in ks: S.star(d, x + d.textlength(wt, font=f) / 2, 945 - 16 * abs(math.sin((t - starts[idx]) * 6)), 18, (255, 200, 40))
        x += ww
    if sec == "ch2":
        d.rounded_rectangle([W / 2 - 190, 895, W / 2 + 190, 945], radius=25, fill=(60, 185, 80), outline=OUTL, width=4)
        d.text((W / 2, 920), "SING ALONG!", font=S.font(36), fill=(255, 255, 255), anchor="mm")

def bubble(d, x, y, text, col, s):
    if s <= 0.03: return
    f = S.font(84 * s); bb = d.textbbox((x, y), text, font=f, anchor="mm")
    rx = (bb[2] - bb[0]) / 2 + 46 * s; ry = (bb[3] - bb[1]) / 2 + 38 * s
    pts = [(x + rx * (1 if i % 2 == 0 else 1.14) * math.cos(i * math.pi / 12), y + ry * (1 if i % 2 == 0 else 1.14) * math.sin(i * math.pi / 12)) for i in range(24)]
    d.polygon(pts, fill=(255, 255, 255)); d.line(pts + pts[:1], fill=OUTL, width=6)
    d.text((x, y), text, font=f, fill=col, anchor="mm")

# ---------------- frame ----------------
SX, SY = 760, 905
def frame(t):
    fi = min(int(t * FPS), NFR - 1); off = OFF[fi]; nk = night_k(t)
    img = SKY_DAY.copy() if nk <= 0 else Image.blend(SKY_DAY, SKY_NIGHT, nk)
    paste_wrap(img, FAR, off * 0.15); paste_wrap(img, MID, off * 0.5)
    if nk > 0:
        img = Image.blend(img, Image.new("RGB", (W, H), (25, 25, 70)), 0.45 * nk)
        if nk > 0.3: paste_wrap(img, LIGHTS, off * 0.5)
    paste_wrap(img, NEAR, off)
    if nk > 0: img = Image.blend(img, Image.new("RGB", (W, H), (40, 40, 100)), 0.2 * nk)
    # outro house with tree
    if t >= T_OUTRO - 1:
        k = ease((t - (T_OUTRO - 1)) / 4.0); hx = W + 500 - 700 * k
        d = ImageDraw.Draw(img)
        d.rectangle([hx - 260, 520, hx + 260, 880], fill=(200, 90, 80), outline=OUTL, width=6)
        d.polygon([(hx - 310, 530), (hx, 330), (hx + 310, 530)], fill=(250, 252, 255), outline=OUTL)
        for wx in (-170, 90):
            d.rectangle([hx + wx, 600, hx + wx + 90, 690], fill=(255, 225, 120), outline=OUTL, width=5)
        d.rectangle([hx - 50, 740, hx + 40, 880], fill=(120, 80, 60), outline=OUTL, width=5)
        for k2 in range(14): d.ellipse([hx - 290 + k2 * 44 - 9, 525 - 9, hx - 290 + k2 * 44 + 9, 525 + 9], fill=S.RAINBOW[k2 % 6] if math.sin(t * 5 + k2) > -0.3 else (90, 90, 110))
        WN.pine(d, hx - 420, 890, 330)
        for k2 in range(12):
            lx = hx - 420 + (k2 % 4 - 1.5) * 50 * (1 - (k2 // 4) * 0.3); ly = 890 - 110 - (k2 // 4) * 70
            d.ellipse([lx - 9, ly - 9, lx + 9, ly + 9], fill=S.RAINBOW[k2 % 6] if math.sin(t * 6 + k2) > -0.2 else (90, 90, 110), outline=OUTL, width=2)
        S.star(d, hx - 420, 890 - 340, 30, (255, 215, 60))
    kid, papa, party, laugh = pose_for(t)
    # group layer (sled + riders + papa) so we can jump/rotate it together
    G = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(G)
    bob = 6 * math.sin(t * 14) if speed(t) > 0 else 0
    sy = SY + bob
    snowy = T_CRASH + 0.6 <= t < T_CH2 - 0.4
    # riders (behind sled body)
    WN.star_char(gd, SX - 230, sy - 250 + 8 * math.sin(t * 5), 78, (t * 5) if party else 0.15 * math.sin(t * 4))
    fl = WN.frog_img(0.85, (t * 300) if party else 0)
    G.paste(fl, (int(SX - 50 - fl.width / 2), int(sy - 245 - fl.height / 2 - (20 * abs(math.sin(t * 6)) if laugh or party else 0))), fl)
    kl = char_layer("kid", 0.72, mirror=True, snowy=snowy, **kid)
    G.paste(kl, (int(SX + 120 - kl.width / 2), int(sy - 30 - kl.height - (25 if party else 0))), kl)
    tip = sled(gd, SX, sy, t)
    # papa pulling with antlers
    ps = 0.68; px = SX + 640; pfeet = sy + 8 - abs(math.sin(t * 7)) * (14 if speed(t) > 0 else 0)
    pl = char_layer("papa", ps, antler=True, snowy=snowy, **papa)
    G.paste(pl, (int(px - pl.width / 2), int(pfeet - pl.height)), pl)
    a = math.radians(papa.get("arm_l", -28))
    hx = px - S.LW * ps / 2 + (245 + 130 * math.sin(a)) * ps; hy = pfeet - S.LH * ps + (625 + 130 * math.cos(a)) * ps
    gd.line([tip, (hx, hy)], fill=(120, 80, 50), width=8)
    # jump / crash transforms
    gx, gy, rot = 0, 0, 0.0
    if T_JUMP <= t < T_CRASH:
        k = (t - T_JUMP) / (T_CRASH - T_JUMP); gy = -420 * math.sin(math.pi * k); rot = 14 * math.sin(math.pi * k * 0.8); gx = 120 * k
    if abs(rot) > 0.1: G = G.rotate(rot, resample=Image.BICUBIC, center=(SX + 300, SY))
    d = ImageDraw.Draw(img)
    # ramp in bridge
    if T_BRIDGE - 1 <= t < T_JUMP + 0.6:
        rx = SX + 900 - (t - (T_BRIDGE - 1)) * 380 * 1.0
        d.polygon([(rx - 220, 905), (rx + 160, 905), (rx + 160, 760)], fill=(255, 255, 255), outline=(200, 215, 235))
    if T_CRASH <= t < T_CH2 - 0.4:
        # big snowdrift covering the group
        kk = clamp((t - T_CRASH) / 0.25)
        img.paste(G, (int(gx + 120), int(gy + 140 * kk)), G)
        d = ImageDraw.Draw(img)
        d.ellipse([SX - 520, 700 + 60 * (1 - kk), SX + 1150, 1150], fill=(255, 255, 255), outline=(205, 218, 238), width=6)
        if t - T_CRASH < 0.6:
            q = (t - T_CRASH) / 0.6; rnd = random.Random(2)
            for j in range(40):
                ang = rnd.uniform(-math.pi, 0); sp = rnd.uniform(300, 900)
                x = SX + 300 + math.cos(ang) * sp * q; y = 800 + math.sin(ang) * sp * q + 600 * q * q; r = rnd.uniform(14, 34) * (1 - q * 0.6)
                d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255), outline=(205, 218, 238), width=3)
            bubble(d, W / 2, 300, "POOF!", (45, 110, 230), S.pop(t - T_CRASH, 0.25))
    else:
        img.paste(G, (int(gx), int(gy)), G)
        d = ImageDraw.Draw(img)
    # speed lines
    if speed(t) > 450 or (T_JUMP <= t < T_CRASH):
        for j in range(8):
            y = 560 + j * 45; x = (j * 233 - t * 1400) % (W + 400) - 200
            d.line([(x, y), (x + 160, y)], fill=(255, 255, 255), width=5)
    snowfall(img, t, speed(t))
    d = ImageDraw.Draw(img)
    # bubbles / texts
    for th in HEY_TIMES:
        if 0 <= t - th < 0.9: bubble(d, W / 2 + 300, 260, "HEY!", (232, 52, 52), S.pop(t - th, 0.25) * 1.3)
    if 0 <= t - HA1 < 1.4: bubble(d, SX + 450, 330, "HA HA HA!", (250, 140, 30), S.pop(t - HA1, 0.3))
    if 0 <= t - HA2 < 1.8: bubble(d, W / 2, 330, "HA HA HA!", (250, 140, 30), S.pop(t - HA2, 0.3))
    if T_JUMP <= t < T_CRASH: bubble(d, W / 2 + 200, 200, "WEE!", (45, 110, 230), S.pop(t - T_JUMP, 0.3) * 1.2)
    if 0 <= t - T_YOURTURN < 1.8: S.big_text(d, (W / 2, 250), "YOUR TURN!", 130, (60, 185, 80), S.pop(t - T_YOURTURN, 0.3))
    if t < T_INTRO:
        if t < T_INTRO - 2.6:
            S.rainbow_text(d, W / 2, 120, "Jingle Bells", 140, S.pop(t - 0.2, 0.7))
            S.big_text(d, (W / 2, 235), "with Barsy!", 76, (255, 255, 255), S.pop(t - 0.9, 0.6))
        else:
            S.big_text(d, (W / 2, 150), "Ready... GO!" if t > T_INTRO - 1.6 else "Ready...", 130, (255, 220, 60), S.pop(t - (T_INTRO - 2.6) if t <= T_INTRO - 1.6 else t - (T_INTRO - 1.6), 0.3))
    if 0 <= t - T_CH1 < 2.0: S.big_text(d, (W / 2, 180), "Jingle Bells!", 120, (232, 52, 52), S.pop(t - T_CH1, 0.4) * (1 - ease((t - T_CH1 - 1.6) / 0.4)))
    if t >= T_OUTRO:
        te = t - T_OUTRO
        S.rainbow_text(d, W / 2 - 150, 200, "Happy Holidays!", 120, S.pop(te - 1.0, 0.6))
        sp = S.pop(te - 3.0, 0.5)
        if sp > 0.05:
            fnt = S.font(64 * sp); txt = "SUBSCRIBE"
            bb = d.textbbox((W / 2 - 150, 340), txt, font=fnt, anchor="mm")
            d.rounded_rectangle([bb[0] - 40, bb[1] - 25, bb[2] + 40, bb[3] + 25], radius=int(36 * sp), fill=(230, 30, 40), outline=(255, 255, 255), width=8)
            d.text((W / 2 - 150, 340), txt, font=fnt, fill=(255, 255, 255), anchor="mm")
    karaoke(d, t)
    return img

def thumbnail(path):
    img = frame(HEY_TIMES[0] + 0.15)
    d = ImageDraw.Draw(img)
    S.rainbow_text(d, W / 2, 150, "JINGLE BELLS!", 170)
    img.resize((1280, 720), Image.LANCZOS).save(path, quality=92)

def render_chunk(args):
    i0, i1, path, envp = args
    global ENV; ENV = np.load(envp)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)
    for i in range(i0, i1): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait(); return path

if __name__ == "__main__":
    OUT = sys.argv[1]; mode = sys.argv[2]
    wav = os.path.join(HERE, "jingle_audio.wav")
    if mode in ("full", "audio") or not os.path.exists(wav + ".env.npy"): make_audio(wav)
    ENV = np.load(wav + ".env.npy")
    if mode == "audio": sys.exit()
    if mode == "preview":
        ts = [float(x) for x in sys.argv[3].split(",")]
        ims = [frame(t).resize((640, 360)) for t in ts]
        c = Image.new("RGB", (1280, 360 * ((len(ims) + 1) // 2)), "white")
        for i, im in enumerate(ims): c.paste(im, ((i % 2) * 640, (i // 2) * 360))
        c.save(os.path.join(HERE, "jingle_prev.jpg")); sys.exit()
    nf = int(TOTAL * FPS); nproc = 4; step = (nf + nproc - 1) // nproc
    tmp = os.path.join(HERE, "chunks_j"); os.makedirs(tmp, exist_ok=True)
    jobs = [(k * step, min(nf, (k + 1) * step), os.path.join(tmp, f"c{k}.mp4"), wav + ".env.npy") for k in range(nproc)]
    with Pool(nproc) as pool: parts = pool.map(render_chunk, jobs)
    lst = os.path.join(tmp, "list.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    mp4 = os.path.join(OUT, "jingle_bells_barsy.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", wav, "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4], check=True)
    thumbnail(os.path.join(OUT, "thumbnail_jingle.jpg"))
    print("done", mp4, TOTAL)
