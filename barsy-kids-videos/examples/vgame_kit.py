"""vgame_kit: native 9:16 GAME Shorts (2026-12-19 redesign after the user said the cropped teasers were boring and
brought no subscribers).

Why: a Short made of a cropped 16:9 long-video clip shows tiny characters in a box, slow talk and a "watch the full
cartoon" card -> kids swipe away and never rewatch. Game Shorts keep them: full-screen, BIG characters with white
sticker outlines on a blurred backdrop of the long story's own set, a play-along game (guess / count) with the recorded
"your turn" + 3-2-1 countdown, a fake-out, a twist, a 2-second subscribe nudge, and an ending that runs straight back
into frame 0 so the Short LOOPS (rewatches are the #1 Shorts signal).

Formats (each ~25 s, all content stays above y=1560 where YouTube's UI sits):
    ShellGame  - "WHERE IS FROGGY?" 3 coloured containers (cup / bucket / book / duck-foam / box), round 1 fair
                 (Papa lifts the wrong one: OOPS!), round 2 FASTER: Froggy secretly sneaks onto Papa's head
                 mid-shuffle (clue for sharp-eyed kids), the cup holds the TWIST item, "On PAPA'S head!"
    ShadowGame - "WHO'S THAT?" big silhouette + 3 clue chips + countdown + colour reveal with name card, 3 rounds
                 (new friend / old friend / silly Papa), ends on round 1's silhouette (loop).
    SpinCount  - "HOW MANY SPINS?" Papa spins (layer squashed by |cos|), guess chips, count along slowly with big
                 numbers, SUPER FAST round, FLUMP + dizzy stars.

    G = ShellGame(bg=long.BG, ...); frame, build_audio, TOTAL, MOUTH = G.frame, G.build_audio, G.TOTAL, G.MOUTH
    K.main(sys.modules[__name__], "shorts_x", (W, H), lufs=-15);  covers: G.cover(path, t, words, cols)"""
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
import batch_kit as K
import show_kit as S
import story_kit as ST
B = K.B; OUTL = B.OUTL; ease, pop = K.ease, K.pop
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))

W, H = 1080, 1920
RED = (232, 52, 52); BLUE = (45, 110, 230); YEL = (255, 200, 40); GREEN = (60, 185, 80); PURP = (150, 75, 200)
ORANGE = (255, 140, 40); PINK = (240, 100, 160); WHITE = (255, 255, 255)
COLS = {"RED": RED, "BLUE": BLUE, "YELLOW": YEL, "GREEN": GREEN, "PURPLE": PURP, "ORANGE": ORANGE, "PINK": PINK}
FRIEND_S = 0.5                       # friend layers next to Papa 0.95

# ---------------- pictures ----------------
def stage_bg(src, cx=960, cy=540, zoom=1.0, blur=7, light=1.06):
    """blurred 9:16 backdrop cut from a long video's 1920x1080 set (depth of field hides the upscale)."""
    ch = 1080 / zoom; cw = ch * W / H
    x0 = min(max(cx - cw / 2, 0), 1920 - cw); y0 = min(max(cy - ch / 2, 0), 1080 - ch)
    im = src.convert("RGB").crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, H), Image.LANCZOS)
    im = im.filter(ImageFilter.GaussianBlur(blur)); im = ImageEnhance.Brightness(im).enhance(light)
    glow = Image.new("L", (W, H), 0); ImageDraw.Draw(glow).ellipse([-200, 380, W + 200, 1500], fill=90)
    im.paste((255, 250, 235), (0, 0), glow.filter(ImageFilter.GaussianBlur(160)))
    return im

def layer_of(kind, s, t=0.0, **kw):
    if kind == "frog": return B.frog_img(s, kw.get("rot", 0.0))
    if kind in ("papa", "kid"): return B.char_layer(kind, s, **kw)
    kw.pop("mirror", None); kw.pop("tilt", None)
    return getattr(S, kind + "_layer")(s, t, **kw)

def outline(L, w=8, col=(255, 255, 255)):
    a = np.array(L)[:, :, 3]
    m = Image.fromarray(a).filter(ImageFilter.MaxFilter(w * 2 + 1))
    O = Image.new("RGBA", (L.width + 0, L.height), col + (0,)); O.putalpha(m)
    O.alpha_composite(L); return O

def paste(img, L, x, feet, ol=8, mirror=False, rot=0.0, sx=1.0):
    """paste layer L so its bottom-centre sits at (x, feet); sx squashes the width (spins)."""
    if mirror: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    if abs(rot) > 0.5: L = L.rotate(rot, expand=True, resample=Image.BICUBIC)
    if ol: L = outline(L, ol)
    if abs(sx - 1) > 0.01: L = L.resize((max(2, int(L.width * sx)), L.height), Image.BICUBIC)
    img.paste(L, (int(x - L.width / 2), int(feet - L.height)), L)

def silhouette(L, col=(34, 30, 70)):
    a = np.array(L)[:, :, 3]; S2 = Image.new("RGBA", L.size, col + (0,)); S2.putalpha(Image.fromarray(a)); return S2

def spin_layer(L, ang):
    c = math.cos(ang); sx = max(0.08, abs(c))
    if c < 0: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    return L.resize((max(2, int(L.width * sx)), L.height), Image.BICUBIC)

def slam(d, xy, txt, sz, col, tt, rainbow=False):
    if tt < 0: return
    k = 1 + 0.18 * (1 - ease(clamp(tt / 0.12))) + 0.035 * math.sin(tt * 9) * (tt > 0.12)
    if rainbow: B.rainbow_text(d, xy[0], xy[1], txt, sz, k)
    else: B.big_text(d, xy, txt, sz, col, k)

def badge(d, x, y, n, tt, col=RED):
    s = pop(tt, 0.2)
    if s <= 0.05: return
    r = 95 * s; d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=OUTL, width=8)
    B.big_text(d, (x, y + 4), str(n), int(130 * s), WHITE, 1.0)

def chip(d, x, y, txt, col, s=1.0, sz=56, w=None, ok=None):
    if s <= 0.05: return
    f = B.font(int(sz * s)); bb = d.textbbox((x, y), txt, font=f, anchor="mm")
    hw = (w / 2 * s) if w else (bb[2] - bb[0]) / 2 + 34 * s
    fill = (255, 255, 255) if ok is None else ((210, 255, 210) if ok else (225, 225, 225))
    d.rounded_rectangle([x - hw, y - 52 * s, x + hw, y + 52 * s], radius=int(50 * s), fill=fill, outline=OUTL, width=max(3, int(7 * s)))
    d.text((x, y), txt, font=f, fill=col if ok is not False else (150, 150, 150), anchor="mm", stroke_width=max(2, int(5 * s)), stroke_fill=OUTL if ok is not False else (220, 220, 220))
    if ok: d.line([(x + hw - 60 * s, y), (x + hw - 40 * s, y + 24 * s), (x + hw - 6 * s, y - 30 * s)], fill=GREEN, width=max(5, int(14 * s)))

def sub_nudge(img, d, te, y=470, txt="Subscribe for more games!"):
    """2.2 s: text + our 3-D button pressed by Barsy's paw + confetti (does not stop the loop)."""
    B.big_text(d, (W / 2, y - 150), txt, 70, RED, pop(te, 0.3) * (1 + 0.04 * math.sin(te * 8)))
    press = clamp((te - 0.9) / 0.12) * (1 - clamp((te - 1.2) / 0.15))
    S.sub_button(d, W / 2, y, 0.95 * pop(te - 0.2, 0.3), press, te > 1.0)
    if 0.4 < te < 1.6:
        k = clamp((te - 0.4) / 0.45); px = W / 2 + 160 + 200 * (1 - k); py = y - 140 + 130 * k + 20 * press
        d.ellipse([px - 56, py - 56, px + 56, py + 56], fill=(250, 250, 252), outline=OUTL, width=6)
        for j in range(3): d.ellipse([px - 40 + j * 28, py - 4, px - 20 + j * 28, py + 18], fill=(255, 170, 190))
    if te > 1.0: K.confetti(d, W / 2, y - 20, te - 1.0, 40, seed=8, spread=1.4)

def speed(d, t, n=16, seed=3, y0=500, y1=1500):
    rnd = random.Random(seed + int(t * 8))
    for k in range(n):
        y = rnd.uniform(y0, y1); x = rnd.uniform(-100, W); L = rnd.uniform(120, 300)
        d.line([(x, y), (x + L, y)], fill=(255, 255, 255), width=6)

# ---------------- containers ----------------
def cont_draw(d, kind, x, base, s, col, tilt=0.0, t=0.0):
    """x = centre, base = bottom edge (rim) of an upside-down container."""
    ca, sa = math.cos(tilt), math.sin(tilt)
    def R(px, py): return (x + (px * ca - py * sa) * s, base + (px * sa + py * ca) * s)
    lw = max(4, int(7 * s)); dk = tuple(int(v * 0.72) for v in col); lt = tuple(min(255, int(v * 0.6 + 255 * 0.4)) for v in col)
    if kind in ("cup", "bucket", "box"):
        if kind == "box": pts = [R(-120, 0), R(120, 0), R(120, -230), R(-120, -230)]
        else: pts = [R(-125, 0), R(125, 0), R(92, -250), R(-92, -250)]
        d.polygon(pts, fill=col, outline=OUTL); d.line(pts + [pts[0]], fill=OUTL, width=lw)
        if kind == "cup":
            d.polygon([R(-125, 0), R(125, 0), R(120, -28), R(-120, -28)], fill=dk, outline=OUTL)
            for j, (px, py) in enumerate(((-60, -90), (0, -150), (60, -90), (-30, -200), (40, -205), (0, -70))):
                q = R(px, py); r = 15 * s; d.ellipse([q[0] - r, q[1] - r, q[0] + r, q[1] + r], fill=WHITE)
            q = R(0, -268); d.ellipse([q[0] - 30 * s, q[1] - 20 * s, q[0] + 30 * s, q[1] + 20 * s], fill=YEL, outline=OUTL, width=lw - 2)
        elif kind == "bucket":
            d.line([R(-112, -80), R(112, -80)], fill=YEL, width=max(6, int(26 * s)))
            d.polygon([R(-125, 0), R(125, 0), R(122, -22), R(-122, -22)], fill=dk, outline=OUTL)
            d.arc([R(-140, 0)[0], R(0, -60)[1], R(140, 0)[0], R(0, 120)[1]], 20, 160, fill=OUTL, width=lw)
        else:
            d.polygon([R(-130, -230), R(130, -230), R(130, -190), R(-130, -190)], fill=dk, outline=OUTL)
            d.line([R(0, 0), R(0, -230)], fill=YEL, width=max(6, int(30 * s)))
            q = R(0, -240); d.ellipse([q[0] - 50 * s, q[1] - 34 * s, q[0], q[1] + 4 * s], fill=YEL, outline=OUTL, width=lw - 2)
            d.ellipse([q[0], q[1] - 34 * s, q[0] + 50 * s, q[1] + 4 * s], fill=YEL, outline=OUTL, width=lw - 2)
    elif kind == "hat":                                  # a magician's top hat (brim on the table, band in col)
        br = [R(-150, 0), R(150, 0), R(150, -30), R(-150, -30)]
        d.polygon(br, fill=(45, 40, 60), outline=OUTL); d.line(br + [br[0]], fill=OUTL, width=lw)
        cr = [R(-100, -30), R(100, -30), R(110, -290), R(-110, -290)]
        d.polygon(cr, fill=(45, 40, 60), outline=OUTL); d.line(cr + [cr[0]], fill=OUTL, width=lw)
        d.polygon([R(-101, -40), R(101, -40), R(104, -110), R(-104, -110)], fill=col, outline=OUTL)
        for j, (px, py) in enumerate(((-60, -200), (40, -240), (10, -160))):
            q = R(px, py); r = 13 * s; d.polygon([(q[0], q[1] - r * 1.6), (q[0] + r * 0.5, q[1] - r * 0.5), (q[0] + r * 1.6, q[1]), (q[0] + r * 0.5, q[1] + r * 0.5),
                                                  (q[0], q[1] + r * 1.6), (q[0] - r * 0.5, q[1] + r * 0.5), (q[0] - r * 1.6, q[1]), (q[0] - r * 0.5, q[1] - r * 0.5)], fill=YEL)
        q = R(0, -290); d.ellipse([q[0] - 110 * s, q[1] - 22 * s, q[0] + 110 * s, q[1] + 22 * s], fill=(70, 64, 90), outline=OUTL, width=lw - 2)
    elif kind == "gumdrop":                              # a giant sugary gumdrop (dome) in col
        pts = [R(-135, 0), R(135, 0)] + [R(135 * math.cos(a), -40 - 230 * math.sin(a)) for a in [k * math.pi / 16 for k in range(0, 17)]]
        d.polygon(pts, fill=col, outline=OUTL); d.line(pts + [pts[0]], fill=OUTL, width=lw)
        q = R(-50, -200); d.ellipse([q[0] - 26 * s, q[1] - 18 * s, q[0] + 26 * s, q[1] + 18 * s], fill=lt)
        for j, (px, py) in enumerate(((-80, -60), (-20, -130), (50, -70), (90, -150), (10, -220), (-90, -150), (70, -30))):
            q = R(px, py); r = 7 * s; d.rectangle([q[0] - r, q[1] - r, q[0] + r, q[1] + r], fill=WHITE)
        d.polygon([R(-135, 0), R(135, 0), R(135, -24), R(-135, -24)], fill=dk, outline=OUTL)
    elif kind == "book":
        pts = [R(-115, 0), R(115, 0), R(115, -310), R(-115, -310)]
        d.polygon(pts, fill=col, outline=OUTL); d.line(pts + [pts[0]], fill=OUTL, width=lw)
        d.polygon([R(-115, 0), R(-82, 0), R(-82, -310), R(-115, -310)], fill=dk, outline=OUTL)
        for py in (-60, -250): d.line([R(-82, py), R(115, py)], fill=lt, width=max(4, int(12 * s)))
        q = R(16, -155); d.ellipse([q[0] - 46 * s, q[1] - 46 * s, q[0] + 46 * s, q[1] + 46 * s], fill=lt, outline=OUTL, width=lw - 2)
        B.big_text(d, q, "?", int(70 * s), dk, 1.0)
    elif kind == "foam":                                 # a bubble mountain with a coloured rubber duck on top
        rnd = random.Random(7)
        for k in range(16):
            a = rnd.uniform(0.05, 0.95) * math.pi; rr = rnd.uniform(0.3, 1.0)
            px = -150 * math.cos(a) * rr; py = -20 - 210 * math.sin(a) * rr; r = rnd.uniform(48, 74) * (1 + 0.04 * math.sin(t * 3 + k))
            q = R(px, py); d.ellipse([q[0] - r * s, q[1] - r * s, q[0] + r * s, q[1] + r * s], fill=(250, 252, 255) if k % 3 else (225, 238, 252), outline=(180, 205, 235), width=max(2, int(4 * s)))
        q = R(0, -250)
        d.ellipse([q[0] - 62 * s, q[1] - 30 * s, q[0] + 62 * s, q[1] + 36 * s], fill=col, outline=OUTL, width=lw - 2)
        d.ellipse([q[0] + 0 * s, q[1] - 96 * s, q[0] + 70 * s, q[1] - 26 * s], fill=col, outline=OUTL, width=lw - 2)
        d.polygon([(q[0] + 62 * s, q[1] - 64 * s), (q[0] + 100 * s, q[1] - 56 * s), (q[0] + 62 * s, q[1] - 46 * s)], fill=ORANGE, outline=OUTL)
        d.ellipse([q[0] + 34 * s, q[1] - 74 * s, q[0] + 46 * s, q[1] - 62 * s], fill=OUTL)

def table(img, d, y, cols=((232, 52, 52), (255, 255, 255)), t=0.0):
    d.rounded_rectangle([-20, y - 26, W + 20, y + 14], radius=14, fill=(255, 255, 255), outline=OUTL, width=6)
    c = 70
    for i in range(0, W // c + 1):
        for j in range(4):
            d.rectangle([i * c, y + 14 + j * c, i * c + c, y + 14 + j * c + c], fill=cols[(i + j) % 2])
    d.line([(0, y + 14), (W, y + 14)], fill=OUTL, width=5)
    for i in range(0, W, 60): d.pieslice([i, y + 14 + 4 * c - 30, i + 60, y + 14 + 4 * c + 30], 0, 180, fill=cols[0], outline=OUTL, width=3)


# ============================ SHELL GAME ============================
class ShellGame:
    X = [230, 540, 850]; TY = 1380; CS = 1.0; LH = 230        # container x, table top, container scale, lift height
    HX, PXX = 285, 795                                         # host (kid) x, Papa x; both stand behind the table
    def __init__(self, bg, title=("WHERE IS", "FROGGY?"), kind="cup", cols=("RED", "BLUE", "YELLOW"), host="kid", friend=None,
                 friend_s=FRIEND_S, twist=None, twist_word="WHAT?!", twist_sfx=None, oops=None, oops_word="OOPS! EMPTY!",
                 table_cols=((232, 52, 52), (255, 255, 255)), chords=("C", "G", "Am", "F"), hider="frog", hider_s=0.62,
                 hider_word="RIBBIT!", round2_title="FASTER!", end_title=("Play", "again?"), loop_word=None):
        self.BG = bg; self.title = title; self.kind = kind; self.names = cols; self.cols = [COLS[c] for c in cols]
        self.host = host; self.friend = friend; self.friend_s = friend_s; self.twist = twist; self.twist_word = twist_word
        self.twist_sfx = twist_sfx; self.oops = oops; self.oops_word = oops_word; self.table_cols = table_cols; self.chords = chords
        self.hider = hider; self.hider_s = hider_s; self.hider_word = hider_word; self.round2_title = round2_title; self.end_title = end_title
        self.MOUTH = {}
        # ---- timeline ----
        self.SLAM = 0.55
        sw1 = self._swaps(1.0, 6, 0.82, seed=2); self.Q1 = sw1[-1][0] + sw1[-1][1] + 0.1
        self.TICK1 = [self.Q1 + 0.9 + 0.75 * k for k in range(3)]; self.WRONG1 = self.TICK1[-1] + 0.8; self.RIGHT1 = self.WRONG1 + 1.3
        self.R2 = self.RIGHT1 + 1.7                                  # frog hops back in, slam, "FASTER!"
        sw2 = self._swaps(self.R2 + 0.9, 10, 0.44, seed=5); self.SWAPS = sw1 + sw2
        self.SNEAK = sw2[5][0]                                       # frog sneaks out during swap 6 of round 2
        self.Q2 = sw2[-1][0] + sw2[-1][1] + 0.1; self.TICK2 = [self.Q2 + 0.9 + 0.7 * k for k in range(3)]
        self.LIFT2 = self.TICK2[-1] + 0.8; self.ALL2 = self.LIFT2 + 1.8; self.PAPA2 = self.ALL2 + 1.0
        self.END = self.PAPA2 + 2.0; self.LOOP = self.END + 2.3; self.TOTAL = self.LOOP + 0.8
        # who is where after each swap: perm[pos] = cup id; frog under cup 1
        self.perm_at = []; p = [0, 1, 2]
        for (st, du, a, b) in self.SWAPS:
            p = p[:]; p[a], p[b] = p[b], p[a]; self.perm_at.append((st, du, a, b, p))
        p1 = self._perm(self.Q1); self.wrong1 = next(i for i in range(3) if p1[i] != 1 and i != 1) if p1[1] != 1 else (0 if p1[0] != 1 else 2)
        self.right1 = p1.index(1)
        if self.wrong1 == self.right1: self.wrong1 = (self.right1 + 1) % 3
        p2 = self._perm(self.Q2); self.right2 = p2.index(1)

    def _swaps(self, t0, n, du, seed):
        rnd = random.Random(seed); out = []; t = t0; last = None
        for k in range(n):
            pairs = [(0, 1), (1, 2), (0, 2)]; pr = rnd.choice([q for q in pairs if q != last]); last = pr
            out.append((t, du, pr[0], pr[1])); t += du
        return out

    def _perm(self, t):
        p = [0, 1, 2]
        for (st, du, a, b, pp) in self.perm_at:
            if t >= st + du: p = pp
        return p

    def cup_state(self, t):
        """per cup id: [x, base, lift, tilt, scale]"""
        st = {}; p = self._perm(t)
        for pos, cid in enumerate(p): st[cid] = [self.X[pos], self.TY, 0.0, 0.0, 1.0]
        for (s0, du, a, b, pp) in self.perm_at:
            if s0 <= t < s0 + du:
                q = ease((t - s0) / du); prev = self._perm(s0 - 1e-4)
                ca, cb = prev[a], prev[b]; xa, xb = self.X[a], self.X[b]
                st[ca] = [xa + (xb - xa) * q, self.TY, 120 * math.sin(math.pi * q), -0.15 * math.sin(math.pi * q) * (1 if xb > xa else -1), 1.0]
                st[cb] = [xb + (xa - xb) * q, self.TY + 30 * math.sin(math.pi * q), 0.0, 0.0, 1.0 + 0.08 * math.sin(math.pi * q)]
        def lift(cid, t0, t1, h=self.LH):
            if t0 <= t:
                k = clamp((t - t0) / 0.25) * (1 - clamp((t - t1) / 0.25)) if t1 else clamp((t - t0) / 0.25)
                x = st[cid][0]; st[cid][2] = max(st[cid][2], h * ease(k)); st[cid][3] = (-0.28 if x < 540 else 0.28 if x > 540 else -0.12) * ease(k)
        # opening: cup 1 hovers above Froggy, slams down
        if t < self.SLAM: st[1][2] = self.LH * (1 - ease(clamp((t - 0.3) / 0.25)))
        p1 = self._perm(self.Q1)
        lift(p1[self.wrong1], self.WRONG1, self.RIGHT1 - 0.05)
        lift(1, self.RIGHT1, self.R2 + 0.35)
        if self.R2 + 0.35 <= t < self.R2 + 0.75: st[1][2] = self.LH * (1 - ease((t - self.R2 - 0.35) / 0.4))
        if self.LIFT2 <= t < self.END:                      # the twist cup flies away off the top
            k = ease(clamp((t - self.LIFT2) / 0.45)); st[1][2] = 1500 * k; st[1][3] = 0.6 * k
        p2 = self._perm(self.Q2)
        for cid in (0, 2): lift(cid, self.ALL2, None)
        if t >= self.END:                                   # cups fly back to the start layout for the loop
            k = ease(clamp((t - self.LOOP) / 0.6))
            for cid in range(3):
                st[cid][0] = st[cid][0] + (self.X[cid] - st[cid][0]) * ease(clamp((t - self.END - 0.2) / 0.6))
                st[cid][3] *= 1 - ease(clamp((t - self.END) / 0.4))
            st[0][2] = st[2][2] = self.LH * (1 - ease(clamp((t - self.END - 0.3) / 0.4)))
            st[1][2] = self.LH + (1500 - self.LH) * (1 - ease(clamp((t - self.END - 0.4) / 0.6))); st[1][3] = 0.0
        return st

    def hider_pos(self, t, st):
        """returns (x, base, visible, on_papa)"""
        px, pf = self.papa_xy(t)
        top = (px - 10, pf - 712 + 50)
        if t < self.SLAM - 0.05: return (self.X[1], self.TY, True, False)
        if self.R2 - 0.2 <= t < self.R2 + 0.6:
            q = clamp((t - self.R2 + 0.2) / 0.55); x0, b0 = st[1][0], self.TY
            return (x0, b0 - 200 * math.sin(math.pi * q) * (q < 1), True, False)
        if self.SNEAK <= t < self.SNEAK + 0.7:
            q = clamp((t - self.SNEAK) / 0.7); x0 = st[1][0]
            return (x0 + (top[0] - x0) * q, self.TY + (top[1] - self.TY) * q - 260 * math.sin(math.pi * q), True, False)
        if self.SNEAK + 0.7 <= t < self.END + 1.6: return (top[0], top[1], True, True)
        if t >= self.END + 1.6:
            q = clamp((t - self.END - 1.6) / 0.6)
            return (top[0] + (self.X[1] - top[0]) * q, top[1] + (self.TY - top[1]) * q - 240 * math.sin(math.pi * q), True, False)
        return (st[1][0], self.TY, st[1][2] > 30, False)

    def papa_xy(self, t): return self.PXX, self.TY - 150

    # ---------- audio ----------
    def build_audio(self, path):
        mix = B.Mixer(self.TOTAL); beat = 0.4
        S.hook_sfx2(mix, 0.0); mix.thud(self.SLAM, 0.7); S.hit(mix, self.SLAM, 0.5)
        K.groove(mix, 0.8, self.Q1, beat, list(self.chords), "bouncy", 0.55)
        for (st, du, a, b, pp) in self.perm_at: mix.add(st, S.whoosh(min(0.4, du), 0.22, True, seed=int(st * 10)))
        for Q, ticks in ((self.Q1, self.TICK1), (self.Q2, self.TICK2)):
            mix.add(Q + 0.05, B.load_clip("your_turn"), 0.95, mouth="kid")
            for tk in ticks: mix.tone(tk, 1180, 0.06, 0.16, "wood"); mix.tone(tk, 590, 0.12, 0.08, "pluck")
            for k in range(int((ticks[-1] + 0.6 - ticks[0]) / 0.06)): mix.thud(ticks[0] + k * 0.06, 0.06 + 0.1 * k / 40)
        mix.add(self.WRONG1, S.whistle_slide(520, 260, 0.6, 0.1)); mix.tone(self.WRONG1 + 0.1, 220, 0.4, 0.06, "flute")
        mix.pop(self.RIGHT1, 0.6); mix.chime(self.RIGHT1 + 0.05, (1046.5, 1318.5, 1568.0, 2093.0), 0.14)
        mix.add(self.RIGHT1 + 0.3, B.word_yay(), 1.0, mouth="kid"); mix.boing(self.RIGHT1 + 0.1, 0.4)
        mix.boing(self.R2, 0.4); mix.thud(self.R2 + 0.7, 0.6); S.hit(mix, self.R2 + 0.7, 0.4)
        K.groove(mix, self.R2 + 0.8, self.Q2, beat / 1.5, list(self.chords), "bouncy", 0.6)
        mix.boing(self.SNEAK + 0.1, 0.25); mix.tone(self.SNEAK + 0.2, 1500, 0.08, 0.05, "toy")
        mix.pop(self.LIFT2, 0.6); S.hit(mix, self.LIFT2, 0.5)
        if self.twist_sfx: self.twist_sfx(mix, self.LIFT2 + 0.1)
        mix.add(self.ALL2, S.whistle_slide(700, 300, 0.7, 0.1)); mix.pop(self.ALL2 + 0.05, 0.3)
        mix.boing(self.PAPA2, 0.5); mix.add(self.PAPA2 + 0.3, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
        K.groove(mix, self.PAPA2, self.TOTAL, beat, list(self.chords), "bouncy", 0.55)
        S.short_sub_sfx(mix, self.END - 0.3)
        mix.add(self.LOOP - 0.2, S.whoosh(0.5, 0.3, True, seed=4)); mix.boing(self.END + 1.65, 0.35)
        return mix.save(path)

    # ---------- picture ----------
    def frame(self, t):
        img = self.BG.copy(); d = ImageDraw.Draw(img); st = self.cup_state(t)
        hx, hb, hv, onp = self.hider_pos(t, st)
        km = B.mouth_at(self.MOUTH.get("kid"), t)
        shuffling = any(s0 <= t < s0 + du for (s0, du, a, b, pp) in self.perm_at)
        look = (int(30 * math.sin(t * 5)), 10) if shuffling else (0, 18)
        win = (self.RIGHT1 + 0.1 < t < self.R2) or (self.PAPA2 < t < self.END + 1.5)
        # host behind the table (centre), Papa on the left edge, friend on the right edge
        host_kw = dict(mouth=km, look=look, arm=160 if win else 40 + 10 * math.sin(t * 3), arm_l=-160 if win else -40, laugh=win)
        if self.Q1 < t < self.WRONG1 or self.Q2 < t < self.LIFT2: host_kw.update(arm=120, arm_l=-30, look=(0, 30))
        hop = abs(math.sin(t * 7)) * 26 if win else 0
        paste(img, layer_of(self.host, 0.8, t, mirror=True, **host_kw), self.HX, self.TY - 150 - hop, 8)
        px, pf = self.papa_xy(t)
        pk = dict(look=(-30, 10) if not shuffling else (int(26 * math.sin(t * 5 + 1)), 10), arm=60, arm_l=-30)
        if self.WRONG1 - 0.3 < t < self.RIGHT1: pk.update(arm=150, mouth=0.8, brows=1)
        if self.PAPA2 < t < self.END + 1.6: pk.update(look=(0, -40), brows=1, mouth=0.7)
        if self.RIGHT1 < t < self.R2: pk.update(laugh=True, arm=150, arm_l=-150)
        paste(img, layer_of("papa", 0.95, t, **pk), px, pf, 8)
        if self.friend:
            fk = dict(look=(-26, 10) if not shuffling else (int(-26 * math.sin(t * 5 + 2)), 10), arm=30, arm_l=-30, laugh=win, mouth=B.mouth_at(self.MOUTH.get(self.friend), t))
            if win: fk.update(arm=160, arm_l=-160)
            paste(img, layer_of(self.friend, self.friend_s, t, **fk), 1010, self.TY - 60 - (hop * 0.6), 8)
        if hv and onp: paste(img, B.frog_img(0.42), hx, hb + 30, 6)
        d = ImageDraw.Draw(img)
        # hider/twist under lifted cups, then the table and the cups
        table(img, d, self.TY, self.table_cols, t); d = ImageDraw.Draw(img)
        p2 = self._perm(self.Q2)
        for cid in range(3):
            x, base, lift, tilt, sc = st[cid]
            if cid == 1 and t >= self.LIFT2 and t < self.END + 0.6 and self.twist and lift > 20:
                img2 = self.twist(img, ImageDraw.Draw(img), x, self.TY, t - self.LIFT2) ; img = img2 if isinstance(img2, Image.Image) else img; d = ImageDraw.Draw(img)
            if cid != 1 and self.oops and t >= self.WRONG1 and t < self.RIGHT1 + 0.3 and lift > 20 and cid == self._perm(self.Q1)[self.wrong1]:
                self.oops(img, ImageDraw.Draw(img), x, self.TY, t - self.WRONG1); d = ImageDraw.Draw(img)
        if hv and not onp:
            fr = B.frog_img(self.hider_s, 0.0); paste(img, fr, hx, hb + 8, 6)
        d = ImageDraw.Draw(img)
        for cid in range(3):
            x, base, lift, tilt, sc = st[cid]
            d.ellipse([x - 105 * sc, self.TY - 12, x + 105 * sc, self.TY + 12], fill=tuple(int(v * 0.8) for v in self.table_cols[1]))
        for cid in sorted(range(3), key=lambda c: st[c][4]):
            x, base, lift, tilt, sc = st[cid]
            cont_draw(d, self.kind, x, base - lift, self.CS * sc, self.cols[cid], tilt, t)
        if shuffling and t > self.R2: speed(d, t)
        # ---- texts ----
        if t < 1.0 or (t < self.Q1 and t >= 0):
            if t < 2.2:
                slam(d, (W / 2, 150), self.title[0], 120, WHITE, t, rainbow=True)
                slam(d, (W / 2, 290), self.title[1], 140, GREEN, t - 0.05)
            else:
                slam(d, (W / 2, 220), "Watch closely!", 104, WHITE, t - 2.2)
        if self.R2 <= t < self.Q2: slam(d, (W / 2, 220), self.round2_title, 150, RED, t - self.R2)
        for Q, ticks, lim in ((self.Q1, self.TICK1, self.WRONG1), (self.Q2, self.TICK2, self.LIFT2)):
            if Q <= t < lim:
                slam(d, (W / 2, 200), "Which one?", 130, BLUE, t - Q)
                pq = self._perm(Q)
                for k in range(3): nm = self.names[pq[k]]; chip(d, self.X[k], self.TY + 175, nm, COLS[nm], pop(t - Q - 0.15 * k, 0.25), 66, 300)
                for k, tk in enumerate(ticks):
                    if tk <= t < tk + 0.75: badge(d, W / 2, 400, 3 - k, t - tk)
        if self.WRONG1 <= t < self.RIGHT1: slam(d, (W / 2, 210), self.oops_word, 104, ORANGE, t - self.WRONG1 - 0.1)
        if self.RIGHT1 <= t < self.R2:
            nm = self.names[self.right1]
            slam(d, (W / 2, 160), "YAY! FOUND HIM!", 100, GREEN, t - self.RIGHT1)
            slam(d, (W / 2, 290), f"It was {nm}!", 100, COLS[nm], t - self.RIGHT1 - 0.25)
            K.confetti(d, st[1][0], self.TY - 260, t - self.RIGHT1, 40, seed=2, spread=1.2)
            B.big_text(d, (st[1][0], self.TY - 330), self.hider_word, 70, GREEN, pop(t - self.RIGHT1 - 0.1, 0.25))
        if self.LIFT2 <= t < self.ALL2: slam(d, (W / 2, 210), self.twist_word, 140, RED, t - self.LIFT2 - 0.1)
        if self.ALL2 <= t < self.PAPA2: slam(d, (W / 2, 210), "Where is Froggy?", 104, GREEN, t - self.ALL2)
        if self.PAPA2 <= t < self.END:
            slam(d, (W / 2, 160), "On PAPA'S", 120, RED, t - self.PAPA2)
            slam(d, (W / 2, 290), "head!", 140, GREEN, t - self.PAPA2 - 0.2)
            hx2, hb2 = hx, hb
            S.ring(d, hx2, hb2 - 80, 120 + 8 * math.sin(t * 10), RED, 10)
        if self.END <= t < self.LOOP: sub_nudge(img, d, t - self.END + 0.3)
        if self.LOOP - 0.2 <= t:
            slam(d, (W / 2, 160), self.end_title[0], 120, WHITE, t - self.LOOP + 0.2, rainbow=True)
            slam(d, (W / 2, 290), self.end_title[1], 140, GREEN, t - self.LOOP + 0.1)
        if t < 0.15: img = S.hook_flash(img, t)
        return img

    def cover(self, path, t, words, cols, sz=(150, 170)):
        img = self.frame(t); d = ImageDraw.Draw(img)
        d.rectangle([0, 0, W, 430], fill=None)
        img2 = img.copy(); top = self.BG.crop((0, 0, W, 430)); img2.paste(top, (0, 0)); d = ImageDraw.Draw(img2)
        B.big_text(d, (W / 2, 140), words[0], sz[0], cols[0], 1.0); B.big_text(d, (W / 2, 300), words[1], sz[1], cols[1], 1.0)
        import teaser_kit as TK
        return TK.cover_save(img2, path)


# ============================ SHADOW GAME ============================
class ShadowGame:
    """rounds: [dict(kind, s, kw, name, sub, col, clues=[...3 short texts], catch, sfx=fn(mix, t), voice=friend key or None)]"""
    RL = 9.6
    def __init__(self, bg, rounds, host="kid", chords=("C", "F", "G", "C"), title="WHO'S THAT?"):
        self.BG = bg; self.R = rounds; self.host = host; self.chords = chords; self.title = title; self.MOUTH = {}
        self.T0 = [k * self.RL for k in range(len(rounds))]
        self.END = len(rounds) * self.RL; self.TOTAL = self.END + 2.6 + 0.8
        self.LAY = {}

    def _layer(self, r, t, colored, k):
        kw = dict(r.get("kw", {}))
        if colored and r.get("voice"): kw["mouth"] = B.mouth_at(self.MOUTH.get(r["voice"]), t)
        if colored and r.get("happy", True): kw.setdefault("laugh", True)
        L = layer_of(r["kind"], r["s"], t if colored else 0.4, **kw)
        if r.get("extra"): L = r["extra"](L)
        return L

    def build_audio(self, path):
        mix = B.Mixer(self.TOTAL)
        S.hook_sfx2(mix, 0.0)
        for k, r in enumerate(self.R):
            t0 = self.T0[k]
            mix.add(t0 + 0.02, S.whoosh(0.4, 0.3, True, seed=k + 2)); mix.thud(t0 + 0.15, 0.5)
            K.groove(mix, t0 + 0.4, t0 + 5.0, 0.42, list(self.chords), "bouncy", 0.5)
            for j in range(3): mix.pop(t0 + 1.2 + 1.3 * j, 0.35); mix.tone(t0 + 1.2 + 1.3 * j, [880, 988, 1175][j], 0.12, 0.08, "glock")
            mix.add(t0 + 5.0, B.load_clip("your_turn"), 0.95, mouth="kid")
            for j in range(3): mix.tone(t0 + 5.6 + 0.6 * j, 1180, 0.06, 0.16, "wood")
            for j in range(int(1.8 / 0.06)): mix.thud(t0 + 5.6 + j * 0.06, 0.06 + 0.1 * j / 30)
            rv = t0 + 7.4; mix.gong(rv, 0.12); mix.chime(rv + 0.05, (1046.5, 1318.5, 1568.0, 2093.0), 0.14); S.hit(mix, rv, 0.4)
            if r.get("sfx"): r["sfx"](mix, rv + 0.3)
            mix.add(rv + 0.4, B.word_yay(), 0.9, mouth="kid")
            if r.get("laugh"): mix.add(rv + 1.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
            K.groove(mix, rv + 0.2, t0 + self.RL, 0.4, list(self.chords), "bouncy", 0.5)
        S.short_sub_sfx(mix, self.END - 0.3)
        K.groove(mix, self.END, self.TOTAL, 0.4, list(self.chords), "bouncy", 0.45)
        mix.add(self.TOTAL - 0.9, S.whoosh(0.5, 0.3, True, seed=9))
        return mix.save(path)

    def frame(self, t):
        img = self.BG.copy(); d = ImageDraw.Draw(img)
        if t >= self.END + 2.6: k, u = 0, t - (self.END + 2.6)           # loop: round 1 silhouette slams back in
        else: k = min(len(self.R) - 1, int(t // self.RL)); u = t - self.T0[k]
        if t >= self.END and t < self.END + 2.6: k, u = len(self.R) - 1, self.RL - 0.01
        r = self.R[k]; rv = 7.4
        # glowing screen
        cx, cy = W / 2, 900
        rays = B.rays(W, H, (255, 250, 220) if u >= rv else (230, 235, 255), (255, 215, 120) if u >= rv else (190, 200, 240), 22, cx, cy).convert("RGB")
        m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx - 520, cy - 560, cx + 520, cy + 560], fill=210)
        img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(60))); d = ImageDraw.Draw(img)
        colored = u >= rv
        L = self._layer(r, t, colored, k)
        sc = 1.0 + 0.12 * (1 - ease(clamp(max(u, 0) / 0.25))) + (0.06 * math.sin(u * 9) * math.exp(-(u - rv) * 3) if colored else 0)
        if u < 0: sc = 1.0
        L2 = L.resize((max(2, int(L.width * sc)), max(2, int(L.height * sc))), Image.BICUBIC)
        feet = r.get("feet", 1330)
        wob = 0 if colored else 4 * math.sin(t * 3)
        if colored: paste(img, L2, cx, feet + wob, 10, mirror=r.get("mirror", False))
        else:
            Sh = silhouette(L2); G = Sh.filter(ImageFilter.GaussianBlur(14))
            for im_ in (G, Sh):
                x0 = int(cx - im_.width / 2); y0 = int(feet + wob - im_.height); img.paste(im_, (x0, y0), im_)
            if 0.3 < u: B.big_text(d, (cx + 260, 520), "?", 200, WHITE, pop(u - 0.3, 0.3) * (1 + 0.05 * math.sin(u * 6)))
        d = ImageDraw.Draw(img)
        # host Barsy bottom-left corner reacts
        km = B.mouth_at(self.MOUTH.get("kid"), t)
        hk = dict(mouth=km, look=(30, -20), arm=150 if colored else 120, arm_l=-150 if colored else -30, laugh=colored, brows=0 if colored else 1)
        if r["kind"] != self.host or not colored:
            paste(img, layer_of(self.host, 0.55, t, **hk), 150, 1560 - (abs(math.sin(t * 7)) * 20 if colored else 0), 8, mirror=True)
        # texts
        if u < rv:
            slam(d, (W / 2, 190), self.title, 132, WHITE, u, rainbow=True)
            for j, cl in enumerate(r["clues"]):
                cu = u - 1.2 - 1.3 * j
                if cu >= 0: chip(d, [W / 2 - 250, W / 2 + 250, W / 2][j], [1340, 1340, 1460][j], cl, [BLUE, PURP, ORANGE][j], pop(cu, 0.25), 58)
            for j in range(3):
                tj = 5.6 + 0.6 * j
                if tj <= u < tj + 0.6: badge(d, W / 2, 400, 3 - j, u - tj)
        else:
            ST.name_card(d, W / 2, 210, r["name"], r.get("sub", ""), u - rv, r["col"])
            if t < self.END: B.big_text(d, (W / 2, 1420), r["catch"], 74 if len(r["catch"]) < 20 else 60, r["col"], pop(u - rv - 0.4, 0.3) * (1 + 0.03 * math.sin(u * 8)))
            K.confetti(d, W / 2, 500, u - rv, 40, seed=k + 1, spread=1.4)
        if self.END <= t < self.END + 2.6: sub_nudge(img, d, t - self.END + 0.3, y=1450)
        if t < 0.15: img = S.hook_flash(img, t)
        return img

    def cover(self, path, k, words, cols, colored=False, sz=(150, 170)):
        r = self.R[k]; u = 3.0 if not colored else 8.4; t = self.T0[k] + u
        img = self.frame(t); top = self.BG.crop((0, 0, W, 430)); img.paste(top, (0, 0)); d = ImageDraw.Draw(img)
        B.big_text(d, (W / 2, 140), words[0], sz[0], cols[0], 1.0); B.big_text(d, (W / 2, 300), words[1], sz[1], cols[1], 1.0)
        import teaser_kit as TK
        return TK.cover_save(img, path)


# ============================ SPIN COUNT ============================
class SpinCount:
    """round 1: N1 spins in 3 s, guess chips, count along slowly; round 2 SUPER FAST N2 spins -> FLUMP dizzy."""
    def __init__(self, bg, n1=5, n2=8, choices1=(3, 5, 8), choices2=(6, 8, 10), host="kid", friend=None, friend_s=FRIEND_S,
                 chords=("C", "G", "F", "C"), floor_y=1430, title=("HOW MANY", "SPINS?"), ice=True):
        self.BG = bg; self.n1, self.n2 = n1, n2; self.c1, self.c2 = choices1, choices2; self.host = host; self.friend = friend
        self.friend_s = friend_s; self.chords = chords; self.FY = floor_y; self.title = title; self.ice = ice; self.MOUTH = {}
        self.S1 = (0.35, 0.35 + 3.0); self.DZ1 = self.S1[1] + 0.9; self.Q1 = self.DZ1
        self.C1 = self.Q1 + 3.4; self.CS1 = 0.75; self.A1 = self.C1 + self.n1 * self.CS1 + 0.2
        self.R2 = self.A1 + 1.6; self.S2 = (self.R2 + 0.8, self.R2 + 0.8 + 2.4); self.FALL = self.S2[1] + 0.15
        self.Q2 = self.FALL + 1.2; self.C2 = self.Q2 + 3.2; self.CS2 = 0.38; self.A2 = self.C2 + self.n2 * self.CS2 + 0.2
        self.END = self.A2 + 1.8; self.LOOP = self.END + 2.3; self.TOTAL = self.LOOP + 0.8

    def spin_angle(self, t):
        """(angle, spinning, dizzy, fallen)"""
        if self.S1[0] <= t < self.S1[1]: q = (t - self.S1[0]) / (self.S1[1] - self.S1[0]); return 2 * math.pi * self.n1 * q, True, False, False
        if self.C1 <= t < self.C1 + self.n1 * self.CS1: return 2 * math.pi * (t - self.C1) / self.CS1, True, False, False
        if self.S2[0] <= t < self.S2[1]: q = (t - self.S2[0]) / (self.S2[1] - self.S2[0]); return 2 * math.pi * self.n2 * q, True, False, False
        if self.C2 <= t < self.C2 + self.n2 * self.CS2: return 2 * math.pi * (t - self.C2) / self.CS2, True, False, True
        dz = (self.S1[1] <= t < self.Q1 + 0.8) or (self.S2[1] <= t < self.Q2)
        fallen = self.FALL <= t < self.END + 1.2
        return 0.0, False, dz, fallen

    def build_audio(self, path):
        mix = B.Mixer(self.TOTAL); S.hook_sfx2(mix, 0.0)
        K.groove(mix, 0.2, self.Q1, 0.4, list(self.chords), "bouncy", 0.55)
        for (a, n) in ((self.S1[0], self.n1), (self.S2[0], self.n2)):
            du = (self.S1[1] - self.S1[0]) if a == self.S1[0] else (self.S2[1] - self.S2[0])
            for k in range(n): mix.add(a + k * du / n, S.whoosh(du / n * 0.9, 0.25, True, seed=k + 3)); mix.tone(a + k * du / n, 700 + 60 * k, 0.06, 0.05, "toy")
        mix.add(self.S1[1], S.whistle_slide(900, 400, 0.8, 0.08))
        for Q, C, cs, n in ((self.Q1, self.C1, self.CS1, self.n1), (self.Q2, self.C2, self.CS2, self.n2)):
            mix.add(Q + 0.1, B.load_clip("your_turn"), 0.95, mouth="kid")
            for j in range(3): mix.tone(Q + 1.2 + 0.6 * j, 1180, 0.06, 0.16, "wood")
            for j in range(int(1.8 / 0.06)): mix.thud(Q + 1.2 + j * 0.06, 0.06 + 0.1 * j / 30)
            notes = ["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6", "D6", "E6"]
            for k in range(n):
                st = C + k * cs + cs * 0.5; mix.tone(st, K.NOTE[notes[k % 10]], 0.2, 0.14, "glock"); mix.pop(st, 0.25)
                mix.add(st - cs * 0.4, S.whoosh(cs * 0.8, 0.12, True, seed=k + 20))
            A = C + n * cs + 0.2
            mix.chime(A, (1046.5, 1318.5, 1568.0, 2093.0), 0.14); mix.add(A + 0.2, B.word_yay(), 1.0, mouth="kid")
        K.groove(mix, self.A1, self.Q2, 0.3, list(self.chords), "bouncy", 0.6)
        mix.thud(self.FALL + 0.3, 0.8); S.hit(mix, self.FALL + 0.3, 0.5); mix.boing(self.FALL + 0.35, 0.5)
        mix.add(self.FALL + 0.8, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
        mix.add(self.A2 + 1.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
        K.groove(mix, self.A2, self.TOTAL, 0.4, list(self.chords), "bouncy", 0.5)
        S.short_sub_sfx(mix, self.END - 0.3); mix.add(self.LOOP, S.whoosh(0.5, 0.3, True, seed=9))
        return mix.save(path)

    def frame(self, t):
        img = self.BG.copy(); d = ImageDraw.Draw(img)
        ang, spinning, dizzy, fallen = self.spin_angle(t)
        cx = 560
        if self.ice:
            d.ellipse([cx - 380, self.FY - 50, cx + 380, self.FY + 60], fill=(225, 242, 255), outline=(160, 200, 235), width=6)
            if spinning:
                for k in range(3): d.arc([cx - 300 + 30 * k, self.FY - 40 + 10 * k, cx + 300 - 30 * k, self.FY + 50 - 10 * k], math.degrees(ang) % 360, math.degrees(ang) % 360 + 200, fill=(150, 200, 240), width=6)
        km = B.mouth_at(self.MOUTH.get("kid"), t)
        win = (self.A1 < t < self.R2) or (self.A2 < t < self.END + 1.2)
        # friend + host watching at the sides (behind)
        if self.friend:
            paste(img, layer_of(self.friend, self.friend_s, t, look=(-30, 0), laugh=win or fallen, arm=160 if win else 40, arm_l=-160 if win else -30), 940, self.FY - 260, 8)
        hk = dict(mouth=km, look=(30, -10), laugh=win or (fallen and t > self.FALL + 0.6), arm=160 if win else 110, arm_l=-160 if win else -30, mirror=True)
        paste(img, layer_of(self.host, 0.6, t, **hk), 140, 1560 - (abs(math.sin(t * 7)) * 24 if win else 0), 8, mirror=False)
        # Papa: spinning / dizzy / fallen
        pk = dict(arm=95, arm_l=-95, laugh=spinning and not fallen, mouth=0.0)
        if fallen and not spinning:
            pk.update(arm=150, arm_l=-150, brows=1, mouth=0.6)
            L = layer_of("papa", 0.95, t, **pk); paste(img, L, cx, self.FY + 60, 8, rot=82 if t < self.END + 0.6 else 82 * (1 - ease(clamp((t - self.END - 0.6) / 0.5))))
            d = ImageDraw.Draw(img); ST.dizzy(d, cx - 330, self.FY - 220, t, 90, 4)
        elif spinning:
            L = outline(layer_of("papa", 0.95, t, **pk), 8); L = spin_layer(L, ang)
            img.paste(L, (int(cx - L.width / 2), int(self.FY - L.height + 10)), L); d = ImageDraw.Draw(img)
            for k in range(4):
                a0 = math.degrees(ang * 0.5) + 90 * k; d.arc([cx - 420, self.FY - 880, cx + 420, self.FY - 80], a0, a0 + 40, fill=WHITE, width=12)
        else:
            if dizzy: pk.update(brows=1, mouth=0.5, laugh=False, tilt=10 * math.sin(t * 6))
            if win: pk.update(laugh=True, arm=160, arm_l=-160)
            L = layer_of("papa", 0.95, t, **pk); paste(img, L, cx + (24 * math.sin(t * 6) if dizzy else 0), self.FY + 10, 8)
            d = ImageDraw.Draw(img)
            if dizzy: ST.dizzy(d, cx, self.FY - 770, t, 110, 5)
        d = ImageDraw.Draw(img)
        # texts
        if t < self.Q1:
            slam(d, (W / 2, 150), self.title[0], 120, WHITE, t, rainbow=True); slam(d, (W / 2, 290), self.title[1], 150, PURP, t - 0.05)
            if spinning: B.big_text(d, (W / 2, 1420), "WHEEE!", 110, BLUE, 1 + 0.05 * math.sin(t * 12))
        for Q, C, ch, n in ((self.Q1, self.C1, self.c1, self.n1), (self.Q2, self.C2, self.c2, self.n2)):
            if Q <= t < C:
                slam(d, (W / 2, 200), "How many?", 130, BLUE, t - Q)
                for j, c in enumerate(ch): chip(d, 220 + 320 * j, 1440, str(c), [RED, GREEN, ORANGE][j], pop(t - Q - 0.2 - 0.15 * j, 0.25), 90, 200)
                for j in range(3):
                    tj = Q + 1.2 + 0.6 * j
                    if tj <= t < tj + 0.6: badge(d, W / 2, 400, 3 - j, t - tj)
            if C <= t < C + n * (self.CS1 if C == self.C1 else self.CS2) + 0.2:
                cs = self.CS1 if C == self.C1 else self.CS2; k = int((t - C) / cs)
                slam(d, (W / 2, 200), "Let's count!", 120, GREEN, t - C)
                kk = min(n, k + 1); B.big_text(d, (W / 2, 1420), str(kk), 240, [RED, BLUE, ORANGE, GREEN, PURP][kk % 5], pop((t - C) % cs, 0.2))
                for j in range(n):
                    x = W / 2 + (j - (n - 1) / 2) * 90; on = j < kk
                    d.ellipse([x - 32, 340, x + 32, 404], fill=YEL if on else (230, 230, 230), outline=OUTL, width=5)
            A = C + n * (self.CS1 if C == self.C1 else self.CS2) + 0.2
            if A <= t < A + 1.6:
                word = ["ZERO", "ONE", "TWO", "THREE", "FOUR", "FIVE", "SIX", "SEVEN", "EIGHT", "NINE", "TEN"][n]
                slam(d, (W / 2, 180), f"{word} spins!", 120, GREEN, t - A)
                for j, c in enumerate(ch): chip(d, 220 + 320 * j, 1440, str(c), [RED, GREEN, ORANGE][j], 1.0, 90, 200, ok=(c == n))
                K.confetti(d, W / 2, 500, t - A, 40, seed=n, spread=1.4)
        if self.R2 <= t < self.Q2: slam(d, (W / 2, 210), "SUPER FAST!", 140, RED, t - self.R2)
        if self.FALL + 0.3 <= t < self.Q2: B.big_text(d, (W / 2, 1440), "FLUMP!", 150, ORANGE, pop(t - self.FALL - 0.3, 0.25))
        if self.END <= t < self.LOOP: sub_nudge(img, d, t - self.END + 0.3)
        if t >= self.LOOP - 0.2:
            slam(d, (W / 2, 150), "Play", 120, WHITE, t - self.LOOP + 0.2, rainbow=True); slam(d, (W / 2, 290), "again?", 150, PURP, t - self.LOOP + 0.1)
        if t < 0.15: img = S.hook_flash(img, t)
        return img

    def cover(self, path, t, words, cols, sz=(150, 170)):
        img = self.frame(t); top = self.BG.crop((0, 0, W, 430)); img.paste(top, (0, 0)); d = ImageDraw.Draw(img)
        B.big_text(d, (W / 2, 140), words[0], sz[0], cols[0], 1.0); B.big_text(d, (W / 2, 300), words[1], sz[1], cols[1], 1.0)
        import teaser_kit as TK
        return TK.cover_save(img, path)
