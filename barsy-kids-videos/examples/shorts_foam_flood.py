"""Shorts 9:16 teaser of "Papa's Laundry Day Mix-Up!" (laundry.py, Gus the Giraffe is back): FOAM FLOOD?! — the washer blasts a
wave of foam across the room (hook) -> rewind: "Now the SOAP! More soap, more clean!" -> "Papa, that's TOO much!" -> FOAM
everywhere, Gus "I'm up here!" -> Papa the BUBBLE SNOWMAN. Cliffhanger "Will Papa finish the laundry?".
HOOK (first 2 s): punch-in on the foam wave + title slam."""
import math, os, sys, random
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import teaser_kit as TK
import laundry as LONG
B = K.B; OUTL = B.OUTL
W, H = TK.W, TK.H
BLU = (60, 140, 255)

T = TK.Teaser(LONG, [(126.8, 129.2, 1000, 1000), (120.2, 126.8, ("wide", 1000), ("wide", 1000)), (129.2, 136.2, ("wide", 1100), ("wide", 1100)),
                     (137.4, 140.2, 900, 900)],
              "FOAM FLOOD?!", BLU, bg=((215, 240, 255), BLU), title2="Too much soap!",
              question="Will Papa finish the laundry?", q_col=BLU, hook_cx=1000, hook_cy=520, chords=("C", "F", "G", "C"),
              hook_word="SPLOOSH!", hook_col=BLU, react_txt="OH NO!")
TOTAL, MOUTH = T.TOTAL, T.MOUTH
def build_audio(path): T.build_audio(path)
def frame(t): return T.frame(t)

def cover_a(path):
    """the washer blasting foam, Papa a foam snowman, Barsy floating in a giant bubble, Gus laughing."""
    img = B.rays(W, H, (215, 240, 255), (120, 190, 245), 22, 540, 1000).convert("RGB"); d = ImageDraw.Draw(img)
    LONG.washer(d, 280, 1700, 1.0, 0.6, 4, 1.0, -6, 0, 1.0, 0.0, 1.0, spin_on=True, t=0.3)
    for k in range(10): LONG.bubble_(d, 300 + 90 * math.cos(k * 0.9) * (1 + k * 0.1), 1320 - 50 * k + 40 * math.sin(k), 46 + 8 * (k % 4))
    P = dict(x=640, feet=1900, s=0.9)
    S.sticker(img, "papa", 0.9, 640, 1900, 14, mirror=True, mouth=1.0, brows=1, arm=160, arm_l=-160, look=(10, -20)); d = ImageDraw.Draw(img)
    LONG.foam_snowman(d, P, 0.3)
    LONG.foam(d, 1720, 0.3)
    d = LONG.kid_bubble(img, d, 800, 780, 170, 0.3, dict(laugh=True, arm=170, arm_l=-170))
    B.big_text(d, (W / 2, 180), "FOAM", 180, (255, 255, 255)); B.big_text(d, (W / 2, 360), "FLOOD?!", 190, BLU)
    B.bubble(d, 300, 560, "SPLOOSH!", (150, 75, 200), 1.0)
    return TK.cover_save(img, path)

def cover_b(path):
    """Papa pouring a HUGE box of soap, bubbles everywhere, Gus peeking over the foam."""
    img = B.rays(W, H, (255, 240, 200), (120, 190, 245), 22, 540, 1000).convert("RGB"); d = ImageDraw.Draw(img)
    S.gus_sticker(img, 0.8, 880, 2100, 14, mirror=True, stretch=0.9, laugh=True, arm=160, arm_l=-30); d = ImageDraw.Draw(img)
    S.sticker(img, "papa", 0.95, 440, 1960, 14, mirror=True, mouth=1.0, arm=170, arm_l=-170, look=(10, -30)); d = ImageDraw.Draw(img)
    LONG.soap_box(d, 560, 820, 2.2, 0.6, True)
    for k in range(16): LONG.bubble_(d, 120 + 60 * k % 900, 640 + 70 * ((k * 7) % 11), 40 + 10 * (k % 3))
    LONG.foam(d, 1640, 0.3)
    B.big_text(d, (W / 2, 180), "TOO MUCH", 170, (255, 255, 255)); B.big_text(d, (W / 2, 360), "SOAP?!", 190, BLU)
    return TK.cover_save(img, path)

def thumbnail(path):
    return cover_a(os.path.join(os.path.dirname(path), "cover_shorts_foam_flood.jpg"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_foam_flood", (W, H), lufs=-15)
