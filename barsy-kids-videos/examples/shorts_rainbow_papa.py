"""Shorts 9:16 teaser of "Papa's Painting Mix-Up!" (paint.py, Kip the Kangaroo is back): RAINBOW PAPA?! - Papa spins with two
brushes and gets painted in EVERY color (hook) -> rewind: "Two brushes! Super fast! Swish, swish, SWISH!" -> SPLAT!
"RAINBOW PAPA!" "Every color is on YOU!" Cliffhanger "Can YOU name all the colors?".
HOOK (first 2 s): punch-in on Rainbow Papa + title slam."""
import math, os, sys, random
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import teaser_kit as TK
import paint as LONG
B = K.B; OUTL = B.OUTL
W, H = TK.W, TK.H
PURP = (150, 75, 200)
T3 = LONG.TL["try3"]; SU = LONG.SPLAT3_U

T = TK.Teaser(LONG, [(T3 + SU + 0.2, T3 + SU + 2.6, 860, 860), (T3 + 0.0, T3 + SU + 0.2, ("wide", 960), ("wide", 960)),
                     (T3 + SU + 2.6, T3 + SU + 11.6, ("wide", 960), ("wide", 960))],
              "RAINBOW PAPA?!", PURP, bg=((240, 220, 255), PURP), title2="Too much paint!",
              question="Can YOU name all the colors?", q_col=PURP, hook_cx=860, hook_cy=560, chords=("C", "F", "G", "C"),
              hook_word="COLORS!", hook_col=PURP, react_txt="WHAT?!")
TOTAL, MOUTH = T.TOTAL, T.MOUTH
def build_audio(path): T.build_audio(path)
def frame(t): return T.frame(t)

def cover_a(path):
    """Papa HUGE covered in every color, a rainbow behind, paint blobs flying, Kip laughing."""
    img = B.rays(W, H, (255, 235, 250), (200, 160, 255), 22, 540, 1000).convert("RGB"); d = ImageDraw.Draw(img)
    for i in range(7):
        r = 560 - i * 50; d.arc([540 - r, 1300 - r, 540 + r, 1300 + r], 180, 360, fill=LONG.RAIN[i], width=48)
    P = dict(x=540, feet=2000, s=1.15)
    S.sticker(img, "papa", 1.15, 540, 2000, 14, mirror=True, mouth=1.0, brows=1, arm=160, arm_l=-160, look=(10, -20)); d = ImageDraw.Draw(img)
    LONG.rainbow_papa(d, P, 1.0)
    for k in range(8): LONG.blob(d, 100 + 125 * k, 600 + 90 * (k % 2), 36, LONG.RC[k % 6], k)
    LONG.brush(d, 150, 900, -0.8, LONG.RED, 1.5); LONG.brush(d, 930, 900, 0.8, LONG.BLUE, 1.5)
    S.kip_sticker(img, 0.5, 930, 1950, 12, mirror=True, laugh=True, arm=165, arm_l=-165); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 180), "RAINBOW", 160, (255, 255, 255)); B.big_text(d, (W / 2, 360), "PAPA?!", 190, PURP)
    B.bubble(d, 820, 560, "SPLAT!", (232, 52, 52), 1.0)
    return TK.cover_save(img, path)

def cover_b(path):
    """Papa spinning with two brushes, paint spraying everywhere, Barsy shocked."""
    img = B.rays(W, H, (255, 245, 220), (255, 170, 200), 22, 540, 1000).convert("RGB"); d = ImageDraw.Draw(img)
    for k in range(18):
        a = 2 * math.pi * k / 18; r = 430 + 60 * (k % 3)
        LONG.blob(d, 540 + r * math.cos(a), 1250 + r * math.sin(a) * 0.9, 40, LONG.RC[k % 6], k)
    S.sticker(img, "papa", 0.9, 540, 1800, 14, mouth=1.0, brows=1, arm=170, arm_l=-170, tilt=-10); d = ImageDraw.Draw(img)
    LONG.brush(d, 180, 860, -1.2, LONG.RED, 1.6); LONG.brush(d, 900, 860, 1.2, LONG.BLUE, 1.6)
    S.sticker(img, "kid", 0.5, 200, 1960, 12, mirror=True, mouth=1.0, brows=1, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 180), "SUPER", 170, (255, 255, 255)); B.big_text(d, (W / 2, 360), "SPIN!", 200, (232, 52, 52))
    B.bubble(d, 830, 560, "SWISH!", PURP, 1.0)
    return TK.cover_save(img, path)

def thumbnail(path):
    return cover_a(os.path.join(os.path.dirname(path), "cover_shorts_rainbow_papa.jpg"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_rainbow_papa", (W, H), lufs=-15)
