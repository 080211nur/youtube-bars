"""Brush Your Teeth with Barsy — story with real voices + exact 2-minute brushing timer song (This Is the Way, public domain)."""
import math, os, random, sys
import numpy as np
from PIL import Image, ImageDraw
import teeth_kit as T
B = T.B

W, H = 1920, 1080
BPM = 112; BEAT = 60 / BPM
T_BRUSH = 14.0; T_BRUSH_END = T_BRUSH + 120.0; TOTAL = T_BRUSH_END + 8.5
VERSES = [("brush our teeth", "front"), ("brush the top", "top"), ("brush the bottom", "bottom"), ("brush the sides", "sides"),
          ("brush in circles", "circles"), ("brush our tongue", "tongue"), ("rinse and spit", "rinse")]
VLEN = 32 * BEAT                     # 17.14 s  -> 7 verses = 120 s
NF = {"A4": 440.0, "B4": 493.88, "C5": 523.25, "D5": 587.33, "E5": 659.25, "F5": 698.46, "G5": 783.99}

def phrase(text):
    toks = text.split(" ")
    if "bottom" in text: toks = ["brush", "the", "bot", "~tom"]
    if "circles" in text: toks = ["brush", "in", "cir", "~cles"]
    return toks

def verse_notes(v, t0):
    ph = phrase(VERSES[v][0]); n4 = len(ph) == 4
    pd = [1, 1, 1, 1] if n4 else [1, 1, 2]
    line1 = list(zip(["This", "is", "the", "way", "we"] + ph, ["C5", "C5", "C5", "E5", "G5"] + (["G5", "G5", "E5", "C5"] if n4 else ["G5", "E5", "C5"]), [1, .5, .5, 1, 1] + pd))
    line2 = list(zip(ph + ph, (["D5", "D5", "F5", "D5"] if n4 else ["D5", "F5", "D5"]) + (["E5", "E5", "G5", "E5"] if n4 else ["E5", "G5", "E5"]), pd + pd))
    end = (["ev", "~ery", "day", "and", "ev", "~ery", "night!"], ["G5", "F5", "E5", "D5", "C5", "D5", "C5"], [1, .5, 1.5, 1, 1, 1, 2])
    line4 = list(zip(*end))
    out = []; b = 0.0
    for li, line in enumerate([line1, line2, line1, line4]):
        for i, (tok, nt, dl) in enumerate(line):
            out.append(dict(t=t0 + b * BEAT, f=NF[nt], dur=dl * BEAT, tok=tok, line=li, v=v)); b += dl
    assert abs(b - 32) < 1e-6
    return out
NOTES = []
for v in range(7): NOTES += verse_notes(v, T_BRUSH + v * VLEN)

# ---------------- story timing (real recorded voices) ----------------
STORY = [("papa", "barsy_barsy", 0.6), ("kid", "yes_papa", 2.0), ("papa", "eating_sugar", 3.4), ("kid", "no_papa", 4.9), ("papa", "open_your_mouth", 6.4)]
T_CLOSE = 7.6; T_YT = 12.4

# ---------------- bug schedule ----------------
POS = T.bug_positions(0.75)
def assign():
    groups = {0: [], 1: [], 2: [], 3: [], 4: []}
    for k, (x, y, row) in enumerate(POS):
        if abs(x) < 120 * 0.75: groups[0].append(k)
        elif abs(x) > 215 * 0.75: groups[3].append(k)
        elif row == "top": groups[1].append(k)
        else: groups[2].append(k)
    # circles verse takes a few from top/bottom so every verse has action
    for g in (1, 2):
        if len(groups[g]) > 2: groups[4].append(groups[g].pop())
    pop = [None] * len(POS)
    for v, ks in groups.items():
        ks = sorted(ks, key=lambda k: POS[k][0])
        t0 = T_BRUSH + v * VLEN
        for i, k in enumerate(ks):
            pop[k] = t0 + 2.5 + (VLEN - 5.0) * (i + 0.5) / len(ks)
    return pop
POP = assign()

def brush_target(t):
    """(x, y) of the brush head on the close-up (relative to mouth centre, s=0.75), plus scrub axis."""
    v = int((t - T_BRUSH) // VLEN); tv = t - T_BRUSH - v * VLEN; kind = VERSES[v][1]
    mine = sorted([(POP[k], k) for k in range(len(POS)) if POP[k] and T_BRUSH + v * VLEN <= POP[k] < T_BRUSH + (v + 1) * VLEN])
    if kind == "tongue":
        return (-120 + 240 * (0.5 + 0.5 * math.sin(tv * 1.2)), 170), "x"
    if kind == "rinse":
        return None, None
    if not mine:
        return (0, 0), "y"
    times = [p for p, _ in mine]; pts = [(POS[k][0], POS[k][1]) for _, k in mine]
    if t <= times[0]: x, y = pts[0]
    elif t >= times[-1]: x, y = pts[-1]
    else:
        for i in range(len(times) - 1):
            if times[i] <= t < times[i + 1]:
                q = B.ease((t - times[i]) / (times[i + 1] - times[i])); x = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * q; y = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * q
    axis = {"front": "y", "top": "x", "bottom": "x", "sides": "y", "circles": "c"}[kind]
    return (x, y), axis

# ---------------- audio ----------------
CH = {"C": [130.81, 164.81, 196.0], "G": [196.0, 246.94, 293.66], "F": [174.61, 220.0, 261.63]}
LINE_CH = [["C", "C", "C", "C"], ["G", "G", "C", "C"], ["C", "C", "C", "C"], ["G", "G", "C", "C"]]
def build_audio(path):
    mix = B.Mixer(TOTAL)
    # story: soft bathroom music bed
    for b in range(int(T_BRUSH / BEAT)):
        st = b * BEAT
        if st >= T_CLOSE - 0.2 and st < T_CLOSE + 2.6: continue
        mix.tone(st, [261.63, 329.63, 392.0, 329.63][b % 4], 0.3, 0.06, "pluck")
        if b % 2 == 0: mix.tone(st, 130.81 if (b // 4) % 2 == 0 else 98.0, 0.4, 0.18, "bass")
    for spk, clip, st in STORY: mix.add(st, B.load_clip(clip), mouth=spk)
    mix.thud(T_CLOSE, 0.6); mix.scratch(T_CLOSE + 0.05, 0.2)
    for j in range(6):   # bugs giggle
        g = np.concatenate([B.kid_voice([(0, "i"), (1, "i")], [(0, 900 + 80 * j), (1, 820)], 0.09, 0.3, 40 + j * 3 + q) for q in range(3)])
        mix.add(T_CLOSE + 0.6 + j * 0.3, g, 0.8)
    mix.add(T_CLOSE + 2.4, B.word_wow(), 1.0)
    mix.add(T_YT, B.load_clip("your_turn"), mouth="kid")
    mix.chime(T_BRUSH - 0.4, (1046.5, 1318.5, 1568.0), 0.09)
    # brushing song: 7 verses
    for v in range(7):
        t0 = T_BRUSH + v * VLEN
        for k in range(32):
            st = t0 + k * BEAT; ch = CH[LINE_CH[k // 8][(k % 8) // 2]]
            if k % 2 == 0: mix.kick(st, 0.42); mix.tone(st, ch[0] / 2, BEAT * 0.9, 0.3, "bass")
            else:
                mix.snare(st, 0.15); mix.tone(st, ch[2] / 2, BEAT * 0.9, 0.22, "bass")
                for j, f in enumerate(ch): mix.tone(st + j * 0.01, f * 2, BEAT * 0.45, 0.045, "pluck")
            mix.hat(st + BEAT / 2, 0.05)
        # scrubbing sound (rhythmic shh-shh) except rinse
        if VERSES[v][1] != "rinse":
            n = int(VLEN * B.SR); tt = np.arange(n) / B.SR
            nz = np.random.randn(n); nz = nz - np.convolve(nz, np.ones(4) / 4, mode="same")
            env = (0.5 + 0.5 * np.sin(2 * np.pi * (BPM / 60 * 2) * tt)) ** 2 * np.minimum(1, tt / 0.5) * np.minimum(1, (VLEN - tt) / 0.5)
            mix.add(t0, 0.07 * nz * env)
        else:
            for j in range(6):   # swish swish + spit
                st = t0 + 2 + j * 2.2
                n = int(0.9 * B.SR); tt = np.arange(n) / B.SR
                mix.add(st, 0.25 * np.convolve(np.random.randn(n), np.ones(30) / 30, mode="same") * 3 * np.sin(np.pi * tt / 0.9) * (0.6 + 0.4 * np.sin(2 * np.pi * 5 * tt)))
    for n_ in NOTES:
        mix.tone(n_["t"], n_["f"], n_["dur"] + 0.25, 0.14, "toy"); mix.tone(n_["t"], n_["f"] * 2, n_["dur"], 0.025, "glock")
        mix.add(n_["t"], B.la(n_["f"], max(0.14, n_["dur"] * 0.9), int(n_["t"] * 77)), 0.45, mouth="sing")
    for k, p in enumerate(POP):
        if p: mix.pop(p, 0.35); mix.tone(p, 1568.0 + 120 * (k % 5), 0.25, 0.05, "bell")
    # timer end + outro
    te = T_BRUSH_END
    mix.chime(te, (1046.5, 1318.5, 1568.0, 2093.0, 2637.0), 0.12, 0.06)
    mix.tone(te + 0.6, 2637.0, 1.0, 0.1, "bell")   # "ting!" sparkle
    mix.add(te + 1.0, B.load_clip("ha_ha_ha"), mouth="kid")
    for k in range(8): mix.clap(te + 0.3 + k * 0.2, 0.28)
    mix.boing(te + 3.6, 0.25); mix.add(te + 3.9, B.word_wow(), 0.9)
    for b in range(int(8 / BEAT)):
        st = te + 2.2 + b * BEAT
        if st < TOTAL - 0.5: mix.kick(st, 0.4); mix.hat(st + BEAT / 2)
    return mix.save(path)

MOUTH = {}

# ---------------- scene ----------------
MIRROR = (1180, 110, 1840, 820)
BG = T.bathroom(W, H, MIRROR)
_d = ImageDraw.Draw(BG); T.sink(_d, 1510, 860)
STORY_BG = T.bathroom(W, H, None)
_d = ImageDraw.Draw(STORY_BG); T.sink(_d, 1560, 800, 560); T.sugar_bowl(_d, 1420, 760, 0.9)

def brush_between(img, head, hand, s, color=(232, 52, 52), paste=True):
    dx, dy = hand[0] - head[0], hand[1] - head[1]; L = math.hypot(dx, dy) + 1e-6
    ux, uy = dx / L, dy / L
    ang = -math.degrees(math.atan2(uy, ux))
    cx, cy = head[0] + ux * 180 * s, head[1] + uy * 180 * s
    T.toothbrush(img, cx, cy, s, ang, color, paste)

def timer(d, t):
    left = max(0.0, T_BRUSH_END - t) if t >= T_BRUSH else 120.0
    cx, cy, r = 1010, 150, 95
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255), outline=B.OUTL, width=6)
    frac = left / 120.0
    col = (60, 185, 80) if frac > 0.5 else ((250, 200, 40) if frac > 0.2 else (232, 52, 52))
    d.arc([cx - r + 12, cy - r + 12, cx + r - 12, cy + r - 12], -90, -90 + 360 * frac, fill=col, width=20)
    m, s_ = int(left) // 60, int(left) % 60
    d.text((cx, cy), f"{m}:{s_:02d}", font=B.font(64), fill=B.OUTL, anchor="mm")

def frame(t):
    km = B.mouth_at(MOUTH.get("kid"), t); pm = B.mouth_at(MOUTH.get("papa"), t)
    # -------- story --------
    if t < T_CLOSE:
        img = STORY_BG.copy()
        bb = abs(math.sin(t * 4)) * 6
        pkw = dict(mouth=pm, brows=1, arm=25)
        if 3.3 <= t < 4.8: pkw.update(arm=100, look=(14, 0))           # points at the sugar bowl
        if 6.3 <= t < T_CLOSE: pkw.update(arm=150, arm_l=-150)
        B.put(img, "papa", 1.0, 400, 1000 - bb * 0.5, **pkw)
        kkw = dict(mouth=km, hide_sugar=True, arm=None)
        tilt = 0
        if 4.0 <= t < 4.9: kkw.update(puff=True, look=(-12, 0))
        if 4.9 <= t < 6.3: kkw.update(puff=km < 0.1, look=(-14, 0)); tilt = 8 * math.sin(t * 14) if t > 5.7 else 0
        if 6.3 <= t: kkw.update(puff=True, eyes="half")
        B.put(img, "kid", 0.85, 1080, 1010 - bb, mirror=True, tilt=tilt, **kkw)
        d = ImageDraw.Draw(img)
        lines = {0.6: ("Barsy, Barsy!", (45, 110, 230), 400), 2.0: ("Yes, Papa?", (250, 140, 30), 1080), 3.4: ("Eating sugar?", (45, 110, 230), 400),
                 4.9: ("No, Papa!", (250, 140, 30), 1080), 6.4: ("Open your mouth!", (45, 110, 230), 400)}
        for st, (txt, col, x) in lines.items():
            if st <= t < st + 1.4: B.bubble(d, x + 60, 190, txt, col, B.pop(t - st, 0.25))
        if t < 0.6: B.rainbow_text(d, 960, 120, "Brush Your Teeth with Barsy!", 90, max(0.9, B.pop(t, 0.3)))
        return img
    # -------- close-up: sugar bugs! --------
    if t < T_BRUSH:
        img = T.bathroom(W, H, None)
        tl = t - T_CLOSE
        z = 1.0 + 0.25 * (1 - B.ease(tl / 0.5))
        T.mouth_closeup(img, 960, 600, 0.85 * z, t, [True] * len(POS), open_k=min(1, tl / 0.3) * 0.7 + 0.3)
        d = ImageDraw.Draw(img)
        if tl < 2.4: B.big_text(d, (960, 120), "SUGAR BUGS!", 140, (150, 75, 200), B.pop(tl - 0.2, 0.25))
        elif t < T_YT: B.big_text(d, (960, 120), "EWW! Let's brush them away!", 84, (232, 52, 52), B.pop(tl - 2.4, 0.3))
        else:
            B.big_text(d, (960, 110), "YOUR TURN! Grab your toothbrush!", 76, (60, 185, 80), B.pop(t - T_YT, 0.3))
            B.big_text(d, (960, 200), "2-minute timer", 64, (255, 255, 255), B.pop(t - T_YT - 0.4, 0.3))
        return img
    # -------- brushing --------
    if t < T_BRUSH_END:
        img = BG.copy()
        v = int((t - T_BRUSH) // VLEN); tv = t - T_BRUSH - v * VLEN; kind = VERSES[v][1]
        alive = [(POP[k] is None) or (t < POP[k]) for k in range(len(POS))]
        cx, cy, s = 560, 520, 0.75
        T.mouth_closeup(img, cx, cy, s, t, alive, POP, sparkle=0.0, tongue_clean=v >= 6)
        d = ImageDraw.Draw(img)
        tgt, axis = brush_target(t)
        foam_amt = clamp((t - T_BRUSH) / 30.0) if kind != "rinse" else max(0, 1 - tv / 4)
        if tgt:
            ph = t * BPM / 60 * 2 * math.pi
            ox = oy = 0
            if axis == "x": ox = 40 * math.sin(ph)
            elif axis == "y": oy = 35 * math.sin(ph)
            else: ox, oy = 35 * math.cos(ph), 35 * math.sin(ph)
            hx, hy = cx + tgt[0] + ox, cy + tgt[1] + oy
            T.foam(d, hx, hy, s, foam_amt, t, v)
            brush_between(img, (hx, hy), (hx + 420, hy + 240), 0.85, paste=False)
            d = ImageDraw.Draw(img)
        elif kind == "rinse":
            # water cup tipping in, swish waves
            T.foam(d, cx, cy + 120, s, foam_amt, t, 9)
            for j in range(3):
                y = cy + 60 + j * 50 + 15 * math.sin(t * 6 + j)
                d.arc([cx - 250, y - 30, cx + 250, y + 30], 200, 340, fill=(120, 190, 255), width=10)
        # Barsy in the mirror brushing in sync
        bounce = abs(math.sin(math.pi * t / BEAT)) * 6
        kfeet = 840 - bounce
        if kind == "rinse":
            hand = T.put_with_hand(img, "kid", 0.66, 1510, kfeet, mirror=True, arm=150, puff=(tv % 2.2) < 1.2, mouth=0.0 if (tv % 2.2) < 1.2 else 0.5)
            d = ImageDraw.Draw(img)
            if hand:
                d.rounded_rectangle([hand[0] - 34, hand[1] - 70, hand[0] + 34, hand[1] + 10], radius=12, fill=(120, 210, 190), outline=B.OUTL, width=5)
        else:
            hand = T.put_with_hand(img, "kid", 0.66, 1510, kfeet, mirror=True, arm=148 + 6 * math.sin(t * BPM / 60 * 2 * math.pi), mouth=0.5)
            if hand:
                mx, my = 1510, kfeet - (900 - 500) * 0.66
                brush_between(img, (mx - 10 + 10 * math.sin(t * 12), my), hand, 0.42, paste=False)
            d = ImageDraw.Draw(img)
            T.foam(d, 1510, kfeet - (900 - 505) * 0.66, 0.5, foam_amt, t, 3)
        d = ImageDraw.Draw(img); T.sink(d, 1510, 860)
        # HUD
        timer(d, t)
        left = sum(alive)
        d.rounded_rectangle([180, 30, 720, 100], radius=35, fill=(255, 255, 255), outline=B.OUTL, width=5)
        d.text((450, 65), f"Sugar bugs left: {left}", font=B.font(46), fill=(150, 75, 200) if left else (60, 185, 80), anchor="mm")
        if tv < 2.2:
            B.big_text(d, (1510, 1010), VERSES[v][0].capitalize() + "!", 70, B.RAINBOW[v % 6], B.pop(tv, 0.3) * (1 - B.ease((tv - 1.8) / 0.4)))
        li = max(n_["line"] for n_ in NOTES if n_["v"] == v and n_["t"] <= t + 0.1) if any(n_["v"] == v and n_["t"] <= t + 0.1 for n_ in NOTES) else 0
        notes = [n_ for n_ in NOTES if n_["v"] == v and n_["line"] == li]
        B.karaoke_line(d, 1100, 1020, [n_["tok"] for n_ in notes], [n_["t"] for n_ in notes], t, hi=B.RAINBOW[v % 6], size=56, max_w=1000)
        return img
    # -------- outro --------
    te = t - T_BRUSH_END
    img = T.bathroom(W, H, None)
    if te < 3.4:
        T.mouth_closeup(img, 960, 600, 0.85, t, [False] * len(POS), sparkle=1.0, tongue_clean=True)
        d = ImageDraw.Draw(img)
        B.rainbow_text(d, 960, 110, "ALL CLEAN!", 150, B.pop(te, 0.3))
        for j in range(10):
            a = j * 0.628 + te * 1.4
            B.star(d, 960 + 760 * math.cos(a), 560 + 420 * math.sin(a), 26, B.RAINBOW[j % 6])
        return img
    d = ImageDraw.Draw(img); T.sink(d, 1560, 800, 560)
    B.put(img, "papa", 1.0, 480, 1000, arm=150, arm_l=-150, laugh=True)
    B.put(img, "kid", 0.85, 980, 1010 - abs(math.sin(te * 7)) * 30, mirror=True, arm=160, arm_l=-160, laugh=True)
    d = ImageDraw.Draw(img)
    # frog with a tiny toothbrush... but no teeth!
    k = B.ease((te - 3.4) / 0.6); fx = 1980 - 520 * k
    fl = B.frog_img(1.0); img.paste(fl, (int(fx - fl.width / 2), int(820 - abs(math.sin(te * 6)) * 30 - fl.height / 2)), fl)
    T.toothbrush(img, fx - 120, 760, 0.35, 25, (60, 185, 80))
    d = ImageDraw.Draw(img)
    if te > 4.0: B.bubble(d, 1460, 470, "Froggy has no teeth!", (60, 185, 80), B.pop(te - 4.0, 0.3) * 0.9)
    B.rainbow_text(d, 960, 110, "Great job brushing!", 100, B.pop(te - 3.4, 0.4))
    B.subscribe_button(d, 960, 240, B.pop(te - 5.0, 0.4))
    return img

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))

def thumbnail(path):
    img = BG.copy()
    T.mouth_closeup(img, 560, 520, 0.75, 0.3, [True] * len(POS))
    brush_between(img, (560, 450), (980, 690), 0.85)
    hand = T.put_with_hand(img, "kid", 0.66, 1510, 840, mirror=True, arm=150, mouth=0.6)
    d = ImageDraw.Draw(img); T.sink(d, 1510, 860)
    B.rainbow_text(d, 960, 110, "BRUSH YOUR TEETH!", 130)
    d.ellipse([1500 - 130, 560 - 130, 1500 + 130, 560 + 130], fill=(255, 255, 255), outline=B.OUTL, width=8)
    d.text((1500, 560), "2:00", font=B.font(110), fill=(232, 52, 52), anchor="mm")
    B.bubble(d, 560, 960, "SUGAR BUGS!", (150, 75, 200), 1.0)
    img.resize((1280, 720), Image.LANCZOS).save(path, quality=92)

if __name__ == "__main__":
    out, mode = sys.argv[1], sys.argv[2]
    here = os.path.dirname(os.path.abspath(__file__))
    wav = os.path.join(here, "brush_audio.wav")
    if mode != "preview" or not os.path.exists(wav + ".mouth.npz"): build_audio(wav)
    MOUTH.update(B.load_mouth(wav))
    if mode == "preview":
        ts = [float(x) for x in sys.argv[3].split(",")]
        ims = [frame(x).resize((640, 360)) for x in ts]
        c = Image.new("RGB", (1280, 360 * ((len(ims) + 1) // 2)), "white")
        for i, im in enumerate(ims): c.paste(im, ((i % 2) * 640, (i // 2) * 360))
        c.save(os.path.join(here, "brush_prev.jpg")); thumbnail(os.path.join(here, "brush_thumb.jpg"))
        print("TOTAL", TOTAL)
    else:
        B.render_video(frame, TOTAL, wav, os.path.join(out, "brush_teeth_2min_barsy.mp4"), size=(W, H))
        thumbnail(os.path.join(out, "thumbnail_brush.jpg"))
        print("done", TOTAL)
