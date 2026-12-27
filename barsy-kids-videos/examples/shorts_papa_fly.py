"""Shorts 9:16 teaser of "Papa's Runaway Kite!" (kite.py): PAPA CAN FLY?! — a big gust lifts Papa into the sky
under the kite, Barsy, Maple and Froggy chase him over the town, then the quiz "Where will Papa land?" ... cliffhanger:
"Watch the full cartoon on our channel!". HOOK (first 2 s): frame 0 = punch-in on Papa already in the air + title slam."""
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

T = TK.Teaser(LONG, [(327.0, 332.0, 1150, 1150), (342.2, 352.2, 820, 900), (389.2, 396.6, None, None)],
              "PAPA CAN FLY?!", (232, 52, 52), bg=((150, 215, 255), (80, 160, 240)),
              question="Where will Papa land?", q_col=(45, 110, 230), hook_cx=1200, hook_cy=330, chords=("C", "G", "F", "C"))
TOTAL, MOUTH = T.TOTAL, T.MOUTH
def build_audio(path): T.build_audio(path)
def frame(t): return T.frame(t)

# ---------------- covers (2 ideas, keep the strongest) ----------------
def _papa_kite(img, s, x, feet, kite_s=1.3):
    d = ImageDraw.Draw(img); hx, hy = LONG._papa_hand(s, x, feet); kx, ky = hx + 170 * s / 0.95, feet - 900 * s - 200
    LONG.kite(d, kx, ky, kite_s, 18, 0.3)
    for k in range(5): d.line([(x - 150 * s + k * 75 * s, feet + 20), (x - 150 * s + k * 75 * s, feet + 130 + 40 * (k % 2))], fill=(255, 255, 255), width=12)
    S.sticker(img, "papa", s, x, feet, 16, tilt=-6, arm=175, arm_l=-175, mouth=1.0, brows=1, look=(0, 26)); d = ImageDraw.Draw(img)
    hx2, hy2 = x + 160 * s, feet - 900 * s + 420 * s
    d.line([(hx2, hy2), (kx - 10, ky + 160 * kite_s)], fill=OUTL, width=9); d.line([(hx2, hy2), (kx - 10, ky + 160 * kite_s)], fill=(255, 255, 255), width=4)
    return d

def cover_a(path):
    """Papa high in the sky under the kite, tiny town far below, Maple close at the bottom."""
    img = B.rays(W, H, (150, 215, 255), (80, 160, 240), 22, 540, 800).convert("RGB"); d = ImageDraw.Draw(img)
    for (cx, cy) in [(170, 640), (900, 1150)]: d.ellipse([cx - 160, cy - 55, cx + 160, cy + 55], fill=(255, 255, 255))
    d.ellipse([-400, 1500, 1480, 2300], fill=(110, 200, 90), outline=OUTL, width=8)
    for k, x0 in enumerate([160, 420, 900]): LONG.house(d, x0, 1560 + 12 * (k % 2), [(255, 150, 150), (255, 215, 90), (150, 200, 255)][k], (200, 80, 80), 0.35)
    _papa_kite(img, 1.0, 560, 1420)
    S.maple_sticker(img, 0.95, 830, 2010, 14, mouth=1.0, brows=1, arm=160, arm_l=-160, look=(-14, -24))
    S.sticker(img, "kid", 0.7, 230, 1990, 12, arm=165, arm_l=-165, mouth=1.0, brows=1, mirror=True, look=(10, -20)); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 150), "PAPA", 170, (255, 255, 255)); B.big_text(d, (W / 2, 320), "CAN FLY?!", 160, (255, 215, 60))
    B.bubble(d, 300, 640, "WHOOOSH!", (45, 110, 230), 0.95)
    return TK.cover_save(img, path)

def cover_b(path):
    """Where will Papa land? A/B/C cards under flying Papa (quiz cover)."""
    img = B.rays(W, H, (255, 215, 70), (255, 160, 40), 22, 540, 700).convert("RGB")
    _papa_kite(img, 0.95, 540, 1100); d = ImageDraw.Draw(img)
    for j, (lab, txt, col) in enumerate([("A", "pond", (80, 150, 230)), ("B", "tree", (60, 160, 70)), ("C", "blanket", (232, 52, 52))]):
        x = 190 + j * 350; d.rounded_rectangle([x - 150, 1300, x + 150, 1560], radius=26, fill=(255, 255, 255), outline=OUTL, width=8)
        d.ellipse([x - 160, 1270, x - 90, 1340], fill=(232, 52, 52), outline=OUTL, width=5); B.big_text(d, (x - 125, 1305), lab, 48, (255, 255, 255))
        d.ellipse([x - 90, 1360, x + 90, 1460], fill=col, outline=OUTL, width=6); B.big_text(d, (x, 1510), txt, 52, OUTL if False else (60, 60, 80))
    S.maple_sticker(img, 0.8, 880, 1960, 14, mouth=1.0, brows=1, arm=160, arm_l=-160, look=(-14, -24)); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 150), "WHERE WILL", 130, (255, 255, 255)); B.big_text(d, (W / 2, 300), "PAPA LAND?", 140, (232, 52, 52))
    return TK.cover_save(img, path)

def thumbnail(path):          # A kept (clearest at 180x320: Papa flying + big title)
    return cover_a(os.path.join(os.path.dirname(path), "cover_shorts_papa_can_fly.jpg"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_papa_can_fly", (W, H), lufs=-15)
