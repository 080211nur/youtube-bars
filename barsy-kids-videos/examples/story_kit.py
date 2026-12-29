"""Story engine for the 8–9 minute STORY cartoons (daily batch from 2026-12-10).

A cartoon = a list of beats (name, seconds). For every beat the video script writes
  * an audio function  A_<beat>(mix, T)   (T = absolute start of the beat)
  * a visual function  V_<beat>(sc)       (sc.u = seconds into the beat; set actors / props / words / camera)
and a dialogue list DLG = [(beat, u, who, "text"), ...]: the engine plays a babble voice for it (lip-sync channel
= who) and draws a speech balloon above the speaker. Songs are lists of S.mel lines -> karaoke + la-la voice.

Engine pieces: Timeline, Scene (actors: papa / kid / frog / star / maple / pip / lulu / clover / ellie / gus), say() balloons, captions, try badges,
name card, quiz cards, music beds (happy / calm / sneaky / chase / sad), a 5-second long-video hook
(climax close-up -> "How did THIS happen?!" -> rewind -> "Earlier that morning...").
"""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop
SR = K.SR

# ---------------- timeline ----------------
class Timeline:
    def __init__(self, beats):
        self.names, self.start, self.dur = [], {}, {}
        t = 0.0
        for n, d in beats:
            assert n not in self.start, n
            self.names.append(n); self.start[n] = t; self.dur[n] = d; t += d
        self.total = t
    def __getitem__(self, n): return self.start[n]
    def end(self, n): return self.start[n] + self.dur[n]
    def at(self, t):
        for n in reversed(self.names):
            if t >= self.start[n]: return n, t - self.start[n]
        return self.names[0], t
    def table(self): return [(n, round(self.start[n], 1), self.dur[n]) for n in self.names]

# ---------------- voices (babble, no recorded words needed) ----------------
F0 = {"kid": 470, "papa": 205, "maple": 640, "pip": 560, "lulu": 720, "clover": 660, "ellie": 520, "gus": 400, "kip": 560, "dottie": 700, "ollie": 430, "rory": 520, "ziggy": 500, "tula": 600, "dex": 540, "cammy": 580, "fizz": 700, "poppy": 600, "sunny": 720, "penny": 680, "oscar": 620, "hazel": 640, "pom": 560, "frog": 780, "star": 900, "all": 470}
def syllables(txt):
    w = [x for x in txt.replace("-", " ").split() if any(c.isalpha() for c in x)]
    n = 0
    for x in w:
        v = 0; prev = False
        for c in x.lower():
            isv = c in "aeiouy"
            if isv and not prev: v += 1
            prev = isv
        n += max(1, min(3, v))
    return max(2, min(14, n))

def babble(txt, who="kid", seed=0):
    rnd = random.Random(seed * 31 + len(txt)); f0 = F0.get(who, 470); n = syllables(txt); out = []
    excl = txt.strip().endswith("!"); ques = txt.strip().endswith("?")
    for k in range(n):
        v = rnd.choice("aeiouaeo"); d = rnd.uniform(0.11, 0.16) * (1.25 if who == "papa" else 1.0)
        last = k == n - 1
        f = f0 * rnd.uniform(0.92, 1.1) * (1.0 + (0.25 if (last and ques) else 0) + (0.12 if (excl and k == 0) else 0))
        if last: d *= 1.6
        c = rnd.choice("lmnl")
        out.append(B.kid_voice([(0, "l" if c != "m" else "u"), (0.25, v), (1, v)], [(0, f * 0.94), (0.4, f), (1, f * (1.15 if last and ques else 0.92))], d, 0.42, seed * 13 + k))
        out.append(np.zeros(int(rnd.uniform(0.02, 0.05) * SR)))
    sig = np.concatenate(out)
    return sig * (1.15 if who == "papa" else 1.0)

def bubble_time(txt, sig_len): return max(sig_len + 0.9, 1.5 + 0.045 * len(txt))

def dialogue_audio(mix, TL, DLG, only=None, shift=0.0):
    """adds babble for every line (mouth channel = who). returns [(t0, t1, who, text)] for drawing."""
    out = []
    for i, (beat, u, who, txt) in enumerate(DLG):
        if only is not None and beat != only: continue
        t0 = TL[beat] + u + shift; sig = babble(txt, who, i)
        mix.add(t0, sig, 1.0, mouth=("kid" if who in ("all", "star") else who))
        out.append((t0, t0 + bubble_time(txt, len(sig) / SR), who, txt))
    return out

def dialogue_times(TL, DLG):
    out = []
    for i, (beat, u, who, txt) in enumerate(DLG):
        t0 = TL[beat] + u; out.append((t0, t0 + bubble_time(txt, syllables(txt) * 0.2 + 0.25), who, txt, beat))
    return out

# ---------------- music beds ----------------
def bed(mix, a, b, mood="happy", gain=0.4, bpm=None):
    if b - a < 0.3: return
    if mood == "happy": K.groove(mix, a, b, 60 / (bpm or 120), ["C", "F", "G", "C"], "bouncy", gain)
    elif mood == "calm": K.groove(mix, a, b, 60 / (bpm or 90), ["C", "Am", "F", "G"], "soft", gain * 1.3)
    elif mood == "sad": K.groove(mix, a, b, 60 / (bpm or 70), ["Am", "F", "C", "G"], "soft", gain * 1.2)
    elif mood == "chase": K.groove(mix, a, b, 60 / (bpm or 168), ["C", "G", "Am", "F"], "bouncy", gain * 1.1)
    elif mood == "party": K.groove(mix, a, b, 60 / (bpm or 128), ["F", "G", "Em", "Am"], "bouncy", gain * 1.15)
    elif mood == "sneaky":   # tip-toe staccato bass + pizzicato
        beat = 60 / (bpm or 112); seq = ["A2", "C3", "E3", "C3", "D3", "F3", "A3", "F3"]; i = 0; st = a
        while st < b - 0.05:
            mix.tone(st, K.NOTE[seq[i % 8]], beat * 0.35, 0.22 * gain, "bass")
            if i % 2 == 1: mix.tone(st, K.NOTE[seq[(i + 2) % 8]] * 4, 0.12, 0.05 * gain, "pluck")
            if i % 4 == 2: mix.hat(st, 0.05 * gain)
            st += beat; i += 1

# ---------------- songs ----------------
def song(lines, t0, bpm, rest=0.0, lead=4):
    """lines: S.mel(...) tuples. lead = count-in beats. returns (LINES, t_end)."""
    beat = 60 / bpm; t = t0 + lead * beat; out = []
    for li, (tx, n, d) in enumerate(lines):
        L = K.line(tx, n, d, t, beat, rest=rest, li=li); out.append(L); t = L["t1"]
    return out, t

def song_audio(mix, LINES, bpm, voice="kid", chords=("C", "F", "G", "C"), style="bouncy", gain=0.8, seed=0, count_in=True):
    beat = 60 / bpm
    if count_in:
        for k in range(4): mix.tone(LINES[0]["t0"] - (4 - k) * beat, K.NOTE["G5"] if k < 3 else K.NOTE["C6"], 0.14, 0.08, "glock"); mix.hat(LINES[0]["t0"] - (4 - k) * beat, 0.08)
        K.groove(mix, LINES[0]["t0"] - 4 * beat, LINES[0]["t0"], beat, list(chords), style, gain * 0.7)
    for L in LINES:
        K.groove(mix, L["t0"], L["t1"], beat, [chords[L["li"] % len(chords)]] * 2, style, gain)
        v = voice[L["li"]] if isinstance(voice, (list, tuple)) else voice
        S.sing_verse(mix, dict(voice=v), [L], seed=seed + L["li"] * 5)

# ---------------- scene ----------------
POSE = ("arm", "arm_l", "mouth", "laugh", "blink", "eyes", "look", "brows", "puff", "left_front")
MPOSE = ("arm", "arm_l", "mouth", "laugh", "blink", "look", "brows", "run", "tail", "cap", "shock")
PPOSE = ("arm", "arm_l", "mouth", "laugh", "blink", "look", "brows", "run", "shock", "scarf")
LPOSE = ("arm", "arm_l", "mouth", "laugh", "blink", "look", "brows", "run", "shock", "oneleg")
CPOSE = ("arm", "arm_l", "mouth", "laugh", "blink", "look", "brows", "run", "shock", "thump", "droop")
EPOSE = ("arm", "arm_l", "mouth", "laugh", "blink", "look", "brows", "run", "shock", "trunk", "flap", "puff", "wig", "point")
GPOSE = ("arm", "arm_l", "mouth", "laugh", "blink", "look", "brows", "run", "shock", "stretch", "wig", "lean", "tongue")
KPOSE = ("arm", "arm_l", "mouth", "laugh", "blink", "look", "brows", "run", "shock", "crouch", "ears", "pouch")
DPOSE = ("arm", "arm_l", "mouth", "laugh", "blink", "look", "brows", "run", "shock", "fly", "ant")
OPOSE = ("arm", "arm_l", "mouth", "laugh", "blink", "look", "brows", "run", "shock", "fly", "turn", "sleepy")
RPOSE = ("arm", "arm_l", "mouth", "laugh", "blink", "look", "brows", "run", "shock", "sniff", "tailup")
ZPOSE = ("arm", "arm_l", "mouth", "laugh", "blink", "look", "brows", "run", "shock", "zoom", "wink")
TPOSE = ("arm", "arm_l", "mouth", "laugh", "blink", "look", "brows", "run", "shock", "hug", "wink", "wiggle")
XPOSE = ("arm", "arm_l", "mouth", "laugh", "blink", "look", "brows", "run", "shock", "wink", "roar", "shell")
CAMPOSE = ("arm", "arm_l", "mouth", "laugh", "blink", "look", "brows", "run", "shock", "wink", "col", "fade", "shimmer", "silly")
FZPOSE = ("arm", "arm_l", "mouth", "laugh", "blink", "look", "brows", "run", "shock", "wink", "glow", "buzz")
PLPOSE = ("arm", "arm_l", "mouth", "laugh", "blink", "look", "brows", "run", "shock", "wink", "fluff", "hum")
SUPOSE = ("arm", "arm_l", "mouth", "laugh", "blink", "look", "brows", "run", "shock", "wink", "splash", "ring")
PNPOSE = ("arm", "arm_l", "mouth", "laugh", "blink", "look", "brows", "run", "shock", "wink", "sniff", "hat")
OSPOSE = ("arm", "arm_l", "mouth", "laugh", "blink", "look", "brows", "run", "shock", "wink", "juggle", "balls")
HZPOSE = ("arm", "arm_l", "mouth", "laugh", "blink", "look", "brows", "run", "shock", "wink", "twirl", "puff", "hat")
PMPOSE = ("arm", "arm_l", "mouth", "laugh", "blink", "look", "brows", "run", "shock", "wink", "roll", "hat", "dizzy")

class Scene:
    def __init__(self, t, beat, u, dur, W, H):
        self.t, self.beat, self.u, self.dur, self.W, self.H = t, beat, u, dur, W, H
        self.A = {}; self.under = []; self.over = []; self.ui = []; self.words = []
        self.cam = None; self.shake = 0.0; self.flash = 0.0; self.bubbles = True; self.karaoke = None
    def actor(self, name, kind, x, feet, s, z=0, **kw):
        a = dict(kind=kind, x=x, feet=feet, s=s, z=z); a.update(kw); self.A[name] = a; return a
    def word(self, txt, x, y, size, col, tt, stamp=False):
        if tt >= 0: self.words.append((txt, x, y, size, col, tt, stamp))

def head_top(a):
    k, s = a["kind"], a["s"]
    if k in ("papa", "kid"): return a["x"], B.head_y(s, a["feet"]) - 230 * s
    if k == "maple": return a["x"], a["feet"] - 720 * s
    if k == "pip": return a["x"], a["feet"] - 640 * s
    if k == "lulu": return a["x"], a["feet"] - 790 * s
    if k == "clover": return a["x"], a["feet"] - 830 * s
    if k == "ellie": return a["x"], a["feet"] - 700 * s
    if k == "gus": return S.gus_head_top(a["x"], a["feet"], s, a.get("stretch", 0.0), a.get("mirror", False), 0.0, 0.0, a.get("lean", 0.0))
    if k == "kip": return S.kip_head_top(a["x"], a["feet"], s, a.get("crouch", 0.0))
    if k == "dottie": return S.dottie_head_top(a["x"], a["feet"], s)
    if k == "ollie": return S.ollie_head_top(a["x"], a["feet"], s)
    if k == "rory": return S.rory_head_top(a["x"], a["feet"], s)
    if k == "ziggy": return S.ziggy_head_top(a["x"], a["feet"], s)
    if k == "tula": return S.tula_head_top(a["x"], a["feet"], s)
    if k == "dex": return S.dex_head_top(a["x"], a["feet"], s)
    if k == "cammy": return S.cammy_head_top(a["x"], a["feet"], s)
    if k == "fizz": return S.fizz_head_top(a["x"], a["feet"], s)
    if k == "poppy": return S.poppy_head_top(a["x"], a["feet"], s)
    if k == "sunny": return S.sunny_head_top(a["x"], a["feet"], s)
    if k == "penny": return S.penny_head_top(a["x"], a["feet"], s)
    if k == "oscar": return S.oscar_head_top(a["x"], a["feet"], s)
    if k == "hazel": return S.hazel_head_top(a["x"], a["feet"], s)
    if k == "pom": return S.pom_head_top(a["x"], a["feet"], s)
    if k == "frog": return a["x"], a["feet"] - 260 * s
    if k == "star": return a["x"], a["feet"] - a["s"] * 1.1
    return a["x"], a["feet"] - 300

def draw_actor(img, a, t, M):
    if a.get("hide"): return img
    if (a.get("tint") or a.get("dots")) and not a.get("_inner"):
        # tint=(rgb, k): recolour the whole actor (flour = white ghost, dough = tan ...);
        # dots=(n, seed, size): sprinkles stuck all over the actor (clipped to its silhouette)
        L = Image.new("RGBA", img.size, (0, 0, 0, 0)); b = dict(a); b["_inner"] = True
        L = draw_actor(L, b, t, M); bb = L.getbbox()
        if bb is None: return img
        C = L.crop(bb); arr = np.array(C).astype(np.float32)
        if a.get("tint"):
            col, k = a["tint"]; arr[..., :3] = arr[..., :3] * (1 - k) + np.array(col, np.float32) * k
        C2 = Image.fromarray(arr.astype(np.uint8), "RGBA")
        if a.get("dots"):
            n, seed, sz = a["dots"]; rnd = random.Random(seed); DL = Image.new("RGBA", C2.size, (0, 0, 0, 0)); dd = ImageDraw.Draw(DL)
            cols = [(240, 60, 60), (60, 140, 240), (255, 210, 40), (70, 200, 90), (190, 100, 230), (255, 140, 200)]
            for _ in range(n):
                x, y = rnd.uniform(0, C2.width), rnd.uniform(0, C2.height); ang = rnd.uniform(0, math.pi)
                dx, dy = math.cos(ang) * sz, math.sin(ang) * sz
                dd.line([(x - dx, y - dy), (x + dx, y + dy)], fill=cols[rnd.randrange(6)] + (255,), width=max(3, int(sz * 0.7)))
            m = np.minimum(np.array(DL)[..., 3], (arr[..., 3] > 200).astype(np.uint8) * 255)
            DL.putalpha(Image.fromarray(m)); C2.alpha_composite(DL)
        base = img.convert("RGBA"); base.alpha_composite(C2, (bb[0], bb[1]))
        return base.convert(img.mode) if img.mode != "RGBA" else base
    k = a["kind"]
    if k in ("papa", "kid"):
        kw = {p: a[p] for p in POSE if p in a}
        if "mouth" not in kw: kw["mouth"] = B.mouth_at(M.get(k), t)
        if kw.get("laugh") and kw["mouth"] > 0.2: kw["laugh"] = False
        rot = a.get("rot", 0.0)
        if abs(rot) > 0.5:
            L = B.char_layer(k, a["s"], mirror=a.get("mirror", False), **kw).rotate(rot, expand=True, resample=Image.BICUBIC)
            cy = a.get("cy", a["feet"] - B.LH * a["s"] / 2)
            img.paste(L, (int(a["x"] - L.width / 2), int(cy - L.height / 2)), L)
        else:
            B.put(img, k, a["s"], a["x"], a["feet"], mirror=a.get("mirror", False), tilt=a.get("tilt", 0.0), **kw)
    elif k == "frog":
        K.frog(img, a["x"], a["feet"], a["s"], a.get("rot", 0.0))
    elif k == "star":
        B.star_char(ImageDraw.Draw(img), a["x"], a["feet"], a["s"], a.get("rot", 0.0))
    elif k == "maple":
        kw = {p: a[p] for p in MPOSE if p in a}
        if "mouth" not in kw: kw["mouth"] = B.mouth_at(M.get("maple"), t)
        if kw.get("laugh") and kw["mouth"] > 0.2: kw["laugh"] = False
        rot = a.get("rot", 0.0)
        if abs(rot) > 0.5:
            L = S.maple_layer(a["s"], t, **kw)
            if a.get("mirror"): L = L.transpose(Image.FLIP_LEFT_RIGHT)
            L = L.rotate(rot, expand=True, resample=Image.BICUBIC); cy = a.get("cy", a["feet"] - S.MAPLE_LH * a["s"] / 2)
            img.paste(L, (int(a["x"] - L.width / 2), int(cy - L.height / 2)), L)
        else:
            S.maple(img, a["x"], a["feet"], a["s"], t, mirror=a.get("mirror", False), tilt=a.get("tilt", 0.0), speed=a.get("speed", 0.0), **kw)
    elif k == "pip":
        kw = {p: a[p] for p in PPOSE if p in a}
        if "mouth" not in kw: kw["mouth"] = B.mouth_at(M.get("pip"), t)
        if kw.get("laugh") and kw["mouth"] > 0.2: kw["laugh"] = False
        rot = a.get("rot", 0.0)
        if abs(rot) > 0.5:
            L = S.pip_layer(a["s"], t, **kw)
            if a.get("mirror"): L = L.transpose(Image.FLIP_LEFT_RIGHT)
            L = L.rotate(rot, expand=True, resample=Image.BICUBIC); cy = a.get("cy", a["feet"] - S.PIP_LH * a["s"] / 2)
            img.paste(L, (int(a["x"] - L.width / 2), int(cy - L.height / 2)), L)
        else:
            S.pip(img, a["x"], a["feet"], a["s"], t, mirror=a.get("mirror", False), tilt=a.get("tilt", 0.0), slide=a.get("slide", 0.0), **kw)
    elif k == "lulu":
        kw = {p: a[p] for p in LPOSE if p in a}
        if "mouth" not in kw: kw["mouth"] = B.mouth_at(M.get("lulu"), t)
        if kw.get("laugh") and kw["mouth"] > 0.2: kw["laugh"] = False
        rot = a.get("rot", 0.0)
        if abs(rot) > 0.5:
            L = S.lulu_layer(a["s"], t, **kw)
            if a.get("mirror"): L = L.transpose(Image.FLIP_LEFT_RIGHT)
            L = L.rotate(rot, expand=True, resample=Image.BICUBIC); cy = a.get("cy", a["feet"] - S.LULU_LH * a["s"] / 2)
            img.paste(L, (int(a["x"] - L.width / 2), int(cy - L.height / 2)), L)
        else:
            S.lulu(img, a["x"], a["feet"], a["s"], t, mirror=a.get("mirror", False), tilt=a.get("tilt", 0.0), spin=a.get("spin", 0.0), **kw)
    elif k == "clover":
        kw = {p: a[p] for p in CPOSE if p in a}
        if "mouth" not in kw: kw["mouth"] = B.mouth_at(M.get("clover"), t)
        if kw.get("laugh") and kw["mouth"] > 0.2: kw["laugh"] = False
        rot = a.get("rot", 0.0)
        if abs(rot) > 0.5:
            L = S.clover_layer(a["s"], t, **kw)
            if a.get("mirror"): L = L.transpose(Image.FLIP_LEFT_RIGHT)
            L = L.rotate(rot, expand=True, resample=Image.BICUBIC); cy = a.get("cy", a["feet"] - S.CLV_LH * a["s"] / 2)
            img.paste(L, (int(a["x"] - L.width / 2), int(cy - L.height / 2)), L)
        else:
            S.clover(img, a["x"], a["feet"], a["s"], t, mirror=a.get("mirror", False), tilt=a.get("tilt", 0.0), hop=a.get("hop", 0.0), **kw)
    elif k == "ellie":
        kw = {p: a[p] for p in EPOSE if p in a}
        if "mouth" not in kw: kw["mouth"] = B.mouth_at(M.get("ellie"), t)
        if kw.get("laugh") and kw["mouth"] > 0.2: kw["laugh"] = False
        rot = a.get("rot", 0.0)
        if abs(rot) > 0.5:
            L = S.ellie_layer(a["s"], t, **kw)
            if a.get("mirror"): L = L.transpose(Image.FLIP_LEFT_RIGHT)
            L = L.rotate(rot, expand=True, resample=Image.BICUBIC); cy = a.get("cy", a["feet"] - S.ELL_LH * a["s"] / 2)
            img.paste(L, (int(a["x"] - L.width / 2), int(cy - L.height / 2)), L)
        else:
            S.ellie(img, a["x"], a["feet"], a["s"], t, mirror=a.get("mirror", False), tilt=a.get("tilt", 0.0), hop=a.get("hop", 0.0), **kw)
    elif k == "gus":
        kw = {p: a[p] for p in GPOSE if p in a}
        if "mouth" not in kw: kw["mouth"] = B.mouth_at(M.get("gus"), t)
        if kw.get("laugh") and kw["mouth"] > 0.2: kw["laugh"] = False
        rot = a.get("rot", 0.0)
        if abs(rot) > 0.5:
            L = S.gus_layer(a["s"], t, **kw)
            if a.get("mirror"): L = L.transpose(Image.FLIP_LEFT_RIGHT)
            L = L.rotate(rot, expand=True, resample=Image.BICUBIC); cy = a.get("cy", a["feet"] - S.GUS_LH * a["s"] / 2)
            img.paste(L, (int(a["x"] - L.width / 2), int(cy - L.height / 2)), L)
        else:
            S.gus(img, a["x"], a["feet"], a["s"], t, mirror=a.get("mirror", False), tilt=a.get("tilt", 0.0), hop=a.get("hop", 0.0), **kw)
    elif k == "kip":
        kw = {p: a[p] for p in KPOSE if p in a}
        if "mouth" not in kw: kw["mouth"] = B.mouth_at(M.get("kip"), t)
        if kw.get("laugh") and kw["mouth"] > 0.2: kw["laugh"] = False
        rot = a.get("rot", 0.0)
        if abs(rot) > 0.5:
            L = S.kip_layer(a["s"], t, **kw)
            if a.get("mirror"): L = L.transpose(Image.FLIP_LEFT_RIGHT)
            L = L.rotate(rot, expand=True, resample=Image.BICUBIC); cy = a.get("cy", a["feet"] - S.KIP_LH * a["s"] / 2)
            img.paste(L, (int(a["x"] - L.width / 2), int(cy - L.height / 2)), L)
        else:
            S.kip(img, a["x"], a["feet"], a["s"], t, mirror=a.get("mirror", False), tilt=a.get("tilt", 0.0), hop=a.get("hop", 0.0), **kw)
    elif k == "dottie":
        kw = {p: a[p] for p in DPOSE if p in a}
        if "mouth" not in kw: kw["mouth"] = B.mouth_at(M.get("dottie"), t)
        if kw.get("laugh") and kw["mouth"] > 0.2: kw["laugh"] = False
        rot = a.get("rot", 0.0)
        if abs(rot) > 0.5:
            L = S.dottie_layer(a["s"], t, **kw)
            if a.get("mirror"): L = L.transpose(Image.FLIP_LEFT_RIGHT)
            L = L.rotate(rot, expand=True, resample=Image.BICUBIC); cy = a.get("cy", a["feet"] - S.DOT_LH * a["s"] / 2)
            img.paste(L, (int(a["x"] - L.width / 2), int(cy - L.height / 2)), L)
        else:
            S.dottie(img, a["x"], a["feet"], a["s"], t, mirror=a.get("mirror", False), tilt=a.get("tilt", 0.0), hop=a.get("hop", 0.0), **kw)
    elif k == "ollie":
        kw = {p: a[p] for p in OPOSE if p in a}
        if "mouth" not in kw: kw["mouth"] = B.mouth_at(M.get("ollie"), t)
        if kw.get("laugh") and kw["mouth"] > 0.2: kw["laugh"] = False
        rot = a.get("rot", 0.0)
        if abs(rot) > 0.5:
            L = S.ollie_layer(a["s"], t, **kw)
            if a.get("mirror"): L = L.transpose(Image.FLIP_LEFT_RIGHT)
            L = L.rotate(rot, expand=True, resample=Image.BICUBIC); cy = a.get("cy", a["feet"] - S.OWL_LH * a["s"] / 2)
            img.paste(L, (int(a["x"] - L.width / 2), int(cy - L.height / 2)), L)
        else:
            S.ollie(img, a["x"], a["feet"], a["s"], t, mirror=a.get("mirror", False), tilt=a.get("tilt", 0.0), hop=a.get("hop", 0.0), **kw)
    elif k == "rory":
        kw = {p: a[p] for p in RPOSE if p in a}
        if "mouth" not in kw: kw["mouth"] = B.mouth_at(M.get("rory"), t)
        if kw.get("laugh") and kw["mouth"] > 0.2: kw["laugh"] = False
        rot = a.get("rot", 0.0)
        if abs(rot) > 0.5:
            L = S.rory_layer(a["s"], t, **kw)
            if a.get("mirror"): L = L.transpose(Image.FLIP_LEFT_RIGHT)
            L = L.rotate(rot, expand=True, resample=Image.BICUBIC); cy = a.get("cy", a["feet"] - S.RAC_LH * a["s"] / 2)
            img.paste(L, (int(a["x"] - L.width / 2), int(cy - L.height / 2)), L)
        else:
            S.rory(img, a["x"], a["feet"], a["s"], t, mirror=a.get("mirror", False), tilt=a.get("tilt", 0.0), hop=a.get("hop", 0.0), **kw)
    elif k == "ziggy":
        kw = {p: a[p] for p in ZPOSE if p in a}
        if "mouth" not in kw: kw["mouth"] = B.mouth_at(M.get("ziggy"), t)
        if kw.get("laugh") and kw["mouth"] > 0.2: kw["laugh"] = False
        rot = a.get("rot", 0.0)
        if abs(rot) > 0.5:
            L = S.ziggy_layer(a["s"], t, **kw)
            if a.get("mirror"): L = L.transpose(Image.FLIP_LEFT_RIGHT)
            L = L.rotate(rot, expand=True, resample=Image.BICUBIC); cy = a.get("cy", a["feet"] - S.ZEB_LH * a["s"] / 2)
            img.paste(L, (int(a["x"] - L.width / 2), int(cy - L.height / 2)), L)
        else:
            S.ziggy(img, a["x"], a["feet"], a["s"], t, mirror=a.get("mirror", False), tilt=a.get("tilt", 0.0), hop=a.get("hop", 0.0), **kw)
    elif k == "tula":
        kw = {p: a[p] for p in TPOSE if p in a}
        if "mouth" not in kw: kw["mouth"] = B.mouth_at(M.get("tula"), t)
        if kw.get("laugh") and kw["mouth"] > 0.2: kw["laugh"] = False
        rot = a.get("rot", 0.0)
        if abs(rot) > 0.5:
            L = S.tula_layer(a["s"], t, **kw)
            if a.get("mirror"): L = L.transpose(Image.FLIP_LEFT_RIGHT)
            L = L.rotate(rot, expand=True, resample=Image.BICUBIC); cy = a.get("cy", a["feet"] - S.OCT_LH * a["s"] / 2)
            img.paste(L, (int(a["x"] - L.width / 2), int(cy - L.height / 2)), L)
        else:
            S.tula(img, a["x"], a["feet"], a["s"], t, mirror=a.get("mirror", False), tilt=a.get("tilt", 0.0), hop=a.get("hop", 0.0), **kw)
    elif k == "dex":
        kw = {p: a[p] for p in XPOSE if p in a}
        if "mouth" not in kw: kw["mouth"] = B.mouth_at(M.get("dex"), t)
        if kw.get("laugh") and kw["mouth"] > 0.2: kw["laugh"] = False
        rot = a.get("rot", 0.0)
        if abs(rot) > 0.5:
            L = S.dex_layer(a["s"], t, **kw)
            if a.get("mirror"): L = L.transpose(Image.FLIP_LEFT_RIGHT)
            L = L.rotate(rot, expand=True, resample=Image.BICUBIC); cy = a.get("cy", a["feet"] - S.DINO_LH * a["s"] / 2)
            img.paste(L, (int(a["x"] - L.width / 2), int(cy - L.height / 2)), L)
        else:
            S.dex(img, a["x"], a["feet"], a["s"], t, mirror=a.get("mirror", False), tilt=a.get("tilt", 0.0), hop=a.get("hop", 0.0), **kw)
    elif k == "fizz":
        kw = {p: a[p] for p in FZPOSE if p in a}
        if "mouth" not in kw: kw["mouth"] = B.mouth_at(M.get("fizz"), t)
        if kw.get("laugh") and kw["mouth"] > 0.2: kw["laugh"] = False
        rot = a.get("rot", 0.0)
        if abs(rot) > 0.5:
            L = S.fizz_layer(a["s"], t, **kw)
            if a.get("mirror"): L = L.transpose(Image.FLIP_LEFT_RIGHT)
            L = L.rotate(rot, expand=True, resample=Image.BICUBIC); cy = a.get("cy", a["feet"] - S.FZ_LH * a["s"] / 2)
            img.paste(L, (int(a["x"] - L.width / 2), int(cy - L.height / 2)), L)
        else:
            S.fizz(img, a["x"], a["feet"], a["s"], t, mirror=a.get("mirror", False), tilt=a.get("tilt", 0.0), hop=a.get("hop", 0.0), **kw)
    elif k == "poppy":
        kw = {p: a[p] for p in PLPOSE if p in a}
        if "mouth" not in kw: kw["mouth"] = B.mouth_at(M.get("poppy"), t)
        if kw.get("laugh") and kw["mouth"] > 0.2: kw["laugh"] = False
        rot = a.get("rot", 0.0)
        if abs(rot) > 0.5:
            L = S.poppy_layer(a["s"], t, **kw)
            if a.get("mirror"): L = L.transpose(Image.FLIP_LEFT_RIGHT)
            L = L.rotate(rot, expand=True, resample=Image.BICUBIC); cy = a.get("cy", a["feet"] - S.PL_LH * a["s"] / 2)
            img.paste(L, (int(a["x"] - L.width / 2), int(cy - L.height / 2)), L)
        else:
            S.poppy(img, a["x"], a["feet"], a["s"], t, mirror=a.get("mirror", False), tilt=a.get("tilt", 0.0), hop=a.get("hop", 0.0), **kw)
    elif k == "sunny":
        kw = {p: a[p] for p in SUPOSE if p in a}
        if "mouth" not in kw: kw["mouth"] = B.mouth_at(M.get("sunny"), t)
        if kw.get("laugh") and kw["mouth"] > 0.2: kw["laugh"] = False
        rot = a.get("rot", 0.0)
        if abs(rot) > 0.5:
            L = S.sunny_layer(a["s"], t, **kw)
            if a.get("mirror"): L = L.transpose(Image.FLIP_LEFT_RIGHT)
            L = L.rotate(rot, expand=True, resample=Image.BICUBIC); cy = a.get("cy", a["feet"] - S.SU_LH * a["s"] / 2)
            img.paste(L, (int(a["x"] - L.width / 2), int(cy - L.height / 2)), L)
        else:
            S.sunny(img, a["x"], a["feet"], a["s"], t, mirror=a.get("mirror", False), tilt=a.get("tilt", 0.0), hop=a.get("hop", 0.0), **kw)
    elif k == "penny":
        kw = {p: a[p] for p in PNPOSE if p in a}
        if "mouth" not in kw: kw["mouth"] = B.mouth_at(M.get("penny"), t)
        if kw.get("laugh") and kw["mouth"] > 0.2: kw["laugh"] = False
        rot = a.get("rot", 0.0)
        if abs(rot) > 0.5:
            L = S.penny_layer(a["s"], t, **kw)
            if a.get("mirror"): L = L.transpose(Image.FLIP_LEFT_RIGHT)
            L = L.rotate(rot, expand=True, resample=Image.BICUBIC); cy = a.get("cy", a["feet"] - S.PN_LH * a["s"] / 2)
            img.paste(L, (int(a["x"] - L.width / 2), int(cy - L.height / 2)), L)
        else:
            S.penny(img, a["x"], a["feet"], a["s"], t, mirror=a.get("mirror", False), tilt=a.get("tilt", 0.0), hop=a.get("hop", 0.0), **kw)
    elif k == "oscar":
        kw = {p: a[p] for p in OSPOSE if p in a}
        if "mouth" not in kw: kw["mouth"] = B.mouth_at(M.get("oscar"), t)
        if kw.get("laugh") and kw["mouth"] > 0.2: kw["laugh"] = False
        rot = a.get("rot", 0.0)
        if abs(rot) > 0.5:
            L = S.oscar_layer(a["s"], t, **kw)
            if a.get("mirror"): L = L.transpose(Image.FLIP_LEFT_RIGHT)
            L = L.rotate(rot, expand=True, resample=Image.BICUBIC); cy = a.get("cy", a["feet"] - S.OS_LH * a["s"] / 2)
            img.paste(L, (int(a["x"] - L.width / 2), int(cy - L.height / 2)), L)
        else:
            S.oscar(img, a["x"], a["feet"], a["s"], t, mirror=a.get("mirror", False), tilt=a.get("tilt", 0.0), hop=a.get("hop", 0.0), **kw)
    elif k == "pom":
        kw = {p: a[p] for p in PMPOSE if p in a}
        if "mouth" not in kw: kw["mouth"] = B.mouth_at(M.get("pom"), t)
        if kw.get("laugh") and kw["mouth"] > 0.2: kw["laugh"] = False
        rot = a.get("rot", 0.0)
        if abs(rot) > 0.5:
            L = S.pom_layer(a["s"], t, **kw)
            if a.get("mirror"): L = L.transpose(Image.FLIP_LEFT_RIGHT)
            dflt = a["feet"] - (S.PM_BALL_R * a["s"] if kw.get("roll", 0) > 0.5 else S.PM_LH * a["s"] / 2)
            if kw.get("roll", 0) > 0.5:      # rotate about the ball centre: crop the layer to a square around it
                c = int(S.PM_BALL_C * a["s"]); hw = int(L.width / 2); L = L.crop((0, max(0, c - hw), L.width, c + hw))
            L = L.rotate(rot, expand=True, resample=Image.BICUBIC); cy = a.get("cy", dflt)
            img.paste(L, (int(a["x"] - L.width / 2), int(cy - L.height / 2)), L)
        else:
            S.pom(img, a["x"], a["feet"], a["s"], t, mirror=a.get("mirror", False), tilt=a.get("tilt", 0.0), hop=a.get("hop", 0.0), **kw)
    elif k == "hazel":
        kw = {p: a[p] for p in HZPOSE if p in a}
        if "mouth" not in kw: kw["mouth"] = B.mouth_at(M.get("hazel"), t)
        if kw.get("laugh") and kw["mouth"] > 0.2: kw["laugh"] = False
        rot = a.get("rot", 0.0)
        if abs(rot) > 0.5:
            L = S.hazel_layer(a["s"], t, **kw)
            if a.get("mirror"): L = L.transpose(Image.FLIP_LEFT_RIGHT)
            L = L.rotate(rot, expand=True, resample=Image.BICUBIC); cy = a.get("cy", a["feet"] - S.HZ_LH * a["s"] / 2)
            img.paste(L, (int(a["x"] - L.width / 2), int(cy - L.height / 2)), L)
        else:
            S.hazel(img, a["x"], a["feet"], a["s"], t, mirror=a.get("mirror", False), tilt=a.get("tilt", 0.0), hop=a.get("hop", 0.0), **kw)
    elif k == "cammy":
        kw = {p: a[p] for p in CAMPOSE if p in a}
        if "mouth" not in kw: kw["mouth"] = B.mouth_at(M.get("cammy"), t)
        if kw.get("laugh") and kw["mouth"] > 0.2: kw["laugh"] = False
        rot = a.get("rot", 0.0)
        if abs(rot) > 0.5:
            L = S.cammy_layer(a["s"], t, **kw)
            if a.get("mirror"): L = L.transpose(Image.FLIP_LEFT_RIGHT)
            L = L.rotate(rot, expand=True, resample=Image.BICUBIC); cy = a.get("cy", a["feet"] - S.CAM_LH * a["s"] / 2)
            img.paste(L, (int(a["x"] - L.width / 2), int(cy - L.height / 2)), L)
        else:
            S.cammy(img, a["x"], a["feet"], a["s"], t, mirror=a.get("mirror", False), tilt=a.get("tilt", 0.0), hop=a.get("hop", 0.0), **kw)
    elif k == "custom":
        a["draw"](img, ImageDraw.Draw(img))
    return img

def shadow(d, a, gy, col):
    if a.get("hide") or a.get("noshadow"): return
    k = a["kind"]; w = {"papa": 300, "kid": 260, "maple": 250, "pip": 250, "lulu": 200, "clover": 230, "ellie": 300, "gus": 230, "kip": 250, "dottie": 210, "ollie": 260, "rory": 270, "ziggy": 260, "tula": 320, "dex": 290, "cammy": 300, "fizz": 220, "poppy": 300, "sunny": 290, "penny": 290, "oscar": 290, "hazel": 290, "pom": 320, "frog": 200, "star": 0, "custom": 0}[k] * a["s"] / (0.74 if k == "papa" else 0.62 if k == "kid" else 0.5)
    if w <= 0: return
    h = max(0.0, gy - a["feet"]); f = clamp(1 - h / 500, 0.3, 1); w *= f
    d.ellipse([a["x"] - w / 2, gy - 18 * f, a["x"] + w / 2, gy + 18 * f], fill=col)

def cam_apply(img, sc):
    """camera zoom + shake. returns (img, map(x,y)->screen)."""
    W, H = img.size; z, cx, cy = sc.cam if sc.cam else (1.0, W / 2, H / 2)
    jx = jy = 0.0
    if sc.shake > 0:
        jx = sc.shake * math.sin(sc.t * 83); jy = sc.shake * math.cos(sc.t * 71); z = max(z, 1.0 + sc.shake / 300 + 0.03)
    if z <= 1.001: return img, (lambda x, y: (x, y))
    nw, nh = W / z, H / z; x0 = clamp(cx + jx - nw / 2, 0, W - nw); y0 = clamp(cy + jy - nh / 2, 0, H - nh)
    out = img.crop((int(x0), int(y0), int(x0 + nw), int(y0 + nh))).resize((W, H), Image.BILINEAR)
    return out, (lambda x, y: ((x - x0) * z, (y - y0) * z))

# ---------------- balloons, captions, cards ----------------
BCOL = {"kid": (45, 110, 230), "papa": (40, 140, 80), "maple": (150, 72, 205), "pip": (225, 50, 60), "lulu": (225, 70, 140), "clover": (110, 85, 210), "ellie": (60, 140, 215), "gus": (215, 135, 15), "kip": (20, 150, 145), "dottie": (215, 35, 50), "ollie": (150, 95, 55), "rory": (230, 110, 20), "ziggy": (95, 165, 20), "tula": (20, 140, 155), "dex": (25, 160, 110), "cammy": (150, 60, 190), "fizz": (75, 150, 20), "poppy": (200, 30, 120), "sunny": (225, 130, 0), "penny": (220, 40, 80), "oscar": (10, 140, 150), "hazel": (200, 85, 25), "pom": (60, 60, 85), "frog": (40, 150, 60), "star": (225, 150, 20), "all": (232, 52, 52)}
def wrap(txt, n=20):
    words = txt.split(); lines = []; cur = ""
    for w in words:
        if len(cur) + len(w) + 1 > n and cur: lines.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    if cur: lines.append(cur)
    return lines

def say(d, W, H, hx, hy, txt, tt, who="kid", t_left=9.0, size=50):
    """speech balloon whose tail points at (hx, hy) (top of the speaker's head, screen coords)."""
    s = pop(tt, 0.25) * (1 - clamp((0.15 - t_left) / 0.15)) if t_left < 0.15 else pop(tt, 0.25)
    if s <= 0.15: return
    lines = wrap(txt, 22); f = B.font(size * s)
    lw = max(d.textlength(l, font=f) for l in lines); lh = size * 1.12 * s
    bw, bh = lw + 56 * s, lh * len(lines) + 34 * s
    bx = clamp(hx, bw / 2 + 16, W - bw / 2 - 16); by = hy - 60 * s - bh / 2
    if by - bh / 2 < 12: by = bh / 2 + 12
    tail_tip = (clamp(hx, 30, W - 30), clamp(hy - 10, by + bh / 2 + 10, H - 10))
    col = BCOL.get(who, OUTL)
    base_x = clamp(tail_tip[0], bx - bw / 2 + 40 * s, bx + bw / 2 - 40 * s)
    tail = [(base_x - 22 * s, by + bh / 2 - 4), (base_x + 22 * s, by + bh / 2 - 4), tail_tip]
    d.polygon(tail, fill=(255, 255, 255), outline=OUTL); d.line(tail[1:] + tail[:1], fill=OUTL, width=5)
    d.rounded_rectangle([bx - bw / 2, by - bh / 2, bx + bw / 2, by + bh / 2], radius=int(30 * s), fill=(255, 255, 255), outline=OUTL, width=6)
    d.rectangle([base_x - 19 * s, by + bh / 2 - 9, base_x + 19 * s, by + bh / 2 - 1], fill=(255, 255, 255))
    if bh > 24: d.rounded_rectangle([bx - bw / 2 + 5, by - bh / 2 + 5, bx - bw / 2 + 22, by + bh / 2 - 5], radius=8, fill=col)
    for i, l in enumerate(lines):
        d.text((bx + 6 * s, by - bh / 2 + 17 * s + lh * (i + 0.5)), l, font=f, fill=OUTL, anchor="mm")

def caption(d, W, txt, tt, y=80, col=(255, 225, 90), tc=OUTL, size=64, t_left=9.0):
    s = pop(tt, 0.3) * (clamp(t_left / 0.25) if t_left < 0.25 else 1)
    if s <= 0.05: return
    f = B.font(size * s); w = d.textlength(txt, font=f)
    d.rounded_rectangle([W / 2 - w / 2 - 40 * s, y - 50 * s, W / 2 + w / 2 + 40 * s, y + 50 * s], radius=int(40 * s), fill=col, outline=OUTL, width=6)
    d.text((W / 2, y), txt, font=f, fill=tc, anchor="mm")

def try_badge(d, n, tt, x=150, y=150, ok=None):
    s = pop(tt, 0.35)
    if s <= 0.05: return
    r = 92 * s; col = (60, 185, 80) if ok else (232, 52, 52) if ok is False else (255, 140, 40)
    d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=OUTL, width=7)
    if r > 16: d.ellipse([x - r + 10, y - r + 10, x + r - 10, y + r - 10], outline=(255, 255, 255), width=4)
    d.text((x, y - 28 * s), "TRY", font=B.font(44 * s), fill=(255, 255, 255), anchor="mm", stroke_width=3, stroke_fill=OUTL)
    d.text((x, y + 26 * s), f"#{n}", font=B.font(78 * s), fill=(255, 255, 255), anchor="mm", stroke_width=4, stroke_fill=OUTL)

def name_card(d, x, y, name, sub, tt, col=(246, 132, 38)):
    s = pop(tt, 0.4)
    if s <= 0.05: return
    f1 = B.font(120 * s); f2 = B.font(52 * s)
    w = max(d.textlength(name, font=f1), d.textlength(sub, font=f2)) + 90 * s
    d.rounded_rectangle([x - w / 2, y - 110 * s, x + w / 2, y + 100 * s], radius=int(50 * s), fill=(255, 255, 255), outline=OUTL, width=8)
    d.rounded_rectangle([x - w / 2 + 12, y - 98 * s, x + w / 2 - 12, y + 88 * s], radius=int(42 * s), outline=col, width=8)
    B.big_text(d, (x, y - 30 * s), name, 120 * s, col)
    d.text((x, y + 58 * s), sub, font=f2, fill=OUTL, anchor="mm")

def quiz_cards(img, d, W, y, items, tt, pick=None, draw_icon=None, cw=380, ch=330):
    """items: [(letter, label)], draw_icon(d, idx, cx, cy, s). pick: index to highlight (answer)."""
    n = len(items); gap = 60; x0 = W / 2 - (n * cw + (n - 1) * gap) / 2
    for i, (letter, label) in enumerate(items):
        s = pop(tt - 0.25 * i, 0.35)
        if s <= 0.05: continue
        cx = x0 + i * (cw + gap) + cw / 2; win = pick is not None and i == pick; lose = pick is not None and i != pick
        w2, h2 = cw * s / 2 * (1.08 if win else 1), ch * s / 2 * (1.08 if win else 1)
        fill = (255, 250, 220) if win else (235, 235, 240) if lose else (255, 255, 255)
        d.rounded_rectangle([cx - w2, y - h2, cx + w2, y + h2], radius=int(36 * s), fill=fill, outline=(60, 185, 80) if win else OUTL, width=12 if win else 7)
        if draw_icon: draw_icon(d, i, cx, y - 20 * s, s)
        d.ellipse([cx - w2 - 10, y - h2 - 10, cx - w2 + 80 * s, y - h2 + 80 * s], fill=(232, 52, 52) if not win else (60, 185, 80), outline=OUTL, width=6)
        d.text((cx - w2 + 35 * s, y - h2 + 35 * s), letter, font=B.font(60 * s), fill=(255, 255, 255), anchor="mm", stroke_width=3, stroke_fill=OUTL)
        d.text((cx, y + h2 - 45 * s), label, font=B.font(50 * s), fill=OUTL, anchor="mm")

def dizzy(d, x, y, t, r=140, n=5, col=(255, 220, 60)):
    for j in range(n):
        a = t * 6 + j * 2 * math.pi / n; B.star(d, x + r * math.cos(a), y + r * 0.25 * math.sin(a), 18, col)

def dust(d, x, y, tt, n=6, s=1.0, col=(235, 225, 205)):
    if tt < 0 or tt > 0.8: return
    for i in range(n):
        a = math.pi * (i / (n - 1)); r = (30 + 60 * tt) * s; px = x + math.cos(a) * 120 * tt * s * 2 * (1 if i % 2 else -1) * 0.6
        py = y - math.sin(a) * 50 * tt * s; rr = r * (1 - tt / 0.8) + 6
        d.ellipse([px - rr, py - rr, px + rr, py + rr], fill=col)

def whoosh_lines(d, x, y, dirx, n=4, L=160, col=(255, 255, 255)):
    for k in range(n):
        yy = y - 60 + k * 40; x0 = x - dirx * (40 + 15 * k)
        d.line([(x0, yy), (x0 - dirx * L, yy)], fill=OUTL, width=12); d.line([(x0, yy), (x0 - dirx * L, yy)], fill=col, width=6)

def sweat(d, x, y, tt):
    if tt < 0: return
    yy = y + 40 * ((tt * 1.5) % 1); d.ellipse([x - 12, yy - 20, x + 12, yy + 14], fill=(120, 200, 255), outline=OUTL, width=3)

def rewind(img, k, t):
    """'Earlier that morning...' wipe: spinning rays + white veil (k 0..1)."""
    if k <= 0: return img
    W, H = img.size; R = B.rays(W, H, (255, 250, 230), (255, 225, 150), 18, W / 2 + 300 * math.sin(t * 9), H / 2).convert("RGB")
    return Image.blend(img, R, clamp(k) * 0.85)

def hook_ui(img, t, word, word_col, q="How did THIS happen?!", T_Q=1.9, T_RW=3.3, HOOK=5.0, rw_txt="Earlier that morning..."):
    """overlay for the long-video hook (after the close-up camera was applied)."""
    W, H = img.size
    img = S.hook_flash(img, t); d = ImageDraw.Draw(img); S.speed_lines(d, t, (0, 0, W, H), W / 2, H / 2)   # SUPER HOOK
    if t < T_RW: S.stamp(d, (W / 2, H - 120), word, 140, word_col, t + 0.08)
    if t < T_Q + 0.1: img = S.react(img, t - 0.3, 230, H + 10, "WHAT?!", 0.5, t_out=T_Q - 0.25, bub=1.0); d = ImageDraw.Draw(img)
    if T_Q <= t < T_RW + 0.2: B.big_text(d, (W / 2, 130), q, 110, (232, 52, 52), pop(t - T_Q, 0.3) * (1 + 0.03 * math.sin(t * 9)))
    if t >= T_RW - 0.15:
        img = rewind(img, min(clamp((t - T_RW + 0.15) / 0.35), clamp((HOOK - t) / 0.4)), t); d = ImageDraw.Draw(img)
        caption(d, W, rw_txt, t - T_RW, H / 2, (255, 255, 255), (232, 52, 52), 96, HOOK - t)
    return img

def hook_sfx(mix, T_RW=3.3):
    S.hook_sfx2(mix, 0.0)                                  # SUPER HOOK sound
    mix.add(T_RW - 0.1, S.whistle_slide(1600, 300, 0.7, 0.18)); mix.add(T_RW, S.whoosh(0.9, 0.4, up=False, seed=21))
    for k in range(6): mix.tone(T_RW + 0.15 + k * 0.1, K.NOTE[["C6", "A5", "F5", "D5", "C5", "A4"][k]], 0.15, 0.08, "glock")

def outro_ui(img, d, W, H, te, wave_txt="Bye-bye, friends!"):
    if te < 3.0: B.rainbow_text(d, W / 2, 170, wave_txt, 110, pop(te, 0.35))
    else: S.sub_outro(img, d, W, H, te - 3.0)
