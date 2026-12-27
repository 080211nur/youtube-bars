"""Vertical Short: tap LIKE to open the barn! (cow, pig, duck, sheep ... FROGGY?!)"""
import math, os, random, sys
import numpy as np
from PIL import Image, ImageDraw
sys.argv += []
import farm as F
B = F.B

W, H = 1080, 1920
BPM = 128; BEAT = 60 / BPM
HOOK = 2.0
# each round: (tap_time, open_time, animal_index or 'frog', round_len)
ROUNDS = []
t0 = HOOK
for k, ln in enumerate([5.6, 3.6, 3.0, 3.0, 3.4]):
    ROUNDS.append(dict(start=t0, tap=t0 + (1.3 if k == 0 else 0.7), open=t0 + (1.7 if k == 0 else 1.05), who=k if k < 4 else "frog", end=t0 + ln))
    t0 += ln
T_END = t0; TOTAL = T_END + 3.2
YT = ROUNDS[0]["open"] + 1.4   # "Your turn!" in the first round

# ---------------- background (vertical crop of the farm) ----------------
def make_bg():
    img = B.gradient(W, H, (110, 195, 250), (190, 230, 255))
    crop = F.FARM.crop((810, 0, 1890, 1080)); img.paste(crop, (0, 420))
    d = ImageDraw.Draw(img); d.rectangle([0, 1495, W, H], fill=(110, 185, 80))
    rnd = random.Random(4)
    for _ in range(120):
        x, y = rnd.randint(0, W), rnd.randint(1500, H)
        d.line([(x, y), (x - 6, y - 16)], fill=(90, 160, 60), width=4); d.line([(x, y), (x + 6, y - 14)], fill=(90, 160, 60), width=4)
    for cx, cy, r in [(200, 250, 60), (270, 225, 75), (340, 250, 60), (800, 170, 50), (860, 150, 62), (920, 170, 50)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255))
    return img
BG = make_bg()
OY = 420; BXV = F.BX - 810   # barn centre x in vertical frame (=540)

def barn_v(img, t, open_k, rattle, eyes):
    L = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    F.barn(d, t, open_k, rattle, eyes)
    L = L.crop((810, 0, 1890, 1080)); img.paste(L, (0, OY), L)

# ---------------- like button & pointer ----------------
def thumbs_up(d, cx, cy, s, liked):
    col = (40, 120, 240) if liked else (255, 255, 255); ink = (255, 255, 255) if liked else (70, 62, 90)
    r = 150 * s
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col, outline=B.OUTL, width=max(3, int(8 * s)))
    # thumb icon
    u = 1.25 * s
    def R(x0, y0, x1, y1): return [cx + x0 * u, cy + y0 * u, cx + x1 * u, cy + y1 * u]
    d.rounded_rectangle(R(-78, -8, -50, 72), radius=int(6 * u), fill=ink)                 # cuff
    d.rounded_rectangle(R(-42, -12, 62, 72), radius=int(18 * u), fill=ink)                # fist
    d.rounded_rectangle(R(-36, -88, 4, 4), radius=int(20 * u), fill=ink)                  # thumb up
    for yy in (12, 34, 54):
        d.line([cx + 4 * u, cy + yy * u, cx + 58 * u, cy + yy * u], fill=col, width=max(2, int(5 * u)))   # finger lines

def pointer(d, x, y, s=1.0):
    O = B.OUTL
    d.rounded_rectangle([x - 30 * s, y, x + 30 * s, y + 120 * s], radius=int(30 * s), fill=(255, 255, 255), outline=O, width=6)   # finger
    d.rounded_rectangle([x - 60 * s, y + 80 * s, x + 90 * s, y + 230 * s], radius=int(50 * s), fill=(255, 255, 255), outline=O, width=6)  # palm
    d.rounded_rectangle([x - 26 * s, y + 4 * s, x + 26 * s, y + 116 * s], radius=int(26 * s), fill=(255, 255, 255))
    d.rectangle([x - 50 * s, y + 220 * s, x + 80 * s, y + 260 * s], fill=(232, 52, 52), outline=O, width=5)

# ---------------- audio ----------------
def build_audio(path):
    mix = B.Mixer(TOTAL)
    nb = int(TOTAL / BEAT) + 1
    roots = [130.81, 174.61, 196.0, 130.81]
    for b in range(nb):
        st = b * BEAT
        if st < HOOK - 0.1: continue
        if b % 2 == 0: mix.kick(st, 0.5)
        else: mix.snare(st, 0.18)
        mix.hat(st + BEAT / 2, 0.06)
        mix.tone(st, roots[(b // 4) % 4] / 2, BEAT * 0.9, 0.28, "bass")
        if b % 2 == 1:
            for j, f in enumerate([261.63, 329.63, 392.0]): mix.tone(st + j * 0.01, f * (1 if (b // 8) % 2 == 0 else 1.122), BEAT * 0.4, 0.04, "pluck")
    for k in range(4): mix.thud(0.1 + k * 0.33, 0.55)
    for r in ROUNDS:
        # tap click + +1 chime + door burst
        mix.pop(r["tap"], 0.35); mix.chime(r["tap"] + 0.05, (1318.5, 1760.0), 0.09, 0.05)
        for k in range(int((r["open"] - r["tap"]) / 0.05)): mix.snare(r["tap"] + 0.05 + k * 0.05, 0.08)
        mix.thud(r["open"], 0.7); mix.chime(r["open"] + 0.05, (1046.5, 1318.5, 1568.0, 2093.0), 0.09)
        if r["who"] == "frog":
            for j in range(3):
                st = r["open"] + 0.4 + j * 0.45
                i0 = int(st * B.SR); n = int(0.14 * B.SR); tt = np.arange(n) / B.SR
                sig = (2 * ((120 * tt) % 1) - 1) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 28 * tt))) * np.sin(np.pi * tt / 0.14) * 0.4
                mix.add(st, np.concatenate([sig, np.zeros(int(0.03 * B.SR)), sig]))
            mix.scratch(r["open"] + 0.05, 0.25)
        else:
            snd = F.ANIMALS[r["who"]][1]
            n = 2 if r["who"] > 0 else 2
            for j in range(n): mix.add(r["open"] + 0.35 + j * 0.5, F.animal_sound(snd, 0.4), 1.0, mouth="animal")
    mix.add(YT, B.load_clip("your_turn"), mouth="barsy")
    mix.add(YT + 2.0, F.animal_sound("moo", 0.5), 1.0, mouth="animal")
    mix.add(T_END + 0.2, B.load_clip("ha_ha_ha"), mouth="barsy")
    mix.chime(T_END + 1.2, (523.25, 659.25, 783.99, 1046.5), 0.11)
    return mix.save(path)

MOUTH = {}

def frame(t):
    img = BG.copy()
    r = None
    for rr in ROUNDS:
        if rr["start"] <= t < rr["end"]: r = rr
    open_k = 0.0; rattle = 0.0; eyes = False
    if t < HOOK: rattle = 1.0 if (t % 0.66) < 0.3 else 0.0; eyes = True
    elif r:
        if t < r["open"]: eyes = True; rattle = 1.0 if t > r["tap"] else 0.3
        else: open_k = min(1, (t - r["open"]) / 0.18) * (1 - min(1, max(0, (t - (r["end"] - 0.35)) / 0.3)))
    barn_v(img, t, open_k, rattle, eyes)
    d = ImageDraw.Draw(img)
    am = B.mouth_at(MOUTH.get("animal"), t)
    # animal / frog in the doorway
    if r and t >= r["open"]:
        k = min(1, (t - r["open"]) / 0.45); jump = 150 * math.sin(math.pi * k) if k < 1 else 0
        out = r["end"] - 0.35
        scale = 0.95 * (0.4 + 0.6 * B.pop(t - r["open"], 0.45))
        if t > out: scale *= max(0.0, 1 - (t - out) / 0.3)
        if scale > 0.05:
            if r["who"] == "frog":
                fl = B.frog_img(1.6 * scale / 0.95, 0); y = OY + 900 - 180 - jump - abs(math.sin(t * 9)) * 40
                img.paste(fl, (int(BXV - fl.width / 2), int(y - fl.height / 2)), fl)
            else:
                F.animal(d, F.ANIMALS[r["who"]][0], BXV, OY + 900 - jump - am * 30, scale, am, t)
    img = B.zoom(img, 1.32, 540, 1130)
    d = ImageDraw.Draw(img)
    # Barsy (bottom-left), reacting
    bb = abs(math.sin(math.pi * t / BEAT)) * 10
    kid_m = B.mouth_at(MOUTH.get("barsy"), t)
    kw = dict(mouth=kid_m, arm=25 + 8 * math.sin(t * 6))
    if r and r["open"] <= t < r["open"] + 0.9: kw.update(arm=160, arm_l=-160, laugh=True)
    if r and r["who"] == "frog" and t >= r["open"]: kw.update(laugh=True, arm=-62, arm_l=62, left_front=True)
    if r and r["tap"] - 0.6 <= t < r["open"]: kw.update(look=(16, -10), mouth=0.4)
    if t >= T_END: kw.update(arm=150 + 12 * math.sin(t * 9), arm_l=-150, laugh=True)
    if 0 <= t - YT < 1.2: kw.update(arm=125, mouth=kid_m)
    B.put(img, "kid", 0.95, 230, 1990 - bb, mirror=True, **kw)
    d = ImageDraw.Draw(img)
    # like button + pointer during the tap phase
    if r and r["start"] <= t < r["open"] + 0.5:
        appear = B.pop(t - r["start"], 0.35)
        pressed = r["tap"] <= t < r["tap"] + 0.15
        liked = t >= r["tap"]
        s = appear * (0.9 if pressed else 1.0) * (1 + 0.06 * math.sin(t * 10) if not liked else 1)
        fade = 1 - min(1, max(0, (t - r["open"]) / 0.4))
        if s * fade > 0.05:
            thumbs_up(d, 700, 1500, s * fade, liked)
            if t < r["tap"] + 0.25:
                q = min(1, (t - r["start"]) / max(0.2, (r["tap"] - r["start"])))
                px = 900 - 180 * q; py = 1760 - 230 * q + (20 if pressed else 0)
                pointer(d, px, py, 0.9)
            if liked:
                k2 = t - r["tap"]
                B.big_text(d, (700 + 170, 1330 - 120 * k2), "+1", 90, (40, 120, 240), max(0, 1 - k2 / 0.8))
                rnd = random.Random(int(r["tap"] * 10))
                for j in range(18):
                    a = rnd.uniform(0, 6.28); sp = rnd.uniform(200, 500)
                    x = 700 + math.cos(a) * (170 + sp * k2); y = 1500 + math.sin(a) * (170 + sp * k2) + 400 * k2 * k2
                    if k2 < 0.8: B.star(d, x, y, 18 * (1 - k2), B.RAINBOW[j % 6])
    # texts (top area)
    if t < HOOK:
        B.big_text(d, (W / 2, 260), "Who's in", 120, (255, 255, 255), max(0.9, B.pop(t, 0.3)))
        B.big_text(d, (W / 2, 400), "the barn?", 120, (255, 220, 60), max(0.9, B.pop(t - 0.15, 0.3)))
    elif r:
        if t < r["open"]:
            txt = "Tap LIKE to open!" if r is ROUNDS[0] else ("Tap again!" if r["who"] != "frog" else "One more time!")
            B.big_text(d, (W / 2, 300), txt, 92, (40, 120, 240), B.pop(t - r["start"], 0.3))
        else:
            if r["who"] == "frog":
                B.big_text(d, (W / 2, 260), "FROGGY?!", 140, (60, 185, 80), B.pop(t - r["open"], 0.25))
                if t > r["open"] + 0.4: B.bubble(d, W / 2 + 200, 480, "RIBBIT!", (60, 185, 80), B.pop(t - r["open"] - 0.4, 0.25))
            else:
                an, snd, txt, col = F.ANIMALS[r["who"]]
                if not (0 <= t - YT < 2.0): B.big_text(d, (W / 2, 260), an.upper() + "!", 150, col, B.pop(t - r["open"], 0.25))
                if t > r["open"] + 0.3 and not (0 <= t - YT < 2.0):
                    B.bubble(d, W / 2 + (180 if int((t - r["open"]) * 2) % 2 == 0 else -180), 470, txt, col, B.pop((t - r["open"] - 0.3) % 0.5, 0.2))
        if 0 <= t - YT < 2.0:
            B.big_text(d, (W / 2, 230), "YOUR TURN!", 120, (232, 52, 52), B.pop(t - YT, 0.25))
            B.big_text(d, (W / 2, 360), "What does the cow say?", 66, (255, 255, 255), B.pop(t - YT - 0.2, 0.25))
            for j in range(3):
                filled = (t - YT) > 0.6 + j * 0.45
                d.ellipse([W / 2 - 90 + j * 90 - 24, 450 - 24, W / 2 - 90 + j * 90 + 24, 450 + 24], fill=(60, 185, 80) if filled else (255, 255, 255), outline=B.OUTL, width=5)
    else:
        te = t - T_END
        B.big_text(d, (W / 2, 250), "LIKE for more", 100, (255, 255, 255), B.pop(te, 0.3))
        B.big_text(d, (W / 2, 380), "animals!", 120, (255, 220, 60), B.pop(te - 0.15, 0.3))
        thumbs_up(d, 760, 1450, 0.8 * B.pop(te - 0.3, 0.4), True)
        B.subscribe_button(d, W / 2, 540, B.pop(te - 0.9, 0.4))
    # bottom pips: how many animals found
    found = sum(1 for rr in ROUNDS if t >= rr["open"])
    return img

if __name__ == "__main__":
    out, mode = sys.argv[1], sys.argv[2]
    here = os.path.dirname(os.path.abspath(__file__))
    wav = os.path.join(here, "like_audio.wav"); build_audio(wav); MOUTH.update(B.load_mouth(wav))
    if mode == "preview":
        ts = [float(x) for x in sys.argv[3].split(",")]
        print(B.contact_sheet(frame, ts, os.path.join(here, "like_prev.jpg"), 216))
    else:
        print(B.render_video(frame, TOTAL, wav, os.path.join(out, "shorts_tap_like_barn.mp4"), size=(W, H)))
