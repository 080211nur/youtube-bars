"""Twinkle Twinkle Little Star — lullaby with Barsy (public-domain song, original visuals & arrangement)."""
import math, random, subprocess, wave, sys, os
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import song as S

W, H, FPS = 1920, 1080, 30
HERE = S.HERE
OUTL = S.OUTL

BPM = 76; BEAT = 60 / BPM; LINE = 8 * BEAT
INTRO = 8 * BEAT; OUTRO = 10 * BEAT
VERSES = [
    ["Twin|kle, |twin|kle, |lit|tle |star,", "How |I |won|der |what |you |are!", "Up |a|bove |the |world |so |high,",
     "Like |a |dia|mond |in |the |sky.", "Twin|kle, |twin|kle, |lit|tle |star,", "How |I |won|der |what |you |are!"],
    ["When |the |bla|zing |sun |is |gone,", "When |he |no|thing |shines |up|on,", "Then |you |show |your |lit|tle |light,",
     "Twin|kle, |twin|kle, |all |the |night.", "Twin|kle, |twin|kle, |lit|tle |star,", "How |I |won|der |what |you |are!"],
    ["Twin|kle, |twin|kle, |lit|tle |star,", "How |I |won|der |what |you |are!", "Up |a|bove |the |world |so |high,",
     "Like |a |dia|mond |in |the |sky.", "Twin|kle, |twin|kle, |lit|tle |star,", "How |I |won|der |what |you |are!"],
]
T_VERSE = 6 * LINE
TOTAL = INTRO + 3 * T_VERSE + OUTRO
DURS = [1, 1, 1, 1, 1, 1, 2]
N = {"C4": 261.63, "D4": 293.66, "E4": 329.63, "F4": 349.23, "G4": 392.0, "A4": 440.0, "C5": 523.25, "D5": 587.33, "E5": 659.25, "F5": 698.46, "G5": 783.99, "A5": 880.0}
LINE_TYPES = {"A": ["C5", "C5", "G5", "G5", "A5", "A5", "G5"], "B": ["F5", "F5", "E5", "E5", "D5", "D5", "C5"], "C": ["G5", "G5", "F5", "F5", "E5", "E5", "D5"]}
ORDER = ["A", "B", "C", "C", "A", "B"]
CH = {"C": [130.81, 164.81, 196.0], "F": [174.61, 220.0, 261.63], "G": [196.0, 246.94, 293.66]}
LINE_CH = {"A": ["C", "C", "F", "C"], "B": ["F", "C", "G", "C"], "C": ["C", "F", "C", "G"]}

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(t): t = clamp(t); return t * t * (3 - 2 * t)

def locate(t):
    """-> (verse, line, beat_in_line) or None"""
    tv = t - INTRO
    if tv < 0 or tv >= 3 * T_VERSE: return None
    v = int(tv // T_VERSE); tl = tv - v * T_VERSE
    li = int(tl // LINE)
    return v, li, (tl - li * LINE) / BEAT

# ---------------- audio ----------------
SR = 44100
def make_audio(path):
    n = int(TOTAL * SR) + SR; out = np.zeros(n)
    def add(st, f, dur, amp, kind):
        i0 = int(st * SR); L = min(int(dur * SR), n - i0)
        if L <= 0: return
        tt = np.arange(L) / SR
        if kind == "box":
            w = np.sin(2 * np.pi * f * tt) + 0.4 * np.sin(2 * np.pi * f * 2 * tt) * np.exp(-tt * 4) + 0.25 * np.sin(2 * np.pi * f * 3.01 * tt) * np.exp(-tt * 7)
            e = np.minimum(1, tt / 0.004) * np.exp(-tt * 1.6)
        elif kind == "harp":
            w = np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt)
            e = np.minimum(1, tt / 0.006) * np.exp(-tt * 3)
        elif kind == "pad":
            w = sum(np.sin(2 * np.pi * f * dt * tt) for dt in (0.997, 1.0, 1.003)) / 3
            e = np.minimum(1, tt / 0.6) * np.minimum(1, (dur - tt) / 0.6)
        else:  # bass
            w = np.sin(2 * np.pi * f * tt); e = np.minimum(1, tt / 0.02) * np.exp(-tt * 1.2)
        out[i0:i0 + L] += amp * w * e
    def bar_backing(t0, chords, soft=False):
        for k, ch in enumerate(chords):
            st = t0 + k * 2 * BEAT
            for f in CH[ch]: add(st, f * 2, 2 * BEAT + 0.4, 0.05, "pad")
            add(st, CH[ch][0] / 2, 2 * BEAT, 0.22, "bass")
            if not soft:
                arp = [CH[ch][0] * 2, CH[ch][1] * 2, CH[ch][2] * 2, CH[ch][1] * 2]
                for j, f in enumerate(arp):
                    add(st + j * BEAT / 2, f, 1.2, 0.05, "harp")
    # intro: music-box plays first line
    bar_backing(0, ["C", "C", "F", "C"], soft=True)
    b = 0
    for nt, d in zip(LINE_TYPES["A"], DURS):
        add(b * BEAT, N[nt], d * BEAT + 1.0, 0.16, "box"); b += d
    for v in range(3):
        for li, lt in enumerate(ORDER):
            t0 = INTRO + v * T_VERSE + li * LINE
            bar_backing(t0, LINE_CH[lt], soft=(v == 2))
            b = 0
            for nt, d in zip(LINE_TYPES[lt], DURS):
                amp = 0.22 if v < 2 else 0.15
                add(t0 + b * BEAT, N[nt], d * BEAT + 1.2, amp, "box")
                if v == 1: add(t0 + b * BEAT, N[nt] / 2, d * BEAT, 0.06, "harp")
                b += d
    # sparkles: shooting star in verse 2 line 4
    st = INTRO + T_VERSE + 3 * LINE + 2 * BEAT
    for k in range(8): add(st + k * 0.06, 1568 * (1 + k * 0.12), 0.8, 0.05, "box")
    t_out = INTRO + 3 * T_VERSE
    bar_backing(t_out, ["C", "F", "C", "C"], soft=True)
    b = 0
    for nt, d in zip(LINE_TYPES["B"], DURS):
        add(t_out + b * BEAT, N[nt], d * BEAT + 1.5, 0.13, "box"); b += d
    add(t_out + 8 * BEAT, N["C5"], 3.0, 0.1, "box"); add(t_out + 8 * BEAT, N["E5"], 3.0, 0.07, "box"); add(t_out + 8 * BEAT, N["G5"], 3.0, 0.07, "box")
    out = out[:int(TOTAL * SR)]
    t = np.arange(len(out)) / SR
    out *= np.clip((TOTAL - t) / 2.5, 0, 1) * np.clip(t / 0.5, 0, 1)
    # gentle reverb (multi-tap)
    rev = np.zeros_like(out)
    for dl, g in [(0.031, 0.35), (0.047, 0.3), (0.071, 0.25), (0.11, 0.2), (0.16, 0.14), (0.23, 0.1)]:
        k = int(dl * SR); rev[k:] += out[:-k] * g
    out = out + rev
    out = out / np.max(np.abs(out)) * 0.85
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())

# ---------------- backgrounds ----------------
def grad(top, bot):
    y = np.linspace(0, 1, H)[:, None, None]
    arr = (np.array(top) * (1 - y) + np.array(bot) * y) * np.ones((1, W, 1))
    return Image.fromarray(arr.astype(np.uint8))
SKY_NIGHT = grad((18, 22, 68), (82, 62, 140))
SKY_SUNSET = grad((255, 140, 95), (255, 214, 150))

def make_fg(night=True):
    fg = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(fg)
    def hill(yb, amp, fr, ph, col):
        pts = [(0, H)] + [(x, yb - amp * math.sin(x / fr + ph)) for x in range(0, W + 20, 20)] + [(W, H)]
        d.polygon(pts, fill=col)
    hill(800, 45, 300, 0.5, (40, 70, 110) if night else (120, 120, 90))
    # house with lit window
    hx, hy = 1560, 830
    d.rectangle([hx - 120, hy - 150, hx + 120, hy], fill=(230, 200, 170) if not night else (120, 100, 130), outline=OUTL, width=5)
    d.polygon([(hx - 150, hy - 145), (hx, hy - 270), (hx + 150, hy - 145)], fill=(190, 70, 80) if not night else (110, 50, 80), outline=OUTL)
    d.rectangle([hx - 75, hy - 120, hx - 15, hy - 60], fill=(255, 220, 110), outline=OUTL, width=4)
    d.rectangle([hx + 15, hy - 120, hx + 75, hy - 60], fill=(255, 220, 110), outline=OUTL, width=4)
    d.rectangle([hx - 20, hy - 70, hx + 20, hy], fill=(150, 90, 60) if not night else (90, 60, 60), outline=OUTL, width=4)
    for tx, r in [(1280, 70), (1830, 85), (220, 80)]:
        ty = 820
        d.rectangle([tx - 12, ty - 40, tx + 12, ty + 40], fill=(70, 50, 60))
        d.ellipse([tx - r, ty - 2.4 * r, tx + r, ty - 0.4 * r], fill=(30, 90, 90) if night else (70, 140, 80), outline=OUTL, width=4)
    hill(900, 35, 260, 2.2, (35, 95, 95) if night else (95, 160, 90))
    d.rectangle([0, 960, W, H], fill=(35, 95, 95) if night else (95, 160, 90))
    rnd = random.Random(4)
    for _ in range(40):
        x, y = rnd.randint(0, W), rnd.randint(900, H)
        d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(255, 240, 160) if rnd.random() < 0.3 else (200, 200, 255))
    return fg
FG_NIGHT = make_fg(True); FG_DAY = make_fg(False)

rnd = random.Random(9)
STARS = [(rnd.uniform(0, W), rnd.uniform(0, 700), rnd.uniform(3, 9), rnd.uniform(0, 6.28), rnd.uniform(1.5, 4), rnd.uniform(0, 1)) for _ in range(130)]

def tiny_star(d, x, y, r, a):
    c = (255, 250, 200, int(255 * a))
    d.polygon([(x, y - r * 2), (x + r * 0.45, y - r * 0.45), (x + r * 2, y), (x + r * 0.45, y + r * 0.45), (x, y + r * 2),
               (x - r * 0.45, y + r * 0.45), (x - r * 2, y), (x - r * 0.45, y - r * 0.45)], fill=c)

def moon(img, x, y, r):
    m = Image.new("L", (int(2 * r), int(2 * r)), 0); md = ImageDraw.Draw(m)
    md.ellipse([0, 0, 2 * r, 2 * r], fill=255); md.ellipse([0.45 * r, -0.15 * r, 2.4 * r, 1.8 * r], fill=0)
    glow = Image.new("RGBA", (int(4 * r), int(4 * r)), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([r * 0.6, r * 0.6, r * 3.4, r * 3.4], fill=(255, 240, 180, 50))
    glow = glow.filter(ImageFilter.GaussianBlur(r * 0.3))
    img.paste(glow, (int(x - 2 * r), int(y - 2 * r)), glow)
    img.paste((255, 232, 140), (int(x - r), int(y - r)), m)
    d = ImageDraw.Draw(img)
    d.ellipse([x - 0.55 * r, y - 0.1 * r, x - 0.4 * r, y + 0.05 * r], fill=OUTL)
    d.arc([x - 0.75 * r, y + 0.05 * r, x - 0.35 * r, y + 0.45 * r], 30, 150, fill=OUTL, width=4)

def star_char(img, x, y, r, t, mood="smile", diamond=0.0, glow=0.0):
    if glow > 0.01:
        g = Image.new("RGBA", (int(6 * r), int(6 * r)), (0, 0, 0, 0))
        ImageDraw.Draw(g).ellipse([r, r, 5 * r, 5 * r], fill=(255, 245, 170, int(120 * glow)))
        g = g.filter(ImageFilter.GaussianBlur(r * 0.5)); img.paste(g, (int(x - 3 * r), int(y - 3 * r)), g)
    d = ImageDraw.Draw(img)
    rot = math.sin(t * 2) * 0.12
    if diamond < 0.5:
        k = 1 - diamond * 2
        pts = [(x + (r if i % 2 == 0 else r * 0.5) * math.cos(-math.pi / 2 + rot + i * math.pi / 5),
                y + (r if i % 2 == 0 else r * 0.5) * math.sin(-math.pi / 2 + rot + i * math.pi / 5)) for i in range(10)]
        d.polygon(pts, fill=(255, 215, 60), outline=OUTL)
        d.line(pts + pts[:1], fill=OUTL, width=6, joint="curve")
    else:
        rr = r * 1.05
        top = [(x - rr * 0.8, y - rr * 0.35), (x - rr * 0.45, y - rr * 0.75), (x + rr * 0.45, y - rr * 0.75), (x + rr * 0.8, y - rr * 0.35)]
        pts = top + [(x, y + rr)]
        d.polygon(pts, fill=(150, 225, 255), outline=OUTL)
        d.line(pts + pts[:1], fill=OUTL, width=6)
        d.line([top[0], top[3]], fill=OUTL, width=4)
        for a, b in [((x - rr * 0.45, y - rr * 0.75), (x - rr * 0.25, y - rr * 0.35)), ((x + rr * 0.45, y - rr * 0.75), (x + rr * 0.25, y - rr * 0.35)),
                     ((x - rr * 0.25, y - rr * 0.35), (x, y + rr)), ((x + rr * 0.25, y - rr * 0.35), (x, y + rr))]:
            d.line([a, b], fill=(90, 170, 220), width=4)
        for k in range(4):
            a = t * 3 + k * 1.57
            tiny_star(d, x + rr * 1.2 * math.cos(a), y + rr * 1.0 * math.sin(a), 8, 1)
    # face
    ex = r * 0.22
    if mood == "sleep":
        for s in (-1, 1): d.arc([x + s * ex - 14, y - 12, x + s * ex + 14, y + 10], 20, 160, fill=OUTL, width=5)
    else:
        for s in (-1, 1):
            d.ellipse([x + s * ex - 10, y - 18, x + s * ex + 10, y + 8], fill=OUTL)
            d.ellipse([x + s * ex - 3, y - 14, x + s * ex + 4, y - 7], fill=(255, 255, 255))
    d.arc([x - 22, y - 2, x + 22, y + 30], 20, 160, fill=OUTL, width=5)
    for s in (-1, 1): d.ellipse([x + s * r * 0.4 - 14, y + 6, x + s * r * 0.4 + 14, y + 22], fill=(255, 150, 150))

def nightcap(L, mirror_hint=False):
    K = S.K; d = ImageDraw.Draw(L)
    pts = [(225, 230), (300, 150), (420, 125), (520, 160), (600, 260), (565, 280), (480, 215), (470, 235)]
    d.polygon([(x * K, y * K) for x, y in pts], fill=(90, 120, 220), outline=OUTL, width=5 * K)
    for k in range(4):
        x = 300 + k * 55
        d.ellipse([(x - 10) * K, (175 + k * 3) * K, (x + 10) * K, (195 + k * 3) * K], fill=(255, 230, 120))
    d.rounded_rectangle([210 * K, 205 * K, 490 * K, 250 * K], radius=20 * K, fill=(255, 255, 255), outline=OUTL, width=4 * K)
    d.ellipse([570 * K, 255 * K, 630 * K, 315 * K], fill=(255, 255, 255), outline=OUTL, width=4 * K)
    return L

# ---------------- karaoke ----------------
def karaoke(d, text, beat_pos, active=True):
    syl = text.split("|")
    f = S.font(80)
    widths = [d.textlength(s, font=f) for s in syl]
    x = W / 2 - sum(widths) / 2; y = 990
    d.rounded_rectangle([W / 2 - sum(widths) / 2 - 60, 920, W / 2 + sum(widths) / 2 + 60, 1060], radius=60, fill=(30, 30, 70), outline=(255, 230, 120), width=5)
    cum = np.cumsum([0] + DURS)
    idx = int(np.searchsorted(cum, beat_pos, side="right") - 1)
    for i, (s, w) in enumerate(zip(syl, widths)):
        col = (255, 220, 60) if (active and i <= idx) else (255, 255, 255)
        d.text((x, y), s, font=f, fill=col, stroke_width=6, stroke_fill=OUTL, anchor="lm")
        if active and i == idx and idx < 7:
            frac = (beat_pos - cum[idx]) / DURS[idx]
            bx = x + d.textlength(s.strip(), font=f) / 2; by = 895 - 40 * math.sin(math.pi * frac)
            S.star(d, bx, by, 20, (255, 220, 60))
        x += w

# ---------------- frame ----------------
KID = dict(x=520, y=1000, s=0.9)

def frame(t):
    loc = locate(t)
    # sky state
    sunset = 0.0
    if loc and loc[0] == 1 and loc[1] <= 1:
        tl = loc[1] * LINE + loc[2] * BEAT
        sunset = 1 - ease(tl / (1.6 * LINE))
    img = Image.blend(SKY_NIGHT, SKY_SUNSET, sunset) if sunset > 0.01 else SKY_NIGHT.copy()
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    star_vis = 1 - sunset
    if loc and loc[0] == 1 and loc[1] in (1,):
        star_vis = ease((loc[2] * BEAT) / LINE * 1.5)
    for (x, y, r, ph, sp, appear) in STARS:
        a = (0.55 + 0.45 * math.sin(t * sp + ph)) * star_vis
        if loc and loc[0] == 1 and loc[1] == 1 and appear > star_vis: a = 0
        if a > 0.05: tiny_star(od, x, y, r * (0.7 + 0.3 * math.sin(t * sp + ph)), a)
    img.paste(ov, (0, 0), ov)
    if sunset > 0.01:
        sy = 640 + (1 - sunset) * 400
        d = ImageDraw.Draw(img); d.ellipse([1300 - 110, sy - 110, 1300 + 110, sy + 110], fill=(255, 190, 60), outline=(240, 140, 40), width=6)
    moon(img, 230, 170, 85)
    # shooting star
    if loc and loc[0] == 1 and loc[1] == 3 and 2 < loc[2] < 4:
        k = (loc[2] - 2) / 2; d = ImageDraw.Draw(img)
        x0, y0 = 300 + 900 * k, 120 + 250 * k
        d.line([(x0 - 220, y0 - 60), (x0, y0)], fill=(255, 250, 220), width=6); tiny_star(d, x0, y0, 12, 1)
    fg = FG_DAY if sunset > 0.5 else FG_NIGHT
    img.paste(fg, (0, 0), fg)
    # big star character
    sx, sy, sr = 1260, 330, 120
    diamond = 0.0; glow = 0.25 + 0.15 * math.sin(t * 2); mood = "smile"
    if loc:
        v, li, bp = loc
        if v == 0 and li == 2: sy = 330 - 120 * ease(bp / 4) + 0
        if v == 0 and li == 2 and bp > 4: sy = 210
        if v == 0 and li == 3: sy = 210 + 120 * ease((bp - 6) / 2); diamond = 1.0 if bp < 7 else 0.0
        if v == 2 and li == 3: diamond = 1.0
        if v == 1 and li <= 1: sy = 330 + (1 - star_vis) * 900 if li == 0 else 330 + (1 - star_vis) * 200
        if v == 1 and li == 2: glow = 0.4 + 0.6 * ease(bp / 3)
        if v == 2 and li >= 4: mood = "sleep"
        if v == 0 and li == 0: sr = 120 * clamp(S.pop(bp * BEAT, 0.8)) if bp < 2 else 120
    else:
        if t >= INTRO + 3 * T_VERSE: mood = "sleep"
    sy += 12 * math.sin(t * 1.6)
    if sr > 2 and sy < 1000: star_char(img, sx, sy, sr, t, mood, diamond, glow)
    # Barsy
    eyes = "normal"; blink = (t % 3.4) < 0.14; mouth = 0.0; look = (12, -16); arm = 25
    sway = 3 * math.sin(2 * math.pi * t / (2 * BEAT))
    if loc:
        v, li, bp = loc
        if v < 2:
            cum = np.cumsum([0] + DURS); idx = int(np.searchsorted(cum, bp, side="right") - 1)
            if idx < 7:
                ph = bp - cum[idx]; mouth = 0.65 * math.exp(-ph * 2.2)
        if v == 0 and li == 2: arm = 120 + 8 * math.sin(t * 3)
        if v == 0 and li == 1: look = (6, -20)
        if v == 2:
            mouth = 0.0
            if li == 0 and 2 < bp < 5: mouth = 1.0; blink = True
            elif li in (1, 2, 3): eyes = "half"
            elif li >= 4: blink = True; look = (0, 0)
    else:
        if t < INTRO: arm = 122 + 18 * math.sin(t * 6)
        else: blink = True
    L, _ = S.character("kid", arm=arm, blink=blink, eyes=eyes, mouth=mouth, look=look)
    L = nightcap(L)
    sz = (int(S.LW * KID["s"]), int(S.LH * KID["s"]))
    L = L.resize(sz, Image.LANCZOS).rotate(sway, resample=Image.BICUBIC, center=(sz[0] / 2, sz[1] * 0.97))
    img.paste(L, (int(KID["x"] - sz[0] / 2), int(KID["y"] - sz[1])), L)
    d = ImageDraw.Draw(img)
    hx, hy = KID["x"], KID["y"] - (S.LH - 390) * KID["s"]
    # question marks / Zzz
    if loc and loc[0] == 0 and loc[1] == 1:
        for k in range(3):
            ph = (loc[2] / 2 + k / 3) % 1
            S.big_text(d, (hx + 200 + k * 60, hy - 120 - ph * 160), "?", 70, (255, 220, 60), 1 - ph * 0.6)
    sleeping = (loc and loc[0] == 2 and loc[1] >= 4) or (not loc and t > INTRO)
    if sleeping:
        for k in range(3):
            ph = (t * 0.35 + k / 3) % 1
            S.big_text(d, (hx + 180 + ph * 120 + k * 10, hy - 140 - ph * 200), "Z", int(40 + ph * 50), (200, 220, 255), 1 - ph * 0.7)
    # texts
    if t < INTRO:
        S.big_text(d, (1310, 520), "Twinkle Twinkle", 108, (255, 220, 60), S.pop(t - 0.3, 0.8))
        S.big_text(d, (1310, 650), "Little Star", 108, (255, 220, 60), S.pop(t - 1.0, 0.8))
        S.big_text(d, (1310, 770), "Lullaby with Barsy", 60, (200, 220, 255), S.pop(t - 2.2, 0.7))
    elif loc:
        v, li, bp = loc
        karaoke(d, VERSES[v][li], bp)
        if li == 0 and bp < 3:
            lab = ["", "Verse 2", "Sleepy time..."][v]
            if lab: S.big_text(d, (W / 2 + 200, 600), lab, 90, (200, 220, 255), S.pop(bp * BEAT, 0.6) * (1 - ease((bp - 2.2) / 0.8)))
    else:
        te = t - INTRO - 3 * T_VERSE
        S.big_text(d, (W / 2 + 230, 600), "Good night!", 130, (255, 220, 60), S.pop(te - 0.3, 0.8))
        sp = S.pop(te - 2.0, 0.6)
        if sp > 0.05:
            fnt = S.font(64 * sp); txt = "SUBSCRIBE"
            bb = d.textbbox((W / 2 + 230, 780), txt, font=fnt, anchor="mm")
            d.rounded_rectangle([bb[0] - 40, bb[1] - 25, bb[2] + 40, bb[3] + 25], radius=int(36 * sp), fill=(230, 30, 40), outline=(255, 255, 255), width=8)
            d.text((W / 2 + 230, 780), txt, font=fnt, fill=(255, 255, 255), anchor="mm")
    return img

def thumbnail(path):
    img = SKY_NIGHT.copy()
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for (x, y, r, ph, sp, ap) in STARS: tiny_star(od, x, y, r, 0.9)
    img.paste(ov, (0, 0), ov); moon(img, 230, 170, 85); img.paste(FG_NIGHT, (0, 0), FG_NIGHT)
    star_char(img, 1500, 330, 170, 0.3, "smile", 0, 0.6)
    L, _ = S.character("kid", arm=125, look=(12, -16), mouth=0.5); L = nightcap(L)
    sz = (int(S.LW * 0.95), int(S.LH * 0.95)); L = L.resize(sz, Image.LANCZOS)
    img.paste(L, (int(400 - sz[0] / 2), int(1060 - sz[1])), L)
    d = ImageDraw.Draw(img)
    S.big_text(d, (1340, 640), "TWINKLE TWINKLE", 92, (255, 220, 60))
    S.big_text(d, (1340, 790), "LITTLE STAR", 120, (255, 220, 60))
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
        c.save(os.path.join(HERE, "lull_prev.jpg")); thumbnail(os.path.join(HERE, "lull_thumb.jpg")); sys.exit()
    wav = os.path.join(HERE, "lullaby.wav"); make_audio(wav)
    nf = int(TOTAL * FPS); nproc = 4; step = (nf + nproc - 1) // nproc
    tmp = os.path.join(HERE, "chunks_l"); os.makedirs(tmp, exist_ok=True)
    jobs = [(k * step, min(nf, (k + 1) * step), os.path.join(tmp, f"c{k}.mp4")) for k in range(nproc)]
    with Pool(nproc) as pool: parts = pool.map(render_chunk, jobs)
    lst = os.path.join(tmp, "list.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    mp4 = os.path.join(OUT, "twinkle_lullaby_barsy.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", wav, "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4], check=True)
    thumbnail(os.path.join(OUT, "thumbnail_twinkle.jpg"))
    print("done", mp4, TOTAL)
