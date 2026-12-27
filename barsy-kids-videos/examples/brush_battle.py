"""Sugar Bug Battle! — 2-minute toothbrushing timer as a 7-level game with a boss (reuses the story/outro of brush_video)."""
import math, os, random, sys
import numpy as np
from PIL import Image, ImageDraw
import teeth_kit as T
import brush_video as BV
B = T.B

W, H = 1920, 1080
BEAT = BV.BEAT; VLEN = BV.VLEN; T0 = BV.T_BRUSH; T1 = BV.T_BRUSH_END; TOTAL = BV.TOTAL
CX, CY, S = 960, 560, 0.95
LEVELS = [("FRONT TEETH", "dance", 5), ("TOP TEETH", "peek", 4), ("BOTTOM TEETH", "skate", 4), ("SIDE TEETH", "run", 4),
          ("CIRCLES", "dizzy", 4), ("TONGUE", "slide", 4), ("BOSS: KING SUGAR BUG!", "boss", 5)]
UP, LO = T.teeth_layout(S)

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))

# ---------------- bugs: dynamic positions ----------------
def base_bugs(lv):
    kind = LEVELS[lv][1]
    if kind == "dance": return [(x, y + 70 * S) for (x, y) in UP[1:5]] + [((LO[2][0] + LO[3][0]) / 2, LO[2][1] - 70 * S)]
    if kind == "peek": return [(UP[i][0], UP[i][1] + 70 * S) for i in (0, 2, 3, 5)]
    if kind == "skate": return [(LO[i][0], LO[i][1] - 70 * S) for i in (0, 2, 3, 5)]
    if kind == "run": return [(UP[0][0], UP[0][1] + 70 * S), (UP[5][0], UP[5][1] + 70 * S), (LO[0][0], LO[0][1] - 70 * S), (LO[5][0], LO[5][1] - 70 * S)]
    if kind == "dizzy": return [(UP[1][0], UP[1][1] + 80 * S), (UP[4][0], UP[4][1] + 80 * S), (LO[1][0], LO[1][1] - 80 * S), (LO[4][0], LO[4][1] - 80 * S)]
    if kind == "slide": return [(0, 175 * S)] * 4
    return [(0, 0)]

def bug_xy(lv, k, t):
    bx, by = base_bugs(lv)[k]; kind = LEVELS[lv][1]
    if kind == "dance": return bx + 10 * math.sin(t * 6 + k), by + 8 * math.sin(t * 9 + k)
    if kind == "peek": return bx, by - 55 * S * (0.5 + 0.5 * math.sin(t * 3 + k * 1.7))
    if kind == "skate": return bx + 110 * S * math.sin(t * 1.6 + k * 1.3), by
    if kind == "run":
        side = -1 if bx < 0 else 1
        return bx + side * 60 * S * (0.5 + 0.5 * math.sin(t * 4 + k)), by + 10 * math.sin(t * 12 + k)
    if kind == "dizzy": return bx + 40 * S * math.cos(t * 5 + k), by + 28 * S * math.sin(t * 5 + k)
    if kind == "slide":
        f = (t * 0.55 + k * 0.25) % 1
        return -230 * S + 460 * S * f, by - 40 * S * math.sin(math.pi * f)
    return 0, 10 * math.sin(t * 3)

def level_at(t):
    if not (T0 <= t < T1): return None, None
    lv = int((t - T0) // VLEN); return lv, t - T0 - lv * VLEN

POPS = []   # (time, level, k)
for lv, (_, kind, n) in enumerate(LEVELS):
    ls = T0 + lv * VLEN
    if kind == "boss":
        for i in range(n): POPS.append((ls + 3.0 + i * 1.6, lv, i))
    else:
        for i in range(n): POPS.append((ls + 2.6 + i * (11.4 / n), lv, i))
BOSS_LV = 6; T_WAVE = T0 + BOSS_LV * VLEN + 11.2; T_BOSS_GONE = T_WAVE + 1.6

def popped_count(t): return sum(1 for (p, lv, k) in POPS if p <= t and LEVELS[lv][1] != "boss")
def combo_at(t):
    recent = [p for (p, lv, k) in POPS if 0 <= t - p < 0.25]
    if not recent: return False
    p = recent[-1]; prev = [q for (q, _, _) in POPS if 0 < p - q < 2.4]
    return len(prev) >= 1 and LEVELS[[x for x in POPS if x[0] == p][0][1]][1] != "boss"

def brush_head(t, lv, tl):
    """brush head position relative to the mouth centre"""
    kind = LEVELS[lv][1]
    mine = [(p, k) for (p, l, k) in POPS if l == lv]
    if kind == "boss" and t >= T_WAVE - 0.6: return None
    times = [p for p, _ in mine]
    def at(i, tt): return bug_xy(lv, mine[i][1], tt) if kind != "boss" else (60 * math.sin(i * 2.1), 30 * math.cos(i * 1.7))
    if t <= times[0]: x, y = at(0, times[0])
    elif t >= times[-1]: x, y = at(len(times) - 1, times[-1])
    else:
        for i in range(len(times) - 1):
            if times[i] <= t < times[i + 1]:
                q = B.ease((t - times[i]) / (times[i + 1] - times[i])); a = at(i, times[i]); b = at(i + 1, times[i + 1])
                x, y = a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q
    ph = t * 2 * math.pi * 2.6
    if kind in ("dance", "peek", "run"): y += 30 * math.sin(ph)
    elif kind in ("skate", "slide"): x += 36 * math.sin(ph)
    else: x += 30 * math.cos(ph); y += 26 * math.sin(ph)
    return x, y

# ---------------- audio ----------------
def build_audio(path):
    mix = B.Mixer(TOTAL)
    # story + intro + outro from the original audio track (copy those ranges), then add the new game soundtrack
    import wave
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "brush_audio.wav")
    if not os.path.exists(src): BV.build_audio(src)
    with wave.open(src) as w:
        a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64) / 32768
    i0 = int(T0 * B.SR); i1 = int(T1 * B.SR)
    mix.out[:i0] += a[:i0] * 1.1; mix.out[i1:i1 + len(a) - i1] += a[i1:] * 3.0
    for spk, clip, st in BV.STORY: mix.add(st, np.zeros(10), mouth=spk)
    env_story = B.load_mouth(src)
    CH = {"C": [130.81, 164.81, 196.0], "G": [196.0, 246.94, 293.66], "F": [174.61, 220.0, 261.63], "Am": [110.0, 130.81, 164.81], "E": [164.81, 207.65, 246.94]}
    for lv in range(7):
        ls = T0 + lv * VLEN; boss = LEVELS[lv][1] == "boss"
        # level banner whoosh + fanfare
        mix.sweep(ls, 0.5, 300, 1500, 0.14); mix.chime(ls + 0.35, (783.99, 1046.5, 1318.5) if not boss else (220.0, 261.63, 329.63), 0.1, 0.08)
        prog = ["C", "C", "G", "C"] if not boss else ["Am", "Am", "E", "Am"]
        for k in range(32):
            st = ls + k * BEAT; ch = CH[prog[(k // 8) % 4]]
            if k % 2 == 0: mix.kick(st, 0.5 if not boss else 0.65); mix.tone(st, ch[0] / 2, BEAT * 0.9, 0.32, "bass")
            else:
                mix.snare(st, 0.18 if not boss else 0.26); mix.tone(st, ch[2] / 2, BEAT * 0.9, 0.22, "bass")
                for j, f in enumerate(ch): mix.tone(st + j * 0.01, f * 2, BEAT * 0.45, 0.05, "pluck")
            mix.hat(st + BEAT / 2, 0.06)
            if boss and k % 4 == 3: mix.thud(st + BEAT / 2, 0.25)   # tom hits
        if lv == 0: mix.add(ls + 0.9, B.load_clip("your_turn"), mouth="kid")
        if boss:
            mix.add(ls + 0.9, B.load_clip("open_your_mouth"), mouth="papa")
            for j in range(3):   # boss laugh (deep "ho ho ho")
                mix.add(ls + 1.9 + j * 0.3, B.kid_voice([(0, "o"), (1, "o")], [(0, 150), (1, 130)], 0.24, 0.6, 70 + j), 1.0)
        # scrub texture
        n = int(VLEN * B.SR); tt = np.arange(n) / B.SR
        nz = np.random.randn(n); nz -= np.convolve(nz, np.ones(4) / 4, mode="same")
        env = (0.5 + 0.5 * np.sin(2 * np.pi * 2.6 * tt)) ** 2 * np.minimum(1, np.maximum(0, tt - 2.2) / 0.4) * np.minimum(1, (VLEN - tt) / 0.5)
        mix.add(ls, 0.06 * nz * env)
    for n_ in BV.NOTES:
        mix.tone(n_["t"], n_["f"], n_["dur"] + 0.25, 0.12, "toy"); mix.tone(n_["t"], n_["f"] * 2, n_["dur"], 0.02, "glock")
        mix.add(n_["t"], B.la(n_["f"], max(0.14, n_["dur"] * 0.9), int(n_["t"] * 77)), 0.38)
    for (p, lv, k) in POPS:
        if LEVELS[lv][1] == "boss": mix.thud(p, 0.6); mix.pop(p + 0.03, 0.4); mix.tone(p, 220.0, 0.3, 0.12, "bass")
        else: mix.pop(p, 0.38); mix.tone(p, 1046.5 + 130 * (k % 5), 0.25, 0.06, "bell")
        if combo_at(p + 0.01): mix.chime(p + 0.08, (1568.0, 2093.0), 0.06, 0.05)
    # special level sounds
    for lv in range(7):
        ls = T0 + lv * VLEN; kind = LEVELS[lv][1]
        if kind == "slide":
            for j in range(5): mix.sweep(ls + 2.5 + j * 2.4, 0.6, 1400, 600, 0.07)
        if kind == "dizzy":
            for j in range(6): mix.sweep(ls + 2.2 + j * 2.0, 0.4, 600, 1200, 0.05)
    # wave washes the boss away
    n = int(1.8 * B.SR); tt = np.arange(n) / B.SR
    mix.add(T_WAVE, 0.4 * np.convolve(np.random.randn(n), np.ones(40) / 40, mode="same") * 4 * np.sin(np.pi * tt / 1.8))
    mix.sweep(T_WAVE + 0.4, 1.2, 600, 200, 0.12)
    mix.add(T_BOSS_GONE + 0.2, B.load_clip("ha_ha_ha"), mouth="kid")
    mix.chime(T_BOSS_GONE, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.12, 0.07)
    mix.save(path)
    # merge story envelopes into ours (story lip-sync came from the source track)
    z = dict(np.load(path + ".mouth.npz"))
    for kk in ("kid", "papa"):
        if kk in env_story:
            e = z.get(kk, np.zeros_like(env_story[kk]))
            m = min(len(e), len(env_story[kk])); cut = int(T0 * 30)
            e[:cut] = env_story[kk][:cut]; e[int(T1 * 30):m] = env_story[kk][int(T1 * 30):m]; z[kk] = e
    np.savez(path + ".mouth.npz", **z)
    return path

MOUTH = {}
PLAIN = T.bathroom(W, H, None)

def boss(d, x, y, s, t, hp, hurt):
    O = B.OUTL; r = 150 * s; wob = 8 * math.sin(t * 4)
    col = (150, 75, 200) if not hurt else (255, 255, 255)
    d.ellipse([x - r, y - r * 0.9 + wob, x + r, y + r * 0.9 + wob], fill=col, outline=O, width=8)
    for sx in (-1, 1):
        d.ellipse([x + sx * r * 0.38 - 28, y - r * 0.3 - 28 + wob, x + sx * r * 0.38 + 28, y - r * 0.3 + 28 + wob], fill=(255, 255, 255), outline=O, width=4)
        d.ellipse([x + sx * r * 0.38 - 12, y - r * 0.3 - 10 + wob, x + sx * r * 0.38 + 12, y - r * 0.3 + 14 + wob], fill=(20, 20, 30))
        d.line([(x + sx * r * 0.15, y - r * 0.62 + wob), (x + sx * r * 0.6, y - r * 0.5 + wob)], fill=O, width=8)   # angry brows
    d.chord([x - 60 * s, y + 10 + wob, x + 60 * s, y + 90 * s + wob], 0, 180, fill=(90, 20, 50), outline=O, width=5)
    for k in range(4): d.polygon([(x - 45 * s + k * 30 * s, y + 18 + wob), (x - 30 * s + k * 30 * s, y + 18 + wob), (x - 37 * s + k * 30 * s, y + 40 + wob)], fill=(255, 255, 255))
    cr = [(x - 90 * s, y - r * 0.8 + wob), (x - 100 * s, y - r * 1.45 + wob), (x - 45 * s, y - r * 1.1 + wob), (x, y - r * 1.6 + wob), (x + 45 * s, y - r * 1.1 + wob), (x + 100 * s, y - r * 1.45 + wob), (x + 90 * s, y - r * 0.8 + wob)]
    d.polygon(cr, fill=(255, 210, 50), outline=O); d.line(cr + cr[:1], fill=O, width=5)
    for k, cx_ in enumerate((-60, 0, 60)): d.ellipse([x + cx_ * s - 10, y - r * 1.05 - 10 + wob, x + cx_ * s + 10, y - r * 1.05 + 10 + wob], fill=B.RAINBOW[k * 2])
    # health bar
    bw = 360
    d.rounded_rectangle([x - bw / 2, y - r * 1.95 - 24, x + bw / 2, y - r * 1.95 + 24], radius=20, fill=(255, 255, 255), outline=O, width=5)
    d.rounded_rectangle([x - bw / 2 + 6, y - r * 1.95 - 18, x - bw / 2 + 6 + (bw - 12) * hp, y - r * 1.95 + 18], radius=16, fill=(232, 52, 52))

def pip(img, t, lv, tl):
    """little round window: Barsy brushing along"""
    R = 175; cx, cy = 1735, 845
    lay = Image.new("RGBA", (2 * R, 2 * R), (220, 240, 250, 255))
    L, hand = B.character("kid", arm=148 + 6 * math.sin(t * 16), mouth=0.5)
    s = 0.62; L = L.resize((int(B.LW * s), int(B.LH * s)), Image.LANCZOS).transpose(Image.FLIP_LEFT_RIGHT)
    ox, oy = int(R - L.width / 2), int(R - 380 * s + 20)
    lay.paste(L, (ox, oy), L)
    if hand:
        hx = ox + (B.LW - hand[0]) * s; hy = oy + hand[1] * s; mx, my = R, oy + 500 * s
        BV.brush_between(lay, (mx - 8 + 8 * math.sin(t * 14), my), (hx, hy), 0.38, paste=False)
    m = Image.new("L", (2 * R, 2 * R), 0); ImageDraw.Draw(m).ellipse([0, 0, 2 * R, 2 * R], fill=255)
    img.paste(lay, (cx - R, cy - R), m)
    d = ImageDraw.Draw(img); d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=(250, 210, 120), width=14); d.ellipse([cx - R - 7, cy - R - 7, cx + R + 7, cy + R + 7], outline=B.OUTL, width=5)

COACH_LINES = ["GO GO GO!", "WOW!", "SUPER!", "YOU CAN DO IT!", "AMAZING!", "KEEP GOING!", "FIGHT!"]

def frame(t):
    if t < T0 or t >= T1:
        return BV.frame(t)
    lv, tl = level_at(t); name, kind, n = LEVELS[lv]
    img = PLAIN.copy()
    boss_lv = kind == "boss"
    sparkle = 1.0 if (boss_lv and t >= T_BOSS_GONE) else 0.0
    T.mouth_closeup(img, CX, CY, S, t, [], None, sparkle=sparkle, tongue_clean=lv >= 6)
    d = ImageDraw.Draw(img)
    mine = [(p, k) for (p, l, k) in POPS if l == lv]
    # bugs
    if not boss_lv:
        for (p, k) in mine:
            x, y = bug_xy(lv, k, t)
            if t < p:
                if tl > 0.8:
                    if kind == "skate": B.sugar_cube(d, CX + x, CY + y + 34 * S, 56 * S, 0.15 * math.sin(t * 6))
                    T.bug(d, CX + x, CY + y, S * 1.05, t, k + lv * 3, scared=(p - t) < 0.5)
                    if kind == "dizzy":
                        for j in range(3):
                            a = t * 6 + j * 2.1; B.star(d, CX + x + 40 * math.cos(a), CY + y - 50 + 12 * math.sin(a), 9, (255, 230, 120))
            elif t - p < 0.5:
                T.pop_fx(d, CX + x, CY + y, S * 1.2, (t - p) / 0.5)
                B.bubble(d, CX + x + (70 if x < 0 else -70), CY + y - 90, "POP!", (232, 52, 52), B.pop(t - p, 0.15) * 0.6)
        if kind == "run" and tl > 2.0 and any(t < p for (p, k) in mine):
            B.bubble(d, CX, 120, "Come back!", (250, 140, 30), 0.8)
        if kind == "slide" and tl > 2.0 and any(t < p for (p, k) in mine) and (tl % 2.4) < 1.0:
            B.bubble(d, CX + 260, CY + 60, "Wheee!", (45, 110, 230), 0.7)
    else:
        hits = [p for (p, k) in mine]; hp = 1 - sum(1 for p in hits if p <= t) / len(hits)
        hurt = any(0 <= t - p < 0.15 for p in hits)
        if t < T_WAVE + 0.3:
            bx, by = CX + 0, CY - 10
            if tl < 1.6: by += 400 * (1 - B.ease((tl - 0.5) / 1.0))   # boss rises up
            boss(d, bx + (16 * math.sin(t * 60) if hurt else 0), by, 1.0, t, max(hp, 0.0), hurt)
            for p in hits:
                if 0 <= t - p < 0.45: B.bubble(d, bx + 260, by - 160, "HIT!", (232, 52, 52), B.pop(t - p, 0.15) * 0.9)
            if 1.6 < tl < 3.0: B.bubble(d, bx - 300, by - 200, "HO HO HO!", (150, 75, 200), 0.85)
        elif t < T_BOSS_GONE + 1.5:
            q = clamp((t - T_WAVE - 0.3) / 1.3)
            bx = CX + 900 * q; by = CY - 40 - 200 * math.sin(math.pi * q)
            if q < 1: boss(d, bx, by, 0.7, t, 0.0, False)
            if t > T_BOSS_GONE - 0.6: B.bubble(d, CX - 380, 160, "Bye bye, sugar bugs!", (60, 185, 80), B.pop(t - T_BOSS_GONE + 0.6, 0.3) * 0.9)
        # the big rinse wave
        if T_WAVE <= t < T_WAVE + 1.8:
            q = (t - T_WAVE) / 1.8; wx = 200 + 3200 * q
            top = CY - 260
            pts = [(wx - 1500, CY + 420)] + [(wx - 1500 + i * 75, top + 60 * math.sin(i * 0.8 + t * 9) + (0 if i < 18 else -90 * math.sin((i - 18) / 3 * math.pi))) for i in range(21)] + [(wx + 90, top - 20), (wx + 170, top + 90), (wx + 150, top + 260), (wx + 80, CY + 420)]
            d.polygon(pts, fill=(110, 190, 250)); d.line(pts[1:-1], fill=(255, 255, 255), width=14)
            rnd = random.Random(int(t * 20))
            for j in range(14):
                x = wx - rnd.uniform(0, 1400); y = top + rnd.uniform(-60, 40); r = rnd.uniform(10, 26)
                d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255))
            B.big_text(d, (CX, 160), "RINSE!", 150, (45, 110, 230), B.pop(t - T_WAVE, 0.25))
        if t >= T_BOSS_GONE + 1.5:
            B.rainbow_text(d, CX, 150, "YOU WIN!", 150, B.pop(t - T_BOSS_GONE - 1.5, 0.3))
    # foam + brush
    hb = brush_head(t, lv, tl) if tl > 1.6 else None
    if hb:
        hx, hy = CX + hb[0], CY + hb[1]
        T.foam(d, hx, hy, S, clamp((t - T0) / 25.0), t, lv)
        BV.brush_between(img, (hx, hy), (hx + 430, hy + 260), 0.95, paste=False)
        d = ImageDraw.Draw(img)
    # level banner
    if tl < 2.0:
        s_ = B.pop(tl, 0.3) * (1 - B.ease((tl - 1.6) / 0.4))
        if s_ > 0.03:
            d.rounded_rectangle([CX - 560 * s_, 380 - 120 * s_, CX + 560 * s_, 380 + 120 * s_], radius=int(50 * s_ + 1), fill=(255, 255, 255), outline=B.OUTL, width=8)
            B.big_text(d, (CX, 330), f"LEVEL {lv + 1}", 90, B.RAINBOW[lv % 6], s_)
            B.big_text(d, (CX, 430), name, 64 if len(name) < 14 else 52, (70, 62, 90), s_)
        if tl < 0.15: img = B.flash(img, 1 - tl / 0.15); d = ImageDraw.Draw(img)
    # HUD: counter, combo, timer, coach, pip, karaoke
    cnt = popped_count(t)
    d.rounded_rectangle([40, 30, 560, 110], radius=40, fill=(255, 255, 255), outline=B.OUTL, width=5)
    B.star(d, 95, 70, 28, (255, 215, 60))
    d.text((330, 70), f"Bugs popped: {cnt}", font=B.font(48), fill=(150, 75, 200), anchor="mm")
    if combo_at(t): B.big_text(d, (300, 180), "COMBO!", 80, (250, 140, 30), 1.0)
    left = max(0.0, T1 - t); cx, cy, r = 1790, 120, 90
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255), outline=B.OUTL, width=6)
    frac = left / 120.0; col = (60, 185, 80) if frac > 0.5 else ((250, 200, 40) if frac > 0.2 else (232, 52, 52))
    d.arc([cx - r + 12, cy - r + 12, cx + r - 12, cy + r - 12], -90, -90 + 360 * frac, fill=col, width=18)
    d.text((cx, cy), f"{int(left) // 60}:{int(left) % 60:02d}", font=B.font(58), fill=B.OUTL, anchor="mm")
    fl = B.frog_img(0.75, 0); fy = 860 - abs(math.sin(t * 5)) * 25
    img.paste(fl, (int(190 - fl.width / 2), int(fy - fl.height / 2)), fl); d = ImageDraw.Draw(img)
    if 4.0 < tl < 6.2 or 10.0 < tl < 12.0:
        B.bubble(d, 260, 700, COACH_LINES[(lv * 2 + (tl > 9)) % len(COACH_LINES)], (60, 185, 80), 0.6)
    pip(img, t, lv, tl); d = ImageDraw.Draw(img)
    v = lv; notes_v = [n_ for n_ in BV.NOTES if n_["v"] == v]
    started = [n_ for n_ in notes_v if n_["t"] <= t + 0.1]
    li = started[-1]["line"] if started else 0
    notes = [n_ for n_ in notes_v if n_["line"] == li]
    B.karaoke_line(d, W, 1025, [n_["tok"] for n_ in notes], [n_["t"] for n_ in notes], t, hi=B.RAINBOW[v % 6], size=50, max_w=1100)
    return img

def thumbnail(path):
    t = T0 + BOSS_LV * VLEN + 4.0
    img = frame(t); d = ImageDraw.Draw(img)
    B.rainbow_text(d, CX, 205, "SUGAR BUG BATTLE!", 140)
    img.resize((1280, 720), Image.LANCZOS).save(path, quality=92)

if __name__ == "__main__":
    out, mode = sys.argv[1], sys.argv[2]
    here = os.path.dirname(os.path.abspath(__file__))
    wav = os.path.join(here, "battle_audio.wav")
    if mode != "preview" or not os.path.exists(wav + ".mouth.npz"): build_audio(wav)
    MOUTH.update(B.load_mouth(wav)); BV.MOUTH.update(MOUTH)
    if mode == "preview":
        ts = [float(x) for x in sys.argv[3].split(",")]
        ims = [frame(x).resize((640, 360)) for x in ts]
        c = Image.new("RGB", (1280, 360 * ((len(ims) + 1) // 2)), "white")
        for i, im in enumerate(ims): c.paste(im, ((i % 2) * 640, (i // 2) * 360))
        c.save(os.path.join(here, "battle_prev.jpg")); thumbnail(os.path.join(here, "battle_thumb.jpg")); print("TOTAL", TOTAL)
    else:
        B.render_video(frame, TOTAL, wav, os.path.join(out, "sugar_bug_battle_2min.mp4"), size=(W, H), tmp_dir=os.path.join(here, ".chunks_battle"))
        thumbnail(os.path.join(out, "thumbnail_sugar_battle.jpg"))
        print("done", TOTAL)
