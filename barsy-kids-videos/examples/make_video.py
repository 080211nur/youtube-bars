import math, random, subprocess, wave, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
SS = 2
OUT_DIR = sys.argv[1]
random.seed(7); np.random.seed(7)
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def font(sz): return ImageFont.truetype(FONT_B, sz)

# ---------- background: wooden table ----------
def make_bg():
    y = np.linspace(0, 1, H)[:, None]
    base = np.zeros((H, W, 3), np.float32)
    col = np.array([201, 160, 112], np.float32)
    base[:] = col
    grain = np.random.rand(1, W).astype(np.float32)
    grain = np.array(Image.fromarray((grain * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR)
                     .filter(ImageFilter.GaussianBlur(3)), np.float32) / 255
    stripes = np.sin(np.arange(W)[None, :] / 9.0 + np.sin(np.arange(H)[:, None] / 140.0) * 3) * 0.5 + 0.5
    base *= (0.9 + 0.08 * grain[..., None] + 0.05 * stripes[..., None])
    for x in range(0, W, 270):
        base[:, max(0, x - 2):x + 2] *= 0.72
    vign = 1 - 0.35 * ((np.linspace(-1, 1, W)[None, :] ** 2) * 0.6 + (np.linspace(-1, 1, H)[:, None] ** 2) * 0.8)
    base *= vign[..., None]
    return Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))

# ---------- sneaker ----------
def catmull(pts, n=12, closed=True):
    out = []
    P = pts + pts[:3] if closed else pts
    rng = len(pts) if closed else len(pts) - 3
    for i in range(rng):
        p0, p1, p2, p3 = P[i], P[i + 1], P[i + 2], P[i + 3]
        for t in np.linspace(0, 1, n, endpoint=False):
            t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * ((2 * p1[k]) + (-p0[k] + p2[k]) * t + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * t2
                                    + (-p0[k] + 3 * p1[k] - 3 * p2[k] + p3[k]) * t3) for k in range(2)))
    return out

def S(pts): return [(x * SS, y * SS) for x, y in pts]

OX, OY = 0, 170  # global offset of sneaker
def off(pts): return [(x + OX, y + OY) for x, y in pts]

def make_sneaker():
    img = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    ink = (60, 60, 66, 255)
    lw = 4 * SS
    upper = catmull(off([(150, 1040), (165, 985), (250, 948), (420, 900), (540, 790), (590, 728), (650, 728),
                         (700, 795), (790, 790), (875, 760), (935, 850), (945, 1040)]))
    d.polygon(S(upper), fill=(246, 246, 248, 255), outline=ink)
    d.line(S(upper + upper[:1]), fill=ink, width=lw, joint="curve")
    # collar opening
    collar = catmull(off([(655, 742), (700, 792), (790, 786), (868, 762), (820, 735), (720, 728)]))
    d.polygon(S(collar), fill=(70, 72, 80, 255))
    d.line(S(collar + collar[:1]), fill=ink, width=lw, joint="curve")
    # mudguard panel
    mud = catmull(off([(170, 1040), (210, 995), (420, 985), (700, 975), (930, 960), (945, 1040)]), closed=True)
    d.polygon(S(mud), fill=(25, 167, 160, 255))
    d.line(S(mud + mud[:1]), fill=ink, width=lw, joint="curve")
    # heel tab
    heel = off([(868, 772), (930, 850), (940, 955), (885, 945), (862, 810)])
    d.polygon(S(heel), fill=(25, 167, 160, 255), outline=ink)
    d.line(S(heel + heel[:1]), fill=ink, width=lw, joint="curve")
    # toe cap seam
    d.line(S(catmull(off([(150, 1000), (175, 975), (260, 945), (300, 990), (290, 1035), (300, 1050)]), closed=False)),
           fill=ink, width=3 * SS)
    # side panel accent (generic curved band)
    band = catmull(off([(360, 960), (520, 905), (700, 860), (800, 850), (790, 880), (690, 900), (520, 945), (380, 985)]))
    d.polygon(S(band), fill=(222, 224, 230, 255))
    d.line(S(band + band[:1]), fill=ink, width=3 * SS, joint="curve")
    # sole
    sole = catmull(off([(150, 1032), (520, 1036), (945, 1032), (955, 1075), (935, 1118), (520, 1122), (185, 1118), (140, 1078)]))
    d.polygon(S(sole), fill=(252, 252, 252, 255))
    d.line(S(sole + sole[:1]), fill=ink, width=lw, joint="curve")
    d.line(S(off([(175, 1092), (935, 1092)])), fill=(185, 188, 196, 255), width=6 * SS)
    for x in range(200, 930, 38):
        d.line(S(off([(x, 1106), (x + 14, 1118)])), fill=(200, 200, 206, 255), width=3 * SS)
    # laces + eyelets
    a, b = np.array(off([(445, 912)])[0]), np.array(off([(640, 780)])[0])
    dirv = (b - a) / np.linalg.norm(b - a); perp = np.array([dirv[1], -dirv[0]]) * -26
    pts = [a + (b - a) * t for t in np.linspace(0, 1, 6)]
    for i in range(len(pts) - 1):
        p, q = pts[i], pts[i + 1]
        for s1, s2 in ((1, -1), (-1, 1)):
            l = [tuple((p + perp * s1) * SS), tuple((q + perp * s2) * SS)]
            d.line(l, fill=ink, width=14 * SS); d.line(l, fill=(255, 255, 255, 255), width=8 * SS)
    for p in pts:
        for s in (1, -1):
            c = (p + perp * s) * SS
            d.ellipse([c[0] - 9 * SS, c[1] - 9 * SS, c[0] + 9 * SS, c[1] + 9 * SS], fill=(190, 192, 200, 255), outline=ink, width=2 * SS)
    # lace loops on top
    c = (b + perp * 0) * SS
    d.arc([c[0] - 30 * SS, c[1] - 80 * SS, c[0] + 40 * SS, c[1] + 0 * SS], 160, 360, fill=ink, width=12 * SS)
    d.arc([c[0] - 30 * SS, c[1] - 80 * SS, c[0] + 40 * SS, c[1] + 0 * SS], 160, 360, fill=(255, 255, 255, 255), width=6 * SS)
    img = img.resize((W, H), Image.LANCZOS)
    return img

def make_dirty(clean):
    arr = np.array(clean, np.float32)
    rgb, alpha = arr[..., :3], arr[..., 3:] / 255
    dirty = rgb * np.array([0.80, 0.72, 0.58]) + np.array([12, 8, 0])
    noise = np.random.rand(H // 8, W // 8).astype(np.float32)
    noise = np.array(Image.fromarray((noise * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)
                     .filter(ImageFilter.GaussianBlur(10)), np.float32) / 255
    mudmask = np.clip((noise - 0.45) * 4, 0, 1)
    # heavier mud near sole
    yy = np.arange(H)[:, None] / H
    mudmask = np.clip(mudmask + np.clip((yy - 0.625) * 25, 0, 1) * 0.55, 0, 1)
    mudcol = np.array([112, 80, 48], np.float32)
    dirty = dirty * (1 - mudmask[..., None] * 0.85) + mudcol * mudmask[..., None] * 0.85
    speck = (np.random.rand(H, W) > 0.996).astype(np.float32)
    speck = np.array(Image.fromarray((speck * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(2)), np.float32) / 255 * 1.5
    dirty = dirty * (1 - speck[..., None] * 0.6) + np.array([70, 50, 30]) * speck[..., None] * 0.6
    out = np.concatenate([np.clip(dirty, 0, 255), alpha * 255], -1).astype(np.uint8)
    return Image.fromarray(out, "RGBA")

def shadow():
    sh = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sh).ellipse([150, 1120 + OY, 960, 1190 + OY], fill=140)
    sh = sh.filter(ImageFilter.GaussianBlur(22))
    return sh

# ---------- text helpers ----------
def text_c(d, xy, txt, sz, fill=(255, 255, 255), stroke=(20, 20, 20), sw=8, anchor="mm"):
    d.text(xy, txt, font=font(sz), fill=fill, stroke_width=sw, stroke_fill=stroke, anchor=anchor, align="center")

def pill(d, cx, cy, txt, sz, bg, fg=(255, 255, 255)):
    f = font(sz)
    bb = d.textbbox((0, 0), txt, font=f)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    pad = sz * 0.45
    d.rounded_rectangle([cx - tw / 2 - pad, cy - th / 2 - pad * 0.8, cx + tw / 2 + pad, cy + th / 2 + pad * 0.8],
                        radius=int(sz * 0.5), fill=bg, outline=(255, 255, 255), width=6)
    d.text((cx, cy), txt, font=f, fill=fg, anchor="mm")

def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)

def star(d, x, y, r, col=(255, 255, 255, 255)):
    pts = []
    for i in range(8):
        ang = i * math.pi / 4
        rr = r if i % 2 == 0 else r * 0.22
        pts.append((x + rr * math.cos(ang), y + rr * math.sin(ang)))
    d.polygon(pts, fill=col)

def draw_brush(d, x, y, ang):
    ca, sa = math.cos(ang), math.sin(ang)
    def R(px, py): return (x + px * ca - py * sa, y + px * sa + py * ca)
    d.polygon([R(-80, -150), R(80, -150), R(80, -60), R(-80, -60)], fill=(150, 95, 50), outline=(70, 40, 20))
    d.polygon([R(-70, -60), R(70, -60), R(70, 0), R(-70, 0)], fill=(245, 215, 70), outline=(120, 100, 20))
    for i in range(-60, 70, 14):
        d.line([R(i, -58), R(i, -2)], fill=(200, 170, 40), width=3)

# ---------- build assets ----------
bg = make_bg()
clean = make_sneaker()
dirty = make_dirty(clean)
sh = shadow()
bg_sh = bg.copy(); bg_sh.paste((60, 40, 25), (0, 0), sh)

def scene(mix_mask):
    """mix_mask: L image, 255 = clean"""
    s = Image.composite(clean, dirty, mix_mask)
    img = bg_sh.copy(); img.paste(s, (0, 0), s)
    return img

FULL_CLEAN = Image.new("L", (W, H), 255)
FULL_DIRTY = Image.new("L", (W, H), 0)
scene_dirty = scene(FULL_DIRTY)
scene_clean = scene(FULL_CLEAN)

# brush path (zigzag over the sneaker)
path = []
cols = 9
for i in range(cols * 6):
    t = i / (cols * 6 - 1)
    x = 170 + t * 770
    y = 760 + OY + (math.sin(t * math.pi * cols) * 0.5 + 0.5) * 360
    path.append((x, y))

def zoom(img, z, cy=0.52):
    if abs(z - 1) < 1e-3: return img.copy()
    nw, nh = int(W / z), int(H / z)
    x0 = (W - nw) // 2; y0 = int((H - nh) * cy)
    return img.crop((x0, y0, x0 + nw, y0 + nh)).resize((W, H), Image.BILINEAR)

T_BEFORE, T_CLEAN, T_FLASH, T_AFTER, T_CMP, T_END = 3.0, 6.0, 0.3, 3.2, 3.5, 2.0
TOTAL = T_BEFORE + T_CLEAN + T_FLASH + T_AFTER + T_CMP + T_END

def frame(t):
    if t < T_BEFORE:
        p = t / T_BEFORE
        img = zoom(scene_dirty, 1 + 0.05 * p)
        d = ImageDraw.Draw(img)
        a = ease(t / 0.4)
        text_c(d, (W / 2, 330), "Отмываем грязные\nкроссовки!", int(78 * (0.8 + 0.2 * a)), sw=7)
        pill(d, W / 2, 560, "ДО", 120, (220, 45, 45))
        return img
    t -= T_BEFORE
    if t < T_CLEAN:
        p = t / T_CLEAN
        idx = int(p * (len(path) - 1))
        m = Image.new("L", (W, H), 0); md = ImageDraw.Draw(m)
        for (x, y) in path[:idx + 1]:
            md.ellipse([x - 95, y - 95, x + 95, y + 95], fill=255)
        m = m.filter(ImageFilter.GaussianBlur(14))
        if p > 0.85:
            k = ease((p - 0.85) / 0.15)
            m = Image.blend(m, FULL_CLEAN, k)
        img = scene(m).convert("RGBA")
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        rnd = random.Random(idx)
        for (x, y) in path[max(0, idx - 6):idx + 1]:
            for _ in range(6):
                r = rnd.randint(8, 26)
                bx, by = x + rnd.randint(-80, 80), y + rnd.randint(-70, 70)
                od.ellipse([bx - r, by - r, bx + r, by + r], fill=(255, 255, 255, 170), outline=(200, 220, 235, 220), width=3)
        img = Image.alpha_composite(img, ov).convert("RGB")
        d = ImageDraw.Draw(img)
        x, y = path[idx]
        wob = math.sin(t * 40) * 18
        if p < 0.92:
            draw_brush(d, x + wob, y - 10, math.radians(-20 + wob * 0.6))
        pill(d, W / 2, 330, "Чистка... x10", 76, (30, 120, 220))
        # progress bar
        d.rounded_rectangle([190, 470, 890, 510], radius=20, fill=(255, 255, 255), outline=(30, 30, 30), width=4)
        d.rounded_rectangle([196, 476, 196 + int(688 * p), 504], radius=16, fill=(40, 190, 90))
        return img
    t -= T_CLEAN
    if t < T_FLASH:
        k = 1 - t / T_FLASH
        return Image.blend(scene_clean, Image.new("RGB", (W, H), (255, 255, 255)), k)
    t -= T_FLASH
    if t < T_AFTER:
        p = t / T_AFTER
        img = zoom(scene_clean, 1.06 - 0.06 * ease(p))
        d = ImageDraw.Draw(img)
        sc = 0.6 + 0.4 * ease(t / 0.35)
        pill(d, W / 2, 400, "ПОСЛЕ", int(120 * sc), (35, 170, 80))
        text_c(d, (W / 2, 590), "Как новые!", 74, fill=(255, 240, 120), sw=7)
        for i, (sx, sy) in enumerate([(260, 880), (520, 790), (720, 900), (880, 840), (380, 1010), (640, 1090)]):
            r = 40 * (0.5 + 0.5 * math.sin(t * 7 + i * 1.7)) + 10
            star(d, sx, sy + OY, r)
        return img
    t -= T_AFTER
    if t < T_CMP:
        p = ease(t / 1.2)
        split = int(W - (W / 2) * p)
        img = scene_clean.copy()
        img.paste(scene_dirty.crop((0, 0, split, H)), (0, 0))
        d = ImageDraw.Draw(img)
        d.rectangle([split - 5, 0, split + 5, H], fill=(255, 255, 255))
        d.ellipse([split - 40, 1300, split + 40, 1380], fill=(255, 255, 255), outline=(30, 30, 30), width=4)
        text_c(d, (split, 1340), "‹ ›", 46, fill=(30, 30, 30), sw=0)
        pill(d, 270, 330, "ДО", 80, (220, 45, 45))
        if p > 0.5:
            pill(d, 810, 330, "ПОСЛЕ", 80, (35, 170, 80))
        return img
    t -= T_CMP
    img = Image.blend(scene_clean, Image.new("RGB", (W, H), (20, 20, 28)), 0.55)
    d = ImageDraw.Draw(img)
    a = ease(t / 0.4)
    text_c(d, (W / 2, 640), "Хочешь ещё\nтакие видео?", int(96 * (0.85 + 0.15 * a)), sw=8)
    pill(d, W / 2, 900, "ПОДПИШИСЬ", 96, (230, 30, 40))
    text_c(d, (W / 2, 1080), "+ ставь лайк", 64, fill=(255, 240, 120), sw=6)
    return img

# ---------- audio (synthesized, copyright-free) ----------
def make_audio(path_wav):
    sr = 44100
    n = int(TOTAL * sr); t = np.arange(n) / sr
    out = np.zeros(n)
    bpm = 104; beat = 60 / bpm
    def env(start, dec, length):
        i0 = int(start * sr); L = min(int(length * sr), n - i0)
        if L <= 0: return None, None
        tt = np.arange(L) / sr
        return slice(i0, i0 + L), tt
    roots = [110.0, 87.31, 130.81, 98.0]  # Am F C G
    chords = [[220, 261.63, 329.63], [174.61, 220, 261.63], [261.63, 329.63, 392], [196, 246.94, 293.66]]
    b = 0
    while b * beat < TOTAL:
        st = b * beat
        sl, tt = env(st, 0, 0.35)
        if sl:
            f = 140 * np.exp(-tt * 18) + 45
            out[sl] += 0.9 * np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-tt * 9)
        sl, tt = env(st + beat / 2, 0, 0.08)
        if sl:
            nz = np.random.randn(len(tt)); nz = np.diff(nz, prepend=0)
            out[sl] += 0.12 * nz * np.exp(-tt * 60)
        bar = (b // 4) % 4
        sl, tt = env(st, 0, beat * 0.95)
        if sl:
            out[sl] += 0.28 * np.sign(np.sin(2 * np.pi * roots[bar] * tt)) * np.exp(-tt * 3) * 0.6
        for k in range(2):
            note = chords[bar][(b * 2 + k) % 3] * 2
            sl, tt = env(st + k * beat / 2, 0, 0.3)
            if sl:
                tri = 2 * np.abs(2 * ((note * tt) % 1) - 1) - 1
                out[sl] += 0.16 * tri * np.exp(-tt * 10)
        b += 1
    # scrub noise during cleaning
    s0, s1 = int(T_BEFORE * sr), int((T_BEFORE + T_CLEAN) * sr)
    nz = np.random.randn(s1 - s0)
    nz = np.convolve(nz, np.ones(6) / 6, mode="same") - np.convolve(nz, np.ones(40) / 40, mode="same")
    mod = 0.5 + 0.5 * np.sin(2 * np.pi * 7 * np.arange(s1 - s0) / sr)
    out[s0:s1] += 0.55 * nz * mod
    # ding at reveal
    sl, tt = env(T_BEFORE + T_CLEAN, 0, 1.5)
    out[sl] += 0.35 * (np.sin(2 * np.pi * 1760 * tt) + 0.6 * np.sin(2 * np.pi * 2637 * tt)) * np.exp(-tt * 3)
    # whoosh at compare
    sl, tt = env(T_BEFORE + T_CLEAN + T_FLASH + T_AFTER, 0, 0.6)
    nz = np.random.randn(len(tt)); nz = np.convolve(nz, np.ones(8) / 8, mode="same")
    out[sl] += 0.5 * nz * np.sin(np.pi * tt / 0.6)
    fade = np.clip((TOTAL - t) / 1.2, 0, 1); out *= fade
    out = out / np.max(np.abs(out)) * 0.85
    pcm = (out * 32767).astype(np.int16)
    with wave.open(path_wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm.tobytes())

wav = f"{OUT_DIR}/music.wav"
make_audio(wav)
out_mp4 = f"{OUT_DIR}/do_posle_shorts.mp4"
proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                         "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "19",
                         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out_mp4],
                        stdin=subprocess.PIPE)
nf = int(TOTAL * FPS)
for i in range(nf):
    proc.stdin.write(frame(i / FPS).tobytes())
proc.stdin.close(); proc.wait()
# preview stills
for name, tt in [("ru_1_do", 2.0), ("ru_2_chistka", 6.0), ("ru_3_posle", 11.0), ("ru_4_sravnenie", 15.0), ("ru_5_podpishis", 17.5)]:
    frame(tt).save(f"{OUT_DIR}/{name}.jpg", quality=88)
print("done", out_mp4, nf)
