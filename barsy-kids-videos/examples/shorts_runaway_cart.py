"""Shorts 9:16 teaser of "Supermarket Shopping Race!" (market.py): RUNAWAY CART! — CRASH into the orange pyramid, oranges
everywhere -> rewind: Papa waves bye to Pip and the cart rolls away with Froggy -> Papa JUMPS into the cart -> party balloons ->
"Oranges, anyone?" Cliffhanger "Will they make it to the picnic?" -> watch the full cartoon.
HOOK (first 2 s): punch-in on the CRASH + title slam."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import teaser_kit as TK
import market as LONG
B = K.B; OUTL = B.OUTL
W, H = TK.W, TK.H

T = TK.Teaser(LONG, [(403.4, 405.8, 1050, 1050), (341.6, 346.0, 1000, 1500), (363.2, 366.4, ("wide", 1000), ("wide", 1000)), (380.4, 383.8, 1450, 1450), (407.4, 410.6, 1100, 1100)],
              "RUNAWAY CART!", (232, 52, 52), bg=((255, 220, 70), (232, 52, 52)), title2="Hold on, Papa!",
              question="Will they make it to the picnic?", q_col=(232, 52, 52), hook_cx=1050, hook_cy=600, chords=("C", "F", "G", "C"))
TOTAL, MOUTH = T.TOTAL, T.MOUTH
def build_audio(path): T.build_audio(path)
def frame(t): return T.frame(t)

def cover_a(path):
    """Papa riding the runaway cart toward us, speed lines, oranges flying."""
    img = B.rays(W, H, (255, 220, 70), (232, 52, 52), 22, 540, 1000).convert("RGB"); d = ImageDraw.Draw(img)
    S.sticker(img, "papa", 0.95, 540, 1500, 16, arm=178, arm_l=-178, mouth=1.0, brows=1, look=(0, -10)); d = ImageDraw.Draw(img)
    LONG.cart(d, 540, 1900, [], 1.75)
    rnd = random.Random(5)
    for k in range(9): LONG.orange(d, rnd.choice([rnd.uniform(60, 200), rnd.uniform(880, 1020)]), rnd.uniform(600, 1700), 44)
    for k in range(5): d.line([(80 + 40 * k, 1820 - 30 * k), (230 + 40 * k, 1820 - 30 * k)], fill=(255, 255, 255), width=14)
    S.frog_sticker(img, 830, 1560, 0.9, 0.2); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 170), "RUNAWAY", 170, (255, 255, 255)); B.big_text(d, (W / 2, 350), "CART!", 190, (255, 215, 60))
    B.bubble(d, 250, 640, "WHEEE!", (232, 52, 52), 1.1)
    return TK.cover_save(img, path)

def cover_b(path):
    """Orange explosion: Papa popping out of a pile of oranges, one on his head."""
    img = B.rays(W, H, (255, 200, 80), (60, 160, 220), 22, 540, 1100).convert("RGB"); d = ImageDraw.Draw(img)
    rnd = random.Random(8)
    for k in range(34): LONG.orange(d, rnd.uniform(60, 1020), rnd.uniform(480, 1900), rnd.uniform(40, 64))
    S.sticker(img, "papa", 1.0, 540, 1900, 16, arm=178, arm_l=-178, mouth=1.0, brows=1); d = ImageDraw.Draw(img)
    LONG.orange(d, 540, 820, 70)
    B.big_text(d, (W / 2, 190), "ORANGE", 170, (255, 255, 255)); B.big_text(d, (W / 2, 370), "CRASH!", 180, (255, 140, 40))
    return TK.cover_save(img, path)

def thumbnail(path):
    return cover_a(os.path.join(os.path.dirname(path), "cover_shorts_runaway_cart.jpg"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_runaway_cart", (W, H), lufs=-15)
