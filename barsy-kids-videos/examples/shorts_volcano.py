"""Shorts 9:16 ~27 s: VOLCANO COLORS! — Barsy's science volcano on the kitchen table. He pours a magic bottle in,
"Say the color!" ... WHOOSH, the volcano erupts RED foam, then BLUE, YELLOW, GREEN, PURPLE. Then Papa: "My turn!" — he
pours the giant RAINBOW jug in... rumble... BOOM! a rainbow fountain splats right on Papa's face. "Which color do YOU like?"
Original idea. HOOK (first 2 s): frame 0 = close-up of the rainbow foam flying at Papa's face, SPLAT at 0.35 s + shake."""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1080, 1920
FLOOR = 1760
TY = 1480                                   # table top
VX, CY = 540, TY - 300                      # volcano crater
BX, KS = 230, 1.05
PX, PS = 850, 1.12
HOOK = 2.3
C0 = 4.4; GAP = 2.4
COLS = [(232, 52, 52), (45, 110, 230), (250, 205, 30), (60, 185, 80), (150, 75, 200)]
NAMES = ["RED!", "BLUE!", "YELLOW!", "GREEN!", "PURPLE!"]
BOTX = [175, 220, 265, 310, 355]
ZB, ZX, ZY = 1.22, 540, 1180            # base camera
def scr(x, y): return ((x - (ZX - W / ZB / 2)) * ZB, (y - (ZY - H / ZB / 2)) * ZB)
RAINB = [(232, 52, 52), (250, 140, 30), (250, 205, 30), (60, 185, 80), (45, 110, 230), (150, 75, 200)]
PT = C0 + 5 * GAP + 0.1                     # Papa: "My turn!"
RUMBLE = PT + 1.2
BIG = RUMBLE + 1.4                          # rainbow splat on Papa's face
ASK = BIG + 2.8; ASK_LEN = 2.4
SUBT = ASK + ASK_LEN; TOTAL = SUBT + 3.8

def pour_t(i): return C0 + i * GAP
def erupt_t(i): return pour_t(i) + 0.95

# ---------------- audio ----------------
def color_word(i):
    vs = [[(0, "e"), (1, "e")], [(0, "u"), (1, "u")], [(0, "e"), (1, "o")], [(0, "i"), (1, "i")], [(0, "u"), (1, "a")]][i]
    return K.word(vs, [(0, 500 + 25 * i), (1, 560 + 25 * i)], 0.4, 0.5, 11 + i)
def whoa(): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, 3)
def papa_ho(n=3):
    return np.concatenate([np.concatenate([K.word([(0, "o"), (1, "o")], [(0, 230), (1, 200)], 0.2, 0.5, 9 + k), np.zeros(int(0.08 * K.SR))]) for k in range(n)])
def rumble(dur, amp=0.5):
    n = int(dur * K.SR); tt = np.arange(n) / K.SR
    rng = np.random.default_rng(5); noise = np.convolve(rng.standard_normal(n), np.ones(80) / 80, "same")
    return (amp * (0.6 * np.sin(2 * np.pi * 48 * tt) + 2.5 * noise) * np.minimum(1, tt / max(dur, 1e-3) * 1.5)).astype(np.float32)

def build_audio(path):
    mix = B.Mixer(TOTAL)
    S.hit(mix, 0.0, 0.8); mix.add(0.0, S.whoosh(0.35, 0.5, True)); mix.add(0.35, S.splat(0.9)); mix.thud(0.35, 0.8)
    mix.add(0.55, whoa(), 1.0, mouth="papa"); mix.add(1.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    K.groove(mix, 0.8, HOOK, 0.5, ["C"], "bouncy", 0.6)
    K.groove(mix, HOOK, PT, 0.5, ["C", "Am", "F", "G"], "bouncy", 0.7)
    mix.add(HOOK + 0.2, B.word_hey(), 0.8, mouth="kid")
    for i in range(5):
        mix.pop(pour_t(i) + 0.1, 0.4); mix.add(pour_t(i) + 0.45, S.splash(0.4, 0.25, seed=i))
        mix.add(erupt_t(i) - 0.05, S.whoosh(0.5, 0.45, True, seed=i)); mix.poof(erupt_t(i), 0.6)
        mix.chime(erupt_t(i) + 0.1, [(523.25, 659.25), (587.33, 739.99), (659.25, 783.99), (698.46, 880.0), (783.99, 987.77)][i], 0.1)
        mix.add(erupt_t(i) + 0.25, color_word(i), 1.0, mouth="kid")
    mix.add(PT + 0.1, K.word([(0, "a"), (1, "i")], [(0, 200), (1, 260)], 0.5, 0.55, 21), 0.9, mouth="papa")
    mix.add(RUMBLE, rumble(BIG - RUMBLE, 0.35)); mix.riser(RUMBLE, BIG - RUMBLE, 0.25)
    mix.add(BIG - 0.4, S.whoosh(0.4, 0.6, True)); mix.add(BIG, S.splat(0.9)); mix.thud(BIG, 0.9); mix.gong(BIG + 0.05, 0.25)
    mix.add(BIG + 0.2, whoa(), 1.0, mouth="papa"); mix.add(BIG + 1.1, papa_ho(3), 0.8, mouth="papa"); mix.add(BIG + 1.3, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    K.groove(mix, BIG + 0.5, SUBT, 0.5, ["F", "G", "C"], "bouncy", 0.6)
    mix.add(ASK + 0.3, B.word_wow(), 0.8, mouth="kid")
    K.groove(mix, SUBT, TOTAL, 0.5, ["F", "G", "C"], "bouncy", 0.6); S.short_sub_sfx(mix, SUBT)
    return mix.save(path)

MOUTH = {}

# ---------------- drawing ----------------
def lighter(c, k=0.45): return tuple(int(v + (255 - v) * k) for v in c)
def bottle(d, x, y, col, s=1.0, rot=0.0, empty=False):
    """bottle with its base centre at (x, y), rot in degrees (positive tips the mouth to the right)."""
    a = math.radians(rot); ca, sa = math.cos(a), math.sin(a)
    def P(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    body = [P(-34, 0), P(34, 0), P(34, -60), P(14, -80), P(14, -110), P(-14, -110), P(-14, -80), P(-34, -60)]
    d.polygon(body, fill=(235, 245, 255), outline=OUTL)
    if not empty: d.polygon([P(-30, -4), P(30, -4), P(30, -52), P(-30, -52)], fill=col)
    d.line(body + [body[0]], fill=OUTL, width=max(3, int(5 * s)))
    d.polygon([P(-17, -110), P(17, -110), P(17, -124), P(-17, -124)], fill=(150, 100, 60), outline=OUTL)
    return P(0, -118)
def jug(d, x, y, s=1.0, rot=0.0):
    a = math.radians(rot); ca, sa = math.cos(a), math.sin(a)
    def P(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    body = [P(-60, 0), P(60, 0), P(60, -110), P(26, -140), P(26, -175), P(-26, -175), P(-26, -140), P(-60, -110)]
    d.polygon(body, fill=(235, 245, 255))
    for k, c in enumerate(RAINB): d.polygon([P(-56, -4 - k * 17), P(56, -4 - k * 17), P(56, -21 - k * 17), P(-56, -21 - k * 17)], fill=c)
    d.line(body + [body[0]], fill=OUTL, width=max(4, int(7 * s)))
    return P(0, -180)
def volcano(d, x, cy, shake=0.0, lava=None, lava_u=0.0):
    x = x + shake
    d.polygon([(x - 230, TY), (x - 62, cy), (x + 62, cy), (x + 230, TY)], fill=(150, 95, 55), outline=OUTL)
    d.line([(x - 230, TY), (x - 62, cy), (x + 62, cy), (x + 230, TY)], fill=OUTL, width=7)
    for (a, b) in ((-150, -80), (40, 120)): d.line([(x + a, TY - 40), (x + a * 0.55, TY - 160)], fill=(120, 75, 40), width=10)
    if lava is not None:
        k = clamp(lava_u / 0.8)
        for (dx, ln, w) in ((-40, 0.75, 34), (8, 1.0, 40), (46, 0.6, 30)):
            sx = x + dx; L = (TY - cy - 20) * ln * k
            ex = sx + (dx * 2.2) * (L / (TY - cy)); d.line([(sx, cy + 6), (ex, cy + 6 + L)], fill=lava, width=w)
            d.ellipse([ex - w * 0.6, cy + L - w * 0.5, ex + w * 0.6, cy + L + w * 0.7], fill=lava)
        d.ellipse([x - 66, cy - 18, x + 66, cy + 22], fill=lava, outline=OUTL, width=5)
    else: d.ellipse([x - 66, cy - 18, x + 66, cy + 22], fill=(90, 55, 30), outline=OUTL, width=5)
def fountain(d, x, y, u, col, h=520):
    """foam column out of the crater, u = time since eruption."""
    if u < 0 or u > 1.5: return
    hg = h * math.sin(math.pi * min(u / 1.3, 1.0) * 0.5 + (0 if u < 0.65 else 0)) * (1 if u < 1.0 else max(0, 1 - (u - 1.0) / 0.5))
    n = 11
    for j in range(n):
        f = j / (n - 1); yy = y - hg * f; xx = x + 26 * math.sin(j * 1.7 + u * 9) * f
        r = 46 + 10 * math.sin(j * 2.1 + u * 7) + 18 * f
        d.ellipse([xx - r - 5, yy - r - 5, xx + r + 5, yy + r + 5], fill=OUTL)
    for j in range(n):
        f = j / (n - 1); yy = y - hg * f; xx = x + 26 * math.sin(j * 1.7 + u * 9) * f
        r = 46 + 10 * math.sin(j * 2.1 + u * 7) + 18 * f
        d.ellipse([xx - r, yy - r, xx + r, yy + r], fill=col)
        d.ellipse([xx - r * 0.5, yy - r * 0.6, xx - r * 0.05, yy - r * 0.15], fill=lighter(col))
    S.drops(d, x, y - hg, u, 20, seed=int(col[0]), spread=1.5, col=col)
def face_splots(d, hx, hy, s, k=1.0):
    for n, (dx, dy, r) in enumerate(((-120, -100, 46), (0, -140, 50), (120, -96, 44), (-140, 40, 42), (136, 50, 44), (0, 104, 40), (-50, 4, 26), (54, 0, 24))):
        c = RAINB[n % 6]; rr = r * s * k
        d.ellipse([hx + dx * s - rr - 4, hy + dy * s - rr - 4, hx + dx * s + rr + 4, hy + dy * s + rr + 4], fill=OUTL)
        d.ellipse([hx + dx * s - rr, hy + dy * s - rr, hx + dx * s + rr, hy + dy * s + rr], fill=c)
        d.ellipse([hx + dx * s - rr * 0.5, hy + dy * s - rr * 0.6, hx + dx * s - rr * 0.1, hy + dy * s - rr * 0.2], fill=lighter(c))
def table(d):
    d.rectangle([60, TY, 1020, TY + 34], fill=(200, 140, 90), outline=OUTL, width=6)
    for k in range(12):
        x0 = 80 + k * 77; d.rectangle([x0, TY + 34, x0 + 77, TY + 140], fill=(232, 52, 52) if k % 2 == 0 else (255, 255, 255))
    d.rectangle([80, TY + 34, 1004, TY + 140], outline=OUTL, width=6)
    for x in (130, 950): d.rectangle([x - 18, TY + 140, x + 18, FLOOR + 40], fill=(170, 115, 70), outline=OUTL, width=5)

def make_bg():
    img = B.gradient(W, H, (255, 236, 200), (255, 214, 170)); d = ImageDraw.Draw(img)
    for x in range(0, W, 120): d.line([(x, 0), (x, 1180)], fill=(250, 224, 185), width=40)
    d.rectangle([0, 1180, W, H], fill=(210, 170, 120)); d.line([(0, 1180), (W, 1180)], fill=OUTL, width=6)
    for k in range(9): d.line([(0, 1180 + k * 90), (W, 1180 + k * 90)], fill=(190, 150, 105), width=4)
    # window
    d.rounded_rectangle([600, 360, 960, 760], 20, fill=(150, 215, 255), outline=OUTL, width=10)
    K.cloud(d, 720, 470, 0.35); d.line([(780, 360), (780, 760)], fill=OUTL, width=10); d.line([(600, 560), (960, 560)], fill=OUTL, width=10)
    return img
BG = make_bg()

def frame(t):
    km = B.mouth_at(MOUTH.get("kid"), t); pm = B.mouth_at(MOUTH.get("papa"), t)
    hook = t < HOOK
    tt = (BIG - 0.35 + t) if hook else t
    img = BG.copy(); d = ImageDraw.Draw(img)
    # characters (behind table)
    ki = next((i for i in range(5) if pour_t(i) - 0.1 <= tt < erupt_t(i) + 0.2), None)
    kjump = 36 * abs(math.sin(tt * 7)) if (tt >= BIG + 1.0 or any(0.2 <= tt - erupt_t(i) < 0.8 for i in range(5))) else 0
    B.put(img, "kid", KS, BX, FLOOR - kjump, mirror=True, arm=150 if ki is not None else (130 if kjump else 30), arm_l=-130 if kjump else -30,
          mouth=km, laugh=kjump > 0 and km < 0.2, look=(18, -14) if tt < BIG else (22, 0)); d = ImageDraw.Draw(img)
    hdy = 0; lean = 0.0
    papa_kw = dict(arm=30, arm_l=-30, mouth=pm, look=(-18, -6))
    if PT <= tt < BIG: papa_kw.update(arm=150, look=(-20, 10)); lean = -6 * ease(clamp((tt - PT) / 0.5))
    if RUMBLE <= tt < BIG: papa_kw.update(brows=1, mouth=max(pm, 0.4), look=(-22, 16)); lean = -10
    if tt >= BIG:
        u = tt - BIG; hdy = -36 * math.exp(-u * 6) * math.cos(u * 30); lean = -10 * math.exp(-u * 3)
        papa_kw.update(brows=1 if u < 1.0 else 0, mouth=max(pm, 0.8 if u < 1.0 else 0), laugh=u >= 1.0 and pm < 0.2, arm=160, arm_l=-160, look=(0, 0))
    B.put(img, "papa", PS, PX, FLOOR - hdy, tilt=lean, **papa_kw); d = ImageDraw.Draw(img)
    phy = B.head_y(PS, FLOOR - hdy)
    if tt >= BIG: face_splots(d, PX - 6, phy, PS, min(1.0, 0.6 + (tt - BIG) * 4))
    table(d)
    # volcano + eruptions
    last = max([i for i in range(5) if tt >= erupt_t(i)], default=None)
    lava = COLS[last] if last is not None else None; lu = tt - erupt_t(last) if last is not None else 0
    shake = 8 * math.sin(tt * 70) * clamp((tt - RUMBLE) / 0.4) if RUMBLE <= tt < BIG else 0
    if tt >= BIG - 0.5: lava = RAINB[int(tt * 8) % 6]; lu = 1
    volcano(d, VX, CY, shake, lava, lu)
    for i in range(5): fountain(d, VX, CY, tt - erupt_t(i), COLS[i])
    # bottles
    for i in range(5):
        hx_, hy_ = BOTX[i], TY
        if tt < pour_t(i): bottle(d, hx_, hy_ - (14 * abs(math.sin(tt * 12)) if pour_t(i) - 0.6 < tt else 0), COLS[i], 0.85)
        elif tt < erupt_t(i) + 0.3:
            u = tt - pour_t(i); k = ease(clamp(u / 0.4)); back = ease(clamp((u - 0.95) / 0.3))
            x = hx_ + (VX - 80 - hx_) * k * (1 - back); y = hy_ + (CY - 190 - hy_) * k * (1 - back) - 120 * math.sin(math.pi * k) * (1 - back)
            rot = 120 * ease(clamp((u - 0.35) / 0.2)) * (1 - back)
            m = bottle(d, x, y, COLS[i], 0.85, rot, empty=u > 0.8)
            if 0.5 < u < 0.9:
                for j in range(6): yy = m[1] + (CY - m[1]) * j / 5; d.ellipse([m[0] + 14 * j / 5 - 11, yy - 11, m[0] + 14 * j / 5 + 11, yy + 11], fill=COLS[i])
        else: bottle(d, hx_, hy_, COLS[i], 0.85, 0, empty=True)
    # Papa's rainbow jug
    if PT <= tt < BIG + 0.3:
        u = tt - PT; k = ease(clamp(u / 0.6)); back = ease(clamp((tt - RUMBLE) / 0.4))
        x0, y0 = PX - 170, TY - 10
        x = x0 + (VX + 90 - x0) * k * (1 - back); y = y0 + (CY - 210 - y0) * k * (1 - back)
        rot = -110 * ease(clamp((u - 0.5) / 0.25)) * (1 - back)
        m = jug(d, x, y, 0.8, rot)
        if 0.75 < u < 1.2:
            for j in range(7): yy = m[1] + (CY - m[1]) * j / 6; d.ellipse([m[0] - 14, yy - 14, m[0] + 14, yy + 14], fill=RAINB[(j + int(tt * 10)) % 6])
    # rainbow blast to Papa's face
    if BIG - 0.45 <= tt < BIG + 0.5:
        p1 = clamp((tt - (BIG - 0.45)) / 0.45); p0 = clamp((tt - BIG) / 0.5)
        fx, fy = PX - 6, phy
        n = 26
        for pas in (0, 1):
            for j in range(n):
                p = p0 + (p1 - p0) * j / (n - 1)
                x = VX + (fx - VX) * p; y = CY + (fy - CY) * p - 420 * math.sin(math.pi * p) * (1 - 0.3 * p)
                r = 40 + 16 * p
                if pas == 0: d.ellipse([x - r - 5, y - r - 5, x + r + 5, y + r + 5], fill=OUTL)
                else: d.ellipse([x - r, y - r, x + r, y + r], fill=RAINB[(j + int(tt * 12)) % 6])
    if tt >= BIG:
        u = tt - BIG
        if u < 1.0:
            for c in range(6): S.drops(d, PX, phy - 60, u, 6, seed=c + 3, spread=1.4, col=RAINB[c])
        if u < 1.4:
            for j in range(5): aa = tt * 6 + j * 1.26; B.star(d, PX + 180 * math.cos(aa), phy - 230 + 26 * math.sin(aa), 18, (255, 220, 60))
    # --- camera + texts ---
    img = B.zoom(img, ZB, ZX, ZY); d = ImageDraw.Draw(img)
    if hook:
        fx, fy = scr((VX + PX) / 2 + 60, phy - 120)
        img = S.hook_cam(img, t, fx, fy, 1.4, 0.75, 0.6, (0.35,), 40); d = ImageDraw.Draw(img)
        if t < 0.35: S.stamp(d, (W / 2, 1640), "UH OH!", 150, (150, 75, 200), t + 0.1)
        else: B.rainbow_text(d, W / 2, 300, "SPLAT!", 190, pop(t - 0.35 + 0.05, 0.2))
        if t > 1.3: B.bubble(d, W / 2, 540, "Guess the colors!", (45, 110, 230), pop(t - 1.3, 0.25) * 0.9)
        return img
    if tt < C0:
        B.rainbow_text(d, W / 2, 230, "VOLCANO COLORS!", 104, pop(tt - HOOK, 0.3))
        B.bubble(d, W / 2, 420, "Say the color!", (45, 110, 230), pop(tt - HOOK - 0.4, 0.3))
    for i in range(5):
        if pour_t(i) + 0.3 <= tt < erupt_t(i):
            B.big_text(d, (W / 2, 260), "?", 260, COLS[i], pop(tt - pour_t(i) - 0.3, 0.2) * (1 + 0.06 * math.sin(tt * 14)))
        u = tt - erupt_t(i)
        if 0 <= u < GAP - 0.95 + 0.0 and tt < PT:
            B.big_text(d, (W / 2, 280), NAMES[i], 170, COLS[i], pop(u, 0.2))
    if tt < SUBT:
        for j in range(5):
            x = 70 + j * 56; done = j < (last + 1 if last is not None else 0)
            d.ellipse([x - 20, 70, x + 20, 110], fill=COLS[j] if done else (255, 255, 255), outline=OUTL, width=4)
    if PT <= tt < RUMBLE: B.bubble(d, W / 2, 300, "My turn! ALL the colors!", (150, 75, 200), pop(tt - PT, 0.3))
    if RUMBLE <= tt < BIG: B.big_text(d, (W / 2 + 8 * math.sin(tt * 60), 300), "RUMBLE...", 150, (150, 95, 55), pop(tt - RUMBLE, 0.3))
    if BIG <= tt < ASK:
        B.rainbow_text(d, W / 2, 290, "SPLAT!", 190, pop(tt - BIG, 0.2))
        B.bubble(d, W / 2, 500, "Rainbow Papa!", (150, 75, 200), pop(tt - BIG - 0.8, 0.3))
    if ASK <= tt < SUBT:
        te = tt - ASK
        B.big_text(d, (W / 2, 260), "Which color", 104, (45, 110, 230), pop(te, 0.3)); B.big_text(d, (W / 2, 380), "do YOU like?", 104, (45, 110, 230), pop(te, 0.3))
        for j, c in enumerate(COLS):
            sc = pop(te - 0.5 - j * 0.12, 0.25); r = 44 * sc
            x = 220 + j * 160; d.ellipse([x - r, 560 - r, x + r, 560 + r], fill=c, outline=OUTL, width=5)
    if tt >= SUBT: S.short_sub_end(img, d, W, H, tt - SUBT)
    return img

# ---------------- cover (1080x1920) ----------------
def thumbnail(path):
    path = os.path.join(os.path.dirname(path), "cover_shorts_volcano_colors.jpg")
    img = B.rays(W, H, (150, 210, 255), (90, 160, 250), 24, 300, 1100); d = ImageDraw.Draw(img)
    # volcano bottom-left, rainbow blast arcing into Papa's face
    cx, cy = 300, 1180
    d.polygon([(cx - 300, 1520), (cx - 80, cy), (cx + 80, cy), (cx + 300, 1520)], fill=(150, 95, 55), outline=OUTL)
    d.line([(cx - 300, 1520), (cx - 80, cy), (cx + 80, cy), (cx + 300, 1520)], fill=OUTL, width=9)
    hx, hy = 760, 1060
    for pas in (0, 1):
        for j in range(34):
            p = j / 33; x = cx + (hx - cx) * p; y = cy + (hy - cy) * p - 560 * math.sin(math.pi * p)
            r = 58 + 14 * math.sin(p * 9)
            if pas == 0: d.ellipse([x - r - 7, y - r - 7, x + r + 7, y + r + 7], fill=OUTL)
            else: d.ellipse([x - r, y - r, x + r, y + r], fill=RAINB[j % 6]); d.ellipse([x - r * 0.5, y - r * 0.6, x - r * 0.1, y - r * 0.2], fill=lighter(RAINB[j % 6]))
    d.ellipse([cx - 86, cy - 24, cx + 86, cy + 26], fill=(232, 52, 52), outline=OUTL, width=6)
    S.sticker(img, "papa", 1.45, 820, 2160, 16, arm=170, arm_l=-170, mouth=1.0, brows=1, look=(-10, -6), tilt=-6); d = ImageDraw.Draw(img)
    phy = B.head_y(1.45, 2160)
    face_splots(d, 812, phy, 1.45, 0.9)
    for c in range(6): S.drops(d, 800, phy - 120, 0.35, 6, seed=c + 3, spread=2.2, col=RAINB[c])
    S.sticker(img, "kid", 0.75, 150, 2010, 12, laugh=True, arm=160, arm_l=-150, mirror=True); d = ImageDraw.Draw(img)
    B.rainbow_text(d, W / 2, 150, "RAINBOW", 160, 1.0)
    B.big_text(d, (W / 2, 320), "VOLCANO!", 160, (232, 52, 52))
    B.bubble(d, 850, 860, "SPLAT!", (150, 75, 200), 1.2)
    img = B.cinematic(img, vignette=0.06); img.save(path, quality=93)
    img.resize((180, 320)).save(path.replace(".jpg", "_small.png"))

if __name__ == "__main__":
    print("TOTAL", TOTAL)
    K.main(sys.modules[__name__], "shorts_volcano_colors", (W, H), lufs=-15)
