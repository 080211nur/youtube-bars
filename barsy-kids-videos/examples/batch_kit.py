"""Shared helpers for the daily batches: song timeline (tokens + notes + beats), sung "la" melody, groove backing,
karaoke, render with its OWN tmp dir + loudness normalize, simple shapes (sun, cloud, rain, grass, water)."""
import math, os, sys, random, subprocess
import numpy as np
from PIL import Image, ImageDraw
SKILL = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts")
sys.path.insert(0, SKILL)
import barsy_lib as B

OUTL = B.OUTL
clamp, ease, pop = B.clamp, B.ease, B.pop
SR = B.SR
NOTE = {}
for o in range(2, 7):
    for i, n in enumerate(["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]):
        NOTE[f"{n}{o}"] = 440.0 * 2 ** ((i - 9) / 12 + (o - 4))
CHORD = {"C": ("C3", "E3", "G3"), "F": ("F2", "A2", "C3"), "G": ("G2", "B2", "D3"), "Am": ("A2", "C3", "E3"),
         "Dm": ("D3", "F3", "A3"), "G7": ("G2", "B2", "F3"), "Em": ("E3", "G3", "B3"),
         "D": ("D3", "F#3", "A3"), "Bm": ("B2", "D3", "F#3"), "A": ("A2", "C#3", "E3")}

# ---------------- song timeline ----------------
def line(text, notes, durs, t0, beat, rest=0.0, **extra):
    """text: tokens split by spaces, '~' continues a word. notes/durs per token (durs in beats)."""
    tk = text.split(); assert len(tk) == len(notes) == len(durs), (text, len(tk), len(notes), len(durs))
    starts = list(t0 + np.cumsum([0] + list(durs[:-1])) * beat)
    L = dict(tokens=tk, notes=list(notes), durs=list(durs), starts=starts, t0=t0, beat=beat,
             t1=t0 + (sum(durs) + rest) * beat)
    L.update(extra); return L

def rhythm(n, pattern, last=2.0):
    """repeat a beat pattern over n tokens, last token held."""
    d = [pattern[i % len(pattern)] for i in range(n)]; d[-1] = last; return d

def line_at(lines, t):
    for L in lines:
        if L["t0"] - 0.15 <= t < L["t1"]: return L
    return None

def token_idx(L, t): return sum(1 for s in L["starts"] if s <= t) - 1

# ---------------- audio ----------------
def sing(mix, L, gain=1.0, pitch=1.0, inst="toy", voice=True, seed=0, mouth="kid"):
    """kid 'la-la' voice + an instrument doubling the melody."""
    for k, (n, s, d) in enumerate(zip(L["notes"], L["starts"], L["durs"])):
        f = NOTE[n] * pitch; dur = d * L["beat"]
        if voice: mix.add(s, B.la(f, max(0.18, dur * 0.92), seed + k) * 1.6, gain, mouth=mouth)
        if inst: mix.tone(s, f, max(0.2, dur * 0.95), 0.12 * gain, inst)

def groove(mix, a, b, beat, chords, style="bouncy", gain=1.0):
    """chords: list cycled, one per bar of 4 beats. style: bouncy | soft | waltz(3/4)."""
    per = 3 if style == "waltz" else 4
    nb = int(round((b - a) / beat))
    for i in range(nb):
        st = a + i * beat; ch = CHORD[chords[(i // per) % len(chords)]]
        if style == "bouncy":
            (mix.kick if i % 2 == 0 else mix.snare)(st, (0.42 if i % 2 == 0 else 0.16) * gain)
            mix.hat(st + beat / 2, 0.05 * gain)
            if i % 2 == 0: mix.tone(st, NOTE[ch[0]], beat * 0.9, 0.26 * gain, "bass")
            else:
                for n in ch[1:]: mix.tone(st, NOTE[n] * 2, beat * 0.5, 0.035 * gain, "pluck")
        elif style == "soft":
            if i % per == 0:
                for n in ch: mix.tone(st, NOTE[n] * 2, beat * per + 0.4, 0.035 * gain, "pad")
                mix.tone(st, NOTE[ch[0]], beat * per, 0.14 * gain, "bass")
            mix.tone(st, NOTE[ch[i % 3]] * 4, beat * 1.5, 0.03 * gain, "glock")
        else:  # waltz
            if i % 3 == 0: mix.tone(st, NOTE[ch[0]], beat * 1.5, 0.2 * gain, "bass")
            else:
                for n in ch[1:]: mix.tone(st, NOTE[n] * 2, beat * 0.6, 0.04 * gain, "pluck")
            if i % 3 == 0: mix.tone(st, NOTE[ch[0]] * 4, beat * 2.5, 0.025 * gain, "bell")

def reverb(mix, amt=1.0):
    out = mix.out; rev = np.zeros_like(out)
    for dl, g in [(0.031, 0.3), (0.047, 0.26), (0.071, 0.22), (0.11, 0.17), (0.16, 0.12), (0.23, 0.08)]:
        k = int(dl * SR); rev[k:] += out[:-k] * g * amt
    mix.out = out + rev

def word(vowels, f0, dur, amp=0.4, seed=0):
    return B.kid_voice(vowels, f0, dur, amp, seed)

# ---------------- visuals ----------------
def karaoke(d, L, t, W, y, dark=False, size=66):
    if L is None: return
    if dark:
        words = []
        for k, tk in enumerate(L["tokens"]):
            if tk.startswith("~") and words: words[-1][0] += tk[1:]; words[-1][1].append(k)
            else: words.append([tk, [k]])
        idx = token_idx(L, t); fs = size
        while True:
            f = B.font(fs); widths = [d.textlength(w[0] + " ", font=f) for w in words]
            if sum(widths) < W - 200 or fs < 36: break
            fs -= 2
        tw = sum(widths); x = W / 2 - tw / 2
        d.rounded_rectangle([x - 50, y - 56, x + tw + 30, y + 52], radius=54, fill=(30, 30, 72), outline=(255, 230, 120), width=5)
        for (wt, ks), ww in zip(words, widths):
            d.text((x, y), wt, font=f, fill=(255, 220, 60) if max(ks) <= idx else (255, 255, 255), stroke_width=4, stroke_fill=OUTL, anchor="lm")
            if idx in ks:
                ph = (t - L["starts"][idx]) / max(0.1, L["durs"][idx] * L["beat"])
                B.star(d, x + d.textlength(wt, font=f) / 2, y - 74 - 28 * math.sin(math.pi * clamp(ph)), 18, (255, 220, 60))
            x += ww
    else:
        B.karaoke_line(d, W, y, L["tokens"], L["starts"], t, size=size)

def sun(d, x, y, r, t, face=True, closed=False):
    for k in range(12):
        a = k * math.pi / 6 + t * 0.6
        d.line([(x + (r + 18) * math.cos(a), y + (r + 18) * math.sin(a)), (x + (r + 60) * math.cos(a), y + (r + 60) * math.sin(a))], fill=(255, 190, 40), width=14)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 215, 60), outline=OUTL, width=6)
    if face:
        for s in (-1, 1):
            if closed: d.arc([x + s * r * 0.35 - 16, y - r * 0.2 - 10, x + s * r * 0.35 + 16, y - r * 0.2 + 14], 200, 340, fill=OUTL, width=6)
            else: d.ellipse([x + s * r * 0.35 - 11, y - r * 0.2 - 14, x + s * r * 0.35 + 11, y - r * 0.2 + 14], fill=OUTL)
            d.ellipse([x + s * r * 0.55 - 18, y + r * 0.1 - 10, x + s * r * 0.55 + 18, y + r * 0.1 + 10], fill=(255, 160, 140))
        d.arc([x - r * 0.35, y - r * 0.1, x + r * 0.35, y + r * 0.45], 20, 160, fill=OUTL, width=7)

def cloud(d, x, y, s=1.0, col=(255, 255, 255), outline=True):
    parts = [(-90, 20, 70), (90, 20, 70), (-40, -20, 80), (40, -30, 90), (0, 30, 80)]
    if outline:
        for (dx, dy, r) in parts: d.ellipse([x + (dx - r - 6) * s, y + (dy - r - 6) * s, x + (dx + r + 6) * s, y + (dy + r + 6) * s], fill=OUTL)
    for (dx, dy, r) in parts: d.ellipse([x + (dx - r) * s, y + (dy - r) * s, x + (dx + r) * s, y + (dy + r) * s], fill=col)

def rain(d, x0, x1, y0, y1, t, n=60, seed=3, col=(90, 160, 255)):
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.uniform(x0, x1); sp = rnd.uniform(900, 1300); ph = rnd.uniform(0, 1)
        y = y0 + ((t * sp / (y1 - y0) + ph) % 1) * (y1 - y0)
        d.line([(x, y), (x - 6, y + 34)], fill=col, width=7)

def grass(d, W, y, t=0.0, col=(95, 175, 75), seed=5, n=140):
    rnd = random.Random(seed)
    for _ in range(n):
        x = rnd.uniform(0, W); h = rnd.uniform(16, 34); sw = 4 * math.sin(t * 2 + x * 0.01)
        d.line([(x, y + 6), (x - 6 + sw, y - h)], fill=col, width=5)

def flowers(d, W, y0, y1, seed=7, n=24):
    rnd = random.Random(seed)
    for _ in range(n):
        x, y = rnd.uniform(0, W), rnd.uniform(y0, y1); c = rnd.choice([(255, 255, 255), (255, 220, 60), (255, 140, 180)])
        for a in range(5):
            ang = a * 1.2566; d.ellipse([x + 11 * math.cos(ang) - 8, y + 11 * math.sin(ang) - 8, x + 11 * math.cos(ang) + 8, y + 11 * math.sin(ang) + 8], fill=c)
        d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=(250, 170, 40))

def confetti(d, x, y, tt, n=30, seed=1, spread=1.0):
    if tt < 0 or tt > 2.5: return
    rnd = random.Random(seed)
    for i in range(n):
        a = rnd.uniform(-math.pi, 0); v = rnd.uniform(500, 1200) * spread
        px = x + math.cos(a) * v * tt; py = y + math.sin(a) * v * tt + 900 * tt * tt
        r = 11; d.rectangle([px - r, py - r * 0.6, px + r, py + r * 0.6], fill=B.RAINBOW[i % 6])

def frog(img, x, base, s=0.6, rot=0.0):
    L = B.frog_img(s, rot); img.paste(L, (int(x - L.width / 2), int(base - L.height + 30 * s)), L); return L

def badge(d, x, y, txt, col=(232, 52, 52), r=70, z=1.0):
    if z <= 0.02: return
    d.ellipse([x - r * z, y - r * z, x + r * z, y + r * z], fill=col, outline=OUTL, width=6)
    d.text((x, y), txt, font=B.font(r * 1.1 * z), fill=(255, 255, 255), stroke_width=3, stroke_fill=OUTL, anchor="mm")

# ---------------- render ----------------
def render(frame, total, wav, out_mp4, size, lufs=-16):
    """own tmp dir per output (two renders never collide) + loudness normalization."""
    tag = os.path.splitext(os.path.basename(out_mp4))[0]
    tmp_dir = os.path.join(os.path.dirname(os.path.abspath(out_mp4)), f".chunks_{tag}")
    raw = out_mp4.replace(".mp4", "_raw.mp4")
    B.render_video(frame, total, wav, raw, size=size, tmp_dir=tmp_dir)
    # two-pass loudnorm (one pass landed 1.5-3.5 LU too quiet on the 2026-12-10 batch)
    import json, re
    r = subprocess.run(["ffmpeg", "-nostdin", "-i", raw, "-af", f"loudnorm=I={lufs}:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True)
    m = json.loads(re.search(r"\{[^{}]*\}", r.stderr[r.stderr.rfind("[Parsed_loudnorm"):]).group(0))
    af = (f"loudnorm=I={lufs}:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
          f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", raw, "-c:v", "copy", "-af", af, "-ar", "48000",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out_mp4], check=True)
    os.remove(raw)
    import shutil; shutil.rmtree(tmp_dir, ignore_errors=True)   # chunks + list.txt
    return out_mp4

def grid(frame, ts, path, tw, cols):
    ims = [frame(t) for t in ts]; w0, h0 = ims[0].size; th = int(tw * h0 / w0); rows = (len(ims) + cols - 1) // cols
    c = Image.new("RGB", (tw * cols, th * rows), "white"); d = ImageDraw.Draw(c)
    for i, (im, t) in enumerate(zip(ims, ts)):
        x, y = (i % cols) * tw, (i // cols) * th; c.paste(im.resize((tw, th)), (x, y)); d.text((x + 8, y + 6), f"{t:.1f}", fill=(255, 0, 0), font=B.font(28))
    c.save(path); return path

def main(mod, name, size, lufs=-16):
    """python3 script.py OUT_DIR preview t1,t2,... | full"""
    out, mode = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    wav = os.path.join(out, f"{name}_audio.wav")
    mod.build_audio(wav); mod.MOUTH.update(B.load_mouth(wav))
    if mode == "preview":
        ts = [float(x) for x in sys.argv[3].split(",")]
        print(grid(mod.frame, ts, os.path.join(out, f"{name}_prev.jpg"), 640 if size[0] > size[1] else 360, 3 if size[0] > size[1] else 5))
        if hasattr(mod, "thumbnail"): mod.thumbnail(os.path.join(out, f"thumbnail_{name}.jpg"))
    else:
        print(render(mod.frame, mod.TOTAL, wav, os.path.join(out, f"{name}.mp4"), size, lufs))
        if hasattr(mod, "thumbnail"): mod.thumbnail(os.path.join(out, f"thumbnail_{name}.jpg"))
        os.remove(wav)
        try: os.remove(wav + ".mouth.npz")
        except OSError: pass
