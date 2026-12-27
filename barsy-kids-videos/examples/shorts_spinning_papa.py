"""Shorts 9:16 teaser of "Papa's Ice Skating Mix-Up!" (skating.py, Ollie the Owl is back): SPINNING PAPA?! - Papa spins
round and round on the ice and can't stop (hook) -> rewind: "Now a BIG spin!" "Spin, Papa, spin!" -> faster... faster...
"Papa, STOP spinning!" -> STOP! -> DIZZY... "The rink is... spinning..." -> Ollie: "I can spin my head! Not my body!".
Cliffhanger "Can YOU spin like Papa?".  HOOK (first 2 s): punch-in on Spinning Papa + title slam."""
import math, os, sys
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch_kit as K
import show_kit as S
import story_kit as ST
import teaser_kit as TK
import skating as LONG
B = K.B; OUTL = B.OUTL
W, H = TK.W, TK.H
PURP = (150, 75, 200)
T3, S0 = LONG.TL["try3"], LONG.SPIN0

T = TK.Teaser(LONG, [(T3 + S0 + 1.6, T3 + S0 + 4.0, 980, 980), (T3 + 0.0, T3 + S0 + 1.6, ("wide", 900), ("wide", 900)),
                     (T3 + S0 + 4.0, T3 + 17.6, ("wide", 1000), ("wide", 1000))],
              "SPINNING PAPA?!", PURP, bg=((235, 225, 255), PURP), title2="The spin that won't stop!",
              question="Can YOU spin like Papa?", q_col=PURP, hook_cx=980, hook_cy=600, chords=("C", "F", "G", "C"),
              hook_word="WHOA!", hook_col=PURP, react_txt="WHAT?!")
TOTAL, MOUTH = T.TOTAL, T.MOUTH
def build_audio(path): T.build_audio(path)
def frame(t): return T.frame(t)

def _ice(c0=(150, 205, 255), c1=(225, 242, 255)):
    img = B.gradient(W, H, c0, c1).convert("RGB")
    rays = B.rays(W, H, (255, 255, 255), (190, 225, 255), 22, 540, 1100).convert("RGB")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([-500, 300, 1580, 1900], fill=160); img.paste(rays, (0, 0), m.filter(ImageFilter.GaussianBlur(150)))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 1440, W, 1560], fill=(255, 255, 255), outline=OUTL, width=5); d.rectangle([0, 1426, W, 1446], fill=(70, 140, 230), outline=OUTL, width=4)
    ice = B.gradient(W, H - 1560, LONG.ICE, LONG.ICE2).convert("RGB"); img.paste(ice, (0, 1560)); d = ImageDraw.Draw(img)
    d.line([(0, 1560), (W, 1560)], fill=OUTL, width=5)
    for k in range(6): d.line([(80 + 170 * k, 1650 + 50 * (k % 3)), (220 + 170 * k, 1630 + 50 * (k % 3))], fill=(255, 255, 255), width=5)
    return img

def _swirl(d, cx, cy, R, n=5):
    for k in range(n):
        a = 20 + k * 72; r = R + 34 * k
        d.arc([cx - r, cy - r * 0.85, cx + r, cy + r * 0.85], a, a + 60, fill=(150, 120, 240), width=22)
        d.arc([cx - r, cy - r * 0.85, cx + r, cy + r * 0.85], a, a + 60, fill=(255, 255, 255), width=9)

def cover_a(path):
    """Papa HUGE spinning on one skate in a purple swirl, dizzy stars, ice spray, Ollie + Barsy shocked."""
    img = _ice(); d = ImageDraw.Draw(img)
    _swirl(d, 490, 1250, 400)
    S.sticker(img, "papa", 0.95, 490, 1830, 14, mirror=True, mouth=1.0, brows=1, arm=175, arm_l=-175, tilt=-10); d = ImageDraw.Draw(img)
    ST.dizzy(d, 490, 880, 0.3, 190, 6)
    for k in range(6): a = k * 1.05; LONG.ice_spray(d, 560 + 330 * math.cos(a), 1840, 1 if math.cos(a) > 0 else -1, 0.35, 6)
    S.ollie_sticker(img, 0.42, 975, 1480, 12, t=0.2, shock=True, mouth=0.9, arm=160, arm_l=-160); d = ImageDraw.Draw(img)
    S.sticker(img, "kid", 0.36, 160, 1960, 10, mouth=1.0, brows=1, arm=170, arm_l=-170, look=(20, -30)); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 170), "SPINNING", 165, (255, 255, 255)); B.big_text(d, (W / 2, 370), "PAPA?!", 200, PURP)
    B.bubble(d, 250, 640, "WHEEE!", PURP, 1.0)
    return TK.cover_save(img, path)

def cover_b(path):
    """DIZZY Papa wobbling with a ring of stars, Ollie turning his head all the way round next to him."""
    img = _ice((200, 180, 255), (235, 225, 255)); d = ImageDraw.Draw(img)
    S.sticker(img, "papa", 0.95, 520, 1830, 14, mirror=True, mouth=0.6, brows=1, arm=120, arm_l=-150, tilt=12, look=(25, -25)); d = ImageDraw.Draw(img)
    ST.dizzy(d, 540, 880, 0.8, 230, 7)
    S.ollie_sticker(img, 0.45, 920, 1500, 12, t=0.2, laugh=True, arm=165, arm_l=-165); d = ImageDraw.Draw(img)
    S.sticker(img, "kid", 0.36, 160, 1960, 10, laugh=True, arm=170, arm_l=-170); d = ImageDraw.Draw(img)
    B.big_text(d, (W / 2, 170), "DIZZY", 200, (255, 255, 255)); B.big_text(d, (W / 2, 380), "PAPA!", 210, PURP)
    B.bubble(d, 860, 640, "STOP!", (232, 52, 52), 1.0)
    return TK.cover_save(img, path)

def thumbnail(path):
    return cover_a(os.path.join(os.path.dirname(path), "cover_shorts_spinning_papa.jpg"))

if __name__ == "__main__":
    print("TOTAL", round(TOTAL, 1))
    K.main(sys.modules[__name__], "shorts_spinning_papa", (W, H), lufs=-15)
