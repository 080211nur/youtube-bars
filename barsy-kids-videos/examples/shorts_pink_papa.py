"""Shorts 9:16 teaser of "Papa's Fun Fair Mix-Up!" (fair.py, Gus the Giraffe is back): PINK PAPA?! — the cotton-candy machine
explodes and Papa is a giant pink cloud (hook) -> rewind: "I need a SNACK first! Turn it to MAX!" -> FLUFF! "Papa is a PINK
cloud!" -> Gus stretches over and licks: SLURP! "Yum! Sweet and fluffy!" Cliffhanger "Will Papa win the big star?".
HOOK (first 2 s): punch-in on Pink Papa + title slam."""
import math, os, sys, random
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import teaser_kit as TK
import fair as LONG
B = K.B; OUTL = B.OUTL
W, H = TK.W, TK.H
PINK = (255, 80, 170)

T = TK.Teaser(LONG, [(178.8, 181.2, 1050, 1000), (172.0, 178.8, ("wide", 1050), ("wide", 1050)), (181.2, 189.6, ("wide", 1050), ("wide", 1050))],
              "PINK PAPA?!", PINK, bg=((255, 215, 235), PINK), title2="Too much cotton candy!",
              question="Will Papa win the big star?", q_col=PINK, hook_cx=1050, hook_cy=520, chords=("C", "F", "G", "C"),
              hook_word="SO PINK!", hook_col=PINK, react_txt="WHAT?!")
TOTAL, MOUTH = T.TOTAL, T.MOUTH
def build_audio(path): T.build_audio(path)
def frame(t): return T.frame(t)

def cover_a(path):
    """Papa HUGE wrapped in pink cotton candy, Gus licking, pink puffs flying."""
    img = B.rays(W, H, (255, 225, 240), (255, 130, 195), 22, 540, 1000).convert("RGB"); d = ImageDraw.Draw(img)
    P = dict(x=540, feet=2000, s=1.15)
    LONG.pink_back(d, P, 0.3)
    S.sticker(img, "papa", 1.15, 540, 2000, 14, mirror=True, mouth=1.0, brows=1, arm=160, arm_l=-160, look=(10, -20)); d = ImageDraw.Draw(img)
    LONG.pink_papa(d, P, 0.3)
    for k in range(6): LONG.pink_fluff(d, 120 + 170 * k, 560 + 70 * (k % 2), 50, 0.3, 40 + k)
    S.gus_sticker(img, 0.55, 960, 1930, 12, mirror=True, stretch=0.6, laugh=True, tongue=0.6, lean=0.3); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 180), "PINK", 180, (255, 255, 255)); B.big_text(d, (W / 2, 360), "PAPA?!", 190, PINK)
    B.bubble(d, 820, 700, "YUM!", (150, 75, 200), 1.1)
    return TK.cover_save(img, path)

def cover_b(path):
    """the cotton-candy machine EXPLODES in a pink cloud, Papa flying back shocked, Barsy laughing."""
    img = B.rays(W, H, (255, 240, 200), (255, 130, 195), 22, 540, 1000).convert("RGB"); d = ImageDraw.Draw(img)
    LONG.pink_fluff(d, 560, 1100, 420, 0.3, 9)
    LONG.candy_cart(d, 560, 1800, 1.0, 0.3, 1.0)
    S.sticker(img, "papa", 0.7, 830, 1500, 12, mouth=1.0, brows=1, arm=170, arm_l=-170, tilt=-12)
    S.sticker(img, "kid", 0.5, 200, 1950, 12, mirror=True, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 180), "TOO", 180, (255, 255, 255)); B.big_text(d, (W / 2, 360), "MUCH?!", 190, PINK)
    B.bubble(d, 300, 560, "FLUFF!", (232, 52, 52), 1.1)
    return TK.cover_save(img, path)

def thumbnail(path):
    return cover_a(os.path.join(os.path.dirname(path), "cover_shorts_pink_papa.jpg"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_pink_papa", (W, H), lufs=-15)
