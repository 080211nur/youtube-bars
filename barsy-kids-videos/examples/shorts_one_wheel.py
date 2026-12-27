"""Shorts 9:16 teaser of "Papa's Wobbly Talent Show (Meet Lulu the Flamingo)" (talent.py): ONE WHEEL! — Papa ZOOMS off the
stage on a unicycle (hook) -> rewind: "A UNICYCLE! Look, one wheel!" -> too fast through the park: QUACK QUACK ducks ->
POPCORN RAIN -> quiz "Where will Papa land?" cut before the answer -> watch the full cartoon.
HOOK (first 2 s): punch-in on Papa zooming off the stage + title slam."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import teaser_kit as TK
import talent as LONG
B = K.B; OUTL = B.OUTL
W, H = TK.W, TK.H

T = TK.Teaser(LONG, [(335.6, 338.4, 1000, 1000), (328.0, 333.6, ("wide", 960), ("wide", 960)), (357.4, 362.0, 1120, 1120),
                     (367.6, 371.4, 1100, 1100), (404.6, 407.2, ("wide", 960), ("wide", 960))],
              "ONE WHEEL!", (232, 52, 52), bg=((120, 220, 255), (45, 110, 230)), title2="Papa on a unicycle!",
              question="Where will Papa land?", q_col=(232, 52, 52), hook_cx=1000, hook_cy=520, chords=("C", "F", "G", "C"))
TOTAL, MOUTH = T.TOTAL, T.MOUTH
def build_audio(path): T.build_audio(path)
def frame(t): return T.frame(t)

def cover_a(path):
    """Papa HUGE on the unicycle zooming through the park, ducks flapping away, popcorn flying."""
    img = B.rays(W, H, (120, 220, 255), (45, 110, 230), 22, 540, 1000).convert("RGB"); d = ImageDraw.Draw(img)
    LONG.unicycle(d, 560, 1860, 0.0, 1.0, 1.7)
    LONG.popcorn(d, 540, 1000, 0.5, 30, 5)
    S.sticker(img, "papa", 1.0, 560, 1470, 16, arm=178, arm_l=-178, mouth=1.0, brows=1); d = ImageDraw.Draw(img)
    for k in range(5): d.line([(70 + 30 * k, 1100 + 120 * k), (300 + 30 * k, 1100 + 120 * k)], fill=(255, 255, 255), width=16)
    for i, (x, y) in enumerate(((180, 700), (900, 820), (870, 1560))): LONG.duck(d, x, y, 1.3, i)
    B.big_text(d, (W / 2, 170), "ONE", 190, (255, 255, 255)); B.big_text(d, (W / 2, 360), "WHEEL!", 190, (255, 215, 60))
    B.bubble(d, 260, 560, "WHOA!", (232, 52, 52), 1.1)
    return TK.cover_save(img, path)

def cover_b(path):
    """Papa on the unicycle under a shower of popcorn, Lulu cheering on one leg."""
    img = B.rays(W, H, (255, 220, 90), (232, 52, 52), 22, 540, 1000).convert("RGB"); d = ImageDraw.Draw(img)
    LONG.unicycle(d, 480, 1860, 0.0, 1.0, 1.6)
    LONG.popcorn(d, 480, 900, 0.7, 60, 7)
    S.sticker(img, "papa", 0.95, 480, 1490, 16, arm=170, arm_l=-170, mouth=1.0, brows=1); d = ImageDraw.Draw(img)
    S.lulu_sticker(img, 0.75, 900, 1900, 12, mirror=True, arm=160, arm_l=-160, oneleg=True, mouth=1.0); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 190), "POPCORN", 170, (255, 255, 255)); B.big_text(d, (W / 2, 370), "RAIN!", 180, (255, 255, 120))
    return TK.cover_save(img, path)

def thumbnail(path):
    return cover_a(os.path.join(os.path.dirname(path), "cover_shorts_one_wheel.jpg"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_one_wheel", (W, H), lufs=-15)
