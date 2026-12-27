"""Shorts 9:16 teaser of "Papa's Apple Picking Mix-Up! (Meet Gus the Giraffe)" (apples.py): WHO'S THAT?! — a giraffe head
pops out of the top of the apple tree (hook) -> rewind: "The tree is moving! Who's that?!" -> "Hi! I'm Gus the Giraffe!",
name card, his neck stretches UP, UP, UP -> APPLE RAIN, BONK BONK on Papa. Cliffhanger "Can YOU stretch UP like Gus?".
HOOK (first 2 s): punch-in on Gus peeking out of the tree + title slam."""
import math, os, sys, random
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import teaser_kit as TK
import apples as LONG
B = K.B; OUTL = B.OUTL
W, H = TK.W, TK.H
GUC = (215, 135, 15)

T = TK.Teaser(LONG, [(36.0, 38.4, 1420, 1400), (33.4, 36.0, ("wide", 1100), ("wide", 1100)), (38.4, 47.4, ("wide", 1150), ("wide", 1150)),
                     (182.0, 187.2, ("wide", 960), ("wide", 960))],
              "WHO'S THAT?!", GUC, bg=((255, 235, 150), GUC), title2="Meet Gus the Giraffe!",
              question="Can YOU stretch UP like Gus?", q_col=GUC, hook_cx=1420, hook_cy=330, chords=("C", "F", "G", "C"),
              hook_word="SURPRISE!", hook_col=GUC, react_txt="WHOA!")
TOTAL, MOUTH = T.TOTAL, T.MOUTH
def build_audio(path): T.build_audio(path)
def frame(t): return T.frame(t)

def _sky(c0=(110, 195, 255), c1=(215, 240, 255)):
    from PIL import ImageFilter
    img = B.gradient(W, H, c0, c1).convert("RGB")
    rays = B.rays(W, H, (255, 250, 215), (255, 225, 120), 22, 540, 1000).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([-500, 100, 1580, 1900], fill=150); img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(150)))
    return img

def cover_a(path):
    """Gus HUGE with his neck stretched UP, tongue out, apples flying, Papa + Barsy tiny and amazed."""
    img = _sky(); d = ImageDraw.Draw(img)
    for (x, y, s) in [(160, 620, 0.9), (950, 700, 0.8)]: K.cloud(d, x, y, s)
    d.rectangle([0, 1640, W, H], fill=(110, 200, 90)); d.line([(0, 1640), (W, 1640)], fill=OUTL, width=6)
    K.flowers(d, W, 1700, H - 10, seed=4, n=12)
    S.gus_sticker(img, 1.05, 720, 2010, 16, mirror=True, stretch=0.7, laugh=True, arm=160, arm_l=-160, tongue=0.5); d = ImageDraw.Draw(img)
    for k, (x, y, c) in enumerate(((180, 820, "r"), (980, 880, "g"), (130, 1150, "y"), (960, 1250, "r"), (320, 600, "g"))): LONG.apple(d, x, y, 58, c, k * 0.6)
    S.sticker(img, "kid", 0.42, 200, 1880, 10, mouth=1.0, brows=1, arm=170, arm_l=-170, look=(10, -30))
    S.frog_sticker(img, 930, 1880, 0.45, 8); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 180), "WHO'S", 170, (255, 255, 255)); B.big_text(d, (W / 2, 360), "THAT?!", 190, GUC)
    B.bubble(d, 300, 520, "UP, UP, UP!", (232, 52, 52), 0.9)
    return TK.cover_save(img, path)

def cover_b(path):
    """only Gus's head peeking out of the top of the apple tree, big question marks, Papa + Barsy looking up."""
    img = _sky(); d = ImageDraw.Draw(img)
    L = S.gus_layer(1.3, 0.0, look=(0, 6), brows=1).transpose(Image.FLIP_LEFT_RIGHT)
    d.rectangle([500, 1250, 600, 1700], fill=(150, 100, 60), outline=OUTL, width=6)
    for (x, y, r) in ((300, 1080, 240), (800, 1080, 240), (550, 960, 300), (420, 1250, 200), (700, 1250, 200)):
        d.ellipse([x - r - 6, y - r - 6, x + r + 6, y + r + 6], fill=OUTL); 
    for (x, y, r) in ((300, 1080, 240), (800, 1080, 240), (550, 960, 300), (420, 1250, 200), (700, 1250, 200)):
        d.ellipse([x - r, y - r, x + r, y + r], fill=(80, 180, 70))
    rnd = random.Random(5)
    for k in range(18): LONG.apple(d, rnd.uniform(140, 940), rnd.uniform(780, 1380), 40, "rgy"[k % 3], 0)
    crop = L.crop((0, 0, L.width, int(L.height * 0.3))); img.paste(crop, (int(560 - L.width / 2), 760 - crop.height), crop); d = ImageDraw.Draw(img)
    d.rectangle([0, 1640, W, H], fill=(110, 200, 90)); d.line([(0, 1640), (W, 1640)], fill=OUTL, width=6)
    S.sticker(img, "papa", 0.55, 860, 1960, 12, mouth=1.0, brows=1, arm=175, arm_l=-60, look=(-10, -30))
    S.sticker(img, "kid", 0.46, 220, 1960, 12, mouth=1.0, brows=1, arm=160, arm_l=-160, look=(10, -30)); d = ImageDraw.Draw(img)
    for (x, y, s) in ((150, 640, 150), (950, 620, 130)): B.big_text(d, (x, y), "?", s, (232, 52, 52))
    B.big_text(d, (W / 2, 180), "WHO'S", 170, (255, 255, 255)); B.big_text(d, (W / 2, 360), "THAT?!", 190, GUC)
    return TK.cover_save(img, path)

def thumbnail(path):
    return cover_a(os.path.join(os.path.dirname(path), "cover_shorts_meet_gus.jpg"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_meet_gus", (W, H), lufs=-15)
