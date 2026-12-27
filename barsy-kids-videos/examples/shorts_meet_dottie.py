"""Shorts 9:16 teaser of "Papa's Garden Mix-Up! (Meet Dottie the Ladybug)" (garden.py): WHO'S THAT?! - a red ladybug zooms
out of the flowers (hook) -> rewind: "Bzzz! Who's that?!" -> "Dot, dot, ZOOM! I'm Dottie!", she lands on Papa's head -> later
the dandelion carries Froggy away and Dottie flies him down softly. Cliffhanger "Can YOU fly like Dottie?".
HOOK (first 2 s): punch-in on Dottie mid-zoom + title slam."""
import math, os, sys, random
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import teaser_kit as TK
import garden as LONG
B = K.B; OUTL = B.OUTL
W, H = TK.W, TK.H
DC = (215, 35, 50)
M, LD = LONG.TL["meet"], LONG.TL["land"]

T = TK.Teaser(LONG, [(M + 4.4, M + 6.8, 1380, 1380), (M + 0.0, M + 4.4, ("wide", 1100), ("wide", 1100)), (M + 6.8, M + 13.8, ("wide", 1100), ("wide", 1100)),
                     (LD + 0.0, LD + 11.0, ("wide", 1150), ("wide", 1150))],
              "WHO'S THAT?!", DC, bg=((255, 225, 225), DC), title2="Meet Dottie the Ladybug!",
              question="Can YOU fly like Dottie?", q_col=DC, hook_cx=1380, hook_cy=560, chords=("C", "F", "G", "C"),
              hook_word="HELLO!", hook_col=DC, react_txt="WHO?!")
TOTAL, MOUTH = T.TOTAL, T.MOUTH
def build_audio(path): T.build_audio(path)
def frame(t): return T.frame(t)

def _sky(c0=(110, 195, 255), c1=(215, 240, 255)):
    img = B.gradient(W, H, c0, c1).convert("RGB")
    rays = B.rays(W, H, (255, 250, 215), (255, 225, 120), 22, 540, 1000).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([-500, 100, 1580, 1900], fill=150); img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(150)))
    return img

def _grass(d):
    d.rectangle([0, 1640, W, H], fill=(110, 200, 90)); d.line([(0, 1640), (W, 1640)], fill=OUTL, width=6)
    K.flowers(d, W, 1700, H - 10, seed=4, n=14)

def cover_a(path):
    """Dottie HUGE mid-zoom out of the flowers with whoosh lines, Papa + Barsy small and amazed."""
    img = _sky(); d = ImageDraw.Draw(img)
    for (x, y, s) in [(160, 640, 0.9), (950, 720, 0.8)]: K.cloud(d, x, y, s)
    _grass(d)
    S.dottie_sticker(img, 1.25, 600, 1520, 16, fly=1.0, laugh=True, arm=165, arm_l=-165, ant=1.0, tilt=-8); d = ImageDraw.Draw(img)
    for k in range(4): d.line([(120 - 30 * k, 900 + 90 * k), (300 - 30 * k, 920 + 90 * k)], fill=(255, 255, 255), width=14)
    S.sticker(img, "kid", 0.42, 170, 1900, 10, mouth=1.0, brows=1, arm=170, arm_l=-170, look=(20, -30))
    S.sticker(img, "papa", 0.45, 930, 1930, 10, mirror=True, mouth=1.0, brows=1, arm=170, arm_l=-60, look=(-20, -30)); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 180), "WHO'S", 170, (255, 255, 255)); B.big_text(d, (W / 2, 360), "THAT?!", 190, DC)
    B.bubble(d, 830, 580, "ZOOM!", DC, 1.0)
    return TK.cover_save(img, path)

def cover_b(path):
    """Dottie sitting on Papa's head waving, Papa looking up cross-eyed, Barsy laughing."""
    img = B.rays(W, H, (255, 240, 240), (255, 150, 150), 22, 540, 1000).convert("RGB"); d = ImageDraw.Draw(img)
    _grass(d)
    S.sticker(img, "papa", 1.15, 560, 2050, 14, mirror=True, mouth=0.6, brows=1, arm=30, arm_l=-30, look=(0, -40)); d = ImageDraw.Draw(img)
    S.dottie_sticker(img, 0.62, 560, 1000, 14, fly=0.0, laugh=True, arm=165, arm_l=-165); d = ImageDraw.Draw(img)
    S.sticker(img, "kid", 0.5, 180, 1950, 12, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 180), "DOT, DOT,", 160, (255, 255, 255)); B.big_text(d, (W / 2, 360), "ZOOM!", 200, DC)
    B.bubble(d, 850, 620, "HI!", (40, 120, 230), 1.0)
    return TK.cover_save(img, path)

def thumbnail(path):
    return cover_a(os.path.join(os.path.dirname(path), "cover_shorts_meet_dottie.jpg"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_meet_dottie", (W, H), lufs=-15)
