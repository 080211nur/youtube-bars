"""Vertical Short v2: Tap LIKE to open the barn — find all 5 friends! (gags + fake-out + frog on Barsy's head)"""
import math, os, random, sys
import numpy as np
from PIL import Image, ImageDraw
import shorts_like as L
F = L.F; B = L.B

W, H = 1080, 1920
BEAT = 60 / 128
HOOK = 2.0
WHO = [0, 1, 2, 3, "frog"]
LENS = [5.6, 3.5, 3.4, 4.4, 4.2]
ROUNDS = []; t0 = HOOK
for k, ln in enumerate(LENS):
    ROUNDS.append(dict(k=k, start=t0, tap=t0 + (1.3 if k == 0 else 0.75), open=t0 + (1.7 if k == 0 else 1.1), who=WHO[k], end=t0 + ln))
    t0 += ln
T_END = t0; TOTAL = T_END + 3.4
YT = ROUNDS[0]["open"] + 1.5
FAKE = ROUNDS[3]; SHEEP_DROP = FAKE["open"] + 1.2
FROG = ROUNDS[4]; FROG_LAND = FROG["open"] + 1.1
KID_X, KID_FEET, KID_S = 230, 1990, 0.95
KID_HEAD_TOP = KID_FEET - (900 - 150) * KID_S

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))

def build_audio(path):
    mix = B.Mixer(TOTAL)
    roots = [130.81, 174.61, 196.0, 130.81]
    for b in range(int(TOTAL / BEAT) + 1):
        st = b * BEAT
        if st < HOOK - 0.1: continue
        if FAKE["open"] <= st < SHEEP_DROP: continue          # music stops for the fake-out
        if b % 2 == 0: mix.kick(st, 0.5)
        else: mix.snare(st, 0.18)
        mix.hat(st + BEAT / 2, 0.06)
        mix.tone(st, roots[(b // 4) % 4] / 2, BEAT * 0.9, 0.28, "bass")
        if b % 2 == 1:
            for j, f in enumerate([261.63, 329.63, 392.0]): mix.tone(st + j * 0.01, f * (1 if (b // 8) % 2 == 0 else 1.122), BEAT * 0.4, 0.04, "pluck")
    for k in range(4): mix.thud(0.1 + k * 0.33, 0.55)
    for r in ROUNDS:
        mix.pop(r["tap"], 0.35); mix.chime(r["tap"] + 0.05, (1318.5, 1760.0), 0.09, 0.05)
        for k in range(int((r["open"] - r["tap"]) / 0.05)): mix.snare(r["tap"] + 0.05 + k * 0.05, 0.08)
        mix.thud(r["open"], 0.7)
        if r is FAKE:
            for j in range(4):   # crickets
                st = r["open"] + 0.25 + j * 0.22; i0 = int(st * B.SR); n = int(0.12 * B.SR); tt = np.arange(n) / B.SR
                mix.add(st, 0.18 * np.sin(2 * np.pi * 4200 * tt) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 40 * tt))) * np.sin(np.pi * tt / 0.12))
            mix.sweep(SHEEP_DROP - 0.35, 0.35, 1400, 400, 0.18); mix.boing(SHEEP_DROP, 0.3)
            for j in range(2): mix.add(SHEEP_DROP + 0.15 + j * 0.5, F.animal_sound("baa", 0.4), 1.0, mouth="animal")
            mix.chime(SHEEP_DROP, (1046.5, 1318.5, 1568.0, 2093.0), 0.09)
            continue
        mix.chime(r["open"] + 0.05, (1046.5, 1318.5, 1568.0, 2093.0), 0.09)
        if r is FROG:
            for j in range(2):
                st = r["open"] + 0.3 + j * 0.4; n = int(0.14 * B.SR); tt = np.arange(n) / B.SR
                sig = (2 * ((120 * tt) % 1) - 1) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 28 * tt))) * np.sin(np.pi * tt / 0.14) * 0.4
                mix.add(st, np.concatenate([sig, np.zeros(int(0.03 * B.SR)), sig]))
            mix.sweep(FROG_LAND - 0.5, 0.5, 500, 1300, 0.16); mix.thud(FROG_LAND, 0.5)
            mix.add(FROG_LAND + 0.4, B.load_clip("ha_ha_ha"), mouth="barsy")
            continue
        snd = F.ANIMALS[r["who"]][1]
        for j in range(2): mix.add(r["open"] + 0.35 + j * 0.5, F.animal_sound(snd, 0.4), 1.0, mouth="animal")
        if r["who"] == 0: mix.poof(r["open"] + 0.35, 0.35)          # whoosh of the big MOO
        if r["who"] == 2: mix.sweep(r["open"] + 0.2, 0.6, 300, 900, 0.12)
    mix.add(YT, B.load_clip("your_turn"), mouth="barsy")
    mix.add(YT + 2.0, F.animal_sound("moo", 0.5), 1.0, mouth="animal")
    for k in range(8): mix.clap(T_END + 0.2 + k * 0.18, 0.3)
    mix.chime(T_END + 0.1, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.11)
    return mix.save(path)

MOUTH = {}

def mini_icon(img, k, cx, cy):
    """draw the found friend's mini portrait in progress circle k"""
    d = ImageDraw.Draw(img)
    if k < 4: F.animal(d, F.ANIMALS[k][0], cx, cy + 70, 0.2, 0, 0)
    else:
        fl = B.frog_img(0.42); img.paste(fl, (int(cx - fl.width / 2), int(cy - fl.height / 2 + 6)), fl)

def progress(img, t):
    d = ImageDraw.Draw(img)
    found = [r for r in ROUNDS if t >= (SHEEP_DROP if r is FAKE else r["open"]) + 0.6]
    for k in range(5):
        cx = W / 2 - 2 * 150 + k * 150; cy = 150
        got = k < len(found)
        d.ellipse([cx - 62, cy - 62, cx + 62, cy + 62], fill=(255, 250, 220) if got else (255, 255, 255, 120), outline=B.OUTL, width=6)
        if got:
            mini_icon(img, k, cx, cy); d = ImageDraw.Draw(img)
            fresh = t - ((SHEEP_DROP if ROUNDS[k] is FAKE else ROUNDS[k]["open"]) + 0.6)
            if fresh < 0.5:
                B.star(d, cx + 50, cy - 50, 26 * (1 - fresh * 2) + 6, (255, 215, 60))
        else:
            d.text((cx, cy), "?", font=B.font(80), fill=(180, 180, 200), anchor="mm")
    d.text((W / 2, 245), f"{len(found)}/5 friends found", font=B.font(46), fill=(255, 255, 255), stroke_width=6, stroke_fill=B.OUTL, anchor="mm")

def frame(t):
    img = L.BG.copy()
    r = None
    for rr in ROUNDS:
        if rr["start"] <= t < rr["end"]: r = rr
    open_k = 0.0; rattle = 0.0; eyes = False
    if t < HOOK: rattle = 1.0 if (t % 0.66) < 0.3 else 0.0; eyes = True
    elif r:
        if t < r["open"]: eyes = True; rattle = 1.0 if t > r["tap"] else 0.3
        else: open_k = min(1, (t - r["open"]) / 0.18) * (1 - min(1, max(0, (t - (r["end"] - 0.35)) / 0.3)))
    L.barn_v(img, t, open_k, rattle, eyes)
    d = ImageDraw.Draw(img)
    am = B.mouth_at(MOUTH.get("animal"), t)
    gag = None
    if r and t >= r["open"]:
        out = r["end"] - 0.35
        if r is FAKE:
            if t >= SHEEP_DROP - 0.35:
                q = clamp((t - (SHEEP_DROP - 0.35)) / 0.35)
                y = (L.OY + 340) + (L.OY + 900 - (L.OY + 340)) * q
                sc = 0.95 * (1 if t < out else max(0, 1 - (t - out) / 0.3))
                if sc > 0.05:
                    sq = 1 - 0.2 * max(0, 1 - (t - SHEEP_DROP) / 0.2) if t >= SHEEP_DROP else 1
                    F.animal(d, "sheep", L.BXV, y - am * 30, sc * sq, am, t)
                if t >= SHEEP_DROP: gag = ("wool", t - SHEEP_DROP)
        elif r is FROG:
            if t < FROG_LAND:
                k = clamp((t - r["open"]) / 0.45); jump = 150 * math.sin(math.pi * k) if k < 1 else 0
                if t > FROG_LAND - 0.5:   # leap toward Barsy's head (drawn after zoom)
                    pass
                else:
                    fl = B.frog_img(1.6 * (0.4 + 0.6 * B.pop(t - r["open"], 0.45)))
                    img.paste(fl, (int(L.BXV - fl.width / 2), int(L.OY + 720 - jump - abs(math.sin(t * 9)) * 40 - fl.height / 2)), fl)
        else:
            k = min(1, (t - r["open"]) / 0.45); jump = 150 * math.sin(math.pi * k) if k < 1 else 0
            scale = 0.95 * (0.4 + 0.6 * B.pop(t - r["open"], 0.45))
            if t > out: scale *= max(0.0, 1 - (t - out) / 0.3)
            tl = t - r["open"]
            if r["who"] == 2: jump += 260 * max(0, math.sin(math.pi * clamp((tl - 0.3) / 0.9)))   # duck flies up
            if scale > 0.05:
                if r["who"] == 1 and 0.3 < tl < 1.3:   # pig spins
                    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); F.animal(ImageDraw.Draw(lay), "pig", L.BXV, L.OY + 900 - jump - am * 30, scale, am, t)
                    lay = lay.rotate(25 * math.sin((tl - 0.3) * 10), center=(L.BXV, L.OY + 700)); img.paste(lay, (0, 0), lay); d = ImageDraw.Draw(img)
                else:
                    F.animal(d, F.ANIMALS[r["who"]][0], L.BXV, L.OY + 900 - jump - am * 30, scale, am, t)
            gag = ({0: "wind", 1: "hearts", 2: "feathers"}[r["who"]], tl)
    # gag particles in world space
    if gag:
        kind, g = gag
        rnd = random.Random(int(t * 0) + {"wind": 1, "hearts": 2, "feathers": 3, "wool": 4}[kind])
        if kind == "hearts" and g < 2.0:
            for j in range(7):
                ph = (g * 0.9 + j / 7) % 1
                B.heart(d, L.BXV - 200 + j * 70 + 20 * math.sin(g * 4 + j), L.OY + 650 - ph * 400, 26 * (1 - ph * 0.5), (255, 90, 130))
        if kind == "feathers" and g < 1.8:
            for j in range(14):
                a = rnd.uniform(0, 6.28); sp = rnd.uniform(150, 380)
                x = L.BXV + math.cos(a) * sp * g; y = L.OY + 600 + math.sin(a) * sp * g + 260 * g * g
                rot = g * 6 + j
                d.ellipse([x - 22, y - 9, x + 22, y + 9], fill=(255, 230, 120), outline=B.OUTL, width=2)
        if kind == "wool" and g < 1.0:
            for j in range(12):
                a = j * 0.5236; rr = 120 + 330 * g
                x = L.BXV + math.cos(a) * rr; y = L.OY + 700 + math.sin(a) * rr * 0.7; s = 50 * (1 - g) + 10
                d.ellipse([x - s, y - s, x + s, y + s], fill=(255, 255, 255), outline=(200, 205, 220), width=3)
    img = B.zoom(img, 1.32, 540, 1130)
    d = ImageDraw.Draw(img)
    # wind lines from the cow's MOO
    shake = (0, 0)
    if gag and gag[0] == "wind" and 0.3 < gag[1] < 1.4:
        g = gag[1] - 0.3
        for j in range(7):
            y = 1250 + j * 60; x0 = 760 - (g * 900 + j * 40) % 600
            d.line([(x0, y), (x0 - 160, y + 10)], fill=(255, 255, 255), width=8)
        shake = (int(12 * math.sin(t * 80)), int(6 * math.cos(t * 90))) if g < 0.5 else (0, 0)
    # Barsy
    bb = abs(math.sin(math.pi * t / BEAT)) * 10
    kid_m = B.mouth_at(MOUTH.get("barsy"), t)
    kw = dict(mouth=kid_m, arm=25 + 8 * math.sin(t * 6)); kx = KID_X; tilt = 0.0
    if r and r["open"] <= t < r["open"] + 0.9 and r is not FAKE: kw.update(arm=160, arm_l=-160, laugh=True)
    if r and r["tap"] - 0.6 <= t < r["open"]: kw.update(look=(16, -10), mouth=0.4)
    if gag and gag[0] == "wind" and 0.3 < gag[1] < 1.4:
        kw = dict(arm=150, arm_l=-150, mouth=0.9, brows=1, look=(10, -6)); kx = KID_X - 60 * math.sin(math.pi * clamp((gag[1] - 0.3) / 1.1)); tilt = 10
    if r is FAKE and FAKE["open"] <= t < SHEEP_DROP: kw.update(look=(18, 0), eyes="half", mouth=0.0, arm=25)
    if r is FROG and t >= FROG_LAND: kw.update(laugh=True, arm=-62, arm_l=62, left_front=True)
    if t >= T_END: kw.update(arm=150 + 12 * math.sin(t * 9), arm_l=-150, laugh=True)
    if 0 <= t - YT < 1.2: kw.update(arm=125, mouth=kid_m)
    B.put(img, "kid", KID_S, kx, KID_FEET - bb, mirror=True, tilt=tilt, **kw)
    d = ImageDraw.Draw(img)
    # frog leap + sitting on Barsy's head
    if r is FROG and FROG_LAND - 0.5 <= t:
        q = clamp((t - (FROG_LAND - 0.5)) / 0.5)
        sx, sy = 540, 1000; ex, ey = kx, KID_HEAD_TOP - bb - 10
        fx = sx + (ex - sx) * q; fy = sy + (ey - sy) * q - 380 * math.sin(math.pi * q)
        fl = B.frog_img(0.9, (1 - q) * 360); img.paste(fl, (int(fx - fl.width / 2), int(fy - fl.height * (0.5 if q < 1 else 0.62))), fl)
        d = ImageDraw.Draw(img)
    if t >= T_END:
        fl = B.frog_img(0.9); img.paste(fl, (int(kx - fl.width / 2), int(KID_HEAD_TOP - bb - 10 - fl.height * 0.62)), fl); d = ImageDraw.Draw(img)
    # like button + pointer
    if r and r["start"] <= t < r["open"] + 0.5:
        appear = B.pop(t - r["start"], 0.35); pressed = r["tap"] <= t < r["tap"] + 0.15; liked = t >= r["tap"]
        s = appear * (0.9 if pressed else 1.0) * (1 + 0.06 * math.sin(t * 10) if not liked else 1)
        fade = 1 - min(1, max(0, (t - r["open"]) / 0.4))
        if s * fade > 0.05:
            L.thumbs_up(d, 700, 1500, s * fade, liked)
            if t < r["tap"] + 0.25:
                q = min(1, (t - r["start"]) / max(0.2, (r["tap"] - r["start"])))
                L.pointer(d, 900 - 180 * q, 1760 - 230 * q + (20 if pressed else 0), 0.9)
            if liked:
                k2 = t - r["tap"]
                B.big_text(d, (870, 1330 - 120 * k2), "+1", 90, (40, 120, 240), max(0, 1 - k2 / 0.8))
                rnd = random.Random(int(r["tap"] * 10))
                for j in range(18):
                    a = rnd.uniform(0, 6.28); sp = rnd.uniform(200, 500)
                    x = 700 + math.cos(a) * (170 + sp * k2); y = 1500 + math.sin(a) * (170 + sp * k2) + 400 * k2 * k2
                    if k2 < 0.8: B.star(d, x, y, 18 * (1 - k2), B.RAINBOW[j % 6])
    # captions
    Y1 = 400
    if t < HOOK:
        B.big_text(d, (W / 2, Y1), "Who's in the barn?", 96, (255, 255, 255), max(0.9, B.pop(t, 0.3)))
        B.big_text(d, (W / 2, Y1 + 120), "Find 5 friends!", 80, (255, 220, 60), max(0.9, B.pop(t - 0.2, 0.3)))
    elif r:
        if t < r["open"]:
            txt = "Tap LIKE to open!" if r["k"] == 0 else ("Tap again!" if r["k"] < 4 else "Last one!")
            B.big_text(d, (W / 2, Y1), txt, 92, (40, 120, 240), B.pop(t - r["start"], 0.3))
        elif r is FAKE:
            if t < SHEEP_DROP: B.big_text(d, (W / 2, Y1), "Nobody?!", 130, (255, 255, 255), B.pop(t - r["open"], 0.3))
            else:
                B.big_text(d, (W / 2, Y1), "SHEEP!", 150, (140, 140, 160), B.pop(t - SHEEP_DROP, 0.25))
                B.bubble(d, W / 2 + 200, Y1 + 170, "BAA!", (140, 140, 160), B.pop((t - SHEEP_DROP - 0.15) % 0.5, 0.2))
        elif r is FROG:
            if t < FROG_LAND: B.big_text(d, (W / 2, Y1), "FROGGY?!", 140, (60, 185, 80), B.pop(t - r["open"], 0.25))
            else: B.big_text(d, (W / 2, Y1), "PLOP!", 160, (60, 185, 80), B.pop(t - FROG_LAND, 0.2))
        else:
            an, snd, txt, col = F.ANIMALS[r["who"]]
            if not (0 <= t - YT < 2.0):
                B.big_text(d, (W / 2, Y1), an.upper() + "!", 150, col, B.pop(t - r["open"], 0.25))
                if t > r["open"] + 0.3:
                    B.bubble(d, W / 2 + (200 if int((t - r["open"]) * 2) % 2 == 0 else -200), Y1 + 170, txt, col, B.pop((t - r["open"] - 0.3) % 0.5, 0.2))
        if 0 <= t - YT < 2.0:
            B.big_text(d, (W / 2, Y1), "YOUR TURN!", 120, (232, 52, 52), B.pop(t - YT, 0.25))
            B.big_text(d, (W / 2, Y1 + 120), "What does the cow say?", 66, (255, 255, 255), B.pop(t - YT - 0.2, 0.25))
            for j in range(3):
                filled = (t - YT) > 0.6 + j * 0.45
                d.ellipse([W / 2 - 90 + j * 90 - 24, Y1 + 200 - 24, W / 2 - 90 + j * 90 + 24, Y1 + 200 + 24], fill=(60, 185, 80) if filled else (255, 255, 255), outline=B.OUTL, width=5)
    else:
        te = t - T_END
        B.rainbow_text(d, W / 2, Y1, "YOU FOUND", 120, B.pop(te, 0.3))
        B.rainbow_text(d, W / 2, Y1 + 130, "THEM ALL!", 130, B.pop(te - 0.15, 0.3))
        for j in range(10):
            a = j * 0.628 + te * 1.5
            B.star(d, W / 2 + 430 * math.cos(a), Y1 + 60 + 220 * math.sin(a), 26, B.RAINBOW[j % 6])
        if te > 1.2:
            L.thumbs_up(d, 760, 1450, 0.8 * B.pop(te - 1.2, 0.4), True)
            B.big_text(d, (W / 2, Y1 + 280), "LIKE for more!", 80, (255, 255, 255), B.pop(te - 1.2, 0.3))
            B.subscribe_button(d, W / 2, Y1 + 400, B.pop(te - 1.7, 0.4))
    progress(img, t)
    if shake != (0, 0):
        out = Image.new("RGB", (W, H), (150, 210, 250)); out.paste(img, shake); img = out
    return img

if __name__ == "__main__":
    out, mode = sys.argv[1], sys.argv[2]
    here = os.path.dirname(os.path.abspath(__file__))
    wav = os.path.join(here, "like2_audio.wav"); build_audio(wav); MOUTH.update(B.load_mouth(wav))
    if mode == "preview":
        ts = [float(x) for x in sys.argv[3].split(",")]
        print(B.contact_sheet(frame, ts, os.path.join(here, "like2_prev.jpg"), 300))
    else:
        print(B.render_video(frame, TOTAL, wav, os.path.join(out, "shorts_tap_like_barn_v2.mp4"), size=(W, H)))
