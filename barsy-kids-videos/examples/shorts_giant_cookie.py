"""Shorts 9:16 teaser of "Papa's Cookie Mix-Up!" (cookies.py, Ollie the Owl is back): GIANT COOKIE?! - the oven goes POP and
a cookie as big as a wheel rolls out (hook) -> rewind: "A BIG scoop... ALL of it! Into the oven!" -> the oven shakes, RUMBLE...
-> POP! -> "GIANT COOKIE!" "It's as big as a wheel!" -> "Too much powder...".  Cliffhanger "How big is YOUR cookie?".
HOOK (first 2 s): punch-in on the giant cookie + title slam."""
import math, os, sys
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import teaser_kit as TK
import cookies as LONG
B = K.B; OUTL = B.OUTL
W, H = TK.W, TK.H
ORANGE = (240, 130, 30)
T3, BU = LONG.TL["try3"], LONG.BURST_U

T = TK.Teaser(LONG, [(T3 + BU - 0.2, T3 + BU + 2.2, 1300, 1300), (T3 + LONG.POUR_U, T3 + BU - 0.2, ("wide", 1150), ("wide", 1150)),
                     (T3 + BU + 2.2, T3 + 19.6, ("wide", 1100), ("wide", 1100))],
              "GIANT COOKIE?!", ORANGE, bg=((255, 235, 200), ORANGE), title2="Too much baking powder!",
              question="How big is YOUR cookie?", q_col=ORANGE, hook_cx=1300, hook_cy=620, chords=("C", "F", "G", "C"),
              hook_word="BOOM!", hook_col=ORANGE, react_txt="WHAT?!")
TOTAL, MOUTH = T.TOTAL, T.MOUTH
def build_audio(path): T.build_audio(path)
def frame(t): return T.frame(t)

def _warm(c0=(255, 240, 215), c1=(255, 180, 110)):
    img = B.rays(W, H, c0, c1, 22, 540, 1000).convert("RGB"); d = ImageDraw.Draw(img)
    d.rectangle([0, 1740, W, H], fill=(205, 150, 100)); d.line([(0, 1740), (W, 1740)], fill=OUTL, width=5)
    for k in range(4): d.line([(0, 1790 + 45 * k), (W, 1790 + 45 * k)], fill=(180, 130, 85), width=3)
    return img

def cover_a(path):
    """a HUGE cookie rolling at us, Papa running behind it shocked, Ollie flapping above, crumbs flying."""
    img = _warm(); d = ImageDraw.Draw(img)
    d.ellipse([20, 900, 860, 1740], fill=(255, 255, 255))
    LONG.giant(d, 440, 1320, 400, 0.4, 1.0)
    S.sticker(img, "papa", 0.55, 850, 1960, 12, mirror=True, mouth=1.0, brows=1, arm=175, arm_l=-175, look=(-30, -10)); d = ImageDraw.Draw(img)
    for k in range(10): x = 120 + 90 * k; d.ellipse([x, 1750 - 30 * (k % 3), x + 26, 1776 - 30 * (k % 3)], fill=LONG.CK2, outline=OUTL, width=2)
    S.ollie_sticker(img, 0.5, 880, 1000, 12, t=0.2, fly=1.0, shock=True, arm=165, arm_l=-165); d = ImageDraw.Draw(img)
    S.sticker(img, "kid", 0.36, 170, 1950, 10, mouth=1.0, brows=1, arm=170, arm_l=-170, look=(20, -30)); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 170), "GIANT", 190, (255, 255, 255)); B.big_text(d, (W / 2, 370), "COOKIE?!", 180, ORANGE)
    B.bubble(d, 250, 620, "ROLL!", (232, 52, 52), 1.0)
    return TK.cover_save(img, path)

def cover_b(path):
    """Papa pushing the giant cookie with all his might, Froggy sitting on top, Barsy cheering."""
    img = _warm((230, 245, 255), (150, 200, 255)); d = ImageDraw.Draw(img)
    d.ellipse([330, 820, 1130, 1620], fill=(255, 255, 255))
    LONG.giant(d, 730, 1220, 380, 0.0, 1.0, smile=True)
    S.frog_sticker(img, 730, 860, 0.7, 0, 12)
    S.sticker(img, "papa", 0.7, 260, 1900, 12, mirror=True, mouth=0.9, brows=1, arm=95, arm_l=-95, tilt=14, look=(30, 0)); d = ImageDraw.Draw(img)
    S.sticker(img, "kid", 0.38, 900, 1960, 10, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 170), "COOKIE", 180, (255, 255, 255)); B.big_text(d, (W / 2, 370), "TOO BIG?!", 170, ORANGE)
    B.bubble(d, 260, 620, "PUSH!", (45, 110, 230), 1.0)
    return TK.cover_save(img, path)

def thumbnail(path):
    return cover_a(os.path.join(os.path.dirname(path), "cover_shorts_giant_cookie.jpg"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_giant_cookie", (W, H), lufs=-15)
