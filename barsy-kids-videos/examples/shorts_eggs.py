"""Vertical Shorts: Surprise Eggs with Barsy."""
import math, random, subprocess, wave, sys, os
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw
import song as S
import kids_colors_en as KC

W, H, FPS = 1080, 1920, 30
HERE = S.HERE; OUTL = S.OUTL
HOOK, EGG, END = 2.4, 5.0, 3.0
EGGS = [  # color, pattern color, reveal kind, label, subline
    ((90, 200, 100), (200, 245, 190), "frog", "FROG!", "Ribbit ribbit!"),
    ((70, 140, 240), (190, 220, 255), "fish", "FISH!", "Blub blub!"),
    ((250, 200, 40), (255, 240, 170), "star", "STAR!", "Twinkle twinkle!"),
    ((240, 180, 40), (255, 120, 160), "sugar", "SUGAR!", "Yummy yummy!"),
]
TOTAL = HOOK + EGG * len(EGGS) + END
BG_COLS = [((255, 214, 90), (255, 230, 140)), ((140, 225, 150), (170, 238, 178)), ((130, 195, 250), (160, 210, 252)),
           ((255, 225, 110), (255, 238, 160)), ((255, 170, 200), (255, 195, 218)), ((200, 170, 250), (215, 192, 252))]

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(t): t = clamp(t); return t * t * (3 - 2 * t)

def rays(c0, c1, n=22, cx=W / 2, cy=950):
    img = Image.new("RGB", (W, H), c0); d = ImageDraw.Draw(img)
    for i in range(n):
        a0 = i * 2 * math.pi / n; a1 = a0 + math.pi / n
        d.polygon([(cx, cy), (cx + 2500 * math.cos(a0), cy + 2500 * math.sin(a0)), (cx + 2500 * math.cos(a1), cy + 2500 * math.sin(a1))], fill=c1)
    # little table / podium
    d.ellipse([140, 1290, 940, 1450], fill=(255, 255, 255), outline=OUTL, width=6)
    d.rectangle([140, 1370, 940, 1500], fill=(255, 255, 255))
    d.line([(140, 1370), (140, 1500)], fill=OUTL, width=6); d.line([(940, 1370), (940, 1500)], fill=OUTL, width=6)
    d.ellipse([140, 1420, 940, 1580], fill=(255, 255, 255), outline=OUTL, width=6)
    d.rectangle([146, 1370, 934, 1495], fill=(255, 255, 255))
    d.ellipse([140, 1290, 940, 1450], fill=(255, 90, 120), outline=OUTL, width=6)
    return img
BGS = [rays(*c) for c in BG_COLS]

# ---------- egg ----------
ERX, ERY = 220, 290
def egg_layer(col, pat, scale=1.0):
    w, h = int(ERX * 2 * scale + 40), int(ERY * 2 * scale + 40)
    L = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx, cy = w / 2, h / 2
    pts = []
    for i in range(120):
        th = i / 120 * 2 * math.pi
        pts.append((cx + ERX * scale * math.sin(th) * (1 - 0.16 * math.cos(th)), cy - ERY * scale * math.cos(th)))
    mask = Image.new("L", (w, h), 0); ImageDraw.Draw(mask).polygon(pts, fill=255)
    body = Image.new("RGBA", (w, h), col + (255,)); bd = ImageDraw.Draw(body)
    # pattern: zigzag band + dots
    for k in range(-6, 7):
        x = cx + k * 70 * scale
        bd.ellipse([x - 18 * scale, cy - 160 * scale, x + 18 * scale, cy - 124 * scale], fill=pat)
        bd.ellipse([x + 17 * scale, cy + 150 * scale, x + 53 * scale, cy + 186 * scale], fill=pat)
    zz = [(cx - 300 * scale + j * 50 * scale, cy + (25 if j % 2 else -25) * scale) for j in range(14)]
    bd.line(zz, fill=pat, width=int(26 * scale), joint="curve")
    L.paste(body, (0, 0), mask)
    d = ImageDraw.Draw(L)
    d.line(pts + pts[:1], fill=OUTL, width=int(8 * scale), joint="curve")
    d.ellipse([cx - 120 * scale, cy - 220 * scale, cx - 50 * scale, cy - 110 * scale], fill=(255, 255, 255, 150))
    return L, (cx, cy)

def crack_mask(w, h, cx, cy, scale=1.0):
    zz = [(0, cy - 10)] + [(cx - 260 * scale + j * 40 * scale, cy - 10 + (22 if j % 2 else -22) * scale) for j in range(14)] + [(w, cy - 10)]
    top = Image.new("L", (w, h), 0); ImageDraw.Draw(top).polygon([(0, 0), (w, 0)] + zz[::-1], fill=255)
    return top, zz

def draw_egg(img, col, pat, x, y, tl, rot=0.0):
    """tl: time within egg phase. returns opened fraction"""
    L, (cx, cy) = egg_layer(col, pat)
    w, h = L.size
    top_m, zz = crack_mask(w, h, cx, cy)
    if tl < 1.9:  # shaking + cracks
        d = ImageDraw.Draw(L)
        if tl > 1.0:
            n = int(clamp((tl - 1.0) / 0.8) * len(zz))
            if n > 1: d.line(zz[1:n], fill=OUTL, width=7)
        L = L.rotate(rot, resample=Image.BICUBIC, center=(cx, h))
        img.paste(L, (int(x - cx), int(y - cy)), L)
        return 0.0
    # open: top half flies
    k = clamp((tl - 1.9) / 0.9)
    top = Image.new("RGBA", (w, h), (0, 0, 0, 0)); top.paste(L, (0, 0), top_m)
    bot_m = Image.eval(top_m, lambda v: 255 - v)
    bot = Image.new("RGBA", (w, h), (0, 0, 0, 0)); bot.paste(L, (0, 0), bot_m)
    bd = ImageDraw.Draw(bot)
    bd.line(zz[1:-1], fill=OUTL, width=7)
    img.paste(bot, (int(x - cx), int(y - cy)), bot)
    tr = top.rotate(-50 * k, resample=Image.BICUBIC, center=(cx, cy))
    tx = x - cx + 380 * k; ty = y - cy - 500 * k + 900 * k * k
    if ty < H: img.paste(tr, (int(tx), int(ty)), tr)
    return k

def reveal(d, kind, x, y, s):
    if s <= 0.02: return
    if kind in ("frog", "fish"):
        KC.obj(d, kind, x, y, s * 1.5, {"frog": (60, 185, 80), "fish": (45, 110, 230)}[kind])
    elif kind == "star":
        r = 170 * s
        S.star(d, x, y, r, (255, 215, 60))
        for sx in (-1, 1):
            d.ellipse([x + sx * r * 0.22 - 12 * s, y - 22 * s, x + sx * r * 0.22 + 12 * s, y + 8 * s], fill=OUTL)
        d.arc([x - 28 * s, y, x + 28 * s, y + 36 * s], 20, 160, fill=OUTL, width=max(2, int(7 * s)))
        for sx in (-1, 1): d.ellipse([x + sx * r * 0.42 - 16 * s, y + 6 * s, x + sx * r * 0.42 + 16 * s, y + 24 * s], fill=(255, 150, 150))
    else:  # sugar pile
        for (dx, dy) in [(-110, 40), (0, 40), (110, 40), (-55, -55), (55, -55), (0, -150)]:
            S.sugar_cube(d, x + dx * s, y + dy * s, 120 * s, 0.0)

def put_kid(img, s, x, y, mirror=True, tilt=0.0, **kw):
    L, _ = S.character("kid", **kw)
    sz = (int(S.LW * s), int(S.LH * s)); L = L.resize(sz, Image.LANCZOS)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    if abs(tilt) > 0.1: L = L.rotate(tilt, resample=Image.BICUBIC, center=(sz[0] / 2, sz[1] * 0.97))
    img.paste(L, (int(x - sz[0] / 2), int(y - sz[1])), L)

# ---------- audio ----------
SR = 44100
def make_audio(path):
    n = int(TOTAL * SR) + SR; out = np.zeros(n)
    BPM = 124; B = 60 / BPM
    def tone(st, f, dur, amp, kind="toy"):
        i0 = int(st * SR); L = min(int(dur * SR), n - i0)
        if L <= 0: return
        tt = np.arange(L) / SR
        if kind == "toy":
            w = np.sin(2 * np.pi * f * tt) + 0.45 * np.sin(4 * np.pi * f * tt); e = np.minimum(1, tt / 0.005) * np.exp(-tt * 4)
        elif kind == "bass":
            w = np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt); e = np.minimum(1, tt / 0.01) * np.exp(-tt * 5)
        else:
            w = np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(2 * np.pi * f * 2.76 * tt); e = np.exp(-tt * 3)
        out[i0:i0 + L] += amp * w * e
    def noise(st, dur, amp, dec, hp=True):
        i0 = int(st * SR); L = min(int(dur * SR), n - i0)
        if L <= 0: return
        nz = np.random.randn(L)
        if hp: nz = nz - np.convolve(nz, np.ones(6) / 6, mode="same")
        out[i0:i0 + L] += amp * nz * np.exp(-np.arange(L) / SR * dec)
    roots = [130.81, 110.0, 174.61, 196.0]  # C Am F G
    chords = [[261.63, 329.63, 392.0], [220.0, 261.63, 329.63], [174.61, 220.0, 261.63], [196.0, 246.94, 293.66]]
    mel = [523.25, 659.25, 783.99, 659.25, 880.0, 783.99, 659.25, 587.33]
    b = 0
    while b * B < TOTAL:
        st = b * B; bar = (b // 4) % 4
        i0 = int(st * SR); L = min(int(0.22 * SR), n - i0); tt = np.arange(L) / SR
        out[i0:i0 + L] += 0.5 * np.sin(2 * np.pi * np.cumsum(120 * np.exp(-tt * 22) + 45) / SR) * np.exp(-tt * 13)
        if b % 2 == 1: noise(st, 0.12, 0.22, 30, hp=False)
        noise(st + B / 2, 0.05, 0.07, 80)
        tone(st, roots[bar] / 2, B * 0.9, 0.35, "bass")
        for j, f in enumerate(chords[bar]): tone(st + B / 2 + j * 0.03, f * 2, B * 0.4, 0.04)
        if b % 2 == 0: tone(st, mel[(b // 2) % 8], B * 1.6, 0.08)
        b += 1
    for i in range(len(EGGS)):
        t0 = HOOK + i * EGG
        for k in range(10): noise(t0 + 0.1 + k * 0.1, 0.05, 0.25, 60)          # rattle
        for k in range(3): noise(t0 + 1.0 + k * 0.28, 0.07, 0.5, 45)           # cracks
        i0 = int((t0 + 1.9) * SR); L = int(0.15 * SR); tt = np.arange(L) / SR
        out[i0:i0 + L] += 0.6 * np.sin(2 * np.pi * (400 + 2500 * tt) * tt) * np.exp(-tt * 22)  # pop
        for k, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]): tone(t0 + 2.1 + k * 0.07, f, 1.2, 0.09, "bell")
        i0 = int((t0 + 2.5) * SR); L = int(0.35 * SR); tt = np.arange(L) / SR
        out[i0:i0 + L] += 0.2 * np.sin(2 * np.pi * (300 + 120 * np.sin(tt * 35)) * tt) * np.exp(-tt * 7)  # boing
    tone(HOOK + 3 * EGG + 2.1, 2637.0, 1.5, 0.08, "bell")
    for k, f in enumerate([523.25, 659.25, 783.99, 1046.5]): tone(HOOK + 4 * EGG + 0.1 + k * 0.1, f, 1.5, 0.1, "bell")
    out = out[:int(TOTAL * SR)]
    t = np.arange(len(out)) / SR
    out *= np.clip((TOTAL - t) / 0.5, 0, 1)
    out = out / np.max(np.abs(out)) * 0.9
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())

# ---------- frame ----------
EX, EY = 560, 1050
def frame(t):
    if t < HOOK:
        img = BGS[0].copy(); d = ImageDraw.Draw(img)
        for i, e in enumerate(EGGS):
            L, (cx, cy) = egg_layer(e[0], e[1], 0.45)
            bx = 200 + i * 230; by = 1240 - abs(math.sin(t * 5 + i * 0.8)) * 60 * S.pop(t - i * 0.12, 0.5)
            img.paste(L, (int(bx - cx), int(by - cy)), L)
        put_kid(img, 0.95, 230, 2000, arm=125 + 15 * math.sin(t * 9), mouth=0.7)
        d = ImageDraw.Draw(img)
        S.rainbow_text(d, W / 2, 330, "SURPRISE", 150, S.pop(t, 0.5))
        S.rainbow_text(d, W / 2, 490, "EGGS!", 160, S.pop(t - 0.25, 0.5))
        S.big_text(d, (W / 2, 660), "What's inside?", 84, (255, 255, 255), S.pop(t - 0.8, 0.5))
        return img
    te = t - HOOK
    if te < EGG * len(EGGS):
        i = int(te // EGG); tl = te - i * EGG
        col, pat, kind, label, sub = EGGS[i]
        img = BGS[(i + 1) % len(BGS)].copy()
        rot = 0.0
        if tl < 1.9:
            amp = 4 + 8 * clamp(tl / 1.9)
            rot = amp * math.sin(tl * 28) if (tl % 0.6) < 0.45 else 0
        squash = 1.0
        d = ImageDraw.Draw(img)
        k = draw_egg(img, col, pat, EX, EY + 20, tl, rot)
        d = ImageDraw.Draw(img)
        # reveal rises
        if tl >= 1.9:
            rs = S.pop(tl - 2.0, 0.6)
            ry = EY - 30 - 330 * ease((tl - 2.0) / 0.6) + 12 * math.sin(tl * 4)
            # sparkles
            for j in range(10):
                a = j * 0.628 + tl * 1.5; r = 300 + 40 * math.sin(tl * 5 + j)
                S.star(d, EX + r * math.cos(a), ry + r * 0.8 * math.sin(a), 22 + 8 * math.sin(tl * 6 + j), S.RAINBOW[j % 6])
            reveal(d, kind, EX, ry, rs)
            S.big_text(d, (W / 2, 300), label, 150, col if kind != "sugar" else (255, 255, 255), S.pop(tl - 2.1, 0.5))
            S.big_text(d, (W / 2, 450), sub, 76, (255, 255, 255), S.pop(tl - 2.5, 0.5))
        else:
            S.big_text(d, (W / 2, 330), f"Egg {i + 1}", 120, (255, 255, 255), S.pop(tl, 0.4))
            if tl > 1.0: S.big_text(d, (W / 2, 470), "Crack... crack...", 70, (255, 255, 255), S.pop(tl - 1.0, 0.4))
        # Barsy reaction
        if tl < 1.9:
            put_kid(img, 0.95, 230, 2000, arm=25, look=(14, -12), mouth=0.25)
        else:
            happy = kind == "sugar"
            jump = abs(math.sin((tl - 1.9) * (7 if happy else 5))) * (70 if happy else 35)
            put_kid(img, 0.95, 230, 2000 - jump, arm=125 + 15 * math.sin(tl * 9), laugh=happy, mouth=0.9 if not happy else 0, look=(14, -14))
            if happy:
                d = ImageDraw.Draw(img)
                for j in range(6):
                    ph = (tl * 0.8 + j / 6) % 1
                    S.heart(d, 120 + j * 60 + 20 * math.sin(tl * 3 + j), 1450 - ph * 400, 30 * (1 - ph * 0.5), (255, 90, 130))
        return img
    tl = te - EGG * len(EGGS)
    img = BGS[5].copy(); d = ImageDraw.Draw(img)
    for j, (kind, x) in enumerate([("frog", 210), ("fish", 430), ("star", 660), ("sugar", 880)]):
        s = S.pop(tl - j * 0.12, 0.5) * 0.55
        reveal(d, kind, x, 1000 + 15 * math.sin(tl * 4 + j), s)
    put_kid(img, 0.95, 230, 2000 - abs(math.sin(tl * 6)) * 40, arm=125 + 15 * math.sin(tl * 9), laugh=True)
    d = ImageDraw.Draw(img)
    S.big_text(d, (W / 2, 300), "Which one", 110, (255, 255, 255), S.pop(tl, 0.5))
    S.big_text(d, (W / 2, 430), "do you like?", 110, (255, 255, 255), S.pop(tl - 0.2, 0.5))
    sp = S.pop(tl - 0.7, 0.5)
    if sp > 0.05:
        f = S.font(78 * sp); txt = "SUBSCRIBE"
        bb = d.textbbox((W / 2, 620), txt, font=f, anchor="mm")
        d.rounded_rectangle([bb[0] - 44, bb[1] - 28, bb[2] + 44, bb[3] + 28], radius=int(44 * sp), fill=(230, 30, 40), outline=(255, 255, 255), width=8)
        d.text((W / 2, 620), txt, font=f, fill=(255, 255, 255), anchor="mm")
    return img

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
        c.save(os.path.join(HERE, "eggs_prev.jpg")); sys.exit()
    wav = os.path.join(HERE, "eggs_audio.wav"); make_audio(wav)
    nf = int(TOTAL * FPS); nproc = 4; step = (nf + nproc - 1) // nproc
    tmp = os.path.join(HERE, "chunks_e"); os.makedirs(tmp, exist_ok=True)
    jobs = [(k * step, min(nf, (k + 1) * step), os.path.join(tmp, f"c{k}.mp4")) for k in range(nproc)]
    with Pool(nproc) as pool: parts = pool.map(render_chunk, jobs)
    lst = os.path.join(tmp, "list.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    mp4 = os.path.join(OUT, "shorts_surprise_eggs.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", wav, "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4], check=True)
    print("done", mp4, TOTAL)
