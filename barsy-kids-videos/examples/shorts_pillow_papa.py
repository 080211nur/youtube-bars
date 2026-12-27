"""Shorts 9:16 teaser of "Papa's Pillow Fort Mix-Up!" (fort.py, Dottie the Ladybug is back): PILLOW PAPA?! - the tallest pillow
tower ever wobbles... and Papa is buried in a PILLOW AVALANCHE (hook) -> rewind: "The TALLEST fort ever! One more pillow..."
-> wobble... FLUMP! "Papa is a PILLOW MOUNTAIN!" -> POP! Feathers... ACHOO! Cliffhanger "How many pillows can YOU stack?".
HOOK (first 2 s): punch-in on Pillow Papa + title slam."""
import math, os, sys, random
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import teaser_kit as TK
import fort as LONG
B = K.B; OUTL = B.OUTL
W, H = TK.W, TK.H
PURP = (150, 75, 200)
T3 = LONG.TL["try3"]; AU, PU = LONG.AVAL_U, LONG.POP_U

T = TK.Teaser(LONG, [(T3 + AU + 1.25, T3 + AU + 3.65, 900, 900), (T3 + 0.0, T3 + AU + 1.25, ("wide", 1050), ("wide", 1050)),
                     (T3 + AU + 3.65, T3 + PU + 5.0, ("wide", 950), ("wide", 950))],
              "PILLOW PAPA?!", PURP, bg=((240, 225, 255), PURP), title2="Pillow avalanche!",
              question="How many pillows can YOU stack?", q_col=PURP, hook_cx=900, hook_cy=600, chords=("C", "F", "G", "C"),
              hook_word="OOPS!", hook_col=PURP, react_txt="WHAT?!")
TOTAL, MOUTH = T.TOTAL, T.MOUTH
def build_audio(path): T.build_audio(path)
def frame(t): return T.frame(t)

def _floor(d, y, col=(205, 150, 100)):
    d.rectangle([0, y - 22, W, y + 4], fill=(255, 255, 255), outline=OUTL, width=3)
    d.rectangle([0, y + 4, W, H], fill=col); d.line([(0, y + 4), (W, y + 4)], fill=OUTL, width=4)
    for k in range(5): d.line([(0, y + 40 + 52 * k), (W, y + 40 + 52 * k)], fill=tuple(int(v * 0.88) for v in col), width=3)

def cover_a(path):
    """Papa HUGE buried in a mountain of pillows, pillows + feathers flying, Dottie laughing."""
    img = B.rays(W, H, (255, 240, 215), (255, 190, 120), 22, 540, 1000).convert("RGB"); d = ImageDraw.Draw(img)
    _floor(d, 1700)
    P = dict(x=540, feet=1950, s=1.15, mirror=True)
    S.sticker(img, "papa", 1.15, 540, 1950, 14, mirror=True, mouth=1.0, brows=1, arm=172, arm_l=-172); d = ImageDraw.Draw(img)
    for k, (dx, dy) in enumerate([(-330, 0), (-110, 20), (110, 10), (330, 0), (-230, -130), (0, -150), (230, -130), (-380, -260), (380, -250)]):
        LONG.pillow(d, 540 + dx, 1880 + dy, 300, 140, LONG.PCOL[k % 6], 0.3 * math.sin(k * 1.7))
    hx, hy = LONG.papa_top(P); LONG.pillow(d, hx + 10, hy + 40, 280, 130, LONG.PCOL[5], 0.15)
    for k in range(5): LONG.pillow(d, 130 + 200 * k, 640 + 90 * (k % 2), 170, 80, LONG.PCOL[k], 0.6 * math.sin(k * 2))
    for k in range(12): LONG.feather(d, 80 + 85 * k, 860 + 70 * math.sin(k * 1.3), k, 2.0)
    S.dottie_sticker(img, 0.45, 930, 1500, 12, fly=1.0, laugh=True, arm=165, arm_l=-165, ant=1.0); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 180), "PILLOW", 170, (255, 255, 255)); B.big_text(d, (W / 2, 360), "PAPA?!", 190, PURP)
    B.bubble(d, 260, 560, "FLUMP!", (232, 52, 52), 1.0)
    return TK.cover_save(img, path)

def cover_b(path):
    """the wobbly pillow tower about to fall, Papa reaching up with one more pillow, Barsy shocked."""
    img = B.rays(W, H, (225, 240, 255), (140, 190, 255), 22, 540, 1000).convert("RGB"); d = ImageDraw.Draw(img)
    _floor(d, 1700)
    for k in range(9): LONG.pillow(d, 700 + 18 * math.sin(k * 1.1) * k / 3, 1650 - 120 * k, 260 - 10 * k, 120 - 4 * k, LONG.PCOL[k % 6], 0.08 * math.sin(k * 1.3) * k / 3)
    S.sticker(img, "papa", 0.8, 330, 1960, 12, mirror=True, mouth=1.0, brows=1, arm=175, arm_l=-60, look=(30, -40)); d = ImageDraw.Draw(img)
    S.sticker(img, "kid", 0.42, 960, 1980, 10, mirror=False, mouth=1.0, brows=1, arm=170, arm_l=-170, look=(-30, -40)); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 180), "WOBBLE", 170, (255, 255, 255)); B.big_text(d, (W / 2, 360), "WOBBLE!", 180, PURP)
    B.bubble(d, 880, 600, "UH OH!", (232, 52, 52), 1.0)
    return TK.cover_save(img, path)

def thumbnail(path):
    return cover_a(os.path.join(os.path.dirname(path), "cover_shorts_pillow_papa.jpg"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_pillow_papa", (W, H), lufs=-15)
