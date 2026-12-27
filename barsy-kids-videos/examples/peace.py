"""Vertical Shorts: Chill Walk with Barsy (original 2D animation & music)."""
import math, random, subprocess, wave, sys, os
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import song as S
import kids_colors_en as KC

W, H, FPS = 1080, 1920, 30
HERE = S.HERE; OUTL = S.OUTL
T_HOOK, T_WALK, T_DANCE, T_END = 2.0, 6.0, 5.0, 2.2
TOTAL = T_HOOK + T_WALK + T_DANCE + T_END
BPM = 96; BEAT = 60 / BPM

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(t): t = clamp(t); return t * t * (3 - 2 * t)

# ---------- background: misty mountains + green hill ----------
def make_bg():
    y = np.linspace(0, 1, H)[:, None, None]
    img = Image.fromarray(((np.array([190, 215, 225]) * (1 - y) + np.array([235, 242, 240]) * y) * np.ones((1, W, 1))).astype(np.uint8))
    d = ImageDraw.Draw(img)
    rnd = random.Random(3)
    for layer, (base, col) in enumerate([(820, (150, 175, 175)), (900, (120, 155, 150)), (980, (95, 140, 120))]):
        ph = [rnd.uniform(0, 6.28) for _ in range(3)]
        amp = 230 - layer * 50
        pts = [(0, H)]
        for x in range(0, W + 10, 8):
            v = (0.55 * abs(math.sin(x / 260 + ph[0])) + 0.3 * abs(math.sin(x / 140 + ph[1])) + 0.15 * math.sin(x / 55 + ph[2]))
            pts.append((x, base - amp * v))
        pts.append((W, H)); d.polygon(pts, fill=col)
        fog = Image.new("RGBA", (W, H), (0, 0, 0, 0)); fd = ImageDraw.Draw(fog)
        fd.rectangle([0, base - 90, W, base + 60], fill=(245, 248, 248, 150))
        fog = fog.filter(ImageFilter.GaussianBlur(40)); img.paste(fog, (0, 0), fog)
        d = ImageDraw.Draw(img)
    # green hill
    d.ellipse([-700, 1000, 1800, 2600], fill=(100, 180, 70))
    d.ellipse([-500, 1080, 1600, 2700], fill=(110, 190, 75))
    for _ in range(420):
        x = rnd.randint(0, W); yy = rnd.randint(1060, H)
        if (x - 550) ** 2 / 1250 ** 2 + (yy - 1800) ** 2 / 800 ** 2 > 1: continue
        h = 12 + (yy - 1000) / 40
        d.line([(x, yy), (x - 4, yy - h)], fill=(80, 155, 60), width=3); d.line([(x, yy), (x + 5, yy - h * 0.8)], fill=(80, 155, 60), width=3)
    for _ in range(30):
        x = rnd.randint(0, W); yy = rnd.randint(1150, H)
        c = rnd.choice([(255, 255, 255), (255, 220, 70), (255, 150, 180)])
        r = 6 + (yy - 1100) / 90
        for a in range(5):
            ang = a * 1.2566
            d.ellipse([x + r * math.cos(ang) - r * 0.7, yy + r * math.sin(ang) - r * 0.7, x + r * math.cos(ang) + r * 0.7, yy + r * math.sin(ang) + r * 0.7], fill=c)
    return img
BG = make_bg()
FOG = Image.new("RGBA", (W * 2, 500), (0, 0, 0, 0))
_fd = ImageDraw.Draw(FOG)
for k in range(9): _fd.ellipse([k * 260, 120 + (k % 3) * 60, k * 260 + 420, 360 + (k % 3) * 60], fill=(250, 252, 252, 110))
FOG = FOG.filter(ImageFilter.GaussianBlur(35))

def put(img, kind, s, x, y, mirror=False, tilt=0.0, **kw):
    L, _ = S.character(kind, **kw)
    sz = (max(2, int(S.LW * s)), max(2, int(S.LH * s))); L = L.resize(sz, Image.LANCZOS)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    if abs(tilt) > 0.1: L = L.rotate(tilt, resample=Image.BICUBIC, center=(sz[0] / 2, sz[1] * 0.97))
    img.paste(L, (int(x - sz[0] / 2), int(y - sz[1])), L)

def star_char(d, x, y, r, rot=0.0, happy=True):
    pts = [(x + (r if i % 2 == 0 else r * 0.47) * math.cos(-math.pi / 2 + rot + i * math.pi / 5), y + (r if i % 2 == 0 else r * 0.47) * math.sin(-math.pi / 2 + rot + i * math.pi / 5)) for i in range(10)]
    d.polygon(pts, fill=(255, 215, 60)); d.line(pts + pts[:1], fill=OUTL, width=max(2, int(r / 18)))
    e = r * 0.2
    for sx in (-1, 1): d.ellipse([x + sx * e - r * 0.08, y - r * 0.15, x + sx * e + r * 0.08, y + r * 0.03], fill=OUTL)
    d.arc([x - r * 0.2, y - r * 0.02, x + r * 0.2, y + r * 0.25], 20, 160, fill=OUTL, width=max(2, int(r / 20)))

def fog_layer(img, t, y, alpha_k=1.0):
    off = int(t * 25) % W
    f = FOG.crop((off, 0, off + W, 500)); img.paste(f, (0, y), f)

# ---------- poses ----------
def walk_pose(t, phase=0.0):
    step = math.sin(2 * math.pi * (t / (2 * BEAT)) + phase)
    return dict(arm=25 + 35 * step, arm_l=-25 + 35 * step, blink=True), abs(step) * 14, 5 * step

DANCE = ["up", "side", "clap", "up", "sway", "jump", "side", "clap"]
def dance_pose(t):
    b = int(t / BEAT); k = (t % BEAT) / BEAT; mv = DANCE[b % len(DANCE)]
    jump = 0.0; tilt = 0.0
    if mv == "up": kw = dict(arm=150 + 10 * math.sin(k * 6.28), arm_l=-150 - 10 * math.sin(k * 6.28), laugh=True)
    elif mv == "side": kw = dict(arm=95, arm_l=-95, mouth=0.6); tilt = 10 * math.sin(math.pi * k)
    elif mv == "clap": kw = dict(arm=-62 if k < 0.3 else 35, arm_l=62 if k < 0.3 else -35, left_front=True, laugh=True)
    elif mv == "sway": kw = dict(arm=120, arm_l=-60, mouth=0.5); tilt = -12 * math.sin(math.pi * k)
    else: kw = dict(arm=160, arm_l=-160, laugh=True); jump = 120 * math.sin(math.pi * k)
    return kw, jump, tilt, mv

def scene(t, g, kw_kid, kw_papa, jump, tilt, frog_j=0.0, star_rot=0.0):
    img = BG.copy()
    fog_layer(img, t, 820)
    d = ImageDraw.Draw(img)
    feet = 1250 + 640 * (g - 0.5) / 0.5
    star_char(d, 540 + 360 * g, feet - 900 * g - jump * g, 120 * g, star_rot)
    put(img, "papa", 1.05 * g, 600 + 20 * g, feet - 40 * g - jump * 0.6 * g, tilt=-tilt, **kw_papa)
    KC.obj(d, "frog", 540 + 380 * g, feet - 120 * g - frog_j * g, 1.1 * g, (60, 185, 80))
    put(img, "kid", 0.82 * g, 540 - 260 * g, feet + 30 * g - jump * g, mirror=True, tilt=tilt, **kw_kid)
    return img

def frame(t):
    if t < T_HOOK:
        img = BG.copy(); fog_layer(img, t, 820)
        z = 1 + 0.04 * t
        put(img, "kid", 1.75 * z, 540, 2050, mirror=True, arm=-62, arm_l=62, left_front=True, blink=True)
        d = ImageDraw.Draw(img)
        for j in range(8):
            a = j * 0.785 + t * 0.8; r = 470
            S.star(d, 540 + r * math.cos(a), 900 + r * 0.6 * math.sin(a), 14 + 6 * math.sin(t * 4 + j), (255, 240, 150))
        S.big_text(d, (W / 2, 330), "inner peace...", 110, (255, 255, 255), max(0.9, S.pop(t, 0.3)))
        S.big_text(d, (W / 2, 470), "Shhh...", 70, (200, 230, 255), max(0.85, S.pop(t - 0.6, 0.4)))
        return img
    tw = t - T_HOOK
    if tw < T_WALK:
        g = 0.5 + 0.5 * ease(tw / T_WALK) * 0.92
        kw, jump, tilt = walk_pose(t)
        kp, _, _ = walk_pose(t, math.pi)
        img = scene(t, g, kw, kp, jump, tilt, frog_j=abs(math.sin(t * 3.3)) * 50, star_rot=0.2 * math.sin(t * 2))
        d = ImageDraw.Draw(img)
        S.big_text(d, (W / 2, 300), "Chill walk", 120, (255, 255, 255), S.pop(tw, 0.5))
        S.big_text(d, (W / 2, 440), "with Barsy", 90, (255, 220, 60), S.pop(tw - 0.4, 0.5))
        return img
    td = tw - T_WALK
    g = 0.96
    if td < T_DANCE:
        kw, jump, tilt, mv = dance_pose(td)
        kp = dict(kw); kp.pop("blink", None)
        img = scene(t, g, kw, kp, jump, tilt, frog_j=abs(math.sin(td * 6.5)) * 120, star_rot=td * 4)
        d = ImageDraw.Draw(img)
        labels = {"up": "UP!", "side": "SIDE!", "clap": "CLAP!", "sway": "SWAY!", "jump": "JUMP!"}
        k = (td % BEAT) / BEAT
        S.big_text(d, (W / 2, 330), labels[mv], 140, S.RAINBOW[int(td / BEAT) % 6], S.pop(k * BEAT, 0.2))
        return img
    te = td - T_DANCE
    kw = dict(arm=150, arm_l=-150, laugh=True)
    img = scene(t, g, kw, dict(kw), 0, 0, star_rot=0)
    d = ImageDraw.Draw(img)
    for j in range(10):
        a = j * 0.628 + te * 1.2
        S.star(d, 540 + 430 * math.cos(a), 900 + 300 * math.sin(a), 24, S.RAINBOW[j % 6])
    S.rainbow_text(d, W / 2, 300, "Barsy & Friends", 110, S.pop(te, 0.4))
    sp = S.pop(te - 0.5, 0.4)
    if sp > 0.05:
        f = S.font(70 * sp); txt = "SUBSCRIBE"
        bb = d.textbbox((W / 2, 460), txt, font=f, anchor="mm")
        d.rounded_rectangle([bb[0] - 40, bb[1] - 26, bb[2] + 40, bb[3] + 26], radius=int(40 * sp), fill=(230, 30, 40), outline=(255, 255, 255), width=8)
        d.text((W / 2, 460), txt, font=f, fill=(255, 255, 255), anchor="mm")
    return img

# ---------- music ----------
SR = 44100
def make_audio(path):
    n = int(TOTAL * SR) + SR; out = np.zeros(n)
    def seg(st, dur):
        i0 = int(st * SR); L = max(0, min(int(dur * SR), n - i0)); return i0, L, np.arange(L) / SR
    def flute(st, f, dur, amp):
        i0, L, tt = seg(st, dur)
        if L <= 0: return
        vib = 1 + 0.006 * np.sin(2 * np.pi * 5.5 * tt) * np.minimum(1, tt / 0.3)
        ph = 2 * np.pi * np.cumsum(f * vib) / SR
        w = np.sin(ph) + 0.25 * np.sin(2 * ph) + 0.08 * np.sin(3 * ph)
        br = np.convolve(np.random.randn(L), np.ones(20) / 20, mode="same") * 0.15
        e = np.minimum(1, tt / 0.08) * np.minimum(1, (dur - tt) / 0.15)
        out[i0:i0 + L] += amp * (w + br) * e
    def pad(st, fs, dur, amp):
        i0, L, tt = seg(st, dur)
        if L <= 0: return
        w = sum(np.sin(2 * np.pi * f * dt * tt) for f in fs for dt in (0.997, 1.003)) / (2 * len(fs))
        out[i0:i0 + L] += amp * w * np.minimum(1, tt / 0.8) * np.minimum(1, (dur - tt) / 0.8)
    def drum(st, f0, amp, dec=9):
        i0, L, tt = seg(st, 0.5)
        out[i0:i0 + L] += amp * np.sin(2 * np.pi * np.cumsum(f0 * np.exp(-tt * 6) + 40) / SR) * np.exp(-tt * dec)
    def pluck(st, f, amp):
        i0, L, tt = seg(st, 0.6)
        out[i0:i0 + L] += amp * (np.sin(2 * np.pi * f * tt) + 0.4 * np.sin(4 * np.pi * f * tt)) * np.exp(-tt * 6)
    # gong at start
    i0, L, tt = seg(0.0, 3.0)
    g = sum(np.sin(2 * np.pi * f * tt) * a for f, a in [(98, 1), (147.3, 0.6), (211, 0.5), (289, 0.35), (403, 0.25)])
    out[i0:i0 + L] += 0.35 * g * np.minimum(1, tt / 0.01) * np.exp(-tt * 1.2)
    # pentatonic flute melody (original)
    P = {"D": 293.66, "E": 329.63, "G": 392.0, "A": 440.0, "B": 493.88, "D5": 587.33, "E5": 659.25}
    mel = [("E", 1), ("G", 1), ("A", 2), ("B", 1), ("A", 1), ("G", 2), ("E", 1), ("D", 1), ("E", 2), ("G", 1), ("A", 1), ("E", 2),
           ("A", 1), ("B", 1), ("D5", 2), ("E5", 1), ("D5", 1), ("B", 2), ("A", 1), ("G", 1), ("A", 2), ("E", 2)]
    t0 = T_HOOK - 0.3; bt = 0
    for note, dl in mel:
        st = t0 + bt * BEAT
        if st > TOTAL - 0.5: break
        flute(st, P[note] * 2, dl * BEAT * 0.95, 0.12 if st < T_HOOK + T_WALK else 0.09); bt += dl
    chords = [[164.81, 196.0, 246.94], [146.83, 185.0, 220.0], [130.81, 164.81, 196.0], [146.83, 196.0, 246.94]]
    b = 0
    while b * 4 * BEAT < TOTAL:
        pad(b * 4 * BEAT, chords[b % 4], 4 * BEAT + 0.6, 0.12); b += 1
    # soft taiko walk on beats; dance groove later
    b = 0
    while b * BEAT < TOTAL:
        st = b * BEAT
        if T_HOOK <= st < T_HOOK + T_WALK:
            drum(st, 70, 0.35 if b % 2 == 0 else 0.2)
        elif T_HOOK + T_WALK <= st < TOTAL - 1.5:
            drum(st, 110, 0.55)
            i0, L, tt = seg(st + BEAT / 2, 0.08); out[i0:i0 + L] += 0.12 * np.diff(np.random.randn(L + 1)) * np.exp(-tt * 50)
            if b % 2: i0, L, tt = seg(st, 0.12); out[i0:i0 + L] += 0.2 * np.random.randn(L) * np.exp(-tt * 30)
            pluck(st, [329.63, 392.0, 440.0, 493.88][b % 4], 0.12)
        b += 1
    for k, f in enumerate([783.99, 987.77, 1174.66, 1318.51]):
        pluck(TOTAL - T_END + 0.1 + k * 0.08, f, 0.1)
    out = out[:int(TOTAL * SR)]
    t = np.arange(len(out)) / SR; out *= np.clip((TOTAL - t) / 0.8, 0, 1)
    out = out / np.max(np.abs(out)) * 0.9
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())

def render_chunk(args):
    i0, i1, path = args
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)
    for i in range(i0, i1): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait(); return path

if __name__ == "__main__":
    OUT = sys.argv[1]; mode = sys.argv[2]
    if mode == "preview":
        ts = [float(x) for x in sys.argv[3].split(",")]
        ims = [frame(t).resize((270, 480)) for t in ts]
        c = Image.new("RGB", (270 * len(ims), 480), "white")
        for i, im in enumerate(ims): c.paste(im, (i * 270, 0))
        c.save(os.path.join(HERE, "peace_prev.jpg")); sys.exit()
    wav = os.path.join(HERE, "peace_audio.wav"); make_audio(wav)
    nf = int(TOTAL * FPS); nproc = 4; step = (nf + nproc - 1) // nproc
    tmp = os.path.join(HERE, "chunks_p"); os.makedirs(tmp, exist_ok=True)
    jobs = [(k * step, min(nf, (k + 1) * step), os.path.join(tmp, f"c{k}.mp4")) for k in range(nproc)]
    with Pool(nproc) as pool: parts = pool.map(render_chunk, jobs)
    lst = os.path.join(tmp, "list.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    mp4 = os.path.join(OUT, "shorts_chill_walk.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", wav, "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4], check=True)
    print("done", mp4, TOTAL)
