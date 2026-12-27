"""Shorts 9:16 teaser of "Papa's Runaway Kite!" (kite.py): WHO'S THAT?! — a dark shadow ZOOMS around the park,
"Is it a bird? Is it a rocket?" ... it's MAPLE the super-fast fox (our new friend)! Then the big race Maple vs Froggy:
3-2-1... SUPER JUMP! ... cliffhanger "Who will win the race? Watch the full cartoon on our channel!".
HOOK (first 2 s): frame 0 = punch-in on the mystery silhouette behind the tree + title slam."""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import teaser_kit as TK
import kite as LONG
B = K.B; OUTL = B.OUTL
W, H = TK.W, TK.H

T = TK.Teaser(LONG, [(225.3, 230.6, 1290, 1290), (230.6, 239.0, 1180, 1100), (253.5, 263.6, ("wide", 900), ("wide", 900))],
              "WHO'S THAT?!", (150, 72, 205), bg=((255, 200, 80), (255, 140, 40)), title2="Can YOU guess?", title2_col=(255, 255, 255),
              question="Who will win the race?", q_col=(150, 72, 205), hook_cx=1560, hook_cy=640, chords=("F", "C", "G", "C"))
TOTAL, MOUTH = T.TOTAL, T.MOUTH
def build_audio(path): T.build_audio(path)
def frame(t): return T.frame(t)

# ---------------- covers (2 ideas, keep the strongest) ----------------
def _silhouette(s, col=(55, 40, 90)):
    L = S.maple_layer(s, 0.0, arm=160, arm_l=-40); a = np.array(L); a[:, :, 0], a[:, :, 1], a[:, :, 2] = col
    return Image.fromarray(a)

def cover_a(path):
    """giant mystery SHADOW with a big '?', Barsy + Papa peeking, shocked."""
    img = B.rays(W, H, (255, 200, 80), (255, 140, 40), 22, 540, 1000).convert("RGB"); d = ImageDraw.Draw(img)
    L = _silhouette(1.35); img.paste(L, (int(560 - L.width / 2), int(1640 - L.height)), L); d = ImageDraw.Draw(img)
    for k in range(4):
        yy = 900 + k * 130; d.line([(60, yy), (260 - 30 * (k % 2), yy)], fill=(255, 255, 255), width=16)
    B.big_text(d, (760, 840), "?", 300, (255, 255, 255))
    S.sticker(img, "kid", 0.75, 220, 1990, 12, arm=165, arm_l=-165, mouth=1.0, brows=1, mirror=True, look=(20, -20))
    S.sticker(img, "papa", 0.75, 860, 2010, 12, arm=150, arm_l=-150, mouth=1.0, brows=1, look=(-20, -20)); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 150), "WHO'S", 170, (255, 255, 255)); B.big_text(d, (W / 2, 320), "THAT?!", 170, (150, 72, 205))
    return TK.cover_save(img, path)

def cover_b(path):
    """Maple HUGE zooming in, speed lines, 'ZOOM ZOOM!' + Froggy jumping."""
    img = B.rays(W, H, (200, 150, 255), (140, 80, 220), 22, 540, 900).convert("RGB"); d = ImageDraw.Draw(img)
    for k in range(7):
        yy = 700 + k * 150; d.line([(30, yy), (300 - 50 * (k % 2), yy)], fill=(255, 255, 255), width=18)
    S.maple_sticker(img, 1.5, 600, 1800, 16, mouth=1.0, laugh=True, arm=165, arm_l=-120); d = ImageDraw.Draw(img)
    S.frog_sticker(img, 900, 1900, 0.9, 10)
    d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 160), "NEW FRIEND!", 140, (255, 255, 255)); B.bubble(d, W / 2, 360, "ZOOM ZOOM!", (150, 72, 205), 1.2)
    return TK.cover_save(img, path)

def thumbnail(path):          # A kept (a mystery shadow + "?" makes kids want to tap)
    return cover_a(os.path.join(os.path.dirname(path), "cover_shorts_whos_that.jpg"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_whos_that", (W, H), lufs=-15)
