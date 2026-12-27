"""Shorts 9:16 teaser of "Papa's Ice Cream Truck Mix-Up!" (icecream.py, Kip the Kangaroo is back): ICE CREAM PAPA?! - the
swirl machine goes crazy and Papa is buried in an ice cream mountain with a cherry on top (hook) -> rewind: "The swirl
machine! Faster! More, more, MORE!" -> SPLOOSH! "ICE CREAM PAPA!" "With a cherry on top!" Cliffhanger "How many scoops can YOU count?".
HOOK (first 2 s): punch-in on Ice Cream Papa + title slam."""
import math, os, sys, random
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import teaser_kit as TK
import icecream as LONG
B = K.B; OUTL = B.OUTL
W, H = TK.W, TK.H
PINK = (255, 80, 170)
T3 = LONG.TL["try3"]; MU = LONG.MTN_U

T = TK.Teaser(LONG, [(T3 + MU + 1.0, T3 + MU + 3.4, 840, 840), (T3 + 0.0, T3 + MU + 1.0, ("wide", 1000), ("wide", 1000)),
                     (T3 + MU + 3.4, T3 + MU + 11.6, ("wide", 1000), ("wide", 1000))],
              "ICE CREAM PAPA?!", PINK, bg=((255, 225, 240), PINK), title2="Too much ice cream!",
              question="How many scoops can YOU count?", q_col=PINK, hook_cx=840, hook_cy=560, chords=("C", "F", "G", "C"),
              hook_word="YUMMY!", hook_col=PINK, react_txt="WHAT?!")
TOTAL, MOUTH = T.TOTAL, T.MOUTH
def build_audio(path): T.build_audio(path)
def frame(t): return T.frame(t)

def cover_a(path):
    """Papa HUGE buried in an ice cream mountain with a cherry on top, scoops flying, Kip laughing."""
    img = B.rays(W, H, (255, 240, 248), (255, 150, 200), 22, 540, 1000).convert("RGB"); d = ImageDraw.Draw(img)
    P = dict(x=540, feet=1900, s=1.15)
    S.sticker(img, "papa", 1.15, 540, 1900, 14, mirror=True, mouth=1.0, brows=1, arm=160, arm_l=-160, look=(10, -20)); d = ImageDraw.Draw(img)
    for row, (yy, n, r) in enumerate(((1880, 6, 150), (1720, 5, 130))):
        for k in range(n): LONG.scoop(d, 540 - (n - 1) * r * 0.88 / 2 + k * r * 0.88, yy, r, LONG.FLAV[(k + row * 2) % 6], drips=(row == 1))
    tx, ty = LONG.papa_top(P); LONG.scoop(d, tx, ty + 60, 100, LONG.STRAW, True)
    d.ellipse([tx - 44, ty - 56, tx + 44, ty + 32], fill=LONG.RED, outline=OUTL, width=5); d.line([(tx, ty - 46), (tx + 28, ty - 130)], fill=(60, 140, 60), width=8)
    LONG.sprinkles(d, 80, 900, 1000, 1700, 60, 3)
    for k in range(7): LONG.scoop(d, 110 + 145 * k, 620 + 80 * (k % 2), 44, LONG.FLAV[k % 6], False)
    S.kip_sticker(img, 0.5, 950, 1960, 12, mirror=True, laugh=True, arm=165, arm_l=-165); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 180), "ICE CREAM", 150, (255, 255, 255)); B.big_text(d, (W / 2, 360), "PAPA?!", 190, PINK)
    B.bubble(d, 260, 560, "SPLOOSH!", (40, 120, 230), 0.95)
    return TK.cover_save(img, path)

def cover_b(path):
    """the swirl machine erupting a giant swirl tower, Papa shocked, Barsy laughing."""
    img = B.rays(W, H, (220, 245, 255), (150, 210, 255), 22, 540, 1000).convert("RGB"); d = ImageDraw.Draw(img)
    for k in range(16):
        y = 1500 - 60 * k; w = 120 + 20 * math.sin(k * 0.8)
        d.ellipse([700 - w, y - 40, 700 + w, y + 30], fill=LONG.FLAV[k % 3 * 2 % 6], outline=OUTL, width=5)
    d.rounded_rectangle([560, 1500, 840, 1850], 30, fill=(250, 250, 250), outline=OUTL, width=8)
    S.sticker(img, "papa", 0.75, 300, 1960, 12, mirror=False, mouth=1.0, brows=1, arm=170, arm_l=-170, look=(30, -30))
    S.sticker(img, "kid", 0.45, 950, 1980, 10, mirror=True, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 180), "MORE,", 170, (255, 255, 255)); B.big_text(d, (W / 2, 360), "MORE!", 200, PINK)
    B.bubble(d, 260, 600, "STOP!", (232, 52, 52), 1.0)
    return TK.cover_save(img, path)

def thumbnail(path):
    return cover_a(os.path.join(os.path.dirname(path), "cover_shorts_ice_cream_papa.jpg"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_ice_cream_papa", (W, H), lufs=-15)
