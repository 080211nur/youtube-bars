"""Shorts 9:16 teaser of "Papa's Holiday Lights Mix-Up! (Meet Ollie the Owl)" (lights.py): WHO'S THAT?! - two glowing eyes
in the dark oak tree... an owl swoops down (hook) -> rewind: "What's that sound? HOO? HOO?" -> "Hoo-hoo-HOORAY! I'm Ollie!"
-> he sees in the dark and turns his head ALL the way round -> later he flies with the rope and saves the star.
Cliffhanger "Can YOU say Hoo-hoo-HOORAY?".  HOOK (first 2 s): punch-in on Ollie mid-swoop + title slam."""
import math, os, sys
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import teaser_kit as TK
import lights as LONG
B = K.B; OUTL = B.OUTL
W, H = TK.W, TK.H
BROWN = (150, 95, 55)
M, LD = LONG.TL["meet"], LONG.TL["land"]

T = TK.Teaser(LONG, [(M + 4.4, M + 6.8, 1600, 1600), (M + 0.0, M + 4.4, ("wide", 1250), ("wide", 1250)), (M + 6.8, M + 15.4, ("wide", 1080), ("wide", 1080)),
                     (LD + 0.0, LD + 10.6, ("wide", 1100), ("wide", 1100))],
              "WHO'S THAT?!", BROWN, bg=((255, 235, 210), BROWN), title2="Meet Ollie the Owl!",
              question="Can YOU say Hoo-hoo-HOORAY?", q_col=BROWN, hook_cx=1600, hook_cy=600, chords=("C", "F", "G", "C"),
              hook_word="HELLO!", hook_col=BROWN, react_txt="WHO?!")
TOTAL, MOUTH = T.TOTAL, T.MOUTH
def build_audio(path): T.build_audio(path)
def frame(t): return T.frame(t)

def _night(c0=(40, 50, 120), c1=(120, 90, 190)):
    img = B.gradient(W, H, c0, c1).convert("RGB")
    rays = B.rays(W, H, (255, 245, 200), (255, 205, 110), 22, 540, 900).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([-400, 200, 1480, 1700], fill=170); img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(150)))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 1720, W, H], fill=LONG.SNOW); d.line([(0, 1720), (W, 1720)], fill=OUTL, width=5)
    pts = LONG.wire_pts((-20, 560), (W + 20, 560), 120, 24); d.line(pts, fill=(30, 60, 40), width=6)
    for k, p in enumerate(pts[1:-1]): LONG.bulb(d, p[0], p[1], LONG.BULB[k % 6], True, 2.2)
    return img

def cover_a(path):
    """Ollie HUGE swooping in with wings up, glowing lights, Barsy + Papa amazed below."""
    img = _night(); d = ImageDraw.Draw(img)
    S.ollie_sticker(img, 1.05, 560, 1480, 16, t=0.2, fly=1.0, mouth=1.0, look=(0, 10), arm=165, arm_l=-165, tilt=-6); d = ImageDraw.Draw(img)
    S.sticker(img, "kid", 0.42, 180, 1930, 10, mouth=1.0, brows=1, arm=170, arm_l=-170, look=(20, -30))
    S.sticker(img, "papa", 0.45, 920, 1950, 10, mirror=True, mouth=1.0, brows=1, arm=170, arm_l=-60, look=(-20, -30)); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 170), "WHO'S", 180, (255, 255, 255)); B.big_text(d, (W / 2, 360), "THAT?!", 200, (255, 190, 80))
    B.bubble(d, 560, 1640, "HOO-HOO!", BROWN, 1.0)
    return TK.cover_save(img, path)

def cover_b(path):
    """Ollie's head turned ALL the way round (we see the back of his head), Barsy + Papa shocked."""
    img = _night((30, 70, 140), (90, 150, 220)); d = ImageDraw.Draw(img)
    S.ollie_sticker(img, 1.0, 560, 1620, 16, t=0.2, turn=0.5, arm=90, arm_l=-90); d = ImageDraw.Draw(img)
    for k in range(3): d.arc([300 - 40 * k, 560 - 40 * k, 820 + 40 * k, 1080 + 40 * k], 200, 340, fill=(255, 220, 80), width=14)
    d.polygon([(810, 760), (860, 820), (790, 830)], fill=(255, 220, 80))
    S.sticker(img, "kid", 0.42, 180, 1930, 10, mouth=1.0, brows=1, arm=170, arm_l=-170, look=(20, -30))
    S.sticker(img, "papa", 0.45, 920, 1950, 10, mirror=True, mouth=1.0, brows=1, arm=170, arm_l=-170, look=(-20, -30)); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 170), "ALL THE", 170, (255, 255, 255)); B.big_text(d, (W / 2, 360), "WAY ROUND?!", 150, (255, 190, 80))
    B.bubble(d, 830, 560, "WHOA!", (232, 52, 52), 1.0)
    return TK.cover_save(img, path)

def thumbnail(path):
    return cover_a(os.path.join(os.path.dirname(path), "cover_shorts_meet_ollie.jpg"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_meet_ollie", (W, H), lufs=-15)
