"""Vertical Shorts: Barsy Barsy Yes Papa (sugar story)."""
import math, random, subprocess, wave, sys, os
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw
import song as S

W, H, FPS = 1080, 1920, 30
HERE = S.HERE
BEAT = S.BEAT; BAR = S.BAR
HOOK, VERSE, LAUGH, END = 2 * BAR, 8 * BAR, 2 * BAR, 2 * BAR
T_V = HOOK; T_L = HOOK + VERSE; T_E = T_L + LAUGH; TOTAL = T_E + END

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(t): t = clamp(t); return t * t * (3 - 2 * t)

# ---------- backgrounds (vertical crops of the room) ----------
room = S.ROOM.copy(); S.sugar_jar(ImageDraw.Draw(room), 1750, 540, True)
def vcrop(cx):
    cw = 1080 * W / H
    x0 = clamp(cx - cw / 2, 0, 1920 - cw)
    return room.crop((int(x0), 0, int(x0 + cw), 1080)).resize((W, H), Image.LANCZOS)
BG_TWO = vcrop(1000); BG_PAPA = vcrop(1560); BG_KID = vcrop(420)

# ---------- audio ----------
SR = 44100
def make_audio(path):
    n = int(TOTAL * SR) + SR; out = np.zeros(n)
    envs = {"papa": np.zeros(int(TOTAL * FPS) + 10), "kid": np.zeros(int(TOTAL * FPS) + 10)}
    def tone(st, f, dur, amp, kind):
        i0 = int(st * SR); L = min(int(dur * SR), n - i0)
        if L <= 0: return
        tt = np.arange(L) / SR
        if kind == "toy":
            w = np.sin(2 * np.pi * f * tt) + 0.45 * np.sin(4 * np.pi * f * tt); e = np.minimum(1, tt / 0.005) * np.exp(-tt * 3)
        elif kind == "pluck":
            w = np.sign(np.sin(2 * np.pi * f * tt)) * 0.3 + np.sin(2 * np.pi * f * tt); e = np.minimum(1, tt / 0.004) * np.exp(-tt * 9)
        elif kind == "bass":
            w = np.sin(2 * np.pi * f * tt) + 0.25 * np.sin(4 * np.pi * f * tt); e = np.minimum(1, tt / 0.01) * np.exp(-tt * 3.5)
        else:
            w = np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(2 * np.pi * f * 2.76 * tt); e = np.exp(-tt * 2.5)
        out[i0:i0 + L] += amp * w * e
    chords = ["C", "C"] + S.VERSE_CH[:8] + ["G", "C"] + ["F", "C"]
    for b, ch in enumerate(chords):
        bt = b * BAR
        tone(bt, S.CHORDS[ch][0] / 2, BEAT * 1.2, 0.42, "bass")
        for k in (1, 2):
            for f in S.CHORDS[ch]: tone(bt + k * BEAT, f * 2, BEAT * 0.5, 0.06, "pluck")
        i0 = int(bt * SR); L = int(0.25 * SR); tt = np.arange(L) / SR
        out[i0:i0 + L] += 0.5 * np.sin(2 * np.pi * np.cumsum(110 * np.exp(-tt * 20) + 45) / SR) * np.exp(-tt * 12)
        for e8 in range(6):
            i1 = int((bt + e8 * BEAT / 2) * SR); L2 = int(0.05 * SR)
            out[i1:i1 + L2] += (0.06 if e8 % 2 else 0.035) * np.diff(np.random.randn(L2 + 1)) * np.exp(-np.arange(L2) / SR * 70)
    # hook: crunch crunch
    for k in range(6):
        st = 0.5 + k * 0.33; i0 = int(st * SR); L = int(0.09 * SR); tt = np.arange(L) / SR
        nz = np.random.randn(L); nz = nz - np.convolve(nz, np.ones(8) / 8, mode="same")
        out[i0:i0 + L] += 0.35 * nz * np.exp(-tt * 40)
    for b, phrase in enumerate(S.MELODY[:8]):
        for note, sb, db in phrase:
            tone(T_V + b * BAR + sb * BEAT, S.NOTE[note], db * BEAT * 1.3, 0.05, "toy")
    clips = {}
    for k in ("papa", "kid"):
        with wave.open(os.path.join(S.VOICE, k + ".wav")) as w:
            clips[k] = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64) / 32768
    for li, (spk, _, src, (a, b)) in enumerate(S.LINES):
        st = T_V + li * BAR + 0.05
        seg = clips[src][int(a * SR):int(b * SR)].copy()
        fd = int(0.02 * SR); seg[:fd] *= np.linspace(0, 1, fd); seg[-fd:] *= np.linspace(1, 0, fd)
        i0 = int(st * SR); out[i0:i0 + len(seg)] += seg * (1.6 if spk == "papa" else 3.3)
        hop = SR // FPS
        for fi in range(len(seg) // hop):
            idx = int(st * FPS) + fi
            envs[spk][idx] = max(envs[spk][idx], np.sqrt(np.mean(seg[fi * hop:(fi + 1) * hop] ** 2)))
    for li in (3, 5):
        st = T_V + li * BAR + 1.0; i0 = int(st * SR); L = int(0.35 * SR); tt = np.arange(L) / SR
        out[i0:i0 + L] += 0.18 * np.sin(2 * np.pi * (220 + 60 * np.sin(tt * 40)) * tt) * np.exp(-tt * 8)
    st = T_L + 0.15; i0 = int(st * SR); L = int(0.15 * SR); tt = np.arange(L) / SR
    out[i0:i0 + L] += 0.5 * np.sin(2 * np.pi * (500 + 2500 * tt) * tt) * np.exp(-tt * 25)
    for k, f in enumerate([1568, 2093, 2637]): tone(st + 0.05 + k * 0.07, f, 1.0, 0.08, "bell")
    for k, f in enumerate([523.25, 659.25, 783.99, 1046.5]): tone(T_E + 0.2 + k * 0.1, f, 2.0, 0.1, "bell")
    out = out[:int(TOTAL * SR)]
    t = np.arange(len(out)) / SR
    out *= np.clip((TOTAL - t) / 0.6, 0, 1)
    out = out / np.max(np.abs(out)) * 0.9
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
    def norm(e):
        e = np.convolve(e, [0.25, 0.5, 0.25], mode="same"); return np.clip(e / (np.percentile(e[e > 0], 90) + 1e-9), 0, 1)
    np.save(path + ".env.npy", np.stack([norm(envs["papa"]), norm(envs["kid"])]))

ENV = None
def env_at(t):
    i = int(t * FPS)
    if ENV is None or i >= ENV.shape[1]: return 0.0, 0.0
    return float(ENV[0, i]), float(ENV[1, i])

# ---------- drawing ----------
def put(img, kind, s, x, y, mirror=False, tilt=0.0, **kw):
    L, hand = S.character(kind, **kw)
    sz = (int(S.LW * s), int(S.LH * s)); L = L.resize(sz, Image.LANCZOS)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    if abs(tilt) > 0.1: L = L.rotate(tilt, resample=Image.BICUBIC, center=(sz[0] / 2, sz[1] * 0.97))
    img.paste(L, (int(x - sz[0] / 2), int(y - sz[1])), L)

def caption(d, text, col, s):
    S.big_text(d, (W / 2, 420), text, 104, col, s)

def frame(t):
    ep, ek = env_at(t)
    bounce = abs(math.sin(math.pi * t / BEAT)) * 10
    d = None
    if t < T_V:  # hook: kid close-up eating sugar
        img = BG_KID.copy()
        chomp = 0.55 if (int(t * 6) % 2 == 0) else 0.0
        put(img, "kid", 1.8, W / 2, 1990 - bounce, mirror=True, arm=150, hold_sugar=t < 2.4, puff=True, mouth=chomp, look=(-10, 0))
        d = ImageDraw.Draw(img)
        S.big_text(d, (W / 2, 300), "Shh...", 110, (255, 255, 255), S.pop(t, 0.5))
        S.big_text(d, (W / 2, 440), "Barsy found", 96, (255, 255, 255), S.pop(t - 0.4, 0.5))
        S.big_text(d, (W / 2, 570), "the SUGAR!", 120, (255, 220, 60), S.pop(t - 0.8, 0.5))
    elif t < T_L:
        tv = t - T_V; li = int(tv // BAR); tb = tv - li * BAR
        spk, text = S.LINES[li][0], S.LINES[li][1]
        if spk == "papa":
            img = BG_PAPA.copy()
            kw = dict(arm=25, mouth=ep, blink=((t + 1.3) % 3.7) < 0.12, brows=1)
            if li in (2, 4): kw.update(arm_l=-100)
            if li == 4: kw.update(eyes="half")
            if li == 6: kw.update(arm_l=-135 - 10 * math.sin(tb * 8))
            put(img, "papa", 1.75, W / 2 + 40, 2020 - bounce * 0.6, **kw)
            col = (45, 110, 230)
        else:
            img = BG_KID.copy()
            kw = dict(arm=None, hide_sugar=True, mouth=ek, blink=(t % 3.1) < 0.12)
            tilt = 0.0
            if li == 1: kw.update(look=(0, -12))
            if li == 3: kw.update(puff=tb > 0.9); tilt = 9 * math.sin(tb * 14) if tb > 0.9 else 0
            if li == 5: kw.update(look=(-16, 0), puff=tb > 0.9); tilt = 9 * math.sin(tb * 14) if tb > 0.9 else 0
            if li == 7: kw.update(laugh=True, sugar_mouth=True, arm=None)
            put(img, "kid", 1.8, W / 2, 1990 - bounce, mirror=True, tilt=tilt, **kw)
            col = (250, 140, 30)
        # punch-in on cut
        k = 1 - ease(tb / 0.22)
        if k > 0.01:
            z = 1 + 0.07 * k; nw, nh = W / z, H / z
            img = img.crop((int((W - nw) / 2), int((H - nh) / 2), int((W + nw) / 2), int((H + nh) / 2))).resize((W, H), Image.BILINEAR)
        d = ImageDraw.Draw(img)
        caption(d, text, col, S.pop(tb, 0.35))
    else:
        img = BG_TWO.copy()
        te = t - T_L
        laughing = t < T_E
        kid_jump = abs(math.sin(te * 6)) * 40 if laughing else 0
        put(img, "papa", 1.3, 800, 1790 - bounce * 0.6, laugh=laughing and te > 0.4,
            arm=(122 + 20 * math.sin(te * 10)) if not laughing else 25, mouth=0.0)
        put(img, "kid", 1.12, 285, 1760 - bounce - kid_jump, mirror=True, laugh=laughing,
            arm=(135 + 15 * math.sin(te * 9)) if laughing else (122 + 20 * math.sin(te * 10)), hold_sugar=laughing)
        d = ImageDraw.Draw(img)
        if laughing:
            hx, hy = 285, 1760 - (S.LH - 390) * 1.12 - kid_jump
            rnd = random.Random(3)
            for j in range(18):
                ang = rnd.uniform(-2.8, -0.3); sp = rnd.uniform(500, 1000); k = te - 0.15 - j * 0.03
                if 0 < k < 2.2:
                    x = hx + math.cos(ang) * sp * k; y = hy + 120 + math.sin(ang) * sp * k + 900 * k * k
                    if y < H: S.sugar_cube(d, x, y, 60, k * 6 + j)
            for j in range(10):
                k = te - 0.5
                if k > 0:
                    a = j * 0.628 + k * 0.8
                    x2 = 540 + 420 * math.cos(a); y2 = 820 + 260 * math.sin(a) - k * 40
                    (S.heart(d, x2, y2, 34, (255, 90, 130)) if j % 2 else S.star(d, x2, y2, 34, S.RAINBOW[j % 6]))
            S.big_text(d, (W / 2, 420), "Ha ha ha!", 130, (250, 140, 30), S.pop(te, 0.4))
        else:
            te2 = t - T_E
            S.rainbow_text(d, W / 2, 330, "Sing along", 110, S.pop(te2, 0.5))
            S.rainbow_text(d, W / 2, 460, "with Barsy!", 110, S.pop(te2 - 0.25, 0.5))
            sp = S.pop(te2 - 0.6, 0.5)
            if sp > 0.05:
                f = S.font(78 * sp); txt = "SUBSCRIBE"
                bb = d.textbbox((W / 2, 640), txt, font=f, anchor="mm")
                d.rounded_rectangle([bb[0] - 44, bb[1] - 28, bb[2] + 44, bb[3] + 28], radius=int(44 * sp), fill=(230, 30, 40), outline=(255, 255, 255), width=8)
                d.text((W / 2, 640), txt, font=f, fill=(255, 255, 255), anchor="mm")
    return img

def render_chunk(args):
    i0, i1, path, envp = args
    global ENV; ENV = np.load(envp)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)
    for i in range(i0, i1): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait(); return path

if __name__ == "__main__":
    OUT = sys.argv[1]; mode = sys.argv[2]
    wav = os.path.join(HERE, "shorts_audio.wav"); make_audio(wav); ENV = np.load(wav + ".env.npy")
    if mode == "preview":
        ts = [float(x) for x in sys.argv[3].split(",")]
        ims = [frame(t).resize((270, 480)) for t in ts]
        c = Image.new("RGB", (270 * len(ims), 480), "white")
        for i, im in enumerate(ims): c.paste(im, (i * 270, 0))
        c.save(os.path.join(HERE, "shorts_prev.jpg")); sys.exit()
    nf = int(TOTAL * FPS); nproc = 4; step = (nf + nproc - 1) // nproc
    tmp = os.path.join(HERE, "chunks_s"); os.makedirs(tmp, exist_ok=True)
    jobs = [(k * step, min(nf, (k + 1) * step), os.path.join(tmp, f"c{k}.mp4"), wav + ".env.npy") for k in range(nproc)]
    with Pool(nproc) as pool: parts = pool.map(render_chunk, jobs)
    lst = os.path.join(tmp, "list.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    mp4 = os.path.join(OUT, "shorts_barsy_sugar.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", wav, "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4], check=True)
    print("done", mp4, TOTAL)
