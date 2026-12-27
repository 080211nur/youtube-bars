"""Shorts 9:16 teaser of "Papa's Bouncy Castle! (Meet Ellie the Elephant)" (bounce.py): BALLOON PAPA?! — Papa puffed up
like a balloon floats away (hook) -> rewind: "I'll blow it up myself!" BIG BLOW ... the air goes into PAPA -> he floats,
Froggy pokes him: PFFFT, he zooms around the yard, FLOP -> later: Ellie blows MORE air, the castle gets GIANT, BOING,
UP, UP, AWAY! Cliffhanger "Where will the castle fly?". HOOK (first 2 s): punch-in on balloon Papa + title slam."""
import math, os, sys, random
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import teaser_kit as TK
import bounce as LONG
B = K.B; OUTL = B.OUTL
W, H = TK.W, TK.H
PINK = (232, 90, 140)

T = TK.Teaser(LONG, [(113.0, 115.4, 1100, 1100), (106.0, 112.8, 950, 1050), (115.4, 124.6, ("wide", 1000), ("wide", 1000)),
                     (326.0, 334.8, ("wide", 1100), ("wide", 1100))],
              "BALLOON PAPA?!", PINK, bg=((255, 220, 120), PINK), title2="Puff, puff, POP!",
              question="Where will the castle fly?", q_col=(232, 52, 52), hook_cx=1100, hook_cy=520, chords=("C", "F", "G", "C"), hook_word="WHOA!", hook_col=PINK, react_txt="PAPA?!")
TOTAL, MOUTH = T.TOTAL, T.MOUTH
def build_audio(path): T.build_audio(path)
def frame(t): return T.frame(t)

def _puffy(img, s, x, cy):
    from PIL import ImageFilter
    import numpy as np
    L = B.char_layer("papa", s, puff=True, arm=150, arm_l=-150, brows=1, look=(0, -10))
    L = L.resize((int(L.width * 1.75), int(L.height * 1.12)), Image.LANCZOS)
    m = Image.fromarray(np.array(L)[:, :, 3]).filter(ImageFilter.MaxFilter(29)); W2 = Image.new("RGBA", L.size, (255, 255, 255, 0)); W2.putalpha(m)
    pos = (int(x - L.width / 2), int(cy - L.height / 2)); img.paste(W2, pos, W2); img.paste(L, pos, L)

def cover_a(path):
    """HUGE balloon Papa floating, string down to Ellie laughing."""
    img = B.rays(W, H, (255, 220, 120), PINK, 22, 540, 1000).convert("RGB"); d = ImageDraw.Draw(img)
    d.rectangle([0, 1760, W, H], fill=(115, 195, 95)); d.line([(0, 1760), (W, 1760)], fill=OUTL, width=8)
    _puffy(img, 1.0, 560, 1050); d = ImageDraw.Draw(img)
    S.ellie_sticker(img, 0.62, 230, 1860, 14, trunk=1.0, flap=1.0, laugh=True, arm=150, arm_l=-150); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 180), "BALLOON", 160, (255, 255, 255)); B.big_text(d, (W / 2, 350), "PAPA?!", 190, (232, 52, 52))
    B.bubble(d, 840, 560, "HELP!", (232, 52, 52), 1.1)
    return TK.cover_save(img, path)

def cover_b(path):
    """the GIANT bouncy castle flying away with Papa on top, clouds."""
    img = B.rays(W, H, (170, 225, 255), (90, 160, 240), 22, 540, 900).convert("RGB"); d = ImageDraw.Draw(img)
    for (x, y, s) in [(200, 1500, 1.3), (900, 1300, 1.0)]: K.cloud(d, x, y, s)
    LONG.thumb_castle(img, 0.8, 560, 1400, 0, -6)
    S.sticker(img, "papa", 0.55, 560, 960, 12, mouth=1.0, brows=1, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 180), "UP, UP,", 170, (255, 255, 255)); B.big_text(d, (W / 2, 360), "AWAY!", 190, (255, 215, 60))
    return TK.cover_save(img, path)

def thumbnail(path):
    return cover_a(os.path.join(os.path.dirname(path), "cover_shorts_balloon_papa.jpg"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_balloon_papa", (W, H), lufs=-15)
