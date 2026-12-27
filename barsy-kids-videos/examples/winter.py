"""Vertical Shorts: Winter Chill Walk -> DANCE TIME! (original 2D animation & music)."""
import math, random, subprocess, wave, sys, os
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import song as S
import kids_colors_en as KC

W, H, FPS = 1080, 1920, 30
HERE = S.HERE; OUTL = S.OUTL
BPM = 120; BEAT = 60 / BPM
T_CALM, T_TWIST, T_GO = 1.6, 2.0, 2.4
T_DROP = 7.0
DANCE_BEATS = 14
T_END = T_DROP + DANCE_BEATS * BEAT      # 14.0
TOTAL = T_END + 3.6

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(t): t = clamp(t); return t * t * (3 - 2 * t)

# ---------------- winter background ----------------
def pine(d, x, base, h, snow=True):
    d.rectangle([x - h * 0.06, base - h * 0.15, x + h * 0.06, base], fill=(110, 80, 60))
    for k in range(4):
        w_ = h * (0.42 - k * 0.08); top = base - h * (0.25 + k * 0.2) - h * 0.25; bot = base - h * (0.12 + k * 0.2)
        d.polygon([(x - w_, bot), (x, top), (x + w_, bot)], fill=(40, 105, 80), outline=(30, 80, 60))
        if snow:
            d.polygon([(x - w_ * 0.55, top + (bot - top) * 0.55), (x, top), (x + w_ * 0.55, top + (bot - top) * 0.55),
                       (x + w_ * 0.2, top + (bot - top) * 0.45), (x, top + (bot - top) * 0.6), (x - w_ * 0.25, top + (bot - top) * 0.47)], fill=(250, 252, 255))

def make_bg():
    y = np.linspace(0, 1, H)[:, None, None]
    img = Image.fromarray(((np.array([150, 190, 230]) * (1 - y) + np.array([225, 238, 250]) * y) * np.ones((1, W, 1))).astype(np.uint8))
    rnd = random.Random(7)
    for layer, (base, col) in enumerate([(820, (150, 170, 200)), (900, (125, 150, 185)), (980, (105, 135, 170))]):
        ph = [rnd.uniform(0, 6.28) for _ in range(3)]; amp = 250 - layer * 55
        def hgt(x): return amp * (0.55 * abs(math.sin(x / 260 + ph[0])) + 0.3 * abs(math.sin(x / 140 + ph[1])) + 0.15 * math.sin(x / 55 + ph[2]))
        pts = [(0, H)] + [(x, base - hgt(x)) for x in range(0, W + 10, 8)] + [(W, H)]
        mtn = Image.new("L", (W, H), 0); ImageDraw.Draw(mtn).polygon(pts, fill=255)
        img.paste(col, (0, 0), mtn)
        cap = Image.new("L", (W, H), 0)
        cpts = [(x, base - hgt(x) * 0.55 + 18 * math.sin(x / 23)) for x in range(0, W + 10, 8)]
        ImageDraw.Draw(cap).polygon([(0, 0), (W, 0)] + cpts[::-1], fill=255)
        snowcap = Image.fromarray(np.minimum(np.array(mtn), np.array(cap)))
        img.paste((245, 248, 255), (0, 0), snowcap)
        fog = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(fog).rectangle([0, base - 80, W, base + 60], fill=(245, 250, 255, 150))
        fog = fog.filter(ImageFilter.GaussianBlur(40)); img.paste(fog, (0, 0), fog)
    d = ImageDraw.Draw(img)
    for x, h in [(60, 300), (160, 220), (900, 260), (1010, 330), (980, 200)]:
        pine(d, x, 1080, h)
    # snowy hill
    d.ellipse([-700, 1000, 1800, 2600], fill=(225, 235, 248))
    d.ellipse([-500, 1070, 1600, 2700], fill=(245, 249, 255))
    for _ in range(60):
        x = rnd.randint(0, W); yy = rnd.randint(1120, H)
        d.ellipse([x - 40, yy - 8, x + 40, yy + 8], fill=(225, 235, 250))
    # snowman (left mid)
    sx, sy = 150, 1180
    for r, dy in [(70, 0), (52, -100), (40, -180)]:
        d.ellipse([sx - r, sy + dy - r, sx + r, sy + dy + r], fill=(255, 255, 255), outline=OUTL, width=4)
    d.ellipse([sx - 16, sy - 196, sx - 6, sy - 186], fill=OUTL); d.ellipse([sx + 6, sy - 196, sx + 16, sy - 186], fill=OUTL)
    d.polygon([(sx, sy - 178), (sx + 45, sy - 170), (sx, sy - 165)], fill=(250, 140, 30), outline=OUTL)
    d.rectangle([sx - 40, sy - 222, sx + 40, sy - 212], fill=(40, 40, 50)); d.rectangle([sx - 28, sy - 270, sx + 28, sy - 220], fill=(40, 40, 50))
    d.rectangle([sx - 48, sy - 140, sx + 48, sy - 120], fill=(232, 52, 52))
    for k in range(3): d.ellipse([sx - 6, sy - 90 + k * 30, sx + 6, sy - 78 + k * 30], fill=OUTL)
    return img
BG = make_bg()

# christmas tree (right, with twinkling lights)
TREE = (960, 1250, 380)
LIGHTS = [(TREE[0] + random.Random(k).uniform(-1, 1) * (0.1 + 0.32 * (k % 7) / 7) * TREE[2], TREE[1] - TREE[2] * (0.25 + 0.6 * (1 - (k % 7) / 7)) + random.Random(k * 3).uniform(-25, 25)) for k in range(28)]
def tree(d, t):
    x, base, h = TREE
    pine(d, x, base, h)
    for k, (lx, ly) in enumerate(LIGHTS):
        on = (math.sin(t * 5 + k * 1.7) > -0.2)
        c = S.RAINBOW[k % 6] if on else (90, 90, 110)
        d.ellipse([lx - 9, ly - 9, lx + 9, ly + 9], fill=c, outline=OUTL, width=2)
    S.star(d, x, base - h * 1.0, 34, (255, 215, 60))

FLAKES = [(random.Random(i).uniform(0, W), random.Random(i + 99).uniform(0, H), random.Random(i + 7).uniform(0, 6.28), i % 3) for i in range(170)]
def snow(img, t, front=False):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for (x0, y0, ph, lay) in FLAKES:
        if (lay == 2) != front: continue
        sp = [60, 110, 190][lay]; r = [4, 6, 11][lay]
        y = (y0 + t * sp) % (H + 40) - 20; x = (x0 + 30 * math.sin(t * 1.3 + ph) + t * 15) % W
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 230 if lay else 170))
    img.paste(ov, (0, 0), ov)

def sparkles(d, t):
    for j in range(18):
        x = (j * 173) % W; y = 1150 + (j * 97) % 700
        a = math.sin(t * 4 + j * 2.1)
        if a > 0.5:
            r = 10 * (a - 0.5) * 2
            d.line([(x - r, y), (x + r, y)], fill=(255, 255, 255), width=3); d.line([(x, y - r), (x, y + r)], fill=(255, 255, 255), width=3)

def winter_bg(t, dark=0.0):
    img = BG.copy(); d = ImageDraw.Draw(img)
    snow(img, t, front=False)
    d = ImageDraw.Draw(img); tree(d, t); sparkles(d, t)
    if dark > 0: img = Image.blend(img, Image.new("RGB", (W, H), (30, 25, 80)), dark)
    return img

# ---------------- characters with hats & scarves ----------------
HAT = {"kid": ((232, 52, 52), (255, 255, 255)), "papa": ((60, 160, 90), (255, 230, 120))}
def winterize(L, kind):
    K = S.K; d = ImageDraw.Draw(L); c1, c2 = HAT[kind]
    def R(*a): return [v * K for v in a]
    # scarf
    d.rounded_rectangle(R(225, 566, 475, 626), radius=26 * K, fill=c1, outline=OUTL, width=5 * K)
    for x in range(250, 470, 40): d.line(R(x, 570, x - 12, 622), fill=c2, width=8 * K)
    d.rounded_rectangle(R(395, 600, 450, 735), radius=16 * K, fill=c1, outline=OUTL, width=5 * K)
    for y in range(640, 730, 30): d.line(R(398, y, 447, y), fill=c2, width=8 * K)
    # knit hat
    d.pieslice(R(150, 165, 550, 470), 180, 360, fill=c1, outline=OUTL, width=5 * K)
    for k in range(1, 4):
        d.arc(R(150 + k * 30, 165 + k * 22, 550 - k * 30, 470 - k * 10), 200, 340, fill=c2, width=7 * K)
    d.rounded_rectangle(R(140, 290, 560, 345), radius=24 * K, fill=c2, outline=OUTL, width=5 * K)
    for x in range(160, 545, 22): d.line(R(x, 296, x, 339), fill=c1, width=4 * K)
    d.ellipse(R(310, 125, 390, 205), fill=(255, 255, 255), outline=OUTL, width=5 * K)
    return L

def put(img, kind, s, x, y, mirror=False, tilt=0.0, **kw):
    L, _ = S.character(kind, **kw); L = winterize(L, kind)
    sz = (max(2, int(S.LW * s)), max(2, int(S.LH * s))); L = L.resize(sz, Image.LANCZOS)
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    if abs(tilt) > 0.1: L = L.rotate(tilt, resample=Image.BICUBIC, center=(sz[0] / 2, sz[1] * 0.97))
    img.paste(L, (int(x - sz[0] / 2), int(y - sz[1])), L)

def frog_img(scale, rot=0.0):
    L = Image.new("RGBA", (int(330 * scale) + 4, int(330 * scale) + 4), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    cx, cy = L.width / 2, L.height / 2 + 20 * scale
    KC.obj(d, "frog", cx, cy, scale, (60, 185, 80))
    r = 120 * scale  # little blue scarf
    d.rounded_rectangle([cx - r * 0.9, cy + r * 0.55, cx + r * 0.9, cy + r * 0.85], radius=int(r * 0.15), fill=(45, 110, 230), outline=OUTL, width=max(2, int(4 * scale)))
    return L.rotate(rot, resample=Image.BICUBIC) if abs(rot) > 0.5 else L

def star_char(d, x, y, r, rot=0.0):
    pts = [(x + (r if i % 2 == 0 else r * 0.47) * math.cos(-math.pi / 2 + rot + i * math.pi / 5), y + (r if i % 2 == 0 else r * 0.47) * math.sin(-math.pi / 2 + rot + i * math.pi / 5)) for i in range(10)]
    d.polygon(pts, fill=(255, 215, 60)); d.line(pts + pts[:1], fill=OUTL, width=max(2, int(r / 18)))
    e = r * 0.2
    for sx in (-1, 1): d.ellipse([x + sx * e - r * 0.08, y - r * 0.15, x + sx * e + r * 0.08, y + r * 0.03], fill=OUTL)
    d.arc([x - r * 0.2, y - r * 0.02, x + r * 0.2, y + r * 0.25], 20, 160, fill=OUTL, width=max(2, int(r / 20)))

def paste_c(img, L, x, y): img.paste(L, (int(x - L.width / 2), int(y - L.height / 2)), L)

def disco(img, t, strength=1.0):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for j in range(6):
        a = math.pi / 2 + 0.9 * math.sin(t * 1.7 + j * 1.05); x0 = W / 2 + (j - 2.5) * 120
        d.polygon([(x0, -40), (x0 + 2300 * math.cos(a - 0.09), -40 + 2300 * math.sin(a - 0.09)), (x0 + 2300 * math.cos(a + 0.09), -40 + 2300 * math.sin(a + 0.09))],
                  fill=S.RAINBOW[j % 6] + (int(65 * strength),))
    img.paste(ov, (0, 0), ov)

def flash(img, k): return img if k <= 0 else Image.blend(img, Image.new("RGB", (W, H), (255, 255, 255)), clamp(k))
def shake_xy(t, t0, dur=0.3, amp=22):
    dt = t - t0
    return (int(amp * (1 - dt / dur) * math.sin(dt * 90)), int(amp * 0.6 * (1 - dt / dur) * math.cos(dt * 110))) if 0 <= dt < dur else (0, 0)
def shift(img, dx, dy):
    if dx == 0 and dy == 0: return img
    out = Image.new("RGB", (W, H), (240, 245, 255)); out.paste(img, (dx, dy)); return out
def zoom(img, z):
    if z <= 1.001: return img
    nw, nh = W / z, H / z
    return img.crop((int((W - nw) / 2), int((H - nh) / 2), int((W + nw) / 2), int((H + nh) / 2))).resize((W, H), Image.BILINEAR)
def caption(d, txt, size, col, s, y=320): S.big_text(d, (W / 2, y), txt, size, col, s)

def snow_puff(d, x, y, k, scale=1.0):
    for j in range(5):
        a = math.pi + j * math.pi / 4
        r = (22 + 10 * j % 3) * (1 - k) * scale + 4
        cx = x + math.cos(a) * 90 * k * scale; cy = y + math.sin(a) * 50 * k * scale
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255), outline=(200, 215, 235), width=3)

def group(img, t, g, kid_kw, papa_kw, jump=0.0, tilt=0.0, frog_xy=None, frog_rot=0.0, star_rot=0.0):
    d = ImageDraw.Draw(img)
    feet = 1250 + 640 * (g - 0.5) / 0.5
    star_char(d, 540 + 360 * g, feet - 900 * g - jump * g, 120 * g, star_rot)
    put(img, "papa", 1.05 * g, 600 + 20 * g, feet - 40 * g - jump * 0.6 * g, tilt=-tilt, **papa_kw)
    fx, fy = frog_xy if frog_xy else (540 + 380 * g, feet - 120 * g)
    paste_c(img, frog_img(1.1 * g, frog_rot), fx, fy - 20 * g)
    put(img, "kid", 0.82 * g, 540 - 260 * g, feet + 30 * g - jump * g, mirror=True, tilt=tilt, **kid_kw)
    return feet

def frame(t):
    if t < T_GO:   # calm hook
        img = winter_bg(t)
        opened, grin = t >= T_CALM, t >= T_TWIST
        z = 1 + 0.03 * min(t, T_CALM) + (0.12 * ease((t - T_TWIST) / 0.15) if grin else 0)
        kw = dict(mirror=True, left_front=True)
        if not opened: kw.update(arm=-62, arm_l=62, blink=True)
        elif not grin: kw.update(arm=-62, arm_l=62, eyes="half", look=(-14, 0))
        else: kw.update(arm=150, arm_l=-150, mouth=0.9, brows=1)
        put(img, "kid", 1.75 * z, 540, 2050 + (60 if grin else 0), **kw)
        d = ImageDraw.Draw(img)
        if not opened:
            k = (t % 1.6) / 1.6  # frosty breath puff
            r = 30 + 60 * k
            br = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(br).ellipse([620 + 80 * k - r, 1000 - 40 * k - r * 0.6, 620 + 80 * k + r, 1000 - 40 * k + r * 0.6], fill=(255, 255, 255, int(160 * (1 - k))))
            img.paste(br, (0, 0), br); d = ImageDraw.Draw(img)
            caption(d, "winter peace...", 104, (255, 255, 255), max(0.9, S.pop(t, 0.3)))
            caption(d, "Shhh...", 70, (210, 235, 255), max(0.85, S.pop(t - 0.5, 0.4)), 460)
        elif not grin:
            caption(d, "...?", 160, (255, 255, 255), S.pop(t - T_CALM, 0.25))
        else:
            disco(img, t, 0.6); d = ImageDraw.Draw(img)
            caption(d, "LET'S GO!", 150, (255, 220, 60), S.pop(t - T_TWIST, 0.25))
            img = flash(img, 1 - (t - T_TWIST) / 0.15); img = shift(img, *shake_xy(t, T_TWIST))
        snow(img, t, front=True)
        return img
    if t < T_DROP:  # cinematic winter walk (line, toward camera)
        tw = t - T_GO; g = 0.5 + 0.44 * ease(tw / (T_DROP - T_GO))
        b = t / BEAT; bob = abs(math.sin(math.pi * b)) * 16; step = math.sin(math.pi * b)
        kid = dict(arm=25 + 40 * step, arm_l=-25 + 40 * step, brows=1)
        papa = dict(arm=25 - 40 * step, arm_l=-25 - 40 * step, brows=1)
        img = winter_bg(t)
        feet = 1250 + 640 * (g - 0.5) / 0.5
        catch = ease((tw - 1.6) / 2.6)
        fx = 540 + 380 * g; fy_base = feet - 120 * g - (1 - catch) * 260 * g; hop = abs(math.sin(t * 9)) * 90 * g
        group(img, t, g, kid, papa, jump=bob, tilt=4 * step, frog_xy=(fx, fy_base - hop), star_rot=0.3 * math.sin(t * 3))
        d = ImageDraw.Draw(img)
        # snow puffs at each step
        k = (t % BEAT) / BEAT
        snow_puff(d, 540 - 260 * g - 90 * g, feet + 30 * g, k, g); snow_puff(d, 620 + 120 * g, feet - 40 * g, k, g)
        caption(d, "Winter walk", 116, (255, 255, 255), S.pop(tw, 0.35))
        if 1.5 < tw < 3.8:
            S.big_text(d, (fx + 20, fy_base - hop - 170 * g), "wait for me!", 64, (60, 185, 80), S.pop(tw - 1.5, 0.3))
        snow(img, t, front=True)
        if tw > T_DROP - T_GO - 0.8:
            kk = (tw - (T_DROP - T_GO - 0.8)) / 0.8
            img = zoom(img, 1 + 0.08 * kk); d = ImageDraw.Draw(img)
            caption(d, "3... 2... 1...", 90, (255, 220, 60), S.pop(tw - (T_DROP - T_GO - 0.8), 0.2), 470)
        return img
    if t < T_END:   # DANCE TIME
        td = t - T_DROP; b = int(td / BEAT); k = (td % BEAT) / BEAT; seg = b // 2
        img = winter_bg(t, dark=0.38); disco(img, t)
        if seg == 1:
            put(img, "papa", 1.75, 560, 2000 - 30 * abs(math.sin(math.pi * td / BEAT)), tilt=10 * math.sin(math.pi * td / BEAT),
                arm=120 + 30 * math.sin(td * 10), arm_l=-120 - 30 * math.sin(td * 10), laugh=True)
            lab, col = "PAPA!", (60, 160, 90)
        elif seg == 2:
            paste_c(img, frog_img(3.0, (td - 4 * BEAT) * 720), 540, 1150); lab, col = "FROGGY!", (60, 185, 80)
        elif seg == 3:
            d = ImageDraw.Draw(img); star_char(d, 540, 1100, 380, (td - 6 * BEAT) * 8); lab, col = "STAR!", (255, 200, 40)
        elif seg == 4:
            put(img, "kid", 1.7, 540, 2050 - 260 * math.sin(math.pi * k), mirror=True, arm=160, arm_l=-160, laugh=True)
            d = ImageDraw.Draw(img); snow_puff(d, 540, 1900, k, 2.0); lab, col = "BARSY!", (232, 52, 52)
        else:
            mv = {0: "up", 5: "clap", 6: "jump"}[seg]; jump = 0.0
            if mv == "up": kw = dict(arm=150 + 12 * math.sin(td * 12), arm_l=-150 - 12 * math.sin(td * 12), laugh=True); lab = "DANCE TIME!"
            elif mv == "clap": kw = dict(arm=-62 if k < 0.3 else 35, arm_l=62 if k < 0.3 else -35, left_front=True, laugh=True); lab = "CLAP! CLAP!"
            else: kw = dict(arm=160, arm_l=-160, laugh=True); jump = 150 * math.sin(math.pi * k); lab = "JUMP!"
            group(img, t, 0.96, kw, dict(kw), jump=jump, frog_rot=(td * 360 if mv == "up" else 0), star_rot=td * 4)
            col = S.RAINBOW[b % 6]
        d = ImageDraw.Draw(img)
        caption(d, lab, 140 if len(lab) < 10 else 116, col, S.pop(k * BEAT if b % 2 == 0 else BEAT, 0.25))
        snow(img, t * 1.5, front=True)
        if b % 2 == 0: img = zoom(img, 1 + 0.07 * (1 - ease(k / 0.35)))
        if td < 0.2: img = flash(img, 1 - td / 0.2)
        return shift(img, *shake_xy(t, T_DROP, 0.4, 28))
    # funny ending: frog dives head-first into a snowdrift
    te = t - T_END
    img = winter_bg(t); d = ImageDraw.Draw(img)
    g = 0.96; feet = 1250 + 640 * (g - 0.5) / 0.5
    drift = (300, 1760)
    start = (540 + 380 * g, feet - 120 * g)
    star_char(d, 540 + 360 * g, feet - 900 * g, 120 * g, 0.2 * math.sin(te * 6))
    landed = te >= 1.1
    if not landed:
        papa_kw = kid_kw = dict(arm=150, arm_l=-150, laugh=True)
    else:
        surprised = te < 1.9
        papa_kw = dict(arm=25, arm_l=-28, brows=1, mouth=0.8, look=(-14, 10)) if surprised else dict(arm=-62, arm_l=62, left_front=True, laugh=True)
        kid_kw = dict(arm=25, arm_l=-28, brows=1, mouth=0.8, look=(-10, 10)) if surprised else dict(arm=150, arm_l=-150, laugh=True)
    put(img, "papa", 1.05 * g, 640, feet - 40 * g - (abs(math.sin(te * 7)) * 25 if te > 1.9 else 0), **papa_kw)
    put(img, "kid", 0.82 * g, 900 - 40, feet + 60 * g - (abs(math.sin(te * 8)) * 35 if te > 1.9 else 0), mirror=True, **kid_kw)
    d = ImageDraw.Draw(img)
    # snowdrift
    d.ellipse([drift[0] - 240, drift[1] - 150, drift[0] + 240, drift[1] + 110], fill=(255, 255, 255), outline=(200, 215, 235), width=5)
    if not landed:
        k = te / 1.1
        fx = start[0] + (drift[0] - start[0]) * k; fy = start[1] + (drift[1] - 120 - start[1]) * k - 1000 * math.sin(math.pi * k) * 0.9
        paste_c(img, frog_img(1.1 * g, te * 600), fx, fy)
        d = ImageDraw.Draw(img); caption(d, "Super JUMP!", 120, (60, 185, 80), S.pop(te, 0.25))
    else:
        kk = te - 1.1
        # only frog legs sticking out, wiggling
        for sgn in (-1, 1):
            a = sgn * 0.35 + 0.25 * math.sin(kk * 18 + sgn)
            bx, by = drift[0] + sgn * 30, drift[1] - 120
            tx, ty = bx + 190 * math.sin(a), by - 190 * math.cos(a)
            d.line([(bx, by), (tx, ty)], fill=OUTL, width=60); d.line([(bx, by), (tx, ty)], fill=(60, 185, 80), width=46)
            d.ellipse([tx - 55, ty - 28, tx + 55, ty + 28], fill=(60, 185, 80), outline=OUTL, width=6)
            for j in (-1, 0, 1): d.ellipse([tx + j * 32 - 12, ty - 40, tx + j * 32 + 12, ty - 16], fill=(60, 185, 80), outline=OUTL, width=4)
        if kk < 0.4:
            for j in range(12):
                a = -math.pi * (j / 11); r = 260 * kk / 0.4
                cx, cy = drift[0] + r * math.cos(a), drift[1] - 120 + r * 0.6 * math.sin(a); rr = 18 * (1 - kk / 0.4) + 6
                d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(255, 255, 255), outline=(200, 215, 235), width=2)
        if te < 1.9:
            caption(d, "PLOP!", 170, (45, 110, 230), S.pop(kk, 0.2)); img = shift(img, *shake_xy(t, T_END + 1.1, 0.25, 16))
        else:
            caption(d, "Ha ha ha!", 140, (255, 220, 60), S.pop(te - 1.9, 0.3), 280)
            sp = S.pop(te - 2.5, 0.3)
            if sp > 0.05:
                f = S.font(70 * sp); txt = "SUBSCRIBE"
                bb = d.textbbox((W / 2, 450), txt, font=f, anchor="mm")
                d.rounded_rectangle([bb[0] - 40, bb[1] - 26, bb[2] + 40, bb[3] + 26], radius=int(40 * sp), fill=(230, 30, 40), outline=(255, 255, 255), width=8)
                d.text((W / 2, 450), txt, font=f, fill=(255, 255, 255), anchor="mm")
    snow(img, t, front=True)
    return img

# ---------------- audio ----------------
SR = 44100
def make_audio(path):
    n = int(TOTAL * SR) + SR; out = np.zeros(n)
    def seg(st, dur):
        i0 = int(st * SR); L = max(0, min(int(dur * SR), n - i0)); return i0, L, np.arange(L) / SR
    def bell(st, f, amp, dec=3):
        i0, L, tt = seg(st, 1.5); out[i0:i0 + L] += amp * (np.sin(2 * np.pi * f * tt) + 0.4 * np.sin(2 * np.pi * f * 2.76 * tt) + 0.2 * np.sin(2 * np.pi * f * 5.4 * tt)) * np.exp(-tt * dec)
    def sleigh(st, amp=0.12):
        i0, L, tt = seg(st, 0.15)
        nz = np.random.randn(L); nz = nz - np.convolve(nz, np.ones(3) / 3, mode="same")
        jing = sum(np.sin(2 * np.pi * f * tt) for f in (5200, 6300, 7400)) / 3
        out[i0:i0 + L] += amp * (0.6 * nz + jing) * np.exp(-tt * 30)
    def kick(st, amp=0.7):
        i0, L, tt = seg(st, 0.3); out[i0:i0 + L] += amp * np.sin(2 * np.pi * np.cumsum(130 * np.exp(-tt * 25) + 42) / SR) * np.exp(-tt * 11)
    def snare(st, amp=0.3):
        i0, L, tt = seg(st, 0.18); out[i0:i0 + L] += amp * np.random.randn(L) * np.exp(-tt * 22) + amp * 0.5 * np.sin(2 * np.pi * 190 * tt) * np.exp(-tt * 30)
    def bass(st, f, dur, amp=0.38):
        i0, L, tt = seg(st, dur); out[i0:i0 + L] += amp * (np.sin(2 * np.pi * f * tt) + 0.25 * np.sign(np.sin(2 * np.pi * f * tt))) * np.minimum(1, tt / 0.01) * np.exp(-tt * 3)
    def pizz(st, f, amp=0.12):
        i0, L, tt = seg(st, 0.5); out[i0:i0 + L] += amp * (np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(4 * np.pi * f * tt)) * np.exp(-tt * 9)
    def pad(st, fs, dur, amp):
        i0, L, tt = seg(st, dur)
        out[i0:i0 + L] += amp * sum(np.sin(2 * np.pi * f * d_ * tt) for f in fs for d_ in (0.997, 1.003)) / (2 * len(fs)) * np.minimum(1, tt / 0.6) * np.minimum(1, (dur - tt) / 0.6)
    # wind bed
    i0, L, tt = seg(0, TOTAL)
    wind = np.convolve(np.random.randn(L), np.ones(60) / 60, mode="same")
    out[i0:i0 + L] += 0.25 * wind * (0.6 + 0.4 * np.sin(2 * np.pi * 0.25 * tt))
    # calm intro: music box chimes
    for k, f in enumerate([1318.5, 1567.98, 1975.5, 1567.98, 1318.5, 1174.66]): bell(0.15 + k * 0.25, f, 0.07, 2.5)
    pad(0, [329.63, 392.0, 493.88], T_CALM + 0.2, 0.1)
    # record scratch
    i0, L, tt = seg(T_CALM, 0.35); out[i0:i0 + L] *= 0.15
    out[i0:i0 + L] += 0.35 * np.sin(2 * np.pi * np.cumsum(300 + 900 * np.sin(np.pi * tt / 0.35) ** 2) / SR) * np.exp(-tt * 3)
    kick(T_TWIST, 0.9); snare(T_TWIST, 0.4)
    for j, f in enumerate([1046.5, 1318.5, 1568.0]): bell(T_TWIST + j * 0.04, f, 0.08)
    # walk groove with sleigh bells
    roots = [130.81, 110.0, 174.61, 196.0]
    melody = [783.99, 659.25, 783.99, 880.0, 783.99, 659.25, 587.33, 659.25]
    b = 0
    while T_GO + b * BEAT < T_DROP - 0.01:
        st = T_GO + b * BEAT
        if b % 2 == 0: kick(st, 0.55)
        else: snare(st, 0.22)
        sleigh(st, 0.1); sleigh(st + BEAT / 2, 0.06)
        bass(st, roots[(b // 2) % 4], BEAT * 0.9)
        pizz(st, melody[b % 8], 0.11)
        b += 1
    # riser
    i0, L, tt = seg(T_DROP - 1.0, 1.0); out[i0:i0 + L] += 0.22 * np.random.randn(L) * (tt / 1.0) ** 2
    for k in range(16): snare(T_DROP - 1.0 + k / 16, 0.08 + 0.2 * k / 16)
    # drop: festive dance
    chords = [[261.63, 329.63, 392.0], [220.0, 261.63, 329.63], [174.61, 220.0, 261.63], [196.0, 246.94, 293.66]]
    hook = [1046.5, 1174.66, 1318.5, 1567.98, 1318.5, 1174.66, 1046.5, 783.99]
    for b in range(DANCE_BEATS):
        st = T_DROP + b * BEAT; ch = chords[(b // 2) % 4]
        kick(st, 0.85 if b == 0 else 0.7)
        if b % 2: snare(st, 0.32)
        sleigh(st, 0.12); sleigh(st + BEAT / 2, 0.09); sleigh(st + BEAT / 4, 0.05); sleigh(st + 3 * BEAT / 4, 0.05)
        bass(st, ch[0] / 2, BEAT * 0.8, 0.4)
        for f in ch: pizz(st + BEAT / 2, f * 2, 0.05)
        bell(st, hook[b % 8], 0.07, 4)
    for bb in (4, 5):
        i0, L, tt = seg(T_DROP + bb * BEAT, BEAT); out[i0:i0 + L] += 0.12 * np.convolve(np.random.randn(L), np.ones(8) / 8, mode="same") * np.sin(np.pi * tt / BEAT)
    for bb in (8, 9, 12, 13):
        i0, L, tt = seg(T_DROP + bb * BEAT, 0.4); out[i0:i0 + L] += 0.2 * np.sin(2 * np.pi * np.cumsum(250 + 700 * tt) / SR) * np.exp(-tt * 5)
    # ending: super jump whistle, snow PLOP, wiggle boings, tada
    i0, L, tt = seg(T_END, 1.1); out[i0:i0 + L] += 0.18 * np.sin(2 * np.pi * np.cumsum(500 + 900 * np.sin(np.pi * tt / 1.1)) / SR)
    i0, L, tt = seg(T_END + 1.1, 0.35)
    out[i0:i0 + L] += 0.5 * np.convolve(np.random.randn(L), np.ones(30) / 30, mode="same") * np.exp(-tt * 9) * 4
    out[i0:i0 + L] += 0.35 * np.sin(2 * np.pi * np.cumsum(300 * np.exp(-tt * 10) + 70) / SR) * np.exp(-tt * 10)
    for k in range(4):
        i0, L, tt = seg(T_END + 1.35 + k * 0.14, 0.12); out[i0:i0 + L] += 0.12 * np.sin(2 * np.pi * np.cumsum(400 + 300 * np.sin(tt * 60)) / SR) * np.exp(-tt * 15)
    for j, f in enumerate([523.25, 659.25, 783.99, 1046.5]): bell(T_END + 1.9 + j * 0.07, f, 0.11)
    for b in range(4):
        st = T_END + 1.9 + b * BEAT; kick(st, 0.5); sleigh(st, 0.1); sleigh(st + BEAT / 2, 0.07)
    out = out[:int(TOTAL * SR)]
    t = np.arange(len(out)) / SR; out *= np.clip((TOTAL - t) / 0.6, 0, 1)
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
        ims = [frame(t).resize((216, 384)) for t in ts]
        c = Image.new("RGB", (216 * len(ims), 384), "white")
        for i, im in enumerate(ims): c.paste(im, (i * 216, 0))
        c.save(os.path.join(HERE, "winter_prev.jpg")); sys.exit()
    wav = os.path.join(HERE, "winter_audio.wav"); make_audio(wav)
    nf = int(TOTAL * FPS); nproc = 4; step = (nf + nproc - 1) // nproc
    tmp = os.path.join(HERE, "chunks_w"); os.makedirs(tmp, exist_ok=True)
    jobs = [(k * step, min(nf, (k + 1) * step), os.path.join(tmp, f"c{k}.mp4")) for k in range(nproc)]
    with Pool(nproc) as pool: parts = pool.map(render_chunk, jobs)
    lst = os.path.join(tmp, "list.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    mp4 = os.path.join(OUT, "shorts_winter_walk.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", wav, "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4], check=True)
    print("done", mp4, TOTAL)
