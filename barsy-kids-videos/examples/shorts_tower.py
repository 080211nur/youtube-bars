"""Shorts 9:16 ~30 s: TOWER TUMBLE — Barsy counts blocks 1..8 into a tall tower, it wobbles, Froggy hops on top:
CRASH (one block bonks Barsy). REWIND - the tower builds itself back, Little Star on top: perfect! Then Papa walks in...
ah... ah... ACHOO! - CRASH again. Everybody laughs. Original."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1080, 1920
FLOOR = 1760
S = 150; TX = 620; N = 8
KX, KS = 220, 0.8
DROP0, DGAP = 2.0, 1.05
LAND = [DROP0 + k * DGAP + 0.4 for k in range(N)]
WOB = LAND[-1] + 0.3                 # wobble starts
FROG = WOB + 1.4; CRASH = FROG + 0.7
REW = CRASH + 3.2; REW_END = REW + 1.8; STAR = REW_END + 0.4
PAPA = STAR + 1.4; SNEEZE = PAPA + 3.2
T_END = SNEEZE + 3.2; TOTAL = T_END + 3.4
COLS = [(232, 52, 52), (255, 150, 40), (255, 205, 40), (60, 185, 80), (45, 160, 230), (45, 90, 220), (150, 75, 200), (255, 120, 190)]

def home(k): return TX, FLOOR - S / 2 - k * S

def targets(seed, side):
    rnd = random.Random(seed); out = []
    for k in range(N):
        if side > 0: x = rnd.uniform(560, 1000)
        else: x = rnd.uniform(280, 600)
        out.append((x, FLOOR - S / 2 + 6, rnd.uniform(-60, 60) + 180 * side * rnd.choice([1, 2])))
    return out
T1 = targets(3, 1); T1[N - 1] = (KX + 230, FLOOR - S / 2 + 6, -200)
T2 = targets(9, -1)

def block_pose(k, t):
    """(x, y, angle, visible)"""
    if t < DROP0 + k * DGAP: return None
    hx, hy = home(k)
    if t < LAND[k]:
        u = clamp((t - DROP0 - k * DGAP) / 0.4); return hx, -200 + (hy + 200) * u * u, 0
    def wob(t):
        a = 0.0
        if WOB <= t < CRASH: a = math.sin((t - WOB) * 9) * (0.012 + 0.03 * clamp((t - WOB) / (CRASH - WOB)))
        if STAR + 0.5 <= t < SNEEZE: a = math.sin((t - STAR) * 7) * 0.006
        if SNEEZE - 1.6 <= t < SNEEZE: a = math.sin(t * 20) * 0.01 * clamp((t - SNEEZE + 1.6) / 1.6)
        return a
    def tower(t):
        a = wob(t); return hx + math.sin(a) * (k * S + S / 2) * 1.0, hy + (1 - math.cos(a)) * k * S, math.degrees(-a)
    def fly(p0, p1, u, height=420):
        x = p0[0] + (p1[0] - p0[0]) * u; y = p0[1] + (p1[1] - p0[1]) * u - height * math.sin(math.pi * u) * (0.5 + k / N)
        return x, y, p0[2] + (p1[2] - p0[2]) * u
    if t < CRASH: return tower(t)
    st = CRASH + (N - 1 - k) * 0.07
    if t < REW:
        if t < st: return tower(CRASH - 0.01)
        if k == N - 1:   # top block bonks Barsy's head, then drops next to him
            bonk = (KX + 30, B.head_y(KS, FLOOR + 20) - 150, -90)
            u = clamp((t - st) / 0.6)
            if u < 1: return fly(tower(CRASH - 0.01), bonk, ease(u), 300)
            u2 = clamp((t - st - 0.6) / 0.45); return fly(bonk, T1[k], u2, 120)
        return fly(tower(CRASH - 0.01), T1[k], ease(clamp((t - st) / 0.9)))
    if t < REW_END:   # rewind: everything flies home
        u = 1 - ease(clamp((t - REW) / 1.6)); return fly(tower(CRASH - 0.01), T1[k], u, 300)
    if t < SNEEZE: return tower(t)
    st = SNEEZE + (N - 1 - k) * 0.05
    if t < st: return tower(SNEEZE - 0.01)
    return fly(tower(SNEEZE - 0.01), T2[k], ease(clamp((t - st) / 0.8)), 360)

def star_pose(t):
    if t < STAR: return None
    tx, ty = TX, FLOOR - N * S - 90
    if t < STAR + 0.5:
        u = ease(clamp((t - STAR) / 0.5)); return tx, -150 + (ty + 150) * u, 0
    if t < SNEEZE: return tx, ty + 6 * math.sin(t * 3), 0.1 * math.sin(t * 2)
    u = (t - SNEEZE) / 1.2; return tx - 520 * u, ty - 300 * math.sin(math.pi * u * 0.9) + 500 * u * u, -6 * u

# ---------------- audio ----------------
def sneeze_noise(dur=0.5):
    n = int(dur * K.SR); x = np.random.RandomState(4).randn(n)
    x = np.convolve(x, np.ones(5) / 5, mode="same"); return x * np.exp(-np.arange(n) / K.SR * 5) * 0.9

def build_audio(path):
    mix = B.Mixer(TOTAL)
    for k in range(10): mix.thud(0.05 + k * 0.17, 0.15 + 0.03 * k)
    mix.sweep(0.1, 1.6, 300, 600, 0.06); mix.add(0.6, B.word_wow(), 0.7, mouth="kid")
    K.groove(mix, 1.8, T_END, 0.45, ["C", "F", "G", "C"], "bouncy", 0.5)
    for k, l in enumerate(LAND):
        mix.thud(l, 0.5); mix.tone(l, K.NOTE[["C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6"][k]], 0.3, 0.12, "toy")
        mix.add(l + 0.05, K.word([(0, "a")], [(0, 520 + 30 * k), (1, 470 + 30 * k)], 0.28, 0.35, k), 0.7, mouth="kid")
    for k in range(7): mix.tone(WOB + k * 0.35, K.NOTE[["G4", "A4"][k % 2]] / 2, 0.3, 0.05, "pluck")
    mix.add(WOB + 0.4, K.word([(0, "u"), (0.5, "o"), (1, "o")], [(0, 520), (0.5, 600), (1, 430)], 0.6, 0.4, 3), 0.8, mouth="kid")  # uh-oh
    mix.boing(FROG, 0.3); mix.boing(FROG + 0.55, 0.25)
    for k in range(N): mix.thud(CRASH + 0.5 + k * 0.08, 0.4)
    mix.poof(CRASH, 0.5); mix.snare(CRASH, 0.4); mix.boing(CRASH + 0.65, 0.35); mix.pop(CRASH + 0.65, 0.4)
    mix.add(CRASH + 1.5, B.load_clip("ha_ha_ha"), 0.9, mouth="kid")
    mix.scratch(REW - 0.1, 0.35); mix.sweep(REW, 1.6, 1500, 300, 0.08)
    for k in range(N): mix.tone(REW + 0.2 + k * 0.18, K.NOTE[["C6", "B5", "A5", "G5", "F5", "E5", "D5", "C5"][k]], 0.2, 0.08, "glock")
    mix.chime(STAR + 0.5, (1046.5, 1318.5, 1568.0, 2093.0), 0.1); mix.add(STAR + 0.9, B.word_yay(), 0.9, mouth="kid")
    for k in range(4): mix.tone(PAPA + k * 0.45, 110, 0.12, 0.12, "bass")
    mix.add(SNEEZE - 1.6, K.word([(0, "a"), (1, "a")], [(0, 220), (1, 300)], 0.55, 0.4, 7), 0.8, mouth="papa")
    mix.add(SNEEZE - 0.9, K.word([(0, "a"), (1, "a")], [(0, 240), (1, 340)], 0.65, 0.45, 8), 0.9, mouth="papa")
    mix.add(SNEEZE, sneeze_noise(), 0.9); mix.add(SNEEZE + 0.05, K.word([(0, "u"), (1, "u")], [(0, 300), (1, 200)], 0.4, 0.5, 9), 1.0, mouth="papa")
    for k in range(N): mix.thud(SNEEZE + 0.6 + k * 0.07, 0.35)
    mix.sweep(SNEEZE + 0.1, 1.0, 900, 200, 0.1); mix.add(SNEEZE + 1.3, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
    te = T_END
    for b in range(int((TOTAL - te) / 0.5)): mix.kick(te + b * 0.5, 0.45); mix.hat(te + b * 0.5 + 0.25)
    mix.chime(te + 0.05, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.1)
    return mix.save(path)

MOUTH = {}

def make_bg():
    img = B.gradient(W, H, (200, 235, 255), (235, 248, 255)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([700, 380, 1000, 640], radius=16, fill=(170, 220, 255), outline=OUTL, width=6)
    d.line([(850, 380), (850, 640)], fill=OUTL, width=5); d.line([(700, 510), (1000, 510)], fill=OUTL, width=5)
    for k in range(10): d.ellipse([60 + k * 100, 700, 90 + k * 100, 730], fill=B.RAINBOW[k % 6])
    d.rectangle([0, FLOOR - 40, W, H], fill=(225, 185, 130)); d.line([(0, FLOOR - 40), (W, FLOOR - 40)], fill=OUTL, width=5)
    d.ellipse([80, FLOOR - 50, 1000, FLOOR + 110], fill=(150, 205, 120), outline=OUTL, width=5)
    return img
BG = make_bg()

def draw_block(d, x, y, ang, k):
    a = math.radians(ang); c, s = math.cos(a), math.sin(a); h = S / 2 - 3
    pts = [(x + px * c - py * s, y + px * s + py * c) for px, py in ((-h, -h), (h, -h), (h, h), (-h, h))]
    d.polygon(pts, fill=COLS[k], outline=OUTL); d.line(pts + pts[:1], fill=OUTL, width=6)
    hi = [(x + px * c - py * s, y + px * s + py * c) for px, py in ((-h + 18, -h + 18), (h - 18, -h + 18), (h - 18, h - 18), (-h + 18, h - 18))]
    d.line(hi + hi[:1], fill=tuple(min(255, v + 60) for v in COLS[k]), width=5)
    d.text((x, y), str(k + 1), font=B.font(90), fill=(255, 255, 255), anchor="mm", stroke_width=5, stroke_fill=OUTL)

def frame(t):
    img = BG.copy(); d = ImageDraw.Draw(img)
    km = B.mouth_at(MOUTH.get("kid"), t); pm = B.mouth_at(MOUTH.get("papa"), t)
    hook = t < DROP0 - 0.2
    # Papa
    if t >= PAPA:
        u = ease(clamp((t - PAPA) / 1.3)); px = 1350 + (900 - 1350) * u
        pre = SNEEZE - 1.6 <= t < SNEEZE; after = t >= SNEEZE
        B.put(img, "papa", 0.85, px, FLOOR + 20 - (abs(math.sin(t * 8)) * 14 if u < 1 else 0), mirror=True,
              arm=40 if not after else 150, arm_l=-40, mouth=max(pm, 0.3 if pre else 0), eyes="half" if pre else "normal",
              tilt=(-10 * clamp((t - SNEEZE + 1.6) / 1.6) if pre else (12 if SNEEZE <= t < SNEEZE + 0.4 else 0)),
              brows=1 if pre else 0, laugh=t > SNEEZE + 1.3, look=(-14, 0))
        d = ImageDraw.Draw(img)
        if SNEEZE <= t < SNEEZE + 0.8:
            for k in range(7):
                yy = B.head_y(0.85, FLOOR + 20) + 40 + (k - 3) * 30; xx = 800 - 300 * clamp((t - SNEEZE) / 0.4) - k % 2 * 40
                d.line([(xx, yy), (xx + 140, yy)], fill=(255, 255, 255), width=10)
    # blocks
    if hook:
        for k in range(N):
            a = math.sin(t * 10) * 0.035; hx, hy = home(k)
            draw_block(d, hx + math.sin(a) * k * S, hy + (1 - math.cos(a)) * k * S, math.degrees(-a), k)
    else:
        poses = [(k, block_pose(k, t)) for k in range(N)]
        for k, p in poses:
            if p: draw_block(d, p[0], p[1], p[2], k)
    # Barsy
    bonked = CRASH + 0.6 <= t < REW
    cheer = (t >= STAR + 0.5 and t < PAPA + 0.8) or (t >= CRASH + 1.5 and t < REW) or t >= SNEEZE + 1.3
    count = any(l <= t < l + 0.45 for l in LAND)
    B.put(img, "kid", KS, KX, FLOOR + 20 - (abs(math.sin(t * 7)) * 30 if cheer and t >= T_END else 0), arm=150 if (cheer or count or hook) else 40,
          arm_l=-150 if (cheer or hook) else -40, mouth=km, laugh=cheer and km < 0.2, eyes="half" if bonked and t < CRASH + 1.5 else "normal",
          look=(14, -10), brows=1 if WOB + 0.3 <= t < CRASH else 0)
    d = ImageDraw.Draw(img)
    if bonked:   # dizzy stars
        hy = B.head_y(KS, FLOOR + 20) - 130
        for k in range(4):
            a = t * 5 + k * math.pi / 2; B.star(d, KX + 120 * math.cos(a), hy + 30 * math.sin(a), 22, (255, 215, 60))
    # Froggy
    if FROG <= t < REW:
        top = FLOOR - N * S
        if t < FROG + 0.6:
            u = clamp((t - FROG) / 0.6); fx = 1150 + (TX - 1150) * u; fy = FLOOR + (top - FLOOR) * u - 380 * math.sin(math.pi * u)
        elif t < CRASH + 0.1: fx, fy = TX + 8 * math.sin(t * 20), top
        else:
            u = clamp((t - CRASH - 0.1) / 0.9); fx = TX + 330 * u; fy = top + (FLOOR - top) * u * u - 200 * math.sin(math.pi * u)
        K.frog(img, fx, fy, 0.6, 360 * clamp((t - CRASH - 0.1) / 0.9) if t > CRASH + 0.1 else 0); d = ImageDraw.Draw(img)
    elif t >= REW:
        K.frog(img, 1000, FLOOR + 10 - (abs(math.sin(t * 6)) * 25 if (t > STAR + 0.5 and t < PAPA) or t > SNEEZE + 1.3 else 0), 0.55); d = ImageDraw.Draw(img)
    sp = star_pose(t)
    if sp: B.star_char(d, sp[0], sp[1], 80, sp[2])
    # texts
    if hook:
        B.big_text(d, (W / 2, 260), "Will it FALL?!", 130, (232, 52, 52), max(0.9, pop(t, 0.3)))
    elif t < WOB:
        k = sum(1 for l in LAND if l <= t)
        if k: B.big_text(d, (W / 2, 260), str(k), 220, COLS[k - 1], pop(t - LAND[k - 1], 0.25))
        else: B.big_text(d, (W / 2, 260), "Let's build!", 120, (45, 110, 230), pop(t - DROP0 + 0.2, 0.3))
    elif t < CRASH: B.big_text(d, (W / 2, 260), "Uh-oh...", 140, (150, 75, 200), pop(t - WOB, 0.3))
    elif t < REW: B.big_text(d, (W / 2, 260), "CRASH!", 200, (232, 52, 52), pop(t - CRASH, 0.25))
    elif t < STAR + 0.5: B.big_text(d, (W / 2, 260), "Again!", 150, (60, 185, 80), pop(t - REW, 0.3))
    elif t < SNEEZE - 1.6: B.big_text(d, (W / 2, 260), "Perfect!", 150, (255, 170, 30), pop(t - STAR - 0.5, 0.3))
    elif t < SNEEZE: B.big_text(d, (W / 2, 260), "Ah... ah...", 130, (150, 75, 200), pop(t - SNEEZE + 1.6, 0.3))
    elif t < T_END: B.big_text(d, (W / 2, 260), "ACHOO!", 200, (45, 110, 230), pop(t - SNEEZE, 0.25))
    else:
        te = t - T_END
        B.rainbow_text(d, W / 2, 260, "Build it again?", 110, pop(te, 0.3)); B.subscribe_button(d, W / 2, 470, pop(te - 0.6, 0.4))
    if t >= STAR + 0.5 and t < STAR + 1.5: K.confetti(d, TX, FLOOR - N * S - 100, t - STAR - 0.5, 30, seed=3)
    return img

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1), "CRASH", round(CRASH, 1), "SNEEZE", round(SNEEZE, 1))
    K.main(sys.modules[__name__], "shorts_tower_tumble", (W, H), lufs=-15)
