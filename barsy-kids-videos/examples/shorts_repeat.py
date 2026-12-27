"""Vertical Shorts: Repeat after Barsy! (call-and-response speaking practice)."""
import math, random, subprocess, wave, sys, os
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw
import song as S
import shorts_papa as SP

W, H, FPS = 1080, 1920, 30
HERE = S.HERE
ITEMS = [  # speaker, text, clip, (a,b)
    ("kid", "Yes, Papa?", "kid", (0.00, 0.95)),
    ("kid", "No, Papa!", "kid", (1.20, 2.06)),
    ("papa", "Barsy, Barsy!", "papa", (0.00, 0.92)),
    ("papa", "Eating sugar?", "papa", (1.04, 1.86)),
    ("papa", "Open your mouth!", "papa", (3.38, 4.25)),
    ("kid", "Ha ha ha!", "kid", (3.47, 4.60)),
]
HOOK, ITEM, END = 2.0, 5.2, 3.2
SAY, TURN, WAIT = 0.0, 1.35, 2.25   # within item: phrase, "your turn", silence for kid
TOTAL = HOOK + ITEM * len(ITEMS) + END
COLS = {"kid": (250, 140, 30), "papa": (45, 110, 230)}

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(t): t = clamp(t); return t * t * (3 - 2 * t)

SR = 44100
def load(name):
    with wave.open(os.path.join(S.VOICE, name + ".wav")) as w:
        return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64) / 32768

def make_audio(path):
    n = int(TOTAL * SR) + SR; out = np.zeros(n)
    env = {"papa": np.zeros(int(TOTAL * FPS) + 10), "kid": np.zeros(int(TOTAL * FPS) + 10)}
    def tone(st, f, dur, amp, kind="toy"):
        i0 = int(st * SR); L = min(int(dur * SR), n - i0)
        if L <= 0: return
        tt = np.arange(L) / SR
        if kind == "toy": w = np.sin(2 * np.pi * f * tt) + 0.4 * np.sin(4 * np.pi * f * tt); e = np.minimum(1, tt / 0.005) * np.exp(-tt * 3.5)
        elif kind == "bass": w = np.sin(2 * np.pi * f * tt); e = np.minimum(1, tt / 0.01) * np.exp(-tt * 4)
        else: w = np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(2 * np.pi * f * 2.76 * tt); e = np.exp(-tt * 3)
        out[i0:i0 + L] += amp * w * e
    def place(sig, st, gain, spk=None):
        i0 = int(st * SR); sig = sig.copy(); fd = int(0.015 * SR)
        sig[:fd] *= np.linspace(0, 1, fd); sig[-fd:] *= np.linspace(1, 0, fd)
        out[i0:i0 + len(sig)] += sig * gain
        if spk:
            hop = SR // FPS
            for fi in range(len(sig) // hop):
                idx = int(st * FPS) + fi
                if idx < len(env[spk]): env[spk][idx] = max(env[spk][idx], np.sqrt(np.mean(sig[fi * hop:(fi + 1) * hop] ** 2)))
    # soft music bed: gentle chords on each beat, quieter during kid's turn
    BEAT = 0.5; roots = [130.81, 174.61, 196.0, 130.81]; ch = [[261.63, 329.63, 392.0], [349.23, 440.0, 523.25], [392.0, 493.88, 587.33], [261.63, 329.63, 392.0]]
    b = 0
    while b * BEAT < TOTAL:
        st = b * BEAT; bar = (b // 4) % 4
        quiet = 1.0
        if HOOK <= st < HOOK + ITEM * len(ITEMS):
            tl = (st - HOOK) % ITEM
            if tl >= WAIT: quiet = 0.35
        if b % 2 == 0: tone(st, roots[bar] / 2, 0.45, 0.25 * quiet, "bass")
        tone(st, ch[bar][b % 3], 0.4, 0.05 * quiet)
        b += 1
    clips = {k: load(k) for k in ("papa", "kid")}; yt = load("yourturn")
    # hook: "ding ding" + kid voice "Your turn!"? (keep for items) -> sparkle
    for k, f in enumerate([1046.5, 1318.5, 1568.0]): tone(0.05 + k * 0.08, f, 1.2, 0.1, "bell")
    for i, (spk, text, src, (a, b2)) in enumerate(ITEMS):
        t0 = HOOK + i * ITEM
        place(clips[src][int(a * SR):int(b2 * SR)], t0 + SAY + 0.1, 1.6 if spk == "papa" else 3.3, spk)
        place(yt, t0 + TURN, 3.0, "kid")
        for k in range(3):  # tick-tock countdown while kid repeats
            st = t0 + WAIT + 0.25 + k * 0.85
            i0 = int(st * SR); L = int(0.05 * SR); tt = np.arange(L) / SR
            out[i0:i0 + L] += 0.25 * np.sin(2 * np.pi * (1800 if k % 2 == 0 else 1400) * tt) * np.exp(-tt * 80)
        for k, f in enumerate([783.99, 1046.5]): tone(t0 + ITEM - 0.35 + k * 0.08, f, 0.8, 0.09, "bell")  # "correct" ding
    te = HOOK + ITEM * len(ITEMS)
    for k, f in enumerate([523.25, 659.25, 783.99, 1046.5]): tone(te + 0.1 + k * 0.1, f, 1.6, 0.11, "bell")
    i0 = int((te + 0.2) * SR); L = int(1.6 * SR); tt = np.arange(L) / SR  # applause-ish
    clap = np.random.randn(L) * (0.5 + 0.5 * (np.random.rand(L) > 0.97)); out[i0:i0 + L] += 0.12 * clap * np.exp(-tt * 1.5)
    out = out[:int(TOTAL * SR)]
    t = np.arange(len(out)) / SR; out *= np.clip((TOTAL - t) / 0.6, 0, 1)
    out = out / np.max(np.abs(out)) * 0.9
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
    def norm(e):
        e = np.convolve(e, [0.25, 0.5, 0.25], mode="same"); return np.clip(e / (np.percentile(e[e > 0], 90) + 1e-9), 0, 1)
    np.save(path + ".env.npy", np.stack([norm(env["papa"]), norm(env["kid"])]))

ENV = None
def env_at(t):
    i = int(t * FPS)
    if ENV is None or i >= ENV.shape[1]: return 0.0, 0.0
    return float(ENV[0, i]), float(ENV[1, i])

def mic(d, x, y, s=1.0):
    d.rounded_rectangle([x - 40 * s, y - 90 * s, x + 40 * s, y + 20 * s], radius=int(40 * s), fill=(232, 52, 52), outline=S.OUTL, width=6)
    for k in range(3): d.line([(x - 28 * s, y - 60 * s + k * 22 * s), (x + 28 * s, y - 60 * s + k * 22 * s)], fill=(255, 150, 150), width=5)
    d.arc([x - 62 * s, y - 40 * s, x + 62 * s, y + 60 * s], 0, 180, fill=S.OUTL, width=8)
    d.line([(x, y + 60 * s), (x, y + 110 * s)], fill=S.OUTL, width=8)
    d.line([(x - 40 * s, y + 110 * s), (x + 40 * s, y + 110 * s)], fill=S.OUTL, width=8)

def frame(t):
    ep, ek = env_at(t)
    bounce = abs(math.sin(math.pi * t / 0.5)) * 10
    if t < HOOK:
        img = SP.BG_TWO.copy()
        SP.put(img, "papa", 1.3, 800, 1790 - bounce * 0.6, arm=122 + 20 * math.sin(t * 10))
        SP.put(img, "kid", 1.12, 285, 1760 - bounce, mirror=True, arm=122 + 20 * math.sin(t * 10), mouth=0.5)
        d = ImageDraw.Draw(img)
        S.rainbow_text(d, W / 2, 250, "Repeat", 150, max(0.85, S.pop(t, 0.3)))
        S.rainbow_text(d, W / 2, 410, "after Barsy!", 120, max(0.85, S.pop(t - 0.1, 0.3)))
        S.big_text(d, (W / 2, 560), "Can you say it?", 70, (255, 255, 255), max(0.85, S.pop(t - 0.3, 0.3)))
        return img
    if t < HOOK + ITEM * len(ITEMS):
        i = int((t - HOOK) // ITEM); tl = t - HOOK - i * ITEM
        spk, text = ITEMS[i][0], ITEMS[i][1]; col = COLS[spk]
        if tl < TURN:  # character says the phrase
            if spk == "papa":
                img = SP.BG_PAPA.copy()
                kw = dict(mouth=ep, brows=1, arm=25)
                if "sugar" in text: kw.update(arm_l=-100)
                if "mouth" in text: kw.update(arm_l=-135 - 10 * math.sin(tl * 8))
                SP.put(img, "papa", 1.75, W / 2 + 40, 2020 - bounce * 0.6, **kw)
            else:
                img = SP.BG_KID.copy()
                kw = dict(mouth=ek, arm=25, laugh="Ha" in text and ek > 0.1)
                SP.put(img, "kid", 1.8, W / 2, 1990 - bounce, mirror=True, **kw)
            d = ImageDraw.Draw(img)
            S.big_text(d, (W / 2, 330), text, 120, col, S.pop(tl, 0.35))
            d.rounded_rectangle([W / 2 - 120, 470, W / 2 + 120, 530], radius=28, fill=col, outline=S.OUTL, width=4)
            d.text((W / 2, 500), "LISTEN", font=S.font(36), fill=(255, 255, 255), anchor="mm")
        else:  # Barsy: "Your turn!" then waits, cupping ear
            img = SP.BG_KID.copy()
            listening = tl >= WAIT
            SP.put(img, "kid", 1.8, W / 2, 1990 - bounce * 0.5, mirror=True, arm=150 if listening else 125 + 15 * math.sin(tl * 9),
                   mouth=ek, look=(0, 0) if listening else (0, -6))
            d = ImageDraw.Draw(img)
            S.big_text(d, (W / 2, 250), "YOUR TURN!", 130, (232, 52, 52), S.pop(tl - TURN, 0.35))
            S.big_text(d, (W / 2, 420), text, 104, col, 1.0 if listening else S.pop(tl - TURN - 0.3, 0.35))
            if listening:
                k = tl - WAIT
                mic(d, 830, 800 + 10 * math.sin(k * 6), 1.4)
                # countdown dots
                for j in range(3):
                    filled = k > 0.25 + j * 0.85
                    cx = W / 2 - 110 + j * 110
                    r = 34 * (1.15 if filled and k < 0.45 + j * 0.85 else 1.0)
                    d.ellipse([cx - r, 560 - r, cx + r, 560 + r], fill=(60, 185, 80) if filled else (255, 255, 255), outline=S.OUTL, width=6)
                if tl > ITEM - 0.4:
                    for j in range(8):
                        a = j * 0.785 + tl * 3
                        S.star(d, W / 2 + 330 * math.cos(a), 420 + 140 * math.sin(a), 30, S.RAINBOW[j % 6])
                    S.big_text(d, (W / 2, 680), "Great!", 90, (255, 220, 60), S.pop(tl - (ITEM - 0.4), 0.25))
        # progress pips
        d = ImageDraw.Draw(img)
        for j in range(len(ITEMS)):
            cx = W / 2 - 125 + j * 50
            d.ellipse([cx - 14, 120 - 14, cx + 14, 120 + 14], fill=(255, 220, 60) if j < i or (j == i and tl > ITEM - 0.4) else (255, 255, 255), outline=S.OUTL, width=4)
        return img
    te = t - HOOK - ITEM * len(ITEMS)
    img = SP.BG_TWO.copy()
    jump = abs(math.sin(te * 6)) * 40
    SP.put(img, "papa", 1.3, 800, 1790 - bounce * 0.6, laugh=True, arm=122 + 20 * math.sin(te * 10))
    SP.put(img, "kid", 1.12, 285, 1760 - jump, mirror=True, laugh=True, arm=122 + 20 * math.sin(te * 10))
    d = ImageDraw.Draw(img)
    S.rainbow_text(d, W / 2, 260, "GREAT JOB!", 140, S.pop(te, 0.4))
    for j in range(3): S.star(d, W / 2 - 160 + j * 160, 420, 60 * S.pop(te - 0.3 - j * 0.15, 0.4), (255, 215, 60))
    sp = S.pop(te - 1.0, 0.5)
    if sp > 0.05:
        f = S.font(78 * sp); txt = "SUBSCRIBE"
        bb = d.textbbox((W / 2, 600), txt, font=f, anchor="mm")
        d.rounded_rectangle([bb[0] - 44, bb[1] - 28, bb[2] + 44, bb[3] + 28], radius=int(44 * sp), fill=(230, 30, 40), outline=(255, 255, 255), width=8)
        d.text((W / 2, 600), txt, font=f, fill=(255, 255, 255), anchor="mm")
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
    wav = os.path.join(HERE, "repeat_audio.wav"); make_audio(wav); ENV = np.load(wav + ".env.npy")
    if mode == "preview":
        ts = [float(x) for x in sys.argv[3].split(",")]
        ims = [frame(t).resize((270, 480)) for t in ts]
        c = Image.new("RGB", (270 * len(ims), 480), "white")
        for i, im in enumerate(ims): c.paste(im, (i * 270, 0))
        c.save(os.path.join(HERE, "repeat_prev.jpg")); sys.exit()
    nf = int(TOTAL * FPS); nproc = 4; step = (nf + nproc - 1) // nproc
    tmp = os.path.join(HERE, "chunks_r"); os.makedirs(tmp, exist_ok=True)
    jobs = [(k * step, min(nf, (k + 1) * step), os.path.join(tmp, f"c{k}.mp4"), wav + ".env.npy") for k in range(nproc)]
    with Pool(nproc) as pool: parts = pool.map(render_chunk, jobs)
    lst = os.path.join(tmp, "list.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    mp4 = os.path.join(OUT, "shorts_repeat_after_barsy.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", wav, "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4], check=True)
    print("done", mp4, TOTAL)
