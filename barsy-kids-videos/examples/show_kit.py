"""Shared engine for the 5–6 min "song show" long videos (batch 2026-12-07 on):
a verse list -> timeline (banner gap, reaction gap after each verse), voices per section
(kid / papa / frog / all), common sounds (snore, splash, splat, whoosh, honk, buzz, cluck), banners, progress dots,
and helpers for very eye-catching thumbnails (burst background, huge face, outlined words)."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop
SR = K.SR

# ---------------- timeline ----------------
def mel(text, notes, durs):
    """notes/durs as space-separated strings (durs in beats); asserts token count."""
    n = notes.split(); d = [float(x) for x in durs.split()]
    assert len(text.split()) == len(n) == len(d), (text, len(text.split()), len(n), len(d))
    return (text, n, d)

def timeline(verses, t, gap=3.0, rest=0.3):
    """verse: dict(banner, bpm, l=[mel(...)...], after=reaction seconds, voice=kid|papa|frog|all).
    returns LINES, VT [(v0, v1_end_of_singing, v_end_incl_after)], t_end"""
    LINES, VT = [], []
    for vi, V in enumerate(verses):
        if V.get("banner"): t += gap
        beat = 60 / V["bpm"]; v0 = t
        for li, (tx, n, d) in enumerate(V["l"]):
            L = K.line(tx, n, d, t, beat, rest=V.get("rest", rest), v=vi, li=li); LINES.append(L); t = L["t1"]
        v1 = t; t += V.get("after", 0.0)
        VT.append((v0, v1, t))
    return LINES, VT, t

def verse_at(VT, t, gap=3.0):
    for vi, (a, b, c) in enumerate(VT):
        if a - gap <= t < c: return vi
    return None

def verse_near(VT, t, gap=3.0):
    """like verse_at but never None: the last verse that has started (0 before the first)."""
    vi = verse_at(VT, t, gap)
    if vi is not None: return vi
    best = 0
    for k, (a, b, c) in enumerate(VT):
        if a - gap <= t: best = k
    return best

def vlines(LINES, vi): return [x for x in LINES if x["v"] == vi]

def tok_t(L, word, nth=0):
    k = 0
    for s, tk in zip(L["starts"], L["tokens"]):
        if tk.strip(",.!?~'").upper().startswith(word.upper()):
            if k == nth: return s
            k += 1
    return L["t0"]

FRIEND_PITCH = {"maple": 1.25, "pip": 1.15, "lulu": 1.35, "clover": 1.3, "ellie": 1.2, "gus": 1.08, "kip": 1.22}
def sing_verse(mix, V, lines, seed=0, inst="toy"):
    voice = V.get("voice", "kid")
    for L in lines:
        if voice in ("kid", "all"): K.sing(mix, L, 0.9, inst=inst, seed=seed + L["li"] * 7)
        if voice == "papa": K.sing(mix, L, 1.0, pitch=0.5, inst="pluck", seed=seed + 40 + L["li"], mouth="papa")
        if voice == "all": K.sing(mix, L, 0.45, pitch=0.5, inst=None, seed=seed + 60 + L["li"], mouth="papa")
        if voice == "frog": K.sing(mix, L, 0.8, pitch=1.3, inst="glock", seed=seed + 80 + L["li"], mouth="frog")
        if voice in FRIEND_PITCH:      # friends (maple / pip / lulu / clover ...) sing in their own pitch with their own mouth
            K.sing(mix, L, 0.9, pitch=FRIEND_PITCH[voice], inst=inst, seed=seed + 90 + L["li"], mouth=voice)

def banner_sfx(mix, v0, beat):
    mix.riser(v0 - 3.0, 1.0, 0.13); mix.chime(v0 - 2.0, (783.99, 1046.5, 1318.5), 0.09)
    for k in range(4): mix.tone(v0 - 4 * beat + k * beat, K.NOTE["G5"] if k < 3 else K.NOTE["C6"], 0.15, 0.08, "glock"); mix.hat(v0 - 4 * beat + k * beat, 0.08)

# ---------------- sounds ----------------
def _t(d): return np.arange(int(d * SR)) / SR

def snore(dur=1.6, f=85, amp=0.5, seed=1):
    """inhale (noisy rattle) + exhale (whistle-ish 'pshhh')."""
    rs = np.random.RandomState(seed); tt = _t(dur); a = dur * 0.55
    saw = 2 * ((tt * f * (1 + 0.1 * np.sin(tt * 7))) % 1) - 1
    rattle = saw * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 28 * tt)))
    env_in = np.clip(tt / a, 0, 1) * (tt < a)
    nz = np.convolve(rs.randn(len(tt)), np.ones(12) / 12, mode="same") * 3
    whis = np.sin(2 * np.pi * np.cumsum(900 - 400 * np.clip((tt - a) / (dur - a), 0, 1)) / SR) * 0.25
    env_out = np.clip((tt - a) / 0.05, 0, 1) * np.clip((dur - tt) / (dur - a), 0, 1) * (tt >= a)
    return amp * (rattle * env_in * 0.7 + (nz * 0.5 + whis) * env_out)

def splash(dur=0.9, amp=0.6, seed=2):
    rs = np.random.RandomState(seed); tt = _t(dur); nz = rs.randn(len(tt))
    hi = nz - np.convolve(nz, np.ones(6) / 6, mode="same")
    blips = sum(np.sin(2 * np.pi * (600 + 900 * rs.rand()) * np.clip(tt - o, 0, None)) * np.exp(-np.clip(tt - o, 0, None) * 30) * (tt > o)
                for o in rs.uniform(0.05, dur * 0.7, 9))
    return amp * (hi * np.exp(-tt * 5) * 0.9 + blips * 0.25)

def splat(amp=0.6, seed=3):
    rs = np.random.RandomState(seed); tt = _t(0.35); nz = np.convolve(rs.randn(len(tt)), np.ones(30) / 30, mode="same") * 5
    return amp * (nz * np.exp(-tt * 14) + np.sin(2 * np.pi * np.cumsum(160 * np.exp(-tt * 10) + 50) / SR) * np.exp(-tt * 12) * 0.6)

def whoosh(dur=0.6, amp=0.5, up=True, seed=4):
    rs = np.random.RandomState(seed); tt = _t(dur); nz = rs.randn(len(tt)); k = 4 + 30 * (tt / dur if up else 1 - tt / dur)
    out = np.zeros_like(nz); acc = 0.0
    lp = np.convolve(nz, np.ones(8) / 8, mode="same")
    return amp * lp * np.sin(np.pi * tt / dur) * 1.6

def honk(f=330, dur=0.35, amp=0.5):
    tt = _t(dur); w = np.sign(np.sin(2 * np.pi * f * tt)) * 0.6 + np.sin(2 * np.pi * f * 2 * tt) * 0.3
    return amp * w * np.minimum(1, tt / 0.02) * np.minimum(1, (dur - tt) / 0.05)

def buzz(dur=1.0, amp=0.25):
    tt = _t(dur); f = 220 + 25 * np.sin(tt * 18)
    return amp * (2 * ((np.cumsum(f) / SR) % 1) - 1) * np.minimum(1, tt / 0.05) * np.minimum(1, (dur - tt) / 0.1)

def cluck(amp=0.5):
    out = []
    for k, (f, d) in enumerate([(700, 0.07), (650, 0.07), (900, 0.22)]):
        tt = _t(d); out.append(np.sin(2 * np.pi * np.cumsum(f * (1 + 0.4 * np.sin(tt * 80))) / SR) * np.exp(-tt * (25 if d < 0.1 else 6)))
        out.append(np.zeros(int(0.05 * SR)))
    return amp * np.concatenate(out)

def squeak(amp=0.4):
    tt = _t(0.18); return amp * np.sin(2 * np.pi * np.cumsum(1400 + 1600 * tt / 0.18) / SR) * np.sin(np.pi * tt / 0.18)

def drum(mix, st, amp=0.6): mix.kick(st, amp); mix.add(st, np.sin(2 * np.pi * 150 * _t(0.3)) * np.exp(-_t(0.3) * 9) * amp * 0.6)

def whistle_slide(f0, f1, dur, amp=0.25):
    tt = _t(dur); return amp * np.sin(2 * np.pi * np.cumsum(f0 + (f1 - f0) * tt / dur) / SR) * np.minimum(1, tt / 0.03) * np.minimum(1, (dur - tt) / 0.05)

# ---------------- visuals ----------------
def banner(d, W, txt, bt, col, y=250, size=130):
    z = pop(bt, 0.35) * (1 if bt < 2.5 else clamp((3.0 - bt) / 0.5))
    B.big_text(d, (W / 2, y), txt, size, col, z * (1 + 0.04 * math.sin(bt * 9)))

def dots(d, n, vi, x0=60, y=58):
    for j in range(n):
        x = x0 + j * 46; d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=(255, 215, 60) if j <= vi else (255, 255, 255), outline=OUTL, width=4)

def zzz(d, x, y, t, s=1.0, col=(90, 120, 220)):
    for k in range(3):
        zz = ((t * 0.55 + k / 3) % 1)
        d.text((x + 60 * zz * s, y - 170 * zz * s), "Z", font=B.font(int((40 + 40 * zz) * s)), fill=col, stroke_width=4, stroke_fill=(255, 255, 255), anchor="mm")

def drops(d, x, y, tt, n=16, seed=9, spread=1.0, col=(80, 170, 255)):
    """water splash droplets flying out from (x, y), tt = time since splash."""
    if tt < 0 or tt > 1.6: return
    rnd = random.Random(seed)
    for i in range(n):
        a = rnd.uniform(-math.pi * 0.95, -math.pi * 0.05); v = rnd.uniform(400, 1000) * spread
        px = x + math.cos(a) * v * tt; py = y + math.sin(a) * v * tt + 1300 * tt * tt; r = rnd.uniform(10, 20)
        d.ellipse([px - r, py - r * 1.3, px + r, py + r], fill=col, outline=OUTL, width=3)

def wet(d, x, y, t, n=6, seed=5):
    """falling drips from a wet character (x = centre, y = head top)."""
    rnd = random.Random(seed)
    for i in range(n):
        ox = rnd.uniform(-110, 110); ph = (t * 1.3 + rnd.random()) % 1
        py = y + ph * 260; d.ellipse([x + ox - 9, py - 14, x + ox + 9, py + 9], fill=(90, 175, 255), outline=OUTL, width=2)

def lie(img, kind, s, head_x, head_y, mirror=False, **kw):
    """character lying down (head at the left unless mirror): rotate the standing layer 90°."""
    L = B.char_layer(kind, s, mirror=not mirror, **kw).rotate(90 if not mirror else -90, expand=True)
    hx, hy = (390 * s, L.height / 2) if not mirror else (L.width - 390 * s, L.height / 2)
    img.paste(L, (int(head_x - hx), int(head_y - hy)), L); return L

def burst(W, H, c0, c1, cx=None, cy=None, n=20):
    return B.rays(W, H, c0, c1, n, cx, cy)

def thumb_words(d, lines, x, y0, sizes, cols, gap=10):
    y = y0
    for txt, sz, col in zip(lines, sizes, cols):
        B.big_text(d, (x, y + sz / 2), txt, sz, col); y += sz + gap

def thumb_save(img, path):
    img = B.cinematic(img, vignette=0.06).resize((1280, 720), Image.LANCZOS); img.save(path, quality=93)
    img.resize((320, 180), Image.LANCZOS).save(path.replace(".jpg", "_small.png"))
    return path

def outro(img, d, W, te, txt="Great singing!", y=210):
    B.rainbow_text(d, W / 2, y, txt, 110, pop(te, 0.35))
    B.subscribe_button(d, W / 2, y + 180, pop(te - 1.2, 0.4)); K.confetti(d, W / 2, y + 80, te - 0.2, 46)

# ---------------- subscribe moments (batch 2026-12-08) ----------------
# A friendly gag, not an advert: Barsy jumps on a big SUBSCRIBE button, it clicks, confetti, Froggy bounces on it.
# Never mention the bell (notifications are off for made-for-kids videos).
def sub_button(d, x, y, s=1.0, press=0.0, done=False):
    """3D push button: press 0..1 pushes the top down; done -> grey 'SUBSCRIBED' with a check mark."""
    if s <= 0.05: return
    f = B.font(int(76 * s)); txt = "SUBSCRIBED" if done else "SUBSCRIBE"
    bb = d.textbbox((x, y), txt, font=f, anchor="mm")
    x0, x1 = bb[0] - 50 * s - (60 * s if done else 0), bb[2] + 50 * s
    y0, y1 = bb[1] - 32 * s, bb[3] + 32 * s
    dep = 22 * s; py = dep * clamp(press)
    top, side = ((150, 150, 160), (100, 100, 110)) if done else ((235, 35, 45), (160, 15, 25))
    d.rounded_rectangle([x0, y0 + dep, x1, y1 + dep], radius=int(46 * s), fill=side, outline=OUTL, width=max(3, int(7 * s)))
    d.rounded_rectangle([x0, y0 + py, x1, y1 + py], radius=int(46 * s), fill=top, outline=OUTL, width=max(3, int(7 * s)))
    d.text((x + (30 * s if done else 0), y + py), txt, font=f, fill=(255, 255, 255), anchor="mm", stroke_width=max(2, int(4 * s)), stroke_fill=OUTL)
    if done:
        cx, cy = x0 + 62 * s, y + py
        d.line([(cx - 22 * s, cy), (cx - 6 * s, cy + 18 * s), (cx + 26 * s, cy - 20 * s)], fill=(255, 255, 255), width=max(4, int(11 * s)))

def _veil(img, a):
    if a <= 0: return img
    L = Image.new("RGBA", img.size, (255, 255, 255, int(150 * clamp(a)))); out = img.convert("RGBA"); out.alpha_composite(L); return out.convert("RGB")

SUB_LEN = 4.6
def sub_moment(img, tt, x=None, y=None, txt="SUBSCRIBE for more fun!", frog=True):
    """call from frame() while 0 <= tt < SUB_LEN (tt = t - start). Returns the new image (scene is veiled for focus)."""
    if tt < 0 or tt >= SUB_LEN: return img
    W, H = img.size; wide = W > H; x = W / 2 if x is None else x; y = (H * 0.68 if wide else H * 0.6) if y is None else y
    a = min(clamp(tt / 0.3), clamp((SUB_LEN - tt) / 0.35)); img = _veil(img, a); d = ImageDraw.Draw(img)
    s = (1.25 if W > H else 1.15) * pop(tt, 0.35) * (1 - 0.6 * clamp((tt - SUB_LEN + 0.35) / 0.35))
    PRESS = 1.25
    press = clamp((tt - (PRESS - 0.12)) / 0.12) * (1 - clamp((tt - PRESS - 0.25) / 0.15))
    done = tt >= PRESS + 0.1
    if frog and tt > 2.3: press = max(press, abs(math.sin((tt - 2.3) * 6.5)) * 0.8 * (tt < SUB_LEN - 0.4))
    sub_button(d, x, y, s, press, done)
    tz = pop(tt - 0.15, 0.3) * (1 + 0.04 * math.sin(tt * 9))
    if wide: B.big_text(d, (W / 2, 150), txt, 100, (232, 52, 52), tz)
    else:
        parts = txt.split(" ", 1); B.big_text(d, (W / 2, 430), parts[0], 110, (232, 52, 52), tz)
        if len(parts) > 1: B.big_text(d, (W / 2, 560), parts[1], 84, (45, 110, 230), tz)
    cs = 0.56 if wide else 0.62
    top = y - 40 * s
    if tt < PRESS + 1.0:      # Barsy runs in from the left and jumps on the button
        k = clamp((tt - 0.3) / (PRESS - 0.3))
        bx = (x - W * 0.42) + (W * 0.42 - 60) * ease(k); by = top + 30 - 260 * math.sin(math.pi * min(1, k * 1.0)) * (k < 1)
        if k >= 1: by = top + 30 - abs(math.sin((tt - PRESS) * 9)) * 50 * math.exp(-(tt - PRESS) * 3)
        B.put(img, "kid", cs, bx, by, arm=165, arm_l=-165, mouth=0.8 if done else 0.3, laugh=done, mirror=True); d = ImageDraw.Draw(img)
    else:                     # then hops down beside the button and cheers
        k = clamp((tt - PRESS - 1.0) / 0.4)
        bx = x - 60 - 300 * s * k; by = top + 30 + (y + 120 * s - top - 30) * k - 120 * math.sin(math.pi * k)
        B.put(img, "kid", cs, bx, by - abs(math.sin(tt * 8)) * 30 * (k >= 1), arm=165, arm_l=-165, mouth=0.7, laugh=True, mirror=True); d = ImageDraw.Draw(img)
    if frog and tt > 1.9:
        k = clamp((tt - 1.9) / 0.4)
        fx = (x + W * 0.45) + (x + 80 - x - W * 0.45) * ease(k)
        fy = top + 20 - 300 * math.sin(math.pi * k) * (k < 1) - (abs(math.sin((tt - 2.3) * 6.5)) * 110 if k >= 1 else 0)
        K.frog(img, fx, fy, 0.62 if wide else 0.58, 15 * math.sin(tt * 7)); d = ImageDraw.Draw(img)
        if tt > 2.4: B.big_text(d, (fx, fy - 230), "BOING!", 70, (60, 180, 70), pop(tt - 2.4, 0.15))
    if done: K.confetti(d, x, y - 60, tt - PRESS - 0.05, 46, seed=11, spread=1.6)
    return img

def sub_sfx(mix, t0, frog=True):
    mix.pop(t0 + 0.05, 0.45); mix.add(t0 + 0.35, whoosh(0.5, 0.35, seed=7))
    mix.add(t0 + 0.6, whistle_slide(500, 1100, 0.5, 0.15))
    mix.thud(t0 + 1.25, 0.45); mix.tone(t0 + 1.25, 1500, 0.05, 0.12, "pluck")
    mix.chime(t0 + 1.32, (1046.5, 1318.5, 1568.0, 2093.0), 0.11); mix.add(t0 + 1.45, B.word_yay(), 0.9, mouth="kid")
    if frog:
        for k in range(4): mix.boing(t0 + 2.3 + k * 0.48, 0.3)
        mix.add(t0 + 2.4, B.word_wee(), 0.7, mouth="frog")

def sub_bonk(img, tt, hx, hy, s=1.0):
    """mid-video reprise (3 s): a SUBSCRIBE button falls from the sky and BONKS Papa's head (hx, hy = top of head)."""
    if tt < 0 or tt >= 3.0: return img
    d = ImageDraw.Draw(img)
    k = clamp(tt / 0.55)
    if k < 1: y = -150 + (hy - 70 * s + 150) * k * k
    else: y = hy - 70 * s - 160 * s * abs(math.sin((tt - 0.55) * 4)) * math.exp(-(tt - 0.55) * 1.6)
    sz = s * pop(tt, 0.2) * (1 - clamp((tt - 2.6) / 0.4))
    sub_button(d, hx, y, 0.75 * sz, press=1.0 if 0.55 <= tt < 0.7 else 0.0)
    if tt > 0.55:
        B.big_text(d, (hx + 260 * s, hy - 260 * s), "BONK!", 90, (255, 140, 40), pop(tt - 0.55, 0.15) * (1 - clamp((tt - 2.6) / 0.4)))
        for j in range(5):
            a = tt * 5 + j * 1.26; B.star(d, hx + 110 * s * math.cos(a), hy + 20 * s + 26 * s * math.sin(a), 16 * s, (255, 220, 60))
    return img

def sub_bonk_sfx(mix, t0):
    mix.add(t0, whistle_slide(1400, 500, 0.5, 0.18)); mix.thud(t0 + 0.55, 0.6); mix.boing(t0 + 0.6, 0.45)
    mix.add(t0 + 0.75, B.load_clip("ha_ha_ha"), 0.9, mouth="kid")

def sub_outro(img, d, W, H, te, x=None, y=None):
    """outro: rainbow 'SUBSCRIBE!', the button is pressed by a paw again, 'See you tomorrow!'."""
    x = W / 2 if x is None else x; y = (330 if W > H else 620) if y is None else y
    B.rainbow_text(d, W / 2, y - 200 if W > H else y - 330, "SUBSCRIBE!", 130, pop(te, 0.35) * (1 + 0.04 * math.sin(te * 8)))
    press = clamp((te - 1.6) / 0.12) * (1 - clamp((te - 1.9) / 0.15))
    sub_button(d, x, y, 1.15 * pop(te - 0.4, 0.35), press, te > 1.7)
    if 1.0 < te < 2.4:   # paw comes down from the top-right
        k = clamp((te - 1.0) / 0.6); px = x + 160 + 300 * (1 - k); py = y - 260 + 200 * k + 20 * press
        d.ellipse([px - 60, py - 60, px + 60, py + 60], fill=(250, 250, 252), outline=OUTL, width=6)
        for j in range(3): d.ellipse([px - 42 + j * 30, py - 4, px - 22 + j * 30, py + 20], fill=(255, 170, 190))
    if te > 1.7: K.confetti(d, x, y - 40, te - 1.7, 50, seed=8, spread=1.7)
    B.big_text(d, (W / 2, y + 170 if W > H else y + 220), "See you tomorrow!", 96 if W > H else 84, (45, 110, 230), pop(te - 2.2, 0.3))

def sub_outro_sfx(mix, t0):
    mix.chime(t0 + 0.2, (523.25, 659.25, 783.99, 1046.5), 0.09)
    mix.thud(t0 + 1.62, 0.4); mix.tone(t0 + 1.62, 1500, 0.05, 0.12, "pluck"); mix.chime(t0 + 1.7, (1046.5, 1318.5, 1568.0, 2093.0), 0.1)
    mix.add(t0 + 1.85, B.word_yay(), 0.9, mouth="kid")

def short_sub_end(img, d, W, H, te):
    """Shorts: last ~3.5 s. Big red arrow points DOWN to where YouTube's subscribe button is, then Barsy's paw presses ours."""
    B.big_text(d, (W / 2, 260), "Subscribe for more!", 92, (232, 52, 52), pop(te, 0.3) * (1 + 0.04 * math.sin(te * 8)))
    press = clamp((te - 1.3) / 0.12) * (1 - clamp((te - 1.6) / 0.15))
    sub_button(d, W / 2, 470, 1.05 * pop(te - 0.3, 0.3), press, te > 1.4)
    if 0.8 < te < 2.1:
        k = clamp((te - 0.8) / 0.5); px = W / 2 + 170 + 200 * (1 - k); py = 300 + 150 * k + 20 * press
        d.ellipse([px - 60, py - 60, px + 60, py + 60], fill=(250, 250, 252), outline=OUTL, width=6)
        for j in range(3): d.ellipse([px - 42 + j * 30, py - 4, px - 22 + j * 30, py + 20], fill=(255, 170, 190))
    if te > 1.4: K.confetti(d, W / 2, 440, te - 1.4, 50, seed=8, spread=1.5)
    # arrow pointing down (towards the real subscribe button under the video)
    ay = 1560 + 30 * math.sin(te * 9); ax = 300
    if te > 0.5:
        d.rectangle([ax - 26, ay - 170, ax + 26, ay], fill=(232, 52, 52), outline=OUTL, width=6)
        d.polygon([(ax - 80, ay - 10), (ax + 80, ay - 10), (ax, ay + 110)], fill=(232, 52, 52), outline=OUTL)

def short_sub_sfx(mix, t0):
    mix.pop(t0 + 0.3, 0.4); mix.thud(t0 + 1.32, 0.4); mix.tone(t0 + 1.32, 1500, 0.05, 0.12, "pluck")
    mix.chime(t0 + 1.4, (1046.5, 1318.5, 1568.0, 2093.0), 0.1); mix.add(t0 + 1.55, B.word_yay(), 0.9, mouth="kid")

def sticker(img, kind, s, x, feet, outline=14, **kw):
    """paste a character with a thick white sticker outline (for thumbnails/covers)."""
    L = B.char_layer(kind, s, **kw)
    a = np.array(L)[:, :, 3]
    from PIL import ImageFilter
    m = Image.fromarray(a).filter(ImageFilter.MaxFilter(outline * 2 + 1))
    W2 = Image.new("RGBA", L.size, (255, 255, 255, 0)); W2.putalpha(m)
    pos = (int(x - L.width / 2), int(feet - L.height))
    img.paste(W2, pos, W2); img.paste(L, pos, L)

def frog_sticker(img, x, base, s, rot=0.0, outline=12):
    L = B.frog_img(s, rot)
    from PIL import ImageFilter
    m = Image.fromarray(np.array(L)[:, :, 3]).filter(ImageFilter.MaxFilter(outline * 2 + 1))
    W2 = Image.new("RGBA", L.size, (255, 255, 255, 0)); W2.putalpha(m)
    pos = (int(x - L.width / 2), int(base - L.height + 30 * s)); img.paste(W2, pos, W2); img.paste(L, pos, L)

def arrow(d, x0, y0, x1, y1, col=(232, 52, 52), w=34):
    """big fat attention arrow from (x0,y0) to the tip (x1,y1)."""
    ang = math.atan2(y1 - y0, x1 - x0); L_ = math.hypot(x1 - x0, y1 - y0); hl = w * 2.6
    bx, by = x1 - hl * math.cos(ang), y1 - hl * math.sin(ang)
    px, py = -math.sin(ang), math.cos(ang)
    body = [(x0 + px * w / 2, y0 + py * w / 2), (bx + px * w / 2, by + py * w / 2), (bx - px * w / 2, by - py * w / 2), (x0 - px * w / 2, y0 - py * w / 2)]
    head = [(bx + px * w * 1.5, by + py * w * 1.5), (x1, y1), (bx - px * w * 1.5, by - py * w * 1.5)]
    d.polygon(body, fill=col, outline=OUTL); d.polygon(head, fill=col, outline=OUTL)
    d.line(body + body[:1], fill=OUTL, width=6); d.line(head + head[:1], fill=OUTL, width=6)

def ring(d, x, y, r, col=(232, 52, 52), w=16):
    d.ellipse([x - r, y - r, x + r, y + r], outline=OUTL, width=w + 10); d.ellipse([x - r, y - r, x + r, y + r], outline=col, width=w)

# ---------------- SHORTS HOOK (first 2 s) — batch 2026-12-08 ----------------
# Rules: frame 0 is already the funniest/biggest moment in CLOSE-UP (it is the preview in the Shorts feed);
# loud sound at 0.00 s (no silence, no slow intro); camera shake on the impact; 1-2 huge words that SLAM in;
# zoom out by ~1.3 s to show the whole scene + a challenge/question ("Can YOU…?"); the game starts by 2.4 s.
def hook_cam(img, t, cx, cy, z0=2.1, hold=0.6, out=0.7, shake_at=(0.0,), amp=34):
    """punch-in close-up that holds, then eases out to the full scene; decaying camera shake at shake_at times."""
    z = z0 if t < hold else z0 + (1 - z0) * ease(clamp((t - hold) / out))
    jx = jy = 0.0
    for s0 in shake_at:
        u = t - s0
        if 0 <= u < 0.45: a = amp * (1 - u / 0.45); jx += a * math.sin(u * 90); jy += a * math.cos(u * 70) - a * (u == 0)
    zz = max(z, 1.07 if (abs(jx) + abs(jy)) > 0.5 else 1.0)
    if zz <= 1.001: return img
    return B.zoom(img, zz, cx + jx / zz, cy + jy / zz)

def stamp(d, xy, txt, sz, col, tt):
    """word that SLAMS in (big -> normal in 0.14 s), then pulses."""
    if tt < 0: return
    s = 1 + 0.75 * (1 - ease(clamp(tt / 0.14))) + 0.04 * math.sin(tt * 12) * (tt > 0.14)
    B.big_text(d, xy, txt, sz, col, s)

def hit(mix, t0, amp=0.8):
    """impact sting at the very first frame: kick + clap + pop."""
    mix.kick(t0, amp); mix.clap(t0, amp * 0.6); mix.pop(t0 + 0.01, amp * 0.6)

# ---------------- NEW FRIEND (2026-12-10): MAPLE THE FOX ----------------
# Orange fox cub, cream face mask + belly, dark-brown ear tips and "socks", a big fluffy tail with a WHITE tip,
# a PURPLE cap worn sideways with a yellow lightning bolt, purple sneakers. Super fast. Catchphrase "ZOOM ZOOM!"
# (sound: rising zip whistle). Size: about 0.85 x Barsy when s = 0.75 * Barsy's scale.
MAPLE_OR = (246, 132, 38); MAPLE_DK = (120, 62, 36); MAPLE_CR = (255, 242, 220); MAPLE_PU = (150, 72, 205)
MAPLE_LW, MAPLE_LH = 640, 760

def maple_layer(s=1.0, t=0.0, mouth=0.0, laugh=False, blink=False, look=(0, 0), arm=35, arm_l=-35, run=0.0,
                brows=0, tail=1.0, cap=True, shock=False):
    """returns an RGBA layer (feet at the bottom centre). run>0 = running pose (legs cycle with t)."""
    Kx = 2; L = Image.new("RGBA", (MAPLE_LW * Kx, MAPLE_LH * Kx), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    def E(x0, y0, x1, y1, **kw):
        if "width" in kw: kw["width"] = int(kw["width"] * Kx)
        d.ellipse([x0 * Kx, y0 * Kx, x1 * Kx, y1 * Kx], **kw)
    def C(x, y, r, **kw): E(x - r, y - r, x + r, y + r, **kw)
    def P(pts, **kw):
        d.polygon([(x * Kx, y * Kx) for x, y in pts], **kw)
        if "outline" in kw: d.line([(x * Kx, y * Kx) for x, y in pts + pts[:1]], fill=kw["outline"], width=6 * Kx, joint="curve")
    def cap_(p, q, w, col):
        d.line([p[0] * Kx, p[1] * Kx, q[0] * Kx, q[1] * Kx], fill=OUTL, width=int((w + 12) * Kx))
        for (x, y) in (p, q): C(x, y, (w + 12) / 2, fill=OUTL)
        d.line([p[0] * Kx, p[1] * Kx, q[0] * Kx, q[1] * Kx], fill=col, width=int(w * Kx))
        for (x, y) in (p, q): C(x, y, w / 2, fill=col)
    cx = 320; feet = 745
    # ---- tail (behind): big fluffy S-curve, white tip ----
    sw = 0.25 * math.sin(t * 4) * tail + (0.5 if run > 0 else 0)
    pts = []
    for i in range(26):
        k = i / 25; a = -0.3 + 1.9 * k + sw * k
        pts.append((cx + 70 + 190 * math.sin(a * 0.9) * (0.6 + 0.4 * k), 600 - 330 * k + 40 * math.sin(k * 3.1), 34 + 52 * math.sin(math.pi * min(1, k * 1.15))))
    for (x, y, r) in pts: C(x, y, r + 6, fill=OUTL)
    for i, (x, y, r) in enumerate(pts): C(x, y, r, fill=MAPLE_CR if i >= 19 else MAPLE_OR)
    # ---- legs + sneakers ----
    for k, lx in enumerate((cx - 52, cx + 52)):
        ph = math.sin(t * 16 + k * math.pi) if run > 0 else 0.0
        fx = lx + 40 * ph * run; fy = feet - 30 - 40 * max(0, ph) * run
        cap_((lx, 640), (fx, fy - 10), 46, MAPLE_DK)
        E(fx - 52, fy - 34, fx + 58, fy + 26, fill=MAPLE_PU, outline=OUTL, width=6)
        E(fx - 50, fy + 6, fx + 56, fy + 26, fill=(255, 255, 255), outline=OUTL, width=4)
        d.line([((fx - 10) * Kx, (fy - 22) * Kx), ((fx + 20) * Kx, (fy - 12) * Kx)], fill=(255, 255, 255), width=5 * Kx)
    # ---- left arm (behind body) ----
    def arm_(sh, ang):
        a = math.radians(ang); hnd = (sh[0] + 115 * math.sin(a), sh[1] + 115 * math.cos(a))
        cap_(sh, hnd, 44, MAPLE_OR); C(hnd[0], hnd[1], 28, fill=MAPLE_DK, outline=OUTL, width=6)
    arm_((cx - 95, 505), arm_l)
    # ---- body ----
    E(cx - 125, 455, cx + 125, 690, fill=MAPLE_OR, outline=OUTL, width=6)
    E(cx - 80, 500, cx + 80, 680, fill=MAPLE_CR)
    # ---- right arm ----
    if arm <= 90: arm_((cx + 95, 505), arm)
    # ---- ears ----
    for sx in (-1, 1):
        base0, tip, base1 = (cx + sx * 175, 250), (cx + sx * 205, 40), (cx + sx * 70, 150)
        P([base0, tip, base1], fill=MAPLE_OR, outline=OUTL)
        mid = lambda p, q, k: (p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k)
        P([mid(base0, tip, 0.62), tip, mid(base1, tip, 0.62)], fill=MAPLE_DK)
        P([mid(base0, base1, 0.25), mid(tip, base0, 0.25), mid(base1, base0, 0.25)], fill=(255, 190, 170))
    # ---- head ----
    E(cx - 205, 150, cx + 205, 480, fill=MAPLE_OR, outline=OUTL, width=6)
    # cheek fluff tufts
    for sx in (-1, 1):
        P([(cx + sx * 170, 330), (cx + sx * 232, 395), (cx + sx * 175, 400), (cx + sx * 215, 440), (cx + sx * 140, 450)], fill=MAPLE_CR)
    # cream mask (lower face) with an orange widow's peak between the eyes
    E(cx - 185, 300, cx + 185, 478, fill=MAPLE_CR)
    P([(cx - 60, 300), (cx + 60, 300), (cx, 372)], fill=MAPLE_OR)
    d.arc([(cx - 205) * Kx, 150 * Kx, (cx + 205) * Kx, 480 * Kx], 0, 180, fill=OUTL, width=6 * Kx)
    # eyes
    lx_, ly_ = look
    for sx in (-1, 1):
        ex, ey = cx + sx * 88, 318
        if laugh:
            d.arc([(ex - 40) * Kx, (ey - 10) * Kx, (ex + 40) * Kx, (ey + 44) * Kx], 200, 340, fill=OUTL, width=10 * Kx)
        elif blink:
            d.arc([(ex - 40) * Kx, (ey - 30) * Kx, (ex + 40) * Kx, (ey + 20) * Kx], 20, 160, fill=OUTL, width=9 * Kx)
        else:
            rr = 1.18 if shock else 1.0
            E(ex - 46 * rr, ey - 56 * rr, ex + 46 * rr, ey + 56 * rr, fill=(255, 255, 255), outline=OUTL, width=5)
            E(ex - 34 + lx_, ey - 38 + ly_, ex + 34 + lx_, ey + 46 + ly_, fill=(130, 80, 45))
            E(ex - 22 + lx_, ey - 22 + ly_, ex + 22 + lx_, ey + 38 + ly_, fill=(30, 26, 40))
            C(ex + 12 + lx_, ey - 12 + ly_, 12, fill=(255, 255, 255)); C(ex - 12 + lx_, ey + 26 + ly_, 6, fill=(255, 255, 255))
            for k in range(3):   # lashes
                a = math.radians(200 + k * 25) if sx < 0 else math.radians(-20 - k * 25)
                x0 = ex + 44 * math.cos(a) * (1 if sx > 0 else 1); y0 = ey - 50 + 6 * k
                d.line([(ex + sx * (30 + 8 * k)) * Kx, (ey - 50 + 4 * k) * Kx, (ex + sx * (44 + 10 * k)) * Kx, (ey - 66 + 8 * k) * Kx], fill=OUTL, width=5 * Kx)
        lift = 24 if brows else 0
        d.arc([(ex - 40) * Kx, (ey - 96 - lift) * Kx, (ex + 40) * Kx, (ey - 66 - lift) * Kx], 200, 340, fill=MAPLE_DK, width=9 * Kx)
    # blush
    bl = Image.new("RGBA", L.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(bl)
    for sx in (-1, 1): bd.ellipse([(cx + sx * 140 - 34) * Kx, 392 * Kx, (cx + sx * 140 + 34) * Kx, 426 * Kx], fill=(255, 120, 130, 120))
    L.alpha_composite(bl); d = ImageDraw.Draw(L)
    # nose + mouth
    E(cx - 24, 382, cx + 24, 410, fill=(40, 32, 45)); C(cx - 8, 389, 6, fill=(150, 150, 170))
    if laugh:
        d.chord([(cx - 52) * Kx, 410 * Kx, (cx + 52) * Kx, 470 * Kx], 0, 180, fill=(150, 40, 60), outline=OUTL, width=5 * Kx)
        E(cx - 26, 444, cx + 26, 466, fill=(255, 130, 150))
    elif mouth > 0.08 or shock:
        h = 14 + 46 * max(mouth, 0.7 if shock else 0)
        E(cx - 28, 418, cx + 28, 418 + h, fill=(150, 40, 60), outline=OUTL, width=5)
        E(cx - 16, 418 + h * 0.5, cx + 16, 418 + h - 3, fill=(255, 130, 150))
    else:
        d.arc([(cx - 50) * Kx, 400 * Kx, (cx + 2) * Kx, 440 * Kx], 10, 170, fill=OUTL, width=6 * Kx)
        d.arc([(cx - 2) * Kx, 400 * Kx, (cx + 50) * Kx, 440 * Kx], 10, 170, fill=OUTL, width=6 * Kx)
    # ---- sideways purple cap with a lightning bolt ----
    if cap:
        d.pieslice([(cx - 150) * Kx, 120 * Kx, (cx + 150) * Kx, 330 * Kx], 180, 360, fill=MAPLE_PU, outline=OUTL, width=6 * Kx)
        E(cx + 60, 196, cx + 250, 244, fill=MAPLE_PU, outline=OUTL, width=6)       # brim to the side
        d.line([(cx - 150) * Kx, 225 * Kx, (cx + 150) * Kx, 225 * Kx], fill=OUTL, width=6 * Kx)
        C(cx, 122, 14, fill=MAPLE_PU, outline=OUTL, width=4)
        P([(cx - 8, 140), (cx - 40, 188), (cx - 6, 186), (cx - 22, 222), (cx + 30, 168), (cx - 2, 170), (cx + 14, 140)], fill=(255, 215, 60), outline=OUTL)
    if arm > 90: arm_((cx + 95, 505), arm)
    L = L.resize((max(2, int(MAPLE_LW * s)), max(2, int(MAPLE_LH * s))), Image.LANCZOS)
    return L

def maple(img, x, base, s=0.5, t=0.0, mirror=False, tilt=0.0, speed=0.0, **kw):
    """paste Maple with feet at (x, base). speed>0 draws motion lines behind (direction from mirror)."""
    if speed > 0: kw.setdefault("run", 1.0)
    L = maple_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    if abs(tilt) > 0.1: L = L.rotate(tilt, resample=Image.BICUBIC, center=(L.width / 2, L.height * 0.97))
    if speed > 0:
        d = ImageDraw.Draw(img); sg = -1 if mirror else 1      # lines trail behind (unmirrored Maple faces left)
        for k in range(4):
            yy = base - L.height * (0.22 + 0.15 * k); ln = (90 + 50 * (k % 2)) * min(1.5, speed) * s / 0.5
            x0 = x + sg * (L.width * 0.3 + 18 * (k % 3)); d.line([(x0, yy), (x0 + sg * ln, yy)], fill=OUTL, width=max(4, int(11 * s / 0.5)))
            d.line([(x0, yy), (x0 + sg * ln, yy)], fill=(255, 255, 255), width=max(2, int(6 * s / 0.5)))
    img.paste(L, (int(x - L.width / 2), int(base - L.height)), L)
    return L

def maple_head_y(s, base): return base - 430 * s

def zoom_sfx(mix, st, amp=0.22):
    """Maple's signature: a quick rising zip + whoosh."""
    mix.add(st, whistle_slide(500, 1900, 0.32, amp)); mix.add(st + 0.05, whoosh(0.45, 0.35, seed=12))

def maple_voice(txt_syll=4, seed=0, f0=600, dur=None):
    """bright babble for Maple (no recorded voice): n syllables."""
    rnd = random.Random(seed); out = []
    for k in range(txt_syll):
        v = rnd.choice("aeiou"); d = rnd.uniform(0.11, 0.17); f = f0 * rnd.uniform(0.92, 1.12)
        out.append(B.kid_voice([(0, "l"), (0.2, v), (1, v)], [(0, f * 0.95), (0.5, f), (1, f * 0.97)], d, 0.4, seed * 7 + k)); out.append(np.zeros(int(0.03 * SR)))
    return np.concatenate(out)

def maple_sticker(img, s, x, feet, outline=14, mirror=False, t=0.0, tilt=0.0, **kw):
    """Maple with a thick white sticker outline (covers/thumbnails)."""
    from PIL import ImageFilter
    L = maple_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    if abs(tilt) > 0.1: L = L.rotate(tilt, resample=Image.BICUBIC, center=(L.width / 2, L.height * 0.97))
    m = Image.fromarray(np.array(L)[:, :, 3]).filter(ImageFilter.MaxFilter(outline * 2 + 1))
    W2 = Image.new("RGBA", L.size, (255, 255, 255, 0)); W2.putalpha(m)
    pos = (int(x - L.width / 2), int(feet - L.height)); img.paste(W2, pos, W2); img.paste(L, pos, L)

# ---------------- NEW FRIEND (2026-12-11): PIP THE PENGUIN ----------------
# Small round penguin chick: NAVY body and head, a white heart-shaped face + white belly, orange beak and orange
# flat feet, big shiny eyes, a three-feather tuft on top, a RED knitted scarf with YELLOW stripes whose two ends flap.
# Loves cold things and belly-sliding. Catchphrase "SLIDE TIME! WHEEE!" (sound: slide whistle down + swish + honk-honk).
# Size: a bit smaller than Barsy (s ~0.5 next to Barsy at 0.6).
PIP_NV = (44, 60, 112); PIP_NV2 = (70, 92, 150); PIP_OR = (250, 150, 40); PIP_RD = (225, 50, 60); PIP_YL = (255, 210, 60)
PIP_LW, PIP_LH = 560, 700

def pip_layer(s=1.0, t=0.0, mouth=0.0, laugh=False, blink=False, look=(0, 0), arm=30, arm_l=-30, run=0.0,
              brows=0, shock=False, scarf=True):
    """returns an RGBA layer (feet at the bottom centre). arm / arm_l = flipper angles (deg, >90 raises).
    run>0 = waddle (feet step + body sway)."""
    Kx = 2; L = Image.new("RGBA", (PIP_LW * Kx, PIP_LH * Kx), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    def E(x0, y0, x1, y1, **kw):
        if "width" in kw: kw["width"] = int(kw["width"] * Kx)
        d.ellipse([x0 * Kx, y0 * Kx, x1 * Kx, y1 * Kx], **kw)
    def C(x, y, r, **kw): E(x - r, y - r, x + r, y + r, **kw)
    def P(pts, **kw):
        d.polygon([(x * Kx, y * Kx) for x, y in pts], **kw)
        if "outline" in kw: d.line([(x * Kx, y * Kx) for x, y in pts + pts[:1]], fill=kw["outline"], width=6 * Kx, joint="curve")
    cx = 280; feet = 690
    sway = 8 * math.sin(t * 9) * run
    # ---- feet ----
    for k, sx in enumerate((-1, 1)):
        ph = math.sin(t * 9 + k * math.pi) if run > 0 else 0.0
        fx = cx + sx * 70; fy = feet - 18 - 22 * max(0, ph) * run
        P([(fx - 62, fy + 14), (fx - 40, fy - 22), (fx + 40, fy - 22), (fx + 62, fy + 14), (fx + 20, fy + 4), (fx, fy + 16), (fx - 20, fy + 4)], fill=PIP_OR, outline=OUTL)
    # ---- flippers (behind = left) ----
    def flip(sh, ang, sx):
        a = math.radians(ang); L_ = 175
        tip = (sh[0] + L_ * math.sin(a), sh[1] + L_ * math.cos(a)); nx, ny = math.cos(a), -math.sin(a)
        P([(sh[0] - 34 * nx * sx, sh[1] - 34 * ny * sx), (sh[0] + 30 * nx * sx, sh[1] + 30 * ny * sx), tip], fill=PIP_NV, outline=OUTL)
    flip((cx - 150 + sway, 450), arm_l, -1)
    # ---- body ----
    E(cx - 185 + sway, 300, cx + 185 + sway, 680, fill=PIP_NV, outline=OUTL, width=6)
    E(cx - 128 + sway, 370, cx + 128 + sway, 668, fill=(255, 255, 255))
    E(cx - 80 + sway, 420, cx - 30 + sway, 470, fill=(232, 238, 250))
    if arm <= 90: flip((cx + 150 + sway, 450), arm, 1)
    # ---- head ----
    hx = cx + sway * 0.6
    E(hx - 175, 60, hx + 175, 380, fill=PIP_NV, outline=OUTL, width=6)
    # feather tuft (3 curls)
    for k, (dx, h, rot) in enumerate([(-34, 70, -0.5), (0, 95, 0.0), (34, 70, 0.5)]):
        tx = hx + dx; P([(tx - 16, 72), (tx + 16, 72), (tx + 60 * math.sin(rot) + 6 * math.sin(t * 6 + k), 72 - h)], fill=PIP_NV, outline=OUTL)
    # white heart-shaped face
    C(hx - 72, 205, 92, fill=(255, 255, 255)); C(hx + 72, 205, 92, fill=(255, 255, 255))
    P([(hx - 160, 230), (hx + 160, 230), (hx, 366)], fill=(255, 255, 255))
    E(hx - 150, 240, hx + 150, 362, fill=(255, 255, 255))
    # eyes
    lx_, ly_ = look
    for sx in (-1, 1):
        ex, ey = hx + sx * 70, 210
        if laugh:
            d.arc([(ex - 38) * Kx, (ey - 6) * Kx, (ex + 38) * Kx, (ey + 44) * Kx], 200, 340, fill=OUTL, width=10 * Kx)
        elif blink:
            d.arc([(ex - 38) * Kx, (ey - 26) * Kx, (ex + 38) * Kx, (ey + 22) * Kx], 20, 160, fill=OUTL, width=9 * Kx)
        else:
            rr = 1.18 if shock else 1.0
            E(ex - 44 * rr, ey - 52 * rr, ex + 44 * rr, ey + 52 * rr, fill=(255, 255, 255), outline=OUTL, width=5)
            E(ex - 32 + lx_, ey - 34 + ly_, ex + 32 + lx_, ey + 42 + ly_, fill=(40, 110, 200))
            E(ex - 20 + lx_, ey - 18 + ly_, ex + 20 + lx_, ey + 34 + ly_, fill=(20, 24, 40))
            C(ex + 12 + lx_, ey - 10 + ly_, 12, fill=(255, 255, 255)); C(ex - 10 + lx_, ey + 24 + ly_, 6, fill=(255, 255, 255))
        lift = 22 if brows else 0
        d.arc([(ex - 36) * Kx, (ey - 92 - lift) * Kx, (ex + 36) * Kx, (ey - 62 - lift) * Kx], 200, 340, fill=OUTL, width=8 * Kx)
    # blush
    bl = Image.new("RGBA", L.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(bl)
    for sx in (-1, 1): bd.ellipse([(hx + sx * 118 - 30) * Kx, 272 * Kx, (hx + sx * 118 + 30) * Kx, 302 * Kx], fill=(255, 120, 140, 130))
    L.alpha_composite(bl); d = ImageDraw.Draw(L)
    # beak (opens to talk)
    op = 0.0 if not (mouth > 0.08 or shock or laugh) else (0.8 if laugh else max(mouth, 0.7 if shock else 0))
    P([(hx - 46, 270), (hx + 46, 270), (hx, 300 - 6 * op)], fill=PIP_OR, outline=OUTL)
    if op > 0:
        P([(hx - 40, 282 + 34 * op), (hx + 40, 282 + 34 * op), (hx, 306 + 40 * op)], fill=PIP_OR, outline=OUTL)
        P([(hx - 28, 288), (hx + 28, 288), (hx + 30, 280 + 34 * op), (hx - 30, 280 + 34 * op)], fill=(170, 40, 60))
    else:
        P([(hx - 40, 284), (hx + 40, 284), (hx, 312)], fill=PIP_OR, outline=OUTL)
    # ---- scarf (red, yellow stripes), two flapping ends ----
    if scarf:
        E(hx - 165, 340, hx + 165, 410, fill=PIP_RD, outline=OUTL, width=6)
        for k in range(-3, 4):
            x = hx + k * 44; d.line([(x - 6) * Kx, 346 * Kx, (x + 6) * Kx, 404 * Kx], fill=PIP_YL, width=12 * Kx)
        d.arc([(hx - 165) * Kx, 340 * Kx, (hx + 165) * Kx, 410 * Kx], 0, 360, fill=OUTL, width=6 * Kx)
        fl = math.sin(t * 7) * 20 + run * 30
        for j, (x0, ln) in enumerate([(hx + 70, 150), (hx + 120, 120)]):
            pts = [(x0 - 26, 390), (x0 + 26, 390), (x0 + 30 + fl * (0.6 + j * 0.3), 390 + ln), (x0 - 18 + fl * (0.6 + j * 0.3), 390 + ln)]
            P(pts, fill=PIP_RD, outline=OUTL)
            for q in (0.35, 0.7):
                ax = pts[0][0] + (pts[3][0] - pts[0][0]) * q; bx = pts[1][0] + (pts[2][0] - pts[1][0]) * q; y = 390 + ln * q
                d.line([ax * Kx, y * Kx, bx * Kx, y * Kx], fill=PIP_YL, width=10 * Kx)
            for q in range(4):
                fx = pts[3][0] + (pts[2][0] - pts[3][0]) * (q + 0.5) / 4; d.line([fx * Kx, (390 + ln) * Kx, fx * Kx, (390 + ln + 18) * Kx], fill=OUTL, width=6 * Kx)
    if arm > 90: flip((cx + 150 + sway, 450), arm, 1)
    L = L.resize((max(2, int(PIP_LW * s)), max(2, int(PIP_LH * s))), Image.LANCZOS)
    return L

def pip(img, x, base, s=0.5, t=0.0, mirror=False, tilt=0.0, slide=0.0, **kw):
    """paste Pip with feet at (x, base). slide>0: belly-slide pose (lying forward, flippers back) with ice sparkles."""
    L = pip_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    if slide > 0:
        L = L.rotate(80 if not mirror else -80, expand=True, resample=Image.BICUBIC)
        d = ImageDraw.Draw(img); sg = 1 if not mirror else -1     # trail behind (unmirrored slides LEFT)
        for k in range(4):
            yy = base - L.height * (0.2 + 0.2 * k); x0 = x + sg * L.width * 0.45; ln = (100 + 60 * (k % 2)) * s / 0.5 * min(1.5, slide)
            d.line([(x0, yy), (x0 + sg * ln, yy)], fill=OUTL, width=max(4, int(11 * s / 0.5))); d.line([(x0, yy), (x0 + sg * ln, yy)], fill=(200, 235, 255), width=max(2, int(6 * s / 0.5)))
        img.paste(L, (int(x - L.width / 2), int(base - L.height)), L); return L
    if abs(tilt) > 0.1: L = L.rotate(tilt, resample=Image.BICUBIC, center=(L.width / 2, L.height * 0.97))
    img.paste(L, (int(x - L.width / 2), int(base - L.height)), L)
    return L

def pip_head_y(s, base): return base - 470 * s

def slide_sfx(mix, st, amp=0.2):
    """Pip's signature: slide whistle down + icy swish + honk-honk."""
    mix.add(st, whistle_slide(1500, 500, 0.6, amp)); mix.add(st + 0.05, whoosh(0.6, 0.3, seed=31))
    for k in range(2): mix.tone(st + 0.7 + k * 0.18, 420, 0.12, amp * 0.6, "toy")

def pip_sticker(img, s, x, feet, outline=14, mirror=False, t=0.0, tilt=0.0, **kw):
    """Pip with a thick white sticker outline (covers/thumbnails)."""
    from PIL import ImageFilter
    L = pip_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    if abs(tilt) > 0.1: L = L.rotate(tilt, expand=True, resample=Image.BICUBIC)
    m = Image.fromarray(np.array(L)[:, :, 3]).filter(ImageFilter.MaxFilter(outline * 2 + 1))
    W2 = Image.new("RGBA", L.size, (255, 255, 255, 0)); W2.putalpha(m)
    pos = (int(x - L.width / 2), int(feet - L.height)); img.paste(W2, pos, W2); img.paste(L, pos, L)

# ================= NEW FRIEND 2026-12-12: LULU THE FLAMINGO =================
# hot-pink flamingo girl, big eyelashed eyes, curved white beak with a dark tip, long bendy legs, a TEAL TUTU with
# white sparkles and a tiny teal bow on her head feathers. Loves dancing and balancing on ONE LEG.
# Catchphrase: "Stand on one leg... TA-DAA!"  Sound: twirly flute trill + "ta-daa" chime (`tada_sfx`).
LULU_PK = (255, 105, 170); LULU_PK2 = (255, 170, 205); LULU_DK = (225, 70, 140); LULU_TL = (30, 190, 190); LULU_TL2 = (120, 225, 220)
LULU_LW, LULU_LH = 560, 820

def lulu_layer(s=1.0, t=0.0, mouth=0.0, laugh=False, blink=False, look=(0, 0), arm=30, arm_l=-30, run=0.0,
               brows=0, shock=False, oneleg=False):
    """RGBA layer, feet at the bottom centre. arm / arm_l = wing angles (deg, >90 raises). oneleg = flamingo pose."""
    Kx = 2; L = Image.new("RGBA", (LULU_LW * Kx, LULU_LH * Kx), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    def E(x0, y0, x1, y1, **kw):
        if "width" in kw: kw["width"] = int(kw["width"] * Kx)
        d.ellipse([x0 * Kx, y0 * Kx, max(x0 + 1, x1) * Kx, max(y0 + 1, y1) * Kx], **kw)
    def C(x, y, r, **kw): E(x - r, y - r, x + r, y + r, **kw)
    def P(pts, **kw):
        d.polygon([(x * Kx, y * Kx) for x, y in pts], **kw)
        if "outline" in kw: d.line([(x * Kx, y * Kx) for x, y in pts + pts[:1]], fill=kw["outline"], width=6 * Kx, joint="curve")
    def LN(pts, w, col):
        d.line([(x * Kx, y * Kx) for x, y in pts], fill=OUTL, width=int((w + 12) * Kx), joint="curve")
        d.line([(x * Kx, y * Kx) for x, y in pts], fill=col, width=int(w * Kx), joint="curve")
        for x, y in (pts[0], pts[-1]): C(x, y, w / 2, fill=col)
    cx = 280; feet = 808; sway = 10 * math.sin(t * 8) * run
    hipy = 560
    # ---- legs ----
    for k, sx in enumerate((-1, 1)):
        ph = math.sin(t * 8 + k * math.pi) if run > 0 else 0.0
        hx_ = cx + sx * 34 + sway
        if oneleg and sx == 1:
            LN([(hx_, hipy), (hx_ + 70, hipy + 60), (hx_ + 6, hipy + 110)], 20, LULU_PK)
            continue
        lift = 30 * max(0, ph) * run
        kx = hx_ + sx * 6 + 18 * ph * run
        LN([(hx_, hipy), (kx, 690 - lift), (hx_ + 10 * ph * run, feet - 22 - lift)], 20, LULU_PK)
        C(kx, 690 - lift, 15, fill=LULU_DK)
        fx, fy = hx_ + 10 * ph * run, feet - 16 - lift
        P([(fx - 46, fy + 10), (fx - 10, fy - 12), (fx + 10, fy - 12), (fx + 46, fy + 10)], fill=LULU_DK, outline=OUTL)
    # ---- tail feathers ----
    P([(cx - 120 + sway, 470), (cx - 230 + sway, 430), (cx - 200 + sway, 500), (cx - 110 + sway, 520)], fill=LULU_DK, outline=OUTL)
    # ---- wing (back) ----
    def wing(sh, ang, sx):
        a = math.radians(ang); Lw = 170
        tip = (sh[0] + Lw * math.sin(a), sh[1] + Lw * math.cos(a)); nx, ny = math.cos(a), -math.sin(a)
        mid = ((sh[0] + tip[0]) / 2, (sh[1] + tip[1]) / 2)
        P([(sh[0] - 40 * nx * sx, sh[1] - 40 * ny * sx), (mid[0] - 46 * nx * sx, mid[1] - 46 * ny * sx), tip,
           (mid[0] + 30 * nx * sx, mid[1] + 30 * ny * sx), (sh[0] + 34 * nx * sx, sh[1] + 34 * ny * sx)], fill=LULU_PK, outline=OUTL)
        for q in (0.55, 0.8):
            px_, py_ = sh[0] + (tip[0] - sh[0]) * q, sh[1] + (tip[1] - sh[1]) * q
            d.line([(px_ - 22 * nx * sx) * Kx, (py_ - 22 * ny * sx) * Kx, (px_ + 14 * nx * sx) * Kx, (py_ + 14 * ny * sx) * Kx], fill=LULU_DK, width=6 * Kx)
    wing((cx - 120 + sway, 430), arm_l, -1)
    # ---- body + tutu ----
    E(cx - 150 + sway, 360, cx + 150 + sway, 575, fill=LULU_PK, outline=OUTL, width=6)
    E(cx - 90 + sway, 400, cx + 90 + sway, 560, fill=LULU_PK2)
    for j in range(9):                             # tutu scallops
        a = math.pi * (0.05 + 0.9 * j / 8); x = cx + sway - math.cos(a) * 150; y = 535 + math.sin(a) * 30
        C(x, y, 46, fill=LULU_TL, outline=OUTL, width=5)
    for j in range(9):
        a = math.pi * (0.05 + 0.9 * j / 8); x = cx + sway - math.cos(a) * 150; y = 535 + math.sin(a) * 30
        C(x, y - 6, 30, fill=LULU_TL2)
    for j in range(6):
        x = cx + sway - 120 + j * 48; y = 540 + 10 * math.sin(j * 2.1); r = 7 + 2 * math.sin(t * 6 + j)
        P([(x, y - r * 1.8), (x + r * 0.5, y - r * 0.5), (x + r * 1.8, y), (x + r * 0.5, y + r * 0.5), (x, y + r * 1.8), (x - r * 0.5, y + r * 0.5), (x - r * 1.8, y), (x - r * 0.5, y - r * 0.5)], fill=(255, 255, 255))
    if arm <= 90: wing((cx + 120 + sway, 430), arm, 1)
    # ---- neck (S-curve) ----
    hx = cx + sway * 0.5 + 6 * math.sin(t * 2.0)
    LN([(cx + 30 + sway, 380), (cx + 70 + sway * 0.7, 320), (hx + 10, 270)], 46, LULU_PK)
    # ---- head ----
    E(hx - 120, 70, hx + 120, 300, fill=LULU_PK, outline=OUTL, width=6)
    for k, (dx, h, rot) in enumerate([(-20, 60, -0.4), (14, 80, 0.15)]):      # head feathers + teal bow
        x = hx + dx; P([(x - 14, 82), (x + 14, 82), (x + 70 * math.sin(rot) + 6 * math.sin(t * 5 + k), 82 - h)], fill=LULU_PK, outline=OUTL)
    bx_, by_ = hx + 62, 92
    P([(bx_, by_), (bx_ - 40, by_ - 26), (bx_ - 40, by_ + 26)], fill=LULU_TL, outline=OUTL); P([(bx_, by_), (bx_ + 40, by_ - 26), (bx_ + 40, by_ + 26)], fill=LULU_TL, outline=OUTL)
    C(bx_, by_, 13, fill=LULU_TL, outline=OUTL, width=4)
    # eyes (big, with lashes)
    lx_, ly_ = look
    for sx in (-1, 1):
        ex, ey = hx + sx * 54, 170
        if laugh:
            d.arc([(ex - 34) * Kx, (ey - 6) * Kx, (ex + 34) * Kx, (ey + 40) * Kx], 200, 340, fill=OUTL, width=10 * Kx)
        elif blink:
            d.arc([(ex - 34) * Kx, (ey - 24) * Kx, (ex + 34) * Kx, (ey + 20) * Kx], 20, 160, fill=OUTL, width=9 * Kx)
        else:
            rr = 1.18 if shock else 1.0
            E(ex - 40 * rr, ey - 48 * rr, ex + 40 * rr, ey + 48 * rr, fill=(255, 255, 255), outline=OUTL, width=5)
            E(ex - 28 + lx_, ey - 30 + ly_, ex + 28 + lx_, ey + 38 + ly_, fill=(150, 80, 200))
            E(ex - 17 + lx_, ey - 15 + ly_, ex + 17 + lx_, ey + 31 + ly_, fill=(30, 20, 40))
            C(ex + 10 + lx_, ey - 8 + ly_, 11, fill=(255, 255, 255)); C(ex - 9 + lx_, ey + 22 + ly_, 5, fill=(255, 255, 255))
            for j in range(3):                          # lashes
                a = math.radians(-60 - j * 30) if sx > 0 else math.radians(-120 + j * 30)
                x0, y0 = ex + 40 * math.cos(a), ey + 48 * math.sin(a)
                d.line([x0 * Kx, y0 * Kx, (x0 + 20 * math.cos(a)) * Kx, (y0 + 20 * math.sin(a)) * Kx], fill=OUTL, width=6 * Kx)
        lift = 22 if brows else 0
        d.arc([(ex - 32) * Kx, (ey - 88 - lift) * Kx, (ex + 32) * Kx, (ey - 60 - lift) * Kx], 200, 340, fill=OUTL, width=7 * Kx)
    bl = Image.new("RGBA", L.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(bl)
    for sx in (-1, 1): bd.ellipse([(hx + sx * 90 - 26) * Kx, 224 * Kx, (hx + sx * 90 + 26) * Kx, 252 * Kx], fill=(255, 60, 120, 120))
    L.alpha_composite(bl); d = ImageDraw.Draw(L)
    # beak: curved banana beak (cream, dark hooked tip) bending down to the side; opens to talk
    op = 0.0 if not (mouth > 0.08 or shock or laugh) else (0.8 if laugh else max(mouth, 0.7 if shock else 0))
    BK = (255, 222, 190)
    if op > 0:      # lower jaw drops: dark mouth between the two halves
        P([(hx - 26, 238), (hx + 22, 236), (hx + 30, 250 + 30 * op), (hx - 10, 252 + 26 * op)], fill=(170, 40, 80), outline=OUTL)
        P([(hx - 22, 250 + 26 * op), (hx + 28, 250 + 30 * op), (hx + 40, 262 + 32 * op), (hx + 30, 276 + 32 * op), (hx + 4, 266 + 30 * op)], fill=BK, outline=OUTL)
    up = [(hx - 34, 212), (hx + 14, 206), (hx + 44, 226), (hx + 54, 256), (hx + 50, 284), (hx + 38, 296), (hx + 32, 270), (hx + 18, 246), (hx - 10, 240), (hx - 34, 236)]
    P(up, fill=BK, outline=OUTL)
    P([(hx + 50, 262), (hx + 54, 256), (hx + 50, 284), (hx + 38, 296), (hx + 34, 276), (hx + 40, 262)], fill=(40, 30, 50))
    C(hx - 12, 222, 5, fill=(150, 110, 100))
    if arm > 90: wing((cx + 120 + sway, 430), arm, 1)
    return L.resize((max(2, int(LULU_LW * s)), max(2, int(LULU_LH * s))), Image.LANCZOS)

def lulu(img, x, base, s=0.6, t=0.0, mirror=False, tilt=0.0, spin=0.0, **kw):
    """paste Lulu with feet at (x, base). spin>0 = ballerina twirl (squash + sparkles)."""
    L = lulu_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    if spin > 0:
        f = abs(math.cos(t * 10)); w = max(6, int(L.width * (0.35 + 0.65 * f)))
        if math.cos(t * 10) < 0: L = L.transpose(Image.FLIP_LEFT_RIGHT)
        L = L.resize((w, L.height), Image.BILINEAR)
        d = ImageDraw.Draw(img)
        for k in range(6):
            a = t * 6 + k * 1.05; px, py = x + 150 * s / 0.6 * math.cos(a), base - 300 * s / 0.6 + 60 * math.sin(a)
            B.star(d, px, py, 14 * s / 0.6, (255, 240, 120))
    if abs(tilt) > 0.1: L = L.rotate(tilt, resample=Image.BICUBIC, center=(L.width / 2, L.height * 0.97))
    img.paste(L, (int(x - L.width / 2), int(base - L.height)), L)
    return L

def lulu_head_y(s, base): return base - 630 * s

def tada_sfx(mix, st, amp=0.2):
    """Lulu's signature: twirly flute trill up + 'ta-daa' chime."""
    for k, f in enumerate((784, 880, 988, 1175, 1319, 1568)): mix.tone(st + k * 0.07, f, 0.12, amp * 0.6, "flute")
    mix.tone(st + 0.5, 1046.5, 0.15, amp, "bell"); mix.chime(st + 0.68, (1046.5, 1318.5, 1568.0, 2093.0), amp * 0.5)

def lulu_sticker(img, s, x, feet, outline=14, mirror=False, t=0.0, tilt=0.0, **kw):
    """Lulu with a thick white sticker outline (covers/thumbnails)."""
    from PIL import ImageFilter
    L = lulu_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    if abs(tilt) > 0.1: L = L.rotate(tilt, expand=True, resample=Image.BICUBIC)
    m = Image.fromarray(np.array(L)[:, :, 3]).filter(ImageFilter.MaxFilter(outline * 2 + 1))
    W2 = Image.new("RGBA", L.size, (255, 255, 255, 0)); W2.putalpha(m)
    pos = (int(x - L.width / 2), int(feet - L.height)); img.paste(W2, pos, W2); img.paste(L, pos, L)

# ---------------- Clover the Bunny (new friend 2026-12-13) ----------------
CLV_LV = (186, 160, 238); CLV_LV2 = (150, 120, 215); CLV_CR = (255, 248, 236); CLV_GR = (60, 185, 85); CLV_GR2 = (130, 220, 120)
CLV_PK = (255, 175, 200)
CLV_LW, CLV_LH = 560, 880

def clover_layer(s=1.0, t=0.0, mouth=0.0, laugh=False, blink=False, look=(0, 0), arm=30, arm_l=-30, run=0.0,
                 brows=0, shock=False, thump=0.0, droop=0.0):
    """RGBA layer, feet at the bottom centre. Lavender bunny with a green 4-leaf clover clip on her left ear and BIG feet.
    arm / arm_l = arm angles (deg from hanging down, >90 raises). thump 0..1 lifts the right foot (stomp = drop it to 0).
    droop 0..1 bends the ears down (sad / shy)."""
    Kx = 2; L = Image.new("RGBA", (CLV_LW * Kx, CLV_LH * Kx), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    def E(x0, y0, x1, y1, **kw):
        if "width" in kw: kw["width"] = int(kw["width"] * Kx)
        d.ellipse([x0 * Kx, y0 * Kx, max(x0 + 1, x1) * Kx, max(y0 + 1, y1) * Kx], **kw)
    def C(x, y, r, **kw): E(x - r, y - r, x + r, y + r, **kw)
    def P(pts, **kw):
        d.polygon([(x * Kx, y * Kx) for x, y in pts], **kw)
        if "outline" in kw: d.line([(x * Kx, y * Kx) for x, y in pts + pts[:1]], fill=kw["outline"], width=6 * Kx, joint="curve")
    def LN(pts, w, col):
        d.line([(x * Kx, y * Kx) for x, y in pts], fill=OUTL, width=int((w + 12) * Kx), joint="curve")
        d.line([(x * Kx, y * Kx) for x, y in pts], fill=col, width=int(w * Kx), joint="curve")
        for x, y in (pts[0], pts[-1]): C(x, y, w / 2, fill=col)
    def oval(cx_, cy_, rx, ry, ang, n=28):
        a = math.radians(ang); return [(cx_ + rx * math.cos(q) * math.cos(a) - ry * math.sin(q) * math.sin(a),
                                        cy_ + rx * math.cos(q) * math.sin(a) + ry * math.sin(q) * math.cos(a)) for q in [2 * math.pi * k / n for k in range(n)]]
    cx = 280; feet = 870; bob = 8 * abs(math.sin(t * 8)) * run; sway = 6 * math.sin(t * 8) * run
    by = 80 - bob
    # ---- tail (cotton puff) ----
    for k, (dx, dy, r) in enumerate([(-150, 640, 40), (-170, 615, 28), (-135, 610, 30)]):
        C(cx + dx + sway, dy + by, r, fill=(255, 255, 255), outline=OUTL, width=5)
    # ---- arms (back) ----
    def armf(sh, ang, sx):
        a = math.radians(ang); Lr = 120
        tip = (sh[0] + sx * Lr * math.sin(a), sh[1] + Lr * math.cos(a))
        LN([sh, tip], 40, CLV_LV); C(tip[0], tip[1], 26, fill=CLV_CR, outline=OUTL, width=5)
    # ---- body ----
    E(cx - 135 + sway, 440 + by, cx + 135 + sway, 745 + by, fill=CLV_LV, outline=OUTL, width=6)
    E(cx - 80 + sway, 500 + by, cx + 80 + sway, 730 + by, fill=CLV_CR)
    if arm_l <= 90: armf((cx - 105 + sway, 520 + by), -arm_l if arm_l < 0 else arm_l, -1)
    if arm <= 90: armf((cx + 105 + sway, 520 + by), abs(arm), 1)
    # ---- big feet ----
    for k, sx in enumerate((-1, 1)):
        ph = math.sin(t * 8 + k * math.pi) if run > 0 else 0.0
        lift = (70 * thump if sx == 1 else 0) + 26 * max(0, ph) * run
        fx = cx + sx * 70 + sway + 14 * ph * run; fy = feet - 30 - lift
        E(fx - 30 + sx * 20 - 50, fy - 34, fx + sx * 20 + 50 + 30, fy + 28, fill=CLV_LV, outline=OUTL, width=6)
        for j in (-1, 0, 1): C(fx + sx * 40 + j * 22, fy + 8, 9, fill=CLV_PK)
    # ---- ears ----
    hx = cx + sway * 0.6 + 4 * math.sin(t * 2.2); hy = 300 + by
    for k, sx in enumerate((-1, 1)):
        ang = sx * (12 + 70 * droop) + 4 * math.sin(t * 3 + k)
        a = math.radians(ang); ex, ey = hx + sx * 62 + 150 * math.sin(a) * 0.5, hy - 150 + 150 * (1 - math.cos(a)) * 0.5 + 60 * droop
        P(oval(ex, ey - 15, 50, 160, ang), fill=CLV_LV, outline=OUTL)
        P(oval(ex, ey - 5, 26, 128, ang), fill=CLV_PK)
    # ---- head ----
    E(hx - 150, hy - 120, hx + 150, hy + 150, fill=CLV_LV, outline=OUTL, width=6)
    E(hx - 82, hy + 30, hx + 82, hy + 140, fill=CLV_CR)
    ccx, ccy = hx - 100, hy - 92                       # green 4-leaf clover clip at the base of her left ear
    for j in range(4):
        q = j * math.pi / 2 + math.pi / 4 + 0.15 * math.sin(t * 2); C(ccx + 28 * math.cos(q), ccy + 28 * math.sin(q), 28, fill=CLV_GR, outline=OUTL, width=5)
    for j in range(4):
        q = j * math.pi / 2 + math.pi / 4 + 0.15 * math.sin(t * 2); C(ccx + 30 * math.cos(q), ccy + 30 * math.sin(q), 11, fill=CLV_GR2)
    C(ccx, ccy, 12, fill=(255, 220, 70), outline=OUTL, width=4)
    lx_, ly_ = look
    for sx in (-1, 1):
        ex, ey = hx + sx * 62, hy - 6
        if laugh:
            d.arc([(ex - 34) * Kx, (ey - 6) * Kx, (ex + 34) * Kx, (ey + 40) * Kx], 200, 340, fill=OUTL, width=10 * Kx)
        elif blink:
            d.arc([(ex - 34) * Kx, (ey - 24) * Kx, (ex + 34) * Kx, (ey + 20) * Kx], 20, 160, fill=OUTL, width=9 * Kx)
        else:
            rr = 1.18 if shock else 1.0
            E(ex - 42 * rr, ey - 50 * rr, ex + 42 * rr, ey + 50 * rr, fill=(255, 255, 255), outline=OUTL, width=5)
            E(ex - 29 + lx_, ey - 30 + ly_, ex + 29 + lx_, ey + 40 + ly_, fill=(70, 160, 90))
            E(ex - 18 + lx_, ey - 15 + ly_, ex + 18 + lx_, ey + 32 + ly_, fill=(25, 35, 30))
            C(ex + 10 + lx_, ey - 8 + ly_, 11, fill=(255, 255, 255)); C(ex - 9 + lx_, ey + 22 + ly_, 5, fill=(255, 255, 255))
        lift = 22 if brows else 0
        d.arc([(ex - 30) * Kx, (ey - 90 - lift) * Kx, (ex + 30) * Kx, (ey - 62 - lift) * Kx], 200, 340, fill=OUTL, width=7 * Kx)
    bl = Image.new("RGBA", L.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(bl)
    for sx in (-1, 1): bd.ellipse([(hx + sx * 108 - 26) * Kx, (hy + 52) * Kx, (hx + sx * 108 + 26) * Kx, (hy + 80) * Kx], fill=(255, 90, 150, 120))
    L.alpha_composite(bl); d = ImageDraw.Draw(L)
    # nose + whiskers + mouth (no teeth)
    P([(hx - 18, hy + 50), (hx + 18, hy + 50), (hx, hy + 68)], fill=(240, 110, 160), outline=OUTL)
    for sx in (-1, 1):
        for j, dy in enumerate((-8, 6, 20)):
            d.line([(hx + sx * 40) * Kx, (hy + 66 + dy * 0.4) * Kx, (hx + sx * 110) * Kx, (hy + 56 + dy) * Kx], fill=OUTL, width=4 * Kx)
    op = 0.0 if not (mouth > 0.08 or shock or laugh) else (0.8 if laugh else max(mouth, 0.7 if shock else 0))
    if op > 0:
        E(hx - 22, hy + 74, hx + 22, hy + 84 + 40 * op, fill=(150, 40, 70), outline=OUTL, width=5)
        E(hx - 12, hy + 74 + 26 * op, hx + 12, hy + 84 + 38 * op, fill=(255, 120, 150))
    else:
        d.arc([(hx - 26) * Kx, (hy + 58) * Kx, (hx) * Kx, (hy + 86) * Kx], 20, 160, fill=OUTL, width=5 * Kx)
        d.arc([(hx) * Kx, (hy + 58) * Kx, (hx + 26) * Kx, (hy + 86) * Kx], 20, 160, fill=OUTL, width=5 * Kx)
    if arm_l > 90: armf((cx - 105 + sway, 520 + by), arm_l, -1)
    if arm > 90: armf((cx + 105 + sway, 520 + by), arm, 1)
    return L.resize((max(2, int(CLV_LW * s)), max(2, int(CLV_LH * s))), Image.LANCZOS)

def clover(img, x, base, s=0.55, t=0.0, mirror=False, tilt=0.0, hop=0.0, **kw):
    """paste Clover with feet at (x, base). hop>0 = bouncy bunny hops (feet leave the ground)."""
    L = clover_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    up = hop * 90 * s / 0.55 * abs(math.sin(t * 7)) if hop > 0 else 0.0
    if abs(tilt) > 0.1: L = L.rotate(tilt, resample=Image.BICUBIC, center=(L.width / 2, L.height * 0.97))
    img.paste(L, (int(x - L.width / 2), int(base - L.height - up)), L)
    return L

def clover_head_y(s, base): return base - 500 * s

def thump_sfx(mix, st, amp=0.35, n=2):
    """Clover's signature: 'THUMP THUMP!' — two deep floor thumps + a springy boing."""
    for k in range(n):
        mix.thud(st + k * 0.28, amp); mix.kick(st + k * 0.28, amp * 0.8)
    mix.boing(st + n * 0.28 + 0.05, amp * 0.5)

def clover_sticker(img, s, x, feet, outline=14, mirror=False, t=0.0, tilt=0.0, **kw):
    """Clover with a thick white sticker outline (covers/thumbnails)."""
    from PIL import ImageFilter
    L = clover_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    if abs(tilt) > 0.1: L = L.rotate(tilt, expand=True, resample=Image.BICUBIC)
    m = Image.fromarray(np.array(L)[:, :, 3]).filter(ImageFilter.MaxFilter(outline * 2 + 1))
    W2 = Image.new("RGBA", L.size, (255, 255, 255, 0)); W2.putalpha(m)
    pos = (int(x - L.width / 2), int(feet - L.height)); img.paste(W2, pos, W2); img.paste(L, pos, L)

# ---------------- Ellie the Elephant (new friend 2026-12-14) ----------------
# Chubby baby elephant: SKY-BLUE body, lighter belly, HUGE round ears with pink insides that flap, a long bendy trunk
# (curled down / raised up to trumpet), a YELLOW bow with white polka dots on top of her head, big brown eyes with
# lashes, cream toenail dots, a little tail with a tuft. NO tusks, NO teeth. Stands on two legs like the others.
# Catchphrase / sound: "TOOT-TOOT!" (brassy two-note trumpet). Her trunk blows wind, sprays water, grabs and lifts.
# Size: s 0.6 next to Barsy at 0.62 (about the same height, much rounder).
ELL_BL = (140, 195, 240); ELL_BL2 = (108, 162, 215); ELL_BE = (196, 228, 250); ELL_PK = (255, 165, 195)
ELL_YL = (255, 205, 50); ELL_NAIL = (255, 246, 225)
ELL_LW, ELL_LH = 680, 820
_ELL_CX, _ELL_HY = 300, 300

def _catmull(pts, n=10):
    out = []
    P = [pts[0]] + list(pts) + [pts[-1]]
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(n):
            u = k / n; u2, u3 = u * u, u * u * u
            out.append(tuple(0.5 * (2 * p1[j] + (-p0[j] + p2[j]) * u + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * u2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * u3) for j in (0, 1)))
    out.append(pts[-1]); return out

def ellie_trunk_pts(trunk=0.0, t=0.0, wig=1.0, point=0.0):
    """trunk centre-line in LAYER coords (unscaled). trunk 0 = hangs down with a curl, 1 = raised straight up (trumpet);
    point 0..1 = stretched FORWARD (to her left side of the picture = +x) to blow / spray / grab."""
    cx, hy = _ELL_CX, _ELL_HY
    down = [(cx, hy + 30), (cx + 4, hy + 110), (cx + 10, hy + 190), (cx + 44, hy + 236), (cx + 84, hy + 212)]
    up = [(cx, hy + 30), (cx - 4, hy - 50), (cx - 18, hy - 130), (cx - 40, hy - 205), (cx - 90, hy - 245)]
    fwd = [(cx, hy + 30), (cx + 20, hy + 110), (cx + 90, hy + 150), (cx + 170, hy + 145), (cx + 240, hy + 120)]
    k = ease(clamp(trunk)); q = ease(clamp(point)); out = []
    for i, (a, b, c) in enumerate(zip(down, up, fwd)):
        w = wig * 10 * math.sin(t * 4 + i) * (i / 4)
        x = a[0] + (b[0] - a[0]) * k; y = a[1] + (b[1] - a[1]) * k
        x += (c[0] - x) * q; y += (c[1] - y) * q
        out.append((x + w, y + w * 0.5))
    return out

def ellie_layer(s=1.0, t=0.0, mouth=0.0, laugh=False, blink=False, look=(0, 0), arm=30, arm_l=-30, run=0.0,
                brows=0, shock=False, trunk=0.0, flap=0.0, puff=0.0, wig=1.0, point=0.0):
    """RGBA layer, feet at the bottom centre. trunk 0..1 (down..raised), flap 0..1 ear flapping strength,
    puff 0..1 cheeks puffed (blowing air)."""
    Kx = 2; L = Image.new("RGBA", (ELL_LW * Kx, ELL_LH * Kx), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    def E(x0, y0, x1, y1, **kw):
        if "width" in kw: kw["width"] = int(kw["width"] * Kx)
        d.ellipse([x0 * Kx, y0 * Kx, max(x0 + 1, x1) * Kx, max(y0 + 1, y1) * Kx], **kw)
    def C(x, y, r, **kw): E(x - r, y - r, x + r, y + r, **kw)
    def LN(pts, w, col):
        d.line([(x * Kx, y * Kx) for x, y in pts], fill=OUTL, width=int((w + 12) * Kx), joint="curve")
        d.line([(x * Kx, y * Kx) for x, y in pts], fill=col, width=int(w * Kx), joint="curve")
        for x, y in (pts[0], pts[-1]): C(x, y, w / 2, fill=col)
    cx = _ELL_CX; feet = 810; bob = 10 * abs(math.sin(t * 8)) * run; sway = 6 * math.sin(t * 8) * run
    by = -bob
    # ---- tail ----
    tw = 0.3 * math.sin(t * 5)
    tx, ty = cx - 175 + sway, 600 + by
    tip = (tx - 34 * math.cos(tw), ty + 44 + 16 * math.sin(tw))
    LN([(tx + 20, ty - 10), tip], 12, ELL_BL)
    for j in range(3): C(tip[0] - 8 + j * 8, tip[1] + 8 + (j % 2) * 5, 10, fill=(95, 120, 170))
    # ---- legs ----
    for k, sx in enumerate((-1, 1)):
        ph = math.sin(t * 8 + k * math.pi) if run > 0 else 0.0
        lift = 30 * max(0, ph) * run
        lx = cx + sx * 85 + sway + 12 * ph * run; top = 640 + by; bot = feet - lift
        d.rounded_rectangle([(lx - 56) * Kx, top * Kx, (lx + 56) * Kx, bot * Kx], radius=40 * Kx, fill=ELL_BL, outline=OUTL, width=6 * Kx)
        for j in (-1, 0, 1): E(lx + j * 30 - 12, bot - 26, lx + j * 30 + 12, bot - 8, fill=ELL_NAIL, outline=OUTL, width=3)
    # ---- arms (back) ----
    def armf(sh, ang, sx):
        a = math.radians(ang); Lr = 115
        tp = (sh[0] + sx * Lr * math.sin(a), sh[1] + Lr * math.cos(a))
        LN([sh, tp], 50, ELL_BL); C(tp[0], tp[1], 30, fill=ELL_BL, outline=OUTL, width=5)
        for j in (-1, 0, 1): C(tp[0] + j * 14, tp[1] + 18, 6, fill=ELL_NAIL)
    # ---- body ----
    E(cx - 175 + sway, 420 + by, cx + 175 + sway, 735 + by, fill=ELL_BL, outline=OUTL, width=6)
    E(cx - 110 + sway, 480 + by, cx + 110 + sway, 715 + by, fill=ELL_BE)
    if arm_l <= 90: armf((cx - 140 + sway, 500 + by), -arm_l if arm_l < 0 else arm_l, -1)
    if arm <= 90: armf((cx + 140 + sway, 500 + by), abs(arm), 1)
    # ---- ears (flap) ----
    hx = cx + sway * 0.6 + 3 * math.sin(t * 2.0); hy = _ELL_HY + by
    for k, sx in enumerate((-1, 1)):
        f = 1.0 - 0.38 * flap * (0.5 + 0.5 * math.sin(t * 14 + k * 0.6))
        ex, ey = hx + sx * (150 + 20 * f), hy - 10
        rx, ry = 118 * f, 135
        E(ex - rx, ey - ry, ex + rx, ey + ry, fill=ELL_BL, outline=OUTL, width=6)
        E(ex - rx * 0.68 + sx * 8, ey - ry * 0.72, ex + rx * 0.68 + sx * 8, ey + ry * 0.72, fill=ELL_PK)
    # ---- head ----
    E(hx - 158, hy - 145, hx + 158, hy + 140, fill=ELL_BL, outline=OUTL, width=6)
    # ---- bow on top ----
    bx, byy = hx + 55, hy - 140; wob = 0.08 * math.sin(t * 3)
    for sx in (-1, 1):
        pts = [(bx, byy), (bx + sx * 70, byy - 48 + sx * 6 * wob * 10), (bx + sx * 78, byy + 34), ]
        d.polygon([(x * Kx, y * Kx) for x, y in pts], fill=ELL_YL)
        d.line([(x * Kx, y * Kx) for x, y in pts + pts[:1]], fill=OUTL, width=6 * Kx, joint="curve")
        for (dx, dy) in ((40, -14), (58, 14), (30, 10)): C(bx + sx * dx, byy + dy, 7, fill=(255, 255, 255))
    C(bx, byy, 20, fill=ELL_YL, outline=OUTL, width=5)
    # ---- cheeks (puff) ----
    for sx in (-1, 1):
        r = 30 + 34 * puff
        E(hx + sx * 95 - r, hy + 60 - r * 0.7, hx + sx * 95 + r, hy + 60 + r * 0.7, fill=ELL_BL if puff > 0.2 else None, outline=OUTL if puff > 0.2 else None, width=5)
    bl = Image.new("RGBA", L.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(bl)
    for sx in (-1, 1): bd.ellipse([(hx + sx * 100 - 30) * Kx, (hy + 52) * Kx, (hx + sx * 100 + 30) * Kx, (hy + 84) * Kx], fill=(255, 90, 140, 115))
    L.alpha_composite(bl); d = ImageDraw.Draw(L)
    # ---- mouth (left of the trunk; no teeth) ----
    mx, my = hx - 58, hy + 100
    op = 0.0 if not (mouth > 0.08 or shock or laugh) else (0.85 if laugh else max(mouth, 0.7 if shock else 0))
    if op > 0:
        E(mx - 26, my - 6, mx + 26, my + 10 + 40 * op, fill=(150, 40, 70), outline=OUTL, width=5)
        E(mx - 14, my + 10 + 18 * op, mx + 14, my + 8 + 38 * op, fill=(255, 120, 150))
    else:
        d.arc([(mx - 30) * Kx, (my - 20) * Kx, (mx + 26) * Kx, (my + 16) * Kx], 20, 150, fill=OUTL, width=6 * Kx)
    # ---- trunk ----
    tp_ = ellie_trunk_pts(trunk, t, wig, point)
    pts = [(p[0] + (hx - cx), p[1] + by) for p in _catmull(tp_, 8)]
    n = len(pts)
    for pass_ in (0, 1):
        for i, (x, y) in enumerate(pts):
            r = 36 - 14 * i / (n - 1)
            C(x, y, r + (6 if pass_ == 0 else 0), fill=OUTL if pass_ == 0 else ELL_BL)
    for i in range(6, n - 4, 6):
        x, y = pts[i]; x2, y2 = pts[i + 1]; ang = math.atan2(y2 - y, x2 - x) + math.pi / 2; r = 28 - 12 * i / (n - 1)
        d.line([((x - r * 0.8 * math.cos(ang)) * Kx, (y - r * 0.8 * math.sin(ang)) * Kx), ((x + r * 0.8 * math.cos(ang)) * Kx, (y + r * 0.8 * math.sin(ang)) * Kx)], fill=ELL_BL2, width=4 * Kx)
    x, y = pts[-1]; C(x, y, 15, fill=(90, 120, 170), outline=OUTL, width=4); C(x, y, 7, fill=(50, 60, 90))
    # ---- eyes ----
    lx_, ly_ = look
    for sx in (-1, 1):
        ex, ey = hx + sx * 64, hy - 20
        if laugh:
            d.arc([(ex - 36) * Kx, (ey - 6) * Kx, (ex + 36) * Kx, (ey + 40) * Kx], 200, 340, fill=OUTL, width=10 * Kx)
        elif blink:
            d.arc([(ex - 36) * Kx, (ey - 24) * Kx, (ex + 36) * Kx, (ey + 20) * Kx], 20, 160, fill=OUTL, width=9 * Kx)
        else:
            rr = 1.18 if shock else 1.0
            E(ex - 44 * rr, ey - 52 * rr, ex + 44 * rr, ey + 52 * rr, fill=(255, 255, 255), outline=OUTL, width=5)
            E(ex - 30 + lx_, ey - 30 + ly_, ex + 30 + lx_, ey + 42 + ly_, fill=(120, 75, 45))
            E(ex - 19 + lx_, ey - 14 + ly_, ex + 19 + lx_, ey + 34 + ly_, fill=(30, 22, 20))
            C(ex + 10 + lx_, ey - 8 + ly_, 12, fill=(255, 255, 255)); C(ex - 9 + lx_, ey + 22 + ly_, 5, fill=(255, 255, 255))
            for j in range(3):   # lashes
                a = math.radians(-120 + j * 30) if sx < 0 else math.radians(-60 - j * 30)
                d.line([((ex + 44 * rr * math.cos(a))) * Kx, ((ey + 52 * rr * math.sin(a))) * Kx, ((ex + 62 * rr * math.cos(a))) * Kx, ((ey + 70 * rr * math.sin(a))) * Kx], fill=OUTL, width=6 * Kx)
        lift = 22 if brows else 0
        d.arc([(ex - 32) * Kx, (ey - 104 - lift) * Kx, (ex + 32) * Kx, (ey - 74 - lift) * Kx], 200, 340, fill=OUTL, width=7 * Kx)
    if arm_l > 90: armf((cx - 140 + sway, 500 + by), arm_l, -1)
    if arm > 90: armf((cx + 140 + sway, 500 + by), arm, 1)
    return L.resize((max(2, int(ELL_LW * s)), max(2, int(ELL_LH * s))), Image.LANCZOS)

def ellie(img, x, base, s=0.6, t=0.0, mirror=False, tilt=0.0, hop=0.0, **kw):
    """paste Ellie with feet at (x, base)."""
    L = ellie_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    up = hop * 70 * s / 0.6 * abs(math.sin(t * 7)) if hop > 0 else 0.0
    if abs(tilt) > 0.1: L = L.rotate(tilt, resample=Image.BICUBIC, center=(L.width / 2, L.height * 0.97))
    img.paste(L, (int(x - L.width / 2), int(base - L.height - up)), L)
    return L

def ellie_head_y(s, base): return base - (ELL_LH - _ELL_HY) * s

def ellie_tip(x, base, s, trunk=0.0, mirror=False, t=0.0, wig=1.0, point=0.0):
    """screen position of Ellie's trunk tip (for wind / water / grabbing)."""
    px, py = ellie_trunk_pts(trunk, t, wig, point)[-1]
    dx = (px - ELL_LW / 2) * s
    return (x - dx if mirror else x + dx), base - (ELL_LH - py) * s

def toot(dur=0.42, f=520, amp=0.4, seed=1):
    """brassy elephant trumpet note (with vibrato and a breathy start)."""
    tt = _t(dur); vib = 1 + 0.025 * np.sin(2 * np.pi * 6 * tt); fr = f * vib * (1 + 0.08 * np.minimum(1, tt / 0.06))
    ph = 2 * np.pi * np.cumsum(fr) / SR
    sig = sum(np.sin(ph * h) / h ** 0.9 for h in range(1, 9))
    env = np.minimum(1, tt / 0.03) * np.minimum(1, (dur - tt) / 0.08)
    rnd = np.random.default_rng(seed); br = rnd.standard_normal(len(tt)) * np.exp(-tt * 25) * 0.3
    return amp * 0.45 * (sig + br) * env

def toot_sfx(mix, st, amp=0.35, n=2):
    """Ellie's signature: 'TOOT-TOOT!' (two rising brassy notes)."""
    for k in range(n): mix.add(st + k * 0.32, toot(0.3 if k < n - 1 else 0.5, [440, 587][k % 2] if n <= 2 else [440, 523, 587, 659][k % 4], amp, k))

def ellie_sticker(img, s, x, feet, outline=14, mirror=False, t=0.0, tilt=0.0, **kw):
    """Ellie with a thick white sticker outline (covers/thumbnails)."""
    from PIL import ImageFilter
    L = ellie_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    if abs(tilt) > 0.1: L = L.rotate(tilt, expand=True, resample=Image.BICUBIC)
    m = Image.fromarray(np.array(L)[:, :, 3]).filter(ImageFilter.MaxFilter(outline * 2 + 1))
    W2 = Image.new("RGBA", L.size, (255, 255, 255, 0)); W2.putalpha(m)
    pos = (int(x - L.width / 2), int(feet - L.height)); img.paste(W2, pos, W2); img.paste(L, pos, L)


# ---------------- Gus the Giraffe (new friend 2026-12-15) ----------------
# A friendly, slightly clumsy young giraffe: SUNNY-YELLOW body with rounded CHOCOLATE-BROWN patches, cream muzzle and
# belly, two little horns with brown knobs, leaf-shaped ears, a short brown mane, a bright MINT-GREEN BANDANA with white dots, big brown eyes.
# Stands on two legs like the others. His trick: the STRETCHY NECK (stretch 0..1 makes the neck much longer) and a long
# purple tongue (tongue 0..1) that can grab things. Catchphrase / sound: "UP, UP, UP!" with a rising slide-whistle "zoo-OOP!".
# Size: s 0.6 -> about Papa's height (taller than Barsy); fully stretched he reaches tree tops.
GUS_YL = (255, 204, 64); GUS_YL2 = (240, 180, 40); GUS_SP = (186, 108, 48); GUS_BE = (255, 238, 190)
GUS_HOOF = (105, 66, 42); GUS_GR = (52, 190, 120); GUS_TNG = (150, 90, 190)
GUS_LW, GUS_LH = 1000, 1500
_GUS_CX, _GUS_NB = 500, 1045          # neck base (layer coords)

def gus_neck_pts(stretch=0.0, t=0.0, wig=1.0, lean=0.0):
    """neck centre-line (layer coords) from the shoulders to the head centre."""
    cx, nb = _GUS_CX, _GUS_NB; Ln = 300 + 450 * clamp(stretch)
    out = []
    for i in range(6):
        f = i / 5; w = wig * 9 * math.sin(t * 3 + i * 0.8) * f
        x = cx + lean * 120 * f * f + w + 18 * f
        out.append((x, nb - Ln * f))
    return out

def gus_head_xy(stretch=0.0, t=0.0, wig=1.0, lean=0.0):
    x, y = gus_neck_pts(stretch, t, wig, lean)[-1]; return x + 6, y - 40

def _rot_ell(cx, cy, rx, ry, ang, n=28):
    ca, sa = math.cos(ang), math.sin(ang)
    return [(cx + rx * math.cos(2 * math.pi * k / n) * ca - ry * math.sin(2 * math.pi * k / n) * sa,
             cy + rx * math.cos(2 * math.pi * k / n) * sa + ry * math.sin(2 * math.pi * k / n) * ca) for k in range(n)]

def gus_layer(s=1.0, t=0.0, mouth=0.0, laugh=False, blink=False, look=(0, 0), arm=30, arm_l=-30, run=0.0,
              brows=0, shock=False, stretch=0.0, wig=1.0, lean=0.0, tongue=0.0):
    Kx = 2; L = Image.new("RGBA", (GUS_LW * Kx, GUS_LH * Kx), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    def E(x0, y0, x1, y1, **kw):
        if "width" in kw: kw["width"] = int(kw["width"] * Kx)
        d.ellipse([x0 * Kx, y0 * Kx, max(x0 + 1, x1) * Kx, max(y0 + 1, y1) * Kx], **kw)
    def C(x, y, r, **kw): E(x - r, y - r, x + r, y + r, **kw)
    def P(pts, **kw):
        if "width" in kw: kw["width"] = int(kw["width"] * Kx)
        d.polygon([(x * Kx, y * Kx) for x, y in pts], **kw)
    def LN(pts, w, col, ow=12):
        d.line([(x * Kx, y * Kx) for x, y in pts], fill=OUTL, width=int((w + ow) * Kx), joint="curve")
        for x, y in (pts[0], pts[-1]): C(x, y, (w + ow) / 2, fill=OUTL)
        d.line([(x * Kx, y * Kx) for x, y in pts], fill=col, width=int(w * Kx), joint="curve")
        for x, y in (pts[0], pts[-1]): C(x, y, w / 2, fill=col)
    cx = _GUS_CX; feet = 1490; bob = 12 * abs(math.sin(t * 8)) * run; sway = 6 * math.sin(t * 8) * run; by = -bob
    # ---- tail ----
    tw = 0.35 * math.sin(t * 4)
    tx, ty = cx - 130 + sway, 1180 + by; tip = (tx - 60 * math.cos(tw) - 10, ty + 70 + 20 * math.sin(tw))
    LN([(tx + 20, ty - 10), tip], 12, GUS_YL)
    P(_rot_ell(tip[0] - 4, tip[1] + 16, 14, 26, tw), fill=GUS_HOOF)
    # ---- legs ----
    for k, sx in enumerate((-1, 1)):
        ph = math.sin(t * 8 + k * math.pi) if run > 0 else 0.0
        lift = 36 * max(0, ph) * run; lx = cx + sx * 68 + sway + 16 * ph * run; top = 1290 + by; bot = feet - lift
        d.rounded_rectangle([(lx - 40) * Kx, top * Kx, (lx + 40) * Kx, bot * Kx], radius=26 * Kx, fill=GUS_YL, outline=OUTL, width=6 * Kx)
        C(lx - 6, top + 70, 16, fill=GUS_SP)
        d.rounded_rectangle([(lx - 44) * Kx, (bot - 50) * Kx, (lx + 44) * Kx, bot * Kx], radius=16 * Kx, fill=GUS_HOOF, outline=OUTL, width=6 * Kx)
    # ---- arms ----
    def armf(sh, ang, sx):
        a = math.radians(ang); Lr = 150
        tp = (sh[0] + sx * Lr * math.sin(a), sh[1] + Lr * math.cos(a))
        LN([sh, tp], 40, GUS_YL); C(tp[0], tp[1], 26, fill=GUS_HOOF, outline=OUTL, width=5)
    # ---- body ----
    E(cx - 150 + sway, 1000 + by, cx + 150 + sway, 1335 + by, fill=GUS_YL, outline=OUTL, width=6)
    E(cx - 92 + sway, 1060 + by, cx + 92 + sway, 1318 + by, fill=GUS_BE)
    for (dx, dy, r) in ((-118, 1120, 26), (-112, 1220, 20), (118, 1150, 24), (112, 1250, 18)):
        P(_rot_ell(cx + dx + sway, dy + by, r, r * 0.8, 0.4 * dx / 100), fill=GUS_SP)
    if arm_l <= 90: armf((cx - 120 + sway, 1075 + by), -arm_l if arm_l < 0 else arm_l, -1)
    if arm <= 90: armf((cx + 120 + sway, 1075 + by), abs(arm), 1)
    # ---- neck ----
    npts = [(x + sway, y + by) for x, y in _catmull(gus_neck_pts(stretch, t, wig, lean), 10)]; n = len(npts)
    for i, (x, y) in enumerate(npts[::2]):   # mane bumps (back = left side)
        if 0.12 < i / (n / 2) < 0.95: C(x - 44, y, 16, fill=GUS_HOOF, outline=OUTL, width=4)
    for pass_ in (0, 1):
        for i, (x, y) in enumerate(npts):
            r = 54 - 12 * i / (n - 1); C(x, y, r + (6 if pass_ == 0 else 0), fill=OUTL if pass_ == 0 else GUS_YL)
    sp = [0.18, 0.34, 0.5, 0.66, 0.82]
    for j, f in enumerate(sp):
        i = int(f * (n - 1)); x, y = npts[i]; r = 50 - 12 * f
        P(_rot_ell(x + (-1) ** j * r * 0.35, y, r * 0.42, r * 0.36, 0.3 * (-1) ** j), fill=GUS_SP)
    # ---- green bandana (neckerchief) ----
    bx, byy = cx + sway + 4, _GUS_NB - 30 + by; wob = 5 * math.sin(t * 3)
    E(bx - 70, byy - 22, bx + 70, byy + 24, fill=GUS_GR, outline=OUTL, width=5)
    P([(bx - 62, byy + 4), (bx + 62, byy + 4), (bx + 6 + wob, byy + 96)], fill=GUS_GR, outline=OUTL, width=5)
    for (dx, dy) in ((-30, 22), (24, 20), (0, 52), (-4, 0), (40, -2), (-46, -4)): C(bx + dx + (wob * dy / 96 if dy > 10 else 0), byy + dy, 7, fill=(255, 255, 255))
    # ---- head ----
    hx, hy = npts[-1][0] + 6, npts[-1][1] - 40; Z = 1.28
    for sx in (-1, 1):   # horns
        x0, y0 = hx + sx * 42 * Z, hy - 90 * Z; x1, y1 = hx + sx * 56 * Z, hy - 162 * Z
        LN([(x0, y0), (x1, y1)], 18, GUS_YL, 10); C(x1, y1, 22 * Z, fill=GUS_HOOF, outline=OUTL, width=5)
    for sx in (-1, 1):   # ears
        ang = sx * (0.35 + 0.15 * math.sin(t * 2.5 + sx))
        P(_rot_ell(hx + sx * 138 * Z, hy - 40 * Z, 62 * Z, 26 * Z, ang), fill=GUS_YL, outline=OUTL, width=6)
        P(_rot_ell(hx + sx * 140 * Z, hy - 40 * Z, 40 * Z, 12 * Z, ang), fill=(255, 175, 160))
    E(hx - 120 * Z, hy - 115 * Z, hx + 120 * Z, hy + 80 * Z, fill=GUS_YL, outline=OUTL, width=6)
    P(_rot_ell(hx - 4 * Z, hy - 82 * Z, 30 * Z, 18 * Z, 0.2), fill=GUS_SP)
    mx0, my0 = hx + 10 * Z, hy + 62 * Z
    E(mx0 - 98 * Z, my0 - 60 * Z, mx0 + 98 * Z, my0 + 66 * Z, fill=GUS_BE, outline=OUTL, width=6)
    for sx in (-1, 1): P(_rot_ell(mx0 + sx * 36 * Z, my0 - 24 * Z, 10 * Z, 15 * Z, sx * 0.4), fill=(120, 80, 60))
    bl = Image.new("RGBA", L.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(bl)
    for sx in (-1, 1): bd.ellipse([(hx + sx * 92 * Z - 28) * Kx, (hy + 6 * Z) * Kx, (hx + sx * 92 * Z + 28) * Kx, (hy + 36 * Z) * Kx], fill=(255, 100, 120, 110))
    L.alpha_composite(bl); d = ImageDraw.Draw(L)
    # ---- mouth (no teeth) / tongue ----
    mx, my = mx0, my0 + 22 * Z
    op = 0.0 if not (mouth > 0.08 or shock or laugh or tongue > 0.05) else (0.85 if laugh else max(mouth, 0.7 if shock else 0, 0.6 if tongue > 0.05 else 0))
    if op > 0:
        E(mx - 40 * Z, my - 8 * Z, mx + 40 * Z, my + 6 * Z + 34 * op, fill=(150, 40, 70), outline=OUTL, width=5)
        E(mx - 22 * Z, my + 6 * Z + 14 * op, mx + 22 * Z, my + 4 * Z + 32 * op, fill=(255, 120, 150))
    else:
        d.arc([(mx - 46 * Z) * Kx, (my - 34 * Z) * Kx, (mx + 46 * Z) * Kx, (my + 14 * Z) * Kx], 25, 155, fill=OUTL, width=6 * Kx)
    if tongue > 0.05:
        Lt = (40 + 220 * ease(clamp(tongue))) * Z; tp = [(mx + 10 * Z, my + 12 * Z), (mx + Lt * 0.5, my + 30 * Z + 10 * math.sin(t * 9)), (mx + Lt, my + 6 * Z + 16 * math.sin(t * 7))]
        LN(tp, 30, GUS_TNG, 10)
    # ---- eyes ----
    lx_, ly_ = look
    for sx in (-1, 1):
        ex, ey = hx + sx * 52 * Z + 4, hy - 34 * Z
        if laugh:
            d.arc([(ex - 32 * Z) * Kx, (ey - 6 * Z) * Kx, (ex + 32 * Z) * Kx, (ey + 36 * Z) * Kx], 200, 340, fill=OUTL, width=10 * Kx)
        elif blink:
            d.arc([(ex - 32 * Z) * Kx, (ey - 22 * Z) * Kx, (ex + 32 * Z) * Kx, (ey + 18 * Z) * Kx], 20, 160, fill=OUTL, width=9 * Kx)
        else:
            rr = (1.18 if shock else 1.0) * Z
            E(ex - 38 * rr, ey - 46 * rr, ex + 38 * rr, ey + 46 * rr, fill=(255, 255, 255), outline=OUTL, width=5)
            E(ex - 26 * Z + lx_, ey - 26 * Z + ly_, ex + 26 * Z + lx_, ey + 36 * Z + ly_, fill=(125, 80, 40))
            E(ex - 16 * Z + lx_, ey - 12 * Z + ly_, ex + 16 * Z + lx_, ey + 30 * Z + ly_, fill=(30, 22, 20))
            C(ex + 9 * Z + lx_, ey - 6 * Z + ly_, 10, fill=(255, 255, 255)); C(ex - 8 * Z + lx_, ey + 20 * Z + ly_, 4, fill=(255, 255, 255))
        lift = (20 if brows else 0) * Z
        d.arc([(ex - 30 * Z) * Kx, (ey - 92 * Z - lift) * Kx, (ex + 30 * Z) * Kx, (ey - 64 * Z - lift) * Kx], 200, 340, fill=OUTL, width=7 * Kx)
    if arm_l > 90: armf((cx - 120 + sway, 1075 + by), arm_l, -1)
    if arm > 90: armf((cx + 120 + sway, 1075 + by), arm, 1)
    return L.resize((max(2, int(GUS_LW * s)), max(2, int(GUS_LH * s))), Image.LANCZOS)

def gus(img, x, base, s=0.6, t=0.0, mirror=False, tilt=0.0, hop=0.0, **kw):
    """paste Gus with feet at (x, base)."""
    L = gus_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    up = hop * 70 * s / 0.6 * abs(math.sin(t * 7)) if hop > 0 else 0.0
    if abs(tilt) > 0.1: L = L.rotate(tilt, resample=Image.BICUBIC, center=(L.width / 2, L.height * 0.97))
    img.paste(L, (int(x - L.width / 2), int(base - L.height - up)), L)
    return L

def gus_head(x, base, s, stretch=0.0, mirror=False, t=0.0, wig=1.0, lean=0.0):
    """screen position of Gus's head centre."""
    px, py = gus_head_xy(stretch, t, wig, lean); dx = (px - GUS_LW / 2) * s
    return (x - dx if mirror else x + dx), base - (GUS_LH - 10 - py) * s

def gus_head_top(x, base, s, stretch=0.0, mirror=False, t=0.0, wig=1.0, lean=0.0):
    hx, hy = gus_head(x, base, s, stretch, mirror, t, wig, lean); return hx, hy - 190 * 1.28 * s

def gus_tongue_tip(x, base, s, stretch=0.0, mirror=False, t=0.0, wig=1.0, lean=0.0, tongue=1.0):
    hx, hy = gus_head(x, base, s, stretch, mirror, t, wig, lean)
    dx = (10 + 40 + 220 * ease(clamp(tongue))) * 1.28 * s
    return (hx - dx if mirror else hx + dx), hy + 90 * 1.28 * s

def zoop(dur=0.55, up=True, amp=0.3):
    """Gus's stretchy-neck slide whistle."""
    return whistle_slide(380, 1500, dur, amp) if up else whistle_slide(1500, 380, dur, amp)

def zoop_sfx(mix, st, amp=0.28, up=True):
    """'UP, UP, UP!' rising steps + zoo-OOP."""
    for k in range(3): mix.add(st + k * 0.22, whistle_slide(500 + 180 * k, 620 + 180 * k, 0.16, amp * 0.6) if up else whistle_slide(900 - 180 * k, 780 - 180 * k, 0.16, amp * 0.6))
    mix.add(st + 0.66, zoop(0.5, up, amp))

def gus_sticker(img, s, x, feet, outline=14, mirror=False, t=0.0, tilt=0.0, **kw):
    """Gus with a thick white sticker outline (covers/thumbnails)."""
    from PIL import ImageFilter
    L = gus_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    if abs(tilt) > 0.1: L = L.rotate(tilt, expand=True, resample=Image.BICUBIC)
    bb = L.getbbox()
    if bb: L = L.crop((0, bb[1], L.width, L.height))
    m = Image.fromarray(np.array(L)[:, :, 3]).filter(ImageFilter.MaxFilter(outline * 2 + 1))
    W2 = Image.new("RGBA", L.size, (255, 255, 255, 0)); W2.putalpha(m)
    pos = (int(x - L.width / 2), int(feet - L.height)); img.paste(W2, pos, W2); img.paste(L, pos, L)


# ---------------- SUPER HOOK (2026-12-14: the user asked for much more gripping first 2 seconds) ----------------
# Used by teaser_kit (Shorts) and story_kit.hook_ui (long videos): frame-0 white FLASH, comic SPEED LINES around the
# action, a giant exploding WORD in a starburst, and a REACTION sticker (Barsy pops up shouting "WHAT?!").
def hook_flash(img, t, box=None, dur=0.12):
    if t >= dur: return img
    a = 0.75 * (1 - t / dur); x0, y0, x1, y1 = box or (0, 0, img.width, img.height)
    reg = img.crop((x0, y0, x1, y1)); reg = Image.blend(reg, Image.new("RGB", reg.size, (255, 255, 255)), a); img.paste(reg, (x0, y0)); return img

def speed_lines(d, t, box, cx, cy, until=1.1, n=34, seed=5):
    """radial comic speed lines from the edges of box toward (cx, cy), fading out by `until`."""
    if t >= until: return
    k = 1 - t / until; x0, y0, x1, y1 = box; rnd = random.Random(seed + int(t * 15))
    R = math.hypot(x1 - x0, y1 - y0) / 2
    for j in range(n):
        a = j / n * 2 * math.pi + rnd.uniform(-0.06, 0.06); r0 = R * rnd.uniform(0.5, 0.7); w = rnd.uniform(12, 30) * k
        p0 = (cx + r0 * math.cos(a), cy + r0 * math.sin(a)); p1 = (cx + R * 1.3 * math.cos(a), cy + R * 1.3 * math.sin(a))
        pa = (p1[0] - w * math.sin(a), p1[1] + w * math.cos(a)); pb = (p1[0] + w * math.sin(a), p1[1] - w * math.cos(a))
        d.polygon([p0, pa, pb], fill=(255, 255, 255), outline=(70, 60, 90))

def hook_burst(d, x, y, word, col, tt, size=150, out_at=1.5):
    """giant word exploding in a yellow starburst: pops at tt=0, wobbles, flies up + shrinks after out_at."""
    if tt < 0 or tt > out_at + 0.35: return
    s = pop(tt, 0.18) * (1 + 0.05 * math.sin(tt * 14)); fly = clamp((tt - out_at) / 0.35); y -= 300 * fly * fly; s *= 1 - fly
    if s <= 0.05: return
    f = B.font(int(size * s)); w = d.textlength(word, font=f); R = (w / 2 + 70 * s)
    pts = [(x + (R if j % 2 == 0 else R * 0.72) * math.cos(j * math.pi / 12 + tt * 0.6), y + (R * 0.62 if j % 2 == 0 else R * 0.45) * math.sin(j * math.pi / 12 + tt * 0.6)) for j in range(24)]
    d.polygon(pts, fill=(255, 225, 60), outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=max(3, int(8 * s)))
    B.big_text(d, (x, y), word, int(size * s), col, 1.0)

def react(img, tt, x, feet, txt="WHAT?!", s=0.32, kind="kid", t_out=1.9, bub=0.8):
    """reaction sticker: the character pops up from below (shocked, arms up) with a speech bubble, slides away at t_out."""
    if tt < 0 or tt > t_out + 0.3: return img
    up = ease(clamp(tt / 0.2)) * (1 - ease(clamp((tt - t_out) / 0.3)))
    L = B.char_layer(kind, s, mouth=1.0, brows=1, arm=175, arm_l=-175, look=(0, -14))
    from PIL import ImageFilter
    m = Image.fromarray(np.array(L)[:, :, 3]).filter(ImageFilter.MaxFilter(21)); W2 = Image.new("RGBA", L.size, (255, 255, 255, 0)); W2.putalpha(m)
    y = feet + (1 - up) * L.height + 6 * math.sin(tt * 30) * (tt < 0.8)
    pos = (int(x - L.width / 2), int(y - L.height)); img.paste(W2, pos, W2); img.paste(L, pos, L)
    if up > 0.6: B.bubble(ImageDraw.Draw(img), x + L.width * 0.95, y - L.height * 0.72, txt, (232, 52, 52), bub * pop(tt - 0.15, 0.2))
    return img

def hook_sfx2(mix, t0=0.0):
    """sound of the super hook: big hit + whoosh at 0, boing + 'wow' at 0.5."""
    hit(mix, t0, 0.95); mix.add(t0, whoosh(0.45, 0.5, True, seed=33)); mix.kick(t0, 0.6)
    mix.boing(t0 + 0.5, 0.55); mix.thud(t0 + 0.5, 0.4); mix.add(t0 + 0.38, B.word_wow(), 0.75, mouth="kid")


# ======================= KIP THE KANGAROO (friend of 2026-12-16) =======================
# Caramel kangaroo kid, cream belly with a big POUCH (things pop out of it!), tall ears with pink insides, a TEAL sweatband
# with a yellow star on the forehead, huge springy feet, thick tail.  Super hops: "BOING-BOING!"  Catchphrase "Hop, hop, HOORAY!"
KIP_CA = (214, 140, 78); KIP_CA2 = (186, 112, 58); KIP_CR = (252, 228, 186); KIP_TE = (30, 185, 175); KIP_PK = (255, 160, 170)
KIP_LW, KIP_LH = 900, 1300
_KIP_CX, _KIP_FT = 450, 1290

def kip_layer(s=1.0, t=0.0, mouth=0.0, laugh=False, blink=False, look=(0, 0), arm=30, arm_l=-30, run=0.0,
              brows=0, shock=False, crouch=0.0, ears=0.0, pouch=0.0):
    """crouch 0..1 = knees bent before a jump; ears 0..1 = ears flop back; pouch 0..1 = pouch pulled open."""
    Kx = 2; L = Image.new("RGBA", (KIP_LW * Kx, KIP_LH * Kx), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    def E(x0, y0, x1, y1, **kw):
        if "width" in kw: kw["width"] = int(kw["width"] * Kx)
        d.ellipse([x0 * Kx, y0 * Kx, max(x0 + 1, x1) * Kx, max(y0 + 1, y1) * Kx], **kw)
    def C(x, y, r, **kw): E(x - r, y - r, x + r, y + r, **kw)
    def P(pts, **kw):
        if "width" in kw: kw["width"] = int(kw["width"] * Kx)
        d.polygon([(x * Kx, y * Kx) for x, y in pts], **kw)
    def LN(pts, w, col, ow=12):
        d.line([(x * Kx, y * Kx) for x, y in pts], fill=OUTL, width=int((w + ow) * Kx), joint="curve")
        for x, y in (pts[0], pts[-1]): C(x, y, (w + ow) / 2, fill=OUTL)
        d.line([(x * Kx, y * Kx) for x, y in pts], fill=col, width=int(w * Kx), joint="curve")
        for x, y in (pts[0], pts[-1]): C(x, y, w / 2, fill=col)
    cx = _KIP_CX; ft = _KIP_FT; cr = clamp(crouch)
    bob = 14 * abs(math.sin(t * 8)) * run; by = -bob + 70 * cr
    # ---- tail (behind, to the left) ----
    tw = 0.12 * math.sin(t * 3)
    tp = [(cx - 60, 1030 + by), (cx - 190, 1150 + by * 0.5), (cx - 300, 1230), (cx - 360 - 20 * tw * 10, 1200 - 30 * tw * 10)]
    pts = _catmull(tp, 8)
    for pass_ in (0, 1):
        for i, (x, y) in enumerate(pts):
            r = 46 - 30 * i / (len(pts) - 1); C(x, y, r + (6 if pass_ == 0 else 0), fill=OUTL if pass_ == 0 else KIP_CA)
    # ---- big feet + legs ----
    for k, sx in enumerate((-1, 1)):
        ph = math.sin(t * 8 + k * math.pi) if run > 0 else 0.0; lift = 30 * max(0, ph) * run
        fx = cx + sx * (95 + 30 * cr); fy = ft - lift
        E(fx - 70 + sx * 40, fy - 56, fx + 70 + sx * 40, fy, fill=KIP_CA2, outline=OUTL, width=6)
        for j in range(3): C(fx + sx * 75 + (j - 1) * 24, fy - 14, 8, fill=KIP_CR)
        E(fx - 82, 900 + by, fx + 82, fy - 30, fill=KIP_CA, outline=OUTL, width=6)       # thigh
    # ---- body ----
    E(cx - 165, 600 + by, cx + 165, 1110 + by, fill=KIP_CA, outline=OUTL, width=6)
    E(cx - 112, 660 + by, cx + 112, 1090 + by, fill=KIP_CR)
    # pouch
    po = clamp(pouch); py0 = 920 + by
    d.chord([(cx - 104) * Kx, (py0 - 60 - 40 * po) * Kx, (cx + 104) * Kx, (py0 + 150) * Kx], 0, 180, fill=(240, 205, 160), outline=OUTL, width=5 * Kx)
    if po > 0.05: E(cx - 96, py0 - 20 - 40 * po, cx + 96, py0 + 26, fill=(120, 70, 40))
    d.arc([(cx - 104) * Kx, (py0 - 40 - 40 * po) * Kx, (cx + 104) * Kx, (py0 + 40) * Kx], 180, 360, fill=OUTL, width=6 * Kx)
    # ---- arms ----
    def armf(sh, ang, sx):
        a = math.radians(ang); Lr = 140
        tp_ = (sh[0] + sx * Lr * math.sin(a), sh[1] + Lr * math.cos(a))
        LN([sh, tp_], 40, KIP_CA); C(tp_[0], tp_[1], 26, fill=KIP_CA2, outline=OUTL, width=5)
    if arm_l <= 90: armf((cx - 130, 700 + by), -arm_l if arm_l < 0 else arm_l, -1)
    if arm <= 90: armf((cx + 130, 700 + by), abs(arm), 1)
    # ---- head ----
    hx, hy = cx + 4, 440 + by
    for sx in (-1, 1):   # tall ears
        ang = sx * (0.18 + 0.9 * clamp(ears) + 0.06 * math.sin(t * 2.6 + sx))
        P(_rot_ell(hx + sx * 82 + sx * 120 * math.sin(ang) * 0.6, hy - 210 + 80 * (1 - math.cos(ang)), 48, 125, ang), fill=KIP_CA, outline=OUTL, width=6)
        P(_rot_ell(hx + sx * 82 + sx * 120 * math.sin(ang) * 0.6, hy - 200 + 80 * (1 - math.cos(ang)), 26, 92, ang), fill=KIP_PK)
    E(hx - 175, hy - 150, hx + 175, hy + 165, fill=KIP_CA, outline=OUTL, width=6)
    # sweatband (a curved band across the forehead)
    band = [hx - 160, hy - 150, hx + 160, hy + 200]
    d.arc([v * Kx for v in band], 205, 335, fill=OUTL, width=58 * Kx)
    d.arc([v * Kx for v in band], 207, 333, fill=KIP_TE, width=46 * Kx)
    sxp, syp = hx, hy - 126
    P([(sxp + 30 * math.cos(-math.pi / 2 + k * math.pi / 5) * (1 if k % 2 == 0 else 0.45), syp + 30 * math.sin(-math.pi / 2 + k * math.pi / 5) * (1 if k % 2 == 0 else 0.45)) for k in range(10)], fill=(255, 215, 60), outline=OUTL, width=3)
    # muzzle
    mx0, my0 = hx, hy + 85
    E(mx0 - 105, my0 - 62, mx0 + 105, my0 + 72, fill=KIP_CR, outline=OUTL, width=6)
    E(mx0 - 36, my0 - 52, mx0 + 36, my0 - 14, fill=(80, 50, 40))
    C(mx0 - 12, my0 - 42, 8, fill=(200, 160, 140))
    bl = Image.new("RGBA", L.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(bl)
    for sx in (-1, 1): bd.ellipse([(hx + sx * 128 - 30) * Kx, (hy + 40) * Kx, (hx + sx * 128 + 30) * Kx, (hy + 76) * Kx], fill=(255, 100, 120, 110))
    L.alpha_composite(bl); d = ImageDraw.Draw(L)
    mx, my = mx0, my0 + 8
    op = 0.0 if not (mouth > 0.08 or shock or laugh) else (0.85 if laugh else max(mouth, 0.7 if shock else 0))
    if op > 0:
        E(mx - 40, my - 6, mx + 40, my + 8 + 40 * op, fill=(150, 40, 70), outline=OUTL, width=5)
        E(mx - 22, my + 8 + 16 * op, mx + 22, my + 6 + 38 * op, fill=(255, 120, 150))
    else:
        d.arc([(mx - 48) * Kx, (my - 36) * Kx, (mx + 48) * Kx, (my + 16) * Kx], 25, 155, fill=OUTL, width=6 * Kx)
    # eyes
    lx_, ly_ = look
    for sx in (-1, 1):
        ex, ey = hx + sx * 68, hy - 8
        if laugh:
            d.arc([(ex - 36) * Kx, (ey - 8) * Kx, (ex + 36) * Kx, (ey + 40) * Kx], 200, 340, fill=OUTL, width=10 * Kx)
        elif blink:
            d.arc([(ex - 36) * Kx, (ey - 24) * Kx, (ex + 36) * Kx, (ey + 20) * Kx], 20, 160, fill=OUTL, width=9 * Kx)
        else:
            rr = 1.18 if shock else 1.0
            E(ex - 46 * rr, ey - 56 * rr, ex + 46 * rr, ey + 56 * rr, fill=(255, 255, 255), outline=OUTL, width=5)
            E(ex - 32 + lx_, ey - 32 + ly_, ex + 32 + lx_, ey + 42 + ly_, fill=(70, 120, 60))
            E(ex - 20 + lx_, ey - 16 + ly_, ex + 20 + lx_, ey + 36 + ly_, fill=(25, 25, 22))
            C(ex + 11 + lx_, ey - 8 + ly_, 12, fill=(255, 255, 255)); C(ex - 10 + lx_, ey + 24 + ly_, 5, fill=(255, 255, 255))
        lift = 22 if brows == 1 else 0; sad = brows == 2
        d.arc([(ex - 34) * Kx, (ey - 112 - lift) * Kx, (ex + 34) * Kx, (ey - 80 - lift) * Kx], 200 + (20 * sx if sad else 0), 340 + (20 * sx if sad else 0), fill=OUTL, width=7 * Kx)
    if arm_l > 90: armf((cx - 130, 700 + by), arm_l, -1)
    if arm > 90: armf((cx + 130, 700 + by), arm, 1)
    return L.resize((max(2, int(KIP_LW * s)), max(2, int(KIP_LH * s))), Image.LANCZOS)

def kip(img, x, base, s=0.55, t=0.0, mirror=False, tilt=0.0, hop=0.0, **kw):
    """paste Kip with feet at (x, base); hop > 0 = automatic little bounces."""
    L = kip_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    up = hop * 90 * s / 0.55 * abs(math.sin(t * 7)) if hop > 0 else 0.0
    if abs(tilt) > 0.1: L = L.rotate(tilt, resample=Image.BICUBIC, center=(L.width / 2, L.height * 0.97))
    img.paste(L, (int(x - L.width / 2), int(base - L.height + (KIP_LH - _KIP_FT) * s - up)), L)
    return L

def kip_head_top(x, base, s, crouch=0.0):
    return x, base - (_KIP_FT - 290 - 70 * clamp(crouch)) * s

def kip_pouch(x, base, s, crouch=0.0, mirror=False):
    """screen point of the pouch opening (things pop out of here)."""
    return x + (-4 if mirror else 4) * s, base - (_KIP_FT - 880 - 70 * clamp(crouch)) * s

def kip_boing(amp=0.3):
    """Kip's springy hop sound: low-high 'boi-OING'."""
    return whistle_slide(220, 880, 0.28, amp)

def kip_boing_sfx(mix, st, amp=0.3, n=2):
    """'BOING-BOING!' - n springy hops."""
    for k in range(n): mix.add(st + k * 0.32, kip_boing(amp)); mix.boing(st + k * 0.32 + 0.02, 0.35)

def kip_sticker(img, s, x, feet, outline=14, mirror=False, t=0.0, tilt=0.0, **kw):
    """Kip with a thick white sticker outline (covers/thumbnails)."""
    from PIL import ImageFilter
    L = kip_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    if abs(tilt) > 0.1: L = L.rotate(tilt, expand=True, resample=Image.BICUBIC)
    bb = L.getbbox()
    if bb: L = L.crop((bb[0], bb[1], bb[2], bb[3]))
    m = Image.fromarray(np.array(L)[:, :, 3]).filter(ImageFilter.MaxFilter(outline * 2 + 1))
    W2 = Image.new("RGBA", L.size, (255, 255, 255, 0)); W2.putalpha(m)
    pos = (int(x - L.width / 2), int(feet - L.height)); img.paste(W2, pos, W2); img.paste(L, pos, L)


# ======================= DOTTIE THE LADYBUG (friend of 2026-12-17) =======================
# Little red ladybug girl: a round RED shell-dress with big black dots, cream belly, a dark round head with a cream face and big
# blue eyes, two curly ANTENNAE with YELLOW pom-pom tips, yellow shoes.  She can FLY on see-through wings: "Bzz-ZOOM!"
# Catchphrase "Dot, dot, ZOOM!"  Small and quick: rides on noses and hats, gets into tiny places.
DOT_RD = (230, 45, 55); DOT_RD2 = (190, 30, 45); DOT_BK = (50, 48, 66); DOT_CR = (255, 238, 210); DOT_YL = (255, 205, 40)
DOT_LW, DOT_LH = 800, 1000
_DOT_CX, _DOT_FT, _DOT_HY = 400, 980, 330

def dottie_layer(s=1.0, t=0.0, mouth=0.0, laugh=False, blink=False, look=(0, 0), arm=30, arm_l=-30, run=0.0,
                 brows=0, shock=False, fly=0.0, ant=0.0):
    """fly 0..1 = wings open + flapping, legs dangle; ant 0..1 = antennae perk up (excited)."""
    Kx = 2; L = Image.new("RGBA", (DOT_LW * Kx, DOT_LH * Kx), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    def E(x0, y0, x1, y1, **kw):
        if "width" in kw: kw["width"] = int(kw["width"] * Kx)
        d.ellipse([x0 * Kx, y0 * Kx, max(x0 + 1, x1) * Kx, max(y0 + 1, y1) * Kx], **kw)
    def C(x, y, r, **kw): E(x - r, y - r, x + r, y + r, **kw)
    def P(pts, **kw):
        if "width" in kw: kw["width"] = int(kw["width"] * Kx)
        d.polygon([(x * Kx, y * Kx) for x, y in pts], **kw)
    def LN(pts, w, col, ow=12):
        d.line([(x * Kx, y * Kx) for x, y in pts], fill=OUTL, width=int((w + ow) * Kx), joint="curve")
        for x, y in (pts[0], pts[-1]): C(x, y, (w + ow) / 2, fill=OUTL)
        d.line([(x * Kx, y * Kx) for x, y in pts], fill=col, width=int(w * Kx), joint="curve")
        for x, y in (pts[0], pts[-1]): C(x, y, w / 2, fill=col)
    cx, ft = _DOT_CX, _DOT_FT; fl = clamp(fly)
    bob = 12 * abs(math.sin(t * 9)) * run + 10 * math.sin(t * 6) * fl; by = -bob
    # ---- wings (behind) ----
    if fl > 0.02:
        wl = Image.new("RGBA", L.size, (0, 0, 0, 0)); wd = ImageDraw.Draw(wl)
        flap = math.sin(t * 40)
        for sx in (-1, 1):
            for k, (ang0, rx, ry) in enumerate(((-0.55, 120, 210), (-0.15, 95, 160))):
                ang = sx * (ang0 - 0.35 * flap) * fl
                cxw, cyw = cx + sx * (150 + 130 * fl), 520 + by - 40 * k
                pts = _rot_ell(cxw, cyw, rx * (0.4 + 0.6 * fl), ry * (0.4 + 0.6 * fl), ang + sx * 0.6)
                wd.polygon([(x * Kx, y * Kx) for x, y in pts], fill=(200, 235, 255, 150), outline=(70, 110, 160, 230), width=4 * Kx)
                for j in (1, 2): wd.line([(cxw * Kx, cyw * Kx), ((cxw + sx * rx * 0.5 * j / 2) * Kx, (cyw - ry * 0.5 * j / 2) * Kx)], fill=(120, 170, 220, 150), width=3 * Kx)
        L.alpha_composite(wl); d = ImageDraw.Draw(L)
    # ---- legs + yellow shoes ----
    for k, sx in enumerate((-1, 1)):
        ph = math.sin(t * 9 + k * math.pi) if run > 0 else 0.0; lift = 26 * max(0, ph) * run
        dang = 30 * fl * math.sin(t * 7 + k)
        hip = (cx + sx * 60, 860 + by); foot = (cx + sx * 70 + dang * 0.3, ft - 40 - lift - 15 * fl + dang)
        LN([hip, foot], 34, DOT_BK)
        E(foot[0] - 52 + sx * 16, foot[1] - 14, foot[0] + 52 + sx * 16, foot[1] + 40, fill=DOT_YL, outline=OUTL, width=6)
        C(foot[0] + sx * 34, foot[1] + 6, 9, fill=(255, 250, 220))
    # ---- shell body ----
    E(cx - 215, 500 + by, cx + 215, 900 + by, fill=DOT_RD, outline=OUTL, width=6)
    P([(cx - 70, 560 + by), (cx + 70, 560 + by), (cx + 120, 880 + by), (cx - 120, 880 + by)], fill=DOT_CR)
    E(cx - 122, 820 + by, cx + 122, 896 + by, fill=DOT_CR)
    for sx in (-1, 1):
        d.line([((cx + sx * 70) * Kx, (560 + by) * Kx), ((cx + sx * 122) * Kx, (870 + by) * Kx)], fill=OUTL, width=6 * Kx)
        for (dx, dy, r) in ((150, 610, 36), (168, 745, 34), (120, 850, 24)):
            C(cx + sx * dx, dy + by, r, fill=DOT_BK)
        C(cx + sx * 150 - 10, 600 + by, 9, fill=(255, 140, 140))     # shine on the top dots
    for k in range(3): C(cx, 650 + by + 80 * k, 13, fill=DOT_BK)   # little buttons on the belly
    # ---- arms ----
    def armf(sh, ang, sx):
        a = math.radians(ang); Lr = 120
        tp_ = (sh[0] + sx * Lr * math.sin(a), sh[1] + Lr * math.cos(a))
        LN([sh, tp_], 30, DOT_BK); C(tp_[0], tp_[1], 24, fill=DOT_BK, outline=OUTL, width=5)
    if arm_l <= 90: armf((cx - 175, 600 + by), -arm_l if arm_l < 0 else arm_l, -1)
    if arm <= 90: armf((cx + 175, 600 + by), abs(arm), 1)
    # ---- antennae ----
    hx, hy = cx, _DOT_HY + by; up = clamp(ant)
    for sx in (-1, 1):
        wig = 14 * math.sin(t * 5 + sx) + 10 * up * math.sin(t * 18)
        pts = [(hx + sx * 50, hy - 120), (hx + sx * 70, hy - 195 - 20 * up), (hx + sx * (120 - 20 * up) + wig, hy - 245 - 30 * up)]
        pp = _catmull(pts, 8); d.line([(x * Kx, y * Kx) for x, y in pp], fill=OUTL, width=14 * Kx, joint="curve")
        bx, byy = pts[-1]; C(bx, byy, 36, fill=DOT_YL, outline=OUTL, width=6); C(bx - 10, byy - 12, 10, fill=(255, 245, 190))
    # ---- head ----
    E(hx - 175, hy - 150, hx + 175, hy + 165, fill=DOT_BK, outline=OUTL, width=6)
    E(hx - 145, hy - 92, hx + 145, hy + 152, fill=DOT_CR)
    bl = Image.new("RGBA", L.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(bl)
    for sx in (-1, 1): bd.ellipse([(hx + sx * 102 - 30) * Kx, (hy + 58) * Kx, (hx + sx * 102 + 30) * Kx, (hy + 92) * Kx], fill=(255, 100, 120, 120))
    L.alpha_composite(bl); d = ImageDraw.Draw(L)
    mx, my = hx, hy + 104
    op = 0.0 if not (mouth > 0.08 or shock or laugh) else (0.85 if laugh else max(mouth, 0.7 if shock else 0))
    if op > 0:
        E(mx - 36, my - 8, mx + 36, my + 4 + 36 * op, fill=(150, 40, 70), outline=OUTL, width=5)
        E(mx - 20, my + 4 + 14 * op, mx + 20, my + 2 + 34 * op, fill=(255, 120, 150))
    else:
        d.arc([(mx - 40) * Kx, (my - 34) * Kx, (mx + 40) * Kx, (my + 10) * Kx], 25, 155, fill=OUTL, width=6 * Kx)
    lx_, ly_ = look
    for sx in (-1, 1):
        ex, ey = hx + sx * 64, hy + 6
        if laugh:
            d.arc([(ex - 34) * Kx, (ey - 8) * Kx, (ex + 34) * Kx, (ey + 38) * Kx], 200, 340, fill=OUTL, width=10 * Kx)
        elif blink:
            d.arc([(ex - 34) * Kx, (ey - 22) * Kx, (ex + 34) * Kx, (ey + 18) * Kx], 20, 160, fill=OUTL, width=9 * Kx)
        else:
            rr = 1.18 if shock else 1.0
            E(ex - 44 * rr, ey - 54 * rr, ex + 44 * rr, ey + 54 * rr, fill=(255, 255, 255), outline=OUTL, width=5)
            E(ex - 30 + lx_, ey - 30 + ly_, ex + 30 + lx_, ey + 40 + ly_, fill=(60, 125, 215))
            E(ex - 18 + lx_, ey - 14 + ly_, ex + 18 + lx_, ey + 34 + ly_, fill=(25, 25, 30))
            C(ex + 10 + lx_, ey - 6 + ly_, 11, fill=(255, 255, 255)); C(ex - 9 + lx_, ey + 22 + ly_, 5, fill=(255, 255, 255))
            for j in range(3):   # eyelashes
                a_ = math.radians(200 + 35 * j) if sx < 0 else math.radians(340 - 35 * j)
                d.line([((ex + 46 * math.cos(a_)) * Kx, (ey + 54 * math.sin(a_)) * Kx), ((ex + 64 * math.cos(a_)) * Kx, (ey + 72 * math.sin(a_)) * Kx)], fill=OUTL, width=6 * Kx)
        lift = 20 if brows == 1 else 0; sad = brows == 2
        d.arc([(ex - 30) * Kx, (ey - 104 - lift) * Kx, (ex + 30) * Kx, (ey - 76 - lift) * Kx], 200 + (20 * sx if sad else 0), 340 + (20 * sx if sad else 0), fill=OUTL, width=7 * Kx)
    if arm_l > 90: armf((cx - 175, 600 + by), arm_l, -1)
    if arm > 90: armf((cx + 175, 600 + by), arm, 1)
    return L.resize((max(2, int(DOT_LW * s)), max(2, int(DOT_LH * s))), Image.LANCZOS)

def dottie(img, x, base, s=0.5, t=0.0, mirror=False, tilt=0.0, hop=0.0, **kw):
    """paste Dottie with feet at (x, base); hop > 0 = little bounces."""
    L = dottie_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    up = hop * 70 * s / 0.5 * abs(math.sin(t * 7)) if hop > 0 else 0.0
    if abs(tilt) > 0.1: L = L.rotate(tilt, resample=Image.BICUBIC, center=(L.width / 2, L.height * 0.97))
    img.paste(L, (int(x - L.width / 2), int(base - L.height + (DOT_LH - _DOT_FT) * s - up)), L)
    return L

def dottie_head_top(x, base, s):
    """top of the round head (antennae stick out ~150*s above this)."""
    return x, base - (_DOT_FT - _DOT_HY + 150) * s

def dottie_head(x, base, s):
    """centre of the face."""
    return x, base - (_DOT_FT - _DOT_HY) * s

def dottie_buzz(dur=0.5, amp=0.12, f=230.0):
    """Dottie's wings: a soft buzzing hum."""
    tt = _t(dur); vib = f * (1 + 0.04 * np.sin(2 * np.pi * 9 * tt))
    ph = 2 * np.pi * np.cumsum(vib) / SR
    w = 0.6 * np.sin(ph) + 0.3 * np.sin(2 * ph) + 0.15 * np.sin(3 * ph)
    return amp * w * (0.7 + 0.3 * np.sin(2 * np.pi * 40 * tt)) * np.minimum(1, tt / 0.04) * np.minimum(1, (dur - tt) / 0.08)

def dottie_zoom_sfx(mix, st, amp=0.3):
    """'Bzz-ZOOM!' - buzz then a rising zip."""
    mix.add(st, dottie_buzz(0.45, amp * 0.5)); mix.add(st + 0.35, whistle_slide(500, 1500, 0.3, amp * 0.6)); mix.add(st + 0.35, whoosh(0.35, amp * 0.8, True, seed=41))

def dottie_sticker(img, s, x, feet, outline=14, mirror=False, t=0.0, tilt=0.0, **kw):
    """Dottie with a thick white sticker outline (covers/thumbnails)."""
    from PIL import ImageFilter
    L = dottie_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    if abs(tilt) > 0.1: L = L.rotate(tilt, expand=True, resample=Image.BICUBIC)
    bb = L.getbbox()
    if bb: L = L.crop((bb[0], bb[1], bb[2], bb[3]))
    m = Image.fromarray(np.array(L)[:, :, 3]).filter(ImageFilter.MaxFilter(outline * 2 + 1))
    W2 = Image.new("RGBA", L.size, (255, 255, 255, 0)); W2.putalpha(m)
    pos = (int(x - L.width / 2), int(feet - L.height)); img.paste(W2, pos, W2); img.paste(L, pos, L)
    return img

FRIEND_PITCH["dottie"] = 1.4

# ---------------- OLLIE THE OWL (new friend 2026-12-18) ----------------
# chocolate-brown owl boy, cream heart-shaped face, HUGE amber eyes, two ear tufts, orange beak + feet,
# a MINT scarf with white stripes; turns his head all the way round; catchphrase "Hoo-hoo-HOORAY!"
OWL_BR = (130, 88, 60); OWL_BR2 = (98, 64, 42); OWL_CR = (255, 238, 212); OWL_TAN = (232, 196, 150)
OWL_AM = (255, 178, 35); OWL_OR = (250, 140, 40); OWL_MT = (80, 205, 170); OWL_MT2 = (45, 160, 130)
OWL_LW, OWL_LH = 800, 1000
_OWL_CX, _OWL_FT, _OWL_HY = 400, 980, 330

def ollie_layer(s=1.0, t=0.0, mouth=0.0, laugh=False, blink=False, look=(0, 0), arm=30, arm_l=-30, run=0.0,
                brows=0, shock=False, fly=0.0, turn=0.0, sleepy=False):
    """arm / arm_l = wing angles (0 down, 90 out, 170 up); fly 0..1 = flapping wings + dangling feet;
    turn 0..1 = head turned round (0.5 = we see the back of his head); sleepy = half-closed eyes."""
    Kx = 2; L = Image.new("RGBA", (OWL_LW * Kx, OWL_LH * Kx), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    def E(x0, y0, x1, y1, **kw):
        if "width" in kw: kw["width"] = int(kw["width"] * Kx)
        d.ellipse([x0 * Kx, y0 * Kx, max(x0 + 1, x1) * Kx, max(y0 + 1, y1) * Kx], **kw)
    def C(x, y, r, **kw): E(x - r, y - r, x + r, y + r, **kw)
    def P(pts, **kw):
        w = kw.pop("width", None)
        d.polygon([(x * Kx, y * Kx) for x, y in pts], **kw)
        if w: d.line([(x * Kx, y * Kx) for x, y in pts + pts[:1]], fill=OUTL, width=int(w * Kx), joint="curve")
    cx, ft = _OWL_CX, _OWL_FT; fl = clamp(fly)
    bob = 12 * abs(math.sin(t * 9)) * run + 14 * math.sin(t * 7) * fl; by = -bob
    flap = math.sin(t * 16) * fl
    # ---- feet (orange, 3 toes) ----
    for k, sx in enumerate((-1, 1)):
        ph = math.sin(t * 9 + k * math.pi) if run > 0 else 0.0; lift = 24 * max(0, ph) * run
        dang = 26 * fl * math.sin(t * 6 + k)
        fx, fy = cx + sx * 85, ft - 30 - lift - 20 * fl + dang
        d.line([((cx + sx * 80) * Kx, (900 + by) * Kx), (fx * Kx, fy * Kx)], fill=OUTL, width=30 * Kx)
        d.line([((cx + sx * 80) * Kx, (900 + by) * Kx), (fx * Kx, fy * Kx)], fill=OWL_OR, width=18 * Kx)
        for j in (-1, 0, 1):
            tx, ty = fx + j * 34 + sx * 6, fy + 26
            d.line([(fx * Kx, fy * Kx), (tx * Kx, ty * Kx)], fill=OUTL, width=26 * Kx)
            d.line([(fx * Kx, fy * Kx), (tx * Kx, ty * Kx)], fill=OWL_OR, width=14 * Kx)
            C(tx, ty, 9, fill=OWL_OR)
    # ---- wings (behind the body when down) ----
    def wing(sx, ang, front):
        a = math.radians(ang); Lw = 240
        sh = (cx + sx * 165, 560 + by)
        tip = (sh[0] + sx * Lw * math.sin(a), sh[1] + Lw * math.cos(a))
        mx, my = (sh[0] + tip[0]) / 2, (sh[1] + tip[1]) / 2
        rot = math.atan2(tip[1] - sh[1], tip[0] - sh[0])
        pts = _rot_ell(mx, my, Lw / 2 + 30, 62, rot, 30)
        P(pts, fill=OWL_BR2, width=6)
        ux, uy = math.cos(rot), math.sin(rot); nx, ny = -uy, ux
        for j in (-1, 1):                  # two feather lines along the wing
            p0 = (mx - ux * Lw * 0.35 + nx * 22 * j, my - uy * Lw * 0.35 + ny * 22 * j); p1 = (mx + ux * Lw * 0.4 + nx * 14 * j, my + uy * Lw * 0.4 + ny * 14 * j)
            d.line([(p0[0] * Kx, p0[1] * Kx), (p1[0] * Kx, p1[1] * Kx)], fill=(75, 48, 32), width=5 * Kx)
    angs = [(-1, (arm_l if fl < 0.02 else -(70 + 60 * flap * 1.0)) if True else 0), (1, arm if fl < 0.02 else 70 + 60 * flap)]
    angs = [(sx, abs(a_)) for sx, a_ in angs]
    for sx, a_ in angs:
        if not (60 < a_ < 125): wing(sx, a_, False)
    # ---- body ----
    E(cx - 200, 430 + by, cx + 200, 940 + by, fill=OWL_BR, outline=OUTL, width=6)
    E(cx - 135, 560 + by, cx + 135, 920 + by, fill=OWL_TAN)
    for row in range(3):          # little V feather marks on the belly
        for j in range(3 - row % 2):
            vx = cx - 70 + 70 * j + (35 if row % 2 else 0); vy = 640 + by + 85 * row
            d.line([((vx - 20) * Kx, (vy - 10) * Kx), (vx * Kx, (vy + 8) * Kx), ((vx + 20) * Kx, (vy - 10) * Kx)], fill=(175, 125, 85), width=6 * Kx, joint="curve")
    # ---- head ----
    hx, hy = cx, _OWL_HY + by
    for sx in (-1, 1):   # ear tufts
        P([(hx + sx * 110, hy - 150), (hx + sx * 205, hy - 290 + 8 * math.sin(t * 3 + sx)), (hx + sx * 205, hy - 120)], fill=OWL_BR2, width=6)
    E(hx - 230, hy - 210, hx + 230, hy + 200, fill=OWL_BR, outline=OUTL, width=6)
    tr = (turn % 1.0); fc = math.cos(2 * math.pi * tr); fo = 100 * math.sin(2 * math.pi * tr)
    if fc > 0.05:
        sw = fc        # squash the face sideways while turning
        fx0 = hx + fo
        for sx in (-1, 1):       # heart-shaped cream face = two discs
            E(fx0 + sx * 95 * sw - 120 * sw, hy - 145, fx0 + sx * 95 * sw + 120 * sw, hy + 135, fill=OWL_CR)
        # eyes
        lx_, ly_ = look
        for sx in (-1, 1):
            ex, ey = fx0 + sx * 95 * sw, hy - 15
            if laugh:
                d.arc([(ex - 55 * sw) * Kx, (ey - 15) * Kx, (ex + 55 * sw) * Kx, (ey + 55) * Kx], 200, 340, fill=OUTL, width=12 * Kx)
            elif blink:
                d.arc([(ex - 55 * sw) * Kx, (ey - 30) * Kx, (ex + 55 * sw) * Kx, (ey + 25) * Kx], 20, 160, fill=OUTL, width=11 * Kx)
            else:
                rr = 1.15 if shock else 1.0
                E(ex - 82 * rr * sw, ey - 82 * rr, ex + 82 * rr * sw, ey + 82 * rr, fill=(255, 255, 255), outline=OUTL, width=6)
                E(ex - 60 * sw + lx_ * sw, ey - 60 + ly_, ex + 60 * sw + lx_ * sw, ey + 60 + ly_, fill=OWL_AM, outline=(200, 120, 20), width=4)
                E(ex - 34 * sw + lx_ * sw, ey - 34 + ly_, ex + 34 * sw + lx_ * sw, ey + 34 + ly_, fill=(25, 22, 30))
                C(ex + 16 * sw + lx_ * sw, ey - 16 + ly_, 13, fill=(255, 255, 255)); C(ex - 12 * sw + lx_ * sw, ey + 18 + ly_, 6, fill=(255, 255, 255))
                if sleepy: d.chord([(ex - 84 * sw) * Kx, (ey - 84) * Kx, (ex + 84 * sw) * Kx, (ey + 84) * Kx], 180, 360, fill=OWL_BR, outline=OUTL, width=6 * Kx)
            lift = 22 if brows == 1 else 0; sad = brows == 2
            d.arc([(ex - 50 * sw) * Kx, (ey - 132 - lift) * Kx, (ex + 50 * sw) * Kx, (ey - 92 - lift) * Kx], 200 + (20 * sx if sad else 0), 340 + (20 * sx if sad else 0), fill=OUTL, width=9 * Kx)
        # beak (opens to talk)
        op = 0.0 if not (mouth > 0.08 or shock or laugh) else (0.85 if laugh else max(mouth, 0.7 if shock else 0))
        bx, byk = fx0, hy + 62
        if op > 0:
            E(bx - 40 * sw, byk + 10, bx + 40 * sw, byk + 56 + 44 * op, fill=(150, 40, 70), outline=OUTL, width=5)
            E(bx - 22 * sw, byk + 30 + 20 * op, bx + 22 * sw, byk + 52 + 40 * op, fill=(255, 120, 150))
            P([(bx - 30 * sw, byk + 46 + 40 * op), (bx + 30 * sw, byk + 46 + 40 * op), (bx, byk + 70 + 44 * op)], fill=OWL_OR, width=5)
        P([(bx - 42 * sw, byk - 14), (bx + 42 * sw, byk - 14), (bx, byk + 50 + 6 * op)], fill=OWL_OR, width=5)
        bl = Image.new("RGBA", L.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(bl)
        for sx in (-1, 1): bd.ellipse([(fx0 + sx * 150 * sw - 28) * Kx, (hy + 70) * Kx, (fx0 + sx * 150 * sw + 28) * Kx, (hy + 100) * Kx], fill=(255, 110, 120, 110))
        L.alpha_composite(bl); d = ImageDraw.Draw(L)
    else:                 # back of the head: feather chevrons
        for row in range(2):
            for j in range(3):
                vx, vy = hx - 80 + 80 * j + 40 * row, hy - 60 + 70 * row
                d.line([((vx - 26) * Kx, (vy - 12) * Kx), (vx * Kx, (vy + 10) * Kx), ((vx + 26) * Kx, (vy - 12) * Kx)], fill=OWL_BR2, width=8 * Kx, joint="curve")
    # ---- mint scarf ----
    E(cx - 185, 478 + by, cx + 185, 568 + by, fill=OWL_MT, outline=OUTL, width=6)
    for j in range(5):
        sx0 = cx - 150 + 75 * j; d.line([(sx0 * Kx, (486 + by) * Kx), ((sx0 + 20) * Kx, (560 + by) * Kx)], fill=(255, 255, 255), width=12 * Kx)
    sw2 = 18 * math.sin(t * 4) + 40 * run * math.sin(t * 12) + 30 * fl * math.sin(t * 10)
    tail = [(cx + 90, 535 + by), (cx + 160, 540 + by), (cx + 175 + sw2, 720 + by), (cx + 100 + sw2, 730 + by)]
    P(tail, fill=OWL_MT, width=6)
    for j in range(3):
        yy = 595 + by + 40 * j; d.line([((cx + 128 + sw2 * (j + 1) / 4 - 30) * Kx, yy * Kx), ((cx + 135 + sw2 * (j + 1) / 4 + 25) * Kx, yy * Kx)], fill=(255, 255, 255), width=10 * Kx)
    for sx, a_ in angs:
        if 60 < a_ < 125: wing(sx, a_, True)
    return L.resize((max(2, int(OWL_LW * s)), max(2, int(OWL_LH * s))), Image.LANCZOS)

def ollie(img, x, base, s=0.5, t=0.0, mirror=False, tilt=0.0, hop=0.0, **kw):
    """paste Ollie with feet at (x, base)."""
    L = ollie_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    up = hop * 70 * s / 0.5 * abs(math.sin(t * 7)) if hop > 0 else 0.0
    if abs(tilt) > 0.1: L = L.rotate(tilt, resample=Image.BICUBIC, center=(L.width / 2, L.height * 0.97))
    img.paste(L, (int(x - L.width / 2), int(base - L.height + (OWL_LH - _OWL_FT) * s - up)), L)
    return L

def ollie_head_top(x, base, s):
    """top of the round head (ear tufts stick out ~80*s higher)."""
    return x, base - (_OWL_FT - _OWL_HY + 210) * s

def ollie_head(x, base, s):
    return x, base - (_OWL_FT - _OWL_HY) * s

def ollie_hoot(n=2, amp=0.2, f=520.0):
    """'Hoo-hoo!' - soft round owl hoots."""
    out = np.zeros(int((0.34 * n + 0.1) * SR))
    for k in range(n):
        dur = 0.28; tt = _t(dur); fr = f * (1.0 - 0.1 * tt / dur) * (1.0 if k < n - 1 else 0.92)
        ph = 2 * np.pi * np.cumsum(fr) / SR
        w = (np.sin(ph) + 0.25 * np.sin(2 * ph)) * np.sin(np.pi * tt / dur) ** 1.5 * amp
        i0 = int(k * 0.34 * SR); out[i0:i0 + len(w)] += w
    return out

def ollie_hoot_sfx(mix, st, amp=0.25, n=2):
    mix.add(st, ollie_hoot(n, amp))

def ollie_flap_sfx(mix, st, n=3, amp=0.2):
    """soft wing flaps."""
    for k in range(n): mix.add(st + k * 0.16, whoosh(0.14, amp * (1 - 0.15 * k), False, seed=60 + k))

def ollie_sticker(img, s, x, feet, outline=14, mirror=False, t=0.0, tilt=0.0, **kw):
    """Ollie with a thick white sticker outline (covers/thumbnails)."""
    from PIL import ImageFilter
    L = ollie_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    if abs(tilt) > 0.1: L = L.rotate(tilt, expand=True, resample=Image.BICUBIC)
    bb = L.getbbox()
    if bb: L = L.crop((bb[0], bb[1], bb[2], bb[3]))
    m = Image.fromarray(np.array(L)[:, :, 3]).filter(ImageFilter.MaxFilter(outline * 2 + 1))
    W2 = Image.new("RGBA", L.size, (255, 255, 255, 0)); W2.putalpha(m)
    pos = (int(x - L.width / 2), int(feet - L.height)); img.paste(W2, pos, W2); img.paste(L, pos, L)
    return img

FRIEND_PITCH["ollie"] = 1.12

# ---------------- RORY THE RACCOON (new friend 2026-12-19) ----------------
# silvery-grey raccoon kid, black eye MASK with a white face, cream muzzle, round ears with dark insides, a big
# bushy RINGED tail, little black hands, an ORANGE BACKPACK (straps on the chest); the super sniffer who FINDS
# everything; catchphrase "Sniff, sniff... FOUND IT!"
RAC_GR = (150, 156, 175); RAC_GR2 = (118, 123, 142); RAC_DK = (58, 60, 76); RAC_LT = (236, 238, 246); RAC_CR = (250, 236, 214)
RAC_OR = (255, 140, 30); RAC_OR2 = (220, 105, 20)
RAC_LW, RAC_LH = 900, 1000
_RAC_CX, _RAC_FT, _RAC_HY = 430, 980, 360

def rory_layer(s=1.0, t=0.0, mouth=0.0, laugh=False, blink=False, look=(0, 0), arm=30, arm_l=-30, run=0.0,
               brows=0, shock=False, sniff=0.0, tailup=0.0):
    """arm / arm_l = arm angles (0 down, 90 out, 170 up); sniff 0..1 = nose up + wiggle + eyes closed-ish;
    tailup 0..1 = tail raised high (happy/excited). Unmirrored Rory faces RIGHT a little (tail on the LEFT)."""
    Kx = 2; L = Image.new("RGBA", (RAC_LW * Kx, RAC_LH * Kx), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    def E(x0, y0, x1, y1, **kw):
        if "width" in kw: kw["width"] = int(kw["width"] * Kx)
        d.ellipse([x0 * Kx, y0 * Kx, max(x0 + 1, x1) * Kx, max(y0 + 1, y1) * Kx], **kw)
    def C(x, y, r, **kw): E(x - r, y - r, x + r, y + r, **kw)
    def P(pts, **kw):
        w = kw.pop("width", None)
        d.polygon([(x * Kx, y * Kx) for x, y in pts], **kw)
        if w: d.line([(x * Kx, y * Kx) for x, y in pts + pts[:1]], fill=OUTL, width=int(w * Kx), joint="curve")
    def LN(pts, col, w): d.line([(x * Kx, y * Kx) for x, y in pts], fill=col, width=int(w * Kx), joint="curve")
    cx, ft = _RAC_CX, _RAC_FT; sn = clamp(sniff)
    bob = 14 * abs(math.sin(t * 9)) * run; by = -bob
    # ---- bushy ringed tail (behind, on the left) ----
    sw = 14 * math.sin(t * 3) + 30 * run * math.sin(t * 9); tu = clamp(tailup)
    base = (cx - 150, 820 + by)
    tip = (cx - 330 + sw - 60 * tu, 560 + by - 330 * tu)
    n = 7
    for j in range(n, -1, -1):
        q = j / n; px = base[0] + (tip[0] - base[0]) * q + 60 * math.sin(math.pi * q) * (1 - tu)
        py = base[1] + (tip[1] - base[1]) * q - 40 * math.sin(math.pi * q)
        r = 62 + 26 * math.sin(math.pi * min(1, q * 1.2)) - 22 * q
        C(px, py, r, fill=RAC_DK if j % 2 else RAC_GR, outline=OUTL, width=5)
    # ---- legs ----
    for k, sx in enumerate((-1, 1)):
        ph = math.sin(t * 9 + k * math.pi) if run > 0 else 0.0; lift = 30 * max(0, ph) * run
        fx = cx + sx * 85 + 20 * ph * run
        LN([(cx + sx * 80, 860 + by), (fx, ft - 30 - lift)], OUTL, 64); LN([(cx + sx * 80, 860 + by), (fx, ft - 30 - lift)], RAC_DK, 50)
        E(fx - 52, ft - 58 - lift, fx + 58, ft - 4 - lift, fill=RAC_DK, outline=OUTL, width=5)
    # ---- arms (behind when down) ----
    def arm_(sx, ang):
        a = math.radians(ang); Lw = 190; sh = (cx + sx * 140, 600 + by)
        hx_, hy_ = sh[0] + sx * Lw * math.sin(a), sh[1] + Lw * math.cos(a)
        LN([sh, (hx_, hy_)], OUTL, 56); LN([sh, (hx_, hy_)], RAC_GR2, 42)
        C(hx_, hy_, 30, fill=RAC_DK, outline=OUTL, width=5)
        for j in (-1, 0, 1):
            fx_, fy_ = hx_ + sx * 22 * math.sin(a) + j * 14, hy_ + 22 * math.cos(a) + 8
            C(fx_, fy_, 9, fill=RAC_DK)
    for sx, ang in ((-1, -arm_l), (1, arm)):
        if abs(ang) < 70: arm_(sx, abs(ang))
    # ---- backpack (sticks out behind both shoulders) ----
    d.rounded_rectangle([(cx - 190) * Kx, (510 + by) * Kx, (cx + 190) * Kx, (800 + by) * Kx], radius=60 * Kx, fill=RAC_OR2, outline=OUTL, width=6 * Kx)
    # ---- body ----
    E(cx - 175, 480 + by, cx + 175, 900 + by, fill=RAC_GR, outline=OUTL, width=6)
    E(cx - 110, 600 + by, cx + 110, 880 + by, fill=RAC_LT)
    for sx in (-1, 1):   # backpack straps + buckles
        LN([(cx + sx * 115, 500 + by), (cx + sx * 85, 760 + by)], OUTL, 40); LN([(cx + sx * 115, 500 + by), (cx + sx * 85, 760 + by)], RAC_OR, 28)
        d.rounded_rectangle([(cx + sx * 97 - 18) * Kx, (640 + by) * Kx, (cx + sx * 97 + 18) * Kx, (668 + by) * Kx], radius=5 * Kx, fill=(255, 215, 60), outline=OUTL, width=3 * Kx)
    # ---- head ----
    hx, hy = cx + 10 * sn, _RAC_HY + by - 20 * sn
    for sx in (-1, 1):   # round ears
        ex_, ey_ = hx + sx * 165, hy - 165
        C(ex_, ey_, 70, fill=RAC_GR, outline=OUTL, width=6); C(ex_, ey_ + 6, 40, fill=RAC_DK)
        C(ex_, ey_ - 52, 18, fill=(255, 255, 255))
    E(hx - 240, hy - 200, hx + 240, hy + 190, fill=RAC_GR, outline=OUTL, width=6)
    E(hx - 200, hy - 150, hx + 200, hy + 150, fill=RAC_LT)              # white face
    # black mask band
    P([(hx - 225, hy - 40), (hx - 120, hy - 95), (hx - 20, hy - 55), (hx, hy - 40), (hx + 20, hy - 55), (hx + 120, hy - 95), (hx + 225, hy - 40),
       (hx + 200, hy + 40), (hx + 110, hy + 60), (hx + 25, hy + 25), (hx - 25, hy + 25), (hx - 110, hy + 60), (hx - 200, hy + 40)], fill=RAC_DK)
    lx_, ly_ = look
    shut = laugh or blink or sn > 0.5
    for sx in (-1, 1):
        ex, ey = hx + sx * 100, hy - 12
        if laugh: d.arc([(ex - 46) * Kx, (ey - 14) * Kx, (ex + 46) * Kx, (ey + 44) * Kx], 200, 340, fill=(255, 255, 255), width=12 * Kx)
        elif shut: d.arc([(ex - 46) * Kx, (ey - 30) * Kx, (ex + 46) * Kx, (ey + 22) * Kx], 20, 160, fill=(255, 255, 255), width=11 * Kx)
        else:
            rr = 1.15 if shock else 1.0
            E(ex - 56 * rr, ey - 60 * rr, ex + 56 * rr, ey + 60 * rr, fill=(255, 255, 255), outline=OUTL, width=5)
            E(ex - 36 + lx_, ey - 40 + ly_, ex + 36 + lx_, ey + 40 + ly_, fill=(95, 70, 50))
            E(ex - 22 + lx_, ey - 24 + ly_, ex + 22 + lx_, ey + 24 + ly_, fill=(20, 18, 24))
            C(ex + 12 + lx_, ey - 14 + ly_, 11, fill=(255, 255, 255)); C(ex - 8 + lx_, ey + 14 + ly_, 5, fill=(255, 255, 255))
        lift = 20 if brows == 1 else 0; sad = brows == 2
        d.arc([(ex - 44) * Kx, (ey - 118 - lift) * Kx, (ex + 44) * Kx, (ey - 84 - lift) * Kx], 200 + (20 * sx if sad else 0), 340 + (20 * sx if sad else 0), fill=OUTL, width=9 * Kx)
    # muzzle, nose, mouth
    wig = 8 * math.sin(t * 30) * sn
    E(hx - 95, hy + 40, hx + 95, hy + 165, fill=RAC_CR, outline=OUTL, width=5)
    E(hx - 34 + wig, hy + 48 - 6 * sn, hx + 34 + wig, hy + 92 - 6 * sn, fill=(30, 28, 36))
    C(hx - 10 + wig, hy + 60 - 6 * sn, 8, fill=(255, 255, 255))
    for sx in (-1, 1):
        for j in (-1, 1):
            LN([(hx + sx * 80, hy + 110 + j * 14), (hx + sx * 175, hy + 100 + j * 30)], OUTL, 4)
    op = 0.0 if not (mouth > 0.08 or shock or laugh) else (0.85 if laugh else max(mouth, 0.7 if shock else 0))
    if op > 0:
        E(hx - 44, hy + 104, hx + 44, hy + 120 + 46 * op, fill=(150, 40, 70), outline=OUTL, width=5)
        E(hx - 24, hy + 112 + 22 * op, hx + 24, hy + 120 + 42 * op, fill=(255, 120, 150))
    else:
        d.arc([(hx - 40) * Kx, (hy + 86) * Kx, (hx) * Kx, (hy + 130) * Kx], 20, 160, fill=OUTL, width=6 * Kx)
        d.arc([(hx) * Kx, (hy + 86) * Kx, (hx + 40) * Kx, (hy + 130) * Kx], 20, 160, fill=OUTL, width=6 * Kx)
    bl = Image.new("RGBA", L.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(bl)
    for sx in (-1, 1): bd.ellipse([(hx + sx * 150 - 30) * Kx, (hy + 70) * Kx, (hx + sx * 150 + 30) * Kx, (hy + 104) * Kx], fill=(255, 110, 120, 120))
    L.alpha_composite(bl); d = ImageDraw.Draw(L)
    if sn > 0.3:    # little sniff puffs at the nose
        for k in range(3):
            q = (t * 3 + k / 3) % 1.0; C(hx + 70 + 60 * q, hy + 40 - 50 * q, 10 * (1 - q) + 2, fill=(255, 255, 255), outline=(190, 200, 215), width=2)
    for sx, ang in ((-1, -arm_l), (1, arm)):
        if abs(ang) >= 70: arm_(sx, abs(ang))
    return L.resize((max(2, int(RAC_LW * s)), max(2, int(RAC_LH * s))), Image.LANCZOS)

def rory(img, x, base, s=0.5, t=0.0, mirror=False, tilt=0.0, hop=0.0, **kw):
    """paste Rory with feet at (x, base)."""
    L = rory_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    up = hop * 70 * s / 0.5 * abs(math.sin(t * 7)) if hop > 0 else 0.0
    if abs(tilt) > 0.1: L = L.rotate(tilt, resample=Image.BICUBIC, center=(L.width / 2, L.height * 0.97))
    ox = (RAC_LW / 2 - _RAC_CX) * s * (-1 if mirror else 1)
    img.paste(L, (int(x - L.width / 2 + ox), int(base - L.height + (RAC_LH - _RAC_FT) * s - up)), L)
    return L

def rory_head_top(x, base, s):
    """top of the round head (ears stick out ~70*s higher)."""
    return x, base - (_RAC_FT - _RAC_HY + 200) * s

def rory_head(x, base, s):
    return x, base - (_RAC_FT - _RAC_HY) * s

def rory_sniff(amp=0.18, n=3):
    """'sniff-sniff-sniff' - short filtered noise puffs rising in pitch."""
    rng = np.random.default_rng(7); out = np.zeros(int((0.16 * n + 0.1) * SR))
    for k in range(n):
        dur = 0.09; m = int(dur * SR); nz = rng.standard_normal(m)
        nz = np.convolve(nz, np.ones(6) / 6, mode="same") - np.convolve(nz, np.ones(40) / 40, mode="same")
        env = np.sin(np.pi * np.arange(m) / m) ** 2
        i0 = int(k * 0.16 * SR); out[i0:i0 + m] += nz * env * amp * (0.8 + 0.15 * k) * 3
    return out

def rory_sniff_sfx(mix, st, amp=0.18, n=3, found=True):
    """sniff, sniff... (ding! = FOUND IT)."""
    mix.add(st, rory_sniff(amp, n))
    if found: mix.chime(st + 0.16 * n + 0.15, (1318.5, 1760.0, 2093.0), amp * 0.6)

def rory_sticker(img, s, x, feet, outline=14, mirror=False, t=0.0, tilt=0.0, **kw):
    """Rory with a thick white sticker outline (covers/thumbnails)."""
    from PIL import ImageFilter
    L = rory_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    if abs(tilt) > 0.1: L = L.rotate(tilt, expand=True, resample=Image.BICUBIC)
    bb = L.getbbox()
    if bb: L = L.crop((bb[0], bb[1], bb[2], bb[3]))
    m = Image.fromarray(np.array(L)[:, :, 3]).filter(ImageFilter.MaxFilter(outline * 2 + 1))
    W2 = Image.new("RGBA", L.size, (255, 255, 255, 0)); W2.putalpha(m)
    pos = (int(x - L.width / 2), int(feet - L.height)); img.paste(W2, pos, W2); img.paste(L, pos, L)
    return img

FRIEND_PITCH["rory"] = 1.18

# ---------------- ZIGGY THE ZEBRA (new friend 2026-12-20) ----------------
# white zebra kid with bold BLACK STRIPES, a spiky black-and-white MANE, a soft lilac-grey muzzle, black hooves, a
# tufted tail and a LIME-GREEN CAP with a yellow ZIG-ZAG bolt; the fastest friend in town - he runs in zig-zags;
# catchphrase "Zig-zag... ZOOM!"
ZEB_W = (252, 252, 255); ZEB_K = (34, 34, 44); ZEB_MZ = (205, 195, 215); ZEB_LIME = (120, 205, 35); ZEB_LIME2 = (85, 160, 25)
ZEB_YEL = (255, 215, 40)
ZEB_LW, ZEB_LH = 900, 1040
_ZEB_CX, _ZEB_FT, _ZEB_HY = 450, 1020, 380

def ziggy_layer(s=1.0, t=0.0, mouth=0.0, laugh=False, blink=False, look=(0, 0), arm=30, arm_l=-30, run=0.0,
                brows=0, shock=False, zoom=0.0, wink=False):
    """arm / arm_l = arm angles (0 down, 90 out, 170 up); run 0..1 = running legs; zoom 0..1 = leaning forward with
    the cap brim flipped up and the mane blown back (super speed). Unmirrored Ziggy faces RIGHT a little."""
    Kx = 2; L = Image.new("RGBA", (ZEB_LW * Kx, ZEB_LH * Kx), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    def E(x0, y0, x1, y1, dd=None, **kw):
        if "width" in kw: kw["width"] = int(kw["width"] * Kx)
        (dd or d).ellipse([x0 * Kx, y0 * Kx, max(x0 + 1, x1) * Kx, max(y0 + 1, y1) * Kx], **kw)
    def C(x, y, r, **kw): E(x - r, y - r, x + r, y + r, **kw)
    def P(pts, dd=None, **kw):
        w = kw.pop("width", None)
        (dd or d).polygon([(x * Kx, y * Kx) for x, y in pts], **kw)
        if w: (dd or d).line([(x * Kx, y * Kx) for x, y in pts + pts[:1]], fill=OUTL, width=int(w * Kx), joint="curve")
    def LN(pts, col, w, dd=None): (dd or d).line([(x * Kx, y * Kx) for x, y in pts], fill=col, width=int(w * Kx), joint="curve")
    def striped(shape_fn, stripes_fn):
        """draw a white shape, then black stripes clipped to it."""
        m = Image.new("L", L.size, 0); md = ImageDraw.Draw(m); shape_fn(md)
        st = Image.new("RGBA", L.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(st); stripes_fn(sd)
        a_ = np.minimum(np.array(st)[:, :, 3], np.array(m)); arr = np.array(st); arr[:, :, 3] = a_
        L.alpha_composite(Image.fromarray(arr))
    cx, ft = _ZEB_CX, _ZEB_FT; zm = clamp(zoom)
    bob = 16 * abs(math.sin(t * 10)) * run; by = -bob
    # ---- tufted tail (behind, left) ----
    sw = 0.25 * math.sin(t * 4) + 0.4 * run * math.sin(t * 12) + 0.9 * zm
    tb = (cx - 140, 790 + by); tm = (tb[0] - 70, tb[1] + 10 - 50 * zm); tp = (tb[0] - 95 - 60 * math.sin(sw), tb[1] + 110 - 150 * zm)
    LN([tb, tm, tp], OUTL, 22); LN([tb, tm, tp], ZEB_W, 12)
    E(tp[0] - 34, tp[1] - 20, tp[0] + 30, tp[1] + 62, fill=ZEB_K, outline=OUTL, width=4)
    for j in (-1, 0, 1): LN([(tp[0] + 14 * j, tp[1] + 50), (tp[0] + 22 * j, tp[1] + 74)], ZEB_K, 10)
    # ---- legs ----
    for k, sx in enumerate((-1, 1)):
        ph = math.sin(t * 10 + k * math.pi) if run > 0 else 0.0; lift = 34 * max(0, ph) * run
        fx = cx + sx * 80 + 26 * ph * run
        LN([(cx + sx * 75, 860 + by), (fx, ft - 40 - lift)], OUTL, 60); LN([(cx + sx * 75, 860 + by), (fx, ft - 40 - lift)], ZEB_W, 46)
        for j in range(2):
            q = 0.35 + 0.28 * j; yy = 860 + by + (ft - 40 - lift - 860 - by) * q; xx = cx + sx * 75 + (fx - cx - sx * 75) * q
            LN([(xx - 22, yy - 6), (xx + 22, yy + 6)], ZEB_K, 12)
        E(fx - 46, ft - 70 - lift, fx + 52, ft - 6 - lift, fill=ZEB_K, outline=OUTL, width=5)          # hoof
        LN([(fx - 30, ft - 46 - lift), (fx + 36, ft - 46 - lift)], (90, 90, 110), 5)
    # ---- arms ----
    def arm_(sx, ang):
        a = math.radians(ang); Lw = 185; sh = (cx + sx * 135, 600 + by)
        hx_, hy_ = sh[0] + sx * Lw * math.sin(a), sh[1] + Lw * math.cos(a)
        LN([sh, (hx_, hy_)], OUTL, 54); LN([sh, (hx_, hy_)], ZEB_W, 40)
        for j in range(2):
            q = 0.35 + 0.3 * j; xx, yy = sh[0] + (hx_ - sh[0]) * q, sh[1] + (hy_ - sh[1]) * q
            nx, ny = math.cos(a) * 20, -sx * math.sin(a) * 20
            LN([(xx - nx, yy - ny), (xx + nx, yy + ny)], ZEB_K, 11)
        C(hx_, hy_, 30, fill=ZEB_K, outline=OUTL, width=5)
    for sx, ang in ((-1, -arm_l), (1, arm)):
        if abs(ang) < 70: arm_(sx, abs(ang))
    # ---- body with stripes ----
    bb = (cx - 165, 480 + by, cx + 165, 905 + by)
    E(*bb, fill=ZEB_W, outline=OUTL, width=6)
    def body_m(md): md.ellipse([(bb[0] + 4) * Kx, (bb[1] + 4) * Kx, (bb[2] - 4) * Kx, (bb[3] - 4) * Kx], fill=255)
    def body_s(sd):
        for j in range(5):
            y0 = 540 + j * 78 + by
            for sx in (-1, 1):
                pts = [(cx + sx * 175, y0 - 10), (cx + sx * 95, y0 + 6), (cx + sx * 45, y0 + 26)]
                LN(pts, ZEB_K, 26 - 2 * j, sd)
    striped(body_m, body_s); d = ImageDraw.Draw(L)
    E(cx - 95, 640 + by, cx + 95, 880 + by, fill=(240, 238, 248))                                         # soft belly
    # ---- head ----
    hx, hy = cx + 18 * zm, _ZEB_HY + by + 12 * zm
    for sx in (-1, 1):   # tall pointed ears
        ex_, ey_ = hx + sx * 130, hy - 215
        ear = [(ex_ - 52, ey_ + 70), (ex_ + sx * 18 - 6, ey_ - 120 + 40 * zm), (ex_ + 52, ey_ + 70)]
        P(ear, fill=ZEB_W, width=6)
        P([(ex_ - 26, ey_ + 54), (ex_ + sx * 10 - 4, ey_ - 70 + 30 * zm), (ex_ + 26, ey_ + 54)], fill=(255, 175, 200))
        P([(ex_ - 18 + sx * 4, ey_ - 70 + 30 * zm), (ex_ + sx * 18 - 6, ey_ - 120 + 40 * zm), (ex_ + 18 + sx * 4, ey_ - 70 + 30 * zm)], fill=ZEB_K)
    # spiky mane (blown back with zoom)
    for j in range(7):
        q = j / 6; bx_ = hx - 150 + 260 * q; byy = hy - 170 - 40 * math.sin(math.pi * q)
        tipx = bx_ - 30 - 80 * zm; tipy = byy - 90 + 30 * zm
        P([(bx_ - 30, byy + 20), (tipx, tipy), (bx_ + 30, byy + 20)], fill=ZEB_K if j % 2 == 0 else ZEB_W, width=4)
    hb = (hx - 210, hy - 200, hx + 210, hy + 175)
    E(*hb, fill=ZEB_W, outline=OUTL, width=6)
    def head_m(md): md.ellipse([(hb[0] + 4) * Kx, (hb[1] + 4) * Kx, (hb[2] - 4) * Kx, (hb[3] - 4) * Kx], fill=255)
    def head_s(sd):
        for sx in (-1, 1):
            for j in range(3):
                LN([(hx + sx * 230, hy - 60 + 60 * j), (hx + sx * 175, hy - 40 + 62 * j), (hx + sx * 145, hy - 18 + 64 * j)], ZEB_K, 20, sd)
        for j in range(3):
            LN([(hx - 60 + 10 * j, hy - 190 + 34 * j), (hx, hy - 160 + 34 * j), (hx + 60 - 10 * j, hy - 190 + 34 * j)], ZEB_K, 16, sd)
    striped(head_m, head_s); d = ImageDraw.Draw(L)
    # muzzle
    E(hx - 135, hy + 40, hx + 135, hy + 235, fill=ZEB_MZ, outline=OUTL, width=6)
    for sx in (-1, 1): E(hx + sx * 55 - 20, hy + 85, hx + sx * 55 + 20, hy + 120, fill=(90, 75, 100))
    # eyes
    lx_, ly_ = look; shut = laugh or blink
    for sx in (-1, 1):
        ex, ey = hx + sx * 92, hy - 40
        if laugh: d.arc([(ex - 46) * Kx, (ey - 16) * Kx, (ex + 46) * Kx, (ey + 42) * Kx], 200, 340, fill=OUTL, width=12 * Kx)
        elif shut or (wink and sx == 1): d.arc([(ex - 46) * Kx, (ey - 30) * Kx, (ex + 46) * Kx, (ey + 22) * Kx], 20, 160, fill=OUTL, width=11 * Kx)
        else:
            rr = 1.15 if shock else 1.0
            E(ex - 58 * rr, ey - 64 * rr, ex + 58 * rr, ey + 64 * rr, fill=(255, 255, 255), outline=OUTL, width=6)
            E(ex - 38 + lx_, ey - 44 + ly_, ex + 38 + lx_, ey + 44 + ly_, fill=(140, 90, 200))
            E(ex - 23 + lx_, ey - 27 + ly_, ex + 23 + lx_, ey + 27 + ly_, fill=(20, 18, 24))
            C(ex + 13 + lx_, ey - 16 + ly_, 12, fill=(255, 255, 255)); C(ex - 9 + lx_, ey + 16 + ly_, 5, fill=(255, 255, 255))
            for j in (-1, 0, 1): LN([(ex + j * 22 + sx * 10, ey - 60 * rr), (ex + j * 30 + sx * 14, ey - 80 * rr)], OUTL, 5)   # lashes
        lift = 22 if brows == 1 else 0; sad = brows == 2
        d.arc([(ex - 46) * Kx, (ey - 124 - lift) * Kx, (ex + 46) * Kx, (ey - 88 - lift) * Kx], 200 + (20 * sx if sad else 0), 340 + (20 * sx if sad else 0), fill=OUTL, width=9 * Kx)
    # mouth
    op = 0.0 if not (mouth > 0.08 or shock or laugh) else (0.85 if laugh else max(mouth, 0.7 if shock else 0))
    my = hy + 165
    if op > 0:
        E(hx - 52, my - 14, hx + 52, my + 6 + 50 * op, fill=(150, 40, 70), outline=OUTL, width=5)
        E(hx - 28, my - 2 + 24 * op, hx + 28, my + 6 + 46 * op, fill=(255, 120, 150))
        d.rectangle([(hx - 30) * Kx, (my - 12) * Kx, (hx + 30) * Kx, (my + 2) * Kx], fill=(255, 255, 255))
    else:
        d.arc([(hx - 60) * Kx, (my - 40) * Kx, (hx + 60) * Kx, (my + 20) * Kx], 20, 160, fill=OUTL, width=7 * Kx)
    bl = Image.new("RGBA", L.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(bl)
    for sx in (-1, 1): bd.ellipse([(hx + sx * 150 - 30) * Kx, (hy + 30) * Kx, (hx + sx * 150 + 30) * Kx, (hy + 64) * Kx], fill=(255, 110, 140, 130))
    L.alpha_composite(bl); d = ImageDraw.Draw(L)
    # ---- lime cap with the yellow zig-zag (brim to the right; flips up with zoom) ----
    cy0 = hy - 150
    d.chord([(hx - 175) * Kx, (cy0 - 150) * Kx, (hx + 165) * Kx, (cy0 + 120) * Kx], 180, 360, fill=ZEB_LIME, outline=OUTL, width=6 * Kx)
    d.line([((hx - 175) * Kx, (cy0 - 15) * Kx), ((hx + 165) * Kx, (cy0 - 15) * Kx)], fill=OUTL, width=6 * Kx)
    br = -40 * zm
    P([(hx + 120, cy0 - 30), (hx + 290, cy0 - 18 + br), (hx + 300, cy0 + 8 + br), (hx + 120, cy0 + 4)], fill=ZEB_LIME2, width=5)
    zz = [(hx - 70, cy0 - 70), (hx - 25, cy0 - 110), (hx - 5, cy0 - 70), (hx + 40, cy0 - 112), (hx + 20, cy0 - 60), (hx + 70, cy0 - 96)]
    LN(zz, OUTL, 24); LN(zz, ZEB_YEL, 14)
    C(hx - 5, cy0 - 140, 14, fill=ZEB_LIME2, outline=OUTL, width=4)
    for sx, ang in ((-1, -arm_l), (1, arm)):
        if abs(ang) >= 70: arm_(sx, abs(ang))
    return L.resize((max(2, int(ZEB_LW * s)), max(2, int(ZEB_LH * s))), Image.LANCZOS)

def ziggy(img, x, base, s=0.5, t=0.0, mirror=False, tilt=0.0, hop=0.0, **kw):
    """paste Ziggy with feet at (x, base)."""
    L = ziggy_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    up = hop * 70 * s / 0.5 * abs(math.sin(t * 7)) if hop > 0 else 0.0
    if abs(tilt) > 0.1: L = L.rotate(tilt, resample=Image.BICUBIC, center=(L.width / 2, L.height * 0.97))
    ox = (ZEB_LW / 2 - _ZEB_CX) * s * (-1 if mirror else 1)
    img.paste(L, (int(x - L.width / 2 + ox), int(base - L.height + (ZEB_LH - _ZEB_FT) * s - up)), L)
    return L

def ziggy_head_top(x, base, s):
    """top of the cap (ears stick out ~120*s higher)."""
    return x, base - (_ZEB_FT - _ZEB_HY + 300) * s

def ziggy_head(x, base, s):
    return x, base - (_ZEB_FT - _ZEB_HY) * s

def ziggy_zoom(amp=0.2, dur=0.7):
    """'zig-zag ZOOM' - a whistle that zig-zags up and down, then a fast rising swoosh."""
    n = int(dur * SR); tt = np.arange(n) / SR
    f = 900 + 500 * np.sign(np.sin(2 * np.pi * 7 * tt)) * (1 - tt / dur) + 900 * (tt / dur) ** 2
    ph = 2 * np.pi * np.cumsum(f) / SR; env = np.minimum(1, tt / 0.02) * np.minimum(1, (dur - tt) / 0.12)
    return np.sin(ph) * env * amp * 0.5

def ziggy_zoom_sfx(mix, st, amp=0.2, dur=0.7):
    """zig-zag... ZOOM! (zig-zag whistle + whoosh)."""
    mix.add(st, ziggy_zoom(amp, dur)); mix.add(st + dur * 0.5, whoosh(0.5, amp * 1.4, False, seed=int(st * 7) % 50 + 3))

def ziggy_sticker(img, s, x, feet, outline=14, mirror=False, t=0.0, tilt=0.0, **kw):
    """Ziggy with a thick white sticker outline (covers/thumbnails)."""
    from PIL import ImageFilter
    L = ziggy_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    if abs(tilt) > 0.1: L = L.rotate(tilt, expand=True, resample=Image.BICUBIC)
    bb = L.getbbox()
    if bb: L = L.crop((bb[0], bb[1], bb[2], bb[3]))
    m = Image.fromarray(np.array(L)[:, :, 3]).filter(ImageFilter.MaxFilter(outline * 2 + 1))
    W2 = Image.new("RGBA", L.size, (255, 255, 255, 0)); W2.putalpha(m)
    pos = (int(x - L.width / 2), int(feet - L.height)); img.paste(W2, pos, W2); img.paste(L, pos, L)
    return img

FRIEND_PITCH["ziggy"] = 1.1

# ---------------- TULA THE OCTOPUS (2026-12-21 friend) ----------------
# teal octopus kid with lavender spots, 8 curly arms with lavender suction cups, big dark-blue eyes, a coral-pink flower
# on the side of her head; she can do EIGHT things at once and gives EIGHT-ARM HUGS; bubbly "bloop-bloop" sound;
# catchphrase "Eight arms... EIGHT HUGS!"
OCT_T = (35, 180, 190); OCT_T2 = (20, 140, 155); OCT_L = (200, 170, 240); OCT_L2 = (170, 135, 225); OCT_FL = (255, 115, 120)
OCT_LW, OCT_LH = 900, 1040
_OCT_CX, _OCT_FT, _OCT_HY = 450, 1020, 430

def tula_layer(s=1.0, t=0.0, mouth=0.0, laugh=False, blink=False, look=(0, 0), arm=30, arm_l=-30, run=0.0,
               brows=0, shock=False, hug=0.0, wink=False, wiggle=0.0):
    """arm / arm_l = the two front arms (0 down, 90 out, 170 up); hug 0..1 = ALL eight arms up and open (eight-arm hug);
    run / wiggle 0..1 = arms wiggle faster (scooting along). Unmirrored Tula faces RIGHT a little."""
    Kx = 2; L = Image.new("RGBA", (OCT_LW * Kx, OCT_LH * Kx), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    def E(x0, y0, x1, y1, **kw):
        if "width" in kw: kw["width"] = int(kw["width"] * Kx)
        d.ellipse([x0 * Kx, y0 * Kx, max(x0 + 1, x1) * Kx, max(y0 + 1, y1) * Kx], **kw)
    def C(x, y, r, **kw): E(x - r, y - r, x + r, y + r, **kw)
    def LN(pts, col, w): d.line([(x * Kx, y * Kx) for x, y in pts], fill=col, width=int(w * Kx), joint="curve")
    def bez(p0, p1, p2, p3, n=18):
        out = []
        for i in range(n + 1):
            q = i / n; a, b, c, e = (1 - q) ** 3, 3 * q * (1 - q) ** 2, 3 * q * q * (1 - q), q ** 3
            out.append((a * p0[0] + b * p1[0] + c * p2[0] + e * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + e * p3[1]))
        return out
    def tentacle(pts, w0=34, w1=12, cups=True, col=OCT_T):
        n = len(pts)
        for i, (x, y) in enumerate(pts): C(x, y, (w0 + (w1 - w0) * i / (n - 1)) + 5, fill=OUTL)
        for i, (x, y) in enumerate(pts): C(x, y, (w0 + (w1 - w0) * i / (n - 1)), fill=col)
        if cups:
            for i in range(3, n - 1, 3):
                x, y = pts[i]; r = (w0 + (w1 - w0) * i / (n - 1)) * 0.42
                C(x, y + r * 0.6, r, fill=OCT_L, outline=OCT_L2, width=2)
    cx, ft = _OCT_CX, _OCT_FT; hg = clamp(hug); wg = max(run, wiggle)
    sp = 3.0 + 9.0 * wg; bob = 14 * abs(math.sin(t * sp)) * wg
    # ---- six bottom arms (curl out at the tips) ----
    offs = [-150, -95, -40, 40, 95, 150]
    for k, o in enumerate(offs):
        sx = 1 if o > 0 else -1; ph = math.sin(t * sp + k * 1.3)
        st = (cx + o * 0.9, 700 - bob)
        if hg > 0.01 and abs(o) > 60:
            up = hg
            tip = (cx + o * 2.4, 1000 - 520 * up - 60 * abs(o) / 150 * up + 20 * ph)
        else: tip = (cx + o * 2.05 + 18 * ph * (0.4 + wg), ft - 18)
        p1 = (st[0] + o * 0.25, st[1] + 120); p2 = (tip[0] - sx * 30, tip[1] - 40 + 10 * ph)
        curl = (tip[0] + sx * 46, tip[1] - 40 - 10 * ph)
        pts = bez(st, p1, p2, tip, 14) + bez(tip, (tip[0] + sx * 20, tip[1] + 10), (curl[0] + sx * 10, curl[1] + 20), curl, 5)[1:]
        tentacle(pts, 38, 11, True, OCT_T if k % 2 else OCT_T2)
    # ---- the two front arms (poseable) ----
    def front(sx, ang):
        a = math.radians(ang if hg < 0.5 else 150); sh = (cx + sx * 175, 590 - bob); Lw = 250
        ph = math.sin(t * sp * 0.8 + sx)
        hx_, hy_ = sh[0] + sx * Lw * math.sin(a), sh[1] + Lw * math.cos(a)
        mid = (sh[0] + sx * Lw * 0.55 * math.sin(a + 0.35 * ph), sh[1] + Lw * 0.55 * math.cos(a + 0.35 * ph))
        curl = (hx_ + sx * 30 * math.cos(a), hy_ - 30)
        pts = bez(sh, mid, (hx_, hy_ - 10), (hx_, hy_), 12) + bez((hx_, hy_), (hx_ + sx * 30, hy_ + 10), (curl[0] + sx * 20, curl[1] + 10), curl, 4)[1:]
        tentacle(pts, 34, 12, True, OCT_T)
    # ---- the head (mantle) ----
    hx, hy = cx, _OCT_HY - bob
    for sx, ang in ((-1, -arm_l), (1, arm)):
        if abs(ang) < 70 and hg < 0.5: front(sx, abs(ang))
    E(hx - 250, hy - 280, hx + 250, hy + 300, fill=OCT_T, outline=OUTL, width=7)
    E(hx - 200, hy - 250, hx + 120, hy - 40, fill=(80, 205, 212))                                       # shine
    for (dx, dy, r) in ((-150, -150, 34), (-40, -215, 26), (90, -175, 38), (175, -60, 22), (-195, -30, 20), (40, -110, 18)):
        C(hx + dx, hy + dy, r, fill=OCT_L, outline=OCT_L2, width=3)
    # coral flower
    fx_, fy_ = hx + 175, hy - 210
    for j in range(5):
        aa = j * 2 * math.pi / 5 + 0.3; C(fx_ + 42 * math.cos(aa), fy_ + 42 * math.sin(aa), 36, fill=OCT_FL, outline=OUTL, width=4)
    C(fx_, fy_, 26, fill=(255, 220, 80), outline=OUTL, width=4)
    # eyes
    lx_, ly_ = look; shut = laugh or blink
    for sx in (-1, 1):
        ex, ey = hx + sx * 100, hy + 40
        if laugh: d.arc([(ex - 52) * Kx, (ey - 18) * Kx, (ex + 52) * Kx, (ey + 46) * Kx], 200, 340, fill=OUTL, width=12 * Kx)
        elif shut or (wink and sx == 1): d.arc([(ex - 52) * Kx, (ey - 30) * Kx, (ex + 52) * Kx, (ey + 24) * Kx], 20, 160, fill=OUTL, width=11 * Kx)
        else:
            rr = 1.15 if shock else 1.0
            E(ex - 66 * rr, ey - 74 * rr, ex + 66 * rr, ey + 74 * rr, fill=(255, 255, 255), outline=OUTL, width=6)
            E(ex - 44 + lx_, ey - 52 + ly_, ex + 44 + lx_, ey + 52 + ly_, fill=(40, 70, 170))
            E(ex - 27 + lx_, ey - 32 + ly_, ex + 27 + lx_, ey + 32 + ly_, fill=(15, 18, 30))
            C(ex + 15 + lx_, ey - 20 + ly_, 14, fill=(255, 255, 255)); C(ex - 11 + lx_, ey + 18 + ly_, 6, fill=(255, 255, 255))
            for j in (-1, 0, 1): LN([(ex + j * 24 + sx * 10, ey - 70 * rr), (ex + j * 32 + sx * 16, ey - 92 * rr)], OUTL, 5)
        lift = 24 if brows == 1 else 0; sad = brows == 2
        d.arc([(ex - 50) * Kx, (ey - 140 - lift) * Kx, (ex + 50) * Kx, (ey - 100 - lift) * Kx], 200 + (20 * sx if sad else 0), 340 + (20 * sx if sad else 0), fill=OUTL, width=9 * Kx)
    # cheeks + mouth
    bl = Image.new("RGBA", L.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(bl)
    for sx in (-1, 1): bd.ellipse([(hx + sx * 175 - 36) * Kx, (hy + 110) * Kx, (hx + sx * 175 + 36) * Kx, (hy + 150) * Kx], fill=(255, 125, 175, 215))
    L.alpha_composite(bl); d = ImageDraw.Draw(L)
    op = 0.0 if not (mouth > 0.08 or shock or laugh) else (0.85 if laugh else max(mouth, 0.7 if shock else 0))
    my = hy + 165
    if op > 0:
        E(hx - 48, my - 12, hx + 48, my + 4 + 52 * op, fill=(150, 40, 80), outline=OUTL, width=5)
        E(hx - 26, my + 24 * op, hx + 26, my + 4 + 48 * op, fill=(255, 120, 150))
    else:
        d.arc([(hx - 50) * Kx, (my - 34) * Kx, (hx + 50) * Kx, (my + 16) * Kx], 20, 160, fill=OUTL, width=7 * Kx)
    for sx, ang in ((-1, -arm_l), (1, arm)):
        if abs(ang) >= 70 or hg >= 0.5: front(sx, abs(ang))
    return L.resize((max(2, int(OCT_LW * s)), max(2, int(OCT_LH * s))), Image.LANCZOS)

def tula(img, x, base, s=0.5, t=0.0, mirror=False, tilt=0.0, hop=0.0, **kw):
    """paste Tula with her arm tips at (x, base)."""
    L = tula_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    up = hop * 70 * s / 0.5 * abs(math.sin(t * 7)) if hop > 0 else 0.0
    if abs(tilt) > 0.1: L = L.rotate(tilt, resample=Image.BICUBIC, center=(L.width / 2, L.height * 0.97))
    ox = (OCT_LW / 2 - _OCT_CX) * s * (-1 if mirror else 1)
    img.paste(L, (int(x - L.width / 2 + ox), int(base - L.height + (OCT_LH - _OCT_FT) * s - up)), L)
    return L

def tula_head_top(x, base, s):
    """top of the head (the flower sticks out a bit higher)."""
    return x, base - (_OCT_FT - _OCT_HY + 290) * s

def tula_head(x, base, s):
    return x, base - (_OCT_FT - _OCT_HY) * s

def tula_bloop(amp=0.2, n=3):
    """bloop-bloop: rising bubbly pops."""
    out = []
    for k in range(n):
        dur = 0.12; tt = np.arange(int(dur * SR)) / SR
        f = 300 + 900 * (tt / dur) ** 0.6 + 120 * k
        ph = 2 * np.pi * np.cumsum(f) / SR; env = np.sin(np.pi * tt / dur) ** 1.5
        out.append(np.sin(ph) * env * amp * 0.6); out.append(np.zeros(int(0.06 * SR)))
    return np.concatenate(out)

def tula_bloop_sfx(mix, st, amp=0.2, n=3):
    """bloop-bloop bubble sound (Tula's signature)."""
    mix.add(st, tula_bloop(amp, n))

def tula_sticker(img, s, x, feet, outline=14, mirror=False, t=0.0, tilt=0.0, **kw):
    """Tula with a thick white sticker outline (covers/thumbnails)."""
    from PIL import ImageFilter
    L = tula_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    if abs(tilt) > 0.1: L = L.rotate(tilt, expand=True, resample=Image.BICUBIC)
    bb = L.getbbox()
    if bb: L = L.crop((bb[0], bb[1], bb[2], bb[3]))
    m = Image.fromarray(np.array(L)[:, :, 3]).filter(ImageFilter.MaxFilter(outline * 2 + 1))
    W2 = Image.new("RGBA", L.size, (255, 255, 255, 0)); W2.putalpha(m)
    pos = (int(x - L.width / 2), int(feet - L.height)); img.paste(W2, pos, W2); img.paste(L, pos, L)
    return img

FRIEND_PITCH["tula"] = 1.28

# ---------------- DEX THE DINO (2026-12-22 friend) ----------------
# mint-green baby dinosaur with ORANGE back spikes, a cream striped belly, stubby legs, tiny T-rex arms and HALF of his
# white EGGSHELL (lilac spots, zig-zag edge) still on his head as a hat; big brown eyes; he can only do a TINY squeaky
# roar: catchphrase "Tiny ROAR!" (kids copy it with claw hands); signature sound = squeaky "rawr!".
DINO_G = (110, 205, 140); DINO_G2 = (70, 170, 110); DINO_M = (160, 228, 180); DINO_O = (255, 150, 40); DINO_O2 = (230, 110, 25)
DINO_C = (252, 240, 200); DINO_SH = (255, 255, 250); DINO_SP = (200, 170, 240)
DINO_LW, DINO_LH = 900, 1040
_DN_CX, _DN_FT = 450, 1020

def dex_layer(s=1.0, t=0.0, mouth=0.0, laugh=False, blink=False, look=(0, 0), arm=30, arm_l=-30, run=0.0,
              brows=0, shock=False, wink=False, roar=0.0, shell=True):
    """arm / arm_l = the tiny arms (0 down, 90 out, 170 up); roar 0..1 = TINY ROAR pose (claws up, mouth wide, wobble);
    run 0..1 = stubby legs stomp. shell=False drops the eggshell hat. Unmirrored Dex faces RIGHT a little."""
    Kx = 2; L = Image.new("RGBA", (DINO_LW * Kx, DINO_LH * Kx), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    def E(x0, y0, x1, y1, **kw):
        if "width" in kw: kw["width"] = int(kw["width"] * Kx)
        d.ellipse([x0 * Kx, y0 * Kx, max(x0 + 1, x1) * Kx, max(y0 + 1, y1) * Kx], **kw)
    def C(x, y, r, **kw): E(x - r, y - r, x + r, y + r, **kw)
    def P(pts, **kw):
        w = kw.pop("width", 0); d.polygon([(x * Kx, y * Kx) for x, y in pts], **kw)
        if w: d.line([(x * Kx, y * Kx) for x, y in pts + [pts[0]]], fill=OUTL, width=int(w * Kx), joint="curve")
    def LN(pts, col, w): d.line([(x * Kx, y * Kx) for x, y in pts], fill=col, width=int(w * Kx), joint="curve")
    cx, ft = _DN_CX, _DN_FT; rk = clamp(roar)
    st = math.sin(t * 9) * run; bob = 10 * abs(math.sin(t * 9)) * run + 6 * rk * abs(math.sin(t * 30))
    wob = 4 * rk * math.sin(t * 40)
    # ---- tail (behind, to the right) with orange spikes ----
    tp = []
    for i in range(15):
        q = i / 14; tp.append((cx + 150 + 250 * q + 30 * math.sin(q * 3 + t * 2) * 0.3, 880 - bob + 40 * q - 150 * q * q + 8 * math.sin(t * 3 + q * 4)))
    for i, (x, y) in enumerate(tp): C(x, y, 62 - 46 * i / 14 + 5, fill=OUTL)
    for i, (x, y) in enumerate(tp): C(x, y, 62 - 46 * i / 14, fill=DINO_G if i % 2 else DINO_G2)
    for i in range(3, 14, 3):
        x, y = tp[i]; r = 62 - 46 * i / 14; nx, ny = tp[i + 1][0] - tp[i - 1][0], tp[i + 1][1] - tp[i - 1][1]; ln = math.hypot(nx, ny) or 1
        ox, oy = ny / ln, -nx / ln
        if oy > 0: ox, oy = -ox, -oy
        P([(x - nx / ln * r * 0.5 + ox * r * 0.6, y - ny / ln * r * 0.5 + oy * r * 0.6), (x + ox * (r + 36), y + oy * (r + 36)), (x + nx / ln * r * 0.5 + ox * r * 0.6, y + ny / ln * r * 0.5 + oy * r * 0.6)], fill=DINO_O, width=4)
    # ---- legs ----
    for sx in (-1, 1):
        lift = 30 * max(0, st * sx); lx = cx + sx * 115
        E(lx - 82, 880 - lift - bob, lx + 82, ft - lift, fill=DINO_G, outline=OUTL, width=6)
        for j in (-1, 0, 1): C(lx + j * 38, ft - 18 - lift, 13, fill=DINO_C, outline=OUTL, width=3)
    # ---- body + belly ----
    by = -bob
    E(cx - 225 + wob, 560 + by, cx + 225 + wob, 990 + by, fill=DINO_G, outline=OUTL, width=7)
    E(cx - 150 + wob, 610 + by, cx + 150 + wob, 965 + by, fill=DINO_C, outline=OUTL, width=4)
    for k in range(4):
        yy = 680 + 70 * k + by; hw = 130 - 12 * abs(k - 1.5) * 4
        d.arc([(cx - hw + wob) * Kx, (yy - 26) * Kx, (cx + hw + wob) * Kx, (yy + 26) * Kx], 20, 160, fill=(225, 205, 150), width=5 * Kx)
    # ---- tiny arms ----
    def tiny_arm(sx, ang):
        a = math.radians(ang); sh = (cx + sx * 185 + wob, 660 + by); Ln = 105
        hx, hy = sh[0] + sx * Ln * math.sin(a), sh[1] + Ln * math.cos(a)
        LN([sh, (hx, hy)], OUTL, 58); LN([sh, (hx, hy)], DINO_G, 46)
        C(hx, hy, 30, fill=DINO_G, outline=OUTL, width=5)
        for j in (-1, 1):
            ca = a + j * 0.45; P([(hx + 20 * sx * math.sin(ca) - 8, hy + 20 * math.cos(ca)), (hx + 46 * sx * math.sin(ca), hy + 46 * math.cos(ca)), (hx + 20 * sx * math.sin(ca) + 8, hy + 20 * math.cos(ca))], fill=DINO_C, width=3)
    aR = arm if rk < 0.3 else 150 + 10 * math.sin(t * 20); aL = -arm_l if rk < 0.3 else 150 + 10 * math.sin(t * 20 + 1)
    # ---- head ----
    hx0, hy0 = cx + wob, 360 - bob
    # back spikes peeking over the head (right side)
    for (ang, sz) in ((-60, 70), (-35, 80), (-12, 66)):
        a = math.radians(ang); bx, by_ = hx0 + 225 * math.cos(a), hy0 + 190 * math.sin(a)
        nx, ny = math.cos(a), math.sin(a)
        P([(bx - ny * 34, by_ + nx * 34), (bx + nx * sz, by_ + ny * sz), (bx + ny * 34, by_ - nx * 34)], fill=DINO_O, width=5)
    E(hx0 - 240, hy0 - 200, hx0 + 240, hy0 + 205, fill=DINO_G, outline=OUTL, width=7)
    E(hx0 - 190, hy0 - 175, hx0 + 60, hy0 - 40, fill=(140, 220, 165))                          # shine
    E(hx0 - 160, hy0 + 30, hx0 + 160, hy0 + 195, fill=DINO_M, outline=OUTL, width=5)            # muzzle
    for sx in (-1, 1): E(hx0 + sx * 48 - 14, hy0 + 62, hx0 + sx * 48 + 14, hy0 + 82, fill=(60, 120, 80))
    for sx in (-1, 1): C(hx0 + sx * 205, hy0 + 30, 14, fill=DINO_G2)                         # freckles
    # eyes
    lx_, ly_ = look; shut = laugh or blink
    for sx in (-1, 1):
        ex, ey = hx0 + sx * 100, hy0 - 60
        if laugh: d.arc([(ex - 52) * Kx, (ey - 18) * Kx, (ex + 52) * Kx, (ey + 46) * Kx], 200, 340, fill=OUTL, width=12 * Kx)
        elif shut or (wink and sx == 1): d.arc([(ex - 52) * Kx, (ey - 30) * Kx, (ex + 52) * Kx, (ey + 24) * Kx], 20, 160, fill=OUTL, width=11 * Kx)
        else:
            rr = 1.15 if shock else 1.0
            E(ex - 62 * rr, ey - 70 * rr, ex + 62 * rr, ey + 70 * rr, fill=(255, 255, 255), outline=OUTL, width=6)
            E(ex - 42 + lx_, ey - 48 + ly_, ex + 42 + lx_, ey + 48 + ly_, fill=(140, 85, 40))
            E(ex - 26 + lx_, ey - 30 + ly_, ex + 26 + lx_, ey + 30 + ly_, fill=(20, 15, 10))
            C(ex + 14 + lx_, ey - 18 + ly_, 13, fill=(255, 255, 255)); C(ex - 10 + lx_, ey + 17 + ly_, 6, fill=(255, 255, 255))
        lift = 24 if (brows == 1 or rk > 0.3) else 0; sad = brows == 2
        if rk > 0.3: d.line([((ex - 50) * Kx, (ey - 112) * Kx), ((ex + 40) * Kx, (ey - 96 + sx * 0) * Kx)] if sx > 0 else [((ex - 40) * Kx, (ey - 96) * Kx), ((ex + 50) * Kx, (ey - 112) * Kx)], fill=OUTL, width=10 * Kx)
        else: d.arc([(ex - 48) * Kx, (ey - 130 - lift) * Kx, (ex + 48) * Kx, (ey - 92 - lift) * Kx], 200 + (20 * sx if sad else 0), 340 + (20 * sx if sad else 0), fill=OUTL, width=9 * Kx)
    # cheeks
    bl = Image.new("RGBA", L.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(bl)
    for sx in (-1, 1): bd.ellipse([(hx0 + sx * 180 - 38) * Kx, (hy0 + 50) * Kx, (hx0 + sx * 180 + 38) * Kx, (hy0 + 92) * Kx], fill=(255, 130, 160, 200))
    L.alpha_composite(bl); d = ImageDraw.Draw(L)
    # mouth (never teeth)
    op = max(rk, 0.0 if not (mouth > 0.08 or shock or laugh) else (0.85 if laugh else max(mouth, 0.7 if shock else 0)))
    my = hy0 + 128
    if op > 0:
        E(hx0 - 60 - 20 * rk, my - 14, hx0 + 60 + 20 * rk, my + 6 + 56 * op, fill=(150, 40, 70), outline=OUTL, width=5)
        E(hx0 - 30, my + 22 * op, hx0 + 30, my + 4 + 50 * op, fill=(255, 125, 150))
    else:
        d.arc([(hx0 - 70) * Kx, (my - 44) * Kx, (hx0 + 70) * Kx, (my + 20) * Kx], 20, 160, fill=OUTL, width=7 * Kx)
    # eggshell hat (tilted, zig-zag edge, lilac spots)
    if shell:
        sx0, sy0, tl = hx0 - 50, hy0 - 205, math.radians(-14)
        ca, sa = math.cos(tl), math.sin(tl)
        def R(px, py): return (sx0 + px * ca - py * sa, sy0 + px * sa + py * ca)
        top = [R(115 * math.cos(math.pi + math.pi * j / 16), 120 * math.sin(math.pi + math.pi * j / 16)) for j in range(17)]
        zz = [R(115 - 230 * j / 8, 0 if j % 2 == 0 else 34) for j in range(9)]
        P(top + zz[1:-1], fill=DINO_SH, width=6)
        for (px, py, r) in ((-50, -60, 17), (25, -88, 13), (60, -40, 15), (-5, -25, 10)):
            c = R(px, py); C(c[0], c[1], r, fill=DINO_SP)
    # arms in front
    tiny_arm(-1, aL); tiny_arm(1, aR)
    return L.resize((max(2, int(DINO_LW * s)), max(2, int(DINO_LH * s))), Image.LANCZOS)

def dex(img, x, base, s=0.5, t=0.0, mirror=False, tilt=0.0, hop=0.0, **kw):
    """paste Dex with his feet at (x, base) (the body centre is at x; the tail sticks out to one side)."""
    L = dex_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    up = hop * 70 * s / 0.5 * abs(math.sin(t * 7)) if hop > 0 else 0.0
    if abs(tilt) > 0.1: L = L.rotate(tilt, resample=Image.BICUBIC, center=(L.width / 2, L.height * 0.97))
    ox = (DINO_LW / 2 - _DN_CX) * s * (-1 if mirror else 1)
    img.paste(L, (int(x - L.width / 2 + ox), int(base - L.height + (DINO_LH - _DN_FT) * s - up)), L)
    return L

def dex_head_top(x, base, s):
    """top of the eggshell hat."""
    return x, base - (_DN_FT - 30) * s

def dex_head(x, base, s):
    return x, base - (_DN_FT - 360) * s

def dex_rawr(amp=0.2, n=1):
    """a TINY squeaky roar: 'rawr!' (pitch up then down, a little growl wobble)."""
    out = []
    for k in range(n):
        dur = 0.42; tt = np.arange(int(dur * SR)) / SR; q = tt / dur
        f = 520 + 520 * np.sin(np.pi * q) ** 0.8 - 120 * q
        ph = 2 * np.pi * np.cumsum(f) / SR; growl = 1 + 0.45 * np.sin(2 * np.pi * 38 * tt)
        env = np.minimum(1, tt / 0.03) * (1 - q) ** 0.7
        sig = (np.sin(ph) + 0.35 * np.sin(2 * ph) + 0.15 * np.sin(3 * ph)) * growl * env
        out.append(sig * amp * 0.55); out.append(np.zeros(int(0.08 * SR)))
    return np.concatenate(out)

def dex_rawr_sfx(mix, st, amp=0.2, n=1):
    """Dex's signature tiny roar."""
    mix.add(st, dex_rawr(amp, n))

def dex_stomp_sfx(mix, st, amp=0.15, n=3, gap=0.28):
    """little stomp-stomp steps."""
    for k in range(n): mix.thud(st + k * gap, amp)

def dex_sticker(img, s, x, feet, outline=14, mirror=False, t=0.0, tilt=0.0, **kw):
    """Dex with a thick white sticker outline (covers/thumbnails)."""
    from PIL import ImageFilter
    L = dex_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    if abs(tilt) > 0.1: L = L.rotate(tilt, expand=True, resample=Image.BICUBIC)
    bb = L.getbbox()
    if bb: L = L.crop((bb[0], bb[1], bb[2], bb[3]))
    m = Image.fromarray(np.array(L)[:, :, 3]).filter(ImageFilter.MaxFilter(outline * 2 + 1))
    W2 = Image.new("RGBA", L.size, (255, 255, 255, 0)); W2.putalpha(m)
    pos = (int(x - L.width / 2), int(feet - L.height)); img.paste(W2, pos, W2); img.paste(L, pos, L)
    return img

FRIEND_PITCH["dex"] = 1.15

# ---------------- CAMMY THE CHAMELEON (2026-12-23 friend) ----------------
# a VIOLET baby chameleon with a sunny-YELLOW belly, a yellow-orange crest (casque) on top of his head, two big round
# TURRET EYES with teal irises that can look two ways at once, mitten hands/feet and a RAINBOW-STRIPED CURLY TAIL.
# Super power: he CHANGES COLOUR (col=...) and can almost DISAPPEAR (fade=1 -> only his eyes stay visible).
# Catchphrase "Blink-blink... COLOR SWITCH!"; signature sound = sparkly "bling-bling-shwing" (cammy_switch_sfx).
CAM_V = (170, 80, 210); CAM_Y = (255, 222, 95); CAM_CR = (255, 180, 40); CAM_IR = (30, 175, 160)
CAM_RAIN = [(235, 70, 70), (255, 150, 40), (255, 215, 50), (80, 190, 90), (60, 140, 235), (160, 90, 220)]
CAM_LW, CAM_LH = 1000, 1040
_CM_CX, _CM_FT = 450, 1020

def _cam_dark(c, k=0.78): return tuple(int(v * k) for v in c)
def _cam_light(c, k=0.35): return tuple(int(v + (255 - v) * k) for v in c)
def cammy_rainbow(t, speed=1.0):
    import colorsys
    r, g, b = colorsys.hsv_to_rgb((t * speed * 0.35) % 1.0, 0.62, 0.92); return (int(r * 255), int(g * 255), int(b * 255))

def cammy_layer(s=1.0, t=0.0, mouth=0.0, laugh=False, blink=False, look=(0, 0), arm=30, arm_l=-30, run=0.0,
                brows=0, shock=False, wink=False, col=None, fade=0.0, shimmer=0.0, silly=0.0):
    """arm / arm_l: 0 down, 90 out, 170 up. col = body colour (default violet); shimmer 0..1 blends toward a cycling
    rainbow colour; fade 0..1 = camouflage (the body vanishes, the eyes stay); silly 0..1 = the eyes roll two ways.
    Unmirrored Cammy faces a little to the LEFT; his curly tail sticks out to the right."""
    Kx = 2; body = col or CAM_V
    if shimmer > 0:
        rc = cammy_rainbow(t, 2.0); body = tuple(int(body[i] * (1 - shimmer) + rc[i] * shimmer) for i in range(3))
    dark = _cam_dark(body); lite = _cam_light(body)
    L = Image.new("RGBA", (CAM_LW * Kx, CAM_LH * Kx), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    E2 = Image.new("RGBA", L.size, (0, 0, 0, 0)); de = ImageDraw.Draw(E2)
    def E(x0, y0, x1, y1, dd=None, **kw):
        if "width" in kw: kw["width"] = int(kw["width"] * Kx)
        (dd or d).ellipse([x0 * Kx, y0 * Kx, max(x0 + 1, x1) * Kx, max(y0 + 1, y1) * Kx], **kw)
    def C(x, y, r, dd=None, **kw): E(x - r, y - r, x + r, y + r, dd, **kw)
    def P(pts, dd=None, **kw):
        w = kw.pop("width", 0); (dd or d).polygon([(x * Kx, y * Kx) for x, y in pts], **kw)
        if w: (dd or d).line([(x * Kx, y * Kx) for x, y in pts + [pts[0]]], fill=OUTL, width=int(w * Kx), joint="curve")
    def LN(pts, c, w, dd=None): (dd or d).line([(x * Kx, y * Kx) for x, y in pts], fill=c, width=int(w * Kx), joint="curve")
    cx, ft = _CM_CX, _CM_FT
    st = math.sin(t * 9) * run; bob = 10 * abs(math.sin(t * 9)) * run
    # ---- rainbow curly tail (behind): a clear spiral, banded like a rainbow ----
    tcx, tcy = cx + 285 + 6 * math.sin(t * 2), 735 - bob
    pts = [(cx + 150, 900 - bob), (cx + 230, 905 - bob)]
    for i in range(60):
        q = i / 59; th = math.pi / 2 + q * 2.4 * math.pi; r = 165 * (1 - 0.72 * q)
        pts.append((tcx - r * math.cos(th), tcy + r * math.sin(th)))
    n = len(pts)
    def tw(i): return 46 - 26 * i / (n - 1)
    for i in range(n - 1): C(pts[i][0], pts[i][1], tw(i) / 2 + 6, fill=OUTL); LN([pts[i], pts[i + 1]], OUTL, tw(i) + 12)
    C(pts[-1][0], pts[-1][1], tw(n - 1) / 2 + 6, fill=OUTL)
    for i in range(n - 1):
        cc = CAM_RAIN[(i * 6 // n) % 6]; C(pts[i][0], pts[i][1], tw(i) / 2, fill=cc); LN([pts[i], pts[i + 1]], cc, tw(i))
    C(pts[-1][0], pts[-1][1], tw(n - 1) / 2, fill=CAM_RAIN[5])
    # ---- legs + mitten feet ----
    for sx in (-1, 1):
        lift = 30 * max(0, st * sx); lx = cx + sx * 110
        E(lx - 70, 860 - lift - bob, lx + 70, ft - 30 - lift, fill=body, outline=OUTL, width=6)
        E(lx - 95 + sx * 10, ft - 70 - lift, lx + 95 + sx * 10, ft - lift, fill=body, outline=OUTL, width=6)
        d.line([((lx + sx * 10) * Kx, (ft - 70 - lift) * Kx), ((lx + sx * 10) * Kx, (ft - 30 - lift) * Kx)], fill=OUTL, width=4 * Kx)
    # ---- body + belly ----
    by = -bob
    E(cx - 205, 560 + by, cx + 205, 985 + by, fill=body, outline=OUTL, width=7)
    for (px, py, r) in ((-175, 700, 18), (-160, 800, 14), (170, 690, 16), (168, 790, 20), (-120, 600, 12), (125, 610, 13)):
        C(cx + px, py + by, r, fill=dark)
    E(cx - 135, 615 + by, cx + 135, 960 + by, fill=CAM_Y, outline=OUTL, width=4)
    for k in range(3):
        yy = 690 + 85 * k + by; hw = 115 - 8 * abs(k - 1) * 3
        d.arc([(cx - hw) * Kx, (yy - 24) * Kx, (cx + hw) * Kx, (yy + 24) * Kx], 20, 160, fill=(245, 195, 70), width=5 * Kx)
    # ---- arms (drawn after the head so the hands show in front) ----
    def arm_(sx, ang):
        a = math.radians(ang); sh = (cx + sx * 170, 650 + by); Ln = 140
        hx, hy = sh[0] + sx * Ln * math.sin(a), sh[1] + Ln * math.cos(a)
        LN([sh, (hx, hy)], OUTL, 62); LN([sh, (hx, hy)], body, 50)
        C(hx, hy, 38, fill=body, outline=OUTL, width=5)
        ox, oy = sx * 30 * math.sin(a), 30 * math.cos(a)
        C(hx + ox * 0.9 - oy * 0.5 * sx, hy + oy * 0.9 + ox * 0.5 * sx, 20, fill=lite, outline=OUTL, width=4)
    # ---- head ----
    hx0, hy0 = cx, 360 - bob
    # crest (casque): a tall rounded fin with three scallops, behind the head
    crest = [(hx0 - 170, hy0 - 120)]
    for j in range(31):
        q = j / 30; x_ = hx0 - 170 + 330 * q
        crest.append((x_, hy0 - 150 - 170 * math.sin(math.pi * q) ** 0.8 - 22 * abs(math.sin(q * 3 * math.pi))))
    crest.append((hx0 + 160, hy0 - 120))
    P(crest, fill=_cam_light(body, 0.15), width=6)
    for k in range(3): C(hx0 - 95 + 100 * k, hy0 - 215 - 25 * (k == 1), 20, fill=CAM_Y, outline=OUTL, width=3)
    E(hx0 - 245, hy0 - 205, hx0 + 245, hy0 + 200, fill=body, outline=OUTL, width=7)
    E(hx0 - 180, hy0 - 180, hx0 + 40, hy0 - 70, fill=lite)                                     # shine
    # turret eyes (cones on the sides of the head)
    lx_, ly_ = look; ER = 80
    for sx in (-1, 1):
        ex, ey = hx0 + sx * 150, hy0 - 70
        C(ex, ey, ER + 34, fill=body, outline=OUTL, width=6)
        for k in range(5): C(ex + sx * (ER + 12) * math.cos(-0.9 + 0.45 * k), ey + (ER + 12) * math.sin(-0.9 + 0.45 * k), 7, fill=dark)
        shut = laugh or blink or (wink and sx == 1)
        if laugh: de.arc([(ex - 52) * Kx, (ey - 18) * Kx, (ex + 52) * Kx, (ey + 46) * Kx], 200, 340, fill=OUTL, width=12 * Kx)
        elif shut: de.arc([(ex - 52) * Kx, (ey - 30) * Kx, (ex + 52) * Kx, (ey + 24) * Kx], 20, 160, fill=OUTL, width=11 * Kx)
        else:
            rr = 1.12 if shock else 1.0
            C(ex, ey, ER * rr, de, fill=(255, 255, 255), outline=OUTL, width=5)
            if silly > 0:
                ang = t * 6 * sx + (0 if sx > 0 else 2.0); gx, gy = 26 * silly * math.cos(ang), 26 * silly * math.sin(ang)
            else: gx, gy = 0, 0
            ix, iy = ex + lx_ * 0.9 + gx, ey + ly_ * 0.9 + gy
            C(ix, iy, 46, de, fill=CAM_IR); C(ix, iy, 26, de, fill=(15, 20, 25))
            C(ix + 14, iy - 16, 12, de, fill=(255, 255, 255)); C(ix - 10, iy + 14, 6, de, fill=(255, 255, 255))
        lift = 22 if brows == 1 else 0; sad = brows == 2
        de.arc([(ex - 58) * Kx, (ey - ER - 72 - lift) * Kx, (ex + 58) * Kx, (ey - ER - 30 - lift) * Kx],
               200 + (20 * sx if sad else 0), 340 + (20 * sx if sad else 0), fill=OUTL, width=9 * Kx)
    # nostrils + cheeks
    for sx in (-1, 1): C(hx0 + sx * 34, hy0 + 40, 9, fill=dark)
    bl = Image.new("RGBA", L.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(bl)
    for sx in (-1, 1): bd.ellipse([(hx0 + sx * 175 - 40) * Kx, (hy0 + 70) * Kx, (hx0 + sx * 175 + 40) * Kx, (hy0 + 112) * Kx], fill=(255, 120, 170, 190))
    L.alpha_composite(bl); d = ImageDraw.Draw(L)
    # mouth: a wide chameleon smile (never teeth)
    op = 0.0 if not (mouth > 0.08 or shock or laugh) else (0.85 if laugh else max(mouth, 0.7 if shock else 0))
    my = hy0 + 120
    if op > 0:
        E(hx0 - 110, my - 22, hx0 + 110, my + 10 + 60 * op, fill=(140, 35, 75), outline=OUTL, width=6)
        E(hx0 - 50, my + 18 * op, hx0 + 50, my + 6 + 54 * op, fill=(255, 120, 150))
    else:
        d.arc([(hx0 - 150) * Kx, (my - 80) * Kx, (hx0 + 150) * Kx, (my + 30) * Kx], 15, 165, fill=OUTL, width=8 * Kx)
        for sx in (-1, 1): d.line([((hx0 + sx * 150) * Kx, (my - 30) * Kx), ((hx0 + sx * 166) * Kx, (my - 44) * Kx)], fill=OUTL, width=6 * Kx)
    arm_(-1, -arm_l); arm_(1, arm)
    if fade > 0:
        a = np.array(L); a[:, :, 3] = (a[:, :, 3].astype(np.float32) * (1 - 0.94 * clamp(fade))).astype(np.uint8); L = Image.fromarray(a)
    L.alpha_composite(E2)
    return L.resize((max(2, int(CAM_LW * s)), max(2, int(CAM_LH * s))), Image.LANCZOS)

def cammy(img, x, base, s=0.5, t=0.0, mirror=False, tilt=0.0, hop=0.0, **kw):
    """paste Cammy with his feet at (x, base) (the body centre is at x; the curly tail sticks out to one side)."""
    L = cammy_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    up = hop * 70 * s / 0.5 * abs(math.sin(t * 7)) if hop > 0 else 0.0
    if abs(tilt) > 0.1: L = L.rotate(tilt, resample=Image.BICUBIC, center=(L.width / 2, L.height * 0.97))
    ox = (CAM_LW / 2 - _CM_CX) * s * (-1 if mirror else 1)
    img.paste(L, (int(x - L.width / 2 + ox), int(base - L.height + (CAM_LH - _CM_FT) * s - up)), L)
    return L

def cammy_head_top(x, base, s): return x, base - (_CM_FT - 80) * s
def cammy_head(x, base, s): return x, base - (_CM_FT - 360) * s

def cammy_switch(amp=0.2):
    """'bling-bling-SHWING': a sparkly rising arpeggio + a shimmer sweep (the colour-switch sound)."""
    dur = 0.9; out = np.zeros(int(dur * SR)); tt = np.arange(len(out)) / SR
    for k, f in enumerate((1046.5, 1318.5, 1568.0, 2093.0, 2637.0)):
        st = int(k * 0.07 * SR); seg = tt[:len(out) - st]; env = np.exp(-seg * 7)
        out[st:] += np.sin(2 * np.pi * f * seg) * env * 0.35
    f = 600 + 2400 * (tt / dur) ** 1.5; ph = 2 * np.pi * np.cumsum(f) / SR
    out += np.sin(ph) * np.sin(np.pi * tt / dur) * 0.18 * (1 + 0.5 * np.sin(2 * np.pi * 18 * tt))
    return out * amp

def cammy_switch_sfx(mix, st, amp=0.2): mix.add(st, cammy_switch(amp))
def cammy_blink_sfx(mix, st, amp=0.15):
    for k in range(2): mix.pop(st + 0.18 * k, amp); mix.tone(st + 0.18 * k, 1500 + 300 * k, 0.06, amp * 0.4, "glock")

def cammy_sticker(img, s, x, feet, outline=14, mirror=False, t=0.0, tilt=0.0, **kw):
    """Cammy with a thick white sticker outline (covers/thumbnails)."""
    from PIL import ImageFilter
    L = cammy_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    if abs(tilt) > 0.1: L = L.rotate(tilt, expand=True, resample=Image.BICUBIC)
    bb = L.getbbox()
    if bb: L = L.crop((bb[0], bb[1], bb[2], bb[3]))
    m = Image.fromarray(np.array(L)[:, :, 3]).filter(ImageFilter.MaxFilter(outline * 2 + 1))
    W2 = Image.new("RGBA", L.size, (255, 255, 255, 0)); W2.putalpha(m)
    pos = (int(x - L.width / 2), int(feet - L.height)); img.paste(W2, pos, W2); img.paste(L, pos, L)
    return img

FRIEND_PITCH["cammy"] = 1.2

# ---------------- FIZZ THE FIREFLY (2026-12-24 friend) ----------------
# a LIME-GREEN baby firefly with a big round head, huge brown eyes, rosy cheeks, two curly antennae with tiny glowing
# tips, see-through buzzing wings and a big round LEMON GLOW-BULB tail with orange stripes that LIGHTS UP.
# Super power: GLOW (glow=0..1 lights the dark, finds lost things at night) and quick zig-zag flying loops.
# Catchphrase "Zip, zap... GLOW TIME!"; signature sound = a zippy buzz + a rising "ping-ping-PING" (fizz_glow_sfx).
FZ_G = (125, 205, 55); FZ_GD = (85, 160, 35); FZ_Y = (255, 238, 110); FZ_YO = (255, 170, 50); FZ_IR = (120, 70, 35)
FZ_LW, FZ_LH = 1000, 1040
_FZ_CX, _FZ_FT = 500, 1020

def fizz_layer(s=1.0, t=0.0, mouth=0.0, laugh=False, blink=False, look=(0, 0), arm=30, arm_l=-30, run=0.0,
               brows=0, shock=False, wink=False, glow=0.25, buzz=1.0):
    """arm / arm_l: 0 down, 90 out, 170 up. glow 0..1 = how bright the tail bulb shines (a halo + light rays);
    buzz 0..1 = wing flutter. Unmirrored Fizz faces a little to the LEFT."""
    Kx = 2; body = FZ_G; dark = FZ_GD; lite = tuple(int(v + (255 - v) * 0.4) for v in body)
    L = Image.new("RGBA", (FZ_LW * Kx, FZ_LH * Kx), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    def E(x0, y0, x1, y1, dd=None, **kw):
        if "width" in kw: kw["width"] = int(kw["width"] * Kx)
        (dd or d).ellipse([x0 * Kx, y0 * Kx, max(x0 + 1, x1) * Kx, max(y0 + 1, y1) * Kx], **kw)
    def C(x, y, r, dd=None, **kw): E(x - r, y - r, x + r, y + r, dd, **kw)
    def LN(pts, c, w, dd=None): (dd or d).line([(x * Kx, y * Kx) for x, y in pts], fill=c, width=int(w * Kx), joint="curve")
    cx, ft = _FZ_CX, _FZ_FT
    bob = 12 * math.sin(t * 4.0); g = clamp(glow)
    # ---- glow halo (behind everything) ----
    if g > 0.02:
        hl = Image.new("RGBA", L.size, (0, 0, 0, 0)); hd = ImageDraw.Draw(hl)
        bx, byc = cx, 860 + bob
        for k in range(7):
            r = 190 + 50 * k + 10 * math.sin(t * 6); a = int(70 * g * (1 - k / 7))
            hd.ellipse([(bx - r) * Kx, (byc - r) * Kx, (bx + r) * Kx, (byc + r) * Kx], fill=(255, 245, 140, a))
        L.alpha_composite(hl); d = ImageDraw.Draw(L)
    # ---- wings (behind the head, buzzing) ----
    flap = math.sin(t * 38) * buzz
    wl = Image.new("RGBA", L.size, (0, 0, 0, 0)); wd = ImageDraw.Draw(wl)
    for sx in (-1, 1):
        ang = sx * (0.55 + 0.25 * flap)
        for j, (ln, wd_) in enumerate(((300, 120), (230, 90))):
            px, py = cx + sx * 120, 470 + bob + 30 * j
            pts = []
            for k in range(24):
                th = 2 * math.pi * k / 24; ex, ey = ln / 2 * math.cos(th) + ln / 2, wd_ / 2 * math.sin(th)
                rx = ex * math.cos(ang - math.pi / 2 * sx * 0.2) - ey * math.sin(ang)
                pts.append(((px + sx * rx * math.cos(0.35 + 0.3 * j)) * Kx, (py - rx * math.sin(0.9 - 0.25 * j) + ey) * Kx))
            wd.polygon(pts, fill=(215, 240, 255, 175)); wd.line(pts + [pts[0]], fill=(70, 130, 200, 255), width=5 * Kx)
    L.alpha_composite(wl); d = ImageDraw.Draw(L)
    # ---- glow bulb tail ----
    by = 860 + bob
    bulb = tuple(int((240, 222, 120)[i] * (1 - g) + (255, 248, 150)[i] * g) for i in range(3))
    E(cx - 165, by - 150, cx + 165, by + 155, fill=bulb, outline=OUTL, width=9)
    for k in range(2):
        yy = by - 60 + 85 * k
        d.arc([(cx - 150) * Kx, (yy - 40) * Kx, (cx + 150) * Kx, (yy + 40) * Kx], 10, 170, fill=FZ_YO, width=16 * Kx)
    E(cx - 110, by - 120, cx - 20, by - 60, fill=(255, 255, 230))
    if g > 0.3:
        for k in range(8):
            a = k * math.pi / 4 + t * 0.8; r0, r1 = 185, 185 + 60 * g
            LN([(cx + r0 * math.cos(a), by + r0 * math.sin(a)), (cx + r1 * math.cos(a), by + r1 * math.sin(a))], (255, 230, 90), 10)
    # ---- thorax ----
    E(cx - 120, 590 + bob, cx + 120, 760 + bob, fill=body, outline=OUTL, width=8)
    # ---- arms ----
    def arm_(sx, ang):
        a = math.radians(ang); sh = (cx + sx * 100, 640 + bob); Ln = 120
        hx, hy = sh[0] + sx * Ln * math.sin(a), sh[1] + Ln * math.cos(a)
        LN([sh, (hx, hy)], OUTL, 44); LN([sh, (hx, hy)], body, 32)
        C(hx, hy, 30, fill=body, outline=OUTL, width=5)
    # ---- antennae ----
    hx0, hy0 = cx, 360 + bob
    for sx in (-1, 1):
        sw = 10 * math.sin(t * 3 + sx)
        pts = [(hx0 + sx * 70, hy0 - 200), (hx0 + sx * 110 + sw, hy0 - 300), (hx0 + sx * 190 + sw, hy0 - 330), (hx0 + sx * 230 + sw, hy0 - 290)]
        LN(pts, OUTL, 26); LN(pts, dark, 14)
        tx, ty = pts[-1]
        C(tx, ty, 30, fill=FZ_Y, outline=OUTL, width=6)
        if g > 0.3: C(tx, ty, 14, fill=(255, 255, 235))
    # ---- head ----
    E(hx0 - 235, hy0 - 215, hx0 + 235, hy0 + 205, fill=body, outline=OUTL, width=9)
    E(hx0 - 170, hy0 - 185, hx0 + 10, hy0 - 95, fill=lite)
    lx_, ly_ = look
    for sx in (-1, 1):
        ex, ey = hx0 + sx * 98, hy0 - 10
        shut = laugh or blink or (wink and sx == 1)
        if laugh: d.arc([(ex - 55) * Kx, (ey - 20) * Kx, (ex + 55) * Kx, (ey + 50) * Kx], 200, 340, fill=OUTL, width=12 * Kx)
        elif shut: d.arc([(ex - 55) * Kx, (ey - 30) * Kx, (ex + 55) * Kx, (ey + 26) * Kx], 20, 160, fill=OUTL, width=11 * Kx)
        else:
            rr = 1.12 if shock else 1.0
            E(ex - 72 * rr, ey - 88 * rr, ex + 72 * rr, ey + 88 * rr, fill=(255, 255, 255), outline=OUTL, width=7)
            ix, iy = ex + lx_ * 0.8, ey + ly_ * 0.8 + 8
            C(ix, iy, 52, fill=FZ_IR); C(ix, iy, 30, fill=(20, 15, 10))
            C(ix + 16, iy - 20, 15, fill=(255, 255, 255)); C(ix - 12, iy + 16, 7, fill=(255, 255, 255))
        lift = 24 if brows == 1 else 0; sad = brows == 2
        d.arc([(ex - 60) * Kx, (ey - 150 - lift) * Kx, (ex + 60) * Kx, (ey - 100 - lift) * Kx],
              200 + (20 * sx if sad else 0), 340 + (20 * sx if sad else 0), fill=OUTL, width=9 * Kx)
    bl = Image.new("RGBA", L.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(bl)
    for sx in (-1, 1): bd.ellipse([(hx0 + sx * 170 - 42) * Kx, (hy0 + 70) * Kx, (hx0 + sx * 170 + 42) * Kx, (hy0 + 114) * Kx], fill=(255, 120, 150, 200))
    L.alpha_composite(bl); d = ImageDraw.Draw(L)
    op = 0.0 if not (mouth > 0.08 or shock or laugh) else (0.85 if laugh else max(mouth, 0.7 if shock else 0))
    my = hy0 + 110
    if op > 0:
        E(hx0 - 62, my - 16, hx0 + 62, my + 14 + 58 * op, fill=(140, 35, 60), outline=OUTL, width=6)
        E(hx0 - 30, my + 18 * op, hx0 + 30, my + 8 + 50 * op, fill=(255, 120, 150))
    else:
        d.arc([(hx0 - 70) * Kx, (my - 50) * Kx, (hx0 + 70) * Kx, (my + 26) * Kx], 20, 160, fill=OUTL, width=8 * Kx)
    arm_(-1, -arm_l); arm_(1, arm)
    return L.resize((max(2, int(FZ_LW * s)), max(2, int(FZ_LH * s))), Image.LANCZOS)

def fizz(img, x, base, s=0.5, t=0.0, mirror=False, tilt=0.0, hop=0.0, **kw):
    """paste Fizz with the bottom of the glow bulb at (x, base). Fizz FLIES: give base above the floor to hover."""
    L = fizz_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    up = hop * 70 * s / 0.5 * abs(math.sin(t * 7)) if hop > 0 else 0.0
    if abs(tilt) > 0.1: L = L.rotate(tilt, resample=Image.BICUBIC, center=(L.width / 2, L.height * 0.97))
    img.paste(L, (int(x - L.width / 2), int(base - L.height + (FZ_LH - _FZ_FT) * s - up)), L)
    return L

def fizz_head_top(x, base, s): return x, base - (_FZ_FT - 120) * s
def fizz_head(x, base, s): return x, base - (_FZ_FT - 360) * s

def fizz_glow(amp=0.2):
    """'zip-zap... ping-ping-PING': two zippy buzz sweeps, then a rising twinkly arpeggio."""
    dur = 1.1; out = np.zeros(int(dur * SR)); tt = np.arange(len(out)) / SR
    for k, (f0, f1) in enumerate(((400, 1400), (1400, 500))):
        a, b = int(k * 0.16 * SR), int((k * 0.16 + 0.14) * SR); seg = tt[: b - a]
        f = f0 + (f1 - f0) * seg / 0.14; ph = 2 * np.pi * np.cumsum(f) / SR
        out[a:b] += np.sign(np.sin(ph)) * 0.12 * np.sin(np.pi * seg / 0.14)
    for k, f in enumerate((1318.5, 1568.0, 2093.0)):
        st = int((0.42 + k * 0.13) * SR); seg = tt[:len(out) - st]; env = np.exp(-seg * (6 if k < 2 else 3.5))
        out[st:] += (np.sin(2 * np.pi * f * seg) + 0.3 * np.sin(4 * np.pi * f * seg)) * env * (0.3 if k < 2 else 0.42)
    return out * amp

def fizz_glow_sfx(mix, st, amp=0.2): mix.add(st, fizz_glow(amp))
def fizz_buzz_sfx(mix, st, amp=0.06, dur=0.8):
    n = int(dur * SR); tt = np.arange(n) / SR
    x = np.sign(np.sin(2 * np.pi * 220 * tt)) * (0.6 + 0.4 * np.sin(2 * np.pi * 31 * tt)) * np.sin(np.pi * tt / dur)
    mix.add(st, x * amp)

def fizz_sticker(img, s, x, feet, outline=14, mirror=False, t=0.0, tilt=0.0, **kw):
    """Fizz with a thick white sticker outline (covers/thumbnails)."""
    from PIL import ImageFilter
    L = fizz_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    if abs(tilt) > 0.1: L = L.rotate(tilt, expand=True, resample=Image.BICUBIC)
    bb = L.getbbox()
    if bb: L = L.crop((bb[0], bb[1], bb[2], bb[3]))
    m = Image.fromarray((np.array(L)[:, :, 3] > 160).astype(np.uint8) * 255).filter(ImageFilter.MaxFilter(outline * 2 + 1))
    W2 = Image.new("RGBA", L.size, (255, 255, 255, 0)); W2.putalpha(m)
    pos = (int(x - L.width / 2), int(feet - L.height)); img.paste(W2, pos, W2); img.paste(L, pos, L)
    return img

FRIEND_PITCH["fizz"] = 1.32

# ---------------- POPPY THE LLAMA (2026-12-25 friend) ----------------
# a CREAM super-fluffy baby llama girl (cloud-puff wool body, fluffy neck and top tuft), long banana ears with pink
# insides and little RAINBOW POM-POM tassels, big dark eyes with lashes, rosy cheeks, a soft peach muzzle, and a
# BERRY-MAGENTA PONCHO with a yellow zig-zag and a turquoise stripe + pom-pom fringe. Chocolate hooves.
# Super power: FLUFF (fluff=0..1 puffs her wool up into a giant soft cloud: a bouncy, soft landing, she can catch things)
# and a happy humming. Catchphrase "Hum-hum... FLUFF POWER!"; signature sound = a soft rising hum + a "poof" (poppy_fluff_sfx).
PL_C = (255, 246, 226); PL_CS = (238, 222, 196); PL_M = (205, 35, 120); PL_MD = (150, 20, 85); PL_HO = (105, 70, 50)
PL_MU = (255, 214, 190); PL_IR = (95, 60, 120)
PL_LW, PL_LH = 1100, 1400
_PL_CX, _PL_FT = 550, 1380

def poppy_layer(s=1.0, t=0.0, mouth=0.0, laugh=False, blink=False, look=(0, 0), arm=30, arm_l=-30, run=0.0,
                brows=0, shock=False, wink=False, fluff=0.0, hum=False):
    """arm / arm_l: 0 down, 90 out, 170 up. fluff 0..1 = how puffed-up the wool cloud is (1 = a giant soft cloud);
    hum = eyes shut + little music notes. Unmirrored Poppy faces a little to the LEFT."""
    Kx = 2; f = clamp(fluff)
    L = Image.new("RGBA", (PL_LW * Kx, PL_LH * Kx), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    def E(x0, y0, x1, y1, dd=None, **kw):
        if "width" in kw: kw["width"] = int(kw["width"] * Kx)
        (dd or d).ellipse([x0 * Kx, y0 * Kx, max(x0 + 1, x1) * Kx, max(y0 + 1, y1) * Kx], **kw)
    def C(x, y, r, dd=None, **kw): E(x - r, y - r, x + r, y + r, dd, **kw)
    def LN(pts, c, w, dd=None): (dd or d).line([(x * Kx, y * Kx) for x, y in pts], fill=c, width=int(w * Kx), joint="curve")
    def PG(pts, dd=None, **kw): (dd or d).polygon([(x * Kx, y * Kx) for x, y in pts], **kw)
    def cloud(cx_, cy_, rx, ry, n, rb, col, shade=True):
        """a fluffy wool cloud: outline bumps, fill bumps, then a soft inner fill."""
        bumps = [(cx_ + rx * math.cos(2 * math.pi * k / n), cy_ + ry * math.sin(2 * math.pi * k / n)) for k in range(n)]
        for (bx, by) in bumps: C(bx, by, rb + 9, fill=OUTL)
        E(cx_ - rx - 9, cy_ - ry - 9, cx_ + rx + 9, cy_ + ry + 9, fill=OUTL)
        for (bx, by) in bumps: C(bx, by, rb, fill=col)
        E(cx_ - rx, cy_ - ry, cx_ + rx, cy_ + ry, fill=col)
        if shade:
            for k in range(n):
                a = 2 * math.pi * (k + 0.5) / n
                if math.sin(a) > 0.2: d.arc([(cx_ + rx * 0.75 * math.cos(a) - rb * 0.6) * Kx, (cy_ + ry * 0.75 * math.sin(a) - rb * 0.6) * Kx,
                                             (cx_ + rx * 0.75 * math.cos(a) + rb * 0.6) * Kx, (cy_ + ry * 0.75 * math.sin(a) + rb * 0.6) * Kx], 30, 150, fill=PL_CS, width=6 * Kx)
    cx, ft = _PL_CX, _PL_FT
    bob = 6 * math.sin(t * 3.0)
    # ---- legs (behind the body) ----
    for sx in (-1, 1):
        lift = 40 * max(0.0, math.sin(t * 12 + (0 if sx < 0 else math.pi))) * run
        x0 = cx + sx * 95; y1 = ft - lift
        d.rounded_rectangle([(x0 - 40) * Kx, (1160) * Kx, (x0 + 40) * Kx, (y1 - 40) * Kx], radius=30 * Kx, fill=PL_C, outline=OUTL, width=8 * Kx)
        d.rounded_rectangle([(x0 - 46) * Kx, (y1 - 70) * Kx, (x0 + 46) * Kx, y1 * Kx], radius=20 * Kx, fill=PL_HO, outline=OUTL, width=7 * Kx)
        LN([(x0, y1 - 66), (x0, y1 - 4)], OUTL, 5)
    # ---- body cloud + poncho ----
    by = 990 + bob; rx, ry = 215 * (1 + 0.45 * f), 190 * (1 + 0.35 * f)
    cloud(cx, by, rx, ry, 14, 62 * (1 + 0.3 * f), PL_C)
    pw0, pw1, py0, py1 = 140, 260 + 70 * f, 820 + bob - 40 * f, 1060 + bob
    PG([(cx - pw0, py0), (cx + pw0, py0), (cx + pw1, py1), (cx, py1 + 60), (cx - pw1, py1)], fill=PL_M, outline=OUTL, width=8 * Kx)
    LN([(cx - pw0, py0), (cx + pw0, py0), (cx + pw1, py1), (cx, py1 + 60), (cx - pw1, py1), (cx - pw0, py0)], OUTL, 8)
    for j, (q, col, w) in enumerate(((0.45, (255, 215, 60), 14), (0.72, (40, 200, 200), 12))):
        yy = py0 + (py1 - py0) * q; hw = pw0 + (pw1 - pw0) * q
        if j == 0:
            pts = []; n = 10
            for k in range(n + 1):
                xx = cx - hw + 2 * hw * k / n; pts.append((xx, yy + (14 if k % 2 else -14)))
            LN(pts, col, w)
        else: LN([(cx - hw, yy), (cx + hw, yy + (36 if False else 0))], col, w)
    for k in range(9):
        q = k / 8; xx = cx - pw1 + 2 * pw1 * q; yy = py1 + 60 * (1 - abs(2 * q - 1)) + 18
        C(xx, yy, 18, fill=[(255, 215, 60), (40, 200, 200), (255, 140, 60)][k % 3], outline=OUTL, width=4)
    # ---- arms (fluffy, hoof hands) ----
    def arm_(sx, ang):
        a = math.radians(ang); sh = (cx + sx * 150, 880 + bob); Ln = 175
        hx, hy = sh[0] + sx * Ln * math.sin(a), sh[1] + Ln * math.cos(a)
        LN([sh, (hx, hy)], OUTL, 78); LN([sh, (hx, hy)], PL_C, 62)
        for q in (0.35, 0.7): C(sh[0] + (hx - sh[0]) * q, sh[1] + (hy - sh[1]) * q, 36, fill=PL_C)
        C(hx, hy, 34, fill=PL_HO, outline=OUTL, width=6)
    arm_(-1, -arm_l); arm_(1, arm)
    # ---- neck ----
    ny0, ny1 = 560 + bob, 860 + bob
    for k in range(6):
        yy = ny0 + (ny1 - ny0) * k / 5
        for sx in (-1, 1): C(cx + sx * 78, yy, 34, fill=OUTL)
    d.rectangle([(cx - 85) * Kx, ny0 * Kx, (cx + 85) * Kx, ny1 * Kx], fill=OUTL)
    for k in range(6):
        yy = ny0 + (ny1 - ny0) * k / 5
        for sx in (-1, 1): C(cx + sx * 78, yy, 26, fill=PL_C)
    d.rectangle([(cx - 77) * Kx, ny0 * Kx, (cx + 77) * Kx, (ny1 + 30) * Kx], fill=PL_C)
    # ---- ears (long bananas) + rainbow pom-pom tassels ----
    hx0, hy0 = cx, 420 + bob
    for sx in (-1, 1):
        sw = 4 * math.sin(t * 2.5 + sx)
        base_ = (hx0 + sx * 95, hy0 - 60); tip = (hx0 + sx * 175 + sw * 3, hy0 - 330)
        pts = []
        for k in range(13):
            q = k / 12; w_ = 48 * math.sin(math.pi * min(1.0, q * 1.1 + 0.05))
            mx = base_[0] + (tip[0] - base_[0]) * q + sx * 30 * math.sin(math.pi * q); my = base_[1] + (tip[1] - base_[1]) * q
            pts.append((mx - w_, my))
        for k in range(12, -1, -1):
            q = k / 12; w_ = 48 * math.sin(math.pi * min(1.0, q * 1.1 + 0.05))
            mx = base_[0] + (tip[0] - base_[0]) * q + sx * 30 * math.sin(math.pi * q); my = base_[1] + (tip[1] - base_[1]) * q
            pts.append((mx + w_, my))
        PG(pts, fill=PL_C, outline=OUTL, width=8 * Kx); LN(pts + [pts[0]], OUTL, 8)
        inner = [(base_[0] + (tip[0] - base_[0]) * q + sx * 30 * math.sin(math.pi * q) + side * 24 * math.sin(math.pi * min(1.0, q * 1.1 + 0.05)), base_[1] + (tip[1] - base_[1]) * q)
                 for side, qs in ((-1, [k / 10 for k in range(1, 10)]), (1, [k / 10 for k in range(9, 0, -1)])) for q in qs]
        PG(inner, fill=(255, 170, 190))
        # tassel: a string with 3 rainbow pom-poms hanging from the ear base
        tx, ty = hx0 + sx * 150, hy0 - 70
        swing = 10 * math.sin(t * 3.4 + sx)
        LN([(tx, ty), (tx + sx * 18 + swing, ty + 70)], OUTL, 5)
        for j, col in enumerate(((255, 70, 90), (255, 200, 50), (60, 190, 230))):
            C(tx + sx * 18 + swing + (j - 1) * 26, ty + 92 + (12 if j == 1 else 0), 22, fill=col, outline=OUTL, width=4)
    # ---- head ----
    E(hx0 - 165, hy0 - 120, hx0 + 165, hy0 + 150, fill=PL_C, outline=OUTL, width=9)
    # top tuft
    for j, (dx, dy, r) in enumerate(((-70, -120, 52), (0, -150, 62), (70, -120, 52), (-30, -95, 44), (35, -95, 44))):
        C(hx0 + dx, hy0 + dy, r + 8, fill=OUTL)
    for j, (dx, dy, r) in enumerate(((-70, -120, 52), (0, -150, 62), (70, -120, 52), (-30, -95, 44), (35, -95, 44))):
        C(hx0 + dx, hy0 + dy, r, fill=PL_C)
    E(hx0 - 157, hy0 - 90, hx0 + 157, hy0 + 142, fill=PL_C)
    # muzzle
    E(hx0 - 120, hy0 + 55, hx0 + 120, hy0 + 215, fill=PL_MU, outline=OUTL, width=8)
    for sx in (-1, 1): E(hx0 + sx * 38 - 14, hy0 + 92, hx0 + sx * 38 + 14, hy0 + 112, fill=(150, 90, 80))
    LN([(hx0, hy0 + 112), (hx0, hy0 + 140)], OUTL, 6)
    lx_, ly_ = look
    shut_all = laugh or blink or hum
    for sx in (-1, 1):
        ex, ey = hx0 + sx * 82, hy0 - 2
        shut = shut_all or (wink and sx == 1)
        if laugh or hum: d.arc([(ex - 46) * Kx, (ey - 14) * Kx, (ex + 46) * Kx, (ey + 42) * Kx], 200, 340, fill=OUTL, width=11 * Kx)
        elif shut: d.arc([(ex - 46) * Kx, (ey - 26) * Kx, (ex + 46) * Kx, (ey + 22) * Kx], 20, 160, fill=OUTL, width=10 * Kx)
        else:
            rr = 1.12 if shock else 1.0
            E(ex - 52 * rr, ey - 64 * rr, ex + 52 * rr, ey + 64 * rr, fill=(255, 255, 255), outline=OUTL, width=7)
            ix, iy = ex + lx_ * 0.7, ey + ly_ * 0.7 + 6
            C(ix, iy, 38, fill=PL_IR); C(ix, iy, 22, fill=(20, 12, 25))
            C(ix + 12, iy - 15, 11, fill=(255, 255, 255)); C(ix - 9, iy + 12, 5, fill=(255, 255, 255))
        # lashes
        if not shut_all:
            for j in range(3):
                a = math.radians(205 + 22 * j) if sx < 0 else math.radians(335 - 22 * j)
                LN([(ex + 50 * math.cos(a), ey + 62 * math.sin(a)), (ex + 68 * math.cos(a), ey + 82 * math.sin(a))], OUTL, 6)
        lift = 22 if brows == 1 else 0; sad = brows == 2
        d.arc([(ex - 46) * Kx, (ey - 118 - lift) * Kx, (ex + 46) * Kx, (ey - 80 - lift) * Kx],
              200 + (20 * sx if sad else 0), 340 + (20 * sx if sad else 0), fill=OUTL, width=8 * Kx)
    bl = Image.new("RGBA", L.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(bl)
    for sx in (-1, 1): bd.ellipse([(hx0 + sx * 132 - 34) * Kx, (hy0 + 58) * Kx, (hx0 + sx * 132 + 34) * Kx, (hy0 + 94) * Kx], fill=(255, 120, 150, 200))
    L.alpha_composite(bl); d = ImageDraw.Draw(L)
    op = 0.0 if not (mouth > 0.08 or shock or laugh) else (0.85 if laugh else max(mouth, 0.7 if shock else 0))
    my = hy0 + 148
    if op > 0:
        E(hx0 - 48, my - 12, hx0 + 48, my + 10 + 44 * op, fill=(140, 35, 60), outline=OUTL, width=6)
        E(hx0 - 24, my + 14 * op, hx0 + 24, my + 6 + 38 * op, fill=(255, 120, 150))
    else:
        d.arc([(hx0 - 52) * Kx, (my - 36) * Kx, (hx0) * Kx, (my + 14) * Kx], 20, 160, fill=OUTL, width=7 * Kx)
        d.arc([(hx0) * Kx, (my - 36) * Kx, (hx0 + 52) * Kx, (my + 14) * Kx], 20, 160, fill=OUTL, width=7 * Kx)
    if hum:
        for j in range(3):
            q = (t * 0.7 + j / 3) % 1.0; nx, ny = hx0 - 230 - 60 * j + 30 * math.sin(t * 3 + j), hy0 - 40 - 200 * q
            C(nx, ny, 20, fill=PL_M, outline=OUTL, width=4); LN([(nx + 18, ny), (nx + 18, ny - 70)], OUTL, 7); LN([(nx + 18, ny - 70), (nx + 46, ny - 50)], OUTL, 7)
    return L.resize((max(2, int(PL_LW * s)), max(2, int(PL_LH * s))), Image.LANCZOS)

def poppy(img, x, base, s=0.5, t=0.0, mirror=False, tilt=0.0, hop=0.0, **kw):
    """paste Poppy with her hooves at (x, base)."""
    L = poppy_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    up = hop * 70 * s / 0.5 * abs(math.sin(t * 7)) if hop > 0 else 0.0
    if abs(tilt) > 0.1: L = L.rotate(tilt, resample=Image.BICUBIC, center=(L.width / 2, L.height * 0.97))
    img.paste(L, (int(x - L.width / 2), int(base - L.height + (PL_LH - _PL_FT) * s - up)), L)
    return L

def poppy_head_top(x, base, s): return x, base - (_PL_FT - 130) * s
def poppy_head(x, base, s): return x, base - (_PL_FT - 440) * s

def poppy_fluff(amp=0.2):
    """'hum-hum... POOF!': two soft hummed notes, a rising hum, then a fluffy poof + a sparkle."""
    dur = 1.3; out = np.zeros(int(dur * SR)); tt = np.arange(len(out)) / SR
    for k, (f0, f1, a0, ln) in enumerate(((392.0, 392.0, 0.0, 0.18), (440.0, 440.0, 0.22, 0.18), (392.0, 660.0, 0.46, 0.34))):
        a, b = int(a0 * SR), int((a0 + ln) * SR); seg = tt[: b - a]
        f = f0 + (f1 - f0) * seg / ln; ph = 2 * np.pi * np.cumsum(f) / SR
        out[a:b] += (np.sin(ph) + 0.35 * np.sin(2 * ph) + 0.15 * np.sin(3 * ph)) * 0.28 * np.sin(np.pi * seg / ln) ** 0.6
    st = int(0.84 * SR); seg = tt[:len(out) - st]; rnd = np.random.RandomState(5)
    noise = np.convolve(rnd.randn(len(seg)), np.ones(40) / 40, mode="same")
    out[st:] += noise * np.exp(-seg * 9) * 2.2
    for k, f in enumerate((1568.0, 2093.0)):
        s2 = int((0.9 + 0.1 * k) * SR); sg = tt[:len(out) - s2]
        out[s2:] += np.sin(2 * np.pi * f * sg) * np.exp(-sg * 5) * 0.22
    return out * amp

def poppy_fluff_sfx(mix, st, amp=0.2): mix.add(st, poppy_fluff(amp))
def poppy_hum_sfx(mix, st, amp=0.08, notes=(392.0, 440.0, 494.0, 440.0)):
    for k, f in enumerate(notes):
        n = int(0.32 * SR); tt = np.arange(n) / SR; ph = 2 * np.pi * f * tt
        mix.add(st + 0.34 * k, (np.sin(ph) + 0.35 * np.sin(2 * ph)) * np.sin(np.pi * tt / 0.32) ** 0.7 * amp)

def poppy_sticker(img, s, x, feet, outline=14, mirror=False, t=0.0, tilt=0.0, **kw):
    """Poppy with a thick white sticker outline (covers/thumbnails)."""
    from PIL import ImageFilter
    L = poppy_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    if abs(tilt) > 0.1: L = L.rotate(tilt, expand=True, resample=Image.BICUBIC)
    bb = L.getbbox()
    if bb: L = L.crop((bb[0], bb[1], bb[2], bb[3]))
    m = Image.fromarray((np.array(L)[:, :, 3] > 160).astype(np.uint8) * 255).filter(ImageFilter.MaxFilter(outline * 2 + 1))
    W2 = Image.new("RGBA", L.size, (255, 255, 255, 0)); W2.putalpha(m)
    pos = (int(x - L.width / 2), int(feet - L.height)); img.paste(W2, pos, W2); img.paste(L, pos, L)
    return img

FRIEND_PITCH["poppy"] = 1.18

# ---------------- SUNNY THE DUCKLING (2026-12-26 friend) ----------------
# a LEMON-YELLOW round baby duckling with a lighter belly, a little 3-feather curl on top, huge blue eyes, rosy cheeks,
# a wide ORANGE duck bill and orange webbed feet, little wing-hands, and her signature: a SKY-BLUE SWIM RING with white
# stripes around her tummy (she never takes it off). Super power: SPLASH (splash=0..1: she stomps and a big water crown
# splashes up around her: it washes, cools, stops and catches things). Catchphrase "Quack-quack... SPLISH-SPLASH!";
# signature sound = two cheeky quacks + a big splash + a bloop (sunny_splash_sfx).
SU_Y = (255, 212, 40); SU_YL = (255, 236, 150); SU_YD = (230, 170, 20); SU_O = (255, 140, 30); SU_OD = (220, 100, 20)
SU_R = (90, 185, 245); SU_RD = (50, 140, 210); SU_W = (120, 200, 255); SU_IR = (40, 110, 200)
SU_LW, SU_LH = 1000, 1100
_SU_CX, _SU_FT = 500, 1080

def sunny_layer(s=1.0, t=0.0, mouth=0.0, laugh=False, blink=False, look=(0, 0), arm=30, arm_l=-30, run=0.0,
                brows=0, shock=False, wink=False, splash=0.0, ring=True):
    """arm / arm_l: 0 down, 90 out, 170 up. splash 0..1 = a water crown splashing up around her feet.
    Unmirrored Sunny faces a little to the LEFT."""
    Kx = 2; sp = clamp(splash)
    L = Image.new("RGBA", (SU_LW * Kx, SU_LH * Kx), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    def E(x0, y0, x1, y1, **kw):
        if "width" in kw: kw["width"] = int(kw["width"] * Kx)
        d.ellipse([x0 * Kx, y0 * Kx, max(x0 + 1, x1) * Kx, max(y0 + 1, y1) * Kx], **kw)
    def C(x, y, r, **kw): E(x - r, y - r, x + r, y + r, **kw)
    def LN(pts, c, w): d.line([(x * Kx, y * Kx) for x, y in pts], fill=c, width=int(w * Kx), joint="curve")
    def PG(pts, **kw): d.polygon([(x * Kx, y * Kx) for x, y in pts], **kw)
    cx, ft = _SU_CX, _SU_FT
    bob = 7 * math.sin(t * 3.4)
    # ---- splash (back half of the water crown) ----
    def crown(front):
        if sp <= 0.02: return
        if not front: E(cx - 300 - 160 * sp, ft - 46, cx + 300 + 160 * sp, ft + 14, fill=SU_W, outline=OUTL, width=6)
        for k in range(9):
            a = math.pi * (0.08 + 0.84 * k / 8)
            if front != (k % 2 == 0): continue
            h = (200 + 140 * math.sin(k * 1.7) ** 2) * sp; x0 = cx + 400 * math.cos(a) * (0.75 + 0.25 * sp)
            n = 16
            for j in range(n):
                q = j / (n - 1); r = (44 - 26 * q) * (0.6 + 0.4 * sp)
                C(x0 + 50 * math.cos(a) * q, ft - 20 - h * q, r + 6, fill=OUTL)
            for j in range(n):
                q = j / (n - 1); r = (44 - 26 * q) * (0.6 + 0.4 * sp)
                C(x0 + 50 * math.cos(a) * q, ft - 20 - h * q, r, fill=SU_W)
            C(x0 + 70 * math.cos(a) - 6, ft - 20 - h * 0.6, 7, fill=(255, 255, 255))
    crown(False)
    # ---- legs + webbed feet ----
    for sx in (-1, 1):
        lift = 36 * max(0.0, math.sin(t * 12 + (0 if sx < 0 else math.pi))) * run
        x0 = cx + sx * 95; y1 = ft - lift
        LN([(x0, 930), (x0, y1 - 30)], OUTL, 30); LN([(x0, 930), (x0, y1 - 30)], SU_O, 18)
        PG([(x0 - 8, y1 - 46), (x0 + sx * 20 + 70, y1), (x0 + sx * 20 - 70, y1)], fill=SU_O, outline=OUTL, width=7 * Kx)
        for j in (-1, 0, 1): LN([(x0 + 4 * j, y1 - 34), (x0 + sx * 20 + 40 * j, y1 - 4)], SU_OD, 5)
    # ---- swim ring (back half) ----
    ry0 = 820 + bob
    E(cx - 330, ry0 - 92, cx + 330, ry0 + 92, fill=SU_RD, outline=OUTL, width=8)
    # ---- body ----
    by = 740 + bob
    E(cx - 255, by - 235, cx + 255, by + 215, fill=SU_Y, outline=OUTL, width=9)
    E(cx - 165, by - 120, cx + 165, by + 190, fill=SU_YL)
    # ---- swim ring (front half) with white stripes ----
    d.chord([(cx - 330) * Kx, (ry0 - 92) * Kx, (cx + 330) * Kx, (ry0 + 92) * Kx], 0, 180, fill=SU_R)
    for a0 in (18, 62, 112, 152):
        d.pieslice([(cx - 330) * Kx, (ry0 - 92) * Kx, (cx + 330) * Kx, (ry0 + 92) * Kx], a0, a0 + 16, fill=(255, 255, 255))
    d.chord([(cx - 228) * Kx, (ry0 - 40) * Kx, (cx + 228) * Kx, (ry0 + 34) * Kx], 0, 180, fill=SU_YL)
    d.arc([(cx - 330) * Kx, (ry0 - 92) * Kx, (cx + 330) * Kx, (ry0 + 92) * Kx], 0, 180, fill=OUTL, width=8 * Kx)
    d.arc([(cx - 228) * Kx, (ry0 - 40) * Kx, (cx + 228) * Kx, (ry0 + 34) * Kx], 0, 180, fill=OUTL, width=6 * Kx)
    d.arc([(cx - 300) * Kx, (ry0 - 70) * Kx, (cx - 160) * Kx, (ry0 + 70) * Kx], 110, 160, fill=(255, 255, 255), width=8 * Kx)
    # ---- wing-hands ----
    def wing(sx, ang):
        a = math.radians(ang); sh = (cx + sx * 215, 640 + bob); Ln = 150
        hx, hy = sh[0] + sx * Ln * math.sin(a), sh[1] + Ln * math.cos(a)
        LN([sh, (hx, hy)], OUTL, 76); LN([sh, (hx, hy)], SU_Y, 60)
        px, py = -(hy - sh[1]) / Ln, (hx - sh[0]) / Ln
        for j in (-1, 0, 1):
            C(hx + (hx - sh[0]) / Ln * 22 + px * 22 * j, hy + (hy - sh[1]) / Ln * 22 + py * 22 * j, 24, fill=SU_Y, outline=OUTL, width=6)
        C(hx, hy, 30, fill=SU_Y)
    wing(-1, -arm_l); wing(1, arm)
    # ---- head ----
    hx0, hy0 = cx, 360 + bob
    for j, (dx, rot) in enumerate(((-40, -34), (0, -4), (40, 26))):
        a = math.radians(rot + 6 * math.sin(t * 4 + j)); bx_, by_ = hx0 + dx * 0.5, hy0 - 180
        L_ = 150 if j == 1 else 120; tx, ty = bx_ + L_ * math.sin(a), by_ - L_ * math.cos(a)
        px, py = math.cos(a), math.sin(a); pts = []
        for k in range(9):
            q = k / 8; w_ = 30 * math.sin(math.pi * min(1.0, q * 1.05 + 0.08))
            pts.append((bx_ + (tx - bx_) * q + px * w_, by_ + (ty - by_) * q + py * w_))
        for k in range(8, -1, -1):
            q = k / 8; w_ = 30 * math.sin(math.pi * min(1.0, q * 1.05 + 0.08))
            pts.append((bx_ + (tx - bx_) * q - px * w_, by_ + (ty - by_) * q - py * w_))
        PG(pts, fill=SU_Y, outline=OUTL, width=7 * Kx); LN(pts + [pts[0]], OUTL, 7)
        LN([(bx_ + (tx - bx_) * 0.2, by_ + (ty - by_) * 0.2), (bx_ + (tx - bx_) * 0.75, by_ + (ty - by_) * 0.75)], SU_YD, 5)
    C(hx0, hy0, 215, fill=SU_Y, outline=OUTL, width=9)
    lx_, ly_ = look
    shut_all = laugh or blink
    for sx in (-1, 1):
        ex, ey = hx0 + sx * 88, hy0 - 20
        shut = shut_all or (wink and sx == 1)
        if laugh: d.arc([(ex - 50) * Kx, (ey - 14) * Kx, (ex + 50) * Kx, (ey + 44) * Kx], 200, 340, fill=OUTL, width=11 * Kx)
        elif shut: d.arc([(ex - 50) * Kx, (ey - 26) * Kx, (ex + 50) * Kx, (ey + 22) * Kx], 20, 160, fill=OUTL, width=10 * Kx)
        else:
            rr = 1.12 if shock else 1.0
            E(ex - 60 * rr, ey - 74 * rr, ex + 60 * rr, ey + 74 * rr, fill=(255, 255, 255), outline=OUTL, width=7)
            ix, iy = ex + lx_ * 0.8, ey + ly_ * 0.8 + 6
            C(ix, iy, 44, fill=SU_IR); C(ix, iy, 26, fill=(15, 20, 40))
            C(ix + 14, iy - 18, 13, fill=(255, 255, 255)); C(ix - 10, iy + 14, 6, fill=(255, 255, 255))
        lift = 22 if brows == 1 else 0; sad = brows == 2
        d.arc([(ex - 50) * Kx, (ey - 132 - lift) * Kx, (ex + 50) * Kx, (ey - 92 - lift) * Kx],
              200 + (20 * sx if sad else 0), 340 + (20 * sx if sad else 0), fill=OUTL, width=8 * Kx)
    bl = Image.new("RGBA", L.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(bl)
    for sx in (-1, 1): bd.ellipse([(hx0 + sx * 150 - 36) * Kx, (hy0 + 56) * Kx, (hx0 + sx * 150 + 36) * Kx, (hy0 + 94) * Kx], fill=(255, 120, 140, 200))
    L.alpha_composite(bl); d = ImageDraw.Draw(L)
    # ---- duck bill ----
    op = 0.0 if not (mouth > 0.08 or shock or laugh) else (0.85 if laugh else max(mouth, 0.7 if shock else 0))
    my = hy0 + 92
    if op > 0:
        E(hx0 - 100, my + 10, hx0 + 100, my + 70 + 70 * op, fill=SU_OD, outline=OUTL, width=7)
        E(hx0 - 66, my + 24, hx0 + 66, my + 50 + 60 * op, fill=(170, 40, 60))
        E(hx0 - 30, my + 30 + 40 * op, hx0 + 30, my + 48 + 56 * op, fill=(255, 120, 150))
    E(hx0 - 125, my - 30, hx0 + 125, my + 50, fill=SU_O, outline=OUTL, width=8)
    for sx in (-1, 1): E(hx0 + sx * 36 - 10, my - 14, hx0 + sx * 36 + 10, my, fill=SU_OD)
    if op <= 0: d.arc([(hx0 - 110) * Kx, (my - 10) * Kx, (hx0 + 110) * Kx, (my + 46) * Kx], 20, 160, fill=OUTL, width=6 * Kx)
    crown(True)
    if sp > 0.3:
        for k in range(6):
            a = math.pi * (0.1 + 0.8 * k / 5); r = 430 + 40 * sp
            C(cx + r * math.cos(a), ft - 200 - 300 * math.sin(a) * sp, 14 + 8 * (k % 2), fill=SU_W, outline=OUTL, width=4)
    return L.resize((max(2, int(SU_LW * s)), max(2, int(SU_LH * s))), Image.LANCZOS)

def sunny(img, x, base, s=0.42, t=0.0, mirror=False, tilt=0.0, hop=0.0, **kw):
    """paste Sunny with her feet at (x, base)."""
    L = sunny_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    up = hop * 70 * s / 0.5 * abs(math.sin(t * 7)) if hop > 0 else 0.0
    if abs(tilt) > 0.1: L = L.rotate(tilt, resample=Image.BICUBIC, center=(L.width / 2, L.height * 0.97))
    img.paste(L, (int(x - L.width / 2), int(base - L.height + (SU_LH - _SU_FT) * s - up)), L)
    return L

def sunny_head_top(x, base, s): return x, base - (_SU_FT - 120) * s
def sunny_head(x, base, s): return x, base - (_SU_FT - 360) * s

def _quack(dur=0.16, f0=620.0, f1=430.0):
    n = int(dur * SR); tt = np.arange(n) / SR; f = f0 + (f1 - f0) * tt / dur
    ph = 2 * np.pi * np.cumsum(f) / SR
    saw = 2 * ((ph / (2 * np.pi)) % 1) - 1
    x = saw * 0.6 + 0.4 * np.sign(np.sin(ph)) * 0.5
    x = np.convolve(x, np.ones(6) / 6, mode="same")
    env = np.minimum(1, tt / 0.01) * np.exp(-tt * 6) * (1 + 0.5 * np.sin(2 * np.pi * 28 * tt))
    return x * env

def sunny_splash(amp=0.2):
    """'quack-quack... SPLASH!': two cheeky quacks, a big water splash and a bloop."""
    dur = 1.5; out = np.zeros(int(dur * SR)); tt = np.arange(len(out)) / SR
    for st, f0 in ((0.0, 640.0), (0.22, 700.0)):
        q = _quack(0.16, f0, f0 * 0.7); a = int(st * SR); out[a:a + len(q)] += q * 0.5
    st = int(0.6 * SR); seg = tt[:len(out) - st]; rnd = np.random.RandomState(11)
    noise = rnd.randn(len(seg)); noise = noise - np.convolve(noise, np.ones(8) / 8, mode="same")
    out[st:] += noise * np.exp(-seg * 5) * 1.1
    for k in range(5):
        s2 = int((0.68 + 0.09 * k) * SR); sg = tt[:int(0.12 * SR)]
        f = 900 + 600 * sg / 0.12 + 200 * k
        out[s2:s2 + len(sg)] += np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-sg * 30) * 0.3
    s3 = int(1.15 * SR); sg = tt[:len(out) - s3]
    out[s3:] += np.sin(2 * np.pi * np.cumsum(300 + 500 * np.minimum(1, sg / 0.15)) / SR) * np.exp(-sg * 12) * 0.35
    return out * amp

def sunny_splash_sfx(mix, st, amp=0.2): mix.add(st, sunny_splash(amp))
def sunny_quack_sfx(mix, st, amp=0.12, n=2):
    for k in range(n): mix.add(st + 0.22 * k, _quack(0.16, 640.0 + 60 * k, 450.0) * amp)

def sunny_sticker(img, s, x, feet, outline=14, mirror=False, t=0.0, tilt=0.0, **kw):
    """Sunny with a thick white sticker outline (covers/thumbnails)."""
    from PIL import ImageFilter
    L = sunny_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    if abs(tilt) > 0.1: L = L.rotate(tilt, expand=True, resample=Image.BICUBIC)
    bb = L.getbbox()
    if bb: L = L.crop((bb[0], bb[1], bb[2], bb[3]))
    m = Image.fromarray((np.array(L)[:, :, 3] > 160).astype(np.uint8) * 255).filter(ImageFilter.MaxFilter(outline * 2 + 1))
    W2 = Image.new("RGBA", L.size, (255, 255, 255, 0)); W2.putalpha(m)
    pos = (int(x - L.width / 2), int(feet - L.height)); img.paste(W2, pos, W2); img.paste(L, pos, L)
    return img

FRIEND_PITCH["sunny"] = 1.3

# ---------------- PENNY THE PIGLET (2026-12-27 friend) ----------------
# a round PEACH-PINK piglet with a lighter tummy, floppy pink-lined ears, a BIG round snout with two nostrils, huge
# green eyes, rosy cheeks, a curly corkscrew tail, little dark-pink hooves, and her signature: a CHERRY-RED RAIN HAT
# (bucket hat with a white band and a yellow daisy) + matching red RAIN BOOTS. Super power: SUPER SNIFFER (sniff=0..1:
# her snout wiggles, scent swirls fly into it and she finds ANYTHING that is lost). Catchphrase "Sniff-sniff... FOUND
# IT!"; signature sound = two quick sniffs + a happy oink + a ding (penny_sniff_sfx).
PN_P = (255, 182, 185); PN_PL = (255, 214, 214); PN_PD = (232, 120, 140); PN_SN = (250, 150, 165)
PN_R = (225, 35, 60); PN_RD = (170, 20, 45); PN_IR = (60, 165, 90)
PN_LW, PN_LH = 1000, 1100
_PN_CX, _PN_FT = 500, 1080

def penny_layer(s=1.0, t=0.0, mouth=0.0, laugh=False, blink=False, look=(0, 0), arm=30, arm_l=-30, run=0.0,
                brows=0, shock=False, wink=False, sniff=0.0, hat=True):
    """arm / arm_l: 0 down, 90 out, 170 up. sniff 0..1 = snout wiggle + scent swirls flying into her nose.
    Unmirrored Penny faces the viewer (snout a tiny bit to the LEFT)."""
    Kx = 2; sn = clamp(sniff)
    L = Image.new("RGBA", (PN_LW * Kx, PN_LH * Kx), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    def E(x0, y0, x1, y1, **kw):
        if "width" in kw: kw["width"] = int(kw["width"] * Kx)
        d.ellipse([x0 * Kx, y0 * Kx, max(x0 + 1, x1) * Kx, max(y0 + 1, y1) * Kx], **kw)
    def C(x, y, r, **kw): E(x - r, y - r, x + r, y + r, **kw)
    def LN(pts, c, w): d.line([(x * Kx, y * Kx) for x, y in pts], fill=c, width=int(w * Kx), joint="curve")
    def PG(pts, **kw): d.polygon([(x * Kx, y * Kx) for x, y in pts], **kw)
    cx, ft = _PN_CX, _PN_FT
    bob = 7 * math.sin(t * 3.4)
    # ---- curly tail (behind, to the right) ----
    tp = []
    for k in range(40):
        q = k / 39; a = q * 4.4 * math.pi + t * 3; r = 18 + 40 * (1 - q)
        tp.append((cx + 250 + 60 * q + r * math.cos(a), 800 + bob - 30 * q + r * math.sin(a)))
    LN(tp, OUTL, 30); LN(tp, PN_P, 17)
    # ---- legs + red rain boots ----
    for sx in (-1, 1):
        lift = 36 * max(0.0, math.sin(t * 12 + (0 if sx < 0 else math.pi))) * run
        x0 = cx + sx * 110; y1 = ft - lift
        E(x0 - 62, 880 + bob, x0 + 62, 960, fill=PN_P, outline=OUTL, width=8)
        PG([(x0 - 66, 905 - lift), (x0 + 66, 905 - lift), (x0 + 70, y1 - 40), (x0 - 70, y1 - 40)], fill=PN_R, outline=OUTL, width=8 * Kx)
        E(x0 - 70 + sx * 10, y1 - 70, x0 + 90 * (1 if sx > 0 else 0.75) + sx * 10, y1 + 2, fill=PN_R, outline=OUTL, width=8)
        E(x0 - 76, 893 - lift, x0 + 76, 925 - lift, fill=PN_RD, outline=OUTL, width=7)
        LN([(x0 - 40, y1 - 20), (x0 + 50, y1 - 20)], PN_RD, 6)
        d.arc([(x0 - 50) * Kx, (930 - lift) * Kx, (x0 - 20) * Kx, (1000 - lift) * Kx], 150, 230, fill=(255, 255, 255), width=7 * Kx)
    # ---- body ----
    by = 740 + bob
    E(cx - 265, by - 240, cx + 265, by + 220, fill=PN_P, outline=OUTL, width=9)
    E(cx - 170, by - 120, cx + 170, by + 195, fill=PN_PL)
    # ---- arms with little hooves ----
    def limb(sx, ang):
        a = math.radians(ang); sh = (cx + sx * 220, 630 + bob); Ln = 155
        hx, hy = sh[0] + sx * Ln * math.sin(a), sh[1] + Ln * math.cos(a)
        LN([sh, (hx, hy)], OUTL, 78); LN([sh, (hx, hy)], PN_P, 62)
        C(hx, hy, 40, fill=PN_PD, outline=OUTL, width=7)
        ux, uy = (hx - sh[0]) / Ln, (hy - sh[1]) / Ln
        LN([(hx - uy * 0 + ux * 10, hy + uy * 10), (hx + ux * 40, hy + uy * 40)], OUTL, 6)
    limb(-1, -arm_l); limb(1, arm)
    # ---- head ----
    hx0, hy0 = cx, 380 + bob
    # floppy ears (behind head top)
    for sx in (-1, 1):
        fl = 10 * math.sin(t * 4 + sx)
        bx_, by_ = hx0 + sx * 150, hy0 - 150
        pts = [(bx_ - sx * 70, by_ + 30), (bx_ + sx * 150, by_ - 70 + fl), (bx_ + sx * 170, by_ + 70 + fl), (bx_ + sx * 40, by_ + 90)]
        PG(pts, fill=PN_P, outline=OUTL, width=8 * Kx)
        PG([(bx_ - sx * 20, by_ + 35), (bx_ + sx * 125, by_ - 40 + fl), (bx_ + sx * 135, by_ + 55 + fl), (bx_ + sx * 40, by_ + 70)], fill=PN_PD)
    E(hx0 - 235, hy0 - 215, hx0 + 235, hy0 + 205, fill=PN_P, outline=OUTL, width=9)
    lx_, ly_ = look
    shut_all = laugh or blink
    for sx in (-1, 1):
        ex, ey = hx0 + sx * 100, hy0 - 50
        shut = shut_all or (wink and sx == 1)
        if laugh: d.arc([(ex - 48) * Kx, (ey - 12) * Kx, (ex + 48) * Kx, (ey + 44) * Kx], 200, 340, fill=OUTL, width=11 * Kx)
        elif shut: d.arc([(ex - 48) * Kx, (ey - 26) * Kx, (ex + 48) * Kx, (ey + 22) * Kx], 20, 160, fill=OUTL, width=10 * Kx)
        else:
            rr = 1.12 if shock else 1.0
            E(ex - 56 * rr, ey - 68 * rr, ex + 56 * rr, ey + 68 * rr, fill=(255, 255, 255), outline=OUTL, width=7)
            ix, iy = ex + lx_ * 0.8, ey + ly_ * 0.8 + 6
            C(ix, iy, 40, fill=PN_IR); C(ix, iy, 24, fill=(15, 25, 20))
            C(ix + 13, iy - 16, 12, fill=(255, 255, 255)); C(ix - 9, iy + 13, 6, fill=(255, 255, 255))
            for j in range(3):   # lashes
                a = math.radians(-60 - 30 * j) if sx < 0 else math.radians(-120 + 30 * j)
                LN([(ex + 54 * math.cos(a), ey + 66 * math.sin(a)), (ex + 76 * math.cos(a), ey + 88 * math.sin(a))], OUTL, 6)
        lift = 22 if brows == 1 else 0; sad = brows == 2
        d.arc([(ex - 48) * Kx, (ey - 124 - lift) * Kx, (ex + 48) * Kx, (ey - 86 - lift) * Kx],
              200 + (20 * sx if sad else 0), 340 + (20 * sx if sad else 0), fill=OUTL, width=8 * Kx)
    bl = Image.new("RGBA", L.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(bl)
    for sx in (-1, 1): bd.ellipse([(hx0 + sx * 168 - 36) * Kx, (hy0 + 40) * Kx, (hx0 + sx * 168 + 36) * Kx, (hy0 + 78) * Kx], fill=(255, 100, 130, 190))
    L.alpha_composite(bl); d = ImageDraw.Draw(L)
    # ---- mouth (under the snout) ----
    op = 0.0 if not (mouth > 0.08 or shock or laugh) else (0.85 if laugh else max(mouth, 0.7 if shock else 0))
    my = hy0 + 140
    if op > 0:
        E(hx0 - 60, my - 10, hx0 + 60, my + 30 + 70 * op, fill=(170, 40, 60), outline=OUTL, width=7)
        E(hx0 - 32, my + 8 + 40 * op, hx0 + 32, my + 26 + 60 * op, fill=(255, 120, 150))
    else:
        d.arc([(hx0 - 70) * Kx, (my - 40) * Kx, (hx0 + 70) * Kx, (my + 26) * Kx], 25, 155, fill=OUTL, width=8 * Kx)
    # ---- big snout (wiggles when sniffing) ----
    wg = sn * 14 * math.sin(t * 38); sw = 1.0 + 0.06 * sn * math.sin(t * 19)
    sx0, sy0 = hx0 - 8 + wg, hy0 + 55
    E(sx0 - 105 * sw, sy0 - 68 / sw, sx0 + 105 * sw, sy0 + 68 / sw, fill=PN_SN, outline=OUTL, width=8)
    for k in (-1, 1):
        nr = 1.0 + 0.35 * sn * (0.5 + 0.5 * math.sin(t * 19))
        E(sx0 + k * 38 - 16 * nr, sy0 - 22 * nr, sx0 + k * 38 + 16 * nr, sy0 + 22 * nr, fill=(150, 50, 75))
    E(sx0 - 70, sy0 - 52, sx0 - 30, sy0 - 34, fill=(255, 225, 230))
    # ---- rain hat ----
    if hat:
        ty = hy0 - 175
        d.chord([(hx0 - 165) * Kx, (ty - 150) * Kx, (hx0 + 165) * Kx, (ty + 110) * Kx], 180, 360, fill=PN_R, outline=OUTL, width=8 * Kx)
        PG([(hx0 - 165, ty - 22), (hx0 + 165, ty - 22), (hx0 + 168, ty + 18), (hx0 - 168, ty + 18)], fill=(255, 255, 255), outline=OUTL, width=6 * Kx)
        E(hx0 - 300, ty + 4, hx0 + 300, ty + 74, fill=PN_R, outline=OUTL, width=8)
        d.arc([(hx0 - 250) * Kx, (ty + 14) * Kx, (hx0 + 250) * Kx, (ty + 60) * Kx], 200, 340, fill=PN_RD, width=6 * Kx)
        fx, fy = hx0 + 100, ty - 4          # yellow daisy on the band
        for k in range(6):
            a = k * math.pi / 3; C(fx + 26 * math.cos(a), fy + 26 * math.sin(a), 20, fill=(255, 255, 255), outline=OUTL, width=4)
        C(fx, fy, 17, fill=(255, 205, 40), outline=OUTL, width=4)
        d.arc([(hx0 - 120) * Kx, (ty - 120) * Kx, (hx0 - 40) * Kx, (ty - 40) * Kx], 200, 260, fill=(255, 140, 150), width=10 * Kx)
    # ---- scent ribbons flowing into her snout (from the left side, below the eyes) ----
    if sn > 0.05:
        for j in range(3):
            col = (120, 200, 255) if j == 1 else (150, 220, 110) if j == 2 else (255, 190, 60)
            y_far = sy0 - 70 + 75 * j; pts = []
            for k in range(14):
                q = k / 13; x_ = sx0 - 120 - 330 * (1 - q) * sn
                pts.append((x_, y_far + (sy0 + 10 * (j - 1) - y_far) * q + 16 * math.sin(q * 9 - t * 10 + j)))
            LN(pts, OUTL, 15); LN(pts, col, 9)
            ph = (t * 1.4 + j / 3) % 1.0; px_, py_ = pts[int(ph * 12)]
            C(px_, py_, 13, fill=col, outline=OUTL, width=4)
    return L.resize((max(2, int(PN_LW * s)), max(2, int(PN_LH * s))), Image.LANCZOS)

def penny(img, x, base, s=0.42, t=0.0, mirror=False, tilt=0.0, hop=0.0, **kw):
    """paste Penny with her feet at (x, base)."""
    L = penny_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    up = hop * 70 * s / 0.5 * abs(math.sin(t * 7)) if hop > 0 else 0.0
    if abs(tilt) > 0.1: L = L.rotate(tilt, resample=Image.BICUBIC, center=(L.width / 2, L.height * 0.97))
    img.paste(L, (int(x - L.width / 2), int(base - L.height + (PN_LH - _PN_FT) * s - up)), L)
    return L

def penny_head_top(x, base, s): return x, base - (_PN_FT - 150) * s
def penny_head(x, base, s): return x, base - (_PN_FT - 380) * s
def penny_nose(x, base, s, mirror=False): return x + (8 if mirror else -8) * s, base - (_PN_FT - 435) * s

def _sniff(dur=0.14, seed=3):
    n = int(dur * SR); tt = np.arange(n) / SR; rnd = np.random.RandomState(seed)
    x = rnd.randn(n); x = x - np.convolve(x, np.ones(5) / 5, mode="same")
    x = np.convolve(x, np.ones(3) / 3, mode="same")
    env = np.sin(np.pi * np.minimum(1, tt / dur)) ** 1.5
    return x * env * 0.9

def _oink(dur=0.26, f0=330.0):
    n = int(dur * SR); tt = np.arange(n) / SR; f = f0 * (1 + 0.25 * np.sin(np.pi * tt / dur))
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = (2 * ((ph / (2 * np.pi)) % 1) - 1) * 0.5 + 0.5 * np.sin(ph * 2)
    x = x * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 34 * tt)))
    x = np.convolve(x, np.ones(9) / 9, mode="same")
    env = np.minimum(1, tt / 0.015) * np.minimum(1, (dur - tt) / 0.05)
    return x * env

def penny_sniff(amp=0.2):
    """'sniff-sniff... FOUND IT!': two quick sniffs, a happy oink and a sparkly ding."""
    dur = 1.4; out = np.zeros(int(dur * SR)); tt = np.arange(len(out)) / SR
    for st, sd in ((0.0, 3), (0.2, 5)):
        q = _sniff(0.14, sd); a = int(st * SR); out[a:a + len(q)] += q * 0.7
    q = _oink(0.28, 340.0); a = int(0.55 * SR); out[a:a + len(q)] += q * 0.8
    for k, f in enumerate((1568.0, 2093.0, 2637.0)):
        a = int((0.9 + 0.07 * k) * SR); sg = tt[:len(out) - a]
        out[a:] += np.sin(2 * np.pi * f * sg) * np.exp(-sg * 6) * 0.22
    return out * amp

def penny_sniff_sfx(mix, st, amp=0.2): mix.add(st, penny_sniff(amp))
def penny_oink_sfx(mix, st, amp=0.14, n=2):
    for k in range(n): mix.add(st + 0.3 * k, _oink(0.24, 330.0 + 40 * k) * amp)
def penny_sniffs_sfx(mix, st, amp=0.14, n=3):
    for k in range(n): mix.add(st + 0.2 * k, _sniff(0.13, 3 + k) * amp)

def penny_sticker(img, s, x, feet, outline=14, mirror=False, t=0.0, tilt=0.0, **kw):
    """Penny with a thick white sticker outline (covers/thumbnails)."""
    from PIL import ImageFilter
    L = penny_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    if abs(tilt) > 0.1: L = L.rotate(tilt, expand=True, resample=Image.BICUBIC)
    bb = L.getbbox()
    if bb: L = L.crop((bb[0], bb[1], bb[2], bb[3]))
    m = Image.fromarray((np.array(L)[:, :, 3] > 160).astype(np.uint8) * 255).filter(ImageFilter.MaxFilter(outline * 2 + 1))
    W2 = Image.new("RGBA", L.size, (255, 255, 255, 0)); W2.putalpha(m)
    pos = (int(x - L.width / 2), int(feet - L.height)); img.paste(W2, pos, W2); img.paste(L, pos, L)
    return img

FRIEND_PITCH["penny"] = 1.22


# ---------------- OSCAR THE OTTER (2026-12-28 friend) ----------------
# a round CHOCOLATE-BROWN otter pup with a cream face, cream tummy, puffy cream cheeks with a shiny dark nose and
# springy whiskers, small round ears, big sky-blue eyes, rosy cheeks, little webbed paws, a long tapered tail and his
# signature: a TEAL BANDANA with white polka dots round his neck. Super power: JUGGLING (juggle=0..1: three bright balls
# - or anything else he catches - fly in loops above his paws; he catches ANYTHING that falls and keeps it in the air).
# Catchphrase "Squeak-squeak... JUGGLE TIME!"; signature sound = two squeaks + bink-bonk-bink + a ding (oscar_juggle_sfx).
OS_B = (150, 95, 55); OS_BD = (105, 62, 35); OS_C = (248, 228, 195); OS_N = (60, 35, 25)
OS_T = (25, 170, 175); OS_TD = (15, 120, 125); OS_IR = (70, 150, 230)
OS_LW, OS_LH = 1000, 1300
_OS_CX, _OS_FT = 500, 1280
OS_BALLS = ((240, 60, 60), (255, 200, 40), (60, 130, 235))

def oscar_ball_pos(k, t, n=3, cx=_OS_CX, top=260, h=230, w=300):
    """layer coords of juggled item k (of n) at time t: a cascade loop above the head."""
    ph = (t * 1.6 + k / n) % 1.0
    if ph < 0.5:
        q = ph / 0.5; x = cx - w / 2 + w * q; y = top + h - 4 * h * q * (1 - q)
    else:
        q = (ph - 0.5) / 0.5; x = cx + w / 2 - w * q; y = top + h + 40 * math.sin(math.pi * q)
    return x, y

def oscar_layer(s=1.0, t=0.0, mouth=0.0, laugh=False, blink=False, look=(0, 0), arm=30, arm_l=-30, run=0.0,
                brows=0, shock=False, wink=False, juggle=0.0, balls=None):
    """arm / arm_l: 0 down, 90 out, 170 up. juggle 0..1 = paws up + balls looping over his head (balls = list of
    (r, g, b) colours, default red/yellow/blue). Unmirrored Oscar faces the viewer."""
    Kx = 2; jg = clamp(juggle)
    L = Image.new("RGBA", (OS_LW * Kx, OS_LH * Kx), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    def E(x0, y0, x1, y1, **kw):
        if "width" in kw: kw["width"] = int(kw["width"] * Kx)
        d.ellipse([x0 * Kx, y0 * Kx, max(x0 + 1, x1) * Kx, max(y0 + 1, y1) * Kx], **kw)
    def C(x, y, r, **kw): E(x - r, y - r, x + r, y + r, **kw)
    def LN(pts, c, w): d.line([(x * Kx, y * Kx) for x, y in pts], fill=c, width=max(1, int(w * Kx)), joint="curve")
    def PG(pts, **kw): d.polygon([(x * Kx, y * Kx) for x, y in pts], **kw)
    cx, ft = _OS_CX, _OS_FT
    bob = 7 * math.sin(t * 3.2); Y = 200
    if jg > 0.05: arm, arm_l = 150 + 20 * math.sin(t * 10), -150 - 20 * math.sin(t * 10 + 1)
    # ---- long tapered otter tail (behind, curling up to the right) ----
    tw = 10 * math.sin(t * 2.5); pts = []
    for k in range(16):
        q = k / 15; pts.append((cx + 140 + 250 * q, Y + 970 + bob - 30 * q - 200 * q * q + tw * q))
    up_, dn_ = [], []
    for k, (px_, py_) in enumerate(pts):
        q = k / 15; j0, j1 = max(0, k - 1), min(15, k + 1)
        tx_, ty_ = pts[j1][0] - pts[j0][0], pts[j1][1] - pts[j0][1]; nl = math.hypot(tx_, ty_) or 1
        w = 62 - 48 * q
        up_.append((px_ - ty_ / nl * w, py_ + tx_ / nl * w)); dn_.append((px_ + ty_ / nl * w, py_ - tx_ / nl * w))
    PG(up_ + dn_[::-1], fill=OS_B, outline=OUTL, width=8 * Kx)
    C(pts[-1][0], pts[-1][1], 14, fill=OS_B, outline=OUTL, width=7); C(pts[-1][0], pts[-1][1], 9, fill=OS_B)
    # ---- legs + webbed feet ----
    for sx in (-1, 1):
        lift = 36 * max(0.0, math.sin(t * 12 + (0 if sx < 0 else math.pi))) * run
        x0 = cx + sx * 115; y1 = ft - lift
        E(x0 - 70, Y + 880 + bob - lift, x0 + 70, y1 - 20, fill=OS_B, outline=OUTL, width=8)
        E(x0 - 85 + sx * 10, y1 - 55, x0 + 85 + sx * 10, y1 + 4, fill=OS_BD, outline=OUTL, width=8)
        for k in (-1, 0, 1): LN([(x0 + sx * 10 + 40 * k, y1 - 30), (x0 + sx * 10 + 48 * k, y1 - 4)], OUTL, 5)
    # ---- body ----
    by = Y + 730 + bob
    E(cx - 250, by - 250, cx + 250, by + 230, fill=OS_B, outline=OUTL, width=9)
    E(cx - 165, by - 150, cx + 165, by + 205, fill=OS_C)
    # ---- arms with webbed paws ----
    def limb(sx, ang):
        a = math.radians(ang); sh = (cx + sx * 205, Y + 610 + bob); Ln = 165
        hx, hy = sh[0] + sx * Ln * math.sin(a), sh[1] + Ln * math.cos(a)
        LN([sh, (hx, hy)], OUTL, 80); LN([sh, (hx, hy)], OS_B, 64)
        C(hx, hy, 42, fill=OS_BD, outline=OUTL, width=7)
        ux, uy = (hx - sh[0]) / Ln, (hy - sh[1]) / Ln; px_, py_ = -uy, ux
        for k in (-1, 0, 1):
            LN([(hx + ux * 18 + px_ * 16 * k, hy + uy * 18 + py_ * 16 * k), (hx + ux * 40 + px_ * 20 * k, hy + uy * 40 + py_ * 20 * k)], OUTL, 5)
    limb(-1, -arm_l); limb(1, arm)
    # ---- teal polka-dot bandana (signature) ----
    ny = Y + 545 + bob
    PG([(cx - 200, ny - 20), (cx + 200, ny - 20), (cx + 185, ny + 40), (cx + 40, ny + 70), (cx, ny + 150), (cx - 40, ny + 70), (cx - 185, ny + 40)],
       fill=OS_T, outline=OUTL, width=8 * Kx)
    for (dx, dy) in ((-130, 15), (-60, 35), (20, 30), (100, 22), (160, 8), (-5, 95), (-100, -2)):
        C(cx + dx, ny + dy, 11, fill=(255, 255, 255))
    E(cx + 120, ny - 40, cx + 200, ny + 20, fill=OS_T, outline=OUTL, width=7); E(cx + 175, ny - 55, cx + 255, ny + 5, fill=OS_TD, outline=OUTL, width=7)
    # ---- head ----
    hx0, hy0 = cx, Y + 340 + bob
    for sx in (-1, 1):
        C(hx0 + sx * 190, hy0 - 140, 52, fill=OS_B, outline=OUTL, width=8); C(hx0 + sx * 190, hy0 - 140, 28, fill=OS_BD)
    E(hx0 - 240, hy0 - 210, hx0 + 240, hy0 + 200, fill=OS_B, outline=OUTL, width=9)
    E(hx0 - 190, hy0 - 120, hx0 + 190, hy0 + 190, fill=OS_C)
    lx_, ly_ = look
    shut_all = laugh or blink
    for sx in (-1, 1):
        ex, ey = hx0 + sx * 95, hy0 - 40
        shut = shut_all or (wink and sx == 1)
        if laugh: d.arc([(ex - 46) * Kx, (ey - 12) * Kx, (ex + 46) * Kx, (ey + 42) * Kx], 200, 340, fill=OUTL, width=11 * Kx)
        elif shut: d.arc([(ex - 46) * Kx, (ey - 26) * Kx, (ex + 46) * Kx, (ey + 22) * Kx], 20, 160, fill=OUTL, width=10 * Kx)
        else:
            rr = 1.12 if shock else 1.0
            E(ex - 54 * rr, ey - 64 * rr, ex + 54 * rr, ey + 64 * rr, fill=(255, 255, 255), outline=OUTL, width=7)
            ix, iy = ex + lx_ * 0.8, ey + ly_ * 0.8 + 6
            C(ix, iy, 38, fill=OS_IR); C(ix, iy, 22, fill=(15, 20, 35))
            C(ix + 12, iy - 15, 12, fill=(255, 255, 255)); C(ix - 9, iy + 12, 6, fill=(255, 255, 255))
        lift = 22 if brows == 1 else 0; sad = brows == 2
        d.arc([(ex - 46) * Kx, (ey - 118 - lift) * Kx, (ex + 46) * Kx, (ey - 82 - lift) * Kx],
              200 + (20 * sx if sad else 0), 340 + (20 * sx if sad else 0), fill=OUTL, width=8 * Kx)
    bl = Image.new("RGBA", L.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(bl)
    for sx in (-1, 1): bd.ellipse([(hx0 + sx * 165 - 34) * Kx, (hy0 + 40) * Kx, (hx0 + sx * 165 + 34) * Kx, (hy0 + 76) * Kx], fill=(255, 120, 130, 170))
    L.alpha_composite(bl); d = ImageDraw.Draw(L)
    # ---- muzzle: two puffy cheeks + nose + whiskers ----
    my = hy0 + 70
    for sx in (-1, 1): E(hx0 + sx * 55 - 75, my - 50, hx0 + sx * 55 + 75, my + 55, fill=(255, 240, 215), outline=OUTL, width=6)
    E(hx0 - 50, my - 78, hx0 + 50, my - 18, fill=OS_N, outline=OUTL, width=6); E(hx0 - 30, my - 70, hx0 - 6, my - 56, fill=(160, 140, 135))
    wig = 6 * math.sin(t * 5)
    for sx in (-1, 1):
        for k in (-1, 0, 1): LN([(hx0 + sx * 110, my + 10 * k), (hx0 + sx * 230, my - 20 + 28 * k + wig * sx)], OUTL, 4)
    op = 0.0 if not (mouth > 0.08 or shock or laugh) else (0.85 if laugh else max(mouth, 0.7 if shock else 0))
    if op > 0:
        E(hx0 - 52, my + 40, hx0 + 52, my + 70 + 70 * op, fill=(150, 40, 50), outline=OUTL, width=7)
        E(hx0 - 28, my + 55 + 35 * op, hx0 + 28, my + 70 + 60 * op, fill=(255, 120, 140))
    else:
        d.arc([(hx0 - 50) * Kx, (my + 10) * Kx, (hx0 + 50) * Kx, (my + 60) * Kx], 25, 155, fill=OUTL, width=7 * Kx)
    # ---- juggled balls looping over his head ----
    if jg > 0.05:
        cols = list(balls) if balls else list(OS_BALLS)
        for k, col in enumerate(cols):
            bx_, by_ = oscar_ball_pos(k, t, len(cols), cx, Y - 170, 260, 330)
            by_ = by_ + (1 - jg) * 300
            C(bx_, by_, 44, fill=col, outline=OUTL, width=7); C(bx_ - 14, by_ - 16, 11, fill=(255, 255, 255))
    return L.resize((max(2, int(OS_LW * s)), max(2, int(OS_LH * s))), Image.LANCZOS)

def oscar(img, x, base, s=0.42, t=0.0, mirror=False, tilt=0.0, hop=0.0, **kw):
    """paste Oscar with his feet at (x, base)."""
    L = oscar_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    up = hop * 70 * s / 0.5 * abs(math.sin(t * 7)) if hop > 0 else 0.0
    if abs(tilt) > 0.1: L = L.rotate(tilt, resample=Image.BICUBIC, center=(L.width / 2, L.height * 0.97))
    img.paste(L, (int(x - L.width / 2), int(base - L.height + (OS_LH - _OS_FT) * s - up)), L)
    return L

def oscar_head_top(x, base, s): return x, base - (_OS_FT - 340) * s
def oscar_head(x, base, s): return x, base - (_OS_FT - 540) * s
def oscar_catch(x, base, s, mirror=False): return x, base - (_OS_FT - 230) * s     # centre of his juggling loop (scene coords)

def _squeak(dur=0.12, f0=1900.0):
    n = int(dur * SR); tt = np.arange(n) / SR; f = f0 * (1 + 0.35 * np.sin(np.pi * tt / dur))
    ph = 2 * np.pi * np.cumsum(f) / SR; env = np.sin(np.pi * np.minimum(1, tt / dur)) ** 1.2
    return (np.sin(ph) * 0.8 + 0.2 * np.sin(ph * 2)) * env

def _bink(f, dur=0.18):
    n = int(dur * SR); tt = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * f * 2.76 * tt)) * np.exp(-tt * 22)

def oscar_juggle(amp=0.2):
    """'squeak-squeak... JUGGLE TIME!': two squeaks, bink-bonk-bink and a sparkly ding."""
    dur = 1.5; out = np.zeros(int(dur * SR)); tt = np.arange(len(out)) / SR
    for st, f in ((0.0, 1900.0), (0.16, 2200.0)):
        q = _squeak(0.11, f); a = int(st * SR); out[a:a + len(q)] += q * 0.5
    for k, f in enumerate((660.0, 520.0, 780.0)):
        q = _bink(f); a = int((0.45 + 0.17 * k) * SR); out[a:a + len(q)] += q * 0.6
    for k, f in enumerate((1568.0, 2093.0, 2637.0)):
        a = int((1.0 + 0.07 * k) * SR); sg = tt[:len(out) - a]
        out[a:] += np.sin(2 * np.pi * f * sg) * np.exp(-sg * 6) * 0.2
    return out * amp

def oscar_juggle_sfx(mix, st, amp=0.2): mix.add(st, oscar_juggle(amp))
def oscar_squeak_sfx(mix, st, amp=0.12, n=2):
    for k in range(n): mix.add(st + 0.16 * k, _squeak(0.11, 1900.0 + 250 * k) * amp)
def oscar_binks_sfx(mix, st, amp=0.12, n=4, gap=0.31):
    for k in range(n): mix.add(st + gap * k, _bink((660.0, 520.0, 780.0, 600.0)[k % 4]) * amp)

def oscar_sticker(img, s, x, feet, outline=14, mirror=False, t=0.0, tilt=0.0, **kw):
    """Oscar with a thick white sticker outline (covers/thumbnails)."""
    from PIL import ImageFilter
    L = oscar_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    if abs(tilt) > 0.1: L = L.rotate(tilt, expand=True, resample=Image.BICUBIC)
    bb = L.getbbox()
    if bb: L = L.crop((bb[0], bb[1], bb[2], bb[3]))
    m = Image.fromarray((np.array(L)[:, :, 3] > 160).astype(np.uint8) * 255).filter(ImageFilter.MaxFilter(outline * 2 + 1))
    W2 = Image.new("RGBA", L.size, (255, 255, 255, 0)); W2.putalpha(m)
    pos = (int(x - L.width / 2), int(feet - L.height)); img.paste(W2, pos, W2); img.paste(L, pos, L)
    return img

FRIEND_PITCH["oscar"] = 1.16

# ---------------- HAZEL THE SQUIRREL (2026-12-29 friend) ----------------
# a round CINNAMON-RED squirrel girl with a cream face and tummy, tall pointy ears with fluffy tufts, big HAZEL
# (golden-brown) eyes, rosy cheeks, a little pink nose, small paws, big feet, a HUGE fluffy tail with a cream stripe,
# and her signature: a brown ACORN-CAP HAT with a tiny stem and a green leaf. NO teeth ever (a smile, an 'o' mouth).
# Super power: TAIL TWIRL (twirl=0..1: her tail swings up over her head and spins like a propeller -> she can hover
# and blow a big WIND: dries Papa, flies kites, blows out candles, pushes things). puff=0..1 = puffed-up cheeks (blowing).
# Catchphrase "Twirly-whirly... WHOOSH!"; signature sound = a rising whirr + whoosh + ding (hazel_twirl_sfx),
# chitter = quick "chit-chit" chirps (hazel_chitter_sfx).
HZ_R = (210, 105, 45); HZ_RD = (160, 70, 30); HZ_C = (252, 234, 205); HZ_A = (135, 88, 45); HZ_AD = (95, 60, 30)
HZ_IR = (190, 135, 35); HZ_LF = (90, 180, 70)
HZ_LW, HZ_LH = 1240, 1300
_HZ_CX, _HZ_FT = 620, 1280

def _hz_tail_pts(t, twirl, Y, bob):
    """centre line of the fluffy tail (layer coords) + radii."""
    pts = []
    if twirl > 0.5:      # tail straight up behind her back to a propeller hub above the head
        for k in range(10):
            q = k / 9; pts.append((_HZ_CX + 150 - 150 * q, Y + 880 + bob - 820 * q, 62 - 20 * q))
        return pts
    sw = 14 * math.sin(t * 2.2); cx = _HZ_CX
    def bz(p0, p1, p2, p3, q): return tuple((1 - q) ** 3 * a + 3 * (1 - q) ** 2 * q * b + 3 * (1 - q) * q * q * c + q ** 3 * e for a, b, c, e in zip(p0, p1, p2, p3))
    A0, A1, A2, A3 = (cx + 140, Y + 930 + bob), (cx + 440, Y + 720 + bob), (cx + 470 + sw, Y + 40 + bob), (cx + 230 + sw, Y + 10 + bob)
    B1, B2, B3 = (cx + 90 + sw, Y - 20 + bob), (cx + 70 + sw, Y + 110 + bob), (cx + 150 + sw, Y + 170 + bob)
    for k in range(22):
        q = k / 21; x, y = bz(A0, A1, A2, A3, q); pts.append((x, y, 62 + 70 * math.sin(math.pi * min(1.0, 0.15 + q * 0.8))))
    for k in range(1, 9):
        q = k / 8; x, y = bz(A3, B1, B2, B3, q); pts.append((x, y, 95 - 40 * q))
    return pts

def hazel_layer(s=1.0, t=0.0, mouth=0.0, laugh=False, blink=False, look=(0, 0), arm=30, arm_l=-30, run=0.0,
                brows=0, shock=False, wink=False, twirl=0.0, puff=0.0, hat=True):
    """arm / arm_l: 0 down, 90 out, 170 up. twirl 0..1 (>0.5 = the tail spins as a propeller above her head).
    puff 0..1 = cheeks puffed (blowing). Unmirrored Hazel faces the viewer."""
    Kx = 2; tw = clamp(twirl); pf = clamp(puff)
    L = Image.new("RGBA", (HZ_LW * Kx, HZ_LH * Kx), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    def E(x0, y0, x1, y1, **kw):
        if "width" in kw: kw["width"] = int(kw["width"] * Kx)
        d.ellipse([x0 * Kx, y0 * Kx, max(x0 + 1, x1) * Kx, max(y0 + 1, y1) * Kx], **kw)
    def C(x, y, r, **kw): E(x - r, y - r, x + r, y + r, **kw)
    def LN(pts, c, w): d.line([(x * Kx, y * Kx) for x, y in pts], fill=c, width=max(1, int(w * Kx)), joint="curve")
    def PG(pts, **kw): d.polygon([(x * Kx, y * Kx) for x, y in pts], **kw)
    cx, ft = _HZ_CX, _HZ_FT
    bob = 7 * math.sin(t * 3.4); Y = 200
    # ---- the huge fluffy tail (behind) ----
    pts = _hz_tail_pts(t, tw, Y, bob)
    for (x, y, r) in pts: C(x, y, r + 9, fill=OUTL)
    for (x, y, r) in pts: C(x, y, r, fill=HZ_R)
    for j in range(2, len(pts) - 3):
        (x0_, y0_, r0_), (x1_, y1_, r1_) = pts[j], pts[j + 1]; LN([(x0_, y0_), (x1_, y1_)], HZ_C, 0.55 * (r0_ + r1_) / 2)
    for k, (x, y, r) in enumerate(pts[1:-2:3]):        # fluffy fur ticks on the outer edge
        LN([(x + r * 0.75, y - r * 0.1), (x + r * 1.0, y - r * 0.35)], HZ_RD, 6)
    if tw > 0.5:         # propeller: two fluffy blades spinning round the hub above her head
        hx_, hy_ = cx, Y - 40 + bob; ang = t * 26
        blur = Image.new("RGBA", L.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(blur)
        bd.ellipse([(hx_ - 330) * Kx, (hy_ - 72) * Kx, (hx_ + 330) * Kx, (hy_ + 72) * Kx], fill=HZ_R + (130,), outline=OUTL + (200,), width=5 * Kx)
        bd.ellipse([(hx_ - 220) * Kx, (hy_ - 46) * Kx, (hx_ + 220) * Kx, (hy_ + 46) * Kx], fill=HZ_C + (90,))
        L.alpha_composite(blur); d = ImageDraw.Draw(L)
        for j in range(2):
            a = ang + j * math.pi; ex_, ey_ = hx_ + 300 * math.cos(a), hy_ + 62 * math.sin(a)
            for k in range(6):
                q = (k + 1) / 6; px_, py_ = hx_ + (ex_ - hx_) * q, hy_ + (ey_ - hy_) * q; r = 30 + 26 * math.sin(math.pi * q)
                C(px_, py_, r + 7, fill=OUTL)
            for k in range(6):
                q = (k + 1) / 6; px_, py_ = hx_ + (ex_ - hx_) * q, hy_ + (ey_ - hy_) * q; r = 30 + 26 * math.sin(math.pi * q)
                C(px_, py_, r, fill=HZ_R)
        C(hx_, hy_, 40, fill=HZ_RD, outline=OUTL, width=7)
        for k in range(3):     # whirr arcs
            rr = 360 + 30 * k
            d.arc([(hx_ - rr) * Kx, (hy_ - rr * 0.24) * Kx, (hx_ + rr) * Kx, (hy_ + rr * 0.24) * Kx], (ang * 57 + 120 * k) % 360, (ang * 57 + 120 * k + 50) % 360, fill=(255, 255, 255), width=6 * Kx)
    # ---- legs + big feet ----
    for sx in (-1, 1):
        lift = 36 * max(0.0, math.sin(t * 12 + (0 if sx < 0 else math.pi))) * run
        x0 = cx + sx * 110; y1 = ft - lift
        E(x0 - 72, Y + 860 + bob - lift, x0 + 72, y1 - 25, fill=HZ_R, outline=OUTL, width=8)
        E(x0 - 95 + sx * 25, y1 - 60, x0 + 95 + sx * 25, y1 + 4, fill=HZ_RD, outline=OUTL, width=8)
        E(x0 - 60 + sx * 25, y1 - 48, x0 + 30 + sx * 25, y1 - 22, fill=(190, 100, 55))
    # ---- body ----
    by = Y + 720 + bob
    E(cx - 235, by - 245, cx + 235, by + 235, fill=HZ_R, outline=OUTL, width=9)
    E(cx - 160, by - 160, cx + 160, by + 210, fill=HZ_C)
    # ---- arms with little paws ----
    def limb(sx, ang):
        a = math.radians(ang); sh = (cx + sx * 190, Y + 600 + bob); Ln = 160
        hx, hy = sh[0] + sx * Ln * math.sin(a), sh[1] + Ln * math.cos(a)
        LN([sh, (hx, hy)], OUTL, 74); LN([sh, (hx, hy)], HZ_R, 58)
        C(hx, hy, 38, fill=HZ_RD, outline=OUTL, width=7)
        ux, uy = (hx - sh[0]) / Ln, (hy - sh[1]) / Ln; px_, py_ = -uy, ux
        for k in (-1, 1): LN([(hx + ux * 14 + px_ * 13 * k, hy + uy * 14 + py_ * 13 * k), (hx + ux * 34 + px_ * 16 * k, hy + uy * 34 + py_ * 16 * k)], OUTL, 5)
    limb(-1, -arm_l); limb(1, arm)
    # ---- head ----
    hx0, hy0 = cx, Y + 330 + bob
    for sx in (-1, 1):        # tall pointy ears with tufts
        ex_ = hx0 + sx * 150
        PG([(ex_ - 70, hy0 - 120), (ex_ + 70, hy0 - 120), (ex_ + sx * 30, hy0 - 330)], fill=HZ_R, outline=OUTL, width=8 * Kx)
        PG([(ex_ - 36, hy0 - 135), (ex_ + 36, hy0 - 135), (ex_ + sx * 22, hy0 - 270)], fill=(255, 170, 170))
        for k in (-1, 0, 1): LN([(ex_ + sx * 30, hy0 - 320), (ex_ + sx * 30 + 26 * k + sx * 18, hy0 - 380 - 10 * abs(k))], HZ_RD, 12)
    E(hx0 - 235, hy0 - 205, hx0 + 235, hy0 + 205, fill=HZ_R, outline=OUTL, width=9)
    E(hx0 - 185, hy0 - 95, hx0 + 185, hy0 + 195, fill=HZ_C)
    # ---- acorn-cap hat (signature) ----
    if hat:
        E(hx0 - 165, hy0 - 270, hx0 + 165, hy0 - 120, fill=HZ_A, outline=OUTL, width=8)
        for k in range(-3, 4):
            LN([(hx0 + 45 * k - 30, hy0 - 250 + abs(k) * 6), (hx0 + 45 * k + 30, hy0 - 140)], HZ_AD, 5)
            LN([(hx0 + 45 * k + 30, hy0 - 250 + abs(k) * 6), (hx0 + 45 * k - 30, hy0 - 140)], HZ_AD, 5)
        E(hx0 - 175, hy0 - 160, hx0 + 175, hy0 - 112, fill=HZ_AD, outline=OUTL, width=7)
        LN([(hx0, hy0 - 262), (hx0 + 14, hy0 - 312)], OUTL, 22); LN([(hx0, hy0 - 262), (hx0 + 14, hy0 - 312)], HZ_AD, 12)
        PG([(hx0 + 14, hy0 - 300), (hx0 + 95, hy0 - 350), (hx0 + 150, hy0 - 300), (hx0 + 70, hy0 - 270)], fill=HZ_LF, outline=OUTL, width=6 * Kx)
        LN([(hx0 + 25, hy0 - 297), (hx0 + 135, hy0 - 305)], (60, 140, 50), 5)
    lx_, ly_ = look
    shut_all = laugh or blink
    for sx in (-1, 1):
        ex, ey = hx0 + sx * 92, hy0 - 20
        shut = shut_all or (wink and sx == 1)
        if laugh: d.arc([(ex - 46) * Kx, (ey - 12) * Kx, (ex + 46) * Kx, (ey + 42) * Kx], 200, 340, fill=OUTL, width=11 * Kx)
        elif shut: d.arc([(ex - 46) * Kx, (ey - 26) * Kx, (ex + 46) * Kx, (ey + 22) * Kx], 20, 160, fill=OUTL, width=10 * Kx)
        else:
            rr = 1.12 if shock else 1.0
            E(ex - 56 * rr, ey - 66 * rr, ex + 56 * rr, ey + 66 * rr, fill=(255, 255, 255), outline=OUTL, width=7)
            ix, iy = ex + lx_ * 0.8, ey + ly_ * 0.8 + 6
            C(ix, iy, 40, fill=HZ_IR); C(ix, iy, 23, fill=(25, 18, 10))
            C(ix + 13, iy - 16, 13, fill=(255, 255, 255)); C(ix - 10, iy + 13, 6, fill=(255, 255, 255))
            for k in (-1, 0, 1):   # lashes
                LN([(ex + sx * (30 + 14 * k), ey - 62 * rr), (ex + sx * (40 + 20 * k), ey - 84 * rr)], OUTL, 5)
        lift = 22 if brows == 1 else 0; sad = brows == 2
        d.arc([(ex - 44) * Kx, (ey - 112 - lift) * Kx, (ex + 44) * Kx, (ey - 78 - lift) * Kx],
              200 + (20 * sx if sad else 0), 340 + (20 * sx if sad else 0), fill=OUTL, width=8 * Kx)
    bl = Image.new("RGBA", L.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(bl)
    for sx in (-1, 1): bd.ellipse([(hx0 + sx * 160 - 36) * Kx, (hy0 + 55) * Kx, (hx0 + sx * 160 + 36) * Kx, (hy0 + 92) * Kx], fill=(255, 110, 120, 170))
    L.alpha_composite(bl); d = ImageDraw.Draw(L)
    # ---- muzzle: puffy cheeks + pink nose ----
    my = hy0 + 85; cr = 62 + 40 * pf
    for sx in (-1, 1): E(hx0 + sx * 52 - cr, my - 45 - 12 * pf, hx0 + sx * 52 + cr, my + 45 + 18 * pf, fill=(255, 244, 222), outline=OUTL, width=6)
    E(hx0 - 30, my - 66, hx0 + 30, my - 26, fill=(240, 110, 130), outline=OUTL, width=6); C(hx0 - 10, my - 54, 7, fill=(255, 210, 220))
    for sx in (-1, 1):
        for k in (-1, 1): LN([(hx0 + sx * (100 + 40 * pf), my + 10 * k), (hx0 + sx * (200 + 40 * pf), my - 14 + 24 * k)], OUTL, 4)
    if pf > 0.3:
        C(hx0, my + 62 + 10 * pf, 18, fill=(150, 40, 50), outline=OUTL, width=6)
    else:
        op = 0.0 if not (mouth > 0.08 or shock or laugh) else (0.85 if laugh else max(mouth, 0.7 if shock else 0))
        if op > 0:
            E(hx0 - 48, my + 44, hx0 + 48, my + 70 + 64 * op, fill=(150, 40, 50), outline=OUTL, width=7)
            E(hx0 - 26, my + 56 + 32 * op, hx0 + 26, my + 70 + 56 * op, fill=(255, 120, 140))
        else:
            d.arc([(hx0 - 46) * Kx, (my + 16) * Kx, (hx0 + 46) * Kx, (my + 64) * Kx], 25, 155, fill=OUTL, width=7 * Kx)
    return L.resize((max(2, int(HZ_LW * s)), max(2, int(HZ_LH * s))), Image.LANCZOS)

def hazel(img, x, base, s=0.42, t=0.0, mirror=False, tilt=0.0, hop=0.0, **kw):
    """paste Hazel with her feet at (x, base)."""
    L = hazel_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    up = hop * 70 * s / 0.5 * abs(math.sin(t * 7)) if hop > 0 else 0.0
    if abs(tilt) > 0.1: L = L.rotate(tilt, resample=Image.BICUBIC, center=(L.width / 2, L.height * 0.97))
    img.paste(L, (int(x - L.width / 2), int(base - L.height + (HZ_LH - _HZ_FT) * s - up)), L)
    return L

def hazel_head_top(x, base, s): return x, base - (_HZ_FT - 330) * s
def hazel_head(x, base, s): return x, base - (_HZ_FT - 530) * s
def hazel_hub(x, base, s): return x, base - (_HZ_FT - 160) * s       # propeller hub when twirl > 0.5 (scene coords)

def _whirr(dur=1.0, f0=90.0, f1=260.0):
    n = int(dur * SR); tt = np.arange(n) / SR; q = tt / dur
    f = f0 + (f1 - f0) * q ** 0.7; ph = 2 * np.pi * np.cumsum(f) / SR
    trem = 0.55 + 0.45 * np.sin(2 * np.pi * np.cumsum(8 + 30 * q) / SR)
    rng = np.random.default_rng(7); nz = np.convolve(rng.standard_normal(n), np.ones(18) / 18, "same")
    env = np.minimum(1, tt / 0.08) * np.minimum(1, (dur - tt) / 0.15)
    return (0.5 * np.sign(np.sin(ph)) * 0.4 + 0.6 * np.sin(ph) + 0.5 * nz) * trem * env

def _chit(f=2600.0, dur=0.07):
    n = int(dur * SR); tt = np.arange(n) / SR; fr = f * (1 - 0.25 * tt / dur)
    ph = 2 * np.pi * np.cumsum(fr) / SR
    return np.sin(ph) * np.sin(np.pi * tt / dur) ** 1.5

def hazel_twirl(amp=0.2):
    """'Twirly-whirly... WHOOSH!': chit-chit, a rising propeller whirr, a whoosh and a sparkly ding."""
    dur = 2.0; out = np.zeros(int(dur * SR)); tt = np.arange(len(out)) / SR
    for k in range(3):
        q = _chit(2500.0 + 300 * k); a = int(0.11 * k * SR); out[a:a + len(q)] += q * 0.35
    w = _whirr(1.2); a = int(0.35 * SR); out[a:a + len(w)] += w * 0.45
    rng = np.random.default_rng(11); n = int(0.6 * SR); nz = rng.standard_normal(n)
    nz = np.convolve(nz, np.ones(6) / 6, "same") * np.sin(np.pi * np.arange(n) / n) ** 2
    a = int(1.2 * SR); out[a:a + n] += nz * 0.5
    for k, f in enumerate((1568.0, 2093.0, 2637.0)):
        a = int((1.55 + 0.07 * k) * SR); sg = tt[:len(out) - a]
        out[a:] += np.sin(2 * np.pi * f * sg) * np.exp(-sg * 6) * 0.2
    return out * amp

def hazel_twirl_sfx(mix, st, amp=0.2): mix.add(st, hazel_twirl(amp))
def hazel_whirr_sfx(mix, st, dur=1.0, amp=0.1): mix.add(st, _whirr(dur, 160.0, 230.0) * amp)
def hazel_chitter_sfx(mix, st, amp=0.12, n=4):
    for k in range(n): mix.add(st + 0.1 * k, _chit(2400.0 + 260 * (k % 3)) * amp)

def hazel_sticker(img, s, x, feet, outline=14, mirror=False, t=0.0, tilt=0.0, **kw):
    """Hazel with a thick white sticker outline (covers/thumbnails)."""
    from PIL import ImageFilter
    L = hazel_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    if abs(tilt) > 0.1: L = L.rotate(tilt, expand=True, resample=Image.BICUBIC)
    bb = L.getbbox()
    if bb: L = L.crop((bb[0], bb[1], bb[2], bb[3]))
    m = Image.fromarray((np.array(L)[:, :, 3] > 160).astype(np.uint8) * 255).filter(ImageFilter.MaxFilter(outline * 2 + 1))
    W2 = Image.new("RGBA", L.size, (255, 255, 255, 0)); W2.putalpha(m)
    pos = (int(x - L.width / 2), int(feet - L.height)); img.paste(W2, pos, W2); img.paste(L, pos, L)
    return img

FRIEND_PITCH["hazel"] = 1.26

# ---------------- POM THE PANDA (2026-12-30 friend) ----------------
# a round, chubby PANDA boy: snow-white head + tummy, charcoal ears, droopy eye patches, arms, legs and a shoulder band,
# big shiny brown eyes, a little black button nose, pink cheeks, and his signature: a bright YELLOW knitted BEANIE with
# a big TEAL POM-POM on top. NO teeth ever (a smile, an 'o' mouth).
# Super power: ROLY-POLY (roll=0..1, > 0.5 = he curls up into a round ball; the scene rotates him with rot/cy so he rolls
# like a bowling ball, knocks things over, rolls up ramps, packs snow ...). dizzy=True = swirly eyes after rolling.
# Catchphrase "Roly-poly... ROLL!"; signature sound = a rumbly roll + a rising "wheee" + a boing (pom_roll_sfx),
# giggle = quick "hee-hee" chirps (pom_giggle_sfx).
PM_W = (250, 250, 252); PM_T = (236, 238, 244); PM_K = (52, 52, 66); PM_KL = (95, 95, 115)
PM_HAT = (255, 205, 45); PM_HATD = (228, 165, 25); PM_POM = (40, 185, 195); PM_POMD = (25, 140, 150); PM_IR = (120, 75, 40)
PM_LW, PM_LH = 1240, 1300
_PM_CX, _PM_FT = 620, 1280
PM_BALL_C, PM_BALL_R = 650, 330           # ball pose: centre y + radius in layer coords

def _pm_face(E, C, LN, d, Kx, hx0, hy0, look, laugh, blink, wink, shock, brows, mouth, dizzy, t, R=1.0):
    """eye patches + eyes + nose + mouth + cheeks of Pom (head centre hx0, hy0; R = scale)."""
    for sx in (-1, 1):       # droopy charcoal eye patches
        ex, ey = hx0 + sx * 96 * R, hy0 + 4 * R
        E(ex - 72 * R, ey - 78 * R, ex + 72 * R, ey + 92 * R, fill=PM_K)
        E(ex + sx * 14 * R - 62 * R, ey - 30 * R, ex + sx * 14 * R + 62 * R, ey + 112 * R, fill=PM_K)
    lx_, ly_ = look
    for sx in (-1, 1):
        ex, ey = hx0 + sx * 92 * R, hy0 + 10 * R
        shut = laugh or blink or (wink and sx == 1)
        if dizzy:
            for k in range(3):
                rr = (14 + 13 * k) * R; a0 = (t * 400 + 120 * k) % 360
                d.arc([(ex - rr) * Kx, (ey - rr) * Kx, (ex + rr) * Kx, (ey + rr) * Kx], a0, a0 + 250, fill=(255, 255, 255), width=int(6 * R * Kx))
        elif laugh: d.arc([(ex - 40 * R) * Kx, (ey - 8 * R) * Kx, (ex + 40 * R) * Kx, (ey + 40 * R) * Kx], 200, 340, fill=(255, 255, 255), width=int(10 * R * Kx))
        elif shut: d.arc([(ex - 40 * R) * Kx, (ey - 24 * R) * Kx, (ex + 40 * R) * Kx, (ey + 20 * R) * Kx], 20, 160, fill=(255, 255, 255), width=int(9 * R * Kx))
        else:
            rr = 1.14 if shock else 1.0
            E(ex - 46 * R * rr, ey - 52 * R * rr, ex + 46 * R * rr, ey + 52 * R * rr, fill=(255, 255, 255), outline=OUTL, width=6 * R)
            ix, iy = ex + lx_ * 0.7 * R, ey + ly_ * 0.7 * R + 6 * R
            C(ix, iy, 33 * R, fill=PM_IR); C(ix, iy, 19 * R, fill=(25, 18, 10))
            C(ix + 11 * R, iy - 13 * R, 11 * R, fill=(255, 255, 255)); C(ix - 9 * R, iy + 11 * R, 5 * R, fill=(255, 255, 255))
        lift = 20 if brows == 1 else 0; sad = brows == 2
        d.arc([(ex - 40 * R) * Kx, (ey - (118 + lift) * R) * Kx, (ex + 40 * R) * Kx, (ey - (86 + lift) * R) * Kx],
              200 + (20 * sx if sad else 0), 340 + (20 * sx if sad else 0), fill=PM_K, width=int(9 * R * Kx))
    # muzzle bump + nose + cheeks
    my = hy0 + 112 * R
    E(hx0 - 88 * R, my - 52 * R, hx0 + 88 * R, my + 58 * R, fill=(255, 255, 255), outline=(215, 215, 225), width=3 * R)
    d.rounded_rectangle([(hx0 - 30 * R) * Kx, (my - 46 * R) * Kx, (hx0 + 30 * R) * Kx, (my - 12 * R) * Kx], radius=int(16 * R * Kx), fill=PM_K, outline=OUTL, width=int(4 * R * Kx))
    C(hx0 - 10 * R, my - 36 * R, 6 * R, fill=(150, 150, 170))
    op = 0.0 if not (mouth > 0.08 or shock or laugh) else (0.85 if laugh else max(mouth, 0.7 if shock else 0))
    if op > 0:
        E(hx0 - 36 * R, my - 4 * R, hx0 + 36 * R, my + (18 + 46 * op) * R, fill=(150, 40, 50), outline=OUTL, width=6 * R)
        E(hx0 - 20 * R, my + (6 + 22 * op) * R, hx0 + 20 * R, my + (16 + 40 * op) * R, fill=(255, 120, 140))
    else:
        LN([(hx0, my - 12 * R), (hx0, my + 6 * R)], OUTL, 5 * R)
        d.arc([(hx0 - 40 * R) * Kx, (my - 26 * R) * Kx, (hx0) * Kx, (my + 20 * R) * Kx], 20, 160, fill=OUTL, width=int(6 * R * Kx))
        d.arc([(hx0) * Kx, (my - 26 * R) * Kx, (hx0 + 40 * R) * Kx, (my + 20 * R) * Kx], 20, 160, fill=OUTL, width=int(6 * R * Kx))

def _pm_hat(E, C, LN, PG, hx0, top, R=1.0, t=0.0):
    """yellow knitted beanie (dome from top to top + 170R) + teal pom-pom."""
    dome = [(hx0 + 205 * R * math.cos(a), top + 150 * R - 150 * R * math.sin(a)) for a in [math.pi * k / 24 for k in range(25)]]
    PG(dome, fill=PM_HAT, outline=OUTL, width=8 * R); LN(dome, OUTL, 8 * R)
    for k in range(-3, 4):
        LN([(hx0 + 42 * k * R, top + 22 * R + abs(k) * 9 * R), (hx0 + 46 * k * R, top + 150 * R)], PM_HATD, 6 * R)
    E(hx0 - 222 * R, top + 120 * R, hx0 + 222 * R, top + 195 * R, fill=PM_HATD, outline=OUTL, width=7 * R)
    for k in range(-5, 6): LN([(hx0 + 38 * k * R, top + 132 * R), (hx0 + 38 * k * R, top + 184 * R)], (205, 140, 15), 5 * R)
    wob = 6 * math.sin(t * 5)
    px, py = hx0 + wob * R, top - 18 * R
    for k in range(9):
        a = k * 2 * math.pi / 9; C(px + 34 * R * math.cos(a), py + 30 * R * math.sin(a), 30 * R, fill=OUTL)
    for k in range(9):
        a = k * 2 * math.pi / 9; C(px + 34 * R * math.cos(a), py + 30 * R * math.sin(a), 24 * R, fill=PM_POM)
    C(px, py, 36 * R, fill=PM_POM); C(px - 14 * R, py - 14 * R, 12 * R, fill=(150, 230, 235))

def pom_layer(s=1.0, t=0.0, mouth=0.0, laugh=False, blink=False, look=(0, 0), arm=30, arm_l=-30, run=0.0,
              brows=0, shock=False, wink=False, roll=0.0, hat=True, dizzy=False):
    """arm / arm_l: 0 down, 90 out, 170 up. roll > 0.5 = curled up into a ball (centre PM_BALL_C, radius PM_BALL_R in
    layer coords; spin it with rot). dizzy = swirly eyes. Unmirrored Pom faces the viewer."""
    Kx = 2
    L = Image.new("RGBA", (PM_LW * Kx, PM_LH * Kx), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    def E(x0, y0, x1, y1, **kw):
        if "width" in kw: kw["width"] = max(1, int(kw["width"] * Kx))
        d.ellipse([x0 * Kx, y0 * Kx, max(x0 + 1, x1) * Kx, max(y0 + 1, y1) * Kx], **kw)
    def C(x, y, r, **kw): E(x - r, y - r, x + r, y + r, **kw)
    def LN(pts, c, w): d.line([(x * Kx, y * Kx) for x, y in pts], fill=c, width=max(1, int(w * Kx)), joint="curve")
    def PG(pts, **kw):
        if "width" in kw: kw["width"] = max(1, int(kw["width"] * Kx))
        d.polygon([(x * Kx, y * Kx) for x, y in pts], **kw)
    cx = _PM_CX
    if roll > 0.5:
        # ---- the ROLY-POLY ball: a round white ball, charcoal band + tucked paws, the face peeking out ----
        bc, R = PM_BALL_C, PM_BALL_R
        for sx in (-1, 1): C(cx + sx * 190, bc - 250, 72, fill=PM_K, outline=OUTL, width=8)       # ears
        C(cx, bc, R, fill=PM_W, outline=OUTL, width=10)
        d.chord([(cx - R) * Kx, (bc - R) * Kx, (cx + R) * Kx, (bc + R) * Kx], 20, 160, fill=PM_K)    # charcoal belly band
        d.arc([(cx - R) * Kx, (bc - R) * Kx, (cx + R) * Kx, (bc + R) * Kx], 0, 360, fill=OUTL, width=10 * Kx)
        for sx in (-1, 1):       # tucked paws + foot pads
            C(cx + sx * 150, bc + 170, 70, fill=PM_K, outline=OUTL, width=7)
            C(cx + sx * 150, bc + 180, 32, fill=PM_KL)
            for k in (-1, 0, 1): C(cx + sx * 150 + 26 * k, bc + 138, 11, fill=PM_KL)
        for k in range(3):       # speed arcs inside the ball
            a0 = (t * 600 + 120 * k) % 360
            d.arc([(cx - R + 30) * Kx, (bc - R + 30) * Kx, (cx + R - 30) * Kx, (bc + R - 30) * Kx], a0, a0 + 40, fill=(200, 205, 220), width=8 * Kx)
        _pm_face(E, C, LN, d, Kx, cx, bc - 70, look, laugh or not dizzy, blink, wink, False, 0, mouth if mouth > 0.1 else 0.0, dizzy, t, 0.8)
        if hat: _pm_hat(E, C, LN, PG, cx, bc - R - 20, 0.8, t)
        return L.resize((max(2, int(PM_LW * s)), max(2, int(PM_LH * s))), Image.LANCZOS)
    bob = 7 * math.sin(t * 3.2); Y = 200
    # ---- legs + big round feet ----
    for sx in (-1, 1):
        lift = 36 * max(0.0, math.sin(t * 12 + (0 if sx < 0 else math.pi))) * run
        x0 = cx + sx * 120; y1 = ft = _PM_FT - lift
        E(x0 - 85, Y + 880 + bob - lift, x0 + 85, y1 - 20, fill=PM_K, outline=OUTL, width=8)
        E(x0 - 100 + sx * 20, y1 - 80, x0 + 100 + sx * 20, y1 + 4, fill=PM_K, outline=OUTL, width=8)
        E(x0 - 46 + sx * 20, y1 - 62, x0 + 46 + sx * 20, y1 - 14, fill=PM_KL)
    # ---- chubby body + charcoal shoulder band ----
    by = Y + 770 + bob
    E(cx - 255, by - 250, cx + 255, by + 235, fill=PM_W, outline=OUTL, width=9)
    d.chord([(cx - 255) * Kx, (by - 250) * Kx, (cx + 255) * Kx, (by + 235) * Kx], 195, 345, fill=PM_K)
    d.arc([(cx - 255) * Kx, (by - 250) * Kx, (cx + 255) * Kx, (by + 235) * Kx], 0, 360, fill=OUTL, width=9 * Kx)
    E(cx - 165, by - 120, cx + 165, by + 200, fill=PM_T)
    # ---- arms (charcoal) with round paws ----
    def limb(sx, ang):
        a = math.radians(ang); sh = (cx + sx * 200, Y + 640 + bob); Ln = 170
        hx, hy = sh[0] + sx * Ln * math.sin(a), sh[1] + Ln * math.cos(a)
        LN([sh, (hx, hy)], OUTL, 96); LN([sh, (hx, hy)], PM_K, 80)
        C(hx, hy, 50, fill=PM_K, outline=OUTL, width=7); C(hx, hy + 4, 22, fill=PM_KL)
    limb(-1, -arm_l); limb(1, arm)
    # ---- head ----
    hx0, hy0 = cx, Y + 360 + bob
    for sx in (-1, 1): C(hx0 + sx * 200, hy0 - 140, 78, fill=PM_K, outline=OUTL, width=8)    # round ears (peek out of the beanie)
    E(hx0 - 250, hy0 - 225, hx0 + 250, hy0 + 220, fill=PM_W, outline=OUTL, width=9)
    if hat: _pm_hat(E, C, LN, PG, hx0, hy0 - 320, 1.0, t)
    bl = Image.new("RGBA", L.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(bl)
    for sx in (-1, 1): bd.ellipse([(hx0 + sx * 178 - 40) * Kx, (hy0 + 95) * Kx, (hx0 + sx * 178 + 40) * Kx, (hy0 + 135) * Kx], fill=(255, 120, 150, 170))
    L.alpha_composite(bl); d = ImageDraw.Draw(L)
    _pm_face(E, C, LN, d, Kx, hx0, hy0, look, laugh, blink, wink, shock, brows, mouth, dizzy, t, 1.0)
    return L.resize((max(2, int(PM_LW * s)), max(2, int(PM_LH * s))), Image.LANCZOS)

def pom(img, x, base, s=0.42, t=0.0, mirror=False, tilt=0.0, hop=0.0, **kw):
    """paste Pom with his feet (or the bottom of his ball) at (x, base)."""
    L = pom_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    up = hop * 70 * s / 0.5 * abs(math.sin(t * 7)) if hop > 0 else 0.0
    bottom = _PM_FT if kw.get("roll", 0.0) <= 0.5 else PM_BALL_C + PM_BALL_R
    if abs(tilt) > 0.1: L = L.rotate(tilt, resample=Image.BICUBIC, center=(L.width / 2, bottom * s))
    img.paste(L, (int(x - L.width / 2), int(base - bottom * s - up)), L)
    return L

def pom_head_top(x, base, s): return x, base - (_PM_FT - 250) * s
def pom_head(x, base, s): return x, base - (_PM_FT - 560) * s
def pom_ball_cy(base, s): return base - PM_BALL_R * s          # rot centre (scene y) for a ball resting on base

def _rumble(dur=1.0, rate=7.0, seed=5):
    n = int(dur * SR); tt = np.arange(n) / SR; rng = np.random.default_rng(seed)
    nz = np.convolve(rng.standard_normal(n), np.ones(60) / 60, "same")
    am = 0.55 + 0.45 * np.sin(2 * np.pi * rate * tt) ** 2
    body = np.sin(2 * np.pi * np.cumsum(70 + 10 * np.sin(2 * np.pi * rate * tt)) / SR)
    env = np.minimum(1, tt / 0.08) * np.minimum(1, (dur - tt) / 0.12)
    return (2.2 * nz + 0.5 * body) * am * env

def _wheee(dur=0.7, f0=500.0, f1=1300.0):
    n = int(dur * SR); tt = np.arange(n) / SR; q = tt / dur
    f = f0 + (f1 - f0) * q ** 0.8 + 25 * np.sin(2 * np.pi * 6 * tt)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * q) ** 0.7

def _boing(dur=0.45, f=240.0):
    n = int(dur * SR); tt = np.arange(n) / SR
    fr = f * (1 + 0.6 * np.exp(-tt * 9) * np.sin(2 * np.pi * 16 * tt))
    return np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-tt * 6)

def pom_roll(amp=0.2):
    """'Roly-poly... ROLL!': two giggle chirps, a rumbly roll, a rising wheee and a boing."""
    dur = 2.2; out = np.zeros(int(dur * SR))
    for k in range(2):
        q = _wheee(0.12, 900 + 200 * k, 1300 + 200 * k); a = int(0.13 * k * SR); out[a:a + len(q)] += q * 0.3
    r = _rumble(1.3, 8.0); a = int(0.35 * SR); out[a:a + len(r)] += r * 0.5
    w = _wheee(0.6); a = int(0.9 * SR); out[a:a + len(w)] += w * 0.3
    b = _boing(); a = int(1.65 * SR); out[a:a + len(b)] += b * 0.5
    return out * amp

def pom_roll_sfx(mix, st, amp=0.2): mix.add(st, pom_roll(amp))
def pom_rumble_sfx(mix, st, dur=1.0, amp=0.1): mix.add(st, _rumble(dur, 8.0, int(st * 7) % 50 + 3) * amp)
def pom_giggle_sfx(mix, st, amp=0.12, n=3):
    for k in range(n): mix.add(st + 0.14 * k, _wheee(0.11, 1000.0 + 120 * (k % 2), 1400.0 + 120 * (k % 2)) * amp)
def pom_boing_sfx(mix, st, amp=0.2): mix.add(st, _boing() * amp)

def pom_sticker(img, s, x, feet, outline=14, mirror=False, t=0.0, tilt=0.0, **kw):
    """Pom with a thick white sticker outline (covers/thumbnails)."""
    from PIL import ImageFilter
    L = pom_layer(s, t, **kw)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    if abs(tilt) > 0.1: L = L.rotate(tilt, expand=True, resample=Image.BICUBIC)
    bb = L.getbbox()
    if bb: L = L.crop((bb[0], bb[1], bb[2], bb[3]))
    m = Image.fromarray((np.array(L)[:, :, 3] > 160).astype(np.uint8) * 255).filter(ImageFilter.MaxFilter(outline * 2 + 1))
    W2 = Image.new("RGBA", L.size, (255, 255, 255, 0)); W2.putalpha(m)
    pos = (int(x - L.width / 2), int(feet - L.height)); img.paste(W2, pos, W2); img.paste(L, pos, L)
    return img

FRIEND_PITCH["pom"] = 1.18
