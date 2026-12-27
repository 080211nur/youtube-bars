"""Head, Shoulders, Knees and Toes — FASTER and FASTER! (public-domain song, original visuals & arrangement)."""
import math, os, random, sys
import numpy as np
from PIL import Image, ImageDraw
SKILL = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts")
sys.path.insert(0, SKILL)
import barsy_lib as B

W, H = 1920, 1080
NF = {"C4": 261.63, "D4": 293.66, "E4": 329.63, "F4": 349.23, "G4": 392.0, "A4": 440.0}
HSKT = [("G4", 1.5, "Head,", "head"), ("A4", .5, "shoul", "shoulders"), ("G4", 1, "~ders,", "shoulders"), ("F4", 1, "knees", "knees"), ("E4", 1, "and", None), ("F4", 3, "toes,", "toes")]
KAT1 = [("D4", 1, "knees", "knees"), ("E4", 1, "and", None), ("F4", 2, "toes,", "toes")]
KAT2 = [("E4", 1, "knees", "knees"), ("F4", 1, "and", None), ("G4", 2, "toes!", "toes")]
KAT3 = [("G4", 1, "knees", "knees"), ("E4", 1, "and", None), ("C4", 2, "toes!", "toes")]
EEMN = [("G4", .5, "And", None), ("G4", 1, "eyes", "eyes"), ("A4", .5, "and", None), ("G4", 1, "ears", "ears"), ("F4", 1, "and", None), ("E4", 1, "mouth", "mouth"), ("F4", 1, "and", None), ("G4", 2, "nose!", "nose")]
LINES = [HSKT + KAT1 + KAT2, HSKT + KAT1 + KAT3, EEMN, HSKT + KAT1 + KAT3]
LINE_CH = [list("CCCCGGCC"), list("CCCCGGGC"), list("CCGG"), list("CCCCGGGC")]
SPEEDS = [(96, "SLOW", (60, 185, 80)), (124, "FAST", (250, 200, 40)), (156, "SUPER FAST", (250, 140, 30)), (196, "TURBO!!!", (232, 52, 52))]
LABEL = {"head": "HEAD!", "shoulders": "SHOULDERS!", "knees": "KNEES!", "toes": "TOES!", "eyes": "EYES!", "ears": "EARS!", "mouth": "MOUTH!", "nose": "NOSE!"}

# ---------- timeline ----------
INTRO = 6.0
NOTES = []; PASSES = []; ANN = []
t = INTRO
for p, (bpm, name, col) in enumerate(SPEEDS):
    beat = 60 / bpm
    if p > 0:
        ANN.append(dict(p=p, t=t, end=t + 4 * beat)); t += 4 * beat
    ps = t
    for li, line in enumerate(LINES):
        b = 0.0
        for ni, (nt, dl, tok, part) in enumerate(line):
            NOTES.append(dict(t=t + b * beat, f=NF[nt], dur=dl * beat, tok=tok, part=part, line=li, p=p, beat=beat)); b += dl
        t += b * beat
    PASSES.append(dict(p=p, start=ps, end=t, beat=beat))
T_DIZZY = t; T_OUT = T_DIZZY + 4.6; TOTAL = T_OUT + 5.0

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def pass_at(t):
    for P in PASSES:
        if P["start"] <= t < P["end"]: return P
    return None
def current_note(t, win=None):
    best = None
    for n in NOTES:
        if n["t"] <= t: best = n
        else: break
    if best and t - best["t"] < (best["dur"] if win is None else win): return best
    return None
def speed_level(t):
    lvl = 0
    for a in ANN:
        if t >= a["t"]: lvl = a["p"]
    return lvl if t < T_DIZZY else 3

# ---------- audio ----------
CH = {"C": [130.81, 164.81, 196.0], "G": [196.0, 246.94, 293.66], "F": [174.61, 220.0, 261.63]}
def build_audio(path):
    mix = B.Mixer(TOTAL)
    # intro groove 96 bpm
    beat0 = 60 / 96
    for b in range(int(INTRO / beat0)):
        st = b * beat0
        mix.kick(st, 0.4) if b % 2 == 0 else mix.snare(st, 0.15)
        mix.tone(st, CH["C" if (b // 4) % 2 == 0 else "G"][0] / 2, beat0 * 0.9, 0.3, "bass")
    for k, f in enumerate([523.25, 659.25, 783.99]): mix.tone(0.1 + k * 0.12, f, 0.6, 0.1, "bell")
    mix.add(INTRO - 1.6, B.load_clip("your_turn"), mouth="kid")
    for P in PASSES:
        beat = P["beat"]; t0 = P["start"]; b = 0; tt = t0
        for li, line in enumerate(LINES):
            nbeats = int(sum(n[1] for n in line))
            for k in range(nbeats):
                st = t0 + k * beat; ch = CH[LINE_CH[li][k // 2]]
                if k % 2 == 0: mix.kick(st, 0.5); mix.tone(st, ch[0] / 2, beat * 0.9, 0.32, "bass")
                else:
                    mix.snare(st, 0.2); mix.tone(st, ch[2] / 2, beat * 0.9, 0.25, "bass")
                    for j, f in enumerate(ch): mix.tone(st + j * 0.008, f * 2, beat * 0.45, 0.05, "pluck")
                mix.hat(st + beat / 2, 0.06)
            t0 += nbeats * beat
    for n in NOTES:
        mix.tone(n["t"], n["f"] * 2, n["dur"] + 0.2, 0.15, "toy"); mix.tone(n["t"], n["f"] * 4, n["dur"], 0.025, "glock")
        mix.add(n["t"], B.la(n["f"] * 2, max(0.12, n["dur"] * 0.9), int(n["t"] * 100)), 0.5, mouth="kid")
        if n["part"]: mix.tone(n["t"], 1568.0 + 200 * (n["p"]), 0.15, 0.04, "bell")
    for a in ANN:   # coach whistle + riser + "FASTER!"
        i0 = int(a["t"] * B.SR); L = int(0.5 * B.SR); tt = np.arange(L) / B.SR
        whistle = np.sin(2 * np.pi * 2600 * tt) * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 30 * tt))) * np.minimum(1, tt / 0.02) * np.minimum(1, (0.5 - tt) / 0.05)
        mix.add(a["t"], 0.16 * whistle)
        mix.riser(a["t"], a["end"] - a["t"], 0.2)
        beat = 60 / SPEEDS[a["p"]][0]
        for k in range(4): mix.kick(a["t"] + k * beat, 0.5); mix.hat(a["t"] + k * beat + beat / 2)
        mix.add(a["t"] + 0.6, B.word_hey(), 1.0, mouth="kid")
    # dizzy gag
    td = T_DIZZY
    mix.sweep(td, 1.6, 1400, 300, 0.16)
    for k in range(10):
        st = td + 0.3 + k * 0.28; i0 = int(st * B.SR); L = int(0.08 * B.SR); tt = np.arange(L) / B.SR
        mix.add(st, 0.08 * np.sin(2 * np.pi * (3000 + 1500 * np.sin(tt * 80)) * tt) * np.sin(np.pi * tt / 0.08))   # tweeting birds
    mix.thud(td + 2.0, 0.8); mix.poof(td + 2.0, 0.3)
    mix.add(td + 2.6, B.load_clip("ha_ha_ha"), mouth="kid")
    # outro
    beat = 60 / 120
    for b in range(int((TOTAL - T_OUT) / beat)):
        mix.kick(T_OUT + b * beat, 0.45); mix.hat(T_OUT + b * beat + beat / 2)
    mix.chime(T_OUT + 0.1, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.11)
    for k in range(8): mix.clap(T_OUT + 0.4 + k * 0.2, 0.3)
    mix.add(T_OUT + 0.3, B.word_yay(), 1.0, mouth="kid")
    return mix.save(path)

MOUTH = {}

# ---------- scene: colourful playroom ----------
def make_room():
    img = B.gradient(W, H, (200, 240, 230), (235, 250, 245)); d = ImageDraw.Draw(img)
    for i, x in enumerate(range(0, W, 160)):
        d.rectangle([x, 0, x + 80, 820], fill=(215, 246, 238))
    # window
    d.rounded_rectangle([90, 150, 470, 520], radius=20, fill=(250, 250, 250), outline=B.OUTL, width=6)
    d.rectangle([112, 172, 448, 498], fill=(140, 205, 250)); d.ellipse([340, 200, 420, 280], fill=(255, 215, 60))
    for cx, cy, r in [(200, 260, 40), (250, 245, 50), (300, 262, 38)]: d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255))
    d.rectangle([112, 420, 448, 498], fill=(120, 200, 95)); d.line([(280, 172), (280, 498)], fill=(250, 250, 250), width=10); d.line([(112, 335), (448, 335)], fill=(250, 250, 250), width=10)
    # alphabet bunting
    pts = [(x, 60 + 50 * math.sin(math.pi * x / W)) for x in range(0, W + 1, 40)]; d.line(pts, fill=B.OUTL, width=4)
    for i, x in enumerate(range(60, W, 140)):
        y = 60 + 50 * math.sin(math.pi * x / W)
        d.polygon([(x - 45, y), (x + 45, y), (x, y + 90)], fill=B.RAINBOW[i % 6], outline=B.OUTL)
        d.text((x, y + 30), "ABCDEFGHIJKLMN"[i % 14], font=B.font(40), fill=(255, 255, 255), anchor="mm")
    # floor + mat
    d.rectangle([0, 820, W, H], fill=(225, 175, 120)); d.line([(0, 820), (W, 820)], fill=B.OUTL, width=5)
    for x in range(0, W, 160): d.line([(x, 820), (x - 80, H)], fill=(205, 155, 100), width=4)
    d.rounded_rectangle([420, 900, 1560, 1010], radius=40, fill=(120, 170, 235), outline=B.OUTL, width=6)
    # toys
    for (x, y, r, c) in [(1700, 930, 60, (232, 52, 52)), (1800, 960, 45, (60, 185, 80)), (250, 960, 50, (250, 200, 40))]:
        d.ellipse([x - r, y - r, x + r, y + r], fill=c, outline=B.OUTL, width=5); d.arc([x - r, y - r * 0.4, x + r, y + r * 0.4], 0, 180, fill=(255, 255, 255), width=5)
    return img
ROOM = make_room()

def wall_clock(d, t, speed):
    cx, cy, r = 1640, 300, 120
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255), outline=B.OUTL, width=8)
    for k in range(12):
        a = k * math.pi / 6; d.line([(cx + 0.82 * r * math.cos(a), cy + 0.82 * r * math.sin(a)), (cx + 0.95 * r * math.cos(a), cy + 0.95 * r * math.sin(a))], fill=B.OUTL, width=5)
    am = t * speed; ah = am / 12
    d.line([(cx, cy), (cx + 0.75 * r * math.sin(am), cy - 0.75 * r * math.cos(am))], fill=(232, 52, 52), width=8)
    d.line([(cx, cy), (cx + 0.5 * r * math.sin(ah), cy - 0.5 * r * math.cos(ah))], fill=B.OUTL, width=10)
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=B.OUTL)

def gauge(d, lvl_f):
    cx, cy, r = 1640, 640, 110
    d.pieslice([cx - r, cy - r, cx + r, cy + r], 180, 360, fill=(255, 255, 255), outline=B.OUTL, width=6)
    for i, (_, _, col) in enumerate(SPEEDS):
        d.arc([cx - r + 16, cy - r + 16, cx + r - 16, cy + r - 16], 180 + i * 45, 180 + (i + 1) * 45, fill=col, width=24)
    a = math.pi + (lvl_f + 0.5) / 4 * math.pi
    d.line([(cx, cy), (cx + (r - 30) * math.cos(a), cy + (r - 30) * math.sin(a))], fill=B.OUTL, width=9)
    d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=B.OUTL)
    i = int(round(lvl_f)); name, col = SPEEDS[i][1], SPEEDS[i][2]
    B.big_text(d, (cx, cy + 50), name, 40 if len(name) > 6 else 46, col)

POSES = {"head": dict(arm=168, arm_l=-168), "shoulders": dict(arm=118, arm_l=-118), "knees": dict(arm=12, arm_l=-12, left_front=True),
         "toes": dict(arm=0, arm_l=0, left_front=True), "eyes": dict(arm=148, arm_l=-148), "ears": dict(arm=162, arm_l=-162),
         "mouth": dict(arm=-55, arm_l=55, left_front=True, mouth=1.0), "nose": dict(arm=-40, arm_l=40, left_front=True)}
SQUASH = {"knees": 0.88, "toes": 0.8}
SPOT = {"head": [(350, 170)], "shoulders": [(225, 600), (475, 600)], "knees": [(280, 815), (420, 815)], "toes": [(280, 880), (420, 880)],
        "eyes": [(282, 368), (418, 368)], "ears": [(195, 215), (505, 215)], "mouth": [(350, 505)], "nose": [(350, 452)]}

def put_sq(img, kind, s, x, feet, sq=1.0, tilt=0.0, mirror=False, **kw):
    L = B.char_layer(kind, s, mirror=mirror, tilt=tilt, **kw)
    if sq < 0.999: L = L.resize((L.width, int(L.height * sq)), Image.LANCZOS)
    img.paste(L, (int(x - L.width / 2), int(feet - L.height)), L)
    return (x - L.width / 2, feet - L.height, s, sq)

def spot_xy(geom, lx, ly, mirror):
    x0, y0, s, sq = geom
    if mirror: lx = B.LW - lx
    return x0 + lx * s, y0 + ly * s * sq

KID = dict(x=700, feet=965, s=0.82); PAPA = dict(x=1200, feet=968, s=0.94)

def frame(t):
    img = ROOM.copy(); d = ImageDraw.Draw(img)
    lvl = speed_level(t)
    P = pass_at(t)
    beat = P["beat"] if P else 60 / 96
    wall_clock(d, t, [1.0, 2.5, 5, 10][lvl] if t < T_OUT else 1.0)
    n = current_note(t) if P else None
    part = n["part"] if n else None
    kid_m = max(B.mouth_at(MOUTH.get("kid"), t), 0.0)
    bounce = abs(math.sin(math.pi * t / beat)) * (8 + 4 * lvl)
    kkw = dict(mouth=kid_m); pkw = dict(mouth=kid_m * 0.6, brows=1)
    ksq = psq = 1.0; ktilt = ptilt = 0.0
    if part:
        kkw.update(POSES[part]); pkw.update(POSES[part]); ksq = psq = SQUASH.get(part, 1.0)
        if part == "mouth": kkw["mouth"] = pkw["mouth"] = 1.0
    elif P:
        kkw.update(arm=25 + 10 * math.sin(t * 6)); pkw.update(arm=25)
    if t < INTRO:
        kkw.update(arm=122 + 18 * math.sin(t * 9)); pkw.update(arm=122 + 18 * math.sin(t * 9 + 1))
    for a in ANN:
        if a["t"] <= t < a["end"]:
            kkw.update(arm=160, arm_l=-160, laugh=True); pkw.update(arm=150, arm_l=-150, mouth=0.8)
    if lvl >= 2 and P: ptilt = 4 * math.sin(t * 30) * (lvl - 1)   # papa wobbling at high speed
    dizzy = T_DIZZY <= t < T_OUT
    if dizzy:
        td = t - T_DIZZY
        if td < 2.0:
            ktilt = 11 * math.sin(td * 9) * (0.5 + td / 2); kkw = dict(eyes="half", mouth=0.6, arm=140 + 20 * math.sin(td * 12), arm_l=-140)
        else:
            ktilt = 12 * math.sin((td - 2.0) * 6); ksq = 0.72; kkw = dict(laugh=True, arm=-62, arm_l=62, left_front=True)
        pkw = dict(laugh=td > 2.4, mouth=0.8 if td < 2.4 else 0, brows=1, look=(-14, 10), arm=25)
    if t >= T_OUT:
        te = t - T_OUT; kkw = dict(arm=160, arm_l=-160, laugh=True); pkw = dict(arm=150, arm_l=-150, laugh=True)
    pfeet = PAPA["feet"] - bounce * 0.6
    pg = put_sq(img, "papa", PAPA["s"], PAPA["x"], pfeet, psq, ptilt, **pkw)
    kfeet = KID["feet"] - bounce
    kg = put_sq(img, "kid", KID["s"], KID["x"], kfeet, ksq, ktilt, mirror=True, **kkw)
    d = ImageDraw.Draw(img)
    # highlight body part
    if part and P:
        dt = t - n["t"]; s = B.pop(dt, 0.2)
        for geom, mir in ((kg, True), (pg, False)):
            for (lx, ly) in SPOT[part]:
                x, y = spot_xy(geom, lx, ly, mir)
                r = (46 + 10 * math.sin(dt * 20)) * s * geom[2]
                d.ellipse([x - r, y - r, x + r, y + r], outline=(255, 220, 60), width=9)
                d.ellipse([x - r - 7, y - r - 7, x + r + 7, y + r + 7], outline=(255, 255, 255), width=4)
        B.big_text(d, (960, 205), LABEL[part], 110, SPEEDS[lvl][2], B.pop(dt, 0.18))
    # sweat drops & speed lines
    if P and lvl >= 2:
        for j in range(lvl):
            ph = (t * 2 + j * 0.4) % 1
            x = PAPA["x"] + 160 + j * 30; y = 320 + ph * 160
            d.ellipse([x - 12, y - 18, x + 12, y + 18], fill=(120, 190, 255), outline=B.OUTL, width=3)
        for j in range(6 * (lvl - 1)):
            y = 300 + (j * 97) % 520; x = (j * 331 - t * 2600) % (W + 300) - 150
            d.line([(x, y), (x + 140, y)], fill=(255, 255, 255), width=5)
    if dizzy:
        td = t - T_DIZZY
        hx, hy = spot_xy(kg, 350, 170, True)
        for j in range(4):
            a = td * 5 + j * math.pi / 2
            bx, by = hx + 120 * math.cos(a), hy - 40 + 30 * math.sin(a)
            if j % 2: B.star(d, bx, by, 22, (255, 215, 60))
            else:
                d.ellipse([bx - 16, by - 12, bx + 16, by + 12], fill=(120, 190, 255), outline=B.OUTL, width=3)
                d.polygon([(bx + 14, by - 2), (bx + 30, by + 2), (bx + 14, by + 6)], fill=(250, 140, 30))
        B.big_text(d, (960, 205), "Whoa... dizzy!" if td < 2.0 else "Ha ha ha!", 110, (150, 75, 200), B.pop(td if td < 2 else td - 2, 0.3))
    gauge(d, lvl)
    # texts
    if t < INTRO:
        B.rainbow_text(d, 960, 205, "Head, Shoulders, Knees and Toes!", 92, B.pop(t - 0.2, 0.6))
        if t > INTRO - 1.8: B.big_text(d, (960, 1015), "Stand up! YOUR TURN!", 80, (232, 52, 52), B.pop(t - (INTRO - 1.8), 0.3))
    for a in ANN:
        if a["t"] <= t < a["end"]:
            k = t - a["t"]
            word = ["", "FASTER!", "SUPER FAST!", "TURBO!!!"][a["p"]]
            B.big_text(d, (960, 215), word, 150, SPEEDS[a["p"]][2], B.pop(k, 0.25))
            img = B.zoom(img, 1 + 0.05 * math.sin(k * 30) * max(0, 1 - k * 2), 960, 540); d = ImageDraw.Draw(img)
    if P and n is not None:
        li = n["line"]; notes = [x for x in NOTES if x["p"] == P["p"] and x["line"] == li]
        B.karaoke_line(d, W, 1020, [x["tok"] for x in notes], [x["t"] for x in notes], t, hi=SPEEDS[lvl][2] if lvl else (232, 52, 52))
    elif P:
        nn = [x for x in NOTES if x["p"] == P["p"] and x["t"] <= t]
        if nn:
            li = nn[-1]["line"]; notes = [x for x in NOTES if x["p"] == P["p"] and x["line"] == li]
            B.karaoke_line(d, W, 1020, [x["tok"] for x in notes], [x["t"] for x in notes], t, hi=SPEEDS[lvl][2] if lvl else (232, 52, 52))
    if t >= T_OUT:
        te = t - T_OUT
        B.rainbow_text(d, 960, 205, "GREAT JOB!", 130, B.pop(te, 0.4))
        B.big_text(d, (960, 1015), "Can YOU go faster?", 80, (232, 52, 52), B.pop(te - 0.8, 0.3))
        B.subscribe_button(d, 1640, 860, B.pop(te - 1.6, 0.4))
        fl = B.frog_img(0.8, 0); img.paste(fl, (int(420 - fl.width / 2), int(900 - abs(math.sin(te * 6)) * 80 - fl.height / 2)), fl)
    return img

def thumbnail(path):
    img = ROOM.copy(); d = ImageDraw.Draw(img)
    put_sq(img, "papa", 0.94, 1200, 968, 0.8, 0, **POSES["toes"], laugh=True)
    kg = put_sq(img, "kid", 0.82, 700, 965, 1.0, 0, mirror=True, **POSES["head"], laugh=True)
    d = ImageDraw.Draw(img)
    for j in range(10):
        y = 300 + (j * 97) % 520; x = (j * 331) % W; d.line([(x, y), (x + 160, y)], fill=(255, 255, 255), width=6)
    gauge(d, 3)
    B.rainbow_text(d, 960, 140, "FASTER & FASTER!", 150)
    B.bubble(d, 960, 1000, "HEAD! KNEES! TOES!", (232, 52, 52), 1.0)
    img.resize((1280, 720), Image.LANCZOS).save(path, quality=92)

if __name__ == "__main__":
    out, mode = sys.argv[1], sys.argv[2]
    here = os.path.dirname(os.path.abspath(__file__))
    wav = os.path.join(here, "hskt_audio.wav")
    if mode != "preview" or not os.path.exists(wav + ".mouth.npz"): build_audio(wav)
    MOUTH.update(B.load_mouth(wav))
    print("TOTAL", TOTAL, "passes", [(round(p["start"], 1), round(p["end"], 1)) for p in PASSES], "dizzy", round(T_DIZZY, 1))
    if mode == "preview":
        ts = [float(x) for x in sys.argv[3].split(",")]
        ims = [frame(x).resize((640, 360)) for x in ts]
        c = Image.new("RGB", (1280, 360 * ((len(ims) + 1) // 2)), "white")
        for i, im in enumerate(ims): c.paste(im, ((i % 2) * 640, (i // 2) * 360))
        c.save(os.path.join(here, "hskt_prev.jpg")); thumbnail(os.path.join(here, "hskt_thumb.jpg"))
    else:
        B.render_video(frame, TOTAL, wav, os.path.join(out, "head_shoulders_faster_barsy.mp4"), size=(W, H))
        thumbnail(os.path.join(out, "thumbnail_hskt.jpg"))
        print("done")
