"""Shorts 9:16 teaser of "Too Hot! Papa's Splash Day" (hot.py): SPLOOSH! — Papa looks into the hose and gets a face full of
water, then the hose goes wild like a snake and wraps Papa up like a present ... cliffhanger "Will Papa EVER fill the pool?"
-> "Watch the full cartoon on our channel!". HOOK (first 2 s): punch-in on the SPLOOSH + title slam."""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import teaser_kit as TK
import hot as LONG
B = K.B; OUTL = B.OUTL
W, H = TK.W, TK.H

T = TK.Teaser(LONG, [(70.0, 75.6, 560, 560), (87.4, 95.0, ("wide", 900), ("wide", 900)), (97.4, 102.0, 900, 960)],
              "SPLOOSH!", (45, 110, 230), bg=((150, 215, 255), (80, 160, 240)), title2="Papa vs the hose!",
              question="Will Papa EVER fill the pool?", q_col=(232, 52, 52), hook_cx=560, hook_cy=420, chords=("C", "F", "G", "C"))
TOTAL, MOUTH = T.TOTAL, T.MOUTH
def build_audio(path): T.build_audio(path)
def frame(t): return T.frame(t)

def cover_a(path):
    """Papa soaked in the face by the wild hose, Barsy laughing; orange burst."""
    img = B.rays(W, H, (255, 215, 90), (255, 140, 40), 22, 540, 900).convert("RGB"); d = ImageDraw.Draw(img)
    LONG.sun_hot(d, 880, 560, 0.3, 1.0)
    S.sticker(img, "papa", 1.05, 560, 1640, 16, arm=175, arm_l=-175, mouth=1.0, brows=1, look=(0, -20)); d = ImageDraw.Draw(img)
    pts = [(1100, 1900), (980, 1700), (1040, 1450), (900, 1300), (960, 1120)]
    LONG.hose_path(d, pts, 32); ex, ey = LONG.nozzle(d, 960, 1120, math.pi + 0.5, 1.7)
    LONG.spray(d, ex, ey, math.pi + 0.35, 0.37, 420, 0.3, 34, 5, 0.25)
    LONG.wet(d, 560, 950, 0.6, 12, 240)
    S.sticker(img, "kid", 0.62, 190, 1960, 12, mirror=True, laugh=True, arm=165, arm_l=-165); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 170), "SPLOOSH!", 190, (45, 110, 230)); B.big_text(d, (W / 2, 350), "Papa vs the hose!", 90, (255, 255, 255))
    return TK.cover_save(img, path)

def cover_b(path):
    """Papa wrapped up in the hose with a red bow: 'PAPA PRESENT?!'"""
    img = B.rays(W, H, (150, 230, 120), (70, 175, 80), 22, 540, 1000).convert("RGB"); d = ImageDraw.Draw(img)
    S.sticker(img, "papa", 1.05, 540, 1700, 16, arm=-20, arm_l=20, mouth=1.0, brows=1, look=(0, 10)); d = ImageDraw.Draw(img)
    for i in range(7):
        y = 1180 + i * 62; w_ = 230
        d.arc([540 - w_, y - 50, 540 + w_, y + 50], 0, 180, fill=OUTL, width=42); d.arc([540 - w_, y - 50, 540 + w_, y + 50], 0, 180, fill=(70, 175, 70), width=28)
    LONG.bow(d, 540, 1120); LONG.wet(d, 540, 900, 0.4, 10, 220)
    B.big_text(d, (W / 2, 170), "PAPA", 180, (255, 255, 255)); B.big_text(d, (W / 2, 340), "PRESENT?!", 160, (232, 52, 52))
    B.bubble(d, 830, 620, "HELP!", (232, 52, 52), 1.0)
    return TK.cover_save(img, path)

def thumbnail(path):
    return cover_a(os.path.join(os.path.dirname(path), "cover_shorts_sploosh.jpg"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_sploosh", (W, H), lufs=-15)
