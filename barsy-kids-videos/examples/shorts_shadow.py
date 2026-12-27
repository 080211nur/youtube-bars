"""Shorts 9:16 ~28 s: WHO IS IT? — guess the shadow behind a glowing screen (cow, duck, pig), countdown + 'your turn',
colour reveal with its sound; twist: a HUGE scary horned shadow... it's only Froggy with a flashlight. Original."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import hush as Hh
import farm as F
B = K.B; OUTL = B.OUTL; clamp, ease, pop = K.clamp, K.ease, K.pop

W, H = 1080, 1920
SCR = (90, 380, 990, 1300)          # the glowing screen
ROUNDS = [("cow", "It's a COW!", "MOO!"), ("duck", "It's a DUCK!", "QUACK!"), ("pig", "It's a PIG!", "OINK!"), ("monster", "It's FROGGY!", "BOO!")]
R = []; t0 = 0.0
for i, r in enumerate(ROUNDS):
    ln = 6.0 if i < 3 else 8.0
    R.append(dict(kind=r[0], txt=r[1], snd=r[2], start=t0, reveal=t0 + (3.6 if i < 3 else 4.2), end=t0 + ln)); t0 += ln
T_END = t0; TOTAL = T_END + 3.2

def build_audio(path):
    mix = B.Mixer(TOTAL)
    for r in R:
        n = 0
        while r["start"] + n * 0.25 < r["reveal"] - 0.5:   # mystery pizzicato
            st = r["start"] + n * 0.25; mix.tone(st, [220.0, 261.63, 246.94, 196.0][n % 4] * (1.5 if r["kind"] == "monster" else 2), 0.2, 0.1, "pluck")
            if n % 2 == 0: mix.tone(st, 110.0 if r["kind"] != "monster" else 82.4, 0.3, 0.22, "bass")
            n += 1
        mix.tone(r["start"] + 0.05, 1568.0, 0.3, 0.05, "glock")
        if r is R[0]: mix.add(r["start"] + 0.1, B.word_wow() * 0.8, 0.8, mouth="kid")
        mix.add(r["start"] + 1.3, B.load_clip("your_turn"), 0.9, mouth="kid")
        for k in range(3): mix.tone(r["reveal"] - 1.8 + k * 0.6, 1046.5, 0.12, 0.1, "pluck")
        for k in range(10): mix.snare(r["reveal"] - 0.5 + k * 0.05, 0.05 + 0.015 * k)
        if r["kind"] == "monster":
            mix.tone(r["start"] + 0.2, 55.0, 2.0, 0.25, "bass"); mix.gong(r["start"] + 0.2, 0.25)
            mix.scratch(r["reveal"], 0.3); mix.boing(r["reveal"] + 0.15, 0.3)
            mix.add(r["reveal"] + 0.6, B.load_clip("ha_ha_ha"), 1.0, mouth="kid")
        else:
            mix.pop(r["reveal"], 0.5); mix.chime(r["reveal"] + 0.05, (1046.5, 1318.5, 1568.0, 2093.0), 0.09)
            snd = {"cow": F.animal_sound("moo", 0.7), "duck": F.animal_sound("quack", 0.35), "pig": F.animal_sound("oink", 0.5)}[r["kind"]]
            mix.add(r["reveal"] + 0.25, snd, 0.8)
            if r["kind"] == "duck": mix.add(r["reveal"] + 0.65, F.animal_sound("quack", 0.35), 0.8)
            mix.add(r["reveal"] + 1.0, B.word_yay(), 0.8, mouth="kid")
    te = T_END
    for b in range(int((TOTAL - te) / 0.5)): mix.kick(te + b * 0.5, 0.45); mix.hat(te + b * 0.5 + 0.25)
    mix.chime(te + 0.05, (523.25, 659.25, 783.99, 1046.5, 1318.5), 0.1)
    for k in range(6): mix.clap(te + 0.6 + k * 0.2, 0.3)
    return mix.save(path)

MOUTH = {}

def make_bg():
    img = B.gradient(W, H, (40, 30, 80), (90, 60, 140)); d = ImageDraw.Draw(img)
    for k in range(9):  # curtains
        x = k * 60; d.rectangle([x, 0, x + 50, H], fill=(170, 40, 60) if k % 2 == 0 else (150, 30, 50))
        d.rectangle([W - x - 50, 0, W - x, H], fill=(170, 40, 60) if k % 2 == 0 else (150, 30, 50))
    d.rectangle([0, 0, W, 120], fill=(150, 30, 50)); d.rectangle([0, 1560, W, H], fill=(120, 80, 60))
    for x in range(0, W, 90): d.line([(x, 1560), (x - 60, H)], fill=(100, 65, 50), width=4)
    return img
BG = make_bg()

def screen(img, glow, col=(255, 245, 210)):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([SCR[0] - 14, SCR[1] - 14, SCR[2] + 14, SCR[3] + 14], radius=30, fill=(120, 80, 50), outline=OUTL, width=8)
    d.rounded_rectangle(SCR, radius=20, fill=tuple(int(c * (0.85 + 0.15 * glow)) for c in col))
    for x in (SCR[0] + 60, SCR[2] - 60): d.rectangle([x - 14, SCR[3] + 10, x + 14, 1620], fill=(120, 80, 50), outline=OUTL, width=5)

_LAY = {}
def subject_layer(kind):
    if kind in _LAY: return _LAY[kind]
    L = Image.new("RGBA", (800, 800), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    if kind in ("cow", "pig", "duck"): F.animal(d, kind, 400, 760, 1.15 if kind != "duck" else 1.2, 0.9, 0.3, False)
    elif kind == "frog":
        f = B.frog_img(1.2); L.paste(f, (400 - f.width // 2, 760 - f.height), f)
    _LAY[kind] = L; return L

def monster_shadow():
    L = Image.new("RGBA", (900, 900), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.ellipse([150, 260, 750, 900], fill=(0, 0, 0, 255))
    for s in (-1, 1):
        d.polygon([(450 + s * 160, 330), (450 + s * 330, 40), (450 + s * 250, 360)], fill=(0, 0, 0, 255))
        d.polygon([(450 + s * 280, 600), (450 + s * 440, 520), (450 + s * 300, 680)], fill=(0, 0, 0, 255))
    for k in range(5): d.polygon([(250 + k * 100, 860), (300 + k * 100, 960), (350 + k * 100, 860)], fill=(0, 0, 0, 255))
    return L
MONSTER = monster_shadow()

def silhouette(L, a=255):
    S = Image.new("RGBA", L.size, (20, 15, 30, 0)); S.putalpha(L.getchannel("A").point(lambda v: a if v > 30 else 0))
    return S

def frame(t):
    img = BG.copy(); d = ImageDraw.Draw(img)
    km = B.mouth_at(MOUTH.get("kid"), t)
    r = next((x for x in R if x["start"] <= t < x["end"]), None)
    if r is not None:
        tl = t - r["start"]; rv = t >= r["reveal"]; tr = t - r["reveal"]
        screen(img, 0.5 + 0.5 * math.sin(t * 3)); d = ImageDraw.Draw(img)
        cx, base = 540, SCR[3] - 40
        wob = 10 * math.sin(t * 5)
        if r["kind"] == "monster":
            if not rv:
                k = 0.92 + 0.04 * math.sin(t * 4); S = silhouette(MONSTER).resize((int(900 * k), int(900 * k)))
                C = img.crop(SCR); C.paste(S, (int(cx - S.width / 2 + wob - SCR[0]), int(base - S.height + 60 - SCR[1])), S); img.paste(C, SCR[:2])
                # flashlight beam from behind (hint)
            else:
                k = clamp(tr / 0.4)
                L = subject_layer("frog"); img.paste(L, (int(cx - 400), int(base - 760 + 40)), L)
                d = ImageDraw.Draw(img)
                d.polygon([(cx + 180, base - 230), (cx + 420, base - 420), (cx + 420, base - 80)], fill=(255, 250, 170))
                d.rounded_rectangle([cx + 120, base - 260, cx + 200, base - 200], radius=12, fill=(80, 80, 100), outline=OUTL, width=5)
        else:
            L = subject_layer(r["kind"])
            if not rv:
                S = silhouette(L); img.paste(S, (int(cx - 400 + wob), int(base - 760)), S)
            else:
                k = clamp(tr / 0.3); z = 1 + 0.15 * math.sin(math.pi * k)
                Lz = L.resize((int(800 * z), int(800 * z))); img.paste(Lz, (int(cx - Lz.width / 2), int(base - 760 * z)), Lz)
                d = ImageDraw.Draw(img); K.confetti(d, cx, 700, tr, 30, seed=len(r["kind"]))
        d = ImageDraw.Draw(img)
        # question / countdown / reveal text
        if not rv:
            B.big_text(d, (W / 2, 230), "WHO IS IT?", 130, (255, 220, 60), max(0.92 if r is R[0] else 0, pop(tl, 0.3)))
            cd = r["reveal"] - t
            if cd < 1.8:
                n = 3 - int((1.8 - cd) / 0.6); K.badge(d, W / 2, 1450, str(max(1, n)), (232, 52, 52), 80, pop(((1.8 - cd) % 0.6), 0.2))
            elif tl > 1.2: B.big_text(d, (W / 2, 1450), "Your turn!", 100, (255, 255, 255), pop(tl - 1.2, 0.3))
        else:
            B.big_text(d, (W / 2, 230), r["txt"], 120 if len(r["txt"]) < 12 else 104, (60, 200, 90) if r["kind"] in ("monster",) else (255, 220, 60), pop(tr, 0.3))
            if r["kind"] != "monster": B.bubble(d, 820, 520, r["snd"], (232, 52, 52), pop(tr - 0.25, 0.25) * 0.9)
            else: B.bubble(d, 300, 520, "Ha ha ha!", (45, 110, 230), pop(tr - 0.6, 0.25) * 0.9)
        # Barsy watching (bottom)
        scared = r["kind"] == "monster" and not rv
        B.put(img, "kid", 0.62, 860, H + 120 - (abs(math.sin(t * 7)) * 30 if rv and tr < 1.5 else 0), mirror=False, arm=150 if (rv or scared) else 40,
              arm_l=-150 if (rv or scared) else -40, mouth=max(km, 0.8 if scared else 0), laugh=rv and r["kind"] == "monster" and tr > 0.6,
              look=(-10, -10), brows=1 if scared else 0)
        d = ImageDraw.Draw(img)
        for j in range(4):
            done = t >= R[j]["reveal"]; x = W / 2 - 105 + j * 70
            d.ellipse([x - 20, 140 - 20, x + 20, 140 + 20], fill=(255, 215, 60) if done else (255, 255, 255), outline=OUTL, width=4)
    else:
        te = t - T_END
        screen(img, 1.0); d = ImageDraw.Draw(img)
        for j, kind in enumerate(["cow", "duck", "pig"]):
            L = subject_layer(kind).resize((380, 380)); img.paste(L, (int(140 + j * 300 - 190), int(1260 - 370 - abs(math.sin(te * 6 + j)) * 30)), L)
        L = subject_layer("frog").resize((420, 420)); img.paste(L, (330, 880 - int(abs(math.sin(te * 5)) * 40)), L)
        d = ImageDraw.Draw(img)
        B.rainbow_text(d, W / 2, 260, "Play again?", 130, pop(te, 0.3))
        B.subscribe_button(d, W / 2, 1450, pop(te - 0.6, 0.4))
    return img

if __name__ == "__main__":
    print("TOTAL", TOTAL)
    K.main(sys.modules[__name__], "shorts_who_is_it", (W, H), lufs=-15)
