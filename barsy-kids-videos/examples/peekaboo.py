"""Vertical Short: Where's Barsy? PEEKABOO! (tree tail, bush ears, jack-in-the-box, Papa behind a tiny flower)"""
import math, os, random, sys
import numpy as np
from PIL import Image, ImageDraw
SKILL = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts")
sys.path.insert(0, SKILL)
import barsy_lib as B

W, H = 1080, 1920
BEAT = 60 / 120
R = []  # rounds: (kind, start, reveal, end)
t0 = 0.0
for kind, ln, rv in [("tree", 5.2, 2.9), ("bush", 4.4, 2.3), ("box", 4.6, 2.4), ("papa", 5.6, 3.6)]:
    R.append(dict(kind=kind, start=t0, reveal=t0 + rv, end=t0 + ln)); t0 += ln
T_END = t0; TOTAL = T_END + 3.6
GROUND = 1560

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))

def make_bg():
    img = B.gradient(W, H, (120, 200, 250), (215, 240, 255)); d = ImageDraw.Draw(img)
    d.ellipse([-500, 1180, 1600, 2500], fill=(130, 200, 100)); d.rectangle([0, 1480, W, H], fill=(120, 195, 90))
    for cx, cy, r in [(220, 330, 65), (300, 300, 80), (380, 330, 65), (800, 240, 55), (870, 215, 70), (940, 240, 55)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255))
    rnd = random.Random(5)
    for _ in range(140):
        x, y = rnd.randint(0, W), rnd.randint(1500, H)
        d.line([(x, y), (x - 6, y - 16)], fill=(95, 165, 65), width=4); d.line([(x, y), (x + 6, y - 14)], fill=(95, 165, 65), width=4)
    for _ in range(26):
        x, y = rnd.randint(0, W), rnd.randint(1520, H - 10); c = rnd.choice([(255, 255, 255), (255, 220, 60), (255, 140, 170)])
        for a in range(5):
            ang = a * 1.2566; d.ellipse([x + 11 * math.cos(ang) - 8, y + 11 * math.sin(ang) - 8, x + 11 * math.cos(ang) + 8, y + 11 * math.sin(ang) + 8], fill=c)
    return img
BG = make_bg()

def tree(d, cx, sway=0.0):
    O = B.OUTL
    d.rounded_rectangle([cx - 150, 900, cx + 150, GROUND + 20], radius=40, fill=(150, 100, 65), outline=O, width=7)
    for k in range(5): d.arc([cx - 120 + k * 50, 1000 + k * 90, cx - 60 + k * 50, 1060 + k * 90], 200, 340, fill=(120, 80, 50), width=6)
    for (x, y, r) in [(-200, 780, 230), (200, 780, 230), (0, 640, 280), (-90, 900, 200), (110, 910, 200)]:
        d.ellipse([cx + x + sway - r, y - r, cx + x + sway + r, y + r], fill=(80, 175, 80), outline=O, width=7)
    for (x, y, r) in [(-200, 780, 210), (200, 780, 210), (0, 640, 260), (-90, 900, 180), (110, 910, 180)]:
        d.ellipse([cx + x + sway - r, y - r, cx + x + sway + r, y + r], fill=(95, 190, 90))
    for (x, y) in [(-180, 700), (60, 560), (220, 760), (-60, 860), (140, 880)]:
        d.ellipse([cx + x + sway - 16, y - 16, cx + x + sway + 16, y + 16], fill=(235, 60, 60), outline=O, width=3)

def bush(d, cx, top, shake=0.0):
    O = B.OUTL
    pts = [(-330, 120, 170), (330, 120, 170), (-170, 40, 200), (170, 40, 200), (0, 0, 220)]
    for (x, y, r) in pts: d.ellipse([cx + x + shake - r, top + y - r * 0.8, cx + x + shake + r, top + y + r * 1.2], fill=(70, 160, 70), outline=O, width=7)
    for (x, y, r) in pts: d.ellipse([cx + x + shake - r + 14, top + y - r * 0.8 + 14, cx + x + shake + r - 14, top + y + r * 1.2 - 8], fill=(85, 178, 82))
    d.rectangle([0, GROUND - 10, W, GROUND + 40], fill=(120, 195, 90))
    for (x, y) in [(-250, 70), (-60, -40), (150, 30), (300, 110)]:
        for a in range(5):
            ang = a * 1.2566; px, py = cx + x + shake + 14 * math.cos(ang), top + y + 14 * math.sin(ang)
            d.ellipse([px - 11, py - 11, px + 11, py + 11], fill=(255, 140, 180))
        d.ellipse([cx + x + shake - 7, top + y - 7, cx + x + shake + 7, top + y + 7], fill=(255, 220, 60))

def gift(d, cx, base, wob=0.0, lid_off=None):
    O = B.OUTL; w = 300; h = 330
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
    ld.rounded_rectangle([cx - w, base - 2 * h + 40, cx + w, base], radius=24, fill=(150, 75, 200), outline=O, width=8)
    for k in range(6): ld.ellipse([cx - w + 60 + k * 95, base - 400 + (k % 2) * 140, cx - w + 100 + k * 95, base - 360 + (k % 2) * 140], fill=(255, 220, 60))
    ld.rectangle([cx - 40, base - 2 * h + 40, cx + 40, base], fill=(255, 215, 60), outline=O, width=5)
    return L.rotate(wob, center=(cx, base))

def lid(d, cx, y, rot=0.0):
    O = B.OUTL
    L = Image.new("RGBA", (760, 360), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
    ld.rounded_rectangle([30, 200, 730, 300], radius=20, fill=(170, 95, 220), outline=O, width=8)
    ld.rectangle([340, 200, 420, 300], fill=(255, 215, 60), outline=O, width=5)
    for s in (-1, 1):
        ld.ellipse([380 + s * 150 - 110, 80, 380 + s * 150 + 110, 210], fill=(255, 215, 60), outline=O, width=7)
    ld.ellipse([340, 150, 420, 220], fill=(255, 215, 60), outline=O, width=6)
    if abs(rot) > 0.5: L = L.rotate(rot, resample=Image.BICUBIC, expand=True)
    return L

def spring(d, cx, top, bottom):
    pts = []
    n = 9
    for i in range(n * 8 + 1):
        u = i / (n * 8); y = bottom + (top - bottom) * u; x = cx + 55 * math.sin(u * n * 2 * math.pi)
        pts.append((x, y))
    d.line(pts, fill=B.OUTL, width=16); d.line(pts, fill=(190, 190, 205), width=9)

def flower(d, cx, base, h=330):
    d.line([(cx, base), (cx + 10, base - h)], fill=(60, 140, 60), width=14)
    d.ellipse([cx - 70, base - h * 0.55, cx, base - h * 0.45], fill=(80, 170, 80), outline=B.OUTL, width=4)
    for a in range(6):
        ang = a * math.pi / 3; px, py = cx + 10 + 48 * math.cos(ang), base - h + 48 * math.sin(ang)
        d.ellipse([px - 36, py - 36, px + 36, py + 36], fill=(255, 140, 180), outline=B.OUTL, width=4)
    d.ellipse([cx + 10 - 32, base - h - 32, cx + 10 + 32, base - h + 32], fill=(255, 215, 60), outline=B.OUTL, width=4)

# ---------------- audio ----------------
def build_audio(path):
    mix = B.Mixer(TOTAL)
    for r in R:
        # sneaky tiptoe pizzicato until the reveal
        tiptoe = [392.0, 329.63, 392.0, 329.63, 440.0, 392.0, 349.23, 329.63]
        b = 0
        while r["start"] + b * BEAT / 2 < r["reveal"] - 0.6:
            st = r["start"] + b * BEAT / 2
            mix.tone(st, tiptoe[b % 8], 0.2, 0.12, "pluck")
            if b % 2 == 0: mix.tone(st, 98.0 if (b // 4) % 2 == 0 else 110.0, 0.3, 0.25, "bass")
            b += 1
        n = int(0.6 / 0.05)
        for k in range(n): mix.snare(r["reveal"] - 0.6 + k * 0.05, 0.05 + 0.15 * k / n)
        mix.kick(r["reveal"], 0.8)
        if r["kind"] == "papa":
            # sad trombone "we can see you" then laugh
            for k, f in enumerate([233.08, 220.0, 207.65, 196.0]):
                i0 = int((r["reveal"] + k * 0.32) * B.SR); n2 = int((0.3 if k < 3 else 0.9) * B.SR); tt = np.arange(n2) / B.SR
                saw = 2 * ((np.cumsum(f * (1 + (0.02 * np.sin(2 * np.pi * 6 * tt) if k == 3 else 0))) / B.SR) % 1) - 1
                mix.add(r["reveal"] + k * 0.32, 0.18 * saw * np.minimum(1, tt / 0.02) * np.exp(-tt * (1.5 if k == 3 else 4)))
            mix.add(r["reveal"] + 1.6, B.load_clip("ha_ha_ha"), mouth="kid")
        else:
            mix.pop(r["reveal"], 0.5)
            mix.chime(r["reveal"] + 0.05, (1046.5, 1318.5, 1568.0, 2093.0), 0.1)
            if r["kind"] == "box": mix.boing(r["reveal"] + 0.05, 0.35)
            boo = B.kid_voice([(0, "u"), (1, "u")], [(0, 520), (0.4, 640), (1, 560)], 0.45, 0.5, 21)
            mix.add(r["reveal"] + 0.08, boo, 1.0, mouth="kid")
            if r["kind"] == "tree": mix.add(r["reveal"] + 0.7, B.load_clip("ha_ha_ha"), mouth="kid")
            else:
                hee = np.concatenate([B.kid_voice([(0, "i"), (1, "i")], [(0, 700), (1, 640)], 0.12, 0.35, 30 + k) for k in range(4)])
                mix.add(r["reveal"] + 0.7, hee, 1.0, mouth="kid")
            # bright jingle after reveal
            for k, f in enumerate([523.25, 659.25, 783.99, 659.25, 783.99, 1046.5]):
                mix.tone(r["reveal"] + 0.6 + k * 0.18, f, 0.3, 0.1, "toy")
        if r["kind"] == "box":
            for k in range(int((r["reveal"] - r["start"]) / 0.25)): mix.thud(r["start"] + 0.5 + k * 0.25, 0.15)
    # finale
    te = T_END
    for b in range(int((TOTAL - te) / BEAT)):
        mix.kick(te + b * BEAT, 0.5); mix.hat(te + b * BEAT + BEAT / 2)
    mix.chime(te + 0.05, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.11)
    boo = B.kid_voice([(0, "u"), (1, "u")], [(0, 520), (0.4, 640), (1, 560)], 0.5, 0.5, 22)
    for v in range(3): mix.add(te + 0.1 + v * 0.02, boo * [1, .7, .6][v], 1.0, mouth="kid" if v == 0 else None)
    for k in range(6): mix.clap(te + 0.8 + k * 0.2, 0.3)
    return mix.save(path)

MOUTH = {}

def frame(t):
    img = BG.copy(); d = ImageDraw.Draw(img)
    r = next((x for x in R if x["start"] <= t < x["end"]), None)
    km = B.mouth_at(MOUTH.get("kid"), t)
    cap = None
    if r:
        tl = t - r["start"]; rv = t >= r["reveal"]; tr = t - r["reveal"]
        if r["kind"] == "tree":
            cx = 600
            if not rv:
                # Barsy hidden behind the trunk; tail wags out on the left
                wag = 6 * math.sin(t * 8)
                B.put(img, "kid", 0.78, cx - 40, GROUND + 10, mirror=True, tilt=wag)
                d = ImageDraw.Draw(img); tree(d, cx)
                cap = ("Where's Barsy?", (255, 255, 255))
                if tl > 1.0: B.bubble(d, 250, 1180, "a tail?!", (232, 52, 52), B.pop(tl - 1.0, 0.3) * 0.8)
            else:
                d = ImageDraw.Draw(img); tree(d, cx, 6 * math.sin(tr * 20) * max(0, 1 - tr))
                k = clamp(tr / 0.35)
                B.put(img, "kid", 0.9, cx - 380 * k + 60, GROUND + 60 - 120 * math.sin(math.pi * k), mirror=True,
                      arm=160, arm_l=-160, laugh=tr > 0.5, mouth=max(km, 0.9 if tr < 0.5 else 0))
                cap = ("PEEKABOO!", (232, 52, 52))
        elif r["kind"] == "bush":
            cx = 540; top = 1230
            if not rv:
                peek = 40 * (0.5 + 0.5 * math.sin(tl * 3))
                B.put(img, "kid", 0.85, cx, top + 404 - peek, mirror=True, blink=(tl % 1.3) < 0.15)
                d = ImageDraw.Draw(img); bush(d, cx, top)
                img.paste(BG.crop((0, 1468, W, H)), (0, 1468)); d = ImageDraw.Draw(img); bush(d, cx, top) if False else None
                cap = ("Where's Barsy?", (255, 255, 255))
                if tl > 0.9: B.bubble(d, 850, 1020, "ears!", (250, 140, 30), B.pop(tl - 0.9, 0.3) * 0.8)
            else:
                k = clamp(tr / 0.3)
                B.put(img, "kid", 0.85, cx, top + 404 - 40 - 480 * B.ease(k) + 30 * math.sin(tr * 8) * (k >= 1), mirror=True,
                      arm=160, arm_l=-160, laugh=tr > 0.4, mouth=max(km, 0.9 if tr < 0.4 else 0))
                d = ImageDraw.Draw(img); bush(d, cx, top, 10 * math.sin(tr * 30) * max(0, 1 - tr * 2))
                img.paste(BG.crop((0, 1468, W, H)), (0, 1468)); d = ImageDraw.Draw(img); bush(d, cx, top) if False else None
                cap = ("BOO!", (250, 140, 30))
        elif r["kind"] == "box":
            cx = 540; base = GROUND + 30
            wob = (5 * math.sin(tl * 25) if (tl % 0.5) < 0.25 else 0) if not rv else 0
            if rv:
                k = clamp(tr / 0.25); top_y = base - 450 - 220 * B.ease(k) + 40 * math.sin(tr * 12) * math.exp(-tr * 2) * (k >= 1)
                spring(d, cx, top_y, base - 300)
                B.put(img, "kid", 0.7, cx, top_y + 60, mirror=True, arm=160, arm_l=-160, laugh=tr > 0.4, mouth=max(km, 0.9 if tr < 0.4 else 0))
                d = ImageDraw.Draw(img)
            g = gift(d, cx, base, wob); img.paste(g, (0, 0), g); d = ImageDraw.Draw(img)
            if not rv:
                ll = lid(d, cx, 0, wob); img.paste(ll, (int(cx - ll.width / 2), int(base - 2 * 330 + 40 - 240 - abs(wob) * 4)), ll)
                cap = ("What's in the box?", (255, 255, 255))
            else:
                q = clamp(tr / 0.9)
                ll = lid(d, cx, 0, q * 400); img.paste(ll, (int(cx + 450 * q - ll.width / 2), int(base - 860 - 600 * math.sin(math.pi * q * 0.8))), ll)
                cap = ("SURPRISE!", (150, 75, 200))
            d = ImageDraw.Draw(img)
        else:  # papa behind a tiny flower
            cx = 560
            B.put(img, "papa", 1.05, cx, GROUND + 60, arm=150 if not rv else 25, arm_l=-150 if not rv else -28,
                  laugh=rv and tr > 1.6, mouth=0.0 if not rv else (0.8 if tr < 1.6 else 0), brows=1, look=(-12, 0) if rv else (0, 0))
            d = ImageDraw.Draw(img)
            ph = GROUND + 60 - (900 - 390) * 1.05     # papa head centre y
            if not rv:   # paws over his eyes
                for ex in (-70, 70):
                    d.ellipse([cx + ex * 1.05 - 55, ph - 35 - 45, cx + ex * 1.05 + 55, ph - 35 + 45], fill=(238, 238, 243), outline=B.OUTL, width=6)
            elif tr < 1.6:   # one eye peeking
                d.ellipse([cx + 70 * 1.05 - 55, ph - 35 - 45, cx + 70 * 1.05 + 55, ph - 35 + 45], fill=(238, 238, 243), outline=B.OUTL, width=6)
            flower(d, cx + 40, GROUND + 80, 380)
            if not rv:
                cap = ("Where's Papa?", (255, 255, 255))
                if tl > 1.2: B.bubble(d, 830, 700, "Hmm...", (45, 110, 230), B.pop(tl - 1.2, 0.3) * 0.8)
            else:
                cap = ("Papa, we can", (255, 255, 255))
                B.big_text(d, (W / 2, 470), "SEE YOU!", 130, (232, 52, 52), B.pop(tr - 0.2, 0.3))
                if tr > 1.6:   # Barsy runs in laughing
                    k = clamp((tr - 1.6) / 0.4)
                    B.put(img, "kid", 0.7, W + 200 - 380 * k, GROUND + 140, mirror=True, laugh=True, arm=-62, arm_l=62, left_front=True)
                    d = ImageDraw.Draw(img)
        if cap:
            ss = B.pop(t - (r["reveal"] if rv else r["start"]), 0.3)
            if not rv and r is R[0]: ss = max(0.9, ss)     # visible from frame 0 (hook)
            B.big_text(d, (W / 2, 340), cap[0], 110 if len(cap[0]) < 16 else 92, cap[1], ss)
        # progress dots
        for j in range(4):
            done = (t >= R[j]["reveal"]) if j <= R.index(r) else False
            cx_ = W / 2 - 105 + j * 70
            d.ellipse([cx_ - 20, 175 - 20, cx_ + 20, 175 + 20], fill=(255, 215, 60) if done else (255, 255, 255), outline=B.OUTL, width=4)
    else:
        te = t - T_END
        B.put(img, "papa", 1.0, 700, GROUND + 70 - abs(math.sin(te * 6)) * 20, arm=150, arm_l=-150, laugh=True)
        B.put(img, "kid", 0.85, 330, GROUND + 80 - abs(math.sin(te * 7)) * 40, mirror=True, arm=160, arm_l=-160, laugh=True)
        d = ImageDraw.Draw(img)
        fl = B.frog_img(0.8, te * 200 if te < 1 else 0); img.paste(fl, (int(870 - fl.width / 2), int(GROUND - 60 - abs(math.sin(te * 5)) * 60 - fl.height / 2)), fl)
        d = ImageDraw.Draw(img)
        B.rainbow_text(d, W / 2, 330, "PEEKABOO!", 150, B.pop(te, 0.3))
        for j in range(10):
            a = j * 0.628 + te * 1.4
            B.star(d, W / 2 + 430 * math.cos(a), 360 + 160 * math.sin(a), 24, B.RAINBOW[j % 6])
        B.big_text(d, (W / 2, 520), "Play again? LIKE!", 76, (255, 255, 255), B.pop(te - 0.8, 0.3))
        B.subscribe_button(d, W / 2, 640, B.pop(te - 1.4, 0.4))
    return img

if __name__ == "__main__":
    out, mode = sys.argv[1], sys.argv[2]
    here = os.path.dirname(os.path.abspath(__file__))
    wav = os.path.join(here, "peekaboo_audio.wav"); build_audio(wav); MOUTH.update(B.load_mouth(wav))
    if mode == "preview":
        ts = [float(x) for x in sys.argv[3].split(",")]
        print(B.contact_sheet(frame, ts, os.path.join(here, "peek_prev.jpg"), 300))
    else:
        print(B.render_video(frame, TOTAL, wav, os.path.join(out, "shorts_peekaboo.mp4"), size=(W, H)))
