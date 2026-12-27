"""Shorts 9:16 ~28 s: FUNNY FACE CHALLENGE! — Barsy makes a silly face, Papa copies it, "YOUR TURN!" (kids copy too):
PUFFY CHEEKS, TONGUE OUT, CROSS EYES, SURPRISED! Then Papa does his SUPER face (all at once) ... BOING! it's STUCK!
Froggy hops on his head, MWAH! — POP, Papa's face is back. "Which face was the funniest?" Original idea.
HOOK (first 2 s): frame 0 = giant close-up of Papa's crazy super face, BOING + shake at 0.35 s, "STUCK?!"."""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1080, 1920
FEET = 1890                                  # big faces
BX, KS = 300, 1.3
ZB, ZX, ZY = 1.18, 540, 1230              # base camera
def scr(x, y):
    x0 = min(max(ZX - W / ZB / 2, 0), W - W / ZB); y0 = min(max(ZY - H / ZB / 2, 0), H - H / ZB)
    return ((x - x0) * ZB, (y - y0) * ZB)
PX, PS = 775, 1.38
FRX, FRB, FRS = 540, 1890, 0.75              # Froggy at the bottom middle
HOOK = 2.3
R0 = 4.4; GAP = 3.4
FACES = ["puff", "tongue", "cross", "wow"]
NAMES = ["PUFFY CHEEKS!", "TONGUE OUT!", "CROSS EYES!", "SURPRISED!"]
FCOL = [(232, 52, 52), (240, 90, 150), (45, 110, 230), (150, 75, 200)]
SUP = R0 + 4 * GAP + 0.1                     # "Papa's SUPER face!"
STK = SUP + 1.0                              # BOING - stuck
FHOP = STK + 1.9                             # Froggy hops up
MWAH = FHOP + 0.6
POPB = MWAH + 0.5                            # face pops back
ASK = POPB + 1.6; ASK_LEN = 2.4
SUBT = ASK + ASK_LEN; TOTAL = SUBT + 3.8

def r_t(i): return R0 + i * GAP

# ---------------- audio ----------------
def whoa(): return K.word([(0, "o"), (0.5, "a"), (1, "a")], [(0, 220), (0.5, 330), (1, 260)], 0.6, 0.6, 3)
def papa_ho(n=3):
    return np.concatenate([np.concatenate([K.word([(0, "o"), (1, "o")], [(0, 230), (1, 200)], 0.2, 0.5, 9 + k), np.zeros(int(0.08 * K.SR))]) for k in range(n)])
def mmm(dur=0.8, f=180, amp=0.4):
    n = int(dur * K.SR); tt = np.arange(n) / K.SR
    env = np.minimum(1, tt / 0.05) * np.minimum(1, (dur - tt) / 0.1)
    return (amp * env * (np.sin(2 * np.pi * f * tt) + 0.4 * np.sin(4 * np.pi * f * tt) + 0.2 * np.sin(2 * np.pi * 5 * tt) * np.sin(2 * np.pi * f * tt))).astype(np.float32)
FACE_SFX = {
    "puff": lambda mix, t: (mix.add(t, S.whistle_slide(300, 700, 0.4, 0.3)), mix.pop(t + 0.42, 0.6)),
    "tongue": lambda mix, t: mix.add(t, K.word([(0, "e"), (1, "e")], [(0, 420), (1, 380)], 0.5, 0.5, 31)),
    "cross": lambda mix, t: (mix.add(t, S.whistle_slide(900, 1300, 0.2, 0.2)), mix.add(t + 0.22, S.whistle_slide(1300, 900, 0.2, 0.2))),
    "wow": lambda mix, t: mix.add(t, B.word_wow(), 1.0),
}

def build_audio(path):
    mix = B.Mixer(TOTAL)
    S.hit(mix, 0.0, 0.8); mix.add(0.0, mmm(0.35, 160, 0.35)); mix.boing(0.35, 0.8); mix.thud(0.35, 0.7); mix.add(0.4, S.honk(260, 0.4, 0.5))
    mix.add(1.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); K.groove(mix, 0.8, HOOK, 0.5, ["C"], "bouncy", 0.6)
    K.groove(mix, HOOK, SUP, 0.5, ["C", "G", "Am", "F"], "bouncy", 0.7)
    mix.add(HOOK + 0.2, B.word_hey(), 0.8, mouth="kid")
    for i, f in enumerate(FACES):
        t0 = r_t(i); FACE_SFX[f](mix, t0); mix.add(t0 + 1.2, S.squeak(0.4)); FACE_SFX[f](mix, t0 + 1.25)
        mix.chime(t0 + 1.9, [(523.25, 659.25), (587.33, 739.99), (659.25, 783.99), (698.46, 880.0)][i], 0.1)
        mix.clap(t0 + 2.0, 0.3); mix.clap(t0 + 2.4, 0.3); mix.clap(t0 + 2.8, 0.3)
    mix.riser(SUP, STK - SUP, 0.25); mix.add(SUP + 0.1, mmm(0.8, 170, 0.35), 1.0, mouth="papa")
    mix.boing(STK, 0.8); mix.thud(STK, 0.7); mix.add(STK + 0.05, S.honk(260, 0.4, 0.5)); mix.add(STK + 0.6, mmm(1.0, 200, 0.35), 1.0, mouth="papa")
    K.groove(mix, STK + 0.3, TOTAL, 0.5, ["F", "G", "C"], "bouncy", 0.6)
    mix.boing(FHOP, 0.4); mix.add(MWAH, K.word([(0, "u"), (1, "a")], [(0, 600), (1, 700)], 0.35, 0.5, 41)); mix.chime(MWAH + 0.1, (1046.5, 1318.5), 0.1)
    mix.pop(POPB, 0.8); mix.add(POPB + 0.15, papa_ho(3), 0.8, mouth="papa"); mix.add(POPB + 0.3, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    mix.add(ASK + 0.3, B.word_wow(), 0.8, mouth="kid"); S.short_sub_sfx(mix, SUBT)
    return mix.save(path)

MOUTH = {}

# ---------------- face overlays ----------------
def L2C(x0, feet, s, lx, ly): return x0 - B.LW * s / 2 + lx * s, feet - B.LH * s + ly * s
def cross_eyes(d, x0, feet, s, off=18):
    for ex, sg in ((282, 1), (418, -1)):
        def E(a, b, c, e, **kw):
            p = L2C(x0, feet, s, a, b); q = L2C(x0, feet, s, c, e)
            if "width" in kw: kw["width"] = max(2, int(kw["width"] * s))
            d.ellipse([p[0], p[1], q[0], q[1]], **kw)
        E(ex - 40, 318, ex + 40, 418, fill=(255, 255, 255), outline=OUTL, width=5)
        lx, ly = sg * off, 8
        E(ex - 26 + lx, 340 + ly, ex + 26 + lx, 404 + ly, fill=(120, 160, 110))
        E(ex - 16 + lx, 354 + ly, ex + 16 + lx, 400 + ly, fill=(35, 40, 55))
        E(ex + 2 + lx, 356 + ly, ex + 18 + lx, 372 + ly, fill=(255, 255, 255))
def tongue(d, x0, feet, s, wig=0.0):
    a = L2C(x0, feet, s, 350 - 34 + wig, 488); b = L2C(x0, feet, s, 350 + 34 + wig, 590)
    d.rounded_rectangle([a[0], a[1], b[0], b[1]], radius=int(34 * s), fill=(255, 110, 140), outline=OUTL, width=max(3, int(6 * s)))
    p = L2C(x0, feet, s, 350 + wig, 500); q = L2C(x0, feet, s, 350 + wig, 560)
    d.line([p, q], fill=(220, 70, 110), width=max(3, int(6 * s)))
    m0 = L2C(x0, feet, s, 300, 474); m1 = L2C(x0, feet, s, 400, 500)
    d.chord([m0[0], m0[1], m1[0], m1[1]], 0, 180, fill=(120, 40, 60), outline=OUTL, width=max(3, int(5 * s)))
    a2 = L2C(x0, feet, s, 350 - 30 + wig, 488); b2 = L2C(x0, feet, s, 350 + 30 + wig, 520)
    d.rectangle([a2[0], a2[1], b2[0], b2[1]], fill=(255, 110, 140))
def cheeks(d, x0, feet, s, k=1.0):
    for cx in (258, 442):
        a = L2C(x0, feet, s, cx - 66 * k, 470 - 58 * k); b = L2C(x0, feet, s, cx + 66 * k, 470 + 62 * k)
        d.ellipse([a[0], a[1], b[0], b[1]], fill=(244, 244, 248), outline=OUTL, width=max(3, int(6 * s)))
        a = L2C(x0, feet, s, cx - 36, 470); b = L2C(x0, feet, s, cx + 36, 506)
        d.ellipse([a[0], a[1], b[0], b[1]], fill=(255, 175, 190))
        a = L2C(x0, feet, s, cx - 40, 430); b = L2C(x0, feet, s, cx - 14, 452)
        d.ellipse([a[0], a[1], b[0], b[1]], fill=(255, 255, 255))
def heart(d, x, y, r, col=(240, 70, 120)):
    d.ellipse([x - r - 4, y - r - 4, x + 4, y + 4 + 0 * r], fill=OUTL); d.ellipse([x - 4, y - r - 4, x + r + 4, y + 4], fill=OUTL)
    d.polygon([(x - r - 4, y - r * 0.35), (x + r + 4, y - r * 0.35), (x, y + r * 1.25 + 6)], fill=OUTL)
    d.ellipse([x - r, y - r, x, y], fill=col); d.ellipse([x, y - r, x + r, y], fill=col)
    d.polygon([(x - r, y - r * 0.4), (x + r, y - r * 0.4), (x, y + r * 1.2)], fill=col)

def draw_face(img, kind, s, x, feet, face, mirror=False, **kw):
    """put a character with a silly face (face None = normal)."""
    kw = dict(kw)
    if face == "puff": kw.update(puff=True, mouth=0)
    elif face == "tongue": kw.update(mouth=0, eyes="half")
    elif face == "cross": kw.update(mouth=0.3)
    elif face == "wow": kw.update(mouth=1.0, brows=1, look=(0, -10))
    elif face == "super": kw.update(puff=True, mouth=0, brows=1)
    B.put(img, kind, s, x, feet, mirror=mirror, **kw); d = ImageDraw.Draw(img)
    wig = 10 * math.sin(kw.get("_t", 0) * 18)
    if face in ("puff", "super"): cheeks(d, x, feet, s)
    if face in ("cross", "super"): cross_eyes(d, x, feet, s, 18)
    if face in ("tongue", "super"): tongue(d, x, feet, s, wig)
    return d

def make_bg():
    img = B.rays(W, H, (255, 236, 120), (255, 205, 80), 26, W / 2, 1250); d = ImageDraw.Draw(img)
    # stage curtains
    for side in (0, 1):
        for k in range(4):
            x0 = (k * 40) if side == 0 else (W - 160 + k * 40)
            d.rectangle([x0, 0, x0 + 40, H], fill=(210, 40, 60) if k % 2 == 0 else (180, 30, 50))
        d.line([(160, 0), (160, H)] if side == 0 else [(W - 160, 0), (W - 160, H)], fill=OUTL, width=6)
    d.rectangle([0, 0, W, 70], fill=(180, 30, 50)); d.line([(0, 70), (W, 70)], fill=OUTL, width=6)
    for k in range(14): d.ellipse([k * 80 - 10, 40, k * 80 + 70, 110], fill=(210, 40, 60), outline=OUTL, width=4)
    return img
BG = make_bg()

def frame(t):
    km = B.mouth_at(MOUTH.get("kid"), t); pm = B.mouth_at(MOUTH.get("papa"), t)
    hook = t < HOOK
    tt = (STK - 0.35 + t) if hook else t
    img = BG.copy(); d = ImageDraw.Draw(img)
    ri = next((i for i in range(4) if r_t(i) <= tt < r_t(i) + GAP - 0.2), None)
    # Papa
    pface = None
    if ri is not None and r_t(ri) + 1.2 <= tt < r_t(ri) + 2.9: pface = FACES[ri]
    if SUP + 0.3 <= tt < POPB: pface = "super"
    hdy = 0; tilt = 0.0
    kwp = dict(arm=30, arm_l=-30, mouth=pm, look=(-16, 0))
    if pface and pface != "super": kwp.update(arm=150, arm_l=-150)
    if tt >= STK and tt < POPB:
        u = tt - STK; hdy = -30 * math.exp(-u * 6) * math.cos(u * 30)
        tilt = 8 * math.sin(u * 9) * (1 if u > 0.5 else 0)
        kwp.update(arm=165 + 10 * math.sin(u * 12), arm_l=-165 - 10 * math.sin(u * 12))
    if tt >= POPB:
        u = tt - POPB; hdy = -40 * math.exp(-u * 5) * math.cos(u * 26)
        kwp.update(laugh=pm < 0.2, mouth=pm, arm=150, arm_l=-150)
    if tilt: B.put(img, "papa", PS, PX, FEET - hdy, tilt=tilt, puff=True, mouth=0, brows=1, **{k: v for k, v in kwp.items() if k not in ("mouth",)}); d = ImageDraw.Draw(img); cheeks(d, PX, FEET - hdy, PS); cross_eyes(d, PX, FEET - hdy, PS, 18); tongue(d, PX, FEET - hdy, PS, 0)
    else: d = draw_face(img, "papa", PS, PX, FEET - hdy, pface, **kwp)
    phy = B.head_y(PS, FEET - hdy)
    # Barsy
    kface = FACES[ri] if ri is not None and tt < r_t(ri) + 2.9 else None
    kjump = 0
    if tt >= POPB: kjump = 40 * abs(math.sin(tt * 7))
    kwk = dict(arm=150 if kface else (130 if kjump else 30), arm_l=-150 if kface else (-130 if kjump else -30), mouth=km, laugh=kjump > 0 and km < 0.2, look=(16, 0), _t=tt)
    if STK <= tt < POPB: kwk.update(mouth=max(km, 0.5), brows=1, look=(20, -6), arm=120, arm_l=-60)
    if kface == "wow" or kface == "cross": kwk["mouth"] = max(km, 0.6 if kface == "wow" else 0.3)
    draw_face(img, "kid", KS, BX, FEET - kjump, kface, mirror=True, **{k: v for k, v in kwk.items() if k != "_t"})
    # Froggy
    fx, fb, frot = FRX, FRB, 0.0
    if FHOP <= tt:
        k = clamp((tt - FHOP) / 0.5); hx, hy = PX - 10, phy - 250
        if tt < POPB + 0.6: fx = FRX + (hx - FRX) * k; fb = FRB + (hy - FRB) * k - 300 * math.sin(math.pi * k)
        else:
            k2 = clamp((tt - POPB - 0.6) / 0.5); fx = hx + (FRX - hx) * k2; fb = hy + (FRB - hy) * k2 - 260 * math.sin(math.pi * k2)
        if MWAH <= tt < POPB + 0.6: frot = 18 * math.sin(clamp((tt - MWAH) / 0.3) * math.pi)
    elif STK <= tt: fb = FRB - 30 * abs(math.sin(tt * 8))
    K.frog(img, fx, fb, FRS, frot); d = ImageDraw.Draw(img)
    if MWAH <= tt < POPB + 1.2:
        u = tt - MWAH
        for j in range(4): heart(d, PX - 150 + j * 100, phy - 330 - u * 160 - (j % 2) * 40, 26 + 6 * math.sin(u * 8 + j))
    if POPB <= tt < POPB + 0.4:
        r = 120 + 500 * (tt - POPB)
        for j in range(12): a = j * math.pi / 6; d.line([(PX + r * 0.6 * math.cos(a), phy + r * 0.6 * math.sin(a)), (PX + r * math.cos(a), phy + r * math.sin(a))], fill=(255, 255, 255), width=12)
    if STK <= tt < STK + 1.2:
        for j in range(5): aa = tt * 6 + j * 1.26; B.star(d, PX + 220 * math.cos(aa), phy - 300 + 30 * math.sin(aa), 22, (255, 220, 60))
    # --- camera + texts ---
    img = B.zoom(img, ZB, ZX, ZY); d = ImageDraw.Draw(img)
    if hook:
        fx, fy = scr(PX, phy - 20)
        img = S.hook_cam(img, t, fx, fy, 1.45, 0.75, 0.6, (0.35,), 40); d = ImageDraw.Draw(img)
        if t < 0.35: S.stamp(d, (W / 2, 1620), "SUPER FACE!", 130, (150, 75, 200), t + 0.1)
        else: S.stamp(d, (W / 2, 330), "STUCK?!", 200, (232, 52, 52), t - 0.35 + 0.05)
        if t > 1.3: B.bubble(d, W / 2, 560, "Can YOU make funny faces?", (45, 110, 230), pop(t - 1.3, 0.25) * 0.85)
        return img
    if tt < R0:
        B.big_text(d, (W / 2, 250), "FUNNY FACE", 130, (232, 52, 52), pop(tt - HOOK, 0.3))
        B.big_text(d, (W / 2, 390), "CHALLENGE!", 130, (45, 110, 230), pop(tt - HOOK - 0.15, 0.3))
        B.bubble(d, W / 2, 570, "Copy the faces!", (150, 75, 200), pop(tt - HOOK - 0.5, 0.3))
    if ri is not None and tt < SUP:
        u = tt - r_t(ri)
        B.big_text(d, (W / 2, 250), NAMES[ri], 120, FCOL[ri], pop(u, 0.25))
        if 1.9 <= u < 3.2:
            B.big_text(d, (W / 2, 430), "YOUR TURN!", 130, (60, 185, 80), pop(u - 1.9, 0.25) * (1 + 0.05 * math.sin(tt * 10)))
            k = clamp((u - 1.9) / 1.2); d.rounded_rectangle([240, 540, 840, 580], 20, fill=(255, 255, 255), outline=OUTL, width=5)
            d.rounded_rectangle([244, 544, 244 + 592 * (1 - k), 576], 18, fill=(60, 185, 80))
        elif 0.6 <= u < 1.9: B.bubble(d, W / 2, 440, "Papa, can you?", (45, 110, 230), pop(u - 0.6, 0.25))
    if tt < SUBT:
        for j in range(4):
            x = 230 + j * 56; done = tt >= r_t(j) + 1.9
            d.ellipse([x - 20, 120, x + 20, 160], fill=FCOL[j] if done else (255, 255, 255), outline=OUTL, width=4)
    if SUP <= tt < STK: B.bubble(d, W / 2, 300, "Papa's SUPER face!", (150, 75, 200), pop(tt - SUP, 0.3))
    if STK <= tt < FHOP: B.big_text(d, (W / 2, 300), "BOING!", 170, (232, 52, 52), pop(tt - STK, 0.2)); B.bubble(d, W / 2, 500, "Oh no! It's STUCK!", (45, 110, 230), pop(tt - STK - 0.6, 0.3))
    if FHOP <= tt < POPB: B.bubble(d, W / 2, 300, "Froggy can help!", (60, 185, 80), pop(tt - FHOP, 0.3))
    if POPB <= tt < ASK: B.big_text(d, (W / 2, 300), "POP!", 200, (232, 52, 52), pop(tt - POPB, 0.2))
    if ASK <= tt < SUBT:
        te = tt - ASK
        B.big_text(d, (W / 2, 260), "Which face was", 96, (45, 110, 230), pop(te, 0.3)); B.big_text(d, (W / 2, 380), "the FUNNIEST?", 110, (232, 52, 52), pop(te, 0.3))
    if tt >= SUBT: S.short_sub_end(img, d, W, H, tt - SUBT)
    return img

# ---------------- cover (1080x1920) ----------------
def thumbnail(path):
    path = os.path.join(os.path.dirname(path), "cover_shorts_funny_face_challenge.jpg")
    img = B.rays(W, H, (255, 120, 170), (240, 60, 130), 26, W / 2, 1150); d = ImageDraw.Draw(img)
    ps, feet = 2.0, 2230
    L = B.char_layer("papa", ps, puff=True, mouth=0, brows=1, arm=30, arm_l=-30)
    from PIL import ImageFilter
    m = Image.fromarray(np.array(L)[:, :, 3]).filter(ImageFilter.MaxFilter(33))
    Wt = Image.new("RGBA", L.size, (255, 255, 255, 0)); Wt.putalpha(m)
    pos = (int(W / 2 + 40 - L.width / 2), int(feet - L.height)); img.paste(Wt, pos, Wt); img.paste(L, pos, L); d = ImageDraw.Draw(img)
    cheeks(d, W / 2 + 40, feet, ps); cross_eyes(d, W / 2 + 40, feet, ps, 28)
    for j in range(5): aa = j * 1.26 + 0.3; B.star(d, W / 2 + 40 + 330 * math.cos(aa) * 1.1, 860 + 60 * math.sin(aa), 34, (255, 230, 60)); tongue(d, W / 2 + 40, feet, ps, 0)
    S.sticker(img, "kid", 0.85, 170, 2080, 12, puff=True, mouth=0, mirror=True, arm=160, arm_l=-150); d = ImageDraw.Draw(img)
    cheeks(d, 170, 2080, 0.85); cross_eyes(d, 170, 2080, 0.85, 14)
    S.frog_sticker(img, 820, 830, 0.8, 12); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 140), "FUNNY FACE", 150, (255, 230, 60))
    B.big_text(d, (W / 2, 300), "CHALLENGE!", 150, (45, 110, 230))
    B.bubble(d, 300, 560, "STUCK?!", (232, 52, 52), 1.3)
    img = B.cinematic(img, vignette=0.06); img.save(path, quality=93)
    img.resize((180, 320)).save(path.replace(".jpg", "_small.png"))

if __name__ == "__main__":
    print("TOTAL", TOTAL)
    K.main(sys.modules[__name__], "shorts_funny_face_challenge", (W, H), lufs=-15)
