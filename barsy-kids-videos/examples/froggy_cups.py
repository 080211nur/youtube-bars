"""Vertical Short: WHERE IS FROGGY? — 3-cup shell game. Round 1 fair (Froggy found),
round 2 FASTER (Froggy sneaks out mid-shuffle, Little Star is under the cup), twist: Froggy is on Papa's head."""
import math, os, random, sys
import numpy as np
from PIL import Image, ImageDraw
SKILL = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts")
sys.path.insert(0, SKILL)
import barsy_lib as B

W, H = 1080, 1920
BEAT = 0.4                      # 150 bpm
TABLE_Y = 1330                  # table top (cups stand here)
SLOT_X = [215, 540, 865]
CUP_H, CUP_WB, CUP_WT = 300, 280, 190
LIFT = 240

# ---------------- timeline ----------------
HOOK_DROP = 1.1                 # cup comes down over Froggy
S1, SW1, N1 = 2.0, 0.7, 6       # shuffle round 1
SWAPS1 = [(0, 1), (1, 2), (0, 2), (0, 1), (1, 2), (0, 1)]
G1 = S1 + SW1 * N1              # 6.2 guess
R1_WRONG, R1_RIGHT = G1 + 2.8, G1 + 4.2      # 9.0, 10.4
FAST = 12.4                     # FASTER banner, Froggy hops to middle, cup drops at FAST+0.8
S2, SW2, N2 = 13.4, 0.36, 10
SWAPS2 = [(0, 2), (0, 1), (1, 2), (0, 1), (0, 2), (1, 2), (0, 1), (0, 2), (1, 2), (0, 1)]
ESCAPE = S2 + 2.4               # Froggy sneaks out of the back (clue!)
G2 = S2 + SW2 * N2              # 17.0
R2_STAR = G2 + 2.2              # 19.2 lift -> Little Star
R2_EMPTY = R2_STAR + 1.7        # 20.9 the other two -> empty
PAPA = R2_EMPTY + 1.6           # 22.5 Papa walks in with Froggy on his head
END = PAPA + 3.3                # 25.8
TOTAL = END + 3.0               # 28.8

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))

def perm_after(swaps, n):
    """cup id at each slot after the first n swaps."""
    p = [0, 1, 2]
    for a, b in swaps[:n]: p[a], p[b] = p[b], p[a]
    return p

FROG_CUP = 1
END1 = perm_after(SWAPS1, N1); FROG_SLOT1 = END1.index(FROG_CUP)
WRONG_SLOT1 = next(s for s in (0, 2, 1) if s != FROG_SLOT1)
END2 = perm_after(SWAPS2, N2); STAR_SLOT2 = END2.index(FROG_CUP)

# ---------------- background ----------------
def make_bg():
    img = B.rays(W, H, (255, 205, 90), (255, 228, 140), n=24, cy=1000)
    d = ImageDraw.Draw(img)
    # light bulbs (game-show stage)
    for i in range(13):
        x = 40 + i * 83
        for y in (95, 1185):
            d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=(255, 250, 210), outline=B.OUTL, width=3)
    # floor
    d.rectangle([0, 1690, W, H], fill=(120, 80, 150))
    for k in range(9): d.line([(k * 140 - 200, H), (540 + (k - 4) * 60, 1690)], fill=(105, 68, 135), width=4)
    return img
BG = make_bg()
BULBS = [(40 + i * 83, y) for i in range(13) for y in (95, 1185)]

def bulbs(d, t):
    for j, (x, y) in enumerate(BULBS):
        on = (j + int(t * 6)) % 3 == 0
        if on: d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=(255, 235, 90))

def table(img):
    d = ImageDraw.Draw(img); O = B.OUTL
    d.rounded_rectangle([20, TABLE_Y - 40, W - 20, TABLE_Y + 40], radius=40, fill=(250, 250, 250), outline=O, width=7)
    # red/white checkered cloth
    top, bot = TABLE_Y + 30, 1700
    d.rectangle([40, top, W - 40, bot], fill=(255, 255, 255), outline=O, width=7)
    sq = 78
    for i in range(int((W - 80) / sq) + 1):
        for j in range(int((bot - top) / sq) + 1):
            if (i + j) % 2 == 0:
                x0, y0 = 40 + i * sq, top + j * sq
                d.rectangle([x0 + 4, y0, min(W - 44, x0 + sq), min(bot - 4, y0 + sq)], fill=(232, 70, 70))
    # scalloped hem
    for i in range(14):
        x = 40 + i * 77 + 38
        d.pieslice([x - 40, bot - 40, x + 40, bot + 40], 0, 180, fill=(232, 70, 70), outline=O, width=5)
    d.rounded_rectangle([20, TABLE_Y - 40, W - 20, TABLE_Y + 40], radius=40, fill=(250, 250, 250), outline=O, width=7)
    d.line([(60, TABLE_Y - 18), (W - 60, TABLE_Y - 18)], fill=(225, 225, 235), width=6)

def cup_layer(s=1.0, wobble=0.0):
    w_b, w_t, h = CUP_WB * s, CUP_WT * s, CUP_H * s
    L = Image.new("RGBA", (int(w_b + 40), int(h + 70)), (0, 0, 0, 0)); d = ImageDraw.Draw(L); O = B.OUTL
    cx = L.width / 2; yb = h + 40; yt = 40
    body = [(cx - w_b / 2, yb), (cx - w_t / 2, yt), (cx + w_t / 2, yt), (cx + w_b / 2, yb)]
    d.polygon(body, fill=(45, 110, 230), outline=O, width=max(3, int(7 * s)))
    # stripes + dots
    for k in (0.33, 0.66):
        y = yt + (yb - yt) * k; ww = w_t + (w_b - w_t) * k
        d.line([(cx - ww / 2 + 5, y), (cx + ww / 2 - 5, y)], fill=(255, 215, 60), width=max(3, int(16 * s)))
    for (u, v) in [(-0.22, 0.17), (0.2, 0.5), (-0.18, 0.82), (0.25, 0.86), (0.0, 0.5)]:
        y = yt + (yb - yt) * v; x = cx + u * (w_t + (w_b - w_t) * v)
        d.ellipse([x - 11 * s, y - 11 * s, x + 11 * s, y + 11 * s], fill=(255, 255, 255))
    # rim (bottom) and top knob
    d.rounded_rectangle([cx - w_b / 2 - 12 * s, yb - 22 * s, cx + w_b / 2 + 12 * s, yb + 8 * s], radius=int(14 * s), fill=(35, 90, 200), outline=O, width=max(3, int(6 * s)))
    d.ellipse([cx - 32 * s, yt - 36 * s, cx + 32 * s, yt + 14 * s], fill=(255, 215, 60), outline=O, width=max(3, int(6 * s)))
    # shine
    d.line([(cx - w_t / 2 + 22 * s, yt + 30 * s), (cx - w_b / 2 + 40 * s, yb - 50 * s)], fill=(140, 185, 255), width=max(3, int(12 * s)))
    if abs(wobble) > 0.3: L = L.rotate(wobble, resample=Image.BICUBIC, center=(cx, yb))
    return L

CUP_CACHE = {}
def paste_cup(img, x, base, s=1.0, wobble=0.0):
    key = (round(s, 2), round(wobble))
    if key not in CUP_CACHE:
        if len(CUP_CACHE) > 400: CUP_CACHE.clear()
        CUP_CACHE[key] = cup_layer(s, wobble)
    L = CUP_CACHE[key]
    img.paste(L, (int(x - L.width / 2), int(base - (CUP_H * s + 40))), L)

def shadow(img, x, y, w, k=1.0):
    sh = Image.new("RGBA", (int(w) + 4, int(w * 0.22) + 4), (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse([0, 0, sh.width - 1, sh.height - 1], fill=(60, 40, 60, int(70 * k)))
    img.paste(sh, (int(x - sh.width / 2), int(y - sh.height / 2)), sh)

def frog(img, x, base, s=0.55, rot=0.0):
    L = B.frog_img(s, rot)
    img.paste(L, (int(x - L.width / 2), int(base - L.height + 30 * s)), L)

def confetti(d, x, y, tt, n=26, seed=1):
    rnd = random.Random(seed)
    for i in range(n):
        a = rnd.uniform(-math.pi, 0); v = rnd.uniform(500, 1100)
        px = x + math.cos(a) * v * tt; py = y + math.sin(a) * v * tt + 900 * tt * tt
        c = B.RAINBOW[i % 6]; r = 10
        d.rectangle([px - r, py - r * 0.6, px + r, py + r * 0.6], fill=c)

def sparkle(d, x, y, r, t):
    for k in range(6):
        a = k * math.pi / 3 + t * 4
        B.star(d, x + r * math.cos(a), y + r * math.sin(a) * 0.6, 18, B.RAINBOW[k])

# ---------------- cup positions ----------------
def cups_state(t):
    """returns list of (x, base, scale, wobble, cup_id) and lift per cup id."""
    if t < S2:
        swaps, s0, sw, n = SWAPS1, S1, SW1, N1
    else:
        swaps, s0, sw, n = SWAPS2, S2, SW2, N2
    if FAST <= t < S2:   # reset for round 2
        swaps, n = [], 0
    k = int((t - s0) // sw) if t >= s0 else -1
    done = clamp(k, 0, n) if t >= s0 else 0
    perm = perm_after(swaps, done)
    pos = {perm[s]: [SLOT_X[s], TABLE_Y + 30, 1.0, 0.0] for s in range(3)}
    if 0 <= k < n and t >= s0:
        u = B.ease((t - s0 - k * sw) / sw)
        a, b = swaps[k]; ca, cb = perm[a], perm[b]
        xa, xb = SLOT_X[a], SLOT_X[b]; span = abs(xb - xa) / 325
        pos[ca] = [xa + (xb - xa) * u, TABLE_Y + 30 + 35 * math.sin(math.pi * u) * span, 1.0 + 0.1 * math.sin(math.pi * u), -8 * math.sin(math.pi * u) * (1 if xb > xa else -1)]
        pos[cb] = [xb + (xa - xb) * u, TABLE_Y + 30 - 70 * math.sin(math.pi * u) * span, 1.0 - 0.1 * math.sin(math.pi * u), 8 * math.sin(math.pi * u) * (1 if xb > xa else -1)]
    return pos, perm

def lift_amount(t, start, hold=None):
    if t < start: return 0.0
    up = B.ease((t - start) / 0.3)
    if hold is not None and t > start + hold: up *= 1 - B.ease((t - start - hold) / 0.3)
    return up

# ---------------- audio ----------------
TUNE = [523.25, 659.25, 783.99, 659.25, 880.0, 783.99, 659.25, 587.33]
BASS = [130.81, 130.81, 174.61, 196.0]

def build_audio(path):
    mix = B.Mixer(TOTAL)
    def groove(a, b, fast=False, melody=True):
        n = int((b - a) / (BEAT / 2))
        for i in range(n):
            st = a + i * BEAT / 2
            if i % 2 == 0:
                (mix.kick if (i // 2) % 2 == 0 else mix.snare)(st, 0.45 if (i // 2) % 2 == 0 else 0.18)
                mix.tone(st, BASS[(i // 8) % 4], BEAT * 0.9, 0.28, "bass")
            mix.hat(st, 0.06)
            if melody: mix.tone(st, TUNE[i % 8] * (1.5 if fast and i % 4 == 2 else 1), 0.22, 0.09, "toy")
    def ticktock(a, b):
        i = 0
        while a + i * 0.5 < b - 0.05:
            mix.tone(a + i * 0.5, 1568.0 if i % 2 == 0 else 1174.66, 0.12, 0.12, "pluck"); i += 1
    def drumroll(st, dur):
        for k in range(int(dur / 0.045)): mix.snare(st + k * 0.045, 0.05 + 0.18 * k * 0.045 / dur)
    # hook
    mix.chime(0.03, (783.99, 1046.5, 1318.5), 0.1)
    w = B.kid_voice([(0, "e"), (0.5, "e"), (1, "i")], [(0, 520), (0.5, 620), (1, 700)], 0.45, 0.35, 41)   # "where?"
    mix.add(0.25, w, mouth="kid")
    for k in range(3): mix.boing(0.15 + k * 0.28, 0.12)
    mix.sweep(HOOK_DROP - 0.35, 0.35, 900, 300, 0.18); mix.thud(HOOK_DROP, 0.7); mix.pop(HOOK_DROP + 0.05, 0.3)
    # round 1
    groove(S1, G1)
    for k in range(N1): mix.sweep(S1 + k * SW1 + 0.05, SW1 * 0.7, 400, 1000, 0.07)
    mix.add(G1 + 0.1, B.load_clip("your_turn"), mouth="kid")
    ticktock(G1 + 1.0, R1_WRONG - 0.7); drumroll(R1_WRONG - 0.7, 0.7)
    mix.sweep(R1_WRONG, 0.3, 300, 900, 0.15)
    for k, f in enumerate([392.0, 369.99, 349.23]): mix.tone(R1_WRONG + 0.35 + k * 0.22, f, 0.3, 0.16, "pluck")   # "oops" wah-wah
    mix.sweep(R1_RIGHT, 0.3, 300, 900, 0.15); mix.pop(R1_RIGHT + 0.12, 0.5); mix.boing(R1_RIGHT + 0.15, 0.3)
    mix.chime(R1_RIGHT + 0.15, (1046.5, 1318.5, 1568.0, 2093.0), 0.11)
    mix.add(R1_RIGHT + 0.3, B.word_yay(), mouth="kid")
    for k in range(6): mix.clap(R1_RIGHT + 0.9 + k * 0.2, 0.3)
    # FASTER
    mix.riser(FAST, 1.0, 0.2); mix.boing(FAST + 0.2, 0.2); mix.sweep(FAST + 0.45, 0.35, 900, 300, 0.15); mix.thud(FAST + 0.8, 0.6)
    groove(S2, G2, fast=True)
    for k in range(N2): mix.sweep(S2 + k * SW2 + 0.03, SW2 * 0.7, 500, 1300, 0.06)
    mix.boing(ESCAPE, 0.22); mix.sweep(ESCAPE + 0.05, 0.5, 600, 1400, 0.08)
    mix.add(G2 + 0.1, B.load_clip("your_turn"), mouth="kid")
    ticktock(G2 + 0.9, R2_STAR - 0.6); drumroll(R2_STAR - 0.6, 0.6)
    mix.sweep(R2_STAR, 0.3, 300, 900, 0.15); mix.chime(R2_STAR + 0.12, (1568.0, 2093.0, 2637.0, 3136.0), 0.1)
    mix.add(R2_STAR + 0.35, B.word_wow(), mouth="kid")
    mix.sweep(R2_EMPTY, 0.3, 300, 900, 0.15)
    for k, f in enumerate([233.08, 220.0, 207.65, 196.0]):         # sad trombone
        i0 = R2_EMPTY + 0.35 + k * 0.3; n2 = int((0.28 if k < 3 else 0.8) * B.SR); tt = np.arange(n2) / B.SR
        saw = 2 * ((np.cumsum(f * (1 + (0.02 * np.sin(2 * np.pi * 6 * tt) if k == 3 else 0))) / B.SR) % 1) - 1
        mix.add(i0, 0.16 * saw * np.minimum(1, tt / 0.02) * np.exp(-tt * (1.5 if k == 3 else 4)))
    # Papa walks in (tiptoe steps), Froggy revealed
    for k in range(5): mix.tone(PAPA + k * 0.25, [392.0, 440.0, 493.88, 523.25, 587.33][k], 0.15, 0.12, "pluck")
    mix.scratch(PAPA + 1.2, 0.3); mix.boing(PAPA + 1.25, 0.3)
    mix.add(PAPA + 1.5, B.load_clip("ha_ha_ha"), mouth="kid")
    groove(PAPA + 1.3, TOTAL)
    mix.chime(END, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.1)
    for k in range(8): mix.clap(END + 0.4 + k * 0.2, 0.28)
    return mix.save(path)

MOUTH = {}

# ---------------- frame ----------------
BARSY_X, BARSY_FEET, BARSY_S = 540, 1285, 1.1

def frame(t):
    img = BG.copy(); d = ImageDraw.Draw(img); bulbs(d, t)
    km = B.mouth_at(MOUTH.get("kid"), t)
    bounce = abs(math.sin(math.pi * t / BEAT)) * 8

    # --- Barsy behind the table ---
    bx = BARSY_X; arm, arm_l, laugh, look, eyes, brows = 25, -28, False, (0, 0), "normal", 0
    if t < S1:
        arm, arm_l = 150, -150 if t < HOOK_DROP else -28
    elif t < G1 or S2 <= t < G2:
        # eyes follow the frog cup
        pos, _ = cups_state(t); look = (int((pos[FROG_CUP][0] - 540) / 25), 4)
    elif t < R1_WRONG:
        arm = 110 + 15 * math.sin(t * 6)
    elif t < FAST:
        if t >= R1_RIGHT + 0.3: arm, arm_l, laugh = 160, -160, True
    elif t < S2:
        arm = 140
    elif t < R2_STAR:
        arm = 110 + 15 * math.sin(t * 6)
    elif t < R2_EMPTY:
        arm, arm_l, eyes = 150, -150, "normal"
    elif t < PAPA + 1.2:
        arm, arm_l, brows = 70, -70, 1            # shrug "where?!"
        look = (8 * math.sin(t * 5), 0)
    else:
        arm, arm_l, laugh = 160, -160, True
        bx = BARSY_X - 270 * B.ease((t - PAPA) / 0.6)
    B.put(img, "kid", BARSY_S, bx, BARSY_FEET - bounce * (0.4 if t > PAPA + 1.2 or (R1_RIGHT < t < FAST) else 0.15), mirror=True,
          arm=arm, arm_l=arm_l, laugh=laugh, look=look, eyes=eyes, brows=brows, mouth=km if not laugh else 0, blink=(t % 3.1) < 0.12)

    # --- Papa (twist) ---
    if t >= PAPA:
        tp = t - PAPA
        px = W + 260 - 500 * B.ease(tp / 1.0)
        pfeet = 1300 - (abs(math.sin(tp * 9)) * 18 if tp < 1.0 else abs(math.sin(math.pi * t / BEAT)) * 10)
        look_up = tp > 1.2
        B.put(img, "papa", 1.05, px, pfeet, arm=150 if look_up else 25, arm_l=-28, laugh=tp > 2.2,
              look=(0, -14) if look_up else (0, 0), brows=1 if look_up else 0, mouth=0.8 if 1.2 < tp < 2.2 else 0)
        hy = B.head_y(1.05, pfeet)
        fr = 8 * math.sin(t * 8)
        frog(img, px - 10, hy - 175 - abs(math.sin(t * 5)) * (25 if tp > 1.2 else 0), 0.62, fr)
        d = ImageDraw.Draw(img)

    table(img)
    # --- items on the table (behind cups) ---
    pos, perm = cups_state(t)
    lifts = {0: 0.0, 1: 0.0, 2: 0.0}
    under = {}                                   # cup id -> what is under it
    if t < FAST:
        under[FROG_CUP] = "frog"
    elif t < ESCAPE:
        under[FROG_CUP] = "frog"
    elif t >= R2_STAR - 0.1:
        under[FROG_CUP] = "star"
    # lifts
    if t < HOOK_DROP:
        lifts[FROG_CUP] = 1.0 - B.ease((t - (HOOK_DROP - 0.35)) / 0.35) if t > HOOK_DROP - 0.35 else 1.0
    if R1_WRONG <= t < FAST:
        lifts[END1[WRONG_SLOT1]] = lift_amount(t, R1_WRONG, 1.0)
        lifts[END1[FROG_SLOT1]] = lift_amount(t, R1_RIGHT)
    if FAST <= t < S2:
        lifts[FROG_CUP] = B.ease((t - FAST) / 0.25) * (1.0 - (B.ease((t - (FAST + 0.45)) / 0.35) if t > FAST + 0.45 else 0.0))
        if FROG_SLOT1 != 1: lifts[FROG_SLOT1] = 1.0 - B.ease((t - FAST) / 0.3)
    if t >= R2_STAR:
        lifts[END2[STAR_SLOT2]] = lift_amount(t, R2_STAR)
        for s in range(3):
            if s != STAR_SLOT2: lifts[END2[s]] = lift_amount(t, R2_EMPTY)
    if t >= R1_RIGHT and t < FAST:   # cups that came up stay up
        pass

    for cid in (0, 1, 2):
        x, base, s, wob = pos[cid]
        what = under.get(cid)
        if FAST <= t < S2 and cid == FROG_CUP:
            # Froggy hops from where he was found to the middle
            fx0 = SLOT_X[FROG_SLOT1]; u = clamp((t - FAST) / 0.4)
            fx = fx0 + (540 - fx0) * B.ease(u); fy = TABLE_Y + 30 - 160 * math.sin(math.pi * u)
            frog(img, fx, fy - 10, 0.85, 0); continue
        if what == "frog" and lifts[cid] > 0.05:
            ex = 0
            if R1_RIGHT <= t < FAST:
                tt = t - R1_RIGHT; ex = 120 * abs(math.sin(tt * 6)) * math.exp(-tt * 0.8) if tt > 0.15 else 0
            frog(img, x, base - 10 - ex, 0.85, 10 * math.sin(t * 9) if t > R1_RIGHT else 0)
        elif what == "star" and lifts[cid] > 0.05:
            tt = t - R2_STAR; r = 120 * min(1, 0.3 + tt * 3)
            sy = base - 140 - 60 * abs(math.sin(tt * 5)) * math.exp(-tt * 0.7)
            d = ImageDraw.Draw(img); B.star_char(d, x, sy, r, 0.15 * math.sin(tt * 7))
            sparkle(d, x, sy, 150, t)

    # --- cups ---
    fly = 2200 * B.ease((t - (R2_EMPTY + 1.0)) / 0.5) if t > R2_EMPTY + 1.0 else 0.0
    order = sorted((0, 1, 2), key=lambda c: pos[c][1])    # back cups first
    for cid in order:
        x, base, s, wob = pos[cid]
        lift = lifts[cid]
        if fly > 0: pass
        elif lift < 0.98: shadow(img, x, base - 5, CUP_WB * s * (1 - 0.4 * lift), 1 - lift)
        else: shadow(img, x, base - 5, CUP_WB * s * 0.6, 0.3)
        tilt = wob
        if S2 + 1.0 < t < S2 + 2.4 and cid == FROG_CUP:   # cup jiggles... someone is moving inside!
            tilt += 4 * math.sin(t * 40)
        if ESCAPE <= t < ESCAPE + 0.35 and cid == FROG_CUP:
            tilt += 14 * math.sin(math.pi * (t - ESCAPE) / 0.35)
        side = (x > 600) - (x < 480)
        tilt += -side * 16 * lift
        if fly > 0: tilt += -side * 25 * min(1, fly / 600)
        paste_cup(img, x + side * 40 * lift + side * fly * 0.25, base - LIFT * lift - fly, s, tilt)
    d = ImageDraw.Draw(img)

    # --- Froggy sneaking out (clue) ---
    if ESCAPE <= t < ESCAPE + 0.9:
        u = (t - ESCAPE) / 0.9
        x0 = pos[FROG_CUP][0]
        fx = x0 + (W + 120 - x0) * u; fy = TABLE_Y - 120 - 420 * math.sin(math.pi * u)
        frog(img, fx, fy, 0.5, -30 * u); d = ImageDraw.Draw(img)
        B.bubble(d, min(fx, 900), fy - 190, "shh!", (60, 185, 80), 0.55)

    # --- captions / overlays ---
    cap = None; cap_t = 0
    if t < S1:
        B.rainbow_text(d, W / 2, 300, "WHERE IS", 140, max(0.92, B.pop(t, 0.25)))
        B.big_text(d, (W / 2, 470), "FROGGY?", 170, (60, 185, 80), max(0.92, B.pop(t - 0.1, 0.25)))
    elif t < G1:
        cap, cap_t = ("Watch the cups!", (255, 255, 255)), S1
    elif t < R1_WRONG:
        cap, cap_t = ("Which cup?", (45, 110, 230)), G1
    elif t < R1_RIGHT:
        if t > R1_WRONG + 0.35: B.bubble(d, SLOT_X[WRONG_SLOT1], 760, "Oops!", (250, 140, 30), B.pop(t - R1_WRONG - 0.35, 0.3) * 0.9)
        cap, cap_t = ("Which cup?", (45, 110, 230)), G1
    elif t < FAST:
        cap, cap_t = ("YAY! FROGGY!", (60, 185, 80)), R1_RIGHT + 0.2
        confetti(d, SLOT_X[FROG_SLOT1], TABLE_Y - 120, t - R1_RIGHT - 0.1)
    elif t < S2:
        z = B.pop(t - FAST, 0.3)
        B.big_text(d, (W / 2, 380), "FASTER!", 190 if int(t * 8) % 2 == 0 else 175, (232, 52, 52), z)
    elif t < G2:
        cap, cap_t = ("Super FAST!", (232, 52, 52)), S2
        for k in range(7):          # speed lines
            y = 760 + k * 70; xx = (t * 2600 + k * 397) % (W + 600) - 300
            d.line([(xx, y), (xx + 220, y)], fill=(255, 255, 255), width=8)
    elif t < R2_STAR:
        cap, cap_t = ("Which cup?", (45, 110, 230)), G2
    elif t < R2_EMPTY:
        cap, cap_t = ("STAR?!", (250, 160, 20)), R2_STAR + 0.1
    elif t < PAPA + 1.2:
        cap, cap_t = ("Where is Froggy?!", (232, 52, 52)), R2_EMPTY + 0.2
        for k, s in enumerate(range(3)):
            if s != STAR_SLOT2 and t > R2_EMPTY + 0.3:
                d.text((SLOT_X[s], TABLE_Y - 110), "?", font=B.font(110), fill=B.OUTL, anchor="mm")
    elif t < END:
        cap, cap_t = ("On PAPA'S head!", (60, 185, 80)), PAPA + 1.2
        tp = t - PAPA
        B.bubble(d, 950, 470 + 10 * math.sin(t * 4), "Hi!", (60, 185, 80), B.pop(tp - 1.4, 0.3) * 0.6)
    else:
        te = t - END
        B.rainbow_text(d, W / 2, 330, "Play again?", 130, B.pop(te, 0.35))
        for j in range(10):
            a = j * 0.628 + te * 1.4
            B.star(d, W / 2 + 440 * math.cos(a), 340 + 150 * math.sin(a), 22, B.RAINBOW[j % 6])
        B.subscribe_button(d, W / 2, 520, B.pop(te - 0.6, 0.4))
    if cap:
        B.big_text(d, (W / 2, 330), cap[0], 112 if len(cap[0]) < 14 else 92, cap[1], B.pop(t - cap_t, 0.3))

    # numbers under the cups while guessing + countdown
    for (g0, g1) in ((G1, R1_WRONG), (G2, R2_STAR)):
        if g0 <= t < g1:
            for s in range(3):
                z = B.pop(t - g0 - 0.15 * s, 0.3)
                yy = TABLE_Y + 150 + 8 * math.sin(t * 6 + s)
                d.ellipse([SLOT_X[s] - 62 * z, yy - 62 * z, SLOT_X[s] + 62 * z, yy + 62 * z], fill=(255, 255, 255), outline=B.OUTL, width=6)
                if z > 0.2: d.text((SLOT_X[s], yy), str(s + 1), font=B.font(84 * z), fill=B.RAINBOW[[0, 4, 3][s]], anchor="mm")
            cd_start = g0 + (1.0 if g0 == G1 else 0.9)
            if t >= cd_start:
                n = 3 - int((t - cd_start) / ((g1 - cd_start) / 3))
                if n >= 1:
                    ph = ((t - cd_start) / ((g1 - cd_start) / 3)) % 1
                    z = B.pop(ph * 0.6, 0.25)
                    d.ellipse([925 - 95 * z, 560 - 95 * z, 925 + 95 * z, 560 + 95 * z], fill=(232, 52, 52), outline=B.OUTL, width=7)
                    B.big_text(d, (925, 560), str(n), 130, (255, 255, 255), z)
    # progress: round dots
    for j in range(2):
        done = t >= (R1_RIGHT if j == 0 else PAPA + 1.2)
        cx_ = W / 2 - 40 + j * 80
        d.ellipse([cx_ - 22, 175 - 22, cx_ + 22, 175 + 22], fill=(60, 185, 80) if done else (255, 255, 255), outline=B.OUTL, width=4)
    return img

if __name__ == "__main__":
    out, mode = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    wav = os.path.join(out, "froggy_cups_audio.wav"); build_audio(wav); MOUTH.update(B.load_mouth(wav))
    print("TOTAL", TOTAL, "frog slot1", FROG_SLOT1, "wrong", WRONG_SLOT1, "star slot", STAR_SLOT2)
    if mode == "preview":
        ts = [float(x) for x in sys.argv[3].split(",")]
        print(B.contact_sheet(frame, ts, os.path.join(out, "froggy_prev.jpg"), 300))
    else:
        mp4 = os.path.join(out, "shorts_where_is_froggy.mp4")
        tmp = mp4.replace(".mp4", "_raw.mp4")
        B.render_video(frame, TOTAL, wav, tmp, size=(W, H), tmp_dir=os.path.join(out, ".chunks_froggy"))
        os.system(f'ffmpeg -nostdin -y -loglevel error -i "{tmp}" -c:v copy -af loudnorm=I=-15:TP=-1.5:LRA=11 -c:a aac -b:a 192k "{mp4}" && rm "{tmp}"')
        print(mp4)
