"""Shorts 9:16 teaser of "Papa's Wobbly Talent Show (Meet Lulu the Flamingo)" (talent.py): TA-DAA! MEET LULU! — the curtain opens:
LULU THE FLAMINGO, TA-DAA! -> rewind: lights out, a one-legged shadow on the curtain ("Is it a lamp? A broom?") -> name card
+ twirl -> Papa tries to stand on one leg... BUMP. Cliffhanger "Can YOU stand on one leg?" -> watch the full cartoon.
HOOK (first 2 s): punch-in on the TA-DAA reveal + title slam."""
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

T = TK.Teaser(LONG, [(234.0, 236.6, 1080, 1080), (223.8, 229.6, ("wide", 900), ("wide", 900)), (236.6, 242.2, 1080, 1080), (266.0, 270.4, 900, 900)],
              "TA-DAA!", S.LULU_DK, bg=((255, 190, 220), (150, 75, 200)), title2="Meet Lulu the Flamingo!",
              question="Can YOU stand on one leg?", q_col=S.LULU_DK, hook_cx=1080, hook_cy=560, chords=("C", "F", "G", "C"))
TOTAL, MOUTH = T.TOTAL, T.MOUTH
def build_audio(path): T.build_audio(path)
def frame(t): return T.frame(t)

def cover_a(path):
    """Lulu HUGE on one leg in a spotlight with sparkles, tiny shocked Barsy + Papa at the bottom."""
    img = B.rays(W, H, (255, 190, 220), (150, 75, 200), 22, 540, 900).convert("RGB"); d = ImageDraw.Draw(img)
    rnd = random.Random(3)
    for k in range(16): B.star(d, rnd.uniform(60, 1020), rnd.uniform(480, 1500), rnd.uniform(18, 36), (255, 240, 120))
    S.lulu_sticker(img, 1.65, 600, 1640, 18, mirror=True, arm=165, arm_l=-165, oneleg=True, mouth=1.0); d = ImageDraw.Draw(img)
    S.sticker(img, "kid", 0.5, 180, 1940, 12, mirror=True, arm=165, arm_l=-165, mouth=1.0, brows=1)
    S.sticker(img, "papa", 0.5, 900, 1960, 12, arm=165, arm_l=-165, mouth=1.0, brows=1); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 180), "TA-DAA!", 210, (255, 255, 255)); B.big_text(d, (W / 2, 370), "MEET LULU!", 130, (255, 215, 60))
    return TK.cover_save(img, path)

def cover_b(path):
    """Dark stage: a one-legged shadow on the red curtain, a big '?', Barsy and Papa peeking in."""
    img = Image.new("RGB", (W, H), (40, 20, 60)); d = ImageDraw.Draw(img)
    d.rectangle([90, 420, 990, 1650], fill=(160, 30, 50))
    for j in range(18): d.line([(110 + j * 50, 420), (110 + j * 50, 1650)], fill=(120, 20, 40), width=12)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); o = ImageDraw.Draw(ov); o.polygon([(480, 380), (600, 380), (900, 1650), (180, 1650)], fill=(255, 245, 190, 90))
    img = Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")
    LONG.silhouette(img, 540, 1640, 0.3); d = ImageDraw.Draw(img)
    S.sticker(img, "kid", 0.62, 170, 1980, 12, mirror=True, arm=160, arm_l=-40, mouth=1.0, brows=1)
    S.sticker(img, "papa", 0.62, 900, 2000, 12, arm=160, arm_l=-40, mouth=1.0, brows=1); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 170), "WHO IS IT?", 160, (255, 215, 60)); B.bubble(d, 830, 560, "???", (232, 52, 52), 1.2)
    return TK.cover_save(img, path)

def thumbnail(path):
    return cover_a(os.path.join(os.path.dirname(path), "cover_shorts_meet_lulu.jpg"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_meet_lulu", (W, H), lufs=-15)
