"""Shorts 9:16 teaser of "Papa's Bike Ride Mix-Up! (Meet Rory the Raccoon)" (bike.py): WHO'S THAT?! - the leaf pile
sniffs... BOING! a raccoon pops out (hook) -> rewind: "The leaves are moving!" "SNIFF? SNIFF?" -> "Sniff, sniff... FOUND IT!"
Rory finds Papa's lost bike key: "I'm Rory! I can find ANYTHING!" -> later Rory saves the runaway picnic basket.
Cliffhanger "Can YOU sniff like Rory?".  HOOK (first 2 s): punch-in on Rory popping out of the leaves + title slam."""
import math, os, sys
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import story_kit as ST
import teaser_kit as TK
import bike as LONG
B = K.B; OUTL = B.OUTL
W, H = TK.W, TK.H
ROR = (230, 110, 20)
M, LD = LONG.TL["meet"], LONG.TL["land"]

T = TK.Teaser(LONG, [(M + 4.4, M + 6.6, 1300, 1300), (M + 0.0, M + 4.4, ("wide", 1100), ("wide", 1100)), (M + 6.6, M + 16.0, ("wide", 1100), ("wide", 1100)),
                     (LD + 0.0, LD + 10.0, ("wide", 1100), ("wide", 1100))],
              "WHO'S THAT?!", ROR, bg=((255, 230, 200), ROR), title2="Meet Rory!",
              question="Can YOU sniff like Rory?", q_col=ROR, hook_cx=1300, hook_cy=640, chords=("C", "F", "G", "C"),
              hook_word="BOING!", hook_col=ROR, react_txt="WHO?!")
TOTAL, MOUTH = T.TOTAL, T.MOUTH
def build_audio(path): T.build_audio(path)
def frame(t): return T.frame(t)

def _park(c0=(140, 205, 255), c1=(215, 240, 255)):
    img = B.gradient(W, H, c0, c1).convert("RGB")
    rays = B.rays(W, H, (255, 250, 220), (255, 220, 140), 22, 540, 1000).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([-500, 200, 1580, 1800], fill=160); img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(150)))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 1600, W, H], fill=(110, 195, 90)); d.line([(0, 1600), (W, 1600)], fill=OUTL, width=5)
    return img

def _leaves(d, cx, base, w, h, n=60, seed=3):
    import random; rnd = random.Random(seed)
    d.chord([cx - w / 2, base - h, cx + w / 2, base + h], 180, 360, fill=(220, 120, 40), outline=OUTL, width=6)
    for k in range(n):
        x = cx + rnd.uniform(-w / 2 + 40, w / 2 - 40); y = base - rnd.uniform(10, h * 0.9) * (1 - abs(x - cx) / (w / 2)) ** 0.5
        c = LONG.LEAF[k % 4]; r = rnd.uniform(16, 26); d.ellipse([x - r, y - r * 0.6, x + r, y + r * 0.6], fill=c, outline=OUTL, width=2)

def cover_a(path):
    """Rory HUGE bursting out of a leaf pile with the shiny key, leaves flying, Barsy + Papa amazed."""
    img = _park(); d = ImageDraw.Draw(img)
    _leaves(d, 540, 1640, 900, 260)
    S.rory_sticker(img, 1.0, 540, 1560, 16, t=0.2, mouth=1.0, arm=165, arm_l=-165, tailup=1.0); d = ImageDraw.Draw(img)
    import random; rnd = random.Random(5)
    for k in range(16):
        x, y = rnd.uniform(80, 1000), rnd.uniform(560, 1300); r = rnd.uniform(18, 30)
        d.ellipse([x - r, y - r * 0.6, x + r, y + r * 0.6], fill=LONG.LEAF[k % 4], outline=OUTL, width=2)
    S.sticker(img, "kid", 0.4, 170, 1950, 10, mouth=1.0, brows=1, arm=170, arm_l=-170, look=(20, -30))
    S.sticker(img, "papa", 0.43, 920, 1960, 10, mirror=True, mouth=1.0, brows=1, arm=170, arm_l=-60, look=(-20, -30)); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 170), "WHO'S", 180, (255, 255, 255)); B.big_text(d, (W / 2, 360), "THAT?!", 200, ROR)
    B.bubble(d, 760, 600, "FOUND IT!", ROR, 1.0)
    return TK.cover_save(img, path)

def cover_b(path):
    """Rory sniffing with a big nose-trail swirl, the lost key glowing, question marks."""
    img = _park((255, 225, 190), (255, 245, 225)); d = ImageDraw.Draw(img)
    S.rory_sticker(img, 1.0, 520, 1700, 16, t=0.2, sniff=1.0, arm=95, arm_l=-60); d = ImageDraw.Draw(img)
    for k in range(4): d.arc([560 + 60 * k, 700 - 40 * k, 900 + 60 * k, 1000 - 40 * k], 180, 330, fill=(255, 255, 255), width=14)
    hx, hy = 900, 640
    d.ellipse([hx - 50, hy - 50, hx + 50, hy + 50], outline=(255, 200, 40), width=20); d.line([(hx + 34, hy + 34), (hx + 130, hy + 130)], fill=(255, 200, 40), width=20)
    S.sticker(img, "kid", 0.38, 170, 1960, 10, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 170), "SNIFF,", 190, (255, 255, 255)); B.big_text(d, (W / 2, 370), "SNIFF!", 200, ROR)
    return TK.cover_save(img, path)

def thumbnail(path):
    return cover_a(os.path.join(os.path.dirname(path), "cover_shorts_meet_rory.jpg"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_meet_rory", (W, H), lufs=-15)
