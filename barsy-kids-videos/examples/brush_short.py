"""Vertical Short: EWW! SUGAR BUGS! — Barsy's story with real voices + speed brushing."""
import math, os, random, sys
import numpy as np
from PIL import Image, ImageDraw
import teeth_kit as T
B = T.B

W, H = 1080, 1920
T_HOOK = 2.2
STORY = [("papa", "barsy_barsy", 2.6), ("kid", "yes_papa", 3.8), ("papa", "eating_sugar", 5.0), ("kid", "no_papa", 6.2), ("papa", "open_your_mouth", 7.4)]
T_BACK = 8.7; T_BRUSH = 9.6; T_CLEAN = 16.2; T_END = 19.4; TOTAL = 23.0
S_CLOSE = 0.85; CX, CY = 540, 1050
POS = T.bug_positions(S_CLOSE)
ORDER = sorted(range(len(POS)), key=lambda k: (POS[k][1] > 0, POS[k][0] if POS[k][1] < 0 else -POS[k][0]))   # top row L->R, then bottom R->L
POP = [None] * len(POS)
for i, k in enumerate(ORDER): POP[k] = T_BRUSH + 0.5 + i * (T_CLEAN - T_BRUSH - 1.0) / len(ORDER)

def build_audio(path):
    mix = B.Mixer(TOTAL)
    # hook: bugs giggling + "eww"
    for j in range(5):
        g = np.concatenate([B.kid_voice([(0, "i"), (1, "i")], [(0, 900 + 70 * j), (1, 820)], 0.09, 0.3, 50 + j * 3 + q) for q in range(3)])
        mix.add(0.15 + j * 0.35, g, 0.8)
    mix.add(1.2, B.kid_voice([(0, "i"), (0.3, "u"), (1, "u")], [(0, 600), (1, 420)], 0.6, 0.5, 61), 1.0)   # "ewww"
    mix.scratch(T_HOOK, 0.3); mix.sweep(T_HOOK, 0.4, 1500, 500, 0.12)
    for b in range(int((T_BACK - T_HOOK) / 0.5)):
        st = T_HOOK + 0.3 + b * 0.5; mix.tone(st, [392.0, 329.63, 392.0, 440.0][b % 4], 0.2, 0.08, "pluck")
    for spk, clip, st in STORY: mix.add(st, B.load_clip(clip), mouth=spk)
    mix.thud(T_BACK, 0.6)
    mix.add(T_BACK + 0.2, B.word_wow(), 0.9)
    # speed brushing: fast beat + scrub + pops
    beat = 60 / 150
    for b in range(int((T_CLEAN - T_BRUSH) / beat)):
        st = T_BRUSH + b * beat
        mix.kick(st, 0.5) if b % 2 == 0 else mix.snare(st, 0.2)
        mix.hat(st + beat / 2, 0.06); mix.tone(st, [130.81, 174.61, 196.0, 130.81][(b // 4) % 4] / 2, beat * 0.9, 0.3, "bass")
    n = int((T_CLEAN - T_BRUSH) * B.SR); tt = np.arange(n) / B.SR
    nz = np.random.randn(n); nz -= np.convolve(nz, np.ones(4) / 4, mode="same")
    mix.add(T_BRUSH, 0.09 * nz * (0.5 + 0.5 * np.sin(2 * np.pi * 5 * tt)) ** 2)
    for k, p in enumerate(POP): mix.pop(p, 0.35); mix.tone(p, 1046.5 + 90 * (ORDER.index(k) % 8), 0.2, 0.05, "bell")
    mix.chime(T_CLEAN, (1046.5, 1318.5, 1568.0, 2093.0, 2637.0), 0.12, 0.06)
    mix.tone(T_CLEAN + 0.5, 2637.0, 1.0, 0.1, "bell")
    mix.add(T_CLEAN + 0.9, B.load_clip("ha_ha_ha"), mouth="kid")
    for k in range(6): mix.clap(T_END + 0.2 + k * 0.2, 0.3)
    return mix.save(path)

MOUTH = {}
BG = T.bathroom(W, H, None)
_d = ImageDraw.Draw(BG); _d.rounded_rectangle([700, 930, 1080, 965], radius=12, fill=(250, 210, 120), outline=B.OUTL, width=5); T.sugar_bowl(_d, 900, 890, 1.0)
BG_PLAIN = T.bathroom(W, H, None)

def brush_between(img, head, hand, s, color=(232, 52, 52), paste=True):
    dx, dy = hand[0] - head[0], hand[1] - head[1]; L = math.hypot(dx, dy) + 1e-6
    ux, uy = dx / L, dy / L
    T.toothbrush(img, head[0] + ux * 180 * s, head[1] + uy * 180 * s, s, -math.degrees(math.atan2(uy, ux)), color, paste)

def frame(t):
    km = B.mouth_at(MOUTH.get("kid"), t); pm = B.mouth_at(MOUTH.get("papa"), t)
    if t < T_HOOK or T_BACK <= t < T_END:
        img = BG_PLAIN.copy()
        alive = [True] * len(POS) if t < T_BRUSH else [t < POP[k] for k in range(len(POS))]
        z = 1.0
        if t < T_HOOK: z = 1.08 + 0.04 * math.sin(t * 3)
        if T_BACK <= t < T_BACK + 0.4: z = 1.3 - 0.3 * B.ease((t - T_BACK) / 0.4)
        T.mouth_closeup(img, CX, CY, S_CLOSE * z, t, alive, POP, sparkle=1.0 if t >= T_CLEAN else 0.0, tongue_clean=t >= T_CLEAN)
        d = ImageDraw.Draw(img)
        if t < T_HOOK:
            B.big_text(d, (W / 2, 260), "EWW!", 190, (150, 75, 200), max(0.9, B.pop(t, 0.25)))
            B.big_text(d, (W / 2, 430), "SUGAR BUGS!", 120, (232, 52, 52), max(0.9, B.pop(t - 0.1, 0.25)))
        elif t < T_BRUSH:
            B.big_text(d, (W / 2, 300), "Brush them away!", 100, (60, 185, 80), B.pop(t - T_BACK - 0.2, 0.3))
        elif t < T_CLEAN:
            i = sum(1 for k in range(len(POS)) if t >= POP[k])
            k_next = ORDER[min(i, len(ORDER) - 1)]
            x, y, _ = POS[k_next]; prev = POS[ORDER[max(0, i - 1)]]
            hx, hy = CX + x + 40 * math.sin(t * 30), CY + y + 25 * math.cos(t * 30)
            T.foam(d, hx, hy, S_CLOSE, min(1, (t - T_BRUSH) / 2), t, i)
            brush_between(img, (hx, hy), (hx + 380, hy + 300), 0.95, paste=False)
            d = ImageDraw.Draw(img)
            left = len(POS) - i
            B.big_text(d, (W / 2, 300), "SCRUB SCRUB!", 110, B.RAINBOW[int(t * 4) % 6], 1.0)
            d.rounded_rectangle([W / 2 - 230, 400, W / 2 + 230, 480], radius=40, fill=(255, 255, 255), outline=B.OUTL, width=5)
            d.text((W / 2, 440), f"Bugs left: {left}", font=B.font(52), fill=(150, 75, 200), anchor="mm")
            for k in range(len(POS)):
                if 0 <= t - POP[k] < 0.35:
                    px, py, _ = POS[k]; B.bubble(d, CX + px + (60 if px < 0 else -60), CY + py - 110, "POP!", (232, 52, 52), B.pop(t - POP[k], 0.15) * 0.55)
        else:
            tc = t - T_CLEAN
            B.rainbow_text(d, W / 2, 300, "SPARKLY CLEAN!", 110, B.pop(tc, 0.3))
            if tc > 0.9: B.big_text(d, (W / 2, 1650), "HA HA HA!", 120, (250, 140, 30), B.pop(tc - 0.9, 0.3))
            for j in range(10):
                a = j * 0.628 + tc * 1.4
                B.star(d, W / 2 + 470 * math.cos(a), CY + 560 * math.sin(a), 26, B.RAINBOW[j % 6])
        return img
    if t < T_BACK:   # story with real voices
        img = BG.copy()
        bb = abs(math.sin(t * 4)) * 6
        pkw = dict(mouth=pm, brows=1, arm=25)
        if 5.0 <= t < 6.2: pkw.update(arm=100, look=(14, 0))
        if 7.4 <= t: pkw.update(arm=150, arm_l=-150)
        B.put(img, "papa", 1.15, 330, 1820 - bb * 0.5, **pkw)
        kkw = dict(mouth=km, hide_sugar=True, arm=None); tilt = 0
        if 5.5 <= t < 6.2: kkw.update(puff=True, look=(-12, 0))
        if 6.2 <= t < 7.4: kkw.update(puff=km < 0.1, look=(-14, 0)); tilt = 8 * math.sin(t * 14) if t > 6.9 else 0
        if 7.4 <= t: kkw.update(puff=True, eyes="half")
        B.put(img, "kid", 0.95, 800, 1840 - bb, tilt=tilt, **kkw)
        d = ImageDraw.Draw(img)
        lines = [(2.6, "Barsy, Barsy!", (45, 110, 230), 360), (3.8, "Yes, Papa?", (250, 140, 30), 760), (5.0, "Eating sugar?", (45, 110, 230), 360),
                 (6.2, "No, Papa!", (250, 140, 30), 760), (7.4, "Open your mouth!", (45, 110, 230), 400)]
        for st, txt, col, x in lines:
            if st <= t < st + 1.3: B.bubble(d, min(max(x, 330), 750), 560, txt, col, B.pop(t - st, 0.25) * 1.15)
        B.big_text(d, (W / 2, 330), "How did this happen?", 84, (255, 255, 255), B.pop(t - T_HOOK, 0.3))
        return img
    # end card
    te = t - T_END
    img = BG_PLAIN.copy()
    B.put(img, "papa", 1.1, 760, 1820, arm=150, arm_l=-150, laugh=True)
    B.put(img, "kid", 0.95, 320, 1840 - abs(math.sin(te * 7)) * 30, mirror=True, arm=160, arm_l=-160, laugh=True)
    d = ImageDraw.Draw(img)
    d = ImageDraw.Draw(img)
    B.rainbow_text(d, W / 2, 300, "Brush with Barsy!", 100, B.pop(te, 0.3))
    B.big_text(d, (W / 2, 440), "2-minute song on our channel", 56, (255, 255, 255), B.pop(te - 0.4, 0.3))
    B.subscribe_button(d, W / 2, 560, B.pop(te - 1.0, 0.4))
    return img

if __name__ == "__main__":
    out, mode = sys.argv[1], sys.argv[2]
    here = os.path.dirname(os.path.abspath(__file__))
    wav = os.path.join(here, "brushshort_audio.wav"); build_audio(wav); MOUTH.update(B.load_mouth(wav))
    if mode == "preview":
        ts = [float(x) for x in sys.argv[3].split(",")]
        print(B.contact_sheet(frame, ts, os.path.join(here, "bshort_prev.jpg"), 240))
    else:
        print(B.render_video(frame, TOTAL, wav, os.path.join(out, "shorts_sugar_bugs.mp4"), size=(W, H), tmp_dir=os.path.join(here, ".chunks_bs")))
