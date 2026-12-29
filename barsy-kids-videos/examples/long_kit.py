"""long_kit: the shared engine of the 2026-12-25+ story cartoons (balloon.py, fixit.py, salon.py ...).

A story module defines: W, H, FL, PS, KS, TL (ST.Timeline), TOTAL, DLG, A (audio beats), V (visual beats),
HOOK, HOOK_BEAT, HOOK_U, HOOK_WORD, HOOK_COL, HOOK_CX, HOOK_CY, HOOK_RW, MOUTH and
  setup(sc)              -> set the module's own sc.* defaults before V[beat](sc)
  background(sc)         -> the RGB background Image for this frame (a .copy()!)
  post_actor(img, d, a, t, sc) -> draw hats/props on an actor right after it is drawn (return img)
  post_fx(img, sc)       -> optional: night veil etc. after mid/over (return img)
  bubble_adjust(who, a, hx, hy, sc) -> optional: move a speech bubble (return hx, hy)
then:  build_audio = lambda p: LK.build_audio(mod, p);  frame = lambda t: LK.frame(mod, t)
"""
import math
import numpy as np
from PIL import Image, ImageDraw
import batch_kit as K
import show_kit as S
import story_kit as ST
import toys as TY
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

RED = (232, 52, 52); BLUE = (45, 110, 230); ORANGE = (255, 140, 40); GREEN = (60, 185, 80); PURP = (150, 75, 200)
YEL = (255, 205, 60); MINT = (25, 160, 110); PINK = (240, 100, 160); TEAL = (20, 140, 155); VIO = (150, 60, 190)
GOLD = (255, 200, 60); MAG = (200, 30, 120); NAVY = (40, 50, 110); SKY = (90, 170, 235)
RC = [(235, 70, 70), (70, 130, 235), (255, 200, 40), (80, 190, 90), (165, 100, 215), (255, 150, 50)]


# ---------------- audio ----------------
def build_audio(m, path):
    mix = B.Mixer(m.TOTAL); T = m.TL.start
    hm = B.Mixer(3.3); m.A[m.HOOK_BEAT](hm, -m.HOOK_U)
    ST.dialogue_audio(hm, m.TL, m.DLG, only=m.HOOK_BEAT, shift=-m.TL[m.HOOK_BEAT] - m.HOOK_U)
    S.hit(hm, 0.0, 0.9); hm.add(0.0, S.whoosh(0.5, 0.5))
    seg = hm.out[:int(3.3 * K.SR)].copy(); seg[-int(0.25 * K.SR):] *= np.linspace(1, 0, int(0.25 * K.SR)); mix.add(0.0, seg)
    for ch, e in hm.mouth.items():
        env = mix.mouth.setdefault(ch, np.zeros(int(m.TOTAL * 30) + 10)); env[:len(e)] = np.maximum(env[:len(e)], e[:len(env)])
    ST.hook_sfx(mix)
    for n in m.TL.names:
        if n != "hook" and n in m.A: m.A[n](mix, T[n])
    ST.dialogue_audio(mix, m.TL, m.DLG)
    return mix.save(path)

def swish(mix, st, amp=0.25): mix.add(st, S.whoosh(0.4, amp, True, seed=int(st * 7) % 50 + 2))
def fluff(mix, st, amp=0.22): S.poppy_fluff_sfx(mix, st, amp)
def hum(mix, st, amp=0.07): S.poppy_hum_sfx(mix, st, amp)
def ding(mix, st, n, notes=("C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6", "D6", "E6")):
    mix.chime(st, (K.NOTE[notes[n % len(notes)]],), 0.12); mix.pop(st, 0.2)
def outro_audio(mix, T, extra=None):
    ST.bed(mix, T, T + 20, "happy", 0.4); mix.add(T + 0.4, B.load_clip("ha_ha_ha"), 1.0, mouth="kid"); S.sub_outro_sfx(mix, T + 3.0)
    fluff(mix, T + 9.0, 0.16)
def party_audio(mix, T, L3, bpm, dur, chords=("C", "F", "G", "C")):
    mix.riser(T, 1.6, 0.15); mix.gong(T + 1.6, 0.2)
    ST.song_audio(mix, L3, bpm, voice=["all"] * 8, chords=chords)
    e = L3[-1]["t1"]; ST.bed(mix, e, T + dur, "party", 0.5)
    for k in range(8): mix.clap(e + k * 0.94, 0.3)
    mix.add(e + 1.0, B.word_yay(), 1.0, mouth="kid"); fluff(mix, e + 3.0, 0.16); mix.add(e + 6.0, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
def quiz_audio(mix, T):
    ST.bed(mix, T, T + 15, "sneaky", 0.45, 104)
    for k in range(3): mix.pop(T + 1.0 + k * 0.25, 0.4)
    for k in range(3): mix.tone(T + 8.0 + k, 880, 0.25, 0.15, "toy")
    mix.tone(T + 11.0, 1760, 0.5, 0.18, "toy"); TY.chimes(mix, T + 11.2); mix.riser(T + 12.0, 2.5, 0.12)
def steps_audio(mix, T, STEPS, dur=22, bpm=100):
    ST.bed(mix, T, T + dur, "calm", 0.34, bpm); hum(mix, T + 0.2, 0.06)
    for k, (lab, st, ok) in enumerate(STEPS): mix.pop(T + st, 0.3); mix.chime(T + ok, (1046.5, 1318.5, 1568.0), 0.08)


# ---------------- UI pieces ----------------
def plan_card(d, x, y, w, h, step, u, labels, draw_icon, final_col=ORANGE):
    """5 round icons in a row with arrows; step = the lit one; draw_icon(d, k, cx, cy)."""
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=40, fill=(255, 252, 240), outline=OUTL, width=6)
    xs = [x - w / 2 + w * (k + 0.5) / 5 for k in range(5)]; cy = y - 20
    for k in range(4): d.polygon([(xs[k] + 62, cy - 12), (xs[k] + 84, cy), (xs[k] + 62, cy + 12)], fill=(200, 200, 200))
    for k, cx in enumerate(xs):
        on = k <= step; r = 60
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 245, 200) if on else (240, 240, 240), outline=OUTL, width=4)
        draw_icon(d, k, cx, cy)
        if k == step and k < 4: S.ring(d, cx, cy, 74 + 6 * math.sin(u * 8), RED, 8)
        B.big_text(d, (cx, cy + 100), labels[k], 30, BLUE if k < 4 else final_col, 1.0)

def steps_ui(u, STEPS, until=10.6):
    def f(img, d):
        if u > until: return
        for k, (lab, st, ok) in enumerate(STEPS):
            if u < st: continue
            y = 96 + k * 82; kk = pop(u - st, 0.3)
            d.rounded_rectangle([30, y - 36, 30 + 640 * kk, y + 36], radius=30, fill=(255, 255, 255), outline=OUTL, width=5)
            B.big_text(d, (78, y), str(k + 1), 54, ORANGE, kk); B.big_text(d, (350, y), lab, 38, BLUE, kk)
            if u > ok: c = pop(u - ok, 0.25); d.line([(608, y), (625, y + 18 * c), (653, y - 20 * c)], fill=GREEN, width=12)
    return f

def dots_ui(n, total, y=60, step=None, draw=None):
    """a row of `total` round slots, `n` of them lit (draw(d, x, cy) draws the lit icon)."""
    def f(img, d):
        stp = step or (110 if total <= 5 else 90); x0 = 100 if total <= 5 else 1920 / 2 - (total - 1) * stp / 2
        for k in range(total):
            x = x0 + k * stp; r = 40 if total <= 5 else 34
            d.ellipse([x - r, y, x + r, y + 2 * r], fill=(255, 245, 200) if k < n else (225, 225, 225), outline=OUTL, width=5)
            if k < n and draw: draw(d, x, y + r)
    return f


# ---------------- the frame pipeline ----------------
def render(m, t, beat=None, u=None, hook=False):
    W, H, FL = m.W, m.H, m.FL
    if beat is None: beat, u = m.TL.at(t)
    sc = ST.Scene(t, beat, u, m.TL.dur[beat], W, H); sc.hook = hook; sc.te = m.TL[beat] + u
    sc.bg = "main"; sc.scroll = 0.0; sc.back = []; sc.mid = []; sc.veil = 0.0; sc.night = 0.0; sc.light = None; sc.gy = FL
    m.setup(sc)
    m.V[beat](sc)
    img = m.background(sc)
    d = ImageDraw.Draw(img)
    for f in sc.back: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.under: f(img, d); d = ImageDraw.Draw(img)
    acts = sorted(sc.A.values(), key=lambda a: a.get("z", 0))
    shc = getattr(m, "SHADOW", (60, 90, 60))
    for a in acts:
        if a["feet"] > sc.gy - 300 and a["feet"] <= sc.gy + 40 and not a.get("nodraw") and not a.get("noshadow") and a["kind"] not in ("custom", "fizz", "star"):
            ST.shadow(d, a, sc.gy + 4, shc)
    for a in acts:
        if a.get("nodraw"): continue
        img = ST.draw_actor(img, a, t, m.MOUTH); d = ImageDraw.Draw(img)
        r = m.post_actor(img, d, a, t, sc)
        if isinstance(r, Image.Image): img = r
        d = ImageDraw.Draw(img)
    for f in sc.mid: f(img, d); d = ImageDraw.Draw(img)
    for f in sc.over: f(img, d); d = ImageDraw.Draw(img)
    if hasattr(m, "post_fx"):
        r = m.post_fx(img, sc)
        if isinstance(r, Image.Image): img = r
        d = ImageDraw.Draw(img)
    if sc.flash > 0:
        img = Image.blend(img, Image.new("RGB", img.size, (255, 255, 230)), clamp(sc.flash)); d = ImageDraw.Draw(img)
    if sc.veil > 0:
        img = Image.blend(img, Image.new("RGB", img.size, (255, 255, 255)), clamp(sc.veil)); d = ImageDraw.Draw(img)
    for (txt, x, y, sz, col, tt, stp) in sc.words:
        B.big_text(d, (x, y), txt, sz, col, pop(tt, 0.25) * (1 + 0.04 * math.sin(tt * 10)))
    img, cmap = ST.cam_apply(img, sc); d = ImageDraw.Draw(img)
    if sc.bubbles:
        for (t0, t1, who, txt, b) in m.DLGT:
            if t0 <= t < t1 and b == beat:
                a_ = sc.A.get(who if who != "all" else "kid")
                if a_ is None or a_.get("hide") or a_.get("nodraw"): continue
                hx, hy = ST.head_top(a_); hx, hy = cmap(hx, hy)
                if beat.startswith("try") and not sc.hook and hy < 470: hx = min(hx, W - 530)
                if abs(a_.get("rot", 0.0)) > 90: hy = 300; hx = min(hx, W - 400)
                if a_["x"] > W + 100: hx = W - 300
                if a_["x"] < -100: hx = 300
                if hasattr(m, "bubble_adjust"): hx, hy = m.bubble_adjust(who, a_, hx, hy, sc)
                ST.say(d, W, H, hx, max(hy, 300), txt, t - t0, who, t1 - t)
    if sc.karaoke is not None: K.karaoke(d, sc.karaoke, t, W, 1010, size=58)
    for f in sc.ui:
        r = f(img, d)
        if isinstance(r, Image.Image): img = r
        d = ImageDraw.Draw(img)
    return img

def frame(m, t):
    if t < m.HOOK:
        u = m.HOOK_U + t
        img = render(m, t, m.HOOK_BEAT, u, hook=True)
        img = S.hook_cam(img, t, m.HOOK_CX, m.HOOK_CY, 1.3, 1.4, 0.8, getattr(m, "HOOK_PUNCH", (0.4,)), 34)
        img = ST.hook_ui(img, t, m.HOOK_WORD, m.HOOK_COL, rw_txt=m.HOOK_RW)
        return B.cinematic(img, vignette=0.08)
    return B.cinematic(render(m, t), vignette=0.08)


# ---------------- chase runners ----------------
def runner(sc, name, x, feet, s, u, ph=0.0, **kw):
    p = dict(z=1 if name == "papa" else 2, mirror=True, arm=95 + 10 * math.sin(u * 4 + ph), arm_l=-95 - 10 * math.sin(u * 4 + ph),
             look=(30, -20), tilt=10 + 3 * math.sin(u * 4), run=1.0)
    if name == "papa": p["brows"] = 1
    p.update(kw)
    return sc.actor(name, name, x + 30 * math.sin(u * 1.3 + ph), feet - abs(math.sin(u * 5 + ph)) * 14, s, **p)

def chase_events(sc, P, Kd, u, lag, PXC, FL, evs, at):
    """evs: list of (kind, u_event, draw(d, x), layer, word, col) kind in hop/duck/slide/bump; returns the bump flag."""
    bumped = False
    for (kind, ue, draw, layer, word, col) in evs:
        x = at(ue); pu = ue + lag
        if -900 < x < 1920 + 900 and draw is not None:
            getattr(sc, layer).append(lambda img, d, x=x, draw=draw: draw(d, x))
        if kind == "hop":
            if pu - 0.3 < u < pu + 0.9:
                q = (u - pu + 0.3) / 1.2; P.update(feet=FL - 320 * math.sin(math.pi * q), arm=170, arm_l=-170, mouth=0.9, noshadow=True); sc.word(word, PXC, 200, 120, col, u - pu + 0.3)
            kq = u - pu - 0.95
            if 0 < kq < 1.2: Kd.update(feet=FL - 300 * math.sin(math.pi * kq / 1.2), noshadow=True)
        elif kind == "duck":
            if pu - 0.5 < u < pu + 0.6: P.update(feet=FL + 50, tilt=32, arm=60, arm_l=-60, brows=1); sc.word(word, PXC, 230, 120, col, u - pu + 0.5)
            kd = u - pu - 0.95
            if -0.5 < kd < 0.6: Kd.update(feet=FL + 30, tilt=30)
        elif kind == "slide":
            if pu - 0.2 < u < pu + 1.6:
                P.update(tilt=-25, arm=170, arm_l=-170, mouth=0.9, feet=FL - 10, run=0.0)
                if u < pu + 1.4: sc.word(word, PXC + 330, 380, 120, col, u - pu + 0.2)
        elif kind == "bump":
            if pu < u < pu + 1.2: P.update(mouth=0.9, brows=1, arm=170, arm_l=-170); sc.word(word, PXC + 200, 260, 110, col, u - pu)
            if u > pu + 0.3: bumped = True
    return bumped


# ---------------- a gentle sky + puffy clouds ----------------
def sky(d, W, y1, top=(120, 190, 245), bot=(215, 238, 255)):
    for y in range(0, y1, 6):
        q = y / y1; c = tuple(int(top[i] * (1 - q) + bot[i] * q) for i in range(3)); d.rectangle([0, y, W, y + 6], fill=c)
def cloud(d, x, y, s=1.0, col=(255, 255, 255), face=False, t=0.0):
    for (dx, dy, r) in ((-90, 10, 60), (-30, -30, 80), (50, -10, 70), (110, 20, 50), (10, 30, 70)):
        d.ellipse([x + (dx - r) * s, y + (dy - r) * s, x + (dx + r) * s, y + (dy + r) * s], fill=col)
    if face:
        for sx in (-1, 1): d.ellipse([x + sx * 34 * s - 8 * s, y - 6 * s, x + sx * 34 * s + 8 * s, y + 12 * s], fill=OUTL)
        d.arc([x - 22 * s, y + 4 * s, x + 22 * s, y + 34 * s], 20, 160, fill=OUTL, width=max(2, int(4 * s)))


# ---------------- Poppy's FLUFF POWER cushion (a giant soft wool cloud on the ground) ----------------
def fluff_cushion(d, x, base, k=1.0, t=0.0, wig=0.0):
    """k 0..1 grows the cushion (0 = nothing); wig shakes it (a hidden friend inside)."""
    if k < 0.04: return
    w, h = 300 * k, 210 * k; cy = base - h * 0.55
    jx = 10 * math.sin(t * 30) * wig
    bumps = []
    for j in range(13):
        a = math.pi + math.pi * j / 12
        bumps.append((x + jx + w * math.cos(a), cy + h * 0.75 * math.sin(a), (70 + 18 * (j % 3)) * k))
    rr = max(2, min(int(60 * k), int((base - cy) / 2) - 2)); top = cy - h * 0.62
    for (bx, by, r) in bumps: d.ellipse([bx - r - 8, by - r - 8, bx + r + 8, by + r + 8], fill=OUTL)
    d.rounded_rectangle([x + jx - w - 8, cy - 8, x + jx + w + 8, base + 8], radius=rr + 8, fill=OUTL)
    for (bx, by, r) in bumps: d.ellipse([bx - r, by - r, bx + r, by + r], fill=S.PL_C)
    d.rounded_rectangle([x + jx - w, cy, x + jx + w, base], radius=rr, fill=S.PL_C)
    d.ellipse([x + jx - w * 0.85, top, x + jx + w * 0.85, cy + h * 0.3], fill=S.PL_C)
    for j in range(6):
        a = math.pi + math.pi * (j + 0.5) / 6; bx, by = x + jx + w * 0.6 * math.cos(a), cy + h * 0.4 * math.sin(a) + 20 * k
        d.arc([bx - 40 * k, by - 24 * k, bx + 40 * k, by + 24 * k], 20, 160, fill=S.PL_CS, width=max(2, int(6 * k)))


# ---------------- Sunny the Duckling helpers (2026-12-26) ----------------
WATER = (120, 200, 255); WATER_D = (70, 150, 225)
def splash(mix, st, amp=0.22): S.sunny_splash_sfx(mix, st, amp)
def quack(mix, st, amp=0.12, n=2): S.sunny_quack_sfx(mix, st, amp, n)
def _col(d, x0, y0, x1, y1, r0, r1, col, n=16):
    for j in range(n):
        q = j / (n - 1); r = r0 + (r1 - r0) * q; x = x0 + (x1 - x0) * q; y = y0 + (y1 - y0) * q
        d.ellipse([x - r - 6, y - r - 6, x + r + 6, y + r + 6], fill=OUTL)
    for j in range(n):
        q = j / (n - 1); r = r0 + (r1 - r0) * q; x = x0 + (x1 - x0) * q; y = y0 + (y1 - y0) * q
        d.ellipse([x - r, y - r, x + r, y + r], fill=col)
def splash_back(d, x, base, k=1.0, t=0.0, w=420):
    """Sunny's SPLISH-SPLASH (back layer): a puddle + tall water columns behind whoever lands in it."""
    if k <= 0.02: return
    d.ellipse([x - (w + 80) * k, base - 50 * k, x + (w + 80) * k, base + 24 * k], fill=WATER, outline=OUTL, width=6)
    for j in range(7):
        a = math.pi * (0.1 + 0.8 * j / 6); h = (300 + 160 * math.sin(j * 1.9) ** 2) * k * (1 + 0.05 * math.sin(t * 9 + j))
        x0 = x + w * math.cos(a) * k
        _col(d, x0, base - 20, x0 + 70 * math.cos(a), base - 20 - h, 50 * k + 4, 18 * k + 3, WATER)
        d.ellipse([x0 + 80 * math.cos(a) - 14, base - 40 - h - 40 * k, x0 + 80 * math.cos(a) + 14, base - 12 - h - 40 * k], fill=WATER, outline=OUTL, width=4)
def splash_front(d, x, base, k=1.0, t=0.0, w=420):
    """front layer: short water columns + flying drops in front of the feet."""
    if k <= 0.02: return
    for j in range(5):
        a = math.pi * (0.15 + 0.7 * j / 4); h = (110 + 50 * math.sin(j * 2.3) ** 2) * k
        x0 = x + (w - 60) * math.cos(a) * k
        _col(d, x0, base + 10, x0 + 40 * math.cos(a), base - h, 40 * k + 4, 14 * k + 3, WATER, 10)
    for j in range(8):
        a = math.pi * (0.05 + 0.9 * j / 7); r = (w + 140) * k
        px, py = x + r * math.cos(a), base - 200 - 260 * math.sin(a) * k + 20 * math.sin(t * 6 + j)
        d.ellipse([px - 16, py - 20, px + 16, py + 20], fill=WATER, outline=OUTL, width=4)
def kiddie_pool(d, x, base, s=1.0, water=True):
    """a round inflatable kiddie pool (blue + white rings)."""
    w, h = 300 * s, 70 * s
    d.ellipse([x - w, base - 2 * h - 30 * s, x + w, base], fill=(90, 185, 245), outline=OUTL, width=6)
    d.ellipse([x - w * 0.86, base - 2 * h - 14 * s, x + w * 0.86, base - 40 * s], fill=WATER if water else (230, 240, 250), outline=OUTL, width=5)
    for k in range(5):
        a = math.pi * (0.1 + 0.8 * k / 4); px, py = x + w * 0.93 * math.cos(a), base - h - 15 * s + (h + 6 * s) * math.sin(a)
        d.ellipse([px - 26 * s, py - 14 * s, px + 26 * s, py + 14 * s], fill=(255, 255, 255))
    if water:
        for k in range(3): d.arc([x - w * 0.5 + 160 * s * k - 50 * s, base - 2 * h + 10 * s, x - w * 0.5 + 160 * s * k + 50 * s, base - 2 * h + 50 * s], 200, 340, fill=(255, 255, 255), width=4)


# ---------------- Penny's SUPER SNIFFER (2026-12-27) ----------------
def sniff(mix, st, amp=0.22): S.penny_sniff_sfx(mix, st, amp)
def oink(mix, st, amp=0.14, n=2): S.penny_oink_sfx(mix, st, amp, n)
def sniffs(mix, st, amp=0.14, n=3): S.penny_sniffs_sfx(mix, st, amp, n)
SCENT = [(255, 190, 60), (120, 200, 255), (150, 220, 110)]
def scent_trail(d, x0, y0, x1, y1, k=1.0, t=0.0, wave=40):
    """a wavy 3-colour scent trail from (x0, y0) (the lost thing) to (x1, y1) (Penny's nose); k 0..1 grows it from
    the lost thing toward the nose; little dots run along it."""
    if k < 0.03: return
    for j, col in enumerate(SCENT):
        pts = []
        for i in range(25):
            q = i / 24 * k
            pts.append((x0 + (x1 - x0) * q, y0 + (y1 - y0) * q + (j - 1) * 14 + wave * math.sin(q * 10 - t * 6 + j)))
        d.line(pts, fill=OUTL, width=14, joint="curve"); d.line(pts, fill=col, width=8, joint="curve")
        ph = (t * 0.8 + j / 3) % 1.0
        if ph < k:
            x, y = pts[min(24, int(ph / max(k, 1e-3) * 24))]
            d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=col, outline=OUTL, width=4)
def found_burst(d, x, y, q, r=90):
    """a yellow 'FOUND IT!' sparkle burst (q 0..1)."""
    if q <= 0 or q >= 1: return
    for k in range(8):
        a = k * math.pi / 4; r0, r1 = r * (0.3 + 0.7 * q), r * (0.6 + 0.9 * q)
        d.line([(x + r0 * math.cos(a), y + r0 * math.sin(a)), (x + r1 * math.cos(a), y + r1 * math.sin(a))], fill=OUTL, width=14)
        d.line([(x + r0 * math.cos(a), y + r0 * math.sin(a)), (x + r1 * math.cos(a), y + r1 * math.sin(a))], fill=YEL, width=8)
    B.star(d, x, y, 34 * (1 - q * 0.3), YEL)


# ---------------- Oscar the Otter (2026-12-28) ----------------
OSC = (10, 140, 150)
def squeak(mix, st, amp=0.12, n=2): S.oscar_squeak_sfx(mix, st, amp, n)
def juggle(mix, st, amp=0.2): S.oscar_juggle_sfx(mix, st, amp)
def binks(mix, st, amp=0.12, n=4, gap=0.31): S.oscar_binks_sfx(mix, st, amp, n, gap)
def juggle_loop(d, x, y, t, items, w=260, h=220, draw=None):
    """draw `items` looping in a juggling cascade centred at scene (x, y) (y = bottom of the loop).
    items: list of colours (balls) or of any objects passed to draw(d, ix, iy, item, k)."""
    n = len(items)
    for k, it in enumerate(items):
        ph = (t * 1.6 + k / n) % 1.0
        if ph < 0.5: q = ph / 0.5; ix = x - w / 2 + w * q; iy = y - 4 * h * q * (1 - q)
        else: q = (ph - 0.5) / 0.5; ix = x + w / 2 - w * q; iy = y + 30 * math.sin(math.pi * q)
        if draw is not None: draw(d, ix, iy, it, k)
        else:
            d.ellipse([ix - 22, iy - 22, ix + 22, iy + 22], fill=it, outline=OUTL, width=4)
            d.ellipse([ix - 12, iy - 14, ix - 4, iy - 6], fill=(255, 255, 255))


# ---------------- Hazel the Squirrel (2026-12-29): TAIL TWIRL wind ----------------
HZC = (200, 85, 25)
def twirl(mix, st, amp=0.2): S.hazel_twirl_sfx(mix, st, amp)
def whirr(mix, st, dur=1.0, amp=0.1): S.hazel_whirr_sfx(mix, st, dur, amp)
def chitter(mix, st, amp=0.12, n=4): S.hazel_chitter_sfx(mix, st, amp, n)
LEAFC = [(240, 150, 40), (230, 80, 50), (250, 200, 60), (120, 190, 70)]
def wind(d, x0, y0, x1, y1, k=1.0, t=0.0, w=150, leaves=True, n=5):
    """a gust from (x0, y0) to (x1, y1): wavy white streaks with curly ends flowing along the way + spinning leaves.
    k 0..1 = strength (fades the gust in/out)."""
    if k <= 0.02: return
    dx, dy = x1 - x0, y1 - y0; Ln = math.hypot(dx, dy) or 1.0; ux, uy = dx / Ln, dy / Ln; px, py = -uy, ux
    for j in range(n):
        off = (j - (n - 1) / 2) / max(1, (n - 1) / 2) * w * 0.5
        ph = (t * 1.6 + j * 0.37) % 1.0; a0 = ph * 0.75; a1 = min(1.0, a0 + 0.3 * k + 0.05)
        pts = []
        for i in range(12):
            q = a0 + (a1 - a0) * i / 11; wav = 18 * math.sin(q * 14 + t * 6 + j)
            pts.append((x0 + dx * q + px * (off + wav), y0 + dy * q + py * (off + wav)))
        d.line(pts, fill=(255, 255, 255), width=max(3, int(10 * k)), joint="curve")
        ex, ey = pts[-1]; r = 18 * k + 6
        d.arc([ex - r, ey - r, ex + r, ey + r], 200, 520 % 360 + 160, fill=(255, 255, 255), width=max(3, int(7 * k)))
    if leaves:
        for j in range(4):
            q = (t * 0.9 + j * 0.25) % 1.0; lx = x0 + dx * q + px * w * 0.4 * math.sin(q * 9 + j); ly = y0 + dy * q + py * w * 0.4 * math.sin(q * 9 + j)
            a = t * 8 + j * 1.7; ca, sa = math.cos(a), math.sin(a); col = LEAFC[j % 4]
            pts = [(lx + 26 * ca, ly + 26 * sa), (lx - 10 * sa, ly + 10 * ca), (lx - 26 * ca, ly - 26 * sa), (lx + 10 * sa, ly - 10 * ca)]
            d.polygon(pts, fill=col, outline=OUTL); d.line([pts[0], pts[2]], fill=OUTL, width=2)
def hover(t, amp=16.0, sp=2.6): return amp * math.sin(t * sp)

# ---- Pom the Panda (2026-12-30) ----
PMC = (60, 60, 85)
def roll(mix, st, amp=0.2): S.pom_roll_sfx(mix, st, amp)
def rumble(mix, st, dur=1.0, amp=0.1): S.pom_rumble_sfx(mix, st, dur, amp)
def giggle(mix, st, amp=0.12, n=3): S.pom_giggle_sfx(mix, st, amp, n)
def pboing(mix, st, amp=0.2): S.pom_boing_sfx(mix, st, amp)
